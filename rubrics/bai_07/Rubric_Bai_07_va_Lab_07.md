# Rubric Bài/Lab 07 — 100 điểm

| Tiêu chí | Điểm |
|---|---:|
| Event loop/Future/await giải thích đúng | 10 |
| Gateway abstraction và fake điều khiển | 10 |
| Validation/timeout/error propagation | 15 |
| Hai Futures chạy đồng thời có bằng chứng | 15 |
| Record và loading/data/failure | 10 |
| Stream data/error/done/cancel | 20 |
| Retry/race/lifecycle policy | 10 |
| Test deterministic/analyzer/timeline | 5 |
| Hai mở rộng | 5 |

Điểm liệt: nuốt exception; dùng delay/stopwatch làm bằng chứng duy nhất; tài nguyên khiến test treo; hoặc callback sau dispose không được xử lý. Điểm 90+ yêu cầu race/cancel/error tests chứ không chỉ happy path.
