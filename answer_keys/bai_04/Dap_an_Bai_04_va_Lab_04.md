# Đáp án và gợi ý Bài/Lab 04 — Lớp và đối tượng

## Đáp án câu hỏi trọng tâm

1. Class là mô tả kiểu/hợp đồng; object là instance có state cụ thể. Hai biến có thể cùng giữ reference tới một object.
2. `final Book book` chỉ ngăn gán reference khác; `book.rename(...)` vẫn hợp lệ nếu object mutable.
3. Constructor validate để object không tồn tại nửa hợp lệ. Việc caller nhớ validate sau là contract yếu.
4. Tên `_member` private theo library Dart, không phải tuyệt đối theo class.
5. `borrow` không nên toggle: available→borrowed là hành vi; gọi lại phải bị từ chối chứ không tự return.
6. Equality theo id phù hợp entity nếu id ổn định; override `==` phải nhất quán `hashCode`.

## Khung lời giải bài tập bốn mức

### Mức 1

Với aliasing, output sau `alias.title = ...` phải thấy qua biến gốc vì cùng reference. Invariant StudentProfile mẫu: id không rỗng/không đổi; fullName sau trim không rỗng; credits không âm; GPA nằm trong miền công bố.

### Mức 2 — BankAccount

Thiết kế tối thiểu: accountNumber final, `_balance` private, getter read-only; deposit yêu cầu amount > 0; withdraw yêu cầu amount > 0 và không vượt balance. Từ chối nghiệp vụ có thể trả typed result; input lập trình sai có thể ArgumentError. Test 0/âm, đúng số dư, vượt một đơn vị và chuỗi deposit→withdraw.

### Mức 3

Ba public setters start/end/status cho phép end trước start và completed không end. Sửa bằng constructor tạo active state, `complete(end)` validate end≥start và state transition; không expose status setter. Vẽ active→completed, cancel riêng.

### Mức 4

`Book` sở hữu borrowability/state; `Member` sở hữu identity/active status; `LoanPolicy` kiểm giới hạn nhiều loans; service/aggregate điều phối nhiều entities. Không đặt giới hạn tổng số sách vào một Book.

## Lời giải tham khảo Lab 04

`Book` dùng constructor chung/private, `Book.regular` và `Book.reference`; `_isBorrowed` chỉ đổi qua `borrow/giveBack`; `rename` dùng cùng validator. `Library` dùng `Map<String, Book>` để giữ id duy nhất và trả unmodifiable list.

Các assertion bắt buộc: title trắng ném; borrow lần 1 true/lần 2 false và state vẫn borrowed; reference borrow false; rename trắng giữ title cũ; add duplicate false/size không đổi; getter collection không sửa được.

Không chấp nhận lời giải cho `main` gán trạng thái trực tiếp hoặc `Library.books` trả mutable map/list. Setter title có validation được chấp nhận nếu giải thích; method `rename` rõ ngôn ngữ miền hơn.

## Gợi ý mở rộng

Due date/borrower chỉ tồn tại khi loan active nên một `Loan` entity có thể tốt hơn nhét nullable fields vào Book. Equality theo id phải test Set. JSON round-trip dùng mapper riêng, không `toString`. Result sealed giúp trả `alreadyBorrowed`, `referenceOnly`, `success` thay bool.

## Lỗi cần phản hồi khi chấm

- `late` để né constructor: yêu cầu giải thích đường đọc trước gán.
- public list/state: chỉ ra invariant có thể bypass.
- toggle borrow: đưa counterexample gọi hai lần.
- equality dùng mutable title: minh họa Set lookup hỏng sau rename.
- test dùng chung fixture: yêu cầu test độc lập.

## Checklist đáp án nộp

Source phải format/analyze/test; sơ đồ lớp/state; bảng 10 ca test; output console; nhật ký ít nhất hai lỗi; giải thích final reference, privacy, invariant owner và mutable/immutable trade-off.
