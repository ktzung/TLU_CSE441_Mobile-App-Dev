# BÀI 03 – HÀM TRONG DART

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | Biến, kiểu, toán tử, rẽ nhánh, vòng lặp và null safety ở Bài 02 |
| Công cụ | Dart 3.12.x, VS Code, package `test` |
| Sản phẩm | Bộ xử lý điểm có validation, tính trung bình, xếp loại và báo cáo |
| Vị trí | Chuyển từ mã tuần tự sang phân rã; nền cho method, callback và kiến trúc |

## 2. CÂU CHUYỆN MỞ ĐẦU

Công cụ chi tiêu chạy đúng. Chi thử áp dụng cách đó cho điểm sinh viên: khai báo ba
điểm, kiểm tra 0–10, tính trọng số, xếp loại và in báo cáo. Khi xử lý sinh viên thứ
hai, Chi sao chép toàn bộ. Giảng viên đổi trọng số cuối kỳ từ 50% thành 40%; một bản
sao được sửa, bản kia bị quên. Hai sinh viên cùng dữ liệu lại nhận kết quả khác.

Vấn đề không phải thiếu câu lệnh mới mà là **cách tổ chức**. Một phép xử lý cần có
tên, đầu vào, đầu ra và một nơi duy nhất để sửa. Hàm xuất hiện từ nhu cầu đó. Cuối
bài, nhóm biến khối mã dài thành các “máy nhỏ” có thể gọi, kiểm tra và kết hợp.

## 3. MỤC TIÊU HỌC TẬP

- **Nhận biết:** tên, kiểu trả về, tham số, đối số, thân hàm và lời gọi.
- **Giải thích:** phân biệt positional/named, required/optional/default, return/void,
  scope, pure function và side effect.
- **Áp dụng:** viết arrow function, anonymous function và callback đơn giản.
- **Phân tích:** vẽ call stack, xác định input–processing–output và lỗi do phạm vi.
- **Tạo:** phân rã công cụ tính điểm thành hàm nhỏ có test ca biên.

## 4. BẢN ĐỒ KIẾN THỨC

```text
Mã lặp / bài toán lớn
  → xác định trách nhiệm
  → khai báo hàm: output name(parameters) { body }
      ├─ cách truyền: positional / named
      ├─ mức bắt buộc: required / optional / default
      ├─ kết quả: return / void
      ├─ phạm vi: local / enclosing / top-level
      └─ hành vi truyền được: anonymous function / callback
  → gọi hàm → test → kết hợp thành luồng lớn
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
final anAverage = 9 * .2 + 7.5 * .3 + 8 * .5;
final binhAverage = 8 * .2 + 6.5 * .3 + 7 * .5;
```

Công thức bị lặp. Tên số 9/7.5/8 không xuất hiện tại vị trí gọi nên dễ đảo. Không có
điểm duy nhất để validation hoặc đổi trọng số. Ta cần trừu tượng hóa phần thay đổi
(điểm) và giữ quy tắc ở một nơi (hàm).

## 6. KHÁM PHÁ KIẾN THỨC MỚI

### 6.1. Khai báo, gọi và trả kết quả

```dart
double calculateAverage(double assignment, double midterm, double finalExam) {
  return assignment * .2 + midterm * .3 + finalExam * .5;
}

void main() {
  final average = calculateAverage(9, 7.5, 8);
  print(average);
}
```

`double` trước tên là kiểu trả; ba biến trong khai báo là parameters; 9, 7.5, 8 ở
lời gọi là arguments. Runtime đánh giá đối số → tạo frame với biến tham số → chạy
thân → return giá trị → tiếp tục lời gọi. Hàm có kiểu non-nullable phải trả giá trị
trên mọi đường. `void` dùng khi không có kết quả có ý nghĩa, thường cho side effect.

### 6.2. Positional và named parameters

Lời gọi trên ngắn nhưng `calculateAverage(9, 7.5, 8)` không tự mô tả thứ tự. Named
parameters làm ý nghĩa hiện tại lời gọi:

```dart
double calculateAverage({
  required double assignment,
  required double midterm,
  required double finalExam,
}) {
  return assignment * .2 + midterm * .3 + finalExam * .5;
}

final result = calculateAverage(
  assignment: 9,
  midterm: 7.5,
  finalExam: 8,
);
```

Named arguments có thể đổi thứ tự; `required` buộc truyền. Positional hợp hàm toán
ngắn có thứ tự tự nhiên; named hợp nhiều giá trị cùng kiểu hoặc ý nghĩa dễ nhầm.

### 6.3. Optional, nullable và giá trị mặc định

```dart
String buildReport(
  String name, {
  String? note,
  int decimalPlaces = 1,
}) { ... }
```

Named parameter không required phải nullable hoặc có default. Default phải là
compile-time constant. Optional positional đặt trong `[]`, nhưng lạm dụng làm lời
gọi khó đọc. Không dùng null để biểu diễn một lựa chọn có default rõ.

### 6.4. Arrow function

```dart
bool isValidScore(double score) => score >= 0 && score <= 10;
```

`=> expression` ngầm trả giá trị của **một biểu thức**. Dùng cho logic ngắn, rõ;
không nhồi điều kiện dài để giảm số dòng. Thân `{}` phù hợp validation nhiều bước,
biến trung gian hoặc log.

### 6.5. Khái niệm First-class functions, Anonymous function và Callback

Trong Dart, hàm được coi là **First-class citizen (Công dân hạng nhất)**. Điều này có nghĩa là hàm cũng chỉ là một giá trị (giống như số hay chuỗi). Bạn có thể gán hàm cho một biến, truyền hàm vào một hàm khác (làm đối số), hoặc trả về một hàm từ một hàm khác.

```dart
final scores = <double>[6, 8, 9];
final rounded = scores.map((score) => score.round()).toList();
```

`(score) => ...` là một hàm không tên (Anonymous function), dùng tại chỗ. Hàm `map` nhận hàm này như một đối số (Callback) và gọi lại nó cho mỗi phần tử.

```dart
List<String> createReports(
  List<double> scores,
  String Function(double) classify,
) => scores.map((score) => '$score: ${classify(score)}').toList();
```

Kiểu callback `String Function(double)` đọc từ trong ra: hàm nhận double, trả String. Callback giúp thay đổi hành vi xếp loại từ bên ngoài mà không phải sửa logic bên trong hàm `createReports`.

### 6.6. Phạm vi biến và Closure (Deep Dive)

Biến local chỉ tồn tại trong block/hàm. Top-level tồn tại rộng và dễ tạo phụ thuộc ẩn. 

> [!NOTE]
> **Deep Dive: Closure và rò rỉ bộ nhớ (Memory Leak)**
> 
> Khái niệm **Closure** chỉ việc một hàm con ghi nhớ (capture) môi trường xung quanh nó (các biến bên ngoài) tại thời điểm nó được tạo ra, ngay cả khi hàm cha đã kết thúc.
> ```dart
> Function makeAdder(int addBy) {
>   // Biến addBy sẽ được closure "bắt" lại
>   return (int i) => i + addBy; 
> }
> final add2 = makeAdder(2);
> print(add2(3)); // Ra 5. Mặc dù makeAdder đã chạy xong, addBy (2) vẫn sống trong add2.
> ```
> Cảnh báo: Việc Closure giữ lại context này rất mạnh mẽ nhưng nếu bạn vô tình capture các đối tượng quá lớn (ví dụ cả một màn hình `BuildContext`), nó sẽ không bị thu hồi bởi Garbage Collector, dẫn đến **rò rỉ bộ nhớ (Memory Leak)** cực kỳ nghiêm trọng trong Flutter.

Khi viết hàm, **tuyệt đối không đọc/ghi biến global**. Input rõ ràng thông qua tham số làm hàm dễ hiểu, thuần khiết (Pure function) và dễ viết Unit Test hơn.

### 6.7. Phân rã và trách nhiệm

Tách theo lý do thay đổi: `isValidScore` biết quy tắc hợp lệ; `calculateAverage`
biết trọng số; `classify` biết ngưỡng; `buildReport` biết trình bày. Không tách mỗi
dòng thành hàm vô nghĩa. Một hàm tốt có tên hành động, abstraction level nhất quán,
ít side effect và hợp đồng rõ.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
bool isValidScore(double score) => score >= 0 && score <= 10;

double calculateAverage({
  required double assignment,
  required double midterm,
  required double finalExam,
}) {
  final scores = [assignment, midterm, finalExam];
  if (scores.any((score) => !isValidScore(score))) {
    throw ArgumentError('Điểm phải nằm trong khoảng 0–10.');
  }
  return assignment * .2 + midterm * .3 + finalExam * .5;
}

String classify(double average) {
  if (average >= 8.5) return 'Giỏi';
  if (average >= 7) return 'Khá';
  if (average >= 5) return 'Đạt';
  return 'Cần cố gắng';
}
```

Ngưỡng kiểm tra từ cao xuống; đảo thứ tự làm điểm 9 vào nhánh `>=5` sớm. Hàm ném
ArgumentError vì caller vi phạm hợp đồng. Trong UI, ta thường validate trước để có
thông điệp thân thiện; exception vẫn bảo vệ tầng logic.

## 8. VÍ DỤ CÓ HƯỚNG DẪN

1. Tách công thức không validation; test toàn 10 cho 10.
2. Đổi sang named required; cố tình thiếu finalExam và đọc compile error.
3. Tạo isValidScore; test -1, 0, 10, 11.
4. Thêm classify; test ngay dưới/tại/trên ngưỡng.
5. Tạo buildReport chỉ trả String; main chịu trách nhiệm print.
6. Dùng callback để đổi chính sách xếp loại; chứng minh phần tính không đổi.

## 9. PHÂN TÍCH MÃ NGUỒN

```text
main
 ├─ calculateAverage
 │   ├─ List.any
 │   │   └─ callback → isValidScore (3 lần hoặc dừng sớm)
 │   └─ return average
 ├─ classify(average)
 ├─ buildReport(...)
 └─ print(report)
```

Input đi qua validation trước calculation; output số đi vào classification rồi
presentation. Không hàm tính nào tự print, nên unit test so sánh giá trị trực tiếp.

## 10. SO SÁNH VÀ LỰA CHỌN

| Cách | Ưu điểm | Hạn chế | Khi dùng |
|---|---|---|---|
| Positional | Ngắn | Dễ đảo cùng kiểu | 1–2 đối số tự nhiên |
| Named required | Tự mô tả | Dài hơn | Dữ liệu nghiệp vụ |
| Default | Caller gọn | Có thể che quyết định | Giá trị mặc định hợp lý |
| Arrow | Gọn một biểu thức | Khó đọc khi phức tạp | Predicate/mapper ngắn |
| Callback | Thay hành vi | Thêm abstraction | Framework/collection/chính sách thay được |

## 11. LỖI THƯỜNG GẶP

- `Too few positional arguments`: lời gọi thiếu/khai báo thay đổi; đọc expected/found.
- `The named parameter ... is required`: truyền đúng tên, không bỏ `required` để né.
- Hàm double thiếu return ở một nhánh: bảo đảm mọi control path trả hoặc throw.
- `Undefined name`: biến ngoài scope; truyền tham số hoặc đặt đúng scope.
- Logic ngưỡng sai do kiểm tra thấp trước cao; viết test biên.
- Gọi hàm thay vì truyền callback: `map(classify())` sai vì classify cần đối số và
  kết quả là String; `map(classify)` truyền function value.

## 12. GHI NHỚ

Hàm đóng gói trách nhiệm; parameter là input, return là output; named giảm nhầm;
optional cần nullable/default; callback là hàm được truyền; scope giảm phụ thuộc;
test biên quan trọng hơn chỉ test một ví dụ đẹp.

## 13. CÂU HỎI TỰ KIỂM TRA

1. Parameter và argument khác gì? **Biến ở khai báo/giá trị tại lời gọi.**
2. Hàm `void` có thể có `return;`? **Có, để kết thúc sớm, nhưng không trả value.**
3. Vì sao buildReport trả String tốt hơn tự print? **Tái dùng và test được.**
4. Khi nào arrow không nên dùng? **Logic nhiều bước/khó đọc.**
5. Dự đoán callback map được gọi mấy lần với 3 phần tử? **Ba, trừ API có cơ chế khác.**
6. Tìm lỗi ngưỡng và viết ca test chứng minh.

## 14. BÀI TẬP BỐN MỨC

- Làm quen: đổi trọng số, thêm default decimalPlaces.
- Củng cố: hoàn thành hàm thiếu, sửa scope và callback.
- Vận dụng: bộ xử lý đơn hàng gồm validate/subtotal/discount/report.
- Mở rộng: truyền policy callback, refactor pure functions, unit test parameterized.

## 15. KẾT NỐI BÀI TIẾP THEO

Hàm tổ chức hành vi, nhưng thông tin một sinh viên vẫn là các biến rời được truyền
qua nhiều hàm. Khi có hàng trăm sinh viên, dễ ghép nhầm tên của An với điểm của Bình.
Bài 04 mô hình hóa dữ liệu và hành vi liên quan bằng lớp và đối tượng.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Hình “hàm như máy” có named inputs, validation, output; sơ đồ call stack; bảng
positional/named. Tự học bằng cách lấy chương trình Bài 02, khoanh ba trách nhiệm,
viết chữ ký hàm trước thân. Chỉ sang bài mới khi giải thích được input/output và
viết test biên không nhìn đáp án.
