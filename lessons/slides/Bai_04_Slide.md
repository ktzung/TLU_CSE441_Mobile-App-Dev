---
marp: true
theme: default
paginate: true
header: 'Bài 04 – Lớp và đối tượng trong Dart'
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

# Bài 04: Lớp và Đối tượng trong Dart
**Biến quy tắc đời thực thành Mô hình phần mềm an toàn**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Sản phẩm đạt được:** 
- Xây dựng hệ thống quản lý Tủ sách Khoa: Không cho phép tạo mã sách rỗng, không cho mượn sách tham khảo (Reference Book) và tự động ghi nhớ trạng thái.

**Vị trí bài học:** 
- Bước đệm quan trọng nhất để hiểu Kiến trúc của Flutter (Bởi vì trong Flutter, mọi Widget, mọi Màn hình đều là một Lớp).

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 1)

**Bối cảnh:**
- Minh được giao viết phần mềm Quản lý Tủ sách. 
- Minh định dùng 3 Danh sách (List) chạy song song:
  1. `List<String> ids` (Mã sách)
  2. `List<String> titles` (Tựa đề sách)
  3. `List<bool> isBorrowed` (Trạng thái đang mượn hay không)

**Thảm họa xảy ra:** 
Khi Minh xóa một cuốn sách ở mảng `titles` nhưng quên xóa trạng thái tương ứng ở mảng `isBorrowed`, mọi dữ liệu bị lệch pha! Cuốn "Dart căn bản" bỗng nhiên mang trạng thái của cuốn "Mạng máy tính".

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 2)

Lại có một lỗi khác: Ai đó lỡ tay đặt trạng thái `isBorrowed = true` cho một cuốn Sách Từ Điển, mặc dù quy định của Khoa là "Sách Từ Điển chỉ được đọc tại chỗ, cấm mang về".

$\rightarrow$ **Vấn đề cốt lõi:** Dữ liệu và Quy tắc đang bị tách rời. Bất kỳ hàm nào cũng có thể chọc vào làm hỏng dữ liệu.
Chúng ta cần một khái niệm Gom Dữ liệu và Quy tắc của 1 thực thể vào chung 1 khối. Khối đó gọi là **ĐỐI TƯỢNG (Object)**.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Phân biệt:** Class, Object, Instance, Reference (Tham chiếu) và State (Trạng thái).
- **Khai báo:** Field (Thuộc tính), Constructor (Hàm khởi tạo), Getter, Setter và Method (Phương thức).
- **Áp dụng:** Tính Đóng gói (Encapsulation) và quyền Riêng tư (Privacy `_`) trong Dart.
- **Thiết kế:** Invariant (Bất biến) và State Transition (Chuyển trạng thái).
- **Phân tích:** Nhận diện các "Data Bag" (Túi đựng dữ liệu rỗng tuếch không có quy tắc bảo vệ) và code rò rỉ trạng thái.

---

## 4. BẢN ĐỒ KIẾN THỨC

Để biến thế giới thực thành code, chúng ta đi theo lộ trình:

```text
Yêu cầu đời thực (Cuốn sách, Sinh viên)
  → 1. Xác định Thực thể (Class)
  → 2. Khai báo Dữ liệu + Quy tắc không thể phá vỡ (Invariant)
  → 3. Tạo Cửa ngõ kiểm duyệt khi đẻ ra Object (Constructor)
  → 4. Tạo Cửa ngõ thay đổi (Public Methods) 
  → 5. Khóa cửa sau (Private fields `_`)
  → 6. Viết Unit Test chứng minh các cửa hoạt động đúng.
```

---

## 5. KHÁM PHÁ KIẾN THỨC MỚI
### 5.1. Class, Object và Reference (Trực giác)

- **Class (Lớp):** Là *Bản thiết kế* (Ví dụ: Bản vẽ kỹ thuật của một chiếc xe hơi). Nó chỉ định nghĩa xe có màu gì, bánh xe chạy ra sao.
- **Object (Đối tượng):** Là chiếc xe Hơi thật được chế tạo ra từ bản vẽ. Nó chiếm không gian thật (Bộ nhớ RAM). Trong kỹ thuật còn gọi là **Instance (Bản thể)**.
- **Reference (Tham chiếu):** Là Chìa khóa / Dây thừng buộc vào chiếc xe đó. (Một chiếc xe có thể có 2, 3 chìa khóa).

---

### 5.1. Class, Object và Reference (Mã nguồn)

```dart
// 1. Bản thiết kế (Class)
class Book {
  Book(this.id, this.title);
  final String id;
  String title;
}

void main() {
  // 2. Chế tạo Object thật (Instance) và buộc dây `first` vào nó
  final first = Book('D01', 'Dart cơ bản');
  
  // 3. Buộc thêm 1 dây `alias` vào CÙNG 1 Object đó (Tham chiếu)
  final alias = first; 
  alias.title = 'Dart thực hành'; // Kéo dây alias, đổi chữ
  
  // Kết quả ra 'Dart thực hành'. Vì 2 dây cùng trỏ 1 chiếc xe!
  print(first.title); 
}
```

---

### 5.2. Sự hiểu lầm về từ khóa `final`

`final` KHÔNG làm cho Đối tượng bị đóng băng (Bất biến).
`final` chỉ là cái Còng tay khóa chặt **Dây tham chiếu**, không cho phép bạn đổi dây sang chiếc xe khác!

<div class="highlight">

```dart
final book = Book('D01', 'Dart');

// HỢP LỆ: Chiếc xe vẫn mở cửa, bạn vẫn thay sơn (title) được.
book.title = 'Dart 3'; 

// LỖI!: Bạn đang chặt dây `book` để nối sang chiếc xe MỚI. `final` cấm điều này!
book = Book('D02', 'UI'); 
```
</div>

---

### 5.3. Fields (Thuộc tính) và Methods (Hành vi)

- **Fields:** Dữ liệu của Đối tượng.
- **Methods:** Hành động mà Đối tượng đó có thể làm.

**Thiết kế sai lầm (Data Bag - Chiếc túi rỗng):**
```dart
class WeakBook {
  String id = '';
  String title = '';
  bool isBorrowed = false; // Mở toang cửa cho ai đổi thì đổi
  bool canBorrow = true;
}
```
Lỗi của Data Bag là: Một lập trình viên lơ đãng có thể viết `book.isBorrowed = true` đối với cuốn sách cấm mượn. Lớp `WeakBook` bất lực đứng nhìn dữ liệu của mình bị phá hoại!

---

### 5.4. Đóng gói (Encapsulation) và Bảo vệ Dữ liệu

Hãy chuyển quyền quyết định vào bên trong Object.

```dart
class Book {
  Book(this.id, this.title, {this.canBorrow = true});
  
  final String id;
  String title;
  final bool canBorrow;
  
  // Khóa trái cửa (Private) bằng dấu gạch dưới "_"
  bool _isBorrowed = false;

  // Lỗ nhòm (Getter): Cho người ngoài xem trạng thái, không cho sửa
  bool get isBorrowed => _isBorrowed;

  // Cửa chính (Method): Kiểm tra luật lệ rồi mới cho mượn
  bool borrow() {
    if (!canBorrow || _isBorrowed) return false; // Cấm mượn!
    _isBorrowed = true; // Hợp lệ, đổi trạng thái
    return true;
  }
}
```

---

### 5.5. Constructor (Hàm khởi tạo): Cổng vào trạng thái

Constructor chạy NGAY KHI chế tạo Object. Trách nhiệm của nó là không để Object được sinh ra trong trạng thái "Bị Dị tật".

```dart
class Book {
  // Lọc đầu vào bằng Initializer List (dấu hai chấm `:`)
  Book({required String id, required String title})  
        : id = _requireText(id, 'id'),
        _title = _requireText(title, 'title');

  final String id;
  String _title;

  static String _requireText(String input, String field) {
    if (input.trim().isEmpty) {
      throw ArgumentError('$field không được rỗng'); // Chặn đứng dị tật!
    }
    return input.trim();
  }
}
```

---

### 5.6. Named Constructor (Hàm khởi tạo có tên)

Nếu một Lớp có nhiều cách sinh ra khác nhau (Ví dụ: Sách thường và Sách tham khảo), Dart cho phép đặt tên Constructor.

```dart
class Book {
  // Cách đẻ số 1: Sách thường (Được mượn)
  Book.regular({required String id, required String title})
      : this._(id: id, title: title, canBorrow: true);

  // Cách đẻ số 2: Sách tham khảo (Cấm mượn)
  Book.reference({required String id, required String title})
      : this._(id: id, title: title, canBorrow: false);

  // Hàm khởi tạo "Chìm" (Private) dùng làm lõi chung để 2 thằng trên xài ké
  Book._({required this.id, required this.title, required this.canBorrow});
  
  final String id; final String title; final bool canBorrow;
}
```

---

### 5.7. Factory Constructor (Xưởng đúc thông minh)

Bình thường Constructor gọi là đẻ ra ngay 1 Object MỚI.
**Factory** thì thông minh hơn: Nó có quyền kiểm tra, trả về Object CŨ (đã tạo trước đó để tiết kiệm RAM) hoặc báo Lỗi từ chối đẻ.

```dart
factory Book.fromJson(Map<String, Object?> json) {
  final id = json['id'];
  final title = json['title'];
  
  // Kiểm tra định dạng có đúng JSON sách không
  if (id is! String || title is! String) {
    throw const FormatException('JSON không hợp lệ.');
  }
  
  // Trả về một Named Constructor thông thường
  return Book.regular(id: id, title: title);
}
```
*Ghi chú: Bạn sẽ gặp Factory cực kỳ nhiều ở Bài 14-15 (Xử lý API).*

---

### 5.8. Tính riêng tư (Privacy) trong Dart

Ngôn ngữ Java/C# dùng chữ `private`. Dart không có chữ đó.
Thay vào đó, Dart quy ước: **Cứ Tên biến bắt đầu bằng dấu gạch dưới `_` là Private.**

> **CẢNH BÁO QUAN TRỌNG:**
> Tính Private của Dart chỉ có tác dụng ở cấp độ **Tập tin (Library/File)**.
> Nghĩa là: Nếu 2 Lớp (Class) được viết chung trong 1 File (Ví dụ: `main.dart`), chúng nó vẫn có thể vạch áo cho nhau xem biến `_private` của nhau. 
> Bắt buộc phải Tách ra 2 File khác nhau thì tính bảo mật mới phát huy!

---

### 5.9. Setter và Vấn đề "Thay tên đổi họ"

Nếu field `_title` là private, làm sao cập nhật tựa sách?

*Sai lầm phổ biến:* Tạo 1 cái Setter vô tri không kiểm tra gì cả:
```dart
set title(String value) => _title = value; // Lỡ user nhét chữ Rỗng vào thì sao?
```

*Cách chuyên nghiệp:* Tạo Method mang tính Nghiệp vụ:
```dart
void rename(String newTitle) {
  _title = _requireText(newTitle, 'title'); // Chạy qua hàm lọc chữ Rỗng
}
```
$\rightarrow$ "Rename" là ngôn ngữ của thế giới thực. Gọi `book.rename()` dễ hiểu hơn rất nhiều so với `book.title = ...`.

---

### 5.10. State Transition (Chuyển đổi trạng thái)

State Machine (Cỗ máy trạng thái) cho một cuốn sách:
- Đang trên kệ (`available`) $\rightarrow$ Mượn $\rightarrow$ Đang được mượn (`borrowed`).
- Đang được mượn (`borrowed`) $\rightarrow$ Trả $\rightarrow$ Đang trên kệ (`available`).

<div class="highlight">

**Tư duy sai lầm: Hàm công tắc (Toggle)**
```dart
void borrow() => _isBorrowed = !_isBorrowed; 
```
*Tác hại:* Lỡ sách đang bị Mượn, có người lại gọi lệnh Mượn lần nữa, đáng lẽ phải Báo Lỗi thì máy lại lật công tắc biến nó thành sách Đã Trả??? Rất vô lý!
</div>

---

### 5.11. Code State Transition Đúng chuẩn

Hàm Method phải có Đầu vào rõ ràng và Đầu ra đúng luật.

```dart
bool giveBack() { // Hàm trả sách
  if (!_isBorrowed) {
    return false; // Thất bại: Sách đang cất ở kệ mà, Trả cái gì?
  }
  _isBorrowed = false; // Thành công: Cất lên kệ
  return true;
}
```
Trả về kiểu `bool` giúp phần mềm báo cho người dùng biết thao tác có thành công hay không. Không nên lạm dụng `throw Exception` cho mọi thứ.

---

### 5.12. Deep Dive: Mutable vs Immutable Object (Phần 1)

- **Mutable (Biến đổi):** Object có thể thay đổi dữ liệu bên trong. Hàm `giveBack()` ở trên đang làm thay đổi `_isBorrowed`. 
  - *Dùng khi:* Mô phỏng thứ có Vòng đời thực (Giỏ hàng, Cuốn sách).
- **Immutable (Bất biến):** Object "đóng băng" vĩnh viễn sau khi sinh ra. Nếu muốn đổi, phải Đập đi xây cái MỚI hoàn toàn!
  - *Dùng khi:* Dữ liệu cấu hình, Giao diện tĩnh. Đặc biệt **Flutter cực kỳ yêu thích Immutable Object**.

---

### 5.12. Deep Dive: Mutable vs Immutable Object (Phần 2)

Cách tạo Immutable Object an toàn:
```dart
class StudyTask {
  const StudyTask({required this.id, required this.title, this.done = false});
  final String id; final String title; final bool done; // Toàn bộ final!

  // Hàm tạo ra "Bản Sao" (Copy) có thay đổi
  StudyTask copyWith({String? title, bool? done}) {
    return StudyTask(
      id: id, // id cấm đổi
      title: title ?? this.title, // Nếu truyền mới thì lấy mới, không thì giữ cũ
      done: done ?? this.done,
    );
  }
}
```

---

### 5.13. So sánh Object (Identity và Equality)

Hãy xem đoạn code sau:
```dart
final a = Book.regular(id: 'D01', title: 'Dart');
final b = Book.regular(id: 'D01', title: 'Dart');
print(a == b); 
```
*Kết quả:* **`false`**. Vì máy tính cấp 2 vùng nhớ RAM khác nhau cho 2 cuốn sách. Mặc định `==` là so sánh Vùng Nhớ (Identity).

Muốn máy hiểu 2 sách cùng mã `D01` là một? Bạn phải Override hàm `==` và `hashCode`. (Chi tiết nâng cao học ở bài sau).

---

## 6. VÍ DỤ THỰC TẾ HOÀN CHỈNH (Hệ thống Thư viện)

Xây class Quản lý (Library) để quản lý Class Sách (Book):

```dart
class Library {
  // Private Map: Kho sách, Khóa chặt cấm người ngoài chọc vào
  final Map<String, Book> _books = {};

  // Getter: Chỉ cho xem Danh sách, Cấm thêm xóa (unmodifiable)
  List<Book> get books => List.unmodifiable(_books.values);

  // Chức năng mượn sách bằng Mã
  bool borrowById(String id) {
    // 1. Tìm sách có trong kho không (findById là hàm tự viết)
    final book = findById(id);
    
    // 2. Dùng Null-aware (?): Nếu null thì khỏi mượn. Nếu có thì xài hàm của Book
    return book?.borrow() ?? false;
  }
}
```

---

## 7. THIẾT KẾ SAI VÀ CÁCH ĐỌC LỖI

**1. Lỗi Non-nullable chưa khởi tạo**
```text
Non-nullable instance field 'title' must be initialized.
```
$\rightarrow$ Quên truyền `title` vào tham số Constructor, hoặc quên khai báo `late`.

**2. Lỗi đổi biến final**
```text
'id' can't be used as a setter because it's final.
```
$\rightarrow$ Lỡ tay code gán đè. Nếu ID thực sự được đổi theo nghiệp vụ, hãy bỏ chữ `final` đi.

**3. Lỗi gọi đệ quy vô hạn**
```dart
set title(String value) => title = value; // CỰC KỲ NGUY HIỂM! Stack overflow!
```
$\rightarrow$ Setter trùng tên lại gọi vào chính nó. Phải gán vào biến chìm: `_title = value`.

---

## 8. KHI NÀO NÊN VÀ KHÔNG NÊN TẠO LỚP (CLASS)

**KHÔNG NÊN:** 
- Đừng tạo Class khi bạn chỉ muốn nhóm 2 kết quả rời rạc. (Ví dụ: Hàm trả về `Tọa độ X và Y`. Hãy dùng `Record` hoặc `Tuple` thay vì đẻ ra Class `ToaDo`).
- Đừng tạo Class "Mù quáng" kiểu Utility chỉ chứa toàn hàm `static` (Giống Java). Dart hỗ trợ hàm viết trực tiếp vào file.

**NÊN TẠO:** 
- Dữ liệu có Vòng đời / Quy định / Trạng thái chuyển đổi phức tạp (Vé xe, Giỏ hàng, Cuốn sách).
- Một khái niệm xuất hiện trên 3 lần trong toàn bộ dự án.

---

## 9. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Class khác Object thế nào?
*Đáp án:* Class là bản vẽ kỹ thuật. Object là chiếc xe hơi được làm ra từ bản vẽ đó.

**Câu 2:** Tại sao Constructor lại phải Validate (Kiểm tra) giá trị?
*Đáp án:* Để Object không bao giờ bị ra đời với "dị tật" (Dữ liệu sai luật). Code ngoài gọi mượn xài sẽ an tâm 100%.

**Câu 3:** Khai báo hàm `bool _isBorrowed = false;` trong file `main.dart` thì ai có quyền truy cập?
*Đáp án:* BẤT CỨ LỚP NÀO được viết chung trong file `main.dart`. Muốn cấm tuyệt đối, phải đưa lớp Book ra file riêng!

---

## 10. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Nhìn code và đếm xem có bao nhiêu Object được tạo ra.
- **Mức 2 (Vận dụng):** Xây class `BankAccount`. Thuộc tính `_balance` (Số dư). Hàm `withdraw` (Rút tiền) không được phép rút âm hoặc rút lố số dư.
- **Mức 3 (Phân tích):** Phân tích lỗi của class `Task` có hàm `setStatus(bool done)` mà quên kiểm tra xem `done` có logic hay không.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 04):** Xây dựng bộ máy `Library`, `Book`, `Member` kết nối với nhau để vận hành chức năng cho mượn giới hạn 3 cuốn/sinh viên.

---

## 11. KẾT NỐI VỚI BÀI TIẾP THEO

- Object `Book` hoạt động quá hoàn hảo.
- Nhưng bỗng một ngày Thư viện bổ sung thêm E-Book (Sách điện tử). Sách điện tử không cần quản lý Kho, mượn vô số lần bằng link download, không bao giờ hư hỏng.
- Nếu bạn tạo một Class `EBook` mới, bạn phải COPY-PASTE lại toàn bộ các hàm `id`, `title` từ Class `Book`. Quá tốn công!

$\rightarrow$ Bài 05 sẽ giải quyết triệt để vấn đề này với siêu năng lực: **Kế thừa (Inheritance) - Cha truyền Con nối, Abstract Class và Mixin!**
