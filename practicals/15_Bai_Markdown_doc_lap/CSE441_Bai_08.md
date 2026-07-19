# BÀI 08. KẾT NỐI RESTFUL API & QUẢN LÝ LUỒNG MẠNG BẤT ĐỒNG BỘ (`HTTP & JSON PARSING`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Live News & Weather` - Ứng dụng Cập nhật Tin tức & Thời tiết theo Thời gian thực (`Real-time API Integration App`) có khả năng gửi yêu cầu `HTTP GET / POST` tới máy chủ từ xa, bóc tách gói dữ liệu `JSON` sang đối tượng Dart chuẩn (`JSON Serialization`), và bẫy ngoại lệ kết nối mạng (`Network Timeout & Offline Handling`) cực kỳ an toàn.

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "NGƯỜI ĐƯA THƯ BƯU ĐIỆN VÀ ĐƯỜNG HẦM RESTFUL API"

> *"Một chiếc smartphone mà không có Internet thì cũng chỉ giống như một hòn đá phát sáng. Để ứng dụng của bạn trở nên sống động, nó phải biết cách trò chuyện với các máy chủ ở nửa vòng Trái Đất!"*

Hãy tưởng tượng bạn muốn xây dựng một ứng dụng hiển thị nhiệt độ và tin tức nóng hổi của Đại học Thủy Lợi cho sinh viên. Rõ ràng chiếc điện thoại của bạn không có bộ cảm biến thời tiết đủ mạnh để tự đo nhiệt độ ngoài trời, và dữ liệu tin tức cũng không thể nằm chết trong mã nguồn app được. Bạn phải lấy dữ liệu từ một "Trung tâm Thông tin" (Máy chủ - `Backend Server`).

Làm thế nào để điện thoại của bạn nói chuyện được với máy chủ? Chúng dùng một đường hầm giao tiếp chuẩn mực mang tên **`RESTful API`**, và cử đi một **"Người đưa thư bưu điện" (`http.Client` trong Flutter)**:

1. **Gửi một bức thư yêu cầu (`HTTP GET Request`):** Người đưa thư cầm bức thư có địa chỉ rõ ràng (`URL Endpoint` - ví dụ `https://api.tlu.edu.vn/news`) chạy qua đường hầm Internet tới máy chủ.
2. **Nhận về một chiếc hộp đóng gói bí ẩn (`HTTP Response` & `Status Code`):** Nếu mọi chuyện suôn sẻ, máy chủ trả về một chiếc hộp mang con dấu **`Status 200 OK`**. Nếu bạn gõ sai địa chỉ, máy chủ trả về chiếc hộp báo lỗi **`Status 404 Not Found`**. Và nếu máy chủ đang bị bảo trì, bạn sẽ nhận được **`Status 500 Internal Server Error`**!
3. **Mở hộp và dịch tiếng nước ngoài sang tiếng Việt (`JSON Parsing -> Dart Model`):** Bên trong chiếc hộp `200 OK` là những dòng chữ văn bản định dạng `JSON` (`JavaScript Object Notation` - trông như những cặp ngoặc nhọn `{ "title": "...", "temp": 28 }`). Để ứng dụng Flutter hiểu và vẽ lên màn hình, bạn phải làm nhiệm vụ của một **Thông dịch viên**: dùng hàm `jsonDecode()` mổ xẻ chuỗi JSON đó và lắp ráp thành một đối tượng Dart chuẩn (`NewsModel.fromJson(...)`).
4. **Bảo hiểm rủi ro đứt đường hầm (`Network Exception Handling`):** Điều gì xảy ra nếu người đưa thư đang chạy giữa đường hầm thì... đứt cáp quang biển hoặc sinh viên đi vào vùng không có sóng Wifi? Nếu bạn không mua "bảo hiểm rủi ro" (`try-catch` và `TimeoutException`), ứng dụng sẽ đứng hình rồi văng crash ngay tức khắc!

Hôm nay, bạn sẽ chính thức làm chủ nghệ thuật giao tiếp mạng và biến ứng dụng của mình kết nối với thế giới!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Giao tiếp HTTP (`HTTP Client Mastery`):** Cài đặt package `http` và thực hiện thành thạo 2 phương thức mạng quan trọng nhất: `GET` (Lấy dữ liệu về) và `POST` (Gửi dữ liệu mới lên máy chủ).
- **Phân tích dữ liệu JSON (`JSON Serialization Architecture`):** Xây dựng các factory constructor chuẩn mực `factory Model.fromJson(Map<String, dynamic> json)` để bóc tách dữ liệu phức tạp, xử lý an toàn các trường `null` từ API.
- **Quản lý trạng thái luồng mạng (`Network State Machine`):** Vận dụng `FutureBuilder` kết hợp với `RefreshIndicator` để cho phép sinh viên kéo xuống cập nhật tin tức mới (`Pull-to-Refresh`).
- **Bẫy ngoại lệ và mất mạng (`Error & Timeout Handling`):** Viết khối lệnh `try-catch` bẫy triệt để các lỗi `SocketException` (mất mạng Wifi/4G), `TimeoutException` (máy chủ không phản hồi quá 10 giây), và `FormatException` (JSON bị hỏng).

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA KIẾN THỨC VÀ BẢO MẬT TRƯỚC KHI LÀM LAB**  
> Hãy ghi nhớ bảng giải mã mã trạng thái HTTP (`HTTP Status Codes`) để chẩn đoán bệnh nhanh như thần y:

| Mã trạng thái (`Status Code`) | Ý nghĩa kỹ thuật | Ai là người có lỗi? | Bạn (App Flutter) cần làm gì? |
| :--- | :--- | :--- | :--- |
| **`200 OK` / `201 Created`** | Thành công rực rỡ! Máy chủ đã trả dữ liệu hoặc tạo mới xong. | Không ai có lỗi cả 🎉 | Tiến hành `jsonDecode()` và vẽ lên giao diện ngay lập tức. |
| **`400 Bad Request`** | Dữ liệu bạn gửi lên (`body`) bị sai cú pháp hoặc thiếu trường bắt buộc. | **Lỗi do App Flutter của bạn!** | Kiểm tra lại dữ liệu gửi trong hàm `http.post()`. |
| **`401 Unauthorized` / `403`** | Bạn chưa gửi kèm Token đăng nhập hợp lệ trong `headers`. | **Lỗi do App Flutter của bạn!** | Yêu cầu sinh viên đăng nhập lại lấy Token mới. |
| **`404 Not Found`** | Đường dẫn API (`URL`) không tồn tại trên máy chủ. | **Lỗi do App Flutter của bạn!** | Kiểm tra lại lỗi chính tả của URL `https://...`. |
| **`500 Internal Server Error`** | Máy chủ Backend bị sập hoặc gặp lỗi logic bên trong CSDL. | **Lỗi do Kỹ sư Backend!** | Hiện thông báo xin lỗi người dùng và thử lại sau. |

Khởi tạo sẵn project thực hành số 08 bằng lệnh: `flutter create cse441_lab08`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Giao tiếp Mạng:** `http: ^1.2.0`.
- **API Thí nghiệm Miễn phí (`Mock API Endpoints`):** Sử dụng hệ thống `JSONPlaceholder` (`https://jsonplaceholder.typicode.com`) - một máy chủ mô phỏng API chuẩn mực toàn cầu cho các lập trình viên.
- **Thiết bị chạy thử:** Android Emulator (nhớ bật kết nối mạng Internet) hoặc điện thoại thật.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Luồng Giao tiếp REST API (`UI Wireframe & API Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 08](../assets/images/lab_08_ui.png)


Ứng dụng **TLU Live News Reader (`cse441_lab08`)** kết nối trực tiếp đến máy chủ RESTful API qua giao thức HTTP GET, phân tích gói tin JSON và hiển thị danh sách bài viết thời gian thực bằng `FutureBuilder`. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [🌐]  TIN TỨC KẾT NỐI API TRỰC TUYẾN TLU       [🔄]  |
+-------------------------------------------------------+
|                                                       |
|   [TRẠNG THÁI 1: ĐANG TẢI DỮ LIỆU (`ConnectionState`)]|
|                                                       |
|                     (  ⌛  )                          |
|               Đang kết nối tới máy chủ...             |
|                                                       |
| - - - - - - - - - - - - - - - - - - - - - - - - - - - |
|   [TRẠNG THÁI 2: ĐÃ NHẬN JSON -> HIỂN THỊ DANH SÁCH]  |
|                                                       |
|   +-----------------------------------------------+   |
|   | [BÀI VIẾT #1] - Tác giả ID: 1                 |   |
|   |  📣 Nghiên cứu khoa học sinh viên TLU 2026    |   |
|   |  Nội dung: Các nhóm sinh viên Khoa CNTT đã    |   |
|   |  bảo vệ thành công đề tài ứng dụng AI...      |   |
|   +-----------------------------------------------+   |
|   +-----------------------------------------------+   |
|   | [BÀI VIẾT #2] - Tác giả ID: 2                 |   |
|   |  ⚽ Giải bóng đá truyền thống trường TLU      |   |
|   |  Nội dung: Chiều qua tại sân vận động trường  |   |
|   |  đã diễn ra trận chung kết kịch tính...       |   |
|   +-----------------------------------------------+   |
|                                                       |
+-------------------------------------------------------+
|  [=== PULL TO REFRESH ===] Kéo xuống để tải tin mới   |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Luồng Giao tiếp Mạng & Phân tích JSON (`Mermaid HTTP Architecture`)
```mermaid
sequenceDiagram
    autonumber
    actor User as 🧑‍💻 Sinh viên
    participant UI as 📱 FutureBuilder Widget
    participant Service as 🌐 NewsApiService
    participant API as ☁️ REST Server (JSONPlaceholder)

    User->>UI: Mở màn hình Tin tức / Kéo xuống làm mới (`RefreshIndicator`)
    UI->>UI: connectionState == ConnectionState.waiting -> Hiện CircularProgressIndicator
    UI->>Service: fetchNews() [async]
    Service->>API: HTTP GET https://jsonplaceholder.typicode.com/posts?_limit=10
    
    alt 404 / 500 Server Error
        API-->>Service: HTTP Status 404 / 500
        Service-->>UI: throw Exception("Lỗi kết nối máy chủ")
        UI->>UI: snapshot.hasError == true -> Hiện thông báo lỗi màu đỏ & Nút "Thử lại"
    else 200 OK Response
        API-->>Service: Trả về chuỗi Raw JSON String `[{"id": 1, "title": "...", ...}]`
        Service->>Service: jsonDecode(response.body) -> List<dynamic>
        Service->>Service: .map((json) => NewsArticle.fromJson(json)).toList()
        Service-->>UI: Trả về List<NewsArticle> Dart OOP Objects
        UI->>UI: snapshot.hasData == true -> ListView.builder() hiển thị Card Tin tức!
    end
```

---

### Bước 1. Cài đặt Package `http` & Cấu hình Quyền Mạng cho Android

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab08` trên VS Code.
2. Mở Terminal, chạy lệnh cài đặt thư viện mạng chính thức của Google:
```powershell
flutter pub add http
```
3. **Quy tắc vàng về Quyền Hệ điều hành (`OS Permissions`):**  
   Mở tệp `android/app/src/main/AndroidManifest.xml`, kiểm tra và thêm dòng xin quyền truy cập Internet vào ngay bên trên thẻ `<application>` (nếu chưa có):
```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <!-- Quyền bắt buộc để ứng dụng Android được phép ra Internet -->
    <uses-permission android:name="android.permission.INTERNET"/>
    
    <application ...>
```

---

### Bước 2. Mô hình hóa Dữ liệu Bài viết (`PostModel Class` với `fromJson`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/models/post_model.dart`. Lớp này sẽ ánh xạ cấu trúc của một bài đăng tin tức từ máy chủ `JSONPlaceholder` (`id`, `title`, `body`) và cung cấp một Factory Constructor thông minh giúp chuyển dịch JSON sang Dart:

#### 2. Mã nguồn `PostModel`
```dart
// Tệp: lib/models/post_model.dart
class PostModel {
  final int id;
  final int userId;
  final String title;
  final String body;

  const PostModel({
    required this.id,
    required this.userId,
    required this.title,
    required this.body,
  });

  // FACTORY CONSTRUCTOR: THÔNG DỊCH VIÊN BÓC TÁCH JSON SANG DART MODEL
  factory PostModel.fromJson(Map<String, dynamic> json) {
    return PostModel(
      // Sử dụng toán tử '??' để tự động gán giá trị mặc định nếu trường trong JSON bị null
      id: json['id'] as int? ?? 0,
      userId: json['userId'] as int? ?? 1,
      title: json['title'] as String? ?? 'Chưa có tiêu đề',
      body: json['body'] as String? ?? 'Chưa có nội dung bài viết',
    );
  }

  // Phương thức chuyển ngược từ Dart Model sang Map/JSON (Dùng khi gửi POST lên máy chủ)
  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'userId': userId,
      'title': title,
      'body': body,
    };
  }
}
```

> [!TIP]
> **Hiểu đúng về `factory Constructor`:**  
> Khác với Constructor thông thường luôn luôn tạo ra một đối tượng hoàn toàn mới trong bộ nhớ, `factory constructor` trong Dart giống như một xưởng lắp ráp linh hoạt: nó có quyền kiểm tra dữ liệu đầu vào, xử lý ngoại lệ, và chỉ trả về (`return`) đối tượng sau khi đã bóc tách JSON thành công. Đây là kiến trúc bắt buộc cho mọi Model giao tiếp mạng trong Flutter!

---

### Bước 3. Xây dựng Trạm Kết nối API (`ApiService Class` với `Timeout & Try-Catch`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/services/api_service.dart`. Lớp này sẽ chịu trách nhiệm gửi các yêu cầu `GET` và `POST` tới máy chủ, đồng thời bẫy các lỗi mạng đứt gãy bằng `TimeoutException` và `SocketException`:

#### 2. Mã nguồn `ApiService`
```dart
// Tệp: lib/services/api_service.dart
import 'dart:convert'; // Chứa hàm jsonDecode() và jsonEncode()
import 'dart:io'; // Chứa lớp SocketException (Lỗi mất kết nối mạng)
import 'dart:async'; // Chứa lớp TimeoutException
import 'package:http/http.dart' as http;
import '../models/post_model.dart';

class ApiService {
  // Đường dẫn gốc của máy chủ API mô phỏng
  static const String _baseUrl = 'https://jsonplaceholder.typicode.com';

  // 1. PHƯƠNG THỨC GET: LẤY DANH SÁCH BÀI VIẾT TỪ MÁY CHỦ
  Future<List<PostModel>> fetchPosts() async {
    final url = Uri.parse('$_baseUrl/posts');

    try {
      // Gửi yêu cầu GET kèm giới hạn thời gian chờ tối đa 10 giây
      final response = await http.get(url).timeout(const Duration(seconds: 10));

      // Kiểm tra mã trạng thái HTTP
      if (response.statusCode == 200) {
        // BÓC TÁCH JSON: Dịch chuỗi byte UTF-8 từ máy chủ thành danh sách Map
        final List<dynamic> jsonList = jsonDecode(utf8.decode(response.bodyBytes));

        // Ánh xạ từng Map sang PostModel bằng hàm map()
        return jsonList.map((jsonItem) => PostModel.fromJson(jsonItem)).toList();
      } else {
        throw Exception('Máy chủ từ chối yêu cầu! Mã lỗi: ${response.statusCode}');
      }
    } on SocketException {
      throw Exception('Không có kết nối Internet! Vui lòng kiểm tra lại Wifi hoặc 4G.');
    } on TimeoutException {
      throw Exception('Máy chủ phản hồi quá chậm (thời gian chờ > 10 giây). Vui lòng thử lại sau.');
    } catch (e) {
      throw Exception('Lỗi hệ thống không xác định: $e');
    }
  }

  // 2. PHƯƠNG THỨC POST: GỬI MỘT BÀI VIẾT MỚI LÊN MÁY CHỦ
  Future<PostModel> createNewPost({required String title, required String body}) async {
    final url = Uri.parse('$_baseUrl/posts');

    final Map<String, dynamic> requestData = {
      'title': title,
      'body': body,
      'userId': 2251172, // Mã sinh viên của bạn
    };

    try {
      final response = await http.post(
        url,
        // Bắt buộc phải khai báo Content-Type là JSON để máy chủ hiểu
        headers: {'Content-Type': 'application/json; charset=UTF-8'},
        body: jsonEncode(requestData), // Đóng gói Map thành chuỗi JSON
      ).timeout(const Duration(seconds: 10));

      if (response.statusCode == 201) {
        // Status 201 Created: Máy chủ đã tạo bài viết thành công và trả về bài viết vừa tạo
        final Map<String, dynamic> jsonResponse = jsonDecode(utf8.decode(response.bodyBytes));
        return PostModel.fromJson(jsonResponse);
      } else {
        throw Exception('Không thể tạo bài viết! Mã lỗi: ${response.statusCode}');
      }
    } on SocketException {
      throw Exception('Mất kết nối Internet! Không thể gửi bài viết.');
    }
  }
}
```

---

### Bước 4. Xây dựng Màn hình Bảng tin (`NewsFeedScreen` với `Pull-to-Refresh`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/news_feed_screen.dart`. Màn hình này dùng `FutureBuilder` để tải danh sách bài viết từ `ApiService`, hỗ trợ sinh viên kéo màn hình xuống để làm mới (`RefreshIndicator`), và có một Nút nổi (`FloatingActionButton`) mở Hộp thoại cho phép gửi bài viết mới lên máy chủ (`HTTP POST`):

#### 2. Mã nguồn `NewsFeedScreen`
```dart
// Tệp: lib/ui/news_feed_screen.dart
import 'package:flutter/material.dart';
import '../models/post_model.dart';
import '../services/api_service.dart';

class NewsFeedScreen extends StatefulWidget {
  const NewsFeedScreen({super.key});

  @override
  State<NewsFeedScreen> createState() => _NewsFeedScreenState();
}

class _NewsFeedScreenState extends State<NewsFeedScreen> {
  final ApiService _apiService = ApiService();
  
  // QUY TẮC VÀNG: Khai báo biến Future ở lớp State để tránh tải lại liên tục khi build()
  late Future<List<PostModel>> _postsFuture;

  @override
  void initState() {
    super.initState();
    _loadPosts();
  }

  void _loadPosts() {
    _postsFuture = _apiService.fetchPosts();
  }

  // Hàm xử lý khi sinh viên kéo màn hình xuống để làm mới (Pull-to-Refresh)
  Future<void> _onRefresh() async {
    setState(() {
      _loadPosts();
    });
    await _postsFuture; // Chờ cho đến khi tải xong mới tắt vòng xoay trên đỉnh
  }

  // Hàm mở Hộp thoại tạo bài viết mới (HTTP POST)
  void _showCreatePostDialog() {
    final titleController = TextEditingController();
    final bodyController = TextEditingController();

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: const Row(
          children: [
            Icon(Icons.add_circle_rounded, color: Colors.teal, size: 28),
            SizedBox(width: 10),
            Text('ĐĂNG TIN TRƯỜNG TLU', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
          ],
        ),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            TextField(
              controller: titleController,
              decoration: const InputDecoration(labelText: 'Tiêu đề thông báo (*)', border: OutlineInputBorder()),
            ),
            const SizedBox(height: 12),
            TextField(
              controller: bodyController,
              maxLines: 3,
              decoration: const InputDecoration(labelText: 'Nội dung chi tiết (*)', border: OutlineInputBorder()),
            ),
          ],
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Hủy')),
          ElevatedButton.icon(
            onPressed: () async {
              if (titleController.text.trim().isEmpty || bodyController.text.trim().isEmpty) return;
              Navigator.pop(ctx); // Đóng hộp thoại trước

              // Hiện SnackBar đang gửi
              ScaffoldMessenger.of(context).showSnackBar(
                const SnackBar(content: Text('⏳ Đang gửi bài viết lên máy chủ...'), backgroundColor: Colors.blue),
              );

              try {
                // GỌI HTTP POST
                final newPost = await _apiService.createNewPost(
                  title: titleController.text.trim(),
                  body: bodyController.text.trim(),
                );

                if (!mounted) return;
                ScaffoldMessenger.of(context).clearSnackBars();
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(
                    content: Text('🎉 GỬI THÀNH CÔNG! Mã ID trên máy chủ: #${newPost.id}\nTiêu đề: ${newPost.title}'),
                    backgroundColor: Colors.green.shade700,
                    behavior: SnackBarBehavior.floating,
                    duration: const Duration(seconds: 5),
                  ),
                );
              } catch (e) {
                if (!mounted) return;
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(content: Text(' [!] Lỗi khi gửi: $e'), backgroundColor: Colors.red),
                );
              }
            },
            icon: const Icon(Icons.cloud_upload_rounded),
            label: const Text('GỬI LÊN MÁY CHỦ'),
            style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('CỔNG THÔNG TIN CAMPUS TLU', style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      // REFRESH INDICATOR: KÉO TRƯỢT TỪ ĐỈNH XUỐNG ĐỂ TẢI LẠI
      body: RefreshIndicator(
        onRefresh: _onRefresh,
        color: Colors.teal,
        child: FutureBuilder<List<PostModel>>(
          future: _postsFuture,
          builder: (context, snapshot) {
            // 1. ĐANG CHỜ PHẢN HỒI TỪ MÁY CHỦ (WAITING)
            if (snapshot.connectionState == ConnectionState.waiting) {
              return const Center(
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    CircularProgressIndicator(color: Colors.teal),
                    SizedBox(height: 16),
                    Text('Đang kết nối tới máy chủ API TLU...', style: TextStyle(fontWeight: FontWeight.bold)),
                  ],
                ),
              );
            }

            // 2. GẶP LỖI KẾT NỐI (ERROR)
            if (snapshot.hasError) {
              return Center(
                child: Padding(
                  padding: const EdgeInsets.all(24.0),
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      const Icon(Icons.wifi_off_rounded, size: 64, color: Colors.redAccent),
                      const SizedBox(height: 16),
                      const Text('KẾT NỐI MẠNG THẤT BẠI', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 18, color: Colors.red)),
                      const SizedBox(height: 8),
                      Text('${snapshot.error}', textAlign: TextAlign.center, style: TextStyle(color: Colors.grey.shade700)),
                      const SizedBox(height: 24),
                      ElevatedButton.icon(
                        onPressed: _onRefresh,
                        icon: const Icon(Icons.refresh_rounded),
                        label: const Text('Thử lại ngay'),
                        style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
                      ),
                    ],
                  ),
                ),
              );
            }

            // 3. CÓ DỮ LIỆU THÀNH CÔNG (HAS DATA)
            final posts = snapshot.data ?? [];
            if (posts.isEmpty) {
              return const Center(child: Text('Chưa có bài viết nào trên máy chủ.'));
            }

            return ListView.builder(
              padding: const EdgeInsets.all(16),
              itemCount: posts.length,
              itemBuilder: (context, index) {
                final post = posts[index];
                return Card(
                  elevation: 3,
                  margin: const EdgeInsets.only(bottom: 14),
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  child: Padding(
                    padding: const EdgeInsets.all(16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          children: [
                            CircleAvatar(
                              backgroundColor: Colors.teal.shade100,
                              foregroundColor: Colors.teal.shade900,
                              child: Text('#${post.id}', style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 12)),
                            ),
                            const SizedBox(width: 12),
                            Expanded(
                              child: Text(
                                post.title.toUpperCase(),
                                style: const TextStyle(fontWeight: FontWeight.w900, fontSize: 15, color: Colors.black87),
                              ),
                            ),
                          ],
                        ),
                        const Divider(height: 20),
                        Text(post.body, style: TextStyle(fontSize: 14, color: Colors.grey.shade700, height: 1.5)),
                      ],
                    ),
                  ),
                );
              },
            );
          },
        ),
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: _showCreatePostDialog,
        backgroundColor: Colors.teal,
        foregroundColor: Colors.white,
        icon: const Icon(Icons.post_add_rounded),
        label: const Text('Đăng tin mới', style: TextStyle(fontWeight: FontWeight.bold)),
      ),
    );
  }
}
```

---

### Bước 5. Lắp ráp Điểm khởi chạy (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/news_feed_screen.dart';

void main() => runApp(const Lab08ApiApp());

class Lab08ApiApp extends StatelessWidget {
  const Lab08ApiApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Campus News API',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const NewsFeedScreen(),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run` trên máy ảo (có kết nối Internet). Vòng xoay Loading quay khoảng 1 giây rồi tải về thành công danh sách 100 bài viết từ máy chủ API!  
> **Thử nghiệm mất mạng:** Ngắt kết nối Wifi của máy ảo -> Kéo trượt màn hình từ đỉnh xuống (`Pull-to-Refresh`) -> Ngay lập tức màn hình chuyển sang giao diện báo lỗi **KẾT NỐI MẠNG THẤT BẠI** cực kỳ chuyên nghiệp! Bấm nút `[Đăng tin mới]` -> Gõ tiêu đề và nội dung -> Bấm gửi -> Máy chủ trả về `ID #101` thành công!

---

### 🔬 PHÂN TÍCH VI KIẾN TRÚC & GIẢNG GIẢI CẶN KẼ BẢN CHẤT CÔNG NGHỆ (`LINE-BY-LINE PEDAGOGICAL & ENGINE ANATOMY`)

Để đảm bảo chất lượng giảng dạy chuyên sâu, dưới đây là phân tích vi kiến trúc và hướng dẫn giải quyết tận gốc các vấn đề kỹ thuật trọng tâm của bài thực hành:

#### 1. Bóc tách Cơ chế Vận hành cốt lõi (`Engine & Architecture Dissection`)
- **Nguyên lý Ràng buộc Kích thước từ Lớp Cha (`Constraints Go Down, Sizes Go Up, Parent Sets Position`):**
  - Trong kiến trúc bố cục (`Layout Pipeline`) của Flutter, một Widget con không bao giờ có thể tự quyết định kích thước tuyệt đối của nó! Quy trình luôn diễn ra theo 3 bước chặt chẽ:
    1. Widget cha gửi các ràng buộc (`BoxConstraints: minWidth, maxWidth, minHeight, maxHeight`) xuống cho con.
    2. Widget con tính toán kích thước mong muốn của mình bên trong khung ràng buộc đó, rồi báo cáo kích thước ngược lên cho cha (`Sizes Go Up`).
    3. Widget cha quyết định đặt con ở tọa độ `(x, y)` nào trên màn hình (`Parent Sets Position`).
  - *Việc thấu hiểu nguyên lý này giúp giảng viên giải thích tận gốc tại sao `Container(width: 1000)` bên trong một `SizedBox(width: 200)` vẫn chỉ có thể rộng tối đa `200px`!*

#### 2. Phân tích Lỗi Kỹ thuật Thường gặp & Phương pháp Tối ưu (`Micro-Debugging & Optimization`)
- **Tránh thảm họa Vẽ lại Dư thừa (`Unnecessary Widget Rebuilds` & `markNeedsBuild`):**
  - Khi một Widget gọi `setState()`, toàn bộ hàm `build()` của Widget đó và tất cả các con cháu bên dưới sẽ bị gọi lại để tạo cây Widget mới.
  - *Chiến lược tối ưu chuẩn Đại học:*
    1. Tách nhỏ Widget (`Widget Decomposition`): Nếu chỉ cần đổi màu một nút bấm nhỏ, hãy tách riêng nút bấm đó thành một `StatefulWidget` nhỏ độc lập thay vì gọi `setState` trên toàn bộ màn hình `Scaffold`.
    2. Tận dụng triệt để từ khóa `const`: Các Widget `const` sẽ được cỗ máy `Element Tree` bỏ qua hoàn toàn trong quá trình so sánh (`Diffing Phase`), giảm tải 80% công việc cho CPU/GPU!
    3. Dùng `RepaintBoundary` khi có các khối đồ họa phức tạp (như biểu đồ, bản đồ) để tách lớp vẽ GPU (`Skia Render Layer`), ngăn chặn việc vẽ lại khi các thành phần xung quanh thay đổi.

---

## V. BÀI TẬP TỰ LUYỆN & MỞ RỘNG (`HOMEWORK & EXTRA CHALLENGES`)

### 1. Thử thách Cơ bản (Bắt buộc)
Khi lấy danh sách 100 bài viết từ máy chủ về, hãy chỉ lấy ra **15 bài viết đầu tiên (`posts.take(15).toList()`)** để hiển thị lên màn hình. Thêm một số đếm trên `AppBar`: *"CỔNG THÔNG TIN TLU (Đang hiện 15 bài)"*.

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu và tích hợp một máy chủ thời tiết thực tế miễn phí như `Open-Meteo API` (`https://api.open-meteo.com/v1/forecast?latitude=21.0074&longitude=105.8248&current_weather=true`). Đây là tọa độ GPS chính xác của trường Đại học Thủy Lợi (Số 175 Tây Sơn, Hà Nội). Hãy viết một hàm `fetchTluWeather()` để tải về nhiệt độ hiện tại ngoài trời (`current_weather.temperature`) và hiển thị nó lên một chiếc thẻ `Card` nổi bật ngay trên cùng của `NewsFeedScreen`!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm RESTful API:** Tại sao khi gửi yêu cầu `HTTP POST` để tạo bài viết mới, chúng ta bắt buộc phải khai báo thuộc tính `headers: {'Content-Type': 'application/json; charset=UTF-8'}`? Nếu quên thuộc tính này, máy chủ Backend có thể báo lỗi gì?
2. **Quy tắc `FutureBuilder`:** Giải thích lý do vì sao trong lớp `_NewsFeedScreenState`, chúng ta phải khai báo biến `late Future<List<PostModel>> _postsFuture;` và gán giá trị trong `initState()`, thay vì gán trực tiếp `future: _apiService.fetchPosts()` ngay bên trong hàm `build()`?
3. **Quản lý ngoại lệ (`Error Handling`):** Sự khác biệt giữa lỗi `SocketException` và lỗi `TimeoutException` trong giao tiếp mạng là gì? Lỗi nào xảy ra khi sinh viên đi vào tầng hầm KTX mất hoàn toàn sóng Wifi, và lỗi nào xảy ra khi mạng Wifi vẫn căng đét nhưng máy chủ trường TLU bị quá tải không trả lời?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab08.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab08/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_api_list_success.png`: Ảnh chụp màn hình tải về và hiển thị thành công danh sách các bài viết từ máy chủ API.
- [ ] `02_post_created_snack.png`: Ảnh chụp màn hình khi vừa gửi một bài đăng mới qua Hộp thoại (`HTTP POST`) và hiện `SnackBar` báo thành công mã `ID #101`.
- [ ] `03_network_offline_trap.png`: Ảnh chụp màn hình giao diện báo lỗi **KẾT NỐI MẠNG THẤT BẠI** sau khi đã ngắt mạng Wifi và thử kéo làm mới (`Refresh`).
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`ClientException: Connection failed (OS Error: Permission denied)...` (Khi chạy trên thiết bị Android)** | Bạn đã viết xong mã kết nối API, nhưng **quên không xin quyền truy cập Internet (`android.permission.INTERNET`)** trong tệp `AndroidManifest.xml`! | Mở `android/app/src/main/AndroidManifest.xml`, thêm thẻ `<uses-permission android:name="android.permission.INTERNET"/>` rồi chạy lại `flutter run`. |
| **`type 'Null' is not a subtype of type 'String' in type cast` trong hàm `PostModel.fromJson`** | Một trong các trường dữ liệu trên máy chủ API bị `null` (ví dụ `title: null`), nhưng trong `fromJson` bạn lại ép kiểu cứng (`json['title'] as String`). | **Luôn nhớ quy tắc bẫy Null:** Thay `as String` bằng `as String? ?? 'Chưa có dữ liệu'` để có giá trị dự phòng an toàn. |
| **Bấm nút Gửi bài viết (`POST`) nhưng Terminal báo lỗi `ClientException: CERTIFICATE_VERIFY_FAILED`** | Bạn đang gọi tới một API sử dụng chứng chỉ bảo mật HTTPS tự ký (`Self-signed SSL Certificate`) hoặc máy tính/điện thoại của bạn bị sai giờ hệ thống. | Kiểm tra lại ngày giờ trên điện thoại ảo AVD bảo đảm khớp với giờ quốc tế. Nếu dùng API nội bộ trường, sử dụng cấu hình `SecurityContext` để chấp nhận chứng chỉ nội bộ. |
| **Mỗi lần gõ phím vào thanh tìm kiếm hoặc cuộn màn hình, ứng dụng lại tự động gọi API tải dữ liệu lại từ đầu gây giật lag** | Bạn đang đặt lời gọi hàm `_apiService.fetchPosts()` trực tiếp bên trong thuộc tính `future:` của `FutureBuilder`. | Chuyển lời gọi hàm vào `initState()` và gán vào biến `_postsFuture` như đã hướng dẫn chi tiết ở Bước 4! |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Lấy dữ liệu từ Internet (`Fetch data from the internet`):** [https://docs.flutter.dev/cookbook/networking/fetch-data](https://docs.flutter.dev/cookbook/networking/fetch-data)
2. **Gửi dữ liệu lên máy chủ với HTTP POST (`Send data to the internet`):** [https://docs.flutter.dev/cookbook/networking/send-data](https://docs.flutter.dev/cookbook/networking/send-data)
3. **Chuẩn hóa JSON và Serialization trong Flutter:** [https://docs.flutter.dev/data-and-backend/json](https://docs.flutter.dev/data-and-backend/json)
4. **Trình diễn làm mới danh sách (`RefreshIndicator Widget`):** [https://api.flutter.dev/flutter/material/RefreshIndicator-class.html](https://api.flutter.dev/flutter/material/RefreshIndicator-class.html)

---

---

# PHẦN VI: NHIỆM VỤ THỰC HÀNH BẮT BUỘC & QUAY VIDEO BẢO VỆ (`PHÒNG CHỐNG AI & COPY`)

> [!CAUTION]
> **QUY ĐỊNH BẮT BUỘC VỀ TRUNG THỰC HỌC THUẬT & QUAY VIDEO OBS STUDIO**
> Để phòng chống tuyệt đối tình trạng sinh viên lười làm bài tập, copy-paste mã nguồn của bạn khác hoặc lạm dụng AI sinh code mà không hiểu bản chất kỹ thuật, sinh viên **BẮT BUỘC** phải thực hiện đầy đủ 2 mục nhiệm vụ dưới đây và quay video giải thích trực tiếp trên phần mềm **OBS Studio**:
> - **Bố cục OBS Studio (`Three-Source Layout`)**: Bắt buộc mở đồng thời 3 cửa sổ: (1) Trình VS Code/Android Studio (`60%`); (2) Máy ảo Emulator đang chạy app (`25%`); (3) **Webcam sinh viên PiP (`15%` góc phải dưới - bắt buộc hiển thị rõ mặt thật suốt video)**.
> - **Thuyết minh giọng nói thật (`Live Voiceover`)**: Giải thích mạch lạc bằng tiếng Việt. **NGHIÊM CẤM 100%** sử dụng giọng lồng tiếng AI (Google Translate, FPT AI, ElevenLabs...), quay video im lặng hoặc nhờ người khác đọc hộ.
> - **Thử thách Live Code & Hot Reload**: Trong video, sinh viên **BẮT BUỘC** thực hiện chỉnh sửa trực tiếp (`Live modification`) ít nhất 1 chi tiết code (ví dụ: đổi tiêu đề `AppBar` hoặc màu sắc) và nhấn `Ctrl + S` (`Hot Reload`) để chứng minh ứng dụng cập nhật tức thì trên Emulator từ đúng code đang mở!

---

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 08)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 08**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Bổ sung tính năng "Làm mới danh sách (Pull-to-Refresh)" bằng cách bao bọc ListView.builder trong widget RefreshIndicator. Khi người dùng kéo danh sách từ trên xuống, ứng dụng tự động gọi lại fetchPosts() để tải mới dữ liệu từ máy chủ API.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Xây dựng biểu mẫu "Thêm bài viết mới (Create Post)" sử dụng http.post() gửi JSON lên địa chỉ https://jsonplaceholder.typicode.com/posts. Khi nhận được phản hồi HTTP status 201 Created từ server, hiển thị SnackBar chúc mừng kèm ID bài viết vừa tạo và chèn bài viết đó vào vị trí đầu tiên của danh sách hiển thị.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 08: ỨNG DỤNG TRA CỨU THỜI TIẾT & CẢNH BÁO NGẬP LỤT CAMPUS TLU ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Tự tích hợp một RESTful API thời tiết thực tế (ví dụ `OpenWeatherMap API`, `WeatherAPI.com` hoặc tự tạo máy chủ ảo JSON giả lập qua `Mocky.io / Postman Mock Server`) để lấy dữ liệu thời gian thực cho khu vực ĐHTL (175 Tây Sơn, Đống Đa, Hà Nội).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Sử dụng `FutureBuilder` và `http` package để xử lý bất đồng bộ, hiển thị màn hình tra cứu thời tiết chuyên nghiệp bao gồm: Nhiệt độ hiện tại (`°C`), Độ ẩm (`%`), Tốc độ gió (`km/h`), Trạng thái thời tiết kèm biểu tượng icon trực quan (Mưa, Nắng, Có mây).
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Xây dựng hệ thống `Thẻ Cảnh báo tự động (`Smart Warning Card`)`: Nếu dữ liệu API trả về lượng mưa cao (`rain > 20mm`) hoặc trạng thái `Heavy Rain`, ứng dụng tự động hiển thị một Banner cảnh báo khẩn cấp màu đỏ ở đầu màn hình: *⚠️ Cảnh báo khả năng ngập lụt khu vực cổng Tây Sơn — Sinh viên chủ động lộ trình di chuyển!*

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 08
 └── Chỉ chuột vào thanh địa chỉ thư mục dự án mang đúng tên MSV của mình trên IDE và comment chữ ký số

[00:45 - 03:00] BƯỚC 2: PHÂN TÍCH CODE & GIẢI THÍCH TODO MỤC 1 (2 Phút 15 Giây)
 ├── Mở tệp lib/main.dart của bài Lab hướng dẫn, trình bày logic luồng hoạt động chính
 └── Chỉ rõ từng dòng code vừa tự viết để hoàn thiện TODO 1 và TODO 2, giải thích vì sao dùng cú pháp đó

[03:00 - 05:30] BƯỚC 3: LIVE DEMO & PHÂN TÍCH BÀI TẬP ĐỘC LẬP MỤC 2 (2 Phút 30 Giây)
 ├── Chuyển sang dự án Bài tập Tự nghiên cứu & Phát triển độc lập (Independent Project)
 ├── Live Demo trực tiếp các chức năng đã tự xây dựng trên Emulator (nhập form, cuộn danh sách, test lỗi validation)
 ├── THỬ THÁCH LIVE CODE: Sửa trực tiếp 1 chi tiết code (ví dụ: đổi text tiêu đề AppBar hoặc màu sắc) ngay trên video
 └── Nhấn Ctrl + S / Hot Reload để chứng minh giao diện ứng dụng lập tức thay đổi tức thì trên màn hình

[05:30 - 06:00] BƯỚC 4: TỔNG KẾT & TỰ ĐÁNH GIÁ (30 Giây)
 ├── Nêu 2 kiến thức đúc kết và 1 khó khăn thực tế tự debug thành công
 └── Lời cảm ơn và kết thúc báo cáo
```

---

## MỤC 4: QUY CHUẨN NỘP BÀI TRÊN YOUTUBE & MINH CHỨNG TRUNG THỰC
- **Định dạng video**: Xuất video `.MP4` (`1080p/720p`, `30 FPS`), tải lên kênh **YouTube cá nhân** dưới chế độ **Không công khai (`Unlisted`)** hoặc **Công khai (`Public`)**.
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 08: Cổng thông tin Campus TLU — Kết nối RESTful API & - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
