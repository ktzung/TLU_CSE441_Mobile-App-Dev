# Bài 12 — Tương tác và Form trong Flutter: dữ liệu nhập đáng tin cậy

## 1. Câu chuyện mở đầu: happy path không phải form hoàn chỉnh

Minh tạo ba `TextField` và nút “Lưu”. Với dữ liệu đẹp, task được tạo. Nhưng người dùng nhập tiêu đề toàn khoảng trắng, mã môn sai, hạn nộp quá khứ rồi bấm Lưu hai lần khi mạng chậm. Keyboard che nút trên máy nhỏ; lỗi server làm mất toàn bộ input; rời trang vô tình bỏ thay đổi. Trong edit mode, controller không được dispose và giữ text của task trước.

Form là một state machine có nhiều boundary: text thô, validation field, cross-field policy, draft có kiểu, submit bất đồng bộ, server result và navigation/back. `Form`/`TextFormField` giúp gom validation nhưng không tự giải quyết ownership, lifecycle hay race. Một form tốt ngăn dữ liệu sai sớm, giữ input khi lỗi, hỗ trợ bàn phím/accessibility và cho người dùng biết đang xảy ra gì.

Bài này đi từ gesture/callback/focus tới FormState, controllers, validators, date picker, async submit, unsaved changes và tests.

## 2. Mục tiêu và bản đồ luồng

Sau bài, người học có thể:

- xử lý callback/gesture mà giữ semantics;
- phân biệt TextField và TextFormField;
- dùng `Form`, `GlobalKey<FormState>`, validator và autovalidate;
- quản TextEditingController/FocusNode lifecycle;
- thiết kế validation field, cross-field và server;
- chọn controller vs initialValue/onSaved;
- xử lý keyboard, focus traversal và text input actions;
- dùng date/time picker và timezone policy;
- submit async chống lặp, map lỗi và mounted safety;
- phát hiện dirty/unsaved changes;
- test validators và form interactions đầy đủ.

```text
Raw input
→ field validation
→ cross-field validation
→ normalized TaskDraft
→ async submit/use case
→ success | field failure | general failure
→ update UI/navigate, preserve input as needed
```

## 3. Callback và lựa chọn widget tương tác

Ưu tiên semantic controls:

- `FilledButton`, `TextButton`, `IconButton` cho actions;
- `Checkbox`, `Switch`, `Radio`, `SegmentedButton` cho selection;
- `InkWell` khi cần Material ripple trên custom surface;
- `GestureDetector` cho gesture thấp hơn/custom.

Đừng bọc mọi Container bằng GestureDetector và quên semantics/touch target/keyboard. Button có focus, semantics, disabled behavior. Disabled biểu đạt bằng `onPressed: null`, không callback rỗng.

```dart
FilledButton.icon(
  onPressed: isSubmitting ? null : submit,
  icon: isSubmitting
      ? const SizedBox.square(
          dimension: 18,
          child: CircularProgressIndicator(strokeWidth: 2),
        )
      : const Icon(Icons.save_outlined),
  label: Text(isSubmitting ? 'Đang lưu…' : 'Lưu'),
)
```

Callback không thực thi trong build; truyền tear-off/closure. Sai: `onPressed: submit()` gọi ngay.

## 4. Gesture arena ở mức trực giác

Nhiều recognizers có thể quan tâm cùng pointer: scroll vs horizontal swipe vs tap. Flutter gesture arena quyết định winner theo recognizer. Nested GestureDetectors không đảm bảo cả hai callbacks; hit testing/behavior ảnh hưởng vùng nhận.

Không dùng gesture custom nếu semantic control đủ. Với Dismissible trong ListView, horizontal drag và vertical scroll được recognizers phối hợp. Đặt `behavior: HitTestBehavior.opaque` khi custom empty area cần hit, nhưng thêm Semantics/focus action.

Test gesture bằng tap/drag thực, không gọi callback trực tiếp nếu muốn chứng minh hit target.

## 5. TextField và TextFormField

`TextField` là input độc lập; `TextFormField` tích hợp `FormField<String>` với validator/onSaved/error. Form nhiều field nên dùng TextFormField.

```dart
TextFormField(
  controller: _titleController,
  focusNode: _titleFocus,
  decoration: const InputDecoration(
    labelText: 'Tiêu đề',
    hintText: 'Ví dụ: Nộp báo cáo môn Flutter',
  ),
  textInputAction: TextInputAction.next,
  validator: validateTitle,
)
```

Label không chỉ hint; hint biến mất khi nhập. Helper/error text làm field cao thay đổi; layout không fixed height. KeyboardType/capitalization là gợi ý input, không validation/security.

Không dùng cả `controller` và `initialValue` trên TextFormField; controller text là initial. Chọn một pattern.

> [!TIP]
> **Deep Dive: Bàn phím ảo (Virtual Keyboard) và FocusNode**
> 
> Bàn phím ảo trên mobile là một cửa sổ độc lập (Window) vẽ đè lên ứng dụng của bạn. Khi bàn phím bật lên, hệ thống phải co rút Layout của bạn lại (ViewInsets).
> Việc quản lý khi nào bàn phím bật lên/ẩn đi được điều khiển qua `FocusNode`. 
> Mỗi `TextField` có một FocusNode. Khi Node này được "Request Focus", framework gọi hệ điều hành bung bàn phím. Khi ấn chỗ trống trên màn hình, bạn gọi `FocusScope.of(context).unfocus()` để rút Focus khỏi Node, tự động ẩn bàn phím. Đừng bao giờ quên `.dispose()` FocusNode nếu không muốn bị rò rỉ bộ nhớ.

## 6. Form và GlobalKey

```dart
final _formKey = GlobalKey<FormState>();

Form(
  key: _formKey,
  autovalidateMode: _autovalidateMode,
  child: Column(children: [...]),
)
```

GlobalKey cho truy `FormState` hiện tại:

```dart
final valid = _formKey.currentState!.validate();
```

Key phải tạo một lần trong State, không build; tạo lại làm FormState/field state reset. `validate()` gọi validators và rebuild error states; trả bool. `save()` gọi onSaved, không tự validate. `reset()` reset FormFields về initial; controller ngoài có thể cần reset text riêng tùy pattern.

> [!WARNING]
> **Deep Dive: GlobalKey - "Ma Thuật" Đắt Tiền**
> 
> Bình thường, Widget A không thể thọc tay sang Widget B để đọc dữ liệu nếu chúng ở 2 nhánh khác nhau của cây. `GlobalKey` hoạt động giống như một chiếc biển số định danh duy nhất trên toàn ứng dụng.
> Khi bạn gán `GlobalKey<FormState>` cho cái Form, bạn có thể đứng từ bất kỳ đâu, gọi cộc lốc `_formKey.currentState!.validate()` để kích hoạt logic bên trong Form.
> Tại sao lại gọi là "đắt tiền"? Việc gắn GlobalKey bắt Flutter phải lùng sục toàn bộ cây để đảm bảo khóa này là duy nhất, và nếu Widget di chuyển, nó kéo theo cả mảng State khổng lồ. Do đó, chỉ dùng GlobalKey cho Form hoặc các trường hợp cực kỳ đặc thù, tuyệt đối không lạm dụng nó để làm State Management.

GlobalKey là công cụ có chi phí/coupling; Form là use case chuẩn. Không dùng GlobalKey để điều khiển arbitrary children nếu callback/controller đủ.

## 7. Validator thuần và thông điệp hữu ích

```dart
String? validateTitle(String? raw) {
  final value = raw?.trim() ?? '';
  if (value.isEmpty) return 'Hãy nhập tiêu đề công việc.';
  if (value.length < 3) return 'Tiêu đề cần ít nhất 3 ký tự.';
  if (value.length > 100) return 'Tiêu đề tối đa 100 ký tự.';
  return null;
}
```

Contract validator: trả null khi hợp lệ, string khi lỗi. Pure, nhanh, không setState/API. Test null, whitespace và boundaries 2/3/100/101.

Thông điệp nói cách sửa, không “Invalid input”. Không tiết lộ rule bảo mật quá chi tiết ở auth. Localization để presentation resources, nhưng validation rule có thể domain/application.

Normalize khi tạo draft (trim, uppercase course) để không làm caret/text nhảy mỗi keystroke. Nếu auto-format cần `TextInputFormatter` và selection handling.

## 8. Autovalidate và trải nghiệm lỗi

Hiển thị lỗi tất cả ngay khi mở tạo cảm giác bị trách. Pattern:

```dart
AutovalidateMode _mode = AutovalidateMode.disabled;

void submit() {
  final valid = _formKey.currentState!.validate();
  if (!valid) {
    setState(() => _mode = AutovalidateMode.onUserInteraction);
    return;
  }
}
```

Sau attempt đầu, field revalidate khi user tương tác. `always` phù hợp một số edit/live data nhưng noisy. Validator chạy nhiều lần; giữ pure.

Focus field lỗi đầu tiên có thể cải thiện UX nhưng cần mapping FocusNodes/error order. Form mặc định semantics errors; kiểm tra screen reader. Đừng chỉ SnackBar “Form lỗi” mà không chỉ field.

## 9. Controller: quyền sở hữu và selection

```dart
late final TextEditingController _titleController;

@override
void initState() {
  super.initState();
  _titleController = TextEditingController(text: widget.initialTitle);
}

@override
void dispose() {
  _titleController.dispose();
  super.dispose();
}
```

Controller giữ text, selection, composing region và listeners. Ai tạo controller dispose. Nếu parent truyền controller, child không dispose trừ contract rõ.

Thay `controller.text` có thể reset selection/composing; nếu cần update cả value:

```dart
controller.value = controller.value.copyWith(
  text: normalized,
  selection: TextSelection.collapsed(offset: normalized.length),
  composing: TextRange.empty,
);
```

Không update controller trong build để sync props; gây cursor jump/loop. Xử lý didUpdateWidget theo contract và tránh overwrite user edits.

## 10. Controller hay `onSaved`/state variable

Controller phù hợp:

- đọc/đổi text imperative;
- prefill/edit;
- dirty comparison;
- selection/focus integration.

`onSaved` phù hợp form đơn giản:

```dart
String _title = '';
TextFormField(
  initialValue: initialTitle,
  validator: validateTitle,
  onSaved: (value) => _title = value!.trim(),
)
```

Sau validate, `_formKey.currentState!.save()`. Không mix hai sources. `onChanged` + variable cho reactive needs nhưng rebuild per keystroke; debounce/ValueNotifier khi cần.

Chọn một source cho field. Controller đã là source text; không duplicate `_titleText` trừ derived/normalized snapshot có lifecycle rõ.

## 11. FocusNode và keyboard traversal

```dart
final _titleFocus = FocusNode();
final _courseFocus = FocusNode();

TextFormField(
  focusNode: _titleFocus,
  textInputAction: TextInputAction.next,
  onFieldSubmitted: (_) => _courseFocus.requestFocus(),
)
```

FocusNode tạo/dispose trong State. `FocusScope.of(context).nextFocus()` dùng traversal order; explicit focus hữu ích form custom. Field cuối `done` gọi submit/unfocus tùy multiline.

Description multiline: `keyboardType: TextInputType.multiline`, `textInputAction: newline`; không hijack Enter nếu user cần newline. Desktop/web cần Tab traversal; tree order/FocusTraversalGroup.

Keyboard mở tạo viewInsets; page scroll và `Scrollable.ensureVisible`/framework behavior giúp field lỗi thấy. Test screen nhỏ.

## 12. InputFormatters và giới hạn nhập

```dart
inputFormatters: [
  LengthLimitingTextInputFormatter(100),
  FilteringTextInputFormatter.allow(RegExp('[A-Za-z0-9]')),
],
```

Formatter biến đổi keystrokes và phải tôn trọng composing text/IME. Regex ASCII có thể loại tiếng Việt ngoài ý muốn. Không dùng deny regex phức tạp cho security; server/domain vẫn validate. Formatter cải thiện UX, không là nguồn validation duy nhất.

Mã môn uppercase formatter custom phải xử lý selection/composing; đôi khi normalize khi submit an toàn hơn. Hiển thị counter `maxLength` phù hợp.

## 13. Field validation, cross-field và server validation

Ba tầng:

1. Field: title length, format course.
2. Cross-field: end > start, due > now, password confirmation.
3. Server/application: id/title duplicate, permission, remote rules.

Cross-field không nên gắn tùy tiện vào một validator nếu cần state khác và error thuộc nhóm. Handler `_validateWholeForm` kết hợp Form validity + due error.

Server validation async không đặt trong synchronous validator. Submit typed draft, map failure về field/general error. Clear field server error khi relevant input thay hoặc submit lại, nhưng không xóa error khác vô cớ.

Client validation không thay server validation; dữ liệu có thể bị bypass/race.

## 14. Date và time picker

```dart
final date = await showDatePicker(
  context: context,
  initialDate: _dueAt ?? clock(),
  firstDate: clock(),
  lastDate: clock().add(const Duration(days: 365 * 5)),
);
if (date == null || !context.mounted) return;

final time = await showTimePicker(
  context: context,
  initialTime: TimeOfDay.fromDateTime(_dueAt ?? clock()),
);
if (time == null || !context.mounted) return;
```

Ghép local DateTime rồi validate. Picker cancel giữ state cũ/không dirty. Clock gọi nhiều lần sát midnight có thể không nhất quán; lấy một `now` snapshot/inject clock.

Timezone policy: UI chọn local; domain có thể giữ instant UTC hoặc local deadline semantics tùy nghiệp vụ. Chuyển tại boundary và test DST/timezone nếu quan trọng. Không parse ngược từ localized display string; giữ DateTime state.

## 15. Selection controls

Priority có thể `SegmentedButton<TaskPriority>`, DropdownMenu/DropdownButtonFormField, Radio. Chọn theo số options/space. Dùng enum có kiểu, không string tự do.

```dart
SegmentedButton<TaskPriority>(
  segments: const [
    ButtonSegment(value: TaskPriority.low, label: Text('Thấp')),
    ButtonSegment(value: TaskPriority.medium, label: Text('Vừa')),
    ButtonSegment(value: TaskPriority.high, label: Text('Cao')),
  ],
  selected: {_priority},
  onSelectionChanged: (values) {
    setState(() => _priority = values.single);
  },
)
```

Text scale/phone nhỏ có thể overflow; dropdown/Wrap/adaptive alternative. State label không chỉ màu. FormField wrapper nếu cần validation/error integration.

## 16. Tạo draft có kiểu

Sau validation:

```dart
TaskDraft _buildDraft() => TaskDraft(
  title: _titleController.text.trim(),
  description: _descriptionController.text.trim(),
  courseCode: _courseController.text.trim().toUpperCase(),
  dueAt: _dueAt!,
  priority: _priority,
);
```

Không truyền controllers/BuildContext xuống domain. Draft là value snapshot tại submit. Domain/use case tiếp tục validate invariant—UI validation không phải trust boundary cuối.

Input–processing–output:

- Input: raw text/selection/date.
- Processing: synchronous validators + cross-field.
- Normalize: trim/case/time policy.
- Construct: TaskDraft typed.
- Output: callback/use case receives valid-shaped draft.

Nếu construction có thể throw, map validation lỗi trước hoặc catch typed domain validation và hiển thị đúng.

## 17. Async submit và double-click guard

```dart
Future<void> _submit() async {
  if (_isSubmitting) return;
  final fieldValid = _formKey.currentState!.validate();
  final wholeValid = _validateDueAt();
  if (!fieldValid || !wholeValid) {
    setState(() => _mode = AutovalidateMode.onUserInteraction);
    return;
  }

  setState(() {
    _isSubmitting = true;
    _generalError = null;
  });
  try {
    final result = await widget.onSubmit(_buildDraft());
    if (!mounted) return;
    _handleResult(result);
  } finally {
    if (mounted) setState(() => _isSubmitting = false);
  }
}
```

Handle unexpected exception có catch/report; finally không làm mất result navigation. Nếu success pop page, setState after pop có thể không cần/unsafe—structure handler carefully.

Disable button + guard handler. A malicious/programmatic call vẫn được guard. Idempotency server là lớp khác cho requests retry/double network.

## 18. Typed submit result và error mapping

```dart
sealed class SubmitTaskResult { const SubmitTaskResult(); }
final class SubmitTaskSuccess extends SubmitTaskResult { ... }
final class SubmitTaskDuplicate extends SubmitTaskResult {
  const SubmitTaskDuplicate(this.field);
  final TaskField field;
}
final class SubmitTaskFailure extends SubmitTaskResult {
  const SubmitTaskFailure(this.message);
  final String message;
}
```

Field duplicate gắn `errorText`/state gần field; general network ở banner/SnackBar và retry. Giữ input. Không hiện raw exception/stack/HTTP body.

Khi field thay, clear server error của field đó. Nếu error cần await debounce check, generation token để response cũ không gắn vào text mới. Async field validation không được spam API mỗi key.

## 19. Dirty state và unsaved changes

Dirty = normalized current values khác initial snapshot, không chỉ “đã từng gõ”. User đổi rồi đổi lại → clean. Compare tất cả fields/date/priority.

Back interception dùng `PopScope` API hiện hành. Nếu dirty, confirm:

- Stay: giữ form/focus/input;
- Discard: pop null;
- Save: optional, gọi submit và chỉ pop success.

Không pop đệ quy sai callback; Flutter predictive back APIs thay đổi, theo docs/analyzer version. App bar/system back/cancel button cùng policy.

Submitting back policy rõ: block/confirm/cancel request. `mounted` guard không ngăn server create sau user discard; cancellation/idempotency cần ở application/network.

## 20. Layout form và keyboard

```dart
SafeArea(
  child: Center(
    child: ConstrainedBox(
      constraints: const BoxConstraints(maxWidth: 640),
      child: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Form(...),
      ),
    ),
  ),
)
```

Không Column fixed height. Error messages làm field cao. Nút bottom fixed có thể bị keyboard che; Scaffold bottomNavigationBar + animated padding/viewInsets hoặc button trong scroll tùy UX. Test keyboard open trên 320×568 và landscape.

Group fields với headings, spacing; required indication; submit/error visible. Text scale 2.0, localization dài. Không dùng Row cho two fields trên phone nếu min widths không đủ; LayoutBuilder chuyển Column.

## 21. Accessibility và privacy

Label/error/helper rõ, không chỉ placeholder/color. Focus order logic. Screen reader announcement cho submitting/success/error có Semantics/live region phù hợp nhưng tránh spam. Touch target đủ. Password field dùng obscureText toggle có semantic label; không log input nhạy cảm/controller text.

Autofill hints giúp UX nhưng dữ liệu nhạy cảm policy. Dispose controller không phải secure erasure guarantee. Clipboard/paste policy cân nhắc, không chặn password manager tùy tiện.

Error summary có link/focus field nếu form dài. Test semantics tree hoặc manual screen reader.

## 22. Lỗi thường gặp và cách đọc

**Controller + initialValue assertion:** TextFormField không nhận cả hai. Chọn pattern.

**A TextEditingController was used after being disposed:** async/listener/ownership sai. Cancel callback và xác định owner.

**setState after dispose:** submit/picker/validator async muộn. mounted/cancel/generation.

**GlobalKey duplicate/reset:** key tạo build hoặc reuse hai forms. Field State giữ key một instance.

**Validator không hiện:** field không trong Form/key sai hoặc không gọi validate. Kiểm tree/currentState.

**Double submit:** handler không guard, button chưa disable. State machine/call-count test.

**Keyboard overflow:** page không scroll/resize/insets. Stress test thật.

**Cursor nhảy:** controller.text set trong build/listener recursive. Không sync imperative mỗi rebuild; preserve selection.

**Server error gắn field cũ:** async race. Capture normalized value/request id và discard stale.

## 23. Kiểm thử validator và widget form

Unit tests pure validator nhanh, exhaustive boundaries. Widget tests:

```dart
await tester.enterText(find.byKey(const Key('title-field')), '  Báo cáo  ');
await tester.tap(find.text('Lưu'));
await tester.pump();
expect(submitted.title, 'Báo cáo');
```

Test invalid messages, focus next, picker cancel/select với clock/finder, priority, create/edit prefill, double tap using Completer, server field/general failure, dispose before completion, dirty back dialog, text scale/keyboard viewport.

Không gọi private submit trực tiếp; thao tác như user. Pump có chủ ý; progress animation có thể khiến pumpAndSettle không kết thúc. Fake callback records drafts/calls.

## 24. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. Form state machine editing→validating→submitting→success/failure.
2. Validation layers field/cross-field/server.
3. Controller/Focus ownership lifecycle timeline.
4. Keyboard insets + scroll/max width layout.
5. Async field race: query A/B và stale discard.

Câu hỏi:

1. TextField vs TextFormField? Form integration/validator/onSaved.
2. validate có save không? Không; separate operations.
3. GlobalKey tạo ở đâu? State, một lần; không build.
4. Validator async được không? Form validator sync; async ở submit/debounced controller.
5. Controller và initialValue cùng dùng? Không.
6. Ai dispose controller? Owner/tạo nó.
7. Vì sao server vẫn validate? Client bypass/race/untrusted.
8. Double submit ngăn thế nào? `_isSubmitting` guard + disable + server idempotency khi cần.
9. Dirty có nghĩa từng gõ? Nên là current normalized khác initial.
10. Mounted có hủy submit? Không; chỉ guard UI mutation.

## 25. Bài tập bốn mức và kết nối Lab 12

### Mức 1 — Nhận biết

Phân loại 20 rules thành field/cross/server; dự đoán lifecycle/controller errors; chọn control phù hợp.

### Mức 2 — Vận dụng

Xây registration form 4 fields, pure validators, focus order, password confirmation, submit fake và tests boundaries.

### Mức 3 — Phân tích

Chẩn đoán form mất input/double submit/cursor jump/async stale errors. Vẽ state machine và refactor typed draft/result.

### Mức 4 — Sáng tạo

Thiết kế multi-step task form autosave draft, async course search, attachments, restoration và accessibility. Nêu persistence/race/back policy và 20 tests.

### Kết nối Lab 12

Lab 12 xây form create/edit hoàn chỉnh với validators, picker, priority, submit async và unsaved changes. Trước lab, lập bảng mỗi field: source, normalization, validator, focus action, server error và lifecycle resource. Mỗi submit path phải kết thúc state rõ và giữ input khi lỗi.
