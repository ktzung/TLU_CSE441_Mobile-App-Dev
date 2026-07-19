# BÀI 01. TỔNG QUAN THỊ TRƯỜNG ỨNG DỤNG DI ĐỘNG & CÀI ĐẶT MÔI TRƯỜNG FLUTTER

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Development Passport 1.0` (Hồ sơ năng lực khởi đầu) và ứng dụng `cse441_lab01` (Màn hình chào mừng cá nhân hóa) chạy thành công trên máy ảo hoặc thiết bị di động thật.

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "QUÁN CÀ PHÊ VÀ 3 NGƯỜI THỢ XÂY"

> *"Học lập trình không phải là học thuộc lòng các dòng lệnh khô khan, mà là học cách giải quyết vấn đề của con người bằng ngôn ngữ của máy tính."*

Hãy tưởng tượng bạn đang muốn mở một chuỗi quán cà phê thông minh cho sinh viên Đại học Thủy Lợi (TLU). Bạn cần xây dựng một ứng dụng di động để sinh viên có thể đặt món, tích điểm và nhận thông báo khi có đồ uống. Bạn tìm đến 3 người thợ xây dựng phần mềm:

1. **Người thợ thứ nhất (Thợ xây Native - Bản địa):** Anh ta bảo: *"Tôi sẽ xây cho anh 2 quán cà phê riêng biệt! Một quán dành riêng cho khách dùng Apple (iOS - viết bằng Swift), một quán dành riêng cho khách dùng Samsung/Xiaomi (Android - viết bằng Kotlin). Anh phải trả gấp đôi tiền công, nuôi 2 đội thợ riêng biệt, và mỗi lần muốn thêm món trà sữa mới vào menu, anh phải sửa trên 2 hệ thống khác nhau!"*
2. **Người thợ thứ hai (Thợ xây Web/PWA - Quán di động):** Anh ta bảo: *"Anh chẳng cần xây quán nào cả! Tôi dựng cho anh một trang web có thể mở trên trình duyệt điện thoại (Mobile Web). Khách hàng không cần tải app. Nhưng nhược điểm là quán web này chạy hơi chậm, không gọi được camera để quét mã QR tích điểm mượt mà, và nếu mất mạng thì... quán đóng cửa!"*
3. **Người thợ thứ ba (Thợ xây Flutter - Đa nền tảng thế hệ mới):** Anh ta mỉm cười: *"Tôi chỉ cần một bản vẽ kiến trúc duy nhất (Một bộ mã nguồn Dart)! Từ bản vẽ đó, tôi sử dụng cỗ máy in 3D thần kỳ (Flutter Engine) để tự động đúc ra 2 quán cà phê **hoàn toàn chính gốc (Compiled to Native ARM Code)** chạy siêu mượt trên cả iPhone lẫn Android. Anh chỉ cần tốn một nửa chi phí, một đội ngũ bảo trì, và khi cần thay món mới, cả 2 hệ thống cùng cập nhật tức thì!"*

Đó chính là câu chuyện của **Flutter** — phép màu công nghệ được Google phát triển, giúp các lập trình viên hiện đại *"Viết mã một lần, chạy mượt mà khắp mọi nơi"* (`Write once, run anywhere with Native Performance`). Chào mừng bạn bước vào hành trình chinh phục Flutter!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Phân biệt bản chất 4 hướng đi trong Mobile Development:** Native (Swift/Kotlin), Cross-platform (Flutter/React Native), PWA/Mobile Web và Low-code (No-code).
- **Phân tích yêu cầu thị trường (`Job Market Intelligence`):** Đọc hiểu tin tuyển dụng Kỹ sư Flutter thực tế, tự lập Bảng phân tích kỹ năng cá nhân (`Job Skill Matrix`).
- **Thiết lập "Trạm chỉ huy" (`Setup Workstation`):** Cài đặt thành công Flutter SDK, cấu hình biến môi trường PATH, cài đặt Android Toolchain và kiểm tra bằng lệnh `flutter doctor`.
- **Chạm tay vào mã nguồn (`First Contact`):** Khởi tạo project `cse441_lab01`, tự tay sửa đổi cấu trúc Widget và trải nghiệm phép thuật **Hot Reload** (Cập nhật giao diện trong `0.5 giây` mà không mất trạng thái).

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **YÊU CẦU CHUẨN BỊ BẮT BUỘC TẠI NHÀ**  
> Để buổi thực hành trên lớp diễn ra suôn sẻ, sinh viên cần hoàn thành các nhiệm vụ sau trước khi đến phòng máy:

1. **Quan sát thị trường di động xung quanh bạn:** Mở điện thoại của bạn lên, chọn ra **03 ứng dụng** bạn dùng thường xuyên nhất trong 24h qua (Ví dụ: *Shopee, MoMo, Spotify*). Hãy ghi lại vào sổ tay: Ứng dụng đó giải quyết bài toán gì cho bạn? Theo bạn, giao diện của nó được vẽ bằng công nghệ gì?
2. **Săn tin tuyển dụng (`Job Hunting Preview`):** Vào trang tuyển dụng TopCV, ITviec hoặc LinkedIn, gõ từ khóa `Flutter Developer`. Chọn 01 tin tuyển dụng thực tế đang mở, tải về hoặc chụp ảnh lại để làm tư liệu cho Bước 1.
3. **Quy tắc vàng về thư mục làm việc (`Path Rule`):**  
   Hệ thống công cụ biên dịch của Android (`Gradle`) cực kỳ nhạy cảm với ký tự đặc biệt. Bạn **BẮT BUỘC** phải tạo một thư mục làm việc trên ổ cứng thỏa mãn 3 điều kiện:
   - KHÔNG chứa dấu tiếng Việt (`D:/Hoc_Flutter` thay vì `D:/Học Flutter`).
   - KHÔNG chứa khoảng trắng (`D:/CSE441_Flutter` thay vì `D:/CSE 441 Flutter`).
   - KHÔNG đặt trong các vùng cấm của hệ điều hành như `C:/Program Files` hay `C:/Windows`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Ngôn ngữ & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (đã tích hợp sẵn trong Flutter).
- **Trình soạn thảo (`IDE`):** Visual Studio Code (kèm Extension *Flutter* + *Dart*) hoặc Android Studio.
- **Hệ thống biên dịch:** Android SDK Command-line Tools, Android Build-Tools, Platform-Tools.
- **Môi trường giả lập/thực tế:** Android Virtual Device (AVD Emulator) hoặc điện thoại Android thật kèm cáp kết nối USB.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Cây Kiến trúc Widget (`UI Wireframe & Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 01](../assets/images/lab_01_ui.png)


Trước khi bắt tay vào gõ dòng lệnh đầu tiên, hãy quan sát bản vẽ thiết kế tổng thể của ứng dụng **TLU Campus ID Generator (`cse441_lab01`)** để hình dung rõ vị trí của từng viên gạch Widget trên màn hình điện thoại:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [Logo]  TLU CAMPUS ID GENERATOR                 [⚙]  |
+-------------------------------------------------------+
|                                                       |
|   +-----------------------------------------------+   |
|   |                  [AVATAR CARD]                |   |
|   |              (   🎓   )                       |   |
|   |         NGUYỄN VĂN A - K65 CNTT               |   |
|   |       MSV: 2251172 | Khoa CNTT - TLU          |   |
|   +-----------------------------------------------+   |
|                                                       |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|   | [Mã QR định danh tạm thời]                    |   |
|   |   [#####]  Chạm vào nút bên dưới để đổi       |   |
|   |   [#####]  trạng thái và xem phép thuật       |   |
|   |            Hot Reload 0.5s!                   |   |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|                                                       |
|                 [==== PROGRESS BAR ====]              |
|                 [====>            ] 35%               |
|                                                       |
|       +---------------------------------------+       |
|       |  (✨)  TẠO MÃ ĐỊNH DANH MỚI (RELOAD)   |       |
|       +---------------------------------------+       |
|                                                       |
+-------------------------------------------------------+
|  [=== BOTTOM BAR ===] Trạm chỉ huy CSE441 - TLU 2026  |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Cây Kiến trúc Widget (`Mermaid Widget Tree Diagram`)
```mermaid
graph TD
    A[MaterialApp] -->|root| B[Scaffold]
    B -->|appBar| C[AppBar: TLU Campus ID Generator]
    B -->|body| D[SafeArea]
    D --> E[SingleChildScrollView]
    E --> F[Column: Main Container]
    
    F -->|Header| G[Card: Avatar Card]
    G --> G1[Column]
    G1 --> G2[CircleAvatar: 🎓]
    G1 --> G3[Text: Tên & MSV]
    
    F -->|Body| H[Container: QR Info Box]
    H --> H1[Row]
    H1 --> H2[Icon: QR Code]
    H1 --> H3[Text: Hướng dẫn Hot Reload]
    
    F -->|Footer| I[ElevatedButton: Tạo mã định danh]
    I -->|onPressed| J[Trigger Hot Reload / setState]
    
    style A fill:#006666,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#008080,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#e6f2f2,stroke:#006666,stroke-width:1px
    style G fill:#fff,stroke:#008080,stroke-width:2px
    style I fill:#ff9900,stroke:#333,stroke-width:2px,color:#fff
```

---

### Bước 1. Khảo sát Thị trường & Định vị Nghề nghiệp (`Market & Job Matrix`)

#### 1. Yêu cầu thực hiện
1. **Lập bảng so sánh 4 chiến lược xây dựng ứng dụng di động:** Viết vào sổ tay hoặc tệp `market_report.md` sự khác biệt giữa Native, Flutter, PWA và Low-code.
2. **Lập Bảng Ma trận Kỹ năng (`Job Skill Matrix`):** Từ tin tuyển dụng đã tìm ở phần chuẩn bị, hãy phân loại các yêu cầu của nhà tuyển dụng thành 3 cột: *Đã biết (`Mastered`)*, *Đang học (`Learning`)*, và *Chưa biết (`To Learn`)*.

#### 2. Kiến thức chuyên sâu: Tại sao Flutter lại chiến thắng trong thế giới Cross-platform?

| Tiêu chí | Native (Swift / Kotlin) | Cross-platform (Flutter) | Cross-platform (React Native) | Web App / PWA |
| :--- | :--- | :--- | :--- | :--- |
| **Ngôn ngữ** | Swift (iOS) / Kotlin (Android) | **Dart** | JavaScript / TypeScript | HTML / CSS / JS |
| **Cơ chế vẽ UI** | Gọi trực tiếp thành phần hệ điều hành | **Tự vẽ bằng Skia / Impeller Engine** | Dùng cầu nối (`Bridge`) gọi Native UI | Vẽ trong trình duyệt (`WebView`) |
| **Hiệu năng (`Performance`)** | ⭐⭐⭐⭐⭐ Siêu nhanh (100%) | ⭐⭐⭐⭐⭐ **Cực nhanh (~98% Native)** | ⭐⭐⭐☆ Nhanh vừa (~85% Native) | ⭐⭐☆☆ Chậm (~50% Native) |
| **Chi phí & Thời gian** | 💰💰💰 Rất cao (2 codebases) | 💰 **Tiết kiệm 50% (1 codebase)** | 💰 Tiết kiệm 45% (1 codebase) | 💰 Rẻ nhất |
| **Trải nghiệm thao tác (`UX/Animations`)** | Chuẩn mực cao nhất | **Mượt mà 60fps/120fps trên mọi máy** | Có thể bị khựng khi qua Bridge | Không mượt mà, phụ thuộc mạng |

> [!NOTE]
> **Bí mật sức mạnh của Flutter Engine:** Khác với React Native phải dùng một "cây cầu nối" (`Bridge`) để dịch tiếng JavaScript sang tiếng Native mỗi khi nút bấm được chạm, Flutter tích hợp sẵn cỗ máy đồ họa **Impeller / Skia** (cỗ máy dùng để vẽ trình duyệt Google Chrome). Flutter vẽ trực tiếp từng điểm ảnh (`pixels`) lên màn hình điện thoại với tốc độ 60 - 120 khung hình/giây!

---

### Bước 2. Kiểm tra Sức mạnh Máy tính & Cài đặt Git

#### 1. Yêu cầu thực hiện
1. Mở Terminal (PowerShell trên Windows hoặc Terminal trên macOS/Linux).
2. Kiểm tra sự hiện diện của hệ thống quản lý phiên bản `Git` bằng lệnh:
```powershell
git --version
```
3. Tạo không gian làm việc sạch tại `D:/CSE441_Flutter` (hoặc `C:/CSE441_Flutter`).

> **Checkpoint A:** Terminal trả về phiên bản Git (VD: `git version 2.43.0.windows.1`); thư mục làm việc đã được khởi tạo đúng chuẩn đường dẫn.

---

### Bước 3. Cài đặt Flutter SDK & Thiết lập Biến Môi trường (`PATH Environment`)

#### 1. Yêu cầu thực hiện
1. Tải gói Flutter SDK từ trang chủ `https://docs.flutter.dev/get-started/install/windows`.
2. Giải nén vào thư mục ngắn, ví dụ: `C:/src/flutter`.
3. **Cấu hình biến môi trường PATH:**
   - Nhấn phím `Windows`, gõ `Environment Variables` -> Chọn *Edit the system environment variables*.
   - Trong bảng *System Properties*, bấm nút **Environment Variables...**.
   - Tại mục *User variables* (hoặc *System variables*), bấm nháy đúp vào dòng **Path**.
   - Bấm **New**, thêm đường dẫn chính xác tới thư mục `bin` của Flutter: `C:\src\flutter\bin` -> Bấm **OK** 3 lần để lưu.
4. **Khởi động lại toàn bộ Terminal/PowerShell** và chạy bộ đôi lệnh kiểm tra sức khỏe hệ thống:
```powershell
flutter --version
flutter doctor -v
```

> [!TIP]
> **Hiểu đúng về `flutter doctor` - Bác sĩ gia đình của Lập trình viên:**  
> Lệnh `flutter doctor` sẽ quét toàn bộ máy tính của bạn và đưa ra chẩn đoán bằng các ký hiệu:
> - `[✓]` Màu xanh lá: Thành phần đã cài đặt hoàn hảo.
> - `[!]` Màu vàng: Cảnh báo, có thể thiếu một vài cấu hình nhỏ (VD: chưa chấp nhận license Android).
> - `[✗]` Màu đỏ: Thiếu thành phần nghiêm trọng (VD: chưa cài Android Studio hoặc mất kết nối mạng).

---

### Bước 4. Chữa bệnh cho `Android Toolchain` & Chấp nhận Giấy phép (`Licenses`)

#### 1. Yêu cầu thực hiện
Nếu `flutter doctor` báo lỗi màu đỏ tại dòng `Android toolchain`, hãy xử lý theo quy trình chuẩn sau:
1. Mở **Android Studio** -> Bấm biểu tượng `More Actions` -> Chọn **SDK Manager**.
2. Chuyển sang tab **SDK Tools**, tích chọn vào các ô:
   - `Android SDK Build-Tools`
   - `Android SDK Command-line Tools (latest)`
   - `Android Emulator`
   - `Android SDK Platform-Tools`
3. Bấm **Apply** -> **OK** để Android Studio tự động tải về (mất khoảng 3-5 phút tùy mạng).
4. Quay lại Terminal PowerShell, chạy lệnh ký nhận bản quyền pháp lý của Google:
```powershell
flutter doctor --android-licenses
```
*(Nhấn phím `y` + `Enter` liên tục cho tất cả 5-6 điều khoản giấy phép hiện ra).*

> **Checkpoint B:** Chạy lại `flutter doctor -v`, dòng `[✓] Android toolchain - develop for Android devices` đã chuyển sang màu xanh lá!

---

### Bước 5. Chuẩn bị "Sân khấu" Trình diễn (`Emulator & Physical Device`)

> *"Một người đầu bếp giỏi luôn thử món ăn trên chính bàn tiệc thực tế."*

Bạn có 2 lựa chọn để chạy ứng dụng (nên chuẩn bị cả 2 để linh hoạt):

#### Phương án A: Máy ảo Android (`Android Virtual Device - AVD`)
1. Mở Android Studio -> Chọn **Virtual Device Manager** -> Bấm **Create Device**.
2. Chọn mẫu điện thoại chuẩn (VD: `Pixel 6` hoặc `Pixel 7`) -> Bấm **Next**.
3. Tải và chọn hệ điều hành Android mới nhất (VD: `API 34 - UpsideDownCake` hoặc `API 33 - Tiramisu`) -> Bấm **Next** -> **Finish**.
4. Bấm nút hình **Tam giác xanh (Play)** để khởi động chiếc điện thoại ảo lên màn hình máy tính.

#### Phương án B: Điện thoại thật (`Physical Device` - Khuyên dùng vì siêu mượt)
1. Trên điện thoại Android, vào **Cài đặt -> Giới thiệu về điện thoại -> Thông tin phần mềm**.
2. Nhấp liên tục **7 lần** vào dòng **Số hiệu bản tạo (`Build number`)** cho đến khi hiện thông báo *"Bạn đã là nhà phát triển"*.
3. Quay ra **Cài đặt -> Tùy chọn nhà phát triển (`Developer options`)**, bật công tắc **Gỡ lỗi USB (`USB Debugging`)**.
4. Cắm dây cáp USB kết nối điện thoại với máy tính -> Trên điện thoại hiện bảng hỏi *"Cho phép gỡ lỗi USB?"* -> Chọn **Luôn cho phép từ máy tính này -> OK**.

Kiểm tra thiết bị đã kết nối thành công với Flutter chưa bằng lệnh:
```powershell
flutter devices
```
*(Bạn sẽ thấy tên thiết bị thật hoặc máy ảo hiện ra kèm theo một mã `Device ID`)*.

---

### Bước 6. Khởi tạo Ứng dụng Đầu tiên & Khám phá Phép thuật `Hot Reload`

#### 1. Yêu cầu thực hiện
1. Mở Terminal tại thư mục `D:/CSE441_Flutter`, khởi tạo dự án đầu tay:
```powershell
flutter create cse441_lab01
cd cse441_lab01
code .
```
*(Lệnh `code .` sẽ tự động mở toàn bộ dự án `cse441_lab01` bên trong VS Code)*.

2. Khởi chạy ứng dụng lên thiết bị:
```powershell
flutter run
```
*(Lần chạy đầu tiên `Cold Boot` sẽ mất khoảng 1-2 phút vì Gradle phải biên dịch thư viện C++/Java của hệ điều hành. Hãy kiên nhẫn!)*.

#### 2. Trải nghiệm `Hot Reload` (`Khởi động Nóng`) vs `Hot Restart`
Khi ứng dụng đếm số (`Counter App`) mặc định đã hiện lên màn hình điện thoại:
- Hãy bấm nút dấu `+` trên điện thoại 5 lần để con số tăng lên **5**.
- Mở tệp `lib/main.dart` trong VS Code, tìm dòng chuỗi `'Flutter Demo Home Page'` (khoảng dòng 30), sửa thành `'Đại học Thủy Lợi - CSE441'`.
- Nhấn tổ hợp phím `Ctrl + S` (hoặc bấm phím `r` nhỏ trong Terminal).
- **Quan sát điều kỳ diệu:** Ngay lập tức trong vòng `0.5 giây`, thanh tiêu đề ứng dụng đã thay đổi thành tên trường, nhưng **con số ở giữa màn hình vẫn giữ nguyên là 5!**

> [!TIP]
> **Hiểu sâu bản chất Hot Reload vs Hot Restart:**
> - **Hot Reload (Phím `r` / `Ctrl+S`):** Chỉ tiêm (`inject`) các đoạn mã logic hoặc giao diện vừa thay đổi trực tiếp vào bộ nhớ RAM của máy ảo đang chạy. Trạng thái ứng dụng (`State` - như con số 5) **ĐƯỢC GIỮ NGUYÊN HOÀN TOÀN**. Đây là công cụ giúp lập trình viên Flutter làm việc nhanh gấp 3 lần lập trình viên Native truyền thống!
> - **Hot Restart (Phím `R` hoa / `Ctrl+Shift+F5`):** Khởi động lại toàn bộ chu trình sống (`Lifecycle`) của ứng dụng Dart. Trạng thái cũ bị xóa sạch, con số đếm quay về 0 ban đầu. Dùng khi bạn thêm một package mới hoặc đổi cấu trúc biến toàn cục.

---

### Bước 7. Viết mã Giao diện Chào mừng Cá nhân hóa (`Personal Welcome Screen`)

#### 1. Yêu cầu thực hiện
Mở tệp `lib/main.dart`, xóa toàn bộ nội dung mẫu mặc định và thay thế bằng đoạn mã Dart tinh gọn dưới đây. Hãy đọc kỹ từng dòng chú thích để hiểu cấu trúc cây Widget:

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';

// Hàm main() là điểm khởi chạy đầu tiên của mọi ứng dụng Dart/Flutter
void main() {
  runApp(const Lab01WelcomeApp());
}

// StatelessWidget là Widget không thay đổi trạng thái theo thời gian
class Lab01WelcomeApp extends StatelessWidget {
  const Lab01WelcomeApp({super.key});

  @override
  Widget build(BuildContext context) {
    // MaterialApp cung cấp khung thiết kế chuẩn Material Design của Google
    return MaterialApp(
      debugShowCheckedModeBanner: false, // Tắt dải băng đỏ "DEBUG" ở góc phải
      title: 'CSE441 Development Passport',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const WelcomeScreen(),
    );
  }
}

class WelcomeScreen extends StatelessWidget {
  const WelcomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    // Scaffold là bộ khung tiêu chuẩn của một màn hình di động (có AppBar, Body, FAB...)
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          'DEVELOPMENT PASSPORT',
          style: TextStyle(fontWeight: FontWeight.w800, letterSpacing: 1.2),
        ),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      // SafeArea đảm bảo nội dung không bị che khuất bởi tai thỏ (Notch) hay camera nốt ruồi
      body: SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(24.0),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                // Biểu tượng huy hiệu chuyên nghiệp
                Container(
                  padding: const EdgeInsets.all(20),
                  decoration: BoxDecoration(
                    color: Colors.teal.shade50,
                    shape: BoxShape.circle,
                    border: Border.all(color: Colors.teal, width: 3),
                  ),
                  child: const Icon(
                    Icons.verified_user_rounded,
                    size: 80,
                    color: Colors.teal,
                  ),
                ),
                const SizedBox(height: 24),
                
                // Lời chào mừng cá nhân hóa
                const Text(
                  'NGUYỄN VĂN A - MSV: 2251172',
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    fontSize: 22,
                    fontWeight: FontWeight.bold,
                    color: Colors.black87,
                  ),
                ),
                const SizedBox(height: 8),
                Text(
                  'Khoa Công nghệ Thông tin - Đại học Thủy Lợi\nKhóa học Phát triển ứng dụng Mobile (CSE441)',
                  textAlign: TextAlign.center,
                  style: TextStyle(fontSize: 15, color: Colors.grey.shade700),
                ),
                const SizedBox(height: 32),

                // Thẻ thông tin trạng thái môi trường
                Card(
                  elevation: 4,
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  child: Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
                    child: Row(
                      children: [
                        const Icon(Icons.rocket_launch_rounded, color: Colors.orange, size: 32),
                        const SizedBox(width: 16),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Text(
                                'Môi trường Flutter 3.19+',
                                style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                              ),
                              const SizedBox(height: 4),
                              Text(
                                'Đã sẵn sàng chinh phục 15 bài thực hành!',
                                style: TextStyle(color: Colors.grey.shade600, fontSize: 13),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
```

> **Checkpoint C:** Nhấn `Ctrl + S` để Hot Reload. Hãy kiểm tra màn hình điện thoại: Giao diện thẻ Passport sang trọng màu xanh Teal xuất hiện ngay lập tức với thông tin chính xác của bạn!

---

### 🔬 PHÂN TÍCH VI KIẾN TRÚC & GIẢNG GIẢI CẶN KẼ BẢN CHẤT CÔNG NGHỆ (`LINE-BY-LINE PEDAGOGICAL & ENGINE ANATOMY`)

Để giảng viên và sinh viên không chỉ "gõ vẹt code" mà thực sự thấu hiểu cơ chế vận hành bên dưới của Flutter, dưới đây là bản bóc tách cặn kẽ từng dòng lệnh và kiến trúc máy ảo:

#### 1. Bóc tách Từng dòng Code (`Line-by-Line Code Dissection`)
- **`void main() => runApp(const Lab01WelcomeApp());`**
  - *Tại sao lại có `main()`?* Ngôn ngữ Dart được thiết kế theo mô hình thực thi của C/C++ và Java. Mọi chương trình Dart bắt buộc phải bắt đầu từ điểm vào (`Entry Point`) duy nhất là hàm `main()`. Nếu thiếu hàm này, Dart VM sẽ báo lỗi không tìm thấy chỉ thị thực thi.
  - *Tại sao dùng `runApp()`?* Hàm `runApp()` là chiếc cầu nối giữa thế giới Dart và cỗ máy đồ họa C++ của Flutter (`Flutter Engine`). Khi gọi `runApp(widget)`, Flutter sẽ lấy `widget` đó làm gốc (`Root Widget`) và gắn nó vào trung tâm của màn hình thiết bị (`RenderView`).
  - *Sức mạnh của từ khóa `const` trước `Lab01WelcomeApp()`:* Trong Dart, khi một đối tượng được khai báo với `const`, nó trở thành một **hằng số thời gian biên dịch (`Compile-time Constant`)**. Khi giao diện bị vẽ lại (`Rebuild`), Dart VM sẽ không cấp phát vùng nhớ RAM mới cho Widget này mà tái sử dụng ngay instance đã có trong `Canonicalized Object Pool`. Đây là bí quyết giúp ứng dụng Flutter tiết kiệm hàng trăm MB RAM khi có các hiệu ứng động phức tạp!

#### 2. Cơ chế Hoạt động bên dưới của Cây Kiến trúc 3 Lớp (`The 3-Tree Architecture`)
Nhiều sinh viên lầm tưởng trên màn hình chỉ có một cây Widget. Thực tế, khi dòng lệnh `runApp()` được chạy, Flutter khởi tạo đồng thời **3 cây kiến trúc song song (`Three Trees`)**:
1. **`Widget Tree` (Cây cấu hình - Siêu nhẹ):** Chỉ là những bản thiết kế (`Blueprints`) bất biến (`Immutable`). Khi bạn gọi `Text('Xin chào')`, bạn chỉ đang tạo ra một tờ giấy ghi nhớ rằng *"ở vị trí này cần vẽ chữ Xin chào"*. Nó không tốn CPU hay RAM để render.
2. **`Element Tree` (Cây quản lý luồng sống - Trọng tài):** Là thực thể kết nối giữa Widget và hình ảnh hiển thị. Khi bạn sửa code và bấm **Hot Reload**, Element Tree sẽ so sánh Widget mới và Widget cũ (`Widget Diffing`). Nếu chỉ đổi dòng chữ từ `'A'` sang `'B'`, Element Tree giữ nguyên vị trí, chỉ ra lệnh cho lớp bên dưới cập nhật chữ. Nhờ vậy, trạng thái ứng dụng (`State`) không bị mất!
3. **`RenderObject Tree` (Cây thực thi vẽ - Cỗ máy hạng nặng):** Là những công nhân thực sự tính toán tọa độ (`Layout Phase: x, y, width, height`) và gọi cỗ máy đồ họa **Skia/Impeller** vẽ từng điểm ảnh (`Paint Phase`) lên GPU của điện thoại với tốc độ 60–120 khung hình/giây.

#### 3. Bản đồ Lỗi Thường Gặp & Chiến lược Gỡ lỗi Tinh tế (`Meticulous Debugging Strategy`)
- **Lỗi Màn hình Đen chữ Vàng khè (`No MaterialLocalizations found / Directionality error`):**
  - *Nguyên nhân sâu xa:* Khi sinh viên mới học, thường thử bỏ `MaterialApp` mà chỉ trả về `Column` hoặc `Text` trong hàm `runApp()`. Vì `Text` cần biết hướng chữ là trái sang phải (`LTR`) hay phải sang trái (`RTL`) và cần một bộ font chữ mặc định, nếu thiếu khung nhà `MaterialApp` hoặc `Directionality`, Flutter sẽ báo động đỏ bằng màn hình đen chữ vàng sọc thảm họa!
  - *Cách sửa chuẩn:* Luôn bao bọc màn hình gốc bằng `MaterialApp` (hoặc `CupertinoApp`) để kế thừa toàn bộ hệ thống định hướng (`Directionality`), chủ đề (`ThemeData`) và cử chỉ chuyển trang tiêu chuẩn.

---

## V. BÀI TẬP TỰ LUYỆN & MỞ RỘNG (`HOMEWORK & EXTRA CHALLENGES`)

### 1. Thử thách Cơ bản (Bắt buộc)
Thay đổi thông tin trong tệp `lib/main.dart` vừa tạo thành **Họ và tên thật, Mã sinh viên, và Lớp sinh hoạt** của chính bạn. Thêm một nút bấm `ElevatedButton` phía dưới cùng có dòng chữ `"Bắt đầu hành trình"`. Khi bấm vào nút, hiển thị một thông báo nhỏ (`SnackBar`) lên màn hình với nội dung: *"Xin chào [Tên bạn], chúc bạn học tốt Flutter!"*.

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu cách đổi icon ứng dụng (`App Icon`). Thêm gói thư viện `flutter_launcher_icons` vào `pubspec.yaml`, chuẩn bị một bức ảnh logo trường Thủy Lợi (`tlu_logo.png`) và chạy lệnh tự động thay đổi biểu tượng ngoài màn hình chính của điện thoại.

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm cơ bản:** Tại sao khi lập trình di động với Flutter, chúng ta chỉ viết một bộ mã nguồn duy nhất (`Single Codebase`) bằng ngôn ngữ Dart mà ứng dụng có thể chạy được với tốc độ gốc (`Native Speed`) trên cả iPhone và điện thoại Android mà không bị chậm như Web/WebView?
2. **Kỹ thuật công cụ:** Khi bạn chạy lệnh `flutter doctor -v` và thấy xuất hiện thông báo lỗi liên quan đến `Android toolchain - develop for Android devices`, nguyên nhân thường gặp nhất là gì và bạn sẽ dùng 2 bước nào để khắc phục hoàn toàn?
3. **Quy trình làm việc:** Hãy nêu sự khác biệt bản chất về mặt quản lý bộ nhớ (`Memory State`) giữa hai thao tác **Hot Reload (`r`)** và **Hot Restart (`R`)** trong Flutter. Khi bạn sửa một dòng chữ trong hàm `build()` thì nên dùng thao tác nào để tiết kiệm thời gian?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành vào hệ thống e-learning theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab01.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab01/` *(LƯU Ý: Đã chạy lệnh `flutter clean` hoặc tự tay xóa thư mục `build/` và `.dart_tool/` để tệp nén chỉ nặng dưới `2MB`)*.
- [ ] `01_flutter_doctor.png`: Ảnh chụp màn hình Terminal chạy lệnh `flutter doctor -v` đạt `[✓]` xanh toàn bộ các hạng mục cốt lõi.
- [ ] `02_welcome_screen.png`: Ảnh chụp màn hình điện thoại thật hoặc máy ảo hiển thị rõ **Họ tên - MSV thật** của bạn trên giao diện Passport vừa tạo.
- [ ] `03_market_matrix.md`: Tệp văn bản chứa Bảng so sánh 4 hướng phát triển Mobile và Bảng phân tích kỹ năng cá nhân (`Job Skill Matrix`).
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên Terminal | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`"flutter" is not recognized as an internal or external command...`** | Hệ điều hành chưa biết thư mục cài đặt Flutter nằm ở đâu do bạn chưa thêm vào biến môi trường `PATH`, hoặc vừa thêm nhưng **chưa khởi động lại Terminal**. | **Bước 1:** Kiểm tra lại biến `Path` trong Environment Variables đã có chuỗi `C:\src\flutter\bin` chưa.<br>**Bước 2:** Đóng **TOÀN BỘ** cửa sổ Terminal/VS Code cũ và mở một cửa sổ Terminal hoàn toàn mới. |
| **`[!] Android toolchain - develop for Android devices (Android SDK not found)`** | Bạn đã cài Android Studio nhưng chưa mở lên lần đầu để hoàn tất trình hướng dẫn cài đặt (`Setup Wizard`), nên Android SDK chưa được tải về máy. | Mở Android Studio -> Cứ bấm **Next -> Standard -> Finish** để chương trình tự động tải bộ Android SDK cơ bản (khoảng 1.5GB) về thư mục mặc định (`C:\Users\<Tên_bạn>\AppData\Local\Android\Sdk`). |
| **`Running Gradle task 'assembleDebug'...` xoay vòng vô tận (trên 10 phút không xong)** | Lần chạy đầu tiên Gradle phải tải các thư viện nhị phân khổng lồ từ máy chủ Google/Maven. Nếu mạng Wifi của bạn bị chặn cổng hoặc tốc độ quốc tế chậm, Gradle sẽ bị treo ngầm. | **Bước 1:** Nhấn `Ctrl + C` để hủy lệnh hiện tại.<br>**Bước 2:** Mở Terminal chạy lệnh `flutter clean`.<br>**Bước 3:** Đảm bảo mạng Internet ổn định (hoặc bật 4G/VPN) rồi chạy lại `flutter run --verbose` để quan sát tiến trình tải. |
| **`No supported devices connected` khi gõ lệnh `flutter run`** | Máy ảo AVD chưa được khởi động lên, HOẶC điện thoại thật cắm cáp USB nhưng **chưa bật Gỡ lỗi USB (`USB Debugging`)** trong Tùy chọn nhà phát triển. | **Với máy ảo:** Mở Android Studio -> Virtual Device Manager -> Bấm nút Play bật máy ảo trước.<br>**Với máy thật:** Rút cáp ra cắm lại, nhìn trên màn hình điện thoại bấm chọn **"Cho phép gỡ lỗi USB" (`Allow USB Debugging`)**. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Hướng dẫn cài đặt Flutter SDK chính thức cho Windows:** [https://docs.flutter.dev/get-started/install/windows](https://docs.flutter.dev/get-started/install/windows)
2. **Làm chủ cấu trúc Widget trong Flutter (`Introduction to Widgets`):** [https://docs.flutter.dev/ui/widgets-intro](https://docs.flutter.dev/ui/widgets-intro)
3. **Hiểu rõ cơ chế Hot Reload & Hot Restart:** [https://docs.flutter.dev/tools/hot-reload](https://docs.flutter.dev/tools/hot-reload)
4. **Cấu hình Android Studio & Trình giả lập (`Set up an Editor`):** [https://docs.flutter.dev/get-started/editor](https://docs.flutter.dev/get-started/editor)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 01)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 01**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thay đổi toàn bộ thông tin tĩnh trong widget WelcomeScreen (Họ tên, Mã số sinh viên, Lớp, Khóa) thành thông tin thật của cá nhân sinh viên. Cập nhật seedColor trong ThemeData thành màu yêu thích của sinh viên (ví dụ: Colors.deepPurple hoặc Colors.indigo).
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Bổ sung một FloatingActionButton ở góc dưới màn hình Scaffold. Khi bấm vào nút này, ứng dụng hiển thị một SnackBar với dòng chữ: "Khẳng định cam kết: Tôi [Họ và Tên] - [MSV] cam kết tự tay lập trình và bảo vệ bài tập Lab 01!".

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 01: ỨNG DỤNG DANH THIẾP LẬP TRÌNH VIÊN TƯƠNG TÁC ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Tự tạo một dự án Flutter mới hoàn toàn từ đầu (`flutter create`). Thiết kế giao diện Danh thiếp cá nhân độc đáo hiển thị: Avatar sinh viên (sử dụng `CircleAvatar`), Họ và tên thật, Mã số sinh viên, Lớp học, Chuyên ngành và Câu châm ngôn lập trình (`Slogan/Bio`).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Tự nghiên cứu sử dụng các widget `Wrap`, `Chip` hoặc `ActionChip` để hiển thị danh sách kỹ năng công nghệ (ví dụ: *Flutter, Dart, Git, REST API, SQLite, UI/UX Design*).
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Tự nghiên cứu tích hợp gói `url_launcher` (hoặc sử dụng `Uri.parse` / `Dialog` tương tác) để tạo 3 nút liên hệ nhanh bên dưới: Gọi điện thoại, Gửi Email tới địa chỉ trường `@e.tlu.edu.vn` và Mở trang cá nhân GitHub.

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 01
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 01: Thiết lập môi trường & Ứng dụng Hộ chiếu Lập trình viên () - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
