---
marp: true
theme: default
paginate: true
header: 'Bài 06 – Generic và Collection trong Dart'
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

# Bài 06: Generic và Collection trong Dart
**Quản lý Tập dữ liệu Khổng lồ một cách An toàn và Hiệu quả**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Nắm vững cơ bản về Lớp (Class), Phương thức (Bài 04).

**Sản phẩm đạt được:** 
- Xây dựng hệ thống Quản lý Danh sách Công việc (StudyTask). Biết cách lọc (filter), sắp xếp (sort), gộp nhóm (grouping) và tra cứu siêu tốc dữ liệu. 
- Ngăn chặn triệt để lỗi "Jank" (giật lag màn hình) trên Flutter do chọn sai cấu trúc dữ liệu.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 1)

**Bối cảnh:**
- Nhóm sinh viên dùng một danh sách mặc định `List<dynamic>` để lưu công việc hàng ngày.
- Vì là `dynamic`, danh sách này là cái thùng rác hỗn lốn: 
  - Phần tử thứ 1 là một `StudyTask`.
  - Phần tử thứ 2 là chuỗi chữ `Lỗi rồi nha` do ai đó lỡ tay in log.
  - Phần tử thứ 3 là một con số `42`.

**Thảm họa:** 
Khi nhóm gọi hàm `sort()` (sắp xếp) theo Hạn chót (DueDate), ứng dụng văng lỗi đỏ rực: `NoSuchMethodError` vì chuỗi chữ và con số làm gì có Hạn chót!

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 2)

**Giải pháp:**
Ba thảm họa thường gặp khi làm việc với Danh sách nhiều dữ liệu:
1. Tập dữ liệu chứa **kiểu gì**? (Phải ép buộc nó chỉ chứa `StudyTask`).
2. Dùng Cấu trúc nào cho đúng? (Lưu theo thứ tự? Cần duyệt nhanh? Hay cần tránh trùng lặp?).
3. Làm sao lọc dữ liệu mà không làm hỏng Danh sách gốc?

$\rightarrow$ Bài học này sẽ giải quyết bằng bộ 3 vũ khí: **Generic (<T>)**, **Collections (List, Set, Map)** và **Iterable Pipeline**.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Giải thích:** Generic type parameter (Tham số kiểu) `<T>` và lợi ích cực lớn của Type Safety.
- **Áp dụng:** Phân biệt và sử dụng đúng lúc `List` (Danh sách), `Set` (Tập hợp) và `Map` (Từ điển).
- **Phân tích:** Cơ chế tính toán độ phức tạp (Big O Complexity) để tránh làm lag App.
- **Biến đổi Dữ liệu:** Dùng thành thạo các hàm ma thuật `where`, `map`, `fold`, `any`, `every`.
- **Bảo mật Dữ liệu:** Tạo Danh sách Đóng băng (Unmodifiable) để chặn người khác lén sửa dữ liệu.

---

## 4. VÌ SAO CẦN GENERIC `<T>`?

Generic đưa việc phát hiện Lỗi từ lúc App Đang Chạy (Runtime - Quá muộn, khách hàng chửi) về lúc Đang Gõ Code (Compile time - Sửa ngay lập tức).

```dart
// SAI: Không dùng Generic, máy ngầm hiểu là <dynamic> (cái gì cũng chứa được)
final items = [];
items.add(StudyTask());
items.add(42); 
print(items.first.title); // Chạy app lên mới Crash!

// ĐÚNG: Ép buộc kiểu ngay từ đầu
final tasks = <StudyTask>[]; 
// tasks.add(42); // GẠCH ĐỎ NGAY LÚC GÕ: Số 42 không phải là StudyTask!
```

*Lợi ích:* VS Code sẽ tự động Gợi ý code (Autocomplete) cực kỳ thông minh vì nó biết chắc chắn mọi thứ trong mảng đều là `StudyTask`.

---

## 5. GENERIC CLASS (LỚP TỔNG QUÁT)

Bạn có thể tự tạo Lớp Generic của riêng mình để tái sử dụng cho mọi loại dữ liệu.

```dart
// Chữ T là một "Biến thay thế" (Placeholder) cho Kiểu dữ liệu.
class Box<T> {
  Box(this.value);
  T value; // Box này có thể chứa Đồ vật (T) bất kỳ.
}

void main() {
  final taskBox = Box<StudyTask>(StudyTask()); // Lúc này T biến thành StudyTask
  final intBox = Box<int>(42); // Lúc này T biến thành int
}
```

*Nguyên tắc:* Có thể dùng `T`, `E`, `K`, `V` nhưng nên dùng tên có nghĩa nếu domain rõ ràng (Ví dụ: `Entity`, `ID`).

---

## 6. BOUNDS (RÀNG BUỘC KỸ NĂNG TỐI THIỂU CHO `<T>`)

Nếu viết `class Repository<T>`, compiler coi `T` là cục sắt vô tri, bạn không thể gọi `T.id` được.
Làm sao để máy tính biết chắc chắn `T` có biến `id`?

$\rightarrow$ Dùng từ khóa `extends` trong ngoặc nhọn (Ràng buộc Bounds).

```dart
// Yêu cầu: T Bắt buộc phải là con của Identifiable!
class InMemoryRepository<T extends Identifiable> {
  final Map<String, T> _items = {};

  bool add(T item) {
    // Nhờ extends, máy biết chắc chắn item có chứa thuộc tính 'id'
    _items[item.id] = item; 
    return true;
  }
}
```

---

## 7. BỘ BA QUYỀN LỰC COLLECTIONS: LIST

**`List<E>` (Danh sách):** Lưu theo thứ tự, cho phép trùng lặp, truy cập bằng Index (số thứ tự).

```dart
final tasks = <StudyTask>[taskA, taskB];
tasks.add(taskC);
print(tasks[0]); // Lấy phần tử đầu tiên
```

**Đặc điểm Hiệu năng (Big O):**
- Lấy phần tử bằng Số thứ tự (Index): Cực nhanh **O(1)**.
- Tìm một phần tử bằng Chữ: Chậm **O(n)** (Phải duyệt từ đầu đến cuối).
- Nhét 1 phần tử vào GIỮA mảng: Chậm **O(n)** (Phải đẩy toàn bộ các đứa phía sau lùi lại 1 bước).

---

## 8. BỘ BA QUYỀN LỰC COLLECTIONS: SET

**`Set<E>` (Tập hợp):** Không quan tâm thứ tự, TUYỆT ĐỐI KHÔNG CHỨA TRÙNG LẶP.

```dart
final tags = <String>{'flutter', 'dart'};
tags.add('flutter'); // Size vẫn là 2. Chữ flutter thứ 2 bị vứt bỏ!
```

<div class="highlight">

**Lưu ý:** Set phân biệt HOA / thường và Dấu cách.
`{'Flutter', 'flutter', ' flutter '}` máy tính vẫn tính là 3 chữ KHÁC NHAU.
Bắt buộc phải **Chuẩn hóa (Normalize)** trước khi tống vào Set:
```dart
tag.trim().toLowerCase()
```
</div>

---

## 9. BỘ BA QUYỀN LỰC COLLECTIONS: MAP

**`Map<K, V>` (Từ điển):** Tra cứu Giá trị (Value) cực nhanh thông qua Chìa khóa (Key). Key là Độc nhất (Không trùng).

```dart
final tasksById = <String, StudyTask>{}; // Map<Key, Value>
tasksById['TASK-01'] = StudyTask('Làm bài tập'); 
```

**Sức mạnh Kinh hoàng của Map:**
Khi mảng có 100,000 công việc. Nếu dùng `List`, bạn phải quét qua 100,000 cái để tìm đúng mã số. Tốc độ là **O(n)** $\rightarrow$ App bị khựng (Lag).
Nếu dùng `Map`, cấu trúc Hash sẽ tính toán thẳng vị trí của Key và chụp lấy dữ liệu chỉ trong đúng 1 bước. Tốc độ **O(1)** $\rightarrow$ App lướt siêu mượt!

---

## 10. ĐỘ PHỨC TẠP THUẬT TOÁN (BIG O) VÀ FLUTTER JANK

Nếu chọn sai cấu trúc dữ liệu, Main Isolate (Luồng chính vẽ giao diện của Flutter) sẽ bị kẹt, gây ra hiện tượng rớt khung hình (Jank).

| Thao tác | `List` (Danh sách) | `Set` / `Map` (Từ điển) |
|---|---|---|
| Truy cập Index | Nhanh **O(1)** | Không hỗ trợ |
| Tìm theo Dữ liệu / Key | Chậm **O(n)** | Siêu Nhanh **O(1)** |
| Thêm vào Cuối mảng | Nhanh **O(1)** | Nhanh **O(1)** |
| Nhét vào Giữa mảng | Chậm **O(n)** | Không quan tâm vị trí |

$\rightarrow$ *Quy tắc Vàng:* Nếu dữ liệu chỉ để in ra UI lần lượt $\rightarrow$ Xài **List**. Nếu dữ liệu dùng để TRA CỨU MÃ SỐ $\rightarrow$ Bắt buộc Xài **Map**.

---

## 11. ĐƯỜNG ỐNG DỮ LIỆU (ITERABLE PIPELINE)

Dart cung cấp hàng loạt Hàm ma thuật giúp Biến đổi Dữ liệu mà không cần viết Vòng lặp `for` dài dòng.

```dart
// 1. Lọc danh sách (Tìm task chưa làm)
final pending = tasks.where((t) => !t.done);

// 2. Biến hình (Chỉ lấy mỗi cái Tên của task)
final titles = pending.map((t) => t.title);

// 3. Kiểm tra (Có task nào Ưu tiên cao không?) -> Trả về true/false
final hasUrgent = tasks.any((t) => t.priority == TaskPriority.high);

// 4. Kiểm tra Toàn bộ (Đã làm HẾT toàn bộ chưa?)
final allDone = tasks.every((t) => t.done);
```

---

## 12. TÍNH LƯỜI BIẾNG (LAZY ITERABLE)

<div class="highlight">

Bạn nghĩ dòng code sau sẽ lập tức chạy hàm `where` và in ra chữ `checking`?
```dart
final pending = tasks.where((task) {
  print('checking ${task.id}');
  return !task.done;
});
```
**SAI!** Không có bất kỳ chữ nào được in ra.
Hàm `where` và `map` của Dart mang tính **Lazy (Lười biếng)**. Chúng chỉ ghi nhận Công thức, chứ chưa thực sự chạy tính toán.
Chỉ khi nào bạn "Đòi" kết quả bằng hàm `.toList()`, vòng lặp mới thực sự kích hoạt và chạy!
</div>

---

## 13. SẮP XẾP VÀ NGUY CƠ LÀM HỎNG DỮ LIỆU GỐC

Hàm `.sort()` cực kỳ nguy hiểm vì nó **Đảo lộn trực tiếp trên Danh sách Gốc (Mutate)**.

```dart
final tasks = [taskC, taskA, taskB];
final alias = tasks;
alias.sort(); // Bạn nghĩ chỉ sort cái alias thôi? 
// KHÔNG! Cả mảng tasks gốc cũng bị đảo lộn theo (Vì cùng trỏ 1 vùng nhớ).
```

**Cách đúng (Copy trước khi Sort):**
```dart
// Tạo mảng mới tinh, rồi mới sort mảng mới. Mảng gốc an toàn!
final sorted = List.of(tasks)..sort(compareDueDate);
```

---

## 14. ĐÓNG BĂNG DỮ LIỆU (UNMODIFIABLE)

Làm sao trả danh sách ra cho người khác xài mà cấm họ không được thêm/xóa bậy bạ?

```dart
final outer = List.unmodifiable(tasks);
// outer.add(taskNew); // BÁO LỖI RUNTIME NGAY LẬP TỨC: Cấm sửa!
```

**CẢNH BÁO BẤT BIẾN NÔNG (Shallow Immutability):**
`unmodifiable` chỉ khóa được cái Vỏ mảng (Cấm Add/Remove). Nó KHÔNG khóa được cái Ruột (Object bên trong).
$\rightarrow$ Lập trình viên khác vẫn có thể lấy Task đầu tiên ra và đổi tên: `outer.first.title = 'Ahihi';` $\rightarrow$ Hợp lệ!
Muốn khóa chết toàn tập, bản thân Lớp `StudyTask` phải là một Immutable Object (Toàn bộ biến là `final`).

---

## 15. GOM NHÓM DỮ LIỆU (GROUPING)

Bài toán: Chia các công việc ra thành 3 nhóm theo Mức độ ưu tiên (Cao, Vừa, Thấp).

```dart
Map<TaskPriority, List<StudyTask>> groupByPriority(Iterable<StudyTask> tasks) {
  // Tạo Map rỗng với 3 giỏ đựng
  final groups = <TaskPriority, List<StudyTask>>{
    for (final p in TaskPriority.values) p: [],
  };
  
  // Quét danh sách 1 lần O(n) và bỏ vào đúng giỏ
  for (final task in tasks) {
    groups[task.priority]!.add(task);
  }
  return groups;
}
```
*Đây là kỹ năng tối quan trọng để làm các Màn hình Lịch (Nhóm theo ngày) hoặc Thống kê.*

---

## 16. GOM TỔNG BẰNG HÀM `fold`

Hàm `fold` giúp cuộn toàn bộ phần tử lại thành một con số duy nhất (Ví dụ: Tính tổng số phút cần học).

```dart
final totalMinutes = tasks.fold<int>(
  0, // Giá trị Khởi điểm (Seed) là số 0
  (sum, task) => sum + task.estimatedMinutes, // sum lưu tổng tích lũy
);
```

*Lợi thế:* Khác với `reduce` (nếu mảng rỗng sẽ văng lỗi Crash App). Hàm `fold` an toàn tuyệt đối. Nếu mảng rỗng, nó sẽ nhẹ nhàng trả về số 0.

---

## 17. CÁCH ĐỌC LỖI VÀ BẮT BỆNH

**1. TypeError khi Add vào List**
```text
type 'int' is not a subtype of type 'StudyTask'.
```
$\rightarrow$ Bạn đang lén đút số nguyên vào Danh sách chỉ chứa Công việc.

**2. Bad State: No element**
$\rightarrow$ Lỗi kinh điển khi xài hàm `.firstWhere()`. Bạn tìm kiếm 1 thứ không tồn tại trong List.
*Cách sửa:* Hãy xài `.firstWhereOrNull()` hoặc bắt lỗi kỹ càng.

**3. Concurrent modification during iteration**
$\rightarrow$ Bạn đang chạy vòng lặp `for-in` quét qua Mảng, và lén gọi hàm `.remove()` xóa phần tử ĐANG duyệt. Mảng bị thủng lỗ, Máy tính hoảng loạn văng lỗi!
*Cách sửa:* Dùng hàm `.removeWhere()`.

---

## 18. KIẾN THỨC CẦN GHI NHỚ

- **Generic `<T>`** là vũ khí bảo vệ Hệ thống khỏi lỗi Nhầm kiểu dữ liệu.
- **`List`** dùng để in ra UI (Có thứ tự). **`Map`** dùng để Tra cứu bằng Khóa (Siêu nhanh). **`Set`** dùng để lọc Trùng lặp.
- **Big O Complexity:** Lựa chọn sai Cấu trúc Dữ liệu sẽ làm App Flutter giật lag (Jank).
- Hàm **`where`, `map`** là Lười biếng (Lazy). Phải `.toList()` mới chạy.
- Cực kỳ cẩn thận với **`.sort()`**: Nó thay đổi vĩnh viễn Danh sách gốc. Luôn Nhớ Copy trước khi Sort!
- Không nên lạm dụng `dynamic` và ép kiểu mù quáng (`as`).

---

## 19. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** `List` và `Iterable` khác gì nhau?
*Đáp án:* `List` là danh sách đã ra lò (có thật, sờ được, lấy Index được). `Iterable` chỉ là cái Ống tiêm (Chuỗi tuần tự), có thể bị lười biếng chưa chạy.

**Câu 2:** Lệnh `Set` có tự động biến chữ Hoa thành chữ thường để so sánh không?
*Đáp án:* KHÔNG. Chữ "A" và "a" là 2 mã ASCII khác biệt. Phải tự `.toLowerCase()` trước.

**Câu 3:** Tại sao khi lập trình Danh bạ 10.000 số, người ta xài `Map` để tìm ID người dùng thay vì dùng vòng lặp dò trong `List`?
*Đáp án:* Vòng lặp `List` tốn 10.000 phép thử (O(n)). Map dùng cấu trúc Hash nhảy thẳng tới ô nhớ chỉ tốn 1 phép thử (O(1)).

---

## 20. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Cho 5 tình huống, chọn xem nên dùng List, Set hay Map?
- **Mức 2 (Vận dụng):** Viết class Cấu trúc dữ liệu Ngăn xếp (`Stack<T>`). Chỉ cho lấy/nhét phần tử trên Cùng (LIFO).
- **Mức 3 (Phân tích):** Cho đoạn code Lọc danh sách và `.reduce()`. Tìm lỗi tiềm ẩn khiến App Crash và sửa lại bằng `.fold()`.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 06):** Xây dựng kho dữ liệu `InMemoryRepository` lưu trữ 10.000 Task bằng `Map`. Viết các hàm Gom nhóm theo độ ưu tiên, Lọc task Quá hạn, và Sinh ra Báo cáo Tổng kết `Summarize`.

---

## 21. KẾT NỐI VỚI BÀI TIẾP THEO

- Tới đây, toàn bộ cấu trúc Dữ liệu tĩnh của App đã quá vững chắc.
- **Vấn đề mới nảy sinh:** Tất cả các thao tác (Code nãy giờ) đều là ĐỒNG BỘ (Synchronous) - nghĩa là chạy vèo vèo tức thì trong Bộ nhớ RAM.
- Chuyện gì xảy ra nếu 10.000 Task đó phải **Tải từ Mạng Internet (Server)** về? Quá trình tải mất 3 giây. Trong 3 giây đó, hàm `return` không có gì để trả về, App của bạn sẽ **Đơ cứng** màn hình!

$\rightarrow$ Câu trả lời nằm ở Bài 07: **Lập trình Bất đồng bộ (Asynchronous) với Future, Async/Await - Bí kíp giúp App luôn mượt mà khi xử lý tác vụ nặng!**
