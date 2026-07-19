# LAB 09 – XÂY MÀN HÌNH HỒ SƠ SINH VIÊN

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

An cần hồ sơ có tên/khoa, avatar fallback, thống kê, liên hệ và nút sửa. Bạn sẽ đi
từ wireframe đến tree, theme, semantics và widget test. Sản phẩm không overflow ở
360 px với text scale thường; ảnh lỗi vẫn có avatar mặc định.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Tạo/copy Flutter project, chạy baseline analyze/test. Files: `models/student.dart`,
`screens/profile_screen.dart`, `widgets/profile_header.dart`, `widgets/info_tile.dart`.
Vẽ tree và spacing tokens 8/12/16/24. Không thêm state package.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – Scaffold và theme

MaterialApp ColorScheme.fromSeed/useMaterial3; ProfileScreen Scaffold/AppBar/SafeArea.
Điểm dừng: title đúng, dark/light không text vô hình. Lỗi cố ý: gọi Theme.of bằng
context phía trên MaterialApp trong cùng build; tách widget/subtree đúng.

### Bước 2 – ProfileHeader

Card/ListTile với CircleAvatar, name/titleLarge, major/subtitle, IconButton tooltip/
callback. Test text và tap callback. Dữ liệu truyền constructor, không hard-code trong widget.

### Bước 3 – Ảnh và fallback

Thêm optional image URL/asset; errorBuilder fallback. Khóa width/height/fit. Test URL
lỗi bằng widget/fallback dễ kiểm soát hoặc tách Avatar widget; không test mạng thật.

### Bước 4 – Thống kê và liên hệ

Card cho task completed/streak; InfoTile email/phone với leading icon và semantic
label. Dùng Divider/spacing có chủ đích. Không dùng chỉ màu cho trạng thái.

### Bước 5 – Action hierarchy

Một FilledButton “Chỉnh sửa hồ sơ” hoặc IconButton action nhất quán; action phụ
Outlined/Text. Disabled state có lý do/label. Test button callback.

### Bước 6 – Accessibility và chất lượng

Viewport 360, text scale 1.5, dark theme; Inspector widget tree; format/analyze/test.
Ghi issue nếu text scale 2 cần scroll—Bài 10 xử lý layout sâu hơn.

## 4. KIỂM THỬ

Profile đủ/rỗng option; tên dài; image success/error; tap edit; dark theme; text scale;
tooltip; không exception. Mỗi ca có expected/actual và ảnh cho hai trạng thái.

## 5. LỖI VÀ DEBUG

Asset pubspec indent/path/case; network image không fallback; Icon thay IconButton;
hard-code màu; nested Container; Text ellipsis che tên; callback null làm disabled.
Khoanh lỗi bằng thay image fallback và Inspector, không sửa nhiều widget cùng lúc.

## 6. BÀI TẬP MỞ RỘNG

Theme tối; avatar initials; edit disabled/loading; semantic grouping; reusable InfoTile;
golden test nếu môi trường ổn; profile câu lạc bộ bối cảnh mới.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | sạch | widget tests rõ |
| Nội dung/chức năng | 20 | đủ vùng/action | fallback/states đầy đủ |
| Hierarchy/theme | 20 | nhất quán | light/dark/roles tốt |
| Accessibility/responsive | 15 | tooltip/360px | text scale/semantics tốt |
| Tổ chức widget | 15 | tách hợp lý | input/callback reusable |
| Lỗi/tài liệu | 10 | xử lý asset/image | test matrix/nhật ký |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Nộp wireframe/tree, source/test, ảnh normal/fallback/dark và analyzer. Layout khác
mockup được chấp nhận nếu hierarchy/accessibility rõ. Tự trả lời: widget nào chỉ
content, widget nào layout, theme đi vào đâu, ảnh lỗi ra sao, action có label gì.
