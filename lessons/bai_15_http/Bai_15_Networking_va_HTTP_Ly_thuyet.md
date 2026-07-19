# Bài 15 — Networking và HTTP: đưa dữ liệu từ máy chủ vào Flutter một cách chịu lỗi

## 1. Câu chuyện mở đầu: nhận được response chưa chắc là thành công

Student Life Companion đã lưu task cục bộ, nhưng thông báo đổi phòng và lịch khẩn đến từ máy chủ. Minh gọi `http.get`, `jsonDecode(response.body)` rồi hiển thị list. Khi server trả 500 kèm trang HTML, app báo FormatException; khi tiếng Việt thiếu charset, text lỗi; khi widget rebuild, request chạy liên tục. Một request tìm kiếm cũ hoàn tất sau request mới và đè UI. Test dùng API công cộng đôi khi fail dù code không đổi.

Networking là chuỗi boundary không đáng tin: DNS/kết nối/TLS có thể lỗi, request timeout, server trả status không thành công, body sai encoding/JSON/schema, auth hết hạn và app lifecycle kết thúc trước response. Thiết kế tốt kiểm từng lớp theo đúng thứ tự, map lỗi có nghĩa, giữ UI states rõ và kiểm thử không cần Internet.

Bài cuối nối kiến trúc, async, persistence và widget state. HTTP client nằm data boundary; repository có thể phối hợp cache; controller quản race; UI chỉ biết loading/data/empty/error/stale.

## 2. Mục tiêu và bản đồ pipeline

Sau bài, người học có thể:

- giải thích client, server, URI, endpoint, request, response;
- phân biệt HTTP methods, safety và idempotency;
- xây URI/query/headers đúng;
- phân loại status codes và kiểm status trước parse;
- decode body bytes bằng UTF-8;
- validate JSON và map domain model;
- tiêm `http.Client`, quản ownership/close;
- đặt timeout/retry/backoff có policy;
- thiết kế loading/data/empty/error/stale/refresh;
- xử lý auth, pagination, cache/race ở mức nền;
- test bằng MockClient/local fakes hoàn toàn offline;
- áp dụng HTTPS, secret/log/privacy hygiene.

```text
Intent
→ URI/request
→ transport/TLS
→ response status/headers
→ bytes decode
→ JSON syntax/shape
→ model validation
→ repository/cache/result
→ controller state
→ widget
```

Mỗi mũi tên có loại lỗi riêng; không gom tất cả thành “mất mạng”.

## 3. Client, server, endpoint và REST resource

Client Flutter gửi request tới server. Endpoint là URI + method contract, ví dụ `GET /v1/notices`. Resource-oriented API dùng nouns/path, methods biểu đạt operation; REST là tập constraints rộng hơn “JSON qua HTTP”. Không cần tranh luận thuần REST để viết client đúng contract.

Request gồm method, URI, headers, body tùy method. Response gồm status, headers, body bytes. Có response không đồng nghĩa thành công; 404/500 vẫn response hợp lệ ở transport.

API contract phải ghi:

- base URL/environment;
- method/path/query;
- headers/auth/content type;
- request/response schema;
- status/error schema;
- pagination/cache/rate limits;
- timeouts/idempotency.

Client không suy đoán mơ hồ. Contract tests/fixtures bảo vệ.

## 4. URI và endpoint construction

```dart
final uri = Uri.https(
  'api.example.edu',
  '/v1/notices',
  {'audience': 'student', 'limit': '20'},
);
```

URI gồm scheme, authority/host/port, path, query, fragment (không gửi server trong HTTP). Dùng Uri để percent-encode. Không nối chuỗi:

```dart
Uri.parse('$base/notices?q=$query'); // slash/space/& lỗi
```

Khi có base Uri path prefix, `resolve` semantics có thể thay last segment nếu thiếu trailing slash; test actual URI. Có thể helper dùng `replace(pathSegments:, queryParameters:)`.

Không đặt token/secret trong query vì logs/history/proxy; dùng Authorization header. Base URL config qua build/environment injection; không sửa source cho dev/prod. Chỉ allow expected schemes/hosts nếu user-controlled URL.

## 5. HTTP methods, safety và idempotency

- GET: đọc; safe, idempotent theo semantics.
- HEAD: headers như GET không body.
- POST: tạo/command; thường không idempotent.
- PUT: thay toàn representation; idempotent.
- PATCH: partial update; idempotency tùy operation.
- DELETE: idempotent về effect cuối theo semantics, response có thể khác lần sau.

Safe không có nghĩa bảo mật; nghĩa không yêu cầu thay server state. Idempotent giúp retry: gửi cùng request nhiều lần có intended effect cuối như một. Nhưng implementation server có side effects logs/counters.

Không auto retry POST tạo payment/task nếu không có idempotency key/contract; duplicate side effects. GET notices có thể retry lỗi tạm thời.

Request body JSON cần `Content-Type: application/json`; response preference `Accept: application/json`.

## 6. Headers, content negotiation và auth

```dart
final response = await client.get(
  uri,
  headers: {
    'Accept': 'application/json',
    if (token != null) 'Authorization': 'Bearer $token',
  },
);
```

Header names case-insensitive theo HTTP, library map semantics. Content-Type nói body media type/charset. Accept nói client muốn gì. Authorization token đến provider/secure storage, không hard-code.

Không log toàn headers; redact Authorization/Cookie. Correlation/request id có thể log. User-Agent/platform headers theo policy.

CORS là browser-enforced policy; Flutter mobile không bị CORS như web nhưng Flutter web có. Không “sửa CORS” client bằng bypass; server/proxy phải cho origin/method/headers.

## 7. Status code trước body

Nhóm:

- 1xx informational;
- 2xx success;
- 3xx redirect/cache;
- 4xx client/request/auth/rate;
- 5xx server failure.

Các mã thường gặp: 200, 201, 204, 304, 400, 401, 403, 404, 409, 422, 429, 500, 502, 503, 504.

Endpoint GET notices contract mong 200. `204` có thể map empty nếu contract nói vậy, hoặc protocol error. Không chỉ `statusCode == 200` cho mọi endpoint; POST có 201, DELETE 204.

Sai:

```dart
final decoded = jsonDecode(response.body); // 500 HTML → FormatException sai nghĩa
if (response.statusCode != 200) ...
```

Đúng: status classification trước success-body parsing. Error body parsing riêng và defensive, không giả schema giống success.

## 8. Transport errors khác HTTP errors

Transport: DNS, socket, TLS, connection reset, timeout—có thể không có response/status. HTTP 500 nghĩa transport thành công tới server và server trả lỗi.

Typed failures:

```text
ConnectionFailure
TimeoutFailure
UnauthorizedFailure
ForbiddenFailure
NotFoundFailure
RateLimitedFailure(retryAfter)
ServerFailure(status)
InvalidDataFailure
UnknownFailure
```

UI action khác: auth login, rate wait, server retry, invalid data report, notFound back. Không map `ClientException`/SocketException cụ thể trực tiếp widget; repository/application boundary chuyển.

Platform web may throw different types; abstraction/test expected package behavior.

## 9. HTTP client injection và ownership

```dart
final class NoticeApi {
  NoticeApi({
    required http.Client client,
    required Uri baseUri,
    Duration timeout = const Duration(seconds: 10),
  })  : _client = client,
        _baseUri = baseUri,
        _timeout = timeout;

  final http.Client _client;
  final Uri _baseUri;
  final Duration _timeout;
}
```

Tiêm client cho connection reuse, configuration và MockClient. Không gọi top-level `http.get` trong mỗi widget/build. Composition root tạo client; owner đóng khi app/service scope kết thúc. Nếu API tạo client internal, API phải expose close, nhưng ownership dễ ẩn.

Không đóng shared client sau mỗi request. Không dùng client sau close. Trong tests, fake client lifecycle có thể assert close nếu contract.

Interceptors/retry/auth wrapper có thể implement BaseClient/decorator; tránh god network service.

## 10. Timeout và cancellation giới hạn

```dart
final response = await _client.get(uri).timeout(_timeout);
```

`Future.timeout` khiến wrapper complete TimeoutException; underlying socket/request không nhất thiết cancel. `http` client/request cancellation options phụ thuộc API; closing shared client để cancel một request có thể phá requests khác.

Controller dùng request generation để bỏ response muộn. True cancellation cần client/operation support hoặc per-request client trade-off. App lifecycle không nên update disposed UI.

Timeout policy có connect/read/overall distinctions; simple package call thường overall wrapper. Giá trị theo UX/endpoint/network, không “10s universal”. User-triggered retry và progress.

## 11. Bytes, charset và UTF-8

HTTP body là bytes. `response.body` decode theo header/library fallback; server thiếu/sai charset có thể làm tiếng Việt lỗi. Nếu API contract JSON UTF-8:

```dart
final text = utf8.decode(response.bodyBytes);
final decoded = jsonDecode(text);
```

JSON RFC dùng Unicode/UTF encodings; API thường UTF-8. `utf8.decode` mặc định báo malformed; không `allowMalformed: true` rồi che corruption trừ policy.

> [!NOTE]
> **Deep Dive: Parse JSON khổng lồ với Isolate (Concurrency)**
> 
> Nếu server trả về một cục JSON vài Megabytes, hàm `jsonDecode()` sẽ ngốn rất nhiều CPU. Do Dart chạy đơn luồng, việc parse này chặn đứng Event Loop, khiến mọi animation trên UI bị khựng lại (Jank/Stutter).
> Giải pháp: Đẩy việc parse JSON sang một luồng khác bằng **Isolate**.
> Từ Dart 2.15, bạn có thể dùng hàm `compute` (hoặc `Isolate.run()`) rất dễ dàng:
> ```dart
> final parsed = await Isolate.run(() => jsonDecode(text));
> ```
> Lưu ý: Chỉ dùng Isolate cho JSON rất lớn (thường > 1MB) vì bản thân việc tạo luồng mới cũng tốn một lượng chi phí nhỏ (overhead).

Large payload streaming cần streamed response/decoder, không load all bytes. Notices nhỏ dùng Response đủ.

Test `Response.bytes(utf8.encode('...tiếng Việt...'), 200)`; đừng chỉ ASCII.

## 12. JSON syntax, shape và model validation

`jsonDecode` trả dynamic. Kiểm root:

```dart
final decoded = jsonDecode(text);
if (decoded is! List) {
  throw const FormatException('Notices response phải là array.');
}

return decoded.map((item) {
  if (item is! Map<String, dynamic>) {
    throw const FormatException('Notice item phải là object.');
  }
  return mapper.fromJson(item);
}).toList(growable: false);
```

Runtime maps từ json thường `Map<String,dynamic>`, nhưng nested/type checks cần. Mapper validate id/title/body/date/enum. Decide fail whole vs skip bad item. Critical list nên fail/telemetry; feed có thể skip with warning. Không âm thầm `whereType` nếu data loss không được công bố.

Domain không chứa nullable vì server đôi lúc thiếu; boundary resolve/default/error.

## 13. Ví dụ Notice API hoàn chỉnh

```dart
Future<List<Notice>> fetchNotices() async {
  final uri = buildNoticesUri(_baseUri);
  final response = await _client
      .get(uri, headers: const {'Accept': 'application/json'})
      .timeout(_timeout);

  if (response.statusCode != 200) {
    throw NoticeHttpException(
      statusCode: response.statusCode,
      message: 'Không thể tải thông báo.',
    );
  }

  final text = utf8.decode(response.bodyBytes);
  final value = jsonDecode(text);
  if (value is! List) {
    throw const FormatException('Expected notice array.');
  }
  return value.map(_mapNoticeItem).toList(growable: false);
}
```

Input: base config/query. Processing: URI→GET→timeout→status→UTF8→JSON→shape→model. Output typed list; empty list success. Errors retain layer meaning.

Do not expose this exception raw UI; repository maps. API layer unit test every stage.

## 14. Repository và cache

```dart
abstract interface class NoticeRepository {
  Future<NoticeResult> getNotices({bool forceRefresh = false});
}
```

Cache policy:

- open: return cache immediately + refresh;
- remote success: replace cache/timestamp;
- remote failure + cache: stale data + warning;
- failure no cache: error;
- invalid cache: discard/recover, remote;
- force refresh: bypass freshness but may preserve fallback.

Result includes items, isStale, fetchedAt. Cache from Bài14 has schema/version. HTTP cache headers (ETag/Last-Modified/Cache-Control) can improve; app cache must respect privacy/account.

Repository does not merely wrap API one-to-one if coordination needed. UI still not know status/cache implementation.

## 15. UI state machine

```text
idle → loading → data(items)
              → empty
              → error(failure)

data → refreshing(data kept)
     → data(new)
     → stale(data old + warning)
```

Loading initial khác refresh. Empty is success. Error message/action typed. Stale communicates old data. Avoid booleans producing loading+error+empty simultaneously; sealed state/controller.

Request in init/controller, not build. FutureBuilder acceptable simple one-shot if future stored init; controller better refresh/cache/race. Retry assigns new future/set state exactly once.

Progress semantics; disable duplicate retry; long errors wrap. `RefreshIndicator` future completes when operation done.

## 16. Race: response cũ đè mới

```dart
int _generation = 0;

Future<void> refresh() async {
  final generation = ++_generation;
  final result = await repository.getNotices(forceRefresh: true);
  if (generation != _generation || isDisposed) return;
  state = mapResult(result);
}
```

Alternative guard `_isLoading` serializes, but user query changes may need latest wins. Request generation doesn't cancel work. Save/payment use queue/idempotency, not latest wins.

Test A/B Completers complete B then A, state remains B. Also dispose before completion. Do not rely delay timing.

## 17. Retry, backoff và Retry-After

Retry only transient/idempotent:

- connection/timeout: maybe;
- 429: use Retry-After/policy;
- 500/502/503/504: maybe;
- 400/401/403/404/invalid JSON: generally no blind retry.

Exponential delay `base * 2^(attempt-1)` + jitter prevents thundering herd. Cap attempts/delay. Inject sleeper/random for tests. Stop on app cancellation/offline policy.

Manual retry gives control. Auto retry background may show loading stale. POST requires idempotency key/server guarantee. Do not retry token refresh recursively; single-flight auth flow.

## 18. Authentication và token refresh

401 may mean missing/expired token; 403 authenticated but forbidden (server-specific contract). Token provider adds header. On 401, refresh token once, update secure store, retry original once. Concurrent 401s should share one refresh Future (single-flight), not trigger five refreshes.

If refresh fails, emit auth-required/logout. Avoid infinite 401→refresh→401. Do not log tokens. CSRF/cookies concerns differ web/native. Secure transport HTTPS mandatory.

Auth implementation belongs client decorator/repository/auth service, not every screen.

## 19. Pagination

Offset/page or cursor. Cursor robust with changing datasets. State:

```text
items, nextCursor, isLoadingMore, hasMore, loadMoreError
```

Guard duplicate loadMore; append with id dedup/order policy; refresh resets cursor/generation; old pagination response must not append after refresh. Empty initial vs end-of-list.

List scroll threshold triggers; server may return duplicates/missing. Test page 1/2, last, error+retry, refresh during load, duplicate id. Do not load all pages recursively.

## 20. HTTP caching validators

Server returns `ETag: "abc"`; client later sends `If-None-Match: "abc"`. `304 Not Modified` has no new body; use cache. Last-Modified/If-Modified-Since similar but time resolution issues.

Respect Cache-Control/max-age/no-store/private. Sensitive notices/account cache namespaced. App-level local cache and HTTP client cache may overlap; define owner. 304 without local cached body is error/refetch without validator.

ETag also supports optimistic concurrency (`If-Match`) for updates, returning 412 on conflict.

## 21. Security và privacy

> [!WARNING]
> **Deep Dive: Đừng bao giờ tắt HTTPS và cái giá của TLS Handshake**
> 
> Lệnh `client.get(Uri.https(...))` không chỉ gửi text. Dưới nắp ca-pô, nó thực hiện quá trình bắt tay **TLS Handshake** cực kỳ phức tạp để đàm phán mã hóa và xác thực chứng chỉ (Certificate) của server.
> Trên môi trường Dev, nếu server ảo của bạn chưa có chứng chỉ hợp lệ (Self-signed), ứng dụng sẽ báo lỗi `CERTIFICATE_VERIFY_FAILED`. Nhiều lập trình viên sẽ "sửa nhanh" bằng cách ghi đè hàm `badCertificateCallback` để bỏ qua lỗi này. 
> **Tuyệt đối không** mang đoạn code bypass đó lên Production (Release Mode), vì nó tạo ra lỗ hổng Man-in-the-Middle (MITM), tin tặc ở quán Cafe có thể giả mạo server của bạn đánh cắp mọi token, mật khẩu!

- HTTPS; never disable certificate validation for production.
- Secrets not source/query/log.
- Validate server data despite TLS; TLS protects transport/authenticity, not schema correctness.
- Limit payload size/time to mitigate resource exhaustion.
- Redact headers/body/PII in logs/analytics.
- URL launch/WebView/HTML needs separate sanitization/allowlist; Text does not execute HTML.
- Certificate pinning has rotation/operational risks; only threat-model driven.
- Dev/prod endpoints separated; no trusting user-supplied host blindly.

Networking is a security boundary. “API returned it” does not mean safe to render/execute.

## 22. Observability mà không rò dữ liệu

Log method, route template (not sensitive query), status category, latency, request id, retry count. Do not log full body/token/email. Metrics: success rate, p95 latency, error classes, cache hit/stale.

Correlation ids from server help debug. Sampling and user consent/privacy. Errors keep technical cause/stack internally; UI friendly message.

Testing/dev logs can be verbose with fixtures but production redacted. Analytics events should not duplicate notices content.

## 23. MockClient và deterministic tests

```dart
test('decodes Vietnamese UTF-8 response', () async {
  final client = MockClient((request) async {
    expect(request.method, 'GET');
    expect(request.headers['Accept'], 'application/json');
    return http.Response.bytes(
      utf8.encode(validFixture),
      200,
      headers: {'content-type': 'application/json; charset=utf-8'},
    );
  });

  final api = NoticeApi(
    client: client,
    baseUri: Uri.parse('https://example.test/v1/'),
  );
  final result = await api.fetchNotices();
  expect(result.single.title, 'Đổi phòng học');
});
```

Tests: URI/header, 200 list/empty, malformed/root/item, Unicode, each status, timeout, mapping. No public Internet. MockClient returns controlled response but doesn't fully simulate DNS/TLS/stream; integration local mock server/contract tests supplement.

Mutation: body 500 HTML ensures status check before parse by expected exception type.

## 24. Widget/controller tests

Fake repository + Completer:

- loading before completion;
- data/empty/error;
- retry call count exactly + state;
- refresh preserves data/progress;
- stale banner;
- A/B race;
- dispose before completion;
- text scale/320 layout;
- pagination/last page if implemented.

Do not pumpAndSettle with indefinite progress. Pump, complete, pump. Test callback behavior, not HTTP in widget test. API tests already cover transport mapping.

Layered tests make failures local: mapper/API/repository/controller/widget. One end-to-end happy test doesn't cover error matrix.

## 25. Lỗi thường gặp và cách đọc

**SocketException/ClientException:** transport; check connectivity/host/TLS, map not status.

**TimeoutException:** wrapper elapsed; underlying may continue.

**FormatException Unexpected character `<`:** likely HTML error parsed as JSON; status/content-type/order.

**type List<dynamic> not subtype List<Map...>:** cast mù. Validate/map elements.

**401 loop:** refresh policy missing guard/single-flight.

**429 storm:** retry ignores Retry-After/backoff.

**Request repeated:** API future created build.

**Old data after search:** race generation.

**Bad UTF Vietnamese:** response.body charset; decode bodyBytes UTF8 contract.

**Tests flaky:** Internet/time/random; MockClient/completer/injected sleeper.

## 26. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. Request-response pipeline with failure at each stage.
2. Status-before-parse decision tree.
3. API→repository/cache→controller→UI layers.
4. Request A/B race timeline/generation guard.
5. Retry exponential timeline and non-retry statuses.
6. Cache ETag 200→conditional GET→304.

Câu hỏi:

1. Response có nghĩa success? Không; kiểm status/contract.
2. GET idempotent giúp gì? Retry an toàn hơn về intended effect.
3. Vì sao Uri thay nối chuỗi? Encoding/path/query correctness.
4. Vì sao bodyBytes? Chủ động UTF-8/byte contract.
5. Cast JSON có map model? Không; validate/construct.
6. Timeout có cancel? Không nhất thiết.
7. 401 vs 403? Auth missing/expired vs forbidden theo contract, cần server semantics.
8. Empty vs error? Empty là success không items.
9. Vì sao inject Client? Test/config/reuse/ownership.
10. Test không Internet vì sao? Deterministic/fast/no third-party changes.

## 27. Bài tập bốn mức và kết nối Lab 15

### Mức 1 — Nhận biết

Phân loại 25 statuses/errors, chọn retry/no-retry, sửa URI/header/parse-order snippets.

### Mức 2 — Vận dụng

Xây typed API GET courses với UTF-8/model validation/MockClient và UI four states.

### Mức 3 — Phân tích

Chẩn đoán client gọi build, status parse, auth retry loop, request race và flaky tests. Vẽ pipeline/state rồi refactor.

### Mức 4 — Sáng tạo

Thiết kế offline-first paginated notices với ETag, stale cache, auth refresh, backoff, telemetry, privacy và cancellation. Viết failure matrix/30 tests.

### Kết nối Lab 15

Lab 15 triển khai feature Notices đầy đủ. Trước code, lập bảng endpoint/status/schema/retry/cache và state machine. Mỗi test phải chứng minh một boundary; khi lỗi xảy ra, thông điệp/type phải nói đúng tầng thay vì tất cả biến thành “Không có mạng”.
