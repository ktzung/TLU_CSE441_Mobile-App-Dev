# Phiếu bắt buộc Bài 01 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 120 phút lý thuyết, 30 phút tự kiểm tra; Lab 01 khoảng 180 phút; khoảng 3 giờ tự học.
- Tiên quyết: không yêu cầu kiến thức lập trình; cần biết tạo thư mục và cài phần mềm.
- Công cụ: Flutter 3.44.x, Dart 3.12.x, VS Code, Chrome, Android Studio/Emulator.
- Sản phẩm: ứng dụng "Xin chào Flutter" có lời chào, biểu tượng và nút đổi thông điệp.
- Vị trí: bài mở đầu; tạo nền cho Dart ở Bài 02 và toàn bộ ứng dụng về sau.
- Chuẩn đầu ra đo được: gọi đúng tên Flutter SDK/Dart SDK/framework/engine/widget/hot reload; mô tả luồng `main → runApp → build`; tạo và chạy dự án; thay đổi giao diện bằng hot reload.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Widget trong Flutter là thành phần giao diện nhìn thấy được, giống như một ảnh chụp màn hình của giao diện đó. **Sai.** Widget là một *mô tả bất biến* về một phần giao diện — nó có thể mô tả bố cục, khoảng trống hoặc theme mà không nhất thiết vẽ thứ gì nhìn thấy (ví dụ `Padding`). Framework đọc mô tả để tạo và cập nhật giao diện thực.

2. **Lựa chọn:** Để gắn widget gốc vào hệ thống giao diện Flutter, hàm nào phải được gọi trong `main`? A `print`, B `MaterialApp`, C `runApp`, D `build`. **C — `runApp`.** Đây là cầu nối duy nhất từ chương trình Dart sang Flutter; thiếu nó, cây widget không được khởi động. `MaterialApp` là widget, `build` được framework gọi — không phải ta tự gọi.

3. **Dự đoán kết quả:** Nếu xóa widget `Center` khỏi đoạn mã dưới đây, điều gì xảy ra với chữ "Xin chào Flutter!"?

   ```dart
   body: const Center(
     child: Text('Xin chào Flutter!'),
   ),
   ```

   **Chữ không mất.** `Text` vẫn hiển thị nhưng vị trí của nó do widget `body` của `Scaffold` quyết định — mặc định đặt về góc trên bên trái. `Center` chỉ thêm căn giữa, không chứa nội dung.

4. **Tìm lỗi:** Đoạn mã sau có lỗi gì khiến ứng dụng không hiển thị giao diện Flutter?

   ```dart
   import 'package:flutter/material.dart';

   void main() {
     const MaterialApp(
       home: Scaffold(
         body: Center(child: Text('Xin chào!')),
       ),
     );
   }
   ```

   **Lỗi:** `main` tạo ra một object `MaterialApp` nhưng không truyền nó cho `runApp`. Cây widget được tạo trong bộ nhớ rồi bị bỏ qua ngay lập tức — Flutter không nhận widget gốc nào để render. **Sửa:** thay `const MaterialApp(...)` bằng `runApp(const MaterialApp(...))`.

5. **Giải thích bằng lời:** Widget khác ảnh chụp màn hình như thế nào? **Widget là một bản mô tả cấu trúc** — nó ghi "đặt chữ này ở giữa, màu đó, kích thước kia" giống như hướng dẫn xếp bàn học. Khi cần hiển thị, framework *đọc* mô tả đó và vẽ. Khi dữ liệu thay đổi, framework có thể đọc lại và cập nhật chỉ phần liên quan. Ảnh chụp màn hình là kết quả đóng băng — không biết gì về cấu trúc, không thể cập nhật.

6. **Tình huống:** Bạn thêm quyền mới trong `AndroidManifest.xml` rồi nhấn hot reload. Ứng dụng chạy nhưng quyền mới vẫn không có hiệu lực. Bạn thử gì tiếp theo và vì sao? **Thực hiện full restart hoặc build lại.** Hot reload chỉ nạp lại mã Dart UI đang chạy; `AndroidManifest.xml` là cấu hình native được xử lý lúc build, không nằm trong phần Dart. Thay đổi native (manifest, Gradle, plugin) yêu cầu build lại toàn bộ để có hiệu lực.

## Checklist và kết nối

Người học đạt khi: chạy được `flutter doctor` không báo lỗi thiết bị; tạo dự án mới và khởi động thành công; chỉ đúng widget gốc trong cây; giải thích được thứ tự `main → runApp → build` mà không nhìn tài liệu; thay đổi text rồi hot reload thấy ngay kết quả; phân biệt trường hợp cần hot restart thay vì hot reload.

Vấn đề còn lại sau Bài 01: ứng dụng chạy được nhưng tên, số liệu và mọi nội dung đều viết cố định trực tiếp trong mã nguồn (hard-code). Khi cần thêm khoản chi, tính tổng hay so sánh ngân sách, chương trình chưa có cách biểu diễn và xử lý dữ liệu — động lực để học Bài 02: Ngôn ngữ Dart.
