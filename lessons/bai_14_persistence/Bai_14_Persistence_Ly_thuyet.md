# Bài 14 — Persistence: lưu dữ liệu cục bộ có schema, migration và tính nhất quán

## 1. Câu chuyện mở đầu: “đã lưu” nhưng mở lại thấy dữ liệu cũ

Minh dùng SharedPreferences để lưu danh sách task thành một chuỗi. Happy path hoạt động. Sau khi thêm trường priority, dữ liệu cũ làm cast lỗi. Một lần app đóng giữa lúc ghi tạo JSON hỏng; code catch mọi lỗi và trả list rỗng, khiến người dùng tưởng dữ liệu bị xóa. Khi toggle hai task nhanh, lần ghi cũ hoàn tất sau lần ghi mới và đè ngược trạng thái. UI vẫn báo “Đã lưu” ngay khi gọi hàm, dù write Future sau đó thất bại.

Persistence là ranh giới giữa state trong memory và durable state. Dữ liệu tồn tại lâu hơn code version hiện tại, nên cần schema, version, validation, migration, corruption policy và ordering. Storage tool chỉ cung cấp primitives; kiến trúc phải quyết định ý nghĩa.

Bài này dùng JSON trong `SharedPreferencesAsync` cho tập task nhỏ. Đây là ví dụ về boundary/repository, không phải khuyến nghị dùng key-value store cho mọi dữ liệu. Database, file và secure storage có use cases khác.

## 2. Mục tiêu và bản đồ persistence

Sau bài, người học có thể:

- phân biệt memory, cache, durable và secure storage;
- chọn SharedPreferences/file/database/secure storage theo yêu cầu;
- serialize/deserialize JSON có validation;
- thiết kế envelope/schema version và migration;
- xử lý corruption, unknown version và backup;
- tách plugin qua store/repository abstraction;
- quản async hydration/startup states;
- chống write races bằng queue/version/snapshot;
- xác định consistency/durability/failure policy;
- test codec/repository/restart mà không phụ thuộc plugin thật.

```text
Domain Task
  ↔ Mapper
JSON item
  ↔ Payload codec (version, savedAt, list)
String
  ↔ KeyValueStore abstraction
SharedPreferencesAsync / fake
```

## 3. Chọn công cụ lưu trữ

| Công cụ | Phù hợp | Không phù hợp |
|---|---|---|
| Shared preferences | cài đặt nhỏ, flags, JSON dataset nhỏ | query lớn, transaction, dữ liệu nhạy cảm |
| File | documents/blobs/export/import | query/update granular không tự xây index |
| SQLite/DB | nhiều records, query/index/transaction | config một vài keys quá đơn giản |
| Secure storage | tokens/secrets nhỏ | list domain lớn/query |
| Cache | tăng tốc/offline tạm | nguồn duy nhất nếu có thể evict |

“Lưu cục bộ” không đồng nghĩa an toàn/bí mật. SharedPreferences thường plaintext/platform-managed; không lưu password/token nhạy cảm. Encryption cần threat model/key management, không chỉ encode Base64.

Chọn theo volume, query, transaction, schema evolution, security, platform, backup và team. Repository abstraction giúp đổi implementation nhưng không xóa khác biệt semantics.

## 4. Serialization và trust boundary

Serialization chuyển object → representation lưu; deserialization ngược lại. Dữ liệu từ storage không đáng tin tuyệt đối: version cũ, app khác sửa, corruption, partial data.

```dart
Map<String, Object?> taskToJson(TaskItem task) => {
  'id': task.id.value,
  'title': task.title,
  'dueAt': task.dueAt.toUtc().toIso8601String(),
  'priority': priorityToWire(task.priority),
  'isCompleted': task.isCompleted,
};
```

Không dùng `toString`; debug format không schema. Không lưu Dart object trực tiếp trong JSON. `jsonEncode` hỗ trợ null/bool/num/String/List/Map string keys hoặc custom toEncodable.

Deserialize phải validate types trước tạo domain. Cast không chuyển đổi.

## 5. Mapper JSON → domain

```dart
TaskItem taskFromJson(Map<String, Object?> json) {
  final id = json['id'];
  final title = json['title'];
  final dueAt = json['dueAt'];
  final priority = json['priority'];
  final completed = json['isCompleted'];

  if (id is! String || title is! String || dueAt is! String ||
      priority is! String || completed is! bool) {
    throw const FormatException('Task thiếu trường hoặc sai kiểu.');
  }

  final parsedDueAt = DateTime.tryParse(dueAt);
  if (parsedDueAt == null) throw const FormatException('dueAt không hợp lệ.');

  return TaskItem(
    id: TaskId.validated(id),
    title: title,
    dueAt: parsedDueAt.toLocal(),
    priority: priorityFromWire(priority),
    isCompleted: completed,
  );
}
```

Domain constructor tiếp tục bảo vệ invariant. Mapper chuyển errors về FormatException có context/path khi cần. Unknown field có thể bỏ qua để forward compatibility; missing/unknown required field policy rõ.

Test each field wrong type, missing, blank, date invalid, enum unknown, extra field.

## 6. DateTime và timezone

Lưu instant thường bằng UTC ISO-8601:

```dart
task.dueAt.toUtc().toIso8601String();
DateTime.parse(text).toLocal();
```

Nhưng “hạn 9:00 sáng theo campus timezone” có thể là local civil time, cần timezone identifier và DST library/policy. Dart DateTime chỉ local device/UTC, không đầy đủ IANA timezone semantics.

Chọn contract:

- instant absolute → UTC;
- all-day date → lưu year-month-day riêng, không midnight UTC gây đổi ngày;
- local schedule → lưu zone/location + local components nếu requirement.

Test round-trip ở boundaries. Không format localized string để lưu rồi parse; locale thay đổi.

## 7. Enum và wire values ổn định

Sai:

```dart
'priority': task.priority.index
```

Reorder enum làm dữ liệu đổi nghĩa. `name` ổn hơn index nhưng rename code vẫn phá. Public/durable schema nên mapping explicit:

```dart
String priorityToWire(TaskPriority value) => switch (value) {
  TaskPriority.low => 'low',
  TaskPriority.medium => 'medium',
  TaskPriority.high => 'high',
};
```

Unknown wire: throw/migrate/default theo contract. Default âm thầm có thể làm mất semantics; chỉ dùng nếu safe và telemetry/warning. Sealed types cũng cần discriminator stable.

## 8. Envelope và schema version

Đừng lưu bare list nếu cần metadata:

```json
{
  "schemaVersion": 1,
  "savedAt": "2026-07-19T10:30:00Z",
  "tasks": []
}
```

Envelope cho version, timestamp, account id, checksum. Codec:

```dart
String encodePayload(List<TaskItem> tasks, DateTime savedAt) => jsonEncode({
  'schemaVersion': 1,
  'savedAt': savedAt.toUtc().toIso8601String(),
  'tasks': tasks.map(taskToJson).toList(growable: false),
});
```

Decode kiểm root map, version int, savedAt, tasks list, each map. Return typed `DecodedPayload`. Validate duplicate ids/cross-item invariant sau mapping.

Version không phải app version. Tăng khi schema interpretation thay và migration cần.

## 9. Migration

Schema v0: `done`, không priority. V1: `isCompleted`, priority.

```text
raw root
→ inspect version
→ v0 transform to v1-shaped map
→ decode v1
→ optionally write back v1
```

Migration là pure functions, sequential `v0→v1→v2`; dễ test fixtures. Không mutate original nested map mù. Default medium phải ghi rationale.

Migration write-back failure: data đã đọc có thể dùng nhưng vẫn báo warning; không pretend persisted. Unknown future version 99 không phải corruption—app cũ không hiểu dữ liệu mới và **không được overwrite** bằng empty v1.

Missing version: chỉ coi v0 nếu structure signature phù hợp, không mặc định tùy tiện.

## 10. Corruption policy

Corrupted có thể JSON syntax lỗi, types sai, duplicate ids, invalid domain. Các policy:

- fail whole payload: bảo toàn nhận thức, không âm thầm bỏ item;
- skip invalid items: app usable nhưng data loss partial; cần report;
- backup raw + reset có xác nhận;
- restore last-known-good backup.

Lab chọn fail whole + recovery UI/backup. Không catch rồi `return []`: empty hợp lệ khác data broken. Không tự remove raw key trước user/backup, trừ threat/security policy.

Typed results: Empty, Loaded, Migrated, Corrupted, UnsupportedVersion, StorageFailure.

## 11. Abstraction khỏi plugin

```dart
abstract interface class KeyValueStore {
  Future<String?> getString(String key);
  Future<void> setString(String key, String value);
  Future<void> remove(String key);
}
```

Adapter SharedPreferencesAsync triển khai. API package/version phải kiểm trong pubspec/docs/analyzer; `SharedPreferencesAsync` tránh cache API legacy issues trong một số multi-isolate/engine cases, nhưng không biến key-value thành transaction DB.

Domain/UI không import plugin. Fake map store mô phỏng read/write error/call history. Composition root tạo prefs/store/repository.

Abstraction không nên mirror toàn plugin nếu app chỉ cần task payload; có thể `TaskLocalDataSource.readPayload/writePayload` cao hơn. Chọn seam có ngôn ngữ consumer.

## 12. Repository và typed load/save result

```dart
abstract interface class TaskPersistenceRepository {
  Future<LoadTasksResult> load();
  Future<SaveTasksResult> save(List<TaskItem> tasks);
}
```

Load:

1. store read;
2. null → Empty;
3. decode/version/migrate;
4. return Loaded/Migrated;
5. map format/version/storage failures riêng.

Save:

1. copy immutable snapshot;
2. validate cross-item/encode;
3. await store write;
4. only then SaveSuccess(timestamp).

Không expose String JSON/FormatException trực tiếp UI. Giữ cause/stack/log technical. Save failure không làm domain state tự biến mất; UI policy “chưa lưu/try again”.

## 13. Async hydration và startup state

Storage read async. App states:

```text
initial/loading
→ empty
→ data(tasks)
→ recoverable corruption/storage error
→ unsupported version (protect data)
```

Không render empty trước load rồi flash data. Splash/section loading có semantics. Gọi load trong init/controller, không build. Auth/account dependency phải hydrate đúng order.

Nếu corrupted, recovery screen có Retry, Reset with confirmation, Export/backup (mở rộng). Unsupported newer version cần thông điệp update app, không reset mặc định.

Future complete sau dispose: controller owner dài hơn page hoặc mounted/cancel. Test with Completer.

## 14. Save timing: explicit, eager, debounce và lifecycle

Policy:

- explicit Save: user control, dễ biết failure; risk quên;
- eager after each mutation: simple, nhiều writes;
- debounce: giảm writes, risk app killed trước flush;
- periodic/batch: complexity/durability window.

Task app có thể eager queued + status. Debounce search preference phù hợp. Lifecycle pause callback không đảm bảo đủ thời gian async flush trên mọi platform; không dựa duy nhất vào app close. Persist sớm hoặc database transaction.

UI “Saved” chỉ sau write success; “Saving…” pending; “Not saved—retry” failure. Version/snapshot associating latest save để completion cũ không đổi status mới.

## 15. Write race và serialization queue

Save A state `[T1 pending]`, Save B `[T1 done]`. Nếu B write xong rồi A xong, store cũ. Queue:

```dart
Future<void> _tail = Future.value();

Future<void> enqueueSave(List<TaskItem> tasks) {
  final snapshot = List<TaskItem>.unmodifiable(tasks);
  final operation = _tail
      .catchError((_) {})
      .then((_) => repository.save(snapshot));
  _tail = operation.then<void>((_) {}, onError: (_) {});
  return operation;
}
```

Type/catch semantics cần code thực tế kiểm analyzer. Ý tưởng: snapshot ngay; writes nối tiếp; failure A không chặn B; caller nhận result đúng. Alternative coalesce latest pending, revision numbers, transactional DB.

Không dùng mutable list reference xuyên async gap. Test A/B Completers và final raw store.

## 16. Atomicity và partial writes

Key-value `setString` thường write một value atomically ở API level nhưng crash/storage semantics tùy platform; không giả định transaction nhiều keys. Lưu toàn envelope một key tránh trạng thái version/tasks lệch giữa keys, nhưng dataset lớn write amplification.

Nhiều entities/relationships cần database transactions. Temp file + rename có thể atomic-ish filesystem pattern theo platform. Backup last-known-good trước replace tăng recovery nhưng cần ordering.

Atomicity: all-or-nothing. Consistency: invariant. Isolation: concurrent operations. Durability: committed survives failure. Shared preferences không cung cấp ACID database đầy đủ; chọn tool theo requirement.

## 17. Cache không phải source of truth

Cache có thể evict/stale. Nếu remote server canonical, local payload là cache/offline replica và cần fetchedAt/ETag/sync policy. Nếu app local-only, local store là durable source.

Không gọi mọi local storage “cache”. Semantics ảnh hưởng error: cache corrupt có thể refetch; source corrupt cần recovery cẩn trọng. Stale data có label, refresh background.

Bài 15 nối remote notices cache. Conflict local/remote task cần timestamps/version/vector/business merge, không “last write wins” mặc định nếu mất dữ liệu.

## 18. Multi-isolate, multi-engine và cache API

Plugin shared preferences variants có cache behavior. Nếu nhiều isolates/engine instances hoặc native code sửa store, cached values có thể stale; async non-cache API/read reload phù hợp hơn tùy package. Nhưng concurrent writers vẫn cần coordination và storage không phải message bus.

> [!TIP]
> **Deep Dive: Isolate vs Event Loop trong thao tác Database**
> 
> Nhớ lại Event Loop ở Bài 07: Dart chạy đơn luồng. Khi bạn gọi DB (I/O operation), hệ thống sẽ nhường Event Loop cho các tác vụ UI khác chạy trong lúc chờ ổ cứng ghi xong. Điều này giữ UI mượt mà mà **không cần** dùng đa luồng (Isolate).
> 
> Vậy khi nào cần Isolate? 
> Nếu sau khi tải 100.000 dòng từ DB, bạn phải chạy một vòng lặp `for` để tính toán logic (CPU-bound operation) mất 1 giây. Event Loop sẽ bị nghẽn 1 giây, dẫn đến màn hình bị đơ (Jank). Lúc này, bạn mới cần bốc khối công việc nặng đó sang một **Isolate** riêng biệt bằng `Isolate.run()`. Nhớ quy tắc: I/O thì await, CPU thì Isolate.

Không truy prefs trực tiếp từ nhiều layers/isolates. Một repository owner/serialization policy. Nếu background worker, dùng IPC/database designed concurrency và version checks.

Luôn xác minh package docs/version; API evolving. Analyzer green không chứng minh multi-process consistency.

## 19. Security và privacy

Không lưu token/password trong prefs. Secure storage dùng platform keystore/keychain nhưng threat model vẫn gồm rooted device, memory, logs, backups. Dữ liệu task có thể nhạy cảm; minimize, encrypt if justified, data retention/delete/export.

Không log raw payload chứa nội dung cá nhân. Corruption backup/export cần consent/access control. Key names không secret. Base64 không encryption.

Logout: clear account-specific data/namespaced keys theo policy; đừng xóa dữ liệu tài khoản khác. Migration code xử lý untrusted input tránh resource exhaustion (payload size limits).

## 20. Ví dụ load flow hoàn chỉnh

```dart
Future<LoadTasksResult> load() async {
  try {
    final raw = await store.getString(tasksKey);
    if (raw == null) return const LoadTasksEmpty();

    final decoded = codec.decode(raw);
    if (decoded.version > currentVersion) {
      return LoadTasksUnsupportedVersion(decoded.version);
    }
    final migrated = migrator.toCurrent(decoded);
    return LoadTasksSuccess(
      tasks: migrated.tasks,
      wasMigrated: migrated.wasMigrated,
    );
  } on FormatException catch (error, stack) {
    return LoadTasksCorrupted(error: error, stack: stack);
  } on StorageException catch (error, stack) {
    return LoadTasksStorageFailure(error: error, stack: stack);
  }
}
```

Thứ tự exception types/application APIs tùy implementation. Không catch Object trước typed exceptions và che programmer errors. Unknown version phải detect trước decode fields version-specific nếu codec architecture yêu cầu.

## 21. Lỗi thường gặp và cách đọc

**FormatException: Unexpected character:** JSON syntax hỏng/not JSON. Backup/raw inspect safely, không return empty.

**type X is not subtype Y:** cast root/item sai. Validate each layer.

**MissingPluginException:** plugin chưa registered/test environment/hot restart setup. Bọc adapter/fake; full restart after plugin add.

**PlatformException write:** disk/platform failure. SaveResult failure/UI retry, không báo saved.

**Unknown enum/date:** schema drift/migration. Explicit wire mapping/date policy.

**Dữ liệu cũ sau thao tác nhanh:** write race/snapshot alias. Queue/revision.

**Migration loop:** version không increment hoặc write-back decode logic. Pure sequential steps/tests.

**App mở trắng:** load Future trong build/repeated or exception unhandled. Controller state/init once.

## 22. Kiểm thử persistence

Tầng codec: round-trip, Unicode, types, syntax, duplicate, dates, enum, extra fields.

Migration fixtures v0/v1/future. Repository fake store: absent/read error/write error/corrupt/unsupported. Queue: controlled write completions. Widget/controller: loading/empty/data/recovery.

Restart simulation:

```text
store shared fake
controller A load/add/save/dispose
controller B new instance load same store
assert final tasks
```

Không chỉ hot restart. Automated tests không phụ thuộc real platform channel. Một integration test thật plugin trên supported platform bổ sung, không thay unit suite.

Property: decode(encode(valid tasks)) business-equivalent; migration preserves ids/count/invariants.

## 23. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. Domain↔mapper↔codec↔store layers.
2. Schema versions v0→v1→v2 migration ladder.
3. Write race A/B vs serialized queue.
4. Startup state loading/data/corrupt/unsupported.
5. Storage choice matrix volume/query/security/transaction.

Câu hỏi:

1. Vì sao toString không persistence? Debug format không schema/validation.
2. JSON decode trả model? Không; dynamic maps/lists cần validation/mapping.
3. Version app và schema giống? Không.
4. Unknown future version có reset? Không mặc định; bảo vệ, yêu cầu update.
5. Enum index nguy hiểm? Reorder đổi nghĩa.
6. Save success khi nào? Sau awaited durable API success theo contract.
7. Timeout/app close có đảm bảo flush? Không; persist policy sớm/transaction.
8. Unmodifiable snapshot giúp gì? Không bị mutation trong async encode/write.
9. Cache và source khác? Cache evict/refetch/stale; source canonical/durable.
10. Test restart thế nào? New repository/controller instance đọc same fake/real store.

## 24. Bài tập bốn mức và kết nối Lab 14

### Mức 1 — Nhận biết

Chọn storage cho 15 loại dữ liệu; tìm lỗi trong JSON mapper; xác định schema/corruption/unknown version.

### Mức 2 — Vận dụng

Viết codec settings v1 có enum/date, round-trip/invalid fixtures và fake key-value repository.

### Mức 3 — Phân tích

Chẩn đoán write race, catch-return-empty, enum index và migration overwrite. Thiết kế queue/recovery tests.

### Mức 4 — Sáng tạo

Thiết kế offline-first task persistence/database/sync với migration, conflict, encryption, backup, telemetry và failure recovery. Viết ADR và 25 tests.

### Kết nối Lab 14

Lab 14 triển khai JSON payload versioned bằng SharedPreferencesAsync abstraction, migration, typed results, startup UI, write queue và restart simulation. Trước lab, viết schema/policy table; tuyệt đối không code `jsonDecode as ...` trước khi xác định mọi invalid/unknown path.
