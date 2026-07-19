# Lab 15 — Đọc thông báo từ API và thiết kế luồng mạng chịu lỗi

## 1. Bối cảnh, mục tiêu và sản phẩm bàn giao

Student Life Companion đã lưu được công việc cục bộ, nhưng thông báo nhà trường phải được cập nhật từ máy chủ. Bạn được giao xây màn hình **Thông báo** có khả năng tải JSON, hiển thị tiếng Việt đúng, xử lý danh sách rỗng, lỗi máy chủ, timeout và cho phép thử lại.

Sau lab, bạn phải bàn giao:

- model `Notice` có kiểm tra JSON;
- `NoticeApi` nhận `http.Client` và endpoint qua constructor;
- màn hình có loading, data, empty, error và nút retry;
- unit test không truy cập Internet thật;
- ảnh hoặc video ngắn chứng minh các trạng thái chính.

## 2. Chuẩn bị môi trường và thiết kế thư mục

Thêm dependency `http: ^1.6.0`, chạy `flutter pub get`, rồi tổ chức:

```text
lib/features/notices/
├── data/notice_api.dart
├── domain/notice.dart
└── presentation/notice_page.dart
test/features/notices/
├── notice_api_test.dart
└── notice_page_test.dart
```

Dùng một endpoint do giảng viên cung cấp hoặc server giả trong test. Không ghi khóa bí mật vào source. Hợp đồng mẫu là một JSON array; mỗi phần tử có `id`, `title`, `body`, `publishedAt`.

Trước khi code, vẽ luồng: `NoticePage → NoticeApi → http.Client → server`. Đánh dấu nơi có thể phát sinh status lỗi, timeout và `FormatException`.

## 3. Checkpoint 1–2: model và API client

### Checkpoint 1 — Tạo model

Tạo `notice.dart`, khai báo model bất biến và factory `fromJson`. Kiểm tra kiểu từng trường, `trim()` chuỗi và dùng `DateTime.parse`. Nếu hợp đồng sai, ném `FormatException` có thông điệp đủ để lập trình viên chẩn đoán.

Kết quả mong đợi: JSON hợp lệ tạo được `Notice`; thiếu `title` hoặc ngày sai bị từ chối. Không truyền `Map<String, dynamic>` sang widget.

### Checkpoint 2 — Tạo `NoticeApi`

Trong `notice_api.dart`, constructor nhận `http.Client` và `Uri endpoint`. Viết:

```dart
Future<List<Notice>> fetchNotices() async {
  final response = await client
      .get(endpoint, headers: const {'Accept': 'application/json'})
      .timeout(const Duration(seconds: 10));

  if (response.statusCode != 200) {
    throw NoticeApiException(response.statusCode);
  }

  final value = jsonDecode(utf8.decode(response.bodyBytes));
  if (value is! List) {
    throw const FormatException('Expected a JSON array.');
  }

  return value.map((item) {
    if (item is! Map<String, dynamic>) {
      throw const FormatException('Invalid notice item.');
    }
    return Notice.fromJson(item);
  }).toList(growable: false);
}
```

Checkpoint đạt khi lớp này không import Flutter UI, kiểm tra status trước parse và decode từ `bodyBytes`.

## 4. Checkpoint 3–5: quản lý future và bốn trạng thái UI

### Checkpoint 3 — Khởi tạo request đúng vòng đời

Chuyển `NoticePage` thành `StatefulWidget`. Tạo `late Future<List<Notice>> _future;`, gán trong `initState`. Không gọi `fetchNotices()` trực tiếp trong `build`.

Viết `_reload()`:

```dart
void _reload() {
  setState(() {
    _future = widget.api.fetchNotices();
  });
}
```

Kết quả mong đợi: mỗi lần mở trang chỉ có một request; bấm retry mới tạo request mới.

### Checkpoint 4 — Loading, empty và data

Dùng `FutureBuilder<List<Notice>>`. Khi chờ, hiển thị `CircularProgressIndicator` kèm semantic label. Khi thành công nhưng list rỗng, hiển thị “Chưa có thông báo mới”. Khi có dữ liệu, dùng `ListView.separated`; mỗi item có tiêu đề, nội dung, thời gian đã định dạng và key ổn định theo id.

Checkpoint đạt khi ba trạng thái phân biệt rõ và danh sách dài vẫn cuộn được.

### Checkpoint 5 — Error và retry

Khi `snapshot.hasError`, hiển thị thông điệp thân thiện và nút “Thử lại”. Phân biệt ít nhất timeout với lỗi chung. Không đưa stack trace hoặc URL nội bộ ra màn hình.

Thử tắt mạng hoặc cấu hình mock trả `500`. Giao diện phải thoát loading, hiện lỗi và không mất khả năng retry.

## 5. Checkpoint 6–7: kiểm thử có kiểm soát

### Checkpoint 6 — Unit test API

Dùng `MockClient` và viết tối thiểu sáu test:

1. status `200` với một phần tử trả đúng model;
2. `200` với `[]` trả danh sách rỗng;
3. `500` ném `NoticeApiException` và giữ status;
4. JSON không hợp lệ ném `FormatException`;
5. phần tử thiếu trường bị từ chối;
6. request gửi method GET và header `Accept` đúng.

Không dùng endpoint công cộng trong test. Test phải chạy được khi máy tính ngắt Internet.

### Checkpoint 7 — Widget test các trạng thái

Tiêm một API giả hoặc abstraction trả future do test điều khiển. Kiểm tra loading xuất hiện trước; dữ liệu render sau khi future hoàn tất; empty message cho list rỗng; error panel và nút retry cho future lỗi.

Checkpoint đạt khi `flutter test` xanh và test không phụ thuộc thời gian tùy ý như chờ nhiều giây.

## 6. Ma trận kiểm thử, lỗi thường gặp và cách sửa

| Tình huống | Kết quả bắt buộc |
|---|---|
| Phản hồi chậm | Loading, sau timeout chuyển sang lỗi |
| `200` + danh sách | Hiện đúng nội dung UTF-8 |
| `200` + `[]` | Empty state, không phải lỗi |
| `404`/`500` | Error state và retry |
| JSON hỏng | Không crash toàn app |
| Bấm retry | Tạo đúng một request mới |

Nếu request chạy lặp, kiểm tra future có được tạo trong `build` không. Nếu ép kiểu lỗi, bỏ `as List<Map<...>>` và kiểm tra từng tầng. Nếu tiếng Việt sai, dùng `utf8.decode(response.bodyBytes)`. Nếu test gọi mạng thật, kiểm tra `http.Client` đã được truyền qua constructor chưa. Nếu spinner quay mãi, bảo đảm mọi exception đều hoàn tất future và builder có nhánh error.

## 7. Thử thách mở rộng và rubric 100 điểm

Chọn ít nhất hai trong các mở rộng sau:

1. thêm pull-to-refresh và giữ trạng thái cuộn hợp lý;
2. retry tối đa ba lần với exponential backoff cho lỗi tạm thời;
3. lọc thông báo theo từ khóa mà không gọi lại server;
4. cache response thành công gần nhất và hiển thị nhãn “dữ liệu cũ” khi offline;
5. thêm phân trang với query `page` và `limit`;
6. hỗ trợ hủy hoặc bỏ qua kết quả request cũ khi trang đã dispose;
7. thêm header xác thực qua một token provider giả, không hard-code token;
8. đo thời gian request và log có che dữ liệu nhạy cảm.

Rubric:

| Hạng mục | Điểm |
|---|---:|
| Model và validation JSON đúng | 15 |
| API client tách lớp, URI/header/status/UTF-8 đúng | 20 |
| Loading/data/empty/error/retry hoàn chỉnh | 20 |
| Vòng đời future và quản lý tài nguyên đúng | 10 |
| Unit test API đủ các nhánh | 15 |
| Widget test các trạng thái | 10 |
| Chất lượng mã, accessibility và tài liệu | 5 |
| Tối thiểu hai mở rộng hoạt động | 5 |
| **Tổng** | **100** |

Điểm liệt: hard-code bí mật thật; gọi API trong `build` gây request lặp; hoặc sản phẩm chỉ chạy ở happy path và crash khi response lỗi.

## 8. Gợi ý đáp án, tự đánh giá và quy cách nộp

Kiến trúc tham khảo: `NoticePage` chỉ quản lý future và render; `NoticeApi` sở hữu quy tắc HTTP; `Notice.fromJson` sở hữu quy tắc chuyển đổi. Test tạo `MockClient`, quan sát request rồi trả response định trước. Nếu widget tự tạo client, đóng trong `dispose`; tốt hơn là truyền API từ composition root để quyền sở hữu rõ ràng.

Trước khi nộp, tự trả lời:

- Tôi có kiểm tra status trước `jsonDecode` không?
- Tôi có xử lý UTF-8, empty state và timeout không?
- Bấm retry có phát sinh đúng một request không?
- Test có chạy khi offline không?
- Có dữ liệu nhạy cảm nào trong source hoặc log không?

Nộp repository hoặc tệp nén không chứa thư mục build, kèm README ghi lệnh `flutter pub get`, `flutter analyze`, `flutter test`, endpoint/cách chạy server giả, danh sách mở rộng và bằng chứng giao diện. Chụp ít nhất bốn trạng thái: loading, data, empty và error. Trước khi đóng gói, chạy analyzer và toàn bộ test; không chấp nhận lỗi analyzer chưa giải thích.
