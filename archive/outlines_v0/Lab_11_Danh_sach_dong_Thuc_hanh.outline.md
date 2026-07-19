# LAB 11 – XÂY DANH SÁCH NHIỆM VỤ ĐỘNG

## Yêu cầu

Hiển thị 100 task bằng builder, tìm kiếm theo tiêu đề, empty state, xóa đúng item,
chuyển grid khi rộng và navigation shell hai vùng.

## Các bước

1. Tạo dữ liệu giả và ListView.builder; quan sát item trong viewport.
2. Tách TaskTile, dùng ValueKey(id), Divider/separated.
3. TextField cập nhật query; lọc không phân biệt hoa thường.
4. Hiển thị empty state có nút xóa bộ lọc.
5. LayoutBuilder chuyển List/Grid; NavigationBar đổi tab.
6. Test tìm có/không kết quả, xóa item giữa, scroll đến cuối.

Lỗi cố ý: ListView trong SingleChildScrollView; đọc unbounded height và chỉ giữ một
scroll owner. Không dùng shrinkWrap cho danh sách lớn như giải pháp mặc định.

## Mở rộng

Debounce tìm kiếm, sort, filter chips, pagination giả, giữ scroll position. Nộp source,
test, bảng chọn scroll widget và performance observation.
