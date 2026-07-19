# Đặc tả hình minh họa Bài 11

## Hình 11.1 — Stateful lifecycle

Timeline createState→initState→didChangeDependencies→build loops→didUpdateWidget→deactivate→dispose. Subscribe/init ở trên, swap subscription ở update, cancel/dispose cuối.

## Hình 11.2 — Key reconciliation

Hai panels before/after delete: không key State boxes dịch vị trí sai; ValueKey id giữ State đi theo task. Alt text nêu vị trí khác identity.

## Hình 11.3 — Source và derived

Tasks + Filter + Sort đi vào pure derive visible list; dấu cấm lưu `_filteredTasks` thứ hai. Events cập nhật source rồi derive lại.

## Hình 11.4 — Async vượt lifecycle

Future bắt đầu, page dispose, completion muộn; cancellation/generation/mounted guard nodes. Nhãn mounted không cancel work.

## Hình 11.5 — Delete/undo

Source index/id→remove→Snackbar; undo kiểm duplicate+clamp rồi insert. Visible sorted index bị gạch đỏ. Xuất SVG/PNG 1600×900, font ≥24 px.
