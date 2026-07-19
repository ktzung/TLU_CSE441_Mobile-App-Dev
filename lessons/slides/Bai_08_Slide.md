---
marp: true
theme: default
paginate: true
header: 'Bài 08 – Kiến trúc Flutter: Ranh giới trách nhiệm'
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

# Bài 08: Kiến trúc Ứng dụng Flutter
**Tổ chức Code, Ranh giới Trách nhiệm và Nghệ thuật Tách lớp**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Đã học cơ bản về Class, Interface (implements) ở Bài 05.
- Đã nắm vững Future, Bất đồng bộ ở Bài 07.

**Sản phẩm đạt được:** 
- Đập bỏ file `main.dart` hỗn lốn dài hàng ngàn dòng.
- Xây dựng lại App theo chuẩn **Kiến trúc Đa tầng (Clean Architecture cơ bản)**: UI tách biệt hoàn toàn với Logic và Database.
- Dễ dàng thay thế Database (Từ lưu trong RAM sang lưu vào Máy) mà KHÔNG CẦN sửa lại Giao diện.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh (Thảm họa `main.dart`):**
Minh làm App Quản lý công việc. Minh viết tất cả vào 1 file `main.dart`:
- Từ việc vẽ Nút bấm (UI).
- Đến việc kiểm tra "Tiêu đề không được để trống" (Logic).
- Đến việc lưu danh sách xuống File (Database).

**Hậu quả (Code thối - God Object):**
Một ngày, sếp yêu cầu: *“Đổi cách lưu từ File Text sang dùng JSON”*.
Minh mở file `main.dart` ra và toát mồ hôi. Để sửa hàm Lưu, Minh lỡ tay xóa nhầm dòng code của cái Nút bấm. Chỉnh sửa một tính năng nhỏ mà làm Sập toàn bộ App!

$\rightarrow$ **Giải pháp:** Cần có KIẾN TRÚC. Kiến trúc không phải là vẽ folder cho đẹp, mà là thiết lập **RANH GIỚI**. Việc của ai, người nấy làm. Không dẫm đạp lên nhau.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Nhận diện:** Phân biệt được 4 Tầng quan trọng: `Domain`, `Application`, `Data` và `Presentation`.
- **Nguyên tắc:** Giải thích được Cohesion (Tính gắn kết) và Coupling (Tính dính chặt).
- **Thực hành:** Áp dụng Nghịch đảo Phụ thuộc (Dependency Inversion) bằng `abstract interface`.
- **Gỡ rối:** Cấu hình Dependency Injection (Bơm phụ thuộc) thông qua hàm Tạo (Constructor).
- **Cảnh giác:** Phân biệt State Management (Provider/Bloc) chỉ là Công cụ, KHÔNG PHẢI là Kiến trúc.

---

## 4. TÍNH DÍNH CHẶT (COUPLING) LÀ KẺ THÙ SỐ 1

Trong lập trình, **Trách nhiệm (Responsibility)** là lý do khiến một Class phải thay đổi.

- **Sai lầm:** Một Class có tới 3 lý do thay đổi (Đổi UI, Đổi cách tính toán, Đổi nơi lưu dữ liệu). Đây là Class Thập cẩm (Low Cohesion). Sự dính chặt (Coupling) quá cao.
- **Mục tiêu Kiến trúc:** Chia cắt Class thập cẩm thành 3 Class riêng biệt.
  - Class A: Chỉ vẽ UI.
  - Class B: Chỉ Tính toán (Nghiệp vụ).
  - Class C: Chỉ Lưu trữ.
  
$\rightarrow$ Lợi ích: Đổi cách tính toán (Class B) thì thằng UI (Class A) và thằng Lưu (Class C) không thèm quan tâm. Chạy vẫn an toàn.

---

## 5. BẢN ĐỒ KIẾN TRÚC 4 TẦNG (CLEAN ARCHITECTURE)

```text
       Presentation (UI / Widget) 
                   │
                   ▼
        Application (Use Cases / Trạm trung chuyển)
                   │
                   ▼
            DOMAIN (Quy tắc Lõi - Trái tim của App)
                   ▲
                   │ (Data chui ngược lên tuân thủ Hợp đồng của Domain)
      Data / Infrastructure (Database / API)
```

**Quy tắc Sinh tử:** 
Tầng ở NGOÀI chỉ được phép gọi (import) Tầng ở TRONG. 
Tầng `Domain` là Trái tim Cốt lõi, NÓ KHÔNG ĐƯỢC PHÉP `import` bất kỳ cái gì của Flutter UI hay Database!

---

## 6. TẦNG 1: DOMAIN (Trái tim của App)

Domain chứa các Khái niệm Cốt lõi (Entity) và Quy luật Kinh doanh (Invariants). Nó phải Thuần Dart 100%.

```dart
// Tuyệt đối KHÔNG import 'package:flutter/material.dart'
// Tuyệt đối KHÔNG import thư viện Database json/sql

class StudyTask {
  StudyTask({required this.id, required String title, required this.dueAt})
      // Quy luật: Tiêu đề cấm để trống!
      : title = _requireTitle(title); 

  final String id;
  final String title;
  final DateTime dueAt;
  
  // Hành vi nội bộ của riêng Task
  bool get isOverdue => dueAt.isBefore(DateTime.now());
}
```

---

## 7. TẦNG 2: REPOSITORY CONTRACT (Bản Hợp Đồng)

Domain không biết cách lưu dữ liệu, nhưng nó có quyền Đặt ra Hợp đồng (Giao diện Interface). Ai muốn làm việc với Domain thì phải Ký hợp đồng này.

```dart
// Nằm ở tầng Domain
abstract interface class TaskRepository {
  // Domain ra lệnh: Tôi cần hàm Tìm Task bằng ID
  Future<StudyTask?> findById(String id);
  
  // Domain ra lệnh: Tôi cần hàm Thêm Task mới
  Future<bool> add(StudyTask task);
}
```

*Lưu ý:* Chỗ này chỉ có VỎ (Danh sách hàm), KHÔNG CÓ RUỘT (Không có dòng code lưu SQL hay JSON nào ở đây).

---

## 8. TẦNG 3: DATA VÀ HẠ TẦNG (Infrastructure)

Tầng Data là kẻ Làm thuê. Nó Ký Hợp đồng (`implements TaskRepository`) và phải tự đâm đầu vào code cách lưu trữ thực tế.

```dart
// Nằm ở tầng Data (Được phép import thư viện Database/SharedPreferences)
class SqlTaskRepository implements TaskRepository {
  
  // Kẻ làm thuê bắt buộc phải viết phần Ruột (override)
  @override
  Future<bool> add(StudyTask task) async {
    // Code insert vào SQL Database nằm ở đây
    return await database.insert('tasks', task.toMap());
  }
  
  @override
  Future<StudyTask?> findById(String id) async { ... }
}
```

---

## 9. NGHỊCH ĐẢO PHỤ THUỘC (DEPENDENCY INVERSION)

<div class="highlight">

Đây là Vũ khí hạt nhân của Kiến trúc:
Bình thường, Tầng Logic sẽ gọi thẳng Tầng Data (Ví dụ: `Logic` $\rightarrow$ `SqlTaskRepository`). Nhưng nếu mai mốt đổi SQL thành API, Tầng Logic sẽ vỡ trận.

**Giải pháp (Inversion):**
Tầng Logic chỉ gọi **Bản Hợp Đồng** (`TaskRepository`).
Tầng Data bắt buộc phải chạy theo Hợp Đồng (`implements TaskRepository`).
$\rightarrow$ Lợi ích: Nhờ thông qua cái Hợp Đồng trung gian, Tầng Logic không còn bị dính chặt vào công nghệ SQL hay API nữa. Rút SQL ra cắm API vào chạy mượt mà!
</div>

---

## 10. TẦNG 4: APPLICATION (Trạm Điều Phối - Use Case)

Use Case là lớp đứng ra Nhận lệnh từ Giao diện UI, điều khiển Domain và Repository làm việc.

```dart
// Nhiệm vụ: Đánh dấu Hoàn thành Task
class CompleteTaskUseCase {
  final TaskRepository _repository; // Chỉ cầm Hợp đồng, không cầm SQL

  CompleteTaskUseCase(this._repository); // Dependency Injection (Bơm vào)

  Future<bool> execute(String taskId) async {
    // 1. Nhờ DB tìm Task
    final task = await _repository.findById(taskId); 
    if (task == null) return false;
    
    // 2. Chọt vào Domain để đổi trạng thái
    task.markCompleted(); 
    
    // 3. Nhờ DB lưu lại
    return await _repository.update(task);
  }
}
```

---

## 11. TẦNG 5: PRESENTATION (Giao diện UI - Widget)

Tầng này chỉ có Nhiệm vụ duy nhất: Bấm Nút và Hiển thị. Không tự Tính toán.

```dart
// (Trong Widget)
void _onCompletePressed() async {
  setState(() => isLoading = true); // Hiện vòng xoay
  
  // Ném Việc cho UseCase làm (UI không tự chọt vào SQL)
  final success = await completeTaskUseCase.execute('TASK-01');
  
  setState(() => isLoading = false); // Tắt vòng xoay
  
  if (success) {
    showSnackBar('Thành công!'); // Cập nhật màn hình
  }
}
```

---

## 12. COMPOSITION ROOT (Nhà Máy Lắp Ráp)

Câu hỏi: `CompleteTaskUseCase` cần một cái `TaskRepository`. Vậy ai là người khởi tạo nó? Trả lời: **Composition Root** (Thường nằm ở hàm `main`).

```dart
void main() {
  // 1. Tạo cái Ruột (Data)
  final sqlDb = SqlTaskRepository(); 
  
  // 2. Bơm cái Ruột vào cho Lớp Điều phối (Application)
  final completeTask = CompleteTaskUseCase(sqlDb); 
  
  // 3. Bơm Lớp Điều phối vào cho Giao diện (Presentation)
  runApp(MyApp(useCase: completeTask));
}
```
$\rightarrow$ Ngày mai muốn đổi UI, đổi Data? Rất đơn giản, vào `main()` thay cái Ruột là xong, các tầng khác không sứt mẻ 1 dòng code!

---

## 13. TỔ CHỨC THƯ MỤC: THEO TÍNH NĂNG (Feature-first)

**Sai (Tổ chức theo Loại - Khó tìm code):**
```text
lib/
  controllers/ (Chứa chung controller của Login, Task, Profile)
  models/      (Chứa chung model của mọi thứ)
  views/       (Chứa chung các màn hình)
```

**Đúng (Tổ chức theo Tính năng - Feature First):**
```text
lib/
  features/
    auth/ (Đăng nhập)
      domain/
      presentation/
    tasks/ (Công việc)
      domain/
      data/
      presentation/
```
$\rightarrow$ Team làm Tính năng Task chỉ lo loanh quanh trong folder `tasks`. Không dẫm đạp code của Team Auth.

---

## 14. BÓC PHỐT CÁC THƯ VIỆN QUẢN LÝ STATE (PROVIDER, BLOC)

<div class="highlight">

Nhiều lập trình viên lầm tưởng: *"Team tôi xài Bloc (hay Provider/Riverpod) nên kiến trúc tốt lắm rồi!"*

**SAI LẦM!**
State Management (`Bloc`, `Provider`, `GetX`) CHỈ LÀ CÔNG CỤ phân phối dữ liệu cho giao diện. Nó thuộc Tầng `Presentation`.
Nếu bạn viết lệnh gọi API HTTP trực tiếp bên trong 1 file `Bloc`, app của bạn VẪN LÀ MỘT APP RÁC không có Kiến trúc (Vì Tầng Presentation tự đi làm công việc của Tầng Data).
$\rightarrow$ Kiến trúc (Architecture) định hình Ứng dụng. State Management chỉ lo phần Ngọn.
</div>

---

## 15. DẤU HIỆU CODE CÓ MÙI (CODE SMELLS) CẦN ĐẬP ĐI LÀM LẠI

1. **God Widget:** Widget màn hình dài hơn 500 dòng, chứa chi chít vòng lặp tính toán và `http.get`.
2. **Domain lai tạp:** Trong file chứa lõi Nghiệp vụ có dòng `import 'package:flutter/material.dart'`.
3. **Repository bị phụ thuộc:** UseCase bắt buộc phải truyền tên Bảng SQL hoặc key JSON vào cho Repository.
4. **Use Case kiêm luôn Thiết kế UI:** UseCase trả về chữ `<font color='red'>Lỗi</font>` thay vì trả về Code Lỗi, ép UI phải hiện màu đỏ.
5. **Thư mục Utils "Bãi rác":** Cái gì không biết để đâu thì vứt vào `utils/`. Phải phân rõ nó thuộc Tính năng nào.

---

## 16. KIẾN THỨC CẦN GHI NHỚ

- **Kiến trúc là Ranh giới.** Chia nhỏ App thành Domain, Application, Data, Presentation.
- **Domain (Lõi):** Mù tịt về Giao diện và Database.
- **Dependency Inversion (Nghịch đảo):** Giao tiếp với nhau qua Hợp đồng (Interface), che giấu công nghệ thực sự (SQL/API).
- **Data flow:** UI Bấm Nút $\rightarrow$ Ra lệnh Use Case $\rightarrow$ Use Case nhờ Repository sửa DB $\rightarrow$ Báo kết quả $\rightarrow$ UI Vẽ lại màn hình.
- Chỗ duy nhất được phép khởi tạo đối tượng lồng nhau là **Composition Root (`main.dart`)**.

---

## 17. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Thư mục Domain có được phép chứa file đọc ghi Text (File IO) không?
*Đáp án:* Tuyệt đối Không. Domain chỉ chứa Khái niệm và Hợp đồng Interface. File IO nằm ở thư mục Data.

**Câu 2:** Tầng Application (Use Case) có được quyền gọi thẳng Tầng Data không?
*Đáp án:* Không. Nó chỉ được gọi cái Hợp đồng (Repository Contract) do Domain cung cấp. 

**Câu 3:** Tại sao không nên gom hết `Controller` của mọi tính năng vào 1 thư mục `controllers/`?
*Đáp án:* Vi phạm Feature-first. Làm như vậy khi sếp kêu sửa Tính năng Task, bạn phải đi mò mẫm ở 3-4 thư mục khác nhau, rất dễ gây lỗi diện rộng (Coupling cao).

---

## 18. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Đọc sơ đồ Kiến trúc và khoanh tròn những chỗ Mũi tên (import) bị chỉ sai Hướng.
- **Mức 2 (Vận dụng):** Bóc tách hàm `AddTask` đang nằm chết dí trong Nút bấm của Widget ra thành 1 lớp UseCase độc lập. Dùng Interface cho Repository.
- **Mức 3 (Phân tích):** Chỉ ra các đoạn code "có mùi" trong 1 dự án mẫu đang xài Bloc nhưng tự ý gọi `SharedPreferences` lung tung. Đề xuất cách sửa đổi.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 08):** Tái cấu trúc (Refactor) toàn bộ App quản lý Task (từ Bài 01-07) sang chuẩn Tính năng (Feature-first). Áp dụng Dependency Injection ở hàm Main. Viết Fake Repository để test UI mà không cần lưu vào DB thật.

---

## 19. KẾT NỐI VỚI BÀI TIẾP THEO

- Nhờ bài này, chúng ta đã tách hẳn được phần Lõi logic (Nghiệp vụ + Data) ra khỏi Giao diện UI.
- Giao diện UI (Presentation) giờ đây chỉ là một cái Vỏ bọc ngu ngốc: Chờ kết quả và vẽ lên màn hình.
- **Nhưng... Bản thân cái Giao diện UI (Flutter) vẽ lên màn hình như thế nào?**
- Phía sau cái gọi là "Widget" quen thuộc, Flutter còn giấu 2 cái cây khổng lồ khác: **Cây Element** và **Cây RenderObject**. Chúng là bí mật giúp Flutter chạy được tốc độ bàn thờ 120 FPS!

$\rightarrow$ Hẹn gặp bạn ở Bài 09: **Bí ẩn của 3 Cây (Widget, Element, RenderObject) và Sức mạnh Render của Flutter!**
