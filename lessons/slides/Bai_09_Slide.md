---
marp: true
theme: default
paginate: true
header: 'Bài 09 – Bí ẩn 3 Cây và Kiến trúc Widget'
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

# Bài 09: Flutter Widget Cơ bản
**Tư duy Khai báo, Bí ẩn 3 Cây và Quy luật Ép kiểu (Constraints)**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Nắm vững Kiến trúc Đa tầng (Bài 08). Giao diện (Presentation) giờ đây chỉ là lớp Vỏ hiển thị dữ liệu.

**Sản phẩm đạt được:** 
- Làm chủ tư duy Declarative UI (Giao diện Khai báo).
- Thiết kế Màn hình Hồ sơ (Profile) hiển thị hoàn hảo trên cả điện thoại bé xíu và Tablet khổng lồ mà KHÔNG bị vỡ khung (Lỗi sọc Vàng-Đen `Overflow`).
- Hiểu tận gốc sức mạnh của Flutter: Widget, Element và RenderObject.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh:**
Minh được giao thiết kế Màn hình Hồ sơ Sinh viên. Minh dùng máy ảo (Emulator) iPhone 14 Pro Max màn hình siêu to để code. Mọi thứ đẹp lung linh!

**Thảm họa thiết bị thực tế:**
- Khi cài App lên cái máy Android đời cũ (Màn hình siêu bé 320px). Tên Email quá dài đâm toạc cả màn hình, tạo ra cái SỌC VÀNG ĐEN (RenderFlex Overflow) chết chóc.
- Khi người dùng bị cận, họ bật tính năng "Chữ to x2" trong Cài đặt máy. Chữ to ra, đè bẹp dí các nút bấm xung quanh. App vỡ vụn!

$\rightarrow$ **Giải pháp:** Flutter KHÔNG xài tọa độ tuyệt đối (x, y) để vẽ màn hình. Nó dùng một hệ thống Cây (Tree) và bộ Luật Ép Kiểu (Constraints) từ trên xuống dưới. Nắm được bộ Luật này, App của bạn sẽ bất tử trên mọi kích cỡ màn hình!

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Đổi tư duy:** Lập trình Giao diện Khai báo (Declarative UI) thay vì Mệnh lệnh (Imperative UI).
- **Khám phá:** Bóc trần "Cú lừa thế kỷ" của Flutter: Widget không hề tự vẽ lên màn hình! Hiểu vai trò của 3 Cây: Widget, Element, RenderObject.
- **Thực hành Layout:** Sử dụng thành thạo `Row`, `Column`, `Stack`, `Padding` và `Expanded`.
- **Trị bệnh Overflow:** Gỡ hoàn toàn Lỗi sọc Vàng-Đen bằng cách điều phối Kích thước không gian (Constraints).
- **Context:** Giải thích được bí ẩn của chữ `BuildContext` xuất hiện ở khắp mọi nơi.

---

## 4. TƯ DUY KHAI BÁO (DECLARATIVE UI)

Lập trình UI thời xưa (Android Java / iOS Swift cũ) dùng **Imperative (Mệnh lệnh)**:
- Muốn đổi Text? Dùng lệnh: `label.setText("Hello")`.
- Muốn đổi màu? Dùng lệnh: `button.setColor(Red)`.
- Nhược điểm: Dev phải đuổi theo sửa từng tiểu tiết, giao diện phức tạp sẽ rối tung.

Flutter dùng **Declarative (Khai báo)**. Công thức vàng: `UI = f(State)`.
- Nghĩa là: Bạn có cục Dữ liệu (State). Bạn mô tả bản thiết kế của cái Nút bấm (Widget).
- Cứ mỗi lần Dữ liệu thay đổi, Flutter sẽ DỰNG LẠI (Rebuild) MỚI TINH cả cái Màn hình dựa trên bộ Dữ liệu mới đó. Bạn không cần phải đi dò tìm từng cái Nút để sửa màu nữa!

---

## 5. BÍ ẨN KIẾN TRÚC 3 CÂY (THREE TREES)

<div class="highlight">

Bạn luôn được dạy: *"Everything is a Widget"* (Mọi thứ đều là Widget). Nhưng sự thật là Widget quá Ngu Ngốc, nó KHÔNG BIẾT VẼ.
Đứng đằng sau 1 cái Nút bấm là đội hình 3 người:

1. **Widget (Bản thiết kế):** Siêu nhẹ, tạo ra và vứt đi liên tục. Nó chỉ chứa tờ giấy nháp ghi "Tôi muốn Nút màu Đỏ, tên Ok".
2. **Element (Người quản đốc):** Đứng cố định tại chỗ. Nó cầm tờ giấy nháp của Widget, phân tích xem giao diện có gì mới không? Chính là chữ `BuildContext`.
3. **RenderObject (Thợ hồ):** Đây mới là kẻ thật sự tính toán Chiều dài, Chiều rộng và cầm cọ vẽ Màu Đỏ lên màn hình điện thoại (Paint & Layout).
</div>

---

## 6. SỨC MẠNH CỦA RENDERING 60 FPS

Tại sao Cứ dữ liệu đổi là vứt Widget đi xây lại Mới tinh mà App vẫn mượt?

**Quy trình:**
1. State = Đỏ $\rightarrow$ Dựng Widget(Nút Đỏ). Element kêu Thợ hồ RenderObject sơn Đỏ.
2. State đổi = Xanh $\rightarrow$ Flutter **VỨT TỜ GIẤY** Widget Đỏ đi. Đưa cho Element tờ Widget(Nút Xanh).
3. Element (Người quản lý) nhìn tờ giấy Xanh, so với cái Nút đang trên màn hình. Nó bảo: *"À, vẫn là Nút bấm, chỉ đổi màu thôi! Thợ hồ ơi, không cần đập bỏ Nút đi xây lại đâu, lấy hộp Sơn Xanh quét đè lên là xong!"*

$\rightarrow$ **Kết luận:** Widget tạo ra và vứt đi hàng triệu lần nhưng tốn 0.001 giây (Cực rẻ). Thợ hồ `RenderObject` (Cực đắt) được tái sử dụng tối đa $\rightarrow$ App đạt 60 Khung hình / Giây.

---

## 7. QUY LUẬT SINH TỬ CỦA BỐ CỤC (LAYOUT CONSTRAINTS)

Để trị Lỗi Overflow vỡ màn hình, phải tụng thuộc lòng 3 câu Thần chú này:
> **1. Ràng buộc đi xuống (Constraints go down).**
> **2. Kích thước đi lên (Sizes go up).**
> **3. Thằng Cha đặt vị trí cho Thằng Con (Parents set positions).**

- **Câu 1:** Widget Cha ra lệnh cho Con: *"Chiều rộng mày chỉ được phép từ 100 đến 300 pixel thôi!"* (Ràng buộc).
- **Câu 2:** Widget Con tự do lựa chọn trong khoảng đó: *"Vậy con chọn 250 pixel!"*. Sau đó báo cáo lại kích thước cho Cha (Size).
- **Câu 3:** Widget Cha nhận cái Cục 250px đó và ném nó vào giữa màn hình, hoặc góc trái, hoặc góc phải (Position).

---

## 8. HỆ QUẢ CỦA THẦN CHÚ LAYOUT

Vì Thằng Cha ra lệnh nên Thằng Con **Không thể muốn to/nhỏ bao nhiêu tùy thích**.

```dart
// Ví dụ Đau đớn:
Center( // Thằng Cha: Ép chặt Màn hình
  child: Container( // Thằng Con
    width: 9000, height: 9000, color: Colors.red // Đòi to 9000px!
  )
)
```
*Kết quả:* Khối màu Đỏ sẽ TO ĐÚNG BẰNG MÀN HÌNH ĐIỆN THOẠI, chứ không hề to 9000px! Vì cái `Center` đã nhận Ràng buộc chặt (Tight Constraint) từ màn hình và ép thẳng xuống Thằng Con. Con cãi lời Cha là vô hiệu.

---

## 9. GIỚI THIỆU CÁC WIDGET BỐ CỤC CHÍNH

- **`SizedBox`:** Nhét cái Nút vào hộp để Ép kích thước Cố định, hoặc dùng làm Khoảng Trống (Gap) giữa 2 Widget.
- **`ConstrainedBox`:** Ràng buộc kích thước Tối thiểu (min) / Tối đa (max). Rất hay dùng để giới hạn độ rộng trên iPad: `maxWidth: 720`.
- **`Padding`:** Tạo lớp mỡ đệm xung quanh Widget. Đừng tự chế lề bằng khoảng trắng.
- **`Container`:** Là cái Thùng lẩu thập cẩm. Nó vừa chứa Padding, vừa chứa Màu Nền, Vừa có Bo góc. (Khuyên dùng: Nếu chỉ cần bo góc, xài `DecoratedBox` cho nhẹ).

---

## 10. `ROW` (HÀNG NGANG) VÀ `COLUMN` (HÀNG DỌC)

Xếp các khối cạnh nhau như xếp Lego.
```dart
Row(
  mainAxisAlignment: MainAxisAlignment.spaceBetween, // Cách đều nhau
  crossAxisAlignment: CrossAxisAlignment.center,     // Căn giữa theo trục phụ
  children: [
    Icon(Icons.email),
    Text('Sinh viên FPT'), // Văn bản dài có thể gây lỗi Vỡ màn hình (Overflow)
  ],
)
```

**Khắc tinh của Vỡ màn hình: `Expanded`**
Muốn `Text` tự động co giãn lấp đầy chỗ trống CÒN LẠI mà không đâm toạc màn hình? Hãy bọc nó trong `Expanded`. `Expanded` nói với Cha: *"Cha ơi, cho con hưởng trọn phần không gian thừa của cái `Row` này!"*.

---

## 11. BỌC TRÀN DÒNG (`WRAP`) VÀ CHỒNG ĐÈ (`STACK`)

- Khi dùng `Row`, các thẻ (Chip/Tag) quá dài sẽ bị Vỡ. `Row` KHÔNG biết tự xuống dòng.
$\rightarrow$ Thay `Row` bằng **`Wrap`**. Nó sẽ tự động đưa các Widget xuống hàng kế tiếp khi hết chỗ trống.

- Muốn gắn cái Chấm Đỏ (Thông báo) đè lên góc của tấm Ảnh Đại diện?
$\rightarrow$ Dùng **`Stack`**. Nó xếp các Widget chồng lên nhau như xếp các lớp bánh Hamburger. Dùng kèm `Positioned(top: 0, right: 0, child: ...)` để căn tọa độ 4 góc cực chuẩn.

---

## 12. CUỘN MÀN HÌNH (`SINGLECHILDSCROLLVIEW`)

Khi giao diện của bạn quá dài (Ví dụ: Form đăng ký mười mấy trường), bàn phím ảo bật lên sẽ che lấp màn hình và tạo ra Lỗi Vàng-Đen.

**Giải pháp:** Bọc tất cả vào `SingleChildScrollView`.
```dart
SingleChildScrollView( // Biến khu vực tĩnh thành Khu vực Cuộn
  child: Column( // Bên trong cứ xài Column thả ga
    children: [...100 cái Widget...],
  ),
)
```

**Thảm họa:** Bọc một cái `Expanded` BÊN TRONG `SingleChildScrollView` sẽ gây Lỗi văng App lập tức! (Vì Scroll là dài Vô Hạn, Expanded lại đòi chiếm phần Trống. Chiếm vô hạn = Đứng máy).

---

## 13. `BUILDCONTEXT` LÀ CÁI GÌ MÀ GỌI KHẮP NƠI?

Nhớ Thằng Quản Đốc (Element) ở trên không? Nó chính là `BuildContext`.
Context đại diện cho **Vị trí của Widget đó trên cây**.

```dart
// Lấy màu Đỏ chuẩn của App để tô chữ
final colors = Theme.of(context).colorScheme; 
```

**Sức mạnh của `of(context)`:**
Thằng `Text` đang nằm tuốt dưới đáy cây. Nó truyền cái Context của nó cho hàm `Theme.of()`. Hàm này sẽ **Trèo ngược lên nhánh cây** phía trên, tìm xem có ông Nội nào tên là `Theme` đang cung cấp kho Màu sắc hay không, rồi lấy màu đem về xài.

---

## 14. NGHỆ THUẬT TÁCH WIDGET

Màn hình Quản lý dài 500 dòng code. Làm sao cho nó gọn?
**Tách ra thành Widget Nhỏ (StatelessWidget)!**

*Sai Lầm:* Viết 1 cái Hàm (Function) `Widget buildMyCard() {...}` rồi gọi hàm đó.
*Đúng:* Rút cái Card đó ra thành hẳn một Class `class MyCard extends StatelessWidget`.

Tại sao?
Vì Function thì chỉ là mớ code trộn lẫn vào nhau. Còn Class sẽ tạo ra Element riêng, Context riêng. Flutter sẽ dễ dàng So sánh (Reconciliation) để Tối ưu hiệu năng 60 FPS. Nó cũng giúp màn hình tự làm mới độc lập khi xài State sau này.

---

## 15. LỖI THƯỜNG GẶP VÀ BẮT BỆNH

**1. RenderFlex overflowed by N pixels:**
$\rightarrow$ Lỗi Quốc Dân Vàng-Đen. 99% do `Row` chứa `Text` quá dài. Sửa: Bọc `Text` bằng `Expanded` hoặc `Flexible`.

**2. Vertical viewport unbounded height:**
$\rightarrow$ Bạn cho 1 cái `ListView` (Cuộn) nằm bên trong 1 cái `Column` (Thả tự do). Cái Cuộn không biết chiều cao của nó là bao nhiêu! Sửa: Bọc cái `ListView` đó lại bằng `Expanded`.

**3. No Material widget found:**
$\rightarrow$ Đang vẽ Nút bấm hoặc chữ mà quên gắn thằng Cụ tổ `MaterialApp` ở trên cùng File `main.dart`. App bị mất gốc.

---

## 16. KIẾN THỨC CẦN GHI NHỚ

- **Giao diện Khai Báo:** `UI = f(State)`. Widget tạo ra để vứt đi. Đừng luyến tiếc!
- **3 Cây Thần Thánh:** `Widget` (Bản vẽ) $\rightarrow$ `Element` (Quản đốc / Context) $\rightarrow$ `RenderObject` (Thợ vẽ thực thụ). Đỉnh cao Tối ưu.
- Thần chú Layout: **Ràng buộc xuống - Kích thước lên - Vị trí do Cha đặt.**
- Cứ làm Hàng ngang (`Row`) mà sợ rớt chữ thì bọc `Expanded`.
- Cứ làm màn hình dài thì bọc `SingleChildScrollView`.
- Tách nhỏ Màn hình 1000 dòng thành 5 Class StatelessWidget riêng biệt. Hàm `of(context)` dùng để trèo cây tìm Dữ liệu Tổ tiên.

---

## 17. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Widget có thực sự tự vẽ bản thân nó lên màn hình Điện thoại bằng các điểm Ảnh (Pixel) không?
*Đáp án:* KHÔNG! Nó chỉ là Tờ giấy ghi cấu hình. Thằng vẽ thật sự là `RenderObject`.

**Câu 2:** Tại sao Widget Con bị ép kích thước bởi Widget Cha, nhưng vẫn có màn hình vỡ chữ ra khỏi khung?
*Đáp án:* Vì có những Widget Cha mang Ràng buộc Không giới hạn (Unbounded Constraints), ví dụ như `Row`. Nó bảo Thằng Con: "Mày dài bao nhiêu cũng được". Thằng con Text vô tư bung chữ dài ngoằng nên Đâm vỡ ranh giới màn hình!

---

## 18. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Phân tích 1 Màn hình gồm Hình đại diện, Tên, Cột mô tả và cho biết phải ghép `Row`, `Column`, `Expanded` như thế nào.
- **Mức 2 (Vận dụng):** Dựng một Thẻ Liên Hệ (Contact Card) hoàn chỉnh. Dùng `Padding`, `DecoratedBox` để bo góc đẹp mắt. Text dài tự động thành "..." thay vì văng Lỗi.
- **Mức 3 (Phân tích):** Bắt bệnh một file code bị 3 lỗi: `Overflow`, `Unbounded Height` và Sai `Context` khi gọi `ScaffoldMessenger.of()`.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 09):** Code lại toàn bộ Màn hình Profile Sinh viên (Ảnh đại diện, Thông tin tĩnh, Điểm số, Bảng điểm con) từ đầu bằng các Widget đã học. Đảm bảo chạy mượt trên Điện thoại xoay ngang và iPad.

---

## 19. KẾT NỐI VỚI BÀI TIẾP THEO

- Nãy giờ chúng ta vẽ Màn hình rất đẹp, nhưng tất cả chỉ là **TĨNH (Stateless)**.
- Người dùng bấm vào nút Trái tim (Yêu thích), Trái tim không thèm đỏ lên. Giao diện bị đông cứng!
- Để cái Nút đó bấm vào thì Biến màu, vuốt qua vuốt lại thì Có Animation mượt mà, chúng ta cần một Trái Tim biết Đập. Trái tim đó gọi là Trạng Thái (State).

$\rightarrow$ Ở Bài 10, chúng ta sẽ mở khóa quyền năng Tương tác trực tiếp: **Trạng thái (State), Vòng đời (Lifecycle) và Cây Gia Phả Kế thừa Dữ liệu!**
