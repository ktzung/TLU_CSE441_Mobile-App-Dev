# Đáp án và gợi ý Bài/Lab 15 — Networking và HTTP

## Đáp án trọng tâm

Nhận response chưa chắc success; status/contract phải kiểm. GET idempotent nên retry transient có giới hạn an toàn hơn POST. Uri xây path/query/encoding. `bodyBytes` + UTF-8 bảo vệ encoding contract. Cast không map JSON thành domain. Timeout không nhất thiết cancel. 401/403 khác auth/permission theo server contract. Empty list là success. Inject Client để test/reuse/config/ownership. Automated tests không dùng Internet để deterministic.

## Khung bài tập

Mức 1 phân loại transport/status/schema và retry. Mức 2 courses API: URI/header/status→UTF8→JSON→mapper, MockClient and four UI states. Mức 3 sửa build request, 500 parse, auth loop, race/flaky tests. Mức 4 offline-first notices cần cache/ETag/pagination/auth/backoff/privacy/cancel policies and failure matrix.

## Lời giải Lab 15

Notice mapper validates positive id, nonblank text, DateTime, priority wire. NoticeApi injects `http.Client`, base Uri, timeout; builds encoded URI and Accept header. Pipeline: await response→status→UTF8 bodyBytes→jsonDecode→root List→item maps→models.

Repository maps transport/status/format to typed failures; cache optional but boundary required. Controller state loading/data/empty/error/stale/refreshing, guards duplicate and generation latest-wins. UI initializes request outside build, retry one call, pull refresh, stable keys and accessible priority.

MockClient tests Unicode, empty, malformed/root/item, 401/404 HTML/429/500, timeout, URI/header. Repository/controller/widget tests failure mapping, retry count, A/B race, cache stale and dispose. No secret/Internet.

## Lời giải thay thế

FutureBuilder accepted for one-shot if future stored init and retry replaces it; controller preferred refresh/race. Dio/other clients accepted if injected/tested/owned. Error body may parse typed server error only after status classification and defensive checks.

## Lỗi cần phản hồi

- API in build;
- top-level client untestable/close unclear;
- parse before status;
- response.body encoding;
- `as List<Map>`;
- infinite/blind retry, POST retry no idempotency;
- token/query/log;
- public API in tests;
- stale response overwrites latest.

## Checklist đáp án

API contract, pipeline/state/failure/retry tables, source/tests/fixtures, MockClient matrix, cache/race/client ownership/security notes, five-state video, analyzer, nhật ký và two extensions.
