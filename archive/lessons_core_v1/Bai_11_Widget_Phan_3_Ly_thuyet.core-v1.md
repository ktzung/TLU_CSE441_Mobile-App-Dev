# BÀI 11 – WIDGET CĂN BẢN, PHẦN 3: DANH SÁCH VÀ CUỘN

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | Widget/theme Bài 09; constraints/responsive Bài 10 |
| Công cụ | Flutter 3.44.x, Inspector/performance overlay, widget tests |
| Sản phẩm | Danh sách 100 task có lazy builder, search, empty state và list/grid thích ứng |
| Vị trí | Hiển thị dữ liệu động trước form/input Bài 12 |

## 2. CÂU CHUYỆN MỞ ĐẦU

An nhập 200 nhiệm vụ giả để demo. Nhóm đặt 200 TaskTile trong Column rồi bọc
SingleChildScrollView. Mọi tile được build ngay, tìm kiếm làm cả cây rebuild, và một
ListView lồng thêm báo unbounded height. Khi xóa item giữa, checkbox dường như chuyển
sang task khác vì key theo index.

Danh sách dài cần scroll owner rõ, xây phần tử khi cần và identity ổn định. Khi dữ
liệu rỗng, màn hình không được trắng bí ẩn. Cuối bài, nhóm chọn đúng ListView/GridView/
SingleChildScrollView, dùng builder/key và thiết kế loading/empty/data states.

## 3. MỤC TIÊU

- Nhận biết ListView, GridView, SingleChildScrollView, builder/separated, sliver ở mức nhập môn.
- Giải thích lazy building, scroll constraints, key/identity và empty state.
- Áp dụng search/filter, list-grid responsive, NavigationBar/Drawer shell.
- Phân tích nested scroll, unbounded height, state loss và performance.
- Tạo/test danh sách động với dữ liệu rỗng/dài và thao tác xóa đúng id.

## 4. BẢN ĐỒ KIẾN THỨC

```text
Nội dung ngắn khác loại → SingleChildScrollView + Column
Danh sách dài một chiều → ListView.builder/separated
Lưới → GridView.builder
Nhiều vùng cuộn chung → CustomScrollView + Slivers (nhập môn)
Data states → loading | error | empty | content
Item identity → ValueKey(domain id)
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
SingleChildScrollView(
  child: Column(
    children: tasks.map((task) => TaskTile(task: task)).toList(),
  ),
)
```

Tất cả task được map/build; phù hợp nội dung ngắn, không list dài. Thêm ListView trong
Column/scroll tạo hai scroll owners và constraints mâu thuẫn. Ta cần builder lazy và
một viewport sở hữu cuộn.

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Scrollable, viewport và lazy building

Viewport chỉ hiển thị vùng nhìn thấy; builder tạo children khi viewport cần và có
thể dispose/recycle element ngoài vùng tùy keep-alive. Lazy giảm build/memory ban đầu,
không tự tối ưu logic nặng trong item. Không thực hiện network/image decode tùy tiện trong build.

### 6.2. ListView constructors

`ListView(children:...)` phù hợp ít child đã biết. `ListView.builder` danh sách dài.
`ListView.separated` thêm separator không trộn Divider vào item count.

```dart
ListView.separated(
  itemCount: tasks.length,
  itemBuilder: (_, index) => TaskTile(
    key: ValueKey(tasks[index].id), task: tasks[index]),
  separatorBuilder: (_, _) => const Divider(height: 1),
)
```

`itemCount` giúp extent/semantics và tránh builder vô hạn. Index là vị trí hiện tại,
không identity domain.

### 6.3. GridView

Grid dùng delegate: fixed crossAxisCount hoặc maxCrossAxisExtent thích ứng. Card cần
childAspectRatio/mainAxisExtent phù hợp content; fixed ratio có thể overflow text
lớn. Grid builder lazy tương tự List. Không dùng Grid chỉ để “đẹp” nếu thứ tự đọc/
so sánh dọc quan trọng.

### 6.4. SingleChildScrollView

Phù hợp một child thường Column với nội dung ngắn và cần scroll khi màn hình nhỏ/
keyboard. Nó build toàn child. Không dùng cho hàng trăm item. Expanded trong scroll
axis unbounded gây lỗi như Bài 10.

### 6.5. Sliver nhập môn

CustomScrollView phối hợp SliverAppBar, SliverToBoxAdapter, SliverList/Grid trong một
scroll. Dùng khi dashboard header + list cần chung scroll, tránh nested scroll. Sliver
là giao thức layout cho vùng cuộn; người mới chỉ cần mẫu cụ thể, không custom sliver.

### 6.6. Key và identity

Framework ghép widget mới với element cũ theo type/vị trí và key. Khi list reorder/
delete, stateful rows cần ValueKey(id) ổn định. Key(index) thay theo vị trí nên không
giữ identity task. GlobalKey nặng/unique toàn tree; không dùng cho list item thông thường.

### 6.7. Search/filter

Query là state; filtered list là derived data. Chuẩn hóa trim/lowercase, không mutate
source. Với nhỏ, tính trong build/helper được; lớn, debounce/index/backend. TextField
controller cần dispose nếu dùng. Empty do filter khác empty source—thông điệp/action khác.

### 6.8. Data states

Loading: indicator/skeleton có label; error: lý do thân thiện + retry; empty source:
giải thích và CTA thêm; no search results: hiện query + clear filter; content: list.
Không hiển thị list cũ và full-screen loading mâu thuẫn nếu không chủ đích refresh.

### 6.9. Dismissible và item action

Dismissible cần key ổn định, background/confirmDismiss nếu destructive, onDismissed
cập nhật source ngay. Nếu repository save fail, cần rollback/SnackBar tùy kiến trúc.
Không xóa theo index capture sau async/reorder; dùng id.

### 6.10. NavigationBar và Drawer

NavigationBar cho 3–5 top destinations, Drawer nhiều destination phụ. Đây là chuyển
vùng cấp cao, khác Navigator stack Bài 13. Chọn dựa information architecture; không
dùng cả hai cho cùng destinations. Giữ state tab có thể dùng IndexedStack/architecture
phù hợp; bài này giới thiệu shell.

### 6.11. Performance và itemExtent

`itemExtent/prototypeItem` giúp viewport tính vị trí nếu chiều cao đồng nhất. Const,
repaint boundaries và image caching chỉ tối ưu khi đo. Tránh `shrinkWrap:true` cho
list dài vì phải đo nhiều child; shrinkWrap là công cụ layout, không fix mặc định.

### 6.12. ScrollController

Dùng để đọc/jump/animate và pagination threshold; tạo State, dispose. Không gọi
animate trước attach; kiểm tra `hasClients`. PageStorageKey có thể giữ position theo
route/tab; chỉ thêm khi có yêu cầu.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
Widget buildTaskContent(List<TaskItem> filtered) {
  if (_isLoading) return const Center(child: CircularProgressIndicator());
  if (_error != null) return ErrorView(message: _error!, onRetry: _load);
  if (_tasks.isEmpty) return EmptyTasks(onAdd: _openForm);
  if (filtered.isEmpty) return NoSearchResults(query: _query, onClear: _clear);
  return ListView.separated(
    itemCount: filtered.length,
    itemBuilder: (_, index) {
      final task = filtered[index];
      return TaskTile(key: ValueKey(task.id), task: task);
    },
    separatorBuilder: (_, _) => const Divider(height: 1),
  );
}
```

Thứ tự state quan trọng: source empty khác filter empty. Key theo id. Builder không
thay state hoặc fetch.

## 8. VÍ DỤ HƯỚNG DẪN

Column 100 items đo baseline; chuyển ListView.builder; thêm ValueKey và xóa giữa;
search/clear; empty/no-result; LayoutBuilder list/grid; CustomScrollView header+list;
widget test scroll/tap/state.

## 9. PHÂN TÍCH MÃ

Query event→setState query→derive filtered→build state branch→viewport gọi builder
cho visible indexes→TaskTile. Delete event truyền id→owner tạo list mới→rebuild; key
giúp framework map remaining elements đúng task.

## 10. SO SÁNH

| Nhu cầu | Chọn | Tránh |
|---|---|---|
| ít nội dung khác loại | SingleChildScrollView | list dài |
| list dài | ListView.builder | map all Column |
| lưới | GridView.builder | Row/Wrap hàng trăm item |
| header+list chung scroll | Slivers | nested vertical lists |
| identity item | ValueKey(id) | index/random key |
| list trong Column bounded | Expanded ListView | shrinkWrap mặc định |

## 11. LỖI THƯỜNG GẶP

Vertical viewport unbounded; nested scroll; state nhảy vì key index/missing; duplicate
key; setState trong builder; controller không dispose; shrinkWrap list lớn; Dismissible
source không cập nhật; empty state trắng; filter mutate source.

## 12. GHI NHỚ

Một scroll owner; builder cho dữ liệu dài; key là identity; index không identity;
empty/error/loading là UI bắt buộc; search result là derived; list/grid theo content;
đo trước tối ưu.

## 13. CÂU HỎI

1. Builder có tạo hết item ngay? **Không, theo nhu cầu viewport.**
2. Vì sao key id? **Ổn định qua reorder/delete.**
3. ShrinkWrap có miễn phí? **Không, có thể đo nhiều child.**
4. Empty source và no result giống nhau? **Không về nguyên nhân/action.**
5. SingleChildScrollView khi nào? **Nội dung ngắn một child.**
6. Dismiss xóa theo index rủi ro gì? **Index đổi sau async/reorder.**

## 14. BÀI TẬP BỐN MỨC

Builder/separator; sửa unbounded/key; search/empty; mở rộng list-grid, sliver header,
scroll restoration, pagination fake, performance measure, undo delete.

## 15. KẾT NỐI BÀI TIẾP THEO

Người dùng xem/lọc được task nhưng chưa tạo dữ liệu hợp lệ. Bài 12 xây tương tác,
controller, Form/validator/focus và phản hồi.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Viewport lazy items; key before/after delete; data-state tree; scroll decision table.
Tự học bằng Inspector/log builder counts. Sẵn sàng khi 500 item không cần build all,
xóa giữa không chuyển state và empty/no-result có action đúng.
