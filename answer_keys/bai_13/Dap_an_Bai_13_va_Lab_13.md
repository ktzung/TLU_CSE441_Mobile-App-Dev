# Đáp án và gợi ý Bài/Lab 13 — Navigator và Routing

## Đáp án trọng tâm

`push<T>` trả Future<T?> hoàn tất khi route pop. Top-level tab là selection, không push liên tục. Truyền id giúp deep link/query source hiện tại; truyền object nhanh nhưng dễ stale. Unknown path khác resource id vắng. Delete detail nên pop typed result về list hiện hữu, không push list mới. Sau async gap phải kiểm `context.mounted`. Nested navigator giữ stack tab nhưng làm back/scope/deep-link phức tạp. Navigation result báo intent, không thay canonical data source.

## Khung bài tập

Mức 1 vẽ stack chính xác từng operation. Mức 2 list→detail→edit dùng TaskId, typed result, unknown id tests. Mức 3 sửa bottom push, duplicate data và delete push-list bằng shell/source/pop result. Mức 4 nested/web/auth/restoration phải có route state và cold deep-link policy.

## Lời giải Lab 13

AppShell dùng IndexedStack/selection cho Dashboard, Tasks, Profile. Detail và Form được push. Argument classes/route factory type-check; wrong args → error route. Detail query repository bằng id; id vắng → TaskNotFound.

Create form pop TaskCreated sau save; list refresh/highlight. Edit pop TaskUpdated; detail/list cùng shared source. Delete confirm và pop TaskDetailResult.deleted; list refresh/undo. Dirty form PopScope policy. Deep link parser tạo shell/tasks + detail/edit stack hoặc policy tương đương được ghi rõ.

Tests: tabs không tăng stack; T02 detail/back giữ list state; bad args/id; create cancel/success; edit sync; delete cancel/confirm; dirty back; valid/malformed cold link; async unmounted.

## Lời giải thay thế

Navigator imperative/named route/Router/go_router đều được nếu typed contracts, graph và tests đúng. Nested navigator không bắt buộc lõi. Object argument được phép cho immutable snapshot nếu stale policy rõ, nhưng deep link vẫn cần id.

## Lỗi cần phản hồi

- named arguments cast mù;
- bottom tab push;
- three page copies of task;
- delete rồi push list;
- context after await;
- wrong/root navigator confusion;
- deep link back thoát vì thiếu parent stack;
- auth redirect loop.

## Checklist đáp án

Route graph, stack table, route cards six attributes, source ownership, source/test, 14 flows, deep-link/back evidence, analyzer, nhật ký và hai extensions.
