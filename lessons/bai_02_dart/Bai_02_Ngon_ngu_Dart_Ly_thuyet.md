# BÀI 02 – NGÔN NGỮ LẬP TRÌNH DART

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, khoảng 3 giờ tự học |
| Tiên quyết | Tạo/chạy được ứng dụng Bài 01; biết mở terminal và file |
| Công cụ | Dart 3.12.x, VS Code, terminal; chưa cần giao diện Flutter |
| Sản phẩm | Chương trình theo dõi chi tiêu một ngày và báo trạng thái ngân sách |
| Vị trí | Tạo nền ngôn ngữ cho hàm, OOP, collection và toàn bộ mã Flutter |

## 2. CÂU CHUYỆN MỞ ĐẦU

Sau buổi demo đầu tiên, Bình đề nghị thêm chức năng theo dõi chi tiêu. Bình có ngân
sách 100.000 đồng/ngày và ba khoản: bữa sáng 25.000, xe buýt 18.000, tài liệu 32.000.
Nhóm có thể viết lên màn hình “đã chi 75.000 đồng”, nhưng ngày mai con số thay đổi.
Nếu chỉ thay chữ bằng tay, đó chưa phải chương trình xử lý dữ liệu.

Nhóm cần máy tính nhớ từng giá trị, cộng chúng, bỏ khoản không hợp lệ và quyết định
tổng có vượt ngân sách hay không. Vấn đề này tạo nhu cầu cho biến, kiểu dữ liệu,
toán tử, điều kiện và vòng lặp. Cuối bài, chương trình không chỉ hiển thị một kết
quả đã biết mà tự tạo kết quả từ dữ liệu đầu vào.

## 3. MỤC TIÊU HỌC TẬP

Bạn có thể:

- **Nhận biết:** gọi tên các kiểu `int`, `double`, `num`, `String`, `bool`, `Null`.
- **Giải thích:** phân biệt `var`, khai báo kiểu, `final`, `const` và nullable.
- **Áp dụng:** dùng toán tử, nội suy chuỗi, if/switch, for/while để xử lý dữ liệu.
- **Phân tích:** lập bảng truy vết giá trị và dự đoán output trước khi chạy.
- **Tạo sản phẩm:** viết báo cáo chi tiêu có kiểm tra dữ liệu sai và ca biên.

## 4. BẢN ĐỒ KIẾN THỨC

```text
Dữ liệu đời sống
  ├─ một giá trị → biến + kiểu
  ├─ giá trị không đổi → final / const
  ├─ có thể vắng → null safety
  ├─ tính toán → toán tử + biểu thức
  ├─ chọn hành động → if / switch
  ├─ xử lý nhiều lần → for / while
  └─ báo cáo → String + nội suy + print
```

Biến và kiểu là nền tảng. Toán tử tạo biểu thức. Điều kiện và vòng lặp điều khiển
thứ tự thực thi. Null safety bảo vệ chương trình trước dữ liệu vắng. Sản phẩm cuối
kết hợp tất cả theo luồng input → validation → processing → output.

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
void main() {
  print('Bình đã chi 75000 đồng.');
}
```

Đoạn mã chạy nhưng có ba nhược điểm: dữ liệu và kết quả dính vào một chuỗi; không
thể thay một khoản mà tự tính lại; không kiểm tra khoản âm. Hãy dự đoán: nếu Bình
thêm tiền ăn tối 40.000, cần sửa bao nhiêu nơi? Một người có thể tính tay, nhưng
chương trình cần biểu diễn quy tắc để hoạt động với mọi dữ liệu hợp lệ.

## 6. KHÁM PHÁ KIẾN THỨC MỚI

### 6.1. Biến và kiểu dữ liệu

Biến giống nhãn trên một ngăn dữ liệu. Tên cho biết ý nghĩa; kiểu giới hạn giá trị
và thao tác hợp lệ.

```dart
String studentName = 'Bình';
int dailyBudget = 100000;
double breakfast = 25000;
bool isOverBudget = false;
```

`int` giữ số nguyên; `double` giữ số thực; `num` là kiểu chung của cả hai; `String`
giữ văn bản; `bool` chỉ có true/false. Dùng `double` cho phép khoản chi có phần lẻ,
dù tiền đồng thường là số nguyên. Chọn kiểu theo miền dữ liệu, không theo thói quen.

Tên tốt như `dailyBudget` giúp đọc mã mà không đoán. Tránh `x`, `a1` ngoài bài toán
toán rất ngắn. Dart là strongly typed: sau khi biến có kiểu String, không thể gán int.

```dart
var amount = 25000; // Dart suy luận int
// amount = 'hai mươi lăm nghìn'; // lỗi kiểu
```

`var` không có nghĩa biến đổi kiểu tùy ý; nó yêu cầu compiler suy luận kiểu từ vế phải.

### 6.2. `var`, khai báo kiểu, `final` và `const`

```dart
var total = 0.0;
final studentName = 'Bình';
const dailyBudget = 100000;
final openedAt = DateTime.now();
```

- Khai báo kiểu tường minh khi nó làm ý định rõ hoặc không có giá trị khởi tạo.
- `var` phù hợp khi vế phải cho thấy kiểu rõ.
- `final` gán một lần; giá trị có thể chỉ biết lúc chạy.
- `const` là hằng compile-time; compiler phải biết giá trị trước khi chạy.

`DateTime.now()` không thể const vì thời gian chỉ biết lúc chạy, nhưng final hợp lệ.
`final List` không làm danh sách bất biến: ta không thể gán list khác nhưng vẫn có
thể thêm phần tử. Muốn collection const, tạo `const <int>[...]`.

### 6.3. Toán tử và biểu thức

Biểu thức tạo giá trị. `+ - * / ~/ %` là toán tử số; `== != > >= < <=` so sánh;
`&& || !` kết hợp logic; `=` gán; `+=` cộng rồi gán.

```dart
final total = breakfast + bus + materials;
final remaining = dailyBudget - total;
final isOverBudget = total > dailyBudget;
```

`/` trả double; `~/` chia lấy phần nguyên; `%` lấy phần dư. Dùng ngoặc khi thứ tự
không hiển nhiên. Không so double tính toán bằng `==` trong bài toán cần độ chính
xác cao; sai số floating point sẽ được nhắc khi phù hợp.

### 6.4. Chuỗi và nội suy

```dart
final report = '$studentName đã chi ${total.toStringAsFixed(0)} đồng.';
```

`$name` chèn biến; `${expression}` chèn biểu thức. `toStringAsFixed(0)` định dạng
hiển thị, không thay đổi giá trị total. Tách dữ liệu khỏi trình bày giúp sau này
đổi cách hiển thị mà không sửa phép tính.

Chuỗi nhiều dòng dùng ba dấu nháy. Raw string `r'...'` không xử lý escape/interpolation,
phù hợp pattern/đường dẫn đặc biệt. Đừng nối chuỗi dài bằng nhiều `+` nếu nội suy rõ hơn.

### 6.5. Rẽ nhánh bằng `if`, toán tử ba ngôi và `switch`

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

Chương trình đánh giá từ trên xuống và chạy nhánh đúng đầu tiên. Thứ tự ngưỡng quan
trọng. Toán tử `condition ? valueA : valueB` phù hợp chọn giữa hai giá trị ngắn;
không dùng cho nhiều nhánh lồng nhau khó đọc.

`switch` phù hợp so khớp một giá trị/pattern với nhiều trường hợp rời rạc, chẳng hạn
loại chi tiêu. Không thay mọi if bằng switch. Khi điều kiện là khoảng số, if thường rõ.

### 6.6. Vòng lặp

```dart
final expenses = <double>[25000, 18000, 32000];
var total = 0.0;
for (final expense in expenses) {
  total += expense;
}
```

`for-in` đọc từng phần tử, phù hợp khi không cần index. Vòng `for` cổ điển phù hợp
khi cần chỉ số. `while` lặp khi chưa biết trước số lần và điều kiện còn đúng.

`break` dừng vòng; `continue` bỏ phần còn lại của lượt hiện tại. Dùng có chủ đích,
tránh nhiều điểm thoát làm luồng khó theo dõi. Vòng vô hạn thường do điều kiện không
bao giờ false hoặc quên cập nhật biến điều khiển.

### 6.7. Null safety

Trong đời sống, ghi chú có thể vắng. Dart phân biệt kiểu không null và nullable:

```dart
String requiredTitle = 'Ăn sáng';
String? optionalNote;
print(optionalNote?.length ?? 0);
```

`String` không nhận null; `String?` có thể. `?.` chỉ gọi nếu khác null; `??` cung
cấp giá trị thay thế. Toán tử `!` nói “tôi chắc chắn không null” nhưng không kiểm
chứng; nếu sai, chương trình lỗi runtime. Người mới nên ưu tiên kiểm tra hoặc `??`.

```dart
if (optionalNote != null) {
  print(optionalNote.length); // được promote thành String trong nhánh
}
```

Null khác chuỗi rỗng. Null nghĩa vắng giá trị; `''` là một chuỗi tồn tại nhưng không
có ký tự. Quy tắc nghiệp vụ quyết định trường hợp nào hợp lệ.

### 6.8. Ép kiểu, chuyển đổi và nhập/xuất

`as` khẳng định kiểu runtime, không chuyển chuỗi thành số. Dữ liệu người dùng cần parse:

```dart
final parsed = double.tryParse('25000');
if (parsed == null) {
  print('Số tiền không hợp lệ.');
}
```

`parse` ném lỗi khi sai; `tryParse` trả null nên phù hợp input có thể sai. Console
input dùng `stdin.readLineSync()` từ `dart:io`; kết quả là `String?` vì luồng nhập
có thể kết thúc. `print` là output cho console, không phải widget Flutter.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

Chương trình hoàn chỉnh tối thiểu:

```dart
void main() {
  const studentName = 'Bình';
  const dailyBudget = 100000.0;
  final expenses = <double>[25000, 18000, 32000];
  var total = 0.0;

  for (final expense in expenses) {
    if (expense < 0) {
      print('Bỏ qua khoản không hợp lệ: $expense');
      continue;
    }
    total += expense;
  }

  final status = switch (total.compareTo(dailyBudget)) {
    > 0 => 'vượt ngân sách',
    0 => 'đúng ngân sách',
    _ => 'trong ngân sách',
  };
  print('$studentName đã chi ${total.toStringAsFixed(0)} đồng: $status.');
}
```

Luồng: tạo hằng/collection → khởi tạo accumulator → duyệt → validate → cộng → so
sánh → tạo status → format output. `total` phải là `0.0`, không phải `0`, để kiểu
double phù hợp phép cộng. Switch expression trả một giá trị; `_` là trường hợp còn lại.

## 8. VÍ DỤ THỰC TẾ CÓ HƯỚNG DẪN

1. **Một khoản:** khai báo `lunch`, in giá trị; thay và quan sát.
2. **Nhiều khoản:** List và for; dự đoán total trên giấy.
3. **Dữ liệu sai:** thêm `-5000`, dùng continue; xác nhận total không giảm.
4. **Ngân sách:** thêm if/switch; thử dưới, bằng, trên ngưỡng.
5. **Báo cáo:** nội suy và định dạng; không sửa dữ liệu để phục vụ hiển thị.
6. **Refactor chuẩn bị:** nhận thấy đoạn tính có thể tái dùng—đó là nhu cầu Bài 03.

Mỗi bước chỉ thay một ý. Nếu output sai, quay lại checkpoint gần nhất thay vì thêm
nhiều print ngẫu nhiên.

## 9. PHÂN TÍCH MÃ NGUỒN

| Lượt | expense | total trước | Điều kiện âm | total sau |
|---:|---:|---:|---|---:|
| 1 | 25.000 | 0 | false | 25.000 |
| 2 | 18.000 | 25.000 | false | 43.000 |
| 3 | 32.000 | 43.000 | false | 75.000 |

Input là constants/list; processing là validation, accumulation, comparison; output
là String đến console. `main` là hàm duy nhất; không có callback. Thêm phần tử làm
số lượt tăng tự động—đây là lợi ích so với ba phép cộng hard-code.

## 10. SO SÁNH VÀ LỰA CHỌN

| Lựa chọn | Ưu điểm | Hạn chế | Dùng khi |
|---|---|---|---|
| Kiểu tường minh | Ý định rõ | Dài hơn | API, biến chưa khởi tạo |
| `var` | Ngắn, vẫn type-safe | Có thể khó đọc nếu vế phải mơ hồ | Kiểu rõ từ constructor/literal |
| `final` | Ngăn gán lại | Object bên trong có thể mutable | Giá trị chỉ biết runtime |
| `const` | Hằng compile-time, tối ưu/canonical | Không nhận runtime value | Cấu hình cố định |
| `for-in` | Dễ đọc | Không có index trực tiếp | Duyệt mọi phần tử |
| `while` | Linh hoạt | Dễ lặp vô hạn | Lặp đến khi điều kiện đổi |

## 11. LỖI THƯỜNG GẶP

### Sai kiểu gán

```dart
int amount = '25000';
```

Thông báo cho biết String không gán được int. Sửa bằng `int.tryParse`, không dùng
`as int`. Phòng tránh: xác định ranh giới input text và model số.

### Cộng double vào int accumulator

```dart
var total = 0;
total += 12.5;
```

`total` được suy luận int. Khởi tạo `0.0` hoặc khai báo `double total = 0`.

### Dùng `!` để dập cảnh báo null

```dart
String? input;
print(input!.length);
```

Code compile nhưng runtime crash. Sửa bằng kiểm tra, `?.` hoặc `??` theo nghiệp vụ.

### Vòng lặp không kết thúc

```dart
var count = 0;
while (count < 3) { print(count); }
```

Quên tăng count. Dừng chương trình, tìm biến điều khiển và bảo đảm mỗi lượt tiến đến
điều kiện kết thúc.

## 12. KIẾN THỨC CẦN GHI NHỚ

- Kiểu bảo vệ thao tác hợp lệ; `var` vẫn có kiểu cố định.
- `final` khác `const` ở thời điểm biết giá trị.
- Biểu thức tạo giá trị; nhánh chọn đường; vòng lặp lặp xử lý.
- Nullable là quyết định mô hình dữ liệu, không phải phiền toái để dùng `!`.
- Parse chuyển text thành số; `as` không làm việc đó.
- Bảng truy vết là công cụ debug trước khi dùng debugger.

## 13. CÂU HỎI TỰ KIỂM TRA

1. `const now = DateTime.now()` đúng không? **Không; giá trị chỉ biết runtime.**
2. `var value = 1; value = 1.5;`? **Lỗi vì value được suy luận int.**
3. `String?` khác `String`? **Kiểu đầu cho phép null.**
4. Dự đoán `for (var i=0;i<3;i++) print(i)`: **0, 1, 2.**
5. Vì sao `tryParse` hợp input hơn `parse`? **Cho phép xử lý sai mà không ném lỗi.**
6. Tìm lỗi logic: kiểm tra `total >= 0` để xác định vượt ngân sách. **So nhầm mốc;
   phải so dailyBudget.**

## 14. BÀI TẬP BỐN MỨC

- **Làm quen:** đổi dữ liệu/ngân sách, thêm một khoản và bảng truy vết.
- **Củng cố:** hoàn thành nhánh ba trạng thái, sửa bốn lỗi kiểu/null/vòng lặp.
- **Vận dụng:** xây tính tiền điện hoặc điểm chuyên cần với input sai.
- **Mở rộng:** đọc console, phân loại khoản, tìm lớn nhất, tính tỷ lệ, refactor chuẩn
  bị tách hàm nhưng chưa xem đáp án Bài 03.

## 15. KẾT NỐI BÀI TIẾP THEO

Chương trình tính đúng nhưng mọi bước nằm trong `main`. Nếu ứng dụng cần tính tổng
ở ba màn hình, ta sẽ sao chép. Khi công thức đổi, lỗi xuất hiện nhiều nơi. Bài 03
đặt câu hỏi: **làm sao đóng gói một phép xử lý có tên, đầu vào và đầu ra để tái dùng
và kiểm thử?**

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

- Bảng truy vết biến như phần 9, dùng màu đánh dấu total thay đổi.
- Sơ đồ `input→validation→processing→output`, chú thích null tại ranh giới input.
- Hình so sánh `final`/`const` theo timeline compile/runtime.

Tự học bằng cách dự đoán 5 đoạn mã trước khi chạy. Nhật ký phải ghi ít nhất một lỗi
compile-time và một lỗi logic. Bạn sẵn sàng khi tự viết được báo cáo tương tự với
bối cảnh mới mà không sao chép toàn bộ ví dụ.
