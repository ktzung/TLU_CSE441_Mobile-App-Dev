# LAB 13 – XÂY ỨNG DỤNG NHIỀU MÀN HÌNH

## Luồng sản phẩm

Home/danh sách → chi tiết → sửa; Home → thêm → trả TaskItem. Back giữ đúng dữ liệu;
hủy không thêm; pop result cập nhật list.

## Các bước

1. Vẽ stack cho từng luồng và kiểu dữ liệu truyền/trả.
2. Push TaskDetailScreen bằng MaterialPageRoute, truyền task constructor.
3. Push TaskFormScreen và `await` TaskItem?; kiểm tra mounted.
4. Dùng cùng form add/edit; cập nhật theo id, không theo index mơ hồ.
5. Pop result, SnackBar xác nhận; xử lý double tap.
6. Viết navigation widget test; thực hành named route nhỏ rồi ghi hạn chế.

Lỗi cố ý: dùng context phía trên MaterialApp; sửa bằng context thuộc subtree có
Navigator. Kiểm thử back hệ thống, cancel, add, edit, rotate.

## Mở rộng

WillPop/PopScope cho dirty form, deep-link design trên giấy, route observer, adaptive
navigation. Nộp navigation stack, source/test và bảng MaterialPageRoute/named/router.
