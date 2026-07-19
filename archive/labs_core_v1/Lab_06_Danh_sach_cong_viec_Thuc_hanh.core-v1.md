# LAB 06 – XÂY TRÌNH QUẢN LÝ DANH SÁCH CÔNG VIỆC

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

An cần xem việc chưa xong theo ưu tiên, tra mã, loại tag trùng và thống kê tiến độ.
Bạn sẽ chọn List/Set/Map, viết pipeline và generic repository mà không mutate nguồn
ngoài ý muốn. Console in danh sách pending có thứ tự và tỷ lệ hoàn thành.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Console-full `task_manager`; model Task immutable gồm id/title/priority/isDone/tags.
`lib/task.dart`, `lib/task_queries.dart`, `lib/memory_repository.dart`, `test/`.
Luồng: List source→query pure→report; Map index thuộc repository.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – List typed

Tạo 5 Task, for-in in id/title. Cố thêm String để thấy compile error. Test source
length/order. Điểm dừng: không dynamic.

### Bước 2 – Lọc và biến đổi

Viết `pendingTasks(Iterable<Task>)` trả List; dùng where/toList. Viết `taskTitles` dùng
map. Test source empty/all done/all pending. Kiểm tra source không đổi.

### Bước 3 – Sắp xếp bản sao

Viết comparator priority rồi title; spread trước sort. Test order và source order.
Lỗi cố ý: sort trực tiếp source; test regression phải phát hiện.

### Bước 4 – Thống kê với fold

`completedCount`, `completionRate` xử lý total 0 không chia 0. Dự đoán 2/5=40%.
Thử reduce empty để quan sát StateError rồi thay fold/guard.

### Bước 5 – Set và Map

Gộp tags bằng `<String>{for (final task in tasks) ...task.tags}`. Tạo Map id→Task;
quyết định id trùng: repository save thay thế hoặc add từ chối—ghi hợp đồng và test.

### Bước 6 – Generic repository

Tạo `Identifiable`, `MemoryRepository<T extends Identifiable>` với save/find/getAll/
remove. Trả unmodifiable list. Test bằng Task và một fake model khác để chứng minh generic.

### Bước 7 – Collection if/for và kiểm tra

Tạo menu có “Quá hạn” chỉ khi tồn tại và chip từ tags. Chạy format/analyze/test/run.
So `bai_06_cong_viec.dart` sau khi tự làm.

## 4. KIỂM THỬ

| Ca | Mong đợi |
|---|---|
| empty | list/report hợp lệ, rate 0 |
| all done | pending empty, rate 100 |
| priority bằng | tie-break title |
| sort | source giữ order |
| tags trùng | Set còn một |
| id vắng | null |
| save cùng id | đúng hợp đồng đã chọn |
| sửa getAll | bị chặn/không đổi repository |

## 5. LỖI VÀ DEBUG

RangeError do index; concurrent modification; reduce empty; sort source; comparator
không trả 0; Map lookup `!`; Set Task không unique do equality; generic signature
trả dynamic. Với mỗi lỗi ghi input, source trước/sau và API có mutation hay không.

## 6. BÀI TẬP MỞ RỘNG

Group theo priority; search nhiều từ; pagination giả; repository upsert/removeAll;
undo bằng snapshot; giỏ hàng vận dụng; test property “query không mutate source”.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | Sạch | Test edge/property rõ |
| Query/pipeline | 25 | lọc/sort/thống kê đúng | pure và tie-break đúng |
| Chọn collection | 15 | List/Set/Map hợp lý | giải thích invariant/performance |
| Generic repo | 20 | CRUD typed | unmodifiable, hai model test |
| Lỗi/null/empty | 10 | không crash | mọi ca biên |
| Style/giải thích | 10 | tên/format/data flow | mutation audit rõ |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Nộp lib/bin/test, bảng chọn collection, bằng chứng source trước/sau sort và nhật ký
lỗi. Lời giải vòng for thay pipeline vẫn đúng nếu rõ và không mutate sai; phải giải
thích trade-off. Tự trả lời: API nào lazy, API nào mutate, null nằm ở collection hay
element, generic bảo vệ quan hệ kiểu nào. Chưa trả lời được thì chưa sang async.
