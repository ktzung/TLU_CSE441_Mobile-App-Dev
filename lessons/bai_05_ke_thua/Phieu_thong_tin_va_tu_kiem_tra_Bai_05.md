# Phiếu bắt buộc Bài 05 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 150 phút lý thuyết, 30 phút thảo luận; Lab 05 khoảng 180 phút.
- Tiên quyết: class/object, constructor, privacy, method/result và tests từ Bài 04.
- Công cụ: Dart SDK 3.x, analyzer, package `test`.
- Sản phẩm: PaymentMethod contract, Cash/Wallet/Card implementations, sealed result và CheckoutService đa hình.
- Vị trí: mở rộng một model thành nhiều hành vi thay thế được; chuẩn bị generic repository ở Bài 06.
- Chuẩn đầu ra: phân biệt extends/implements/mixin/composition; chứng minh substitutability bằng contract tests.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** `implements` kế thừa body concrete của class. **Sai.** Nó nhận interface contract và phải cài members.
2. **Lựa chọn:** FeePolicy thay đổi độc lập nên A subclass sâu, B composition, C dynamic, D global. **B**, vì Card “có” policy và có thể inject/test/thay.
3. **Dự đoán:** biến `PaymentMethod m=CardPayment()` gọi `m.calculateFee`. Body nào chạy? **Override CardPayment**, sau compile-time member check.
4. **Tìm lỗi:** subtype `pay` ném `UnimplementedError` cho amount hợp lệ. **Vi phạm contract/Liskov hoặc interface quá rộng**; cài typed result/tách capability.
5. **Giải thích:** Sealed result khác interface mở? **Sealed đóng direct variants trong library để switch exhaustive; interface cho bên ngoài thêm implementations.**
6. **Tình huống:** Thẻ vượt hạn mức có vi phạm Liskov? **Không nếu contract cho PaymentFailure**; có nếu ném lỗi bất ngờ/siết precondition không công bố.

## Checklist và kết nối

Đạt khi thêm BankTransfer mà Checkout không sửa, mọi implementation chạy contract tests và không type-check subtype. Câu hỏi mới: cùng CRUD/lookup phải dùng lại cho nhiều entity mà vẫn giữ kiểu id—dẫn tới generic và collection ở Bài 06.
