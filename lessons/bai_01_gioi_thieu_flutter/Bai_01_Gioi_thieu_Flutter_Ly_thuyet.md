# BÀI 01 – GIỚI THIỆU VỀ FLUTTER

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, khoảng 3 giờ tự học |
| Tiên quyết | Không yêu cầu kiến thức lập trình; cần biết tạo thư mục và cài phần mềm |
| Công cụ | Flutter 3.44.x, Dart 3.12.x, VS Code, Chrome, Android Studio/Emulator |
| Sản phẩm | Ứng dụng “Xin chào Flutter” có lời chào, biểu tượng và nút đổi thông điệp |
| Vị trí | Bài mở đầu; tạo nền cho Dart ở Bài 02 và toàn bộ ứng dụng về sau |

Trong bài này, bạn chưa cần hiểu sâu lớp, hàm, tham số hoặc trạng thái. Chúng ta sẽ
gặp một ít cú pháp để chạy được ứng dụng. Mỗi khái niệm chưa học sẽ được đánh dấu và
được học kỹ ở bài tương ứng.

## 2. CÂU CHUYỆN MỞ ĐẦU

An thường quên hạn nộp bài. Bình muốn biết tháng này mình đã chi bao nhiêu. Chi lại
phải mở ba ứng dụng khác nhau để xem lịch học, ghi chú và thông báo của khoa. Ba bạn
phác thảo một sản phẩm mang tên **Student Life Companion – Trợ lý đời sống sinh
viên**. Trên giấy, màn hình đầu tiên có lời chào, một biểu tượng và nút “Bắt đầu”.

Nhưng bản vẽ không thể bấm. Nhóm đặt ra ba câu hỏi:

1. Làm sao biến bản vẽ thành giao diện chạy trên điện thoại?
2. Nếu khoa muốn có cả bản Android và web, nhóm có phải viết lại hai lần không?
3. Khi sửa một dòng chữ, có phải đóng ứng dụng, build và cài lại từ đầu không?

Cuối bài, bạn sẽ giúp nhóm tạo phiên bản đầu tiên có thể chạy và tương tác. Nó còn
nhỏ, nhưng là bằng chứng rằng môi trường đã sẵn sàng và chúng ta hiểu đường đi từ
mã nguồn đến các điểm ảnh trên màn hình.

## 3. MỤC TIÊU HỌC TẬP

Sau bài học, bạn có thể:

- **Nhận biết:** gọi đúng tên Flutter SDK, Dart SDK, framework, engine, widget,
  hot reload và hot restart.
- **Giải thích:** mô tả bằng lời của mình vì sao một codebase Flutter có thể phục vụ
  nhiều nền tảng và giới hạn của cách tiếp cận này.
- **Áp dụng:** dùng CLI tạo dự án, kiểm tra thiết bị, chạy ứng dụng và thay đổi giao diện.
- **Phân tích:** đọc cây widget nhỏ và mô tả thứ tự `main → runApp → build`.
- **Tạo sản phẩm:** hoàn thiện màn hình chào cá nhân hóa và chứng minh nút hoạt động.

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

Nền tảng của bài là khái niệm **widget tree** và luồng khởi chạy. Hot reload, cấu
trúc thư mục và công cụ là những phần hỗ trợ. Sản phẩm cuối cần cả hai nhóm kiến thức.

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

Hãy quan sát chương trình Dart sau:

```dart
void main() {
  print('Xin chào sinh viên!');
}
```

Chương trình in được chữ trong terminal nhưng không tạo màn hình ứng dụng. Vấn đề
không nằm ở nội dung lời chào. Nó thiếu cầu nối từ chương trình Dart sang hệ thống
giao diện Flutter. Chúng ta cần trả lời:

- Ai tạo cửa sổ hoặc vùng hiển thị?
- Thành phần nào cho Flutter biết widget gốc là gì?
- Thanh tiêu đề và vùng nội dung do ai sắp xếp?
- Vì sao một dòng `print` không trở thành chữ trên màn hình?

`print` gửi dữ liệu ra console để lập trình viên quan sát. Giao diện cần một cây mô
tả: phần nào chứa phần nào, kích thước ra sao và nội dung nào cần render. Đó là nhu
cầu dẫn chúng ta đến widget và `runApp`.

## 6. KHÁM PHÁ KIẾN THỨC MỚI

### 6.1. Ứng dụng native, cross-platform và web

Ứng dụng **native** dùng công nghệ đặc trưng của nền tảng, ví dụ Kotlin cho Android
hoặc Swift cho iOS. Nó cho quyền tiếp cận sâu và sớm nhất đến tính năng nền tảng,
nhưng nhiều nền tảng có thể cần nhiều codebase và đội ngũ kỹ năng khác nhau.

Ứng dụng **cross-platform** dùng phần mã chung để phục vụ nhiều nền tảng. Flutter
thuộc nhóm này. “Một codebase” không có nghĩa mọi thứ luôn giống hệt hoặc không bao
giờ viết mã riêng. Camera, quyền hệ thống hoặc quy ước UI vẫn có khác biệt. Lợi ích
là phần lớn giao diện và logic được chia sẻ.

Ứng dụng **web** chạy trong trình duyệt và phân phối qua URL. Flutter có thể build
cho web, nhưng website thiên về nội dung, SEO và tài liệu dài đôi khi phù hợp hơn
với công nghệ web truyền thống. Ta chọn công cụ theo sản phẩm, không theo khẩu hiệu.

| Cách | Điểm mạnh | Hạn chế | Phù hợp khi |
|---|---|---|---|
| Native | Tích hợp nền tảng sâu, API mới sớm | Tốn công cho nhiều nền tảng | Tính năng phụ thuộc hệ điều hành mạnh |
| Flutter | Chia sẻ UI/logic, trải nghiệm dev nhanh | Kích thước, plugin và khác biệt nền tảng cần quản lý | App đa nền tảng, UI giàu tương tác |
| Web truyền thống | URL/SEO/nội dung mạnh | Trải nghiệm native cần thêm công sức | Website, cổng thông tin, nội dung |

**Kiểm tra nhanh:** Nếu ứng dụng dùng Bluetooth rất mới chỉ có SDK native thử
nghiệm, ta có nên hứa 100% mã chung không? Không. Cần khảo sát plugin hoặc viết phần
tích hợp riêng.

### 6.2. SDK, Framework, và Kiến trúc Engine (Deep Dive)

Hãy hình dung một xưởng làm mô hình:

- **SDK (Software Development Kit)** là toàn bộ cơ sở hạ tầng của xưởng: dụng cụ (`flutter CLI`), vật liệu, hướng dẫn và máy kiểm tra.
- **Framework (Mã Dart)** là bộ khung/quy tắc lắp ráp mà chúng ta tương tác trực tiếp. Framework cung cấp các thư viện như Material, Cupertino, Animation, và hệ thống Widget.
- **Engine (Mã C/C++)** là động cơ vật lý nằm dưới cùng. Engine đảm nhận việc nói chuyện với hệ điều hành và phần cứng thiết bị.

> [!NOTE]
> **Sự khác biệt cốt lõi (Under-the-hood):**
> Khác với React Native sử dụng một "Cầu nối" (Bridge) để dịch mã JavaScript sang các thành phần giao diện Native (như `UIView` trên iOS), Flutter **không sử dụng giao diện của hệ điều hành**. 
> 
> Thay vào đó, Flutter Engine chứa một trình xuất đồ họa 2D (trước đây là **Skia**, hiện đang dần chuyển sang **Impeller** để tối ưu hóa trên GPU hiện đại). Flutter sẽ tự vẽ từng điểm ảnh (pixels) trực tiếp lên màn hình, tương tự như cách các game engine (Unity, Unreal) hoạt động. Điều này giúp Flutter loại bỏ độ trễ của cầu nối và đạt được tốc độ khung hình (FPS) cực cao.

**Luồng Render Pipeline cơ bản:**
1. **Dart Framework** nhận sự kiện người dùng và tính toán cây giao diện (Widget Tree).
2. Framework biến cây Widget thành cây Render (Render Tree) và gửi lệnh vẽ xuống Engine.
3. **Engine (Skia/Impeller)** gọi các API đồ họa cấp thấp (OpenGL/Metal/Vulkan) để rasterize (vẽ) thành các điểm ảnh trên màn hình.

### 6.3. Widget là gì?

Widget là một **mô tả bất biến về một phần giao diện**. Nó có thể mô tả chữ, khoảng
trống, bố cục, theme hoặc cả một màn hình. Widget không nhất thiết là thứ nhìn thấy:
`Padding` không vẽ hình riêng nhưng thêm khoảng cách quanh child.

So sánh với bản hướng dẫn xếp bàn học: “đặt quyển sách ở giữa bàn, đèn bên trái”.
Hướng dẫn không phải chiếc bàn thật; framework đọc mô tả để tạo và cập nhật giao diện.

Ví dụ tối giản:

```dart
const Center(
  child: Text('Xin chào!'),
)
```

`Center` chứa `Text`. Mối quan hệ chứa tạo thành cây:

```text
Center
└── Text('Xin chào!')
```

Nếu bỏ `Center`, chữ vẫn tồn tại nhưng vị trí do parent bên ngoài quyết định. Nếu
đổi `Text` thành `Icon`, dữ liệu hiển thị đổi từ ký tự sang biểu tượng.

### 6.4. `main()` và `runApp()`

`main` là điểm vào của chương trình Dart. Hệ thống gọi nó trước. `runApp` nhận một
widget và gắn widget đó làm gốc cây Flutter.

```dart
void main() {
  runApp(const StudentGreetingApp());
}
```

`StudentGreetingApp()` tạo một object từ class. Đây là kiến thức Bài 04; lúc này
bạn chỉ cần hiểu nó tạo mô tả ứng dụng. `const` đánh dấu cấu hình không đổi trong
thời gian chạy; const được học kỹ ở Bài 02.

Thứ tự khái quát:

1. Hệ điều hành/Flutter tooling khởi chạy chương trình.
2. Dart gọi `main`.
3. `main` gọi `runApp` với widget gốc.
4. Framework yêu cầu widget xây mô tả qua `build`.
5. Cây được layout, paint và render ra màn hình.

Ta không tự gọi `build`. Framework có thể gọi lại build khi cấu hình hoặc state thay đổi.

### 6.5. `MaterialApp` và `Scaffold`

`MaterialApp` cấu hình phần “toàn ứng dụng”: theme, title, điều hướng, locale và
nhiều dịch vụ Material. `Scaffold` tạo khung một màn hình Material với các vùng quen
thuộc như `appBar`, `body`, `floatingActionButton`.

```text
MaterialApp
└── Scaffold
    ├── appBar: AppBar
    └── body: Center
        └── Text
```

Không phải mọi dự án đều bắt buộc Material; Flutter còn có Cupertino và widget nền
tảng. Trong khóa này ta chọn Material 3 để có hệ thống nhất quán cho người mới.

### 6.6. Hot reload, Hot restart và Cơ chế biên dịch (JIT vs AOT)

Hot reload nạp thay đổi mã vào chương trình đang chạy và cố giữ state (trạng thái). Nó phù hợp
đổi text, padding, màu hoặc thân build. Hot restart khởi chạy lại logic Dart từ
`main`, vì vậy state trong bộ nhớ mất. Full restart/build cần khi thay đổi phần native,
dependency hoặc cấu hình mà hot reload không áp dụng được.

Thí nghiệm: tăng counter lên 3, đổi màu rồi hot reload—counter thường còn 3. Hot
restart—counter trở về giá trị ban đầu. Đây là cách quan sát, không chỉ học định nghĩa.

> [!TIP]
> **Deep Dive: Tại sao Hot Reload lại nhanh đến vậy? (JIT vs AOT)**
> 
> Sức mạnh của Dart nằm ở việc nó hỗ trợ đồng thời hai cơ chế biên dịch:
> 
> 1. **JIT (Just-In-Time Compilation):** Khi bạn chạy ứng dụng ở chế độ Debug (lúc đang code), Dart sử dụng trình biên dịch JIT. Mã nguồn được biên dịch và chạy ngay lập tức. JIT cho phép Máy ảo Dart (Dart VM) tiêm (inject) các dòng code mới vào ứng dụng đang chạy chỉ trong chưa tới 1 giây (đó chính là phép màu của **Hot Reload**). Điểm yếu là app chạy chậm hơn và file lớn hơn.
> 
> 2. **AOT (Ahead-Of-Time Compilation):** Khi bạn build ứng dụng để đưa lên App Store / Google Play (chế độ Release), Dart sẽ biên dịch toàn bộ mã nguồn thành **mã máy nguyên thủy (Native ARM Code)**. Ở chế độ này, sẽ không có Dart VM, không có Hot Reload, nhưng bù lại ứng dụng sẽ có tốc độ khởi động siêu nhanh và hiệu năng tối đa.

### 6.7. Giải phẫu dự án (Project Anatomy)

Khi chạy `flutter create`, công cụ CLI sẽ sinh ra cấu trúc thư mục tiêu chuẩn. Việc hiểu rõ cấu trúc này là bắt buộc đối với một kỹ sư Flutter:

- **`lib/`**: Nơi chứa toàn bộ mã nguồn Dart của bạn. File `main.dart` là điểm bắt đầu.
- **`pubspec.yaml`**: "Trái tim" của dự án. Quản lý metadata (tên, phiên bản), cấu hình tài nguyên (hình ảnh, fonts), và đặc biệt là các **dependencies** (thư viện bên ngoài). Khi bạn thêm thư viện, bạn chạy `flutter pub get` để tải chúng về.
- **`android/`, `ios/`, `web/`, `windows/`**: Các thư mục chứa mã nguồn Native tương ứng. Khi Engine biên dịch (AOT), nó sẽ nhúng thư mục `lib/` vào các project Native này để tạo ra file cài đặt (`.apk`, `.ipa`). Thông thường, bạn hiếm khi chạm vào đây trừ khi cần cấp quyền hệ thống (Camera, Internet) hoặc tích hợp thư viện thuần Native.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const StudentGreetingApp());
}

class StudentGreetingApp extends StatelessWidget {
  const StudentGreetingApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: Scaffold(
        appBar: AppBar(title: const Text('Trợ lý sinh viên')),
        body: const Center(
          child: Text('Xin chào Flutter!'),
        ),
      ),
    );
  }
}
```

Phân tích theo khối:

- `import` đưa thư viện Material vào phạm vi dùng. Bỏ nó làm `MaterialApp`, `Text`
  và các tên khác không được nhận diện.
- `class ... extends StatelessWidget` tạo widget không có state nội bộ thay đổi.
- Constructor nhận `key`; key được học kỹ ở Bài 11. Giữ mẫu chuẩn lúc này.
- `build(BuildContext context)` trả về mô tả UI. Context chỉ vị trí widget trong cây.
- `ThemeData` tạo color scheme từ một seed thay vì hard-code từng màu.
- `home` là màn hình đầu. `Scaffold` đặt AppBar và body.

Null safety chưa nổi bật trong ví dụ vì mọi giá trị bắt buộc đã có. Không thêm `!`
hoặc `?` nếu chưa hiểu; Bài 02 sẽ giải thích.

## 8. VÍ DỤ THỰC TẾ CÓ HƯỚNG DẪN

### Bước 1 – Khung tối thiểu

Tạo project và giữ `main`, `runApp`, một `MaterialApp`. Chạy trên Chrome. Kết quả
cần là màn hình trắng có lời chào. Nếu không thấy, đọc terminal trước khi sửa mã.

**Điều gì xảy ra nếu bỏ `runApp`?** Chương trình không gắn cây Flutter nên không có
giao diện của ta.

### Bước 2 – Khung màn hình

Thêm Scaffold, AppBar và Center. Hot reload. Kiểm tra tiêu đề nằm trên và body ở giữa.

**Điều gì xảy ra nếu đặt `Scaffold` ngoài `MaterialApp`?** Một số dịch vụ/theme
Material có thể thiếu; cấu trúc chuẩn đặt MaterialApp ở gốc.

### Bước 3 – Nội dung có ý nghĩa

Thay lời chào bằng tên bạn, thêm `Icon(Icons.school)` và một nút. Để xếp nhiều widget,
dùng Column; Column được học kỹ ở Bài 10.

### Bước 4 – Tương tác đầu tiên

Nút đổi thông điệp cần state và `setState`. Đây là phần xem trước của Bài 08. Lab 01
hướng dẫn từng dòng; bạn chưa cần ghi nhớ toàn bộ ngay ở phần lý thuyết.

### Bước 5 – Hoàn thiện và kiểm tra

Chạy format/analyze/test, kiểm tra viewport hẹp và hot restart. Sản phẩm chỉ hoàn
thành khi người khác làm theo lệnh của bạn và có kết quả giống mô tả.

## 9. PHÂN TÍCH MÃ NGUỒN

```text
main
 └─ runApp(StudentGreetingApp)
     └─ framework gọi build(context)
         └─ MaterialApp
             └─ Scaffold
                 ├─ AppBar → Text
                 └─ Center → Text
```

Dữ liệu “Xin chào Flutter!” đi từ literal trong mã → tham số của Text → mô tả
widget → render object văn bản → pixel. Không có dữ liệu nhập từ người dùng ở bản
tối giản. Khi state đổi trong lab, `setState` đánh dấu State dirty; framework lên
lịch build lại phần liên quan.

## 10. SO SÁNH VÀ LỰA CHỌN

| Lựa chọn | Ưu điểm | Hạn chế | Dùng khi | Mức người mới |
|---|---|---|---|---|
| StatelessWidget | Ít trạng thái, dễ hiểu/test | Không tự giữ dữ liệu đổi | UI phụ thuộc input bất biến | Rất phù hợp |
| StatefulWidget | Phản hồi tương tác cục bộ | Cần quản lý vòng đời/state | Counter, form cục bộ | Phù hợp sau mẫu |
| Hot reload | Nhanh, giữ state | Không áp dụng mọi thay đổi | Chỉnh UI/logic Dart | Nên dùng |
| Hot restart | Chạy lại từ main | Mất state bộ nhớ | Cần reset Dart state | Nên hiểu |

## 11. LỖI THƯỜNG GẶP

### Lỗi 1 – Không tìm thấy lệnh Flutter

```text
flutter : The term 'flutter' is not recognized...
```

Terminal không tìm thấy `flutter/bin` trong PATH. Đóng/mở lại terminal sau khi thêm
PATH; chạy `where.exe flutter`. Không tải lại SDK trước khi kiểm tra đường dẫn.

### Lỗi 2 – Không có thiết bị

```text
No supported devices connected.
```

Chạy `flutter devices`; mở Chrome hoặc emulator. Nếu emulator nặng, dùng Chrome làm
đường lui, không bỏ buổi học.

### Lỗi 3 – Thiếu import

```text
Undefined class 'MaterialApp'.
```

Kiểm tra `import 'package:flutter/material.dart';`. Đọc tên chưa định nghĩa và file/dòng.

### Lỗi 4 – Sai dấu ngoặc hoặc dấu phẩy

Parser thường chỉ vào dòng sau nơi thực sự thiếu. Dùng format; thụt lề cây widget để
ghép đúng ngoặc. Thêm trailing comma giúp formatter trình bày dễ đọc.

### Lỗi 5 – Sửa biến nhưng UI không đổi

Không có compile error. Nguyên nhân là state đổi ngoài `setState`, nên framework
không biết cần build lại. Biến thể tự sửa: tăng counter trong callback nhưng bỏ setState.

## 12. KIẾN THỨC CẦN GHI NHỚ

- Flutter là framework đa nền tảng dùng Dart; không đồng nghĩa mọi mã luôn dùng chung.
- SDK chứa công cụ; framework cung cấp API; engine thực thi/render.
- `main` là điểm vào, `runApp` gắn widget gốc, framework gọi `build`.
- Widget tạo thành cây; quan hệ parent–child quyết định cấu trúc.
- Hot reload và hot restart khác nhau về việc giữ state.

Checklist: Tôi chạy được `flutter doctor`; thấy ít nhất một device; tạo và chạy dự
án; chỉ đúng widget gốc; giải thích cây; thay text và hot reload; biết lúc thử restart.

## 13. CÂU HỎI TỰ KIỂM TRA

1. Đúng/sai: Flutter luôn loại bỏ nhu cầu viết mã nền tảng. **Sai**; có trường hợp
   cần plugin hoặc tích hợp riêng.
2. Thành phần nào gắn widget gốc? **`runApp`**.
3. Dự đoán: bỏ Center thì Text mất hay chỉ đổi vị trí? **Không mất; vị trí do parent quyết định.**
4. Tìm lỗi: `void main() { const MaterialApp(...); }`. **Tạo widget nhưng không truyền
   cho `runApp`.**
5. Giải thích bằng lời: widget khác ảnh chụp màn hình thế nào?
6. Tình huống: đổi AndroidManifest rồi hot reload không hiệu lực. Bạn thử gì? **Full
   restart/build, vì thay đổi nằm ngoài Dart UI đang chạy.**

## 14. BÀI TẬP BỐN MỨC

- **Mức 1:** đổi tên ứng dụng, lời chào, icon và seed color; ghi lại thay đổi quan sát.
- **Mức 2:** hoàn thành cây Column còn thiếu; sửa import và một cặp ngoặc sai.
- **Mức 3:** tạo thẻ chào cho câu lạc bộ sinh viên, không sao chép nguyên văn ví dụ.
- **Mức 4:** thêm counter hoặc chọn thông điệp, tách GreetingCard, kiểm tra hai viewport
  và mô tả một cải tiến accessibility.

## 15. KẾT NỐI VỚI BÀI TIẾP THEO

Nhóm đã có ứng dụng chạy được, nhưng tên, ngân sách và mọi nội dung đều viết cố định
trong mã. Nếu Bình thêm một khoản chi, chương trình chưa biết lưu giá trị, tính tổng
hoặc quyết định đã vượt ngân sách. Bài 02 trả lời câu hỏi: **chương trình biểu diễn
và xử lý dữ liệu như thế nào bằng Dart?**

## 16. ĐỀ XUẤT HÌNH MINH HỌA

1. **Luồng khởi chạy Flutter.** Mục đích: phân biệt việc ta viết và framework làm.
   Nội dung: main→runApp→build→widget tree→layout/paint. Bố cục ngang, chú thích
   “framework gọi build”. Prompt: “Sơ đồ vector giáo dục tiếng Việt, nền sáng, năm
   khối chàm–xanh ngọc, mũi tên rõ, không trang trí thừa”.
2. **Widget tree và màn hình.** Mockup bên trái, cây MaterialApp/Scaffold bên phải,
   đường nối từng vùng. Chú thích: “UI được mô tả bởi cây widget”.
3. **Hot reload so với hot restart.** Hai timeline, đánh dấu state được giữ/mất.

## 17. TỰ HỌC VÀ TỰ ĐÁNH GIÁ

Không học thuộc danh sách widget. Hãy tự vẽ cây của một màn hình quen thuộc, đổi
một parent và dự đoán trước khi chạy. Trong nhật ký, ghi một lỗi theo mẫu: kỳ vọng,
quan sát, dòng lỗi có ích, giả thuyết, thay đổi nhỏ, kết quả. Nếu giải thích được
luồng khởi chạy mà không nhìn tài liệu và tạo lại màn hình chào từ project mới, bạn
đã sẵn sàng sang Bài 02.
