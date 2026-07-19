# BÀI 06 – GENERIC VÀ COLLECTION

## 1. Câu chuyện, mục tiêu, bản đồ

2 giờ; cần OOP. An có nhiều nhiệm vụ, môn học và tag; một biến không đủ. Bạn sẽ
chọn `List/Set/Map`, duyệt `Iterable`, lọc/biến đổi/gộp/sắp xếp, dùng spread,
collection if/for và viết generic. `nguồn → where → map → sort/fold → kết quả`.

## 2. Chọn collection

| Loại | Đặc điểm | Ví dụ |
|---|---|---|
| `List<T>` | Có thứ tự, cho phép trùng | nhiệm vụ theo vị trí |
| `Set<T>` | Phần tử duy nhất | mã môn đã chọn |
| `Map<K,V>` | Tra bằng khóa | mã môn → tên môn |

```dart
final pending = tasks.where((task) => !task.isDone).toList();
final titles = pending.map((task) => task.title).toList();
final total = expenses.fold<double>(0, (sum, item) => sum + item.amount);
```

`where/map` tạo Iterable lười; `toList` vật hóa kết quả. `reduce` cần collection
không rỗng; `fold` có giá trị đầu nên an toàn hơn. Sort đổi list tại chỗ; sao chép
`[...items]` khi không muốn sửa nguồn. Generic `Repository<T>` giữ kiểu mà không
lặp class cho từng model.

## 3. Null safety, lỗi và hiệu năng

Phân biệt `List<String?>` (phần tử có null) và `List<String>?` (cả list có thể null).
Lỗi `Concurrent modification` xuất hiện khi vừa duyệt vừa đổi collection. Không
gọi `toList` sau mọi bước nếu chưa cần. Tra cứu khóa thường xuyên hợp với Map hơn
quét List.

## 4. Kiểm tra và bài tập

1. Cần giữ thứ tự và trùng: List. Cần duy nhất: Set.
2. Vì sao `reduce` lỗi với list rỗng? Không có phần tử đầu.
3. Thêm lọc ưu tiên, sort không đổi nguồn, thống kê hoàn thành.
4. Xây giỏ hàng dùng Map theo mã và generic `findById`.

## 5. Sản phẩm, nối bài và hình

Chạy `bin/bai_06_cong_viec.dart`. Dữ liệu đang xuất hiện ngay; Bài 07 xử lý khi
phải chờ. Hình: ba chiếc khay List/Set/Map với cùng dữ liệu và kết quả khác nhau,
kèm pipeline `where→map→fold`.
