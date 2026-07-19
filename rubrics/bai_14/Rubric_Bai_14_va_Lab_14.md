# Rubric Bài/Lab 14 — 100 điểm

| Tiêu chí | Điểm |
|---|---:|
| Storage selection/security reasoning | 5 |
| Mapper/validation/timezone/enum | 15 |
| Envelope codec/schema version | 15 |
| Migration/unknown-version protection | 15 |
| Plugin/store abstraction | 10 |
| Typed repository load/save results | 10 |
| Startup/recovery UI | 10 |
| Write queue/snapshot/failure semantics | 10 |
| Codec/repository/restart tests | 5 |
| Docs/analyzer/two extensions | 5 |

Điểm liệt: corrupted data crash/catch-empty; future version overwritten; save race restores older state; secrets in prefs; hoặc UI/domain phụ thuộc plugin. Điểm cao cần migration and controlled write tests.
