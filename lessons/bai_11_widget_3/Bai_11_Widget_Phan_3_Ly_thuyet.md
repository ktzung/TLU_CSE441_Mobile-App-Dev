# Bài 11 — Widget phần 3: state, lifecycle, keys và danh sách động

## 1. Câu chuyện mở đầu: checkbox đổi nhầm công việc

Minh thêm checkbox cho danh sách task. Ban đầu mọi item hoạt động. Khi sort theo hạn rồi xóa item đầu, checkbox đang chọn bỗng “nhảy” sang task khác. Một request tải lại hoàn tất sau khi user rời trang và console báo `setState() called after dispose()`. Khi lọc, Minh giữ thêm `_filteredTasks`; sau vài lần toggle, danh sách nguồn và danh sách lọc không còn đồng bộ.

Đây không chỉ là lỗi một dòng. Flutter cần biết identity của subtree để gắn State đúng object. Ứng dụng cần một nguồn state, derived state phải được tính chứ không nhân bản. Tài nguyên async/controller/subscription có owner và lifecycle. `setState` chỉ báo framework rằng state đồng bộ vừa đổi; nó không quản lý bất đồng bộ hay tự sửa kiến trúc.

Bài này nối `StatefulWidget`, State lifecycle, immutable updates, keys, callbacks, list lazy, delete/undo và async safety. Hiểu nền này giúp đánh giá state-management packages thay vì dùng chúng như phép màu.

## 2. Mục tiêu và bản đồ state

Sau bài, người học có thể:

- phân biệt ephemeral/local, app/shared, server và persisted state;
- giải thích StatefulWidget, State và Element relationship;
- dùng lifecycle `initState`, `didChangeDependencies`, `didUpdateWidget`, `dispose`;
- gọi `setState` đúng và tránh async callback trong setState;
- quản lý source state và derived state;
- update collection/object bất biến;
- truyền state xuống/callback lên;
- chọn key theo stable identity;
- xây list dynamic/filter/sort/delete/undo đúng;
- quản controller/subscription/timer/Future lifecycle;
- kiểm thử state transitions, identity và race.

```text
State owner
  ↓ immutable data/config
Child widgets
  ↑ user intents/callbacks
Owner updates source state
  ↓ rebuild + derive view
Framework matches elements by type/key/position
```

## 3. Các loại state và đặt owner

- **Ephemeral UI state:** selected tab local, expansion, animation; gần widget dùng.
- **Feature/app state:** task list, logged-in user; chia nhiều screens, owner/controller/repository phù hợp.
- **Server state:** fetched/cache/loading/error/stale; có source/network policy.
- **Persisted state:** durable storage; async hydration/migration.
- **Derived state:** filtered count, visible tasks; tính từ source + parameters.

State nên sống ở common ancestor thấp nhất của consumers nhưng đủ lâu theo lifecycle. Đặt quá thấp gây duplicate/inconsistent; quá cao gây rebuild/global coupling.

Không phải mọi biến là state. Constant config không state; `TextEditingController` là resource/presentation state có lifecycle; computed `isEmpty` không cần field riêng.

## 4. StatefulWidget, State và Element

```dart
class CounterPage extends StatefulWidget {
  const CounterPage({super.key, required this.initialValue});
  final int initialValue;

  @override
  State<CounterPage> createState() => _CounterPageState();
}

class _CounterPageState extends State<CounterPage> {
  late int _count;
  // ...
}
```

StatefulWidget vẫn immutable config. `State` là mutable object được Element giữ qua rebuild khi widget type/key match. `widget` property trỏ config hiện tại và có thể đổi khi parent rebuild.

Không khai mutable field trực tiếp trong StatefulWidget. Không giữ BuildContext của State lâu hơn mounted lifecycle ngoài nhu cầu. State object có `mounted` từ khi gắn đến dispose.

Framework có thể tạo widget object mới thường xuyên nhưng reuse State; đây là lý do initialize từ widget trong initState và xử lý updates trong didUpdateWidget nếu contract cần.

## 5. Lifecycle theo thứ tự (Deep Dive)

Vòng đời của một `StatefulWidget` là chuỗi sự kiện từ lúc nó sinh ra đến khi bị hủy diệt. Hiểu rõ nó giúp bạn tránh rò rỉ bộ nhớ (Memory Leak) hoặc gọi UI khi nó đã chết.

> [!TIP]
> **Deep Dive: 3 Giai đoạn cốt lõi của Vòng Đời Widget**
> 
> 1. **Khởi tạo (Birth):**
>    - `createState()`: Tạo ra object State.
>    - `initState()`: Được gọi **chỉ một lần duy nhất**. Thích hợp để cấp phát biến, đăng ký luồng (Stream) hay gán Controller (như `TextEditingController`). Không thể gọi `BuildContext` ở đây nếu nó liên quan đến cha.
>    - `didChangeDependencies()`: Chạy ngay sau initState và khi các Widget tổ tiên (như `InheritedWidget` hay `Provider`) thay đổi dữ liệu.
>
> 2. **Sống & Phản ứng (Life):**
>    - `build()`: Có thể được gọi hàng nghìn lần (khi `setState` chạy, màn hình xoay, hoặc bàn phím bật lên). Tuyệt đối không làm việc nặng (API call, parse JSON) trong hàm này.
>    - `didUpdateWidget(oldWidget)`: Khi Widget cha render lại và truyền biến số mới vào (Ví dụ: ID người dùng bị đổi), Flutter sẽ gọi hàm này để bạn kiểm tra cái gì đã đổi.
>
> 3. **Hủy diệt (Death):**
>    - `deactivate()`: Khi Widget bị gỡ ra khỏi cây, nhưng vẫn có thể được gắn lại.
>    - `dispose()`: Khép lại mọi thứ. **Bắt buộc** phải gọi `.dispose()`, `.cancel()` cho mọi Controller, Animation, hay Stream ở đây để trả lại bộ nhớ cho hệ điều hành.

Luồng tổng quát:

```text
createState
→ initState (một lần)
→ didChangeDependencies
→ build (nhiều lần)
→ didUpdateWidget (khi config mới cùng type/key)
→ build
→ deactivate (có thể tạm)
→ dispose (kết thúc)
```

`initState`: khởi tạo controllers, state từ initial config, subscribe nguồn không phụ thuộc inherited context (hoặc dùng context hạn chế theo docs). Gọi `super.initState`.

`didChangeDependencies`: phản ứng inherited dependencies như locale/theme/provider; có thể gọi nhiều lần.

`didUpdateWidget(oldWidget)`: config/dependency object do parent truyền đổi; unsubscribe old/subscribe new nếu cần. Framework sẽ build sau đó, thường không cần setState chỉ để phản ánh widget field.

`dispose`: hủy subscription/timer/controllers và gọi super cuối theo convention.

## 6. `setState` thực sự làm gì

```dart
void _increment() {
  setState(() {
    _count += 1;
  });
}
```

Callback chạy synchronous ngay; framework đánh dấu element dirty và schedule rebuild. `setState` không diff state, không chờ async, không tự chỉ rebuild đúng Text—State subtree build lại, render pipeline tối ưu tiếp.

Sai:

```dart
setState(() async {
  _tasks = await repository.load();
});
```

Callback async trả Future và mutation xảy ra sau, lifecycle không rõ. Đúng:

```dart
final tasks = await repository.load();
if (!mounted) return;
setState(() => _tasks = tasks);
```

Giữ work ngoài callback, setState chỉ mutation sync. Không gọi setState nếu value không đổi hoặc widget đã dispose.

## 7. State initialization và didUpdateWidget

```dart
@override
void initState() {
  super.initState();
  _tasks = List.of(widget.initialTasks);
}
```

Copy ngăn sửa list parent. Contract “initial only” nghĩa parent đổi property sau không overwrite user edits. Nếu widget phải mirror source:

```dart
@override
void didUpdateWidget(covariant TaskPage oldWidget) {
  super.didUpdateWidget(oldWidget);
  if (!identical(widget.repository, oldWidget.repository)) {
    oldWidget.repository.removeListener(_onChange);
    widget.repository.addListener(_onChange);
    _reload();
  }
}
```

Pattern subscribe: init subscribe; didUpdate unsubscribe old + subscribe new; dispose unsubscribe current. Quên giữa gây listener cũ/rò/duplicate callbacks.

Không copy mọi prop vào state; nếu chỉ render prop, đọc `widget.value`. Duplicate state chỉ khi local editable snapshot có contract.

## 8. Source state và derived state

Nguồn:

```dart
List<TaskItem> _tasks;
TaskFilter _filter;
TaskSort _sort;
```

Derived:

```dart
List<TaskItem> get visibleTasks {
  final result = _tasks.where(matchesFilter).toList();
  result.sort(compareTasks);
  return result;
}
```

Không giữ `_visibleTasks` và sửa ở mọi add/toggle/filter; update path bị bỏ sót. Derived state có thể memoize khi computation đắt và inputs stable, nhưng cache invalidation phải rõ.

Invariant: visible = sort(filter(tasks)). Test property sau mọi transition. Count/empty labels cũng derive. Một source of truth không có nghĩa chỉ một database cho toàn hệ thống; nghĩa mỗi piece saved state có owner/canonical representation và sync policy rõ.

## 9. Immutable update

```dart
void toggle(String id) {
  setState(() {
    _tasks = [
      for (final task in _tasks)
        task.id == id
            ? task.copyWith(isCompleted: !task.isCompleted)
            : task,
    ];
  });
}
```

Tạo list mới + target object mới. Lợi ích: snapshot dễ so/test, không mutate parent/shared references, state management nhận biết change dễ. Với list lớn, copy O(n); cân nhắc indexed store/notifier granular nếu profile, nhưng correctness trước.

Mutable model vẫn được nếu owner độc quyền và setState đúng, nhưng alias có thể quan sát thay đổi ngoài rebuild. Flutter app thường ưu tiên immutable domain/UI models.

Không dùng `List.unmodifiable` rồi cố mutate; source private mutable hoặc immutable snapshots tùy architecture.

## 10. State down, callbacks up

```dart
class TaskTile extends StatelessWidget {
  const TaskTile({
    super.key,
    required this.task,
    required this.onToggle,
    required this.onDelete,
  });

  final TaskItem task;
  final VoidCallback onToggle;
  final VoidCallback onDelete;
}
```

Child render data và phát intent; parent owner quyết định update. Không để tile copy `task.isCompleted` vào local state nếu parent là source; sẽ lệch khi parent filter/refresh.

Callback có thể mang id/value:

```dart
ValueChanged<String> onToggle;
```

Event callback không nên expose UI internals. Với nhiều hành động, sealed intents/controller method có thể rõ. Lifting state up tới common parent giải sync giữa siblings.

## 11. Identity: vị trí không phải object

Không key, framework match children cùng type theo vị trí. Khi xóa item đầu, State ở vị trí 0 có thể gắn item mới; checkbox/controller state “nhảy”. Stable key:

```dart
TaskTile(
  key: ValueKey(task.id),
  task: task,
)
```

Key chỉ cần unique giữa siblings. Domain id ổn định. Không dùng index cho list reorder/delete; index là vị trí. Title có thể trùng/đổi. `UniqueKey()` trong build khiến identity luôn mới, state reset.

Key không thay business identity trong callbacks; vẫn toggle/delete bằng id, không visible index. Keys giúp framework reconciliation, không sửa data logic sai.

## 12. Các loại key

- `ValueKey(value)`: equality theo value; lựa chọn chính cho domain id.
- `ObjectKey(object)`: equality/identity theo object semantics; nếu immutable object được tạo mới mỗi rebuild nhưng equal contract có thể phù hợp/không.
- `UniqueKey`: unique instance, dùng khi cố ý không có stable identity và cần force replace hiếm.
- `PageStorageKey`: lưu scroll/page state trong PageStorage scope.
- `GlobalKey`: unique toàn tree, truy State/context/di chuyển subtree; đắt và dễ coupling.

GlobalKey cần cho FormState (Bài 12) hoặc thật sự truy state, không cho mỗi list item. Tạo GlobalKey trong State, không build. Hai widgets cùng GlobalKey gây assertion.

Key placement phải ở widget trực tiếp trong collection cần match; đặt sâu trong tile không giúp parent list match outer elements.

## 13. List dynamic và lazy lifecycle

`ListView.builder` chỉ build visible/cache items. Item State có thể dispose khi xa viewport tùy keepalive. Không giả định item state sống mãi; saved business state ở owner/model.

```dart
ListView.builder(
  itemCount: visible.length,
  itemBuilder: (_, index) {
    final task = visible[index];
    return TaskTile(
      key: ValueKey(task.id),
      task: task,
      onToggle: () => toggle(task.id),
    );
  },
)
```

Không capture `index` rồi dùng sau async/reorder. Capture stable id. If itemCount/source thay giữa frames, builder đọc current snapshot trong build.

KeepAlive dùng cho expensive local UI state có lý do; giữ hàng nghìn items tăng memory. Text input trong list cần state/model/controller ownership kỹ.

## 14. Filter, sort và stable outcomes

Filter enum/state, sort on copy. Tie-break id. Khi toggle trong pending filter, item biến mất—đúng derived view. UI nên feedback để user hiểu.

Không mutate source order khi chỉ muốn display sort; nếu source order là user-defined, giữ riêng `order` field. Sort comparator phải 0 khi equal.

Search text controller là resource; query state có thể cập nhật onChanged. Debounce timer phải cancel/replace/dispose. Derived visible computed từ query normalized.

Filter empty khác source empty: “Không có kết quả” vs “Chưa có task”, action khác nhau.

## 15. Delete và undo

Xóa từ visible list phải tìm source theo id, lưu item + source index:

```dart
final index = _tasks.indexWhere((task) => task.id == id);
if (index < 0) return;
final removed = _tasks[index];
setState(() => _tasks = List.of(_tasks)..removeAt(index));
```

Undo kiểm tra id chưa tồn tại và clamp index. Policy nhiều delete: chỉ latest Snackbar hoặc stack; phải nói rõ. SnackBar callback có thể chạy khi page context/lifecycle thay; ScaffoldMessenger scope và owner controller cần xem xét.

Optimistic delete + persistence fail cần rollback/error; non-optimistic chờ save rồi update UI. Chọn policy và test race, không chỉ animate.

## 16. Controllers, FocusNodes, Timers và subscriptions

Mọi resource cần ownership:

```dart
late final TextEditingController _searchController;
Timer? _debounce;
StreamSubscription<List<TaskItem>>? _subscription;

@override
void dispose() {
  _debounce?.cancel();
  _subscription?.cancel();
  _searchController.dispose();
  super.dispose();
}
```

Nếu cancel trả Future, dispose không async; call cancellation theo API và ensure errors handled. Controller do parent truyền thì child không dispose trừ contract nói ownership transfer. “Ai tạo thì đóng” là mặc định tốt.

Add listener thì remove/dispose. AnimationController cần ticker provider. FocusNode giữ focus tree state. Không tạo resources trong build.

## 17. Async state và mounted

```dart
Future<void> reload() async {
  setState(() => _loading = true);
  try {
    final tasks = await repository.load();
    if (!mounted) return;
    setState(() {
      _tasks = tasks;
      _loading = false;
    });
  } catch (error) {
    if (!mounted) return;
    setState(() {
      _error = mapError(error);
      _loading = false;
    });
  }
}
```

`mounted` ngăn UI mutation sau dispose, không hủy request hay side effects. Better cancellation/generation ở owner. Nếu multiple reloads, latest token để kết quả cũ không đè mới.

State machine sealed/class rõ hơn booleans `_loading`, `_error`, `_tasks` có tổ hợp vô nghĩa. Ví dụ loading/data/empty/error/refreshing.

Context after await cần `if (!context.mounted) return` trước Navigator/SnackBar.

## 18. `didChangeDependencies` và inherited state

Nếu computation phụ thuộc Locale/Theme/Provider, didChangeDependencies chạy sau init và khi dependency đổi. Không gọi API mỗi lần theme đổi nếu dependency không liên quan; tách effect theo actual key/guard.

```dart
Locale? _loadedLocale;

@override
void didChangeDependencies() {
  super.didChangeDependencies();
  final locale = Localizations.localeOf(context);
  if (locale != _loadedLocale) {
    _loadedLocale = locale;
    _loadLocalizedData(locale);
  }
}
```

Provider listener APIs có lifecycle riêng; đọc/watch trong build/didChange theo package docs. Không cache inherited object mà bỏ dependency updates.

## 19. Khi state management lớn hơn cần thiết

StatefulWidget đủ khi state local, một owner, transitions đơn giản. Nâng lên notifier/controller/provider khi:

- nhiều screens cùng state;
- async/cache/race phức tạp;
- business/application state cần test độc lập;
- lifecycle dài hơn page;
- dependency injection/derived selectors cần.

Không nâng mọi hover/checkbox tạm lên global store. Ngược lại, không giữ shared saved tasks riêng trong từng page. Package choice là bước sau ownership/state model.

Đánh giá theo single source, typed states, testability, rebuild granularity, lifecycle, team—not boilerplate count duy nhất.

## 20. Ví dụ state machine cho TaskList

```dart
sealed class TaskListState { const TaskListState(); }
final class TaskListLoading extends TaskListState { const TaskListLoading(); }
final class TaskListData extends TaskListState {
  const TaskListData(this.tasks, {this.isRefreshing = false});
  final List<TaskItem> tasks;
  final bool isRefreshing;
}
final class TaskListFailure extends TaskListState {
  const TaskListFailure(this.message);
  final String message;
}
```

Transitions:

```text
initial → loading → data/empty/failure
data → refreshing(data kept) → data/failure-with-old-data policy
data → toggle/delete → data new snapshot → persist outcome
```

Sealed state ngăn loading+error+data flags mâu thuẫn. Empty có thể Data([]) + render branch hoặc subtype riêng. Refresh failure giữ old data/banner theo UX.

## 21. Lỗi thường gặp và cách đọc

**setState called after dispose:** async/listener callback muộn. Cancel/check mounted/owner scope.

**setState during build:** mutation trong build/notification cùng phase. Chuyển event/effect đúng lifecycle; post-frame chỉ khi thực sự cần, không che design.

**Duplicate GlobalKey:** cùng key ở hai subtree. Tạo một owner/unique keys hoặc bỏ GlobalKey.

**Checkbox nhảy:** index/no key/State local duplicate. Stable ValueKey + source owner.

**Concurrent modification:** mutate list khi iterate. Immutable new list/removeWhere outside iteration.

**Controller used after dispose:** callback/timer giữ controller. Cancel upstream trước dispose và không sử dụng sau.

**State không cập nhật:** mutation ngoài setState/notifier hoặc source reference same và listener không biết. Emit new snapshot đúng owner.

**Rebuild loop:** setState/effect trong build/didChange không guard. Tách side effect và compare dependency.

## 22. Kiểm thử state và lifecycle

Widget tests cần:

- initial/empty;
- tap toggle theo id;
- filter khiến item chuyển;
- reorder/delete giữ identity;
- undo exact item;
- double actions;
- async loading/success/error;
- future complete sau page removed;
- controller/subscription cleanup behavior;
- text scale/list long.

Completer test dispose:

```dart
final completer = Completer<List<TaskItem>>();
await tester.pumpWidget(appWithLoader(() => completer.future));
await tester.pumpWidget(const SizedBox());
completer.complete(tasks);
await tester.pump();
expect(tester.takeException(), isNull);
```

Identity test dùng ValueKey ids, reorder rồi tap. Không chỉ find text vì duplicate titles. Test state transitions bằng controller unit tests nếu tách.

## 23. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. Widget config mới gắn vào Element/State cũ theo type+key.
2. Lifecycle timeline init→build→update→dispose với subscribe/unsubscribe.
3. Source vs derived state graph.
4. List delete không key: State dịch vị trí; có key: State theo id.
5. Async future vượt qua dispose và cancellation/mounted guard.

Câu hỏi:

1. StatefulWidget có mutable không? Widget config bất biến; State mutable.
2. setState làm gì? Chạy mutation sync, đánh dấu element dirty/schedule rebuild.
3. Có await trong setState? Không; await ngoài rồi mounted + setState.
4. didUpdateWidget dùng khi nào? Parent cung cấp config/dependency mới cho same state.
5. Derived state có nên lưu? Thường không; tính từ source để tránh lệch.
6. Key unique phạm vi nào? Giữa siblings trong matching scope; GlobalKey toàn tree.
7. Vì sao index key sai? Index là vị trí thay đổi, không identity domain.
8. Mounted có cancel request? Không.
9. Ai dispose controller? Owner/tạo resource theo contract.
10. Khi nâng state lên? Nhiều consumers/lifecycle/logic yêu cầu common owner.

## 24. Bài tập bốn mức và kết nối Lab 11

### Mức 1 — Nhận biết

Sắp xếp lifecycle callbacks; chọn loại key cho 12 tình huống; phân loại source/derived/resource state.

### Mức 2 — Vận dụng

Xây favorite list toggle/filter/delete+undo với ValueKey và widget tests.

### Mức 3 — Phân tích

Chẩn đoán app có state duplicate, index callbacks, future race và listener leak. Vẽ owner/lifecycle rồi refactor.

### Mức 4 — Sáng tạo

Thiết kế optimistic task list với persistence/network failure, rollback, undo stack, latest refresh và pagination. Viết sealed states, transition table và 20 tests.

### Kết nối Lab 11

Lab 11 xây danh sách động hoàn chỉnh. Trước code, ghi source state và mọi derived value; cạnh mỗi controller/timer/subscription ghi owner/dispose. Khi test delete/reorder, luôn tìm theo stable id để chứng minh identity đúng.
