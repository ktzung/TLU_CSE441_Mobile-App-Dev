# LAB 02 – XÂY CÔNG CỤ THEO DÕI CHI TIÊU

## Bối cảnh và yêu cầu

Bình cần nhập/khai báo các khoản ăn, xe, tài liệu; chương trình bỏ dữ liệu âm, tính
tổng, so ngân sách và in báo cáo. Chạy Dart 3.12 bằng `dart run bin/bai_02_chi_tieu.dart`.

## Thiết kế

Dữ liệu: tên người dùng, `List<double>`, ngân sách. Luồng: duyệt → validate → cộng
→ rẽ nhánh → format. File tham chiếu ở `source_code/dart_foundations/bin/`.

## Quy trình

1. Tạo package/file, in một khoản; checkpoint: console đúng.
2. Tạo List ba khoản, vòng for và bảng truy vết trên giấy.
3. Bỏ giá trị âm bằng `continue`; checkpoint: tổng không chứa giá trị âm.
4. So ngân sách, nội suy chuỗi, `toStringAsFixed(0)`.
5. Chạy format/analyze và thử dữ liệu rỗng, đúng ngưỡng, vượt ngưỡng.

Lỗi cố ý: khởi tạo `var total = 0` rồi cộng double; đọc lỗi kiểu và sửa `0.0`.

## Mở rộng và nộp bài

Nhập từ console bằng `stdin`, `tryParse`, phân loại theo tên, tìm khoản lớn nhất,
in tỷ lệ ngân sách, refactor chuẩn bị Bài 03. Nộp file, 5 ca test thủ công, giải
thích `final` khác `const`. Chấm theo rubric 100 điểm chung.
