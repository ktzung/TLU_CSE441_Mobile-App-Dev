# BÀI 12 – CỬ CHỈ TƯƠNG TÁC VÀ FORM

## 1. Vấn đề và mục tiêu

2 giờ; cần widget/state. An lưu nhiệm vụ không tiêu đề và ngày quá khứ. Bạn sẽ dùng
callback, GestureDetector/InkWell, controller, Form/GlobalKey, validator, focus,
checkbox, RadioGroup, switch, dropdown, date picker, SnackBar/Dialog và dispose.

## 2. Luồng dữ liệu form

`người dùng gõ → controller/form field → validate → model → pop/save → phản hồi`.
Button dùng `onPressed`; InkWell có ripple trong Material; GestureDetector phù hợp
cử chỉ không cần hiệu ứng Material. Không đặt onTap lên vùng không có affordance.

```dart
final formKey = GlobalKey<FormState>();
TextFormField(
  controller: titleController,
  validator: (value) => (value?.trim().isEmpty ?? true)
      ? 'Hãy nhập tiêu đề.' : null,
);
if (formKey.currentState!.validate()) { /* tạo model */ }
```

Validator trả `null` khi hợp lệ, chuỗi khi sai. Autovalidate sau tương tác giảm tiếng
ồn. Controller là tài nguyên phải `dispose`. `initialValue` là API hiện hành của
DropdownButtonFormField. Nhóm radio dùng RadioGroup trên baseline.

## 3. Lỗi, UX và bài tập

Không dùng `GlobalKey` mới trong mỗi build; không gọi `currentState!` trước khi Form
gắn cây; trim chuỗi; lỗi đặt gần trường và giữ dữ liệu người dùng. Dialog cho quyết
định chặn; SnackBar cho phản hồi ngắn không chặn. Bài tập: tiêu đề ≥3 ký tự, ngày
không quá khứ, focus sang ghi chú, xác nhận hủy khi đã sửa.

## 4. Kết nối và hình

Form tạo `TaskItem`, nhưng cần màn hình riêng và trả kết quả về danh sách. Bài 13
dùng navigation stack. Hình: state machine pristine→editing→invalid/valid→submitted.
