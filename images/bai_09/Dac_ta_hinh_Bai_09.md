# Đặc tả hình minh họa Bài 09

## Hình 09.1 — Ba cây Flutter

Widget tree configuration ở trái, Element/State identity giữa, RenderObject layout/paint phải; arrows update/match. Một widget config mới vẫn nối Element cũ theo type/key.

## Hình 09.2 — Constraints protocol

Parent box gửi min/max xuống child; child trả chosen size lên; parent đặt tọa độ. Có ví dụ width 0..320, child chọn 180.

## Hình 09.3 — Row overflow

Before icon+long text vượt khung có sọc; after Expanded cấp remaining width và text wrap. Nhãn main/cross axes.

## Hình 09.4 — Context lookup

Context node tra ancestor Theme/Navigator/Scaffold; context trên provider không thấy descendant. Builder tạo context đúng vị trí.

## Hình 09.5 — Profile tree

Scaffold→SafeArea→Center→ConstrainedBox→Scroll→Column→Header/Stats/Info. Ghi vai trò từng layout, không chỉ tên.

Xuất SVG+PNG 1600×900; font ≥24 px; alt text mô tả constraints/identity không phụ thuộc màu.
