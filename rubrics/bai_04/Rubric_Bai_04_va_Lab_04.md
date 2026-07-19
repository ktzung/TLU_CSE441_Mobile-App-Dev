# Rubric Bài/Lab 04 — 100 điểm

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Giải thích class/object/reference/final | 10 | Đúng khái niệm | Có aliasing và counterexample |
| Constructor và validation | 15 | Ngăn dữ liệu rỗng | Dùng chung validator, test boundaries |
| Encapsulation/invariant | 15 | State private | Public API không thể tạo state sai |
| State transitions | 15 | Borrow/return đúng | Có table/result lý do và test chuỗi |
| Named constructors/modeling | 10 | Reference book đúng | Giải thích state vs policy |
| Library/uniqueness/collection | 15 | Add/find/id trùng | Ownership/unmodifiable/equality rõ |
| Tests và analyzer | 10 | Ca chính xanh | Biên, failure, mutation test |
| Giải thích, sơ đồ, nhật ký | 5 | Đủ tài liệu | Lập luận trách nhiệm/invariant sâu |
| Mở rộng | 5 | Hai mở rộng | Có test và trade-off |

Điểm liệt: không compile; public mutation phá invariant; borrow là toggle; hoặc xóa/né test. Điểm tối đa yêu cầu không chỉ output đúng mà contract được chứng minh bằng tests.

Thang phản hồi: 0–49 chưa đạt nền; 50–64 chạy nhưng mô hình yếu; 65–79 đạt; 80–89 tốt; 90–100 xuất sắc và bảo vệ được thiết kế.
