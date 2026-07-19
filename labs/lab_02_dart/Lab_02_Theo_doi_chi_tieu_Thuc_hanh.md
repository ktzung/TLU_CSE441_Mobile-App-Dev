# LAB 02 – XÂY CÔNG CỤ THEO DÕI CHI TIÊU CÁ NHÂN

## 1. TÊN VÀ BỐI CẢNH

Bình cần một chương trình console tính tổng chi tiêu trong ngày, so với ngân sách
và không chấp nhận dữ liệu âm hoặc text sai. Phiên bản tối thiểu dùng dữ liệu khai
báo trong mã; phần mở rộng đọc từ bàn phím.

## 2. MỤC TIÊU

Bạn sẽ tạo package Dart, chọn kiểu, dùng final/const, List, vòng lặp, điều kiện,
null safety/tryParse, định dạng output, lập bảng truy vết và kiểm tra ca biên.

## 3. SẢN PHẨM MẪU

```text
=== CHI TIÊU CỦA BÌNH ===
Ngân sách: 100000 đồng
Số khoản hợp lệ: 3
Tổng chi: 75000 đồng
Còn lại: 25000 đồng
Trạng thái: trong ngân sách
```

Nếu list có `-5000`, chương trình báo bỏ qua. Nếu tổng đúng 100.000, trạng thái phải
là “đúng ngân sách”, không phải “vượt”.

## 4. CHUẨN BỊ MÔI TRƯỜNG

```powershell
dart --version
dart create -t console expense_tracker
cd expense_tracker
dart run
```

Hoặc dùng package tham chiếu `source_code/dart_foundations`. `dart create` sinh
pubspec và file bin; chạy tại thư mục chứa pubspec. Kết quả đúng là chương trình mẫu
in ra console. Nếu không tìm thấy Dart, kiểm tra Flutter SDK/PATH như Lab 01.

## 5. PHÂN TÍCH YÊU CẦU

Input: tên, ngân sách dương, nhiều khoản. Processing: bỏ khoản âm, cộng hợp lệ, đếm,
so sánh, tính còn/vượt. Output: báo cáo. Ca ngoại lệ: list rỗng, khoản 0, âm, tổng
bằng ngưỡng, text không parse. Chưa lưu file/database.

## 6. THIẾT KẾ GIẢI PHÁP

```text
constants/name/budget + List<double>
              ↓
for-in → expense < 0? → bỏ qua : cộng total + tăng validCount
              ↓
compare total/budget → status + difference
              ↓
String interpolation → console
```

File chính: `bin/expense_tracker.dart`. Ở lab này giữ trong một file để thấy nhu
cầu tách hàm ở Bài 03.

## 7. QUY TRÌNH THỰC HIỆN

### BƯỚC 1 – Khai báo dữ liệu đầu tiên

```dart
void main() {
  const studentName = 'Bình';
  const dailyBudget = 100000.0;
  final expenses = <double>[25000, 18000, 32000];
  print('$studentName có ${expenses.length} khoản chi.');
}
```

**Kết quả:** 3 khoản. `const` dùng cho cấu hình cố định; List là final vì object
tạo runtime và ta không gán list khác. **Điểm dừng:** code compile; tự thêm khoản
ăn tối và dự đoán length.

### BƯỚC 2 – Cộng bằng vòng lặp

```dart
var total = 0.0;
for (final expense in expenses) {
  total += expense;
}
print('Tổng: ${total.toStringAsFixed(0)} đồng');
```

Trước khi chạy, lập bảng total 0→25000→43000→75000. **Lỗi cố ý:** đổi `0.0` thành
`0`, thêm khoản 12.5 và đọc lỗi kiểu. **Điểm dừng:** output bằng tính tay.

### BƯỚC 3 – Loại dữ liệu âm

```dart
var validCount = 0;
for (final expense in expenses) {
  if (expense < 0) {
    print('Bỏ qua khoản không hợp lệ: $expense');
    continue;
  }
  total += expense;
  validCount++;
}
```

Khi thay vòng cũ, nhớ chỉ khởi tạo/cộng một lần; nếu để cả hai vòng, total bị gấp
đôi. Thử thêm `-5000`; total phải không đổi. Quy tắc lab chấp nhận 0; trong sản phẩm
thật có thể quyết định khác.

### BƯỚC 4 – Phân loại ngân sách

```dart
late final String status;
if (total > dailyBudget) {
  status = 'vượt ngân sách';
} else if (total == dailyBudget) {
  status = 'đúng ngân sách';
} else {
  status = 'trong ngân sách';
}
final difference = dailyBudget - total;
```

`late final` được gán đúng một lần ở mọi nhánh. Có thể tránh late bằng switch
expression như bài giảng. **Kiểm tra:** 75k, 100k, 120k. Nếu vượt, difference âm;
label báo cáo cần nói “vượt” thay vì “còn lại”.

### BƯỚC 5 – In báo cáo hoàn chỉnh

```dart
print('=== CHI TIÊU CỦA ${studentName.toUpperCase()} ===');
print('Ngân sách: ${dailyBudget.toStringAsFixed(0)} đồng');
print('Số khoản hợp lệ: $validCount');
print('Tổng chi: ${total.toStringAsFixed(0)} đồng');
print(difference >= 0
    ? 'Còn lại: ${difference.toStringAsFixed(0)} đồng'
    : 'Vượt: ${(-difference).toStringAsFixed(0)} đồng');
print('Trạng thái: $status');
```

Dấu trừ trước difference biến số âm thành độ lớn vượt. Toán tử ba ngôi chỉ chọn
hai chuỗi ngắn. **Điểm dừng:** báo cáo không hiển thị “Còn lại: -20000”.

### BƯỚC 6 – Nhập một khoản từ console

```dart
import 'dart:io';

stdout.write('Nhập một khoản chi: ');
final raw = stdin.readLineSync();
final amount = double.tryParse(raw ?? '');
if (amount == null || amount < 0) {
  print('Dữ liệu không hợp lệ.');
} else {
  print('Đã nhận ${amount.toStringAsFixed(0)} đồng.');
}
```

Đây là bước mở rộng có hướng dẫn. Input là nullable String; `?? ''` cho tryParse
giá trị an toàn. Không dùng `raw!` vì luồng nhập có thể kết thúc.

### BƯỚC 7 – Kiểm tra chất lượng

```powershell
dart format .
dart analyze
dart run bin\expense_tracker.dart
```

Analyzer cần “No issues found”. So sánh file tham chiếu
`source_code/dart_foundations/bin/bai_02_chi_tieu.dart`, nhưng chỉ sau khi đã tự làm.

## 8. BẢNG TRUY VẾT VÀ ĐIỂM DỪNG

| Lượt | expense | total trước | hợp lệ | total sau | validCount |
|---:|---:|---:|---|---:|---:|
| 1 | 25000 | 0 | có | 25000 | 1 |
| 2 | -5000 | 25000 | không | 25000 | 1 |
| 3 | 18000 | 25000 | có | 43000 | 2 |

Nếu chương trình khác bảng, kiểm tra có hai vòng cùng cộng, total khởi tạo ở sai vị
trí hay continue đặt sau phép cộng.

## 9. KIỂM THỬ SẢN PHẨM

| Ca | Dữ liệu | Mong đợi |
|---|---|---|
| T01 | `[25000,18000,32000]`, 100k | 75k, trong, còn 25k |
| T02 | `[]` | 0, 0 khoản, trong |
| T03 | `[100000]` | đúng ngân sách |
| T04 | `[120000]` | vượt 20k |
| T05 | `[-1,20000]` | cảnh báo, tổng 20k |
| T06 | `[0]` | hợp lệ theo quy tắc lab |
| T07 | input `abc` | báo sai, không crash |
| T08 | input rỗng/EOF | báo sai, không null crash |

## 10. LỖI THƯỜNG GẶP

- `A value of type 'double' can't be assigned to int`: accumulator suy luận int;
  sửa kiểu, không làm tròn dữ liệu để né lỗi.
- Tổng gấp đôi: còn vòng cộng cũ sau khi thêm validation.
- Sai trạng thái bằng ngưỡng: dùng `>` và nhánh `==`, không dùng `>=` cho vượt.
- `FormatException`: dùng `parse` với text sai; chuyển `tryParse` và xử lý null.
- Chương trình chờ mãi: vòng while nhập không có điều kiện thoát; thêm sentinel rõ.

## 11. BÀI TẬP MỞ RỘNG

1. Giao diện console có đường phân cách/định dạng dễ đọc.
2. Lưu category cùng amount bằng record, thống kê từng category.
3. Nhập nhiều khoản đến khi người dùng gõ `x`.
4. Cảnh báo khi một khoản vượt 50% ngân sách.
5. Refactor dự kiến thành `calculateTotal` và `buildReport`; thực hiện sau Bài 03.
6. Chuyển bối cảnh sang tiền điện: bậc giá, input sai và báo cáo.

## 12. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyzer | 15 | Chạy, analyzer sạch | Hướng dẫn tái lập rõ |
| Tính toán/chức năng | 25 | Tổng/status/difference đúng | Đúng mọi ca biên |
| Validation/lỗi | 15 | Âm/text sai không crash | Thông báo cụ thể, EOF/rỗng đúng |
| Output/UX | 15 | Báo cáo đọc được | Không số âm gây hiểu nhầm, format tốt |
| Tổ chức mã | 15 | Tên/kiểu hợp lý | Chuẩn bị refactor có lý do |
| Truy vết/giải thích | 10 | Có bảng và giải thích | Dùng bảng tìm lỗi thật |
| Mở rộng | 5 | Một mở rộng đúng | Có test và lý do |

## 13. ĐÁP ÁN, NỘP BÀI VÀ TỰ ĐÁNH GIÁ

Đáp án lõi nằm ở file tham chiếu; lời giải dùng switch hoặc if đều đúng. Nộp source,
output T01/T04/T07, bảng truy vết và nhật ký lỗi. Tự kiểm tra: giải thích được kiểu
của mọi biến, sự khác nhau final/const, lý do tryParse và thứ tự mỗi vòng. Nếu chỉ
đọc được mã nhưng không dự đoán total, hãy làm lại bảng trước Bài 03.
