# LAB 13 – XÂY ỨNG DỤNG NHIỀU MÀN HÌNH

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Flow: Home list→Detail→Edit; Home→Add; form pop TaskItem; cancel/back không đổi; upsert
theo id; dirty confirm. Bạn sẽ vẽ/kiểm thử stack và context, chưa lưu qua restart.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Project Lab12, màn hình Home/TaskDetail/TaskForm. Lập route contract: input/result/
cancel/owner. Regression list/search. Không named route làm implementation chính.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – Home→Detail

ListTile onTap push MaterialPageRoute constructor task; Detail AppBar/back. Test tap/
screen/back. Vẽ stack trước/sau. Lỗi cố ý dùng context trên MaterialApp.

### Bước 2 – Add result

FAB push<TaskItem> Form initial null; await; null return; mounted; append immutable.
Test valid add và cancel. Không dùng global pendingTask.

### Bước 3 – Edit/upsert

Pass initial; form giữ id; result upsert by id. Test title đổi, length giữ. Lỗi cố
ý update index captured trước await rồi reorder; sửa id.

### Bước 4 – Detail edit contract

Chọn Detail trả updated Task về Home hoặc nhận callback; ghi quyết định. Nếu chain
result, test Edit pop→Detail cập nhật→Detail pop→Home cập nhật.

### Bước 5 – Dirty back

PopScope/API baseline confirm discard; pristine back ngay. Test dialog stay/discard,
system back và AppBar back cùng invariant.

### Bước 6 – Double navigation/context

Guard button khi push/submit; không push trong build. Thử nested Builder để lấy context
dưới Scaffold/Navigator; giải thích root/nested context.

### Bước 7 – Named route comparison và chất lượng

Viết snippet routes/pushNamed trong tài liệu, không đổi implementation; liệt kê cast/
deep-link hạn chế. Format/analyze/widget tests toàn flow.

## 4. KIỂM THỬ

Detail/back; add valid/cancel; edit/id/length; delete/back; dirty stay/discard; double
tap; context; reorder trong khi edit giả; rotate; search state sau return; no exception.

## 5. LỖI VÀ DEBUG

No Navigator context; setState after dispose; pop twice; result null `!`; duplicate
route double tap; `home`+initialRoute; stale index; dirty lost; pumpAndSettle animation
không dừng do infinite indicator—pump cụ thể/fake dependency.

## 6. BÀI TẬP MỞ RỘNG

Typed route helper; return delete action; detail by id/repository; nested tab design;
deep link `/tasks/42`; route observer; transition accessible; navigation restoration.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | sạch | full-flow tests |
| Stack/detail/add/edit | 25 | đúng flow | chain/back/reorder đúng |
| Data/result | 20 | typed/null/id | contract rõ mọi route |
| Context/lifecycle | 15 | mounted/context đúng | double/nested xử lý |
| Dirty/system back | 10 | không mất dữ liệu | test mọi back source |
| Tài liệu/thiết kế | 10 | stack diagram | routing comparison/deep link |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Tham chiếu Home `_openForm`/TaskForm trong source. Nộp route contracts, stack diagrams,
source/tests, video add/edit/back và analyzer. Tự trả lời: stack từng thời điểm, result
type/null, context ancestor, mounted, identity và named route trade-off.
