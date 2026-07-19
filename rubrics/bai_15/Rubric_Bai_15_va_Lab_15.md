# Rubric Bài/Lab 15 — 100 điểm

| Tiêu chí | Điểm |
|---|---:|
| HTTP/URI/method/status reasoning | 10 |
| Model/mapper validation | 10 |
| Client injection/ownership/headers | 10 |
| Status→UTF8→JSON→model pipeline | 20 |
| Typed failures/retry policy | 10 |
| Repository/cache boundary | 10 |
| Controller race/state machine | 10 |
| UI loading/data/empty/error/stale/retry | 10 |
| MockClient/widget tests/security/analyzer | 5 |
| Hai mở rộng | 5 |

Điểm liệt: request trong build; tests phụ thuộc Internet; secret hard-code/log; parse status sai; hoặc happy-path-only crash. Điểm cao cần Unicode, race, retry classification, lifecycle and failure tests.
