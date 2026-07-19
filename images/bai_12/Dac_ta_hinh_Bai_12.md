# Đặc tả hình minh họa Bài 12

## Hình 12.1 — Form state machine

Editing→Validating; invalid về Editing(errors); valid→Submitting→Success hoặc Field/General Failure về Editing. Double-submit edge bị guard.

## Hình 12.2 — Ba lớp validation

Raw fields tại vòng trong, cross-field date/range ở vòng giữa, server/business uniqueness ở vòng ngoài; normalized TaskDraft đi qua các cổng.

## Hình 12.3 — Controller/focus lifecycle

initState create/prefill/listeners, use through builds, didUpdate policy, dispose controllers/focus/timer. Owner labels rõ.

## Hình 12.4 — Keyboard layout

Viewport trước/sau keyboard insets; scroll đưa field lỗi/nút vào vùng thấy, max-width form desktop. Không fixed height.

## Hình 12.5 — Async validation race

Input A request rồi input B; B response accepted, A stale discarded by value/generation. Xuất SVG/PNG, font ≥24 px, alt text độc lập màu.
