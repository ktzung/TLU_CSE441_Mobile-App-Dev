# Lab 07 — Tải dữ liệu thời tiết bất đồng bộ bằng Future, Stream và record

## 1. Bối cảnh và sản phẩm

Sinh viên thường xem thời tiết trước khi đi học. Student Life Companion cần tải dự báo hiện tại, cho phép thử lại khi lỗi và nhận các cập nhật nhiệt độ định kỳ. Để tập trung vào bất đồng bộ thay vì HTTP, lab dùng một gateway giả có độ trễ và lỗi được kiểm soát. Bài 15 sẽ thay gateway giả bằng API thật.

Bạn sẽ xây chương trình Dart console mô phỏng một màn hình: tải dữ liệu một lần bằng `Future`, kết hợp hai nguồn độc lập, nghe chuỗi cập nhật bằng `Stream`, hủy subscription và trả dữ liệu tổng hợp bằng record. Sản phẩm phải phân biệt loading, success, error và timeout; không nuốt exception; không để callback chạy sau khi tài nguyên đã đóng.

Bàn giao:

- model `WeatherReading` và record `WeatherDashboard`;
- `WeatherGateway` abstraction và fake có thể cấu hình;
- service dùng `async/await`, chạy song song đúng chỗ;
- stream cập nhật có quản lý vòng đời;
- test bằng `Completer`, fake async hoặc stream controller, không chờ ngẫu nhiên;
- timeline, ma trận test, nhật ký lỗi và hai mở rộng.

## 2. Mục tiêu và chuẩn hoàn thành

Sau lab, người học phải giải thích event loop ở mức ứng dụng; phân biệt synchronous value, `Future<T>` và `Stream<T>`; biết `await` tuần tự khác chạy song song; hiểu exception propagation; dùng record/named fields để trả nhiều giá trị; và đóng stream/subscription đúng quyền sở hữu.

Tạo package:

```text
dart create -t console-full weather_async_lab
cd weather_async_lab
dart pub add dev:test
```

Chuẩn tối thiểu: mọi async function khai báo kiểu trả rõ; không dùng `Future.delayed` dài trong test; independent calls chạy song song; timeout trở thành kết quả lỗi có nghĩa; stream kết thúc hoặc được hủy; không có unhandled asynchronous error; analyzer/test xanh.

## 3. Thiết kế luồng và kiểu dữ liệu

Vẽ timeline trước:

```text
t0  gọi loadDashboard
    ├── fetchCurrent(city) ─────────┐
    └── fetchAirQuality(city) ──┐   │
t1                              AQ  │
t2                                  Weather
t3  ghép record và trả về
```

Hai request độc lập nên bắt đầu cùng thời điểm. Sau khi dashboard hiện, người dùng có thể bật live updates:

```text
listen → reading1 → reading2 → reading3 → done
              └── cancel → không nhận thêm
```

Tạo model bất biến:

```dart
final class WeatherReading {
  const WeatherReading({
    required this.city,
    required this.temperatureC,
    required this.condition,
    required this.observedAt,
  });

  final String city;
  final double temperatureC;
  final String condition;
  final DateTime observedAt;
}

typedef WeatherDashboard = ({
  WeatherReading weather,
  int airQualityIndex,
  DateTime loadedAt,
});
```

Named record giúp caller đọc `.weather`, `.airQualityIndex`; nó phù hợp với gói dữ liệu nhỏ không cần identity riêng. Nếu dữ liệu có nhiều invariant/hành vi, dùng class thay record.

## 4. Checkpoint 1 — Gateway và fake có thể điều khiển

Định nghĩa:

```dart
abstract interface class WeatherGateway {
  Future<WeatherReading> fetchCurrent(String city);
  Future<int> fetchAirQuality(String city);
  Stream<WeatherReading> watchWeather(String city);
}
```

Fake nhận function/callback qua constructor hoặc dùng `Completer` do test giữ. Không hard-code `Random` trong fake test vì làm kết quả không tái lập. Demo console có thể dùng delay ngắn; test phải chủ động complete.

```dart
final class ControlledWeatherGateway implements WeatherGateway {
  ControlledWeatherGateway({
    required this.current,
    required this.airQuality,
    required this.updates,
  });

  final Future<WeatherReading> Function(String) current;
  final Future<int> Function(String) airQuality;
  final Stream<WeatherReading> Function(String) updates;
  // methods delegate to fields
}
```

Điểm dừng: service có thể phụ thuộc `WeatherGateway` mà không biết fake; test có thể phát success/error theo ý muốn.

## 5. Checkpoint 2 — Future, await và lan truyền lỗi

Viết hàm tải thời tiết đơn:

```dart
Future<WeatherReading> loadCurrent(String city) async {
  final normalized = city.trim();
  if (normalized.isEmpty) {
    throw ArgumentError.value(city, 'city', 'không được rỗng');
  }
  return gateway
      .fetchCurrent(normalized)
      .timeout(const Duration(seconds: 3));
}
```

Không bọc `try/catch` nếu không bổ sung ngữ cảnh hoặc phục hồi. Exception tự lan theo future tới caller. Nếu chuyển lỗi gateway thành domain exception, giữ nguyên cause/stack khi phù hợp:

```dart
try {
  return await gateway.fetchCurrent(normalized).timeout(timeout);
} on TimeoutException catch (error, stack) {
  Error.throwWithStackTrace(
    WeatherLoadException('Tải thời tiết quá thời gian.', error),
    stack,
  );
}
```

Test city trắng không gọi gateway; success trả đúng object; gateway error đến caller; timeout có loại/thông điệp đúng. Dùng timeout rất ngắn với future không complete hoặc fake clock nếu thư viện cho phép.

Điểm dừng: không có `catch (_) {}`; caller có thể phân biệt validation, timeout và lỗi nguồn.

## 6. Checkpoint 3 — Chạy hai Future song song

Cách tuần tự sau mất tổng thời gian `weather + AQ`:

```dart
final weather = await gateway.fetchCurrent(city);
final aqi = await gateway.fetchAirQuality(city);
```

Khởi động cả hai trước khi await:

```dart
Future<WeatherDashboard> loadDashboard(String city) async {
  final weatherFuture = gateway.fetchCurrent(city);
  final airQualityFuture = gateway.fetchAirQuality(city);

  final weather = await weatherFuture;
  final airQualityIndex = await airQualityFuture;
  return (
    weather: weather,
    airQualityIndex: airQualityIndex,
    loadedAt: clock(),
  );
}
```

Hoặc dùng `Future.wait`, nhưng record có khác kiểu nên cần cast/tuple không đẹp. Khởi động riêng rồi await giữ type safety.

Test song song bằng hai completer và bộ đếm call: gọi `loadDashboard` nhưng chưa complete; xác nhận cả hai gateway method đã được gọi. Nếu AQ chỉ được gọi sau khi weather complete, implementation đang tuần tự. Sau đó complete theo thứ tự ngược và kiểm tra record.

Phân tích lỗi: nếu một future lỗi, future kia vẫn có thể đang chạy vì Dart Future không tự hủy. Service cần chấp nhận điều đó hoặc gateway phải hỗ trợ cancellation. Ghi giới hạn này vào README.

Điểm dừng: test chứng minh concurrency bằng thứ tự gọi, không dựa vào đo thời gian máy.

## 7. Checkpoint 4 — Biểu diễn trạng thái tải

Console không có widget nhưng vẫn có state. Tạo sealed state:

```dart
sealed class LoadState<T> {
  const LoadState();
}
final class Loading<T> extends LoadState<T> { const Loading(); }
final class Data<T> extends LoadState<T> {
  const Data(this.value);
  final T value;
}
final class Failure<T> extends LoadState<T> {
  const Failure(this.message);
  final String message;
}
```

Viết controller nhỏ phát `Loading`, rồi `Data` hoặc `Failure`. Có thể trả `Stream<LoadState<WeatherDashboard>>` cho một lần tải, hoặc giữ state và callback. Chọn một cách, tránh kết hợp quá nhiều pattern.

Test thứ tự trạng thái chính xác. Với stream, dùng `expectLater(stream, emitsInOrder([...]))`. Không chỉ test state cuối vì loading là phần của trải nghiệm.

Điểm dừng: success, timeout và gateway error đều kết thúc loading; thông điệp cho người dùng không chứa stack trace.

## 8. Checkpoint 5 — Stream cập nhật và hủy subscription

Gateway fake có thể dùng `StreamController<WeatherReading>`. Service expose stream đã validation/transform:

```dart
Stream<WeatherReading> watch(String city) async* {
  final normalized = city.trim();
  if (normalized.isEmpty) {
    throw ArgumentError.value(city, 'city');
  }
  await for (final reading in gateway.watchWeather(normalized)) {
    if (reading.city == normalized) yield reading;
  }
}
```

Trong console/controller:

```dart
final subscription = service.watch('Hà Nội').listen(
  printReading,
  onError: printError,
  onDone: printDone,
);
// ...
await subscription.cancel();
```

Test ba event đến đúng thứ tự; error event được chuyển tiếp; close tạo done; cancel sau event đầu rồi add event hai không làm observer nhận thêm. Sau test, luôn close controller trong `tearDown` hoặc `addTearDown`.

Single-subscription stream phù hợp một consumer; broadcast stream cho nhiều listener nhưng event trước khi listen có thể mất và lifecycle phức tạp hơn. Không đổi sang broadcast chỉ để né lỗi “already listened”.

Điểm dừng: không rò controller/subscription; test kết thúc, không treo suite.

## 9. Checkpoint 6 — Retry có giới hạn

Viết retry cho thao tác đọc idempotent giả lập:

```dart
Future<T> retry<T>(
  Future<T> Function() operation, {
  int maxAttempts = 3,
  Duration delay = const Duration(milliseconds: 100),
}) async {
  Object? lastError;
  StackTrace? lastStack;
  for (var attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      return await operation();
    } catch (error, stack) {
      lastError = error;
      lastStack = stack;
      if (attempt < maxAttempts) await Future<void>.delayed(delay);
    }
  }
  Error.throwWithStackTrace(lastError!, lastStack!);
}
```

Trong production nên phân loại lỗi retryable và backoff tăng dần; lab lõi giới hạn ba lần. Test fake thất bại hai lần rồi thành công; luôn lỗi thì gọi đúng ba lần và ném lỗi cuối; success lần đầu gọi một lần. Tiêm hàm delay hoặc đặt `Duration.zero` trong test để nhanh.

Điểm dừng: không retry vô hạn; không retry `ArgumentError`; README nói rõ lỗi nào được thử lại.

## 10. Chương trình console và quan sát event loop

`main` chạy một dashboard thành công, một timeout/error và một stream ba cập nhật. In mốc trước/sau khi gọi để quan sát:

```text
1. Bắt đầu tải
2. Main tiếp tục làm việc
3. Nhận dashboard: 31°C, AQI 72
4. Live: 30.5°C
5. Live: 30.0°C
6. Đã hủy theo dõi
```

Không đảm bảo thứ tự bằng delay mơ hồ; fake demo nên có timeline cố định. Giải thích: gọi async function chạy đồng bộ tới await đầu tiên; phần tiếp theo được lên lịch khi future hoàn tất. Dart isolate không đồng nghĩa hai đoạn CPU-bound chạy song song; concurrency ở đây chủ yếu là chờ I/O.

Chạy `dart format .`, `dart analyze`, `dart test`, `dart run`. Nếu process không thoát, tìm controller/timer/subscription chưa đóng.

## 11. Ma trận kiểm thử bắt buộc

| Mã | Tình huống | Bằng chứng |
|---|---|---|
| T01 | city trắng | lỗi trước khi gọi gateway |
| T02 | current success | trả đúng reading |
| T03 | gateway error | lỗi lan có stack/ngữ cảnh |
| T04 | future không hoàn tất | timeout, không loading mãi |
| T05 | dashboard | cả hai call bắt đầu trước complete |
| T06 | hai future complete ngược | record vẫn đúng field |
| T07 | load state success | Loading → Data |
| T08 | load state lỗi | Loading → Failure |
| T09 | stream ba event | đúng thứ tự rồi done |
| T10 | stream error | observer nhận error |
| T11 | cancel | không nhận event sau cancel |
| T12 | retry fail 2, success 3 | ba calls, trả data |
| T13 | retry luôn lỗi | đúng maxAttempts, ném lỗi cuối |
| T14 | success lần đầu | không retry thừa |

Dùng `Completer` để điều khiển future. Không dùng stopwatch làm chứng cứ concurrency vì CI có tải không ổn định. Dùng `emitsInOrder` và `addTearDown` cho stream.

## 12. Lỗi thường gặp và cách chẩn đoán

**Quên `await`:** nhận `Future<WeatherReading>` thay reading hoặc exception thoát khỏi `try`. Analyzer và type explicit giúp phát hiện.

**Bắt lỗi nhưng không rethrow:** caller nhận null/default sai. Chỉ catch khi chuyển đổi hoặc phục hồi; dùng `rethrow` giữ stack.

**Hai call độc lập vẫn chậm:** future thứ hai được tạo sau await đầu. Khởi động cả hai trước.

**Stream test treo:** controller chưa close hoặc subscription chưa cancel. Đặt cleanup ngay khi tạo tài nguyên.

**Bad state: Stream has already been listened to:** nghe single-subscription stream hai lần. Thiết kế ownership hoặc tạo stream mới; không đổi broadcast không suy nghĩ.

**Callback sau dispose/close:** subscription còn sống. Hủy ở lifecycle boundary; trong Flutter sẽ là `dispose`.

**Retry che lỗi validation:** predicate retry quá rộng. Chỉ retry lỗi tạm thời.

**`async` không cần thiết:** hàm chỉ `return gateway.fetch...` mà không await/catch có thể trả future trực tiếp. Giữ async chỉ khi tăng rõ ràng hoặc cần transform.

Nhật ký ba lỗi phải nêu timeline kỳ vọng và timeline quan sát được.

## 13. Thử thách mở rộng

Chọn tối thiểu hai:

1. exponential backoff có jitter và delay injectable;
2. cache reading mới nhất, trả stale data khi timeout;
3. debounce yêu cầu theo city;
4. hợp nhất hai stream weather/AQI;
5. `asyncExpand` tải chi tiết cho mỗi event;
6. cancellation token giả lập và bỏ kết quả cũ;
7. isolate cho phép tính CPU-bound trên dữ liệu lớn;
8. stream broadcast có quản lý subscriber count.

Mỗi mở rộng cần timeline, test success và failure/cancel. Không tính điểm cho delay ngẫu nhiên không kiểm thử được.

## 14. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Model/record và abstraction rõ | 10 |
| Future, validation, timeout, error propagation | 15 |
| Chạy song song có test chứng minh | 15 |
| Loading/data/failure đầy đủ | 10 |
| Stream, error/done/cancel và cleanup | 20 |
| Retry giới hạn, test số lần gọi | 10 |
| Bộ test tái lập, không delay dài | 10 |
| Timeline, nhật ký, format/analyzer | 5 |
| Hai mở rộng có test | 5 |
| **Tổng** | **100** |

Điểm liệt: nuốt exception; stream/timer làm test không kết thúc; hoặc dùng delay/stopwatch làm bằng chứng duy nhất cho concurrency.

## 15. Gợi ý đáp án, bảo vệ và nộp bài

Record phù hợp dashboard nhỏ; class phù hợp nếu cần equality, validation sâu hoặc method. Có thể dùng `Future.wait` nếu ánh xạ kiểu an toàn, nhưng không chấp nhận cast mù từ `List<dynamic>`. Controller có thể expose stream state; bài đơn giản có thể dùng callback, miễn test được thứ tự và cleanup.

Câu hỏi bảo vệ:

1. Future được tạo ở thời điểm nào và `await` làm gì?
2. Test nào chứng minh hai request bắt đầu song song?
3. Vì sao một future lỗi không tự hủy future còn lại?
4. Single-subscription và broadcast khác nhau ở đâu?
5. `rethrow` khác `throw error` về stack trace ra sao?

Nộp source, test, README, timeline, output và nhật ký. README ghi timeout, retry policy, ownership controller/subscription và giới hạn cancellation.

Checklist:

- [ ] Kiểu trả Future/Stream/record rõ, không `dynamic`.
- [ ] Hai nguồn độc lập khởi động trước await.
- [ ] Loading luôn kết thúc bằng data hoặc failure.
- [ ] Stream có test event/error/done/cancel.
- [ ] Mọi controller/subscription được đóng.
- [ ] Retry giới hạn và không áp dụng validation error.
- [ ] Test không dùng delay dài hoặc Internet.
- [ ] Format, analyze, test, run thành công.
- [ ] Có hai mở rộng và nhật ký lỗi.

Lab hoàn thành khi bạn có thể giải thích timeline và quyền sở hữu của từng tác vụ bất đồng bộ. Mã “có await” chưa đủ; hệ thống phải có hành vi xác định khi chậm, lỗi, hủy và kết thúc.
