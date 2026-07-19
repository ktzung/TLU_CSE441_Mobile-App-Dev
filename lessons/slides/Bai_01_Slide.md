---
marp: true
theme: default
paginate: true
header: 'Bài 01 – Giới thiệu về Flutter'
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

# Bài 01: Giới thiệu về Flutter
**Kiến trúc, Widget Tree và Hành trình từ Code đến Điểm ảnh**

---

## 1. THÔNG TIN BÀI HỌC (1)

**Thời lượng:** 
- 120 phút lý thuyết
- 180 phút lab
- Khoảng 3 giờ tự học

**Điều kiện Tiên quyết:** 
- Không yêu cầu kiến thức lập trình (dành cho người mới).
- Chỉ cần biết cách tạo thư mục và cài đặt phần mềm trên máy tính.

---

## 1. THÔNG TIN BÀI HỌC (2)

**Công cụ sử dụng:** 
- Flutter SDK 3.44.x
- Dart SDK 3.12.x
- Visual Studio Code
- Trình duyệt Chrome
- Android Studio / Android Emulator

**Sản phẩm đạt được:** 
- Ứng dụng “Xin chào Flutter” có lời chào, biểu tượng và một nút đổi thông điệp.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (1)

**Bối cảnh:**
- **An** thường xuyên quên hạn nộp bài tập.
- **Bình** muốn biết tháng này mình đã chi tiêu bao nhiêu tiền.
- **Chi** lại phải mở tới ba ứng dụng khác nhau chỉ để xem lịch học, ghi chú và thông báo của khoa.

Ba bạn quyết định phác thảo một sản phẩm mang tên:
**"Student Life Companion – Trợ lý đời sống sinh viên"**. 

Trên giấy, màn hình đầu tiên có:
1. Một lời chào
2. Một biểu tượng (icon)
3. Nút “Bắt đầu”.

---

## 2. CÂU CHUYỆN MỞ ĐẦU (2)

Nhưng bản vẽ trên giấy thì không thể bấm được! Nhóm đặt ra 3 câu hỏi lớn:

1. Làm sao biến bản vẽ tĩnh này thành một giao diện **chạy được trên điện thoại**?
2. Nếu Khoa yêu cầu có cả bản cho **Android và Web**, nhóm có phải viết lại code hai lần không?
3. Khi sửa một dòng chữ, có phải **đóng ứng dụng, build và cài lại từ đầu** (rất mất thời gian) không?

$\rightarrow$ *Cuối bài học này, bạn sẽ giúp nhóm giải quyết cả 3 bài toán trên!*

---

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Nhận biết:** Gọi đúng tên Flutter SDK, Dart SDK, framework, engine, widget, hot reload và hot restart.
- **Giải thích:** Mô tả bằng lời vì sao một codebase Flutter có thể phục vụ nhiều nền tảng và giới hạn của nó.
- **Áp dụng:** Dùng CLI tạo dự án, kiểm tra thiết bị, chạy ứng dụng và thay đổi giao diện.
- **Phân tích:** Đọc cây widget nhỏ và mô tả thứ tự khởi chạy: `main → runApp → build`.
- **Tạo sản phẩm:** Hoàn thiện màn hình chào cá nhân hóa và chứng minh nút hoạt động.

---

## 4. BẢN ĐỒ KIẾN THỨC

```text
Nhu cầu tạo ứng dụng
  │
  ├── Chọn cách phát triển: native / cross-platform / web
  │
  └── Flutter SDK
       ├── Dart SDK: hiểu và chạy mã Dart
       ├── Framework: widget và API lập trình
       ├── Engine: render, text, graphics, runtime
       └── Công cụ: flutter create/run/analyze/test
              │
              └── main() → runApp() → widget tree → layout/paint → màn hình
```

*Nền tảng cốt lõi của bài này là khái niệm **Widget Tree** và luồng khởi chạy.*

---

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ (1)

Hãy quan sát chương trình Dart cơ bản sau:

```dart
void main() {
  print('Xin chào sinh viên!');
}
```

**Thực trạng:**
Chương trình này in được chữ trong cửa sổ lệnh (Terminal) nhưng nó **KHÔNG** tạo ra bất kỳ màn hình ứng dụng nào trên điện thoại. 

Vấn đề không nằm ở nội dung lời chào, mà là nó **thiếu cầu nối** từ chương trình Dart sang hệ thống giao diện Flutter.

---

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ (2)

Để vẽ được giao diện, chúng ta phải trả lời các câu hỏi:

- Ai tạo ra cửa sổ hoặc vùng hiển thị?
- Thành phần nào cho Flutter biết phần tử "Gốc" (Widget gốc) là gì?
- Thanh tiêu đề (AppBar) và vùng nội dung do ai sắp xếp?
- Tại sao một dòng `print` không thể tự biến thành chữ trên màn hình điện thoại?

> **Giải thích:** `print` chỉ gửi dữ liệu ra console để lập trình viên đọc. Giao diện thực tế cần một **Cây mô tả (Tree)** quy định: thằng nào chứa thằng nào, kích thước bao nhiêu. Đó là lý do ta cần `Widget` và `runApp`.

---

## 6. KHÁM PHÁ KIẾN THỨC MỚI
### 6.1. Ứng dụng Native, Cross-platform và Web (Phần 1)

**Ứng dụng Native (Bản địa):**
- Dùng công nghệ đặc trưng của nền tảng (Ví dụ: Kotlin cho Android, Swift cho iOS).
- *Ưu điểm:* Quyền tiếp cận sâu và sớm nhất đến tính năng phần cứng, hiệu năng tối đa.
- *Nhược điểm:* Tốn kém chi phí, cần nhiều codebase và nhiều đội ngũ lập trình khác nhau.

**Ứng dụng Cross-platform (Đa nền tảng):**
- Dùng một phần mã chung để phục vụ nhiều nền tảng (Flutter thuộc nhóm này).
- *Lợi ích:* Viết 1 lần, chạy nhiều nơi. Tốc độ phát triển cực nhanh, chia sẻ UI/Logic.
- *Lưu ý:* "Một codebase" không có nghĩa là hệt nhau 100%. Camera, quyền hệ thống vẫn cần mã riêng.

---

### 6.1. Ứng dụng Native, Cross-platform và Web (Phần 2)

**Ứng dụng Web:**
- Chạy trong trình duyệt và phân phối qua URL (link web).
- Flutter có thể build ra Web, nhưng website thiên về đọc nội dung văn bản dài, SEO trên Google thì đôi khi dùng Web truyền thống (HTML/JS) lại tốt hơn.

<br>

> **Kiểm tra nhanh:** Nếu ứng dụng dùng chuẩn Bluetooth cực mới chỉ có SDK native thử nghiệm, ta có nên hứa với sếp là "Dùng Flutter xài chung 100% mã" không?
> $\rightarrow$ **Không.** Cần khảo sát xem có Plugin chưa, hoặc phải viết phần tích hợp riêng (Platform Channel).

---

### 6.2. SDK, Framework, và Kiến trúc Engine (Phần 1)

Hãy hình dung quá trình làm App như một Xưởng làm mô hình đồ chơi:

1. **SDK (Software Development Kit):** 
   - Là toàn bộ cơ sở hạ tầng của xưởng.
   - Bao gồm: dụng cụ (`flutter CLI`), vật liệu, hướng dẫn và máy kiểm tra mã lỗi.
2. **Framework (Mã Dart):** 
   - Là bộ khung, quy tắc lắp ráp mà chúng ta tương tác trực tiếp hàng ngày.
   - Chứa thư viện như: Material (giao diện Google), Cupertino (giao diện Apple), Animation, hệ thống Widget.

---

### 6.2. SDK, Framework, và Kiến trúc Engine (Phần 2)

3. **Engine (Mã C/C++):**
   - Động cơ vật lý nằm sâu dưới cùng. Đảm nhận việc nói chuyện với Hệ điều hành và Phần cứng thiết bị.

<div class="highlight">

**Sự khác biệt cốt lõi (Under-the-hood):**
Khác với React Native phải dùng "Cầu nối" (Bridge) để dịch mã sang giao diện có sẵn của HĐH. 
**Flutter KHÔNG dùng giao diện của Hệ điều hành!** 
Nó tự dùng Engine đồ họa (Skia / Impeller) để vẽ ra từng pixel trực tiếp lên màn hình, giống cách các Game (Unity/Unreal) vẽ nhân vật. Nhờ vậy nó mượt mà và không có độ trễ.
</div>

---

### 6.2. Luồng Render Pipeline cơ bản

Làm thế nào để code biến thành hình ảnh?
1. **Dart Framework** nhận sự kiện người dùng và tính toán ra cây giao diện (Widget Tree).
2. Framework biến cây Widget thành cây Render (Render Tree) và gửi lệnh vẽ xuống Engine.
3. **Engine (Skia/Impeller)** tiếp nhận, gọi các hàm đồ họa cấp thấp của HĐH (OpenGL / Metal / Vulkan) để **rasterize** (tô màu) thành các điểm ảnh (pixels) hiển thị trên màn hình vật lý.

---

### 6.3. Widget là gì? (Phần 1)

**Widget là một mô tả bất biến (immutable) về một phần giao diện.**
- Nó có thể mô tả: một dòng chữ, khoảng trống, cách bố trí, hoặc toàn bộ màn hình.
- Widget **không nhất thiết** phải là thứ nhìn thấy được bằng mắt. (Ví dụ: `Padding` không có hình thù, nó chỉ tạo khoảng cách bao quanh một widget khác).

> **So sánh:** Hãy nghĩ Widget giống như "Bản thiết kế" xếp phòng học: “Đặt bàn ở giữa, ghế bên trái”. Bản thiết kế không phải là cái bàn bằng gỗ thật. Framework sẽ đọc bản mô tả này để thi công ra giao diện.

---

### 6.3. Widget là gì? (Phần 2)

Ví dụ đoạn mã tối giản:

```dart
const Center(
  child: Text('Xin chào!'),
)
```

Ở đây `Center` chứa `Text`. Mối quan hệ chứa đựng (Parent-Child) tạo thành **Cây (Tree)**:

```text
Center
└── Text('Xin chào!')
```
*Nếu bạn vứt bỏ `Center`, chữ vẫn tồn tại nhưng nó sẽ bị dạt ra rìa màn hình (vị trí do lớp vỏ bên ngoài cùng quyết định).*

---

### 6.4. Hàm `main()` và `runApp()`

- `main()` là điểm khởi đầu của mọi chương trình Dart. Hệ thống luôn tìm hàm này trước tiên.
- `runApp()` là hàm đặc biệt của Flutter, dùng để gắn một Widget làm **Gốc của Cây**.

```dart
void main() {
  runApp(const StudentGreetingApp());
}
```

- `StudentGreetingApp()` sinh ra một bản thiết kế.
- `const` đánh dấu bản thiết kế này là tĩnh (không bao giờ đổi trong quá trình chạy), giúp tiết kiệm RAM (Sẽ học kỹ ở Bài 02).

---

### 6.4. Thứ tự khởi chạy khái quát

Bạn không bao giờ tự mình gọi hàm vẽ. Hệ thống làm điều đó theo thứ tự:

1. Hệ điều hành / Tooling khởi chạy chương trình.
2. Dart tìm và gọi hàm `main()`.
3. Hàm `main()` gọi hàm `runApp()` kèm theo widget gốc.
4. Framework **yêu cầu** widget đó xây dựng mô tả thông qua hàm `build()`.
5. Cây Widget được tạo ra, tính toán vị trí (layout), tô màu (paint) và xuất ra màn hình (render).

*Lưu ý:* Framework có quyền gọi lại hàm `build()` bất cứ khi nào nó thấy cần thiết (khi xoay màn hình, khi dữ liệu đổi).

---

### 6.5. `MaterialApp` và `Scaffold` (Phần 1)

Đây là bộ đôi quen thuộc nhất tạo nên dáng dấp của một ứng dụng di động chuẩn.

- **`MaterialApp`:** Nằm ngoài cùng. Cấu hình phần "Toàn cục": Chứa bộ màu Theme, tiêu đề tab đa nhiệm, quản lý điều hướng, và các thư viện Material.
- **`Scaffold`:** Có nghĩa là "Giàn giáo". Nó tạo ra bộ khung cho **1 màn hình**, chia màn hình ra các vùng tiêu chuẩn như: `appBar` (thanh trên), `body` (nội dung giữa), `floatingActionButton` (nút tròn nổi ở góc).

---

### 6.5. `MaterialApp` và `Scaffold` (Phần 2)

Cấu trúc Cây kinh điển:
```text
MaterialApp
└── Scaffold
    ├── appBar: AppBar
    └── body: Center
        └── Text
```

*Không bắt buộc mọi dự án đều dùng Material, bạn có thể dùng `CupertinoApp` (phong cách iOS). Tuy nhiên, khóa học này chọn Material 3 làm chuẩn thống nhất để dễ học.*

---

### 6.6. Hot reload, Hot restart và Cơ chế biên dịch (Phần 1)

Đây là 2 tính năng làm nên tên tuổi của Flutter, giúp tiết kiệm hàng trăm giờ code.

- **Hot reload (Tải lại nóng - Nhanh):** 
  - Nạp thẳng phần code thay đổi vào chương trình đang chạy. 
  - **Giữ nguyên trạng thái (State).** (Ví dụ bạn đang nhập dở Form, bấm Hot Reload, giao diện đổi màu nhưng chữ bạn nhập vẫn còn nguyên).
- **Hot restart (Khởi động lại nóng - Chậm hơn chút):** 
  - Chạy lại ứng dụng từ hàm `main()`. 
  - **Mất sạch trạng thái.** Dùng khi đổi logic lớn mà Hot reload bị lỗi.

---

### 6.6. Deep Dive: Tại sao Hot Reload lại nhanh? (JIT vs AOT)

Sức mạnh của Dart nằm ở việc nó có tới 2 trình biên dịch:

1. **JIT (Just-In-Time):** Dùng khi đang code (Debug). Nó biên dịch "Vừa kịp lúc" và tiêm trực tiếp (inject) mã nguồn mới vào máy ảo Dart VM đang chạy. Tạo ra phép màu Hot Reload (Mất < 1 giây).
2. **AOT (Ahead-Of-Time):** Dùng khi xuất xưởng ra App thật (Release). Nó dịch 100% mã Dart sang **Mã máy nguyên thủy (Native ARM)**. Lúc này App không còn Hot Reload, không còn Dart VM, đổi lại App chạy mượt 120 FPS.

---

### 6.7. Giải phẫu thư mục dự án (Project Anatomy)

Khi bạn gõ lệnh `flutter create my_app`, hàng loạt file sinh ra. Bạn cần nắm rõ 3 nơi quan trọng nhất:

1. **`lib/`**: Khu vực làm việc chính. Chứa toàn bộ file mã nguồn `.dart`. Mọi thứ bắt đầu từ `lib/main.dart`.
2. **`pubspec.yaml`**: Trái tim của cấu hình. Chứa tên app, version, khai báo thư mục Hình ảnh, Font chữ. Đặc biệt dùng để khai báo **dependencies** (Tải thư viện trên mạng về).
3. **`android/`, `ios/`, `web/`**: Các thư mục Native. Engine sẽ bọc mã của bạn vào đây khi xuất xưởng. Ít khi phải đụng vào, trừ khi cần xin quyền (Camera, Wifi).

---

## 7. CÚ PHÁP VÀ NGUYÊN LÝ (Phần 1 - Mã nguồn)

```dart
import 'package:flutter/material.dart'; // 1. Nạp thư viện

void main() { // 2. Điểm bắt đầu
  runApp(const StudentGreetingApp());
}

class StudentGreetingApp extends StatelessWidget { // 3. Tạo class
  const StudentGreetingApp({super.key});

  @override
  Widget build(BuildContext context) { // 4. Hàm vẽ giao diện
    return MaterialApp( // 5. Cấu hình App
      debugShowCheckedModeBanner: false, // Tắt chữ DEBUG góc phải
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
// ... tiếp tục ở slide sau
```

---

## 7. CÚ PHÁP VÀ NGUYÊN LÝ (Phần 2 - Mã nguồn)

```dart
// ... tiếp tục từ slide trước
      home: Scaffold( // 6. Tạo 1 màn hình
        appBar: AppBar(title: const Text('Trợ lý sinh viên')),
        body: const Center(
          child: Text('Xin chào Flutter!'), // 7. Nội dung chính
        ),
      ),
    );
  }
}
```

---

## 7. CÚ PHÁP VÀ NGUYÊN LÝ (Phần 3 - Phân tích)

- `import`: Kéo thư viện giao diện Material của Google vào. Nếu thiếu, từ khóa `MaterialApp`, `Scaffold` sẽ bị bôi đỏ lỗi.
- `extends StatelessWidget`: Kế thừa một Widget dạng "Tĩnh", không có dữ liệu nào tự đổi bên trong nó.
- `build(BuildContext context)`: Hàm bắt buộc phải có, trả về Bản mô tả UI.
- `ThemeData(colorScheme...)`: Tự động sinh ra hàng chục dải màu đậm nhạt khác nhau chỉ từ 1 màu gốc (seedColor). Rất tiện lợi!

---

## 8. VÍ DỤ THỰC TẾ CÓ HƯỚNG DẪN (Phần 1 - Khung tối thiểu)

**Bước 1: Khởi tạo tối giản**
Xóa hết code mặc định, viết lại `main()`, `runApp()`, và `MaterialApp()`.
Chạy thử trên Chrome hoặc Máy ảo. Kết quả: Một màn hình đen/trắng trống trơn.

> *Câu hỏi:* Điều gì xảy ra nếu bỏ hàm `runApp`?
> *Trả lời:* Dart vẫn chạy, nhưng không có cây Flutter nào được gắn vào hệ thống. Màn hình điện thoại hoàn toàn không hiện app của bạn.

---

## 8. VÍ DỤ THỰC TẾ CÓ HƯỚNG DẪN (Phần 2 - Khung màn hình)

**Bước 2: Gắn Giàn giáo (Scaffold)**
Nhét `Scaffold` vào thuộc tính `home` của `MaterialApp`.
Thêm `appBar` và `body` bọc `Center`. 
Nhấn **Hot Reload (Ctrl+S)**.
$\rightarrow$ Lập tức thấy thanh tiêu đề hiện ra ở trên, và vùng trắng nằm ở giữa.

> *Câu hỏi:* Điều gì xảy ra nếu không xài `MaterialApp` mà trả về luôn `Scaffold`?
> *Trả lời:* Báo lỗi đỏ màn hình! `Scaffold` cần một số cài đặt ngầm (như Hướng văn bản trái-phải, Bảng màu) mà chỉ có `MaterialApp` mới cấp được.

---

## 8. VÍ DỤ THỰC TẾ CÓ HƯỚNG DẪN (Phần 3, 4, 5)

- **Bước 3 - Nội dung:** Thay lời chào mặc định bằng Tên của bạn. Thay vì 1 chữ Text, hãy dùng `Column` để xếp dọc 1 Chữ và 1 Biểu tượng `Icon(Icons.school)`.
- **Bước 4 - Tương tác (Hé lộ):** Để nút bấm hoạt động và đổi chữ, ta sẽ cần đổi chữ `StatelessWidget` thành `StatefulWidget`, và dùng lệnh `setState()`. Phần này sẽ có hướng dẫn step-by-step trong Lab 01.
- **Bước 5 - Hoàn thiện:** Tập thói quen dùng công cụ **Format Document (Shift+Alt+F)**. Chạy kiểm tra thu nhỏ, phóng to cửa sổ Chrome xem giao diện có bị vỡ không.

---

## 9. PHÂN TÍCH MÃ NGUỒN VÀ LUỒNG DỮ LIỆU

```text
main
 └─ runApp(StudentGreetingApp)
     └─ Framework gọi build(context)
         └─ MaterialApp
             └─ Scaffold
                 ├─ AppBar → Text
                 └─ Center → Text
```

Dữ liệu di chuyển thế nào?
Dòng chữ "Xin chào Flutter" viết trong file dart $\rightarrow$ chui vào tham số của class `Text` $\rightarrow$ tạo ra mô tả giao diện $\rightarrow$ Framework sinh ra **Render Object** $\rightarrow$ Vẽ thành vô số các **Pixel** trên màn hình.

---

## 10. SO SÁNH VÀ LỰA CHỌN

| Tiêu chí | Ưu điểm | Hạn chế | Dùng khi nào |
|---|---|---|---|
| **StatelessWidget** | Tĩnh, rất nhẹ RAM, chạy nhanh. Dễ code. | Không tự cập nhật khi dữ liệu đổi. | UI hiện chữ tĩnh, không có tương tác phức tạp. |
| **StatefulWidget** | Phản hồi tương tác (Đổi màu, số đếm). | Nặng hơn, cần quản lý vòng đời phức tạp. | Bấm nút Like, Nhập Form, Đồng hồ đếm giờ. |
| **Hot reload** | Siêu nhanh (<1s), giữ nguyên dữ liệu đang test. | Cập nhật file assets tĩnh, chỉnh native đôi khi không ăn. | Chỉnh sửa giao diện UI hằng ngày. |
| **Hot restart** | Dọn sạch rác, chạy lại từ đầu. | Bị reset hết dữ liệu đang nhập (như điền form). | Khi thêm biến tĩnh toàn cục, code bị kẹt. |

---

## 11. LỖI THƯỜNG GẶP (Phần 1)

### Lỗi 1: Không tìm thấy lệnh Flutter
```text
flutter : The term 'flutter' is not recognized as the name of a cmdlet...
```
**Nguyên nhân:** Máy tính không biết chữ "flutter" là lệnh gì.
**Khắc phục:** Do bạn chưa khai báo biến môi trường **PATH** tới thư mục `flutter/bin`. Sau khi chỉnh PATH ở Windows, BẮT BUỘC phải đóng hẳn VS Code mở lại thì nó mới nhận diện.

---

## 11. LỖI THƯỜNG GẶP (Phần 2)

### Lỗi 2: Không tìm thấy thiết bị chạy (No Devices)
```text
No supported devices connected.
```
**Khắc phục:** 
- Kiểm tra góc dưới cùng bên phải VS Code xem đã chọn Device chưa.
- Mở Chrome (Flutter hỗ trợ Web), hoặc bật Android Emulator lên trước. Mẹo: Trực tiếp chạy `flutter devices` ở Terminal để dò.

---

## 11. LỖI THƯỜNG GẶP (Phần 3)

### Lỗi 3: Thiếu Import (Chữ bị gạch dưới màu đỏ)
```text
Undefined class 'MaterialApp'.
```
**Khắc phục:** Bạn đã xóa mất dòng trên cùng. Đặt trỏ chuột vào chữ bị lỗi, bấm tổ hợp **Ctrl + Dấu chấm** (Quick Fix), chọn dòng "Import package:flutter/material.dart".

---

## 11. LỖI THƯỜNG GẶP (Phần 4)

### Lỗi 4: Sai dấu ngoặc / Dấu phẩy
Đặc sản của Flutter là "Dấu ngoặc bọc dấu ngoặc". 
**Khắc phục:** 
- Tuyệt đối không xóa bằng tay mù quáng.
- Hãy dùng dấu phẩy `,` ở cuối mỗi ngoặc đóng `)`, sau đó bấm **Format Document** (Shift+Alt+F) để code tự động thụt lề chuẩn, bạn sẽ nhìn rõ cấu trúc cha-con.

---

## 11. LỖI THƯỜNG GẶP (Phần 5)

### Lỗi 5: Sửa biến nhưng giao diện KHÔNG ĐỔI
- *Tình huống:* Bấm nút, bạn có viết lệnh `counter++` để tăng số lên, nhưng màn hình vẫn báo số cũ.
- *Nguyên nhân:* App thay đổi dữ liệu trong RAM, nhưng không ai báo cho Framework biết để **vẽ lại màn hình**.
- *Khắc phục:* Phải nhét lệnh `counter++` vào bên trong hàm `setState(() { ... })`. (Chi tiết ở các bài sau).

---

## 12. KIẾN THỨC CẦN GHI NHỚ (Tóm lược Bài)

1. Flutter là framework Đa nền tảng dùng ngôn ngữ **Dart**.
2. **SDK** là bộ công cụ, **Framework** là thư viện API, **Engine** lo việc đồ họa.
3. Luồng chạy: **`main()` $\rightarrow$ `runApp()` $\rightarrow$ Framework tự gọi `build()`**.
4. **Widget** là bản vẽ thiết kế (bất biến). Quan hệ cha con tạo thành **Cây (Tree)**.
5. **Hot reload** giữ lại State (Siêu nhanh), **Hot restart** xóa State chạy lại từ đầu.

---

## 13. CÂU HỎI TỰ KIỂM TRA (Phần 1)

**Câu 1: Đúng/Sai?** Lập trình bằng Flutter đồng nghĩa với việc bạn không bao giờ phải viết mã Swift hay Kotlin nền tảng nữa.
*Đáp án:* **Sai.** 90% xài chung, nhưng khi đụng phần cứng riêng biệt (Bluetooth, Plugin mới) vẫn cần mã Native.

**Câu 2:** Lệnh/Hàm nào chịu trách nhiệm nối cây Widget vào màn hình trống?
*Đáp án:* Hàm **`runApp()`**.

**Câu 3:** Dự đoán xem, nếu ta xóa Widget `Center` đang bọc Text, chữ có bị biến mất không?
*Đáp án:* **Không mất.** Nó chỉ bị trôi dạt lên góc trên cùng bên trái màn hình (do mất thiết lập căn giữa).

---

## 13. CÂU HỎI TỰ KIỂM TRA (Phần 2)

**Câu 4:** Tìm đoạn code sai trong khối hàm sau:
```dart
void main() { 
  const MaterialApp(home: Text('Xin chào')); 
}
```
*Đáp án:* Mã tạo ra Widget nhưng **quên truyền nó vào hàm `runApp()`**. Code chạy vô hình!

**Câu 5:** Bạn chỉnh file phân quyền `AndroidManifest.xml` rồi ấn bấm Save (Hot Reload) nhưng app không thay đổi quyền. Tại sao?
*Đáp án:* Hot reload chỉ áp dụng cho mã Dart (UI/Logic). File Manifest thuộc về cấu hình Hệ Điều Hành (Native), bắt buộc phải Dừng app và **Build lại từ đầu (Full Restart)**.

---

## 14. BÀI TẬP (Tham khảo thêm trong Giờ Lab)

- **Mức 1 (Cơ bản):** Đổi title ứng dụng, sửa thông điệp lời chào, thay đổi Icon (tìm icon khác trên thư viện Icons của Flutter). Đổi `seedColor` sang màu Đỏ (Colors.red).
- **Mức 2 (Làm quen Code):** Dùng `Column` để hiển thị 3 dòng chữ xếp dọc nhau. Tập sửa các lỗi quên dấu phẩy, dư ngoặc nhọn.
- **Mức 3 (Sáng tạo):** Tạo một màn hình Card Giới thiệu sinh viên CLB, không sao chép y xì ví dụ mẫu.
- **Mức 4 (Nâng cao):** Viết logic Counter đếm số lần bấm nút (Biến đổi Stateless thành Stateful) như hướng dẫn trong file Lab.

---

## 15. KẾT NỐI VỚI BÀI TIẾP THEO

- Hôm nay nhóm sinh viên đã làm cho ứng dụng hiện lên màn hình. Giao diện rất đẹp!
- Nhưng... "Tên người dùng", "Lời chào" hiện tại đều đang viết cứng (Hard-code) dưới dạng chuỗi văn bản trong Cây Widget.
- Nếu bạn Bình muốn lấy dữ liệu tên nhập từ Bàn phím, hoặc tải tên từ trên Mạng về, ứng dụng cần phải biết cách **lưu giữ** và **biến đổi dữ liệu**.

$\rightarrow$ Bài học tiếp theo (Bài 02) sẽ giúp chúng ta trả lời câu hỏi: **Chương trình biểu diễn và tính toán dữ liệu bằng ngôn ngữ Dart như thế nào?**

---

## 16. TỰ HỌC VÀ TỰ ĐÁNH GIÁ

- Đừng học vẹt danh sách các thẻ Widget (Text, Center, Container...). Nó quá nhiều để nhớ!
- Thay vào đó, hãy lấy giấy bút vẽ ra **Cây Widget** của các ứng dụng quen thuộc (Zalo, Shopee). 
- Hãy lập "Sổ tay Lỗi". Mỗi khi màn hình đỏ, ghi lại: Màn hình báo chữ gì? Nguyên nhân thực sự? Sửa dòng nào thì hết?
- Bạn đã tự chạy được file đầu tiên lên Chrome chưa? Chúc mừng bạn đã bước qua cánh cửa đầu tiên của Thế giới Flutter!
