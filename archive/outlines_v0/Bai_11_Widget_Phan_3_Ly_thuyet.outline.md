# BÀI 11 – WIDGET CĂN BẢN, PHẦN 3: DANH SÁCH VÀ CUỘN

## 1. Vấn đề và mục tiêu

2 giờ; cần Bài 10. 200 nhiệm vụ trong Column khởi tạo cùng lúc và không cuộn đúng.
Bạn sẽ chọn ListView/GridView/SingleChildScrollView, builder, key, empty state,
TextField tìm kiếm hiển thị và NavigationBar/Drawer.

## 2. Lựa chọn widget cuộn

- `ListView.builder`: danh sách dài một chiều, tạo item khi cần.
- `GridView.builder`: lưới sản phẩm.
- `SingleChildScrollView + Column`: nội dung ngắn, khác loại; không cho danh sách dài.
- Sliver: phối hợp nhiều vùng cuộn; chỉ dùng mẫu được hướng dẫn.

```dart
ListView.separated(
  itemCount: tasks.length,
  itemBuilder: (_, index) => TaskTile(task: tasks[index]),
  separatorBuilder: (_, _) => const Divider(height: 1),
)
```

Key cho framework biết danh tính item khi thêm/xóa/sắp xếp; dùng id ổn định, không
dùng index khi thứ tự đổi. Empty state nói điều gì xảy ra và hành động tiếp theo.

## 3. Lỗi và bài tập

Lỗi `Vertical viewport was given unbounded height` thường do ListView trong Column;
dùng Expanded hoặc một scroll owner. Nested scroll gây khó điều khiển. Bài tập:
lọc theo chuỗi không phân biệt hoa thường; chuyển list/grid ở màn hình rộng; thêm
empty state; kiểm tra 500 item và key sau khi xóa giữa danh sách.

## 4. Kết nối và hình

Người dùng xem được dữ liệu nhưng chưa nhập dữ liệu hợp lệ. Bài 12 xây form. Hình:
bảng quyết định scroll widget và sơ đồ lazy building chỉ tạo các item trong viewport.
