# LAB 08 – REFACTOR ỨNG DỤNG TASK MỘT FILE

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Bản Task một file chạy nhưng model, UI, state và data access trộn. Bạn sẽ refactor
từng checkpoint, giữ nguyên năm hành vi, inject repository và test bằng fake. Thành
công không đo bằng số folder mà bằng regression pass và dependency rõ.

## 2. CHUẨN BỊ VÀ BASELINE

Dùng copy project, tạo branch/checkpoint. Chạy `flutter pub get`, `flutter analyze`,
`flutter test`, `flutter run -d chrome`. Ghi checklist: app mở; list hiện; add; toggle;
delete. Chưa refactor nếu baseline lỗi.

## 3. PHÂN TÍCH VÀ THIẾT KẾ

Đánh màu code: model, presentation, state transition, I/O. Cấu trúc đích models/data/
screens/widgets. Dependency: main→screen→repository; repository→model; model không
import Flutter. Ngoài phạm vi: package state management/database thật.

## 4. QUY TRÌNH CHECKPOINT

### Bước 1 – Tách TaskItem

Move class sang models, sửa import, chạy analyze/test/app. Điểm dừng: năm hành vi
không đổi. Lỗi đường dẫn/import được sửa trước bước 2.

### Bước 2 – Tách widget trình bày

TaskTile nhận `TaskItem`, `ValueChanged<bool?>`, `VoidCallback`; không đọc repository.
Tách SummaryCard tính dữ liệu ở parent hoặc nhận total/completed. Widget test text/
callback. Không tách Text đơn lẻ chỉ tăng file.

### Bước 3 – Hợp đồng repository

Tạo abstract TaskRepository `Future<List<TaskItem>> load()` và `Future<void> save`;
MemoryTaskRepository cho lab. Main tạo và truyền constructor. Điểm dừng: Home không
new repository bên trong, fake có thể thay.

### Bước 4 – Load theo lifecycle

Chuyển fetch khỏi build vào initState helper. State loading/tasks/error; try/catch/
finally và mounted. Test fake delayed/error. Lỗi cố ý: đặt `_loadTasks()` trong build,
đếm số call sau setState để thấy lặp.

### Bước 5 – Event và immutable update

Add/toggle/delete tạo list mới trong setState, sau đó await save theo chính sách đã
ghi. Không cho child mutate list. Test id đúng khi delete/reorder.

### Bước 6 – Regression và dependency audit

Chạy 5 hành vi, viewport, format/analyze/test. Dùng `rg "material.dart" lib/models`
phải không có. Vẽ diagram thực tế, không diagram mong muốn.

## 5. KIỂM THỬ

Baseline năm hành vi; load success/empty/error; fake call count một lần; dispose trước
Future complete không setState; callbacks; repository save đúng snapshot; analyzer
không import vòng. Ghi expected/actual.

## 6. LỖI VÀ DEBUG

Import sai; duplicate class; fetch loop; setState after dispose; late init; child
mutate source; fake không cùng interface; service singleton rò test. Quay checkpoint
gần nhất, không move năm phần cùng lúc.

## 7. BÀI TẬP MỞ RỘNG

Feature-first alternative; repository error typed; optimistic save rollback; fake
clock/id generator; ValueNotifier comparison; architecture decision record; test
không đổi hành vi khi thay memory repository.

## 8. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Regression/chạy/test | 20 | năm hành vi pass | test fake/error/lifecycle |
| Phân trách nhiệm | 25 | model/view/data tách | dependency không vòng |
| State/lifecycle | 20 | load/setState/mounted đúng | state machine/error rõ |
| Injection/testability | 15 | constructor/fake | call/snapshot test |
| Mã/style/tài liệu | 15 | analyze/format/tree | ADR/diagram đúng thực tế |
| Mở rộng | 5 | một | có test |

## 9. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Tham chiếu `source_code/student_life_companion/lib`. Cấu trúc khác vẫn đúng nếu
dependency/trách nhiệm/test đạt. Nộp before/after tree, diagram, regression table,
source/test và nhật ký lỗi. Tự trả lời: ai sở hữu state, side effect chạy ở đâu,
build được gọi bao nhiêu lần, và thay repository cần sửa UI không. Chưa rõ thì chưa
chuyển sang xây UI phức tạp.
