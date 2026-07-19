---
marp: true
theme: default
paginate: true
header: 'Bài 12 – Tương tác và Form: Dữ liệu nhập đáng tin cậy'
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

# Bài 12: Tương tác và Biểu mẫu (Form)
**Form, FocusNode, GlobalKey và Nghệ thuật Bắt Lỗi Nhập Liệu**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Nắm vững Quản lý Trạng thái (`setState`) và Vòng đời (`StatefulWidget`) (Bài 11).

**Sản phẩm đạt được:** 
- Xây dựng Màn hình Thêm/Sửa Công việc (Form) chuyên nghiệp.
- Tự động bắt lỗi: Bắt buộc nhập, Độ dài tối thiểu, Định dạng Email...
- Điều khiển Bàn phím ảo, tự động nhảy ô nhập liệu.
- Ngăn chặn Lỗi bấm đúp (Spam bấm Lưu 10 lần) làm sập hệ thống.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh:**
Minh tạo một cái Form Thêm Công việc gồm 3 ô nhập liệu (Tên, Mô tả, Hạn chót) và 1 Nút bấm "Lưu".

**Thảm họa nhập liệu:**
- Người dùng lười, chỉ gõ toàn phím CÁCH (Khoảng trắng) rồi bấm Lưu. Database bị rác!
- Bàn phím điện thoại bật lên, che khuất luôn cái Nút "Lưu", người dùng không biết bấm vào đâu.
- Khi mạng chậm, người dùng tưởng đơ nên bấm Nút "Lưu" liên tục 5 lần. Kết quả: App tạo ra 5 công việc giống hệt nhau (Spam Server).
- Đang gõ dở Form, lỡ bấm nút Back (Trở về). Thế là mất sạch công sức gõ 10 phút.

$\rightarrow$ **Giải pháp:** Một Form chuẩn không chỉ có vài ô Text. Nó là một Cỗ máy Trạng thái (State Machine) cần quản lý Ràng buộc (Validation), Bàn phím (Focus), Chìa khóa (GlobalKey), và Chặn Lặp (Async Submit).

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Phân biệt:** Sự khác nhau giữa `TextField` và `TextFormField`.
- **GlobalKey:** Dùng `GlobalKey<FormState>` để xác thực (Validate) toàn bộ Form với một câu lệnh duy nhất.
- **FocusNode:** Điều khiển Bàn phím ảo, tự động nảy Focus sang ô tiếp theo khi nhấn Enter.
- **Controller:** Nắm quyền làm chủ Dữ liệu gõ vào bằng `TextEditingController`.
- **Bắt Lỗi:** Viết hàm Validator và xử lý tiến trình Lưu Bất đồng bộ (Chống bấm đúp).
- **UX/UI:** Bắt sự kiện chưa lưu và hỏi người dùng trước khi thoát Form.

---

## 4. `TEXTFIELD` VS `TEXTFORMFIELD`

Cả hai đều dùng để nhập văn bản, nhưng:

- **`TextField`:** Widget độc lập, đơn giản. Thích hợp cho Ô Tìm kiếm (Search Bar) - Chỉ gõ rồi tự tìm, không cần chung mâm với ai.
- **`TextFormField`:** Là bản Nâng Cấp. Nó tích hợp thêm khả năng `validator` (Bắt lỗi), `onSaved` (Lưu chung) và tự động nhận diện nếu nó nằm bên trong một cái `Form`. Dùng cho Đăng Nhập, Đăng Ký, Thêm Dữ Liệu.

$\rightarrow$ **Quy tắc:** Làm Màn hình Form (nhiều ô nhập liệu cùng lúc) $\rightarrow$ Luôn dùng `TextFormField`.

---

## 5. THẦN CHÚ KHỞI TẠO FORM: `GLOBALKEY`

Làm sao để khi bấm Nút "Lưu" nằm ở dưới cùng, toàn bộ 10 ô `TextFormField` phía trên đồng loạt chớp đỏ nếu bị lỗi?

Cần một Kẻ Bắt Nhịp: **`GlobalKey<FormState>`** và Widget **`Form`**.

```dart
// 1. Tạo Chìa khóa Vạn năng (Tạo trong State, tuyệt đối không tạo trong build)
final _formKey = GlobalKey<FormState>();

// 2. Bọc toàn bộ ô nhập liệu vào Form
Form(
  key: _formKey, // Giao chìa khóa cho Form
  child: Column(
    children: [ TextFormField(...), TextFormField(...), Nút Bấm() ]
  )
)
```
Từ giờ, chỉ cần cầm chìa khóa `_formKey.currentState!.validate()`, lệnh sẽ lan truyền xuống mọi ô nhập liệu!

---

## 6. HÀM XÁC THỰC (VALIDATOR)

Validator là Hợp Đồng bắt lỗi. Trả về `String` nếu có Lỗi, trả về `null` nếu Hợp Lệ.

```dart
TextFormField(
  validator: (value) {
    // 1. Cắt khoảng trắng thừa ở 2 đầu
    final text = value?.trim() ?? '';
    
    // 2. Các quy tắc
    if (text.isEmpty) return 'Bạn chưa nhập tiêu đề!';
    if (text.length < 5) return 'Tiêu đề quá ngắn (tối thiểu 5 ký tự)';
    if (text.length > 50) return 'Tiêu đề quá dài (tối đa 50 ký tự)';
    
    // 3. Nếu mọi thứ OK -> Trả về null
    return null; 
  }
)
```
Tuyệt đối không dùng Hàm gọi API mạng (Database/HTTP) bên trong Validator, vì hàm này chạy đồng bộ (Sync) và chạy liên tục mỗi khi gõ phím.

---

## 7. CHIẾN LƯỢC TỰ ĐỘNG BẮT LỖI (AUTOVALIDATE)

Khi mới mở Form, nếu tự động Đỏ Lòe báo lỗi "Chưa điền" thì người dùng sẽ rất khó chịu (Họ đã gõ gì đâu mà chửi?).

**Giải pháp UX tinh tế:**
Chỉ bật chế độ Bắt Lỗi Tự Động SAU LẦN BẤM LƯU ĐẦU TIÊN!

```dart
// Mặc định tắt
AutovalidateMode _mode = AutovalidateMode.disabled;

void _submit() {
  if (!_formKey.currentState!.validate()) {
    // Nếu bấm Lưu mà lỗi -> Từ nay về sau, Gõ phím nào báo lỗi phím đó
    setState(() => _mode = AutovalidateMode.onUserInteraction);
    return;
  }
  // Code Lưu Dữ Liệu
}
```

---

## 8. ĐIỀU KHIỂN DỮ LIỆU: `TEXTEDITINGCONTROLLER`

Muốn Đọc chữ người dùng đang gõ? Muốn Chỉnh sửa chữ bằng Code? Dùng `Controller`!

```dart
class _MyFormState extends State<MyForm> {
  // 1. Khởi tạo
  late final TextEditingController _titleController;

  @override void initState() {
    super.initState();
    _titleController = TextEditingController(text: 'Dữ liệu mặc định');
  }
  
  // 3. Đừng quên Dọn rác
  @override void dispose() { _titleController.dispose(); super.dispose(); }
}
// 2. Gắn vào Field: TextFormField(controller: _titleController)
```
*Lưu ý cấm kỵ:* Tuyệt đối không dùng chung `initialValue` (Giá trị khởi tạo gốc) VÀ `controller` trong cùng một `TextFormField`. Sẽ Crash app! Dùng 1 trong 2 thôi.

---

## 9. ĐIỀU KHIỂN BÀN PHÍM: `FOCUSNODE`

Bàn phím điện thoại che mất màn hình, làm sao để gõ xong ô Số 1, bấm "Tiếp" trên bàn phím nó tự nhảy sang ô Số 2? Dùng `FocusNode`.

```dart
final _titleFocus = FocusNode();
final _descFocus = FocusNode();

TextFormField(
  focusNode: _titleFocus,
  textInputAction: TextInputAction.next, // Đổi nút Enter thành nút "Next"
  onFieldSubmitted: (_) => _descFocus.requestFocus(), // Ra lệnh nhảy sang Ô số 2
),
TextFormField(
  focusNode: _descFocus, // Điểm đến
  textInputAction: TextInputAction.done, // Đổi nút Enter thành nút "Done" (Xong)
),
```
Đừng quên `.dispose()` FocusNode y như Controller ở hàm `dispose()`!

---

## 10. CHỐNG BẤM ĐÚP (SPAM SUBMIT)

Người dùng bấm nút "Lưu" 10 lần trong 1 giây (do mạng lag). Làm sao chặn?
Cần một biến trạng thái Cờ (Flag): `_isSubmitting`.

```dart
bool _isSubmitting = false;

Future<void> _submit() async {
  if (_isSubmitting) return; // Đang lưu rồi, Cấm bấm thêm!
  if (!_formKey.currentState!.validate()) return; // Form lỗi, Cấm qua!

  setState(() => _isSubmitting = true); // Dựng khiên chống Spam, Hiển thị Vòng xoay
  
  try {
    await luuDuLieuVaoDatabase(); // Mất 3 giây
    if (mounted) Navigator.pop(context); // Quay về
  } finally {
    // Thành công hay Thất bại cũng phải Tắt vòng xoay
    if (mounted) setState(() => _isSubmitting = false); 
  }
}
```

---

## 11. BẮT SỰ KIỆN QUAY LẠI (TRƯỚC KHI THOÁT)

Người dùng lỡ tay vuốt thoát khỏi màn hình, mất hết chữ đang gõ! Cần chèn một lớp Bảo Vệ (Back Interception).

Dùng Widget **`PopScope`** bọc ngoài cùng màn hình Form.

```dart
PopScope(
  canPop: false, // Chặn nút Back tự động
  onPopInvoked: (didPop) async { // Khi User bấm Back
    if (didPop) return;
    
    // Nếu Form đã bị Sửa (Dirty) -> Hiện Bảng Hỏi
    if (_isDirty) { 
      final wantLeave = await showConfirmDialog('Có lỗi, thoát sẽ mất dữ liệu?');
      if (wantLeave) Navigator.of(context).pop(); // Cho phép thoát
    } else {
      Navigator.of(context).pop(); // Chưa gõ gì, Thoát luôn
    }
  },
  child: Scaffold( ... ),
)
```

---

## 12. XỬ LÝ LỖI CUỘN VÀ BÀN PHÍM (KEYBOARD OVERFLOW)

Nếu Form của bạn dài hơn chiều cao màn hình, bàn phím sẽ đè lên Form và báo Lỗi Vàng Đen!

**Giải pháp Tối Thượng:**
Luôn luôn bọc `Form` bên trong một cái **`SingleChildScrollView`**.
Cấu trúc chuẩn của Màn Hình Form:
```dart
Scaffold(
  body: SafeArea(
    child: SingleChildScrollView( // Kéo màn hình lên xuống được
      padding: EdgeInsets.all(16), // Padding tránh bàn phím
      child: Form( // Khung chứa Input
        key: _formKey,
        child: Column( ... )
      ),
    ),
  ),
)
```

---

## 13. DATE PICKER & THỜI GIAN

Ô nhập liệu Ngày tháng không cho người dùng gõ tay (Dễ sai định dạng). Dùng Bảng Chọn (Picker) có sẵn của Flutter.

```dart
void _pickDate() async {
  final date = await showDatePicker(
    context: context,
    initialDate: DateTime.now(),     // Ngày mặc định
    firstDate: DateTime.now(),       // Cấm chọn ngày quá khứ
    lastDate: DateTime(2100),        // Giới hạn tương lai
  );
  
  if (date == null || !mounted) return; // Bấm Cancel
  
  setState(() {
    _selectedDate = date; // Cập nhật biến State để hiển thị lên UI
  });
}
```

---

## 14. LỖI THƯỜNG GẶP VÀ CÁCH ĐỌC

**1. TextFormField assertion failed: initialValue == null || controller == null**
$\rightarrow$ Lỗi Quốc Dân: Khai báo cả `controller` và `initialValue` trong cùng 1 field. Xóa `initialValue`, truyền giá trị đó vào thẳng hàm tạo `TextEditingController(text: '...')`.

**2. A TextEditingController was used after being disposed:**
$\rightarrow$ Do ở hàm `dispose()`, bạn chạy `.dispose()` thằng Controller RỒI, nhưng một luồng Async nào đó sau đó lại gọi `_controller.text`.
$\rightarrow$ Kiểm tra lại các biến `Timer`, luồng Hồi đáp Mạng.

**3. Validator không hiển thị (Gõ sai không hiện chữ đỏ):**
$\rightarrow$ Quên gọi lệnh `_formKey.currentState!.validate()` khi bấm Nút Lưu.

---

## 15. KIẾN THỨC CẦN GHI NHỚ

- Đã thiết kế Form $\rightarrow$ Bắt buộc dùng `Form` Widget + `GlobalKey<FormState>`.
- Các ô nhập văn bản phải dùng `TextFormField`.
- `Validator` là logic Đồng bộ (Sync) bắt lỗi tại chỗ. Không chèn API vào đây.
- Khống chế bàn phím bật/tắt và nhảy Tab bằng `FocusNode`.
- Mọi Controller, FocusNode đều phải tự tay `.dispose()` để chống tràn RAM.
- Hàm `_submit` (Nút Lưu) luôn phải có cờ `_isSubmitting` chặn bấm đúp, và xử lý `.validate()` trước khi Gọi Mạng (Async).

---

## 16. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Nên tạo biến `final _formKey = GlobalKey<FormState>();` ở đâu?
*Đáp án:* Trong ruột của `State<...>`, ở ngay phần khai báo biến. KHÔNG ĐƯỢC tạo bên trong hàm `build()`, nếu không cứ gõ 1 chữ, màn hình vẽ lại, Form mất sạch dữ liệu vì Key mới bị tạo đè lên!

**Câu 2:** Lệnh `FocusScope.of(context).unfocus()` dùng để làm gì?
*Đáp án:* Dùng để ẩn (hạ) bàn phím ảo của điện thoại xuống. Rất hay dùng khi người dùng bấm Lưu, hoặc bấm ra ngoài khoảng trống của màn hình.

---

## 17. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Viết 3 hàm Validator độc lập: Hàm kiểm tra rỗng, Hàm kiểm tra Email (chứa @), Hàm kiểm tra Password dài hơn 6 ký tự.
- **Mức 2 (Vận dụng):** Dựng một Màn hình Đăng nhập (Email, Mật khẩu có hình con mắt Tắt/Mở bằng `setState`). Ấn Enter ở ô Email tự nhảy xuống ô Mật khẩu. Bấm Đăng Nhập gọi Validate.
- **Mức 3 (Phân tích):** Bắt lỗi "Spam Network". Một Nút Bấm khi ấn liên tục tạo ra 10 request API ảo. Đề xuất viết cờ `_isSubmitting` và hiển thị Icon Xoay vòng (CircularProgressIndicator) trên Nút bấm.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 12):** Nâng cấp App Công việc: Xây dựng Màn hình Tạo Task Đầy Đủ (Tiêu đề, Mô tả, Khóa Học Chọn theo List Dropdown, Độ ưu tiên theo Button, Chọn Ngày Chọn Giờ). Có Check Validate toàn bộ và Bắt Sự kiện Cảnh báo khi bấm Back mà chưa Lưu.

---

## 18. KẾT NỐI VỚI BÀI TIẾP THEO

- Tới đây, bạn đã làm Chủ Màn Hình. Từ việc Hiển thị (Layout tĩnh), đến Tương Tác (State), và cả Thu thập Dữ liệu (Form).
- Nhưng tất cả những thứ đó chỉ diễn ra trên... MỘT MÀN HÌNH DUY NHẤT.
- Làm sao để Bấm một Nút ở Màn hình Trang Chủ, App "bay" vèo sang Màn Hình Chi Tiết? Làm sao để Trượt vuốt Màn hình (Swipe Back)? Làm sao xử lý Nút Back thần thánh của Android?

$\rightarrow$ Ở Bài 13, chúng ta sẽ bước vào thế giới **Điều hướng Ứng dụng (Navigation/Routing): Chuyển cảnh, Truyền Dữ Liệu Xuyên Màn Hình và Bí Mật của Deep Linking!**
