# Đặc tả hình minh họa Bài 08

## Hình 08.1 — Hướng phụ thuộc

Các layer Presentation→Application→Domain; Data implementation mũi tên vào Repository contract phía trong. Runtime data flow được vẽ nét đứt hai chiều để không nhầm import direction.

## Hình 08.2 — DTO boundary

HTTP/JSON DTO không tin cậy→Mapper/validation→Domain Task invariant→View model/Widget. Mỗi boundary có loại lỗi và không để Map/Response đi xuyên.

## Hình 08.3 — Composition root

Object graph Client/Store→Repository→Use cases→Controller→App; root đóng khung nét đậm và nhãn “nơi duy nhất biết concrete graph/lifecycle”.

## Hình 08.4 — Change blast radius

Before god main: đổi storage chạm UI/rules/tests. After: chỉ adapter/root/adapter tests được tô. Alt text mô tả giảm phạm vi.

## Hình 08.5 — Runtime sequence

Tap checkbox→Controller→CompleteTask→Repository→Store→typed result→state→rebuild. Xuất SVG/PNG 1600×900, font ≥24 px, legend import/runtime rõ.
