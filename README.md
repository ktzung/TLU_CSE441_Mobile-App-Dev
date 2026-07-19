# Bộ học liệu Dart và Flutter – Student Life Companion

Bộ học liệu dành cho người bắt đầu, gồm 15 bài giảng, 15 bài thực hành,
mã nguồn theo checkpoint, đáp án, rubric và đặc tả hình minh họa.

## Lộ trình

1. Bài 01: cài đặt và ứng dụng Flutter đầu tiên.
2. Bài 02–07: nền tảng Dart, OOP, collection và bất đồng bộ.
3. Bài 08–13: kiến trúc, widget, form và điều hướng Flutter.
4. Bài 14–15: lưu cục bộ và HTTP.

## Cách dùng

- Người học đọc `lessons/bai_xx/...` trước, sau đó làm `labs/lab_xx/...`.
- Mã đầu bài nằm trong thư mục `starter`; đáp án nằm trong `solution` hoặc
  milestone tương ứng.
- Giảng viên dùng `answer_keys/` và `rubrics/` sau khi người học đã nộp bài.
- Xem [chỉ mục học phần](course_overview/Chi_muc_hoc_phan.md) để bắt đầu.

## Baseline

- Flutter 3.44.x stable.
- Dart 3.12.x.
- Windows 11, VS Code, Chrome và Android Emulator.
- Material 3, null safety.

## Kiểm tra kỹ thuật

```powershell
cd source_code\student_life_companion
flutter pub get
dart format --output=none --set-exit-if-changed .
flutter analyze
flutter test
flutter run -d chrome
```

Không đưa khóa API, mật khẩu hoặc dữ liệu thật vào mã nguồn.
