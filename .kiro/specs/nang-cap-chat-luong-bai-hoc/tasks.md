# Implementation Plan: Nâng cấp chất lượng nội dung Bài 01–03

## Overview

Tạo và nâng cấp 13 file tài liệu Markdown để đưa Bài 01–03 lên cùng chuẩn quality gate
với Bài 04–15. Mỗi task tập trung vào một file cụ thể và tham chiếu requirements tương ứng.

Trước khi bắt đầu bất kỳ task nào, đọc các tài liệu tham chiếu sau:
- `Prompt.md` — cấu trúc 17 phần bài giảng và 14 phần lab
- `course_overview/Quality_gate_bai_hoc_day_du.md` — tiêu chí hoàn thành
- `lessons/bai_04_lop_doi_tuong/Phieu_thong_tin_va_tu_kiem_tra_Bai_04.md` — mẫu Phiếu
- `answer_keys/bai_04/Dap_an_Bai_04_va_Lab_04.md` — mẫu Đáp án
- `rubrics/bai_04/Rubric_Bai_04_va_Lab_04.md` — mẫu Rubric
- `images/bai_04/Dac_ta_hinh_Bai_04.md` — mẫu Đặc tả hình
- `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md` — quy tắc năm mức

---

## Tasks

- [x] 1. Tạo Phiếu thông tin và tự kiểm tra cho Bài 01
  - Đọc `lessons/bai_01_gioi_thieu_flutter/Bai_01_Gioi_thieu_Flutter_Ly_thuyet.md` để nắm nội dung chính xác.
  - Tạo file mới: `lessons/bai_01_gioi_thieu_flutter/Phieu_thong_tin_va_tu_kiem_tra_Bai_01.md`
  - Mục **Thông tin bài học:** thời lượng, tiên quyết, công cụ, sản phẩm, vị trí, chuẩn đầu ra đo được — lấy từ phần 1 bài giảng Bài 01.
  - Mục **Câu hỏi đa dạng và đáp án:** 6 câu bao gồm đúng/sai (về widget/hot reload), lựa chọn (runApp/MaterialApp), dự đoán kết quả (bỏ Center), tìm lỗi (main không gọi runApp), giải thích bằng lời (widget vs ảnh), tình huống (thay đổi AndroidManifest).
  - Mục **Checklist và kết nối:** điều kiện đạt (chạy doctor, chạy app, giải thích widget tree) + vấn đề dẫn sang Bài 02 (dữ liệu hard-code).
  - _Requirements: 1.1, 1.5_

- [x] 2. Tạo Phiếu thông tin và tự kiểm tra cho Bài 02
  - Đọc `lessons/bai_02_dart/Bai_02_Ngon_ngu_Dart_Ly_thuyet.md` để nắm nội dung chính xác.
  - Tạo file mới: `lessons/bai_02_dart/Phieu_thong_tin_va_tu_kiem_tra_Bai_02.md`
  - Mục **Thông tin bài học:** nhất quán với phần 1 bài giảng Bài 02.
  - Mục **Câu hỏi đa dạng và đáp án:** 6 câu bao gồm var/final/const, null safety, dự đoán giá trị biến, tìm lỗi kiểu, giải thích bảng truy vết, tình huống chi tiêu.
  - Mục **Checklist và kết nối:** điều kiện đạt + vấn đề dẫn sang Bài 03 (mã lặp → nhu cầu hàm).
  - _Requirements: 2.1, 2.5_

- [x] 3. Tạo Phiếu thông tin và tự kiểm tra cho Bài 03
  - Đọc `lessons/bai_03_ham/Bai_03_Ham_trong_Dart_Ly_thuyet.md` để nắm nội dung chính xác.
  - Tạo file mới: `lessons/bai_03_ham/Phieu_thong_tin_va_tu_kiem_tra_Bai_03.md`
  - Mục **Thông tin bài học:** nhất quán với phần 1 bài giảng Bài 03.
  - Mục **Câu hỏi đa dạng và đáp án:** 6 câu bao gồm positional vs named, return vs void, dự đoán call stack, tìm lỗi phạm vi biến, giải thích pure function, tình huống đổi trọng số.
  - Mục **Checklist và kết nối:** điều kiện đạt + vấn đề dẫn sang Bài 04 (nhiều biến rời → nhu cầu lớp).
  - _Requirements: 3.1, 3.5_

- [x] 4. Checkpoint — Kiểm tra 3 Phiếu thông tin
  - Đọc lại cả 3 file phiếu vừa tạo.
  - Xác nhận mỗi file có đủ 3 mục bắt buộc.
  - Xác nhận câu hỏi tìm lỗi có đoạn code minh họa.
  - Xác nhận thông tin nhất quán với bài giảng tương ứng.
  - Ensure all files created correctly, ask the user if questions arise.

- [ ] 5. Tạo Đáp án cho Bài/Lab 01
  - Tạo thư mục (nếu chưa có) và file: `answer_keys/bai_01/Dap_an_Bai_01_va_Lab_01.md`
  - **Đáp án câu hỏi trọng tâm:** 5–6 câu hỏi lý thuyết bài 01 (widget/runApp/hot reload/state).
  - **Khung lời giải bài tập bốn mức:** dựa vào phần 14 của bài giảng Bài 01 (Mức 1: đổi tên/icon/seedColor; Mức 2: Column còn thiếu; Mức 3: thẻ chào câu lạc bộ; Mức 4: counter/tách widget).
  - **Lời giải tham khảo Lab 01:** kết quả cuối Bước 4 của lab (code StatefulWidget với _changeMessage và setState), các assertion bắt buộc, điều không chấp nhận.
  - **Gợi ý mở rộng:** Card, danh sách lời nhắn, nút Reset, semantic label.
  - **Lỗi cần phản hồi khi chấm:** biến đổi ngoài setState, thiếu SafeArea, StatelessWidget không đổi được state.
  - **Checklist đáp án nộp:** source (không kèm build), 2 ảnh trạng thái, output analyze, bảng T01–T08, nhật ký một lỗi.
  - _Requirements: 1.2_

- [~] 6. Tạo Đáp án cho Bài/Lab 02
  - Tạo thư mục (nếu chưa có) và file: `answer_keys/bai_02/Dap_an_Bai_02_va_Lab_02.md`
  - **Đáp án câu hỏi trọng tâm:** var/final/const, null safety, bảng truy vết, kiểu suy luận.
  - **Khung lời giải bài tập bốn mức:** dựa vào phần 14 của bài giảng Bài 02.
  - **Lời giải tham khảo Lab 02:** chương trình chi tiêu hoàn chỉnh, validation âm/trắng, if vs switch, assertion bắt buộc.
  - **Lỗi cần phản hồi khi chấm:** accumulator int thay vì double, điều kiện while không thoát.
  - **Checklist đáp án nộp:** source, output console, bảng T01–T08, bảng truy vết, nhật ký lỗi.
  - _Requirements: 2.2_

- [~] 7. Tạo Đáp án cho Bài/Lab 03
  - Tạo thư mục (nếu chưa có) và file: `answer_keys/bai_03/Dap_an_Bai_03_va_Lab_03.md`
  - **Đáp án câu hỏi trọng tâm:** positional/named, return/void, scope, pure function, callback.
  - **Khung lời giải bài tập bốn mức:** dựa vào phần 14 của bài giảng Bài 03.
  - **Lời giải tham khảo Lab 03:** hàm validateScore, calculateWeightedAverage, classify, generateReport; assertion bắt buộc; không chấp nhận logic tính điểm trong main.
  - **Lỗi cần phản hồi khi chấm:** trọng số tổng không bằng 1, side effect trong hàm tính, tên quá viết tắt.
  - **Checklist đáp án nộp:** source, output, call graph (vẽ tay hoặc mô tả), nhật ký lỗi.
  - _Requirements: 3.2_

- [~] 8. Checkpoint — Kiểm tra 3 file Đáp án
  - Đọc lại cả 3 file đáp án vừa tạo.
  - Xác nhận mỗi file có đủ 6 mục bắt buộc.
  - Xác nhận Checklist đáp án nộp không yêu cầu thứ không thể tạo (ví dụ: ảnh chụp màn hình emulator).
  - Ensure all files created correctly, ask the user if questions arise.

- [~] 9. Tạo Rubric cho Bài/Lab 01
  - Tạo thư mục (nếu chưa có) và file: `rubrics/bai_01/Rubric_Bai_01_va_Lab_01.md`
  - Bảng tiêu chí 100 điểm phù hợp với nội dung Lab 01 (cài đặt, chạy app, state/setState, UI/UX, tổ chức mã, format/analyze, mở rộng).
  - Tổng điểm các hàng phải đúng bằng 100.
  - Điểm liệt: không chạy được; hoặc state đổi ngoài setState.
  - Thang phản hồi 5 mức theo `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md`.
  - _Requirements: 1.3, 1.6_

- [~] 10. Tạo Rubric cho Bài/Lab 02
  - Tạo thư mục (nếu chưa có) và file: `rubrics/bai_02/Rubric_Bai_02_va_Lab_02.md`
  - Bảng tiêu chí phù hợp với nội dung Lab 02 (kiểu/validation, xử lý âm/trắng, vòng lặp, output, tổ chức, test/analyze, mở rộng).
  - Tổng điểm đúng bằng 100; điểm liệt; thang phản hồi 5 mức.
  - _Requirements: 2.3, 2.6_

- [~] 11. Tạo Rubric cho Bài/Lab 03
  - Tạo thư mục (nếu chưa có) và file: `rubrics/bai_03/Rubric_Bai_03_va_Lab_03.md`
  - Bảng tiêu chí phù hợp với nội dung Lab 03 (chữ ký hàm, validation, tính toán, phân rã, tổ chức, test/callback, mở rộng).
  - Tổng điểm đúng bằng 100; điểm liệt; thang phản hồi 5 mức.
  - _Requirements: 3.3, 3.6_

- [~] 12. Checkpoint — Kiểm tra 3 file Rubric
  - Xác nhận tổng điểm = 100 cho từng rubric.
  - Xác nhận có điều kiện điểm liệt.
  - Xác nhận thang phản hồi nhất quán với quy tắc năm mức.
  - Ensure all files created correctly, ask the user if questions arise.

- [~] 13. Tạo Đặc tả hình minh họa cho Bài 01
  - Tạo thư mục (nếu chưa có) và file: `images/bai_01/Dac_ta_hinh_Bai_01.md`
  - Chuyển nội dung từ phần 16 của bài giảng Bài 01 vào file này với cấu trúc đầy đủ.
  - **Hình 01.1:** Luồng khởi chạy Flutter (main→runApp→build→widget tree→layout/paint).
  - **Hình 01.2:** Widget tree và màn hình (mockup bên trái, cây bên phải, đường nối).
  - **Hình 01.3:** Hot reload so với hot restart (hai timeline, trạng thái giữ/mất).
  - Mỗi hình có: tên, mục đích sư phạm, nội dung, bố cục, alt text, prompt AI.
  - _Requirements: 1.4_

- [~] 14. Tạo Đặc tả hình minh họa cho Bài 02
  - Tạo thư mục (nếu chưa có) và file: `images/bai_02/Dac_ta_hinh_Bai_02.md`
  - **Hình 02.1:** Bảng truy vết biến (total qua từng lượt vòng lặp, màu đánh dấu).
  - **Hình 02.2:** Sơ đồ null safety (non-nullable vs nullable, toán tử ?/?./??).
  - **Hình 02.3:** Luồng input → validation → processing → output (flow chart).
  - Mỗi hình có đầy đủ 6 trường theo mẫu `Dac_ta_hinh_Bai_04.md`.
  - _Requirements: 2.4_

- [~] 15. Tạo Đặc tả hình minh họa cho Bài 03
  - Tạo thư mục (nếu chưa có) và file: `images/bai_03/Dac_ta_hinh_Bai_03.md`
  - **Hình 03.1:** "Hàm như máy" (hộp có named inputs, validation, output; mũi tên vào/ra).
  - **Hình 03.2:** Sơ đồ call stack (main gọi generateReport, gọi classify, gọi calculateWeighted).
  - **Hình 03.3:** Bảng so sánh positional / named / optional / default parameter.
  - Mỗi hình có đầy đủ 6 trường theo mẫu.
  - _Requirements: 3.4_

- [~] 16. Checkpoint — Kiểm tra 3 file Đặc tả hình
  - Xác nhận mỗi file có ít nhất 3 hình.
  - Xác nhận mỗi hình có 6 trường (tên, mục đích, nội dung, bố cục, alt text, prompt AI).
  - Xác nhận không có hình chỉ để trang trí (mọi hình đều có mục đích sư phạm rõ).
  - Ensure all files created correctly, ask the user if questions arise.

- [~] 17. Nâng cấp bài giảng Bài 02 — Bổ sung phần 17
  - Chỉnh sửa file: `lessons/bai_02_dart/Bai_02_Ngon_ngu_Dart_Ly_thuyet.md`
  - **Mở rộng phần 16:** Chuyển nội dung gạch đầu dòng hiện tại thành đặc tả hình đầy đủ khớp với `images/bai_02/Dac_ta_hinh_Bai_02.md` (tên hình, mục đích, nội dung, bố cục, prompt AI).
  - **Thêm phần `## 17. TỰ HỌC VÀ TỰ ĐÁNH GIÁ`** sau phần 16 với:
    - Hoạt động tự học: tự viết lại bảng truy vết cho một dữ liệu chi tiêu mới.
    - Cách ghi nhật ký lỗi (mẫu: kỳ vọng, quan sát, dòng lỗi, giả thuyết, thay đổi, kết quả).
    - Tiêu chí sẵn sàng: "Nếu bạn có thể viết chương trình tính tổng từ một List các số, lọc số âm và báo cáo tổng, thì bạn đã sẵn sàng sang Bài 03."
  - _Requirements: 4.1, 4.2, 4.3, 4.4_

- [~] 18. Nâng cấp bài giảng Bài 03 — Bổ sung phần 17
  - Chỉnh sửa file: `lessons/bai_03_ham/Bai_03_Ham_trong_Dart_Ly_thuyet.md`
  - **Mở rộng phần 16:** Chuyển nội dung gạch đầu dòng hiện tại thành đặc tả hình đầy đủ khớp với `images/bai_03/Dac_ta_hinh_Bai_03.md`.
  - **Thêm phần `## 17. TỰ HỌC VÀ TỰ ĐÁNH GIÁ`** sau phần 16 với:
    - Hoạt động tự học: tự viết một hàm callback đổi chính sách xếp loại và chứng minh bằng test.
    - Cách ghi nhật ký lỗi.
    - Tiêu chí sẵn sàng: "Nếu bạn có thể phân rã một bài toán 20-dòng thành 3–4 hàm nhỏ, mỗi hàm có tên mô tả rõ trách nhiệm và không phụ thuộc nhau, thì bạn đã sẵn sàng sang Bài 04."
  - _Requirements: 5.1, 5.2, 5.3_

- [~] 19. Nâng cấp Lab 02 — Chuẩn hóa 14 phần
  - Chỉnh sửa file: `labs/lab_02_dart/Lab_02_Theo_doi_chi_tieu_Thuc_hanh.md`
  - Tách phần 1 hiện tại ("TÊN VÀ BỐI CẢNH") thành `## 1. TÊN BÀI THỰC HÀNH` và `## 2. BỐI CẢNH THỰC TẾ`.
  - Dịch chuyển số thứ tự các phần từ 2 → 3, 3 → 4, ..., 12 → 13.
  - Tách phần cuối ("ĐÁP ÁN, NỘP BÀI VÀ TỰ ĐÁNH GIÁ") thành `## 13. ĐÁP ÁN THAM KHẢO VÀ TỰ ĐÁNH GIÁ` và `## 14. HỒ SƠ NỘP BÀI`.
  - Phần 14 HỒ SƠ NỘP BÀI: liệt kê rõ các file/tài liệu cần nộp (source, output console, bảng truy vết, bảng T01–T08, nhật ký lỗi).
  - Kiểm tra mỗi bước trong phần QUY TRÌNH THỰC HIỆN có đủ 8 thành phần.
  - _Requirements: 6.1, 6.2, 6.3, 6.4_

- [~] 20. Nâng cấp Lab 03 — Chuẩn hóa 14 phần
  - Chỉnh sửa file: `labs/lab_03_ham/Lab_03_Cong_cu_tinh_diem_Thuc_hanh.md`
  - Tách phần 1 ("BỐI CẢNH VÀ SẢN PHẨM") thành 3 phần riêng: `## 1. TÊN BÀI THỰC HÀNH`, `## 2. BỐI CẢNH THỰC TẾ`, `## 3. MỤC TIÊU THỰC HÀNH`.
  - Thêm `## 4. SẢN PHẨM MẪU`: mô tả output console mẫu (giao diện đầu vào, kết quả báo cáo, trạng thái lỗi).
  - Dịch chuyển số thứ tự: CHUẨN BỊ (cũ: 3) → `## 5. CHUẨN BỊ MÔI TRƯỜNG` với nội dung đầy đủ (lệnh kiểm tra Dart, lệnh tạo package, cấu trúc thư mục, cách thêm package `test`).
  - Dịch chuyển và tách PHÂN TÍCH VÀ THIẾT KẾ → `## 6. PHÂN TÍCH YÊU CẦU` và `## 7. THIẾT KẾ GIẢI PHÁP`.
  - Dịch chuyển QUY TRÌNH TỪNG BƯỚC → `## 8. QUY TRÌNH THỰC HIỆN TỪNG BƯỚC`.
  - Dịch chuyển PHÂN TÍCH LUỒNG → gộp vào `## 8` hoặc `## 9` nếu phù hợp.
  - Dịch chuyển KIỂM THỬ → `## 9. KIỂM THỬ SẢN PHẨM`, đảm bảo có đủ 8 ca.
  - Dịch chuyển LỖI → `## 10. LỖI THƯỜNG GẶP`, MỞ RỘNG → `## 11. BÀI TẬP MỞ RỘNG`, RUBRIC → `## 12. RUBRIC 100 ĐIỂM`.
  - Tách phần cuối → `## 13. ĐÁP ÁN THAM KHẢO VÀ TỰ ĐÁNH GIÁ` và `## 14. HỒ SƠ NỘP BÀI`.
  - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5_

- [~] 21. Checkpoint — Kiểm tra bài giảng và lab đã nâng cấp
  - Đọc lại 2 bài giảng và 2 lab vừa chỉnh sửa.
  - Xác nhận bài giảng Bài 02 và Bài 03 có đủ 17 phần (## 1. đến ## 17.).
  - Xác nhận Lab 02 và Lab 03 có đủ 14 phần (## 1. đến ## 14.).
  - Xác nhận phần 17 có tiêu chí sẵn sàng cụ thể, đo lường được.
  - Ensure all changes are correct, ask the user if questions arise.

- [~] 22. Tạo chỉ mục hồ sơ toàn học phần Bài 01–15
  - Tạo file mới: `course_overview/Chi_muc_ho_so_Bai_01_15.md`
  - Sao chép cấu trúc và nội dung từ `course_overview/Chi_muc_ho_so_Bai_04_15.md`.
  - Thêm 3 hàng đầu bảng cho Bài 01, 02, 03 với đường dẫn đầy đủ đến 6 loại hồ sơ.
  - Cập nhật tiêu đề thành "Chỉ mục hồ sơ hoàn chỉnh Bài/Lab 01–15".
  - Giữ nguyên phần "Tài liệu dùng chung" từ file cũ.
  - Thêm ghi chú ngắn về quy trình đọc tài liệu theo thứ tự: bài giảng → phiếu → lab → đáp án.
  - _Requirements: 8.1, 8.2, 8.3, 8.4_

- [~] 23. Kiểm tra quality gate toàn phần — Bài 01–03
  - Dùng checklist trong `course_overview/Quality_gate_bai_hoc_day_du.md` cho từng cặp.
  - **Bài 01:** Xác nhận bài giảng 17 phần ✅; Phiếu ✅; Lab 14 phần ✅; Đáp án ✅; Rubric ✅; Đặc tả hình ✅.
  - **Bài 02:** Xác nhận bài giảng 17 phần ✅; Phiếu ✅; Lab 14 phần ✅; Đáp án ✅; Rubric ✅; Đặc tả hình ✅.
  - **Bài 03:** Xác nhận bài giảng 17 phần ✅; Phiếu ✅; Lab 14 phần ✅; Đáp án ✅; Rubric ✅; Đặc tả hình ✅.
  - Ensure the entire quality gate is met for all three lessons, ask the user if questions arise.

## Notes

- Tasks đánh dấu `*` (nếu có) là tùy chọn. Trong spec này không có task tùy chọn — mọi task đều bắt buộc để đạt quality gate.
- Thứ tự thực hiện theo nhóm: Phiếu (1–3) → Đáp án (5–7) → Rubric (9–11) → Đặc tả hình (13–15) → Nâng cấp bài giảng (17–18) → Nâng cấp lab (19–20) → Chỉ mục (22).
- Các task checkpoint (4, 8, 12, 16, 21, 23) là điểm kiểm tra bắt buộc trước khi chuyển nhóm tiếp theo.
- Mỗi file tạo mới phải được đọc lại từ góc nhìn sinh viên chưa biết lập trình trước khi đánh dấu hoàn thành.

## Task Dependency Graph

```json
{
  "waves": [
    {"id": "wave1", "tasks": ["1", "2", "3"]},
    {"id": "wave2", "tasks": ["4"]},
    {"id": "wave3", "tasks": ["5", "6", "7"]},
    {"id": "wave4", "tasks": ["8"]},
    {"id": "wave5", "tasks": ["9", "10", "11"]},
    {"id": "wave6", "tasks": ["12"]},
    {"id": "wave7", "tasks": ["13", "14", "15"]},
    {"id": "wave8", "tasks": ["16"]},
    {"id": "wave9", "tasks": ["17", "18", "19", "20"]},
    {"id": "wave10", "tasks": ["21"]},
    {"id": "wave11", "tasks": ["22"]},
    {"id": "wave12", "tasks": ["23"]}
  ]
}
```

Sơ đồ phụ thuộc:

```
1 (Phiếu Bài 01) ──┐
2 (Phiếu Bài 02) ──┤──► 4 (Checkpoint Phiếu)
3 (Phiếu Bài 03) ──┘

5 (Đáp án Bài 01) ──┐
6 (Đáp án Bài 02) ──┤──► 8 (Checkpoint ĐA)
7 (Đáp án Bài 03) ──┘

9  (Rubric Bài 01) ──┐
10 (Rubric Bài 02) ──┤──► 12 (Checkpoint Rubric)
11 (Rubric Bài 03) ──┘

13 (Hình Bài 01) ──┐
14 (Hình Bài 02) ──┤──► 16 (Checkpoint Hình)
15 (Hình Bài 03) ──┘

17 (Nâng cấp BG Bài 02) ──┐
18 (Nâng cấp BG Bài 03) ──┤──► 21 (Checkpoint) ──► 22 (Chỉ mục) ──► 23 (Quality Gate)
19 (Nâng cấp Lab 02) ──────┤
20 (Nâng cấp Lab 03) ──────┘
```

Các task trong cùng wave có thể thực hiện song song. Checkpoint phải hoàn thành trước khi chuyển sang wave tiếp theo.
