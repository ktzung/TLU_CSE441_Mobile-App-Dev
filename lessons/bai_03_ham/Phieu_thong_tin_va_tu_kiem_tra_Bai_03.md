# Phiếu bắt buộc Bài 03 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 120 phút lý thuyết, 180 phút lab, 3 giờ tự học.
- Tiên quyết: Biến, kiểu dữ liệu, toán tử, rẽ nhánh, vòng lặp và null safety ở Bài 02.
- Công cụ: Dart 3.12.x, VS Code, package `test`.
- Sản phẩm: Bộ xử lý điểm có validation, tính trung bình có trọng số, xếp loại và tạo báo cáo.
- Vị trí: Chuyển từ mã tuần tự sang phân rã hàm; nền tảng cho method, callback và kiến trúc ở các bài sau.
- Chuẩn đầu ra đo được: khai báo và gọi hàm đúng cú pháp; phân biệt positional và named parameter; viết arrow function và anonymous function; vẽ call stack cho chuỗi gọi hàm; xác định phạm vi biến; phân rã bài toán thành hàm nhỏ có test.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Trong Dart, named parameters và positional parameters đều có thể đổi thứ tự tại lời gọi hàm mà không gây lỗi. **Sai.** Chỉ named parameters mới cho phép đổi thứ tự tại lời gọi — ý nghĩa gắn với tên, không gắn với vị trí. Positional parameters luôn phải truyền đúng thứ tự khai báo; truyền sai thứ tự không báo lỗi compile nhưng gán sai giá trị cho biến, dẫn đến kết quả sai.

2. **Lựa chọn:** Đoạn khai báo hàm nào sau đây **hợp lệ** trong Dart?

   A. `double add(double a, double b) { return a + b; }`
   B. `add(double a, double b) { return a + b; }`
   C. `double add(double a, double b) => a; return b;`
   D. `void add(double a, double b) { return a + b; }`

   **A.** Khai báo đủ kiểu trả về, tên hàm, danh sách tham số và thân hàm với `return`. — B thiếu kiểu trả về (Dart cho phép nhưng kiểu được suy luận là `dynamic`, không rõ ràng). — C sai vì sau `=>` chỉ được một biểu thức; `return b;` nằm ngoài cú pháp arrow. — D khai báo `void` nhưng lại trả `a + b` — gây lỗi compile vì `void` không có giá trị trả về có ý nghĩa.

3. **Dự đoán kết quả:** Đoạn mã sau in ra gì?

   ```dart
   double calculateAverage({
     required double assignment,
     required double midterm,
     required double finalExam,
   }) {
     return assignment * .2 + midterm * .3 + finalExam * .5;
   }

   void main() {
     final result = calculateAverage(
       finalExam: 8,
       assignment: 9,
       midterm: 7.5,
     );
     print(result);
   }
   ```

   **In ra `8.05`.** Dù các named arguments được truyền không theo thứ tự khai báo (`finalExam` trước, `assignment` sau, `midterm` cuối), Dart gán đúng giá trị theo tên: `assignment = 9`, `midterm = 7.5`, `finalExam = 8`. Kết quả: `9 × 0.2 + 7.5 × 0.3 + 8 × 0.5 = 1.8 + 2.25 + 4.0 = 8.05`. Named parameters không phụ thuộc thứ tự truyền — đây chính là ưu điểm so với positional parameters.

4. **Tìm lỗi:** Đoạn mã sau có hai lỗi làm chương trình không biên dịch hoặc cho kết quả sai. Hãy xác định và giải thích.

   ```dart
   double bonus = 2.0;

   String classify(double average) {
     final adjusted = average + bonus; // dùng biến top-level
     if (adjusted >= 8.5) return 'Giỏi';
     if (adjusted >= 7) return 'Khá';
     if (adjusted >= 5) return 'Đạt';
     // thiếu return ở nhánh cuối
   }

   void main() {
     print(classify(4.0));
   }
   ```

   **Lỗi 1 — Thiếu return ở nhánh cuối:** Hàm `classify` khai báo trả `String` (non-nullable) nhưng không có `return` nào xử lý trường hợp `adjusted < 5`. Dart báo lỗi compile: *"A value of type 'Null' can't be returned from a function with return type 'String'"* hoặc *"The body might complete normally"*. **Sửa:** thêm `return 'Cần cố gắng';` sau nhánh `if` cuối cùng.

   **Lỗi 2 — Phụ thuộc ẩn vào biến top-level:** Hàm `classify` đọc biến global `bonus` thay vì nhận qua tham số. Điều này làm hàm không phải pure function — kết quả thay đổi tùy trạng thái bên ngoài, không thể test độc lập và dễ gây lỗi nếu `bonus` bị thay đổi ở nơi khác. **Sửa:** truyền `bonus` vào tham số — `String classify(double average, {double bonus = 0.0})`.

5. **Giải thích bằng lời:** Pure function là gì và vì sao nó quan trọng khi viết hàm trong Dart? **Pure function là hàm luôn trả cùng output cho cùng input, không đọc hay ghi bất kỳ trạng thái nào bên ngoài thân hàm (không dùng biến global, không print, không random, không I/O).** Ví dụ, `calculateAverage(9, 7.5, 8)` luôn cho `8.05` bất kể khi nào gọi. Pure function quan trọng vì: (1) dễ test — chỉ cần kiểm tra input/output, không cần dọn dẹp trạng thái; (2) dễ đọc và lý luận — không có tác dụng phụ ẩn; (3) an toàn khi tái sử dụng ở nhiều nơi; (4) là nền tảng của phân rã đúng — mỗi hàm chịu một trách nhiệm rõ ràng.

6. **Tình huống thực tế:** Giảng viên yêu cầu đổi trọng số điểm cuối kỳ từ 50% xuống 40% và tăng điểm giữa kỳ lên 40%. Trong chương trình của bạn có hàm `calculateAverage` đang dùng positional parameters với các số `0.2`, `0.3`, `0.5` viết trực tiếp trong thân hàm, và hàm này được gọi ở 5 nơi khác nhau. Bạn sẽ sửa như thế nào để thay đổi trọng số nhanh nhất, ít rủi ro nhất và không phá vỡ các lời gọi hiện có? **Cách tốt nhất là sửa trọng số tại một nơi duy nhất — trong khai báo hàm.** Nếu trọng số có thể thay đổi, hãy đưa chúng ra thành named parameters có default value: `double calculateAverage(double assignment, double midterm, double finalExam, {double wAssignment = .2, double wMidterm = .4, double wFinal = .4})`. Tất cả 5 lời gọi hiện có không cần sửa vì dùng default. Khi cần dùng trọng số khác, truyền tường minh tại lời gọi đó. Cách này an toàn hơn việc tìm-và-thay thế số thập phân vì không có nguy cơ sửa nhầm hằng số ở ngữ cảnh khác.

## Checklist và kết nối

Người học đạt khi: viết được hàm có kiểu trả về, tham số và `return` đúng cú pháp mà không nhìn tài liệu; giải thích sự khác nhau giữa positional và named parameter bằng ví dụ cụ thể; chuyển một biểu thức đơn thành arrow function; vẽ được call stack cho chuỗi `main → calculateAverage → isValidScore`; xác định được biến nào là local và biến nào là top-level trong đoạn mã cho sẵn; viết ít nhất một test ca biên (điểm âm hoặc điểm trên 10) cho hàm validation; giải thích được vì sao pure function dễ test hơn hàm có side effect.

Vấn đề còn lại sau Bài 03: hàm tổ chức được hành vi, nhưng thông tin một sinh viên vẫn là các biến rời — tên, điểm giữa kỳ, điểm cuối kỳ — được truyền qua nhiều hàm dưới dạng đối số riêng lẻ. Khi xử lý hàng chục sinh viên, rất dễ ghép nhầm tên của An với điểm của Bình. Cần một cách nhóm dữ liệu liên quan và hành vi xử lý dữ liệu đó lại thành một đơn vị — động lực để học Bài 04: Lớp và Đối tượng.
