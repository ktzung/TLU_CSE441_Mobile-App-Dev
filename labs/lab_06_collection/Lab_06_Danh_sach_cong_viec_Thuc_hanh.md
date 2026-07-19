# Lab 06 — Xây bộ quản lý công việc bằng generic và collection

## 1. Bối cảnh và sản phẩm cần xây

Student Life Companion cần quản lý bài tập, lịch họp nhóm và việc cá nhân. Bản thử nghiệm lưu mọi thứ trong `List<Map<String, dynamic>>`; một lỗi chính tả ở key chỉ xuất hiện khi chạy, công việc trùng mã vẫn được thêm và các thao tác lọc/sắp xếp làm thay đổi danh sách gốc ngoài ý muốn.

Trong lab này, bạn chuyển dữ liệu động thành model có kiểu, xây một kho lưu trữ generic dùng lại được và tạo các truy vấn collection rõ ràng. Sản phẩm cuối là chương trình Dart console có thể thêm, tìm, cập nhật, xóa, lọc theo trạng thái, nhóm theo mức ưu tiên và thống kê công việc quá hạn.

Đầu ra bàn giao:

- value object `TaskId` và model `StudyTask` bảo vệ invariant;
- `Repository<T, ID>` hoặc `InMemoryRepository<T, ID>` generic;
- collection pipeline không gây side effect ngoài ý muốn;
- báo cáo dùng `List`, `Set`, `Map`, iterable methods và record;
- unit test cho dữ liệu trùng, danh sách rỗng, lọc, sort và snapshot;
- README, sơ đồ kiểu, ma trận test, nhật ký lỗi và hai mở rộng.

## 2. Mục tiêu và điều kiện hoàn thành

Sau lab, người học phải giải thích được generic type parameter giúp loại bỏ cast ra sao; khi nào dùng `List`, `Set` hoặc `Map`; khác biệt giữa `Iterable` lazy và `List` materialized; vì sao cần copy trước khi `sort`; và equality/hashCode ảnh hưởng tới `Set`/key như thế nào.

Tạo package:

```text
dart create -t console-full task_collection_lab
cd task_collection_lab
dart pub add dev:test
```

Tiêu chí tối thiểu: analyzer sạch; repository không dùng `dynamic`; id trùng bị từ chối; caller không sửa collection nội bộ; mọi truy vấn có kết quả xác định; sort không đổi thứ tự nguồn; test độc lập và chạy offline.

## 3. Thiết kế dữ liệu và chọn collection

`StudyTask` gồm id, title, priority, dueDate, tags và trạng thái hoàn tất. Dùng enum thay chuỗi tự do:

```dart
enum TaskPriority { low, medium, high }

extension type const TaskId(String value) {
  TaskId.validated(String raw) : value = raw.trim() {
    if (value.isEmpty) {
      throw ArgumentError.value(raw, 'id', 'không được rỗng');
    }
  }
}
```

Nếu Dart SDK của lớp chưa dùng extension type, thay bằng final class có equality/hashCode theo `value`. Ghi lựa chọn vào README.

Chọn cấu trúc theo truy cập:

- `Map<TaskId, StudyTask>` làm storage vì tra id trực tiếp;
- `Set<String>` cho tags để loại trùng;
- `List<StudyTask>` cho kết quả có thứ tự;
- `Iterable<StudyTask>` cho chuỗi lọc lazy nội bộ.

Không chọn `List` chỉ vì quen. Với repository tra cứu theo id thường xuyên, `Map` biểu đạt đúng ý định và tránh vòng lặp thủ công.

## 4. Checkpoint 1 — Model bất biến và chuẩn hóa đầu vào

Tạo `lib/src/study_task.dart`:

```dart
final class StudyTask {
  StudyTask({
    required this.id,
    required String title,
    required this.priority,
    required this.dueDate,
    Set<String> tags = const {},
    this.isCompleted = false,
  })  : title = _requireTitle(title),
        tags = Set.unmodifiable(
          tags.map((tag) => tag.trim().toLowerCase()).where((tag) => tag.isNotEmpty),
        );

  final TaskId id;
  final String title;
  final TaskPriority priority;
  final DateTime dueDate;
  final Set<String> tags;
  final bool isCompleted;
}
```

Thêm `copyWith` để chuyển trạng thái mà không sửa object cũ. Khi hoàn tất, id, title, priority, dueDate và tags phải giữ nguyên trừ khi caller chỉ định thay đổi. Không dùng tham số nullable đơn giản cho field mà `null` là giá trị hợp lệ; lab này các field bắt buộc nên cách thông thường đủ dùng.

Test title được trim, title trắng bị từ chối, tag được chuẩn hóa và loại trùng, collection tags không sửa được. Test `copyWith(isCompleted: true)` tạo object mới và object gốc vẫn false.

Điểm dừng: không có setter public; mọi instance hợp lệ ngay sau constructor; tags không rò mutable set.

## 5. Checkpoint 2 — Hợp đồng repository generic

Định nghĩa abstraction không phụ thuộc `StudyTask`:

```dart
abstract interface class Identifiable<ID> {
  ID get id;
}

abstract interface class Repository<T extends Identifiable<ID>, ID> {
  bool add(T item);
  T? findById(ID id);
  bool update(T item);
  T? removeById(ID id);
  List<T> getAll();
}
```

Cho `StudyTask` triển khai `Identifiable<TaskId>`. Type bound nói rằng repository chỉ nhận item có id đúng kiểu. Vì vậy `Repository<StudyTask, TaskId>` không thể vô tình tìm bằng `int` hoặc lưu object không có id.

Trước khi cài implementation, viết một compile-time exercise: thử tạo `Repository<StudyTask, int>` hoặc gọi `findById('T01')`; lưu thông báo analyzer vào nhật ký rồi sửa bằng `TaskId.validated('T01')`.

Điểm dừng: API không có `Object?`, `dynamic` hoặc cast ở caller; signature đã nói rõ null khi không tìm thấy.

## 6. Checkpoint 3 — `InMemoryRepository` và quyền sở hữu state

Cài đặt bằng `Map<ID, T>`:

```dart
final class InMemoryRepository<T extends Identifiable<ID>, ID>
    implements Repository<T, ID> {
  final Map<ID, T> _items = <ID, T>{};

  @override
  bool add(T item) {
    if (_items.containsKey(item.id)) return false;
    _items[item.id] = item;
    return true;
  }

  @override
  T? findById(ID id) => _items[id];

  @override
  bool update(T item) {
    if (!_items.containsKey(item.id)) return false;
    _items[item.id] = item;
    return true;
  }

  @override
  T? removeById(ID id) => _items.remove(id);

  @override
  List<T> getAll() => List.unmodifiable(_items.values);
}
```

Test add mới, add trùng, find vắng, update tồn tại, update vắng, remove và getAll. Kiểm tra thứ tự nếu bạn dựa vào insertion order; Dart `Map` mặc định là linked hash map, nhưng business logic không nên dựa mơ hồ vào chi tiết này. Truy vấn cần thứ tự phải sort tường minh.

Lỗi cố ý: tạm trả `_items.values.toList()` rồi xác định đó là snapshot có thể sửa nhưng không sửa storage. So sánh với `List.unmodifiable`. Chọn contract mong muốn và ghi rõ: lab yêu cầu caller không sửa cả snapshot trả về.

Điểm dừng: thay đổi list trả về không ảnh hưởng storage; tốt hơn, thao tác thay đổi bị từ chối ngay.

## 7. Checkpoint 4 — Truy vấn lọc, tìm kiếm và sắp xếp

Tạo `TaskQueryService` nhận `Repository<StudyTask, TaskId>`. Viết các hàm thuần:

- `pending()` trả công việc chưa hoàn tất;
- `overdue(DateTime now)` trả chưa hoàn tất và dueDate trước now;
- `withTag(String tag)` chuẩn hóa tag trước lọc;
- `search(String keyword)` tìm title không phân biệt hoa thường;
- `sortedByDueDate()` sắp theo hạn, rồi priority/id để kết quả ổn định.

Pipeline ví dụ:

```dart
List<StudyTask> overdue(DateTime now) => repository
    .getAll()
    .where((task) => !task.isCompleted && task.dueDate.isBefore(now))
    .toList(growable: false);
```

Khi sort:

```dart
final result = repository.getAll().toList();
result.sort((a, b) => a.dueDate.compareTo(b.dueDate));
return List.unmodifiable(result);
```

Không gọi `sort` trên list nguồn nếu caller kỳ vọng insertion order. Test thứ tự nguồn trước và sau truy vấn. Dùng thời điểm cố định trong test, không gọi `DateTime.now()` bên trong assertion vì test có thể chập chờn.

Điểm dừng: empty input trả empty list; keyword trắng có contract rõ; lọc không đổi object hoặc storage.

## 8. Checkpoint 5 — Nhóm và thống kê bằng Map, Set, record

Viết báo cáo:

```dart
typedef TaskSummary = ({int total, int completed, int overdue});
```

`summarize(now)` đếm tổng, hoàn tất và quá hạn. `groupByPriority()` trả `Map<TaskPriority, List<StudyTask>>`; quyết định có đưa key với list rỗng hay không và test đúng contract. `allTags()` trả một set đã sắp xếp khi hiển thị, hoặc set không thứ tự nếu chỉ phục vụ membership.

Khi nhóm, tránh `putIfAbsent` khó đọc nếu chưa quen:

```dart
final groups = <TaskPriority, List<StudyTask>>{
  for (final priority in TaskPriority.values) priority: <StudyTask>[],
};
for (final task in repository.getAll()) {
  groups[task.priority]!.add(task);
}
return {
  for (final entry in groups.entries)
    entry.key: List.unmodifiable(entry.value),
};
```

Đảm bảo các list bên trong cũng không bị sửa. `Map.unmodifiable` bên ngoài chưa tự động làm list con bất biến.

Điểm dừng: summary với repository rỗng trả ba số 0; tổng completed + pending bằng total; tags không lặp.

## 9. Checkpoint 6 — Ghép luồng console

Trong `bin/task_collection_lab.dart`, tạo ít nhất sáu công việc gồm: hai tag trùng khác hoa thường, một việc quá hạn, một hoàn tất, hai việc cùng dueDate khác priority. Thêm qua repository, cập nhật một việc bằng `copyWith`, rồi in:

```text
Tổng: 6 | Hoàn tất: 1 | Quá hạn: 1
Theo hạn:
T03 - Nộp báo cáo - high
...
Tags: flutter, nhóm, toán
```

Presentation format ngày và enum; model không `print`. Thử add id trùng và in “bị từ chối” từ bool. Không bắt exception rỗng chỉ để chương trình tiếp tục.

Chạy:

```text
dart format .
dart analyze
dart test
dart run
```

Điểm dừng: output tái lập vì dữ liệu và `now` được cố định; cùng input luôn cho cùng thứ tự.

## 10. Ma trận kiểm thử bắt buộc

| Mã | Tình huống | Kết quả |
|---|---|---|
| T01 | title/tag có khoảng trắng | được chuẩn hóa |
| T02 | title trắng | `ArgumentError` |
| T03 | tags trùng khác hoa thường | còn một tag |
| T04 | add id trùng | false, size không đổi |
| T05 | update id vắng | false |
| T06 | remove id có/vắng | item/null đúng |
| T07 | sửa `getAll` | bị từ chối, storage nguyên |
| T08 | overdue với now cố định | chỉ task phù hợp |
| T09 | task hoàn tất đã quá hạn | không nằm trong overdue |
| T10 | sort có hai dueDate bằng nhau | tie-break ổn định |
| T11 | group priority | đủ key/list bất biến |
| T12 | repository rỗng | summary toàn 0 |
| T13 | `copyWith` | object cũ không đổi |
| T14 | search hoa/thường | kết quả giống nhau |

Mỗi test tự tạo repository mới. Với collection, dùng matcher theo thứ tự khi thứ tự là contract; dùng unordered matcher khi không phải contract.

## 11. Lỗi thường gặp và cách điều tra

**`where` “không chạy”:** iterable lazy chỉ thực thi khi iterate. Gọi `toList` ở ranh giới trả dữ liệu hoặc tiêu thụ bằng vòng lặp.

**Sort làm đổi danh sách khác:** hai biến đang trỏ cùng list. Copy trước sort và test nguồn không đổi.

**Set vẫn chứa tag trùng:** equality dựa vào chuỗi chưa normalize. Trim/lowercase trước khi đưa vào set.

**Map không tìm thấy id có cùng text:** value object chưa có equality/hashCode theo value, hoặc đang dùng class identity. Extension type tránh một phần vấn đề; class wrapper cần override cả hai.

**`reduce` lỗi trên list rỗng:** `reduce` cần phần tử đầu. Dùng `fold` với giá trị khởi tạo khi input có thể rỗng.

**Unmodifiable ngoài nhưng list con vẫn sửa được:** bất biến nông. Bọc từng list trước khi bọc map.

**Test overdue đôi lúc sai:** code gọi clock thật. Truyền `now` hoặc clock abstraction.

Nhật ký ít nhất ba lỗi, mỗi lỗi gồm triệu chứng, giả thuyết, thử nghiệm tối thiểu và kết luận.

## 12. Thử thách mở rộng

Chọn ít nhất hai:

1. repository hỗ trợ predicate query generic;
2. undo thao tác remove bằng stack;
3. dependency graph giữa task và phát hiện chu trình;
4. phân trang bằng iterable/generator;
5. import CSV và trả danh sách lỗi theo dòng;
6. index phụ `Map<String, Set<TaskId>>` cho tag;
7. benchmark list scan và map lookup với dữ liệu lớn;
8. result type cho add/update thay bool để mang lý do.

Mở rộng phải giữ type safety và có test biên. Nếu thêm index phụ, mọi update/remove phải giữ storage và index nhất quán; viết test invariant sau mỗi thao tác.

## 13. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Model, validation và immutability | 15 |
| Generic repository và type bound | 15 |
| CRUD, uniqueness và encapsulation | 15 |
| Lọc/tìm/sort không side effect | 15 |
| Group, Set, Map và record summary | 10 |
| Test bắt buộc và dữ liệu biên | 15 |
| Format, analyzer, cấu trúc/tài liệu | 5 |
| Nhật ký lỗi và giải thích collection | 5 |
| Hai mở rộng có test | 5 |
| **Tổng** | **100** |

Điểm liệt: dùng `dynamic` để né generic; trả collection nội bộ có thể sửa; hoặc test phụ thuộc clock thật gây không tái lập.

## 14. Gợi ý đáp án, bảo vệ và quy cách nộp

Đáp án có thể dùng `Map<ID, T>` như trên hoặc list nếu người học chứng minh yêu cầu nhỏ và vẫn giữ uniqueness; tuy nhiên phải giải thích trade-off lookup. Repository có thể trả `Iterable<T>` thay list, nhưng cần nói rõ lifetime/laziness và không để lộ view mutable. Model mutable vẫn có thể được chấp nhận nếu mọi mutation được đóng gói và test, song immutable + `copyWith` phù hợp hơn cho các bài Flutter sau.

Câu hỏi bảo vệ:

1. Generic đang loại bỏ cast ở đâu?
2. Vì sao `Set` loại tag trùng nhưng không tự normalize?
3. `where` khác `toList` về thời điểm thực thi ra sao?
4. Vì sao `Map.unmodifiable` chưa đủ cho cấu trúc lồng nhau?
5. Nếu 100.000 task, truy vấn nào cần index?

Nộp `lib`, `bin`, `test`, `pubspec.yaml`, README, sơ đồ kiểu, bảng test, output và nhật ký. README ghi contract thứ tự, clock dùng trong demo và hai mở rộng.

Checklist cuối:

- [ ] Không còn `Map<String, dynamic>` trong domain.
- [ ] ID có kiểu riêng và equality đúng.
- [ ] Repository không dùng `dynamic`/cast ở caller.
- [ ] Collection trả ra không sửa được.
- [ ] Sort không đổi nguồn; truy vấn rỗng không lỗi.
- [ ] Thống kê và nhóm có test invariant.
- [ ] Format, analyze, test và run đều thành công.
- [ ] Có hai mở rộng, test và nhật ký lỗi.

Lab chỉ hoàn thành khi bạn chứng minh được lựa chọn cấu trúc dữ liệu, không chỉ khi viết được chuỗi `map/where`. Collection tốt là collection có contract rõ về kiểu, thứ tự, quyền sở hữu và hành vi ở biên.
