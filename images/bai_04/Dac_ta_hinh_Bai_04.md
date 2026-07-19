# Đặc tả hình minh họa Bài 04

## Hình 04.1 — Reference và object

Mục tiêu: phân biệt biến final/reference với object mutable. Canvas 16:9; bên trái hai hộp `first`, `alias` có mũi tên cùng tới một Book heap; bên phải `other` tới Book khác. Màu xanh cho references, cam cho state. Nhãn “final khóa mũi tên, không khóa state”. Alt text: “Hai biến cùng tham chiếu một Book nên mutation qua alias xuất hiện qua first.”

## Hình 04.2 — Constructor gate

Input id/title/author đi vào các cổng trim→validate. Nhánh trắng đỏ dừng ở ArgumentError, không có object; nhánh xanh tạo Book hợp lệ. Nhấn mạnh không tồn tại “half object”. Alt text mô tả hai nhánh.

## Hình 04.3 — State machine Book

Nodes regular available, regular borrowed, reference available. Cạnh borrow/return thành công màu xanh; thao tác bị từ chối nét đứt đỏ self-loop. Không vẽ borrow như toggle. Có legend precondition/postcondition.

## Hình 04.4 — Ownership Book/Library

Library giữ Map id→Book và uniqueness; Book giữ title/borrow state. Các mũi tên public calls `add/find/borrow`; dấu cấm caller sửa map/private state. Alt text nêu invariant owner.

Yêu cầu chung: vector phẳng, nền sáng/dark-compatible, font ≥24 px trong slide, không trang trí thừa; xuất SVG + PNG 1600×900 và kiểm tra alt text độc lập màu.
