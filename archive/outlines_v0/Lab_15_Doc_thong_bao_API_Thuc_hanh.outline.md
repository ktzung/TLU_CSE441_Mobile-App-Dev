# LAB 15 – ĐỌC THÔNG BÁO TỪ REST API

## Sản phẩm và chuẩn bị

Màn hình tải 10 thông báo, có loading, success, empty, timeout/error và nút retry.
Dùng package http 1.6, endpoint demo; MockClient là nguồn kiểm thử ổn định.

## Các bước

1. `flutter pub add http`; quan sát request/response mẫu bằng client tùy chọn.
2. Tạo NewsItem.fromJson và test JSON đúng/sai.
3. NewsService nhận http.Client, GET URI, timeout, kiểm tra status, UTF-8 parse.
4. FutureBuilder/state explicit hiển thị bốn trạng thái.
5. Retry tạo request mới; đóng client theo owner, không retry POST tự động.
6. MockClient test 200, empty, 500, invalid JSON; test widget error/retry.

Checkpoint: test không cần Internet; demo thật thất bại vẫn có UI lỗi hữu ích. Lỗi
cố ý: parse trước khi kiểm tra 500; sửa thứ tự. Không đặt secret trong app.

## Mở rộng và bàn giao cuối khóa

Pull-to-refresh, cache lần cuối, POST fake, cancellation, connectivity message. Nộp
source, test, request diagram, video demo normal/error, backlog và phản tư quyết định
kiến trúc. Trình diễn toàn Student Life Companion từ add→save→restart→network.
