---
marp: true
theme: default
paginate: true
header: 'Bài 15 – Networking và HTTP: Giao tiếp với Thế giới'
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

# Bài 15: Networking và HTTP
**Gọi API, Lấy Dữ Liệu Mạng và Nghệ Thuật Chịu Lỗi**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Đã nắm vững `async/await`, JSON (Bài 07, 14) và State Management (Bài 11).

**Sản phẩm đạt được:** 
- Biết cách lấy Dữ liệu Động từ Máy chủ (Server) hiển thị lên App.
- Viết tính năng Đăng Nhập (Truyền Token an toàn).
- Quản lý 4 Trạng thái Kinh điển: `Loading`, `Data`, `Empty`, `Error`.
- Kỹ năng bắt lỗi chuẩn xác: Không Gom mọi thứ thành "Lỗi Mạng", biết lúc nào Server Sập, lúc nào App Code Sai.

---

## 2. CÂU CHUYỆN MỞ ĐẦU

**Bối cảnh (Thảm họa Gọi API):**
- Minh viết lệnh `http.get` lấy danh sách Thông báo.
- Hôm nay Server bị sập, thay vì trả về cục JSON danh sách, Server trả về nguyên 1 trang HTML báo lỗi "500 Internal Server Error".
- Code của Minh: Cứ thế đem nguyên cục HTML nhét vào hàm `jsonDecode(...)` để cố đọc!
- Kết quả: App bị Crash tung tóe (FormatException) với lỗi "Dấu < không hợp lệ trong JSON". Người dùng không hiểu chuyện gì xảy ra.

$\rightarrow$ **Bài học Đắt giá:** Trên Mạng, mọi thứ đều KHÔNG ĐÁNG TIN. Bạn không được quyền Decode ngay lập tức. Phải kiểm tra **Mã Trạng Thái (Status Code)** trước, xem Server có đồng ý trả Data không rồi mới xử lý tiếp.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Kiến trúc HTTP:** Hiểu Endpoint, Request (Gửi), Response (Nhận) và Headers.
- **RESTful API:** Phân biệt `GET` (Đọc), `POST` (Tạo), `PUT/PATCH` (Sửa), `DELETE` (Xóa).
- **Quy trình An Toàn:** Viết code Check Mạng $\rightarrow$ Check Status Code $\rightarrow$ Decode UTF-8 $\rightarrow$ Parse JSON.
- **Quản lý Trạng thái UI:** Biến một Màn hình Trắng thành Màn hình Sống động (Vòng xoay Loading $\rightarrow$ Giao diện).
- **Chống Lặp (Idempotency) & Race Condition:** Xử lý Lỗi Tải Chậm (Request cũ đè Request mới).

---

## 4. BẢN ĐỒ PIPELINE (ĐƯỜNG ỐNG DỮ LIỆU)

Một cú Gọi Mạng thành công phải qua đủ **5 Trạm Kiểm Soát**:

1. **Gửi Request:** Ghép đúng Link (URI) + Gắn Chìa Khóa (Token).
2. **Transport (Truyền tải):** Bị rớt mạng, Hết hạn thời gian (Timeout). $\rightarrow$ Lỗi Mạng (Client).
3. **Status Code:** Server trả về 404 (Không thấy), 500 (Server cháy). $\rightarrow$ Lỗi Server.
4. **Decode Bytes:** Chuyển đổi dãy Bit (0101) thành Chữ có Dấu (UTF-8).
5. **Parse JSON:** Ép Kiểu JSON thành Object (Bắt lỗi Thiếu trường, Sai kiểu như Bài 14).

**Tuyệt đối không gộp chung:** Đang rớt mạng 3G mà App lại báo là "Lỗi định dạng Dữ liệu" thì cực kỳ vô duyên!

---

## 5. TẠO URL (URI) AN TOÀN

Cách Sai Lầm (Cắt dán Chuỗi):
```dart
final url = Uri.parse('https://api.edu.vn/search?q=$tukhoa');
// Nếu tukhoa = "Cơ Sở Dữ Liệu", chuỗi sẽ chứa dấu Cách (Space) -> URL Gãy! Lỗi ngay lập tức.
```

Cách Đúng: Giao phó cho Class `Uri` xử lý mã hóa phần trăm (Percent-encoding).
```dart
final uri = Uri.https(
  'api.edu.vn',       // 1. Tên miền (Domain)
  '/v1/notices',      // 2. Đường dẫn (Path)
  {'limit': '20'},    // 3. Các tham số lọc (Query Parameters)
);
```
Không bao giờ gắn Mật khẩu hay Token vào trong URL. Lịch sử duyệt web và Router Wifi sẽ nhìn thấy hết!

---

## 6. HTTP METHODS (ĐỘNG TỪ API)

- **`GET` (An Toàn, Idempotent):** Xin dữ liệu. Bấm 100 lần kết quả vẫn thế, không suy suyển Server. Thích hợp làm nút *Tải lại (Refresh)*.
- **`POST` (Nguy Hiểm):** Gửi dữ liệu Lên (Đăng ký, Đặt hàng). Bấm 2 lần là bị trừ tiền 2 lần (Spam).
- **`PUT` / `PATCH`:** Sửa dữ liệu đã có.
- **`DELETE`:** Xóa dữ liệu.

$\rightarrow$ *Luật vàng:* Nếu thất bại do Timeout, bạn CÓ QUYỀN tự động gửi lại lệnh `GET`. Nhưng TUYỆT ĐỐI KHÔNG tự động gửi lại lệnh `POST` (Sẽ sinh ra Trùng lặp Dữ liệu nếu Server thực ra đã nhận lệnh trước đó).

---

## 7. QUY TẮC SỐ 1: STATUS CODE ĐI TRƯỚC!

Đừng bao giờ Decode JSON nếu chưa nhìn Mã Trạng Thái.

```dart
final response = await client.get(uri);

// 1. KIỂM TRA TRẠNG THÁI (STATUS) TRƯỚC
if (response.statusCode == 401) throw UnauthorizedException('Chưa Đăng Nhập');
if (response.statusCode != 200) throw ServerException('Lỗi Server: ${response.statusCode}');

// 2. NẾU 200 OK -> MỚI ĐƯỢC PHÉP DECODE
final text = utf8.decode(response.bodyBytes); // Ép giải mã UTF-8 (Chống lỗi tiếng Việt)
final json = jsonDecode(text);
```
Các mã phổ biến: `200` (OK), `201` (Tạo Thành công), `400` (Gửi sai Dữ liệu), `401` (Sai Mật khẩu), `403` (Cấm vào), `404` (Không tìm thấy), `500` (Lỗi Code Server).

---

## 8. HEADER VÀ BẢO MẬT (TOKEN)

Muốn Server biết Bạn là ai? Phải nhét Thẻ Căn Cước (Token) vào phần **Header**.

```dart
final response = await client.get(
  uri,
  headers: {
    'Accept': 'application/json', // Xin Server hãy trả về JSON, đừng trả HTML
    'Authorization': 'Bearer $accessToken', // NỘP THẺ CĂN CƯỚC (TOKEN)
  }
)
```
Không được Hard-code (Viết cứng) Token vào trong Code. Lấy từ `SecureStorage` (Bài 14).

---

## 9. QUẢN LÝ 4 TRẠNG THÁI MÀN HÌNH (STATE MACHINE)

Một màn hình Gọi API chuẩn phải có 4 Giao diện:
1. `Loading`: Vừa mở lên, Hiện Vòng Xoay (CircularProgressIndicator).
2. `Empty`: Tải xong, nhưng Danh sách Rỗng $\rightarrow$ Hiện Icon Con Mèo Báo Rỗng.
3. `Data`: Tải xong, Có Data $\rightarrow$ Hiện `ListView.builder`.
4. `Error`: Rớt mạng $\rightarrow$ Hiện Hình Ảnh Rớt Mạng + **NÚT THỬ LẠI (RETRY)**.

```dart
// Code mẫu trong Controller/State:
void loadData() async {
  setState(() => state = LoadingState());
  try {
    final data = await api.getDanhSach();
    setState(() => state = data.isEmpty ? EmptyState() : DataState(data));
  } catch (e) {
    setState(() => state = ErrorState(e.toString()));
  }
}
```

---

## 10. LỖI RACE CONDITION (CŨ ĐÈ MỚI)

Bạn bấm "Tìm Mèo", Mạng lag tải mất 5 giây.
Bạn mất kiên nhẫn, Bấm đổi sang "Tìm Chó", Mạng nhanh tải mất 1 giây.
Kết quả hiển thị: Chó hiện lên 1 giây, sau đó BỊ ĐÈ BỞI kết quả Mèo tải về muộn!

**Cách Fix: Sử dụng Đời Kế Nhiệm (Generation Guard)**
```dart
int _reqId = 0; // Số hiệu Đợt Tìm Kiếm

void search(String query) async {
  final currentReq = ++_reqId; // Tăng ID lên
  
  final result = await api.search(query);
  
  // NẾU SAU KHI TẢI XONG, CÓ ĐỨA KHÁC (ID CAO HƠN) ĐANG TÌM -> HỦY BỎ KẾT QUẢ NÀY!
  if (currentReq != _reqId) return; 
  
  setState((){ data = result; });
}
```

---

## 11. BẮT LỖI 401 VÀ LÀM MỚI TOKEN (REFRESH)

Token Đăng nhập thường có hạn (30 phút). Hết hạn Server chửi `401 Unauthorized`.
Thay vì Văng ra màn hình Đăng Nhập lập tức (UX Tệ), Hãy xin Token Mới!

1. Gọi API Lấy Danh sách $\rightarrow$ Báo `401`.
2. Ngầm gọi API `/refresh-token` để lấy Token mới.
3. Lấy thành công $\rightarrow$ Lưu Token mới vào Máy.
4. GỌI LẠI API Lấy Danh Sách ban nãy một lần nữa.
5. Nếu `/refresh-token` cũng thất bại $\rightarrow$ Lúc này mới Đá user ra Màn hình Login!

$\rightarrow$ Quy trình này cần gói gọn trong 1 cái Tầng Trung Gian (Interceptor/Repository). Đừng viết nó lặp lại ở mọi màn hình.

---

## 12. PHÂN TRANG (PAGINATION) VÀ INFINITE SCROLL

Server có 1.000.000 Công việc. Trả về 1 lần sẽ Nổ RAM.
Phải tải từng Trang (Page = 1, Limit = 20). Vuốt xuống Đáy màn hình thì Tải tiếp.

**Các Biến Cần Thiết:**
- `List<Item> items`: Cứ nối đuôi vào mảng này.
- `int currentPage = 1`: Trang hiện tại.
- `bool isLoadingMore = false`: Cờ chống Spam tải nhiều lần.
- `bool hasMore = true`: Đã hết sạch dữ liệu chưa? (Nếu server trả về < 20 item $\rightarrow$ Hết rồi).

Khi tải xong trang 2: `items.addAll(newData); currentPage++;`

---

## 13. SỰ THẬT VỀ `HTTPS` VÀ `TLS HANDSHAKE`

Vì sao phải xài `https://` thay vì `http://`?
Vì Dữ liệu bay trong không khí bằng Wifi. Ai cũng dùng công cụ (Wireshark) "Nghe trộm" được Mật khẩu của bạn.

`HTTPS` có TLS Handshake: Băm nát dữ liệu thành Mật mã trước khi bay.
*Lỗi hay gặp lúc Dev:* Chạy môi trường Local (localhost), chứng chỉ SSL bị báo Fake.
$\rightarrow$ Lỗi `CERTIFICATE_VERIFY_FAILED`.
$\rightarrow$ Lính mới thường Sửa bừa bằng hàm `badCertificateCallback` để "bỏ qua" chứng chỉ.
**TUYỆT ĐỐI KHÔNG đem dòng Code đó lên Production!** Kẻ gian sẽ đóng giả Server của bạn và trộm sạch Data khách hàng! (Tấn công MITM).

---

## 14. LỖI THƯỜNG GẶP VÀ CÁCH ĐỌC

**1. FormatException: Unexpected character `<`**
$\rightarrow$ Bạn đang dùng hàm `jsonDecode()` cho một chuỗi HTML (thường là Server bị sập, Nginx trả về trang lỗi). Thiếu bước kiểm tra `statusCode == 200`.

**2. Tiếng Việt bị lỗi Phông chữ (Dấu hỏi chéo đen)**
$\rightarrow$ Server cấu hình thiếu Header `charset=utf-8`.
$\rightarrow$ Sửa trên Flutter: Ép giải mã bằng `utf8.decode(response.bodyBytes)`.

**3. SocketException: Connection refused**
$\rightarrow$ Lỗi Tầng Transport (Không thấy mạng). Kiểm tra lại Wifi. Nếu dùng Emulator, đừng gõ URL là `localhost` hoặc `127.0.0.1` (Nó sẽ trỏ vào cái điện thoại ảo). Hãy gõ `10.0.2.2`.

---

## 15. KIẾN THỨC CẦN GHI NHỚ

- Luôn sử dụng Class `Uri` để bọc đường link (URL).
- Code API phải chia làm 3 Nhóm Bắt Lỗi rõ ràng: (1) Lỗi Rớt mạng/Timeout, (2) Lỗi Status (4xx, 5xx), (3) Lỗi Parse JSON (Data sai).
- Giải mã UTF-8 bằng `response.bodyBytes` trước khi `jsonDecode`.
- API Gọi Data khuyên xài `Repository` làm Vỏ Bọc. Phân rõ 4 trạng thái cho UI.
- Thao tác Lọc/Tìm kiếm phải có cơ chế `Race Condition` (Đời Kế Nhiệm) để tránh đè dữ liệu cũ.

---

## 16. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** Đang xài 3G yếu, tải trang mất 30 giây. Làm sao ngắt lệnh nếu sau 10s chưa xong?
*Đáp án:* Sử dụng hàm `timeout()`. Ví dụ: `client.get(uri).timeout(Duration(seconds: 10))`. Nó sẽ văng ra `TimeoutException`.

**Câu 2:** Tại sao nên tiêm `http.Client()` vào class Repository thay vì viết `http.get` trực tiếp?
*Đáp án:* 
1. Để có thể gọi `.close()` đóng đường truyền khi không xài.
2. Để Viết Test (MockClient)! Giả lập mạng Tắt mở hoặc trả về Lỗi mà KHÔNG CẦN CÓ MẠNG THẬT.

---

## 17. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Sắp xếp đúng quy trình bóc dữ liệu: Check Network $\rightarrow$ Check Status Code $\rightarrow$ Decode UTF8 $\rightarrow$ Decode JSON $\rightarrow$ Validate Model.
- **Mức 2 (Vận dụng):** Viết Hàm `fetchNotices()` gọi API. Nếu 200 trả về `List<Notice>`, nếu rớt mạng bắn lỗi "Hãy kiểm tra Wifi", nếu 500 bắn lỗi "Hệ thống bảo trì".
- **Mức 3 (Phân tích):** Thiết kế Luồng 4 Trạng Thái Màn hình. Tích hợp Widget RefreshIndicator (Kéo xuống làm mới). Xử lý sao cho lúc Refresh không bị chớp màn hình (Vẫn giữ Data cũ trên nền).
- **Mức 4 (Sáng tạo - Trọng tâm Lab 15):** Áp dụng toàn bộ kiến thức Khóa học: Xây một module Đăng nhập JWT (401 tự làm mới Token). Giao tiếp List có Load More (Cuộn xem trang 2, 3). Có Hàng chờ Request cho việc "Lưu Offline" trước khi "Push Online".

---

## 18. TỔNG KẾT KHÓA HỌC FLUTTER CƠ BẢN

**Chúc mừng bạn!** Bạn đã vượt qua 15 Bài học, làm chủ hoàn toàn:
1. Nền tảng Dart (Hàm, OOP, Collection, Bất đồng bộ).
2. Tương tác (State, Form, Bắt lỗi, Dòng chảy Dữ liệu).
3. Đồ họa (Widget, Constraints, Slivers, Lifecycle).
4. Hệ thống (Routing, Data Persistence, Networking).

Bạn đã đủ lông đủ cánh để xây dựng **App Flutter Production-ready**!
Hãy tự tin chinh phục Đồ án Cá nhân, áp dụng chuẩn Kiến trúc (Clean Code), Kiểm thử (Testing) để tiến lên bậc Senior.
**Hành trình Lập trình Ứng dụng Di động của bạn bây giờ MỚI THỰC SỰ BẮT ĐẦU!**
