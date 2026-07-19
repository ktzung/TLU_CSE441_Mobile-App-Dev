# BÀI 12 – CỬ CHỈ TƯƠNG TÁC VÀ FORM

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | StatefulWidget/setState Bài 08; widget/layout/list Bài 09–11 |
| Công cụ | Flutter 3.44.x, keyboard/emulator, flutter_test |
| Sản phẩm | Form thêm/sửa Task có validation, focus, lựa chọn và phản hồi |
| Vị trí | Biến UI đọc thành UI nhập; chuẩn bị trả Task qua Navigator Bài 13 |

## 2. CÂU CHUYỆN MỞ ĐẦU

An bấm “Thêm việc”, nhập tiêu đề chỉ có khoảng trắng và ngày hôm qua. Bản prototype
vẫn lưu; danh sách hiện một hàng rỗng. Khi bấm lưu hai lần, hai task được tạo. Nút
icon không có ripple nên người dùng không biết đã chạm, lỗi chỉ hiện bằng SnackBar
xa trường gây lỗi.

Tương tác không chỉ là gắn `onTap`; dữ liệu đi qua vòng đời nhập–validate–chuyển model–
phản hồi. Cuối bài, mỗi control có vai trò, lỗi ở đúng nơi, controller được dispose,
form sai giữ dữ liệu và form đúng tạo TaskItem typed.

## 3. MỤC TIÊU

- Nhận biết callback, GestureDetector, InkWell, TextField/TextFormField, controller,
  Form/GlobalKey, validator, focus, checkbox, radio, switch, dropdown, date picker.
- Giải thích local state, dirty/touched/valid, validation và feedback.
- Áp dụng autovalidate, focus traversal, SnackBar/Dialog và dispose.
- Phân tích data flow/lifecycle, lỗi GlobalKey/controller/context và double submit.
- Tạo/test form add/edit có accessibility và model output.

## 4. BẢN ĐỒ KIẾN THỨC

```text
Gesture → callback
Input controls → controller/form field state
Form + GlobalKey → validate/save/reset
Validation → error gần field
Focus → bàn phím/thứ tự nhập
Submit → trim → typed model → result
Feedback → inline error / SnackBar / Dialog
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
TextField(onChanged: (value) => title = value),
FilledButton(onPressed: () => save(TaskItem(title: title)))
```

Không validation, title có thể chưa khởi tạo/rỗng, save nhấn lặp, không initial data
khi edit, không quản focus. TextField phù hợp input tự do, nhưng form nghiệp vụ cần
TextFormField + hợp đồng validation/submit.

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Callback và button

`onPressed: _submit` truyền function; `onPressed: _submit()` gọi ngay trong build và
sai kiểu. `null` làm button disabled. Callback nên nhanh; async submit đặt loading/
disable để ngăn lặp, try/finally phục hồi.

### 6.2. GestureDetector và InkWell

GestureDetector nhận tap/double/drag/long press nhưng không tự tạo Material ripple.
InkWell cần Material ancestor và cho visual feedback/hit shape. Với hành động chuẩn,
ưu tiên Button/IconButton/ListTile; dùng detector khi component custom/cử chỉ thực sự cần.
Không đặt hai recognizer chồng gây hành động bất ngờ; gesture arena phân xử.

### 6.3. TextField và TextFormField

TextField là input cơ bản; TextFormField tích hợp FormField validator/save. Decoration
label/hint/helper/error không đồng nghĩa; label xác định trường, hint ví dụ ngắn.
KeyboardType/action hỗ trợ nhưng không validation dữ liệu. Obscure text không bảo mật storage.

### 6.4. TextEditingController

Controller đọc/ghi text, selection và đặt initial edit data. Tạo trong State/initState,
dispose. Không tạo mới trong build vì mất text/selection. Không vừa controller vừa
`initialValue` cùng TextFormField. Nếu chỉ cần value onSaved, không bắt buộc controller.

### 6.5. Form và GlobalKey<FormState>

Form gom fields; GlobalKey truy cập FormState tại vị trí khác trong State:

```dart
final _formKey = GlobalKey<FormState>();
if (_formKey.currentState!.validate()) { ... }
```

Key tạo một lần, không trong build. `currentState` chỉ có sau Form gắn tree; callback
sau build dùng được. `!` ở đây dựa invariant do ta kiểm soát; có thể dùng `?.` nếu
component linh hoạt.

### 6.6. Validator và AutovalidateMode

Validator trả null nếu hợp lệ, String nếu sai. Nó nên pure/nhanh; async uniqueness
không đặt trực tiếp vào synchronous validator. Trim input trước kiểm tra. `onUserInteraction`
tránh báo đỏ khi người dùng chưa chạm; `always` thường gây áp lực sớm.

```dart
String? validateTitle(String? value) {
  final title = value?.trim() ?? '';
  if (title.isEmpty) return 'Hãy nhập tiêu đề.';
  if (title.length < 3) return 'Cần ít nhất 3 ký tự.';
  return null;
}
```

### 6.7. Focus

FocusNode quản focus, cần dispose nếu tự tạo. `textInputAction: next` và `onFieldSubmitted`
chuyển focus; cuối dùng done/submit. Không ép focus gây bàn phím bật lại khi người
dùng đóng. Thứ tự tree/semantics nên khớp trình tự nhập.

### 6.8. Checkbox, Switch và Radio

Checkbox cho nhiều lựa chọn độc lập/boolean; Switch bật tắt cài đặt có hiệu lực;
Radio chọn một trong nhóm. Baseline mới dùng `RadioGroup` để quản group thay API
`groupValue/onChanged` rải trên từng Radio đã chuyển đổi. Checkbox tristate chỉ khi
nghiệp vụ thật có null.

### 6.9. Dropdown

Dropdown phù hợp danh sách lựa chọn vừa phải, không hàng trăm mục cần search.
`DropdownButtonFormField` tham gia validation; code mới dùng `initialValue`, không
tham số `value` deprecated. Value phải khớp đúng một item; duplicate values gây assertion.

### 6.10. Date picker

`showDatePicker` trả `Future<DateTime?>`; null khi cancel. Kiểm tra mounted sau await
trước setState. Ranh giới first/last/initial hợp lệ; normalize ngày nếu so bỏ thời gian.
Hiển thị theo locale phù hợp; không tự substring ISO cho UI production.

### 6.11. SnackBar và Dialog

Inline error cho field cụ thể. SnackBar cho phản hồi ngắn không chặn (“Đã lưu”/Undo).
Dialog cho quyết định cần tập trung như bỏ thay đổi/xóa; không dùng dialog cho mọi
lỗi validation. ScaffoldMessenger context phải dưới Scaffold/MaterialApp.

### 6.12. Dirty state và hủy

Dirty khi current khác initial. Khi back/cancel, nếu dirty có thể confirm; nếu pristine
thoát ngay. So model/value, không chỉ một bool dễ quên ở control khác. Bài 13 dùng
PopScope/navigation result sâu hơn.

### 6.13. Submit an toàn

Luồng: nếu submitting return → validate → set loading true → try async/save/create
model → mounted → feedback/pop → finally loading false nếu còn mounted. Không async
callback bên trong setState. Trim/normalize một lần tại boundary.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
class TaskFormScreen extends StatefulWidget {
  const TaskFormScreen({this.initialTask, super.key});
  final TaskItem? initialTask;
  @override State<TaskFormScreen> createState() => _TaskFormScreenState();
}

class _TaskFormScreenState extends State<TaskFormScreen> {
  final _formKey = GlobalKey<FormState>();
  late final TextEditingController _titleController;
  var _isDone = false;

  @override
  void initState() {
    super.initState();
    _titleController = TextEditingController(text: widget.initialTask?.title);
    _isDone = widget.initialTask?.isDone ?? false;
  }

  @override
  void dispose() { _titleController.dispose(); super.dispose(); }

  void _submit() {
    if (!_formKey.currentState!.validate()) return;
    final task = TaskItem(
      id: widget.initialTask?.id ?? DateTime.now().microsecondsSinceEpoch.toString(),
      title: _titleController.text.trim(), isDone: _isDone,
    );
    Navigator.of(context).pop(task); // Bài 13 phân tích sâu
  }
}
```

Phần Navigator là xem trước; bài này tập trung tạo model hợp lệ. Production inject id
generator thay timestamp để test deterministic.

## 8. VÍ DỤ HƯỚNG DẪN

Form title→validator; note/focus; switch/checkbox; priority radio/dropdown; date picker;
initial edit; submit loading; dirty cancel; widget tests. Mỗi control có normal/error/
disabled và kết quả mong đợi.

## 9. PHÂN TÍCH MÃ

User input→controller/FormField state→validate all→error strings hoặc model. Date
picker Future→mounted→state. Submit model trả owner; form không tự lưu repository để
giữ trách nhiệm. Controller lifecycle init→use→dispose.

## 10. SO SÁNH

| Nhu cầu | Chọn | Tránh |
|---|---|---|
| hành động chuẩn | Button/IconButton | raw GestureDetector |
| ripple custom Material | InkWell | detector không feedback |
| field có validation | TextFormField | TextField + lỗi rời |
| boolean setting | Switch/Checkbox theo semantics | radio hai trạng thái |
| một trong ít lựa chọn | RadioGroup | nhiều checkbox |
| danh sách vừa | Dropdown | hàng trăm item không search |
| lỗi field | inline | Dialog/SnackBar xa trường |

## 11. LỖI THƯỜNG GẶP

Controller tạo build/mất text; quên dispose; GlobalKey tạo build/duplicate; currentState
null; validator trả `''` thay null; không trim; date cancel dùng `!`; setState sau
date picker khi unmounted; dropdown duplicate; double submit; SnackBar context sai;
API dropdown/radio cũ deprecated.

## 12. GHI NHỚ

Control theo semantics; Form gom validation; validator null=valid; controller có
vòng đời; focus là UX/accessibility; date picker async nullable; feedback đúng mức;
submit là state machine; form tạo dữ liệu hợp lệ, owner quyết định lưu.

## 13. CÂU HỎI

1. Validator hợp lệ trả gì? **null.**
2. Controller tạo ở build? **Không.**
3. Date picker cancel trả gì? **null.**
4. Lỗi title rỗng nên Dialog? **Không, inline.**
5. Vì sao disable khi submit? **Ngăn lặp/race.**
6. Dropdown form code mới dùng tham số nào? **initialValue.**

## 14. BÀI TẬP BỐN MỨC

Thay label/default; sửa validator/controller; form đặt lịch; mở rộng async validation
fake, dirty confirm, focus/keyboard, accessibility, reusable validators/tests.

## 15. KẾT NỐI BÀI TIẾP THEO

Form có thể tạo Task, nhưng đang chen cùng danh sách. Bài 13 đặt form/chi tiết ở
route riêng, push/pop và truyền/nhận kết quả qua navigation stack.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Form state machine; focus order; input→model data flow; feedback decision. Tự học
bằng validation matrix trước code. Sẵn sàng khi mọi field có invariant/test, cancel
không crash và controller được dispose.
