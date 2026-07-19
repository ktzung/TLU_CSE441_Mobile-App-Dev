# Lab 15 — Đọc thông báo từ API và xây luồng mạng chịu lỗi

## 1. Bối cảnh và sản phẩm

Student Life Companion đã lưu task cục bộ, nhưng thông báo đổi phòng, bảo trì và lịch khẩn phải cập nhật từ máy chủ. Mạng có thể chậm, mất, trả status lỗi hoặc JSON khác hợp đồng. Một màn hình chỉ chạy với response 200 mẫu chưa phải networking hoàn chỉnh.

Bạn sẽ xây feature **Notices** theo các ranh giới domain/data/application/presentation: model validate JSON, API client được tiêm `http.Client`, repository tùy chọn cache, controller/state có loading/data/empty/error/stale và UI retry/refresh. Toàn bộ network tests chạy offline bằng `MockClient`.

Bàn giao:

- `Notice` model và JSON mapper;
- `NoticeApi` kiểm tra URI/header/status/UTF-8/timeout;
- typed failures và repository abstraction;
- UI đủ loading, data, empty, error, retry;
- pull-to-refresh và chống response cũ nếu triển khai;
- unit/widget tests, fixtures, API contract và nhật ký lỗi.

## 2. Mục tiêu và quality gate

Sau lab, người học phải giải thích client/server/request/response; xây URI; phân loại HTTP status; decode byte UTF-8 và validate JSON; tách API khỏi UI; tiêm client để test; quản lý request lifecycle; phân biệt retryable/non-retryable; và không rò secret/log nhạy cảm.

Quality gate:

- không gọi API trong `build`;
- không dùng endpoint Internet thật trong automated tests;
- status được kiểm tra trước parse;
- dùng `utf8.decode(response.bodyBytes)` cho tiếng Việt;
- không cast JSON mù;
- timeout/error/empty khác nhau;
- retry tạo đúng một request mới và có giới hạn;
- client ownership/close rõ;
- analyzer/tests xanh, không secret trong source.

## 3. Hợp đồng API và kiến trúc

Giả định:

```http
GET /v1/notices?audience=student&limit=20
Accept: application/json

200 OK
[
  {
    "id": 17,
    "title": "Đổi phòng học",
    "body": "Lớp CSE441 chuyển sang P.302.",
    "publishedAt": "2026-07-19T08:00:00Z",
    "priority": "urgent"
  }
]
```

Kiến trúc:

```text
NoticePage → NoticeController → NoticeRepository → NoticeApi → http.Client
     ↑             state             abstraction       mapper
```

Không để `http.Response` hoặc `Map<String,dynamic>` đi tới widget. URI/base URL truyền qua composition root. Token nếu có đến từ provider/cấu hình an toàn, không hard-code.

## 4. Checkpoint 1 — Model và mapper không tin dữ liệu ngoài

```dart
enum NoticePriority { normal, important, urgent }

@immutable
class Notice {
  const Notice({
    required this.id,
    required this.title,
    required this.body,
    required this.publishedAt,
    required this.priority,
  });

  final int id;
  final String title;
  final String body;
  final DateTime publishedAt;
  final NoticePriority priority;
}
```

Mapper kiểm tra id int dương, title/body string sau trim không rỗng, publishedAt string parse được và priority thuộc mapping công bố. Không dùng enum `byName` nếu wire names có thể khác tên nội bộ; explicit map bền hơn.

Tests với fixtures:

- item hợp lệ tiếng Việt;
- thiếu từng field;
- id/string sai kiểu;
- title whitespace;
- date hỏng;
- priority lạ;
- extra field được bỏ qua.

Quyết định unknown priority: lab map về `normal` chỉ nếu API contract cho forward-compatible default; nếu không, ném `FormatException`. Chọn và ghi rõ.

Điểm dừng: sau mapper, domain object luôn hợp lệ; UI không cần null-check field bắt buộc.

## 5. Checkpoint 2 — Tiêm Client và xây URI

Thêm package `http` theo phiên bản tương thích project, ví dụ:

```yaml
dependencies:
  http: ^1.6.0
```

API constructor:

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

Xây endpoint bằng `baseUri.replace` hoặc `Uri.https` có queryParameters; tránh nối `'$base/notices?...'` gây slash/encoding lỗi. Test URL path, encoded audience và limit.

Client do composition root tạo và đóng khi app/service scope kết thúc. Nếu API tự tạo client, API cần `close`; nhưng dependency injection + owner bên ngoài rõ hơn cho test/chia sẻ connection.

Điểm dừng: `NoticeApi` không new `http.Client` ẩn; test quan sát request hoàn chỉnh.

## 6. Checkpoint 3 — GET, timeout, status và UTF-8

```dart
Future<List<Notice>> fetchNotices() async {
  final uri = _buildNoticesUri();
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
  final decoded = jsonDecode(text);
  if (decoded is! List) {
    throw const FormatException('Response phải là JSON array.');
  }
  return _mapItems(decoded);
}
```

Không parse error body như success. Với `204`, contract GET này coi là protocol error hoặc empty; ghi rõ. `304` chỉ hợp lệ khi triển khai conditional cache. `429` có thể đọc `Retry-After` trong mở rộng.

`response.body` phụ thuộc charset header; `bodyBytes` + UTF-8 chủ động bảo vệ tiếng Việt. Nếu server contract cho encoding khác, xử lý theo header có thư viện phù hợp.

Test `Response.bytes(utf8.encode(...), 200)` để bắt lỗi encoding. Test 404/500 body HTML không chạy jsonDecode—xác nhận exception là HTTP, không Format.

Điểm dừng: thứ tự pipeline là transport → status → bytes decode → JSON shape → item mapping.

## 7. Checkpoint 4 — Typed failure và phân loại retry

Không đưa raw exception thẳng UI. Tạo failure:

```dart
sealed class NoticeFailure {
  const NoticeFailure(this.userMessage);
  final String userMessage;
}

final class NoticeTimeout extends NoticeFailure { ... }
final class NoticeUnauthorized extends NoticeFailure { ... }
final class NoticeUnavailable extends NoticeFailure { ... }
final class NoticeInvalidData extends NoticeFailure { ... }
final class NoticeUnknownFailure extends NoticeFailure { ... }
```

Repository/application boundary map:

- `TimeoutException` → timeout, retryable;
- 401/403 → auth/permission, không retry mù;
- 404 → endpoint/resource issue, thường không retry;
- 429 → rate limited, retry theo policy/server header;
- 5xx → temporarily unavailable, có thể retry GET;
- FormatException → invalid server data, retry thường không giúp ngay;
- client/network exception → connection failure.

Giữ technical cause/stack để log phát triển, nhưng UI chỉ user message. Không log Authorization/body cá nhân.

Điểm dừng: table mapping có unit tests; không catch mọi thứ thành “mất mạng”.

## 8. Checkpoint 5 — Repository và cache policy

Lõi có thể là:

```dart
abstract interface class NoticeRepository {
  Future<NoticeResult> getNotices({bool forceRefresh = false});
}
```

Nếu chưa cache, repository delegate API và map failure. Nếu dùng persistence Lab 14, cache last successful response/domain models và timestamp:

- normal open: show cache nhanh rồi refresh;
- success: update cache;
- network fail + cache: return stale data + warning;
- fail không cache: error;
- invalid cache: bỏ cache có cảnh báo, vẫn gọi remote.

Typed result có `NoticeSuccess(items, isStale, fetchedAt)` và `NoticeError(failure)`. Empty là success items rỗng, không error.

Test forceRefresh gọi API; cache hit policy; stale fallback; remote success thay cache. Nếu lab lõi bỏ cache, vẫn phải giữ abstraction để UI không phụ thuộc transport.

Điểm dừng: widget không import `package:http` hoặc xem status code.

## 9. Checkpoint 6 — Controller và state machine

```text
idle → loading → data(items, refreshing=false)
             ├→ empty
             └→ error(failure)

data --refresh--> data(items, refreshing=true)
                  ├→ data(new)
                  └→ data(old, warning)
```

Initial load có full-screen/section loading. Refresh không nhất thiết xóa data cũ; giữ list và chỉ báo progress để tránh nhấp nháy. Controller guard request trùng:

```dart
if (_isLoading) return;
```

Hoặc request generation id để chỉ latest response được áp dụng:

```dart
final requestId = ++_requestId;
final result = await repository.getNotices(...);
if (requestId != _requestId) return;
```

Đây không hủy network, chỉ bỏ response cũ. Nếu dispose notifier, kiểm tra lifecycle trước notify. Test request A rồi B, B complete trước; state cuối phải B.

Điểm dừng: không có hai nguồn state (`FutureBuilder` future + controller state) mâu thuẫn. Chọn một pattern.

## 10. Checkpoint 7 — UI năm trạng thái và retry

`NoticePage` gọi load trong `initState`/controller, không trong build. Render:

- loading: progress + semantic “Đang tải thông báo”;
- data: `RefreshIndicator` + lazy list;
- empty: icon/text “Chưa có thông báo mới” + refresh;
- error: message theo failure + nút retry;
- stale/data warning: banner “Đang hiển thị dữ liệu đã lưu”.

Notice card hiển thị priority không chỉ bằng màu, có label/icon; title/body wrap; ngày local format. Urgent có semantics. List dài dùng builder và stable key id.

Retry gọi controller một lần. Trong loading, disable/ẩn retry để tránh request trùng. Pull refresh future chỉ complete khi refresh thực sự xong để indicator đúng.

Widget tests dùng fake repository + completer: loading trước complete; data/empty/error; tap retry call count; refresh giữ data; stale banner; text scale/màn hình nhỏ.

Điểm dừng: mọi future hoàn tất đều rời loading; empty không hiện retry lỗi.

## 11. Checkpoint 8 — Retry giới hạn và backoff

Core UI retry thủ công. Mở rộng auto retry cho GET với policy:

```dart
Future<T> retryGet<T>(
  Future<T> Function() operation, {
  int maxAttempts = 3,
  Duration Function(int attempt)? delayFor,
  bool Function(Object error)? shouldRetry,
}) async { ... }
```

Delay ví dụ 200 ms, 400 ms; production thêm jitter. Tiêm delay function để test không chờ thật. Không retry validation/401/404. Tôn trọng 429/Retry-After nếu triển khai. Không retry vô hạn khi app background.

Tests: fail 2 rồi success; 500 luôn lỗi đúng 3 calls; 400/Format chỉ 1 call; delay sequence đúng; cancellation/dispose không update UI.

Điểm dừng: README có bảng lỗi/retry; request method GET idempotent là lý do cho policy.

## 12. Kiểm thử API bằng MockClient

Tối thiểu:

```dart
test('decodes a Vietnamese UTF-8 response', () async {
  final client = MockClient((request) async {
    expect(request.method, 'GET');
    expect(request.headers['Accept'], 'application/json');
    expect(request.url.queryParameters['audience'], 'student');
    return http.Response.bytes(
      utf8.encode(validNoticeFixture),
      200,
      headers: {'content-type': 'application/json; charset=utf-8'},
    );
  });

  final notices = await NoticeApi(
    client: client,
    baseUri: Uri.parse('https://example.test/v1/'),
  ).fetchNotices();

  expect(notices.single.title, 'Đổi phòng học');
});
```

Không dùng `https://jsonplaceholder...` trong tests. Fixture local cho phép kiểm soát contract và Unicode. Với timeout, MockClient handler trả completer không hoàn tất; đặt timeout ngắn có kiểm soát hoặc inject timeout.

Kiểm tra request trước response. Mutation test thủ công: bỏ status check, test 500 HTML phải thất bại theo cách chứng minh test bảo vệ đúng exception class.

## 13. Ma trận kiểm thử bắt buộc

| Mã | Response/tình huống | Mong đợi |
|---|---|---|
| T01 | 200 + Unicode list | model đúng tiếng Việt |
| T02 | 200 + `[]` | empty success |
| T03 | 200 + root object | invalid data |
| T04 | item thiếu/sai field | invalid data |
| T05 | malformed JSON | invalid data |
| T06 | 401 | auth failure, không retry |
| T07 | 404 HTML | HTTP failure trước parse |
| T08 | 429 | rate-limit policy |
| T09 | 500 | unavailable/retryable |
| T10 | timeout | timeout state |
| T11 | URI/header | request đúng contract |
| T12 | initial load | loading→data/error |
| T13 | retry tap | đúng một request mới |
| T14 | response A/B ngược | latest state B |
| T15 | cache + offline | stale data + warning |
| T16 | dispose trước complete | không lifecycle error |
| T17 | text scale/320 px | list/error không overflow |

Phân tầng: mapper tests; API MockClient tests; repository cache/failure tests; controller race tests; widget tests. Mỗi tầng chứng minh trách nhiệm riêng.

## 14. Lỗi thường gặp và chẩn đoán

**Request liên tục:** future/API được tạo trong build. Chuyển sang init/controller.

**500 thành FormatException:** parse trước status. Đảo pipeline.

**Tiếng Việt lỗi:** dùng `response.body`. Decode `bodyBytes` bằng UTF-8.

**`List<Map>` cast lỗi:** jsonDecode trả dynamic list. Kiểm tra root/item từng tầng.

**Spinner mãi:** exception không map hoặc state không reset trong finally/result. Test mọi failure.

**Retry tạo nhiều request:** button vẫn active/không guard. Kiểm tra call count.

**Dữ liệu cũ đè mới:** concurrent requests không generation/cancel. Bỏ stale result.

**Test chập chờn:** gọi Internet/thời gian thật. MockClient, completer, delay injectable.

**Client đóng sai:** API đóng shared client hoặc quên đóng owned client. Ghi ownership ở composition root.

**Rò secret:** URL/log/header chứa token. Dùng provider/redaction và HTTPS.

Nhật ký ít nhất năm lỗi, gồm encoding, status/parse, race và lifecycle.

## 15. Thử thách mở rộng

Chọn tối thiểu hai:

1. ETag/If-None-Match và 304 cache;
2. pagination với next cursor và guard request trùng;
3. pull-to-refresh + offline stale cache;
4. token refresh single-flight cho 401;
5. request cancellation abstraction;
6. exponential backoff+jitter/Retry-After;
7. connectivity hint nhưng request vẫn là truth;
8. telemetry latency/status đã redact;
9. certificate/security analysis, không bypass TLS;
10. contract test với local mock server.

Mỗi mở rộng có failure/race test và security/performance note.

## 16. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Model/mapper validation | 10 |
| URI/client injection/ownership | 10 |
| GET/status/UTF-8/JSON pipeline | 20 |
| Typed failure/retry classification | 10 |
| Repository/cache boundary | 10 |
| Controller state/race handling | 15 |
| UI loading/data/empty/error/stale/retry | 10 |
| MockClient + widget tests | 10 |
| Analyzer/contract/nhật ký/security | 3 |
| Hai mở rộng | 2 |
| **Tổng** | **100** |

Điểm liệt: gọi API trong build; test phụ thuộc Internet; hard-code secret; hoặc chỉ happy path và crash khi status/JSON lỗi.

## 17. Gợi ý đáp án, bảo vệ và nộp bài

UI có thể dùng `FutureBuilder` cho flow đơn giản nếu future tạo ngoài build và retry thay future; controller phù hợp refresh/stale/race. Repository cache là tùy chọn lõi nhưng boundary/failure mapping bắt buộc. Package khác `http` được chấp nhận nếu vẫn inject/test và giải thích ownership.

Câu hỏi bảo vệ:

1. Pipeline xử lý response theo thứ tự nào và vì sao?
2. Test nào chứng minh UTF-8 và status-before-parse?
3. Failure nào retry, failure nào không?
4. Nếu request A xong sau B, state cuối là gì?
5. Ai sở hữu/đóng HTTP client và cache?

Nộp source/test/fixtures, API contract, state diagram, video loading-data-empty-error-retry, README và nhật ký. README ghi endpoint configuration, timeout/retry/cache/client/security policy.

Checklist:

- [ ] Mapper validate mọi field/Unicode.
- [ ] Client/base URI được inject, ownership rõ.
- [ ] Status trước parse; UTF-8 từ bodyBytes.
- [ ] Failure mapping/retry policy có test.
- [ ] UI đủ loading/data/empty/error/stale và retry.
- [ ] Request trùng/race/lifecycle được xử lý.
- [ ] Automated tests hoàn toàn offline.
- [ ] Không secret/log nhạy cảm; analyzer/tests xanh.
- [ ] Có hai mở rộng và bằng chứng.

Lab hoàn thành khi feature vẫn có hành vi rõ trong mạng chậm, status lỗi, JSON hỏng, refresh chồng nhau và offline—không chỉ khi endpoint mẫu trả 200.
