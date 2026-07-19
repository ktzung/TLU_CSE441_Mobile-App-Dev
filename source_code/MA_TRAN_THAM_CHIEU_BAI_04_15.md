# Ma trận mã nguồn tham chiếu Bài/Lab 04–15

Tài liệu này nối từng bài với mã chạy được. Mã tham chiếu là **điểm kiểm chứng tối thiểu**, không thay thế việc người học triển khai đầy đủ checkpoint trong lab. Các phiên bản mở rộng nằm trong yêu cầu/lời giải từng lab; không suy diễn một test hẹp là bằng chứng cho toàn quality gate.

## Lệnh kiểm chứng

### Dart foundations

Chạy tại `source_code/dart_foundations`:

```text
dart format --output=none --set-exit-if-changed .
dart analyze
dart test
```

### Flutter app

Chạy tại `source_code/student_life_companion`:

```text
dart format --output=none --set-exit-if-changed lib test
flutter analyze
flutter test
```

## Ma trận

| Bài | Mã tham chiếu chính | Test/bằng chứng hiện có | Phần người học phải mở rộng trong lab |
|---|---|---|---|
| 04 | `dart_foundations/bin/bai_04_sach.dart` | `foundations_test.dart`: không mượn hai lần | Constructor validation, reference book, Library uniqueness, unmodifiable output và ma trận transition đầy đủ |
| 05 | `dart_foundations/bin/bai_05_thanh_toan.dart` | Analyzer + console dispatch | Typed result, wallet/card rules, CheckoutService và contract tests |
| 06 | `dart_foundations/bin/bai_06_cong_viec.dart` | Analyzer + console collection | Generic repository, TaskId, filter/sort/group, immutability/empty tests |
| 07 | `dart_foundations/bin/bai_07_thoi_tiet.dart` | `foundations_test.dart`: record weather | Gateway fake, concurrent Futures, loading/error, Stream cancel và retry tests |
| 08 | `student_life_companion/lib/{app,data,models,screens,services}` | Flutter analyzer; unit/widget tests theo layers hiện có | Refactor feature-first, repository contract/use cases/composition root và architecture tests |
| 09 | `app.dart`, `home_screen.dart`, `_SummaryCard`, `_EmptyTasks` | `widget_test.dart` khởi tạo app/form flow | Profile components, 320px/text-scale/dark/semantics test matrix |
| 10 | `home_screen.dart` summary/list layout | Widget app smoke/form test | LayoutBuilder breakpoints, compact/medium/expanded, grid/rail/sliver và multi-viewport tests |
| 11 | `home_screen.dart` StatefulWidget/task mutations; `models/task_item.dart` | `task_item_test.dart`, `widget_test.dart` | Stable-key reorder/delete/undo, derived filters, async dispose/race tests |
| 12 | `screens/task_form_screen.dart` | `widget_test.dart`: title rỗng báo lỗi | Full create/edit, focus/date/priority, async double-submit, server errors và PopScope tests |
| 13 | `home_screen.dart` `_openForm`, pushes tới News/Form | Widget navigation xảy ra trong app test scope | Typed route graph/results, detail/not-found/delete/deep-link/back tests |
| 14 | `data/task_repository.dart`, `models/task_item.dart` | JSON round-trip test; app dependencies `shared_preferences` | Versioned envelope, mapper validation, migration/corruption/unknown version, write queue/restart tests |
| 15 | `services/news_service.dart`, `models/news_item.dart`, `screens/news_screen.dart` | `news_service_test.dart`: 200 parse và non-200 exception | URI/header/UTF-8/schema validation, timeout/failure mapping, empty/stale/race/retry/widget tests |

## Trạng thái kiểm chứng ngày 19/07/2026

| Gói | Format | Analyzer | Tests |
|---|---|---|---|
| `dart_foundations` | 7 tệp, 0 thay đổi | Không issue | 3/3 đạt |
| `student_life_companion` | 12 tệp, 0 thay đổi | Không issue | 4/4 đạt |

Môi trường: Dart 3.12.2 stable; Flutter toolchain stable đã chạy analyzer/test. Không tuyên bố đã chạy emulator/device thủ công trong lượt kiểm chứng này.

## Quy tắc sử dụng mã đáp án

1. Người học làm checkpoint trước khi mở mã tham chiếu.
2. So sánh contract/test, không chỉ diff từng dòng.
3. Nếu lời giải khác nhưng giữ invariant, typed boundaries và test requirements, vẫn đúng.
4. Không sao chép các phiên bản tối giản rồi tuyên bố đã đạt extension/race/security gates.
5. Mọi sửa mã phải chạy lại format, analyzer và tests đúng package.
