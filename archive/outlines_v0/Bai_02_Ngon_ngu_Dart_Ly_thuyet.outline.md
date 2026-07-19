# BÀI 02 – NGÔN NGỮ LẬP TRÌNH DART

## 1. Thông tin và câu chuyện

2 giờ; tiên quyết Bài 01; chạy bằng `dart run`. Bình ghi ba khoản chi nhưng không
biết đã vượt 100.000 đồng chưa. Ta cần giá trị có tên, phép tính và quyết định.

## 2. Mục tiêu và bản đồ

Bạn có thể khai báo biến đúng kiểu, phân biệt `var/final/const`, dùng toán tử,
chuỗi, nhánh, vòng lặp, null safety và truy vết giá trị.
`giá trị → biến/kiểu → biểu thức → điều kiện/vòng lặp → báo cáo`.

## 3. Trực giác và cú pháp

- Biến giống nhãn trên hộp: `double lunch = 25000;`.
- `var` suy luận kiểu; `final` gán một lần lúc chạy; `const` là hằng compile-time.
- `String? note` có thể là chuỗi hoặc `null`; `String` thì không.
- `if/else` chọn nhánh; `for` lặp qua dữ liệu; `${...}` nội suy biểu thức.

```dart
void main() {
  final expenses = <double>[25000, 18000, 32000];
  var total = 0.0;
  for (final expense in expenses) {
    if (expense >= 0) total += expense;
  }
  final status = total <= 100000 ? 'trong ngân sách' : 'vượt ngân sách';
  print('${total.toStringAsFixed(0)} đồng – $status');
}
```

Dự đoán trước khi chạy: `75000 đồng – trong ngân sách`. Theo dõi `total`: 0 →
25000 → 43000 → 75000. Dùng `int.tryParse(text)` thay vì ép `as int` cho chuỗi nhập.

## 4. Khi dùng, không dùng và lỗi

Dùng `const` khi biết giá trị lúc biên dịch; `final` cho kết quả tính lúc chạy;
`var` khi kiểu phía phải rõ. Không dùng `dynamic` để né lỗi kiểu. Lỗi mẫu:
`A value of type 'String' can't be assigned to int`—đọc kiểu nhận và kiểu được gán.
`name!` không sửa null; nó chỉ cam kết và có thể gây lỗi runtime.

## 5. Kiểm tra và bài tập

1. `final now = DateTime.now()` hợp lệ, `const` thì không—vì thời gian chỉ biết lúc chạy.
2. Dự đoán `for (var i=0;i<3;i++) print(i)`: 0,1,2.
3. Sửa lỗi: `int cost = '25';` bằng `int.parse`/`tryParse`.
4. Xây báo cáo tiền điện hoặc điểm chuyên cần; xử lý dữ liệu âm và rỗng.

## 6. Sản phẩm và kết nối

Chạy `source_code/dart_foundations/bin/bai_02_chi_tieu.dart`. Nếu thêm nhiều báo
cáo, cùng phép tính bị lặp. Bài 03 đóng gói chúng thành hàm.

## 7. Hình đề xuất

“Bảng truy vết biến”: cột bước, expense, total trước/sau, nhánh được chọn; dùng để
người học nhìn thấy chương trình thay đổi dữ liệu theo thời gian.
