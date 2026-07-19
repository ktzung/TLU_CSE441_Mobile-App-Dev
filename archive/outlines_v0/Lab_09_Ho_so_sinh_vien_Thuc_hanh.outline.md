# LAB 09 – XÂY MÀN HÌNH HỒ SƠ SINH VIÊN

## Yêu cầu

Màn hình có AppBar, avatar/icon fallback, tên/khoa, thẻ thống kê, danh sách liên hệ
và nút sửa; phân cấp rõ, theme nhất quán, tooltip/semantics phù hợp.

## Các bước

1. Vẽ wireframe và widget tree trước khi code.
2. Dựng Scaffold/AppBar/SafeArea; checkpoint không overflow.
3. Tạo ProfileHeader bằng Card/ListTile/CircleAvatar.
4. Thêm các Card thống kê, Divider, button; dùng spacing 8/16/24 nhất quán.
5. Tạo ThemeData từ ColorScheme; kiểm tra dark/large text ở mức cơ bản.
6. Tách widget có tên, format/analyze/widget test văn bản chính.

Lỗi cố ý: asset path sai; đọc pubspec và thông báo Unable to load asset. Không dùng
màu xám nhạt trên trắng làm thông tin bắt buộc.

## Mở rộng

Ảnh lỗi fallback, theme tối, edit disabled, semantic labels, snapshot hai viewport.
Nộp wireframe, widget tree, source, ảnh và accessibility checklist.
