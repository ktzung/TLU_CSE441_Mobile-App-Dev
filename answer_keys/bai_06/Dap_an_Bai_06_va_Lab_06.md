# Đáp án và gợi ý Bài/Lab 06 — Generic và Collection

## Đáp án trọng tâm

Generic chuyển sai kiểu từ runtime về analyzer và giữ quan hệ input/output. List biểu diễn sequence có thứ tự/duplicate; Set uniqueness/membership; Map key lookup. `where/map` thường lazy và chạy khi iterate; `toList` materialize. `reduce` lỗi trên empty, `fold` có seed. `final List` vẫn mutable. Unmodifiable outer collection không làm nested values immutable. Cast JSON không chuyển Map thành model.

## Khung bài tập

Mức 1 phải nêu contract chứ không chỉ hiệu năng khi chọn collection. Mức 2 Stack<T> dùng private list, `push`, nullable `pop/peek`, unmodifiable snapshot; tests empty/LIFO/type. Mức 3 sửa list scan tùy requirement, normalize tags, copy trước sort, fold empty, stable tie-break. Mức 4 index id bằng Map, tag→Set<ID>, due sorted/index; mọi update/remove giữ indexes nhất quán và có property test.

## Lời giải Lab 06

`TaskId` value object/extension type validated. `StudyTask` immutable, tags normalized trim+lowercase+Set.unmodifiable, `copyWith`. `Identifiable<ID>` và `Repository<T extends Identifiable<ID>, ID>`; implementation Map<ID,T>, duplicate add false, update missing false, unmodifiable getAll.

TaskQueryService filter pending/overdue(clock injected)/tag/search; sorted copy by due, priority, id. Group map có keys theo contract và nested unmodifiable lists. Summary named record `(total, completed, overdue)`; empty returns zeros.

Tests bắt buộc: title/tags, duplicate id, update/remove missing, getter mutation, overdue excludes completed, stable sort ties, nested immutable, copyWith source unchanged, search case-insensitive, empty summary.

## Lời giải thay thế

List-backed repository chấp nhận nếu uniqueness/lookups đúng và trade-off nêu rõ; Map khuyến nghị. Repository trả Iterable được nếu laziness/ownership rõ và không rò mutable view. Class TaskId cần override `==/hashCode`; extension type option theo SDK.

## Lỗi cần phản hồi

- `dynamic`/cast ở caller: generic contract chưa đạt.
- `sort(_tasks)`: phá source/order.
- tags Set trước normalize: duplicates semantic.
- Map value lists còn mutable: shallow immutability.
- `DateTime.now()` trong query/test: nondeterministic.
- mutable key/hash fields: lookup có thể hỏng.

## Checklist đáp án

Source/analyzer/tests, type diagram, collection decision table, complexity note, 14 ca test, deterministic demo output, nhật ký 3 lỗi và hai extensions có invariant tests.
