# LAB 14 – LƯU DANH SÁCH CÔNG VIỆC QUA LẦN KHỞI ĐỘNG

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Task add/edit/delete phải còn sau khi đóng/mở. Repository dùng SharedPreferencesAsync,
key tasks.v1 và JSON; startup loading; malformed không crash; không lưu secret.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Backup project Lab13, `flutter pub add shared_preferences`. Files model/repository/home.
Chọn optimistic save+message/rollback đơn giản và ghi policy. Lập schema fields/version.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – JSON mapping

Task `toJson/fromJson`, Date ISO/null, defaults. Unit tests round-trip, missing optional,
invalid id/title/type. Không dùng toString. Điểm dừng: model test sạch.

### Bước 2 – Repository async

Inject SharedPreferencesAsync; load missing→[]; save snapshot. Dùng package API mới.
Test qua fake repository/preferences strategy. Lỗi cố ý đọc key khác để chẩn đoán empty.

### Bước 3 – Startup

initState helper; loading, try/catch/finally, mounted; empty/error recovery view. Không
fetch trong build. Test fake delayed/error và dispose trước completion.

### Bước 4 – CRUD save

Sau add/edit/delete upsert theo id, await save; ngăn out-of-order thao tác theo policy.
Simulate save failure: rollback hoặc giữ unsaved indicator, không báo “đã lưu”.

### Bước 5 – Corrupt/version

Fake malformed JSON/type; UI error có reset/retry, không silent delete. Thiết kế v1→v2
thêm note/default; test old JSON load. Không bắt buộc viết database.

### Bước 6 – Restart integration

Chạy Chrome/Android: add→đóng process/tab theo hướng dẫn→mở→đối chiếu; edit/delete→
restart. Ghi platform/version/actual. Web storage khác Android nhưng API che chi tiết.

### Bước 7 – Chất lượng

Format/analyze/test, kiểm tra không secret/log data, source tree và migration note.

## 4. KIỂM THỬ

Missing/empty; one/many; CRUD restart; optional date; JSON corrupt/wrong type; save
failure; rapid actions; v1 sample; uninstall/clear data expectation; mounted lifecycle.

## 5. LỖI VÀ DEBUG

Missing package/import; API legacy; unsupported JSON value; cast; DateTime; key mismatch;
quên await; loading; setState dispose; concurrent save; test mock nhưng không restart.

## 6. BÀI TẬP MỞ RỘNG

Theme setting; v2 migration; lastUpdated; export/import; queued saves; repository
interface memory/preferences; decision SQLite; secure-storage threat analysis.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test/restart | 20 | sạch + restart | hai platform/evidence |
| Mapping/schema | 20 | round-trip đúng | invalid/migration |
| Repository/CRUD | 20 | async save/load | injection/concurrency policy |
| State/lỗi | 15 | loading/empty/error | recovery/rollback rõ |
| An toàn/lựa chọn | 10 | không secret | threat/storage decision |
| Tổ chức/tài liệu | 10 | boundary/version | lifecycle diagram |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Tham chiếu `data/task_repository.dart` và TaskItem. Nộp source/tests, schema, restart
matrix/video, corrupt recovery và analyzer. Tự trả lời: source of truth, key version,
missing/corrupt, save failure, secret và bằng chứng persistence thực.
