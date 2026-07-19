# Bài 08 — Kiến trúc Flutter: ranh giới trách nhiệm và hướng phụ thuộc

## 1. Câu chuyện mở đầu: `main.dart` biết quá nhiều

Student Life Companion chạy được sau bảy bài, nhưng `main.dart` đã dài hàng trăm dòng. Nó tạo task, validate tiêu đề, lọc quá hạn, đọc file giả, format ngày, bắt lỗi và in thông báo. Muốn đổi lưu memory thành JSON, Minh phải sửa cả logic hiển thị. Muốn test hoàn tất task, test phải khởi động toàn chương trình. Một sửa đổi nhỏ có phạm vi ảnh hưởng không đoán được.

Kiến trúc không phải số lượng folder hay sơ đồ đẹp. Nó là cách đặt **ranh giới** để một thay đổi có lý do cụ thể chạm ít nơi, và cách hướng dependency để quy tắc quan trọng không bị framework/storage kéo theo. Với Flutter, widget là lớp presentation; domain không nên biết `BuildContext`, HTTP hay SharedPreferences. Application điều phối use case; data triển khai cách lấy/lưu; composition root nối các object.

Bài này xây tư duy kiến trúc vừa đủ. Một app nhỏ không cần 50 lớp rỗng, nhưng vẫn cần single source of truth, dependency injection và test seams. Mục tiêu là giảm coupling có căn cứ, không “Clean Architecture cosplay”.

## 2. Mục tiêu và bản đồ kiến trúc

Sau bài, người học có thể:

- giải thích responsibility, cohesion, coupling và dependency;
- phân biệt architectural boundary với folder;
- nhận diện domain, application, data/infrastructure và presentation;
- áp dụng dependency inversion bằng abstraction;
- thiết kế repository contract theo consumer;
- dùng constructor injection và composition root;
- phân biệt entity, DTO, mapper, view model và state;
- thiết kế use case/result có kiểu;
- chọn feature-first/layer-first theo quy mô;
- refactor theo characterization tests;
- tránh god object, service locator, global singleton và overengineering.

```text
Presentation ──→ Application ──→ Domain
                       ↑
Data/Infrastructure ───┘ (implements abstraction)

Composition root biết concrete graph
Domain không biết Flutter/HTTP/database
```

Mũi tên là compile-time dependency/import, không nhất thiết data flow runtime.

## 3. Responsibility, cohesion và coupling

Responsibility là lý do một module thay đổi. Class vừa validate nghiệp vụ, gọi HTTP và format UI có ba lý do. Cohesion cao khi các member cùng phục vụ một mục đích. Coupling là mức một module biết/phụ thuộc module khác.

Low coupling không có nghĩa zero dependency; phần mềm cần hợp tác. Mục tiêu là dependency nhỏ, rõ, ổn định và hướng đúng. `CompleteTask` phụ thuộc `TaskRepository` contract là coupling có chủ ý. Nếu nó phụ thuộc `SharedPreferences`, JSON key và SnackBar, coupling trải qua nhiều chi tiết.

Dấu hiệu cohesion thấp:

- tên `Manager`, `Helper`, `Utils` chứa việc không liên quan;
- constructor có 12 dependencies;
- thay UI làm sửa domain;
- test một method cần mock toàn hệ thống;
- file có nhiều nhóm import framework/data khác nhau.

Tách theo lý do thay đổi, không theo số dòng. Một class 200 dòng cùng một parser có thể cohesive; năm class mỗi class chuyển tiếp một dòng có thể chỉ tăng ceremony.

## 4. Layer không chỉ là folder

Cấu trúc:

```text
lib/domain/
lib/data/
lib/presentation/
```

không tạo kiến trúc nếu domain import data hoặc widget gọi database trực tiếp. Boundary được chứng minh bởi:

- public contracts;
- import direction;
- type không rò chi tiết;
- ownership/lifecycle;
- tests thay implementation;
- thay đổi thực tế chạm phạm vi dự kiến.

Một layer là nhóm trách nhiệm với quy tắc dependency. Runtime data có thể đi từ UI → application → repository implementation → server rồi quay lại; compile-time dependency của implementation data vẫn trỏ vào contract phía trong.

Architecture diagram nên vẽ cả module và mũi tên import. Sơ đồ chỉ có boxes không nói dependency direction thì chưa đủ.

## 5. Domain: quy tắc không phụ thuộc công nghệ

Domain chứa khái niệm và invariant:

```dart
@immutable // Có thể bỏ annotation Flutter, dùng meta hoặc thuần Dart
class StudyTask {
  StudyTask({required this.id, required String title, required this.dueAt})
      : title = _requireTitle(title);

  final TaskId id;
  final String title;
  final DateTime dueAt;
  // behavior/invariants
}
```

Domain không import widget, HTTP response, prefs key, SQL row hoặc locale formatting. Nó có thể là package Dart thuần để cưỡng chế.

Không phải mọi model đều domain entity. Domain value object như `TaskId`; entity có identity/lifecycle; domain service chứa rule liên quan nhiều entities khi không thuộc tự nhiên một entity.

Tránh anemic model nếu invariant/hành vi bị đẩy hết sang service, nhưng cũng tránh entity gọi repository/API. Domain nên thuần, deterministic khi có thể; truyền `now`/Clock thay gọi thời gian toàn cục cho rule quá hạn.

## 6. Application/use case: điều phối một mục tiêu người dùng

```dart
final class CompleteTask {
  const CompleteTask(this._repository);
  final TaskRepository _repository;

  Future<CompleteTaskResult> call(TaskId id) async {
    final task = await _repository.findById(id);
    if (task == null) return const CompleteTaskNotFound();
    if (task.isCompleted) return const CompleteTaskAlreadyDone();

    final updated = task.complete();
    final saved = await _repository.update(updated);
    return saved
        ? CompleteTaskSuccess(updated)
        : const CompleteTaskPersistenceFailed();
  }
}
```

Use case điều phối sequence và policy ứng dụng; không format SnackBar hoặc biết HTTP status. Typed result cho presentation pattern-match. Use case nhỏ theo user intent dễ test và dependency rõ hơn god `TaskService`, nhưng không bắt buộc class cho mọi getter trivial.

Input có thể là command object nếu nhiều fields; output là domain object/result/view-neutral data. Application có thể quản transaction, authorization, logging ports và clock.

## 7. Repository: abstraction của collection/nguồn dữ liệu

```dart
abstract interface class TaskRepository {
  Future<StudyTask?> findById(TaskId id);
  Future<List<StudyTask>> getAll();
  Future<bool> add(StudyTask task);
  Future<bool> update(StudyTask task);
}
```

Repository tạo ảo giác collection domain, che HTTP/database/cache. Interface nên do phía consumer/application/domain định nghĩa, không copy toàn bộ SDK database. `query(String sql)` rò data detail; `getOverdue(now)` hoặc `getAll` + policy tùy ownership.

Đừng tạo generic CRUD repository bắt mọi feature theo một khuôn nếu queries khác nhau. Contract phục vụ use cases thật và biểu đạt null/error/order/transaction. Async/sync là phần contract; đừng đổi tùy tiện.

Implementation `InMemoryTaskRepository`, `JsonTaskRepository`, `RemoteTaskRepository` nằm data. Contract tests có thể chạy cho nhiều implementation.

## 8. Data/infrastructure: DTO, mapper và nguồn dữ liệu

Data layer biết JSON/HTTP/prefs/database:

```dart
final class TaskDto {
  const TaskDto({required this.id, required this.title, required this.dueAt});
  final String id;
  final String title;
  final String dueAt;
}

final class TaskMapper {
  StudyTask toDomain(TaskDto dto) => StudyTask(
    id: TaskId.validated(dto.id),
    title: dto.title,
    dueAt: DateTime.parse(dto.dueAt),
  );
}
```

DTO phản ánh wire/schema có thể nullable/khó tin; domain model phản ánh invariant trong app. Đôi khi có thể dùng cùng model nếu schema hoàn toàn khớp và app nhỏ, nhưng coupling tăng. Mapper là anti-corruption boundary.

Data source thấp hơn repository: remote API, local store. Repository có thể phối hợp cache/remote. Không để DTO đi lên widget rồi UI kiểm tra map/null status; chuyển đổi ở boundary.

Infrastructure cũng gồm clock, logger, analytics, file system. Các adapter triển khai ports phía trong.

## 9. Presentation: widget, controller và UI state

Presentation nhận input người dùng, gọi use case và render state:

```dart
sealed class TaskListState { const TaskListState(); }
final class TaskListLoading extends TaskListState { const TaskListLoading(); }
final class TaskListData extends TaskListState {
  const TaskListData(this.tasks);
  final List<StudyTask> tasks;
}
final class TaskListError extends TaskListState {
  const TaskListError(this.message);
  final String message;
}
```

Widget không chứa persistence rule/id uniqueness. Controller/view model map typed application result/failure thành UI state. Với màn hình đơn giản, StatefulWidget có thể vừa điều phối presentation state; không bắt buộc controller riêng. Khi logic async/state có nhiều transitions/test, tách giúp rõ.

View model không phải domain model copy vô nghĩa. Nó hữu ích khi format/localize/compose nhiều domain fields hoặc presentation-specific flags. Tránh lưu cùng state ở controller và widget.

## 10. Dependency inversion

High-level policy không phụ thuộc low-level detail; cả hai phụ thuộc abstraction phù hợp:

```text
Sai: CompleteTask → SharedPreferencesTaskStore
Đúng: CompleteTask → TaskRepository ← PreferencesTaskRepository
```

Mũi tên source code từ data implementation tới TaskRepository contract “đảo” dependency so với runtime call. `CompleteTask` chỉ biết interface.

Dependency inversion không đồng nghĩa tạo interface cho mọi class. Tạo abstraction ở volatile boundary, nhiều implementations/test seam hoặc nơi policy cần độc lập. Không cần `MathServiceInterface` cho class pure final không đổi.

Abstraction phải thuộc ngôn ngữ consumer. `TaskRepository` tốt hơn `IKeyValueDatabase` nếu use case cần tasks; key-value là detail.

## 11. Constructor injection và composition root

```dart
final class TaskListController {
  TaskListController({
    required GetTasks getTasks,
    required CompleteTask completeTask,
  })  : _getTasks = getTasks,
        _completeTask = completeTask;
}
```

Dependencies explicit, non-null, thay bằng fake trong test. Composition root:

```dart
App buildApp() {
  final store = SharedPreferencesStore(...);
  final repository = PreferencesTaskRepository(store);
  final getTasks = GetTasks(repository);
  final completeTask = CompleteTask(repository);
  return App(taskController: TaskListController(...));
}
```

Root được phép biết concrete graph. Nó sở hữu vòng đời shared clients/stores/controllers. Dependency injection package chỉ tự động hóa graph; không thay nguyên tắc. Bắt đầu constructor thủ công, thêm provider/get_it khi scope/lifecycle đủ phức tạp.

Service locator `GetIt.I.get()` sâu trong domain che dependency và tạo global coupling. Nếu dùng locator, giới hạn ở composition/presentation boundary.

## 12. Single source of truth và data flow

List page, detail và form không nên giữ ba bản saved task độc lập. Một repository/controller feature sở hữu source; form có draft tạm; sau save, source cập nhật/phát state.

```text
Repository/source state
        ↓ query/watch
Controller state
        ↓ immutable view
Widget
        ↓ intent
Use case → Repository update
```

Derived state (filtered tasks, count) tính từ source + filter, không lưu riêng nếu dễ lệch. Cache là nguồn phụ có policy rõ, không “một source nữa” mơ hồ.

Unidirectional data flow giúp trace: state xuống, event lên, update tại owner, state mới xuống. Flutter không bắt một kiến trúc, nhưng data flow rõ ngăn mutation xuyên widget tree.

## 13. Feature-first và layer-first

Layer-first:

```text
lib/domain/tasks...
lib/data/tasks...
lib/presentation/tasks...
```

Feature-first:

```text
lib/features/tasks/domain...
lib/features/tasks/data...
lib/features/tasks/presentation...
lib/features/notices/...
```

Feature-first giữ thay đổi feature gần nhau và scale team tốt. Layer-first đơn giản app nhỏ, nhìn quy tắc layer rõ. Hybrid có core/shared + features.

Tránh `common`, `shared`, `utils` thành bãi rác. Chỉ đưa code shared sau khi có reuse ổn định; duplicate nhỏ đôi khi tốt hơn abstraction sai. Public/private exports giúp giảm import sâu.

Folder names không được chấm độc lập; evidence là dependency, discoverability và change locality.

## 14. Error mapping qua các ranh giới

Data có lỗi kỹ thuật: `TimeoutException`, status 500, `FormatException`, storage exception. Repository/application map thành failures có nghĩa:

```text
Socket/Timeout → ConnectivityFailure
401 → AuthenticationRequired
Invalid JSON → InvalidRemoteData
Duplicate id → AddTaskDuplicate
```

Presentation map failure thành localized message/action. Không domain exception chứa `BuildContext`; không UI switch raw status khắp nơi. Giữ cause/stack cho logging nhưng redact dữ liệu nhạy cảm.

Không catch mọi lỗi ở repository và trả empty list: empty và failure khác nghĩa. Typed result/sealed failures làm trạng thái bắt buộc xử lý. Unexpected errors có boundary/reporting riêng.

## 15. State management là công cụ, không phải kiến trúc

`setState`, ValueNotifier, ChangeNotifier, Provider, Riverpod, Bloc đều quản lý/phân phối state. Chúng không tự quyết định domain/data boundaries. Một Bloc gọi SharedPreferences trực tiếp và chứa JSON/UI vẫn có kiến trúc rối.

> [!NOTE]
> **Deep Dive: Bản chất của Provider và InheritedWidget**
> 
> Dưới nắp ca-pô, hầu hết các thư viện quản lý trạng thái phổ biến như **Provider** hay **Riverpod** đều được xây dựng dựa trên một widget cốt lõi của Flutter là **`InheritedWidget`**. 
> Bình thường, việc truyền dữ liệu từ Widget ông nội xuống Widget cháu chắt đòi hỏi bạn phải truyền qua từng Widget cha con ở giữa (gọi là Prop Drilling). `InheritedWidget` phá vỡ rào cản này bằng cách tạo ra một "đám mây dữ liệu" bao phủ các widget con của nó. 
> Bất kỳ widget con nào cũng có thể với tay lên đám mây này (thông qua `BuildContext.dependOnInheritedWidgetOfExactType`) để lấy dữ liệu. Khi dữ liệu trên mây thay đổi, `InheritedWidget` sẽ tự động yêu cầu những widget con nào "đã lấy dữ liệu" phải `build` lại.

Chọn theo scope và complexity:

- state cục bộ ngắn → StatefulWidget/setState;
- state chia sẻ nhỏ → inherited/provider/notifier;
- transitions phức tạp/event-driven → state machine/Bloc/controller;
- async cache/dependency graph → tool phù hợp team.

Tiêu chí: single source, lifecycle, testability, debug, team familiarity. Không migrate package chỉ vì trend.

## 16. Refactor an toàn bằng characterization tests

Trước refactor god file, khóa hành vi hiện tại:

- input/output quan trọng;
- id trùng;
- complete/not-found;
- sort/filter;
- error mapping.

Quy trình nhỏ:

1. viết test baseline;
2. tách domain model, chạy test;
3. tạo repository abstraction, adapter cho code cũ;
4. tách use case, chạy test;
5. tách presentation;
6. tạo composition root;
7. kiểm tra imports và flow end-to-end.

Refactor không chủ ý đổi behavior. Nếu behavior cũ là bug, tách commit/test sửa bug khỏi structural refactor. Diff nhỏ giúp biết bước nào phá.

## 17. Kiểm thử theo tầng và test doubles

Test pyramid ứng dụng:

- domain unit tests: invariant/pure logic;
- use case tests: fake repository;
- data tests: fake HTTP/store, mapper/contract;
- controller/widget tests: fake use cases/repository;
- integration: graph thật với boundary fake/local;
- end-to-end ít, flow quan trọng.

Fake là implementation đơn giản có state/counters; stub trả dữ liệu định trước; mock xác minh interactions. Không mock value objects. Test behavior/output trước; interaction chỉ khi contract quan trọng (không update khi not-found).

Contract test chạy cho memory/persistence implementations. Architecture test/search kiểm import sai. Green test chỉ là evidence nếu coverage đúng requirement; một smoke test không chứng minh toàn architecture.

## 18. Ví dụ luồng hoàn tất task từ UI tới storage

```text
1. User taps checkbox T01
2. Widget calls controller.complete(T01)
3. Controller emits updating state
4. CompleteTask queries TaskRepository
5. Data implementation reads/mutates storage
6. Domain task.complete protects invariant
7. Repository persists updated task
8. Use case returns typed success
9. Controller emits new TaskListData
10. Widget rebuilds target item
```

Input: user intent/id. Processing chia đúng trách nhiệm. Output: state mới hoặc error action. Mỗi boundary có type: TaskId, use-case result, repository contract, UI state. Không truyền map/string tùy tiện.

Nếu save lỗi, policy phải rõ: optimistic UI rollback hay cập nhật sau success. Kiến trúc không tự quyết policy, nhưng đặt chỗ để policy được code/test.

## 19. Mùi kiến trúc và cách sửa

**God widget/service:** tách theo use case/boundary, không chỉ method private.

**Domain import Flutter/HTTP:** chuyển annotation/framework/DTO ra boundary; package Dart thuần nếu cần cưỡng chế.

**Repository interface mirror database:** thiết kế theo consumer queries.

**Use case trả UI string:** trả typed result, presentation localize.

**Concrete new trong use case:** constructor inject interface; root lắp graph.

**Global mutable singleton:** scope/lifecycle không rõ, test rò state. Inject owner-scoped instance.

**Interface cho mọi thứ:** ceremony không tạo seam có giá trị. Abstraction ở volatility boundary.

**Một class mỗi dòng:** over-segmentation. Gộp khi cùng responsibility và không có independent change/test need.

**Shared utils bãi rác:** đưa về feature/domain cụ thể hoặc abstraction có tên theo mục đích.

**Circular imports:** trách nhiệm/hướng dependency sai. Trích contract/value vào layer trong hoặc refactor flow.

## 20. Khi kiến trúc nhẹ là đủ

Prototype một màn hình có thể dùng model + repository + StatefulWidget. Không cần entity/use case/controller/DTO riêng nếu không có rule/boundary. Nhưng “nhỏ hôm nay” không biện minh cho UI gọi prefs/HTTP khắp nơi; một abstraction mỏng tại I/O boundary thường rẻ.

Quy tắc tiến hóa:

- bắt đầu đơn giản nhưng dependency explicit;
- tách khi có lý do thay đổi/test/implementation thứ hai;
- không dự đoán 20 features chưa có;
- đo pain: file churn, test setup, defect locality;
- ghi architecture decision record ngắn cho trade-off lớn.

Kiến trúc tốt tối ưu chi phí thay đổi dài hạn nhưng cũng có chi phí hiện tại. Chọn “just enough”, không “maximum layers”.

## 21. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. **Dependency arrows:** presentation/application/domain và data implementing inward contract.
2. **Runtime sequence:** tap → controller → use case → repository → store → state.
3. **Model boundaries:** JSON DTO → mapper → domain → view model.
4. **Composition root graph:** store/client at bottom, repository, use cases, controller, app.
5. **Before/after change blast radius:** god main vs isolated storage adapter.

Câu hỏi:

1. Kiến trúc có phải folder? Không; boundary/import/contract/ownership mới là evidence.
2. Domain biết Flutter được không? Nên không; giữ rule độc lập framework.
3. Repository interface đặt đâu? Phía consumer/inward layer, implementation data phụ thuộc nó.
4. DTO khác domain? DTO phản ánh wire/schema; domain bảo vệ invariant/ngôn ngữ nghiệp vụ.
5. Use case làm gì? Điều phối một mục tiêu user qua domain/repositories và trả typed result.
6. DI có cần package? Không; constructor + composition root đủ nhiều app.
7. Service locator vấn đề gì? Dependency ẩn/global coupling/lifecycle test khó.
8. State management có thay architecture? Không; chỉ là công cụ quản/phân phối state.
9. Khi không cần interface? Concrete stable/pure không có seam/implementation need.
10. Test nào chứng minh inversion? Use case chạy với fake, đổi repository implementation mà use case không sửa.

## 22. Bài tập bốn mức và kết nối Lab 08

### Mức 1 — Nhận biết

Phân loại 30 đoạn code vào domain/application/data/presentation/root; tìm 10 import sai hướng và giải thích.

### Mức 2 — Vận dụng

Tách `AddTask` khỏi widget: typed command/result, repository fake, controller mapping; viết unit và widget tests.

### Mức 3 — Phân tích

Cho một app Bloc gọi HTTP/prefs và trả maps. Vẽ dependencies, xác định coupling, đề xuất migration từng bước có characterization tests.

### Mức 4 — Sáng tạo

Thiết kế offline-first task feature: local/remote, sync conflicts, use cases, state, failures, composition/lifecycle. Viết ADR so sánh hai kiến trúc và test strategy.

### Kết nối Lab 08

Lab 08 refactor code đang chạy thành feature phân lớp. Bạn sẽ không được điểm chỉ vì tạo folder; phải chứng minh bằng import rule, fake repository, composition root, baseline behavior và change scenario. Trước lab, vẽ sơ đồ hiện tại và khoanh mọi nơi biết storage/UI cùng lúc.
