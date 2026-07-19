# Bài 07 — Bất đồng bộ, Future, Stream và Record trong Dart

## 1. Câu chuyện mở đầu: ứng dụng “đứng hình” khi chờ dữ liệu

Minh thêm chức năng tải thời tiết cho Student Life Companion. Hàm giả lập mất ba giây. Trong tư duy tuần tự, Minh muốn chương trình dừng ở dòng tải, nhận dữ liệu rồi mới làm việc tiếp. Nhưng trong ứng dụng giao diện, chặn luồng thực thi khiến nút không phản hồi, animation đứng và hệ điều hành có thể xem app là treo.

Giải pháp không phải “làm CPU chạy nhanh hơn”, mà là cho phép chương trình bắt đầu một công việc chờ I/O, tiếp tục xử lý sự kiện khác và quay lại khi kết quả sẵn sàng. `Future<T>` biểu diễn một kết quả sẽ có một lần; `Stream<T>` biểu diễn nhiều sự kiện theo thời gian. `async`/`await` giúp viết luồng bất đồng bộ dễ đọc mà không biến nó thành đồng bộ chặn.

Khi ghép thời tiết với chỉ số không khí, một record có tên giúp trả nhiều giá trị nhỏ gọn. Nhưng concurrency kéo theo lỗi mới: timeout, exception muộn, race, subscription không hủy và kết quả cũ đè kết quả mới. Bài này tập trung không chỉ cú pháp mà cả timeline và ownership.

## 2. Mục tiêu và bản đồ khái niệm

Sau bài, người học có thể:

- phân biệt synchronous, asynchronous, concurrency và parallelism;
- giải thích event loop ở mức ứng dụng Dart;
- tạo, trả và chờ `Future<T>`;
- dùng `async`, `await`, `then`, `try/catch/finally` đúng;
- chạy các Future tuần tự hoặc đồng thời có chủ ý;
- đặt timeout, retry có giới hạn và giữ stack trace;
- tạo/lắng nghe/hủy `Stream<T>`;
- phân biệt single-subscription và broadcast stream;
- dùng async generator `async*`, `yield` và `await for`;
- dùng record/destructuring cho kết quả đa trường;
- kiểm thử Future/Stream bằng completer/controller mà không delay tùy ý.

```text
Một kết quả sau này → Future<T>
Nhiều sự kiện theo thời gian → Stream<T>
Nhiều giá trị nhỏ cùng lúc → Record
Chờ I/O độc lập → bắt đầu cùng lúc, await sau
Tài nguyên dài hạn → xác định owner + cancel/close
```

## 3. Đồng bộ, bất đồng bộ, concurrency và parallelism

Đồng bộ:

```dart
final text = readFromMemory();
print(text); // chỉ chạy sau khi hàm trả
```

Bất đồng bộ:

```dart
final future = readFromNetwork();
print('Yêu cầu đã bắt đầu');
final text = await future;
print(text);
```

`await` tạm dừng **async function hiện tại**, không block toàn isolate theo cách chờ đồng bộ. Event loop có thể xử lý timers, I/O completions và UI events. Concurrency là nhiều tác vụ có tiến trình chồng lấp về thời gian; parallelism là thực thi thật sự đồng thời trên nhiều cores/isolate/threads. Future cho I/O concurrency không tự làm CPU-bound work chạy song song.

Nếu chạy vòng lặp CPU nặng trong main isolate, UI vẫn đứng dù hàm đánh dấu `async` nhưng không có await hữu ích. Khi cần CPU parallelism, cân nhắc isolate/`compute` trong Flutter.

## 4. Kiến trúc Event Loop và Microtask Queue (Deep Dive)

Dart hoạt động theo cơ chế **Single-Thread (Đơn luồng)** bên trong một Isolate. Nó quản lý các tác vụ bằng một **Event Loop (Vòng lặp sự kiện)** liên tục. 

Event Loop ưu tiên kiểm tra hai hàng đợi:
1. **Microtask Queue:** Dành cho các tác vụ cần làm ngay lập tức sau khi đoạn code đồng bộ hiện tại kết thúc (Ví dụ: Resolve một Future).
2. **Event Queue:** Dành cho các sự kiện bên ngoài (I/O, Timer, chạm màn hình UI).

> [!WARNING]
> **Deep Dive: Quy tắc "Đói sự kiện" (Event Starvation)**
> 
> Event Loop LUÔN dọn sạch toàn bộ `Microtask Queue` trước khi chuyển sang xử lý một tác vụ bên `Event Queue`. Do đó, nếu bạn lạm dụng `scheduleMicrotask` hoặc có quá nhiều Future giải quyết liên tục, bạn có thể vô tình chặn luồng vẽ giao diện UI (nằm ở Event Queue), gây ra hiện tượng đơ app.

```dart
void main() {
  print('A'); // Đồng bộ -> Chạy ngay
  Future(() => print('event')); // Đẩy vào Event Queue
  scheduleMicrotask(() => print('microtask')); // Đẩy vào Microtask Queue
  print('B'); // Đồng bộ -> Chạy ngay
}
```

Kết quả in ra sẽ luôn là:
```text
A
B
microtask
event
```

Không cần thuộc mọi chi tiết scheduler để viết app, nhưng phải hiểu callback không chen vào giữa đoạn synchronous đang chạy. 

> [!TIP]
> Khi cần thực hiện một phép tính cực nặng tốn nhiều thời gian (như parse một file JSON khổng lồ 50MB, hay xử lý ảnh bộ lọc), `async`/`await` là KHÔNG ĐỦ vì nó vẫn chạy trên main thread và sẽ làm đơ UI. Lúc này, bạn phải bắt buộc chuyển tác vụ sang một **Isolate** khác (sử dụng hàm `compute` hoặc `Isolate.run` trong Flutter) để chạy song song thực sự (Parallelism).

## 5. Future: lời hứa có đúng một kết quả hoặc lỗi

`Future<T>` hoàn tất một lần với value T hoặc error + stack trace:

```dart
Future<String> fetchMessage() {
  return Future<String>.delayed(
    const Duration(milliseconds: 300),
    () => 'Xin chào',
  );
}
```

Caller:

```dart
Future<void> main() async {
  final message = await fetchMessage();
  print(message);
}
```

Một Future không phải thread. Nó là object biểu diễn completion. Tạo future thường bắt đầu operation ngay; `await` không khởi động nó, chỉ đăng ký continuation/chờ kết quả.

`Future.value` tạo completion với value; `Future.error` với error; `Future.sync` chạy callback đồng bộ và bọc cả value/error thành Future. Trong production, I/O APIs tự trả future; không cần bọc mọi hàm bằng `Future(() => ...)`.

## 6. `async` và `await`: luồng thực thi thật sự

```dart
Future<WeatherReading> loadWeather(String city) async {
  final normalized = city.trim();
  if (normalized.isEmpty) {
    throw ArgumentError.value(city, 'city');
  }
  final response = await gateway.fetchCurrent(normalized);
  return response;
}
```

Luồng:

1. Caller gọi `loadWeather`, nhận Future gần như ngay.
2. Hàm chạy synchronous tới `await` đầu chưa hoàn tất.
3. Hàm tạm dừng; isolate xử lý events khác.
4. Gateway future complete.
5. Continuation được lên lịch; `response` nhận value.
6. Return complete future ngoài với WeatherReading.
7. Nếu trước/sau await ném lỗi, future ngoài complete error.

Một async function luôn trả Future (trừ `async*` trả Stream). Không dùng `async void` ngoài callback framework bắt buộc; `Future<void>` cho phép caller await và bắt lỗi.

## 7. `then`, chaining và khi nào ưu tiên await

Cùng logic:

```dart
gateway.fetchCurrent(city).then((reading) {
  return formatReading(reading);
}).catchError((error) {
  return 'Không tải được';
});
```

`then` trả Future mới; callback có thể trả value hoặc Future và chain tự flatten. `async/await` thường rõ hơn với nhiều bước/try-catch:

```dart
try {
  final reading = await gateway.fetchCurrent(city);
  return formatReading(reading);
} catch (error) {
  return 'Không tải được';
}
```

Không trộn then/await ngẫu nhiên. `then` hữu ích transformation pipeline nhỏ hoặc API callback; await phù hợp control flow imperative. Sai lầm phổ biến là quên return chain:

```dart
Future<void> save() {
  repository.save(); // không return/await; lỗi thoát khỏi caller
  return Future.value();
}
```

Sửa `return repository.save();` hoặc `await repository.save()`.

## 8. Error propagation, try/catch và stack trace

```dart
Future<WeatherReading> load() async {
  try {
    return await gateway.fetchCurrent('Hà Nội');
  } on TimeoutException catch (error, stack) {
    Error.throwWithStackTrace(
      WeatherLoadException('Kết nối quá chậm', error),
      stack,
    );
  }
}
```

`try` chỉ bắt lỗi Future nếu operation được `await` trong vùng try hoặc return chain được xử lý đúng. Đây không bắt:

```dart
try {
  gateway.fetchCurrent(city); // future lỗi sau khi try kết thúc
} catch (_) { ... }
```

`rethrow` ném lại lỗi hiện tại giữ stack tốt hơn `throw error`, vốn có thể thay điểm ném. `finally` chạy dù success/error và phù hợp reset loading/cleanup sync, nhưng phải cẩn thận mounted/UI lifecycle.

Không catch `_` rồi trả null mặc định. Chỉ catch khi phục hồi, chuyển sang typed failure hoặc thêm context. Unexpected errors cần log/propagate phù hợp.

## 9. Tuần tự và đồng thời

Tuần tự khi bước hai cần bước một:

```dart
final user = await fetchUser();
final courses = await fetchCourses(user.id);
```

Hai nguồn độc lập không nên khởi động tuần tự:

```dart
final weatherFuture = fetchWeather(city);
final aqiFuture = fetchAirQuality(city);

final weather = await weatherFuture;
final aqi = await aqiFuture;
```

Cả hai bắt đầu trước await đầu. Thời gian gần max(durationA, durationB), không phải tổng (bỏ overhead). `Future.wait` phù hợp cùng kiểu/list:

```dart
final results = await Future.wait([
  fetchWeather('Hà Nội'),
  fetchWeather('Đà Nẵng'),
]);
```

Nếu một Future lỗi, Future.wait hoàn tất lỗi theo policy; operations còn lại không tự hủy. Đọc option `eagerError/cleanUp` của SDK version khi cần. Concurrency cần giới hạn với nhiều requests, không `Future.wait` 10.000 thao tác mù.

## 10. Race condition và “latest wins”

User tìm “Hà”, rồi nhanh chóng tìm “Hà Nội”. Request đầu chậm hơn và hoàn tất sau, ghi đè UI bằng kết quả cũ. Dù isolate single-threaded, các completion interleave và tạo race logic.

Generation token:

```dart
int _requestId = 0;

Future<void> search(String query) async {
  final id = ++_requestId;
  final result = await repository.search(query);
  if (id != _requestId) return;
  state = SearchData(result);
}
```

Cách này bỏ kết quả cũ, không hủy network. Cancellation thực cần API/token/client hỗ trợ. Test bằng hai Completers hoàn tất ngược thứ tự; không dùng delay/stopwatch.

Các policy khác: first wins, serialize queue, merge. Chọn theo nghiệp vụ; đừng mặc định latest wins cho payment/save vì có thể mất thao tác.

## 11. Timeout và retry

```dart
final reading = await gateway
    .fetchCurrent(city)
    .timeout(const Duration(seconds: 5));
```

Timeout future wrapper complete error; underlying operation có thể vẫn chạy nếu không hỗ trợ cancel. UI phải bỏ kết quả muộn hoặc operation cleanup.

Retry:

```dart
Future<T> retry<T>(
  Future<T> Function() operation, {
  int maxAttempts = 3,
}) async {
  Object? lastError;
  StackTrace? lastStack;
  for (var attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      return await operation();
    } catch (error, stack) {
      lastError = error;
      lastStack = stack;
      if (attempt < maxAttempts) {
        await Future<void>.delayed(Duration(milliseconds: 200 * attempt));
      }
    }
  }
  Error.throwWithStackTrace(lastError!, lastStack!);
}
```

Production phải có `shouldRetry`, backoff/jitter, cancellation và idempotency. Không retry validation, authentication hoặc POST có side effect tùy tiện. Test delay bằng injection/Duration.zero.

## 12. Completer: điều khiển Future từ bên ngoài

```dart
final completer = Completer<WeatherReading>();
final future = completer.future;
completer.complete(reading);
// hoặc completeError(error, stack)
```

Completer hữu ích bridge callback API và test timeline. Không dùng nếu async function/Future constructor đã đủ. Chỉ complete một lần; complete lần hai gây StateError. Kiểm tra `isCompleted` chỉ khi protocol có khả năng callback lặp.

Test concurrency:

1. Fake gateway trả two completer futures.
2. Gọi service nhưng chưa complete.
3. Assert cả hai methods đã được gọi.
4. Complete AQ trước weather.
5. Await dashboard và assert fields.

Đây là bằng chứng mạnh hơn đo thời gian, vì CI timing không ổn định.

## 13. Stream: nhiều sự kiện theo thời gian

```dart
Stream<int> counter() async* {
  for (var i = 1; i <= 3; i++) {
    await Future<void>.delayed(const Duration(milliseconds: 100));
    yield i;
  }
}
```

Listen:

```dart
final subscription = counter().listen(
  (value) => print('data $value'),
  onError: (Object error, StackTrace stack) => print('error $error'),
  onDone: () => print('done'),
);
```

Stream có data events, error events và done. Error event không nhất thiết đóng stream; phụ thuộc source/handler/cancelOnError. `StreamSubscription` có `pause`, `resume`, `cancel`.

Future là một completion; Stream là sequence. Không trả Stream cho một response duy nhất chỉ để “reactive”. Không trả Future cho live sensor cần nhiều updates.

## 14. Single-subscription và broadcast stream

Single-subscription stream có một listener, phù hợp file/network sequence và giữ lifecycle rõ. Nghe lần hai thường lỗi. Broadcast cho nhiều listeners:

```dart
final controller = StreamController<WeatherReading>.broadcast();
```

Broadcast listener thường chỉ nhận events sau khi subscribe; không tự replay event cũ. Khi không listener, event có thể mất theo source. Nó phù hợp event bus/UI shared updates nhưng dễ rò/khó test nếu global.

Đừng đổi `.asBroadcastStream()` chỉ để sửa lỗi listened twice. Hỏi ownership: vì sao nghe hai lần? Có nên tạo stream mới hay chia sẻ state/replay? Broadcast còn cần quản lý `onListen/onCancel` để bật/tắt nguồn đắt tiền.

## 15. StreamController và ownership

```dart
final controller = StreamController<WeatherReading>();
controller.add(reading);
controller.addError(error, stack);
await controller.close();
```

Ai tạo controller thường chịu trách nhiệm close. Ai listen subscription chịu trách nhiệm cancel khi không cần, trừ khi stream tự kết thúc sớm. Trong Flutter State, cancel trong `dispose`; trong repository app-scope, composition root close.

Không expose controller public; expose `Stream<T> get stream => _controller.stream`. Caller không được add tùy tiện.

Rò controller/timer/subscription khiến test treo, callback sau dispose và memory leak. Viết ownership table:

| Tài nguyên | Owner | Tạo | Đóng/hủy |
|---|---|---|---|
| HTTP client | composition root | app start | app shutdown |
| subscription | page/controller | listen | dispose |
| stream controller | repository | constructor | repository.close |

## 16. Async generator và `await for`

`async*` trả Stream; `yield` phát event:

```dart
Stream<WeatherReading> validReadings(String city) async* {
  await for (final reading in gateway.watch(city)) {
    if (reading.city == city) yield reading;
  }
}
```

`yield*` forward stream khác. `await for` tự subscribe và chờ từng event; loop kết thúc khi stream done hoặc break/error. Nếu break, subscription được hủy theo semantics async iteration.

Transformations có sẵn: `map`, `where`, `asyncMap`, `asyncExpand`, `distinct`, `take`, `timeout`. `asyncMap` thường giữ order theo event chờ; `listen` gọi async callback không tự chờ serial như nhiều người tưởng:

```dart
stream.listen((event) async {
  await save(event); // callbacks có thể overlap
});
```

Nếu cần serialize, dùng `asyncMap(save).listen(...)` hoặc explicit queue, tùy contract.

## 17. Backpressure và tốc độ producer/consumer

Nếu producer phát nhanh hơn consumer, memory/queue có thể tăng. Dart streams có pause/resume ở subscription nhưng source có thể hoặc không thực sự giảm sản xuất. Với UI events, debounce/throttle/buffer có thể cần; core Dart không cung cấp mọi operator.

Ví dụ search keystrokes: debounce tránh gọi mỗi ký tự; switch/latest bỏ response cũ. Sensor: sample theo interval. File stream: consumer await thường tạo flow control tốt hơn callback async chồng.

Không thêm reactive package trước khi hiểu policy. Mỗi operator phải trả lời: event bị bỏ, trì hoãn, gộp hay hủy? Test timeline bằng fake clock/controller.

## 18. Record và destructuring

Record là value tập hợp có kiểu, nhẹ:

```dart
typedef WeatherDashboard = ({
  WeatherReading weather,
  int airQualityIndex,
  DateTime loadedAt,
});

final dashboard = (
  weather: reading,
  airQualityIndex: 72,
  loadedAt: DateTime.now(),
);

print(dashboard.weather);
```

Destructure:

```dart
final (:weather, :airQualityIndex, :loadedAt) = dashboard;
```

Record type phụ thuộc shape/field names và types. Records có structural equality theo fields. Dùng cho return nhiều giá trị liên quan nhỏ, private/internal DTO. Dùng class khi cần invariant, methods, identity, documentation/evolution public hoặc JSON annotations.

Đừng dùng positional record dài `(String, int, bool, DateTime, ...)`; named fields hoặc class dễ đọc hơn.

## 19. Ví dụ tích hợp: dashboard thời tiết

```dart
Future<WeatherDashboard> loadDashboard(String city) async {
  final normalized = city.trim();
  if (normalized.isEmpty) throw ArgumentError.value(city, 'city');

  final weatherFuture = gateway.fetchCurrent(normalized);
  final airFuture = gateway.fetchAirQuality(normalized);

  final weather = await weatherFuture.timeout(timeout);
  final airQualityIndex = await airFuture.timeout(timeout);

  return (
    weather: weather,
    airQualityIndex: airQualityIndex,
    loadedAt: clock(),
  );
}
```

Input: city. Processing: normalize/validate; start two I/O operations; await each typed result; timeout wrappers; combine with injected clock. Output: typed record. Errors: validation sync becomes failed Future vì function async; timeout/gateway errors propagate to caller mapping.

Lưu ý: nếu weather timeout trước, air future vẫn có thể complete/error mà không được await theo đường này, tùy runtime error handling. Một coordination approach/Future.wait/explicit catching có thể cần để không có unhandled error. Thiết kế lỗi concurrency phải test, không chỉ success.

## 20. Lỗi thường gặp và cách đọc

**`Future<X>` is not a subtype of `X`**: quên await hoặc signature sai. Thêm await trong async context, không cast.

**Unhandled asynchronous error**: future/stream error không có handler/await. Tìm operation fire-and-forget; trả/await hoặc có explicit unawaited policy.

**Bad state: Future already completed**: Completer complete hai lần. Sửa callback protocol/guard.

**Bad state: Stream has already been listened to**: nghe single-subscription stream lần hai. Thiết kế ownership/stream factory/broadcast đúng.

**setState called after dispose**: async/subscription complete sau owner. Hủy nguồn hoặc check mounted trước UI mutation; mounted không hủy work.

**Test timed out**: controller không close, future không complete hoặc timer sống. Cleanup bằng addTearDown và controlled completions.

**Operation vẫn chạy sau timeout**: timeout wrapper không cancel underlying work. Dùng generation/cancellation API.

## 21. Kiểm thử bất đồng bộ đáng tin cậy

```dart
test('starts independent requests before either completes', () async {
  final weather = Completer<WeatherReading>();
  final air = Completer<int>();
  final gateway = FakeGateway(weather.future, air.future);

  final resultFuture = WeatherService(gateway).loadDashboard('Hà Nội');
  expect(gateway.weatherCalls, 1);
  expect(gateway.airCalls, 1);

  air.complete(72);
  weather.complete(sampleReading);
  final result = await resultFuture;
  expect(result.airQualityIndex, 72);
});
```

Stream:

```dart
await expectLater(
  service.watch('Hà Nội'),
  emitsInOrder([reading1, reading2, emitsDone]),
);
```

Test error, timeout, cancel, done và latest-wins. Không `Future.delayed(seconds: 2)` trong test; inject delay/clock hoặc Completer/StreamController. Luôn close controller trong teardown.

## 22. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. **Event-loop timeline:** synchronous stack, await gap, I/O completion, continuation.
2. **Sequential vs concurrent:** hai bars nối tiếp so với chồng thời gian.
3. **Future vs Stream:** một completion node so với data-data-error-done timeline.
4. **Race A/B:** B request mới hoàn tất trước, A cũ bị generation guard bỏ.
5. **Ownership graph:** controller → stream → subscription và close/cancel arrows.

Câu hỏi:

1. `await` có block isolate? Không; nó tạm dừng async function và trả quyền event loop.
2. Future có tự chạy khi await? Operation thường bắt đầu khi future được tạo/gọi, await chỉ chờ.
3. Async có làm CPU work parallel? Không; cần isolate cho CPU-bound parallelism.
4. Vì sao try không bắt future không await? Lỗi xảy ra sau khi try synchronous đã kết thúc.
5. Hai Future độc lập chạy đồng thời thế nào? Tạo cả hai trước rồi await.
6. Timeout có cancel operation? Thường không tự động.
7. Stream khác Future? Nhiều events + done so với một value/error.
8. Broadcast có replay? Không mặc định.
9. Khi record hơn class? Gói nhỏ, không invariant/identity/method/evolution phức tạp.
10. Test concurrency không đo thời gian thế nào? Completer + call-order assertions.

## 23. Bài tập bốn mức và kết nối Lab 07

### Mức 1 — Nhận biết

Dự đoán thứ tự output của 8 đoạn sync/microtask/Future; xác định kiểu trả của async/async*; phân loại Future hay Stream.

### Mức 2 — Vận dụng

Viết `loadStudentSummary` chạy song song profile và credits, trả named record, timeout và typed error. Test bằng completer.

### Mức 3 — Phân tích

Cho search controller bị response cũ đè, listener async overlap và subscription không hủy. Vẽ timeline, sửa bằng generation/asyncMap/ownership và viết race tests.

### Mức 4 — Sáng tạo

Thiết kế weather dashboard có cache, live stream, retry/backoff, cancellation và app lifecycle. Nêu policy stale, backpressure, ownership; viết state machine và 15 tests.

### Kết nối Lab 07

Lab 07 dùng gateway giả để tải weather/AQI song song, phát loading/data/failure, nghe stream, cancel và retry. Hãy vẽ timeline trước mỗi checkpoint. Nếu không mô tả được operation nào bắt đầu, complete hoặc bị hủy ở đâu, code async chưa đủ rõ để tin cậy.
