# Phiếu bắt buộc Bài 15 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 195 phút lý thuyết/demo, 30 phút failure-matrix review; Lab 15 khoảng 270 phút.
- Tiên quyết: Future/race, architecture, UI states, JSON/persistence/cache và tests.
- Công cụ: Flutter/Dart stable, `http` API hiện hành, `http/testing.dart`, fake repository.
- Sản phẩm: Notices feature với injected client, typed failures, cache/state/retry và offline tests.
- Vị trí: tích hợp cuối khóa; kết nối local Student Life Companion với server và hoàn thiện sản phẩm.
- Chuẩn đầu ra: chứng minh status-before-parse, UTF-8, schema validation, race/retry/lifecycle/security.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Có HTTP response nghĩa request thành công nghiệp vụ. **Sai.** 4xx/5xx vẫn response; kiểm status/contract.
2. **Lựa chọn:** 500 body HTML nên A jsonDecode trước, B status failure trước, C cast Map, D retry vô hạn. **B.** Giữ lỗi đúng tầng.
3. **Dự đoán:** Request A cũ hoàn tất sau B mới với generation guard; state cuối? **B**, A bị bỏ.
4. **Tìm lỗi:** gọi `fetch()` trong `build`. **Rebuild tạo requests lặp**; init/controller/stored Future.
5. **Giải thích:** Vì sao `bodyBytes`? **Decode UTF-8 chủ động theo API contract, bảo vệ tiếng Việt/charset header thiếu.**
6. **Tình huống:** POST tạo payment timeout. Có retry ngay? **Không mù**; cần idempotency key/server guarantee vì request đầu có thể đã tạo side effect.

## Checklist và kết thúc khóa

Đạt khi automated tests không Internet, URI/header/status/UTF8/model đều được kiểm, retry phân loại/giới hạn, stale/race/lifecycle rõ và không rò secret. Sản phẩm cuối kết hợp model, architecture, widgets, form, navigation, persistence và network; bước tiếp là project mở rộng/đánh giá tổng hợp, không một API mới bắt buộc.
