# Đáp án và gợi ý Bài/Lab 07 — Future, Stream và Record

## Đáp án trọng tâm

`await` tạm dừng async function hiện tại, không block isolate. Future thường bắt đầu operation khi được tạo/gọi; await chỉ chờ. Async không làm CPU-bound code chạy song song; dùng isolate khi cần. `try` chỉ bắt Future error nếu await/return chain nằm trong vùng xử lý. Future có một completion, Stream có nhiều data/error events và done. Timeout wrapper không nhất thiết hủy operation. Broadcast không replay mặc định. Record phù hợp gói nhỏ không identity/invariant phức tạp.

## Khung bài tập

Mức 1 phải vẽ event order thay vì đoán “async chạy sau”. Mức 2 `loadStudentSummary` tạo profileFuture và creditsFuture trước await, trả named record, timeout và test Completers. Mức 3 search dùng generation id; stream async processing dùng asyncMap/queue; subscription cancel tại owner. Mức 4 weather design phải ghi cache/stale/retry/cancel/backpressure policies và state machine.

## Lời giải Lab 07

`WeatherGateway` có fetchCurrent, fetchAirQuality và watchWeather. Service validate city, đặt timeout và khởi động hai Futures trước await. Dashboard record gồm weather, AQI, loadedAt từ injected clock. Loading state phát trước Data/Failure.

Stream fake dùng StreamController; tests ba events, error, done và cancel. Owner tạo subscription thì cancel; owner controller thì close. Retry tối đa ba attempts, delay injectable/zero trong tests, không retry ArgumentError.

Test concurrency đúng: gọi service khi both completers pending rồi assert cả hai call counts đã là 1; complete theo thứ tự ngược và assert record. Không dùng stopwatch. Race latest-wins dùng request id nếu extension search/refresh.

## Lời giải thay thế

`Future.wait` chấp nhận nếu type mapping an toàn và error policy giải thích. Callback state thay Stream<LoadState> được nếu test order/cleanup. Record có thể thay class; class tốt hơn nếu cần invariant/equality public API.

## Lỗi cần phản hồi

- `async void`: caller không await/bắt lỗi.
- catch không await: error thoát vùng.
- request thứ hai tạo sau await đầu: tuần tự ngoài ý muốn.
- broadcast để né listened twice: chưa giải ownership.
- timer/controller chưa close: test treo.
- mounted dùng như cancellation: work vẫn chạy.

## Checklist đáp án

Timeline, gateway/fake, typed record/state, timeout/error mapping, tests 14 cases, stream cleanup table, deterministic console, nhật ký và hai extensions có race/failure tests.
