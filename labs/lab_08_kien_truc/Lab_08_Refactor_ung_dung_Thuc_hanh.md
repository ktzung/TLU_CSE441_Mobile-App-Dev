# Lab 08 — Refactor Student Life Companion theo kiến trúc phân lớp

## 1. Bối cảnh: ứng dụng chạy được nhưng không còn dễ thay đổi

Sau nhiều bài, nhóm có model công việc, repository bộ nhớ, truy vấn và luồng tải bất đồng bộ. Tuy nhiên, một file `main.dart` đang vừa tạo dữ liệu, validation, lọc, in lỗi và điều phối thao tác. Một thay đổi nhỏ buộc sửa nhiều nơi; test phải khởi động cả chương trình; đổi storage từ memory sang file có nguy cơ chạm presentation.

Lab này không thêm nhiều tính năng. Bạn sẽ **refactor có kiểm soát**: giữ nguyên hành vi quan sát được trong khi chia mã theo trách nhiệm và hướng phụ thuộc. Đích đến là một feature `tasks` có domain độc lập, application/use cases, data implementation và presentation console. Kiến trúc phải đủ nhẹ cho ứng dụng học tập, không tạo hàng chục lớp rỗng.

Bàn giao:

- sơ đồ before/after và dependency rule;
- tests đặc tả hành vi trước refactor;
- cấu trúc feature-first có domain/application/data/presentation;
- composition root tạo dependency;
- ít nhất một fake thay implementation thật trong test;
- nhật ký từng bước refactor và bằng chứng hành vi không đổi.

## 2. Mục tiêu và quality gate

Sau lab, người học phải xác định responsibility, coupling và cohesion; áp dụng dependency inversion; phân biệt domain model, repository contract, data source, use case và UI/controller; hiểu composition root; và refactor theo bước nhỏ với test an toàn.

Chuẩn hoàn thành:

- domain không import presentation, console, Flutter hoặc implementation data;
- application phụ thuộc abstraction, không new repository cụ thể;
- data triển khai contract do phía trong định nghĩa;
- presentation không truy cập map/list storage trực tiếp;
- hành vi trước/sau khớp qua characterization tests;
- analyzer/test xanh sau mỗi chặng;
- không có “god service” chỉ chuyển tiếp mọi hàm vô nghĩa.

Bạn có thể dùng package của Lab 06 làm đầu vào hoặc starter do giảng viên cung cấp. Tạo branch/backup trước khi refactor; không xóa bản chạy được khi chưa có test.

## 3. Khảo sát mã hiện tại và khóa hành vi

Trước khi di chuyển file, trả lời:

1. Quy tắc nào là nghiệp vụ thuần?
2. Code nào liên quan storage?
3. Code nào chỉ format hoặc nhận input?
4. Dependency nào thay đổi thường xuyên?
5. Test hiện tại bảo vệ điều gì?

Vẽ dependency trước:

```text
main.dart
 ├── Map storage
 ├── validation
 ├── filtering/sorting
 ├── print/input
 └── error messages
```

Viết characterization tests cho các hành vi quan trọng: thêm task hợp lệ, từ chối id trùng, hoàn tất task, liệt kê pending theo hạn và xử lý id không tồn tại. Nếu code cũ khó test, tách một seam tối thiểu hoặc chạy entry point như process; mục tiêu là khóa output/behavior trước khi đổi cấu trúc.

Điểm dừng: test đỏ khi cố ý đổi quy tắc, xanh khi khôi phục. Lưu output baseline trong `test/fixtures` nếu cần, nhưng tránh golden quá nhạy với khoảng trắng không quan trọng.

## 4. Thiết kế kiến trúc đích

Đề xuất feature-first:

```text
lib/
├── app.dart
├── composition_root.dart
└── features/tasks/
    ├── domain/
    │   ├── task.dart
    │   ├── task_id.dart
    │   └── task_repository.dart
    ├── application/
    │   ├── add_task.dart
    │   ├── complete_task.dart
    │   └── list_pending_tasks.dart
    ├── data/
    │   └── in_memory_task_repository.dart
    └── presentation/
        └── task_console_controller.dart
```

Hướng phụ thuộc:

```text
presentation ─┐
              ├→ application → domain
data ─────────┘       ↑
composition root tạo và nối object
```

Data phụ thuộc repository interface trong domain. Domain không biết data. Composition root được phép biết concrete implementation vì nhiệm vụ của nó là lắp ghép.

Không có một cấu trúc duy nhất đúng. Nếu dùng package-by-layer, phải chứng minh feature vẫn dễ tìm. Lab chấm dependency và trách nhiệm, không chấm đúng tên folder máy móc.

## 5. Checkpoint 1 — Tách domain mà không đổi hành vi

Di chuyển `TaskId`, `StudyTask`, enum và repository contract vào `domain`. Domain chỉ import Dart core. Giữ validation/invariant trong model. Không đưa format ngày, `print`, JSON hoặc `Map` storage vào đây.

Sau mỗi file:

1. di chuyển bằng refactor tool hoặc sửa import;
2. chạy formatter/analyzer;
3. chạy test liên quan;
4. commit/checkpoint logic hoặc ghi log.

Test domain phải chạy không cần repository implementation. Kiểm tra constructor, `copyWith/complete`, tag/equality. Nếu model gọi `DateTime.now()` để xác định quá hạn, cân nhắc truyền `now` vào method `isOverdueAt(now)` để deterministic.

Điểm dừng: tìm trong domain các chuỗi `dart:io`, `package:flutter`, `data/`, `presentation/`, `print(`; không được có. Characterization tests vẫn xanh.

## 6. Checkpoint 2 — Tách repository contract và implementation

Đặt `TaskRepository` abstraction gần domain/application cần nó:

```dart
abstract interface class TaskRepository {
  Future<bool> add(StudyTask task);
  Future<StudyTask?> findById(TaskId id);
  Future<bool> update(StudyTask task);
  Future<List<StudyTask>> getAll();
}
```

Có thể giữ sync nếu mọi use case hiện tại sync, nhưng Future contract giúp thay storage async sau này. Không chọn Future chỉ vì “kiến trúc chuẩn”; giải thích quyết định.

Chuyển `InMemoryTaskRepository` vào data. Nó import contract/model và chịu trách nhiệm collection. Test implementation bằng contract tests: add/find/update và snapshot. Không test private map.

Lỗi cố ý: import implementation data vào domain để tạo default repository, sau đó vẽ vòng phụ thuộc và gỡ bỏ. Domain object không nên tự new storage.

Điểm dừng: thay implementation trong composition root không cần sửa domain/application.

## 7. Checkpoint 3 — Use case một mục đích

Tạo use case theo hành động người dùng. Ví dụ:

```dart
final class AddTask {
  const AddTask(this._repository);
  final TaskRepository _repository;

  Future<AddTaskResult> call({
    required String id,
    required String title,
    required DateTime dueDate,
  }) async {
    final task = StudyTask(
      id: TaskId.validated(id),
      title: title,
      dueDate: dueDate,
    );
    final added = await _repository.add(task);
    return added ? AddTaskSuccess(task) : const AddTaskDuplicateId();
  }
}
```

Use case điều phối repository và chuyển technical outcome thành application result. Validation invariant vẫn ở model; use case có thể kiểm tra chính sách liên quan nhiều object.

`CompleteTask` tìm id, trả notFound nếu vắng, trả alreadyCompleted nếu đã xong, cập nhật copy hoàn tất và trả success. `ListPendingTasks` lấy toàn bộ, lọc và sort theo contract.

Không tạo một `TaskService` với 20 method nếu use case riêng làm dependency và test rõ hơn. Ngược lại, cũng không tạo class chỉ bọc một getter mà không có giá trị; giữ mức phân rã cân bằng.

Điểm dừng: unit test use case dùng fake repository; không cần `InMemoryTaskRepository` nếu test chỉ quan tâm tương tác/kết quả.

## 8. Checkpoint 4 — Presentation chỉ chuyển input/output

`TaskConsoleController` nhận các use case qua constructor. Nó parse input, gọi use case và pattern-match result thành view model/string. Nó không tự kiểm tra id trùng bằng cách đọc list; đó là quy tắc application/repository.

```dart
Future<String> complete(String rawId) async {
  final result = await completeTask(rawId);
  return switch (result) {
    CompleteTaskSuccess(:final task) => 'Đã hoàn tất: ${task.title}',
    CompleteTaskNotFound() => 'Không tìm thấy công việc.',
    CompleteTaskAlreadyDone() => 'Công việc đã hoàn tất trước đó.',
  };
}
```

Test controller bằng fake use case hoặc repository tùy độ sâu. Kiểm tra thông điệp người dùng nhưng không assert chi tiết domain đã được test ở tầng dưới. Presentation có thể format ngày/tiền; domain không trả chuỗi giao diện.

Điểm dừng: đổi từ console sang Flutter trong tương lai không cần chuyển logic lọc/id trùng.

## 9. Checkpoint 5 — Composition root và vòng đời dependency

Trong `composition_root.dart`:

```dart
TaskConsoleController buildTaskFeature() {
  final repository = InMemoryTaskRepository();
  final addTask = AddTask(repository);
  final completeTask = CompleteTask(repository);
  final listPending = ListPendingTasks(repository);
  return TaskConsoleController(
    addTask: addTask,
    completeTask: completeTask,
    listPendingTasks: listPending,
  );
}
```

Composition root là nơi duy nhất biết toàn graph. Không dùng global singleton cho tiện vì test dễ chia sẻ state. Nếu repository cần `close`, composition root/app lifecycle phải sở hữu việc đóng.

Thay `InMemoryTaskRepository` bằng `FakeTaskRepository` trong một integration test. Không sửa use cases/controller. Đây là bằng chứng dependency inversion hoạt động.

Điểm dừng: search `InMemoryTaskRepository(` chỉ xuất hiện ở composition root và test của implementation, không trong application/presentation.

## 10. Checkpoint 6 — Bảo vệ hành vi và kiểm tra dependency

Chạy toàn bộ characterization tests. So output baseline. Nếu output đổi có chủ ý, ghi quyết định; nếu nghiệp vụ đổi ngoài yêu cầu, sửa refactor.

Tạo script/check thủ công tìm import sai:

```text
domain/        không import application/data/presentation
application/   không import data/presentation
data/          không import presentation
presentation/  có thể import application/domain view types
```

Dart không tự cưỡng chế layer nếu chung package; review/import test giúp bảo vệ. Có thể dùng package tách riêng ở dự án lớn, nhưng quá nặng cho lab.

Đo trước/sau:

- số trách nhiệm trong `main`;
- số dependency của controller;
- test có cần storage thật không;
- file nào phải sửa khi thêm implementation.

Điểm dừng: `main` chỉ gọi composition root và điều phối app; không còn business rule.

## 11. Kịch bản nghiệm thu end-to-end

Chạy một flow cố định:

1. add T01 hợp lệ → success;
2. add T01 lần nữa → duplicate;
3. complete T99 → not found;
4. complete T01 → success;
5. complete T01 lại → already done;
6. list pending → không chứa T01;
7. khởi tạo graph mới → storage memory rỗng.

Output trước/sau phải tương đương về nghiệp vụ. Test end-to-end đi qua controller → use case → repository memory, nhưng các unit test vẫn kiểm tra tầng riêng. Không dùng chỉ một integration test để thay mọi unit test.

Chạy `dart format .`, `dart analyze`, `dart test`. Nếu dùng package Flutter starter, chạy `flutter analyze` và `flutter test` tương ứng.

## 12. Ma trận kiểm thử

| Tầng | Ca bắt buộc | Fake/đối tượng thật |
|---|---|---|
| Domain | validation, complete/copy, equality | model thật |
| Data | add/find/update/list, id trùng | implementation thật |
| AddTask | success, duplicate, input sai | fake repository |
| CompleteTask | success/notFound/alreadyDone/update fail | fake repository |
| ListPending | empty, filter, stable sort | fake repository |
| Controller | ánh xạ mọi result thành thông điệp | fake use cases/repo |
| Integration | flow 7 bước | graph thật với memory repo |
| Architecture | import/dependency rule | search/script review |

Test use case cần khẳng định kết quả và tương tác quan trọng, ví dụ không gọi `update` khi id vắng. Fake có counter/list call là đủ; không bắt buộc mocking framework.

## 13. Lỗi thiết kế thường gặp

**Chỉ đổi folder:** dependency vẫn đảo ngược. Kiểm tra import và nơi `new` concrete class.

**Domain import JSON/Flutter:** mapping/presentation rò vào lõi. Tạo mapper ở data hoặc view model ở presentation.

**Use case trả chuỗi UI:** application bị khóa ngôn ngữ/giao diện. Trả typed result, presentation dịch sang text.

**Repository interface nằm ở data:** application phải import outward layer. Đặt abstraction ở phía consumer/domain và data triển khai.

**God service:** class chứa CRUD, validation, format, logging. Tách theo use case/responsibility, nhưng tránh lớp rỗng.

**Global singleton:** test rò state. Truyền dependency qua constructor và tạo graph theo scope.

**Refactor lớn rồi mới test:** khó biết bước nào phá behavior. Di chuyển nhỏ, chạy kiểm tra liên tục.

**Mock mọi object:** test implementation details, dễ vỡ. Dùng fake ở boundary và model thật khi rẻ.

Nhật ký phải có ít nhất năm checkpoint: thay đổi, lý do, test chạy, kết quả, vấn đề và rollback/sửa nếu có.

## 14. Thử thách mở rộng

Chọn tối thiểu hai:

1. thêm repository file/JSON mà không sửa use case;
2. decorator logging cho repository;
3. caching repository kết hợp remote/local giả;
4. transaction/unit-of-work cho hai update;
5. clock abstraction cho overdue policy;
6. event bus/domain event `TaskCompleted`;
7. architecture test tự động quét import;
8. tách package domain riêng và đo ảnh hưởng build/test.

Mỗi mở rộng phải kèm sơ đồ dependency trước/sau và test chứng minh implementation có thể thay thế. Không tính điểm nếu chỉ tạo folder/class chưa được dùng.

## 15. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Characterization tests và baseline | 10 |
| Domain độc lập, invariant đúng | 15 |
| Repository contract/implementation đúng hướng | 15 |
| Use cases có trách nhiệm rõ, typed result | 15 |
| Presentation không chứa business rule | 10 |
| Composition root và dependency injection | 10 |
| Unit/integration/architecture tests | 15 |
| Sơ đồ, nhật ký refactor, analyzer | 5 |
| Hai mở rộng có bằng chứng | 5 |
| **Tổng** | **100** |

Điểm liệt: hành vi cốt lõi bị mất; domain phụ thuộc Flutter/data; hoặc concrete repository được tạo trực tiếp trong use case.

## 16. Gợi ý đáp án, bảo vệ và nộp bài

Một kiến trúc hợp lệ không nhất thiết có đúng các tên trên. Có thể gộp application/domain cho dự án rất nhỏ nếu dependency vẫn rõ và có lý do. Repository sync hoặc async đều chấp nhận nếu nhất quán. Result có thể là sealed class, enum + data hoặc record, miễn không dùng string để điều khiển logic.

Câu hỏi bảo vệ:

1. Dependency inversion xuất hiện cụ thể ở file/dòng nào?
2. Nếu đổi memory sang SQLite, file nào phải sửa?
3. Quy tắc id trùng thuộc tầng nào và vì sao?
4. Composition root sở hữu vòng đời object nào?
5. Test nào chứng minh refactor giữ hành vi?

Nộp cây thư mục, source/test, sơ đồ before/after, baseline output, nhật ký checkpoint và README. README ghi dependency rule, lệnh chạy và hai trade-off đã chọn.

Checklist cuối:

- [ ] Có test khóa hành vi trước refactor.
- [ ] Domain không import outward layers/framework.
- [ ] Application chỉ phụ thuộc repository abstraction.
- [ ] Presentation chỉ chuyển input/result.
- [ ] Concrete dependencies chỉ được lắp ở composition root.
- [ ] Unit tests dùng fake hợp lý; có integration flow.
- [ ] Import rule được kiểm tra.
- [ ] Format/analyze/test đều xanh.
- [ ] Hai mở rộng và nhật ký đầy đủ.

Lab hoàn thành khi cấu trúc mới làm một thay đổi dự kiến—đổi storage, đổi UI hoặc thêm use case—chạm ít nơi hơn và test được độc lập. Nhiều folder không tự tạo kiến trúc; hướng phụ thuộc và ranh giới trách nhiệm mới là bằng chứng.
