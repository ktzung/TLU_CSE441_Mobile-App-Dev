---
marp: true
theme: default
paginate: true
header: 'Bài 03 – Hàm và First-class Functions'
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

# Bài 03: Hàm trong Dart
**Phân rã logic, Đóng gói hành vi và First-class Functions**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Đã nắm vững biến, kiểu dữ liệu, toán tử, rẽ nhánh, vòng lặp và null safety ở Bài 02.

**Sản phẩm đạt được:** 
- Bộ xử lý điểm số của sinh viên có khả năng xác thực (validation), tính điểm trung bình, xếp loại và in báo cáo chuyên nghiệp.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 1)

**Tình huống:**
- Công cụ chi tiêu (Bài 02) chạy rất tốt. Chi thử áp dụng cách viết đó cho việc tính điểm sinh viên.
- Chi khai báo 3 điểm, kiểm tra xem có nằm trong khoảng 0-10 không, tính điểm theo trọng số, xếp loại và in báo cáo.
- **Vấn đề nảy sinh:** Khi xử lý sinh viên thứ 2 (Bình), Chi phải bôi đen toàn bộ đống code cũ và... **Copy-Paste** xuống dưới!

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 2)

**Hậu quả của Copy-Paste:**
- Hôm sau, Giảng viên thông báo đổi trọng số điểm Cuối kỳ từ 50% xuống 40%.
- Chi mở code ra sửa, nhưng chỉ sửa ở phần của An, và **quên mất phần của Bình**.
- Kết quả: Hai sinh viên có cùng số điểm, nhưng lại nhận hai mức xếp loại khác nhau. 

$\rightarrow$ *Chúng ta cần một cách tổ chức mã nguồn tốt hơn. Một phép xử lý cần có Tên, Đầu vào, Đầu ra và ĐẶC BIỆT LÀ: Chỉ có một nơi duy nhất để sửa!*

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học này, sinh viên có thể:

- **Nhận biết:** Tên hàm, kiểu trả về, tham số (parameters), đối số (arguments), thân hàm và lời gọi hàm.
- **Giải thích:** Phân biệt các cách truyền tham số: `positional` / `named`; `required` / `optional` / `default`; `return` / `void`; phạm vi biến (scope), hàm thuần khiết (pure function) và tác dụng phụ (side effect).
- **Áp dụng:** Viết hàm mũi tên (Arrow function), hàm ẩn danh (Anonymous function) và Callback đơn giản.
- **Phân tích:** Vẽ Call Stack, xác định rõ Input-Processing-Output và bắt lỗi phạm vi (Scope).
- **Tạo:** Phân rã một hệ thống lớn thành các "cỗ máy nhỏ" (hàm) có thể tự kiểm thử (Unit Test).

---

## 4. BẢN ĐỒ KIẾN THỨC

```text
Mã lặp / Bài toán lớn
  → 1. Xác định trách nhiệm
  → 2. Khai báo hàm: kiểu_trả_về tên_hàm(các_tham_số) { thân_hàm }
      ├─ Cách truyền: Positional (Theo vị trí) / Named (Gọi tên)
      ├─ Mức bắt buộc: required / optional / default
      ├─ Kết quả: return (Có giá trị) / void (Không trả về)
      ├─ Phạm vi: local / enclosing / top-level
      └─ Chức năng cao cấp: Anonymous function / Callback
  → 3. Gọi hàm → Kiểm thử (Test) → Kết hợp thành luồng lớn
```

---

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

Quan sát đoạn mã tính điểm sau:

```dart
final anAverage = 9 * 0.2 + 7.5 * 0.3 + 8 * 0.5;
final binhAverage = 8 * 0.2 + 6.5 * 0.3 + 7 * 0.5;
```

**Nhược điểm:**
1. Công thức bị lặp lại.
2. Dễ bị đảo lộn. Nhìn vào số 9, 7.5, 8 người đọc không biết đâu là điểm Bài tập, đâu là điểm Cuối kỳ.
3. Không có điểm chung duy nhất để kiểm tra lỗi hoặc đổi trọng số.

$\rightarrow$ Ta cần "Trừu tượng hóa" phần thay đổi (Điểm số) và "Cố định" quy tắc tính (Công thức) vào một nơi gọi là **HÀM (Function)**.

---

## 6. KHÁM PHÁ KIẾN THỨC MỚI
### 6.1. Khai báo, Gọi hàm và Trả kết quả (Phần 1)

**Cách tạo một cỗ máy tính điểm:**

```dart
// 1. Khai báo hàm
double calculateAverage(double assignment, double midterm, double finalExam) {
  return assignment * 0.2 + midterm * 0.3 + finalExam * 0.5;
}

void main() {
  // 2. Gọi hàm
  final average = calculateAverage(9, 7.5, 8);
  print(average);
}
```

---

### 6.1. Khai báo, Gọi hàm và Trả kết quả (Phần 2)

**Giải phẫu Hàm:**
- `double` (đầu tiên): Kiểu dữ liệu trả về (Kết quả).
- `calculateAverage`: Tên hàm (Động từ).
- `assignment, midterm, finalExam`: **Tham số (Parameters)** - Các khe cắm nguyên liệu trên máy.
- `9, 7.5, 8`: **Đối số (Arguments)** - Nguyên liệu thật được đút vào máy.
- `return`: Băng chuyền đẩy sản phẩm cuối cùng ra ngoài.

> *Lưu ý:* Nếu hàm không trả về cái gì có ý nghĩa (chỉ để tính ngầm hoặc in ra màn hình), dùng chữ `void`.

---

### 6.2. Tham số vị trí (Positional) và Có tên (Named) (Phần 1)

Đoạn code `calculateAverage(9, 7.5, 8)` mắc một lỗi chí mạng: **Khó đọc**. 
Làm sao biết số 8 cuối cùng là điểm thi Giữa kỳ hay Cuối kỳ? Nếu người code lỡ tay nhập nhầm thứ tự thì sao?

$\rightarrow$ Giải pháp của Dart: **Named Parameters (Tham số có tên)**.
Bọc các tham số vào trong cặp ngoặc nhọn `{}`.

---

### 6.2. Tham số vị trí (Positional) và Có tên (Named) (Phần 2)

```dart
// Khai báo Named Parameters
double calculateAverage({
  required double assignment,
  required double midterm,
  required double finalExam,
}) {
  return assignment * 0.2 + midterm * 0.3 + finalExam * 0.5;
}

// Gọi hàm cực kỳ rõ ràng
final result = calculateAverage(
  assignment: 9,
  midterm: 7.5, // Có thể đảo vị trí các dòng thoải mái
  finalExam: 8,
);
```

*Dùng `required` để bắt buộc người gọi phải cung cấp giá trị cho khe cắm đó.*

---

### 6.3. Optional, Nullable và Giá trị mặc định (Default)

Nếu không dùng `required`, khe cắm đó có thể bị bỏ trống (Optional). 
Nhưng nếu bỏ trống thì máy lấy giá trị nào để chạy?

```dart
String buildReport(
  String name, {  // Tham số Vị trí bắt buộc
  String? note,   // Tham số Named KHÔNG BẮT BUỘC (Có thể Null)
  int decimalPlaces = 1, // Tham số Named KHÔNG BẮT BUỘC (Có Mặc định là 1)
}) { ... }
```

- `String? note`: Chấp nhận null.
- `decimalPlaces = 1`: Nếu người gọi không truyền, máy tự dùng số 1. Giá trị mặc định này BẮT BUỘC phải là hằng số gõ cứng (compile-time constant).

---

### 6.4. Hàm Mũi tên (Arrow Function)

Nếu thân hàm của bạn chỉ có **ĐÚNG 1 CÂU LỆNH** trả về giá trị (Return), bạn có thể xài cú pháp Mũi tên rút gọn siêu tốc của Dart: `=>`

```dart
// Viết dài dòng
bool isValidScore(double score) {
  return score >= 0 && score <= 10;
}

// Viết ngắn bằng Arrow Function
bool isValidScore(double score) => score >= 0 && score <= 10;
```

**Lưu ý:** `=>` đại diện cho chữ `{ return ... ; }`. Đừng cố nhét một đống logic dài thòng vào hàm Mũi tên, điều đó sẽ làm code rất khó đọc!

---

### 6.5. First-class Functions, Anonymous Function và Callback (Phần 1)

Dart coi Hàm là **"Công dân hạng nhất" (First-class citizen)**.
Nghĩa là: Hàm không chỉ là một khối lệnh đứng im. Hàm có thể được đối xử y hệt như một cục Dữ liệu (Biến)! 
- Bạn có thể gán hàm cho biến.
- Truyền hàm vào bên trong hàm khác.

```dart
final scores = <double>[6, 8, 9];
// Dùng hàm ẩn danh (Anonymous function) không cần đặt tên
final rounded = scores.map((score) => score.round()).toList();
```
Ở đây `(score) => score.round()` là một hàm con. Hàm `map` nhận nó như một đối số (gọi là **Callback**) và tự động lấy hàm con này áp dụng cho từng con số trong mảng.

---

### 6.5. Callback chuyên sâu (Phần 2)

Làm sao tự viết một hàm có nhận Callback?

```dart
List<String> createReports(
  List<double> scores,
  String Function(double) classify, // Đây là kiểu dữ liệu Hàm!
) => scores.map((score) => '$score: ${classify(score)}').toList();
```

- `String Function(double)`: Đọc là "Một hàm nhận vào `double`, trả về `String`".
- **Lợi ích kinh hoàng:** Hàm `createReports` không cần biết logic xếp loại Giỏi/Khá/TB là gì. Nếu mai mốt trường thay đổi quy chế xếp loại, bạn chỉ cần thay đổi cái Callback truyền vào từ bên ngoài, hàm `createReports` không cần sửa 1 chữ nào!

---

### 6.6. Deep Dive: Phạm vi biến (Scope) và Closure (Phần 1)

Biến tạo ở đâu thì chỉ sống ở đó.
Nhưng **Closure** là một khả năng đặc biệt: Một hàm con có thể "Bắt" (Capture) và Nhớ luôn các biến ở môi trường bên ngoài nó, ngay cả khi hàm bên ngoài đã chạy xong!

```dart
Function makeAdder(int addBy) {
  // Biến addBy sẽ được hàm con "Ghi nhớ" (Closure)
  return (int i) => i + addBy; 
}

void main() {
  final add2 = makeAdder(2); 
  // Dù makeAdder đã chạy xong, số 2 vẫn còn sống ngầm bên trong add2!
  print(add2(3)); // Ra 5.
}
```

---

### 6.6. Deep Dive: Rò rỉ bộ nhớ (Memory Leak) (Phần 2)

<div class="highlight">

**CẢNH BÁO BỘ NHỚ TRONG FLUTTER:**
Việc Closure ghi nhớ môi trường xung quanh là con dao hai lưỡi! 
Nếu hàm con vô tình capture (bắt) một biến quá khổng lồ (ví dụ như đối tượng `BuildContext` chứa nguyên cả một màn hình), màn hình đó sẽ **không bao giờ bị hệ thống thu hồi rác (Garbage Collector) xóa đi**, dẫn tới **Rò rỉ bộ nhớ (Memory Leak)**. Điện thoại sẽ ngày càng nóng và app văng sau một thời gian sử dụng!
</div>

---

### 6.7. Nghệ thuật Phân rã và Trách nhiệm (Clean Code)

Khi đập một cục code khổng lồ thành nhiều hàm, phải đập sao cho chuẩn?
Quy tắc: **Tách theo lý do thay đổi**.

- Hàm `isValidScore`: Chỉ biết luật hợp lệ (0-10).
- Hàm `calculateAverage`: Chỉ biết công thức nhân hệ số.
- Hàm `classify`: Chỉ biết luật xếp loại (Giỏi, Khá).
- Hàm `buildReport`: Chỉ biết trình bày (Màu sắc, in đậm).

Một hàm tốt là hàm thuần khiết (Pure function): Không lén đọc biến Toàn cục (Global) nào bên ngoài, chỉ xử lý dựa vào Tham số truyền vào. Dễ viết Unit Test!

---

## 7. CÚ PHÁP VÀ NGUYÊN LÝ (Ví dụ lõi - Phần 1)

```dart
// 1. Hàm kiểm tra hợp lệ
bool isValidScore(double score) => score >= 0 && score <= 10;

// 2. Hàm tính toán
double calculateAverage({
  required double assignment,
  required double midterm,
  required double finalExam,
}) {
  final scores = [assignment, midterm, finalExam];
  // Bắt lỗi ngay từ đầu
  if (scores.any((score) => !isValidScore(score))) {
    throw ArgumentError('Điểm phải nằm trong khoảng 0–10.');
  }
  return assignment * 0.2 + midterm * 0.3 + finalExam * 0.5;
}
```

---

## 7. CÚ PHÁP VÀ NGUYÊN LÝ (Ví dụ lõi - Phần 2)

```dart
// 3. Hàm phân loại
String classify(double average) {
  // Rút kinh nghiệm: So sánh từ CAO XUỐNG THẤP
  if (average >= 8.5) return 'Giỏi';
  if (average >= 7.0) return 'Khá';
  if (average >= 5.0) return 'Đạt';
  return 'Cần cố gắng';
}
```

> **Bài học Logic:** Nếu bạn so sánh từ thấp lên cao (`>= 5` trước), thì 9 điểm cũng sẽ lọt vào nhánh `Đạt` và thoát luôn, không bao giờ tới được chữ `Giỏi`!

---

## 8. VÍ DỤ CÓ HƯỚNG DẪN (Các bước phát triển)

**Thực hành TDD (Test-Driven Development) vi mô:**
1. Tách công thức, truyền vào toàn 10, chạy thử xem có ra 10 không.
2. Đổi sang `Named Required`. Cố tình bỏ quên biến `finalExam` để xem lỗi Compile Error đỏ lét hiện ra sao.
3. Tạo hàm `isValidScore`. Truyền thử `-1, 0, 10, 11` (Test các Ca Biên).
4. Thêm hàm `classify`. Truyền thử `4.9, 5.0, 5.1` để xem nó chia nhánh có đúng không.
5. Cuối cùng, tạo hàm `buildReport` chỉ để sinh ra chữ (Trả về String), tuyệt đối không để hàm tính toán tự ý gọi lệnh `print`!

---

## 9. PHÂN TÍCH MÃ NGUỒN (Call Stack)

Luồng chạy của hệ thống được phân lớp rõ ràng:

```text
main()
 ├─ Gọi calculateAverage()
 │   ├─ Chạy List.any()
 │   │   └─ Chạy callback -> isValidScore() (Lặp 3 lần kiểm tra 3 điểm)
 │   └─ Trả về điểm số average
 ├─ Gọi classify(average)
 ├─ Gọi buildReport(...)
 └─ Gọi lệnh print(report) để hiện ra màn hình
```

**Sự thuần khiết:** Input đi qua bộ lọc (Validation), Output tính toán đi tiếp vào Xếp loại. Mọi hàm đều độc lập. Nhờ vậy, ta có thể dễ dàng viết code tự động test từng hàm một (Unit Test).

---

## 10. SO SÁNH VÀ LỰA CHỌN

| Loại Tham số / Cú pháp | Ưu điểm | Hạn chế | Khi nào dùng? |
|---|---|---|---|
| **Positional (Vị trí)** | Code cực ngắn. | Dễ truyền lộn chỗ. | Hàm toán học đơn giản (1-2 tham số). |
| **Named Required** | Tự mô tả, siêu rõ ràng. | Viết hơi dài. | Hàm chứa dữ liệu nghiệp vụ phức tạp. |
| **Default Value** | Người gọi rảnh tay. | Có thể che đậy một quyết định ngầm. | Giá trị mặc định quá rõ (vd: Thuế VAT 10%). |
| **Arrow Function (`=>`)**| Gọn gàng 1 biểu thức. | Rối mắt nếu có quá nhiều ngoặc. | Filter, Map, Tính toán 1 dòng. |
| **Callback** | Đổi luật tùy ý từ bên ngoài. | Tăng độ trừu tượng, khó theo dõi. | Thiết kế thư viện, thay đổi chính sách. |

---

## 11. LỖI THƯỜNG GẶP (Phần 1)

### Lỗi 1: Truyền thiếu tham số Positional
```text
Too few positional arguments: 3 expected, but 2 found.
```
**Khắc phục:** Xem lại hàm yêu cầu mấy khe cắm. Nhét cho đủ nguyên liệu.

### Lỗi 2: Thiếu Tham số Named Required
```text
The named parameter 'midterm' is required, but there's no corresponding argument.
```
**Khắc phục:** Gọi đúng tên biến `midterm: 8.0` vào lời gọi hàm. Tuyệt đối không xóa chữ `required` đi để né lỗi.

---

## 11. LỖI THƯỜNG GẶP (Phần 2)

### Lỗi 3: Lỗi chết chóc - Trả về thiếu nhánh
Nếu hàm có kiểu trả về (`String`, `double`), BẮT BUỘC mọi ngã rẽ `if-else` đều phải có lệnh `return` ở cuối. Nếu bỏ sót, hàm sẽ không biết nhả ra cái gì, gây lỗi Compile-time.

### Lỗi 4: Gọi hàm thay vì truyền Hàm (Callback)
```dart
// SAI: classify() có ngoặc đơn nghĩa là chạy hàm và lấy String. map không xài String.
scores.map(classify()); 

// ĐÚNG: Chỉ truyền cái Tên Hàm (Function value), không có ngoặc đơn.
scores.map(classify); 
```

---

## 12. KIẾN THỨC CẦN GHI NHỚ

- **Hàm** là công cụ tối thượng để đóng gói trách nhiệm. 
- **Parameter** (Tham số khai báo) là khe cắm Input, **Return** là băng chuyền Output.
- Khuyến khích xài **Named parameters** để giảm nhầm lẫn.
- Dart hỗ trợ **First-class functions**: Truyền hàm đi mọi nơi như một biến (Callback).
- **Scope (Phạm vi):** Biến khai báo trong hàm nào chỉ sống trong hàm đó. Tránh xài biến Toàn cục (Global) gây rò rỉ bộ nhớ.
- Khi kiểm thử hàm, **Test Biên** (Ngưỡng 0, 10, 4.9, 5.0) quan trọng hơn test một giá trị bình thường.

---

## 13. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Parameter và Argument khác nhau thế nào?
*Đáp án:* Parameter là cái lỗ/biến ở phần khai báo hàm. Argument là cục dữ liệu thật ném vào lúc gọi hàm.

**Câu 2:** Hàm `void` có được quyền dùng chữ `return;` không?
*Đáp án:* Có. Chữ `return;` đứng một mình dùng để "Kéo phanh khẩn cấp", dừng hàm sớm và thoát ra ngoài mà không nhả ra giá trị nào.

**Câu 3:** Dự đoán Callback `map()` được chạy bao nhiêu lần nếu mảng có 3 phần tử?
*Đáp án:* Nó sẽ chạy hàm con đúng 3 lần (vòng lặp ngầm).

---

## 14. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Làm quen):** Thử đổi trọng số ngay trong hàm. Thêm thuộc tính `decimalPlaces` (số thập phân cần làm tròn) dưới dạng Named Optional Parameter có giá trị mặc định là 1.
- **Mức 2 (Củng cố):** Xóa chữ `required` đi, đổi biến thành `Nullable` (`?`). Xem code lỗi ở đâu và tự fix bằng `??`.
- **Mức 3 (Vận dụng):** Viết bộ xử lý Giỏ Hàng (Cart) gồm các hàm con độc lập: `validateItem`, `subtotal`, `discount`, `buildReport`.
- **Mức 4 (Nâng cao):** Truyền hàm `discountPolicy` (Luật giảm giá) dưới dạng Callback để Giỏ hàng lúc thì giảm 10%, lúc thì giảm 50k tùy thuộc vào dịp Lễ hội.

---

## 15. KẾT NỐI VỚI BÀI TIẾP THEO

- Nhờ Hàm, chúng ta đã tổ chức được các "Hành vi" rất ngăn nắp.
- **Vấn đề mới:** Thông tin của một sinh viên (Mã số, Tên, Điểm Giữa kỳ, Điểm Cuối kỳ) vẫn đang là những biến RỜI RẠC bay lơ lửng.
- Nếu trường có 100 sinh viên, làm sao để không gắn nhầm tên của An với điểm của Bình?
- Làm sao để gói "Tên" và "Hành vi tính điểm" của sinh viên đó vào chung 1 khối thống nhất?

$\rightarrow$ Câu trả lời nằm ở Bài 04: **Mô hình hóa dữ liệu bằng LỚP (Class) và ĐỐI TƯỢNG (Object) trong Lập trình Hướng đối tượng (OOP)!**
