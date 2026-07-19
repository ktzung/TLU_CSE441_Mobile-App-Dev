# BÀI 08 – KIẾN TRÚC ỨNG DỤNG FLUTTER

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | Flutter Bài 01; model, collection và async Bài 04–07 |
| Công cụ | Flutter 3.44.x, DevTools/Inspector, flutter_test |
| Sản phẩm | Refactor ứng dụng Task từ một file thành model–view–repository/service |
| Vị trí | Cầu nối Dart core sang UI; nền cho widget, form, navigation, storage, HTTP |

## 2. CÂU CHUYỆN MỞ ĐẦU

Nhóm đưa Task, danh sách, hàm tải, widget và callback vào `main.dart` gần 500 dòng.
Đổi cách lưu làm HomeScreen lỗi; test tính toán phải dựng MaterialApp; build gọi
service nhiều lần. Mã vẫn “chạy trên máy người viết” nhưng không còn dễ hiểu hay đổi.

Kiến trúc không phải số lượng folder đẹp. Nó là quyết định trách nhiệm, phụ thuộc và
luồng dữ liệu để thay một phần không làm vỡ phần không liên quan. Cuối bài, nhóm có
cấu trúc vừa sức: model không biết UI, repository/service không dựng widget, view
không biết chi tiết storage/network.

## 3. MỤC TIÊU

- Nhận biết model, view/widget, state, repository, service và dependency.
- Giải thích Stateless/Stateful, vòng đời State, setState và rebuild.
- Áp dụng single responsibility, constructor injection và tách widget.
- Phân tích luồng event→state→data→state→build, phát hiện I/O trong build.
- Tạo cấu trúc nhiều file test được mà không áp kiến trúc quá mức.

## 4. BẢN ĐỒ KIẾN THỨC

```text
main: composition root
  └─ App: theme/navigation shell
      └─ Screen/View: render state + forward user events
          ├─ Model: typed domain data/invariants
          └─ Repository/Service: storage/network/operations

User event → State method → await dependency → setState → build → UI
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
Widget build(BuildContext context) {
  fetchTasks().then((tasks) => setState(() => _tasks = tasks));
  return ListView(...);
}
```

Build có thể chạy nhiều lần; mỗi lần tạo request, request setState, setState lại build
và tạo request khác. UI, I/O và state transition trộn. Ta cần init/load ngoài build
và dependency rõ.

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Trách nhiệm đơn

Một thành phần nên có một lý do chính để thay đổi. Task model đổi khi nghiệp vụ đổi;
TaskTile đổi khi presentation đổi; repository đổi khi storage đổi. Không hiểu “một
class chỉ một method”; trách nhiệm có thể gồm nhóm hành vi liên quan.

### 6.2. Model

Model là dữ liệu typed và quy tắc độc lập framework khi có thể:

```dart
class TaskItem {
  const TaskItem({required this.id, required this.title, this.isDone = false});
  final String id;
  final String title;
  final bool isDone;
  TaskItem copyWith({bool? isDone}) =>
      TaskItem(id: id, title: title, isDone: isDone ?? this.isDone);
}
```

Immutable + copyWith làm state transition rõ; model không import material.dart.

### 6.3. View/widget

View đọc state và mô tả UI; callback chuyển ý định lên owner. Presentational widget
nhận data/callback qua constructor, không tự tìm global repository. Tách khi có tên
có nghĩa, tái dùng/test riêng hoặc build quá nhiều trách nhiệm; không tách mọi Text.

### 6.4. Service và repository

Service thường thực hiện operation/boundary như HTTP. Repository cung cấp API dữ
liệu theo domain và che nguồn (memory/preferences/database). Tên không quan trọng
bằng hợp đồng. Không tạo repository chỉ chuyển tiếp một method mà không đem abstraction
value trong app nhỏ; bài này dùng để chuẩn bị thay memory bằng persistence.

### 6.5. State

State là dữ liệu có thể làm UI khác khi thay đổi: list, loading, error, selected tab.
Không lưu dữ liệu dẫn xuất nếu tính rẻ (completedCount từ list) để tránh hai nguồn
sự thật. Local ephemeral state ở widget; shared/app state nâng lên owner chung.

### 6.6. StatelessWidget và StatefulWidget

Stateless có cấu hình immutable và build theo input/context. StatefulWidget cũng
immutable; object State riêng giữ mutable state qua rebuild. Framework có thể tạo
lại widget configuration nhưng ghép với State theo type/key/vị trí.

### 6.7. Vòng đời State

`createState → initState (một lần) → didChangeDependencies → build (nhiều lần) →
didUpdateWidget → dispose`. Khởi tạo controller/subscription phù hợp initState,
dispose tài nguyên. Không gọi async trực tiếp làm initState async; gọi helper Future.

### 6.8. `setState`

```dart
setState(() {
  _tasks = [..._tasks, newTask];
});
```

Callback setState nên chỉ chứa mutation đồng bộ, không `async`. Nó đánh dấu State
dirty; framework schedule build. Không setState cho dữ liệu không ảnh hưởng UI.
Sau await kiểm tra `mounted` trước setState.

### 6.9. Luồng dữ liệu một chiều

Parent đưa data xuống child; child gửi event lên callback; owner đổi state; build
đưa snapshot mới xuống. Luồng này tránh child và parent cùng sửa một list không rõ
owner. Không truyền callback qua quá nhiều tầng nếu app lớn—lúc đó cân nhắc state
management, nhưng chưa thêm package trước khi hiểu local state.

### 6.10. Dependency injection

```dart
class HomeScreen extends StatefulWidget {
  const HomeScreen({required this.repository, super.key});
  final TaskRepository repository;
}
```

Main/App tạo dependency và truyền constructor. Test thay FakeTaskRepository. Tránh
singleton global vì ẩn dependency, state rò giữa test và khó cấu hình nhiều instance.

### 6.11. Cấu trúc thư mục vừa sức

```text
lib/
  main.dart       app.dart
  models/task_item.dart
  data/task_repository.dart
  services/news_service.dart
  screens/home_screen.dart
  widgets/task_tile.dart
```

Layer-first dễ học; feature-first phù hợp app lớn. Không tranh luận folder nếu phụ
thuộc vẫn vòng tròn hoặc logic nằm sai chỗ.

### 6.12. Tổng quan state management

setState phù hợp local/small app. ValueNotifier/InheritedWidget/Provider/Riverpod/
BLoC có trade-off về boilerplate, test và scale. Khóa này không chọn package làm
“đáp án duy nhất”; tiêu chí là owner, state transitions và dependency rõ.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
@override
void initState() {
  super.initState();
  _loadTasks();
}

Future<void> _loadTasks() async {
  final tasks = await widget.repository.load();
  if (!mounted) return;
  setState(() {
    _tasks = tasks;
    _isLoading = false;
  });
}
```

Dependency nằm ở widget configuration nên State truy cập qua `widget`. Load chạy
một lần init; mounted bảo vệ lifecycle. Production cần catch/finally để loading
không treo; lab bổ sung.

## 8. VÍ DỤ HƯỚNG DẪN

Chụp regression checklist bản một file; tách model rồi build; tách TaskTile; tạo
repository interface/in-memory; inject từ main; chuyển load khỏi build; thêm state
loading/error/empty; test fake. Mỗi bước phải chạy trước bước kế.

## 9. PHÂN TÍCH MÃ

```text
Tap Add → Home._add → repository.save → result
 → mounted? → setState(new list) → build
 → TaskList(data) → TaskTile + callback
```

Build là pure-ish description theo snapshot; side effect nằm event/lifecycle method.
Repository không gọi setState; Screen không biết preferences/HTTP.

## 10. SO SÁNH

| Cách | Ưu điểm | Hạn chế | Khi dùng |
|---|---|---|---|
| Một file | nhanh prototype | coupling, khó test | spike rất nhỏ |
| layer folders | dễ học/trách nhiệm | feature trải nhiều folder | app nhỏ-vừa |
| feature-first | locality tốt | cần quy ước | app nhiều feature |
| setState | built-in, rõ local | nâng state/prop drilling | local/small |
| state package | công cụ scale | learning/boilerplate | nhu cầu đã xuất hiện |

## 11. LỖI THƯỜNG GẶP

I/O trong build gây lặp; setState after dispose; sửa List ngoài setState/shared
mutation; state dẫn xuất lệch nguồn; controller không dispose; import vòng; service
trả Widget; “architecture” có nhiều class pass-through; global singleton làm test rò.

## 12. GHI NHỚ

Kiến trúc phục vụ thay đổi; dependency phải nhìn thấy; model độc lập UI; owner của
state rõ; build có thể nhiều lần; setState đồng bộ; lifecycle quản tài nguyên; tách
vừa đủ và test qua fake.

## 13. CÂU HỎI

1. Vì sao không fetch trong build? **Build nhiều lần/side effect lặp.**
2. StatefulWidget có mutable không? **Widget immutable; State mutable.**
3. Sau await kiểm tra gì? **mounted.**
4. completedCount có nên lưu riêng? **Thường tính từ tasks để tránh lệch.**
5. Repository khác database? **API domain che nguồn; database là một nguồn/implementation.**
6. Khi nào thêm state package? **Khi local/lifted state tạo nhu cầu cụ thể, không theo mốt.**

## 14. BÀI TẬP BỐN MỨC

Tách widget; sửa fetch-in-build; fake repository; refactor note app nhiều file; mở
rộng error state/retry; so layer/feature; viết dependency test.

## 15. KẾT NỐI BÀI TIẾP THEO

Cấu trúc đã sạch nhưng giao diện chưa phân cấp: Task chỉ là text thô. Bài 09 xây
ngôn ngữ UI bằng widget nội dung, hộp, theme và accessibility.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Dependency diagram; lifecycle timeline; data-flow một chiều; before/after file tree.
Tự học bằng cách đánh dấu side effect/state owner trong code. Sẵn sàng khi refactor
không đổi hành vi và test model/repository không dựng MaterialApp.
