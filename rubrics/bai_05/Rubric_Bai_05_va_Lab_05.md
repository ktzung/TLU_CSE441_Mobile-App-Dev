# Rubric Bài/Lab 05 — 100 điểm

| Tiêu chí | Điểm |
|---|---:|
| Phân biệt extends/implements/mixin/composition | 10 |
| Hợp đồng PaymentMethod rõ | 15 |
| Typed PaymentResult/exhaustive handling | 10 |
| Cash/Wallet công thức và biên | 15 |
| Card validation/hạn mức/privacy | 15 |
| Checkout đa hình, không type-check subtype | 15 |
| Liskov/contract tests | 10 |
| Analyzer, tài liệu, nhật ký | 5 |
| Hai mở rộng có test | 5 |

Điểm liệt: dynamic/type branching là cơ chế chính; subtype throw unimplemented; hoặc dữ liệu thẻ nhạy cảm bị lưu/log. 90+ yêu cầu thêm implementation qua contract mà service không đổi và bảo vệ bằng test.
