# Đáp án và gợi ý Bài/Lab 11 — State, lifecycle và keys

## Đáp án trọng tâm

StatefulWidget vẫn immutable; State do Element giữ. `setState` chạy mutation đồng bộ và schedule rebuild, không chờ async. `didUpdateWidget` xử lý config/dependency mới cho cùng State. Derived state thường tính từ source. ValueKey domain id giữ identity; index là vị trí nên sai khi reorder/delete. Mounted chỉ guard UI mutation, không hủy operation. Owner tạo controller/subscription/timer thì dispose/cancel.

## Khung bài tập

Mức 1 phân loại source/derived/resource state và lifecycle. Mức 2 favorite list dùng source items+filter, ValueKey id, immutable update/delete/undo. Mức 3 sửa duplicate lists, callback index, async races/listener leak. Mức 4 optimistic list phải có rollback, queue/generation, undo/pagination state diagram.

## Lời giải Lab 11

Page copy `initialTasks` trong initState. Source `_tasks`, `_filter`, `_sort`; visible getter filters and sorts a copy. ListView.builder với `ValueKey(task.id)`. TaskTile stateless nhận callbacks. Toggle reconstructs list by id; never visible index.

Delete finds source index, stores item/index, removes copy, SnackBar undo with clamp/duplicate guard. Policy consecutive deletes explicitly latest-only or undo stack extension. Add checks id unique. Empty source khác filter-empty.

ScrollController/resource disposed. Async loader uses Completer tests, mounted/generation/cancel as appropriate. Tests cover key after reorder, toggle under filter, delete/undo sorted view, parent list unchanged and completion after dispose.

## Lời giải thay thế

Mutable private list acceptable if parent not aliased and every mutation in owner, nhưng immutable snapshots dễ chứng minh hơn. ValueNotifier/ChangeNotifier extension accepted if source stays single. Dismissible allowed with stable key and undo policy.

## Lỗi cần phản hồi

- mutable field trong StatefulWidget;
- visible list saved separately;
- callback/index identity;
- UniqueKey in build;
- async setState callback;
- controller/listener leak;
- mounted used instead of race policy;
- keepalive all items without measurement.

## Checklist đáp án

State/lifecycle diagrams, source-derived table, 14 tests, key identity evidence, delete/undo policy, resource ownership table, analyzer, video/ảnh và hai extensions.
