---
marp: true
theme: default
paginate: true
header: 'Bài 14 – Persistence: Lưu trữ bền vững'
footer: 'Học phần Dart & Flutter cơ bản | Giảng viên: [Tên Giảng Viên]'
style: |
  section { font-size: 26px; }
  h1 { font-size: 48px; color: #02569B; }
  h2 { font-size: 38px; color: #0175C2; }
  h3 { font-size: 32px; color: #1565C0; }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  .highlight { background-color: #e3f2fd; padding: 10px; border-left: 5px solid #02569B; }
  code { font-size: 22px; }
---

# Bài 14: Persistence - Lưu trữ Bền vững
**SharedPreferences, File, Database và Cuộc chiến Đồng Bộ Dữ Liệu**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Nắm vững Xử lý Bất đồng bộ (`async`/`await`), Lập trình Hướng đối tượng và JSON (Bài 07, 08).

**Sản phẩm đạt được:** 
- Giải quyết triệt để lỗi "Tắt App Mất Dữ Liệu".
- Biết cách Biến đổi Object (Ví dụ: `TaskItem`) thành dạng Chuỗi (JSON) để lưu trữ.
- Nắm được Kỹ thuật "Cứu Hộ Dữ Liệu" khi cấu trúc thay đổi (Migration).
- Phân biệt Isolate vs Event Loop trong tác vụ CSDL.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh (Thảm họa Phiên Bản Mới):**
Minh đã biết cách lưu Danh sách Công việc vào Bộ nhớ máy (SharedPreferences). Mọi thứ chạy tốt.
Tháng sau, Minh cập nhật App: Công việc bây giờ có thêm tính năng "Độ ưu tiên" (Cao/Thấp).
- Minh tung bản Update lên Store. Người dùng cập nhật.
- Vừa mở App lên: Ứng dụng Crash văng ngay lập tức! Màn hình đỏ chót lỗi ép kiểu.

**Nguyên nhân:** Dữ liệu cũ đang lưu trong ổ cứng ĐIỆN THOẠI KHÁCH HÀNG là dữ liệu phiên bản cũ (Không có trường "Độ ưu tiên"). Khi Code mới của Minh cố gắng lôi dữ liệu cũ lên để đọc, nó bị thiếu trường $\rightarrow$ Lỗi FormatException.

$\rightarrow$ **Giải pháp:** Lưu trữ bền vững không chỉ là thao tác Ghi/Đọc. Nó đòi hỏi bạn phải Quản lý Phiên bản (Schema Version) và có tư duy "Thích nghi với quá khứ" (Migration).

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Phân loại Công cụ:** Biết khi nào dùng SharedPreferences, khi nào xài SQLite, hay Ghi File cứng.
- **Serialization:** Chuyển đổi qua lại giữa Object của Dart và định dạng JSON.
- **Lưu thời gian chuẩn:** Tránh lỗi "Hạn chót 9h sáng bên Mỹ thành 10h tối bên Việt Nam".
- **Bảo mật và Ranh giới:** Hiểu rằng "Cục bộ" không có nghĩa là An toàn.
- **Kiến trúc Version:** Thiết kế "Bao thư" (Envelope) cho dữ liệu để có thể Nâng cấp tính năng mà không làm chết App.

---

## 4. CHỌN "KHO CHỨA" PHÙ HỢP

Bạn có nhiều vũ khí để lưu trữ trên điện thoại. Đừng xài dao mổ trâu giết gà!

| Công cụ | Phù hợp cho | Không phù hợp |
|---|---|---|
| **SharedPreferences** | Lưu Cài đặt (Dark/Light Mode), Mảng JSON nhỏ. Rất nhẹ, dễ xài. | Dữ liệu quá khủng, Dữ liệu cần tìm kiếm (Lọc, Search), Dữ liệu mật khẩu. |
| **File (Tệp văn bản)** | Lưu Hình ảnh, Video, Blob, Xuất/Nhập dữ liệu lớn. | Dữ liệu cập nhật liên tục từng dòng nhỏ. |
| **SQLite (Database)** | 100.000 dòng dữ liệu, Cần Truy vấn (Query), Lọc phức tạp. | Ứng dụng quá đơn giản. |
| **Secure Storage** | Token Đăng nhập, API Key, Mật khẩu. | List dữ liệu bự. |

$\rightarrow$ Trong phạm vi môn học (To-do List vài trăm item), ta chọn **SharedPreferences + Lưu dưới dạng chuỗi JSON**.

---

## 5. BÀI TOÁN DỊCH THUẬT: ĐÓNG GÓI VÀ MỞ HỘP (SERIALIZATION)

Ổ cứng máy tính chỉ hiểu **Chuỗi (String)**. Bạn không thể ném thẳng 1 Object (Ví dụ: con mèo) vào Ổ cứng. Bạn phải vặt lông, chụp ảnh, ghi chép lại đặc điểm con mèo thành Chữ!

```dart
// 1. OBJECT SỐNG (Trên RAM)
class TaskItem { final String id; final String title; }

// 2. CHUYỂN OBJECT THÀNH JSON MAP (Hàm toJson)
Map<String, dynamic> toJson() => {
  'id': id,
  'title': title, // Tên biến mapping với tên cột lưu trữ
};

// 3. LƯU VÀO Ổ CỨNG (Sử dụng jsonEncode của Dart)
String chuoiDeLuu = jsonEncode(task.toJson()); // '{"id":"1", "title":"Học"}'
await prefs.setString('MY_TASKS', chuoiDeLuu);
```
Tuyệt đối không dùng hàm `toString()` của Class để lưu, vì bạn sẽ không bao giờ dịch ngược lại được!

---

## 6. MỞ HỘP: HÀM TẠO TỪ JSON (`FROMJSON`)

Đây là nơi 99% Lỗi Crash App xảy ra nếu bạn Code ẩu. Đừng TIN TƯỞNG dữ liệu từ Ổ cứng!

```dart
factory TaskItem.fromJson(Map<String, dynamic> json) {
  // 1. Phải Ép kiểu & Bắt lỗi đầy đủ
  final id = json['id'];
  if (id is! String) throw FormatException('Thiếu ID hoặc sai kiểu');

  final dueAtStr = json['dueAt'];
  final parsedDueAt = DateTime.tryParse(dueAtStr ?? '');
  if (parsedDueAt == null) throw FormatException('Sai định dạng ngày tháng');

  // 2. Lắp ráp lại thành Object
  return TaskItem(id: id, title: json['title'], dueAt: parsedDueAt);
}
```

---

## 7. XỬ LÝ THỜI GIAN VÀ ENUM: NHỮNG KẺ GÂY RỐI

**1. Lỗi lệch Múi Giờ (Timezone):**
Lưu trữ trên ổ cứng LUÔN LUÔN dùng giờ Quốc tế (UTC). Khi móc lên UI mới chuyển thành Giờ địa phương (Local).
```dart
// Lúc lưu:
'dueAt': task.dueAt.toUtc().toIso8601String() 
// Lúc đọc:
DateTime.parse(json['dueAt']).toLocal()
```

**2. Lỗi đổi Nghĩa của Enum:**
```dart
enum Priority { low, medium, high }
// SAI LẦM: Lưu Index 'priority': task.priority.index (0, 1, 2)
```
Nếu tháng sau bạn đổi thành `enum Priority { superLow, low, medium, high }`. Số 1 hồi xưa là `medium`, giờ biến thành `low`. Đứt semantics!
$\rightarrow$ LƯU BẰNG CHỮ (String name): `'priority': task.priority.name`. Dù đổi vị trí, chữ vẫn giữ nguyên.

---

## 8. NGHỆ THUẬT QUẢN LÝ PHIÊN BẢN (SCHEMA VERSION)

Thay vì Lưu thẳng cái Cột Danh sách `[ {Task1}, {Task2} ]`. Hãy bọc nó trong 1 cái "Phong Bì" (Envelope) có ghi chú Phân Bản!

```json
{
  "schemaVersion": 1, 
  "savedAt": "2026-07-19T10:30:00Z",
  "tasks": [
    { "id": "1", "title": "Học bài" }
  ]
}
```
Lợi ích:
- Đọc File 1 phát, kiểm tra ngay được `schemaVersion`.
- Nếu Version ổ cứng < Version App $\rightarrow$ Chạy Script Cứu Hộ (Migration).
- Nếu Version ổ cứng > Version App (Do user cài bản App cũ) $\rightarrow$ Tuyệt đối Không Đọc (Crash/Mất dữ liệu đấy), Hiện thông báo Bắt User lên Store Tải Bản Mới!

---

## 9. QUY TRÌNH NÂNG CẤP DỮ LIỆU (MIGRATION)

Bản V1: Task chỉ có Title. Bản V2: Thêm IsCompleted (Đã làm hay chưa).

```text
1. Đọc Chuỗi JSON từ Ổ cứng. Dịch thành Map.
2. Kiểm tra: Map['schemaVersion'] == 1.
3. Kích hoạt Hàm Biến Đổi V1 -> V2:
   Duyệt qua List Task cũ, bổ sung thêm trường "isCompleted" : false.
   Thay đổi Map['schemaVersion'] = 2.
4. Đẩy Map V2 vào ruột App để chạy tiếp! (App được cứu sống!)
```

**Chính sách Phá Sản (Corruption Policy):**
Điều gì xảy ra nếu JSON lưu bị nát (Syntax error)?
- Lựa chọn 1: Trả về Danh sách Rỗng `[]`. Sai Lầm Mạng Người! User lỡ tay thêm 1 món, nó Ghi đè vào ổ cứng, Mất sạch Data cũ mãi mãi!
- Lựa chọn 2: Quăng Lỗi Báo Đỏ nguyên Màn Hình $\rightarrow$ Bắt buộc user Bấm Nút Xóa Khôi Phục cài đặt gốc. (Tốt hơn).

---

## 10. KIẾN TRÚC REPOSITORY (CHỐNG PHỤ THUỘC)

Đừng để Màn Hình (UI) biết bạn đang lưu bằng cái gì (SharedPreferences hay SQLite)!

```dart
// 1. Tạo Bản Hợp Đồng (Interface)
abstract interface class TaskRepository {
  Future<List<TaskItem>> load();
  Future<void> save(List<TaskItem> tasks);
}

// 2. Viết class Implement xài SharedPreferences
class SharedPrefTaskRepository implements TaskRepository { ... }

// 3. UI chỉ gọi Hợp Đồng, không quan tâm Đằng sau là Gì!
final repo = SharedPrefTaskRepository();
final tasks = await repo.load();
```
Ngày mai Sếp bảo đổi sang xài Database. Màn hình UI KHÔNG ĐỔI 1 dòng Code nào! Chỉ cần viết class `SqlTaskRepository` thay vào. Đây gọi là Lập trình Hướng Giao Diện (Abstraction).

---

## 11. ĐA LUỒNG TRONG DART: ISOLATE VS EVENT LOOP

- **Event Loop (Async/Await):** Giúp chờ đợi I/O (Lưu ổ cứng, Gọi mạng) mà không đơ màn hình. Nó vẫn chạy trên **1 luồng (Mặt đường) duy nhất**.
- Nếu bạn có 1 File JSON Khổng lồ nặng 10MB. Việc Parse từ Chuỗi sang Object tốn 2 giây Xử lý CPU (Não tính toán).
- **Vấn đề:** 2 Giây đó Màn hình sẽ Bị Đóng Băng hoàn toàn (Jank) vì mặt đường bị chặn!

$\rightarrow$ **Giải pháp:** Bốc Cục Hàng đó ném sang 1 Làn Đường Khác (Luồng Khác) để chạy độc lập: **Isolate**!
```dart
// Ép việc Tính toán Nặng sang 1 Isolate Khác chạy ngầm
final parsedList = await Isolate.run(() => hamParseJsonCucNang(jsonString));
```

---

## 12. CẠNH TRANH GHI DỮ LIỆU (WRITE RACE)

Bạn Bấm Nút "Đã Xong" ở Task 1. Cùng lúc, bạn Vuốt xóa Task 2 cực nhanh.
App kích hoạt Lệnh `Save(List A)` và `Save(List B)` ĐỒNG THỜI.
Nếu thằng B xong trước thằng A, Ổ cứng sẽ giữ lại cái List A cũ mềm. Dữ liệu bị Đè lùi!

**Giải pháp (Xếp Hàng Serialize Queue):**
```dart
Future<void> _tail = Future.value(); // Đuôi hàng đợi

void enqueueSave(List<TaskItem> tasks) {
  // Gắn Lệnh Mới nối đuôi vào lệnh cũ! Lệnh cũ xong thì Lệnh mới mới chạy!
  _tail = _tail.then((_) => repository.save(tasks));
}
```

---

## 13. LỖI THƯỜNG GẶP VÀ CÁCH ĐỌC

**1. type 'Null' is not a subtype of type 'String' trong hàm fromJson:**
$\rightarrow$ Bản JSON lưu trong máy tính đang không có trường đó (Do hồi xưa bạn chưa tạo biến đó). Sửa bằng cách dùng `?? 'Giá trị mặc định'` (Ví dụ: `json['color'] ?? 'red'`).

**2. MissingPluginException(No implementation found for method...):**
$\rightarrow$ Lỗi khi xài `shared_preferences`. Báo hiệu bạn vừa Thư viện (pubspec) nhưng mới chỉ bấm Hot Restart. Phải TẮT APP MÀU ĐỎ và Compile (Chạy Run) lại từ đầu để cài code Native!

**3. Gọi hàm `save()` nhưng 2 giây sau dữ liệu cũ hiện lại:**
$\rightarrow$ Bạn không `await` hàm save(), chưa kịp Lưu xong thì bạn đã dùng lệnh chuyển cảnh (`pop`) hoặc cập nhật lại State từ 1 cái Biến rác nào đó.

---

## 14. KIẾN THỨC CẦN GHI NHỚ

- Lưu trữ có nhiều loại. App siêu nhỏ xài `SharedPreferences` bằng cách chuyển thành chuỗi JSON.
- Đừng để UI dính chặt với CSDL. Xài Interface `Repository` để tách biệt.
- Hàm `toJson` / `fromJson` cực kỳ quan trọng. Luôn ép kiểu cẩn thận.
- Thời gian lưu dạng `UTC`, lúc móc lên hiển thị dạng `Local`. Enum lưu dạng Chữ (Name).
- Thiết kế Data phải có Phong Bì chứa Version (`schemaVersion`) để chống Crash khi Update App.
- Nếu Load Data mà bị lỗi FormatException, hãy Bắt User Xóa trắng Database chứ đừng Lặng lẽ Ghi Đè (Mất dấu vết).

---

## 15. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Nên lưu Mật khẩu của người dùng bằng `SharedPreferences` không?
*Đáp án:* Tuyệt đối Không. `SharedPreferences` là lưu chữ thô (Plaintext). Máy Rooted có thể đọc được hết. Phải dùng `flutter_secure_storage` để Mã hóa.

**Câu 2:** Tại sao nên xài Isolate khi Parse File JSON dung lượng lớn?
*Đáp án:* Vì Parse JSON là thao tác Tính toán (CPU Bound). Mặc dù có chữ `await` nhưng nó vẫn chiếm cái Event Loop duy nhất, làm App bị đơ. Isolate sẽ ném nó ra một Core CPU khác làm việc ngầm.

---

## 16. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Nhìn vào 1 Hàm `fromJson` và chỉ ra 3 điểm Nguy Hiểm có thể làm văng App. (Thiếu type check, sai date format, enum index).
- **Mức 2 (Vận dụng):** Viết Hàm Encode, Decode và Lưu 1 Danh sách Sinh viên vào SharedPreferences hoàn chỉnh.
- **Mức 3 (Phân tích):** Thiết kế Code Nâng cấp (Migration). V1 lưu Sinh viên (Tên, MSSV). V2 bổ sung (Giới tính, Điểm Trung Bình). Viết hàm đọc File V1, bổ sung Giới tính 'Nam' và Điểm 0.0 để biến nó thành List V2 an toàn.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 14):** Gắn Repository Khủng cho App To-Do List. Tách việc đọc ghi khỏi UI. Có UI chờ (Loading) lúc mới khởi động App. Xử lý Trạng Thái Cứu hộ khi Parse lỗi. Áp dụng Hàng đợi Lưu chống Write-Race.

---

## 17. KẾT NỐI VỚI BÀI TIẾP THEO

- Tới đây, App của bạn đã là Một Phần Mềm "Sống Tốt" trên máy của 1 người. Tắt máy mở lên vẫn còn nguyên vẹn.
- Nhưng... Thời đại này làm gì có App nào Sống Tự Kỷ một mình? Bạn muốn chia sẻ Danh sách Công việc cho Team? Bạn muốn kéo Dữ liệu thời tiết trên Mạng về? Bạn muốn Đăng nhập bằng Google?

$\rightarrow$ Ở Bài 15 (Bài Cuối cùng), chúng ta sẽ Mở Cổng Giao Tiếp Thế Giới: **HTTP, JSON Mạng, Giao tiếp Server và Quản lý Đa Luồng Bất Đồng Bộ nâng cao!** Mảnh ghép cuối cùng để biến Flutter thành Chuyên Nghiệp.
