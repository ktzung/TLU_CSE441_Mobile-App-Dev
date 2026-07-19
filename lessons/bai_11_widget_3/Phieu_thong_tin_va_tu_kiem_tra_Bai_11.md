# Phiếu bắt buộc Bài 11 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 180 phút lý thuyết/demo, 30 phút lifecycle review; Lab 11 khoảng 240 phút.
- Tiên quyết: widget/element basics, lazy lists, immutable Dart models và async.
- Công cụ: Flutter stable, `flutter_test`, Completer/StreamController khi test lifecycle.
- Sản phẩm: task list toggle/filter/sort/delete/undo với stable keys và cleanup.
- Vị trí: phần 3 widgets; chuẩn bị Form resources Bài 12 và navigation Bài 13.
- Chuẩn đầu ra: xác định owner/source/derived state; chứng minh identity/race/dispose bằng tests.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** StatefulWidget chứa mutable runtime state. **Sai.** Widget config immutable; State object gắn Element giữ mutation.
2. **Lựa chọn:** Key tốt cho task reorder là A index, B UniqueKey build, C ValueKey(task.id), D title. **C**, stable domain identity.
3. **Dự đoán:** Toggle pending task khi filter pending thì item? **Biến mất khỏi derived view**, source task vẫn tồn tại completed.
4. **Tìm lỗi:** `setState(() async { _tasks=await load(); })`. **Async callback sai**; await ngoài, lifecycle/race guard, rồi sync setState.
5. **Giải thích:** Mounted không làm gì? **Không cancel request/timer/side effect**, chỉ cho biết State còn trong tree để mutation/UI.
6. **Tình huống:** delete sorted visible index 0. **Không remove source index 0**; lấy stable id, tìm source index, lưu item/index cho undo.

## Checklist và kết nối

Đạt khi parent input không mutate, visible chỉ derive, keys/id đúng qua reorder, resources dispose và future muộn không lỗi. Bài 12 áp dụng cùng lifecycle cho controllers/focus và thêm validation/submit state machine.
