---
marp: true
theme: default
paginate: true
header: 'Bài 07 – Lập trình Bất đồng bộ, Future và Record'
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

# Bài 07: Lập trình Bất đồng bộ (Asynchronous)
**Future, Stream và Cách giữ cho App luôn mượt mà**

---

## 1. THÔNG TIN BÀI HỌC

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Hiểu rõ về Hàm, Lớp và Xử lý Lỗi (Exception).

**Sản phẩm đạt được:** 
- Viết ứng dụng Tải thông tin Thời tiết và Chất lượng không khí (AQI) từ Server cùng một lúc (Chạy song song).
- Hiển thị Loading mượt mà, xử lý Lỗi mất mạng (Timeout) mà không bị Crash App.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 1)

**Bối cảnh:**
- Minh viết chức năng Tải Thời tiết. Hàm này lên mạng lấy dữ liệu, mất đúng 3 giây.
- Minh dùng tư duy "Tuần tự": Chờ lệnh Tải Thời tiết xong rồi mới chạy tiếp lệnh bên dưới.

**Thảm họa "Đứng hình":**
- Khác với lập trình Console (Terminal), App điện thoại có Giao diện (UI) liên tục vẽ ở tốc độ 60 Khung hình/giây.
- Khi Minh ra lệnh CHỜ 3 giây, toàn bộ luồng vẽ Giao diện bị "Đóng băng". 
- Nút bấm liệt, Hoạt ảnh (Animation) khựng lại. Khách hàng tưởng App bị treo và xóa App!

---

## 2. CÂU CHUYỆN MỞ ĐẦU (Phần 2)

**Giải pháp của Lập trình Bất đồng bộ:**
- Máy tính sẽ nói: "Quá trình lấy mạng này tốn thời gian. Tôi sẽ Đăng ký một *Lời Hứa* (Future). Trong lúc chờ kết quả trả về, tôi sẽ quay ra ngoài làm việc khác (Vẽ Giao diện tiếp)".
- Khi có kết quả, máy tính sẽ vòng lại xử lý tiếp. App vẫn chạy mượt mà không rớt một khung hình nào!

Bài học này sẽ trang bị cho bạn 3 vũ khí:
- **`Future`**: Một Lời hứa sẽ có Kết quả (hoặc Lỗi) trong tương lai.
- **`Stream`**: Một Ống nước tuôn ra nhiều kết quả liên tục theo thời gian.
- **`Record`**: Gói nhiều kết quả trả về cùng một lúc mà không cần tạo Class.

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Phân biệt:** Đồng bộ (Synchronous), Bất đồng bộ (Asynchronous) và Song song (Parallelism).
- **Thực hành:** Tạo, trả về và chờ một `Future<T>`.
- **Cú pháp:** Sử dụng thuần thục `async`, `await`, `try/catch`.
- **Hiệu năng:** Biết cách bắn 2 Yêu cầu Tải dữ liệu CÙNG LÚC thay vì đợi từng cái.
- **Luồng dữ liệu:** Tạo và Lắng nghe `Stream`, phân biệt Single-subscription và Broadcast.
- **Xử lý Lỗi:** Bắt lỗi Hết thời gian chờ (Timeout) và cơ chế thử lại (Retry).

---

## 4. KHÁM PHÁ: ĐỒNG BỘ vs BẤT ĐỒNG BỘ

**Đồng bộ (Synchronous): Lệnh chạy xếp hàng.**
```dart
final text = readFromMemory(); // Lấy từ RAM cực nhanh
print(text); // Phải chờ hàm trên xong thì mới in ra
```

**Bất đồng bộ (Asynchronous): Bỏ qua chờ đợi.**
```dart
final future = readFromNetwork(); // Lấy từ Mạng (Lâu)
print('Yêu cầu đã bắt đầu...'); // Lệnh in này chạy NGAY LẬP TỨC
```

*Bài toán:* Nếu in ngay thì làm sao lấy được kết quả mạng?
$\rightarrow$ Ta phải dùng công cụ **`await`** (Chờ đợi thông minh).

---

## 5. DEEP DIVE: EVENT LOOP (VÒNG LẶP SỰ KIỆN)

Dart là ngôn ngữ **Đơn Luồng (Single-Thread)**. Nó chỉ có 1 công nhân làm việc. Nhưng công nhân này cực kỳ thông minh nhờ có **Event Loop**.

Event Loop liên tục kiểm tra 2 hàng đợi:
1. **Microtask Queue (Ưu tiên Cao):** Xử lý kết quả của Future.
2. **Event Queue (Ưu tiên Thấp hơn):** Vẽ UI, nhận cái Chạm tay của người dùng.

> Khi bạn ra lệnh `await`, người công nhân không đứng im. Anh ta tạm cất lệnh đó vào kho, quay ra vẽ UI (Event Queue). Bao giờ Mạng tải xong, anh ta nhét kết quả vào Microtask Queue để xử lý tiếp! Đó là lý do App không bị đơ!

---

## 6. LỜI HỨA TRONG TƯƠNG LAI: `Future<T>`

`Future<T>` là một Chiếc Hộp Rỗng.
Nó hứa rằng: *Trong tương lai, tôi sẽ nhét vào hộp một món đồ kiểu T, hoặc tôi sẽ ném vào đó một Lỗi (Exception).*

```dart
Future<String> fetchMessage() {
  // Trả về một Future giả lập: Sẽ hoàn thành sau 3 giây
  return Future<String>.delayed(
    const Duration(seconds: 3),
    () => 'Xin chào Flutter',
  );
}
```
*Lưu ý:* Khi gọi hàm này, nó trả về **Chiếc hộp rỗng** (Future), CHỨ KHÔNG PHẢI trả về chữ "Xin chào Flutter"!

---

## 7. CÚ PHÁP `async` VÀ `await`

Để "Mở hộp" lấy dữ liệu bên trong, ta dùng `await`. Để dùng được `await`, hàm phải được dán nhãn `async`.

```dart
// Thêm chữ async vào trước khối lệnh
Future<void> main() async {
  print('1. Bắt đầu tải');
  
  // Dùng chữ await để chờ cái hộp Future mở ra
  final message = await fetchMessage(); 
  
  print('2. Lấy được chữ: $message');
}
```

*Quy tắc Vàng:* 
1. `await` bắt buộc phải nằm trong hàm `async`.
2. Hàm `async` LUÔN LUÔN phải trả về kiểu `Future`. Cấm dùng `void` (trừ khi viết nút bấm UI).

---

## 8. XỬ LÝ LỖI (TRY / CATCH) VỚI BẤT ĐỒNG BỘ

Nếu lên mạng mà Rớt Wifi thì sao? Future sẽ nhả ra Lỗi!

```dart
Future<String> loadData() async {
  try {
    return await fetchMessage(); // Nếu có mạng, trả về Bình thường
  } catch (error) {
    // Nếu rớt mạng, luồng sẽ bay thẳng vào đây!
    return 'Lỗi mạng: $error';
  } finally {
    // Luôn luôn chạy vào đây cuối cùng (Dùng để Tắt vòng xoay Loading)
    print('Hoàn thành quá trình tải');
  }
}
```

*Tuyệt chiêu:* `try-catch` với `await` đọc y hệt như code Đồng bộ, cực kỳ dễ hiểu. Đừng dùng cú pháp cũ `.then().catchError()`.

---

## 9. TỐI ƯU HIỆU NĂNG: TUẦN TỰ vs SONG SONG

**Code Chậm (Tuần tự): Mất 4 giây!**
```dart
// Lấy Thời tiết mất 2s
final weather = await fetchWeather('Hà Nội'); 
// Chờ thời tiết xong, mới đi lấy AQI mất 2s
final aqi = await fetchAirQuality('Hà Nội'); 
```

**Code Nhanh (Song song): Mất 2 giây!**
```dart
final weatherFuture = fetchWeather('Hà Nội'); // Phóng yêu cầu 1 (Không await)
final aqiFuture = fetchAirQuality('Hà Nội');  // Phóng yêu cầu 2 ngay lập tức

// Cùng lúc Chờ cả 2 hộp quà mở ra
final weather = await weatherFuture;
final aqi = await aqiFuture;
```

---

## 10. `Future.wait`: CHỜ MỘT LƯỚT NHIỀU FUTURE

Khi có một Mảng danh sách các việc cần làm Song song:

```dart
// Đẩy cả nùi Future vào Future.wait
final results = await Future.wait([
  fetchWeather('Hà Nội'),
  fetchWeather('Đà Nẵng'),
  fetchWeather('Sài Gòn'),
]);

print(results[0]); // Thời tiết Hà Nội
print(results[1]); // Thời tiết Đà Nẵng
```

*Lưu ý:* Nếu 1 cái bị Rớt mạng, `Future.wait` sẽ lập tức văng Lỗi toàn tập!

---

## 11. TIMEOUT VÀ THỬ LẠI (RETRY)

**Ép Giới hạn thời gian (Timeout):**
Server lỗi treo mạng, không lẽ App cứ Loading cả đời?
```dart
final reading = await fetchWeather('Hà Nội')
    .timeout(const Duration(seconds: 5)); // 5 giây không xong là văng lỗi TimeoutException!
```

**Tự động thử lại (Retry) bằng Vòng lặp:**
```dart
for (var i = 1; i <= 3; i++) {
  try {
    return await fetchWeather('Hà Nội');
  } catch (e) {
    if (i == 3) throw e; // Lần 3 mà thất bại thì Lỗi thật sự
    await Future.delayed(const Duration(seconds: 1)); // Nghỉ 1s rồi gọi lại
  }
}
```

---

## 12. RACE CONDITION VÀ LỖI LẬP TRÌNH SONG SONG

**Hiện tượng (Latest wins):**
Người dùng gõ chữ "Hà", App bắn yêu cầu 1 (Mạng lag mất 5s).
Người dùng gõ tiếp chữ "Hà Nội", App bắn yêu cầu 2 (Mạng nhanh mất 1s).
$\rightarrow$ Yêu cầu 2 hiện ra giao diện "Hà Nội". 4 giây sau, Yêu cầu 1 hoàn thành và Ghi đè giao diện lại thành "Hà", dù người dùng đã gõ xong!

**Giải pháp (Generation Token):**
```dart
int _requestId = 0;
Future<void> search(String query) async {
  final id = ++_requestId; // Tạo Mã vé
  final result = await repository.search(query);
  if (id != _requestId) return; // Nếu Mã vé hiện tại đã bị đứa khác tăng lên -> Vứt kết quả cũ!
  // Đưa result ra UI
}
```

---

## 13. STREAM: ỐNG NƯỚC SỰ KIỆN

`Future` chỉ nhả kết quả 1 LẦN. Nếu bạn cần kết quả TUÔN RA LIÊN TỤC (Tọa độ GPS, Giá cổ phiếu, Đồng hồ đếm ngược), hãy xài **`Stream<T>`**.

```dart
// Dùng async* (Có dấu sao) để đẻ ra Stream
Stream<int> counter() async* {
  for (var i = 1; i <= 3; i++) {
    await Future.delayed(const Duration(seconds: 1));
    yield i; // yield là nhả 1 món đồ vào Ống nước
  }
}

// Bên nhận: Dùng hàm .listen để hứng nước
counter().listen(
  (value) => print('Nhận được số: $value'),
  onDone: () => print('Hết nước!'),
);
```

---

## 14. BROADCAST STREAM (ĐÀI PHÁT THANH)

- **Single-subscription Stream:** Chỉ cho phép 1 người Nghe. Người thứ 2 nhảy vào Nghe sẽ văng Lỗi (Ví dụ: File download, Luồng mạng).
- **Broadcast Stream:** Cho phép hàng nghìn người cùng Nghe (Giống đài Radio). Ai bật Radio lên lúc nào thì nghe bài hát từ lúc đó (Không được nghe lại bài cũ).

```dart
// Tạo Bộ phát thanh
final controller = StreamController<String>.broadcast();

// Ném dữ liệu vào Đài
controller.add('Bản tin 6h'); 
```
*Lưu ý:* Dùng `StreamController` xong BẮT BUỘC phải gọi `controller.close()` (Trong hàm `dispose` của UI), nếu không sẽ bị Rò rỉ bộ nhớ (Memory Leak)!

---

## 15. RECORD: GÓI QUÀ NHIỀU NGĂN (Tính năng mới Dart 3)

Làm sao trả về 2 kết quả (Nhiệt độ và Độ ẩm) trong 1 hàm mà KHÔNG CẦN phải tạo Class `Weather` lỉnh kỉnh? $\rightarrow$ Dùng **Record**.

```dart
// Đóng gói bằng Record có Tên (Cặp ngoặc tròn + ngoặc nhọn)
({double temp, int aqi}) fetchDashboard() {
  return (temp: 36.5, aqi: 120); 
}

void main() {
  final dashboard = fetchDashboard();
  print(dashboard.temp); // 36.5
  
  // Destructuring (Phá hộp): Lấy 2 biến ra xài ngay!
  final (:temp, :aqi) = fetchDashboard();
  print('Nóng $temp độ, chỉ số $aqi');
}
```

---

## 16. LỖI THƯỜNG GẶP VÀ CÁCH ĐỌC

**1. Quên `await`**
```text
Future<String> is not a subtype of String
```
$\rightarrow$ Lỗi Quốc Dân! Bạn đem in cái Chiếc hộp Future ra mà chưa chịu mở hộp (`await`).

**2. Lỗi Nghe 2 lần**
```text
Bad state: Stream has already been listened to.
```
$\rightarrow$ Stream mặc định chỉ được 1 người nghe. Muốn nhiều người nghe, phải đổi nó thành `.broadcast()`.

**3. Test bị treo**
$\rightarrow$ Quên gọi `controller.close()` hoặc có `Future.delayed` dài dằng dặc.

---

## 17. KIẾN THỨC CẦN GHI NHỚ

- **Event Loop** đảm bảo Flutter luôn mượt mà. Đừng bao giờ viết Vòng lặp For tính toán siêu nặng ở Main Thread.
- **`Future`**: Một Lời hứa (1 kết quả).
- **`Stream`**: Một Ống nước (Nhiều kết quả tuôn ra).
- Luôn luôn nhớ bọc **`try/catch`** quanh lệnh `await` để bắt lỗi rớt mạng.
- Gửi nhiều Yêu cầu Mạng cùng lúc rồi `await` tập thể sẽ giúp App tải nhanh gấp nhiều lần.
- Cẩn thận với **Race Condition** (Người gõ sau lại nhận kết quả trước). Dùng Generation Token để chống lại nó.
- **Record** rất tiện để gom nhanh 2-3 dữ liệu trả về mà không cần xây Class.

---

## 18. CÂU HỎI TỰ KIỂM TRA

**Câu 1:** `await` có làm đứng (Block) luồng vẽ Giao diện (Event Loop) không?
*Đáp án:* Không. `await` chỉ tạm dừng hàm `async` đó. Nó trả quyền điều khiển về cho Hệ điều hành để vẽ giao diện tiếp.

**Câu 2:** Tại sao `try/catch` không bắt được lỗi nếu KHÔNG có chữ `await`?
*Đáp án:* Vì nếu không có `await`, lệnh `try` sẽ chạy cái vèo qua và coi như Tốt đẹp. Lỗi rớt mạng 3 giây sau mới văng ra thì khối `catch` đã đóng cửa từ lâu rồi!

**Câu 3:** Khởi động 2 Future độc lập tuần tự (Cái này xong tới cái kia) khác Khởi động song song chỗ nào?
*Đáp án:* Tuần tự tốn Thời gian = Tổng 2 cái. Song song tốn Thời gian = Bằng cái nào chậm nhất.

---

## 19. BÀI TẬP BỐN MỨC ĐỘ

- **Mức 1 (Nhận biết):** Nhìn các đoạn code có `async`, `Future` và dự đoán thứ tự câu lệnh nào in ra trước, câu lệnh nào in ra sau.
- **Mức 2 (Vận dụng):** Viết hàm tải Thời tiết (Mất 2s), tải Chất lượng Không khí (Mất 3s). Cho chúng chạy Song song, Bọc Timeout 2.5 giây và Trả về 1 `Record`.
- **Mức 3 (Phân tích):** Phân tích hàm tìm kiếm Search. Tại sao khi gõ quá nhanh, màn hình lại giật chớp các kết quả cũ? Sửa lỗi bằng kỹ thuật Generation Token.
- **Mức 4 (Sáng tạo - Trọng tâm Lab 07):** Xây dựng Cỗ máy tải Thời tiết hoàn chỉnh có Tự động Retry 3 lần khi rớt mạng. Lắng nghe `Stream` từ Cảm biến nhiệt độ, in ra màn hình liên tục và tự động hủy (Cancel) khi Màn hình bị Đóng.

---

## 20. KẾT NỐI VỚI BÀI TIẾP THEO

- Toàn bộ Nền tảng Ngôn ngữ Dart: Từ Biến, Hàm, OOP, List đến Bất đồng bộ... bạn đã NẮM TRỌN trong tay!
- Bạn đã có một Bộ xử lý Logic (Model + Controller) cực kỳ hoàn hảo.
- **Vấn đề Duy nhất lúc này:** Mọi thứ chỉ mới in ra màn hình Console (Cửa sổ dòng lệnh Terminal đen ngòm).
- Làm sao đem kho tàng Logic tuyệt đẹp này TRÌNH BÀY lên Màn hình Điện thoại (Android/iOS) bóng bẩy?

$\rightarrow$ Chào mừng bạn chính thức bước chân vào Thế giới của **FLUTTER** ở Bài 08: **Cây Widget, RenderObject và Cuộc Cách Mạng Kiến Trúc Tốc Độ Cao!**
