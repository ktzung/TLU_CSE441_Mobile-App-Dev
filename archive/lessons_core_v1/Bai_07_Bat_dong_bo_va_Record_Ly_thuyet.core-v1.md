# BÀI 07 – LẬP TRÌNH BẤT ĐỒNG BỘ VÀ RECORD

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | Hàm/callback, exception cơ bản, collection, class/object |
| Công cụ | Dart 3.12.x, VS Code, package test |
| Sản phẩm | Bộ tải thời tiết giả lập có loading/success/error/timeout và record result |
| Vị trí | Nền cho persistence, HTTP, FutureBuilder và state async Flutter |

## 2. CÂU CHUYỆN MỞ ĐẦU

Chi thêm nút “Xem thời tiết”. Bản thử dùng một phép chờ đồng bộ; trong thời gian đó,
ứng dụng không phản hồi. Nếu mạng lỗi, màn hình loading không kết thúc. Một hàm khác
trả nhiệt độ nhưng nhóm còn cần mô tả và thời điểm cập nhật, nên bắt đầu tạo nhiều
class nhỏ chỉ dùng một lần.

Tác vụ chờ là bình thường: mạng, file, database đều không hoàn thành tức thì. Chương
trình cần tiếp tục xử lý sự kiện, nhận kết quả sau và biểu diễn cả thành công/lỗi.
Future/async/await tổ chức thời gian; record nhóm một vài giá trị liên quan. Cuối bài,
mọi đường đều rời loading và có kết quả quan sát được.

## 3. MỤC TIÊU

- Nhận biết sync/async, event loop ở mức trực giác, Future, async, await, Stream, record.
- Giải thích Future<T> khác T và await tạm dừng phạm vi nào.
- Áp dụng try/catch/finally, timeout, retry có giới hạn và state result.
- Phân tích timeline/thứ tự log, lỗi quên await và lỗi sau await.
- Tạo service giả lập test được, không phụ thuộc thời gian dài/mạng thật.

## 4. BẢN ĐỒ KIẾN THỨC

```text
Tác vụ trả ngay → T
Tác vụ trả sau → Future<T>
  async function ─await─> success T | error
       │ try/catch/finally
       └ state: idle → loading → success/error
Một kết quả nhỏ nhiều field → record + destructuring
Nhiều sự kiện theo thời gian → Stream<T> (giới thiệu)
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
final weather = fetchWeather();
print(weather.temperature);
```

Nếu fetchWeather trả `Future<WeatherResult>`, biến weather là Future, chưa phải kết
quả. Future không có field temperature. Ta cần chờ đúng chỗ; đồng thời phải xử lý
Future hoàn thành bằng error. “Bỏ Future” bằng cast không làm dữ liệu đến sớm hơn.

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Đồng bộ và bất đồng bộ

Sync: lời gọi hoàn thành trước khi dòng sau chạy. Async: lời gọi khởi tạo công việc
và trả vật đại diện; kết quả đến sau. Bất đồng bộ không đồng nghĩa chạy song song
CPU. Event loop sắp callback/microtask/event; ở mức này cần hiểu UI thread không nên
bị chặn bởi sleep/tính nặng.

### 6.2. Future

`Future<T>` đại diện một giá trị T hoặc error trong tương lai. Future có ba trạng
thái khái quát: incomplete, completed with value, completed with error. Một Future
chỉ hoàn thành một lần.

```dart
Future<String> loadMessage() {
  return Future.delayed(const Duration(seconds: 1), () => 'Sẵn sàng');
}
```

Future.delayed mô phỏng I/O, không chứng minh network. Không dùng delay production
để “đợi cho chắc”; await đúng Future báo hoàn thành.

### 6.3. `async` và `await`

```dart
Future<void> showMessage() async {
  print('Đang tải');
  final message = await loadMessage();
  print(message);
}
```

Async làm hàm trả Future. Await chỉ hợp trong async (hoặc context hỗ trợ), tạm dừng
phần còn lại của hàm cho đến khi Future hoàn thành; event loop vẫn xử lý việc khác.
Code trước await chạy đồng bộ đến điểm yield. Lỗi sau await đi qua Future/error path.

### 6.4. `try`, `catch`, `finally`

```dart
try {
  final weather = await fetchWeather();
  state = Success(weather);
} on TimeoutException {
  state = const Failure('Yêu cầu quá thời gian.');
} catch (error, stackTrace) {
  state = Failure('Không tải được: $error');
} finally {
  isLoading = false;
}
```

Catch cụ thể trước catch rộng. Finally chạy cả success/error và phù hợp dọn loading/
resource. Không nuốt `catch (_) {}` mà UI im lặng. Production log stack có kiểm soát,
không hiển thị stack trace cho người dùng.

### 6.5. Loading, success, error và empty

Một bool loading + nullable data + nullable error cho phép trạng thái mâu thuẫn. Với
bài nhỏ có thể quản lý cẩn thận; model sealed state/enum+fields làm invariant rõ hơn.

```dart
sealed class LoadState<T> { const LoadState(); }
class Loading<T> extends LoadState<T> { const Loading(); }
class Success<T> extends LoadState<T> { const Success(this.data); final T data; }
class Failure<T> extends LoadState<T> { const Failure(this.message); final String message; }
```

Empty có thể là Success với collection rỗng hoặc state riêng nếu UI/ý nghĩa khác.

### 6.6. Timeout và retry

```dart
final result = await fetchWeather().timeout(const Duration(seconds: 5));
```

Timeout làm Future wrapper lỗi khi quá thời gian; không bảo đảm công việc nền bị hủy.
Retry chỉ cho lỗi tạm thời, có giới hạn/backoff; không retry vô hạn hoặc thao tác tạo
đơn hàng không idempotent. Lab retry một lần để quan sát.

### 6.7. Record

```dart
typedef WeatherResult = ({
  double temperature,
  String description,
  DateTime updatedAt,
});
```

Record là typed aggregate cấu trúc. Named field tăng dễ đọc. Equality theo shape/
values. Dùng cho kết quả nhỏ cục bộ không cần identity/behavior. Class phù hợp model
bền, method, validation phức tạp hoặc public API muốn tiến hóa có kiểm soát.

### 6.8. Destructuring và pattern

```dart
final (:temperature, :description, :updatedAt) = await fetchWeather();
```

Pattern tách field thành biến. Tên/shape phải khớp kiểu. Có thể switch pattern để
xử lý state/result nhưng tránh cú pháp quá dày cho người mới. Không destructure nếu
giữ object giúp code rõ hơn.

### 6.9. Stream nhập môn

Future cho một kết quả; Stream cho chuỗi event/error/done theo thời gian. Ví dụ cảm
biến/nội dung tìm kiếm. `await for` lắng stream trong async function. Subscription
cần cancel trong Flutter lifecycle. Bài này chỉ phân biệt; không thay Future HTTP
một lần bằng Stream vô cớ.

### 6.10. Lỗi quên await và async void

Quên await có thể làm thứ tự sai, try/catch không bắt error sau, hoặc hàm kết thúc
trước save. Analyzer bắt một số trường hợp nhưng không mọi lỗi logic. `async void`
không cho caller await/catch; chỉ dùng callback framework bắt buộc void. Logic service
trả `Future<void>`.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
typedef WeatherResult = ({double temperature, String description});

Future<WeatherResult> fetchWeather({bool fail = false}) async {
  await Future<void>.delayed(const Duration(milliseconds: 300));
  if (fail) throw Exception('Không thể kết nối máy chủ');
  return (temperature: 31.5, description: 'Có mây');
}

Future<void> main() async {
  print('Đang tải...');
  try {
    final (:temperature, :description) = await fetchWeather();
    print('$description, $temperature°C');
  } catch (error) {
    print('Có lỗi: $error');
  } finally {
    print('Đã kết thúc yêu cầu.');
  }
}
```

Thứ tự success: loading→sau delay result→end. Error: loading→catch→end. Finally luôn
cuối. `main async` trả Future<void> để runtime chờ.

## 8. VÍ DỤ HƯỚNG DẪN

1. Future.delayed và log trước/sau không await.
2. Thêm await, dự đoán timeline.
3. Trả record, destructure.
4. Bật fail, try/catch/finally.
5. Timeout ngắn hơn delay để tạo TimeoutException.
6. Retry một lần với attempt count injectable.
7. Unit test fake delay/no real network.

## 9. PHÂN TÍCH MÃ

```text
main sync segment: print loading → call fetch → await yields
event loop handles events → delay completes → continuation queued
success: destructure/print → finally
error: Future completes error → catch → finally
```

Data input fail flag; processing delay/condition; output record/error. State chuyển
một chiều và mọi path kết thúc loading.

## 10. SO SÁNH

| Cách | Dùng khi | Tránh khi |
|---|---|---|
| T trực tiếp | kết quả có ngay | I/O chờ |
| Future<T> | một kết quả sau | nhiều event liên tục |
| Stream<T> | chuỗi event | request một lần đơn giản |
| Record | kết quả nhỏ, cục bộ | model có behavior/evolution |
| Class | domain model/state | tuple dùng một lần |
| await | luồng tuần tự dễ đọc | các Future độc lập cần song song (`Future.wait`) |

## 11. LỖI THƯỜNG GẶP

- `Future<X> has no getter`: quên await/đang giữ Future.
- Try/catch không bắt: Future khởi tạo nhưng không await/return trong try.
- Loading mãi: reset chỉ success; đưa cleanup vào finally/state transition.
- `setState after dispose`: sau await kiểm tra mounted ở Flutter.
- Retry recursion vô hạn: attempt/max và loại lỗi rõ.
- Dùng sleep chặn isolate: dùng async API/delay.
- Record shape mismatch: kiểm tra positional/named fields.

## 12. GHI NHỚ

Future là value-or-error sau; await không chặn event loop; async thay đổi return type;
finally dọn mọi path; state async phải không mâu thuẫn; timeout không đồng nghĩa cancel;
record hợp kết quả nhỏ; Stream là nhiều event.

## 13. CÂU HỎI

1. Future<T> có phải T? **Không.**
2. Await dừng toàn app? **Không, chỉ continuation của async function.**
3. Finally chạy khi return trong try? **Có trước khi hàm hoàn tất (trừ termination bất thường).**
4. Một HTTP GET trả một response dùng Future hay Stream? **Future; body streaming là trường hợp khác.**
5. Vì sao async void khó test? **Caller không await/catch completion.**
6. Timeout có hủy operation nền chắc chắn? **Không.**

## 14. BÀI TẬP BỐN MỨC

- Làm quen: đổi delay/data, dự đoán log.
- Củng cố: sửa quên await/loading/error.
- Vận dụng: tải hồ sơ giả success/error/empty.
- Mở rộng: Future.wait hai thành phố, retry backoff, sealed LoadState, Stream timer.

## 15. KẾT NỐI BÀI TIẾP THEO

Nhóm có logic Dart typed và async, nhưng Flutter prototype vẫn có nguy cơ dồn mọi
thứ vào main.dart. Bài 08 tổ chức model, view, service/repository và state UI.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Timeline UI/Future; state machine; record vs class table. Tự học bằng cách viết thứ
tự log trước khi chạy và tạo test error. Sẵn sàng khi giải thích được try đặt ở đâu
để bắt error sau await và mọi path rời loading.
