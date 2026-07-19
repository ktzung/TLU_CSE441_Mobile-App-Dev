---
marp: true
theme: default
paginate: true
header: 'Bài 11 – Widget phần 3: Vòng đời và Cỗ máy Trạng thái'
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

# Bài 11: StatefulWidget và Vòng Đời
**Trạng thái (State), Vòng Đời (Lifecycle), Chìa Khóa (Keys) và Danh Sách Động**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Đã nắm vững `StatelessWidget` và Kiến trúc 3 Cây (Bài 09).
- Hiểu về Bất đồng bộ `Future`, `async/await` (Bài 07).

**Sản phẩm đạt được:** 
- Làm cho Giao diện App "Sống lại": Nút bấm đổi màu, Danh sách thêm/xóa mục, Lọc dữ liệu.
- Quản lý bộ nhớ chuyên nghiệp: Chống rò rỉ RAM (Memory Leak) nhờ hiểu sâu về Vòng đời (Lifecycle).
- Trị dứt điểm lỗi kinh điển: "Bấm xóa Item A nhưng Item B lại bị mất" bằng cách sử dụng `Key`.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh (Lỗi ma ám):**
Minh làm một App Quản lý công việc (To-do list) có danh sách các Checkbox.
- Khi Minh bấm đánh dấu Xong công việc số 1 (Đã gạch ngang).
- Minh bấm Nút Xóa công việc số 1 đó.
- Công việc 1 biến mất, Công việc 2 trồi lên. **Tuy nhiên, Công việc 2 TỰ ĐỘNG BỊ GẠCH NGANG!** (Checkbox bị "nhảy" từ thằng này sang thằng khác).

Và khi tải lại API, màn hình vừa tắt, Console báo lỗi đỏ chót: `setState() called after dispose()`. App văng vỡ mặt!

$\rightarrow$ **Giải pháp:** App của Minh thiếu một hệ thống Nhận diện danh tính (`Key`), thiếu sự Quản lý Trạng thái (`State`) tập trung, và vi phạm Quy luật Sinh Tử (`Lifecycle`).

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Phân biệt:** Sự khác nhau giữa Trạng thái Cục bộ (Local) và Trạng thái Ứng dụng (App State).
- **Vòng Đời:** Nắm vững quy luật Sinh-Lão-Bệnh-Tử: `initState`, `build`, `didUpdateWidget` và `dispose`.
- **Cập nhật UI:** Dùng `setState` đúng chuẩn, không gây lỗi Asynchronous.
- **Dòng Chảy Dữ Liệu:** Đưa Dữ liệu (State) đẩy Xuống, và Kéo Sự kiện (Callbacks) đẩy Lên.
- **Danh tính:** Áp dụng `ValueKey` để giữ cho danh sách không bao giờ bị "nhảy" dữ liệu.

---

## 4. `STATEFULWIDGET` VÀ BÍ MẬT CỦA `STATE`

Bản thân cái `StatefulWidget` (Cái Class mà bạn khai báo) thực chất vẫn là Bất Biến (Immutable). Nó giống hệt `StatelessWidget`.
**Điều kỳ diệu nằm ở `State` object!**

```dart
// 1. Bản thiết kế (Vẫn là Bất Biến)
class CounterPage extends StatefulWidget {
  @override
  State<CounterPage> createState() => _CounterPageState();
}

// 2. KẺ GIỮ TRẠNG THÁI (Biến đổi liên tục)
class _CounterPageState extends State<CounterPage> {
  int _count = 0; // Biến này có thể tăng/giảm tự do!
  
  @override Widget build(BuildContext context) { return ...; }
}
```
Nhớ lại bài 9: Khi dữ liệu đổi, Flutter vứt Bản Thiết Kế đi, nhưng THẰNG ELEMENT SẼ GIỮ LẠI CÁI `_CounterPageState` NÀY! Nhờ thế mà con số `_count` không bị reset về 0.

---

## 5. 3 GIAI ĐOẠN CỦA VÒNG ĐỜI WIDGET (LIFECYCLE)

<div class="highlight">

**1. Khởi tạo (Birth):**
- `initState()`: Được gọi **MỘT LẦN DUY NHẤT** trong cả cuộc đời Widget. Dùng để khởi tạo Biến, chạy Timer, chọc API lần đầu. Cấm xài `BuildContext` rườm rà ở đây.
- `didChangeDependencies()`: Chạy sau initState, khi các biến môi trường thay đổi.

**2. Sống & Làm Việc (Life):**
- `build()`: Có thể bị gọi 1 triệu lần. Nghiêm cấm đặt lệnh tải API HTTP vào đây!
- `didUpdateWidget()`: Khi Thằng Cha truyền xuống dữ liệu mới, chạy hàm này để xem xét có cần cập nhật cấu hình cũ không.

**3. Hủy Diệt (Death):**
- `dispose()`: Khi bạn chuyển sang Màn hình khác, Widget cũ bị Hủy. **PHẢI** tắt mọi Timer, đóng Stream, hủy Controller ở đây để tránh Tràn RAM!
</div>

---

## 6. QUY TẮC VÀNG KHI XÀI `SETSTATE`

`setState` là cái loa thông báo: *"Ê Flutter, Dữ liệu đã đổi, Vẽ lại màn hình đi!"*

**Sai Lầm Kinh Điển (`setState` với Async):**
```dart
setState(() async { // Sai! Không được nhét async vào đây
  _tasks = await api.getTasks(); // Trong lúc đợi 3 giây, App không biết làm gì!
});
```

**Cách Làm Chuẩn (Tải xong mới Thông báo):**
```dart
// 1. Làm việc nặng (Tốn thời gian)
final tasks = await api.getTasks(); 

// 2. Việc nặng xong rồi, Màn hình này còn sống không?
if (!mounted) return; // Nếu màn hình đã tắt, Hủy bỏ Lệnh vẽ lại!

// 3. Nó còn sống, Cập nhật dữ liệu ngay và liền (Đồng bộ)
setState(() { _tasks = tasks; });
```

---

## 7. MẠNG NHỆN DỮ LIỆU: SOURCE VÀ DERIVED STATE

Bạn có một danh sách `_tasks` (10 cái) và một biến `_filter` (Hoàn thành). Làm sao để hiển thị chỉ 3 cái Đã hoàn thành?

*Cách Sai:* Tạo thêm một mảng `_filteredTasks` = 3 cái. Ngày mai thêm 1 Task mới, phải nhớ Cập nhật cho cả 2 Mảng. Cực kỳ dễ sai lệch!

**Cách Đúng: Chỉ tính toán, không lưu trữ (Derived State)**
```dart
List<TaskItem> _tasks = [...]; // SOURCE (Cội Nguồn - Sự thật duy nhất)
TaskFilter _filter = TaskFilter.completed; // SOURCE 

// DERIVED (Dữ liệu Đạo hàm - Chỉ Tính, Không Lưu)
List<TaskItem> get visibleTasks {
  return _tasks.where((t) => t.status == _filter).toList();
}
```
$\rightarrow$ `_tasks` là Vua, mọi thứ khác trên màn hình phải suy ra từ nó!

---

## 8. CẬP NHẬT BẤT BIẾN (IMMUTABLE UPDATE)

Khi bấm Nút Checkbox hoàn thành, làm sao để thay đổi List `_tasks` một cách An toàn nhất?

*Sai Lầm:* `_tasks[0].status = true; setState((){});` (Sửa trực tiếp Object. Dễ gây bug chìm không đồng bộ).

**Đúng: Tạo Hàng Mới (Copy-with)**
```dart
void toggleTask(String id) {
  setState(() {
    _tasks = [
      for (final task in _tasks) // Duyệt lại danh sách cũ
        task.id == id 
            ? task.copyWith(isCompleted: !task.isCompleted) // Tạo Item Mới
            : task, // Giữ nguyên Item cũ
    ];
  });
}
```
$\rightarrow$ Luôn tạo ra một List mới, thay vì chọc ngoáy vào List cũ.

---

## 9. QUY TẮC: DỮ LIỆU ĐI XUỐNG - SỰ KIỆN ĐI LÊN

**State Down, Callbacks Up!**
Một nguyên tắc thiết kế Component để tái sử dụng.

```dart
class TaskTile extends StatelessWidget { // Widget Con (Chỉ hiển thị)
  final TaskItem task;      // DỮ LIỆU ĐI XUỐNG (Từ Cha truyền vào)
  final VoidCallback onDelete; // SỰ KIỆN ĐI LÊN (Cha bảo: Khi xóa, hãy gọi tao!)

  @override Widget build(BuildContext context) {
    return ListTile(
      title: Text(task.title),
      trailing: IconButton(
        icon: Icon(Icons.delete),
        onPressed: onDelete, // Con bị Xóa -> Kéo áo gọi Cha xử lý!
      ),
    );
  }
}
```
$\rightarrow$ Widget Con tuyệt đối **không tự lưu** State của nó. Tôn trọng Cha!

---

## 10. `KEY` (CHÌA KHÓA) VÀ BỆNH "NHẢY DỮ LIỆU"

Trở lại câu chuyện Checkbox tự động "nhảy" sang mục khác khi xóa list.
*Lý do:* Flutter ghép đôi Element cũ với Widget mới dựa trên VỊ TRÍ. 
- Xóa Số 1 đi. Thằng Số 2 tiến lên đứng ở Vị trí số 1.
- Element ở vị trí số 1 vẫn đinh ninh "À, mình đang có Checkbox True". Thế là nó ốp cái True đó cho thằng Số 2 oan uổng!

**Cách giải Quyết: Cấp Chứng Minh Nhân Dân (`ValueKey`)**
```dart
ListView.builder(
  itemBuilder: (context, index) {
    final task = tasks[index];
    return TaskTile(
      key: ValueKey(task.id), // CẤP CMND! Độc nhất!
      task: task,
    );
  }
)
```
Có CMND, Element sẽ bám theo cái ID (task-01, task-02). Xóa thằng nào, Element đó chết theo! Hết nhảy bậy.

---

## 11. CÁC LOẠI KEY TRONG FLUTTER

- **`ValueKey(String/Int)`:** Phổ biến nhất. Lấy ID của Database làm Key. Luôn dùng cho Danh sách (`ListView`).
- **`ObjectKey`:** So sánh cả một cái Object.
- **`UniqueKey`:** Random liên tục mỗi lần Build. Dùng để ép buộc một Widget PHẢI bị Đập đi Xây lại từ đầu (Reset toàn bộ trạng thái).
- **`GlobalKey`:** Chìa khóa Vạn Năng. Cho phép đứng từ Màn hình này điều khiển tận gốc Màn hình kia. *Chống chỉ định lạm dụng vì tốn RAM và làm Cây bị rối rắm.* (Hẹn Bài 12 sẽ dùng `GlobalKey` trị Form).

---

## 12. DỌN RÁC (DISPOSE) CHUYÊN NGHIỆP LÀ THẾ NÀO?

Người code dở vứt rác đầy nhà. Người code xịn biết cách dọn dẹp (Memory Management).

```dart
class _MyPageState extends State<MyPage> {
  Timer? _countdown;
  late TextEditingController _searchCtrl;

  @override void initState() {
    super.initState();
    _searchCtrl = TextEditingController(); // TẠO RA (Bày rác)
    _countdown = Timer.periodic(...);
  }

  @override void dispose() { // DỌN RÁC 
    _countdown?.cancel(); // Tắt đồng hồ đếm ngược!
    _searchCtrl.dispose(); // Xóa bộ nhớ Controller!
    super.dispose(); // Câu chốt hạ
  }
}
```

---

## 13. KHI NÀO KIẾN TRÚC `SETSTATE` QUÁ SỨC CHỊU ĐỰNG?

`setState` cực kỳ mạnh, cực kỳ nhẹ cho Màn hình cá nhân (Local State).
Nhưng nó sẽ vỡ trận (Nát) khi:
1. Có quá nhiều Màn hình cần chung một cục Dữ liệu (Giỏ hàng, User Profile).
2. Logic quá dài (Cả gọi API, cả Lưu DB, cả Bắt Lỗi).
3. Thích truyền Dữ liệu từ thằng Cha Thượng Tổ xuống chắt chít (Truyền 10 lớp, Prop Drilling).

$\rightarrow$ Lúc đó, bạn phải nâng cấp lên: **State Management Packages (Provider, Bloc, GetX, Riverpod...).**

---

## 14. LỖI THƯỜNG GẶP VÀ BẮT BỆNH

**1. setState() called after dispose():**
$\rightarrow$ Do một hàm API nào đó mất 5 giây mới xong. Ở giây thứ 3 người dùng đã bấm Back thoát màn hình. Giây thứ 5 hàm API cố gọi `setState` vẽ lại màn hình đã chết! Sửa: Chèn `if (!mounted) return;`.

**2. setState during build:**
$\rightarrow$ Lỗi Ngớ Ngẩn. Đang ở trong thân hàm `build()` lại thọc tay gọi `setState()`. App sẽ vòng lặp Vô hạn và Crash (Build gọi SetState -> SetState bắt Build -> Cứ thế cháy máy).

**3. Danh sách xóa/đổi chỗ bị giật giật, nhảy trạng thái:**
$\rightarrow$ Do bạn xài Index (Vị trí `0,1,2`) làm Key hoặc KHÔNG có Key. Phải xài `ValueKey(task.id)`.

---

## 15. KIẾN THỨC CẦN GHI NHỚ

- `StatefulWidget` tách biệt Vỏ (Bất biến) và Ruột (`State` - Biến đổi).
- **Vòng đời sinh tử:** `initState` (1 lần) $\rightarrow$ `build` (n lần) $\rightarrow$ `dispose` (dọn rác).
- **Quy tắc vàng `setState`:** Chỉ cập nhật trạng thái Đồng Bộ (Sync). Nếu làm việc Async, nhớ check cẩn thận xem màn hình còn sống không (`mounted`).
- **Nguồn sự thật duy nhất (Single Source of Truth):** Đừng tạo 2 cái mảng chứa cùng 1 danh sách. Hãy dùng thuộc tính suy ra (Derived).
- **Bất biến (Immutable):** Sửa List thì tạo List mới (`.toList()`, `copyWith`).
- **Key:** Dùng `ValueKey(id)` để quản lý danh sách động như Thêm, Sửa, Xóa.

---

## 16. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Có được quyền gọi API tải dữ liệu ở trong hàm `build()` không?
*Đáp án:* Kịch liệt Không! Hàm `build` chạy liên tục, gọi API ở đó App sẽ spam server đến sập! Chuyển nó vào `initState()`.

**Câu 2:** Lệnh `if(!mounted) return` có tác dụng hủy bỏ tiến trình tải mạng (Cancel HTTP Request) không?
*Đáp án:* KHÔNG. Tiến trình tải mạng vẫn tiếp tục chạy ngầm tốn 3G. Cái dòng code này chỉ có tác dụng NGĂN không cho nó chạy tiếp dòng `setState()` để App khỏi bị lỗi Crash (Văng app).

---

## 17. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Sắp xếp thứ tự Vòng đời: `build`, `dispose`, `initState`, `createState`. Đánh giá xem để Timer ở đâu cho đúng.
- **Mức 2 (Vận dụng):** Dựng một Danh sách Todo hoàn chỉnh, dùng `setState` thêm Item mới, Checkbox hoàn thành, và xóa bằng cách tìm Index theo ID chuẩn.
- **Mức 3 (Phân tích):** Bắt bệnh một file code bị Memory Leak do quên tắt `StreamSubscription` và `TextEditingController` ở hàm `dispose()`.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 11):** Nâng cấp App quản lý Công việc: Cho phép Lọc (Tất cả, Đã hoàn thành, Chưa hoàn thành). Thêm Nút "Undo" (Hoàn tác) khi vừa lỡ tay Xóa một Item. Quản lý trạng thái bằng Data Khai báo Bất biến, không tạo List rác.

---

## 18. KẾT NỐI VỚI BÀI TIẾP THEO

- Với sức mạnh của `State`, bạn đã làm sống dậy giao diện. App bắt đầu Cảm nhận được cú Bấm tay, cú Vuốt, Nhấn đè.
- Tuy nhiên, nếu muốn Người dùng Điền Tên, Nhập Mật khẩu Đăng nhập thì sao?
- Làm sao bắt lỗi: *"Bạn chưa điền Tên", "Mật khẩu phải trên 8 ký tự"*? Chẳng lẽ phải dùng `setState` kiểm tra từng ký tự một? Vô cùng rườm rà!

$\rightarrow$ Ở Bài 12, chúng ta sẽ mở khóa một Vũ khí Hạng Nặng để bắt người dùng phải làm theo ý mình: **Form, FocusNode, GlobalKey và Nghệ thuật Bắt Lỗi Nhập Liệu!**
