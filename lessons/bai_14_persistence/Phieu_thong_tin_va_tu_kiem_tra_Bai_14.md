# Phiếu bắt buộc Bài 14 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 180 phút lý thuyết/demo, 30 phút schema review; Lab 14 khoảng 240 phút.
- Tiên quyết: JSON/model, repository architecture, async state/lifecycle, navigation feature data.
- Công cụ: Flutter/Dart stable, `shared_preferences` API hiện hành, fake store, `flutter_test`.
- Sản phẩm: versioned task payload, mapper/migration/repository, startup/recovery và write queue.
- Vị trí: đưa app từ memory sang durable local data; cache/repository tái dùng ở Networking Bài 15.
- Chuẩn đầu ra: round-trip/invalid/migration/restart/write-race tests và security rationale.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Base64 là encryption phù hợp token. **Sai.** Encoding không bảo mật; dùng secure storage/threat model.
2. **Lựa chọn:** App v1 gặp schemaVersion 99 nên A reset, B overwrite empty, C protect/unsupported/update, D cast. **C.** App cũ không hiểu data mới.
3. **Dự đoán:** Save B mới xong trước Save A cũ, không queue; final có thể? **State A cũ**, do completion order.
4. **Tìm lỗi:** `catch (_) { return []; }`. **Che corruption/storage failure thành empty**, có thể gây mất dữ liệu khi ghi tiếp.
5. **Giải thích:** Vì sao enum index không bền? **Reorder enum đổi ý nghĩa durable value.**
6. **Tình huống:** user đóng app khi debounce chưa flush. **Không có durability guarantee**; save sớm/queue/database/lifecycle policy, không dựa duy nhất close callback.

## Checklist và kết nối

Đạt khi mapper validate từng field, future version không overwrite, corruption có recovery, writes ordered và controller mới load state cuối. Bài 15 thêm remote source, HTTP failures và stale-cache policy.
