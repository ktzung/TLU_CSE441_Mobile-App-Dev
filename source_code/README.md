# Mã nguồn và checkpoint

## Dart foundations

```powershell
cd dart_foundations
dart pub get
dart analyze
dart test
dart run bin\bai_02_chi_tieu.dart
```

Các file `bai_02` đến `bai_07` là trạng thái hoàn chỉnh của lab tương ứng. Người
học tạo bản riêng từ khung rỗng theo từng checkpoint trong tài liệu lab.

## Student Life Companion

```powershell
cd student_life_companion
flutter pub get
flutter analyze
flutter test
flutter run -d chrome
```

| Milestone | Phần mã trọng tâm |
|---:|---|
| 01 | `lib/main.dart`, thay tạm bằng ví dụ chào trong bài |
| 08 | `main.dart`, `app.dart`, model/data/service/screens |
| 09 | Card, ListTile, Theme trong HomeScreen |
| 10 | Wrap/SafeArea/CustomScrollView và layout responsive trong lab |
| 11 | SliverList, empty state, ValueKey |
| 12 | `task_form_screen.dart` |
| 13 | `_openForm`, MaterialPageRoute, pop result |
| 14 | `task_repository.dart`, TaskItem JSON |
| 15 | `news_service.dart`, `news_screen.dart`, MockClient tests |

`student_life_companion` là đáp án tích hợp cuối. Để học đúng tiến trình, không
đưa toàn bộ thư mục này cho người học trước khi họ hoàn thành checkpoint tương ứng.
