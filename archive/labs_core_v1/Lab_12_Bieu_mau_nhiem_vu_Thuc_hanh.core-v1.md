# LAB 12 – XÂY BIỂU MẪU THÊM VÀ SỬA NHIỆM VỤ

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Form gồm title, note, priority, due date, reminder/completed; title≥3, date không quá
khứ, lựa chọn hợp lệ; add/edit prefill; lỗi inline; submit một lần và trả TaskItem.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Project Bài 11; files task_form_screen/validators; model immutable. Lập validation
matrix và wireframe/focus order. Dùng API baseline (`initialValue`, RadioGroup theo
SDK); không lưu repository trong form.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – Form/GlobalKey/controller

Tạo key field, controllers init từ initialTask, dispose. TextFormField title/note.
Test add rỗng/edit prefill. Lỗi cố ý tạo controller trong build và quan sát mất text.

### Bước 2 – Validation

Pure validators title/date; trim; autovalidate onUserInteraction. Test rỗng/spaces/
2/3 chars. Điểm dừng: input sai ở form và giữ dữ liệu.

### Bước 3 – Controls

Priority bằng RadioGroup hoặc DropdownButtonFormField initialValue; Switch reminder,
Checkbox completed theo semantics. Test một lựa chọn và disabled nếu nghiệp vụ yêu cầu.

### Bước 4 – Date/focus

Date picker firstDate today, cancel null; mounted trước setState. Next/done FocusNode,
dispose. Hiển thị locale-friendly. Test cancel/valid/past validator.

### Bước 5 – Submit/model

Guard `_isSubmitting`; validate→trim→TaskItem giữ id edit/tạo id add→pop result.
Button disabled/loading. Test tap hai lần một result.

### Bước 6 – Dirty cancel/feedback

So initial/current; Dialog khi dirty, thoát thẳng pristine. Inline error field;
owner sẽ SnackBar sau result Bài 13. Test stay/discard.

### Bước 7 – Chất lượng

Keyboard, scroll khi mở bàn phím, text scale, semantics, format/analyze/widget tests.

## 4. KIỂM THỬ

Add/edit; rỗng/spaces/2/3 chars; date cancel/past/today/future; priority; switch;
double submit; dirty/pristine back; keyboard; text scale; controller dispose.

## 5. LỖI VÀ DEBUG

Key/controller build; controller+initialValue conflict; validator logic; date `!`;
setState after dispose; duplicate dropdown values; context Snackbar; overflow keyboard;
API deprecated. Ghi state pristine/editing/invalid/submitting/success.

## 6. BÀI TẬP MỞ RỘNG

Async unique fake; recurrence; character counter; draft; reusable FormField; time
picker; accessibility traversal; parameterized validator tests.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | sạch | matrix tests |
| Form/validation | 25 | invariant đúng | ca biên/UX tốt |
| Controls/date/focus | 20 | hoạt động | cancel/keyboard/accessibility |
| Add/edit/submit | 15 | model đúng | double submit/dirty đúng |
| Lifecycle/tổ chức | 10 | dispose/tách validator | injectable id/testability |
| Tài liệu/lỗi | 10 | matrix/nhật ký | state machine rõ |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Tham chiếu `task_form_screen.dart`; controls mở rộng có thể khác. Nộp source/tests,
validation matrix, ảnh invalid/valid/edit và analyzer. Tự trả lời: owner nào lưu,
validator trả gì, date cancel, controller dispose, double submit và dirty được xác định ra sao.
