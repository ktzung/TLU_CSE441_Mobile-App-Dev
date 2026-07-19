# Lab 04 — Xây trình quản lý tủ sách bằng lớp và đối tượng

## 1. Bối cảnh và vấn đề cần giải quyết

Khoa đang quản lý một tủ sách nhỏ bằng bảng tính. Khi số lượt mượn tăng, ba lỗi xuất hiện thường xuyên: hai cuốn có cùng mã, một cuốn bị mượn hai lần và sách tham khảo bị mang khỏi phòng đọc. Bạn được giao xây một chương trình Dart console để bảo vệ các quy tắc này ngay trong mô hình đối tượng.

Lab không đặt trọng tâm vào menu đẹp. Trọng tâm là biến yêu cầu nghiệp vụ thành **invariant** và **state transition**. Một `Book` hợp lệ phải luôn có mã, tiêu đề và tác giả hợp lệ. Sách thường chuyển giữa `available` và `borrowed`; sách tham khảo không được mượn. `Library` chịu trách nhiệm bảo đảm mã duy nhất và tra cứu sách.

Sản phẩm cuối gồm:

- lớp `Book` đóng gói trạng thái và hành vi mượn/trả/đổi tên;
- named constructor cho sách tham khảo;
- lớp `Library` quản lý collection mà không để lộ list có thể sửa;
- chương trình console minh họa happy path và thao tác bị từ chối;
- unit test cho invariant, state transition và collection;
- sơ đồ lớp, bảng kiểm thử và nhật ký ít nhất hai lỗi đã chẩn đoán.

## 2. Mục tiêu, điều kiện tiên quyết và tiêu chí thành công

Sau lab, bạn phải giải thích được vì sao state nằm trong object thay vì biến rời; vì sao constructor cần validation; khi nào dùng getter, method hoặc private field; và `final List<Book>` không đồng nghĩa list bất biến.

Điều kiện tiên quyết: đã học biến, hàm, null safety, exception căn bản và cách tạo Dart console package. Máy cần có Dart SDK, terminal và editor. Xác nhận:

```text
dart --version
dart create -t console-full library_manager
cd library_manager
dart pub add dev:test
```

Không chép đáp án ngay. Sau mỗi checkpoint, chạy format, analyzer hoặc test tương ứng. Một checkpoint chỉ đạt khi có kết quả quan sát được, không chỉ khi mã “có vẻ đúng”.

Tiêu chí thành công tối thiểu: `dart analyze` không lỗi; mọi test bắt buộc xanh; không có public mutable collection; `borrow`/`giveBack` không tạo state bất hợp lệ; console chỉ gọi API công khai của domain object.

## 3. Thiết kế trước khi viết mã

Tạo cấu trúc:

```text
library_manager/
├── bin/library_manager.dart
├── lib/book.dart
├── lib/library.dart
└── test/
    ├── book_test.dart
    └── library_test.dart
```

Vẽ sơ đồ trách nhiệm:

```text
Book
  id: String (không đổi)
  title: String (đổi qua rename)
  author: String (không đổi)
  isBorrowed: bool (chỉ Book sửa)
  canBorrow: bool (do loại sách quyết định)
  borrow(), giveBack(), rename()

Library
  books: collection riêng
  add(), findById()
```

Ghi state machine trước khi code:

```text
available --borrow()--> borrowed --giveBack()--> available
available --giveBack()--> bị từ chối
borrowed  --borrow()--> bị từ chối
reference --borrow()--> bị từ chối
```

Quy ước API: thao tác nghiệp vụ hợp lệ về cú pháp nhưng không thực hiện được trả `false`; dữ liệu tạo object không hợp lệ ném `ArgumentError`. Cách phân biệt này giúp caller xử lý một lượt mượn thất bại mà không dùng exception cho luồng bình thường.

## 4. Checkpoint 1 — Tạo `Book` và bảo vệ dữ liệu đầu vào

Trong `lib/book.dart`, khai báo field `id`, `author` là `final`; dùng backing field `_title`. Viết một hàm validation dùng chung:

```dart
class Book {
  Book({
    required String id,
    required String title,
    required String author,
  })  : id = _requireText(id, 'id'),
        _title = _requireText(title, 'title'),
        author = _requireText(author, 'author'),
        _canBorrow = true;

  final String id;
  String _title;
  final String author;
  final bool _canBorrow;
  bool _isBorrowed = false;

  static String _requireText(String value, String field) {
    final normalized = value.trim();
    if (normalized.isEmpty) {
      throw ArgumentError.value(value, field, 'không được rỗng');
    }
    return normalized;
  }

  String get title => _title;
  bool get canBorrow => _canBorrow;
  bool get isBorrowed => _isBorrowed;
}
```

Viết test tạo sách hợp lệ và kiểm tra dữ liệu đã trim. Sau đó test ba trường hợp id, title, author chỉ chứa khoảng trắng. Dùng `throwsArgumentError`.

Điểm dừng: không thể tạo một `Book` rỗng bằng constructor công khai; caller đọc được state nhưng không thể viết `_isBorrowed` từ package khác. Ghi vào nhật ký: constructor đang bảo vệ invariant nào?

Lỗi cố ý: bỏ một initializer của field `final`, chạy analyzer và đọc thông báo. Khôi phục mã rồi giải thích vì sao compiler yêu cầu field non-nullable được gán trước khi object hoàn tất.

## 5. Checkpoint 2 — Cài đặt mượn, trả và đổi tiêu đề

Thêm các hành vi:

```dart
bool borrow() {
  if (!canBorrow || isBorrowed) return false;
  _isBorrowed = true;
  return true;
}

bool giveBack() {
  if (!isBorrowed) return false;
  _isBorrowed = false;
  return true;
}

void rename(String value) {
  _title = _requireText(value, 'title');
}
```

Viết test theo chuỗi, không chỉ test từng method độc lập: mới tạo → có sẵn; `borrow()` lần một trả true → borrowed; lần hai trả false → vẫn borrowed; `giveBack()` trả true → available; gọi lần hai trả false → vẫn available.

Với `rename`, kiểm tra tiêu đề được trim. Khi rename bằng chuỗi trắng, exception phải xuất hiện và tiêu đề cũ không thay đổi. Điều này chứng minh object không rơi vào trạng thái nửa cập nhật.

Lỗi cố ý: tạo setter `set title(String value) { title = value; }`. Analyzer có thể không ngăn được đệ quy logic; chạy test để quan sát stack overflow hoặc nhận diện bằng review, sau đó sửa thành `_title = ...`. Ghi nguyên nhân, không chỉ ghi “đổi một dòng”.

Điểm dừng: toàn bộ cạnh trong state machine có test; domain method không `print`; state chỉ đổi bên trong `Book`.

## 6. Checkpoint 3 — Named constructor cho sách tham khảo

Thêm constructor chuyển hướng hoặc initializer riêng:

```dart
Book.reference({
  required String id,
  required String title,
  required String author,
})  : id = _requireText(id, 'id'),
      _title = _requireText(title, 'title'),
      author = _requireText(author, 'author'),
      _canBorrow = false;
```

Test rằng `canBorrow` là false, `isBorrowed` vẫn false và `borrow()` trả false. Đừng gán `_isBorrowed = true` để biểu diễn “không mượn được”: borrowed và reference là hai khái niệm khác nhau. Một cuốn tham khảo đang nằm trên kệ nhưng chính sách không cho mang đi.

Thêm getter trình bày trạng thái hoặc để console ánh xạ state sang nhãn. Nếu getter thuộc domain, nó không nên phụ thuộc màu sắc hoặc widget. Ví dụ `availabilityLabel` có thể trả “chỉ đọc tại chỗ”, “đang được mượn”, “có sẵn”.

Điểm dừng: sách tham khảo không có đường chuyển sang borrowed qua public API; test mô tả đúng quy tắc, không phụ thuộc private field.

## 7. Checkpoint 4 — Xây `Library` và không rò rỉ mutable state

Trong `lib/library.dart`:

```dart
class Library {
  final List<Book> _books = <Book>[];

  List<Book> get books => List.unmodifiable(_books);

  bool add(Book book) {
    if (findById(book.id) != null) return false;
    _books.add(book);
    return true;
  }

  Book? findById(String id) {
    final normalized = id.trim();
    for (final book in _books) {
      if (book.id == normalized) return book;
    }
    return null;
  }
}
```

Test `add` lần đầu tăng size và trả true; thêm object khác cùng id trả false và size không đổi; tìm mã vắng trả null. Test `library.books.add(book)` ném `UnsupportedError`.

Phân tích sâu: `final _books` chỉ ngăn gán list khác vào field, không ngăn `_books.add`. `List.unmodifiable` ngăn caller đổi cấu trúc list qua getter, nhưng object `Book` bên trong vẫn có thể thực hiện hành vi công khai. Đó là mục đích: Library giữ quyền thêm/xóa, còn Book giữ quyền chuyển state của chính nó.

Điểm dừng: mọi đường thêm sách đi qua kiểm tra uniqueness. Tìm trong project để chắc không có `_books` public hoặc getter trả thẳng list gốc.

## 8. Checkpoint 5 — Ghép chương trình console mà không phá kiến trúc

`bin/library_manager.dart` chỉ làm nhiệm vụ composition và presentation: tạo `Library`, tạo sách, gọi method rồi chuyển kết quả thành thông điệp. Ví dụ:

```dart
void report(String action, bool success) {
  print('$action: ${success ? 'thành công' : 'bị từ chối'}');
}

void main() {
  final library = Library();
  final dartBook = Book(
    id: 'D01',
    title: 'Dart cho người mới',
    author: 'Cô Minh',
  );
  library.add(dartBook);
  report('Mượn lần 1', dartBook.borrow());
  report('Mượn lần 2', dartBook.borrow());
  report('Trả sách', dartBook.giveBack());
}
```

Không để console viết `isBorrowed = true`; không đặt uniqueness trong `main`; không cho domain method tự hỏi input hoặc print. Việc tách này cho phép tái sử dụng domain trong Flutter sau này.

Chạy:

```text
dart format .
dart analyze
dart test
dart run
```

Điểm dừng: output mô tả được một thao tác thành công và một thao tác bị từ chối; analyzer sạch; test chạy độc lập với thứ tự.

## 9. Ma trận kiểm thử bắt buộc

| Mã | Arrange | Act | Assert |
|---|---|---|---|
| T01 | dữ liệu hợp lệ | tạo Book | field được trim, available |
| T02 | title trắng | tạo Book | `ArgumentError` |
| T03 | Book mới | borrow hai lần | true, false; state borrowed |
| T04 | Book borrowed | giveBack | true; state available |
| T05 | Book available | giveBack | false; state không đổi |
| T06 | Book.reference | borrow | false; không borrowed |
| T07 | title cũ hợp lệ | rename trắng | lỗi; title cũ còn nguyên |
| T08 | Library có D01 | add D01 khác | false; size không tăng |
| T09 | Library không có X | findById | null |
| T10 | getter books | gọi add | `UnsupportedError` |

Nhóm test theo hành vi bằng `group`. Mỗi test tự tạo fixture mới để tránh state từ test trước. Không chỉ kiểm tra giá trị trả về: phải kiểm tra cả state sau thao tác bị từ chối.

## 10. Chẩn đoán lỗi theo triệu chứng

**Thêm mã trùng vẫn thành công:** kiểm tra `findById` có so id đã chuẩn hóa và `add` có return sớm không. Thêm assertion về size để phát hiện side effect.

**Caller sửa được danh sách:** getter đang trả `_books`. Trả unmodifiable view hoặc copy; giải thích lựa chọn live view so với snapshot.

**Hai object cùng id được xem là cùng object:** mặc định Dart so identity. Lab này quản lý uniqueness ở Library; nếu override equality theo id trong phần mở rộng, phải override `hashCode` nhất quán.

**Test chỉ pass khi chạy cùng nhau:** có shared mutable fixture. Tạo object trong `setUp` hoặc từng test.

**`firstWhere` ném `StateError`:** không cung cấp trường hợp không tìm thấy. Ở giai đoạn này, vòng `for` trả null rõ ràng hơn.

**`toString` bị dùng làm dữ liệu lưu trữ:** `toString` phục vụ debug/presentation và có thể thay đổi. Persistence cần mapper có schema riêng.

Với mỗi lỗi thực tế, ghi: triệu chứng, giả thuyết, thí nghiệm nhỏ nhất, kết quả và bản sửa. Nhật ký phải cho thấy cách suy luận, không phải danh sách lỗi compiler.

## 11. Thử thách mở rộng

Chọn tối thiểu hai:

1. thêm borrower và due date, chỉ tồn tại khi sách borrowed;
2. giới hạn số sách một người đang mượn và xác định object nào sở hữu quy tắc;
3. tìm theo một phần tiêu đề, không phân biệt hoa thường;
4. chuyển `Book` thành immutable model có `copyWith`, so sánh trade-off;
5. tạo `toJson/fromJson` và test round-trip;
6. định nghĩa equality/hashCode theo id rồi test trong `Set<Book>`;
7. lưu lịch sử mượn/trả bằng record có timestamp;
8. thay `bool` bằng sealed result để trả lý do từ chối rõ ràng.

Mở rộng chỉ được tính điểm khi có test và phần giải thích trách nhiệm. Ví dụ, giới hạn mượn theo người không nên nhét tùy tiện vào `Book` vì một cuốn không biết toàn bộ lượt mượn của người đó.

## 12. Rubric 100 điểm và quy tắc chấm

| Hạng mục | Điểm |
|---|---:|
| Cấu trúc package, format, analyze, chạy được | 10 |
| Constructor và validation bảo vệ invariant | 15 |
| Mượn/trả/rename đúng mọi transition | 20 |
| Named constructor và sách tham khảo | 10 |
| Library, uniqueness và tra cứu | 15 |
| Không rò rỉ mutable collection | 10 |
| Unit test đủ nhánh và độc lập | 10 |
| Giải thích thiết kế, sơ đồ, nhật ký lỗi | 5 |
| Hai mở rộng có test | 5 |
| **Tổng** | **100** |

Điểm liệt kỹ thuật: không compile; sửa trực tiếp state từ `main`; hoặc xóa/bỏ qua test để tạo kết quả xanh. Một bài có output đẹp nhưng không bảo vệ invariant không đạt mục tiêu OOP.

## 13. Gợi ý đáp án và câu hỏi bảo vệ

Đáp án chấp nhận `rename` method hoặc setter có validation. Method thường làm ý định nghiệp vụ rõ hơn. Getter collection có thể là `List.unmodifiable(_books)` cho live view hoặc `List.unmodifiable(List.of(_books))` cho snapshot; người học phải giải thích khác biệt. `borrow` trả bool là đủ cho yêu cầu lõi; result object tốt hơn khi UI cần lý do từ chối.

Khi bảo vệ, trả lời:

1. Constructor đang ngăn những object vô nghĩa nào tồn tại?
2. Vì sao gọi borrow hai lần không nên toggle ngược về available?
3. `final List<Book>` khác immutable list ra sao?
4. Book và Library sở hữu những invariant nào?
5. Nếu thêm giới hạn ba sách mỗi sinh viên, quy tắc nên nằm ở đâu?

Không cần trả lời giống hệt mẫu, nhưng câu trả lời phải dựa trên code và test của chính bài nộp.

## 14. Quy cách nộp và checklist cuối

Nộp `lib`, `bin`, `test`, `pubspec.yaml`, `README.md`, sơ đồ lớp và nhật ký lỗi. README ghi Dart version, lệnh chạy, quyết định API và các mở rộng. Không nộp `.dart_tool` hoặc thư mục build.

Checklist:

- [ ] Dữ liệu chuỗi được trim và validation ở một nơi dùng chung.
- [ ] Mọi state transition có test thành công và bị từ chối.
- [ ] Sách tham khảo không thể borrowed qua public API.
- [ ] Mã trùng không làm collection thay đổi.
- [ ] Caller không add/remove qua getter `books`.
- [ ] Domain không phụ thuộc console hoặc Flutter.
- [ ] `dart format .`, `dart analyze`, `dart test` đều thành công.
- [ ] Có tối thiểu hai mở rộng kèm test.
- [ ] Có bằng chứng output và nhật ký lỗi.

Hoàn thành checklist chưa đủ nếu bạn không giải thích được thiết kế. Mục tiêu cuối của lab là nhìn một yêu cầu đời thực, xác định object, trách nhiệm và invariant, rồi dùng test chứng minh những trạng thái sai không thể lọt qua API công khai.
