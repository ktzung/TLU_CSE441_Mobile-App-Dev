# Lab 12 — Xây biểu mẫu tạo và chỉnh sửa công việc

## 1. Bối cảnh và sản phẩm

Lab 11 dùng dữ liệu demo để thêm công việc. Trong ứng dụng thật, sinh viên phải nhập tiêu đề, mô tả, môn học, hạn nộp và mức ưu tiên. Dữ liệu có thể thiếu, sai hoặc xung đột; bàn phím có thể che nút lưu; người dùng có thể bấm lưu nhiều lần hoặc rời màn hình khi chưa lưu.

Bạn sẽ xây một form Flutter dùng cho cả chế độ **create** và **edit**, có validation đồng bộ, kiểm tra bất đồng bộ giả lập, chọn ngày/giờ, quản lý focus, trạng thái submitting và cảnh báo unsaved changes. Form chỉ tạo `TaskDraft`; repository/use case chịu trách nhiệm lưu.

Bàn giao:

- `TaskFormPage` create/edit dùng chung;
- `TaskDraft` có kiểu và mapper từ field;
- validator thuần có unit test;
- date/time picker và priority control;
- submit async chống bấm lặp, hiển thị lỗi phù hợp;
- keyboard/focus/accessibility, unsaved changes;
- widget tests cho happy path và mọi lỗi chính.

## 2. Mục tiêu và quality gate

Sau lab, người học phải dùng `Form`, `GlobalKey<FormState>`, `TextFormField`, controller/focus node và autovalidate; phân biệt field validation, cross-field validation và server validation; quản lý vòng đời controller; hiểu vì sao `validate()` không lưu dữ liệu; xử lý async submit an toàn; và test thao tác nhập form.

Quality gate:

- một form key ổn định, không tạo trong `build`;
- controller/focus node được dispose;
- validation có thông điệp cụ thể, không chỉ “Invalid”;
- create/edit prefill đúng;
- không double-submit;
- keyboard không che thao tác cuối, Enter/Next hợp lý;
- user sửa field sau lỗi server thì lỗi được cập nhật hợp lý;
- analyzer/tests xanh và không `setState after dispose`.

## 3. Hợp đồng dữ liệu và state diagram

```dart
enum TaskPriority { low, medium, high }

@immutable
class TaskDraft {
  const TaskDraft({
    required this.title,
    required this.description,
    required this.courseCode,
    required this.dueAt,
    required this.priority,
  });

  final String title;
  final String description;
  final String courseCode;
  final DateTime dueAt;
  final TaskPriority priority;
}
```

State diagram submit:

```text
editing --submit--> validating --invalid--> editing(errors)
                         └──valid--> submitting
                                      ├──success--> done
                                      └──failure--> editing(server error)
```

Source state gồm controller text, `_dueAt`, `_priority`, `_isSubmitting`, `_serverError` và snapshot ban đầu để phát hiện dirty. Không lưu cả text controller và biến title riêng nếu không cần; hai nguồn dễ lệch.

## 4. Checkpoint 1 — Dựng Form và quản lý controller

Trong `State`:

```dart
final _formKey = GlobalKey<FormState>();
late final TextEditingController _titleController;
late final TextEditingController _descriptionController;
late final TextEditingController _courseController;
final _titleFocus = FocusNode();
final _descriptionFocus = FocusNode();
final _courseFocus = FocusNode();
```

Khởi tạo trong `initState` từ `initialDraft` hoặc chuỗi rỗng. Dispose tất cả controller/focus node trước `super.dispose`. Nếu parent thay `initialDraft` khi cùng state còn sống, xác định policy; lab mặc định page mới cho mỗi task, không tự overwrite input đang sửa.

Body dùng `SafeArea` và `SingleChildScrollView` với padding có tính keyboard inset. `Scaffold.resizeToAvoidBottomInset` mặc định thường đủ; kiểm tra trên thiết bị nhỏ.

Điểm dừng: mở create rỗng, edit prefilled; đóng/mở nhiều lần không warning/leak; form key không đổi qua rebuild.

## 5. Checkpoint 2 — Validator thuần và autovalidate

Tách helper:

```dart
String? validateTitle(String? value) {
  final text = value?.trim() ?? '';
  if (text.isEmpty) return 'Hãy nhập tiêu đề công việc.';
  if (text.length < 3) return 'Tiêu đề cần ít nhất 3 ký tự.';
  if (text.length > 100) return 'Tiêu đề tối đa 100 ký tự.';
  return null;
}
```

Course code có pattern ví dụ `ABC123`; description tùy chọn nhưng tối đa 500. Unit test boundary: null, whitespace, 2/3/100/101 ký tự; mã hoa/thường theo contract. Tránh regex quá phức tạp không giải thích được.

Ban đầu `AutovalidateMode.disabled`; sau lần submit thất bại, chuyển `onUserInteraction` để phản hồi mà không phủ lỗi khi user vừa mở form. Validator không gọi API hoặc setState; nó phải nhanh và thuần.

Điểm dừng: mỗi lỗi trỏ đúng field; sửa hợp lệ làm lỗi biến mất; text được trim khi tạo draft, không tự ý đổi text đang gõ giữa chừng.

## 6. Checkpoint 3 — Focus, keyboard và accessibility

Thiết lập `textInputAction`: title/course là `next`, description multiline dùng newline hoặc done theo thiết kế. `onFieldSubmitted` chuyển focus:

```dart
onFieldSubmitted: (_) => _descriptionFocus.requestFocus(),
```

Label dùng `InputDecoration(labelText:, hintText:, helperText:)`; không dùng hint như label duy nhất vì biến mất khi nhập. Field bắt buộc có dấu/semantic rõ. Course code có capitalization phù hợp nhưng validator vẫn normalize theo contract.

Khi validate lỗi, `Form` thường đưa semantics error; có thể focus field đầu sai bằng logic có chủ ý. Khi submit, `FocusScope.of(context).unfocus()` để đóng keyboard, nhưng đừng làm người dùng mất context trước khi thấy lỗi.

Widget test dùng `tester.enterText`, `testTextInput.receiveAction(TextInputAction.next)` và kiểm tra focus chuyển. Test text scale lớn/màn hình nhỏ cuộn tới nút lưu.

Điểm dừng: hoàn thành form chỉ bằng bàn phím; label/error được screen reader đọc; touch targets đủ lớn.

## 7. Checkpoint 4 — Chọn ngày giờ và cross-field validation

Hiển thị field read-only hoặc `ListTile` mở `showDatePicker`, sau đó `showTimePicker`. Tiêm `DateTime Function() clock` hoặc `now` để test. Initial date không trước `firstDate`.

Sau chọn:

```dart
final selected = DateTime(
  date.year,
  date.month,
  date.day,
  time.hour,
  time.minute,
);
setState(() {
  _dueAt = selected;
  _dueError = null;
});
```

Cross-field rule: dueAt phải sau `clock()` ít nhất 15 phút. Không nhét vào validator TextFormField không sở hữu date; validate trong `_validateWholeForm` và hiển thị error gần control ngày giờ.

Xử lý user cancel picker: giữ giá trị cũ, không set dirty nếu không đổi. Test create chưa chọn date; date quá khứ; edit có due cũ đã qua—quyết định cho phép giữ hay bắt sửa và ghi rõ. Lab yêu cầu edit phải chọn tương lai khi submit.

Điểm dừng: ngày hiển thị theo locale nhưng model giữ DateTime; không parse DateTime ngược từ text giao diện.

## 8. Checkpoint 5 — Priority và dirty state

Dùng `SegmentedButton<TaskPriority>`, radio hoặc dropdown. Chỉ một priority được chọn; mặc định medium ở create, giá trị cũ ở edit.

Dirty state không chỉ so title. Tạo getter so các giá trị normalized hiện tại với initial snapshot:

```dart
bool get _isDirty =>
    _titleController.text.trim() != _initial.title ||
    _descriptionController.text.trim() != _initial.description ||
    _courseController.text.trim().toUpperCase() != _initial.courseCode ||
    _dueAt != _initial.dueAt ||
    _priority != _initial.priority;
```

Với create, initial snapshot là default form. Controller listener có thể setState để enable/dirty indicator; nhớ add trong init và controller dispose sẽ dọn listener của nó. Tránh rebuild từng keystroke nếu không cần.

Điểm dừng: thay rồi đổi về giá trị ban đầu → không dirty; cancel picker → không dirty.

## 9. Checkpoint 6 — Submit async và lỗi server giả lập

Page nhận callback:

```dart
final Future<SubmitResult> Function(TaskDraft draft) onSubmit;
```

Handler:

```dart
Future<void> _submit() async {
  if (_isSubmitting) return;
  final formValid = _formKey.currentState!.validate();
  final dueValid = _validateDueDate();
  if (!formValid || !dueValid) {
    setState(() => _autovalidateMode = AutovalidateMode.onUserInteraction);
    return;
  }

  setState(() {
    _isSubmitting = true;
    _serverError = null;
  });
  final result = await widget.onSubmit(_buildDraft());
  if (!mounted) return;
  setState(() => _isSubmitting = false);
  _handleResult(result);
}
```

Trong submitting, disable fields/nút hoặc ít nhất nút; hiển thị progress có semantics. Callback fake có thể trả success, duplicate title/course policy hoặc network failure. Field-specific server error nên gắn gần field; general error ở banner/SnackBar.

Không catch mọi exception rồi báo “invalid”; map lỗi có chủ ý. Nếu callback ném unexpected exception, đảm bảo `_isSubmitting` được reset bằng try/finally khi mounted, log ở tầng phù hợp.

Test bấm save hai lần khi completer chưa hoàn tất → callback call count một. Complete success → trả kết quả/pop theo contract. Complete failure → form giữ dữ liệu và hiển thị lỗi.

Điểm dừng: không double-submit; user không mất input khi server lỗi.

## 10. Checkpoint 7 — Cảnh báo rời màn hình khi chưa lưu

Dùng API back interception phù hợp Flutter version (`PopScope`). Khi `_isDirty && !_saved`, yêu cầu xác nhận “Hủy thay đổi?”. Dialog có ở lại/rời đi. Không cản pop sau save thành công.

Back gesture hệ thống, app bar back và cancel button phải đi cùng policy. Tránh gọi pop đệ quy trong callback; dùng pattern chính thức của version đang dùng và test.

Nếu submit đang chạy, policy: disable back hoặc hỏi; lab chọn chặn và hiển thị “Đang lưu…”. Ghi rõ để tránh request hoàn tất trên page đã đóng.

Test clean form pop ngay; dirty form hiện dialog; chọn ở lại giữ text; chọn rời đóng page; sau success không dialog.

Điểm dừng: mọi đường rời form áp dụng cùng unsaved policy.

## 11. Ma trận kiểm thử bắt buộc

| Mã | Tình huống | Mong đợi |
|---|---|---|
| T01 | create | field rỗng/default đúng |
| T02 | edit | prefill toàn bộ đúng |
| T03 | title null/trắng/2/3/100/101 | đúng boundary message |
| T04 | course sai/đúng pattern | đúng validation |
| T05 | description >500 | lỗi |
| T06 | chưa chọn/quá khứ | due error |
| T07 | cancel picker | giữ giá trị, không dirty thêm |
| T08 | keyboard next | focus đúng field |
| T09 | submit valid | draft normalized đúng |
| T10 | double tap submit | callback một lần |
| T11 | server field error | hiện gần field, giữ input |
| T12 | general failure | banner/SnackBar, retry được |
| T13 | future xong sau dispose | không setState error |
| T14 | dirty back | dialog stay/leave đúng |
| T15 | text scale/320px | cuộn, không overflow |

Unit test validators riêng; widget test integration form. Dùng completer cho submit, clock cố định cho due date. Không dựa `DateTime.now()` thật.

## 12. Lỗi thường gặp và cách chẩn đoán

**GlobalKey tạo trong build:** state form reset/lẫn. Giữ field trong State.

**Quên dispose controller:** leak/listener sống. Liệt kê ownership và dispose tất cả.

**Validator async:** Form validator cần sync. Server validation ở submit hoặc debounce riêng.

**Gọi save mà không validate:** `FormState.save` không tự validate. Gọi validate trước; lab dùng controller nên không bắt buộc save.

**Nút bị keyboard che:** thiếu scroll/insets. Test viewport nhỏ với keyboard mở.

**Double submit:** không guard `_isSubmitting`. Disable và guard trong handler.

**Lỗi server không mất khi sửa:** clear field-specific error khi field thay đổi hoặc submit lại.

**setState after dispose:** async complete muộn. Check mounted và cân nhắc cancellation.

**Date timezone sai:** trộn UTC/local. Form chọn local time; quy định chuyển UTC ở repository/API boundary nếu cần.

Nhật ký ít nhất bốn lỗi gồm một validation, một keyboard/layout và một async lifecycle.

## 13. Thử thách mở rộng

Chọn tối thiểu hai:

1. autosave draft có debounce và timer cleanup;
2. course autocomplete async chống response cũ;
3. recurrence rule với cross-field validation;
4. attachment picker và size/type validation;
5. localized validators/messages;
6. form restoration sau process death;
7. accessibility test/focus first error;
8. tách form controller/view-model và so sánh.

Mỗi mở rộng cần test race/boundary, không chỉ screenshot.

## 14. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Create/edit và controller lifecycle | 10 |
| Validator field + boundary tests | 15 |
| Date/time + cross-field validation | 15 |
| Focus/keyboard/accessibility/layout | 10 |
| Draft normalized và priority/dirty state | 10 |
| Async submit, double-click, error mapping | 20 |
| Unsaved changes/back policy | 10 |
| Widget tests/analyzer/README | 5 |
| Hai mở rộng | 5 |
| **Tổng** | **100** |

Điểm liệt: mất input khi submit lỗi; double-submit; controller không dispose; hoặc validation chỉ tồn tại ở UI text mà callback nhận dữ liệu sai.

## 15. Gợi ý đáp án, bảo vệ và nộp bài

Controller hoặc `onSaved` đều có thể dùng; controller phù hợp prefill/dirty và truy cập submit, nhưng phải quản lý lifecycle. Form có thể trả `TaskDraft` qua Navigator ở Bài 13 hoặc gọi use case callback; lab ưu tiên callback để test. Package form-state không cần thiết.

Câu hỏi bảo vệ:

1. `validate`, `save` và controller khác vai trò ra sao?
2. Vì sao validator không nên gọi API?
3. State nào ngăn double-submit?
4. Dirty được tính từ những field nào?
5. `mounted` giải quyết và không giải quyết điều gì?

Nộp source/test, state diagram, ảnh create/edit/error, README và nhật ký. README ghi normalization, date/timezone, submit/back policy.

Checklist:

- [ ] Form key/controller/focus có lifecycle đúng.
- [ ] Validators thuần có test mọi boundary.
- [ ] Due date cross-field dùng clock cố định trong test.
- [ ] Focus/keyboard/scroll/text scale hoạt động.
- [ ] Draft trim/normalize đúng.
- [ ] Submit chỉ một lần, giữ input khi lỗi.
- [ ] Dirty back policy phủ mọi đường rời.
- [ ] Analyzer/tests xanh; hai mở rộng có bằng chứng.

Lab hoàn thành khi form đáng tin cậy trong cả nhập sai, server chậm, bấm lặp và rời màn hình—không chỉ khi một lần nhập đúng tạo được task.
