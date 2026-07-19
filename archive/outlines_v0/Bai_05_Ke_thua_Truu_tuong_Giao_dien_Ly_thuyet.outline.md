# BÀI 05 – KẾ THỪA, LỚP TRỪU TƯỢNG VÀ GIAO DIỆN

## 1. Vấn đề và mục tiêu

2 giờ; cần Bài 04. Tiền mặt và thẻ sinh viên đều “thanh toán” nhưng quy trình khác.
Ta cần gọi cùng một hợp đồng mà không viết `if` theo từng loại. Bạn sẽ dùng
`extends`, `super`, override, abstract/interface, polymorphism, mixin có chọn lọc
và quyết định inheritance hay composition.

## 2. Trực giác và cú pháp

```dart
abstract interface class PaymentMethod { String pay(int amount); }
class CashPayment implements PaymentMethod {
  @override
  String pay(int amount) => 'Đã thu $amount đồng';
}
void checkout(PaymentMethod method, int amount) => print(method.pay(amount));
```

Interface là hợp đồng; class triển khai tự cung cấp hành vi. `extends` tái sử dụng
implementation và biểu diễn quan hệ “là một”; `implements` nhận hợp đồng; composition
biểu diễn “có một”. Đa hình xảy ra khi `checkout` nhận kiểu chung và runtime gọi
đúng `pay` của object thật.

## 3. So sánh và nguyên tắc

Ưu tiên composition khi hành vi có thể thay đổi độc lập. Dùng inheritance khi quan
hệ “là một” bền và lớp con thực sự thay thế lớp cha. Abstract class có thể chứa
mã dùng chung; interface class nhấn mạnh hợp đồng. Mixin chia sẻ năng lực ngang
như `Loggable`, nhưng không nên che giấu phụ thuộc.

## 4. Lỗi, kiểm tra và bài tập

Quên `@override` không luôn gây lỗi nhưng dễ viết sai chữ ký. Gọi `super` sai làm
constructor cha chưa đủ dữ liệu. Thiết kế sai: `StudentCardPayment extends Student`
—phương thức thanh toán không phải là sinh viên.

- Giải thích vì sao `checkout` không cần biết loại thật.
- Thêm `BankTransferPayment` và ca số tiền âm.
- Refactor hệ thống `if(type == ...)` thành polymorphism.
- So sánh một lời giải composition vẫn đúng.

## 5. Sản phẩm và kết nối

Chạy `bin/bai_05_thanh_toan.dart`. Một phương thức thanh toán là chưa đủ; ứng dụng
cần tập hợp, lọc và tra cứu nhiều object ở Bài 06.

## 6. Hình đề xuất

Sơ đồ hợp đồng `PaymentMethod` ở trên, ba implementation dưới, `checkout` trỏ vào
hợp đồng; không dùng mũi tên ngụ ý implementation thừa kế dữ liệu nếu không có.
