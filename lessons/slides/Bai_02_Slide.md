---
marp: true
theme: default
paginate: true
header: 'Bài 02 – Ngôn ngữ lập trình Dart'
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

# Bài 02: Ngôn ngữ lập trình Dart
**Nền tảng của Kiểu dữ liệu, Biến và Điều khiển luồng**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Đã biết cách tạo và chạy ứng dụng ở Bài 01.
- Biết mở terminal và tạo file mới.

**Công cụ sử dụng:** 
- Dart SDK 3.12.x, VS Code, terminal (Chưa cần giao diện đồ họa Flutter ở bài này).

**Sản phẩm đạt được:** 
- Một chương trình theo dõi chi tiêu trong một ngày và tự động báo cáo trạng thái ngân sách.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 1)

**Bối cảnh:**
- Sau buổi demo giao diện lời chào đầu tiên, Bình đề nghị làm chức năng **Theo dõi chi tiêu**.
- Bình có ngân sách: **100.000 đồng/ngày**.
- Các khoản chi hôm nay: Bữa sáng 25.000, Xe buýt 18.000, Tài liệu 32.000.

Nếu nhóm chỉ dùng lệnh `print('Đã chi 75.000 đồng')`, thì ngày mai số liệu đổi, nhóm lại phải tự tính tay và gõ lại chữ. 
$\rightarrow$ Đó không phải là Lập trình! Lập trình là tạo ra hệ thống tự động xử lý.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 2)

**Bài toán đặt ra:**
Nhóm cần một "Cỗ máy" (Máy tính) có khả năng:
1. Nhớ từng giá trị chi tiêu (Biến).
2. Cộng chúng lại (Toán tử).
3. Bỏ qua các khoản nhập sai (Ví dụ số âm).
4. Quyết định xem tổng tiền có vượt ngân sách hay không (Điều kiện rẽ nhánh).

Cuối bài học này, chương trình của bạn sẽ không chỉ hiển thị một kết quả cố định, mà có khả năng **tự tính toán và ra quyết định** từ bất kỳ dữ liệu đầu vào nào.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học này, sinh viên có thể:

- **Nhận biết:** Gọi đúng tên các kiểu dữ liệu `int`, `double`, `num`, `String`, `bool`, `Null`.
- **Giải thích:** Phân biệt được sự khác nhau giữa `var`, khai báo kiểu tường minh, `final`, `const` và khái niệm Nullable.
- **Áp dụng:** Dùng toán tử, nội suy chuỗi (String interpolation), `if`/`switch`, `for`/`while` để xử lý dữ liệu.
- **Phân tích:** Lập bảng truy vết giá trị để dò tìm lỗi logic và dự đoán kết quả trước khi chạy.
- **Tạo sản phẩm:** Viết chương trình báo cáo chi tiêu có tính năng kiểm tra dữ liệu đầu vào.

---

## 4. BẢN ĐỒ KIẾN THỨC

Dữ liệu đời sống được đưa vào máy tính như thế nào?

```text
Dữ liệu đời sống
  ├─ 1. Lưu 1 giá trị → Biến + Kiểu dữ liệu
  ├─ 2. Giá trị không đổi → final / const
  ├─ 3. Có thể vắng mặt (Trống) → Null safety
  ├─ 4. Tính toán → Toán tử + Biểu thức
  ├─ 5. Chọn hành động → if / switch
  ├─ 6. Xử lý nhiều lần → for / while
  └─ 7. Báo cáo → String + Nội suy + print
```

*Biến và kiểu là nền tảng. Điều kiện và vòng lặp là hệ thống điều khiển luồng.*

---

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

Quan sát đoạn mã sau:

```dart
void main() {
  print('Bình đã chi 75000 đồng.');
}
```

Đoạn mã này chạy được nhưng có 3 nhược điểm chết người:
1. Dữ liệu (số 75000) và Kết quả (Dòng chữ) bị dính lẹo vào nhau.
2. Không thể thay đổi một khoản chi nhỏ mà hệ thống tự tính lại tổng.
3. Không ngăn chặn được việc người dùng nhập số âm (Ví dụ chi -5000 đồng).

Nếu Bình chi thêm tiền ăn tối 40.000, ta phải sửa lại cả dòng chữ. Một người có thể tính nhẩm, nhưng phần mềm cần **Quy tắc** để xử lý hàng vạn dữ liệu.

---

## 6. KHÁM PHÁ KIẾN THỨC MỚI
### 6.1. Biến và Kiểu dữ liệu (Phần 1)

Biến giống như **nhãn dán** trên một ngăn kéo tủ.
- Tên biến: Cho biết ngăn kéo chứa cái gì.
- Kiểu dữ liệu: Giới hạn loại đồ vật được phép bỏ vào.

```dart
String studentName = 'Bình';    // Lưu văn bản
int dailyBudget = 100000;       // Lưu số nguyên
double breakfast = 25000.0;     // Lưu số thực (có phần thập phân)
bool isOverBudget = false;      // Lưu trạng thái Đúng/Sai
```

> **Mẹo:** Dùng `double` cho tiền tệ sẽ an toàn hơn `int` vì đôi khi các khoản chi (đặc biệt là USD) có phần lẻ.

---

### 6.1. Biến và Kiểu dữ liệu (Phần 2)

Dart là ngôn ngữ **Strongly Typed (Định kiểu mạnh)**. Một khi ngăn kéo đã dán nhãn "Số nguyên", bạn không thể nhét "Chữ" vào đó.

```dart
var amount = 25000; // Dart tự động hiểu đây là kiểu 'int'

// Báo lỗi gạch đỏ ngay lập tức: 
// A value of type 'String' can't be assigned to a variable of type 'int'.
amount = 'hai mươi lăm nghìn'; 
```

**Chú ý:** Từ khóa `var` không có nghĩa là biến này được phép đổi kiểu linh tinh. Nó chỉ là cách viết tắt để Trình biên dịch (Compiler) tự đoán kiểu dựa vào giá trị vế phải.

---

### 6.2. Cấp phát bộ nhớ: `var`, `final` và `const` (Phần 1)

Ngoài khai báo kiểu, Dart cung cấp 3 từ khóa định hình vòng đời của biến:

```dart
var total = 0.0;                  // Có thể thay đổi giá trị thoải mái
final studentName = 'Bình';       // Gán 1 lần duy nhất, cấm đổi
const dailyBudget = 100000;       // Hằng số bất biến
final openedAt = DateTime.now();  // Hợp lệ (Lấy giờ lúc chạy)
// const openedAt = DateTime.now(); // LỖI!
```

**Sự khác biệt giữa `final` và `const`:**
- `final`: Biến cấm gán lại, nhưng giá trị của nó có thể được **tính toán lúc chương trình đang chạy (Runtime)** (Ví dụ: `DateTime.now()`).
- `const`: Khắc nghiệt hơn. Máy tính phải biết chính xác giá trị của nó **NGAY LÚC GÕ CODE (Compile-time)**.

---

### 6.2. Deep Dive: Sức mạnh của `const` trong Flutter

Tại sao lúc gõ code Flutter, Android Studio/VS Code hay gạch chân màu vàng và ép bạn thêm chữ `const` trước các Widget?

<div class="highlight">

**Canonicalized Instances (Bản thể duy nhất):**
Khi bạn khai báo `const EdgeInsets.all(8)`, Dart áp dụng kỹ thuật Canonicalization. 
Nếu bạn dùng `const EdgeInsets.all(8)` 100 lần ở 100 màn hình khác nhau, Dart chỉ tạo ra **ĐÚNG 1 VÙNG NHỚ DUY NHẤT** và tái sử dụng nó. 
Điều này giúp giảm tải hiện tượng "Gom rác bộ nhớ" (Garbage Collection), làm cho App lướt siêu mượt. Nếu xài `final`, nó sẽ tạo ra 100 vùng nhớ khác nhau!
</div>

---

### 6.3. Toán tử và Biểu thức (Phần 1)

Biểu thức là công thức tạo ra giá trị mới.

```dart
final total = breakfast + bus + materials;
final remaining = dailyBudget - total;
final isOverBudget = total > dailyBudget; // Kết quả là bool (true/false)
```

**Toán tử số học:**
- `+`, `-`, `*`
- `/` (Chia trả về số thập phân `double`)
- `~/` (Chia lấy phần nguyên `int`)
- `%` (Chia lấy phần dư)

**Toán tử Logic:**
- `&&` (VÀ), `||` (HOẶC), `!` (PHỦ ĐỊNH)

---

### 6.3. Deep Dive: Toán tử nâng cao trong Dart (Phần 2)

Dart có những toán tử "cực dị" nhưng lại cực kỳ hữu ích khi làm UI.

**1. Cascade Operator (`..`)**
Cho phép gọi liên tiếp nhiều hàm trên cùng một đối tượng mà không cần viết tên biến nhiều lần.
```dart
final list = [1, 2, 3]
  ..add(4)
  ..remove(1); // list bây giờ là [2, 3, 4]
```

**2. Spread Operator (`...`)**
Trải mảng. Rất hay dùng trong Flutter để nối các Widget List lại với nhau.
```dart
final defaultItems = ['Sáng', 'Trưa'];
final allItems = [...defaultItems, 'Tối']; // ['Sáng', 'Trưa', 'Tối']
```

---

### 6.4. Chuỗi (String), Nội suy và Regex (Phần 1)

Ghép chuỗi bằng phép cộng `+` rất rườm rà. Dart dùng khái niệm **String Interpolation (Nội suy chuỗi)** bằng dấu `$`.

```dart
// Nếu chỉ cần chèn tên biến: dùng $
final report = '$studentName đã chi tiền.';

// Nếu cần tính toán/gọi hàm: dùng ${}
final report2 = 'Tổng chi là ${total.toStringAsFixed(0)} đồng.';
```
*Lệnh `toStringAsFixed(0)` giúp cắt bỏ phần thập phân khi in ra.*

> **Nguyên tắc:** Việc tách biệt Dữ liệu (Biến số) và Trình bày (Chuỗi in ra) giúp code dễ bảo trì hơn rất nhiều!

---

### 6.4. Chuỗi và Biểu thức chính quy (Regex) (Phần 2)

**Chuỗi nhiều dòng:** Dùng 3 dấu nháy đơn `'''` hoặc kép `"""`.
**Chuỗi nguyên bản (Raw String):** Thêm chữ `r` đằng trước. Lúc này ký tự xuống dòng `\n` hay dấu `$` sẽ mất tác dụng và in ra y nguyên. Dùng để viết biểu thức chính quy (Regex).

<div class="highlight">

**Kiểm tra tính hợp lệ bằng Regex:**
Trong thực tế, bạn phải kiểm tra người dùng có nhập đúng định dạng Email hay không.
```dart
final emailRegex = RegExp(r'^[\w-\.]+@([\w-]+\.)+[\w-]{2,4}$');
bool isValid = emailRegex.hasMatch('test@tlu.edu.vn'); // Trả về true
```
</div>

---

### 6.5. Rẽ nhánh: `if`, `else if` và `switch` (Phần 1)

Điều khiển dòng chảy của chương trình dựa vào Điều kiện.

```dart
String status;
if (total > dailyBudget) {
  status = 'vượt ngân sách';
} else if (total == dailyBudget) {
  status = 'đúng ngân sách';
} else {
  status = 'trong ngân sách';
}
```
*Lưu ý:* Chương trình sẽ kiểm tra từ trên xuống dưới. Ngay khi gặp điều kiện `true` đầu tiên, nó sẽ chạy đoạn code đó và **Bỏ qua toàn bộ** phần `else if` bên dưới. Do đó Thứ tự điều kiện rất quan trọng!

---

### 6.5. Rẽ nhánh: `switch` và Toán tử 3 ngôi (Phần 2)

**Toán tử 3 ngôi:** Dùng thay thế `if-else` khi gán giá trị rất ngắn.
```dart
// Cú pháp: Điều_kiện ? Giá_trị_nếu_Đúng : Giá_trị_nếu_Sai
String msg = isOverBudget ? 'Hãy cẩn thận' : 'Tiêu thoải mái';
```

**Switch-case:** Phù hợp khi bạn cần kiểm tra chính xác một giá trị rơi vào trường hợp nào (Ví dụ: Menu chọn 1, 2, 3).
- *Lưu ý:* Không nên lạm dụng Switch để thay thế IF khi điều kiện là một khoảng giá trị (`> 100`). IF làm việc đó tốt hơn.

---

### 6.6. Vòng lặp `for` và `while`

Máy tính rất giỏi lặp đi lặp lại.

```dart
final expenses = <double>[25000, 18000, 32000];
var total = 0.0;

// Vòng lặp For-In: Duyệt từng phần tử, không quan tâm vị trí
for (final expense in expenses) {
  total += expense;
}
```

- **Vòng lặp For cổ điển:** `for (var i = 0; i < 3; i++)` $\rightarrow$ Dùng khi bạn thực sự cần biết vị trí chỉ số `i`.
- **Vòng lặp While:** `while (condition)` $\rightarrow$ Dùng khi bạn không biết phải lặp bao nhiêu lần, cứ lặp cho đến khi điều kiện Sai thì thôi.

---

### 6.6. Điều hướng Vòng lặp (`break` & `continue`)

Làm sao để can thiệp khi vòng lặp đang chạy?

1. **`continue`**: Bỏ qua các dòng lệnh bên dưới (trong lượt chạy hiện tại) và nhảy ngay sang vòng lặp tiếp theo.
   *Ví dụ:* Gặp số âm thì `continue` (bỏ qua, không cộng vào tổng).
2. **`break`**: Đập nát vòng lặp! Dừng ngay lập tức, thoát ra ngoài.
   *Ví dụ:* Tìm thấy tên Hacker trong danh sách, `break` luôn không cần dò tiếp.

*Thận trọng:* Vòng lặp vô hạn (App treo cứng) thường xảy ra khi dùng `while` mà quên thay đổi điều kiện thoát.

---

### 6.7. Null Safety Chuyên sâu (Phần 1)

Tính năng đỉnh cao của Dart kể từ bản 2.12: **Null Safety**. Trình biên dịch bảo vệ bạn khỏi lỗi `NullPointerException` (Lỗi khét tiếng nhất lịch sử lập trình).

Dart phân biệt rõ ràng 2 thế giới:
1. Thế giới KHÔNG được phép rỗng (Non-nullable)
2. Thế giới CÓ THỂ rỗng (Nullable) $\rightarrow$ Thêm dấu `?`.

```dart
String requiredTitle = 'Ăn sáng'; // Cấm gán null!
String? optionalNote;             // Có thể gán null.
```

---

### 6.7. Null Safety Chuyên sâu (Phần 2)

Nếu một biến có dấu `?`, bạn không được phép xài hàm của nó một cách bất cẩn!

```dart
// BÁO LỖI: Lỡ biến bị null mà gọi hàm length thì sẽ sập app!
print(optionalNote.length); 

// CÁCH 1: Thêm dấu ? trước khi gọi (Nếu null thì in ra chữ null)
print(optionalNote?.length); 

// CÁCH 2: Dùng ?? để cung cấp giá trị dự phòng
print(optionalNote?.length ?? 0); // Nếu null, in ra số 0.
```

---

### 6.7. Deep Dive: Từ khóa `late` và Definite Assignment

Nếu bạn cấm biến bị `null`, nhưng bạn chưa có dữ liệu gán cho nó ngay lúc tạo (ví dụ chờ tải qua mạng), thì phải làm sao? $\rightarrow$ Dùng **`late`**.

<div class="highlight">

```dart
late String greeting;
// Nếu gọi print(greeting) ở đây -> LỖI RUNTIME vì chưa gán!
greeting = 'Xin chào';
print(greeting); // Lúc này mới Hợp lệ
```
**Definite Assignment Analysis:**
Trình biên dịch Dart cực kỳ thông minh. Nó sẽ quét qua mọi ngã rẽ `if-else` của bạn. Nếu nó phát hiện nhánh nào mà `greeting` chưa được gán giá trị trước khi đem đi in, nó sẽ báo lỗi đỏ gạch chân ngay lúc code, cấm bạn Build App!
</div>

---

### 6.8. Ép kiểu, Chuyển đổi và Nhập/Xuất

Làm sao để biến số "25000" (Text người dùng nhập) thành số nguyên `25000`?

- *Sai lầm:* Dùng chữ `as`. (`'25000' as int` $\rightarrow$ Crash App!). `as` chỉ dùng để khẳng định kiểu cha-con, không dùng để dịch chuỗi.
- *Cách đúng:* Dùng `parse` hoặc `tryParse`.

```dart
final parsed = double.tryParse('25000');
if (parsed == null) { // tryParse cực kỳ an toàn, nhập chữ bậy bạ nó sẽ ra null
  print('Số tiền không hợp lệ.');
}
```

*Lưu ý:* `print` chỉ in ra Console đen ngòm cho dev đọc. Để hiển thị lên màn hình điện thoại, ta phải nhét nó vào Widget `Text()` (Học ở các bài sau).

---

## 7. CÚ PHÁP VÀ NGUYÊN LÝ (Cốt lõi)
**Chương trình Hoàn chỉnh:**

```dart
void main() {
  const studentName = 'Bình';
  const dailyBudget = 100000.0;
  final expenses = <double>[25000, 18000, 32000];
  var total = 0.0;

  for (final expense in expenses) {
    if (expense < 0) { // Xóa bỏ khoản sai
      print('Bỏ qua khoản không hợp lệ: $expense');
      continue; 
    }
    total += expense;
  }
// Tiếp ở slide sau...
```

---

## 7. CÚ PHÁP VÀ NGUYÊN LÝ (Tiếp theo)

```dart
// ...
  // Switch Expression (Tính năng mới của Dart 3)
  final status = switch (total.compareTo(dailyBudget)) {
    > 0 => 'vượt ngân sách',
    0 => 'đúng ngân sách',
    _ => 'trong ngân sách', // Dấu gạch dưới là giá trị Mặc định (else)
  };
  
  // Format Output
  print('$studentName đã chi ${total.toStringAsFixed(0)} đồng: $status.');
}
```

**Phân tích luồng chạy:** 
Tạo hằng số/mảng $\rightarrow$ Khởi tạo biến tổng `total` $\rightarrow$ Lặp để cộng dồn $\rightarrow$ Bắt lỗi số âm $\rightarrow$ So sánh tổng với ngân sách $\rightarrow$ Ép ra kết quả chuỗi $\rightarrow$ In báo cáo.

---

## 8. VÍ DỤ THỰC TẾ CÓ HƯỚNG DẪN (Từng bước)

Thay vì chép code chạy 1 lần, hãy Code theo từng bước (Incremental):

1. **Một khoản chi:** Khai báo biến `lunch = 25000`, in ra xem chạy không.
2. **Nhiều khoản chi:** Tạo `List`, dùng vòng `for` để tính `total`.
3. **Dữ liệu sai:** Lén thêm số `-5000` vào mảng. Thấy tổng bị giảm. Dùng `if` + `continue` để sửa lỗi.
4. **Phân tích Ngân sách:** Dùng `if/else` để tính trạng thái so với mốc `100000`.
5. **Định dạng báo cáo (UI/UX):** Dùng String interpolation `$`, không hard-code dữ liệu. Gọt dũa chữ nghĩa thân thiện.

*Mẹo của chuyên gia:* Code 1 ý, Chạy thử ngay. Đừng viết 50 dòng rồi mới bấm Run, bạn sẽ không biết lỗi nằm ở đâu!

---

## 9. PHÂN TÍCH MÃ NGUỒN (Trace Table)

Để hiểu máy tính, hãy lập **Bảng truy vết (Trace Table)**. Đây là cách rèn luyện tư duy tốt nhất trước khi cần xài Debugger.

| Lượt (Index) | Giá trị `expense` | `total` trước khi cộng | Điều kiện `< 0` | `total` sau khi cộng |
|:---:|---:|---:|:---:|---:|
| 1 | 25.000 | 0.0 | false | 25.000 |
| 2 | 18.000 | 25.000 | false | 43.000 |
| 3 | 32.000 | 43.000 | false | 75.000 |

*Bài học:* Nhờ Vòng lặp và Mảng, dù có thêm 100 khoản chi, bạn không cần phải copy-paste phép cộng nữa. Code đã tự động hóa!

---

## 10. SO SÁNH VÀ LỰA CHỌN

| Từ khóa / Cú pháp | Ưu điểm | Hạn chế | Khi nào dùng? |
|---|---|---|---|
| **Kiểu tường minh (`int`)** | Rõ ràng ý định, an toàn. | Hơi dài dòng. | Cấu hình API, khai báo biến toàn cục. |
| **`var`** | Viết code lẹ, vẫn an toàn. | Khó đọc nếu vế phải mơ hồ. | Rất rõ ràng (vd: `var user = User()`). |
| **`final`** | Ngăn vô tình gán đè dữ liệu. | Object bên trong vẫn đổi được. | Dữ liệu sinh ra lúc chạy (Runtime). |
| **`const`** | Tối ưu RAM, siêu mượt. | Phải biết rõ từ lúc gõ code. | Các Widget tĩnh, Cấu hình Padding. |
| **`for-in`** | Ngắn gọn, dễ đọc. | Mù tịt về vị trí index `i`. | Duyệt lấy dữ liệu để in ra. |
| **`while`** | Rất linh hoạt. | Dễ dính Lặp vô hạn (treo). | Khi chưa biết số lần lặp cụ thể. |

---

## 11. LỖI THƯỜNG GẶP (Phần 1)

### 1. Sai kiểu gán (Type Error)
```dart
int amount = '25000'; // Đỏ lòm!
```
**Nguyên nhân:** Cố tình nhét Chữ vào ngăn kéo Số. 
**Sửa lỗi:** Phải dùng hàm chuyển đổi `int.tryParse('25000')`. Cấm dùng `as int`.

### 2. Cộng Double vào biến Integer
```dart
var total = 0; // Dart tự nghĩ total là 'int'
total += 12.5; // Lỗi liền!
```
**Sửa lỗi:** Viết rõ `var total = 0.0` hoặc `double total = 0`.

---

## 11. LỖI THƯỜNG GẶP (Phần 2)

### 3. Dùng dấu chấm than `!` để dập cảnh báo Null bừa bãi
```dart
String? input;
print(input!.length); // Dám thề là không null à?
```
**Hậu quả:** Code báo hết đỏ, bạn tưởng ngon ăn. Chạy app lên, đụng lúc `input` bị Null thật $\rightarrow$ Văng lỗi đỏ rực màn hình (Crash Runtime).
**Sửa lỗi:** Dùng `?.` hoặc `??` để phòng thủ.

### 4. Vòng lặp không kết thúc (Infinite Loop)
```dart
var count = 0;
while (count < 3) { print(count); }
```
**Hậu quả:** App bị đơ, quạt tản nhiệt rú lên. Do quên dòng `count++`.

---

## 12. KIẾN THỨC CẦN GHI NHỚ

1. **Kiểu dữ liệu (Types)** bảo vệ thao tác hợp lệ. `var` không hề đánh mất sự bảo vệ này.
2. Từ khóa **`final`** (Biết lúc chạy) khác hoàn toàn **`const`** (Biết lúc gõ code).
3. **Biểu thức** sinh ra giá trị. Nhánh điều kiện (`if/switch`) chọn ngã rẽ. Vòng lặp lặp lại xử lý.
4. **Nullable (`?`)** là một tính năng thiết kế để bảo vệ App khỏi rớt đài (crash). Đừng xem nó là phiền toái. Cẩn thận với dấu `!`.
5. Bảng truy vết biến là công cụ "chạy thử trong đầu" tuyệt vời nhất cho lập trình viên!

---

## 13. CÂU HỎI TỰ KIỂM TRA (Phần 1)

**Câu 1:** Dòng code `const now = DateTime.now()` có đúng cú pháp không?
*Đáp án:* **Không.** Hàm `now()` lấy giờ hiện tại, nghĩa là lúc chạy mới biết. Phải dùng `final`.

**Câu 2:** Nếu viết `var value = 1; value = 1.5;` có bị lỗi không?
*Đáp án:* **Có.** Số `1` làm `value` bị khóa cứng thành `int`. Không thể nhét số `1.5` vào được nữa.

**Câu 3:** Khai báo kiểu `String?` khác gì `String`?
*Đáp án:* Kiểu đầu cho phép biến chứa giá trị `null` (Trống rỗng). Kiểu sau tuyệt đối cấm.

---

## 13. CÂU HỎI TỰ KIỂM TRA (Phần 2)

**Câu 4:** Dự đoán kết quả in ra của: `for (var i = 0; i < 3; i++) print(i);`
*Đáp án:* In ra 3 số trên 3 dòng: **0, 1, 2.**

**Câu 5:** Vì sao khi làm App di động, người ta khuyên dùng `tryParse` hơn là `parse`?
*Đáp án:* App di động tương tác với người dùng. Người dùng thường xuyên nhập bậy bạ. `parse` sẽ văng Exception làm sập App, trong khi `tryParse` nhẹ nhàng trả về `null` để bạn báo lỗi chữ đỏ cho người dùng.

**Câu 6:** Tìm lỗi logic: Bạn viết mã kiểm tra `total >= 0` để thông báo "vượt ngân sách".
*Đáp án:* **Sai mốc so sánh.** `total` lớn hơn 0 là đương nhiên nếu có xài tiền. Phải so sánh với biến `dailyBudget`.

---

## 14. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Làm quen):** Đổi dữ liệu chi tiêu / ngân sách, thêm một khoản nữa. Vẽ bảng truy vết ra giấy.
- **Mức 2 (Củng cố):** Bổ sung nhánh `else if` để xử lý tình trạng "Vừa chạm mốc ngân sách" (Chưa vượt). Cố tình viết sai 4 lỗi kiểu / null / vòng lặp và tự sửa.
- **Mức 3 (Vận dụng):** Xây dựng một bài toán khác: Tính Điểm trung bình môn (GPA) từ mảng điểm, in ra học lực (Giỏi/Khá/TB) bằng lệnh `switch`.
- **Mức 4 (Nâng cao):** Bổ sung thuật toán quét mảng tìm ra "Khoản chi lớn nhất" trong ngày và in ra màn hình.

---

## 15. KẾT NỐI VỚI BÀI TIẾP THEO

- Chương trình của chúng ta đã tự tính toán được rồi. Quá đỉnh!
- **Nhưng có một vấn đề lớn:** Toàn bộ code đang nằm kẹt cứng trong hàm `main()`. 
- Nếu ứng dụng của bạn lớn lên, có 3 màn hình khác nhau (Màn hình Home, Màn hình Lịch sử, Màn hình Cài đặt) đều cần tính tổng chi tiêu, bạn phải COPY-PASTE đống code tính `total` này ra 3 nơi à? 
- Và nếu mai mốt công thức tính thay đổi, bạn phải đi lục tìm 3 chỗ để sửa???

$\rightarrow$ Bài 03 sẽ giới thiệu kỹ thuật **HÀM (Functions)**: Cách đóng gói đoạn code xử lý này thành một "Cục gạch" có đầu vào, đầu ra để tái sử dụng ở bất kỳ đâu!
