# LAB 03 – XÂY CÔNG CỤ TÍNH ĐIỂM

## Sản phẩm và chuẩn bị

Giảng viên cần tính điểm theo trọng số và xếp loại nhiều sinh viên. Bạn sẽ tạo các
hàm validation, average, classify và report. Chạy file `bin/bai_03_tinh_diem.dart`.

## Các bước

1. Viết `calculateAverage` với named required; test toàn 10 phải ra 10.
2. Viết `isValidScore(0..10)`; dữ liệu sai không được tính.
3. Viết `classify` theo ngưỡng; test ngay dưới/trên từng ranh giới.
4. Viết `buildReport` trả String, không print bên trong hàm tính.
5. Dùng List điểm và callback/map để tạo nhiều báo cáo; format/analyze/test.

Điểm dừng: mỗi hàm có input/output rõ và ít nhất hai ca kiểm tra. Lỗi cố ý: trọng
số tổng 1.1; test phát hiện dù code vẫn chạy.

## Kiểm thử, mở rộng, nộp

Bao phủ 0, 10, 4.99, 5, dữ liệu âm và >10. Mở rộng bonus mặc định, cấu hình trọng
số, callback xếp loại khác, tách file, unit test package:test. Nộp source/test và
sơ đồ thứ tự gọi hàm; giải thích vì sao không dùng biến global.
