# Đặc tả hình minh họa Bài 13

## Hình 13.1 — Stack timeline

Các cột list→detail→edit→pop result→detail→back list; mỗi frame ghi argument/result. Alt text đọc được thứ tự.

## Hình 13.2 — Tabs vs push

Sai: Dashboard→Tasks→Profile→Tasks stack; đúng: Shell selectedIndex với detail stack phía trên/nested. Màu đỏ/xanh kèm icons.

## Hình 13.3 — Data source qua routes

Repository trung tâm; List/Detail query by id, Form draft save về source, typed results trigger refresh. Dấu cấm ba copies.

## Hình 13.4 — Cold deep link

URL `/tasks/T01/edit` qua parser/validation tạo Shell(Tasks)+Detail+Edit; malformed→NotFound, missing id→TaskNotFound.

## Hình 13.5 — Nested navigator

Root shell và ba child stacks, arrows context nearest/root navigator. Xuất SVG/PNG 1600×900, font ≥24 px, alt text đầy đủ.
