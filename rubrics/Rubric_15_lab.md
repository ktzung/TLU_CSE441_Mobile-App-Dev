# Rubric dùng cho 15 lab

## Khung 100 điểm

| Tiêu chí | Điểm | Chưa đạt | Đạt | Xuất sắc |
|---|---:|---|---|---|
| Build/chạy | 15 | Không chạy | Chạy đích chính | Chạy hai đích, hướng dẫn tái lập |
| Chức năng | 25 | Thiếu phần lõi | Đủ yêu cầu | Đủ và xử lý ca biên |
| Lỗi/trạng thái | 15 | Crash/không phản hồi | Có xử lý bắt buộc | Thông điệp hữu ích, test ca lỗi |
| UI/UX hoặc output | 15 | Khó dùng/đọc | Rõ, nhất quán | Responsive/accessibility tốt |
| Tổ chức mã | 15 | Trùng/lẫn trách nhiệm | Tách hợp lý | Dễ thay/test, giải thích được |
| Style/lint/giải thích | 10 | Lỗi analyzer/tên khó hiểu | Format, không lỗi | Test và tài liệu rõ |
| Mở rộng | 5 | Không có | Một mở rộng đúng | Mở rộng có kiểm thử/lý do |

Các mức trung gian: **Đạt một phần** nằm giữa Chưa đạt–Đạt; **Tốt** nằm giữa
Đạt–Xuất sắc. Giảng viên ghi minh chứng quan sát, không chấm theo cảm giác.

## Trọng tâm riêng từng lab

| Lab | Minh chứng chức năng 25 điểm | Ca lỗi/trạng thái bắt buộc |
|---:|---|---|
| 01 | Nút đổi state, chạy Chrome/Android | thiếu device, bỏ setState |
| 02 | tổng/ngân sách đúng | âm, rỗng, đúng ngưỡng |
| 03 | hàm tính/xếp loại đúng | điểm ngoài 0–10, biên |
| 04 | mượn/trả đúng invariant | mượn hai lần |
| 05 | ba payment đa hình | số âm, thiếu số dư |
| 06 | lọc/sort/thống kê | list rỗng, không mutate nguồn |
| 07 | success/error/finally | timeout, quên await |
| 08 | refactor không đổi hành vi | load/build, mounted |
| 09 | profile/theme/semantics | asset lỗi, text lớn |
| 10 | hai layout | overflow 360 px |
| 11 | lazy list/search/empty | unbounded, xóa đúng id |
| 12 | form validation/model | rỗng, ngày sai, cancel dirty |
| 13 | add/edit/pop result | cancel/back/double tap |
| 14 | CRUD qua restart | JSON hỏng, write failure |
| 15 | HTTP bốn trạng thái | timeout/empty/500/JSON hỏng |
