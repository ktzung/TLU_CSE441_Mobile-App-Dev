# Bài 13 — Navigator và Routing: thiết kế luồng nhiều màn hình có trạng thái nhất quán

## 1. Câu chuyện mở đầu: back quay về một task đã bị xóa

Minh ghép Dashboard, Task List, Detail và Form bằng cách gọi `Navigator.push` mỗi khi người dùng chạm một nút. Bottom navigation cũng push route mới. Sau vài lần chuyển tab, back phải bấm sáu lần. Khi xóa task ở Detail, Minh push một Task List mới; bấm back lại thấy Detail của task không còn tồn tại. Edit form pop về nhưng list và detail giữ hai bản dữ liệu cũ khác nhau. Deep link `/tasks/T99` làm cast arguments lỗi.

Navigation là state: route nào đang nằm trong stack, route nào hiện tại, tab nào được chọn và back sẽ chuyển sang đâu. Routing là cách ánh xạ intent/location/arguments thành pages. Một luồng tốt cần route graph, ownership dữ liệu, typed arguments/results, unknown route, async/context safety và policy cold-start deep link.

Bài này bắt đầu từ Navigator imperative, sau đó đặt Router/declarative routing vào bối cảnh. Mục tiêu không phải thuộc API package, mà hiểu stack và data flow để bất kỳ công cụ nào cũng dùng đúng.

## 2. Mục tiêu và bản đồ route

Sau bài, người học có thể:

- giải thích route stack, push, pop, replacement và popUntil;
- dùng Navigator với MaterialPageRoute và named routes;
- truyền arguments/results có kiểu;
- phân biệt top-level tab selection với page push;
- thiết kế shell, nested navigator và state preservation;
- xử lý unknown route/id và deep links;
- dùng context đúng navigator và qua async gap;
- phối hợp navigation với single source of truth;
- hiểu Router API/declarative routing ở mức kiến trúc;
- kiểm thử push/pop/back/deep-link flows.

```text
AppShell
├── Dashboard tab
├── Tasks tab → Detail(id) → Edit(id)
│              └→ New task
└── Profile tab

Malformed path → AppNotFound
Valid task path + missing id → TaskNotFound
```

## 3. Route stack: mô hình tinh thần

Navigator quản lý stack routes:

```text
[TaskList]
push Detail(T01)
[TaskList, Detail(T01)]
push Edit(T01)
[TaskList, Detail(T01), Edit(T01)]
pop result
[TaskList, Detail(T01)]
pop
[TaskList]
```

Route trên cùng hiển thị/nhận tương tác. `push` trả Future hoàn tất khi route được pop:

```dart
final result = await Navigator.of(context).push<TaskFormResult>(route);
```

`pop(context, result)` lấy route hiện tại ra và complete future với result. `pushReplacement` thay top; `pushAndRemoveUntil` thêm rồi xóa theo predicate; dùng cho auth/onboarding reset có policy, không làm búa chữa stack rối.

Back hệ thống thường pop nếu có thể. Root route back có thể thoát app hoặc shell policy. Hãy viết bảng stack cho từng intent trước code.

## 4. Push bằng MaterialPageRoute

```dart
await Navigator.of(context).push<void>(
  MaterialPageRoute<void>(
    builder: (context) => TaskDetailPage(taskId: task.id),
  ),
);
```

Generic `<void>` nói route không trả value. Builder tạo page dưới route context. Dùng constructor typed đơn giản, refactor-friendly. Route settings/name có thể thêm analytics/restoration.

Không gọi Navigator trong `build`; navigation là side effect từ callback/lifecycle post-event. Không giữ page widgets trong domain/controller. Presentation quyết định route, application trả result/state.

`Navigator.of(context)` tìm Navigator ancestor gần nhất; nested navigators làm context scope quan trọng.

## 5. Pop và typed result

Form result:

```dart
sealed class TaskFormResult {
  const TaskFormResult();
}
final class TaskCreated extends TaskFormResult {
  const TaskCreated(this.taskId);
  final TaskId taskId;
}
final class TaskUpdated extends TaskFormResult {
  const TaskUpdated(this.taskId);
  final TaskId taskId;
}
```

Caller:

```dart
final result = await Navigator.of(context).push<TaskFormResult>(
  MaterialPageRoute(builder: (_) => const TaskFormPage.create()),
);
if (!context.mounted || result == null) return;
switch (result) {
  case TaskCreated(:final taskId):
    await controller.refresh(highlight: taskId);
  case TaskUpdated(:final taskId):
    await controller.refresh(highlight: taskId);
}
```

`null` thường cancel/back. Typed result tốt hơn bool/string/map; chứa đủ intent và compiler hỗ trợ exhaustiveness. Form chỉ pop success sau save thành công, không trước persistence rồi hy vọng.

## 6. Arguments: truyền id hay object

Truyền immutable object nhanh nhưng có thể stale nếu data thay. Truyền id cho detail query/watch source hiện tại và deep-linkable:

```dart
TaskDetailPage(taskId: task.id)
```

Trade-off:

- object: không cần load lại, nhưng snapshot/coupling lớn;
- id: route serializable, bookmark/deep link, source current; cần loading/notFound;
- draft/result: dùng tạm cho form, không làm saved source.

Không truyền repository/controller qua `settings.arguments` dynamic; inject qua composition/provider. Không truyền BuildContext giữa routes.

Identity phải có type/value object; validate path string thành TaskId ở boundary.

## 7. Named routes và route factory có kiểm tra

```dart
abstract final class AppRoutes {
  static const taskDetail = '/task-detail';
  static const taskForm = '/task-form';
}

final class TaskDetailArgs {
  const TaskDetailArgs(this.taskId);
  final TaskId taskId;
}
```

```dart
Route<dynamic> onGenerateRoute(RouteSettings settings) {
  switch (settings.name) {
    case AppRoutes.taskDetail:
      final args = settings.arguments;
      if (args is! TaskDetailArgs) {
        return errorRoute('Thiếu hoặc sai mã công việc.');
      }
      return MaterialPageRoute<void>(
        settings: settings,
        builder: (_) => TaskDetailPage(taskId: args.taskId),
      );
    default:
      return MaterialPageRoute<void>(
        settings: settings,
        builder: (_) => const AppNotFoundPage(),
      );
  }
}
```

Không `as TaskDetailArgs` mù. Named string routes tiện app nhỏ nhưng refactor/path params/type safety hạn chế. Central constants và argument classes giảm lỗi. Router packages có typed route generation có thể phù hợp app lớn.

## 8. Unknown route và unknown resource

Hai lỗi khác:

- `/unsupported/path`: app route không tồn tại → AppNotFound.
- `/tasks/T99`: route pattern hợp lệ, domain resource vắng → TaskNotFound.

TaskNotFound có back/home/refresh, không crash/spinner mãi. Nếu task bị xóa sau detail mở, watcher/controller chuyển state notFound hoặc pop typed deletion policy.

Không map mọi exception thành 404; network/storage failure cần error/retry. Router chỉ hiểu location; repository hiểu resource.

Test malformed arguments, empty id, encoded characters và id vắng.

## 9. Top-level navigation không phải push liên tục

Bottom NavigationBar đổi selected destination:

```dart
IndexedStack(
  index: selectedIndex,
  children: const [DashboardPage(), TaskListPage(), ProfilePage()],
)
```

Tap tab không push một route mới. IndexedStack giữ subtree/state/scroll nhưng giữ memory. Alternative rebuild selected page (state có owner ngoài), PageView hoặc nested navigators.

Reselect current tab có thể scroll-to-top/pop nested stack theo policy. System back có thể:

- pop current tab nested stack;
- nếu root tab khác Home, chuyển Home;
- nếu Home root, thoát.

Ghi policy, không để behavior tình cờ.

## 10. Nested Navigator

Mỗi tab giữ stack riêng:

```text
Root Shell
├─ Dashboard Navigator [dashboard, ...]
├─ Tasks Navigator [list, detail]
└─ Profile Navigator [profile, ...]
```

Ưu: chuyển tab giữ detail/scroll/back stack. Nhược: context/navigator scope, deep links, back, hero, dialogs phức tạp. Dùng `GlobalKey<NavigatorState>` cho mỗi nested navigator khi thật sự cần orchestration, không default.

`Navigator.of(context)` trong tab pop nested; `rootNavigator: true` cho global modal nếu policy. Dialog context thuộc dialog route; đóng dialog bằng dialog context rồi thao tác page navigator sau await/mounted.

Không dùng cùng Hero tag qua nested navigators không hiểu scope; test transitions.

## 11. Single source of truth qua routes

List, detail, form không giữ saved Task riêng. Repository/controller feature là source. Detail route giữ id; form giữ editable draft; save update source; routes query/watch.

```text
TaskRepository/source
  ↙ list query   ↓ detail(id)
Form draft → save use case → source update
```

Sau edit:

- form pop TaskUpdated(id);
- detail refresh/watch cập nhật;
- list khi hiện lại đã observe/query source.

Không truyền object mới về rồi manually patch ba pages nếu source có thể phát state. Navigation result báo intent/completion, không trở thành kho dữ liệu thứ hai.

## 12. Create/edit/delete stack patterns

Create từ list: push form → save → pop `TaskCreated` → list refresh/highlight.

Edit từ detail: push form(id) → save → pop `TaskUpdated` → detail refresh.

Delete detail: confirm dialog → use case delete → `Navigator.pop(context, TaskDetailResult.deleted)` → list refresh/undo.

Sai: delete rồi push list mới. Stack giữ detail cũ phía dưới. Đúng: pop về owner hiện có. `popUntil` chỉ khi luồng có nhiều levels cần reset và route naming rõ; typed result thường tốt hơn.

Nếu delete fail, giữ detail và hiển thị error; không pop optimistic trừ policy rollback/undo rõ.

## 13. BuildContext và async gaps

```dart
final confirmed = await showDialog<bool>(...);
if (!context.mounted || confirmed != true) return;
await controller.delete(taskId);
if (!context.mounted) return;
Navigator.of(context).pop(TaskDetailResult.deleted);
```

Lint `use_build_context_synchronously` nhắc context có thể unmounted. Check sau từng async gap trước dùng context. Hoặc lấy NavigatorState/ScaffoldMessenger trước await nếu lifecycle semantics phù hợp, nhưng nó cũng có state lifetime; không né lint mù.

Async operation có thể side effect dù page rời; cancellation/idempotency ở application/network. Mounted chỉ bảo vệ presentation action.

## 14. Back, PopScope và thay đổi chưa lưu

Form dirty dùng PopScope API hiện hành. Back intent:

```text
clean → pop null
dirty → confirm
  stay → no pop
  discard → pop null
submitting → block/confirm/cancel policy
saved → pop typed success
```

App bar back, system back, browser back và cancel button nên cùng policy. Predictive back cần khai báo canPop/handling phù hợp version; không dùng API deprecated nếu analyzer cảnh báo.

Không mở dialog lặp nếu back nhiều lần; guard `_isConfirming`. Test stay/discard và submit state.

## 15. Deep link: location thành navigation state

URL `/tasks/T01/edit` phải parse segments, decode, validate và tạo stack phù hợp:

> [!NOTE]
> **Deep Dive: Bản chất của Deep Link**
> 
> Deep Link cho phép hệ điều hành (iOS/Android) mở trực tiếp ứng dụng của bạn và đi thẳng vào một màn hình cụ thể thông qua một URL (ví dụ: `https://student.edu/tasks/T01`).
> 
> Điều quan trọng ở đây không phải là mở được màn hình `T01`, mà là **lịch sử điều hướng (Back Stack)**. Nếu người dùng mở Deep Link, họ đang ở màn hình Chi tiết (Detail). Khi họ bấm nút "Back", chuyện gì sẽ xảy ra? 
> Nếu bạn chỉ `push` thẳng màn hình Detail vào ngăn xếp rỗng (cold start), nút Back sẽ thoát ứng dụng! Trải nghiệm đúng phải là:
> `cold start → Shell(Home) → Task List → Detail(T01)`
> Flutter Router API (hay `go_router`) giúp bạn khai báo cấu trúc này, đảm bảo khi nhận Deep Link, toàn bộ Back Stack được dựng lên chuẩn xác.

Hoặc trực tiếp Edit với back về Tasks, tùy policy. Nếu chỉ route Edit, back thoát app là trải nghiệm bất ngờ.

Parser helper thuần:

```dart
sealed class AppLocation { const AppLocation(); }
final class TaskLocation extends AppLocation {
  const TaskLocation(this.id, {this.edit = false});
  final TaskId id;
  final bool edit;
}
final class UnknownLocation extends AppLocation { ... }
```

Test slash thừa, URL encoding, missing segment, invalid id, query. Deep link không truyền in-memory object; id/path đủ reconstruct.

## 16. Navigator 1.0 và Router/declarative navigation

Navigator imperative phù hợp flow local: callbacks push/pop. Router API/declarative mô tả pages từ app navigation state/location và đồng bộ browser/deep links/back tốt hơn:

> [!WARNING]
> **Deep Dive: Imperative (Mệnh lệnh) vs Declarative (Khai báo) Routing**
> 
> - **Imperative (Navigator 1.0):** Bạn ra lệnh cho Flutter *"Hãy đẩy màn hình B lên trên màn hình A"* (`Navigator.push(B)`). Đây là cách tiếp cận tĩnh. Rất khó để tái tạo lại trạng thái điều hướng nếu bạn có Deep Link phức tạp hoặc Web URL.
> - **Declarative (Router API / Navigator 2.0):** Bạn nói với Flutter *"Trạng thái hiện tại của app là đang xem Task T01. Đây là danh sách các màn hình cần hiển thị: `[Home, TaskList, TaskDetail(T01)]`"*. Khớp hoàn toàn với triết lý `UI = f(State)`. Router tự so sánh (diff) danh sách cũ và mới để biết phải pop hay push màn hình nào.

```text
NavigationState → List<Page> → Navigator
RouteInformation ↔ Parser ↔ RouterDelegate
```

Router raw API verbose; packages như go_router cung cấp route tree, redirects, nested shell. Chọn khi deep-link/web/auth/nested flows phức tạp. Package không thay route graph/data ownership.

Không trộn hai paradigms vô nguyên tắc. Imperative modals trong declarative app có thể chấp nhận, nhưng page navigation nên có source/state rõ.

## 17. Authentication và redirect

Protected route `/profile` khi chưa login:

```text
requestedLocation = /profile
redirect → /login?from=/profile
login success → replace/redirect back /profile
```

Không push login nhiều lần mỗi auth state rebuild. Declarative redirect/idempotent router phù hợp. Tránh open redirect: validate return location nội bộ. Auth state loading khác unauthenticated; đừng flash login trước token hydration.

Logout reset protected stacks/data; `pushAndRemoveUntil` hoặc router state recompute theo architecture. Clear sensitive state, không chỉ navigation.

## 18. Route transitions và accessibility

MaterialPageRoute cung cấp platform Material transitions. Custom PageRouteBuilder cần duration/reverse/semantics/reduced motion. Animation không thay đổi logical stack.

Hero tags unique trong navigator scope; source/destination elements. Long animation có thể làm widget tests settle; pump durations có chủ ý.

Focus nên chuyển heading/page, screen reader announce route. Page title/web semantics. Không dùng transition làm content khó theo dõi; tôn trọng reduced motion.

## 19. Restoration và process death

Giữ state qua tab switch khác process death. Restoration framework có restorationScopeId/restorable routes/properties theo API. Deep-linkable route state giúp reconstruct. Domain data persisted riêng; navigation restoration không lưu toàn object an toàn.

Đừng xem hot reload/hot restart là evidence restoration. Test kill/relaunch/platform restoration nếu requirement. Lab có thể để mở rộng, nhưng route arguments phải serializable/id-based để chuẩn bị.

## 20. Lỗi thường gặp và cách đọc

**Could not find a generator for route:** route name không đăng ký/onGenerateRoute trả null. Centralize/test.

**type 'Null/Map' is not subtype of Args:** cast arguments mù. Type-check/error route.

**Navigator operation requested with context that does not include Navigator:** context trên MaterialApp/ngoài scope hoặc disposed. Dùng descendant context/mounted.

**Looking up a deactivated widget's ancestor is unsafe:** dùng context trong dispose/after unmount. Cache dependency earlier/cleanup direct resource.

**Back stack lặp:** push top-level tabs/list sau delete. Selection/pop đúng.

**Data stale sau edit:** duplicate sources/snapshot. Shared repository/watch/result refresh.

**Dialog đóng cả page/sai navigator:** context/rootNavigator scope sai. Trace navigator tree.

**Deep link back thoát:** parent stack không reconstruct.

## 21. Kiểm thử navigation

Widget test tap UI, assert destination/back/result:

```dart
await tester.tap(find.text('T01'));
await tester.pumpAndSettle();
expect(find.byType(TaskDetailPage), findsOneWidget);

await tester.pageBack();
await tester.pumpAndSettle();
expect(find.byType(TaskListPage), findsOneWidget);
```

Fake repository cho unknown/edit/delete. NavigatorObserver fake ghi push/pop khi interaction contract quan trọng, nhưng assert final UI/data. Test bottom tabs không tăng stack; nested state; malformed args; cold deep link; dirty back; async dispose.

Animations/progress có thể làm pumpAndSettle treo; pump duration cụ thể. Web/router tests location synchronization nếu scope.

## 22. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. Stack frames qua list→detail→edit→pop.
2. Top-level tabs selection vs push sai.
3. Nested navigators mỗi tab.
4. Route id → repository source → list/detail sync.
5. Cold deep link reconstruct parent stack.

Câu hỏi:

1. push trả gì? Future hoàn tất khi route pop, mang typed result/null.
2. Vì sao tab không push? Nó là top-level selection; push làm stack phình/back sai.
3. Truyền id hay object? Id bền/deep-link/current source; object nhanh nhưng stale.
4. Unknown route khác missing resource? Pattern/location không hỗ trợ vs path hợp lệ nhưng domain id vắng.
5. Delete detail nên push list? Không; pop typed result về list hiện có.
6. Context sau await? Kiểm mounted trước dùng.
7. Nested navigator lợi gì? Giữ stack riêng tab; đổi lại complexity scope/back/deep link.
8. Router khác Navigator imperative? Navigation state/pages declarative và location sync.
9. Result có thay source data? Không; báo intent, source canonical ở repository/controller.
10. Deep link cold start cần gì? Parse/validate và reconstruct meaningful stack.

## 23. Bài tập bốn mức và kết nối Lab 13

### Mức 1 — Nhận biết

Vẽ stack cho 12 chuỗi push/pop/replacement; dự đoán result/back; tìm context/named-route errors.

### Mức 2 — Vận dụng

Xây list→detail→edit typed result, unknown id và widget tests.

### Mức 3 — Phân tích

Refactor app bottom-nav push, duplicate data và delete push-list. Vẽ route/data graph trước/sau, test back.

### Mức 4 — Sáng tạo

Thiết kế shell nested navigation, web deep links, auth redirects, restoration và master-detail adaptive. Nêu route state, security, source ownership và 20 tests.

### Kết nối Lab 13

Lab 13 ghép toàn bộ Student Life Companion. Trước code, vẽ route graph và bảng stack cho create/edit/delete/deep link. Mỗi route phải ghi arguments, result, data source, not-found và back policy; nếu một ô chưa rõ, flow chưa sẵn sàng triển khai.
