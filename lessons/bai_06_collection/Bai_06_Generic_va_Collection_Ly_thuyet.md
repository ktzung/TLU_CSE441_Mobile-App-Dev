# Bài 06 — Generic và Collection trong Dart: quản lý tập dữ liệu có kiểu và có chủ đích

## 1. Câu chuyện mở đầu: ba lỗi trong một danh sách công việc

Student Life Companion lưu công việc bằng `List<dynamic>`. Một phần tử là `StudyTask`, phần tử khác là chuỗi do debug, phần tử thứ ba là map thiếu `dueDate`. Khi sort, ứng dụng văng `NoSuchMethodError`. Sau khi “sửa” bằng nhiều cast, một hàm `sort()` lại làm thay đổi thứ tự list mà dashboard khác đang dùng. Cuối cùng, tag “Flutter”, “flutter” và “ flutter ” xuất hiện ba lần.

Ba lỗi đại diện cho ba câu hỏi:

1. Tập dữ liệu chứa **kiểu gì**?
2. Cấu trúc nào biểu đạt đúng thao tác: thứ tự, duy nhất hay tra theo khóa?
3. Ai sở hữu collection và mutation có được phép rò ra ngoài?

Generic đưa điều kiện kiểu từ runtime về compile time. `List`, `Set`, `Map` biểu diễn các contract khác nhau. Iterable operations cho phép biến đổi dữ liệu theo pipeline, nhưng laziness và mutation cần hiểu rõ. Bài này dùng danh sách công việc để nối type safety, algorithm và ownership.

## 2. Mục tiêu và bản đồ khái niệm

Sau bài, người học có thể:

- giải thích generic type parameter và lợi ích type safety;
- khai báo generic class/function với bounds;
- chọn `List`, `Set`, `Map` theo contract;
- hiểu equality/hashCode ảnh hưởng Set/Map;
- dùng `Iterable`, `where`, `map`, `expand`, `fold`, `any`, `every`;
- phân biệt lazy iterable với materialized collection;
- sort/filter/group mà không gây side effect ngoài ý muốn;
- tạo unmodifiable snapshot/view và hiểu bất biến nông;
- phân tích complexity cơ bản;
- nhận diện cast mù, concurrent modification và lookup rỗng.

```text
Kiểu phần tử → Generic
Nhu cầu truy cập → List / Set / Map
Biến đổi → Iterable pipeline
Ranh giới API → snapshot / unmodifiable
Đúng nghĩa khóa → equality + hashCode
Hiệu năng → complexity + dữ liệu thực tế
```

## 3. Vì sao cần generic

Không generic/dynamic:

```dart
final items = <dynamic>[];
items.add('not a task');
items.add(42);
final title = items.first.title; // runtime error
```

Có generic:

```dart
final tasks = <StudyTask>[];
// tasks.add('not a task'); // compile-time error
final title = tasks.first.title;
```

`List<StudyTask>` nói mọi phần tử có contract StudyTask. Analyzer kiểm tra lúc viết code; IDE autocomplete; caller không cast; refactor an toàn hơn. Generic không tự validate dữ liệu JSON bên ngoài—boundary vẫn phải kiểm tra—nhưng sau khi chuyển sang model, phần trong app có type guarantee.

Generic type bị reified ở mức Dart đủ cho nhiều checks như `list is List<String>` theo quy tắc runtime, nhưng đừng xây logic phụ thuộc type test phức tạp. Mục tiêu chính là biểu đạt quan hệ kiểu.

## 4. Generic class và type parameter

```dart
class Box<T> {
  Box(this.value);
  T value;

  T replace(T next) {
    final previous = value;
    value = next;
    return previous;
  }
}

final taskBox = Box<StudyTask>(task);
final intBox = Box<int>(1);
```

`T` là placeholder được thay bằng type argument. Trong `Box<T>`, compiler chỉ biết member của `Object?` trừ khi bound. Không thể tùy ý gọi `value.id`.

Tên thường dùng `T`, `E`, `K`, `V`, nhưng domain-specific như `Entity`, `ID` rõ hơn:

```dart
class Repository<Entity, ID> {
  final Map<ID, Entity> _items = {};
}
```

Tránh generic không mang quan hệ. Nếu class luôn chỉ lưu StudyTask, `TaskRepository` concrete có thể đơn giản hơn. Generic hữu ích khi cùng algorithm/contract thật sự áp dụng nhiều kiểu.

## 5. Bounds: yêu cầu khả năng tối thiểu

```dart
abstract interface class Identifiable<ID> {
  ID get id;
}

class InMemoryRepository<T extends Identifiable<ID>, ID> {
  final Map<ID, T> _items = {};

  bool add(T item) {
    if (_items.containsKey(item.id)) return false;
    _items[item.id] = item;
    return true;
  }
}
```

Bound `T extends Identifiable<ID>` cho compiler biết T có id cùng kiểu ID. Nếu không bound, repository cần callback `ID Function(T)`; đó cũng là composition tốt:

```dart
class Repository<T, ID> {
  Repository(this.idOf);
  final ID Function(T) idOf;
}
```

Bound tạo coupling kiểu; callback linh hoạt cho type không sửa được. Chọn theo quyền kiểm soát model. Tránh bound quá cụ thể làm generic giả, ví dụ `T extends StudyTask` nếu không có subtype/use case.

## 6. Generic function và type inference

```dart
T? firstWhereOrNull<T>(Iterable<T> items, bool Function(T) test) {
  for (final item in items) {
    if (test(item)) return item;
  }
  return null;
}

final urgent = firstWhereOrNull(tasks, (task) => task.isUrgent);
```

Compiler suy T từ `tasks` và callback. Có thể ghi `firstWhereOrNull<StudyTask>`, nhưng thường inference rõ. Generic function giữ type đầu vào/đầu ra liên hệ; nếu trả `Object?`, caller mất thông tin.

Ví dụ transform:

```dart
List<R> mapToList<T, R>(Iterable<T> source, R Function(T) convert) =>
    source.map(convert).toList(growable: false);
```

Không dùng generic để né design: hàm `T magic<T>(dynamic input) => input as T` chỉ đẩy lỗi cast sang runtime, không tạo safety.

## 7. List: thứ tự, duplicate và truy cập theo chỉ số

`List<E>` có thứ tự, cho phép trùng, truy cập index:

```dart
final tasks = <StudyTask>[taskA, taskB];
tasks.add(taskC);
final first = tasks[0];
```

Truy cập index O(1) với list thông thường; tìm theo predicate O(n); insert/remove giữa list O(n) do dịch phần tử. Complexity là mô hình, không thay benchmark.

List API quan trọng: `add`, `addAll`, `insert`, `remove`, `removeWhere`, indexing, `length`, `isEmpty`, `sublist`, `sort`. Nhiều method mutate list:

```dart
final aliases = tasks;
aliases.sort(compareDueDate);
// tasks cũng đổi vì cùng object list
```

Copy trước:

```dart
final sorted = List<StudyTask>.of(tasks)..sort(compareDueDate);
```

List phù hợp kết quả có thứ tự hoặc sequence; không lý tưởng làm lookup id thường xuyên nếu map biểu đạt tốt hơn.

## 8. Set: tính duy nhất và equality

```dart
final tags = <String>{'flutter', 'dart'};
tags.add('flutter'); // size không tăng
```

Set loại phần tử “bằng nhau” theo `==`/`hashCode` (hash set mặc định). Nó không tự normalize:

```dart
{'Flutter', 'flutter', ' flutter '} // ba chuỗi khác nhau
```

Chuẩn hóa trước:

```dart
final normalized = rawTags
    .map((tag) => tag.trim().toLowerCase())
    .where((tag) => tag.isNotEmpty)
    .toSet();
```

Với object custom, mặc định identity khiến hai value giống dữ liệu vẫn khác. Override equality/hashCode theo value nếu domain cần. Không đổi field tham gia hash sau insert.

Set operations: `union`, `intersection`, `difference`, `contains`. Set không nên dùng khi thứ tự là contract, dù LinkedHashSet hiện giữ insertion order; hãy nói rõ nếu dựa vào đó hoặc materialize/sort khi hiển thị.

## 9. Map: khóa tới giá trị và lookup

```dart
final tasksById = <TaskId, StudyTask>{};
tasksById[task.id] = task;
final found = tasksById[id]; // StudyTask?
```

Map key duy nhất; gán cùng key thay value. Vì vậy add cần kiểm tra nếu không muốn overwrite:

```dart
bool add(StudyTask task) {
  if (tasksById.containsKey(task.id)) return false;
  tasksById[task.id] = task;
  return true;
}
```

Lookup/insert trung bình O(1) với hash map, worst-case phụ thuộc hash/implementation. `putIfAbsent`, `update`, `remove`, `keys`, `values`, `entries` hữu ích. Đừng dùng `map[key] == null` để phân biệt key vắng nếu value type cho phép null; dùng `containsKey`.

Map phù hợp index/association. Nếu cần nhiều item cùng key (group priority), value là list/set:

```dart
Map<TaskPriority, List<StudyTask>> groups = ...;
```

Nhớ bất biến lồng nhau: map unmodifiable nhưng list values có thể vẫn mutable.

## 10. Iterable và tính lazy

`Iterable<E>` mô tả chuỗi có thể duyệt. `where`/`map` thường trả lazy iterable:

```dart
final pending = tasks.where((task) {
  print('checking ${task.id}');
  return !task.done;
});
// chưa nhất thiết in
final list = pending.toList(); // bắt đầu duyệt
```

Mỗi lần iterate có thể chạy lại predicate và nhìn source mới. Điều này tiết kiệm memory và cho pipeline, nhưng gây bất ngờ nếu callback có side effect hoặc source đổi.

Materialize ở boundary khi cần snapshot:

```dart
List<StudyTask> pendingSnapshot() =>
    List.unmodifiable(tasks.where((task) => !task.done));
```

Đừng đặt side effect trong `map` rồi không tiêu thụ iterable. Dùng vòng lặp rõ nếu mục tiêu là side effect. Pipeline nên dùng pure transformations.

## 11. Các phép biến đổi thiết yếu

```dart
final pending = tasks.where((t) => !t.done);
final titles = pending.map((t) => t.title);
final allTags = tasks.expand((t) => t.tags).toSet();
final hasUrgent = tasks.any((t) => t.priority == TaskPriority.high);
final allDone = tasks.every((t) => t.done);
final count = tasks.where((t) => t.done).length;
```

`fold` có initial value và xử lý collection rỗng:

```dart
final totalMinutes = tasks.fold<int>(
  0,
  (sum, task) => sum + task.estimatedMinutes,
);
```

`reduce` không có seed và ném `StateError` trên empty:

```dart
final total = values.reduce((a, b) => a + b);
```

Chọn `single`, `first`, `last` cẩn thận: chúng ném nếu precondition không đúng. `firstWhere` ném nếu không match và không có `orElse`; helper nullable thường diễn đạt lookup vắng tốt hơn.

## 12. Sort ổn định theo contract

Comparator trả âm/0/dương:

```dart
int compareTask(StudyTask a, StudyTask b) {
  final due = a.dueAt.compareTo(b.dueAt);
  if (due != 0) return due;
  final priority = b.priority.index.compareTo(a.priority.index);
  if (priority != 0) return priority;
  return a.id.value.compareTo(b.id.value);
}
```

Tie-break giúp output deterministic. Không viết comparator trả bool hoặc chỉ `a.dueAt.isBefore(b.dueAt) ? -1 : 1`; trường hợp bằng không trả 0, có thể vi phạm comparator contract.

`List.sort` mutate. Copy trước nếu source state cần giữ. Enum index chỉ dùng sort nội bộ nếu thứ tự declaration chính là business ranking; persistence không nên lưu index vì reorder làm đổi nghĩa.

Test input có dueDate bằng nhau, priority bằng nhau và thứ tự id. “Nhìn có vẻ đúng” với ba item khác ngày chưa đủ.

## 13. Grouping và thống kê

Dart core không có `groupBy` top-level mặc định; viết rõ:

```dart
Map<TaskPriority, List<StudyTask>> groupByPriority(
  Iterable<StudyTask> tasks,
) {
  final groups = <TaskPriority, List<StudyTask>>{
    for (final priority in TaskPriority.values) priority: [],
  };
  for (final task in tasks) {
    groups[task.priority]!.add(task);
  }
  return Map.unmodifiable({
    for (final entry in groups.entries)
      entry.key: List.unmodifiable(entry.value),
  });
}
```

Input: iterable tasks. Processing: tạo buckets, duyệt một lần O(n), add theo key, đóng băng nested lists/map. Output: map có đủ keys theo contract.

Summary bằng record:

```dart
({int total, int completed, int overdue}) summarize(
  Iterable<StudyTask> tasks,
  DateTime now,
) { ... }
```

Record phù hợp gói giá trị nhỏ; class nếu summary có invariant/method/evolution public lâu dài.

## 14. Unmodifiable, copy và ownership

Ba API khác nhau:

```dart
List.unmodifiable(_items);        // unmodifiable list từ iterable tại lúc tạo
UnmodifiableListView(_items);    // live view, cần dart:collection
List.of(_items);                 // mutable snapshot
```

Hãy kiểm tra semantics cụ thể của API/version. Câu hỏi quan trọng: caller thấy update sau này không (live view) và có được sửa collection trả ra không?

Unmodifiable là nông:

```dart
final outer = List.unmodifiable(<List<int>>[[1]]);
outer.first.add(2); // list con vẫn mutable
```

Để immutable sâu, copy/wrap từng tầng và object con phải immutable. Không cần deep copy mù mọi dữ liệu; xác định ownership. Repository có thể sở hữu map, trả unmodifiable snapshot các immutable tasks.

`final` collection không đủ; private field không đủ nếu getter trả reference mutable.

## 15. Variance, cast và những giới hạn kiểu

Dart generic variance có quy tắc khiến một số gán subtype/supertype được phép nhưng mutation có thể gây runtime check. Cách an toàn trong ứng dụng: giữ type chính xác ở API, không dựa vào covariance phức tạp.

Sai:

```dart
final List<Object> objects = <String>['a'];
objects.add(42); // có thể runtime type error vì list thực là List<String>
```

Tốt hơn tạo collection đúng ownership/type:

```dart
final objects = <Object>['a'];
objects.add(42);
```

Tránh `as List<StudyTask>` với JSON:

```dart
final decoded = jsonDecode(text);
final tasks = decoded as List<StudyTask>; // sai: phần tử là maps
```

Phải validate list/maps rồi map sang model. Cast không chuyển đổi dữ liệu; nó chỉ yêu cầu runtime kiểm tra assertion kiểu.

## 16. Complexity (Độ phức tạp thuật toán Big O) và lựa chọn

Việc chọn sai cấu trúc dữ liệu khi thao tác với mảng lớn sẽ dẫn tới hiện tượng "Jank" (giật lag màn hình) trên Flutter vì nó chặn Main Isolate. 

> [!WARNING]
> **Deep Dive: Bản chất O(1) của Map/Set so với O(n) của List**
> 
> - Khi bạn gọi `tasks.contains(item)` trên một `List`, nó phải duyệt từng phần tử từ đầu đến cuối để so sánh. Độ phức tạp là **O(n)**. Nếu list có 10,000 phần tử, nó thực hiện tối đa 10,000 phép thử.
> - Nhưng khi bạn gọi `tags.contains(item)` trên một `Set` (hoặc tra cứu Key trong `Map`), cấu trúc Hash sẽ biến Key thành một con số HashCode. Dựa vào con số này, nó nhảy "trực tiếp" tới ô nhớ chứa dữ liệu mà không cần duyệt ai cả. Độ phức tạp là **O(1)** (Chỉ tốn 1 phép tính).

| Thao tác | List | Set/Map hash (trung bình) |
|---|---:|---:|
| truy cập index | O(1) | không áp dụng |
| tìm theo value/id | O(n) | O(1) theo key |
| append | amortized O(1) | O(1) |
| insert đầu/giữa | O(n) | không theo vị trí |
| sort | O(n log n) | materialize + sort |

Complexity không phải lý do duy nhất. Với 20 tasks, list scan O(n) rõ ràng có thể đủ nhanh. Tuy nhiên, nếu bạn xây dựng danh bạ điện thoại với hàng chục ngàn liên hệ, hãy chắc chắn dùng `Map` cho việc tìm kiếm bằng ID.

Đo khi dữ liệu lớn. Pipeline nhiều lần duyệt có thể gộp thành một loop/fold khi hotspot thực; ưu tiên rõ và đúng trước.

## 17. Lỗi thường gặp và cách đọc

**NoSuchMethodError** do dynamic: object không có member. Loại dynamic, typed collections và validate boundary.

**type 'X' is not a subtype of type 'Y'**: cast/list mutation không khớp runtime type. Đọc stack tại cast/add; đừng thêm cast khác.

**Bad state: No element**: gọi firstWhere/single/reduce trên input không thỏa. Chọn nullable helper, fold hoặc kiểm tra empty.

**Concurrent modification during iteration**: sửa collection trong khi for-in. Tạo copy, thu ids rồi xóa, hoặc `removeWhere` phù hợp.

**Unsupported operation**: sửa unmodifiable collection. Nếu contract đúng, caller dùng repository method; không expose mutable list.

**RangeError**: index ngoài `[0, length)`. Đừng dùng index làm identity; kiểm tra bounds.

**Sort thay dữ liệu nơi khác**: alias cùng list. Copy trước mutation.

Phòng tránh: explicit generic args ở boundary, immutable model/snapshot, tests empty/boundary/duplicate, không side effect trong lazy callbacks.

## 18. Khi dùng và không dùng collection operations

Pipeline phù hợp chuỗi transform rõ, callback thuần, dữ liệu vừa. Vòng lặp phù hợp early exit phức tạp, nhiều accumulator hoặc cần debug từng bước. Không ép one-liner dài:

```dart
tasks.where(...).map(...).expand(...).where(...).fold(...)
```

Nếu người đọc phải chạy mental interpreter, tách biến có tên hoặc loop. `for` không kém functional; mục tiêu là contract rõ.

Generic repository phù hợp CRUD chung, nhưng business queries có thể thuộc `TaskRepository` cụ thể. Đừng tạo `Repository<T>` khổng lồ với mọi query dynamic. Abstraction nên phục vụ consumer.

Không dùng Map thay model trong domain. Map phù hợp serialized/raw boundary; class cung cấp kiểu/invariant.

## 19. Kiểm thử collection và generic contract

Test repository generic bằng một entity fixture:

```dart
test('duplicate id does not replace existing item', () {
  final repository = InMemoryRepository<StudyTask, TaskId>();
  expect(repository.add(first), isTrue);
  expect(repository.add(sameIdDifferentTitle), isFalse);
  expect(repository.findById(first.id)?.title, first.title);
});
```

Test thêm:

- empty operations;
- duplicates;
- equality/hash Set;
- stable sort ties;
- source unchanged after query;
- returned collection unmodifiable;
- nested list immutability;
- fixed clock for overdue;
- generic compile-time relation bằng analyzer/examples.

Không chỉ assert length; assert contents/order/state source. Property: completed + pending = total; group flattened count = total; set tags contains no normalized duplicate.

## 20. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. **Generic substitution:** `Repository<T,ID>` được điền `StudyTask,TaskId`; compiler nối id types.
2. **Collection decision:** ordered/duplicates → List; unique/membership → Set; key lookup → Map.
3. **Lazy pipeline:** source → where/map (chưa chạy) → toList triggers iteration.
4. **Aliasing:** hai references cùng mutable list so với snapshot copy.
5. **Hash bucket:** equality/hashCode và nguy cơ mutable key.

Câu hỏi:

1. Generic loại lỗi gì? Sai kiểu phần tử/member/cast được phát hiện sớm.
2. `List` và `Iterable` khác gì? List materialized/indexed/mutable API; Iterable là sequence có thể lazy.
3. Vì sao `where` chưa chạy ngay? Nó trả lazy iterable, chạy khi duyệt.
4. `reduce` khác fold? Reduce lấy phần tử đầu và lỗi empty; fold có seed/type accumulator.
5. Set có tự lower-case? Không; equality chuỗi phân biệt hoa/thường.
6. `final List` immutable? Không; reference final, contents vẫn mutate.
7. Vì sao sort copy? `sort` mutate và aliases/source state có thể bị ảnh hưởng.
8. Map unmodifiable có làm list values immutable? Không, bất biến nông.
9. Cast có chuyển map thành model? Không; cần mapping/validation.
10. Khi List tốt hơn Map lookup? Dữ liệu nhỏ/sequence/order là contract và lookup hiếm; chọn theo nghĩa + cost.

## 21. Bài tập bốn mức và kết nối Lab 06

### Mức 1 — Nhận biết

Chọn List/Set/Map cho 12 tình huống; dự đoán kiểu của năm pipelines; xác định operation nào lazy/mutating.

### Mức 2 — Vận dụng

Viết generic stack `Stack<T>` có push/pop nullable/peek và unmodifiable snapshot. Test empty, LIFO và type safety.

### Mức 3 — Phân tích

Cho task manager dùng list scan, duplicate tags, sort nguồn và `reduce`. Chẩn đoán từng lỗi, sửa và phân tích complexity/ownership.

### Mức 4 — Sáng tạo

Thiết kế repository/index cho 100.000 tasks: lookup id, query tag, due range. Mô tả indexes, consistency update/remove, benchmark plan và property tests.

### Kết nối Lab 06

Lab 06 xây `StudyTask`, `TaskId`, generic repository, filter/search/sort/group/summary và tests. Trước lab, viết contract cho thứ tự, snapshot và duplicate id. Trong lab, mỗi collection choice phải trả lời được: kiểu gì, ai sở hữu, có thứ tự không, uniqueness ở đâu, empty/boundary ra sao.
