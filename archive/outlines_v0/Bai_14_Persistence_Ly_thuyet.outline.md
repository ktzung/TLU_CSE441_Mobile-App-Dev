# BÀI 14 – PERSISTENCE

## 1. Vấn đề và mục tiêu

2 giờ; cần async/model/navigation. Nhiệm vụ biến mất sau khi tắt app. Bạn sẽ phân
biệt memory/persistent storage, dùng SharedPreferencesAsync, JSON, CRUD, load khi
khởi động, xử lý dữ liệu hỏng, version key và chọn preferences/file/database.

## 2. Luồng và cú pháp

`model list → toJson → jsonEncode → setString`; chiều đọc đảo ngược. API async mới
tránh cache cũ và phù hợp code mới.

```dart
final preferences = SharedPreferencesAsync();
await preferences.setString('tasks.v1', jsonEncode(data));
final encoded = await preferences.getString('tasks.v1');
```

`tasks.v1` ghi phiên bản schema. Dữ liệu thiếu/hỏng phải trả empty state hoặc thông
báo phục hồi, không crash. Await ghi trước khi báo thành công quan trọng. Preferences
phù hợp key-value nhỏ; file cho tài liệu; database cho nhiều bản ghi/truy vấn/quan hệ.

## 3. An toàn và lỗi

Không lưu mật khẩu/token nhạy cảm bằng shared_preferences; nó không phải secure
storage. Không giả định write là giao dịch bền cho dữ liệu quan trọng. Catch đúng
FormatException/TypeError, log có ngữ cảnh và không xóa dữ liệu âm thầm trong app thật.

## 4. Kiểm thử và bài tập

Test create/read/update/delete; list rỗng; JSON hỏng; đóng/mở app; đổi schema v1→v2.
Thêm timestamp, nút xóa có confirm, fake preferences/repository. Giải thích vì sao
database phù hợp hơn nếu có 100.000 task và truy vấn phức tạp.

## 5. Kết nối và hình

Milestone giữ task cục bộ. Bài 15 lấy dữ liệu mới từ server. Hình: vòng đời dữ liệu
UI↔repository↔JSON↔platform storage, đánh dấu ranh giới tin cậy.
