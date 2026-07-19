# BÀI 14 – PERSISTENCE: LƯU DỮ LIỆU CỤC BỘ

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | Model/JSON trực giác, Future/await, repository, form/navigation |
| Công cụ | Flutter 3.44.x, `shared_preferences` 2.5.5, flutter_test |
| Sản phẩm | Task repository lưu/đọc JSON qua `SharedPreferencesAsync`, có version và lỗi |
| Vị trí | Giữ dữ liệu qua lần chạy; chuẩn bị cache và dữ liệu mạng Bài 15 |

## 2. CÂU CHUYỆN MỞ ĐẦU

An thêm mười nhiệm vụ, đóng ứng dụng để đi học và mở lại: danh sách trống. Các object
chỉ sống trong memory của process. Nhóm thử lưu `task.toString()`; sau khi đổi format
hiển thị, parser không đọc được dữ liệu cũ. Một lần JSON bị hỏng làm màn hình khởi
động crash; lần khác ghi chưa await nhưng UI báo “đã lưu”.

Persistence không chỉ là gọi `setString`. Ta cần mapping typed, key/schema version,
repository boundary, loading/error/recovery và hiểu loại dữ liệu nào **không được**
lưu bằng preferences. Cuối bài, CRUD còn qua restart và dữ liệu hỏng không đánh sập UI.

## 3. MỤC TIÊU

- Nhận biết memory, key-value preferences, file, database, secure storage.
- Giải thích serialization, JSON, schema/version, CRUD và data lifecycle.
- Áp dụng `SharedPreferencesAsync`, `jsonEncode/jsonDecode`, repository load/save.
- Phân tích lỗi format/type/write, race, startup loading và migration.
- Tạo/test persistence không chứa dữ liệu nhạy cảm và có recovery policy.

## 4. BẢN ĐỒ KIẾN THỨC

```text
List<TaskItem> in memory
  → task.toJson → List<Map<String,Object?>>
  → jsonEncode → String
  → SharedPreferencesAsync setString('tasks.v1')

startup getString → jsonDecode → validate/cast → TaskItem.fromJson → UI state
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
await prefs.setString('tasks', tasks.toString());
```

`toString` dành debug/presentation, không hợp đồng parse. Không có schema, kiểu field,
escaping hoặc migration. JSON là format có cấu trúc, nhưng vẫn cần validation typed;
decode thành dynamic không đảm bảo dữ liệu đúng model.

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Dữ liệu tạm và lâu dài

State widget/list trong RAM mất khi process kết thúc. Persistent storage tồn tại qua
lần chạy nhưng có thể bị người dùng xóa, app uninstall, hệ điều hành/backup thay đổi.
Không coi local storage là backup vĩnh viễn. Thiết kế loading/error/empty ngay startup.

### 6.2. Chọn cơ chế lưu

Preferences: vài key-value cấu hình/dữ liệu nhỏ. File: blob/document/export. Database:
nhiều records, query/index/transaction/quan hệ. Secure storage: token/secret phù hợp
nền tảng; vẫn có threat model. Không nhét 100.000 records vào một JSON preference.

### 6.3. `shared_preferences` và API hiện hành

Package hỗ trợ int/double/bool/String/List<String>, không object trực tiếp. API legacy
`SharedPreferences.getInstance` được package định hướng thay bằng `SharedPreferencesAsync`
hoặc WithCache cho code mới. Khóa này dùng Async để tránh cache stale và mọi get đều await.

Preferences không bảo đảm phù hợp dữ liệu quan trọng/transactional; write hoàn thành
API không biến nó thành database. Không lưu password, private key hoặc access token
nhạy cảm dạng plain preferences.

### 6.4. Serialization JSON

```dart
Map<String, Object?> toJson() => {
  'id': id,
  'title': title,
  'dueDate': dueDate?.toIso8601String(),
  'isDone': isDone,
};
```

JSON có object/array/string/number/bool/null. DateTime không trực tiếp, dùng ISO 8601
và parse. Enum dùng tên/code ổn định có mapping/fallback. Không lưu object runtime/
BuildContext/controller.

### 6.5. Deserialization và validation

```dart
factory TaskItem.fromJson(Map<String, Object?> json) {
  final id = json['id'];
  final title = json['title'];
  if (id is! String || title is! String || title.trim().isEmpty) {
    throw const FormatException('Task thiếu id/title hợp lệ.');
  }
  return TaskItem(
    id: id,
    title: title,
    isDone: json['isDone'] as bool? ?? false,
  );
}
```

Network/storage là untrusted boundary; `as` hàng loạt có thể TypeError khó hiểu. Validate
required, default optional và quyết định unknown fields. Không âm thầm biến dữ liệu
critical hỏng thành empty nếu làm mất dữ liệu; app học có thể recovery với cảnh báo.

### 6.6. Repository

UI gọi `load/save`, không biết key/JSON/package. Repository inject preferences để test.
Hợp đồng có thể load List, save snapshot, clear. CRUD có thể thực hiện ở owner rồi
save toàn list cho dữ liệu nhỏ; database sẽ CRUD record trực tiếp.

### 6.7. Key và schema version

`tasks.v1` làm version rõ. Version có thể trong envelope:

```json
{"version":1,"items":[...]}
```

Khi thêm field optional có default, backward compatible. Rename/remove/đổi kiểu cần
migration v1→v2, backup/fallback và test dữ liệu cũ. Đổi key mà không migrate làm app
trông như mất dữ liệu.

### 6.8. Load khi khởi động

initState gọi async helper; UI loading đến khi xong; mounted trước setState. Không làm
`main` chờ mọi storage nếu muốn splash có chủ đích, nhưng dependencies cần init đúng.
Phân biệt không có key (first run) với key hỏng (error/recovery), không cùng một sự kiện.

### 6.9. Save và thứ tự async

Sau add/edit/delete, tạo snapshot và await repository.save. Optimistic UI cập nhật
trước rồi rollback/error nếu save fail; pessimistic chờ rồi update. Chọn/ghi policy.
Nhiều save đồng thời có thể out-of-order; serialize queue/debounce/transaction phù
hợp. Lab thao tác tuần tự và disable khi cần.

### 6.10. CRUD và source of truth

Create/read/update/delete dùng id ổn định. Không giữ repository list và UI list mutable
độc lập mà không sync. Trong kiến trúc lab, UI State là snapshot hiện tại; repository
lưu snapshot. App lớn có repository/controller là source và stream state.

### 6.11. Xử lý lỗi đọc/ghi

Đọc: missing→[]; malformed/type→Failure với tùy chọn reset/export; platform exception→
retry/message. Ghi: giữ UI/rollback theo policy, không báo success trước await. Log key/
operation, không log toàn dữ liệu nhạy cảm. Catch cụ thể; finally rời loading.

### 6.12. Testing

Test Task JSON round-trip, missing optional, invalid required, repository empty/save/load,
malformed, migration. Dùng fake/mock preferences hoặc repository; không phụ thuộc storage
thật trong unit test. Manual restart mới chứng minh integration platform.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
class TaskRepository {
  TaskRepository({SharedPreferencesAsync? preferences})
      : _preferences = preferences ?? SharedPreferencesAsync();
  static const _key = 'tasks.v1';
  final SharedPreferencesAsync _preferences;

  Future<List<TaskItem>> load() async {
    final encoded = await _preferences.getString(_key);
    if (encoded == null) return [];
    try {
      final values = jsonDecode(encoded) as List<Object?>;
      return values.map((value) {
        if (value is! Map) throw const FormatException('Task phải là object.');
        return TaskItem.fromJson(Map<String, Object?>.from(value));
      }).toList();
    } on FormatException { rethrow; }
    on TypeError { throw const FormatException('Sai cấu trúc tasks.v1.'); }
  }

  Future<void> save(List<TaskItem> tasks) async {
    await _preferences.setString(
      _key,
      jsonEncode(tasks.map((task) => task.toJson()).toList()),
    );
  }
}
```

## 8. VÍ DỤ HƯỚNG DẪN

Model mapping/test; add package; repository missing/save/load; startup loading; save
CRUD; malformed recovery; key version/migration sketch; restart manual; fake tests.

## 9. PHÂN TÍCH MÃ

Startup route→initState→repository.getString→decode/map→mounted/setState→build content.
Edit result→upsert state→save snapshot→success/rollback error. JSON string là ranh
giới; model validation giữ invariant trước UI.

## 10. SO SÁNH

| Cách | Dùng khi | Không dùng khi |
|---|---|---|
| preferences | settings/dữ liệu nhỏ | query lớn/critical/secret |
| JSON string | cấu trúc nhỏ/portable | transaction/index |
| file | document/export/blob | query record thường xuyên |
| database | CRUD/query/index nhiều | vài setting đơn giản |
| secure storage | secret/token theo threat model | dữ liệu thường số lượng lớn |
| legacy cached prefs | code cũ/case cụ thể | mặc định code mới của khóa |

## 11. LỖI THƯỜNG GẶP

Quên await save; `toString` persistence; cast JSON trực tiếp; DateTime không encode;
đổi key mất dữ liệu; catch mọi lỗi thành empty; lưu secret; concurrent save order;
setState after dispose; loading mãi; test chỉ unit mà tuyên bố restart pass.

## 12. GHI NHỚ

Persistence là lifecycle/hợp đồng, không một API; chọn storage theo dữ liệu; JSON
cần mapping/validation; version/migration; repository che package; await/error;
preferences không secure/critical DB; test unit và restart integration khác nhau.

## 13. CÂU HỎI

1. `SharedPreferencesAsync` lưu object trực tiếp? **Không.**
2. Missing key và malformed giống nhau? **Không.**
3. Vì sao `tasks.v1`? **Nhận schema/migration.**
4. Await setString trước báo success? **Có.**
5. Password lưu preferences? **Không.**
6. JSON round-trip đủ chứng minh restart? **Không, cần integration/manual platform.**

## 14. BÀI TẬP BỐN MỨC

Lưu theme; sửa mapping/type; task JSON/repository; mở rộng migration v2, recovery,
queue save, export/import, database decision record, fake tests.

## 15. KẾT NỐI BÀI TIẾP THEO

Task sống qua restart nhưng chỉ trên thiết bị. Nhóm muốn thông báo mới từ server;
Bài 15 dùng HTTP/REST/JSON với loading/error/empty/retry và cache local có cân nhắc.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Data lifecycle; storage decision tree; schema migration timeline; optimistic/pessimistic
sequence. Tự học bằng viết mapping/test trước plugin. Sẵn sàng khi phân biệt missing/
corrupt/write failure và restart pass có bằng chứng.
