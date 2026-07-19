# Phiếu bắt buộc Bài 13 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 180 phút lý thuyết/demo, 30 phút stack simulation; Lab 13 khoảng 240 phút.
- Tiên quyết: app shell/widgets, state ownership, form typed result và async context safety.
- Công cụ: Flutter Navigator/Router APIs theo SDK hiện hành, `flutter_test`, fake repository.
- Sản phẩm: shell nhiều màn hình, list/detail/create/edit/delete, not-found và deep links.
- Vị trí: ghép các features thành ứng dụng; persistence Bài 14 giúp data sống qua restart.
- Chuẩn đầu ra: vẽ route/stack/data graph; typed arguments/results; test back/cancel/error/cold deep link.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Bottom navigation nên `push` route mỗi lần tap. **Sai.** Top-level destination là selection/nested stack policy.
2. **Lựa chọn:** Sau delete Detail, nên A push List, B pop typed deleted result, C replace random, D global flag. **B**, để không giữ invalid detail phía dưới.
3. **Dự đoán:** `await push<T>` nhận gì khi user back không result? **null** (`T?`).
4. **Tìm lỗi:** `settings.arguments as TaskArgs`. **Cast mù crash**; type-check và error route.
5. **Giải thích:** Vì sao id tốt cho deep link? **Serializable/reconstructable và query source hiện tại, không phụ thuộc object memory.**
6. **Tình huống:** cold link `/tasks/T1/edit`, back không nên thoát ngay. **Reconstruct shell/tasks + detail/edit hoặc policy parent tương đương.**

## Checklist và kết nối

Đạt khi tab không phình stack, unknown path/id khác nhau, saved data một source và mọi async context mounted. Sau navigation, dữ liệu vẫn mất khi app đóng—động lực cho Persistence Bài 14.
