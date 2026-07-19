# LAB 06 – QUẢN LÝ DANH SÁCH CÔNG VIỆC

## Sản phẩm

Console quản lý Task có tiêu đề, hoàn thành, ưu tiên; lọc việc chưa xong, sắp xếp,
thống kê và tra cứu. Dùng List cho thứ tự, Set cho tag, Map cho id→task.

## Các bước

1. Tạo 5 Task và in bằng for; checkpoint đủ 5.
2. `where` lấy pending, `map` lấy title, luôn dự đoán trước khi chạy.
3. Sao chép rồi sort priority; xác nhận list gốc không đổi.
4. `fold` tính số/điểm, Set loại tag trùng, Map tra id.
5. Viết `sortedCopy<T>` generic và test list rỗng/một/nhiều phần tử.

Lỗi cố ý: xóa item trong for-in để gặp concurrent modification; sửa bằng where
hoặc duyệt bản sao.

## Mở rộng/nộp

Collection if/for tạo menu, group theo priority, repository generic, pagination giả,
benchmark nhỏ. Nộp bảng giải thích vì sao chọn từng collection, source và test.
