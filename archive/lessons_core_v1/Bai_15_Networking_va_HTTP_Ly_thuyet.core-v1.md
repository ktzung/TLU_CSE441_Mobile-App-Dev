# Bài 15 — Networking và HTTP: đưa dữ liệu từ máy chủ vào ứng dụng Flutter

## 1. Câu chuyện mở đầu: khi dữ liệu không còn nằm trọn trong điện thoại

Sau Bài 14, ứng dụng **Student Life Companion** đã có thể lưu công việc trên thiết bị. Minh tắt ứng dụng, mở lại và danh sách vẫn còn nguyên. Tuy nhiên, một nhu cầu mới xuất hiện: nhà trường công bố lịch bảo trì hệ thống, thay đổi phòng học và các thông báo khẩn trên máy chủ. Nếu ứng dụng chỉ đọc dữ liệu cục bộ, Minh sẽ không nhận được các thay đổi này.

Đây là ranh giới giữa ứng dụng đơn máy và ứng dụng kết nối mạng. Từ thời điểm này, chương trình phải làm việc với một hệ thống bên ngoài: gửi yêu cầu, chờ phản hồi, kiểm tra mã trạng thái, chuyển JSON thành đối tượng Dart và trình bày trạng thái chờ hoặc lỗi cho người dùng.

Mạng không đáng tin cậy như bộ nhớ trong tiến trình. Yêu cầu có thể chậm, máy chủ có thể trả lỗi, nội dung có thể sai cấu trúc, người dùng có thể mất kết nối giữa chừng. Vì vậy, networking không chỉ là gọi một hàm `get`; đó là thiết kế một luồng dữ liệu có khả năng chịu lỗi.

## 2. Mục tiêu học tập

Sau bài này, người học có thể:

- giải thích vai trò của client, server, endpoint, request và response;
- phân biệt các HTTP method phổ biến và ý nghĩa nhóm status code;
- gửi yêu cầu GET bằng package `http`;
- đọc UTF-8 đúng cách và giải mã JSON có kiểm tra;
- ánh xạ dữ liệu không tin cậy sang model Dart bất biến;
- tách lớp API client khỏi widget và tiêm `http.Client` để kiểm thử;
- biểu diễn đủ các trạng thái loading, success, empty và error;
- xử lý timeout, retry có kiểm soát và vòng đời tài nguyên;
- viết unit test cho lớp networking mà không gọi Internet thật.

## 3. Bức tranh tổng thể của một yêu cầu HTTP

Một luồng đọc thông báo có thể hình dung như sau:

```text
Widget → Repository/API client → HTTP request → Server
Widget ← Future<List<Notice>> ← HTTP response ← Server
```

Client là ứng dụng Flutter. Server là hệ thống cung cấp dữ liệu. Endpoint là địa chỉ đại diện cho một tài nguyên, ví dụ `/notices`. Request chứa method, URL, headers và đôi khi có body. Response thường gồm status code, headers và body.

HTTP là giao thức theo mô hình yêu cầu–phản hồi: client chủ động gửi request, server trả response. Việc nhận được response không đồng nghĩa thao tác đã thành công; ứng dụng phải kiểm tra status code trước khi tin vào body.

## 4. URI, endpoint và query parameter

Dart cung cấp `Uri` để xây dựng địa chỉ an toàn thay vì nối chuỗi thủ công:

```dart
final uri = Uri.https(
  'api.example.edu',
  '/v1/notices',
  {'limit': '20', 'audience': 'student'},
);
```

`https` là scheme, `api.example.edu` là host, `/v1/notices` là path và phần còn lại là query parameters. Dùng `Uri` giúp mã hóa ký tự đặc biệt đúng quy tắc. Không nên viết token bí mật trực tiếp trong URL vì URL thường xuất hiện trong lịch sử, proxy log hoặc công cụ phân tích.

Trong dự án học tập, base URL có thể truyền qua constructor hoặc cấu hình build. Cách này giúp đổi môi trường phát triển, kiểm thử và sản xuất mà không sửa logic.

## 5. HTTP method và tính chất của thao tác

Các method thường gặp:

- `GET`: đọc tài nguyên, không nên làm thay đổi trạng thái máy chủ;
- `POST`: tạo mới hoặc kích hoạt một xử lý;
- `PUT`: thay thế toàn bộ biểu diễn của tài nguyên;
- `PATCH`: cập nhật một phần;
- `DELETE`: yêu cầu xóa tài nguyên.

GET thường được xem là **safe** và **idempotent**. Idempotent nghĩa là gửi cùng một yêu cầu nhiều lần có hiệu ứng cuối giống gửi một lần. Tính chất này quan trọng khi cân nhắc retry. Không được tự động retry tùy tiện một POST thanh toán hoặc tạo bản ghi, vì thao tác có thể bị thực hiện hai lần.

## 6. Status code: kiểm tra trước khi giải mã

Status code được chia thành các nhóm:

- `2xx`: yêu cầu được xử lý thành công;
- `3xx`: chuyển hướng hoặc liên quan bộ nhớ đệm;
- `4xx`: request phía client không hợp lệ hoặc không được phép;
- `5xx`: máy chủ gặp sự cố.

Ví dụ `200 OK` thường có body, `201 Created` báo tạo thành công, `204 No Content` không có body, `400 Bad Request` là dữ liệu gửi lên không hợp lệ, `401 Unauthorized` thường cần xác thực và `500 Internal Server Error` là lỗi phía server.

Sai lầm phổ biến là gọi `jsonDecode` ngay cả khi server trả trang HTML lỗi 500. Thứ tự đúng là: nhận response, kiểm tra status, sau đó mới đọc và phân tích body theo hợp đồng của endpoint.

## 7. Cài đặt package và gửi GET đầu tiên

Trong `pubspec.yaml`:

```yaml
dependencies:
  http: ^1.6.0
```

Lớp API nên nhận một `http.Client` từ bên ngoài:

```dart
import 'package:http/http.dart' as http;

class NoticeApi {
  NoticeApi({required http.Client client, required Uri endpoint})
      : _client = client,
        _endpoint = endpoint;

  final http.Client _client;
  final Uri _endpoint;

  Future<http.Response> fetchRaw() {
    return _client.get(
      _endpoint,
      headers: const {'Accept': 'application/json'},
    );
  }
}
```

Không gọi `http.get` trực tiếp trong `build()`. `build()` có thể chạy nhiều lần, dẫn đến request lặp. Việc tiêm client cũng cho phép thay client thật bằng `MockClient` trong test.

## 8. Đọc UTF-8 và giải mã JSON an toàn

Body HTTP là byte. Dùng `response.body` có thể sai với một số phản hồi chứa tiếng Việt nếu header encoding không đầy đủ. Cách chủ động hơn:

```dart
import 'dart:convert';

final text = utf8.decode(response.bodyBytes);
final decoded = jsonDecode(text);
```

`jsonDecode` trả về `dynamic`. Vì vậy cần kiểm tra kiểu ở ranh giới:

```dart
if (decoded is! List) {
  throw const FormatException('Dữ liệu thông báo phải là một danh sách.');
}

final maps = decoded.whereType<Map<String, dynamic>>();
```

`whereType` bỏ qua phần tử sai kiểu, nhưng trong hệ thống cần tính toàn vẹn cao, ta có thể chọn fail-fast và báo toàn bộ response không hợp lệ. Quyết định này phải được ghi rõ trong hợp đồng dữ liệu.

## 9. Model hóa JSON thành đối tượng Dart

Không nên để `Map<String, dynamic>` lan tới UI. Model giúp gom quy tắc kiểm tra và cung cấp kiểu rõ ràng:

```dart
class Notice {
  const Notice({
    required this.id,
    required this.title,
    required this.body,
    required this.publishedAt,
  });

  final int id;
  final String title;
  final String body;
  final DateTime publishedAt;

  factory Notice.fromJson(Map<String, dynamic> json) {
    final id = json['id'];
    final title = json['title'];
    final body = json['body'];
    final publishedAt = json['publishedAt'];

    if (id is! int || title is! String || body is! String ||
        publishedAt is! String) {
      throw const FormatException('Thông báo thiếu trường hoặc sai kiểu.');
    }

    return Notice(
      id: id,
      title: title.trim(),
      body: body.trim(),
      publishedAt: DateTime.parse(publishedAt),
    );
  }
}
```

Factory constructor là cổng chuyển đổi từ dữ liệu không tin cậy sang trạng thái hợp lệ. Sau khi tạo thành công, phần còn lại của ứng dụng có thể dựa vào các invariant: `id` là số, tiêu đề là chuỗi và ngày đã được parse.

## 10. Thiết kế API client có kiểu và ngoại lệ theo miền

Một client hoàn chỉnh không nên trả `Response` cho UI:

```dart
class NoticeApiException implements Exception {
  const NoticeApiException(this.message, {this.statusCode});

  final String message;
  final int? statusCode;
}

Future<List<Notice>> fetchNotices() async {
  final response = await _client
      .get(_endpoint, headers: const {'Accept': 'application/json'})
      .timeout(const Duration(seconds: 10));

  if (response.statusCode != 200) {
    throw NoticeApiException(
      'Không thể tải thông báo.',
      statusCode: response.statusCode,
    );
  }

  final decoded = jsonDecode(utf8.decode(response.bodyBytes));
  if (decoded is! List) {
    throw const FormatException('Response không phải danh sách.');
  }

  return decoded.map((item) {
    if (item is! Map<String, dynamic>) {
      throw const FormatException('Một phần tử không phải object.');
    }
    return Notice.fromJson(item);
  }).toList(growable: false);
}
```

UI chỉ nhận `Future<List<Notice>>`. Chi tiết HTTP được giữ trong tầng hạ tầng. Repository có thể được đặt phía trên API client nếu ứng dụng cần kết hợp cache cục bộ, sắp xếp, lọc hoặc nhiều nguồn dữ liệu.

## 11. Loading, success, empty và error là bốn trạng thái khác nhau

Một danh sách rỗng không phải lỗi. Nó có nghĩa request thành công nhưng chưa có thông báo. Giao diện cần biểu diễn rõ:

```dart
FutureBuilder<List<Notice>>(
  future: _future,
  builder: (context, snapshot) {
    if (snapshot.connectionState == ConnectionState.waiting) {
      return const Center(child: CircularProgressIndicator());
    }
    if (snapshot.hasError) {
      return ErrorPanel(onRetry: _reload);
    }
    final notices = snapshot.data ?? const <Notice>[];
    if (notices.isEmpty) {
      return const Center(child: Text('Chưa có thông báo mới.'));
    }
    return NoticeList(notices: notices);
  },
)
```

`_future` nên được tạo trong `initState`, không tạo trong `build`. Khi retry, gán một future mới bên trong `setState`. Thông báo lỗi cho người dùng nên thân thiện; chi tiết kỹ thuật có thể ghi log ở môi trường phát triển.

## 12. Timeout, retry và mất kết nối

Nếu không đặt timeout, người dùng có thể chờ rất lâu. `Future.timeout` biến việc chờ quá giới hạn thành `TimeoutException`. UI có thể hiển thị “Kết nối quá chậm, vui lòng thử lại”.

Retry phù hợp khi lỗi có tính tạm thời, đặc biệt với GET. Tuy nhiên cần giới hạn số lần và nên dùng khoảng chờ tăng dần. Retry vô hạn làm hao pin, băng thông và gây thêm tải lên server. Không retry lỗi `400` vì gửi lại cùng request không sửa được dữ liệu. `401` cần luồng xác thực; `404` có thể là endpoint hoặc tài nguyên không tồn tại; một số `5xx` có thể thử lại.

Ứng dụng cũng không nên suy luận tuyệt đối từ trạng thái “có mạng”: thiết bị có Wi-Fi nhưng máy chủ vẫn không truy cập được. Kết quả request thực tế mới là bằng chứng cuối cùng.

## 13. Bảo mật và quyền riêng tư căn bản

Luôn ưu tiên HTTPS. Không ghi password, API key dài hạn hoặc access token vào mã nguồn và kho Git. Header xác thực thường có dạng `Authorization`, nhưng cách cấp, làm mới và lưu token phải theo kiến trúc bảo mật riêng.

Không log toàn bộ headers hoặc body nếu có dữ liệu cá nhân. Kiểm tra chứng chỉ không nên bị vô hiệu hóa để “chạy cho được”. Dữ liệu từ server vẫn phải được validate; HTTPS bảo vệ đường truyền, không đảm bảo nội dung phù hợp với model ứng dụng.

Khi hiển thị văn bản server trong widget `Text`, Flutter không tự chạy nó như mã. Nhưng nếu đưa nội dung vào WebView, HTML renderer hoặc URL launcher, cần áp dụng kiểm tra và giới hạn chặt hơn.

## 14. Kiểm thử networking không phụ thuộc Internet

Package `http/testing.dart` cung cấp `MockClient`:

```dart
final client = MockClient((request) async {
  expect(request.method, 'GET');
  return http.Response(
    '[{"id":1,"title":"Đổi phòng","body":"Sang P.302",'
    '"publishedAt":"2026-07-19T08:00:00Z"}]',
    200,
    headers: {'content-type': 'application/json; charset=utf-8'},
  );
});

final api = NoticeApi(client: client, endpoint: Uri.parse('https://test/notices'));
final result = await api.fetchNotices();
expect(result.single.title, 'Đổi phòng');
```

Cần kiểm thử ít nhất: `200` hợp lệ, `200` danh sách rỗng, status khác `200`, JSON hỏng, thiếu trường và timeout. Test như vậy nhanh, lặp lại được và không làm hỏng dữ liệu thật.

Client thật nên được đóng khi chủ sở hữu không còn dùng. Nếu widget tự tạo client thì đóng trong `dispose`; nếu client do tầng dependency injection sở hữu, tầng đó chịu trách nhiệm đóng. Quyền sở hữu tài nguyên phải rõ ràng để tránh đóng nhầm client dùng chung.

## 15. Lỗi thường gặp và cách chẩn đoán

**Gọi API trong `build`:** màn hình rebuild làm phát sinh request liên tục. Tạo future trong `initState` hoặc quản lý bằng state-management.

**Chỉ viết nhánh thành công:** khi mất mạng, UI quay loading mãi hoặc văng lỗi. Mô hình hóa đủ bốn trạng thái.

**Parse trước khi kiểm tra status:** body lỗi HTML gây `FormatException` khó hiểu. Kiểm tra status trước.

**Ép kiểu JSON quá sớm:** `jsonDecode(text) as List<Map<String, dynamic>>` có thể lỗi vì runtime thường trả `List<dynamic>`. Kiểm tra từng lớp dữ liệu.

**Hiển thị nguyên ngoại lệ:** người dùng thấy thông tin kỹ thuật hoặc URL nội bộ. Ánh xạ lỗi sang thông điệp phù hợp.

**Test gọi API công cộng:** test chậm và thất thường. Tiêm client và mock response.

**Quên UTF-8:** tiếng Việt hiển thị sai. Decode từ `bodyBytes`.

## 16. Tổng kết, tự kiểm tra và bài tập phân tầng

Networking đáng tin cậy được xây từ nhiều lớp phòng vệ: URI đúng, method đúng, timeout, kiểm tra status, decode UTF-8, validate JSON, ánh xạ model, trạng thái UI đầy đủ và test bằng client giả. Widget chỉ nên biết nó đang chờ, đã có dữ liệu, rỗng hay lỗi; không nên gánh chi tiết giao thức.

### Câu hỏi tự kiểm tra

1. Vì sao nhận được response chưa chắc request thành công?
2. Tại sao không nên tạo future gọi API trong `build()`?
3. `response.bodyBytes` giải quyết vấn đề gì?
4. Khi nào retry GET là hợp lý, và vì sao retry POST có thể nguy hiểm?
5. Lợi ích kiểm thử của việc tiêm `http.Client` là gì?

### Đáp án ngắn

1. Response có thể mang status `4xx`, `5xx` hoặc body sai hợp đồng.
2. `build()` có thể chạy nhiều lần và tạo nhiều request ngoài ý muốn.
3. Nó cho phép decode byte bằng UTF-8 một cách chủ động, đặc biệt với tiếng Việt.
4. Retry GET khi lỗi tạm thời và có giới hạn; POST có thể tạo hiệu ứng lặp.
5. Có thể dùng `MockClient`, kiểm soát request/response và không phụ thuộc Internet.

### Bài tập

- **Mức 1 — Nhận biết:** lập bảng ý nghĩa của `200`, `201`, `204`, `400`, `401`, `404`, `429`, `500`.
- **Mức 2 — Vận dụng:** viết `Notice.fromJson` hỗ trợ một trường `priority` tùy chọn và giá trị mặc định.
- **Mức 3 — Phân tích:** thiết kế chiến lược retry tối đa ba lần cho GET, phân loại status nào nên và không nên retry.
- **Mức 4 — Sáng tạo:** bổ sung cache cục bộ: hiển thị dữ liệu gần nhất ngay lập tức, đồng thời làm mới từ server và giải thích cách xử lý xung đột.

### Chuẩn bị cho Lab 15

Trong lab, người học xây màn hình đọc thông báo từ API, tách model và API client, hiển thị đủ bốn trạng thái, thêm retry và viết test với `MockClient`. Đây là bước tích hợp cuối cùng để Student Life Companion chuyển từ ứng dụng cục bộ thành ứng dụng có dữ liệu từ xa.
