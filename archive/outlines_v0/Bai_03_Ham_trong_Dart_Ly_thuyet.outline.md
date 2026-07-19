# BÀI 03 – HÀM TRONG DART

## 1. Bối cảnh, mục tiêu, bản đồ

2 giờ; cần Bài 02. Chi sao chép công thức tính điểm cho từng sinh viên; khi đổi
trọng số phải sửa nhiều nơi. Hàm là một máy nhỏ có đầu vào, xử lý và đầu ra.
Bạn sẽ khai báo/gọi hàm, chọn tham số, return, callback và scope; phân rã bài toán.

## 2. Khám phá cú pháp

```dart
double calculateAverage({
  required double assignment,
  required double midterm,
  required double finalExam,
}) => assignment * .2 + midterm * .3 + finalExam * .5;
```

`double` đầu là kiểu trả về; tham số trong `{}` là named; `required` buộc truyền.
Positional ngắn nhưng dễ đảo; named tự mô tả. Optional nullable dùng `String? note`;
giá trị mặc định dùng `{double bonus = 0}`. Anonymous function phù hợp thao tác cục
bộ như `scores.map((score) => score + 0.5)`. Callback là hàm được truyền để nơi khác gọi.

## 3. Luồng và scope

Lệnh gọi tính biểu thức đối số → tạo biến tham số cục bộ → chạy thân hàm → trả kết
quả → tiếp tục tại nơi gọi. Biến trong hàm không tồn tại ngoài hàm. Hàm nên làm
một việc, có tên theo hành động và hạn chế thay đổi biến toàn cục.

## 4. Ví dụ, lựa chọn và lỗi

Chạy `bin/bai_03_tinh_diem.dart`: `main → calculateAverage → classify → print`.
Arrow phù hợp một biểu thức; thân `{}` phù hợp nhiều bước. Lỗi `Too few positional
arguments` nghĩa là lời gọi thiếu đối số. Lỗi logic thường gặp là trọng số không
tổng bằng 1; kiểm tra bằng test biên 0 và 10.

## 5. Tự kiểm tra và bài tập

- Vì sao named parameter giảm lỗi? Vì tên xuất hiện tại lời gọi.
- Điều gì xảy ra nếu quên `return` trong hàm `double`? Analyzer báo thiếu giá trị.
- Mức 1: đổi trọng số. Mức 2: thêm `isValidScore`.
- Mức 3: bộ xử lý đơn hàng; Mức 4: truyền callback tính giảm giá.

## 6. Ghi nhớ, sản phẩm, kết nối

Hàm giảm lặp và tạo điểm kiểm thử. Đầu vào/đầu ra rõ giúp bảo trì. Khi có hàng chục
sinh viên, nhiều biến/hàm rời vẫn khó quản lý; Bài 04 gom dữ liệu và hành vi vào lớp.

## 7. Hình đề xuất

“Hàm như máy chế biến”: ba ô input → hộp `calculateAverage` → output; bên dưới là
call stack `main/calculateAverage`, không dùng hình trang trí.
