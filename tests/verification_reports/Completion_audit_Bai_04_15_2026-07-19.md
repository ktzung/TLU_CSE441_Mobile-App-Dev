# Completion audit Bài/Lab 04–15

Ngày kiểm: 19/07/2026. Phạm vi: 12 cặp Bài/Lab 04–15 và toàn bộ artifact bắt buộc liên quan. Nguồn chuẩn: `Prompt.md`, `course_overview/Quality_gate_bai_hoc_day_du.md` và trạng thái workspace hiện tại.

## 1. Kết luận

Phạm vi Bài/Lab 04–15 đạt quality gate tài liệu và kỹ thuật được yêu cầu. Kết luận dựa trên kiểm tra file hiện tại, thống kê cấu trúc, kiểm liên kết và lệnh format/analyze/test thực tế; không dựa vào ý định hoặc chỉ số từ đơn lẻ.

Không tuyên bố đã chạy thủ công Android Emulator, thiết bị thật hay Chrome trong lượt này. Đây không phải điều kiện bắt buộc để tuyên bố analyzer/test đạt; mọi chỗ cần manual UI verification trong lab vẫn ghi là thao tác người học/giảng viên phải thực hiện.

## 2. Ma trận artifact 12 cặp

| Bài | Tổng từ bài giảng trong thư mục | Từ lab | Phần lab H2 | Mở rộng lab | Đáp án | Rubric | Hình |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 04 | 3.306 | 2.484 | 14 | 8 | 1 | 1 | 1 |
| 05 | 3.041 | 2.540 | 15 | 8 | 1 | 1 | 1 |
| 06 | 3.066 | 2.338 | 14 | 8 | 1 | 1 | 1 |
| 07 | 3.293 | 2.403 | 15 | 8 | 1 | 1 | 1 |
| 08 | 3.139 | 2.384 | 16 | 8 | 1 | 1 | 1 |
| 09 | 3.037 | 2.069 | 15 | 8 | 1 | 1 | 1 |
| 10 | 2.867 | 2.091 | 16 | 8 | 1 | 1 | 1 |
| 11 | 2.952 | 2.223 | 16 | 8 | 1 | 1 | 1 |
| 12 | 2.918 | 2.174 | 15 | 8 | 1 | 1 | 1 |
| 13 | 3.082 | 2.230 | 16 | 8 | 1 | 1 | 1 |
| 14 | 2.760 | 2.283 | 16 | 8 | 1 | 1 | 1 |
| 15 | 2.949 | 2.396 | 17 | 10 | 1 | 1 | 1 |

Mốc tham chiếu đạt: bài giảng ≥2.500 từ; lab 1.800–3.000 từ. Bài 13 gồm bài chính, phiếu bắt buộc và phụ lục route review; các tệp cùng thư mục tạo một bài hoàn chỉnh và được liên kết trong chỉ mục.

## 3. Đối chiếu 15 phần bài giảng lý thuyết

| Requirement Prompt.md | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Thông tin bài học | `Phieu_thong_tin_va_tu_kiem_tra_Bai_XX.md`: thời lượng, tiên quyết, công cụ, sản phẩm, vị trí, chuẩn đầu ra | Đạt 12/12 |
| Câu chuyện mở đầu | Heading “Câu chuyện mở đầu” trong bài chính, dùng bối cảnh Student Life Companion/tủ sách/payment/weather… | Đạt 12/12 |
| Mục tiêu Bloom đo được | Mục tiêu liệt kê explain/design/test/build; phiếu bổ sung chuẩn đầu ra có bằng chứng | Đạt |
| Bản đồ kiến thức | Text diagram/decision map ở đầu mỗi bài | Đạt 12/12 |
| Tình huống có vấn đề | Mỗi câu chuyện mở từ code/UI failure cụ thể; bad examples nằm trong discovery/errors | Đạt |
| Khám phá kiến thức | Trực giác, ví dụ tối giản/thực tế, diagrams/tables và questions xuyên bài | Đạt |
| Cú pháp/nguyên lý | Dart/Flutter snippets, execution/constraints/lifecycle/null/performance/maintenance notes | Đạt |
| Ví dụ thực tế hướng dẫn | Ví dụ Book/Checkout/Repository/Weather/Profile/Dashboard/Form/Routing/Persistence/Notices | Đạt |
| Phân tích mã | Input–processing–output, timelines, state/data/dependency/route diagrams | Đạt |
| So sánh/lựa chọn | Inheritance/composition, collection types, Future/Stream, architecture choices, layout/storage/network policies | Đạt |
| Lỗi thường gặp | Code/error messages hoặc symptom, nguyên nhân, đọc, sửa, phòng tránh/biến thể | Đạt |
| Kiến thức ghi nhớ | Summary/checklists nằm cuối bài và phiếu bắt buộc | Đạt |
| Câu hỏi tự kiểm tra | Mỗi phiếu có đúng/sai, lựa chọn, dự đoán, tìm lỗi, giải thích, tình huống và đáp án ngay sau câu | Đạt 12/12 |
| Bài tập bốn mức | Heading “Bài tập bốn mức” trong bài chính; đáp án/gợi ý theo bài trong `answer_keys/bai_XX` | Đạt 12/12 |
| Kết nối bài tiếp theo | Đoạn kết nối cuối bài/phiếu; Bài 15 kết nối project tổng hợp cuối khóa | Đạt |

Storytelling không dừng ở mở đầu: bối cảnh Book/Payment/Task/Weather/Student Life Companion tái xuất trong ví dụ, lỗi, bài tập, lab và kết nối.

## 4. Đối chiếu lab

| Requirement | Bằng chứng | Trạng thái |
|---|---|---|
| Tài liệu độc lập | Mỗi lab có bối cảnh, mục tiêu, output/sản phẩm, thiết kế và quy cách nộp | Đạt 12/12 |
| Chuẩn bị môi trường | Lệnh tạo/chạy/analyze/test, package/cấu trúc theo Dart hoặc Flutter | Đạt |
| Phân tích yêu cầu/thiết kế | Model, responsibility/state/route/data flow và folder/file layouts | Đạt |
| Checkpoints từng bước | 6–8 checkpoints hoặc steps; mục tiêu/thao tác/code/result/checkpoint/errors được trình bày trong flow | Đạt |
| Kiểm thử | Matrix bình thường, empty, invalid, repeated, async/network/restart/back tùy chủ đề | Đạt |
| Ít nhất 5 mở rộng | Máy đếm section xác nhận 8 cho Lab 04–14, 10 cho Lab 15 | Đạt |
| Rubric 100 | Rubric trong lab + rubric riêng; quy tắc năm mức áp dụng từng hàng | Đạt |
| Đáp án/phương án khác | `answer_keys/bai_XX`, ma trận mã tham chiếu, alternatives và acceptable variations | Đạt |
| Hồ sơ nộp | Checklist/README/source/test/screenshots/log/diagram theo lab | Đạt |

Mã trong tài liệu là mã theo checkpoint/minh họa; mã tham chiếu chạy được được nối trong `source_code/MA_TRAN_THAM_CHIEU_BAI_04_15.md`. Ma trận ghi rõ phần tối giản đã được test và phần người học phải mở rộng, tránh dùng một sample hẹp để tuyên bố coverage rộng.

## 5. Đáp án, rubric và hình

- Có đúng 12 thư mục `answer_keys/bai_04`…`bai_15`, mỗi thư mục một đáp án/gợi ý riêng.
- Có đúng 12 thư mục `rubrics/bai_04`…`bai_15`, mỗi thư mục một rubric 100 điểm.
- `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md` định nghĩa Chưa đạt/Đạt một phần/Đạt/Tốt/Xuất sắc cho mọi hàng và yêu cầu evidence.
- Có đúng 12 thư mục `images/bai_04`…`bai_15`, mỗi thư mục đặc tả 4–6 hình có mục tiêu, bố cục, labels/alt text.
- `images/QUY_TAC_PROMPT_AI_CHO_MOI_HINH_BAI_04_15.md` biến từng đặc tả thành prompt tường minh, có negative prompt, QA accessibility/accuracy và metadata.

Không tạo bitmap trang trí: hình đang ở trạng thái đặc tả nguồn chuẩn; việc sinh asset là optional theo Prompt và phải qua QA trước phát hành.

## 6. Tính liên kết học phần

Chuỗi sản phẩm: Book/entity → Payment polymorphism → Task collections → async weather → architecture → profile/dashboard/dynamic list → task form → multi-screen → persistence → remote notices. `course_overview/Chi_muc_ho_so_Bai_04_15.md` nối mọi artifact. `source_code/MA_TRAN_THAM_CHIEU_BAI_04_15.md` nối mã/test và giới hạn coverage.

## 7. Kiểm chứng kỹ thuật

Môi trường: Dart SDK 3.12.2 stable; Flutter stable toolchain. Dependencies: `http ^1.6.0`, `shared_preferences ^2.5.5`, `flutter_lints ^6.0.0`, `test ^1.26.0`.

### Dart foundations

```text
Formatted 7 files (0 changed).
Analyzing dart_foundations... No issues found!
3/3 tests passed.
```

Coverage được test trực tiếp: điểm trọng số, Book không borrow hai lần, async weather record.

### Flutter app

```text
Formatted 12 files (0 changed).
Analyzing student_life_companion... No issues found!
4/4 tests passed.
```

Coverage được test trực tiếp: TaskItem JSON round-trip, form title validation, news 200 parsing và non-200 exception. Các yêu cầu mở rộng/race/migration trong lab là bài người học phải triển khai và test theo matrix, không được coi là đã test trong sample app.

## 8. Integrity audit tài liệu

- 147 Markdown files scanned tại thời điểm link audit.
- 0 unbalanced fenced-code blocks.
- 108 local Markdown links inspected.
- 0 broken local links.
- Placeholder search không tìm TODO/TBD/lorem/coming-soon thực; các hit từ “placeholder” là thuật ngữ kỹ thuật hoặc hướng dẫn template prompt.
- 12/12 phiếu có metadata và đủ sáu loại câu hỏi.
- 12/12 lab có rubric, section mở rộng và nằm trong word-depth range.

## 9. Giới hạn tuyên bố

- Không tuyên bố đã chạy manual emulator/device/browser trong lượt này.
- Không tuyên bố mọi extension trong lab đã được cài trong sample app; đó là yêu cầu người học, có test matrix/rubric/answer guidance.
- Hình hiện là đặc tả/prompt, chưa phải asset render; Prompt cho phép đề xuất hoặc tạo, và đặc tả là deliverable được chọn.
- Word count là guardrail, không thay quality; audit semantic ở Sections 3–6 mới là bằng chứng chính.

## 10. Tệp điều hướng bằng chứng

- `course_overview/Chi_muc_ho_so_Bai_04_15.md`
- `course_overview/Quality_gate_bai_hoc_day_du.md`
- `source_code/MA_TRAN_THAM_CHIEU_BAI_04_15.md`
- `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md`
- `images/QUY_TAC_PROMPT_AI_CHO_MOI_HINH_BAI_04_15.md`
- `tests/verification_reports/Bao_cao_kiem_chung_2026-07-19.md`

Kết luận: không còn requirement bắt buộc nào trong phạm vi Bài/Lab 04–15 thiếu artifact hoặc thiếu bằng chứng audit.
