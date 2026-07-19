# BÀI 08 – KIẾN TRÚC ỨNG DỤNG FLUTTER

## 1. Bối cảnh và mục tiêu

2 giờ; cần Bài 01–07. `main.dart` của nhóm đã chứa model, lưu trữ, tải mạng và UI;
một sửa đổi gây lỗi nơi khác. Bạn sẽ tách model–view–service/repository, phân biệt
Stateless/Stateful, state, `setState`, luồng dữ liệu và trách nhiệm đơn.

## 2. Bản đồ và nguyên lý

`UI event → State method → repository/service → result → setState → build`.
Model mô tả dữ liệu; view hiển thị/nhận thao tác; service giao tiếp bên ngoài;
repository che giấu nguồn dữ liệu. `main` chỉ lắp ghép phụ thuộc và gọi `runApp`.

`StatelessWidget` phù hợp khi output chỉ phụ thuộc input bất biến. `StatefulWidget`
có object `State` sống qua nhiều lần build. `setState` không “vẽ lại ngay”; nó báo
framework rằng state đổi và build cần chạy lại. Không gọi I/O trong `build` vì build
có thể chạy nhiều lần.

## 3. Cấu trúc vừa sức

```text
lib/
  main.dart  app.dart
  models/task_item.dart
  data/task_repository.dart
  services/news_service.dart
  screens/home_screen.dart
```

Truyền dependency qua constructor giúp thấy rõ quan hệ và thay fake trong test.
Không cần áp dụng Clean Architecture đầy đủ cho ứng dụng nhỏ; cấu trúc phải phục vụ
thay đổi hiện tại. Tách widget khi có tên có nghĩa, được tái dùng hoặc build quá dài.

## 4. Lỗi, kiểm tra và bài tập

Lỗi: sửa List mà không `setState`, gọi `setState` sau dispose, giữ `BuildContext`
qua await, mọi class đều là service. Hỏi: state tối thiểu nên đặt ở widget chung gần
nhất của nơi đọc và nơi đổi. Refactor ứng dụng một file mà không đổi hành vi; vẽ
sơ đồ phụ thuộc và viết một fake repository.

## 5. Kết nối và hình

Milestone 08 dùng `source_code/student_life_companion`. Kiến trúc sạch nhưng UI
còn thô; Bài 09 xây ngôn ngữ hiển thị. Hình: data-flow một chiều, mũi tên dependency
không tạo vòng tròn.
