# BÀI 09 – WIDGET CĂN BẢN, PHẦN 1: NỘI DUNG VÀ HỘP

## 1. Vấn đề và mục tiêu

2 giờ; cần Bài 08. Dashboard chỉ là chuỗi văn bản nên người dùng không biết thông
tin nào quan trọng. Bạn sẽ phối hợp Text, Icon, Image, Container, Padding, SizedBox,
Center/Align, Card, ListTile, Divider, button, AppBar, màu và typography.

## 2. Trực giác widget tree

Widget mô tả cấu hình; element giữ vị trí trong cây; render object thực hiện layout/
paint ở mức cần biết. Parent bọc child để thêm ý nghĩa: Padding tạo khoảng trong,
Center đặt vị trí, Card tạo nhóm thị giác. Không dùng Container nếu Padding/SizedBox
đã diễn tả chính xác ý định.

```dart
Card(
  child: ListTile(
    leading: const CircleAvatar(child: Icon(Icons.person)),
    title: const Text('An Nguyễn'),
    subtitle: const Text('Khoa Công nghệ thông tin'),
    trailing: IconButton(onPressed: edit, icon: const Icon(Icons.edit)),
  ),
)
```

Button phải có callback hoặc bị disabled. Image cần nguồn, kích thước/fit và semantic
label khi mang thông tin. Dùng `Theme.of(context)` thay vì rải màu/font khắp file.

## 3. Lỗi, lựa chọn và bài tập

Lỗi asset không khai báo trong pubspec; chữ thiếu tương phản; IconButton thiếu
tooltip; Padding lồng quá sâu. Dựng widget tree trước khi code. Mức 1 đổi theme;
Mức 2 thêm thẻ học tập; Mức 3 hồ sơ có empty avatar; Mức 4 kiểm tra screen reader.

## 4. Sản phẩm và kết nối

Dashboard có phân cấp rõ. Khi nhiều thẻ nằm ngang, màn hình hẹp overflow; Bài 10
giải thích layout constraints. Hình: widget tree khớp từng vùng của mockup hồ sơ.
