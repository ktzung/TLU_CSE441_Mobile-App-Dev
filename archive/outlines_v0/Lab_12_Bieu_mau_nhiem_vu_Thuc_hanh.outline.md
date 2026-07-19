# LAB 12 – XÂY BIỂU MẪU NHIỆM VỤ

## Sản phẩm

Form thêm/sửa Task gồm tiêu đề, ghi chú, trạng thái, ưu tiên/dropdown và ngày; báo
lỗi gần field, không mất dữ liệu sai, trả TaskItem khi hợp lệ.

## Các bước

1. StatefulWidget, Form và GlobalKey tạo một lần.
2. Controllers trong initState, dispose đầy đủ.
3. Validator tiêu đề rỗng/<3, ngày quá khứ; autovalidate onUserInteraction.
4. Thêm Switch, RadioGroup/DropdownButtonFormField `initialValue`, date picker.
5. Submit: validate→trim→model→pop; SnackBar ở màn hình nhận.
6. Confirm dialog khi hủy form đã dirty; widget tests.

Checkpoint: input sai ở lại form; input đúng trả đúng model. Lỗi cố ý: quên dispose
controller; dùng debug/test để thảo luận rò tài nguyên.

## Mở rộng

Focus traversal, keyboard action, async uniqueness fake, draft, accessibility. Nộp
validation matrix, source/test, ảnh trạng thái pristine/invalid/valid.
