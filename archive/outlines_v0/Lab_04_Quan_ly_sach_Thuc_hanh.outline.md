# LAB 04 – XÂY TRÌNH QUẢN LÝ SÁCH

## Bối cảnh và thiết kế

Tủ sách khoa cần biết mã, tên, tác giả và trạng thái mượn. Model `Book` chịu trách
nhiệm giữ trạng thái hợp lệ; chương trình demo tạo/mượn/trả/in. Không cần UI.

## Các bước

1. Tạo class và constructor required; checkpoint: in field đúng.
2. Đặt `_isBorrowed`, getter và `borrow()` trả bool; không cho mượn hai lần.
3. Thêm `giveBack`, named constructor `Book.reference`, `toString`.
4. Tạo List<Book>, tìm theo id; dùng id thay vì so object nội dung.
5. Test trạng thái đầu, mượn hai lần, trả rồi mượn; format/analyze/test.

Lỗi cố ý: khai báo field `late` nhưng không gán; quan sát `LateInitializationError`,
sau đó chuyển trách nhiệm sang constructor.

## Mở rộng và rubric

Thêm borrower/date, validation tiêu đề, lớp Library quản lý collection, JSON ở mức
thử nghiệm, object bất biến. Nộp sơ đồ lớp/object, mã và test. Không cộng điểm cho
setter công khai làm object nhận trạng thái sai.
