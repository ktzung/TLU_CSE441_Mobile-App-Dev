# Bài 04 — Lớp và đối tượng trong Dart: biến quy tắc đời thực thành mô hình an toàn

## 1. Câu chuyện mở đầu: tủ sách không chỉ là một danh sách biến

Minh được giao viết chương trình quản lý tủ sách khoa. Phiên bản đầu dùng ba list song song: một list mã, một list tiêu đề và một list trạng thái mượn. Khi xóa phần tử ở list tiêu đề nhưng quên xóa cùng vị trí ở list trạng thái, cuốn “Dart căn bản” bỗng mang trạng thái của cuốn “Mạng máy tính”. Một hàm khác đặt trạng thái thành `borrowed` dù đó là sách chỉ đọc tại chỗ.

Vấn đề không nằm ở cú pháp list. Dữ liệu và quy tắc đang bị tách rời, bất kỳ đoạn mã nào cũng có thể tạo một trạng thái vô nghĩa. Lập trình hướng đối tượng cho phép gom dữ liệu của một thực thể và các hành vi hợp lệ của nó vào cùng một ranh giới. Một `Book` không chỉ “chứa field”; nó bảo vệ điều luôn phải đúng về một cuốn sách.

Trong Student Life Companion, tư duy này sẽ tiếp tục với `StudyTask`, `StudentProfile`, repository và widget. Nếu hiểu lớp như một cách giữ invariant thay vì một chiếc túi đựng biến, bạn sẽ thiết kế được code dễ đọc, kiểm thử và thay đổi hơn.

## 2. Mục tiêu học tập và bản đồ khái niệm

Sau bài này, người học có thể:

- phân biệt class, object, instance, reference và state;
- khai báo field, constructor, named constructor, getter, setter và method;
- áp dụng null safety và `final` trong mô hình;
- giải thích encapsulation và privacy theo library của Dart;
- thiết kế invariant và state transition;
- hiểu identity, equality và `hashCode` ở mức nền tảng;
- chọn immutable hoặc mutable object theo yêu cầu;
- phân tích luồng tạo/gọi object theo input–processing–output;
- nhận diện các thiết kế “data bag”, mutable state bị rò và constructor không an toàn;
- viết unit test cho hành vi thay vì private implementation.

Bản đồ:

```text
Yêu cầu đời thực
  → xác định thực thể
  → dữ liệu + invariant
  → constructor tạo state hợp lệ
  → public methods tạo transition hợp lệ
  → private fields chặn sửa tùy tiện
  → tests chứng minh contract
```

## 3. Class, object và reference: trực giác trước cú pháp

Class là bản mô tả kiểu: một `Book` có dữ liệu gì và nhận những thông điệp nào. Object là một instance cụ thể được tạo từ class. Biến object thường giữ **reference** tới instance, không sao chép toàn bộ object.

```dart
class Book {
  Book(this.id, this.title);

  final String id;
  String title;
}

void main() {
  final first = Book('D01', 'Dart cơ bản');
  final alias = first;
  alias.title = 'Dart thực hành';
  print(first.title); // Dart thực hành
}
```

`first` và `alias` trỏ cùng instance. `final first` ngăn gán reference khác cho biến `first`; nó không làm object bất biến. Đây là nguồn nhầm lẫn phổ biến:

```dart
final book = Book('D01', 'Dart');
book.title = 'Dart 3';       // hợp lệ
// book = Book('D02', 'UI'); // lỗi: không thể gán lại biến final
```

Identity trả lời “có phải cùng object không?”. Hai object khác nhau có cùng dữ liệu vẫn có identity khác, trừ khi class định nghĩa value equality.

Câu kiểm tra: nếu hai biến trỏ cùng một mutable object, thay đổi qua biến thứ nhất có thấy qua biến thứ hai không? Có, vì cả hai quan sát cùng state.

## 4. Field, method và trách nhiệm

Field lưu state; method biểu diễn hành vi. Một mô hình yếu thường public mọi field và để caller tự phối hợp:

```dart
class WeakBook {
  String id = '';
  String title = '';
  bool isBorrowed = false;
  bool canBorrow = true;
}
```

Caller có thể tạo id rỗng hoặc đặt `isBorrowed = true` cho sách không được mượn. Mô hình tốt chuyển quyết định vào object:

```dart
class Book {
  Book({
    required this.id,
    required this.title,
    this.canBorrow = true,
  });

  final String id;
  String title;
  final bool canBorrow;
  bool _isBorrowed = false;

  bool get isBorrowed => _isBorrowed;

  bool borrow() {
    if (!canBorrow || _isBorrowed) return false;
    _isBorrowed = true;
    return true;
  }
}
```

Method không chỉ là “hàm nằm trong class”; nó là cổng thay đổi state có thể bảo vệ quy tắc. Đừng thêm method chỉ để biến mọi hàm thành OOP. Hành vi nên nằm ở object khi cần dữ liệu/invariant của object đó.

## 5. Constructor: cổng vào trạng thái hợp lệ

Constructor chạy khi tạo object. Với field non-nullable, Dart yêu cầu chúng được gán trước khi construction hoàn tất. Constructor tốt chuẩn hóa và validate input:

```dart
class Book {
  Book({
    required String id,
    required String title,
    required String author,
  })  : id = _requireText(id, 'id'),
        _title = _requireText(title, 'title'),
        author = _requireText(author, 'author');

  final String id;
  String _title;
  final String author;
  bool _isBorrowed = false;

  static String _requireText(String input, String field) {
    final value = input.trim();
    if (value.isEmpty) {
      throw ArgumentError.value(input, field, 'không được rỗng');
    }
    return value;
  }
}
```

Luồng:

1. Caller cung cấp input thô.
2. Initializer list chạy trước constructor body.
3. `_requireText` trim và kiểm tra.
4. Nếu lỗi, construction dừng; object không tồn tại nửa hợp lệ.
5. Nếu tất cả hợp lệ, reference tới object hoàn chỉnh được trả.

Không nên tạo object invalid rồi yêu cầu caller nhớ gọi `initialize()` hoặc `validate()` sau đó. “Make invalid states unrepresentable” là đích thiết kế quan trọng.

## 6. Các dạng constructor trong Dart

Generative constructor tạo instance mới. Named constructor biểu đạt cách tạo có ý nghĩa:

```dart
class Book {
  Book.regular({required String id, required String title})
      : this._(id: id, title: title, canBorrow: true);

  Book.reference({required String id, required String title})
      : this._(id: id, title: title, canBorrow: false);

  Book._({
    required String id,
    required String title,
    required this.canBorrow,
  })  : id = _requireText(id, 'id'),
        _title = _requireText(title, 'title');

  final String id;
  String _title;
  final bool canBorrow;
}
```

Redirecting constructor dùng `: this(...)` để gom initialization. `factory` constructor không bắt buộc trả instance mới; nó có thể validate, cache hoặc trả subtype:

```dart
factory Book.fromJson(Map<String, Object?> json) {
  final id = json['id'];
  final title = json['title'];
  if (id is! String || title is! String) {
    throw const FormatException('Book JSON không hợp lệ.');
  }
  return Book.regular(id: id, title: title);
}
```

Không dùng factory chỉ vì “trông chuyên nghiệp”. Dùng khi cần quyền quyết định instance trả về hoặc constructor không thể làm trực tiếp. JSON mapping sẽ được đào sâu ở Bài 14–15.

## 7. Encapsulation và privacy theo library

Tên bắt đầu `_` là private trong **library**, không hẳn private tuyệt đối theo từng class. Các file dùng `part` cùng library có thể truy cập. Trong package thông thường, ranh giới file/library thường đủ để buộc caller dùng public API.

```dart
bool _isBorrowed = false;
bool get isBorrowed => _isBorrowed;
```

Getter chỉ đọc không tự động làm object immutable; method khác vẫn có thể đổi private field. Encapsulation không có nghĩa “càng nhiều getter/setter càng tốt”. Setter dưới đây không thêm bảo vệ:

```dart
set title(String value) => _title = value; // cho phép rỗng
```

Tốt hơn:

```dart
void rename(String value) {
  _title = _requireText(value, 'title');
}
```

`rename` diễn đạt ý định và có chỗ đặt rule/audit. Setter có validation vẫn hợp lệ khi assignment semantics tự nhiên. Chọn API dựa trên ngôn ngữ miền.

## 8. Invariant và state transition

Invariant là điều phải đúng ở mọi thời điểm quan sát hợp lệ, ví dụ:

- id/title không rỗng;
- sách tham khảo không borrowed;
- due date chỉ tồn tại khi một loan active;
- mã sách không đổi sau tạo.

State machine cho Book:

```text
regular available --borrow--> regular borrowed
regular borrowed  --return--> regular available
reference available --borrow--> rejected
available --return--> rejected
borrowed  --borrow--> rejected
```

Sai lầm là dùng toggle:

```dart
void borrow() => _isBorrowed = !_isBorrowed;
```

Gọi `borrow()` lần hai lại trả sách, trái ngôn ngữ nghiệp vụ. Method phải có precondition và postcondition rõ:

```dart
bool giveBack() {
  if (!_isBorrowed) return false;
  _isBorrowed = false;
  return true;
}
```

`bool` đủ nếu caller chỉ cần thành/bại. Nếu cần lý do “đang được mượn” hay “chỉ đọc tại chỗ”, dùng enum/sealed result. Không ném exception cho mọi từ chối nghiệp vụ dự kiến.

## 9. Null safety, `late`, `final` và `const`

Non-nullable field buộc mô hình rõ. Đừng thêm `?` chỉ để compiler im lặng:

```dart
String? title; // nếu business yêu cầu title, đây là mô hình yếu
```

`late` hứa sẽ gán trước khi đọc; lời hứa sai gây `LateInitializationError` runtime. Constructor initialization thường an toàn hơn. `late final` hữu ích khi dependency chỉ có thể khởi tạo theo lifecycle.

`final` field gán một lần reference/value. Với collection:

```dart
final List<Book> books = [];
books.add(book); // hợp lệ
```

Muốn ngăn caller sửa, dùng unmodifiable view/copy. `const` tạo compile-time canonical instance khi constructor và arguments const:

```dart
class Point {
  const Point(this.x, this.y);
  final int x;
  final int y;
}
```

Const phù hợp value object bất biến; mutable `Book` không thể có const constructor với mutable field.

## 10. Mutable và immutable object

Mutable object thay đổi identity giữ nguyên:

```dart
book.rename('Tên mới');
```

Immutable object tạo instance mới:

```dart
class StudyTask {
  const StudyTask({required this.id, required this.title, this.done = false});
  final String id;
  final String title;
  final bool done;

  StudyTask copyWith({String? title, bool? done}) => StudyTask(
    id: id,
    title: title ?? this.title,
    done: done ?? this.done,
  );
}
```

Immutable dễ dự đoán, chia sẻ, so sánh snapshot và hợp Flutter state. Mutable phù hợp object có lifecycle/hành vi tự nhiên nếu mutation đóng gói. Không có lựa chọn tuyệt đối; quan trọng là ownership và API.

Sai lầm shallow immutability:

```dart
class Shelf {
  const Shelf(this.books);
  final List<Book> books; // list bên ngoài vẫn sửa được
}
```

Cần copy/unmodifiable và cân nhắc object con có mutable không.

## 11. Identity, equality, `hashCode` và `toString`

Mặc định, class object so sánh theo identity:

```dart
final a = Book.regular(id: 'D01', title: 'Dart');
final b = Book.regular(id: 'D01', title: 'Dart');
print(a == b); // false nếu không override
```

Nếu `Book` là entity, identity miền có thể là id. Nếu override `==`, phải override `hashCode` nhất quán; nếu `a == b` thì hashCode phải bằng. Không dùng mutable field trong hash nếu object nằm trong `Set/Map key`, vì thay đổi field làm lookup hỏng.

```dart
@override
bool operator ==(Object other) =>
    identical(this, other) || other is Book && other.id == id;

@override
int get hashCode => id.hashCode;
```

Quyết định equality theo miền, không copy mẫu. `toString` phục vụ debug, không phải serialization schema:

```dart
@override
String toString() => 'Book(id: $id, title: $_title, borrowed: $_isBorrowed)';
```

Đừng parse ngược `toString` để lưu dữ liệu; format có thể thay đổi.

## 12. Ví dụ thực tế hoàn chỉnh: Book và Library

```dart
class Library {
  final Map<String, Book> _books = {};

  List<Book> get books => List.unmodifiable(_books.values);

  bool add(Book book) {
    if (_books.containsKey(book.id)) return false;
    _books[book.id] = book;
    return true;
  }

  Book? findById(String id) => _books[id.trim()];

  bool borrowById(String id) => findById(id)?.borrow() ?? false;
}
```

Phân tích input–processing–output của `borrowById`:

- Input: id từ caller.
- Processing 1: `findById` chuẩn hóa và tra map.
- Processing 2: null-aware call chỉ gọi `borrow` nếu tìm thấy.
- Processing 3: Book kiểm tra `canBorrow` và state.
- Output: true khi transition xảy ra, false khi id vắng hoặc bị từ chối.

Library sở hữu invariant uniqueness của collection; Book sở hữu invariant của một cuốn. Không để Library tự gán private state của Book. Khi quy tắc liên quan nhiều sách/người mượn, service/aggregate có thể sở hữu.

## 13. Thiết kế sai, thông báo lỗi và cách đọc

**Field non-nullable chưa khởi tạo**

```text
Non-nullable instance field 'title' must be initialized.
```

Đọc: compiler không chứng minh constructor gán title. Sửa bằng initializer/constructor parameter; không thêm `late` tùy tiện.

**Gán field final**

```text
'id' can't be used as a setter because it's final.
```

Đọc: code đang thay entity identity đã khai báo bất biến. Sửa caller hoặc mô hình nếu requirement thật sự cho phép đổi.

**LateInitializationError**

```text
LateInitializationError: Field '_repository' has not been initialized.
```

Đọc stack trace tới lần đọc đầu; tìm đường lifecycle chưa gán. Ưu tiên constructor injection.

**Stack overflow trong setter**

```dart
set title(String value) => title = value;
```

Setter gọi chính nó. Gán backing field `_title` sau validation.

**Unsupported operation khi sửa list**

```text
Unsupported operation: Cannot add to an unmodifiable list
```

Đây có thể là contract đúng: caller phải gọi `library.add`, không sửa getter. Đừng “sửa” bằng cách trả mutable list.

Phòng tránh: analyzer strict, constructor tests, transition table, review public API và không expose mutable state.

## 14. Khi nên và không nên tạo class

Nên tạo class khi dữ liệu có identity, invariant, lifecycle hoặc hành vi; khi một khái niệm được dùng ở nhiều nơi; khi type giúp loại bỏ tham số rời dễ nhầm.

Không cần class cho mọi cặp giá trị tạm. Record phù hợp kết quả nhỏ:

```dart
({int available, int borrowed}) summarize(List<Book> books) { ... }
```

Top-level pure function phù hợp thuật toán không thuộc object cụ thể. Static utility class chỉ chứa static methods thường là namespace giả; Dart có top-level functions/library.

Tránh “anemic domain model” nếu mọi rule nằm ở service và object chỉ có getter/setter. Nhưng cũng tránh “god object” biết database, UI, HTTP. Đặt hành vi nơi có dữ liệu và trách nhiệm tự nhiên.

Câu kiểm tra: nếu bỏ class này và dùng record/map, ta mất invariant, identity hay polymorphism nào? Nếu không mất gì, class có thể chưa cần.

## 15. Kiểm thử object theo contract

Test constructor và hành vi công khai:

```dart
group('Book', () {
  test('rejects a blank title', () {
    expect(
      () => Book.regular(id: 'D01', title: '   '),
      throwsArgumentError,
    );
  });

  test('borrow is not a toggle', () {
    final book = Book.regular(id: 'D01', title: 'Dart');
    expect(book.borrow(), isTrue);
    expect(book.borrow(), isFalse);
    expect(book.isBorrowed, isTrue);
  });
});
```

Không test `_isBorrowed` trực tiếp; getter/result là contract. Mỗi test tạo fixture riêng để tránh state rò. Test cả state sau thao tác thất bại, không chỉ bool. Property/invariant hữu ích: sau bất kỳ chuỗi public calls, reference book không bao giờ borrowed.

Test không chứng minh mọi thiết kế tốt, nhưng khiến rule thực thi được và bảo vệ refactor.

## 16. Hình minh họa và hướng dẫn tự học

Ba hình nên có trong slide/tài liệu:

1. **Object/reference diagram:** hai biến `first`, `alias` cùng mũi tên tới một Book; một biến thứ ba tới Book khác. Màu khác cho reference và object state.
2. **Construction gate:** input thô đi qua trim/validate; nhánh lỗi dừng trước object; nhánh đúng tạo instance hợp lệ.
3. **Book state machine:** available/borrowed/reference với cạnh success và rejected nét đứt.

Alt text phải mô tả quan hệ, không chỉ “sơ đồ OOP”. Khi tự học, hãy lấy một thực thể quen thuộc—tài khoản, vé xe, task—viết invariant và state table trước khi code. Sau đó cố dùng public API tạo state sai; nếu làm được, ranh giới còn hở.

## 17. Câu hỏi ôn tập và đáp án giải thích

1. **Class khác object thế nào?** Class mô tả kiểu/hợp đồng; object là instance có state cụ thể.
2. **`final` reference có làm object immutable?** Không. Nó chỉ ngăn biến trỏ object khác; member mutable vẫn đổi được.
3. **Tại sao constructor phải validate?** Để object không tồn tại ở trạng thái sai và rule không bị lặp ở caller.
4. **Private trong Dart có phạm vi nào?** Library, nhận biết bằng prefix `_`.
5. **Getter khác public field ra sao?** Getter cho API đọc có thể tính toán/ẩn representation; nhưng getter không tự tạo immutability.
6. **Vì sao borrow không nên toggle?** Tên hành vi có precondition/postcondition; gọi lại phải bị từ chối, không thực hiện hành vi ngược.
7. **Khi nào dùng factory?** Khi việc tạo cần trả cached/subtype/instance đã xử lý hoặc logic không phù hợp generative constructor.
8. **Vì sao override equality phải override hashCode?** Collection hash dựa contract: object bằng nhau phải có cùng hash.
9. **Tại sao không dùng mutable field trong hashCode?** Thay field sau khi insert làm object nằm sai bucket và lookup thất bại.
10. **Mutable object luôn xấu?** Không; nó phù hợp lifecycle tự nhiên nếu ownership/mutation được đóng gói và test.

## 18. Bài tập bốn mức và kết nối Lab 04

### Mức 1 — Nhận biết

Đọc năm khai báo và xác định class/object/reference/final/mutable field. Dự đoán output khi hai biến cùng trỏ một object. Liệt kê ba invariant của `StudentProfile`.

### Mức 2 — Vận dụng

Xây `BankAccount` có accountNumber bất biến, private balance, deposit/withdraw validation. Viết test số tiền 0, âm, vượt số dư và chuỗi giao dịch.

### Mức 3 — Phân tích

Cho class public setters cho `startDate`, `endDate`, `status`. Tìm đường tạo end trước start hoặc completed không có end. Đề xuất constructor/method/state machine và so sánh exception với typed result.

### Mức 4 — Sáng tạo

Thiết kế aggregate mượn sách gồm Member, Book, LoanPolicy. Quyết định rule nào thuộc entity nào/service nào; vẽ state diagram; thiết kế equality; viết 12 test và giải thích trade-off mutable/immutable.

### Kết nối Lab 04

Lab 04 biến toàn bộ lý thuyết thành tủ sách chạy được: constructor validation, named constructor, borrow/return, Library uniqueness, unmodifiable collection, test transition và rubric. Trước khi mở lab, hãy viết state table từ trí nhớ; nếu code khác table, ưu tiên sửa thiết kế chứ không sửa kỳ vọng tùy tiện.
