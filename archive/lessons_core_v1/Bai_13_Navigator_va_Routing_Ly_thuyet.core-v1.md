# BÀI 13 – NAVIGATOR VÀ ROUTING

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | State/architecture Bài 08; list Bài 11; form/result Bài 12 |
| Công cụ | Flutter 3.44.x, back button/emulator, widget tests |
| Sản phẩm | App nhiều màn hình danh sách–chi tiết–thêm–sửa, truyền và nhận TaskItem |
| Vị trí | Tổ chức user flow trước persistence và network |

## 2. CÂU CHUYỆN MỞ ĐẦU

Nhóm đặt danh sách, chi tiết và form trong một screen với nhiều bool `showForm`,
`showDetail`. Back của Android đóng app thay vì quay danh sách; edit xong list không
cập nhật; context của dialog cố push nhưng không có Navigator. UI state đang mô phỏng
một navigation stack bằng tay.

Mỗi màn hình/điểm đến cần một route; Navigator quản stack. Push thêm công việc phía
trước; pop quay lại và có thể mang result. Cuối bài, flow khớp back behavior và typed
data, đồng thời người học hiểu named routes chỉ để đọc code/so sánh, không mặc định mới.

## 3. MỤC TIÊU

- Nhận biết screen, route, Navigator, stack, MaterialPageRoute, push/pop.
- Giải thích BuildContext, truyền constructor, Future result và back.
- Áp dụng add/edit/detail, mounted sau await, result/cancel.
- Phân tích stack qua thời điểm, lỗi context/double navigation và route ownership.
- So sánh imperative, named routes và declarative router/deep link.

## 4. BẢN ĐỒ KIẾN THỨC

```text
MaterialApp → Navigator
Stack: [Home] --push Detail--> [Home, Detail]
                  --push Edit--> [Home, Detail, Edit]
Edit --pop(Task)--> Detail/Home await result
Back --pop(null)--> previous
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
if (_showForm) return TaskFormScreen();
if (_selectedTask != null) return TaskDetailScreen();
return TaskList();
```

Đây là conditional UI, không route stack. System back/deep link/history/result phải
tự phát minh. Dùng được cho subview/tab nhỏ, nhưng full-screen user flow cần Navigator.

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Screen và route

Screen là khái niệm UI; Route quản một entry trong Navigator, transition/lifecycle/
result. MaterialPageRoute xây screen và Material transition. Không mọi widget là route;
dialog/bottom sheet có route đặc biệt nhưng API cấp cao che chi tiết.

### 6.2. Navigation stack

Stack LIFO: push lên đỉnh, pop đỉnh. Route dưới thường còn state. `canPop` cho biết
có route trước; `maybePop` tôn trọng route handling. Không pop root tùy tiện.

### 6.3. Push và pop

```dart
await Navigator.of(context).push<void>(
  MaterialPageRoute(builder: (_) => TaskDetailScreen(task: task)),
);
```

Push trả Future hoàn thành khi route pop. `pop(context)` không phải “đi đến Home”; nó
loại top. `pushReplacement` thay top (login→home), `popUntil` cho flow có chủ đích;
không dùng để vá stack không hiểu.

### 6.4. Truyền dữ liệu sang màn hình

Constructor typed là rõ nhất cho app nhỏ:

```dart
MaterialPageRoute(builder: (_) => TaskDetailScreen(task: task))
```

Screen khai báo `required TaskItem`; compiler bảo vệ. Không dùng global selectedTask
hoặc Map arguments dynamic nếu không cần. Truyền id thay object khi screen phải load
fresh/URL; lựa chọn theo ownership/data consistency.

### 6.5. Nhận kết quả trả về

```dart
final result = await Navigator.of(context).push<TaskItem>(route);
if (result == null || !context.mounted) return;
setState(() => _upsert(result));
```

Generic `<TaskItem>` mô tả result. Null là cancel/back. Sau await context/state có
thể unmounted; kiểm tra. Screen form `Navigator.pop(context, task)`.

### 6.6. Add và edit dùng chung form

`initialTask:null` = add; có task = edit/prefill/giữ id. Owner upsert theo id, không
theo index capture trước await. Detail có thể trả updated task tiếp về Home hoặc
Home mở edit trực tiếp; vẽ contract từng route để không result chain mơ hồ.

### 6.7. BuildContext và Navigator

Context là vị trí tree. `Navigator.of(context)` tìm ancestor gần nhất. Context phía
trên MaterialApp hoặc trong nested Navigator khác gây không tìm thấy/đi nhầm stack.
Builder tạo context dưới widget cần. Không lưu context trong service; truyền callback/result.

### 6.8. Back và PopScope

System back yêu cầu route pop; form dirty có thể canPop/PopScope để xác nhận. Predictive
back có yêu cầu lifecycle mới; dùng API baseline/tài liệu chính thức, không mẫu
WillPopScope cũ khi deprecated. Không chặn back vô lý; cung cấp discard/save choices.

### 6.9. Named routes

MaterialApp routes/pushNamed ánh tên String sang builder; route arguments thường cast.
Flutter docs không còn khuyến nghị named routes cho đa số app mới do giới hạn deep
link/web restoration/type safety. Học để đọc code và hiểu registry, không coi mặc định.

### 6.10. Declarative routing và deep linking

Router API/packages biểu diễn pages theo app state, phù hợp URL/web/deep link/nested
navigation/auth redirects. Đổi lại nhiều khái niệm/config. Deep link mở trực tiếp
`/tasks/42`, đòi parse URL, load id và back stack hợp lý. Khóa chỉ thiết kế sơ đồ,
không bắt package.

### 6.11. Nested navigation

Mỗi tab có thể có Navigator riêng để giữ stack; `Navigator.of` gần nhất có thể khác
rootNavigator. Đây là nâng cao. NavigationBar selectedIndex không tự là route stack.
Không nested nếu app chỉ một stack.

### 6.12. Navigation side effects và double tap

Push trong build gây lặp; thực hiện callback/listener có guard. Async button double tap
tạo hai route; disable/flag/debounce phù hợp. Sau pop result, tránh setState nếu owner
đã dispose. Analytics observer không nên thay đổi flow.

### 6.13. Testing navigation

Pump MaterialApp; tap; pumpAndSettle; expect screen; enter form/pop; expect updated
list. Test cancel/back, result, dirty confirm. Không chỉ test Navigator mock; widget
test chứng minh route + UI contract.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
Future<void> _openForm([TaskItem? initial]) async {
  final result = await Navigator.of(context).push<TaskItem>(
    MaterialPageRoute(
      builder: (_) => TaskFormScreen(initialTask: initial),
    ),
  );
  if (result == null || !mounted) return;
  setState(() {
    final index = _tasks.indexWhere((task) => task.id == result.id);
    if (index < 0) {
      _tasks = [..._tasks, result];
    } else {
      _tasks = [..._tasks]..[index] = result;
    }
  });
}
```

Future result typed; cancel early; identity theo id; immutable list update. Save
persistence sẽ thêm Bài 14 sau state update/transaction policy.

## 8. VÍ DỤ HƯỚNG DẪN

Push detail; pass task; pop; form add result; edit/upsert; dirty back; test; vẽ named
route tương đương và chỉ ra cast/deep-link hạn chế; thiết kế URL `/tasks/:id` trên giấy.

## 9. PHÂN TÍCH MÃ

Tap item→push Detail, stack 2; tap edit→push Form, stack3; submit→pop Task, Detail
await; Detail có thể pop updated Task, Home await→upsert→build. Cancel returns null,
không mutate. Mỗi await là ranh giới lifecycle.

## 10. SO SÁNH

| Cách | Điểm mạnh | Hạn chế | Khi dùng |
|---|---|---|---|
| MaterialPageRoute | typed constructor, trực tiếp | URL/deep link scale hạn chế | app nhỏ/flow thẳng |
| named routes | registry/tên chung | String/cast, docs không khuyến nghị đa số app | đọc app cũ/demo |
| Router/declarative | URL/deep link/state sync | cấu hình/learning | web/app flow phức tạp |
| conditional subview | đơn giản trong screen | không stack/system back | tab/panel nhỏ |

## 11. LỖI THƯỜNG GẶP

Context không có Navigator; context nested sai; dùng context sau await; pop root/hai
lần; push trong build; `home` cùng `initialRoute`; cast arguments lỗi; update theo
index cũ; result null bị `!`; double tap push; dirty form mất dữ liệu.

## 12. GHI NHỚ

Navigator là stack; route khác screen widget; push Future hoàn thành khi pop; constructor
typed; null cancel; mounted sau await; id identity; named routes không mặc định mới;
deep link cần declarative thinking; test back/result.

## 13. CÂU HỎI

1. Push trả gì? **Future của result.**
2. Pop có luôn về Home? **Không, bỏ top.**
3. Vì sao result nullable? **Cancel/back không dữ liệu.**
4. Context nào tìm Navigator? **Context dưới Navigator mong muốn.**
5. Named routes có còn mặc định khuyến nghị? **Không cho đa số app.**
6. Edit update theo gì? **Stable id.**

## 14. BÀI TẬP BỐN MỨC

Push/pop; sửa context/result; add/edit/detail; mở rộng dirty PopScope, nested tab
sketch, typed route helper, deep-link design, navigation widget tests.

## 15. KẾT NỐI BÀI TIẾP THEO

Flow nhiều màn hình đúng, nhưng đóng app làm `_tasks` mất. Bài 14 đặt repository lên
persistent storage, JSON/version/migration và load lúc khởi động.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Stack 4 snapshots; sequence add/edit result; context ancestor tree; routing decision.
Tự học bằng vẽ stack trước code. Sẵn sàng khi system back/cancel/result đều có test
và không dùng global selected object.
