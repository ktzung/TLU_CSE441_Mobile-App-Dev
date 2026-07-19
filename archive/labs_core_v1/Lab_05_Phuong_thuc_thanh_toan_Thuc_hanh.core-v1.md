# LAB 05 – XÂY HỆ THỐNG PHƯƠNG THỨC THANH TOÁN

## 1. BỐI CẢNH, MỤC TIÊU VÀ MẪU

Quầy câu lạc bộ thu phí bằng cash, student card và bank transfer. Checkout chỉ biết
PaymentMethod; từng implementation validate và trả PaymentResult. Bạn sẽ chứng minh
đa hình, bảo vệ balance và refactor một thiết kế inheritance sai.

```text
Tiền mặt: thành công 30000
Thẻ: thành công; còn 20000
Thẻ lần 2: thất bại; số dư vẫn 20000
```

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Tạo console-full `payment_demo`; `lib/payment.dart`, `bin/payment_demo.dart`,
`test/payment_test.dart`. Sơ đồ: PaymentMethod interface; Cash/Card/Bank implements;
Card has-a balance/account; checkout nhận interface, trả result.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – Result và hợp đồng

Tạo immutable PaymentResult với success/failure named constructors và interface
`PaymentResult pay(int amount)`. Test constructors. Điểm dừng: failure có message,
không dùng chuỗi magic để caller suy ra status.

### Bước 2 – CashPayment

Implement, từ chối `amount<=0`, thành công nếu dương. Viết `checkout(PaymentMethod,
int)` chỉ gọi pay. Lỗi cố ý: bỏ `@override` rồi viết `payment`; analyzer báo missing
implementation. Điểm dừng: checkout không kiểm tra `is CashPayment`.

### Bước 3 – StudentCardPayment

Private `_balance`, getter; constructor từ chối balance âm; pay số dương, kiểm tra
đủ rồi mới trừ. Test 50k→pay30k→20k; pay30k fail và vẫn20k. Không trừ trước validate.

### Bước 4 – BankTransfer

Nhận transactionCode/service giả; code rỗng failure. Thêm implementation nhưng không
sửa checkout. Đây là bằng chứng open extension, không chỉ “code chạy”.

### Bước 5 – Polymorphic list

Tạo `<PaymentMethod>[...]`, lặp và gọi checkout. Dự đoán từng runtime method. Không
cast để truy cập balance trong luồng chung; test balance riêng qua typed card variable.

### Bước 6 – Refactor composition

Quan sát thiết kế sai `StudentCardPayment extends Student`. Tạo StudentAccount chứa
balance và CardPayment giữ account. Viết test hai payment dùng cùng account nếu yêu
cầu nghiệp vụ, thảo luận shared state. Điểm dừng: payment không expose name/course vô nghĩa.

### Bước 7 – Kiểm tra

`dart format .`, `dart analyze`, `dart test`, `dart run`. So file tham chiếu
`bai_05_thanh_toan.dart` sau khi tự hoàn thành.

## 4. KIỂM THỬ

| Ca | Mong đợi |
|---|---|
| cash 0/-1 | failure |
| cash 30k | success |
| card initial âm | ArgumentError |
| card bằng balance | success, còn 0 |
| card vượt balance | failure, state giữ nguyên |
| bank code rỗng | failure |
| new implementation | checkout không sửa vẫn chạy |
| polymorphic list | mỗi object gọi đúng override |

## 5. LỖI VÀ DEBUG

Missing concrete implementation: chữ ký sai/thiếu; balance âm sau failure: thứ tự
mutation sai; checkout if theo subtype: hợp đồng thiếu/không dùng polymorphism; super
constructor error: truyền required argument; test phụ thuộc static state: loại global.

## 6. BÀI TẬP MỞ RỘNG

FeePolicy composition; Refundable interface; transaction id; fake async gateway;
contract test chạy cùng kỳ vọng cho mọi method; mixin logging rồi phân tích hạn chế;
notification channels vận dụng bối cảnh mới.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | Sạch | Contract tests rõ |
| Implementations | 25 | 3 loại đúng | State/ca biên đầy đủ |
| Polymorphism | 20 | Checkout phụ thuộc interface | Thêm loại không sửa caller |
| Invariant/lỗi | 15 | Amount/balance/code đúng | Failure không đổi state |
| Thiết kế | 15 | is-a/has-a hợp lý | Composition/policy có lý do |
| Style/giải thích | 5 | Tên/format | Diagram/dispatch rõ |
| Mở rộng | 5 | Một mở rộng | Có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Nộp lib/bin/test, class diagram, output success/failure và giải thích 150 từ về
composition. Abstract base hoặc pure interface đều đúng nếu trade-off rõ. Tự trả
lời: checkout có biết subtype không, failure có giữ state không, thêm loại cần sửa
bao nhiêu file, và vì sao Payment không phải Student. Chưa trả lời được thì sửa trước Bài 06.
