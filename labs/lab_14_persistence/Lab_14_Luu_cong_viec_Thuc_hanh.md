# Lab 14 — Lưu và khôi phục công việc bằng persistence có phiên bản

## 1. Bối cảnh và sản phẩm

Sau Lab 13, danh sách task hoạt động qua nhiều màn hình nhưng mất hết khi ứng dụng bị đóng. Bạn cần lưu dữ liệu cục bộ, khôi phục lúc khởi động và xử lý trường hợp dữ liệu cũ/hỏng mà không làm app crash. Persistence không chỉ là `setString`: cần schema, mapper, version, error policy, thứ tự ghi và test.

Lab sử dụng `SharedPreferencesAsync` để lưu một JSON payload nhỏ. Đây phù hợp dữ liệu học tập ít và không nhạy cảm; không thay thế database cho hàng nghìn bản ghi hoặc secure storage cho token. Bạn sẽ đặt API plugin sau abstraction để domain/UI không phụ thuộc trực tiếp.

Bàn giao:

- JSON mapper cho task có validation;
- local data source abstraction và SharedPreferences implementation;
- repository load/save có schema version và migration;
- startup loading/data/error, save indicator;
- serialization queue/debounce chống ghi sai thứ tự;
- tests với fake store, payload hỏng/cũ và restart simulation.

## 2. Mục tiêu và quality gate

Sau lab, người học phải phân biệt in-memory state với durable state; thiết kế serialization boundary; dùng `jsonEncode/jsonDecode` và UTF/text types an toàn; hiểu schema version/migration; xử lý async initialization; xác định consistency policy khi write fail; và test persistence không phụ thuộc plugin thật.

Quality gate:

- domain model không import shared_preferences;
- UI không gọi prefs trực tiếp;
- JSON validation ở boundary, không cast mù;
- DateTime có timezone policy;
- corrupted/unknown version không crash app;
- write order không làm dữ liệu cũ đè mới;
- save failure hiển thị và không tuyên bố đã lưu;
- tests tái tạo restart và migration;
- analyzer/tests xanh.

## 3. Thiết kế payload, schema và policy

Payload v1:

```json
{
  "schemaVersion": 1,
  "savedAt": "2026-07-19T10:30:00.000Z",
  "tasks": [
    {
      "id": "T01",
      "title": "Nộp báo cáo",
      "dueAt": "2026-07-20T02:00:00.000Z",
      "priority": "high",
      "isCompleted": false
    }
  ]
}
```

Policy:

- ghi DateTime UTC ISO-8601; chuyển local ở presentation;
- enum ghi stable wire name do mapper kiểm soát;
- thiếu field bắt buộc → payload/item invalid theo chính sách;
- lab chọn fail toàn payload để không âm thầm mất item;
- corrupted payload → backup/log kỹ thuật, hiển thị empty + warning/recovery;
- unknown future version → không ghi đè dữ liệu bằng schema cũ.

Key có namespace: `student_life.tasks.v1`. Version trong payload vẫn cần để migration rõ; không chỉ đổi key vô hạn.

## 4. Checkpoint 1 — Mapper hai chiều có test biên

Tạo `TaskJsonMapper` ở data:

```dart
Map<String, Object?> toJson(TaskItem task) => {
  'id': task.id,
  'title': task.title,
  'dueAt': task.dueAt.toUtc().toIso8601String(),
  'priority': task.priority.name,
  'isCompleted': task.isCompleted,
};
```

`fromJson` kiểm tra từng field:

```dart
TaskItem fromJson(Map<String, Object?> json) {
  final id = json['id'];
  final title = json['title'];
  final dueAt = json['dueAt'];
  final priority = json['priority'];
  final completed = json['isCompleted'];
  if (id is! String || title is! String || dueAt is! String ||
      priority is! String || completed is! bool) {
    throw const FormatException('Task JSON thiếu trường hoặc sai kiểu.');
  }
  // validate enum/date/model invariants
}
```

Không dùng `TaskPriority.values.byName` mà không catch `ArgumentError`; chuyển thành `FormatException` có context. `DateTime.tryParse` và kiểm tra null. Model constructor tiếp tục bảo vệ title/id.

Tests: round-trip; Unicode tiếng Việt; UTC/local conversion; thiếu từng field; wrong type; unknown priority; invalid date; extra field được bỏ qua để forward compatibility.

Điểm dừng: `fromJson(toJson(task))` tương đương về business fields; không test bằng string JSON exact phụ thuộc thứ tự key.

## 5. Checkpoint 2 — Local store abstraction

Không để repository phụ thuộc plugin:

```dart
abstract interface class KeyValueStore {
  Future<String?> getString(String key);
  Future<void> setString(String key, String value);
  Future<void> remove(String key);
}
```

Implementation:

```dart
final class PreferencesStore implements KeyValueStore {
  PreferencesStore(this._prefs);
  final SharedPreferencesAsync _prefs;

  @override
  Future<String?> getString(String key) => _prefs.getString(key);

  @override
  Future<void> setString(String key, String value) =>
      _prefs.setString(key, value);
}
```

Kiểm tra chữ ký version package hiện dùng thay vì dựa trí nhớ. `SharedPreferencesAsync` giảm vấn đề cache giữa isolate/engine, nhưng vẫn không phải transactional database.

Tạo `FakeKeyValueStore` map memory có thể cấu hình read/write error và lưu call history. Test không dùng platform channel/plugin thật.

Điểm dừng: data/repository tests chạy bằng `flutter test` trên máy không cần emulator.

## 6. Checkpoint 3 — Encode/decode envelope

Tạo `TaskPayloadCodec`:

```dart
String encode(List<TaskItem> tasks, DateTime savedAt) => jsonEncode({
  'schemaVersion': 1,
  'savedAt': savedAt.toUtc().toIso8601String(),
  'tasks': tasks.map(mapper.toJson).toList(growable: false),
});
```

Decode theo tầng:

1. `jsonDecode` có thể ném FormatException;
2. root phải `Map<String, dynamic>`/Map kiểm tra;
3. schemaVersion phải int;
4. savedAt phải parse được;
5. tasks phải List;
6. từng item phải Map với string keys;
7. mapper validate.

Không ép `decoded as Map<String, dynamic>` ngay. Map runtime từ JSON thường phù hợp, nhưng boundary code phải báo lỗi rõ thay vì TypeError mơ hồ.

Return record/class:

```dart
typedef DecodedTasks = ({int version, DateTime savedAt, List<TaskItem> tasks});
```

List trả ra unmodifiable. Test root array/null/string, list chứa number, duplicate ids. Policy duplicate: payload invalid hoặc giữ bản mới nhất; lab chọn invalid để không âm thầm mất dữ liệu.

Điểm dừng: mọi invalid fixture cho typed/Format exception dự đoán được.

## 7. Checkpoint 4 — Version và migration

Giả sử schema v0 dùng `done` thay `isCompleted` và chưa có `priority`. Viết migration thuần:

```text
raw JSON → inspect version
v0 → migrate map to v1 shape → decode v1
v1 → decode v1
version >1 → UnsupportedSchemaException
```

Migration không sửa raw map dùng chung ngoài ý muốn; tạo map/list mới. Default priority cho v0 là medium và ghi trong README. Sau load/migrate thành công, có thể persist lại v1; nếu write-back lỗi, vẫn trả data migrated nhưng báo warning tùy policy.

Test fixture v0 tạo đúng task/default; v1 không migrate; version 99 bị từ chối và store không bị overwrite; migration idempotence—migrate v0 rồi encode/decode v1 ổn.

Điểm dừng: không dùng `version ?? 1` cho payload không version mà không quyết định; lab coi thiếu version là v0 chỉ nếu cấu trúc khớp.

## 8. Checkpoint 5 — Repository load/save và typed result

Repository:

```dart
abstract interface class TaskPersistenceRepository {
  Future<LoadTasksResult> load();
  Future<SaveTasksResult> save(List<TaskItem> tasks);
}
```

Sealed results phân biệt empty/no data, loaded, recovered/corrupted, unsupported version và storage failure. UI không cần biết `FormatException` hay plugin exception cụ thể.

Load flow:

- key absent → empty success;
- read error → storage failure;
- decode v1 → loaded;
- v0 → migrate + loadedWithMigration;
- corrupted → corrupted result, giữ raw data trong store hoặc backup key;
- future version → unsupported, tuyệt đối không overwrite.

Save tạo immutable snapshot, encode trước, rồi gọi store. `SaveSuccess(savedAt)` chỉ sau await write thành công. Không cập nhật “đã lưu” trước khi future xong.

Điểm dừng: UI/app layer pattern-match mọi result; không catch `Object` rồi trả empty, vì điều đó che mất dữ liệu hỏng/lỗi đọc.

## 9. Checkpoint 6 — Startup state và recovery UI

App/controller state:

```text
initial/loading → loaded(tasks)
                → empty
                → recoverableError(message, action)
                → fatalUnsupportedVersion
```

Không render empty list trước load rồi nháy dữ liệu. Splash/section loading có semantic. Khi corrupted, cho người dùng “Thử lại”, “Khởi tạo danh sách mới” với xác nhận, và tùy chọn xuất raw backup nếu bài mở rộng. Không tự remove key ngay.

Composition root tạo repository và controller. Widget `initState` gọi load một lần; không gọi trong build. Nếu controller dùng notifier/stream, page subscribe và cleanup đúng.

Widget tests: pending completer → loading; absent → empty; valid → list; corrupted → recovery panel; unsupported → không có nút reset tự động nguy hiểm.

Điểm dừng: mọi load future kết thúc thành state rõ, không spinner vô hạn.

## 10. Checkpoint 7 — Ghi nối tiếp và chống dữ liệu cũ đè mới

Nếu toggle nhanh tạo save A rồi B, store A có thể hoàn tất sau B và ghi state cũ. Shared preferences write futures cần được serialize ở application/controller:

```dart
Future<void> _writeChain = Future.value();

Future<void> scheduleSave(List<TaskItem> tasks) {
  final snapshot = List<TaskItem>.unmodifiable(tasks);
  _writeChain = _writeChain
      .catchError((_) {})
      .then((_) => repository.save(snapshot))
      .then((result) => _handleSaveResult(result));
  return _writeChain;
}
```

Thiết kế error chain cẩn thận để một write fail không làm mọi write sau bị skip. Có thể debounce để giảm số lần ghi, nhưng app lifecycle flush cần được cân nhắc; lab lõi ưu tiên queue đúng thứ tự.

Test fake store giữ completers cho write A/B. Xác nhận B không bắt đầu trước A khi queue; sau cả hai, raw value là state B. Test A fail nhưng B vẫn được thử. Snapshot phải được tạo lúc schedule, không giữ reference list mutable.

Điểm dừng: save indicator phản ánh pending/failed/saved mới nhất; không tuyên bố saved nếu write thất bại.

## 11. Checkpoint 8 — Mô phỏng restart và tích hợp

Integration-style test:

1. fake store rỗng;
2. controller instance A load empty;
3. add/toggle tasks và await save queue;
4. dispose A;
5. tạo repository/controller B dùng cùng fake store;
6. load;
7. assert tasks bằng state cuối A.

Thêm Unicode, dueAt và priority để bảo vệ mapper. Sau đó đưa fixture v0, load B và assert migration. Không truy cập private `_tasks` nếu public state/UI đủ.

Trên app thật, chạy: tạo task → đóng hoàn toàn → mở lại. Đổi task → đóng/mở nhanh. Thử clear app data để quan sát empty. Không sửa prefs thật bằng tay trừ debug có backup.

Điểm dừng: restart là bằng chứng durable state, không chỉ hot reload/hot restart giữ memory.

## 12. Ma trận kiểm thử bắt buộc

| Mã | Payload/store | Kết quả |
|---|---|---|
| T01 | key absent | empty success |
| T02 | v1 valid/Unicode | tasks đúng |
| T03 | mapper round-trip | fields/time đúng |
| T04 | JSON syntax hỏng | corrupted result |
| T05 | root/list/item sai kiểu | corrupted |
| T06 | unknown enum/date | corrupted |
| T07 | duplicate ids | corrupted theo policy |
| T08 | v0 | migrated defaults đúng |
| T09 | version 99 | unsupported, không overwrite |
| T10 | read failure | storage failure |
| T11 | write failure | save failed, UI không báo saved |
| T12 | write A/B ngược timing | state cuối B |
| T13 | A fail, B | B vẫn chạy |
| T14 | restart simulation | khôi phục state cuối |
| T15 | future xong sau dispose | không lifecycle error |

Fixtures lưu trong `test/fixtures` để review. Test codec thuần nhanh; repository/controller/widget test tách lớp.

## 13. Lỗi thường gặp và chẩn đoán

**Lưu `toString`:** không có schema ổn định. Dùng mapper/JSON.

**Cast JSON mù:** TypeError khi dữ liệu hỏng. Validate từng boundary.

**Enum bằng index:** reorder enum làm dữ liệu đổi nghĩa. Dùng stable wire name/mapping.

**DateTime mất timezone:** lưu local string không offset. Chuẩn hóa UTC ISO.

**Catch lỗi rồi trả []:** người dùng tưởng dữ liệu bị xóa. Trả corrupted/storage error rõ.

**Save races:** write cũ hoàn tất sau. Queue/version/latest-write strategy.

**List snapshot mutable:** caller đổi trong lúc encode. Copy unmodifiable trước async gap.

**Dùng prefs cho token:** không phải secure storage. Chọn công cụ theo độ nhạy.

**Test plugin thật:** platform channel khó ổn định. Bọc store và fake.

Nhật ký ít nhất bốn lỗi gồm mapping, migration và race write.

## 14. Thử thách mở rộng

Chọn tối thiểu hai:

1. backup raw corrupted payload và màn hình export;
2. debounce + lifecycle flush;
3. checksum/hash phát hiện tamper/corruption;
4. chuyển sang database và giữ repository contract;
5. encryption cho dữ liệu nhạy cảm với threat model;
6. multi-account namespaced keys;
7. conflict resolution local/remote;
8. property-based round-trip tests.

Mỗi mở rộng cần failure test và giải thích durability/security trade-off.

## 15. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Mapper, validation, timezone, round-trip | 15 |
| Store abstraction và plugin isolation | 10 |
| Envelope codec/schema errors | 15 |
| Version/migration/unknown version | 15 |
| Repository typed load/save results | 10 |
| Startup/recovery UI | 10 |
| Write ordering/snapshot/failure | 15 |
| Restart/tests/analyzer/README | 5 |
| Hai mở rộng | 5 |
| **Tổng** | **100** |

Điểm liệt: corrupted data làm app crash; unknown version bị overwrite; hoặc save race có thể phục hồi state cũ.

## 16. Gợi ý đáp án, bảo vệ và nộp bài

JSON string trong preferences phù hợp lab nhỏ; database phù hợp query/volume/transaction. Fail toàn payload hoặc skip item đều có thể hợp lệ nếu policy minh bạch; lab dùng fail toàn để bảo toàn nhận thức. Schema version có thể ở key + envelope, nhưng migration phải test.

Câu hỏi bảo vệ:

1. Domain bị cách ly plugin ở boundary nào?
2. Vì sao enum index nguy hiểm?
3. Unknown future version khác corrupted ra sao?
4. Test nào chứng minh write order?
5. “Save success” được phát ở thời điểm nào?

Nộp source/test/fixtures, schema doc, state diagram, video restart, README và nhật ký. README ghi storage suitability, timezone, corruption/migration/write policy.

Checklist:

- [ ] Mapper round-trip và invalid fixtures đầy đủ.
- [ ] UI/domain không import plugin.
- [ ] Version/migration/unknown version có test.
- [ ] Corruption không tự xóa/ghi đè.
- [ ] Startup có loading/empty/data/error.
- [ ] Writes có snapshot và ordering.
- [ ] Restart simulation + app restart thật thành công.
- [ ] Analyzer/tests xanh; hai mở rộng có bằng chứng.

Lab hoàn thành khi dữ liệu không chỉ “còn sau hot restart”, mà còn chịu được schema cũ, payload hỏng, write lỗi và thao tác nhanh theo một policy có thể kiểm chứng.
