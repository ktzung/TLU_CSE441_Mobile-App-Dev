# LAB 11 – XÂY DANH SÁCH NHIỆM VỤ ĐỘNG

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Danh sách 100 Task cần lazy build, search, empty/no-result, delete đúng id và chuyển
list/grid ở width 700. Bạn sẽ kiểm thử scroll, key và state; không dùng mạng/storage.

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Project Bài 10; fake 100 immutable TaskItem id ổn định. Files task_list_screen,
task_tile, task_empty_states. State owner giữ source/query; filtered là derived.
Một scroll owner mỗi branch.

## 3. QUY TRÌNH CHECKPOINT

### Bước 1 – Baseline và builder

Tạm Column map để quan sát, rồi ListView.separated builder. Log index trong debug
và scroll để thấy lazy. Xóa log cuối lab. Điểm dừng: scroll đến item 100.

### Bước 2 – Key và delete

TaskTile ValueKey(id), Dismissible cùng key/confirm; onDismissed xóa theo id. Gắn
temporary state checkbox, xóa item giữa và xác nhận state không nhảy. Lỗi cố ý key index.

### Bước 3 – Search

TextEditingController + query state; trim/lowercase; dispose controller. Filter không
đổi source. Clear button reset. Test query có/không kết quả và casing.

### Bước 4 – State branches

Tách source empty và filtered empty, mỗi view có message/action khác. Thêm loading/
error fake để hiểu branch. Không overlay mâu thuẫn.

### Bước 5 – List/grid responsive

LayoutBuilder width<700 List, >=700 GridView.builder với maxCrossAxisExtent hoặc
count phù hợp. Test text scale/card extent. Không dùng Wrap cho 100 cards.

### Bước 6 – Navigation shell nhập môn

NavigationBar hai destination Tasks/Profile, state selectedIndex. Không trộn Navigator
chi tiết; Bài 13 xử lý stack. Giữ hoặc reset scroll và ghi quyết định.

### Bước 7 – Test/chất lượng

Widget tests: initial items, enterText, no-result, clear, drag/scroll, dismiss, width
branches, no exception. Format/analyze/test; performance observation debug/profile.

## 4. KIỂM THỬ

0/1/100/500 item; tên dài; duplicate titles/id unique; query spaces/case; delete giữa;
undo mở rộng; 699/700; text scale; tab switch; controller disposed. Expected/actual.

## 5. LỖI VÀ DEBUG

Unbounded viewport; nested scroll; key duplicate/index; Dismissible removed still in
tree do source chưa update; setState builder; shrinkWrap; filter source destructively;
controller leak; Grid overflow. Chẩn đoán constraints→identity→state owner.

## 6. BÀI TẬP MỞ RỘNG

Filter chips/sort; debounce; undo SnackBar; pagination fake; SliverAppBar+SliverList;
scroll restoration; semantics item count; performance before/after.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | sạch | multi-state/widget tests |
| Lazy list/grid | 25 | builder/scroll đúng | responsive/performance |
| Search/states | 20 | filter/empty đúng | clear/loading/error |
| Identity/delete | 15 | key id/delete đúng | state/undo test |
| Layout/navigation | 10 | branches/shell | scale/position giữ đúng |
| Tổ chức/tài liệu | 10 | tách widget/matrix | evidence build/Inspector |
| Mở rộng | 5 | một | có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Nộp source/test, state tree, screenshots empty/no-result/list/grid, log lazy observation
và analyzer. Sliver hoặc separate List/Grid đều đúng nếu một scroll owner và test.
Tự trả lời: builder gọi khi nào, key đại diện gì, source/filter khác nhau ra sao,
delete theo id ở đâu và branch width nào.
