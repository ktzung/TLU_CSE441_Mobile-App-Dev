# Phiếu bắt buộc Bài 10 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 180 phút lý thuyết/demo, 30 phút breakpoint exercise; Lab 10 khoảng 240 phút.
- Tiên quyết: widget tree, constraints, Flex, scroll và widget test từ Bài 09.
- Công cụ: Flutter stable 3.x, Inspector/DevTools, `flutter_test` với viewport tùy chỉnh.
- Sản phẩm: dashboard compact/medium/expanded, grid/panels/navigation và state variants.
- Vị trí: phần 2 widgets; chuẩn bị dynamic state/lifecycle Bài 11.
- Chuẩn đầu ra: suy breakpoint từ content; chọn một scroll owner; kiểm thử biên và text scale.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Breakpoint 600 luôn có nghĩa tablet. **Sai.** Nó là ngưỡng layout/content, window/pane không phải tên thiết bị.
2. **Lựa chọn:** Header+grid+list cùng scroll dài nên A nested ScrollViews, B CustomScrollView+slivers, C fixed height, D Stack. **B.** Một viewport giữ lazy behavior.
3. **Dự đoán:** Window 1200 nhưng component trong pane 420; LayoutBuilder thấy bao nhiêu? **Khoảng constraints pane 420**, không toàn window.
4. **Tìm lỗi:** GridView trong SingleChildScrollView không bounds và scroll cùng trục. **Viewport unbounded/nested owner**; dùng SliverGrid hoặc small non-scroll shrinkWrap có trade-off.
5. **Giải thích:** Vì sao không disable text scale? **Làm mất accessibility; phải wrap/chuyển layout/content-driven size.**
6. **Tình huống:** resize làm selected tab mất. **State owner nằm trong branch bị thay**; nâng lên shell/controller chung.

## Checklist và kết nối

Đạt khi test 599/600, 1023/1024, 320/text 2.0; không overflow; components dùng chung và scroll owner rõ. Bài 11 giải quyết state/identity khi danh sách dashboard bắt đầu toggle, filter, delete và async reload.
