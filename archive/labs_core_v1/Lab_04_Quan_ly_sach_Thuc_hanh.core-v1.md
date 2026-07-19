# LAB 04 – XÂY TRÌNH QUẢN LÝ TỦ SÁCH

## 1. BỐI CẢNH, MỤC TIÊU VÀ SẢN PHẨM

Tủ sách khoa cần quản lý mã duy nhất, tiêu đề, tác giả, sách tham khảo, mượn/trả và
tìm theo mã. Bạn sẽ thiết kế object có invariant, kiểm thử state transition và không
để console/UI sửa private state trực tiếp.

Output mẫu:

```text
[D01] Dart cho người mới – Cô Minh (có sẵn)
Mượn lần 1: thành công
Mượn lần 2: bị từ chối
Trả sách: thành công
```

## 2. CHUẨN BỊ VÀ THIẾT KẾ

Tạo console-full `library_manager`, file `lib/book.dart`, `bin/library_manager.dart`,
`test/book_test.dart`. Chạy `dart pub add dev:test`. Class diagram:

```text
Book: id final, _title, author final, _isBorrowed, _canBorrow
  + borrow(): bool  + giveBack(): bool  + rename(): void
Library: List<Book>  + findById(): Book?  + add(): bool
```

## 3. CÁC BƯỚC CÓ CHECKPOINT

### Bước 1 – Class và constructor

Tạo Book với constructor required và `toString`. Tạo hai object, đổi một title và
xác nhận object kia không đổi. Điểm dừng: tiêu đề rỗng phải bị ArgumentError bằng
validator initializer. Lỗi cố ý: bỏ gán author và đọc non-nullable field error.

### Bước 2 – Đóng gói trạng thái

Thêm `_isBorrowed=false`, getter, `borrow/giveBack` trả bool. Test chuỗi available→
borrowed→available. Không print trong method. Điểm dừng: borrow hai lần trả false,
state vẫn borrowed; giveBack hai lần trả false.

### Bước 3 – Named constructor

Thêm `Book.reference` đặt `_canBorrow=false`; getter `canBorrow`. Test reference
book từ chối borrow dù đang “có sẵn”. Thử thách: status label phân biệt “chỉ đọc tại chỗ”.

### Bước 4 – Rename có validation

Dùng backing field `_title` và method rename gọi cùng validator constructor. Test
trim và chuỗi chỉ khoảng trắng. Lỗi cố ý: trong setter gán `title=value` để nhận ra
recursion; sửa `_title` hoặc dùng method.

### Bước 5 – Library quản lý collection

```dart
class Library {
  final List<Book> _books = [];
  List<Book> get books => List.unmodifiable(_books);

  bool add(Book book) {
    if (findById(book.id) != null) return false;
    _books.add(book);
    return true;
  }

  Book? findById(String id) {
    for (final book in _books) {
      if (book.id == id) return book;
    }
    return null;
  }
}
```

Unmodifiable view ngăn caller add/remove trực tiếp; object Book bên trong vẫn có
hành vi. Test id trùng và không tìm thấy. Điểm dừng: `books.add` phải ném unsupported.

### Bước 6 – Entry point và test

Main chỉ tạo objects, gọi API, chuyển bool thành thông điệp. Chạy `dart format .`,
`dart analyze`, `dart test`, `dart run`. So tham chiếu `bin/bai_04_sach.dart` sau
khi tự làm; phiên bản lab có thể sâu hơn tham chiếu.

## 4. PHÂN TÍCH LUỒNG VÀ KIỂM THỬ

| Ca | Hành động | Mong đợi |
|---|---|---|
| T01 | tạo title hợp lệ | available |
| T02 | title rỗng | ArgumentError |
| T03 | borrow 2 lần | true, false |
| T04 | giveBack sau borrow | true, available |
| T05 | giveBack khi available | false |
| T06 | reference.borrow | false |
| T07 | add id trùng | false, size không tăng |
| T08 | find id vắng | null |
| T09 | sửa list getter | UnsupportedError |

State phải đổi trong Book, không trong Library/UI. Library chịu uniqueness/tra cứu;
Book chịu invariant của một sách.

## 5. LỖI THƯỜNG GẶP

LateInitializationError do constructor thiếu field; public mutable list làm caller
bỏ uniqueness; dùng `firstWhere` không `orElse` gây StateError—vòng for trả null dễ
hiểu ở giai đoạn này; so object thay id làm hai instance cùng id không được nhận;
`toString` được dùng làm persistence là định dạng mong manh.

## 6. BÀI TẬP MỞ RỘNG

Thêm borrower/dueDate; maximum loans; search title; immutable Book/copyWith; JSON
round-trip; equality/hashCode theo id và test Set; log lịch sử bằng record.

## 7. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| Chạy/analyze/test | 15 | Sạch, test pass | Hướng dẫn tái lập |
| Book invariant | 25 | Mượn/trả/rename đúng | Mọi transition/biên test |
| Library | 15 | Add/find/id trùng đúng | Không rò mutable list |
| Lỗi/validation | 15 | Rỗng/thao tác sai xử lý | Thông báo/result rõ |
| Thiết kế OOP | 15 | Trách nhiệm hợp lý | Immutable/equality có lý do |
| Style/giải thích | 10 | Tên/format/sơ đồ | State machine và invariant rõ |
| Mở rộng | 5 | Một mở rộng | Có test |

## 8. ĐÁP ÁN, NỘP VÀ TỰ ĐÁNH GIÁ

Đáp án chấp nhận setter có validation hoặc rename method; List.unmodifiable hoặc
unmodifiable copy đều được nếu giải thích snapshot/live view. Nộp lib/bin/test,
class diagram, output T03/T06 và nhật ký lỗi. Tự trả lời: constructor bảo vệ gì,
private ở phạm vi nào, final reference khác immutable ra sao, và method nào sở hữu
mỗi invariant. Chưa giải thích được thì chưa chuyển sang đa hình.
