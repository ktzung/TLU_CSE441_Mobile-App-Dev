# Phiếu bắt buộc Bài 07 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 180 phút lý thuyết, 30 phút timeline exercises; Lab 07 khoảng 210 phút.
- Tiên quyết: functions, exceptions, generic collections, abstraction và tests.
- Công cụ: Dart SDK 3.x, package `test`, Completer/StreamController.
- Sản phẩm: WeatherGateway/service, concurrent dashboard record, load states, live stream và retry.
- Vị trí: đưa thời gian/lỗi/lifecycle vào data flow; chuẩn bị architecture Bài 08 và networking Bài 15.
- Chuẩn đầu ra: vẽ timeline, chứng minh concurrency/race/cancel bằng deterministic tests.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** đánh dấu hàm `async` làm CPU loop chạy song song. **Sai.** Async hỗ trợ suspension/concurrency; CPU parallelism cần isolate.
2. **Lựa chọn:** Hai I/O độc lập nên A await A rồi tạo B, B tạo cả hai rồi await, C sleep, D microtask loop. **B.** Cả hai bắt đầu trước điểm chờ.
3. **Dự đoán:** print A; schedule Future; print B. Thứ tự synchronous? **A, B**, rồi callback theo queue contract.
4. **Tìm lỗi:** `try { gateway.fetch(); } catch ...` không bắt lỗi Future muộn. **Thiếu await/return chain trong try.**
5. **Giải thích:** Timeout có hủy request? **Không nhất thiết; wrapper complete error, underlying work có thể tiếp tục.**
6. **Tình huống:** search A xong sau B. **Dùng generation/latest policy hoặc cancellation**; test bằng two Completers complete ngược.

## Checklist và kết nối

Đạt khi mọi Future/error được await/handled, independent calls chạy cùng lúc, stream có data/error/done/cancel tests và ownership table. Khi app có nhiều domain/data/presentation concerns, cần đặt các async responsibilities vào ranh giới—Bài 08.
