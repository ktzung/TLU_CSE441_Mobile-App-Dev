# Đáp án và gợi ý 15 bài

Đáp án chấp nhận lời giải khác nếu đúng yêu cầu, chạy được và người học giải thích
được quyết định. Không dùng tài liệu này thay cho việc tự dự đoán/chạy mã.

## Bài 01

- Hot reload giữ state và không nhất thiết gọi lại `main`; hot restart khởi động lại.
- `runApp` gắn widget gốc; framework gọi `build`.
- Bỏ `setState` làm biến đổi nhưng giao diện không được đánh dấu cần build lại.

## Bài 02

- `final` biết lúc chạy, `const` cần giá trị compile-time.
- Dùng `int.tryParse`/`double.tryParse` cho input; không dùng `as` để đổi String.
- Tổng mẫu là 75.000; dữ liệu âm bị bỏ qua theo quy tắc lab.

## Bài 03

- Named parameter giảm đảo nhầm đối số; `required` buộc truyền.
- Hàm tính không nên `print` để tái dùng/test; hàm trình bày tạo chuỗi riêng.
- Trọng số phải tổng 1; test toàn điểm 10 phải cho 10.

## Bài 04

- `final Book` không làm field bên trong bất biến.
- Constructor giữ object hợp lệ ngay khi tạo; `late` không phù hợp nếu luôn cần dữ liệu.
- Lần mượn thứ hai trả false; sau `giveBack`, mượn lại được.

## Bài 05

- Runtime dispatch gọi `pay` của object thật qua kiểu `PaymentMethod`.
- Payment “có” chủ thẻ, không “là” Student; dùng composition.
- Một implementation mới không cần sửa `checkout` nếu tuân hợp đồng.

## Bài 06

- List: thứ tự/trùng; Set: duy nhất; Map: tra khóa.
- `fold` xử lý list rỗng nhờ initial value; `reduce` không có điểm bắt đầu.
- Sort đổi list; `[...items]..sort(...)` bảo vệ nguồn.

## Bài 07

- `await` tạm dừng hàm async, không khóa event loop.
- Quên await tạo sai kiểu Future<T>/T hoặc sai thứ tự.
- `finally` chạy ở cả success/error; record hợp kết quả nhỏ, class hợp model bền.

## Bài 08

- Không gọi I/O trong build; build có thể chạy nhiều lần.
- State đặt ở tổ tiên chung gần nhất của nơi đọc/đổi.
- Injection qua constructor làm phụ thuộc rõ và thay fake được trong test.

## Bài 09

- Widget tree đúng không chỉ “đẹp”: cần semantics, contrast và theme.
- Padding diễn tả khoảng trong; SizedBox khoảng/kích thước; Container khi cần phối hợp.
- Asset cần khai báo đúng pubspec và đường dẫn phân biệt ký tự.

## Bài 10

- Constraints xuống, size lên, parent đặt vị trí.
- Expanded nhận phần còn lại; Wrap chuyển dòng; scroll không sửa mọi overflow.
- Breakpoint dựa không gian có, không dựa tên thiết bị.

## Bài 11

- Danh sách dài dùng builder; SingleChildScrollView+Column cho nội dung ngắn.
- ListView trong Column cần Expanded/constraints; tránh nested scroll vô cớ.
- Key dùng id ổn định khi item thay đổi thứ tự.

## Bài 12

- Validator trả null khi hợp lệ và chuỗi khi sai.
- Controller phải dispose; GlobalKey không tạo lại trong build.
- Validate→trim→model→save/pop; giữ input khi sai.

## Bài 13

- Push thêm route, pop bỏ route đỉnh và có thể trả result.
- Sau await kiểm tra mounted/context.mounted trước dùng context/state.
- Named routes không là mặc định cho app mới phức tạp; constructor route type-safe hơn.

## Bài 14

- JSON round-trip cần giữ id/title/note/date/state.
- `tasks.v1` hỗ trợ nhận biết schema; dữ liệu hỏng không được làm app crash.
- Preferences không dành cho secret/dữ liệu quan trọng hoặc truy vấn lớn.

## Bài 15

- Kiểm tra status trước parse success body; decode `bodyBytes` bằng UTF-8.
- MockClient giúp test 200/empty/500 mà không phụ thuộc mạng.
- Retry có giới hạn; không tự retry thao tác không idempotent; không hard-code secret.
