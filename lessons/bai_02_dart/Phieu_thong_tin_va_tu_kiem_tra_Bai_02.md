# Phiếu bắt buộc Bài 02 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 120 phút lý thuyết, 30 phút tự kiểm tra; Lab 02 khoảng 180 phút; khoảng 3 giờ tự học.
- Tiên quyết: tạo/chạy được ứng dụng Bài 01; biết mở terminal và làm việc với file.
- Công cụ: Dart 3.12.x, VS Code, terminal; chưa cần giao diện Flutter.
- Sản phẩm: chương trình theo dõi chi tiêu một ngày và báo trạng thái ngân sách.
- Vị trí: tạo nền ngôn ngữ cho hàm (Bài 03), lập trình hướng đối tượng (Bài 04), collection và toàn bộ mã Flutter về sau.
- Chuẩn đầu ra đo được: gọi đúng tên các kiểu `int`, `double`, `String`, `bool`, `Null`; phân biệt `var`/`final`/`const`; dùng null safety với `?.` và `??`; lập bảng truy vết giá trị biến qua vòng lặp; viết chương trình có validation, vòng lặp và báo cáo kết quả.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Khai báo `var amount = 25000` và sau đó gán `amount = 'hai mươi lăm nghìn'` là hợp lệ vì `var` cho phép thay đổi kiểu dữ liệu tùy ý.

   **Sai.** `var` không có nghĩa là biến đổi kiểu tùy ý. Khi khởi tạo `var amount = 25000`, Dart suy luận kiểu là `int` và cố định kiểu đó. Gán chuỗi sau đó sẽ gây lỗi compile-time vì String không tương thích với int. `var` chỉ yêu cầu compiler tự suy luận kiểu từ vế phải — không phải biến "đa kiểu".

2. **Lựa chọn:** Đoạn mã dưới đây sẽ in ra gì ở dòng cuối?

   ```dart
   String? optionalNote;
   print(optionalNote?.length ?? 0);
   ```

   A `null`  B `0`  C lỗi runtime  D lỗi compile-time

   **B — `0`.** `optionalNote` là `String?` chưa được gán, nên giá trị là `null`. Toán tử `?.` gọi `.length` chỉ khi vế trái khác null — ở đây vế trái là null nên toàn bộ `optionalNote?.length` trả về `null`. Toán tử `??` nhận giá trị thay thế khi vế trái là null, vì vậy kết quả là `0`.

3. **Dự đoán kết quả:** Lập bảng truy vết giá trị biến cho đoạn mã sau và dự đoán output:

   ```dart
   final expenses = <double>[25000, 18000, 32000];
   var total = 0.0;
   for (final expense in expenses) {
     if (expense < 0) continue;
     total += expense;
   }
   print(total);
   ```

   | Lượt | expense | total trước | Điều kiện `expense < 0` | total sau |
   |---:|---:|---:|:---:|---:|
   | 1 | 25.000 | 0 | false | 25.000 |
   | 2 | 18.000 | 25.000 | false | 43.000 |
   | 3 | 32.000 | 43.000 | false | 75.000 |

   **Output: `75000.0`.** Cả ba khoản đều dương nên điều kiện `continue` không bao giờ kích hoạt. `total` tích lũy đủ ba giá trị. Nếu thêm phần tử `-5000` vào list, lượt đó sẽ bị bỏ qua và total vẫn là 75.000.

4. **Tìm lỗi:** Đoạn mã dưới đây có hai lỗi kiểu dữ liệu. Hãy xác định lỗi và nêu cách sửa.

   ```dart
   void main() {
     int amount = '25000';          // dòng A
     var total = 0;
     total += 12.5;                 // dòng B
     print('Tổng: $total');
   }
   ```

   **Lỗi A (dòng A):** Gán một `String` vào biến kiểu `int` — Dart không tự động chuyển đổi. Thông báo lỗi: *A value of type 'String' can't be assigned to a variable of type 'int'*. Sửa bằng `int amount = int.parse('25000')` hoặc `int amount = 25000`.

   **Lỗi B (dòng B):** `var total = 0` suy luận kiểu `int`; sau đó cộng `12.5` (double) vào int gây lỗi. Thông báo lỗi: *A value of type 'double' can't be assigned to a variable of type 'int'*. Sửa bằng cách khởi tạo `var total = 0.0` hoặc khai báo tường minh `double total = 0`.

5. **Giải thích bằng lời:** Tại sao nên dùng `final` thay vì `const` cho `final openedAt = DateTime.now()`? Trình bày bằng ngôn ngữ của bạn, không dùng thuật ngữ kỹ thuật.

   **Giải thích:** `const` yêu cầu giá trị phải được biết trước khi chương trình bắt đầu chạy — giống như in số điện thoại lên danh thiếp trước khi mang đi phát. `DateTime.now()` cho biết thời gian hiện tại, chỉ biết được khi chương trình đang thực sự chạy — giống như đọc đồng hồ lúc vào cửa. Vì giờ mở cửa chỉ biết khi ta thực sự vào, ta phải dùng `final` (ghi lại một lần khi chạy) thay vì `const` (phải biết trước khi chạy). Nếu dùng `const`, chương trình sẽ báo lỗi ngay lúc biên dịch vì không thể tính `DateTime.now()` ở giai đoạn đó.

6. **Tình huống:** Bình nhập khoản chi `-15000` từ bàn phím. Đoạn mã validation hiện tại là `if (expense < 0) continue`. Nếu Bình còn nhập chuỗi "abc" thay vì số, điều gì xảy ra và cần sửa như thế nào?

   **Phân tích:** Dữ liệu từ bàn phím luôn là `String?`. Nếu dùng `double.parse('abc')`, chương trình sẽ ném `FormatException` và crash. Validation `if (expense < 0)` không bao giờ chạy được vì chương trình đã lỗi trước đó.

   **Sửa đúng:** Dùng `double.tryParse` thay vì `double.parse`:

   ```dart
   final input = stdin.readLineSync();
   final expense = double.tryParse(input ?? '');
   if (expense == null) {
     print('Số tiền không hợp lệ, bỏ qua.');
     continue;
   }
   if (expense < 0) {
     print('Khoản âm không hợp lệ, bỏ qua.');
     continue;
   }
   total += expense;
   ```

   `tryParse` trả `null` khi chuỗi không phải số hợp lệ — ta kiểm tra null trước, sau đó mới kiểm tra âm. Không có lỗi runtime.

## Checklist và kết nối

Người học đạt khi: khai báo đúng kiểu cho ít nhất bốn kiểu dữ liệu cơ bản mà không cần tra cứu; phân biệt rõ `final` và `const` bằng một ví dụ tự nghĩ ra; lập bảng truy vết cho vòng lặp ba phần tử mà không cần chạy chương trình; tìm và sửa được lỗi gán sai kiểu từ thông báo lỗi compiler; dùng `tryParse` thay `parse` khi xử lý input người dùng; viết chương trình tính tổng chi tiêu, bỏ qua khoản âm và in trạng thái ngân sách.

Vấn đề còn lại sau Bài 02: chương trình tính đúng nhưng mọi xử lý nằm trong một khối `main` duy nhất. Khi ứng dụng cần tính tổng ở nhiều màn hình khác nhau, ta phải sao chép toàn bộ đoạn mã — khi công thức thay đổi, lỗi xuất hiện ở nhiều nơi cùng lúc. Đây là động lực để học Bài 03: làm sao đóng gói một phép xử lý có tên, đầu vào và đầu ra để tái sử dụng và kiểm thử độc lập.
