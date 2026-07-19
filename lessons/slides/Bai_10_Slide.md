---
marp: true
theme: default
paginate: true
header: 'Bài 10 – Widget phần 2: Bố cục thích ứng và Cuộn nâng cao'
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

# Bài 10: Widget Cơ bản (Phần 2)
**Thiết kế Thích ứng (Responsive), Danh sách (List) và Nghệ thuật Cuộn (Sliver)**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Thành thạo Row, Column, Stack, Expanded và hiểu rõ Ràng buộc (Constraints) ở Bài 09.

**Sản phẩm đạt được:** 
- Xây dựng Dashboard (Bảng điều khiển) Tự Động Biến Hình: Hiện 1 cột trên Điện thoại, 2 cột trên Tablet và Menu ngang trên Desktop.
- Hiển thị danh sách 10.000 công việc cuộn siêu mượt mà không Lag.
- Trở thành "Ma thuật gia" điều khiển các hiệu ứng Cuộn phức tạp với `CustomScrollView` và `Sliver`.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh:**
- Minh hoàn thiện Dashboard cho điện thoại. Giao diện 1 Cột trải dài từ trên xuống dưới rất đẹp.
- Khi người dùng cài App lên chiếc máy tính bảng iPad màn hình to chà bá. Dashboard của Minh kéo giãn ra hai bên, nhìn trắng bóc, trống hoác rất xấu xí!

**Khủng hoảng Kích thước:**
- Điện thoại Android (Gập, Xoay ngang, Cầm dọc).
- Máy tính bảng, Web, Windows, macOS... màn hình thiên biến vạn hóa. App của Minh không có khả năng "Thích ứng".

$\rightarrow$ **Giải pháp:** Sử dụng Kỹ thuật **Responsive** và **Adaptive** Design cùng với Lưới (Grid) để App tự động cảm nhận không gian và thay đổi Hình dạng cho phù hợp.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Phân biệt:** Sự khác nhau giữa Thiết kế Co giãn (Responsive) và Đổi Cấu trúc (Adaptive).
- **Thực hành Layout:** Đo đạc "Điểm đứt gãy" (Breakpoint) bằng `LayoutBuilder` và `MediaQuery`.
- **Hiệu năng:** Tạo danh sách cuộn Lười biếng (Lazy loading) cho hàng vạn dòng dữ liệu bằng `ListView.builder`.
- **Làm chủ Lưới:** Phân chia Dashboard bằng `GridView`.
- **Trùm Cuối (Sliver):** Ghép nối nhiều vùng Cuộn khác nhau (List + Grid + Header) vào chung một Thanh cuộn duy nhất siêu mượt bằng `CustomScrollView`.

---

## 4. RESPONSIVE (CO GIÃN) VS ADAPTIVE (THÍCH ỨNG)

Hai thuật ngữ này hay bị nhầm lẫn:

- **Responsive (Co giãn):** App tự động Đẩy dãn hoặc Co bóp các khe hở. Ví dụ: Trên điện thoại Card cách nhau 8px, trên iPad Card cách nhau 24px.
- **Adaptive (Đổi Cấu Trúc):** App thay đổi hoàn toàn cách Tương tác. 
  - Ví dụ 1: Trên Điện thoại dùng Thanh Menu Đáy (Bottom Navigation Bar). Trên Desktop dùng Menu Cột Bên Trái (Navigation Rail).
  - Ví dụ 2: Ứng dụng Mail trên Phone $\rightarrow$ Bấm Danh sách rồi nhảy qua Màn hình Chi tiết. Trên Tablet $\rightarrow$ Chia nửa màn hình (Trái là Danh sách, Phải là Chi tiết).

$\rightarrow$ Flutter hỗ trợ cả 2 một cách hoàn hảo!

---

## 5. TÌM KIẾM ĐIỂM ĐỨT GÃY (BREAKPOINT)

Khi nào thì App nên "Biến hình" từ Giao diện Điện thoại sang Tablet? Đừng đoán mò bằng tên thiết bị (Kiểu `if(iPhone)`). Hãy tính toán dựa trên Nội dung!

**Bài toán nội dung:**
Một Card Thời tiết cần không gian tối thiểu là 150px.
2 cái Card = 300px + Khe hở giữa 16px + Cạnh trái/phải 16px = **348px**.

$\rightarrow$ Nếu Màn hình Nhỏ hơn 348px: Buộc phải xếp 1 Cột (Điện thoại).
$\rightarrow$ Nếu Màn hình Lớn hơn 348px: Được phép xếp 2 Cột cạnh nhau.
Con số 348px chính là **Breakpoint (Điểm đứt gãy)**. Các Chuẩn phổ biến: 600px (Tablet nhỏ), 1024px (Laptop).

---

## 6. `LAYOUTBUILDER`: KẺ THEO DÕI KHÔNG GIAN

Làm sao để biết Máy đang có kích thước bao nhiêu? Dùng `LayoutBuilder`.

```dart
LayoutBuilder(
  builder: (context, constraints) { // constraints chứa Chiều Rộng, Cao
    final width = constraints.maxWidth; // Rộng bao nhiêu?
    
    if (width >= 1024) { // Lớn hơn 1024px
      return const DesktopDashboard(); // Đưa bản Desktop ra
    } else if (width >= 600) { 
      return const TabletDashboard(); // Đưa bản Tablet ra
    }
    
    // Mặc định (Bé xíu)
    return const MobileDashboard(); 
  },
)
```
*Lưu ý:* LayoutBuilder sẽ CHẠY LẠI MỌI THỨ nếu bạn Xoay ngang điện thoại (chiều rộng thay đổi).

---

## 7. `MEDIAQUERY`: ÔNG TRÙM THÔNG TIN MÔI TRƯỜNG

Nếu `LayoutBuilder` chỉ biết Kích thước khu vực Cục bộ, thì `MediaQuery` nắm trùm toàn bộ Thiết bị.

```dart
// Màn hình Mẹ rộng bao nhiêu?
final screenSize = MediaQuery.sizeOf(context);

// Bàn phím có đang bật lên không?
final keyboardHeight = MediaQuery.viewInsetsOf(context).bottom;

// Người dùng có đang bật Chữ To cho người khiếm thị không?
final textScale = MediaQuery.textScalerOf(context);

// Tai thỏ (Notch) của iPhone chiếm bao nhiêu diện tích?
final topPadding = MediaQuery.paddingOf(context).top;
```
*Ghi nhớ:* Dùng `SafeArea` để tự động né Tai Thỏ và Thanh Home bên dưới một cách dễ dàng nhất!

---

## 8. LƯỚI BỐ CỤC: `GRIDVIEW`

Nếu bạn có 10 cái Ảnh, xếp 1 Cột thì xấu, xếp ngang thì tràn màn hình. Hãy dùng `GridView`.

**Loại 1: Cố định Số Cột (Fixed Count)**
```dart
GridView.builder(
  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
    crossAxisCount: 2, // LÚC NÀO CŨNG LÀ 2 CỘT! Xoay ngang xoay dọc vẫn 2.
    crossAxisSpacing: 10, mainAxisSpacing: 10,
  ),
  itemCount: 10, itemBuilder: (context, index) => Card(),
)
```

**Loại 2: Co giãn Tự động (Max Extent) - Đỉnh cao Responsive**
```dart
  gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
    maxCrossAxisExtent: 200, // Cột KHÔNG ĐƯỢC TO QUÁ 200px
  ),
```
*Nghĩa là:* Điện thoại ngang 400px $\rightarrow$ Máy tự chia 2 cột. Xoay iPad ngang 800px $\rightarrow$ Máy tự chia 4 cột. Đỉnh cao!

---

## 9. QUẢN LÝ DANH SÁCH KHỔNG LỒ VÀ TÍNH LƯỜI BIẾNG (LAZY)

Nếu Căng tin có 10,000 Hóa đơn, xài `SingleChildScrollView` chứa 10,000 Widget thì Điện thoại sẽ NỔ TUNG vì RAM không chịu nổi (Do nó vẽ cả 10,000 cái cùng lúc).

**Cứu tinh: `ListView.builder` (Khung Cửi Lười Biếng)**
```dart
ListView.builder(
  itemCount: 10000,
  itemBuilder: (context, index) {
    // KHI NÀO CUỘN ĐẾN ĐÂU, MỚI VẼ ĐẾN ĐÓ!
    return InvoiceItem(invoice: data[index]);
  },
)
```
Màn hình chỉ hiển thị 6 Hóa đơn $\rightarrow$ Máy chỉ tốn bộ nhớ Vẽ đúng 6 cái. Cuộn cái nào lên thì xóa, cái mới nhô ra thì vẽ mới $\rightarrow$ Chạy 1 triệu dòng vẫn mượt!

---

## 10. LỖI QUỐC DÂN: `VERTICAL VIEWPORT UNBOUNDED`

<div class="highlight">

**Thảm họa lồng ghép Scroll:**
Nếu bạn cố tình nhét 1 cái `ListView` BÊN TRONG 1 cái `SingleChildScrollView` hoặc `Column` không giới hạn.
App của bạn sẽ văng màn hình Đỏ chót: **Unbounded Height (Chiều cao vô cực)**.

**Tại sao?** 
- `Column` nói: "Con List ơi, mày cao bao nhiêu cũng được!"
- `ListView` lại nói: "Tao là List, tao thích giãn ra Vô Hạn!"
$\rightarrow$ Vô hạn gặp Vô hạn = Chết máy.

**Cách giải quyết:** Bọc cái `ListView` lại bằng một `Expanded` (Trong Column) hoặc `SizedBox` (cho chiều cao cố định).
</div>

---

## 11. KHÁI NIỆM SLIVER (MẢNH CUỘN)

Vậy nếu Màn hình của tôi có: Cục Tiêu đề (Không cuộn) + Một cái `GridView` hình ảnh + Một cái `ListView` danh sách dài thò lò bên dưới. Làm sao để cả 3 cái này CUỘN CÙNG VỚI NHAU một cách mượt mà mà vẫn xài được Lười Biếng (Lazy)?

$\rightarrow$ Câu trả lời là: Phải dùng **`CustomScrollView`** và các **`Sliver`**.

*Sliver là gì?* Sliver là một MẢNH nằm trong Không gian cuộn. Nó không quan tâm Rộng/Cao bao nhiêu. Nó chỉ quan tâm: **Ta đã cuộn được bao xa rồi? Phần lòi ra màn hình là bao nhiêu?**

---

## 12. `CUSTOMSCROLLVIEW`: KẺ ĐIỀU PHỐI ĐỈNH CAO

```dart
CustomScrollView(
  slivers: [
    // 1. Thanh tiêu đề "Ma thuật" (Cuộn lên là thu nhỏ lại)
    const SliverAppBar(
      pinned: true, title: Text('Dashboard'),
    ),
    
    // 2. Widget thông thường (SizedBox, Text) phải bọc màng bảo vệ
    SliverToBoxAdapter(child: HeaderWidget()),
    
    // 3. Grid Lưới lười biếng
    SliverGrid(...),
    
    // 4. List Danh sách lười biếng
    SliverList.builder(
      itemCount: 100, itemBuilder: (_, index) => Text('Mục $index'),
    ),
  ],
)
```
Cả cái Lưới và cái Danh sách 1000 item kia kết nối chung thành 1 Khối cuộn cực kỳ mượt!

---

## 13. QUẢN LÝ CUỘN VỚI `SCROLLCONTROLLER`

Muốn biết người dùng đã cuộn tới đâu? Muốn bấm nút "Vọt lên đầu trang"?
$\rightarrow$ Khởi tạo một `ScrollController`.

```dart
class _MyPageState extends State<MyPage> {
  // 1. Tạo Controller
  final _scroll = ScrollController();

  // 3. Bắt buộc Dọn dẹp Rác (Memory Leak)
  @override void dispose() { _scroll.dispose(); super.dispose(); }

  void _scrollToTop() {
    _scroll.animateTo(0, duration: Duration(seconds: 1), curve: Curves.easeIn);
  }
}
// 2. Nhét Controller vào ListView
// ListView.builder(controller: _scroll, ...)
```

---

## 14. TRẢI NGHIỆM ĐỌC TRÊN MÀN HÌNH LỚN

- Đừng vì màn hình to mà kéo dài dòng chữ từ mép trái sang mép phải. Đọc rất mỏi mắt.
- Mắt người đọc tối đa 70-80 ký tự/dòng.
- **Giải pháp:** Nếu là Bài báo / Form nhập liệu. Hãy xài `ConstrainedBox` hoặc `Center` để Ép khung hình lại ở mức `maxWidth: 720` pixel (Dù màn hình có rộng 4K đi chăng nữa). Căn giữa màn hình nhìn rất Sang Trọng.

---

## 15. LỖI THƯỜNG GẶP VÀ CÁCH ĐỌC

**1. RenderBox was not laid out:**
$\rightarrow$ Lỗi này là Hậu quả của Lỗi Unbounded Height. Đọc dòng lỗi Phía Trên Đầu để tìm ra cái Widget nào làm đứt chuỗi Constraints.

**2. State mất sạch khi xoay ngang máy:**
$\rightarrow$ Vì khi xoay máy, `LayoutBuilder` gọi sang `TabletDashboard()` thay vì `MobileDashboard()`. Widget bị thay đổi $\rightarrow$ Element bị Vứt đi $\rightarrow$ State biến mất. Nâng State lên Cấp độ cao hơn để giữ lại!

**3. Lạm dụng `shrinkWrap: true`**
$\rightarrow$ Nhiều người lười trị lỗi Unbounded Height bằng cách bật `shrinkWrap = true` cho `ListView`. Cách này khiến List VỨT BỎ TÍNH LƯỜI BIẾNG, nó sẽ tải toàn bộ 10,000 item. App giật tung chảo! Chỉ xài khi List cực ngắn (5-7 món).

---

## 16. KIẾN THỨC CẦN GHI NHỚ

- **Responsive / Adaptive:** Tự động điều chỉnh Giao diện tùy Kích thước màn hình.
- Dùng `LayoutBuilder` để lấy Kích thước Rộng/Cao hiện tại. Dùng `MediaQuery` để lấy Thông tin Tổng thể máy (Bàn phím, Notch, Chữ to).
- Khắc cốt ghi tâm: Chỉ Dùng `ListView` lười biếng khi làm Mảng Dữ liệu nhiều.
- Khi cần ghép 2 cái Cuộn (Grid và List) hoặc Thanh tiêu đề tự thu nhỏ chung với nhau, đừng bọc `SingleChildScrollView`. Hãy nhảy lên xài siêu sao **`CustomScrollView` + `Slivers`**.
- Xài Controller thì luôn nhớ `dispose()` lúc đóng màn hình.

---

## 17. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Responsive khác Adaptive chỗ nào?
*Đáp án:* Responsive là Co giãn (Khoảng cách nới rộng). Adaptive là Đổi cấu trúc (Từ Menu Đáy thành Menu Trái).

**Câu 2:** Tại sao `ListView.builder` mượt hơn `ListView` thường?
*Đáp án:* Vì nó có tính năng Lười (Lazy Load). Chỉ vẽ những thứ hiển thị trên màn hình.

**Câu 3:** Tại sao xài `SliverToBoxAdapter`?
*Đáp án:* `CustomScrollView` chỉ chứa được họ hàng nhà `Sliver`. Nếu muốn nhét một cái Widget Thường (`Text`, `SizedBox`) vào trong Khối cuộn, phải có một cái Bọc Xốp bảo vệ nó, đó là `SliverToBoxAdapter`.

---

## 18. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Phân tích màn hình Tiktok và phân định đâu là Widget, đâu là Sliver trong hệ thống cuộn.
- **Mức 2 (Vận dụng):** Viết `LayoutBuilder` chia màn hình: Dưới 600px là Giao diện Cột, Trên 600px là Giao diện Lưới (`GridView` 2 cột).
- **Mức 3 (Phân tích):** Bắt lỗi "ShrinkWrap lag". Một trang chứa 1000 bình luận xài `Column` bao ngoài 1 `ListView(shrinkWrap:true)`. Đề xuất cách sửa lại bằng `CustomScrollView` để bảo tồn hiệu năng.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 10):** Chuyển đổi toàn bộ Màn hình Dashboard (Có `AppBar`, `Header`, `Thống Kê Grid` và `Danh sách Task Cuộn`) thành một Khối duy nhất cực mượt bằng `Sliver`. Hỗ trợ xoay ngang máy với `LayoutBuilder`.

---

## 19. KẾT NỐI VỚI BÀI TIẾP THEO

- Toàn bộ mảng Kiến trúc, Giao diện (Tĩnh) đã hoàn thiện 100%. Giao diện của bạn đã Siêu Phàm trên mọi màn hình từ Đồng hồ đến TV.
- Nhưng hiện tại... Giao diện này vẫn VÔ HỒN!
- Làm sao Bấm vào nút Like thì trái tim Đỏ lên? Làm sao Gõ chữ vào ô Input thì Màn hình tự Lọc dữ liệu?
- Chúng ta cần Mạch Máu để Nuôi sống Giao diện!

$\rightarrow$ Hẹn gặp bạn ở Cột mốc vĩ đại tiếp theo, Giai đoạn 4: **Trạng thái (State), Vòng đời (Lifecycle) và Chìa khóa (Keys) - Bài 11!**
