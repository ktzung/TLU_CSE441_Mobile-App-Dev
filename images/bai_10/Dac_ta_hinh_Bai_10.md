# Đặc tả hình minh họa Bài 10

## Hình 10.1 — Ba dashboard

Compact/medium/expanded wireframes cùng màu component identity để cho thấy chỉ composition đổi. NavigationBar→Rail và panels 1→2 cột.

## Hình 10.2 — Tính breakpoint

Phương trình padding + card minimum widths + gaps = required width, minh họa tại 320/600. Alt text nêu breakpoint từ content.

## Hình 10.3 — Một scroll owner

Sai: ScrollView→Column→ListView unbounded; đúng: CustomScrollView với SliverHeader/Grid/List. Đánh dấu lazy viewport.

## Hình 10.4 — Viewport lazy

Visible items, cache extent và unbuilt items; mũi tên scroll tạo/dispose elements. Không mô tả ListView “giữ toàn bộ”.

## Hình 10.5 — State qua breakpoint

Selected tab/controller ở parent chung, compact/expanded branches nhận state; branch-local state reset được gạch đỏ. Xuất SVG/PNG, font ≥24 px, alt text đầy đủ.
