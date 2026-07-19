# Phiếu bắt buộc Bài 06 — Thông tin và tự kiểm tra

## Thông tin bài học

- Thời lượng: 165 phút lý thuyết, 30 phút bài tập; Lab 06 khoảng 210 phút.
- Tiên quyết: class/equality, abstraction/interfaces, functions và null safety.
- Công cụ: Dart SDK 3.x, analyzer, package `test`.
- Sản phẩm: StudyTask/TaskId, generic repository, filter/sort/group/summary có ownership rõ.
- Vị trí: xây tầng dữ liệu trong memory cho ứng dụng; chuẩn bị Future/Stream Bài 07 và architecture Bài 08.
- Chuẩn đầu ra: chọn List/Set/Map theo contract; dùng generic bound; chứng minh collection không rò mutation.

## Câu hỏi đa dạng và đáp án

1. **Đúng/sai:** `where` luôn tạo List và chạy ngay. **Sai.** Nó thường trả lazy Iterable; `toList` materialize.
2. **Lựa chọn:** Tra task theo unique id thường xuyên nên A List, B Map<TaskId,Task>, C Set title, D dynamic. **B**, vì key lookup và uniqueness biểu đạt đúng.
3. **Dự đoán:** `final b=a; b.sort(...);` thì order a? **Cũng đổi**, vì alias cùng mutable list.
4. **Tìm lỗi:** `values.reduce(...)` với list rỗng. **StateError**; dùng fold seed hoặc contract nonempty.
5. **Giải thích:** Vì sao unmodifiable Map chưa làm cấu trúc lồng bất biến? **List/object values vẫn có thể mutable; bất biến ngoài là nông.**
6. **Tình huống:** `TaskId('T1')` map lookup thất bại dù text giống. **Value-object class thiếu `==/hashCode` theo value** hoặc key mutable; sửa equality/extension type.

## Checklist và kết nối

Đạt khi generic caller không cast, duplicate id không overwrite, sort không đổi source, empty cases an toàn và nested outputs không sửa được. Tiếp theo dữ liệu không chỉ có sẵn ngay: weather/API cần kết quả theo thời gian—Bài 07.
