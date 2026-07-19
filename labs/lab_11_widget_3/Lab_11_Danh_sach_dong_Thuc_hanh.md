# Lab 11 — Xây danh sách công việc động và quản lý state cục bộ

## 1. Bối cảnh và sản phẩm

Dashboard hiện chỉ đọc dữ liệu demo. Sinh viên cần tương tác trực tiếp với danh sách công việc: đánh dấu hoàn tất, xóa có hoàn tác, lọc và sắp xếp. Khi list thay đổi, Flutter phải giữ đúng identity của từng item; state không được sửa ngoài `setState`; controller/timer phải được giải phóng.

Bạn sẽ xây `TaskListPage` dùng state cục bộ có chủ ý. Lab tập trung vòng đời `StatefulWidget`, immutable update, keys, lazy list, callback hướng lên, derived state và widget tests. State management package chưa cần thiết; mục tiêu là hiểu cơ chế nền trước khi dùng giải pháp lớn.

Bàn giao:

- model công việc bất biến;
- page có add demo, toggle, delete + undo, filter và sort;
- item component stateless nhận callback;
- stable keys và semantics;
- empty state, snackbar và lifecycle cleanup;
- test cho state transitions, identity và tương tác nhanh.

## 2. Mục tiêu và quality gate

Sau lab, người học phải giải thích khác biệt `Widget`/`State`; biết `initState`, `didUpdateWidget`, `dispose`; dùng `setState` chỉ bao quanh mutation đồng bộ; tạo list mới thay vì sửa dữ liệu chia sẻ; chọn `ValueKey` theo identity; phân biệt source state với derived state; và test tương tác bằng pump/tap/drag.

Chuẩn tối thiểu:

- không dùng index làm identity cho item có reorder/delete;
- toggle/delete cập nhật đúng task dù filter/sort;
- không lưu bản filtered list như nguồn dữ liệu thứ hai;
- delete có undo chính xác;
- list dài dùng builder;
- controller/timer/subscription được dispose;
- analyzer/tests xanh, không `setState after dispose`.

## 3. Mô hình state và luồng dữ liệu

Model:

```dart
@immutable
class TaskItem {
  const TaskItem({
    required this.id,
    required this.title,
    required this.dueDate,
    this.isCompleted = false,
  });

  final String id;
  final String title;
  final DateTime dueDate;
  final bool isCompleted;

  TaskItem copyWith({bool? isCompleted}) => TaskItem(
    id: id,
    title: title,
    dueDate: dueDate,
    isCompleted: isCompleted ?? this.isCompleted,
  );
}
```

Source state: `_tasks`, `_filter`, `_sortOrder`. Derived state: getter tính visible tasks từ ba nguồn. Không lưu `_visibleTasks` rồi cố đồng bộ bằng tay.

```text
User tap → callback item(id) → page setState → _tasks mới
                                   ↓
build → derive filter/sort → ListView.builder → TaskTile
```

Item stateless không sở hữu một bản `isCompleted` riêng. Single source of truth nằm ở page cho phạm vi lab.

## 4. Checkpoint 1 — StatefulWidget và dữ liệu khởi tạo

`TaskListPage` nhận `initialTasks` qua constructor. Trong `initState`, copy thành list riêng:

```dart
late List<TaskItem> _tasks;

@override
void initState() {
  super.initState();
  _tasks = List.of(widget.initialTasks);
}
```

Vì sao copy? Page được quyền quản lý state nội bộ mà không sửa list do parent sở hữu. Nếu parent thay `initialTasks` khi widget cùng key còn sống, quyết định contract: bỏ qua sau lần đầu hay đồng bộ trong `didUpdateWidget`. Lab mặc định initial-only; README ghi rõ.

Test fixture đầu vào không bị thay sau toggle/delete. Test page rỗng hiển thị empty state. Điểm dừng: không mutate `widget.initialTasks` và không gọi `setState` trong `initState`.

## 5. Checkpoint 2 — Derived filter và sort thuần

Tạo enum:

```dart
enum TaskFilter { all, pending, completed }
enum TaskSort { dueDate, title }
```

Getter:

```dart
List<TaskItem> get _visibleTasks {
  final filtered = _tasks.where((task) => switch (_filter) {
    TaskFilter.all => true,
    TaskFilter.pending => !task.isCompleted,
    TaskFilter.completed => task.isCompleted,
  }).toList();

  filtered.sort(switch (_sortOrder) {
    TaskSort.dueDate => (a, b) => a.dueDate.compareTo(b.dueDate),
    TaskSort.title => (a, b) => a.title.compareTo(b.title),
  });
  return filtered;
}
```

Sort trên list vừa materialize, không `_tasks`, để source order không đổi. Thêm tie-break theo id nếu cần kết quả ổn định.

Filter controls dùng segmented button/chips/dropdown. Callback chỉ `setState(() => _filter = value)`. Test chuyển pending/completed và số item đúng.

Điểm dừng: sau toggle, item tự chuyển giữa filtered views mà không cần sửa `_visibleTasks`.

## 6. Checkpoint 3 — Lazy list và stable key

Dùng:

```dart
ListView.builder(
  key: const PageStorageKey('task-list'),
  itemCount: visibleTasks.length,
  itemBuilder: (context, index) {
    final task = visibleTasks[index];
    return TaskTile(
      key: ValueKey(task.id),
      task: task,
      onChanged: () => _toggle(task.id),
      onDelete: () => _delete(task.id),
    );
  },
)
```

`ValueKey(task.id)` nói với framework identity logic khi thứ tự đổi. Index chỉ là vị trí hiện tại, không phải identity. Không dùng `UniqueKey` vì key mới mỗi build làm Flutter bỏ element cũ; không dùng title nếu title có thể trùng/đổi.

Tạo test có ba task, thay sort hoặc xóa task đầu, rồi tương tác với task theo id/key. Kết quả phải đúng task. Nếu item chứa state cục bộ như animation/controller, key càng quan trọng.

Điểm dừng: `find.byKey(ValueKey('T02'))` vẫn trỏ task T02 sau reorder.

## 7. Checkpoint 4 — Toggle bằng immutable update

Không tìm theo visible index. Tìm source theo id:

```dart
void _toggle(String id) {
  setState(() {
    _tasks = [
      for (final task in _tasks)
        if (task.id == id)
          task.copyWith(isCompleted: !task.isCompleted)
        else
          task,
    ];
  });
}
```

`setState` callback phải đồng bộ; không khai báo `async`. Nếu cần await repository, await trước/sau rồi kiểm tra mounted và gọi setState cho phần state phù hợp.

TaskTile dùng `CheckboxListTile` hoặc Row accessible; title completed có style line-through nhưng không chỉ dùng màu để truyền trạng thái. Semantics/checkbox đã biểu diễn checked.

Test tap checkbox T02, kiểm tra checkbox checked và model presentation; trong pending filter, item biến mất. Tap nhanh hai lần phải về state ban đầu, không tạo duplicate.

Điểm dừng: input list từ parent không đổi; chỉ object target được thay.

## 8. Checkpoint 5 — Delete và undo chính xác

Khi xóa, lưu cả task và source index để hoàn tác:

```dart
void _delete(String id) {
  final index = _tasks.indexWhere((task) => task.id == id);
  if (index < 0) return;
  final removed = _tasks[index];

  setState(() {
    _tasks = List.of(_tasks)..removeAt(index);
  });

  ScaffoldMessenger.of(context)
    ..hideCurrentSnackBar()
    ..showSnackBar(
      SnackBar(
        content: Text('Đã xóa ${removed.title}'),
        action: SnackBarAction(
          label: 'Hoàn tác',
          onPressed: () => _restore(removed, index),
        ),
      ),
    );
}
```

`_restore` phải xử lý index lớn hơn length hiện tại bằng clamp. Trước khi insert, kiểm tra id chưa tồn tại để tránh duplicate nếu một luồng khác đã phục hồi/thêm.

Nếu xóa liên tiếp, policy của lab là SnackBar mới thay cái cũ, nghĩa chỉ thao tác gần nhất có thể undo. Ghi rõ. Mở rộng có thể dùng undo stack.

Test delete trong filtered/sorted view nhưng khôi phục đúng vị trí source; delete cuối; undo; hai delete liên tiếp theo policy.

Điểm dừng: không dùng visible index để remove source.

## 9. Checkpoint 6 — Thêm task và validation nhẹ

Nút floating action có thể thêm fixture kế tiếp hoặc mở dialog đơn giản. Form đầy đủ ở Bài 12. Yêu cầu: id duy nhất, title không trắng, dialog controller được dispose nếu controller thuộc State/dialog owner.

Cách an toàn cho lab: hàm `_add(TaskItem task)` nhận object hợp lệ từ dialog/helper:

```dart
void _add(TaskItem task) {
  if (_tasks.any((item) => item.id == task.id)) {
    _showMessage('Mã công việc đã tồn tại.');
    return;
  }
  setState(() => _tasks = [..._tasks, task]);
}
```

Không gọi setState nếu bị từ chối. Test add khi filter completed: task pending mới không hiện nhưng count/source thay đổi; chuyển all mới thấy. UI nên thông báo để người dùng không tưởng add thất bại.

Điểm dừng: add không phá sort/filter và không duplicate id.

## 10. Checkpoint 7 — Lifecycle và thao tác async giả lập

Thêm `ScrollController` chỉ khi cần (ví dụ nút về đầu) và dispose:

```dart
final _scrollController = ScrollController();

@override
void dispose() {
  _scrollController.dispose();
  super.dispose();
}
```

Nếu giả lập reload async:

```dart
Future<void> _reload() async {
  final tasks = await widget.loader();
  if (!mounted) return;
  setState(() => _tasks = List.of(tasks));
}
```

`mounted` chỉ ngăn setState sau dispose; nó không hủy request. Nếu loader có cancellation/subscription, dispose phải hủy. Không lạm dụng mounted để che ownership sai.

Test pump page, bắt đầu completer, remove widget khỏi tree, complete future; không được có exception. Kiểm tra controller dispose bằng test behavior, không truy cập private state.

Điểm dừng: không có timer/subscription/controller sống sau owner.

## 11. Empty state, animation và hiệu năng

Khi visible list rỗng, phân biệt:

- source rỗng: “Chưa có công việc” + nút tạo;
- filter rỗng: “Không có công việc phù hợp” + nút xóa bộ lọc.

Với list dài, `ListView.builder` tạo lazy. Tránh tính sort/filter quá nặng mỗi build; dữ liệu lab nhỏ nên getter đủ. Nếu lớn, memoization/state manager là bước sau. Không tối ưu sớm bằng cách tạo source state thứ hai dễ lệch.

Animation delete có thể dùng `Dismissible` với `ValueKey(id)`. Xác nhận dismiss direction, background semantics và policy undo. Widget test drag rồi pump animation duration.

Điểm dừng: 1.000 fixture vẫn cuộn được; chỉ item trong viewport được build (có thể đếm bằng debug/test helper).

## 12. Ma trận kiểm thử bắt buộc

| Mã | Thao tác | Mong đợi |
|---|---|---|
| T01 | initial empty | source-empty state |
| T02 | filter không có kết quả | filter-empty state |
| T03 | toggle theo id | đúng task đổi state |
| T04 | toggle trong pending | item biến mất |
| T05 | sort/reorder | key vẫn gắn đúng id |
| T06 | delete từ filtered view | source xóa đúng item |
| T07 | undo | task/index hợp lệ được phục hồi |
| T08 | delete liên tiếp | đúng policy Snackbar |
| T09 | add id trùng | từ chối, list không đổi |
| T10 | add dưới filter | source đổi, view đúng filter |
| T11 | input parent | không bị mutate |
| T12 | loader complete sau dispose | không exception |
| T13 | list dài | lazy scroll và target tìm được |
| T14 | text scale lớn | tile không overflow |

Sử dụng keys theo id trong finder. Sau animation/SnackBar, chọn `pump` duration có chủ ý; tránh `pumpAndSettle` nếu có progress animation chạy vô hạn.

## 13. Lỗi thường gặp và chẩn đoán

**UI không cập nhật:** mutation ngoài setState hoặc setState không thay state liên quan. Gói mutation đồng bộ và kiểm tra source state.

**Toggle sai item sau sort:** callback giữ index cũ. Truyền id/Task thay index.

**Checkbox state “nhảy”:** key theo index/UniqueKey hoặc state nằm trong tile. Dùng ValueKey id và single source.

**Concurrent modification:** xóa list trong `forEach`. Tạo list mới hoặc tìm index rồi mutation một lần.

**setState after dispose:** future/subscription hoàn tất muộn. Hủy nguồn hoặc check mounted trước UI update.

**SnackBar undo phục hồi sai:** lưu visible index thay source index. Lưu identity + source index, clamp và kiểm tra duplicate.

**ListView unbounded height:** đặt trong Column không Expanded hoặc scroll lồng. Cấp bounded constraint/chọn scroll owner.

**Derived list lệch:** lưu `_filteredTasks` riêng. Tính từ `_tasks`, filter, sort.

Nhật ký ít nhất bốn lỗi, một lỗi identity/key và một lỗi lifecycle.

## 14. Thử thách mở rộng

Chọn tối thiểu hai:

1. undo stack nhiều thao tác;
2. optimistic update với repository giả và rollback khi lỗi;
3. animated/reorderable list giữ key;
4. multi-select và bulk complete;
5. search debounce có cleanup timer;
6. pagination/infinite scroll có guard request trùng;
7. tách state sang `ValueNotifier`/ChangeNotifier và so sánh;
8. restoration state sau process death.

Mỗi mở rộng có state diagram và tests cho race/failure, không chỉ happy path.

## 15. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Model bất biến và ownership đầu vào | 10 |
| Source/derived state rõ | 15 |
| Lazy list và stable keys | 15 |
| Toggle/filter/sort đúng identity | 15 |
| Delete/undo đúng các biên | 15 |
| Lifecycle và async safety | 10 |
| Empty/accessibility/layout | 5 |
| Widget tests đầy đủ | 10 |
| Analyzer/README/nhật ký | 3 |
| Hai mở rộng | 2 |
| **Tổng** | **100** |

Điểm liệt: dùng index làm identity dẫn đến sửa sai; mutate list của parent; hoặc còn lỗi setState after dispose.

## 16. Gợi ý đáp án, bảo vệ và nộp bài

StatefulWidget là phù hợp cho state cục bộ của một page. Không bắt buộc package state management. Có thể dùng `Dismissible` hoặc icon delete; undo policy phải rõ. Có thể giữ source order hoặc sort luôn khi add, miễn contract/test nhất quán.

Câu hỏi bảo vệ:

1. Vì sao State tách khỏi StatefulWidget?
2. Key giúp framework ghép element sau reorder ra sao?
3. Vì sao visible index không phải source identity?
4. State nào là nguồn, state nào suy ra?
5. `mounted` giải quyết và không giải quyết điều gì?

Nộp source/test, state diagram, video hoặc ảnh toggle-delete-undo, README và nhật ký.

Checklist:

- [ ] Copy initial list; không mutate dữ liệu parent.
- [ ] Visible list chỉ được derive.
- [ ] ValueKey dùng stable id.
- [ ] Toggle/delete tìm theo id.
- [ ] Undo xử lý index/duplicate và có policy liên tiếp.
- [ ] Empty source/filter phân biệt.
- [ ] Controller/subscription được dispose.
- [ ] Tests phủ identity, lifecycle, text/layout.
- [ ] Analyzer/test xanh; hai mở rộng có bằng chứng.

Lab hoàn thành khi mọi state transition vẫn đúng sau filter, sort, delete và async lifecycle—những tình huống mà demo “tap một checkbox” thường bỏ sót.
