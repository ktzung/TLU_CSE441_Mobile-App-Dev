# BÀI 10 – WIDGET CĂN BẢN, PHẦN 2: BỐ CỤC VÀ CONSTRAINTS

## 1. Mâu thuẫn và mục tiêu

2 giờ; cần Bài 09. Ba thẻ dashboard vừa trên tablet nhưng sọc vàng/đen overflow
trên điện thoại. Bạn sẽ dùng Row, Column, Stack, Expanded, Flexible, Spacer, Wrap,
SafeArea, MediaQuery và tư duy responsive.

## 2. Quy tắc nền tảng

> Constraints đi xuống; kích thước đi lên; parent đặt vị trí.

Row đo child theo trục ngang; Text dài có thể đòi quá nhiều. `Expanded` buộc child
nhận phần còn lại; `Flexible` cho phép nhỏ hơn; `Wrap` chuyển dòng; `Stack` chồng
lớp và chỉ dùng khi nội dung thực sự đè nhau. `SafeArea` tránh vùng khuyết/hệ thống.

```dart
LayoutBuilder(builder: (context, constraints) {
  final wide = constraints.maxWidth >= 600;
  return wide ? Row(children: cards) : Column(children: cards);
});
```

Ưu tiên constraints cục bộ bằng LayoutBuilder; MediaQuery dùng thông tin toàn màn
hình. Không chia thiết bị thành “phone/tablet” theo tên; thiết kế theo không gian có.

## 3. Chẩn đoán và bài tập

Đọc overflow theo trục và số pixel; bật Inspector; tìm child không co/không cuộn.
Không sửa bằng kích thước cứng tùy tiện hoặc bọc mọi thứ trong scroll. Thử viewport
360×640 và 800×1000; làm card chuyển Row↔Column; đặt textScale 1.5; sửa một Stack
che nội dung.

## 4. Sản phẩm và kết nối

Dashboard thích ứng hai breakpoint. Danh sách dài vẫn không nên đặt trong Column;
Bài 11 dùng lazy list/grid. Hình: parent constraints → ba phương án kích thước child,
kèm ảnh before/after overflow.
