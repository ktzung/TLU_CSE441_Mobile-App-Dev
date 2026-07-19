# Phiếu bắt buộc Bài 12 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 180 phút lý thuyết/demo, 30 phút validation design; Lab 12 khoảng 240 phút.
- Tiên quyết: Stateful lifecycle, callbacks, async/typed results, responsive/scroll layout.
- Công cụ: Flutter stable, Form/TextFormField, date/time pickers, `flutter_test`.
- Sản phẩm: Task form create/edit với validation, focus, async submit và dirty-back policy.
- Vị trí: biến UI đọc thành input đáng tin; form trở thành route ở Bài 13.
- Chuẩn đầu ra: tạo normalized TaskDraft; chống double submit; giữ input/focus/lifecycle qua failure.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** `FormState.validate()` tự gọi `onSaved`. **Sai.** Validate và save riêng.
2. **Lựa chọn:** Async duplicate-title check nên A synchronous validator, B submit/debounced controlled flow, C build, D formatter. **B.** Form validator cần nhanh/sync.
3. **Dự đoán:** Bấm Lưu hai lần khi `_isSubmitting` guard true sau lần đầu: callback count? **Một.** Handler lần hai return/disabled.
4. **Tìm lỗi:** TextFormField có controller và initialValue. **Assertion conflict**; dùng controller text hoặc initialValue/onSaved.
5. **Giải thích:** Vì sao dirty không chỉ là “đã gõ”? **User có thể đổi lại giá trị cũ; so normalized current với initial toàn fields.**
6. **Tình huống:** Server lỗi sau 2 giây, user còn trang. **Reset submitting, map field/general error và giữ input**; nếu page rời thì không setState, nhưng side effect policy vẫn cần.

## Checklist và kết nối

Đạt khi validators có boundary tests, keyboard/text scale dùng được, picker cancel không đổi state, submit một lần và dirty back nhất quán. Bài 13 đặt form vào stack, nhận typed result và xử lý back/deep link.
