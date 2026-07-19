# BÀI 13 – NAVIGATOR VÀ ROUTING

## 1. Vấn đề và mục tiêu

2 giờ; cần Form. Danh sách, chi tiết và form chồng trong một màn hình. Bạn sẽ mô tả
navigation stack, push/pop, MaterialPageRoute, truyền dữ liệu, nhận kết quả, context,
named route và giới hạn; nhận biết deep link.

## 2. Stack và cú pháp

Push đặt route mới lên đỉnh; pop lấy route đỉnh và có thể trả dữ liệu.

```dart
final task = await Navigator.of(context).push<TaskItem>(
  MaterialPageRoute(builder: (_) => const TaskFormScreen()),
);
if (task != null && context.mounted) { /* cập nhật danh sách */ }
```

Truyền object cần thiết qua constructor làm phụ thuộc rõ và type-safe. Màn hình form
gọi `Navigator.pop(context, task)`. Context phải nằm dưới Navigator và còn mounted
sau await. Không pop hai lần do nhấn lặp; khóa thao tác khi đang submit nếu cần.

## 3. So sánh

MaterialPageRoute phù hợp ứng dụng nhỏ/luồng thẳng. Named routes giúp đọc mã cũ
nhưng không còn được Flutter khuyến nghị cho đa số app do hạn chế deep link và
type safety. Router/declarative package phù hợp web URL/deep link phức tạp nhưng
ngoài phạm vi triển khai bắt buộc.

## 4. Lỗi và bài tập

Lỗi `Navigator operation requested with a context that does not include a Navigator`:
context sai vị trí. `home` và `initialRoute` không dùng cùng theo mẫu named route.
Vẽ stack qua Home→Detail→Edit→pop(result); xây add/edit dùng chung form; chặn mất
thay đổi; giải thích back của hệ thống.

## 5. Kết nối và hình

Ứng dụng nhiều màn hình hoạt động, nhưng đóng app làm mất list. Bài 14 lưu dữ liệu.
Hình: chồng thẻ route ở bốn thời điểm, mũi tên push/pop và payload trả về.
