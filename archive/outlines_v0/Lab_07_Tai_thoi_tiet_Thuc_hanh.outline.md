# LAB 07 – GIẢ LẬP TẢI THỜI TIẾT

## Bối cảnh và sản phẩm

Ứng dụng cần tải dữ liệu mà vẫn phản hồi. Console phải in Đang tải → kết quả hoặc
lỗi → kết thúc; kết quả là record nhiệt độ/mô tả/thời điểm.

## Các bước

1. Viết Future.delayed trả String; quan sát thứ tự khi chưa await.
2. Chuyển sang `Future<WeatherResult>` record và destructuring.
3. Bao await bằng try/catch/finally; thêm tham số `fail` để test lỗi.
4. Thêm `.timeout`, phân biệt TimeoutException; retry đúng một lần.
5. Test success/error và thứ tự state; format/analyze/test.

Điểm dừng: chương trình không có unhandled exception. Lỗi cố ý: gán Future vào
WeatherResult vì quên await; đọc kiểu trong analyzer.

## Mở rộng/nộp

Tải song song hai thành phố bằng Future.wait, Stream nhiệt độ nhập môn, hủy logic
bằng cờ, đo thời gian. Nộp timeline, source/test, giải thích `await` không khóa event loop.
