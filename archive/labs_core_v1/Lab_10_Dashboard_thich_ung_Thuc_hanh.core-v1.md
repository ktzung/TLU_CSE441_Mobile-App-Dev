# LAB 10 – XÂY DASHBOARD THÍCH ỨNG

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Dashboard có ba SummaryCard. Hẹp <600 xếp dọc; rộng ≥600 xếp ngang; tags Wrap; badge
Stack. Không overflow tại 360×640, 599, 600, 800×1000 và text scale 1.5.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Dùng project Bài 09; baseline analyze/test. Files `dashboard_screen.dart`,
`dashboard_layout.dart`, `summary_card.dart`. Vẽ hai wireframe và ghi lý do breakpoint
dựa minimum card width, không tên thiết bị.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – Tái hiện và đọc overflow

Đặt ba fixed/min-content card trong Row ở 360. Chụp sọc/log, ghi trục/pixel/widget.
Không sửa trước khi mô tả nguyên nhân. Điểm dừng: xác định child cần co hoặc reflow.

### Bước 2 – Flex nội bộ card

Trong hàng icon+text, bọc text Expanded/Flexible để có width wrap. So Expanded/Flexible.
Test tên dài. Lỗi cố ý: Expanded dưới Stack và đọc ParentData error.

### Bước 3 – LayoutBuilder hai branch

Viết DashboardLayout như bài; Column hẹp, Row+Expanded rộng. Không duplicate card
data/business logic; chỉ thay composition. Test 599/600 và widget type/exception.

### Bước 4 – Wrap và Stack đúng chỗ

Tags dùng Wrap spacing/runSpacing; badge nhỏ dùng Stack/Positioned. Text scale 1.5
không che badge. Nếu semantics order sai, điều chỉnh tree/label.

### Bước 5 – SafeArea và max width

Scaffold→SafeArea→Center→ConstrainedBox(maxWidth)→padding→layout. Không bọc SafeArea
lặp. Test landscape/large window.

### Bước 6 – Automated layout tests

Đặt tester.view.physicalSize/devicePixelRatio hoặc surface size theo API baseline;
addTearDown reset; pump screen; expect `tester.takeException(), isNull`. Kiểm tra
Column/Row branch và text. Không chỉ golden.

### Bước 7 – Chất lượng

Format/analyze/test, Inspector constraints, screenshot ba width. Regression Profile
screen Bài 09. Điểm dừng cuối: không sọc/log exception.

## 4. KIỂM THỬ

360/599/600/800; tên 50 ký tự; tags 0/20; text scale 1/1.5/2; landscape; dark theme;
badge; resize runtime. Với scale2 nếu layout cần scroll, ghi và triển khai giải pháp
không cắt nội dung.

## 5. LỖI VÀ DEBUG

Overflow; Expanded unbounded; ParentDataWidget; fixed width; MediaQuery/context sai;
Stack overlap; breakpoint gap; test không reset view. Nhật ký ghi constraints parent,
size child và lý do wrapper được chọn.

## 6. BÀI TẬP MỞ RỘNG

3 breakpoint; grid/sliver preview; RTL; adaptive spacing; reusable ResponsiveValue;
accessibility scale2; property test width range; desktop max-width navigation rail sketch.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | sạch | multi-viewport automated |
| Layout hẹp/rộng | 25 | đúng breakpoint | biên/resize/maxWidth |
| Constraints/Flex | 20 | không overflow | giải thích/ca dài tốt |
| Wrap/Stack/SafeArea | 15 | đúng vai trò | accessibility/semantics |
| Tổ chức | 10 | data không duplicate | layout reusable |
| Kiểm thử/tài liệu | 10 | matrix/ảnh | Inspector evidence |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Nộp two-wireframe, source/test, screenshots 360/600/800, overflow diagnosis và
analyzer. Breakpoint khác được chấp nhận nếu chứng minh bằng content constraints.
Tự trả lời: constraints nào xuống card, Expanded nhận gì, vì sao Wrap, branch dùng
width nào, scale2 xử lý ra sao.
