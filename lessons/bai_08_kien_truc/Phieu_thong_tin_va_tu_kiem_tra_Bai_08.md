# Phiếu bắt buộc Bài 08 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 165 phút lý thuyết, 45 phút code review; Lab 08 khoảng 240 phút.
- Tiên quyết: OOP, abstractions, generic repository, Future/typed result và unit tests.
- Công cụ: Dart/Flutter SDK, analyzer, test framework, dependency graph/import search.
- Sản phẩm: feature tasks phân lớp, use cases, repository adapter, controller và composition root.
- Vị trí: cầu nối Dart domain sang Flutter UI; chuẩn bị widgets Bài 09–11.
- Chuẩn đầu ra: vẽ import direction, thay implementation qua fake và giữ behavior bằng characterization tests.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** tạo folder `domain/data/ui` tự động bảo đảm kiến trúc. **Sai.** Imports/contracts/ownership mới là bằng chứng.
2. **Lựa chọn:** TaskRepository interface nên gần A database SDK, B use-case consumer/domain, C widget, D main global. **B**, để data adapter phụ thuộc inward contract.
3. **Dự đoán:** đổi InMemory repo sang JSON qua composition root có cần sửa CompleteTask? **Không**, nếu contract đủ.
4. **Tìm lỗi:** use case trả `'Không tìm thấy'`. **Rò UI/localization**; trả typed NotFound result, presentation map string.
5. **Giải thích:** State-management package có phải kiến trúc? **Không**, nó quản/phân phối state; boundaries vẫn phải thiết kế.
6. **Tình huống:** app nhỏ có cần 5 layers? **Chỉ mức vừa đủ**; giữ dependency explicit/I-O boundary, tách thêm khi có change/test reason.

## Checklist và kết nối

Đạt khi domain không import Flutter/data, use cases fake-testable, concrete graph chỉ ở root và integration behavior không đổi. Ranh giới presentation đã rõ; Bài 09 đi vào cách Flutter mô tả UI bằng widget tree và constraints.
