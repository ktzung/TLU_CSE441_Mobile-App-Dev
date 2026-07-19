# LAB 01 – CÀI ĐẶT VÀ XÂY ỨNG DỤNG ĐẦU TIÊN

## Bối cảnh, mục tiêu và sản phẩm

Nhóm cần bản demo có lời chào, biểu tượng và nút đổi thông điệp. Bạn sẽ kiểm tra
SDK, tạo dự án, chạy trên Chrome/Android, hot reload và đọc lỗi cơ bản. Hoàn thành
khi nút bấm đổi nội dung và không có lỗi analyzer.

## Chuẩn bị và thiết kế

Chạy `flutter doctor -v`, `flutter devices`; nếu emulator không có, dùng Chrome.
Tạo `flutter create hello_student`, mở thư mục dự án. Widget tree:
`MaterialApp→Scaffold→AppBar/Center→Column→Icon/Text/Button`.

## Các bước có checkpoint

1. Chạy app mẫu: `flutter run -d chrome`; phải thấy counter. Không đạt: kiểm tra PATH/device.
2. Thay `main.dart` bằng khung tối thiểu Bài 01; phải thấy lời chào.
3. Đổi widget thành StatefulWidget, thêm `String message`, trong `onPressed` gọi
   `setState(() => message = 'Chúc bạn học tốt!')`.
4. Thêm Icon, SizedBox, tooltip và theme; kiểm tra hot reload.
5. Chạy `dart format .`, `flutter analyze`, `flutter test`.

Điểm dừng mỗi bước: màn hình đúng và terminal không có exception đỏ. Thử thách nhỏ:
đếm số lần nhấn. Lỗi cố ý: bỏ `setState`; giải thích vì sao biến đổi nhưng UI không cập nhật.

## Kiểm thử và mở rộng

Test khởi động, nhấn một/nhiều lần, hot restart, viewport 360 px, font lớn. Mở rộng:
avatar, màu theo theme, reset, thông điệp theo giờ, tách GreetingCard. Nộp mã, ảnh,
kết quả analyze và nhật ký một lỗi. Rubric/đáp án ở thư mục chung theo Bài 01.
