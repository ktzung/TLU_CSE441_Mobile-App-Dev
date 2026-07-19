# BÀI 10. TÍCH HỢP FIREBASE AUTHENTICATION & CLOUD FIRESTORE (`CLOUD BACKEND-AS-A-SERVICE`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Live Discussion Feed` - Bảng Thảo luận Ký túc xá Thời gian thực (`Real-time Cloud Social App`) tích hợp hệ thống xác thực định danh tài khoản **Firebase Authentication (`AuthGate Architecture`)** và đồng bộ hóa dòng tin nhắn thảo luận song phương tức thì trên nhiều điện thoại với **Cloud Firestore (`StreamBuilder & WebSockets`)**.

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "ĐÁM MÂY MA THUẬT VÀ CHIẾC CHÌA KHÓA ĐỊNH DANH"

> *"Khi bạn cất sổ sách vào tủ khóa SQLite của điện thoại, chỉ có một mình bạn đọc được. Nhưng khi bạn đặt chúng lên Đám mây Firebase, hàng nghìn sinh viên có thể cùng trò chuyện và nhìn thấy chữ viết của nhau trong cùng 1 phần nghìn giây!"*

Hãy tưởng tượng bạn được giao xây dựng một "Phòng trò chuyện Ký túc xá" (`Campus Live Chat`) để sinh viên TLU có thể trao đổi bài tập và thông báo mất đồ cho nhau. Nếu bạn dùng cơ sở dữ liệu `SQLite` (Bài 09), tin nhắn của sinh viên A sẽ nằm chết trên điện thoại của A, sinh viên B ở phòng bên cạnh sẽ chẳng bao giờ nhìn thấy được! Bạn cần một máy chủ trung tâm (`Central Server`).

Thế nhưng, việc tự dựng một máy chủ Backend, cài đặt CSDL, cấu hình bảo mật `HTTPS`, viết hệ thống mã hóa mật khẩu `SHA-256`, và duy trì kết nối mạng thời gian thực (`WebSockets`) cho 10.000 sinh viên là một công việc khổng lồ tốn hàng tháng trời của cả một đội ngũ kỹ sư!

Đó là lý do Google tạo ra **`Firebase` (`Backend-as-a-Service - BaaS`)** — chiếc đám mây ma thuật dành cho các lập trình viên di động hiện đại. Firebase cung cấp cho bạn 2 "siêu năng lực":

1. **Chiếc chìa khóa định danh bảo mật (`Firebase Authentication`):** Bạn không cần phải tự viết mã kiểm tra mật khẩu hay tạo Token đăng nhập. Firebase lo trọn gói từ A-Z! Chỉ với một dòng lệnh `signInWithEmailAndPassword(...)`, hệ thống sẽ trả về cho bạn một chiếc chìa khóa định danh tuyệt mật (`User ID`). Bạn đặt một **Cánh cổng gác (`AuthGate`)** ở ngay lối vào app: Ai có chìa khóa thì được mời vào màn hình Thảo luận, ai chưa có chìa khóa thì lập tức bị chặn ở màn hình Đăng nhập!
2. **Cuốn sổ liên lạc thời gian thực (`Cloud Firestore`):** Khác với máy chủ RESTful API truyền thống (Bài 08 - bạn phải tự kéo làm mới `Pull-to-Refresh` thì mới thấy tin mới), `Cloud Firestore` hoạt động như một dòng suối dữ liệu sống (`Data Stream`). Bất cứ khi nào sinh viên A gõ một tin nhắn và bấm Gửi, đám mây Firebase sẽ tự động đẩy (`push`) tin nhắn đó sang màn hình điện thoại của sinh viên B, C, D chỉ trong `0.1 giây` thông qua **`StreamBuilder`**! Không cần làm mới, không cần chờ đợi — mọi thứ diễn ra sống động ngay trước mắt!

Hôm nay, bạn sẽ chính thức đưa ứng dụng của mình bước lên Đám mây!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Kết nối Đám mây (`Firebase Core & Configuration`):** Cài đặt và tích hợp gói SDK Firebase (`firebase_core`) vào dự án Flutter thông qua công cụ cấu hình tự động `FlutterFire CLI`.
- **Quản lý Định danh (`Authentication AuthGate Architecture`):** Xây dựng luồng xác thực người dùng hoàn chỉnh với `firebase_auth`, theo dõi trạng thái đăng nhập thời gian thực (`authStateChanges`), hỗ trợ Đăng nhập và Đăng ký tài khoản mới.
- **Đồng bộ Thời gian thực (`Real-time Firestore Streams`):** Vận dụng thành thạo widget `StreamBuilder` để lắng nghe dữ liệu từ các Collection/Document của `cloud_firestore`, tự động vẽ lại UI ngay khi có tin nhắn mới.
- **Quy tắc Bảo mật (`Firestore Security Rules`):** Hiểu và thiết lập các quy tắc bảo mật cơ bản (`if request.auth != null`) để bảo vệ dữ liệu trên đám mây khỏi các truy cập trái phép.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA HIỂU BIẾT VÀ TÀI KHOẢN TRƯỚC KHI LÀM LAB**  
> Hãy chuẩn bị kỹ các điều kiện sau để không bị vướng mắc khi kết nối với Google Cloud:

1. **Tài khoản Google (`Gmail`):** Bạn bắt buộc phải có một tài khoản Google đang hoạt động để đăng nhập vào trang quản trị **Firebase Console** tại đường dẫn: `https://console.firebase.google.com`.
2. **Quy tắc phân biệt `FutureBuilder` vs `StreamBuilder`:**  
   - `FutureBuilder` (Bài 07, 08): Chỉ chạy và tải dữ liệu **ĐÚNG 01 LẦN DUY NHẤT** (ví dụ đọc cấu hình lúc mở app).
   - `StreamBuilder` (Bài 10): Mở một đường ống kết nối liên tục không bao giờ đóng (`Real-time Stream`). Cứ mỗi khi trên máy chủ Firebase có dữ liệu thay đổi, `StreamBuilder` lại tự động kích hoạt `build()` vẽ lại màn hình ngay tắp lự!
3. Khởi tạo sẵn project thực hành số 10 bằng lệnh: `flutter create cse441_lab10`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Bộ 3 Package cốt lõi của Firebase:**
  - `firebase_core: ^2.27.0` (Trái tim kết nối hệ thống).
  - `firebase_auth: ^4.17.8` (Cánh cổng xác thực người dùng).
  - `cloud_firestore: ^4.15.8` (Cơ sở dữ liệu thời gian thực).
- **Trình cấu hình CLI:** `firebase-tools` và `flutterfire_cli`.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Luồng Dữ liệu Thời gian thực (`UI Wireframe & Stream Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 10](../assets/images/lab_10_ui.png)


Ứng dụng **TLU Live Campus Forum (`cse441_lab10`)** sử dụng cơ chế `StreamBuilder` để lắng nghe mọi thay đổi từ Cloud Firestore theo thời gian thực và `FirebaseAuth` để quản lý phiên đăng nhập. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [☁️] DIỄN ĐÀN TRỰC TUYẾN TLU (FIREBASE)      [🚪 Out]|
+-------------------------------------------------------+
|                                                       |
|   STREAMBUILDER: LẮNG NGHE CLOUD FIRESTORE 0.1s       |
|   +-----------------------------------------------+   |
|   | [BÀI VIẾT TỪ SV K65] - nguyenb@tlu.edu.vn      |   |
|   |  💬 Thầy cô cho em hỏi lịch thi hết môn       |   |
|   |  CSE441 phòng nào ạ?                          |   |
|   |  🕒 2 phút trước          [❤️ Thích] [↩️ Trả lời] |   |
|   +-----------------------------------------------+   |
|   +-----------------------------------------------+   |
|   | [BÀI VIẾT TỪ GIẢNG VIÊN] - admin@tlu.edu.vn    |   |
|   |  📢 Lịch thi chính thức vào sáng Thứ 6 tuần  |   |
|   |  sau tại phòng máy T45 nhé các em!            |   |
|   |  🕒 Vừa xong             [❤️ Thích] [↩️ Trả lời] |   |
|   +-----------------------------------------------+   |
|                                                       |
|                                                ( + )  |
|                                           [Đăng bài]  |
+-------------------------------------------------------+
|  [=== REAL-TIME BAR ===] Đã kết nối Firebase Cloud   |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Luồng Kết nối Thời gian thực (`Mermaid Real-time Stream Diagram`)
```mermaid
sequenceDiagram
    autonumber
    actor UserA as 🧑‍💻 Sinh viên A (App Flutter)
    participant Auth as 🔐 Firebase Auth
    participant Cloud as ☁️ Cloud Firestore (Collection: 'posts')
    actor UserB as 👨‍🏫 Giảng viên B (App Flutter)

    Note over UserA,UserB: BƯỚC 1: XÁC THỰC & MỞ ĐƯỜNG ỐNG STREAMBUILDER
    UserA->>Auth: signInWithEmailAndPassword('nguyenb@tlu.edu.vn', ...)
    Auth-->>UserA: Trả về UserCredential (Đăng nhập thành công)
    UserA->>Cloud: StreamBuilder lắng nghe collection('posts').snapshots()
    UserB->>Cloud: StreamBuilder lắng nghe collection('posts').snapshots()

    Note over UserA,UserB: BƯỚC 2: GIẢNG VIÊN ĐĂNG BÀI -> UI CẢ 2 BÊN TỰ ĐỘNG CẬP NHẬT
    UserB->>Cloud: add({'content': 'Lịch thi vào sáng Thứ 6...', 'timestamp': ...})
    Cloud->>Cloud: Ghi vào CSDL Firestore Server tại Google Cloud
    Cloud-->>UserA: PUSH Snapshot mới qua đường ống WebSocket Stream
    Cloud-->>UserB: PUSH Snapshot mới qua đường ống WebSocket Stream
    UserA->>UserA: StreamBuilder tự động build() lại màn hình trong 0.1s!
    UserB->>UserB: StreamBuilder tự động build() lại màn hình trong 0.1s!
```

---

### Bước 1. Cấu hình Dự án Firebase trên Cloud Console

#### 1. Yêu cầu thực hiện
1. Truy cập `https://console.firebase.google.com`, bấm nút **Add project (Thêm dự án)** -> Đặt tên là `cse441-tlu-cloud` -> Bấm **Continue** -> Tắt Google Analytics (để tạo nhanh) -> Bấm **Create project**.
2. Khi dự án đã tạo xong, vào mục **Authentication** ở menu bên trái -> Bấm **Get started** -> Chọn tab **Sign-in method** -> Bấm chọn **Email/Password** -> Bật công tắc **Enable (Bật)** -> Bấm **Save**.
3. Tiếp tục vào mục **Firestore Database** ở menu bên trái -> Bấm **Create database** -> Chọn khu vực **nam5 (United States)** hoặc **asia-southeast1 (Singapore)** -> Chọn **Start in test mode (Chế độ thử nghiệm 30 ngày cho phép đọc/ghi)** -> Bấm **Enable**.

---

### Bước 2. Cài đặt `FlutterFire CLI` & Liên kết SDK vào Project Flutter

#### 1. Yêu cầu thực hiện
1. Mở Terminal tại thư mục `D:/CSE441_Flutter/cse441_lab10`, chạy các lệnh cài đặt package Firebase:
```powershell
flutter pub add firebase_core
flutter pub add firebase_auth
flutter pub add cloud_firestore
```
2. *(Lưu ý: Nếu lớp học đã được giảng viên cung cấp sẵn tệp cấu hình mẫu `firebase_options.dart`, hãy sao chép tệp đó vào thư mục `lib/` của dự án. Nếu tự cấu hình tại nhà, hãy chạy lệnh `flutterfire configure` để liên kết tự động)*.

3. Mở tệp `lib/main.dart`, khởi tạo kết nối Firebase trước khi khởi chạy ứng dụng:
```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'package:firebase_core/firebase_core.dart';
import 'firebase_options.dart'; // Tệp tự động tạo bởi FlutterFire CLI
import 'ui/auth_gate.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  
  // KHỞI TẠO KẾT NỐI VỚI ĐÁM MÂY FIREBASE
  await Firebase.initializeApp(
    options: DefaultFirebaseOptions.currentPlatform,
  );

  runApp(const Lab10CloudApp());
}

class Lab10CloudApp extends StatelessWidget {
  const Lab10CloudApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Cloud Discussion',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const AuthGate(),
    );
  }
}
```

---

### Bước 3. Xây dựng Cánh Cổng Định Danh (`AuthGate Widget`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/auth_gate.dart`. Đây là "Người lính gác cổng" thông minh: nó sử dụng `StreamBuilder` để lắng nghe dòng chảy trạng thái từ `FirebaseAuth.instance.authStateChanges()`. Nếu sinh viên chưa có chìa khóa (`snapshot.data == null`), nó mở ra Màn hình Đăng nhập. Nếu đã đăng nhập thành công, nó mở toang cánh cửa dẫn vào Bảng thảo luận KTX:

#### 2. Mã nguồn `AuthGate`
```dart
// Tệp: lib/ui/auth_gate.dart
import 'package:flutter/material.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'login_screen.dart';
import 'discussion_feed_screen.dart';

class AuthGate extends StatelessWidget {
  const AuthGate({super.key});

  @override
  Widget build(BuildContext context) {
    // STREAMBUILDER LẮNG NGHE TRẠNG THÁI ĐĂNG NHẬP THỜI GIAN THỰC
    return StreamBuilder<User?>(
      stream: FirebaseAuth.instance.authStateChanges(),
      builder: (context, snapshot) {
        // 1. ĐANG KIỂM TRA TRẠNG THÁI LƯU TRỮ
        if (snapshot.connectionState == ConnectionState.waiting) {
          return const Scaffold(
            body: Center(child: CircularProgressIndicator(color: Colors.teal)),
          );
        }

        // 2. NẾU CHƯA ĐĂNG NHẬP -> CHUYỂN VỀ MÀN HÌNH LOGIN
        if (!snapshot.hasData || snapshot.data == null) {
          return const LoginScreen();
        }

        // 3. NẾU ĐÃ CÓ CHÌA KHÓA ĐỊNH DANH -> MỜI VÀO BẢNG THẢO LUẬN
        return DiscussionFeedScreen(currentUser: snapshot.data!);
      },
    );
  }
}
```

---

### Bước 4. Xây dựng Màn hình Đăng nhập / Đăng ký (`LoginScreen`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/login_screen.dart`. Màn hình này cho phép sinh viên nhập Email Thủy Lợi và Mật khẩu để thực hiện 2 thao tác: `signInWithEmailAndPassword` (Đăng nhập) hoặc `createUserWithEmailAndPassword` (Đăng ký tài khoản mới):

#### 2. Mã nguồn `LoginScreen`
```dart
// Tệp: lib/ui/login_screen.dart
import 'package:flutter/material.dart';
import 'package:firebase_auth/firebase_auth.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();
  
  bool _isRegistering = false; // Chế độ: Đăng nhập hay Đăng ký
  bool _isLoading = false;
  String _errorMessage = '';

  @override
  void dispose() {
    _emailController.dispose();
    _passwordController.dispose();
    super.dispose();
  }

  // Phương thức xác thực Firebase
  Future<void> _authenticate() async {
    final email = _emailController.text.trim();
    final password = _passwordController.text.trim();

    if (email.isEmpty || password.length < 6) {
      setState(() => _errorMessage = 'Vui lòng nhập Email và Mật khẩu từ 6 ký tự trở lên!');
      return;
    }

    setState(() {
      _isLoading = true;
      _errorMessage = '';
    });

    try {
      if (_isRegistering) {
        // ĐĂNG KÝ TÀI KHOẢN MỚI TRÊN FIREBASE
        await FirebaseAuth.instance.createUserWithEmailAndPassword(
          email: email,
          password: password,
        );
      } else {
        // ĐĂNG NHẬP VỚI TÀI KHOẢN CÓ SẴN
        await FirebaseAuth.instance.signInWithEmailAndPassword(
          email: email,
          password: password,
        );
      }
      // Lưu ý: Không cần gọi Navigator.push ở đây! AuthGate lắng nghe Stream sẽ tự động chuyển màn hình!
    } on FirebaseAuthException catch (e) {
      setState(() {
        if (e.code == 'user-not-found') {
          _errorMessage = 'Không tìm thấy tài khoản với Email này!';
        } else if (e.code == 'wrong-password') {
          _errorMessage = 'Mật khẩu không chính xác!';
        } else if (e.code == 'email-already-in-use') {
          _errorMessage = 'Email này đã được sử dụng bởi một tài khoản khác!';
        } else {
          _errorMessage = 'Lỗi xác thực: ${e.message}';
        }
      });
    } catch (e) {
      setState(() => _errorMessage = 'Lỗi hệ thống: $e');
    } finally {
      if (mounted) setState(() => _isLoading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.teal.shade700,
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(24),
            child: Card(
              elevation: 8,
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
              child: Padding(
                padding: const EdgeInsets.all(28),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    const Icon(Icons.cloud_done_rounded, size: 64, color: Colors.teal),
                    const SizedBox(height: 12),
                    const Text(
                      'TLU CLOUD PORTAL',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 22, fontWeight: FontWeight.w900, color: Colors.black87),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      _isRegistering ? 'Đăng ký tài khoản Ký túc xá mới' : 'Đăng nhập bằng Email sinh viên TLU',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 13, color: Colors.grey.shade600),
                    ),
                    const SizedBox(height: 24),

                    // Thông báo lỗi nếu có
                    if (_errorMessage.isNotEmpty)
                      Container(
                        padding: const EdgeInsets.all(12),
                        margin: const EdgeInsets.only(bottom: 16),
                        decoration: BoxDecoration(color: Colors.red.shade50, borderRadius: BorderRadius.circular(12), border: Border.all(color: Colors.red.shade300)),
                        child: Text(_errorMessage, style: TextStyle(color: Colors.red.shade900, fontSize: 13, fontWeight: FontWeight.bold)),
                      ),

                    // Ô nhập Email
                    TextField(
                      controller: _emailController,
                      keyboardType: TextInputType.emailAddress,
                      decoration: const InputDecoration(labelText: 'Email Thủy Lợi (*)', prefixIcon: Icon(Icons.email_rounded), border: OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(12)))),
                    ),
                    const SizedBox(height: 16),

                    // Ô nhập Mật khẩu
                    TextField(
                      controller: _passwordController,
                      obscureText: true,
                      decoration: const InputDecoration(labelText: 'Mật khẩu (>= 6 ký tự) (*)', prefixIcon: Icon(Icons.lock_rounded), border: OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(12)))),
                    ),
                    const SizedBox(height: 24),

                    // Nút Đăng nhập / Đăng ký
                    ElevatedButton(
                      onPressed: _isLoading ? null : _authenticate,
                      style: ElevatedButton.styleFrom(padding: const EdgeInsets.symmetric(vertical: 16), backgroundColor: Colors.teal, foregroundColor: Colors.white, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12))),
                      child: _isLoading
                          ? const SizedBox(width: 24, height: 24, child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2))
                          : Text(_isRegistering ? 'ĐĂNG KÝ TÀI KHOẢN' : 'ĐĂNG NHẬP NGAY', style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
                    ),
                    const SizedBox(height: 16),

                    // Chuyển đổi chế độ Đăng nhập <-> Đăng ký
                    TextButton(
                      onPressed: () => setState(() => _isRegistering = !_isRegistering),
                      child: Text(
                        _isRegistering ? 'Đã có tài khoản? Quay lại Đăng nhập' : 'Chưa có tài khoản? Đăng ký mới tại đây',
                        style: const TextStyle(fontWeight: FontWeight.bold, color: Colors.teal),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
```

---

### Bước 5. Xây dựng Bảng Thảo luận Thời gian thực (`DiscussionFeedScreen` với `Firestore Stream`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/discussion_feed_screen.dart`. Màn hình này kết nối tới bộ sưu tập `'campus_messages'` trên Cloud Firestore, hiển thị danh sách tin nhắn bằng `StreamBuilder`, có ô nhập văn bản để đẩy tin nhắn mới (`add()`), và cho phép Đăng xuất (`signOut()`):

#### 2. Mã nguồn `DiscussionFeedScreen`
```dart
// Tệp: lib/ui/discussion_feed_screen.dart
import 'package:flutter/material.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:cloud_firestore/cloud_firestore.dart';

class DiscussionFeedScreen extends StatefulWidget {
  final User currentUser;
  const DiscussionFeedScreen({super.key, required this.currentUser});

  @override
  State<DiscussionFeedScreen> createState() => _DiscussionFeedScreenState();
}

class _DiscussionFeedScreenState extends State<DiscussionFeedScreen> {
  final _messageController = TextEditingController();
  final _firestore = FirebaseFirestore.instance;

  @override
  void dispose() {
    _messageController.dispose();
    super.dispose();
  }

  // Đẩy một tin nhắn mới lên Cloud Firestore
  Future<void> _sendMessage() async {
    final text = _messageController.text.trim();
    if (text.isEmpty) return;

    _messageController.clear(); // Xóa trắng ô gõ ngay lập tức

    await _firestore.collection('campus_messages').add({
      'text': text,
      'senderEmail': widget.currentUser.email ?? 'Ẩn danh',
      'timestamp': FieldValue.serverTimestamp(), // Giờ chuẩn từ máy chủ Google
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: Column(
          children: [
            const Text('THẢO LUẬN KÝ TÚC XÁ TLU', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
            Text('Đang online: ${widget.currentUser.email}', style: const TextStyle(fontSize: 12, color: Colors.white70)),
          ],
        ),
        backgroundColor: Colors.teal,
        foregroundColor: Colors.white,
        centerTitle: true,
        actions: [
          // NÚT ĐĂNG XUẤT
          IconButton(
            icon: const Icon(Icons.logout_rounded),
            tooltip: 'Đăng xuất tài khoản',
            onPressed: () async {
              await FirebaseAuth.instance.signOut();
              // AuthGate sẽ tự động bắt được Stream rỗng và đưa về LoginScreen!
            },
          ),
        ],
      ),
      body: Column(
        children: [
          // 1. STREAMBUILDER: LẮNG NGHE DÒNG CHẢY DỮ LIỆU THỜI GIAN THỰC TỪ FIRESTORE
          Expanded(
            child: StreamBuilder<QuerySnapshot>(
              stream: _firestore
                  .collection('campus_messages')
                  .orderBy('timestamp', descending: true) // Tin nhắn mới nhất cuộn lên đầu
                  .snapshots(),
              builder: (context, snapshot) {
                if (snapshot.connectionState == ConnectionState.waiting) {
                  return const Center(child: CircularProgressIndicator(color: Colors.teal));
                }

                if (snapshot.hasError) {
                  return Center(child: Text('Lỗi kết nối Firestore: ${snapshot.error}', style: const TextStyle(color: Colors.red)));
                }

                final messages = snapshot.data?.docs ?? [];
                if (messages.isEmpty) {
                  return const Center(
                    child: Text('Chưa có tin nhắn nào trong phòng thảo luận.\nHãy là người gửi tin nhắn đầu tiên!'),
                  );
                }

                return ListView.builder(
                  reverse: true, // Cuộn từ dưới lên theo phong cách Chat
                  padding: const EdgeInsets.all(16),
                  itemCount: messages.length,
                  itemBuilder: (context, index) {
                    final data = messages[index].data() as Map<String, dynamic>;
                    final text = data['text'] as String? ?? '';
                    final sender = data['senderEmail'] as String? ?? 'Ẩn danh';
                    final isMe = sender == widget.currentUser.email;

                    return Align(
                      alignment: isMe ? Alignment.centerRight : Alignment.centerLeft,
                      child: Container(
                        margin: const EdgeInsets.only(bottom: 12),
                        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
                        decoration: BoxDecoration(
                          color: isMe ? Colors.teal : Colors.white,
                          borderRadius: BorderRadius.circular(18),
                          boxShadow: const [BoxShadow(color: Colors.black12, blurRadius: 4, offset: Offset(0, 2))],
                        ),
                        child: Column(
                          crossAxisAlignment: isMe ? CrossAxisAlignment.end : CrossAxisAlignment.start,
                          children: [
                            if (!isMe)
                              Text(sender, style: TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.teal.shade800)),
                            if (!isMe) const SizedBox(height: 4),
                            Text(
                              text,
                              style: TextStyle(fontSize: 15, color: isMe ? Colors.white : Colors.black87),
                            ),
                          ],
                        ),
                      ),
                    );
                  },
                );
              },
            ),
          ),

          // 2. THANH NHẬP LIỆU GỬI TIN NHẮN
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
            color: Colors.white,
            child: Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _messageController,
                    decoration: const InputDecoration(
                      hintText: 'Gõ tin nhắn thảo luận...',
                      border: OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(24))),
                      contentPadding: EdgeInsets.symmetric(horizontal: 18, vertical: 12),
                    ),
                    onSubmitted: (_) => _sendMessage(),
                  ),
                ),
                const SizedBox(width: 8),
                CircleAvatar(
                  radius: 24,
                  backgroundColor: Colors.teal,
                  child: IconButton(
                    icon: const Icon(Icons.send_rounded, color: Colors.white, size: 20),
                    onPressed: _sendMessage,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Cánh cổng `AuthGate` kiểm tra thấy chưa đăng nhập -> Màn hình `LoginScreen` xuất hiện.  
> - Bấm **"Đăng ký mới tại đây"**, nhập email `2251172@tlu.edu.vn` và mật khẩu `123456` -> Bấm **[ĐĂNG KÝ TÀI KHOẢN]**.  
> - Ngay lập tức, `AuthGate` tự động mở ra Bảng thảo luận! Gõ tin nhắn: *"Chào mọi người, mình là A K68 vừa gia nhập Cloud!"* -> Bấm Gửi. Tin nhắn hiện lên khung chat màu xanh Teal chỉ trong 0.1 giây!  
> **Thử nghiệm phép thuật Đám mây:** Mở thêm một máy ảo khác (hoặc mở Firebase Console trên trình duyệt Web) gõ tin nhắn phản hồi -> Ngay lập tức trên điện thoại của bạn, tin nhắn mới tự động trượt lên màn hình mà không cần chạm hay kéo làm mới!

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
Thêm chức năng **"Xóa tin nhắn của chính mình"**. Trong `ListView.builder` của màn hình Thảo luận, kiểm tra nếu `isMe == true`, hãy cho phép sinh viên giữ lâu ngón tay (`onLongPress`) vào bong bóng tin nhắn để hiện Hộp thoại hỏi: *"Bạn có muốn xóa tin nhắn này không?"* Nếu chọn **Có**, gọi lệnh xóa Document trên Firestore: `await _firestore.collection('campus_messages').doc(messages[index].id).delete();`!

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu và triển khai **Quy tắc bảo mật Firestore (`Security Rules`)**. Mở tab **Rules** trên trang quản trị Firebase Console, sửa quy tắc mặc định thành:
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /campus_messages/{messageId} {
      // Chỉ cho phép sinh viên ĐÃ ĐĂNG NHẬP mới được đọc và gửi tin nhắn
      allow read, create: if request.auth != null;
      // Chỉ cho phép người gửi tin nhắn mới có quyền xóa tin nhắn của chính họ
      allow delete: if request.auth.token.email == resource.data.senderEmail;
    }
  }
}
```
Kiểm chứng xem khi chưa đăng nhập, ứng dụng có bị Firebase từ chối truy cập không!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm BaaS:** Sự khác biệt cốt lõi giữa việc gọi một API RESTful (Bài 08) và việc kết nối `StreamBuilder` với `Cloud Firestore` là gì? Tại sao Firestore lại có thể tự động đẩy dữ liệu mới xuống điện thoại mà không cần sinh viên phải kéo trượt màn hình (`Pull-to-Refresh`)?
2. **Kiến trúc `AuthGate`:** Giải thích cơ chế hoạt động của `StreamBuilder<User?>` lắng nghe `FirebaseAuth.instance.authStateChanges()`. Khi sinh viên bấm nút `signOut()` ở trên `AppBar` của màn hình Thảo luận, điều gì xảy ra ở dưới nền khiến màn hình Đăng nhập tự động quay trở lại?
3. **Bảo mật Đám mây:** Tại sao chúng ta **KHÔNG BAO GIỜ** được phép đặt quy tắc bảo mật Firestore ở chế độ mở toang: `allow read, write: if true;` khi phát hành ứng dụng thực tế ra chợ ứng dụng (`Production Release`)?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab10.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab10/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_firebase_auth_console.png`: Ảnh chụp màn hình quản trị **Firebase Console -> Authentication -> Users** hiển thị rõ tài khoản email `2251172@tlu.edu.vn` bạn vừa đăng ký thành công.
- [ ] `02_firestore_data_stream.png`: Ảnh chụp màn hình **Firestore -> Data** hiển thị bộ sưu tập `campus_messages` chứa các tin nhắn với thuộc tính `text`, `senderEmail`, `timestamp`.
- [ ] `03_realtime_chat_ui.png`: Ảnh chụp màn hình ứng dụng đang hoạt động với ít nhất 03 bong bóng tin nhắn song phương trên giao diện.
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`FirebaseException ([core/no-app] No Firebase App '[DEFAULT]' has been created...)`** | Bạn gọi các lệnh `FirebaseAuth` hoặc `FirebaseFirestore` ngay lúc khởi động mà **quên chưa chạy lệnh `await Firebase.initializeApp(...)`** trong `main()`. | Đảm bảo `WidgetsFlutterBinding.ensureInitialized();` và `await Firebase.initializeApp();` nằm ở dòng đầu tiên của `main()` trước khi `runApp()`. |
| **`[cloud_firestore/permission-denied] The caller does not have permission to execute the specified operation`** | Quy tắc bảo mật Firestore (`Rules`) của bạn đang ở chế độ khóa kín (`allow read, write: if false;`), hoặc bạn chưa đăng nhập mà đã cố truy vấn dữ liệu. | Mở Firebase Console -> Firestore -> tab **Rules** -> Đổi tạm thành `allow read, write: if request.auth != null;` rồi bấm **Publish (Xuất bản)**. |
| **Gõ tin nhắn bấm Gửi nhưng bị báo lỗi `FieldValue.serverTimestamp()` trả về `null` trong vài mili-giây đầu tiên** | Thời điểm vừa gửi xong, máy chủ Google cần khoảng `0.1 giây` để đóng dấu thời gian. Nếu trong `StreamBuilder` bạn ép kiểu thời gian ngay mà không kiểm tra `null`, app sẽ bị crash! | Khi đọc `timestamp` trong `build()`, luôn có giá trị dự phòng an toàn: `final timestamp = data['timestamp'] as Timestamp? ?? Timestamp.now();`. |
| **Lỗi `PlatformException(sign_in_failed, com.google.android.gms.common.api.ApiException: 10: ...)` (nếu dùng Google Sign-In)** | Bạn chưa thêm mã vân tay bảo mật SHA-1 của máy tính (`debug.keystore`) vào trang cài đặt dự án trên Firebase Console. | Mở Terminal chạy `cd android && ./gradlew signingReport`, copy chuỗi **SHA1** dán vào mục Project Settings trên Firebase Console rồi tải lại `google-services.json`. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Làm chủ Firebase cho Flutter (`FlutterFire Official Guide`):** [https://firebase.flutter.dev/docs/overview](https://firebase.flutter.dev/docs/overview)
2. **Xác thực người dùng với Firebase Authentication:** [https://firebase.flutter.dev/docs/auth/overview](https://firebase.flutter.dev/docs/auth/overview)
3. **Cơ sở dữ liệu thời gian thực Cloud Firestore (`Get Started`):** [https://firebase.flutter.dev/docs/firestore/usage](https://firebase.flutter.dev/docs/firestore/usage)
4. **Quy tắc bảo mật Firestore và phân quyền (`Security Rules`):** [https://firebase.google.com/docs/firestore/security/get-started](https://firebase.google.com/docs/firestore/security/get-started)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 10)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 10**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm tính năng "Đăng ký tài khoản sinh viên mới (Sign Up)" với phương thức FirebaseAuth.instance.createUserWithEmailAndPassword(email: ..., password: ...). Ràng buộc bắt buộc địa chỉ email đăng ký phải có đuôi @e.tlu.edu.vn hoặc @tlu.edu.vn.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Ngay sau khi đăng nhập thành công, kiểm tra và tự động tạo/cập nhật một hồ sơ người dùng (Document) trong Cloud Firestore tại collection users/{uid}, lưu các trường: email, fullName, studentId và lastLoginTimestamp (FieldValue.serverTimestamp()). Đọc dữ liệu từ Firestore và hiển thị lời chào "Chào mừng quay lại, [fullName] ([studentId])" trên trang Home.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 10: MẠNG XÃ HỘI CHIA SẺ TÀI LIỆU & HỎI ĐÁP ĐHTL ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Xây dựng nền tảng Hỏi đáp học tập kết nối đám mây sử dụng hệ sinh thái Firebase. Thực hiện xác thực người dùng bảo mật với `Firebase Authentication` (tích hợp Đăng nhập/Đăng ký bằng Email & Mật khẩu, có ràng buộc định danh sinh viên).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Sử dụng `Cloud Firestore` để lưu trữ câu hỏi và bài viết thảo luận theo cấu trúc bộ sưu tập `questions/{questionId}`. Sử dụng `StreamBuilder` để lắng nghe dữ liệu thời gian thực (`Real-time Snapshots`): Khi có một sinh viên khác đăng câu hỏi mới hoặc trả lời, giao diện lập tức tự động cập nhật mà không cần kéo làm mới màn hình.
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Tích hợp tính năng `Thả tim / Đồng tình (`Upvote/Like`)` cho từng câu trả lời: Khi bấm nút Upvote, sử dụng `FieldValue.increment(1)` trên Firestore để tăng số lượt bình chọn một cách đồng thời, bảo đảm không bị xung đột dữ liệu khi nhiều sinh viên cùng thao tác!

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 10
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 10: Đăng nhập Campus Portal — Firebase Authentication & Cloud Firestore - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
