---
marp: true
theme: default
paginate: true
header: 'Bài 05 – Kế thừa, Trừu tượng và Đa hình'
footer: 'Học phần Dart & Flutter cơ bản | Giảng viên: [Tên Giảng Viên]'
style: |
  section { font-size: 26px; }
  h1 { font-size: 48px; color: #02569B; }
  h2 { font-size: 38px; color: #0175C2; }
  h3 { font-size: 32px; color: #1565C0; }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  .highlight { background-color: #e3f2fd; padding: 10px; border-left: 5px solid #02569B; }
  code { font-size: 22px; }
---

# Bài 05: Kế thừa, Trừu tượng và Giao diện
**Tổ chức Hành vi và Nghệ thuật Đa hình (Polymorphism)**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Đã nắm vững Lớp (Class), Đối tượng (Object), Private fields và Phương thức (Bài 04).

**Sản phẩm đạt được:** 
- Xây dựng Hệ thống Thanh toán (Checkout) chấp nhận Tiền mặt, Thẻ, Ví điện tử mà không cần dùng chuỗi `if-else` khổng lồ. 
- Thiết kế hệ thống mở rộng, dễ dàng thêm Cổng thanh toán mới mà không cần sửa code cũ.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 1)

**Bối cảnh:**
- Căng tin trường ban đầu chỉ nhận Tiền mặt. Minh viết hàm `checkout(amount)` và mọi thứ ổn.
- Sau đó, Căng tin bổ sung Thanh toán bằng Thẻ, Ví Momo, Chuyển khoản ngân hàng.

**Thảm họa `if-else`:**
Hàm `checkout` của Minh phình to thành một mớ bòng bong: Kiểm tra loại thanh toán, tính phí quẹt thẻ, xác thực hạn mức, tạo biên nhận. 
Mỗi lần thêm Cổng thanh toán mới, Minh lại chọc vào hàm `checkout` để sửa. Có lần thêm tính năng Voucher, Minh lỡ tay làm nhánh Tiền mặt bị trừ phí 2 lần!

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 2)

**Giải pháp:**
- Điều khác biệt giữa Tiền mặt và Thẻ không phải là Dữ liệu, mà là **Hành vi** (Cách tính phí khác nhau).
- Nếu ta tạo ra một Hợp đồng chung tên là `pay(amount)`, hàm `checkout` chỉ việc hô to: "Tất cả thanh toán ngay!", và mỗi Phương thức sẽ **Tự biết cách xử lý** theo kiểu của nó.
- Khái niệm 1 Thông điệp chung - Nhiều cách chạy khác nhau gọi là **ĐA HÌNH (Polymorphism)**.

Bài học này sẽ hướng dẫn bạn dùng `extends`, `implements`, `mixin` để thiết kế Đa hình đúng chuẩn Kỹ sư.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Giải thích:** Lớp cha (Superclass), Lớp con (Subclass), Ghi đè (Override) và cơ chế Tra cứu hàm (Dynamic Dispatch).
- **Phân biệt:** Sự khác nhau sinh tử giữa `extends` (Kế thừa), `implements` (Tuân thủ Giao diện), và `with` (Mixin).
- **Áp dụng:** Nguyên tắc thay thế Liskov (Liskov Substitution Principle).
- **Thiết kế:** Thay thế các chuỗi `if(type)` dài loằng ngoằng bằng Đa hình và Pattern Matching với `sealed class`.
- **Nhận diện:** Kế thừa sai quan hệ (Ví dụ: Xe Hơi `extends` Động cơ).

---

## 4. BẢN ĐỒ QUYẾT ĐỊNH (Cheat Sheet)

Khi bạn có nhiều Đối tượng cần có chung Hành vi, chọn công cụ nào?

```text
Cần nhiều Đối tượng có cùng hành vi?
  ├─ 1. Chỉ cần bắt buộc Hợp đồng (Tên hàm) → Dùng Interface (`implements`)
  ├─ 2. Có chung Code ruột + Quy tắc lõi → Dùng Kế thừa (`extends` / `abstract class`)
  ├─ 3. Chèn một Kỹ năng phụ (Ví dụ: Biết bay) → Dùng Mixin (`with`)
  └─ 4. Cái này SỞ HỮU cái kia (Xe hơi CÓ Động cơ) → Dùng Biến chứa (Composition)
```
*Ghi chú: Lập trình viên hiện đại luôn ưu tiên số 1 và 4. Hạn chế lạm dụng số 2.*

---

## 5. KHÁM PHÁ KIẾN THỨC MỚI
### 5.1. Kế thừa (Inheritance) và Quan hệ "Is-a" (Là một)

Kế thừa (`extends`) tạo ra quan hệ Cha-Con. Con thừa hưởng toàn bộ Tài sản (Biến) và Kỹ năng (Hàm) của Cha.

```dart
class PaymentMethod {
  PaymentMethod(this.label);
  final String label; // Lớp Cha có nhãn
}

class CashPayment extends PaymentMethod {
  // Lớp Con gọi hàm tạo của Cha (super) để khởi tạo nhãn
  CashPayment() : super('Tiền mặt'); 
}
```
Lúc này, `CashPayment` CHÍNH LÀ MỘT (`is-a`) `PaymentMethod`.

---

### 5.2. Sự Nguy hiểm của Kế thừa (Inheritance)

<div class="highlight">

**CẢNH BÁO LẠM DỤNG KẾ THỪA:**
Nhiều bạn nghĩ rằng cứ muốn xài lại Code là dùng Kế thừa.
*Ví dụ Sai:* Bạn có Lớp `Engine` (Động cơ) chứa hàm `start()`. Bạn tạo lớp `Car extends Engine` (Xe hơi kế thừa Động cơ) để khỏi phải viết lại hàm `start()`.
*Tác hại:* Sai hoàn toàn logic! Xe hơi KHÔNG PHẢI LÀ Động cơ. Xe hơi CHỨA Động cơ. 
$\rightarrow$ Lạm dụng kế thừa sẽ tạo ra sự dính chặt (Coupling) cực kỳ tồi tệ, phá hỏng kiến trúc App!
</div>

---

### 5.3. Ghi đè (Override) và Cơ chế Gọi hàm

Lớp Con có quyền **Viết lại (Ghi đè)** Hành vi của Lớp Cha cho phù hợp với đặc thù của mình.

```dart
class PaymentMethod {
  const PaymentMethod(this.label);
  final String label;
  
  int calculateFee(int amount) => 0; // Mặc định không thu phí
}

class CardPayment extends PaymentMethod {
  const CardPayment() : super('Thẻ Tín dụng');

  @override // Từ khóa ghi đè
  int calculateFee(int amount) => (amount * 0.02).ceil(); // Thẻ thì thu phí 2%
}
```

---

### 5.4. Deep Dive: Dynamic Dispatch (Cơ chế V-Table)

Chuyện gì xảy ra nếu ta lưu một Cụm từ (Con) vào một Biến (Cha)?

```dart
// Biến kiểu Cha, nhưng Object thật là Con!
PaymentMethod method = const CardPayment();
print(method.calculateFee(100000)); // Nó in ra 0 hay 2000?
```

<div class="highlight">

**Kết quả: 2000.** Tại sao?
1. Lúc Compile (Gõ code): Máy thấy biến `method` là `PaymentMethod`, nó kiểm tra xem Cha có hàm `calculateFee` không. Có $\rightarrow$ Hợp lệ, không gạch đỏ.
2. Lúc Runtime (Chạy thật): Máy tính dùng **V-Table (Virtual Method Table)** để soi xem Cái ruột Object thực tế đang chứa là cái gì? À, nó là `CardPayment`. Máy sẽ bẻ lái, chạy thẳng vào hàm của Lớp Con!
</div>

---

### 5.5. Abstract Class (Lớp Trừu tượng)

Nếu Lớp Cha chỉ muốn Đặt ra Luật (Hợp đồng) mà KHÔNG BIẾT CÁCH TÍNH, hãy dùng `abstract`. Lớp Abstract không thể đẻ ra Object (Bản thiết kế nháp).

```dart
abstract class PaymentMethod {
  const PaymentMethod(this.label);
  final String label;

  // Khai báo tên hàm nhưng BỎ TRỐNG phần ruột (Chấm phẩy luôn)
  int calculateFee(int amount); 

  // Vẫn có thể viết hàm có ruột nếu là logic chung
  void validateAmount(int amount) {
    if (amount <= 0) throw ArgumentError('Phải lớn hơn 0');
  }
}
```
Khi kế thừa Lớp Abstract, Lớp Con **BẮT BUỘC** phải viết ruột cho hàm `calculateFee`, nếu không sẽ bị gạch đỏ báo lỗi Compile!

---

### 5.6. Giao diện (Interface): `implements`

Dart không có chữ `interface` giống Java. Mọi Class trong Dart đều có thể coi là Interface.
Khi bạn dùng chữ `implements`, bạn **TUYỆT ĐỐI KHÔNG ĐƯỢC NHẬN CÁI RUỘT** của Lớp Cha, bạn chỉ được nhận **CÁI VỎ (Danh sách hàm)** và tự viết lại từ đầu.

```dart
abstract interface class FeePolicy {
  int feeFor(int amount); // Chỉ có vỏ
}

class PercentageFee implements FeePolicy {
  // Phải tự viết lại toàn bộ ruột hàm
  @override
  int feeFor(int amount) => (amount * 0.02).ceil(); 
}
```
*Lợi ích:* Kế thừa (`extends`) chỉ cho 1 Cha, nhưng Giao diện (`implements`) cho phép nhận hàng chục Hợp đồng cùng lúc!

---

### 5.7. Mixin (`with`): Kỹ năng chắp vá

Làm sao để chia sẻ Code cho 2 Lớp hoàn toàn KHÔNG CÓ QUAN HỆ gì với nhau (Ví dụ: Xe Hơi và Con Chim đều có khả năng Phát ra Âm thanh)?

$\rightarrow$ Dùng **Mixin**. Nó giống như một Cục Kỹ Năng gắn kèm (Plugin).

```dart
mixin Logger {
  void log(String message) {
    print('Ghi log: $message');
  }
}

// Lớp Con sử dụng "with" để ghép Kỹ năng vào
class CardPayment extends PaymentMethod with Logger {
  void process() {
    log('Đang thanh toán bằng Thẻ'); // Xài ké hàm log của Mixin!
  }
}
```

---

### 5.8. Liskov Substitution Principle (LSP) - Nguyên tắc vàng

LSP (Chữ L trong S.O.L.I.D): **Một Lớp Con phải có thể thay thế hoàn toàn Lớp Cha mà không làm sập chương trình.**

```dart
abstract class PaymentMethod {
  // Lớp Cha hứa: Đưa tiền > 0 là tôi thanh toán được.
  PaymentResult pay(int amount); 
}
```

**Ví dụ Vi phạm LSP cực nặng:**
Lớp `CardPayment` kế thừa Lớp Cha, nhưng trong hàm `pay` nó lại viết: `if (amount < 100000) throw Exception('Dưới 100k quẹt thẻ lỗ vốn, nghỉ!');`
$\rightarrow$ Lớp Con lén lút **Siết chặt điều kiện** so với Lớp Cha, làm Hệ thống gọi đa hình bị văng Lỗi (Crash) bất ngờ!

---

### 5.9. Đa hình thay cho Rẽ nhánh khổng lồ

Xóa bỏ tư duy Code cũ kỹ:

```dart
// CODE TỒI: Switch-case dựa vào type
int fee(Object method, int amount) {
  if (method is CashPayment) return 0;
  if (method is CardPayment) return (amount * .02).ceil();
  // Mỗi lần Căng tin thêm Momo, ZaloPay, phải vào đây đục phá hàm này!
}
```

```dart
// CODE CHUẨN ĐA HÌNH: Hàm tổng chỉ Hô lệnh, mặc kệ Ruột là gì!
int total(PaymentMethod method, int amount) {
  // method có thể là Cash, Card, Momo... Nó tự biết gọi hàm calculateFee của chính nó!
  return amount + method.calculateFee(amount);
}
```

---

### 5.10. Sealed Class và Pattern Matching (Tính năng Mới)

Nếu bạn MUỐN dùng `switch-case` mà vẫn cực kỳ An toàn, hãy dùng `sealed class`.
Nó KHÓA CỬA không cho ai đẻ thêm Lớp Con ở file khác, giúp Trình biên dịch đếm đủ số Lớp Con.

```dart
sealed class PaymentResult {} // Chốt sổ: Chỉ có 2 đứa con bên dưới!

class Success extends PaymentResult { final String receipt; Success(this.receipt); }
class Failure extends PaymentResult { final String error; Failure(this.error); }

// Dùng Switch cực đỉnh:
String getMessage(PaymentResult result) => switch (result) {
  Success(:final receipt) => 'Yeah! Mã biên nhận: $receipt',
  Failure(:final error) => 'Lỗi rồi: $error',
  // KHÔNG BÁO LỖI THIẾU TRƯỜNG HỢP, vì Máy đã đếm đủ 2 đứa con của Sealed Class.
};
```

---

## 6. VÍ DỤ HOÀN CHỈNH: CỖ MÁY CHECKOUT

```dart
// HỢP ĐỒNG TRỪU TƯỢNG (Ai theo ngành thanh toán thì ký vào đây)
abstract interface class PaymentMethod {
  String get label;
  PaymentResult pay(int amount);
}

class CheckoutService {
  // Nhận vào CÁI VỎ (PaymentMethod), không thèm biết cái Ruột là gì!
  ReceiptView checkout(PaymentMethod method, int amount) {
    if (amount <= 0) return const ReceiptView.error('Số tiền phải dương.');
    
    // Gọi hàm đa hình
    final result = method.pay(amount);
    
    return switch (result) {
      Success(:final receipt) => ReceiptView.success(receipt),
      Failure(:final error) => ReceiptView.error(error),
    };
  }
}
```

---

## 7. CÁCH ĐỌC LỖI TRÌNH BIÊN DỊCH

**Lỗi 1: Quên Viết Ruột (Missing implementation)**
```text
Missing concrete implementation of 'PaymentMethod.pay'.
```
$\rightarrow$ Ký hợp đồng `implements` hoặc `extends` Lớp Abstract mà quên tạo hàm `pay`.

**Lỗi 2: Ghi đè sai luật (Invalid override)**
```text
'CardPayment.pay' isn't a valid override of 'PaymentMethod.pay'.
```
$\rightarrow$ Lớp Cha nói hàm `pay` trả về `String`, Lớp Con tự ý trả về `int`. Phạm luật!

**Lỗi 3: Khởi tạo Lớp Ma (Abstract class instantiated)**
```text
Abstract classes can't be instantiated.
```
$\rightarrow$ Đang cố đẻ Object từ Lớp Abstract `PaymentMethod()`. Cấm! Phải đẻ từ Lớp Con.

---

## 8. KIẾN THỨC CẦN GHI NHỚ

- **Giao diện (`implements`):** "Tôi HỨA sẽ làm được trò này, anh để tôi tự viết code!"
- **Kế thừa (`extends`):** "Bố cho con xin đoạn Code này để xài lại nhé!" (Cẩn thận lạm dụng).
- **Mixin (`with`):** "Cắm thêm cái USB Kỹ năng này vào là chạy được."
- **Đa hình (Polymorphism):** Truyền cùng 1 thông điệp, các Đối tượng khác nhau tự phản ứng theo cách riêng. Giết chết vòng luẩn quẩn `if/else`.
- **Liskov (LSP):** Lớp con không được làm sập kỳ vọng của Lớp Cha.
- Ưu tiên Dùng **Composition (Chứa đựng)** hơn là **Inheritance (Kế thừa)** nếu Quan hệ không thật sự là Cha-Con.

---

## 9. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Từ khóa `@override` có bắt buộc phải gõ không?
*Đáp án:* Không bắt buộc lúc chạy, nhưng BẮT BUỘC về mặt chuyên môn. Nó giúp Trình biên dịch báo đỏ nếu bạn gõ sai tên hàm của Lớp Cha (Ví dụ cha là `pay`, bạn gõ lộn thành `payy`).

**Câu 2:** Biến đang khai báo là Lớp Cha, nhưng lúc chạy nó ưu tiên gọi hàm của Cha hay Con?
*Đáp án:* Của Lớp Con. Nhờ cơ chế V-Table chốt chặn ở lúc Runtime (Đang chạy).

**Câu 3:** Vì sao Kế thừa để tái sử dụng code lại nguy hiểm?
*Đáp án:* Sinh ra dính chặt (Coupling) nội tạng. Nếu 2 lớp không thực sự là Cha-Con, đổi ruột Cha sẽ làm Con chết theo.

---

## 10. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Phân biệt Đâu là Interface, đâu là Lớp cụ thể trong một đoạn code. Đọc lỗi Compiler và sửa.
- **Mức 2 (Vận dụng):** Xây dựng hệ thống Gửi Thông báo `NotificationChannel`. Tạo 3 lớp con: `Email`, `SMS`, `InApp` tuân thủ cùng một Giao diện `send()`.
- **Mức 3 (Phân tích):** Phân tích thiết kế `ReportExporter` xuất file PDF/CSV/JSON bằng `if(type)`. Trình bày cách đập bỏ nó và dùng Đa Hình thay thế.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 05):** Viết Hệ thống Checkout hoàn chỉnh: Có `FeePolicy` (Chính sách Phí), `DiscountPolicy` (Mã giảm giá). Lắp ráp chúng bằng Composition (Chứa đựng) thay vì Kế thừa 5-6 tầng.

---

## 11. KẾT NỐI VỚI BÀI TIẾP THEO

- Nhờ Đa hình và Lớp, chúng ta đã chia để trị các thực thể thành những Khối lắp ráp tuyệt vời.
- **Vấn đề mới:** Khi tạo `List<PaymentMethod>`, làm sao Máy tính biết chính xác Mảng đó chỉ chứa PaymentMethod mà không cho ai nhét chuỗi String vào?
- Nếu ta muốn làm một Cái Hộp đựng chung được mọi thứ (Số, Chữ, Sách, Thanh toán) nhưng khi lôi ra xài vẫn giữ nguyên được Tính An toàn dữ liệu thì sao?

$\rightarrow$ Câu trả lời nằm ở Bài 06: **Generics (Kiểu dữ liệu Tổng quát) và Collections (Cấu trúc dữ liệu Nâng cao)!**
