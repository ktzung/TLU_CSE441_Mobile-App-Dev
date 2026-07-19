# LAB 10 – XÂY DASHBOARD THÍCH ỨNG

## Sản phẩm và tiêu chí

Dashboard có ba card tổng quan; màn hình <600 px xếp dọc, ≥600 px xếp ngang/lưới.
Không overflow ở 360×640, 800×1000 và text scale 1.5.

## Các bước

1. Tái hiện Row overflow để học cách đọc sọc cảnh báo.
2. Bọc text/card bằng Expanded/Flexible đúng vai trò.
3. Dùng LayoutBuilder chọn layout theo maxWidth.
4. Dùng Wrap cho chip/tag và Stack chỉ cho badge chồng góc.
5. Thêm SafeArea, giới hạn chiều rộng nội dung lớn.
6. Widget test đặt surfaceSize hai mức; analyze.

Checkpoint: không exception overflow trong test log. Lỗi cố ý: ListView trong
Column không Expanded; sửa theo constraints, không bằng height ngẫu nhiên.

## Mở rộng

Breakpoint thứ ba, orientation, RTL, text scale 2.0, reusable ResponsiveValue.
Nộp ảnh ba viewport và đoạn giải thích constraints đi xuống/kích thước đi lên.
