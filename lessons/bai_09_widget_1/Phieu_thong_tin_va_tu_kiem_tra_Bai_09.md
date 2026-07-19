# Phiếu bắt buộc Bài 09 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 180 phút lý thuyết/demo, 30 phút constraint exercises; Lab 09 khoảng 210 phút.
- Tiên quyết: Dart classes, architecture roles, callbacks và tests.
- Công cụ: Flutter stable 3.x, IDE Flutter extension, Widget Inspector, `flutter_test`.
- Sản phẩm: profile page componentized, themed, scrollable và accessible.
- Vị trí: phần 1 của chuỗi widgets; chuẩn bị responsive/slivers Bài 10 và state Bài 11.
- Chuẩn đầu ra: giải thích Widget–Element–RenderObject, truy constraint path và test 320px/text scale.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** Widget là render object mutable trên màn hình. **Sai.** Widget là immutable configuration; RenderObject layout/paint.
2. **Lựa chọn:** Text dài trong Row nên thường A width 500, B Expanded/Flexible, C ignore overflow, D UniqueKey. **B**, để nhận remaining bounded width/wrap.
3. **Dự đoán:** I/O đặt trong `build` khi theme đổi có thể chạy bao nhiêu lần? **Nhiều lần**; build không có guarantee một lần.
4. **Tìm lỗi:** `Expanded` đặt trực tiếp dưới Padding. **ParentDataWidget sai**; Expanded phải là child trực tiếp của Flex/Row/Column.
5. **Giải thích:** LayoutBuilder khác MediaQuery? **Local parent constraints vs window/environment.**
6. **Tình huống:** UI đẹp 390 nhưng overflow 320/text scale 2. **Không giảm scale**; flexible/wrap/scroll/content-driven sizes và test constraints.

## Checklist và kết nối

Đạt khi không side effect build, profile data một nguồn, theme/semantics đúng, 320/text 2.0 không overflow và constraint error được giải thích. Bài 10 mở rộng từ một column thành dashboard nhiều breakpoint/scroll regions.
