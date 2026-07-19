# Quy tắc năm mức áp dụng cho mọi rubric Bài/Lab 04–15

Tài liệu này là phần bắt buộc của từng rubric trong `rubrics/bai_04` đến `rubrics/bai_15`. Với mỗi hàng tiêu chí có trọng số `P`, giảng viên chọn một trong năm mức; điểm hàng bằng tỷ lệ dưới nhân `P`. Khi nằm giữa hai mức, chỉ dùng bước 10% nếu có bằng chứng cụ thể ghi trong nhận xét.

| Mức | Tỷ lệ điểm tiêu chí | Mô tả bắt buộc |
|---|---:|---|
| Chưa đạt | 0% | Thiếu artifact/hành vi; không chạy; sai nguyên lý cốt lõi; không có bằng chứng kiểm tra hoặc tạo rủi ro dữ liệu/bảo mật nghiêm trọng. |
| Đạt một phần | 25% | Có nỗ lực và một phần cấu trúc nhưng happy path chưa ổn định, boundary/edge cases chính thiếu, giải thích mơ hồ hoặc cần sửa lớn. |
| Đạt | 50% | Chức năng/khái niệm nền đúng và tái lập được; ca chính đạt; còn thiếu một số biên, tài liệu hoặc chất lượng thiết kế nhưng không phá yêu cầu cốt lõi. |
| Tốt | 75% | Đúng cả happy/failure paths quan trọng; tổ chức rõ; analyzer/tests/evidence phù hợp; giải thích được trade-off; chỉ còn thiếu nâng cao nhỏ. |
| Xuất sắc | 100% | Đáp ứng toàn bộ mô tả tiêu chí và quality gate; biên/race/lifecycle/security liên quan có test; có lập luận, phương án thay thế và bằng chứng tái lập; không có lỗi chưa giải thích. |

## Cách áp dụng theo loại tiêu chí

- **Kiến thức:** “Đạt” cần định nghĩa đúng + ví dụ; “Tốt” thêm phản ví dụ/khi không dùng; “Xuất sắc” phân tích trade-off và liên hệ thiết kế.
- **Chức năng:** “Đạt” chạy ca bình thường; “Tốt” thêm empty/error/repeated action; “Xuất sắc” thêm boundary/race/lifecycle phù hợp và test tự động.
- **Mã nguồn:** “Đạt” compile/analyze; “Tốt” trách nhiệm/typing/ownership rõ; “Xuất sắc” thay đổi được qua abstraction và có contract tests.
- **Giao diện:** “Đạt” thao tác chính; “Tốt” responsive/empty/error; “Xuất sắc” accessibility, text scale, keyboard và multi-viewport evidence.
- **Tài liệu:** “Đạt” lệnh/cấu trúc/nộp đủ; “Tốt” giải thích kết quả/lỗi; “Xuất sắc” decision log, alternative và evidence liên kết.
- **Mở rộng:** Không có test/bằng chứng chỉ tối đa “Đạt một phần”; extension chạy một happy path là “Đạt”; failure/boundary + trade-off mới đạt “Tốt/Xuất sắc”.

## Quy tắc điểm liệt và minh chứng

Điểm liệt ghi trong rubric từng bài có ưu tiên: tổng bài không vượt 49 cho đến khi sửa. Không chấm “có code” nếu không chạy được. Mỗi hàng từ 75% trở lên cần trỏ tới tệp/test/output/screenshot hoặc phần giải thích cụ thể. Analyzer/test xanh chỉ chứng minh phạm vi của suite, không tự động cho điểm tối đa các tiêu chí ngoài coverage.

## Mẫu nhận xét

```text
Tiêu chí: Write ordering — 7.5/10 (Tốt)
Bằng chứng: test A/B hoàn tất ngược và final state mới; snapshot immutable.
Còn thiếu để Xuất sắc: chưa có test write A thất bại nhưng B vẫn chạy.
```

Tổng điểm là tổng các hàng sau khi áp dụng tỷ lệ, làm tròn 0,5 điểm ở cuối. Người học được cung cấp rubric và quy tắc này trước khi thực hiện lab.
