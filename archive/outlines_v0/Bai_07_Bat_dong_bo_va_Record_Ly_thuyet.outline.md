# BÀI 07 – BẤT ĐỒNG BỘ VÀ RECORD

## 1. Vấn đề và mục tiêu

2 giờ; cần hàm/collection. Chi nhấn tải thời tiết; nếu chương trình đứng chờ, nút
khác không phản hồi. Bạn sẽ giải thích sync/async, dùng Future–async–await,
try/catch/finally, mô hình loading/success/error, record và destructuring.

## 2. Trực giác và cú pháp

Future giống phiếu nhận đồ: ta có lời hứa kết quả sau, không phải kết quả ngay.

```dart
typedef WeatherResult = ({double temperature, String description});
Future<WeatherResult> fetchWeather() async {
  await Future<void>.delayed(const Duration(seconds: 1));
  return (temperature: 31.5, description: 'Có mây');
}
```

Hàm `async` luôn trả Future. `await` tạm dừng hàm hiện tại, không khóa toàn bộ event
loop. Record là nhóm giá trị có kiểu cấu trúc; `final (:temperature, :description)
= await fetchWeather();` tách field. Dùng class nếu dữ liệu cần danh tính/hành vi;
record phù hợp kết quả nhỏ cục bộ.

## 3. Luồng và trạng thái

`idle → loading → success | error`; `finally` dọn trạng thái dù thành công hay lỗi.
Đặt `try` quanh lệnh `await` có thể ném lỗi. Quên `await` làm ta cầm `Future<T>`
thay vì `T`; `async void` chỉ hợp callback framework, không hợp logic cần chờ/test.

## 4. Lỗi và kiểm tra

Lỗi sau `await` vẫn đi vào `catch`. Không nuốt lỗi bằng `catch (_) {}` mà không
phản hồi/log. Future không tự hủy khi màn hình đóng; Flutter phải kiểm tra `mounted`
trước `setState` sau await. Stream dành cho nhiều giá trị theo thời gian, Future cho
một kết quả.

## 5. Bài tập, sản phẩm và kết nối

Chạy `bin/bai_07_thoi_tiet.dart`; bật `fail: true`, dự đoán thứ tự log. Thêm timeout,
retry một lần và record có thời điểm cập nhật. Vận dụng tải hồ sơ giả. Bài 08 đưa
logic này vào ứng dụng nhưng cần tách khỏi widget.

## 6. Hình đề xuất

Timeline hai hàng: UI tiếp tục nhận sự kiện trong lúc Future chờ; state diagram bốn
trạng thái. Mục đích: bác bỏ hiểu lầm `await` làm đóng băng toàn ứng dụng.
