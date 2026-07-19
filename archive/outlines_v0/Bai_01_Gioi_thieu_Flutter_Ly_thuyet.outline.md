# BÀI 01 – GIỚI THIỆU VỀ FLUTTER

## 1. Thông tin bài học

- Thời lượng: 2 giờ lý thuyết; không có tiên quyết.
- Công cụ: Windows 11, Flutter 3.44.x, VS Code, Chrome/Android Emulator.
- Sản phẩm: ứng dụng chào cá nhân hóa; vị trí: điểm khởi đầu học phần.

## 2. Câu chuyện mở đầu

An, Bình và Chi vẽ một trợ lý sinh viên trên giấy nhưng chưa thể bấm thử. Nếu viết
riêng Android, iOS và web, nhóm phải duy trì nhiều mã. Flutter cho phép nhóm dùng
một codebase để tạo giao diện cho nhiều đích. Cuối bài, bản vẽ trở thành màn hình chạy được.

## 3. Mục tiêu

Bạn có thể phân biệt native/cross-platform/web; mô tả SDK–framework–engine;
chỉ ra vai trò `main`, `runApp`, `MaterialApp`, `Scaffold`; tạo, chạy và sửa ứng dụng.

## 4. Bản đồ kiến thức

`Hệ điều hành → Flutter SDK → dự án → main() → runApp() → widget tree → màn hình`.
Engine thực thi/render; framework cung cấp widget/API; SDK đóng gói công cụ.

## 5. Tình huống có vấn đề

Một file chỉ có `void main() {}` không tạo giao diện. Chương trình thiếu điểm nối
từ Dart sang Flutter và thiếu widget gốc. Ta cần `runApp`.

## 6. Khám phá và cú pháp

```dart
import 'package:flutter/material.dart';

void main() => runApp(const StudentGreetingApp());

class StudentGreetingApp extends StatelessWidget {
  const StudentGreetingApp({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp(
    home: Scaffold(
      appBar: AppBar(title: const Text('Trợ lý sinh viên')),
      body: const Center(child: Text('Xin chào, An!')),
    ),
  );
}
```

Thứ tự: hệ điều hành gọi `main` → `runApp` gắn widget gốc → Flutter gọi `build`
→ `MaterialApp` cấu hình ứng dụng → `Scaffold` tạo khung màn hình. `const` cho
biết widget không đổi từ dữ liệu runtime. Hot reload giữ state và nạp thay đổi;
hot restart chạy lại từ `main` và mất state trong bộ nhớ.

## 7. Ví dụ có hướng dẫn

Tạo dự án bằng `flutter create hello_student`, thay `lib/main.dart`, chạy
`flutter run -d chrome`. Kết quả phải có AppBar và lời chào. Đổi “An” thành tên
bạn rồi hot reload. Nếu xóa `MaterialApp`, màu sắc/điều hướng Material mất ngữ cảnh.

## 8. Phân tích, so sánh và lỗi

Widget tree: `StudentGreetingApp → MaterialApp → Scaffold → Center → Text`.
Native cho quyền kiểm soát nền tảng cao; Flutter phù hợp codebase chung; web HTML
phù hợp nội dung web. Lỗi thường gặp: `flutter` không trong PATH, không thấy thiết
bị, thiếu dấu ngoặc, đặt `Scaffold` ngoài Material context. Đọc file/dòng ở đầu lỗi.

## 9. Tự kiểm tra và bài tập

1. Đúng/sai: hot reload luôn chạy lại `main`? **Sai**.
2. Ai gọi `build`? **Flutter framework**, không phải ta gọi trực tiếp.
3. Mức 1: đổi tiêu đề/biểu tượng. Mức 2: thêm nút. Mức 3: tạo thẻ hồ sơ.
4. Mức 4: so sánh màn hình 360 px và 800 px, ghi nhận khác biệt.

## 10. Ghi nhớ và kết nối

Flutter dựng UI từ cây widget; `main` là điểm vào; mỗi thay đổi phải chạy và quan
sát. Văn bản hiện đang hard-code. Bài 02 dùng Dart để lưu và xử lý dữ liệu thật.

## 11. Hình đề xuất

“Luồng khởi chạy Flutter”: sơ đồ ngang 5 khối `main→runApp→widget tree→layout→pixels`,
mũi tên rõ, màu chàm, nền sáng; mục đích là phân biệt lệnh của người viết và việc framework làm.
