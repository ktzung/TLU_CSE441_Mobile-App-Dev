# LAB 03 – XÂY BỘ XỬ LÝ ĐIỂM SINH VIÊN

## 1. BỐI CẢNH VÀ SẢN PHẨM

Cô Minh cần tính điểm theo trọng số bài tập 20%, giữa kỳ 30%, cuối kỳ 50%, từ chối
điểm ngoài 0–10, xếp loại và tạo báo cáo. Quy tắc phải nằm ở một nơi để thay đổi
không gây lệch giữa sinh viên. Sản phẩm console có pure functions và unit tests.

Output mẫu:

```text
An Nguyễn | Điểm: 8.0 | Xếp loại: Khá
```

## 2. MỤC TIÊU

Thiết kế chữ ký hàm; dùng named/required/default; tách validation–calculation–
classification–presentation; dùng callback; viết test bình thường, biên và lỗi;
đọc call stack và analyzer.

## 3. CHUẨN BỊ

```powershell
dart create -t console-full grade_tool
cd grade_tool
dart pub add dev:test
dart test
```

Template console-full có `lib/`, `bin/`, `test/`. Logic đặt `lib/grade_tool.dart`,
entry point đặt `bin/grade_tool.dart`, test đặt `test/grade_tool_test.dart`. Nếu dùng
package tham chiếu, chạy từ `source_code/dart_foundations`.

## 4. PHÂN TÍCH VÀ THIẾT KẾ

Input: tên và ba double. Quy tắc: mỗi điểm [0,10], trọng số tổng 1. Output: average,
classification, report. Ngoại lệ: NaN/out-of-range. Luồng:

```text
main → validate each → calculateAverage → classify → buildReport → print
```

Mỗi hàm chỉ biết phần cần thiết; hàm logic không đọc console/print.

## 5. QUY TRÌNH TỪNG BƯỚC

### BƯỚC 1 – Hàm validation

Trong `lib/grade_tool.dart`:

```dart
bool isValidScore(double score) =>
    score.isFinite && score >= 0 && score <= 10;
```

Kết quả true cho 0/10, false cho -1/11/NaN. `isFinite` loại infinity/NaN. Điểm
dừng: viết test cho năm giá trị trước bước 2. Lỗi cố ý: dùng `||` giữa hai ngưỡng;
0–10 hầu như luôn true—test -1/11 phát hiện.

### BƯỚC 2 – Tính trung bình

```dart
double calculateAverage({
  required double assignment,
  required double midterm,
  required double finalExam,
}) {
  final scores = [assignment, midterm, finalExam];
  if (scores.any((score) => !isValidScore(score))) {
    throw ArgumentError.value(scores, 'scores', 'Mỗi điểm phải từ 0 đến 10.');
  }
  return assignment * .2 + midterm * .3 + finalExam * .5;
}
```

Dự đoán toàn 10→10; toàn 0→0; 9/7.5/8→8.05. Điểm dừng: kết quả sai không được
sửa bằng làm tròn; kiểm tra công thức/trọng số. Thử bỏ finalExam tại lời gọi và đọc
lỗi required parameter.

### BƯỚC 3 – Xếp loại

```dart
String classify(double average) {
  if (average >= 8.5) return 'Giỏi';
  if (average >= 7) return 'Khá';
  if (average >= 5) return 'Đạt';
  return 'Cần cố gắng';
}
```

Test 4.99/5, 6.99/7, 8.49/8.5. Lỗi cố ý: chuyển `>=5` lên đầu; điểm 9 bị phân loại
Đạt vì nhánh đầu đúng. Điểm dừng: mọi cặp biên đúng.

### BƯỚC 4 – Báo cáo

```dart
String buildReport({
  required String studentName,
  required double average,
  int decimalPlaces = 1,
  String Function(double) classifier = classify,
}) {
  final cleanName = studentName.trim();
  if (cleanName.isEmpty) throw ArgumentError('Tên không được rỗng.');
  return '$cleanName | Điểm: ${average.toStringAsFixed(decimalPlaces)} '
      '| Xếp loại: ${classifier(average)}';
}
```

Default callback `classify` cho phép thay policy. Hàm trả String để test. Thử callback
`(_) => 'Hoàn thành'`; phép tính không đổi. Điểm dừng: input tên chỉ khoảng trắng bị từ chối.

### BƯỚC 5 – Ghép ở entry point

```dart
import 'package:grade_tool/grade_tool.dart';

void main() {
  final average = calculateAverage(
    assignment: 9,
    midterm: 7.5,
    finalExam: 8,
  );
  print(buildReport(studentName: 'An Nguyễn', average: average));
}
```

`main` điều phối, không chứa công thức. Chạy `dart run`, đối chiếu 8.1 nếu làm tròn
một chữ số (8.05 làm tròn theo implementation). Không hard-code kỳ vọng thiếu kiểm tra.

### BƯỚC 6 – Unit tests

```dart
import 'package:test/test.dart';
import 'package:grade_tool/grade_tool.dart';

void main() {
  group('calculateAverage', () {
    test('toàn điểm 10 trả 10', () {
      expect(
        calculateAverage(assignment: 10, midterm: 10, finalExam: 10),
        10,
      );
    });
    test('điểm sai ném ArgumentError', () {
      expect(
        () => calculateAverage(assignment: -1, midterm: 8, finalExam: 8),
        throwsArgumentError,
      );
    });
  });
}
```

Thêm test ngưỡng classify và report. `expect(() => ...)` truyền callback để framework
quan sát exception; nếu gọi trực tiếp, exception xảy ra trước expect.

### BƯỚC 7 – Kiểm tra chất lượng

```powershell
dart format .
dart analyze
dart test
dart run
```

Điểm dừng cuối: analyzer sạch, mọi test pass, output đúng. So file tham chiếu sau
khi tự hoàn thành; chấp nhận cấu trúc khác nếu hợp đồng/test tương đương.

## 6. PHÂN TÍCH LUỒNG

Input ba score đi vào calculation; List.any gọi callback validation và dừng sớm khi
sai; average đi vào classify/report; chỉ main print. Khi test calculation, console
không liên quan. Nếu đổi format báo cáo, test công thức không phải sửa.

## 7. KIỂM THỬ SẢN PHẨM

| Ca | Input | Mong đợi |
|---|---|---|
| T01 | 10/10/10 | 10, Giỏi |
| T02 | 0/0/0 | 0, Cần cố gắng |
| T03 | average 4.99/5 | Cần cố gắng/Đạt |
| T04 | 6.99/7 | Đạt/Khá |
| T05 | 8.49/8.5 | Khá/Giỏi |
| T06 | -1 hoặc 11 | ArgumentError |
| T07 | tên rỗng/khoảng trắng | ArgumentError |
| T08 | custom classifier | report dùng policy mới |

## 8. LỖI THƯỜNG GẶP

- Trọng số tổng khác 1: toàn 10 không ra 10; thêm invariant test.
- Đảo assignment/final ở positional: chuyển named.
- Test exception gọi hàm trực tiếp: bọc callback.
- classify kiểm tra thấp trước: test biên và sắp cao→thấp.
- buildReport tự print: khó test; trả String.
- Biến average undefined ngoài block: kiểm tra scope và nơi khai báo.

## 9. BÀI TẬP MỞ RỘNG

1. Optional bonus mặc định 0 và clamp 10, giải thích chính sách.
2. Weight record/config có validation tổng gần 1.
3. Xử lý List sinh viên bằng map.
4. Callback classifier pass/fail cho môn khác.
5. Parameterized tests cho bảng ngưỡng.
6. Chuyển bối cảnh sang đơn hàng: subtotal/discount/tax/report.

## 10. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyzer/test | 15 | Sạch, test pass | Test có cấu trúc và mô tả rõ |
| Hàm lõi | 25 | Tính/xếp loại đúng | Hợp đồng và mọi biên đúng |
| Validation/lỗi | 15 | Sai bị từ chối | NaN/tên rỗng/exception test tốt |
| Output | 10 | Báo cáo đúng | Tùy biến format/policy |
| Phân rã | 20 | Trách nhiệm tách | Pure, dependency rõ |
| Style/giải thích | 10 | Tên/format tốt | Call graph và lý do quyết định |
| Mở rộng | 5 | Một mở rộng | Có test |

## 11. ĐÁP ÁN VÀ NỘP BÀI

Nộp `lib/bin/test`, output, call graph và nhật ký một lỗi. Lời giải dùng class chưa
cần thiết nhưng không sai nếu giải thích; mục tiêu là làm chủ hàm. Tự đánh giá: có
thể viết chữ ký trước thân, nói parameter/argument, truyền callback thay vì gọi nó,
và chỉ ra ca test bắt lỗi ngưỡng. Nếu chưa, sửa trước Bài 04.
