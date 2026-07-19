---
marp: true
theme: default
paginate: true
header: 'Bài 13 – Navigator và Routing: Mê cung Màn hình'
footer: 'Học phần Dart & Flutter cơ bản | Giảng viên: [Tên Giảng Viên]'
style: |
  section { font-size: 26px; }
  h1 { font-size: 48px; color: #02569B; }
  h2 { font-size: 38px; color: #0175C2; }
  h3 { font-size: 32px; color: #1565C0; }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  .highlight { background-color: #e3f2fd; padding: 10px; border-left: 5px solid #02569B; }
  code { font-size: 22px; }
---

# Bài 13: Điều hướng Ứng dụng (Navigation)
**Navigator, Định Tuyến (Routing), Truyền Dữ Liệu và Deep Links**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Đã nắm vững Quản lý State, Cấu trúc Dữ liệu và các Widget cơ bản.

**Sản phẩm đạt được:** 
- Phá bỏ giới hạn "Một màn hình duy nhất". App của bạn sẽ bay nhảy giữa hàng chục màn hình.
- Xử lý mượt mà việc Click vào 1 Công việc $\rightarrow$ Nhảy sang Trang Chi tiết $\rightarrow$ Bấm Edit để Mở Form $\rightarrow$ Bấm Lưu và Quay Về Cập nhật.
- Hiểu được ma thuật của "Đường Dẫn Sâu" (Deep Link). Bấm Link từ Website, tự động bật App và vào thẳng Màn hình ẩn.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh (Thảm họa Chuyển Màn Hình):**
Minh làm App Quản lý công việc. Có 3 nút ở dưới cùng (Home, List, Profile).
- Đang ở List. Minh bấm vào xem Chi tiết Công việc.
- Ở màn hình Chi tiết, Minh bấm Xóa công việc. App kêu "Đã xóa!".
- Sau đó, Minh viết lệnh: "Hãy mở lại Màn hình List".
- Lạ thay, khi Minh bấm nút Back trên điện thoại, nó lại lùi về Màn hình Chi Tiết (Của cái Công việc ĐÃ BỊ XÓA) - Văng App!
- Bấm Back tiếp, nó lại lui về màn hình List, rồi lui về màn hình Home, rồi lui lùi lùi mãi không thoát được App (Vì Minh đã bấm quá nhiều nút).

$\rightarrow$ **Giải pháp:** Flutter quản lý màn hình theo dạng Ngăn Xếp (Stack - Chồng Đĩa). Phải hiểu được Luật Chồng Đĩa: Đẩy vào (`push`) và Rút ra (`pop`). Đừng lạm dụng đè đĩa lung tung.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Navigator Cơ bản:** Nắm vững Khái niệm Ngăn xếp (Stack) và các Lệnh `push`, `pop`, `pushReplacement`.
- **Dữ liệu xuyên không:** Truyền Biến (Arguments) đi và Trả Kết Quả (Result) về giữa 2 Màn hình.
- **Top-Level Tab:** Hiểu tại sao bấm Chuyển Tab (Bottom Navigation Bar) TUYỆT ĐỐI KHÔNG ĐƯỢC DÙNG `push`.
- **Nguồn Dữ Liệu Duy Nhất:** Xử lý triệt để Lỗi "Sửa ở Màn hình Chi tiết nhưng Màn hình Danh sách không cập nhật".
- **Deep Link:** Hiểu khái niệm Routing Khai báo (Declarative Routing - Web URL).

---

## 4. `NAVIGATOR` VÀ QUY LUẬT CHỒNG ĐĨA (STACK)

Tưởng tượng các màn hình của bạn là những cái Đĩa. App bắt đầu với 1 Đĩa duy nhất: Màn hình Home.

- Lệnh **`push` (Thêm đĩa):** Đặt thêm Màn hình B đè lên Màn hình A.
  *Ngăn xếp:* `[Home, Danh_Sach]`
- Lệnh **`pop` (Rút đĩa):** Khi bạn bấm nút Back (Trở về). Flutter sẽ gỡ bỏ cái đĩa trên cùng vứt đi.
  *Ngăn xếp:* `[Home]`

**Lệnh cấm kỵ của Lính Mới:** Đang ở Màn hình Danh sách, Bấm nút Xóa, và xài lệnh `push(Danh_Sach)`.
$\rightarrow$ Bạn vừa đặt 1 cái Danh Sách đè lên 1 cái Danh Sách. Bấm Back sẽ sinh ảo giác "Không thoát được".
$\rightarrow$ Lệnh đúng: Bấm Xóa $\rightarrow$ `pop()` (Rút màn hình hiện tại ra, để lòi Màn hình Danh sách cũ ở dưới lên).

---

## 5. CÁCH LÀM: BAY SANG MÀN HÌNH KHÁC (`PUSH`)

Cách thông dụng nhất: `MaterialPageRoute`. Chuyển cảnh có Hiệu ứng Trượt đẹp mắt.

```dart
// Bấm vào 1 Item trong Danh Sách
void _moChiTietTask() {
  Navigator.of(context).push( // ĐẨY ĐĨA LÊN!
    MaterialPageRoute(
      builder: (context) => TaskDetailPage(taskId: task.id), // Nơi cần đến
    ),
  );
}
```
*Mẹo:* Hàm `push` bản chất là BẤT ĐỒNG BỘ (`Future`). Khi bạn Đẩy Màn Hình B lên, hệ thống sẽ tạm dừng ở đây và "Chờ" cho đến khi Màn hình B Bị Rút Ra (Pop) thì nó mới chạy tiếp.

---

## 6. CÁCH LÀM: QUAY VỀ VÀ TRẢ KẾT QUẢ (`POP`)

Giả sử Màn Hình B là một cái Form. Bấm nút Lưu xong thì Quay về Màn Hình A.

**Ở Màn hình B (Chỗ Nút Lưu):**
```dart
// Rút đĩa trên cùng (Màn hình B) ra khỏi Stack.
// Đồng thời, Cầm theo một Gói Hàng (Result) vứt ngược về cho Màn Hình A!
Navigator.of(context).pop('ĐÃ LƯU THÀNH CÔNG'); 
```

**Ở Màn hình A (Chỗ Nút Bấm):**
```dart
// 1. Phải có chữ await để ĐỢI Màn hình B quay về
final ketQua = await Navigator.of(context).push(
  MaterialPageRoute(builder: (context) => FormPage()),
);

// 2. Chạy tới đây nghĩa là B đã Pop!
if (ketQua == 'ĐÃ LƯU THÀNH CÔNG') {
  // 3. Tải lại Dữ Liệu thôi!
  taiLaiDanhSach(); 
}
```

---

## 7. TRUYỀN DỮ LIỆU: TRUYỀN ID HAY TRUYỀN CẢ OBJECT?

Khi từ Danh sách nhảy sang Chi Tiết. Bạn nên truyền gì?
```dart
// Cách 1: Truyền Id (KHUYÊN DÙNG)
TaskDetailPage(taskId: 'T01') 

// Cách 2: Truyền cả Cục Dữ Liệu
TaskDetailPage(task: TaskItem(id: 'T01', title: 'Học bài'))
```
**Tại sao Cách 1 Tốt Hơn?**
Cách 2 chạy nhanh hơn (Đỡ phải load lại). NHƯNG rất dễ gây Lỗi Lệch Dữ Liệu (Stale Data). Nếu dữ liệu Task đã bị đổi, màn hình Chi Tiết của bạn vẫn giữ khư khư bản copy cũ mềm.
Truyền `Id` giúp Màn hình Chi tiết tự đi móc dữ liệu mới nhất (Single Source of Truth). Hỗ trợ làm Deep Link rất tốt.

---

## 8. ĐIỀU HƯỚNG THANH CÔNG CỤ ĐÁY (BOTTOM TABS)

Tuyệt đối KHÔNG DÙNG `Navigator.push` khi người dùng bấm vào các Tab dưới đáy màn hình!

Nếu bạn dùng `push`, cứ mỗi lần bấm Tab nó lại đẻ ra 1 màn hình mới, xếp cao như núi (Càng bấm càng lag, và Bấm Back nó sẽ chạy ngược qua 10 cái Tab vừa bấm).

**Giải pháp: Dùng `IndexedStack`**
```dart
int _selectedIndex = 0; // Biến State cục bộ

// Màn hình chính (Shell)
Scaffold(
  body: IndexedStack(
    index: _selectedIndex, // Chọn Tab nào?
    children: [ DashboardPage(), TaskListPage(), ProfilePage() ],
  ),
  bottomNavigationBar: BottomNavigationBar(
    currentIndex: _selectedIndex,
    onTap: (index) => setState(() => _selectedIndex = index), // CHỈ SETSTATE!
  )
)
```

---

## 9. QUYỀN SỞ HỮU DỮ LIỆU VÀ GIAO TIẾP (SINGLE SOURCE OF TRUTH)

*Bài toán kinh điển:* Đang xem Danh sách (A) $\rightarrow$ Vào Chi tiết (B) $\rightarrow$ Bấm Sửa, qua Form (C) $\rightarrow$ Sửa tên từ "Cũ" thành "Mới" $\rightarrow$ Lưu (C) $\rightarrow$ Pop về Chi Tiết (B).
Lúc này Màn Hình Chi Tiết (B) vẫn hiển thị tên "Cũ". Tại sao?

**Vì Không có Cội Nguồn Dữ Liệu!**
- Trang A, Trang B, Trang C độc lập nhau. Sửa ở C thì B không biết.
- **Giải pháp Routing:**
  - Form (C) lưu API thành công $\rightarrow$ `pop(TaskUpdated('T01'))`.
  - Detail (B) nhận `TaskUpdated`, gọi API/Database tải lại Data gốc $\rightarrow$ Dữ liệu trên B thành "Mới".
  - Detail (B) lại Bấm Back (`pop`) $\rightarrow$ Truyền Result ngược lại cho List (A).
  - List (A) cũng tải lại Database!

---

## 10. `ROUTING` CÓ ĐỊNH DANH (NAMED ROUTES) - NAVIGATOR 1.0

Thay vì viết hàm `MaterialPageRoute` dài loằng ngoằng, bạn có thể đặt TÊN cho các màn hình.

```dart
// Khai báo lúc khởi động App (Trong main.dart)
MaterialApp(
  routes: {
    '/home': (context) => HomePage(),
    '/detail': (context) => DetailPage(),
  },
)

// Chỗ dùng
Navigator.of(context).pushNamed('/detail');
```
*Nhược điểm:* Khó truyền dữ liệu phức tạp (`Arguments` hay bị lỗi Ép Kiểu). Gặp mấy cái Link rườm rà như `/task/123/edit` là Navigator 1.0 "bó tay".

---

## 11. ĐƯỜNG DẪN Sâu (DEEP LINKS) & ROUTER (NAVIGATOR 2.0)

**Deep Link là gì?**
Bạn chát với bạn bè: `https://student.edu/tasks/T01`. Bạn bè bấm vào link, máy tự động mở App của bạn và NHẢY THẲNG VÀO màn hình Chi Tiết của Task `T01`. (Vượt qua màn hình Đăng Nhập, Màn hình Trang Chủ).

**Cạm bẫy Lịch sử (Back Stack):**
Khi App mở thẳng màn hình Chi Tiết. Nếu user bấm Nút Back, họ sẽ văng khỏi App!
Trải nghiệm ĐÚNG phải là: Bấm Back $\rightarrow$ Về Màn hình Danh sách $\rightarrow$ Về Trang chủ $\rightarrow$ Mới thoát App.

$\rightarrow$ Để làm được điều kỳ diệu này, thế giới xài **Router API (Khai báo - Declarative)** bằng các thư viện như `go_router`. (Nó sẽ lo từ A-Z vụ sắp xếp chồng đĩa từ URL Web).

---

## 12. CÁC LOẠI LỖI THƯỜNG GẶP KHI CHUYỂN CẢNH

**1. Navigator operation requested with a context that does not include a Navigator:**
$\rightarrow$ Lệnh gọi `Navigator.of(context)` nằm quá CAO trên cây gia phả. Ví dụ: Đặt ở ngay trong hàm `build` của `MyApp` (Chưa hề có `MaterialApp` để cung cấp Navigator).
$\rightarrow$ Sửa: Lệnh chuyển cảnh chỉ dùng bên TRONG màn hình con.

**2. Type 'Null' is not a subtype of 'MyResultObject'**
$\rightarrow$ Lệnh `push` chờ trả về kết quả kiểu `MyResultObject`. Nhưng User không bấm Lưu, User lướt mép điện thoại để Bấm Back! Lúc đó `pop()` tự động kích hoạt và ném ra kết quả `null` (Bị Hủy). Lỗi văng App vì không bắt trường hợp `null`.

**3. Màn hình tối thui / Không thoát được App**
$\rightarrow$ Viết Lệnh `pushReplacement` đè lên Root thay vì `pop`. Rối loạn Tiền Đình Stack!

---

## 13. KIẾN THỨC CẦN GHI NHỚ

- Ứng dụng Flutter di chuyển bằng cách Xếp Đĩa (Stack): `push` (Chồng lên), `pop` (Rút đĩa hiện tại ra).
- Mọi Màn hình đi kèm Form (Giao dịch) đều phải chờ Dữ liệu Trả về (Result) bằng cú pháp `await Navigator.push...`. Nhận Result xong thì Tải lại (Refresh) dữ liệu.
- Tab bar (Bottom Navigation) dùng `IndexedStack`, cấm dùng `push`.
- Truyền `Id` thay vì truyền Nguyên Cục Object.
- Navigator 1.0 (Push, Pop) đủ xài cho 80% trường hợp. Nếu làm App to, có Share Link Web, URL như `/task/123` thì hãy tìm hiểu `go_router` (Navigator 2.0).

---

## 14. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Làm sao để bấm nút Xóa Công Việc, sau đó Quay lại Màn hình Danh sách và Danh sách tự động biết để Xóa mục đó đi?
*Đáp án:* 
- Màn hình Chi tiết gọi lệnh `Navigator.of(context).pop(true)`. 
- Màn hình Danh sách bắt sự kiện bằng `final isDeleted = await Navigator.push(...)`. Kiểm tra nếu `isDeleted == true` thì gọi hàm `_layLaiDanhSach()` từ Database!

**Câu 2:** Lệnh `pushReplacement` dùng khi nào?
*Đáp án:* Dùng khi Đăng Nhập. Bấm nút "Đăng Nhập Thành Công", bạn KHÔNG MUỐN người dùng bấm Nút Back lùi lại màn hình Đăng Nhập cũ. Bạn Đẩy màn hình Home lên, đồng thời Hủy diệt (Replace) luôn Màn hình Đăng Nhập phía dưới!

---

## 15. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Mô phỏng chuỗi lệnh: push, push, pop, pushReplacement. Hãy viết ra danh sách Stack màn hình còn lại cuối cùng.
- **Mức 2 (Vận dụng):** Dựng Màn hình A có 1 con số 0. Bấm Nút $\rightarrow$ Sang Màn B có Form chọn số. Bấm số 5 $\rightarrow$ Quay về màn A và Số 0 đổi thành Số 5.
- **Mức 3 (Phân tích):** Bắt lỗi "Stale Data". Một App có Dashboard hiện số Công việc (5). Task List hiển thị (5) mục. Chui vào 1 mục Xóa. Bấm pop về. Task List tải lại còn (4). Bấm pop tiếp về Dashboard, Dashboard VẪN HIỂN THỊ (5). Đề xuất cách sửa bằng Callback/Result.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 13):** Ghép nối toàn bộ Student Life Companion: Có Bottom Tab. Từ Tab Danh sách nhảy vào Chi Tiết. Từ Chi tiết nhảy vào Form Sửa. Sửa xong tự Cập nhật dọc toàn bộ Đường Về. App đã Chạy hoàn thiện!

---

## 16. KẾT NỐI VỚI BÀI TIẾP THEO

- Chúc mừng! Bạn đã code xong 1 cái Ứng dụng Quản lý Công việc hoàn chỉnh. Có Thêm, Sửa, Xóa, Lọc, Cuộn mượt mà, Chuyển cảnh vèo vèo.
- Tự hào đưa cho bạn bè xem. Chơi đùa 10 phút...
- Bất ngờ Tắt Ứng dụng, Vuốt Đóng App. Bật lên lại... Mọi công việc **BAY SẠCH SẼ!** Tờ giấy trắng. App như bị mất trí nhớ!

$\rightarrow$ Tại sao? Dữ liệu của bạn nãy giờ toàn bộ Lưu Trong RAM (Memory). Tắt máy là Mất.
$\rightarrow$ Bài 14 sẽ trao cho bạn Sức mạnh Vĩnh Cửu: **Lưu Trữ Bền Vững (Persistence) - Ghi dữ liệu trực tiếp vào Ổ cứng điện thoại (SharedPreferences, Database) và Kiến trúc Isolate/Event Loop của Dart!**
