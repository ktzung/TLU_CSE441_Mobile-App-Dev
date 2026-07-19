# Đáp án và gợi ý Bài/Lab 08 — Kiến trúc Flutter

## Đáp án trọng tâm

Kiến trúc được chứng minh bằng ranh giới, imports, contracts, ownership và change locality, không bằng folder. Domain giữ invariant và không biết Flutter/HTTP/storage. Application use case điều phối intent. Repository contract do consumer/inward layer định nghĩa; data adapter triển khai. Presentation map intent/result thành UI state. Constructor injection + composition root đủ cho nhiều app; package DI không bắt buộc. State-management tool không thay dependency architecture.

## Khung bài tập

Mức 1 phân loại theo lý do thay đổi và chỉ ra import sai. Mức 2 AddTask nhận repository abstraction, trả typed success/duplicate/validation result, controller map message, fake tests. Mức 3 Bloc gọi HTTP/prefs phải tách DTO/mapper/repository/use case; migration từng bước có characterization tests. Mức 4 offline-first cần local/remote source, sync policy, typed failures, source-of-truth và lifecycle.

## Lời giải Lab 08

Cấu trúc feature tasks: domain (`Task`, `TaskId`, `TaskRepository`), application (`AddTask`, `CompleteTask`, `ListPending`), data (`InMemoryTaskRepository`), presentation (`TaskConsoleController`) và composition root.

Trước refactor, characterization tests khóa add duplicate, complete/notFound/alreadyDone và pending sort. Domain không import outward layers. Use cases chỉ nhận TaskRepository. Controller không truy collection/storage. Root new concrete dependencies.

Test theo tầng: domain invariants; data contract; use case fake repository/call counts; controller result mapping; integration 7-step flow; architecture search/import rules. Đổi InMemory thành fake/JSON không sửa use cases là bằng chứng inversion.

## Lời giải thay thế

Layer-first hoặc feature-first đều chấp nhận. Sync repository chấp nhận nếu contract/use case hiện sync; async chuẩn bị persistence nhưng phải nhất quán. Có thể gộp domain/application app rất nhỏ nếu imports/rule/test rõ. Không chấp nhận lớp rỗng chỉ để đủ sơ đồ.

## Lỗi cần phản hồi

- chỉ di chuyển folder, imports vẫn đảo;
- domain chứa JSON/BuildContext;
- repository interface mirror key-value/SQL;
- use case trả UI string;
- new concrete repo trong use case;
- global singleton làm tests rò;
- mock mọi object/value.

## Checklist đáp án

Before/after graph, dependency rule, baseline tests, từng checkpoint refactor, composition root, fake substitution, unit/integration/architecture tests, change scenario, nhật ký năm bước và hai extensions.
