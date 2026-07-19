# LAB 08 – REFACTOR ỨNG DỤNG CÔNG VIỆC

## Bối cảnh và sản phẩm

Ứng dụng một file vẫn chạy nhưng khó sửa/test. Mục tiêu là tách app, model, screen,
repository/service mà không thay hành vi. Dùng Flutter 3.44, dự án
`source_code/student_life_companion`.

## Thiết kế và bước làm

1. Chạy bản một file, ghi 5 hành vi làm regression checklist.
2. Tách `TaskItem`; build/analyze. Không chuyển nhiều phần cùng lúc.
3. Tách widget TaskTile/SummaryCard; truyền dữ liệu/callback qua constructor.
4. Tách repository interface/in-memory; inject từ main/app.
5. Chuyển state về HomeScreen, kiểm tra `setState`, mounted sau await.
6. Chạy lại 5 hành vi và test model/widget.

Checkpoint: sau mỗi move, app build và hành vi không đổi. Lỗi cố ý: gọi load trong
build để thấy request lặp; chuyển sang initState.

## Kiểm thử và mở rộng

Fake repository, error state, feature-first folder, README kiến trúc, so sánh MVVM.
Nộp before/after tree, dependency diagram, test và lý do của từng ranh giới.
