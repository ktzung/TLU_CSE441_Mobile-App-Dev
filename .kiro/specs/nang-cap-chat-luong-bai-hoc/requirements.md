# Requirements Document

## Introduction

Học phần Flutter/Dart gồm 15 bài giảng và 15 bài thực hành dành cho sinh viên chưa
có kinh nghiệm lập trình. Bài 04–15 đã đạt quality gate (đủ 6 loại hồ sơ: bài giảng,
phiếu thông tin/tự kiểm tra, lab, đáp án, rubric, đặc tả hình). Bài 01–03 chỉ có bài
giảng và lab, thiếu 4 loại hồ sơ còn lại. Ngoài ra, bài giảng Bài 02 và Bài 03 thiếu
phần 17 (TỰ HỌC VÀ TỰ ĐÁNH GIÁ) so với chuẩn 17 phần bắt buộc; Lab 02 và Lab 03
thiếu một số phần trong cấu trúc 14 phần bắt buộc. Spec này mô tả tất cả yêu cầu cần
hoàn thiện để đưa Bài 01–03 lên cùng chuẩn với Bài 04–15.

## Glossary

- **Bài giảng (Ly_thuyet):** Tài liệu lý thuyết theo chuẩn 17 phần định nghĩa trong Prompt.md.
- **Lab (Thuc_hanh):** Tài liệu thực hành độc lập theo chuẩn 14 phần.
- **Phiếu thông tin/tự kiểm tra:** Tài liệu tóm tắt thông tin bài học, câu hỏi đa dạng và checklist, đặt tại thư mục lesson của bài.
- **Đáp án:** Tài liệu đáp án và gợi ý đặt tại `answer_keys/bai_XX/`.
- **Rubric:** Tài liệu rubric 100 điểm đặt tại `rubrics/bai_XX/`.
- **Đặc tả hình:** Tài liệu đặc tả hình minh họa đặt tại `images/bai_XX/`.
- **Quality gate:** Tập hợp điều kiện đủ của một cặp Bài/Lab, định nghĩa trong `course_overview/Quality_gate_bai_hoc_day_du.md`.
- **Chuỗi 17 phần:** Cấu trúc bắt buộc của bài giảng theo Prompt.md mục VII.
- **Chuỗi 14 phần:** Cấu trúc bắt buộc của lab theo Prompt.md mục VIII.
- **Chi_muc_ho_so:** File chỉ mục hồ sơ đặt tại `course_overview/`, hiện tại là `Chi_muc_ho_so_Bai_04_15.md`.

---

## Requirements

### Yêu cầu 1: Hoàn thiện hồ sơ Bài/Lab 01

**User Story:** Là giảng viên, tôi muốn Bài 01 có đủ bộ hồ sơ như Bài 04–15, để sinh viên và đồng nghiệp có thể sử dụng tài liệu theo cùng quy trình chuẩn.

#### Tiêu chí chấp nhận

1. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `lessons/bai_01_gioi_thieu_flutter/Phieu_thong_tin_va_tu_kiem_tra_Bai_01.md` tồn tại và có đủ ba mục: Thông tin bài học, Câu hỏi đa dạng và đáp án, Checklist và kết nối.
2. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `answer_keys/bai_01/Dap_an_Bai_01_va_Lab_01.md` tồn tại và có đủ các mục: Đáp án câu hỏi trọng tâm, Khung lời giải bài tập bốn mức, Lời giải tham khảo Lab 01, Gợi ý mở rộng, Lỗi cần phản hồi khi chấm, Checklist đáp án nộp.
3. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `rubrics/bai_01/Rubric_Bai_01_va_Lab_01.md` tồn tại và có bảng tiêu chí 100 điểm, thang phản hồi và điều kiện điểm liệt.
4. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `images/bai_01/Dac_ta_hinh_Bai_01.md` tồn tại và mô tả ít nhất 3 hình minh họa (mỗi hình gồm: mục đích sư phạm, nội dung, bố cục, alt text, prompt AI).
5. THE Phieu_Bai_01 SHALL tham chiếu đến kiến thức tiên quyết, công cụ, sản phẩm và chuẩn đầu ra đo được nhất quán với phần 1 của bài giảng `Bai_01_Gioi_thieu_Flutter_Ly_thuyet.md`.
6. THE Rubric_Bai_01 SHALL áp dụng cùng quy tắc năm mức (Chưa đạt, Đạt một phần, Đạt, Tốt, Xuất sắc) được định nghĩa trong `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md`.

---

### Yêu cầu 2: Hoàn thiện hồ sơ Bài/Lab 02

**User Story:** Là giảng viên, tôi muốn Bài 02 có đủ bộ hồ sơ như Bài 04–15, để sinh viên có đủ tài liệu ôn tập và nộp bài theo cùng quy trình.

#### Tiêu chí chấp nhận

1. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `lessons/bai_02_dart/Phieu_thong_tin_va_tu_kiem_tra_Bai_02.md` tồn tại và có đủ ba mục bắt buộc.
2. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `answer_keys/bai_02/Dap_an_Bai_02_va_Lab_02.md` tồn tại và có đủ các mục theo chuẩn đáp án.
3. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `rubrics/bai_02/Rubric_Bai_02_va_Lab_02.md` tồn tại và có bảng 100 điểm với điều kiện điểm liệt.
4. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `images/bai_02/Dac_ta_hinh_Bai_02.md` tồn tại và mô tả ít nhất 3 hình minh họa.
5. THE Phieu_Bai_02 SHALL tham chiếu đến kiến thức tiên quyết và sản phẩm nhất quán với phần 1 của bài giảng `Bai_02_Ngon_ngu_Dart_Ly_thuyet.md`.
6. THE Rubric_Bai_02 SHALL áp dụng cùng quy tắc năm mức theo `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md`.

---

### Yêu cầu 3: Hoàn thiện hồ sơ Bài/Lab 03

**User Story:** Là giảng viên, tôi muốn Bài 03 có đủ bộ hồ sơ như Bài 04–15, để đảm bảo tính liên tục và công bằng cho sinh viên trong suốt học phần.

#### Tiêu chí chấp nhận

1. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `lessons/bai_03_ham/Phieu_thong_tin_va_tu_kiem_tra_Bai_03.md` tồn tại và có đủ ba mục bắt buộc.
2. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `answer_keys/bai_03/Dap_an_Bai_03_va_Lab_03.md` tồn tại và có đủ các mục theo chuẩn đáp án.
3. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `rubrics/bai_03/Rubric_Bai_03_va_Lab_03.md` tồn tại và có bảng 100 điểm với điều kiện điểm liệt.
4. WHEN hệ thống tài liệu được kiểm tra, THE Quality_Gate SHALL xác nhận file `images/bai_03/Dac_ta_hinh_Bai_03.md` tồn tại và mô tả ít nhất 3 hình minh họa.
5. THE Phieu_Bai_03 SHALL tham chiếu đến kiến thức tiên quyết và sản phẩm nhất quán với phần 1 của bài giảng `Bai_03_Ham_trong_Dart_Ly_thuyet.md`.
6. THE Rubric_Bai_03 SHALL áp dụng cùng quy tắc năm mức theo `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md`.

---

### Yêu cầu 4: Nâng cấp nội dung bài giảng Bài 02 đủ 17 phần

**User Story:** Là giảng viên, tôi muốn bài giảng Bài 02 có đủ 17 phần theo cấu trúc bắt buộc trong Prompt.md, để nội dung đạt cùng chuẩn chất lượng với các bài 04–15.

#### Tiêu chí chấp nhận

1. WHEN bài giảng Bài 02 được kiểm tra, THE Content_Checker SHALL xác nhận phần `## 16.` (Hình minh họa và tự học) có nội dung mô tả ít nhất 3 hình minh họa với đặc tả đầy đủ.
2. WHEN bài giảng Bài 02 được kiểm tra, THE Content_Checker SHALL xác nhận phần `## 17.` (TỰ HỌC VÀ TỰ ĐÁNH GIÁ) được bổ sung với hướng dẫn cụ thể về cách tự học và tiêu chí tự đánh giá mức sẵn sàng sang Bài 03.
3. THE Phan_17_Bai_02 SHALL bao gồm ít nhất: một hoạt động tự học cụ thể, một tiêu chí đo lường mức sẵn sàng và kết nối với chủ đề hàm của Bài 03.
4. IF nội dung phần 16 của Bài 02 hiện tại chỉ có dạng gạch đầu dòng ngắn gọn, THEN THE Editor SHALL mở rộng thành đặc tả hình đầy đủ gồm tên hình, mục đích sư phạm, nội dung, bố cục và prompt AI.

---

### Yêu cầu 5: Nâng cấp nội dung bài giảng Bài 03 đủ 17 phần

**User Story:** Là giảng viên, tôi muốn bài giảng Bài 03 có đủ 17 phần theo cấu trúc bắt buộc trong Prompt.md.

#### Tiêu chí chấp nhận

1. WHEN bài giảng Bài 03 được kiểm tra, THE Content_Checker SHALL xác nhận phần `## 16.` có nội dung đặc tả hình minh họa đầy đủ (không chỉ mô tả ngắn gọn).
2. WHEN bài giảng Bài 03 được kiểm tra, THE Content_Checker SHALL xác nhận phần `## 17.` (TỰ HỌC VÀ TỰ ĐÁNH GIÁ) được bổ sung với hướng dẫn tự học và tiêu chí sẵn sàng sang Bài 04.
3. THE Phan_17_Bai_03 SHALL bao gồm ít nhất: một hoạt động tự học với hàm/callback, một tiêu chí đo lường mức sẵn sàng sang Bài 04 (lớp và đối tượng), và kết nối khái niệm.

---

### Yêu cầu 6: Nâng cấp nội dung Lab 02 đủ 14 phần

**User Story:** Là giảng viên, tôi muốn Lab 02 có đủ 14 phần theo cấu trúc bắt buộc trong Prompt.md để sinh viên có thể làm lab một cách độc lập hoàn toàn.

#### Tiêu chí chấp nhận

1. WHEN Lab 02 được kiểm tra, THE Content_Checker SHALL xác nhận Lab 02 có phần **TÊN BÀI THỰC HÀNH** độc lập thể hiện sản phẩm cụ thể (hiện tại Lab 02 gộp tên vào phần Bối cảnh).
2. WHEN Lab 02 được kiểm tra, THE Content_Checker SHALL xác nhận phần **HỒ SƠ NỘP BÀI** (phần 14) là một mục riêng biệt, không gộp vào phần đáp án (phần 13 hiện tại).
3. THE Lab_02 SHALL có phần **SẢN PHẨM MẪU** (phần 4) mô tả đầy đủ: giao diện đầu vào, thao tác người dùng, kết quả đầu ra, các trạng thái và tiêu chí hoàn thành.
4. WHILE kiểm tra Lab 02, THE Content_Checker SHALL xác nhận mỗi bước trong phần 7 có đủ: mục tiêu, mã nguồn, giải thích, kết quả mong đợi, cách kiểm tra, điểm dừng, lỗi thường gặp và thử thách nhỏ.

---

### Yêu cầu 7: Nâng cấp nội dung Lab 03 đủ 14 phần

**User Story:** Là giảng viên, tôi muốn Lab 03 có đủ 14 phần theo cấu trúc bắt buộc trong Prompt.md.

#### Tiêu chí chấp nhận

1. WHEN Lab 03 được kiểm tra, THE Content_Checker SHALL xác nhận Lab 03 có phần **TÊN BÀI THỰC HÀNH** độc lập (phần 1).
2. WHEN Lab 03 được kiểm tra, THE Content_Checker SHALL xác nhận phần **SẢN PHẨM MẪU** (phần 4) được tách riêng với mô tả giao diện, thao tác, kết quả và tiêu chí hoàn thành.
3. WHEN Lab 03 được kiểm tra, THE Content_Checker SHALL xác nhận phần **CHUẨN BỊ MÔI TRƯỜNG** (phần 5) là một mục riêng với hướng dẫn tạo package, kiểm tra SDK và cấu trúc thư mục.
4. WHEN Lab 03 được kiểm tra, THE Content_Checker SHALL xác nhận phần **HỒ SƠ NỘP BÀI** (phần 14) là một mục riêng biệt nêu rõ các tài liệu bắt buộc khi nộp.
5. THE Lab_03 SHALL có bảng kiểm thử sản phẩm (phần 9) với ít nhất 8 ca kiểm thử bao gồm ca bình thường, ca biên, dữ liệu không hợp lệ.

---

### Yêu cầu 8: Cập nhật chỉ mục hồ sơ toàn học phần

**User Story:** Là giảng viên và sinh viên, tôi muốn có một chỉ mục duy nhất liệt kê đầy đủ hồ sơ cho cả 15 bài, để dễ tra cứu và kiểm tra tính đầy đủ.

#### Tiêu chí chấp nhận

1. WHEN chỉ mục hồ sơ được tạo hoặc cập nhật, THE Chi_muc_System SHALL tạo hoặc cập nhật file `course_overview/Chi_muc_ho_so_Bai_01_15.md` bao gồm tất cả 15 bài với đường dẫn đầy đủ đến 6 loại hồ sơ cho mỗi bài.
2. THE Chi_muc_Bai_01_15 SHALL sử dụng cùng định dạng bảng như `Chi_muc_ho_so_Bai_04_15.md` và bao gồm hàng cho Bài 01, 02, 03 ở đầu bảng.
3. WHEN một hồ sơ bài 01–03 chưa tồn tại, THE Chi_muc_System SHALL đánh dấu ô tương ứng bằng trạng thái "Chưa có" cho đến khi hồ sơ được tạo xong.
4. THE Chi_muc_Bai_01_15 SHALL bao gồm phần "Tài liệu dùng chung" tham chiếu đến các file quy tắc, quality gate và ma trận mã nguồn.
