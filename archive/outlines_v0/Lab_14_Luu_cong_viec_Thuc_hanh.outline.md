# LAB 14 – LƯU DANH SÁCH CÔNG VIỆC

## Yêu cầu và thiết kế

Task phải còn sau khi đóng/mở app. `TaskRepository` dùng SharedPreferencesAsync,
key `tasks.v1`, encode List<Map> thành JSON. UI có loading lúc khởi động và empty
state khi chưa có/hỏng dữ liệu.

## Các bước

1. Thêm package bằng `flutter pub add shared_preferences`.
2. Viết `toJson/fromJson`, unit test round-trip.
3. Repository `load/save`; catch FormatException/TypeError có chủ đích.
4. initState gọi load; sau await kiểm tra mounted rồi setState.
5. Sau create/update/delete, await save; phản hồi lỗi ghi nếu có.
6. Đóng hẳn/mở lại; thử JSON rỗng/hỏng bằng fake; analyze/test.

Điểm dừng: CRUD qua restart đúng. Lỗi cố ý: đổi key khi đọc; chẩn đoán vì sao
empty dù write thành công. Không lưu mật khẩu/token.

## Mở rộng

Migration v1→v2, lastUpdated, export/import, repository in-memory cho test, so sánh
SQLite. Nộp lifecycle diagram, 8 ca test, source và giới hạn giải pháp.
