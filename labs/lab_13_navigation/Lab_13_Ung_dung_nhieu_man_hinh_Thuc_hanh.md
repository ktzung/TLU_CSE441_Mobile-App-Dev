# Lab 13 — Hoàn thiện ứng dụng nhiều màn hình với Navigator và routing

## 1. Bối cảnh và sản phẩm

Student Life Companion đã có dashboard, danh sách, hồ sơ và form task nhưng mỗi màn hình đang chạy độc lập. Ứng dụng cần ghép thành một luồng: dashboard mở danh sách; chọn task mở chi tiết; tạo/chỉnh sửa trả kết quả về và cập nhật danh sách; back đúng; deep link tới task hợp lệ hoặc màn hình không tìm thấy.

Bạn sẽ xây navigation architecture vừa đủ cho ứng dụng học tập. Phần lõi dùng Navigator/typed arguments và result; phần mở rộng có declarative Router hoặc package routing nếu dự án đã chọn. Trọng tâm là ownership của state, back stack, typed data, nested shell và test luồng—không phải gọi `push` ở mọi nơi rồi hy vọng.

Bàn giao:

- app shell với Dashboard, Tasks, Profile;
- Task Detail và Task Form create/edit;
- route names/typed route factory hoặc typed route objects;
- truyền argument và nhận result an toàn;
- not-found/unknown route;
- back/deep-link policy, navigation tests;
- sơ đồ route graph và bảng back-stack.

## 2. Mục tiêu và quality gate

Sau lab, người học phải hiểu route stack, push/pop/replacement; phân biệt navigation state với domain state; dùng `BuildContext` ở đúng navigator; truyền object/id/result có kiểu; thiết kế shell/nested navigation; xử lý deep link/unknown id; và test luồng mà không dựa thao tác thủ công.

Quality gate:

- không truyền `Map<String, dynamic>` không kiểm tra làm arguments;
- không duplicate nguồn dữ liệu task ở nhiều pages;
- create/edit result cập nhật đúng list/detail;
- back không tạo vòng hoặc thoát app bất ngờ;
- unknown route/id có UI rõ;
- bottom navigation không push vô hạn cùng page;
- widget tests phủ stack chính và deep link;
- analyzer/tests xanh.

## 3. Route graph và ownership state

Vẽ graph:

```text
AppShell
├── /dashboard
├── /tasks
│   ├── /tasks/new
│   └── /tasks/:id
│       └── /tasks/:id/edit
└── /profile

unknown path/id → NotFoundPage
```

Bảng stack ví dụ:

| Hành động | Stack |
|---|---|
| Mở app | `[shell(tasks)]` |
| Chọn T01 | `[shell(tasks), detail(T01)]` |
| Edit | `[shell(tasks), detail(T01), edit(T01)]` |
| Save edit | pop edit result → detail cập nhật |
| Back | pop detail → list giữ state |

Repository/controller cấp feature sở hữu task data. Route truyền id thay vì copy mutable task để detail đọc dữ liệu hiện tại. Form trả `TaskDraft`/typed result; use case lưu rồi UI refresh.

## 4. Checkpoint 1 — App shell và top-level destinations

Tạo `AppShell` StatefulWidget giữ `selectedIndex`. Compact dùng `NavigationBar`, expanded có thể `NavigationRail`. Chuyển top-level destination bằng `IndexedStack` để giữ scroll/state:

```dart
IndexedStack(
  index: _selectedIndex,
  children: const [DashboardPage(), TaskListPage(), ProfilePage()],
)
```

Không `Navigator.push` mỗi lần tap bottom navigation; điều đó tạo stack Dashboard→Tasks→Profile→Tasks. Top-level tab là selection, detail/form mới là route push.

Nếu mỗi tab cần back stack riêng, nested Navigator là phần mở rộng. Lõi dùng một root stack và IndexedStack.

Test tap ba destinations, đúng page hiện; chuyển Tasks→Profile→Tasks giữ filter/scroll mong muốn. Dùng keys/semantics, không phụ thuộc exact widget tree.

Điểm dừng: reselect tab hiện tại không thêm route; system back từ shell theo policy thoát app/chuyển tab được ghi rõ.

## 5. Checkpoint 2 — Định nghĩa route có kiểu

Nếu dùng Navigator 1.0, tạo constants và argument classes:

```dart
abstract final class AppRoutes {
  static const taskDetail = '/task-detail';
  static const taskForm = '/task-form';
}

sealed class TaskFormMode { const TaskFormMode(); }
final class CreateTask extends TaskFormMode { const CreateTask(); }
final class EditTask extends TaskFormMode {
  const EditTask(this.taskId);
  final String taskId;
}

final class TaskDetailArgs {
  const TaskDetailArgs(this.taskId);
  final String taskId;
}
```

Route factory kiểm tra argument:

```dart
Route<dynamic> onGenerateRoute(RouteSettings settings) {
  switch (settings.name) {
    case AppRoutes.taskDetail:
      final args = settings.arguments;
      if (args is! TaskDetailArgs) return _errorRoute('Thiếu mã công việc');
      return MaterialPageRoute<void>(
        settings: settings,
        builder: (_) => TaskDetailPage(taskId: args.taskId),
      );
    // ...
    default:
      return MaterialPageRoute<void>(builder: (_) => const NotFoundPage());
  }
}
```

Generic return type của push phải phản ánh result. Tránh cast `settings.arguments as Map` vì lỗi runtime khó hiểu.

Điểm dừng: gọi route với argument sai hiển thị error/not-found có kiểm soát, không crash.

## 6. Checkpoint 3 — List → Detail bằng id

Trong task tile:

```dart
await Navigator.of(context).push<void>(
  MaterialPageRoute(
    builder: (_) => TaskDetailPage(taskId: task.id),
  ),
);
```

Hoặc named route với `TaskDetailArgs`. Detail gọi controller/repository abstraction tìm id. Render loading nếu async; not found nếu đã xóa/deep link sai; data nếu có.

Không truyền BuildContext vào repository. Navigation là presentation concern. Không giữ object task snapshot trong detail nếu list có thể edit đồng thời; id + watch/query giúp dữ liệu mới.

Test tap tile T02 → detail hiển thị T02; back → list còn filter/scroll; mở unknown id → `TaskNotFoundView`, nút quay lại hoạt động.

Điểm dừng: route detail bookmark/deep link có thể tái tạo chỉ từ id.

## 7. Checkpoint 4 — Create form và typed result

Định nghĩa:

```dart
sealed class TaskFormResult { const TaskFormResult(); }
final class TaskCreated extends TaskFormResult {
  const TaskCreated(this.taskId);
  final String taskId;
}
final class TaskUpdated extends TaskFormResult {
  const TaskUpdated(this.taskId);
  final String taskId;
}
```

Từ list:

```dart
final result = await Navigator.of(context).push<TaskFormResult>(
  MaterialPageRoute(builder: (_) => const TaskFormPage.create()),
);
if (!context.mounted || result == null) return;
if (result case TaskCreated(:final taskId)) {
  await controller.refresh();
  controller.highlight(taskId);
}
```

`null` nghĩa user cancel/back. Form chỉ pop success sau khi use case lưu xong; không pop draft chưa lưu rồi giả vờ thành công. Nếu architecture chọn form trả draft và list lưu, ghi rõ ownership; xử lý lỗi trước khi thay stack.

Test cancel không thêm task; save valid pop result và list có task mới; callback async xong sau parent dispose không setState.

Điểm dừng: push generic/result type đồng nhất, không dynamic.

## 8. Checkpoint 5 — Edit từ Detail và đồng bộ UI

Detail mở form với `EditTask(id)`. Form tải/prefill data, lưu update và pop `TaskUpdated(id)`. Detail nhận result rồi refresh hoặc stream tự phát dữ liệu mới. Khi back về list, list cũng phải phản ánh thay đổi từ shared repository/controller.

Không duy trì ba bản task: list state, detail state và form state không đồng bộ. Form có draft tạm; saved domain state chỉ một nguồn. Detail/list subscribe/query lại.

Nếu task bị xóa trong lúc edit, update trả notFound; form hiển thị lỗi và cho back, không tự tạo mới. Test tình huống này bằng fake repository.

Điểm dừng: đổi title ở edit → detail cập nhật ngay sau pop, list cập nhật khi quay lại; không cần restart app.

## 9. Checkpoint 6 — Delete và điều khiển stack

Detail có delete confirmation. Sau xóa thành công, pop một typed result về list:

```dart
enum TaskDetailResult { deleted }
```

List refresh và SnackBar undo nếu policy hỗ trợ. Không `push` list mới từ detail sau delete; như vậy back có thể quay lại detail đã xóa. Dùng `pop` về owner phù hợp.

Khi có modal dialog, `Navigator.of(dialogContext).pop(true)` đóng dialog; sau await mới thao tác root/page navigator với context còn mounted. Hiểu navigator gần nhất đặc biệt khi nested navigators.

Test delete cancel giữ detail; confirm pop detail; stack không còn page đã xóa; system back về shell đúng.

Điểm dừng: không dùng `popUntil` chuỗi route mơ hồ nếu typed result một pop đủ.

## 10. Checkpoint 7 — Deep link và route không hợp lệ

Mô phỏng khởi động bằng `/tasks/T01` hoặc route information trong cấu hình phù hợp. Parse path thành segments, decode an toàn, validate id. Các kết quả:

- path hợp lệ + id tồn tại → detail;
- path hợp lệ + id vắng → task-not-found;
- path không hỗ trợ → app-not-found;
- thiếu segment → not-found, không RangeError.

Nếu dùng named routes đơn giản, viết parser helper thuần có unit test. Nếu dùng Router API/go_router trong mở rộng, route config cần redirect/errorBuilder và test route location.

Deep link detail phải có back destination hợp lý. Khi mở từ cold start, stack có thể là shell/tasks + detail, không chỉ detail dẫn tới back thoát ngay; ghi policy.

Điểm dừng: deep link có thể tái tạo state navigation từ URL/id, không cần object trong memory arguments.

## 11. Checkpoint 8 — Unsaved form và back behavior

Kết nối `PopScope` của Lab 12. Back từ dirty form mở confirm; chọn ở lại không pop; chọn rời pop null; save pop typed success. Back trên detail pop về list. Back trong shell theo tab policy.

Nếu Android predictive back/API version có thay đổi, dùng API Flutter hiện hành của project; không copy deprecated `WillPopScope` mà bỏ qua warning. Kiểm tra app bar back và system back.

Không gọi Navigator trong `build`; không dùng context sau await nếu unmounted. Analyzer lint `use_build_context_synchronously` phải sạch hoặc được xử lý bằng evidence, không ignore chung.

Điểm dừng: bảng back-stack khớp hành vi test ở mọi route.

## 12. Ma trận kiểm thử bắt buộc

| Mã | Luồng | Mong đợi |
|---|---|---|
| T01 | tap top-level tabs | đổi page, không push stack vô hạn |
| T02 | list T02 → detail | đúng id/data |
| T03 | back detail | list state giữ |
| T04 | unknown id | task-not-found |
| T05 | wrong/missing arguments | error route, không crash |
| T06 | create cancel | không đổi data |
| T07 | create success | typed result, list refresh |
| T08 | edit success | detail và list cùng data mới |
| T09 | task mất khi edit | lỗi notFound có kiểm soát |
| T10 | delete cancel/confirm | stack/data đúng |
| T11 | dirty form back | confirm stay/leave |
| T12 | deep link hợp lệ | stack shell+detail hợp lý |
| T13 | malformed path | app-not-found |
| T14 | await navigation rồi dispose | không dùng context lỗi |

Widget test pump MaterialApp với fake repository/controller. Quan sát route bằng finder; có thể dùng mock/fake `NavigatorObserver` cho push/pop, nhưng không chỉ assert method—phải assert UI/data cuối.

## 13. Lỗi thường gặp và chẩn đoán

**Bottom nav push mỗi tap:** stack phình. Dùng selection/IndexedStack hoặc nested navigator đúng.

**`arguments as X` crash:** caller truyền sai/null. Route factory type-check và error route.

**Edit xong list cũ:** mỗi page giữ copy domain state. Dùng shared owner/re-query/watch.

**Delete rồi push list:** back quay lại page invalid. Pop typed result.

**Wrong Navigator:** context thuộc dialog/nested stack. Xác định rootNavigator hoặc lấy context đúng scope.

**Context across async gap:** page đã dispose. Kiểm tra `context.mounted` trước navigation/UI.

**Deep link back thoát app:** cold-start stack thiếu parent. Tái tạo shell/list/detail theo policy.

**Route name typo:** string rải rác. Centralize constants/typed routes và tests.

Nhật ký ít nhất bốn lỗi gồm stack trước/sau, navigator scope và bản sửa.

## 14. Thử thách mở rộng

Chọn tối thiểu hai:

1. Router API/go_router với typed path parameters;
2. nested navigator giữ stack riêng mỗi tab;
3. authentication redirect và return location;
4. state restoration route stack;
5. web URL sync/browser back;
6. shared-axis transition tôn trọng reduced motion;
7. route analytics observer không log dữ liệu nhạy cảm;
8. master-detail tablet: list và detail cùng màn hình.

Mỗi mở rộng phải có route graph mới và test deep link/back, không chỉ cấu hình package.

## 15. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Route graph, shell/top-level navigation | 10 |
| Typed arguments và route factory | 15 |
| List/detail/not-found | 10 |
| Create result và data refresh | 15 |
| Edit đồng bộ single source | 15 |
| Delete/back stack đúng | 10 |
| Deep link/unknown path | 10 |
| Navigation/widget tests | 10 |
| Analyzer/README/nhật ký | 3 |
| Hai mở rộng | 2 |
| **Tổng** | **100** |

Điểm liệt: crash vì arguments; tạo stack vòng; hoặc create/edit thành công nhưng các page hiển thị dữ liệu mâu thuẫn.

## 16. Gợi ý đáp án, bảo vệ và nộp bài

Navigator 1.0 đủ cho flow imperative nhỏ; Router/go_router phù hợp deep link/web phức tạp. Lab không bắt buộc package. Truyền id thường bền hơn truyền mutable object. IndexedStack giữ state nhưng giữ cả subtree trong memory; nếu feature nặng, cân nhắc nested navigation/lazy strategy.

Câu hỏi bảo vệ:

1. Stack thay đổi thế nào trong create/edit/delete?
2. Vì sao top-level destination không nên push liên tục?
3. Id và object argument có trade-off gì?
4. Source of truth nằm ở đâu?
5. Deep link cold start cần tạo parent stack nào?

Nộp source/test, route graph, bảng stack, video create-edit-delete-back/deep link, README và nhật ký.

Checklist:

- [ ] Shell selection không push vô hạn.
- [ ] Arguments/result có kiểu, route sai không crash.
- [ ] Detail truy vấn theo id và có not-found.
- [ ] Create/edit/delete cập nhật single source.
- [ ] Back/dirty dialog đúng mọi đường.
- [ ] Deep link/malformed path có test.
- [ ] Không dùng context sau async gap khi unmounted.
- [ ] Analyzer/tests xanh; hai mở rộng có bằng chứng.

Lab hoàn thành khi route graph, back stack và dữ liệu đều nhất quán trong happy path lẫn cancel, unknown id, deep link và async lifecycle.
