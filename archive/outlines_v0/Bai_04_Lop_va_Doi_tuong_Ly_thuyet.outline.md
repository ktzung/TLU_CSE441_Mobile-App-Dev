# BÀI 04 – LỚP VÀ ĐỐI TƯỢNG

## 1. Câu chuyện và mục tiêu

2 giờ; cần hàm. Nhóm đang giữ `taskTitle1`, `taskDone1`, `taskTitle2` và bắt đầu gán
nhầm. Lớp là bản thiết kế; đối tượng là một thực thể có dữ liệu và hành vi.
Bạn sẽ tạo class, constructor, getter/setter, phương thức, static và `toString`.

## 2. Mô hình và cú pháp

```dart
class Task {
  Task({required this.id, required this.title});
  final String id;
  String title;
  bool _isDone = false;
  bool get isDone => _isDone;
  void complete() => _isDone = true;
  @override
  String toString() => '$title: ${_isDone ? 'xong' : 'chưa xong'}';
}
```

Constructor bảo đảm object có trạng thái ban đầu hợp lệ. Dấu `_` làm tên private
trong library. Getter đọc có kiểm soát; setter chỉ nên có khi cần validation.
Named constructor như `Task.completed(...)` mô tả cách tạo đặc biệt. Static thuộc
lớp, không thuộc từng object.

## 3. Luồng, equality và lựa chọn

`Task(...)` cấp object → constructor gán field → phương thức đổi trạng thái. Hai
object có cùng nội dung chưa mặc nhiên bằng nhau; ở mức này dùng `id` để nhận diện.
Dùng lớp khi dữ liệu và hành vi tạo thành khái niệm bền; dùng record cho nhóm dữ
liệu ngắn, tạm thời. Không tạo class “God object” làm mọi việc.

## 4. Lỗi và tự kiểm tra

`LateInitializationError` thường do đọc `late` trước khi gán; ưu tiên constructor.
Không để giá trị không hợp lệ lọt qua setter. Hỏi: `final Task` có cấm đổi `title`?
Không—`final` cấm gán object khác, không làm object bất biến.

## 5. Bài tập, sản phẩm và nối bài

Chạy `bin/bai_04_sach.dart`; dự đoán lần mượn thứ hai. Thêm `giveBack`, named
constructor và kiểm thử. Vận dụng sang `Student` hoặc `Expense`. Nhiều loại thông
báo có phần chung nhưng hành vi khác; Bài 05 xem đa hình và composition.

## 6. Hình đề xuất

Sơ đồ class–object: một thẻ `Book` nối ba object có trạng thái khác; mục tiêu phân
biệt bản thiết kế với dữ liệu runtime.
