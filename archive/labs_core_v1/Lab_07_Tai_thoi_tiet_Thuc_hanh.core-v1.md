# LAB 07 – GIẢ LẬP TẢI THỜI TIẾT BẤT ĐỒNG BỘ

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Chi cần service trả nhiệt độ, mô tả và thời điểm; console hiển thị loading, success/
error/timeout và luôn kết thúc sạch. Bạn sẽ dự đoán timeline, dùng record, inject
hành vi lỗi và test không phụ thuộc mạng.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Console-full `weather_loader`; `lib/weather_service.dart`, `bin/weather_loader.dart`,
`test/weather_service_test.dart`. Record `WeatherResult`; service trả Future; main
quản lý presentation. State: idle→loading→success/error→done.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – Future và timeline

Viết `Future<String> loadDescription` dùng delay 100ms. Trong main print A, gọi
không await, print B; ghi output rồi thêm await. Điểm dừng: giải thích thứ tự, không
chỉ chép kết quả.

### Bước 2 – Record

Tạo typedef named record gồm temperature/description/updatedAt; service return record.
Destructure ở main. Test field/shape. Thử đổi named thành positional và nhận xét độ đọc.

### Bước 3 – Success/error/finally

Thêm `fail` hoặc dependency callback; throw khi fail. Main print loading, try await,
catch message, finally done. Test success/error. Lỗi cố ý: cleanup chỉ trong try;
error để loading logic không kết thúc.

### Bước 4 – Timeout

Cho delay configurable, bọc timeout. Catch TimeoutException trước catch rộng. Test
delay 50ms/timeout 5ms; không dùng delay vài giây trong test. Ghi rõ timeout wrapper
không chắc hủy operation.

### Bước 5 – Retry một lần

Viết `loadWithRetry(fetch, maxAttempts:2)`, vòng for, rethrow sau attempt cuối. Fake
fetch lỗi lần đầu, thành công lần hai; test số lần gọi. Không retry invalid data.

### Bước 6 – Future.wait

Mở rộng tải hai thành phố độc lập, đo tổng thời gian tương đối; so await tuần tự.
Không dùng timing cứng dễ flaky làm test chính—test kết quả/số call.

### Bước 7 – Chất lượng

`dart format .`, `dart analyze`, `dart test`, `dart run`. So tham chiếu
`bai_07_thoi_tiet.dart` sau khi tự làm.

## 4. KIỂM THỬ

| Ca | Mong đợi |
|---|---|
| success | record đúng, finally chạy |
| service error | catch, không unhandled |
| timeout | message riêng, finally |
| retry fail→success | 2 calls, success |
| retry all fail | đúng max, error |
| maxAttempts 0 | ArgumentError |
| Future.wait | đủ hai kết quả |
| updatedAt | giá trị hợp lý/injected clock nếu cần |

## 5. LỖI VÀ DEBUG

Quên await; try không bao Future; async void; loading mãi; retry vô hạn; sleep chặn;
test delay dài/flaky; record destructure sai field. Nhật ký bắt buộc có timeline,
Future nào incomplete và error được quan sát ở đâu.

## 6. BÀI TẬP MỞ RỘNG

Sealed LoadState; exponential backoff fake clock; cancellation token mô phỏng;
Stream nhiệt độ ba event; cache last success; chuyển sang fake user profile.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | Sạch | Test nhanh/deterministic |
| Future/await/record | 25 | đúng luồng | timeline/destructure rõ |
| Error/timeout/finally | 20 | mọi path xử lý | phân loại lỗi tốt |
| Retry/concurrency | 15 | giới hạn đúng | fake/số call/Future.wait |
| Thiết kế | 10 | service/presentation tách | dependency injection/state model |
| Giải thích | 10 | log/tên rõ | event-loop reasoning |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Nộp lib/bin/test, hai timeline, output success/timeout và nhật ký lỗi. Record hoặc
class đều đúng nếu lý do phù hợp; lab yêu cầu ít nhất một record để chứng minh kỹ năng.
Tự trả lời: ai chờ Future, error đến đâu, finally bảo vệ invariant gì, retry dừng thế
nào và timeout có hủy không. Chưa chắc thì chưa đưa async vào widget Bài 08.
