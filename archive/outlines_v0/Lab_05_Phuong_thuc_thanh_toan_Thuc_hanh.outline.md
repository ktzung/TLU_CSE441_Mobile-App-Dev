# LAB 05 – XÂY HỆ THỐNG PHƯƠNG THỨC THANH TOÁN

## Yêu cầu

Quầy dịch vụ nhận tiền mặt, thẻ sinh viên và chuyển khoản. Mỗi cách triển khai
`PaymentMethod.pay`; checkout chỉ phụ thuộc hợp đồng. Số tiền phải dương và thẻ
không được âm số dư.

## Các bước

1. Tạo `abstract interface class PaymentMethod`.
2. Implement CashPayment; checkpoint: checkout in biên nhận.
3. Implement StudentCardPayment có balance và lỗi không đủ tiền.
4. Thêm BankTransferPayment, truyền List<PaymentMethod> để chứng minh đa hình.
5. Viết test từng implementation và checkout; format/analyze.

Lỗi thiết kế cố ý: tạo `StudentCardPayment extends Student`; giải thích quan hệ sai
và refactor thành composition. So sánh abstract class nếu cần mã dùng chung.

## Mở rộng/nộp

Phí giao dịch, hoàn tiền, fake gateway async, mixin log, receipt record. Nộp sơ đồ
quan hệ, mã/test và đoạn 150 từ giải thích khi nào composition tốt hơn inheritance.
