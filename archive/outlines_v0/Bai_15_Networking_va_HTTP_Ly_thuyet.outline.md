# BÀI 15 – NETWORKING VÀ HTTP

## 1. Vấn đề và mục tiêu

2 giờ; cần async/architecture. Nhóm muốn đọc thông báo nhưng mạng có thể chậm, rỗng
hoặc lỗi. Bạn sẽ mô tả client/server, REST, endpoint, method/status/header; dùng
http.Client, JSON→model, timeout, loading/error/empty/retry và MockClient.

## 2. Request–response

Client gửi method + URL + header/body; server trả status + header/body. GET đọc,
POST tạo theo hợp đồng API. 2xx thành công; 4xx vấn đề request/quyền; 5xx lỗi server.
Không parse body thành công trước khi kiểm tra status.

```dart
final response = await client.get(uri).timeout(const Duration(seconds: 8));
if (response.statusCode != 200) throw NewsException('Mã ${response.statusCode}');
final values = jsonDecode(utf8.decode(response.bodyBytes)) as List<Object?>;
```

Dùng `bodyBytes` + UTF-8 cho tiếng Việt. Inject Client để test; đóng client khi owner
kết thúc. Model `fromJson` tạo ranh giới typed. UI có state loading, success, empty,
error; retry do người dùng chủ động. Không retry vô hạn hoặc tự retry POST không idempotent.

## 3. Lỗi, bảo mật và kiểm thử

Phân biệt timeout, socket/mất mạng, JSON sai và status. Không hiển thị stack trace
cho người dùng; không hard-code secret trong app client vì có thể trích xuất. HTTPS
không biến dữ liệu không đáng tin thành an toàn—vẫn validate.

MockClient tạo response 200, empty, 500, JSON hỏng; test mapper riêng. API công cộng
chỉ là demo, phải có fake data để buổi học không phụ thuộc Internet.

## 4. Bài tập và tổng kết khóa

Thêm pull-to-refresh, retry, cache “lần tải cuối”, POST giả lập và hủy request khi
rời màn hình. Trình diễn một lỗi có chủ đích và cách sửa. Sản phẩm cuối có form,
navigation, persistence và HTTP; backlog tiếp theo: authentication, database,
declarative routing, state management và release.

## 5. Hình đề xuất

Sơ đồ request–response có status/body; state machine mạng; sequence diagram
Screen→Service→Client→Server và đường lỗi quay về UI.
