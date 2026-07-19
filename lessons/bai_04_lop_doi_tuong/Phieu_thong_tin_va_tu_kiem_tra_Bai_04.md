# Phiếu bắt buộc Bài 04 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 150 phút lý thuyết, 30 phút tự kiểm tra; Lab 04 khoảng 180 phút.
- Tiên quyết: biến, hàm, null safety, List/Map căn bản và unit test nhập môn.
- Công cụ: Dart SDK 3.x, IDE có Dart extension, terminal; package `test` cho lab.
- Sản phẩm: mô hình `Book`/`Library`, state machine mượn–trả và bộ test invariant.
- Vị trí: mở đầu chuỗi mô hình hóa; dùng hàm Bài 03, chuẩn bị abstraction Bài 05 và collection Bài 06.
- Chuẩn đầu ra đo được: tạo object không thể invalid; giải thích reference/final/privacy; kiểm thử mọi transition.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** `final Book book` làm mọi field của Book bất biến. **Sai.** Final khóa việc gán lại reference; mutable members vẫn đổi qua API.
2. **Lựa chọn:** Nơi tốt nhất để từ chối title trắng là A `main`, B constructor/domain validator, C `toString`, D test. **B.** Constructor bảo đảm không object invalid nào thoát ra.
3. **Dự đoán:** `final a=Book(...); final b=a; b.rename('Mới'); print(a.title);` in gì? **“Mới”**, vì hai reference cùng object.
4. **Tìm lỗi:** `set title(String v) => title = v;`. **Đệ quy setter**; validate rồi gán `_title`.
5. **Giải thích bằng lời:** Vì sao `borrow()` không nên toggle? **Tên method có transition một chiều và precondition; lần gọi thứ hai phải từ chối, không thực hiện hành vi trả.**
6. **Tình huống:** Giới hạn mỗi sinh viên mượn ba sách đặt trong Book hay đâu? **Không trong một Book**; policy/service/aggregate nhìn được các loans của member sở hữu rule liên thực thể.

## Checklist và kết nối

Người học đạt khi vẽ được object/reference diagram, ghi ít nhất ba invariant, dùng public API không tạo state sai và test constructor + success + rejected transitions. Vấn đề còn lại: nhiều loại thanh toán/sách có hành vi khác nhau nhưng caller cần cùng hợp đồng—động lực sang Bài 05.
