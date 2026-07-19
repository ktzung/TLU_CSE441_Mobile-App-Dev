# BÀI 04. BIỂU MẪU, KIỂM TRA HỢP LỆ DỮ LIỆU & ĐA NGÔNG NGỮ (`FORM & VALIDATION`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Club Registration Form` - Biểu mẫu Đăng ký Tham gia Câu lạc bộ Sinh viên TLU (`Student Club Registration App`) tích hợp bộ kiểm tra hợp lệ dữ liệu chặt chẽ (`Real-time Validation`), giải phóng bộ nhớ `Controller`, và hỗ trợ chuyển đổi đa ngôn ngữ Việt - Anh (`i18n / l10n`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "NGƯỜI BẢO VỆ KỸ TÍNH Ở CỔNG TRƯỜNG VÀ TỜ ĐƠN ĐĂNG KÝ"

> *"Đừng bao giờ tin tưởng tuyệt đối vào dữ liệu do người dùng nhập vào. Hãy đặt một người bảo vệ khắt khe ở ngay ngưỡng cửa ứng dụng của bạn!"*

Hãy tưởng tượng bạn đang tổ chức ngày hội tuyển thành viên mới cho Câu lạc bộ Tin học & Phần mềm của Đại học Thủy Lợi (`TLU IT Club`). Bạn đặt một chiếc bàn tiếp nhận hồ sơ với những tờ đơn đăng ký giấy. Điều gì sẽ xảy ra nếu bạn cho phép sinh viên tự do nộp đơn mà không ai kiểm tra?

- Có người quên điền Họ và tên, chỉ để lại mỗi tờ giấy trắng!
- Có người ghi số điện thoại là `"ABC-XYZ-123"`.
- Có người ghi địa chỉ email là `"nguyenvanatlu.edu.vn"` (quên mất dấu `@`).
- Khi bạn cầm cọc giấy 500 tờ về phòng máy và nhập vào hệ thống cơ sở dữ liệu trường... toàn bộ hệ thống bị treo cứng vì lỗi dữ liệu sai định dạng (`Bad Data Crash`)!

Để ngăn chặn thảm họa đó, bạn quyết định thuê một **"Người bảo vệ kỹ tính" (Chính là lớp `Form` và `Validator` trong Flutter)** đứng ngay tại bàn nộp đơn. Người bảo vệ này cầm trên tay một chiếc kính lúp (`TextEditingController`), quan sát từng nét chữ sinh viên viết. Nếu sinh viên vừa bỏ trống trường tên hoặc viết sai định dạng email, người bảo vệ lập tức thổi còi, hiện lên dòng chữ đỏ cảnh báo ngay dưới ô nhập liệu: *" [!] Vui lòng nhập địa chỉ email Thủy Lợi hợp lệ!"*. Đồng thời, chiếc cọc chắn ngang đường (`FormKey.currentState!.validate()`) sẽ đóng chặt, không cho tờ đơn gửi đi cho đến khi mọi lỗi được sửa hoàn hảo.

Hôm nay, bạn sẽ học cách huấn luyện "Người bảo vệ kỹ tính" cho ứng dụng của mình và xây dựng biểu mẫu đăng ký chuyên nghiệp đạt chuẩn quốc tế!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Xây dựng Biểu mẫu Động (`Dynamic Forms`):** Vận dụng thành thạo `TextFormField`, các bộ điều khiển dữ liệu (`TextEditingController`), và quản lý trạng thái chọn đa dạng với `DropdownButtonFormField`, `Radio`, `Checkbox`.
- **Huấn luyện Người bảo vệ (`Form Validation Mastery`):** Triển khai `GlobalKey<FormState>` để kích hoạt kiểm tra hợp lệ toàn bộ biểu mẫu cùng lúc (`Validate All`), viết hàm kiểm tra định dạng chính quy (`Regex Email/Phone Validation`).
- **Quản lý Bộ nhớ An toàn (`Memory Leak Prevention`):** Hiểu rõ chu trình sống của `Controller` và thực hiện giải phóng tài nguyên bắt buộc tại hàm `dispose()`.
- **Bản địa hóa & Đa ngôn ngữ (`i18n & l10n`):** Tích hợp `flutter_localizations`, xây dựng từ điển từ vựng song ngữ Việt - Anh và tạo nút chuyển đổi ngôn ngữ tức thì (`Real-time Language Switcher`).

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA KIẾN THỨC BẮT BUỘC TRƯỚC KHI LÀM LAB**  
> Hãy ghi nhớ 3 nguyên tắc sống còn khi làm việc với Form trong Flutter:

1. **Khác biệt giữa `TextField` và `TextFormField`:**  
   - `TextField` là ô nhập văn bản đơn lẻ cơ bản.
   - `TextFormField` là phiên bản nâng cấp của `TextField` được tích hợp sẵn cổng kết nối với `Form` và thuộc tính `validator: (value) { ... }`. Khi bạn muốn kiểm tra lỗi tự động, **BẮT BUỘC PHẢI DÙNG `TextFormField`**.
2. **Quy tắc Giải phóng Bộ nhớ (`Dispose Rule`):** Bất cứ khi nào bạn khởi tạo `final _myController = TextEditingController();`, bạn **BẮT BUỘC** phải viết hàm `dispose()` ở cuối `StatefulWidget` để hủy nó khi rời khỏi màn hình. Nếu quên, ứng dụng sẽ bị rò rỉ bộ nhớ RAM nghiêm trọng (`Memory Leak`).
3. Khởi tạo sẵn project thực hành số 04 bằng lệnh: `flutter create cse441_lab04`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Đa ngôn ngữ chính thức:** `flutter_localizations` (tích hợp sẵn trong SDK) và `intl: ^0.19.0`.
- **Thiết bị chạy thử:** Android Emulator hoặc điện thoại thật có bàn phím ảo hiển thị mượt mà.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Cây Kiến trúc Khung (`UI Wireframe & Scaffold Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 04](../assets/images/lab_04_ui.png)


Ứng dụng **TLU Multi-tab Portal (`cse441_lab04`)** là mô hình Cổng thông tin Sinh viên Thủy Lợi toàn diện. Dưới đây là sơ đồ trực quan của khung xương `Scaffold`, cấu trúc `TabBar` ngang và thanh điều hướng dưới đáy `BottomNavigationBar`:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR & TAB BAR ===]                          |
|  [☰]  CỔNG THÔNG TIN SINH VIÊN TLU              [🌐]  |
|  +-------------------------------------------------+  |
|  | [📰 Bảng tin]  | [📋 Đăng ký TC] | [💬 Hỗ trợ]  |  |
|  +-------------------------------------------------+  |
+-------------------------------------------------------+
|                                                       |
|   TAB 1: BẢNG TIN KHUÔN VIÊN TLU (`TabBarView`)       |
|   +-----------------------------------------------+   |
|   | [CARD BÀI VIẾT NỔI BẬT]                       |   |
|   |  📣 Thông báo học bổng Khuyến khích HK II    |   |
|   |  Khoa CNTT - Ngày 14/07/2026                  |   |
|   +-----------------------------------------------+   |
|   | [CARD BÀI VIẾT TIẾP THEO]                     |   |
|   |  ⚽ Giải bóng đá Sinh viên TLU Cup 2026       |   |
|   +-----------------------------------------------+   |
|                                                       |
|                                                ( + )  |
|                                           [Floating]  |
+-------------------------------------------------------+
|  [=== BOTTOM NAVIGATION BAR ===]                      |
|   (o) Trang chủ       ( ) Học phần       ( ) Tài khoản |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Cây Kiến trúc Khung xương (`Mermaid Scaffold Architecture`)
```mermaid
graph TD
    A[DefaultTabController : length 3] --> B[Scaffold : Main Skeleton]
    
    B -->|appBar| C[AppBar]
    C --> C1[Title: CỔNG THÔNG TIN TLU]
    C --> C2[bottom: TabBar 3 Tabs]
    
    B -->|drawer| D[Drawer : Left Menu]
    D --> D1[UserAccountsDrawerHeader : Avatar & Email]
    D --> D2[ListTile: Cài đặt & Đăng xuất]
    
    B -->|body| E[TabBarView : 3 Screen Views]
    E --> E1[Tab 1: CampusNewsFeedScreen]
    E --> E2[Tab 2: CourseRegistrationFormScreen]
    E --> E3[Tab 3: SupportChatScreen]
    
    B -->|bottomNavigationBar| F[BottomNavigationBar]
    F --> F1[Item 1: Trang chủ]
    F --> F2[Item 2: Học phần]
    F --> F3[Item 3: Tài khoản]
    
    B -->|floatingActionButton| G[FloatingActionButton: + Mới]
    
    style A fill:#006666,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#008080,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#e6f2f2,stroke:#006666,stroke-width:2px
    style E fill:#fff,stroke:#008080,stroke-width:2px
    style F fill:#fff8e7,stroke:#ff9900,stroke-width:2px
```

---

### Bước 1. Cài đặt Package Đa ngôn ngữ (`i18n Setup`)

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab04` trên VS Code.
2. Mở Terminal, chạy lệnh thêm bộ công cụ bản địa hóa của Flutter:
```powershell
flutter pub add flutter_localizations --sdk=flutter
flutter pub add intl
```
3. Kiểm tra tệp `pubspec.yaml`, đảm bảo đã xuất hiện `flutter_localizations` bên dưới phần `dependencies`.

---

### Bước 2. Xây dựng Từ điển Song ngữ (`Language Dictionary Class`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/utils/app_localizations.dart`. Lớp này hoạt động như một cuốn từ điển thông minh, tự động trả về chuỗi văn bản tiếng Việt (`vi`) hoặc tiếng Anh (`en`) tùy thuộc vào ngôn ngữ đang được chọn:

#### 2. Mã nguồn `AppLocalizations`
```dart
// Tệp: lib/utils/app_localizations.dart
import 'package:flutter/material.dart';

class AppLocalizations {
  final Locale locale;
  AppLocalizations(this.locale);

  // Từ điển song ngữ Việt - Anh
  static const Map<String, Map<String, String>> _localizedValues = {
    'en': {
      'app_title': 'TLU CLUB REGISTRATION',
      'fullname_label': 'Full Name (*)',
      'fullname_hint': 'Enter your full name (e.g. John Doe)',
      'fullname_error': 'Please enter your full name (at least 3 characters)',
      'email_label': 'University Email (*)',
      'email_hint': 'e.g. 2251172@tlu.edu.vn',
      'email_error': 'Invalid TLU or standard email format!',
      'phone_label': 'Phone Number (*)',
      'phone_hint': 'e.g. 0987654321',
      'phone_error': 'Phone number must be exactly 10 digits!',
      'club_label': 'Select Preferred Club (*)',
      'experience_label': 'Coding Experience Level',
      'exp_beginner': 'Beginner (Fresher)',
      'exp_intermediate': 'Intermediate (1-2 years)',
      'exp_advanced': 'Advanced (Pro Developer)',
      'agree_terms': 'I agree to strictly follow all regulations of TLU Clubs (*)',
      'terms_error': 'You must agree to the club terms & conditions to proceed!',
      'submit_btn': 'SUBMIT REGISTRATION FORM',
      'reset_btn': 'RESET DATA',
      'success_title': 'REGISTRATION SUCCESSFUL!',
      'lang_vi': 'Tiếng Việt',
      'lang_en': 'English',
    },
    'vi': {
      'app_title': 'ĐĂNG KÝ CÂU LẠC BỘ TLU',
      'fullname_label': 'Họ và tên sinh viên (*)',
      'fullname_hint': 'Nhập họ tên đầy đủ (VD: Nguyễn Văn A)',
      'fullname_error': 'Vui lòng nhập họ và tên (tối thiểu 3 ký tự)',
      'email_label': 'Email trường / Cá nhân (*)',
      'email_hint': 'VD: 2251172@tlu.edu.vn',
      'email_error': 'Địa chỉ email không hợp lệ (cần có @ và tên miền)!',
      'phone_label': 'Số điện thoại liên hệ (*)',
      'phone_hint': 'VD: 0987654321',
      'phone_error': 'Số điện thoại hợp lệ phải bao gồm đúng 10 chữ số!',
      'club_label': 'Câu lạc bộ muốn gia nhập (*)',
      'experience_label': 'Trình độ & Kinh nghiệm Lập trình',
      'exp_beginner': 'Mới bắt đầu (Chưa có kinh nghiệm)',
      'exp_intermediate': 'Trung bình (Đã học 1-2 năm)',
      'exp_advanced': 'Thành thạo (Đã làm thực tế/Dự án)',
      'agree_terms': 'Tôi cam kết tuân thủ nghiêm túc nội quy Câu lạc bộ TLU (*)',
      'terms_error': 'Bạn bắt buộc phải đồng ý với nội quy CLB để tiếp tục!',
      'submit_btn': 'GỬI ĐƠN ĐĂNG KÝ NGAY',
      'reset_btn': 'LÀM MỚI BIỂU MẪU',
      'success_title': 'GHI NHẬN ĐƠN THÀNH CÔNG!',
      'lang_vi': 'Tiếng Việt',
      'lang_en': 'English',
    },
  };

  // Hàm tra cứu từ điển an toàn
  String translate(String key) {
    return _localizedValues[locale.languageCode]?[key] ?? key;
  }

  // Extension helper để gọi nhanh: context.loc.translate('...')
  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations) ?? AppLocalizations(const Locale('vi'));
  }
}
```

---

### Bước 3. Huấn luyện Người bảo vệ - Xây dựng Form Đăng ký Hoàn chỉnh

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/registration_form_screen.dart`. Biểu mẫu này chứa `GlobalKey<FormState>`, 3 bộ điều khiển `TextEditingController`, bộ kiểm tra chính quy (`Regex`) cho Email/Số điện thoại, và phương thức `dispose()` chuẩn mực:

#### 2. Mã nguồn `RegistrationFormScreen`
```dart
// Tệp: lib/ui/registration_form_screen.dart
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../utils/app_localizations.dart';

class RegistrationFormScreen extends StatefulWidget {
  final Locale currentLocale;
  final Function(Locale) onLocaleChanged;

  const RegistrationFormScreen({
    super.key,
    required this.currentLocale,
    required this.onLocaleChanged,
  });

  @override
  State<RegistrationFormScreen> createState() => _RegistrationFormScreenState();
}

class _RegistrationFormScreenState extends State<RegistrationFormScreen> {
  // 1. CHIẾC CHÌA KHÓA VÀNG BẢO VỆ FORM (GlobalKey)
  final _formKey = GlobalKey<FormState>();

  // 2. CÁC BỘ ĐIỀU KHIỂN DỮ LIỆU (Controllers)
  final _fullNameController = TextEditingController();
  final _emailController = TextEditingController();
  final _phoneController = TextEditingController();

  // Trạng thái các trường lựa chọn (Form State Variables)
  String _selectedClub = 'IT Club (Tin học & Phần mềm)';
  String _experienceLevel = 'Beginner';
  bool _agreeToTerms = false;

  final List<String> _tluClubs = [
    'IT Club (Tin học & Phần mềm)',
    'English Club (Tiếng Anh TLU-EC)',
    'Music Club (Âm nhạc & Nghệ thuật)',
    'Volunteer Club (Thanh niên Tình nguyện)',
    'Robotics & AI Club',
  ];

  @override
  void dispose() {
    // 3. QUY TẮC THÉP: BẮT BUỘC HỦY CONTROLLER KHI ĐÓNG MÀN HÌNH ĐỂ TRÁNH TRÀN RAM
    _fullNameController.dispose();
    _emailController.dispose();
    _phoneController.dispose();
    super.dispose();
  }

  // Hàm xử lý khi bấm nút Gửi Đơn
  void _submitRegistration(AppLocalizations loc) {
    // KÍCH HOẠT NGƯỜI BẢO VỆ: Gọi validate() kiểm tra đồng loạt toàn bộ ô nhập
    final bool isFormValid = _formKey.currentState!.validate();

    // Kiểm tra riêng điều khoản cam kết
    if (!_agreeToTerms) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Row(
            children: [
              const Icon(Icons.warning_amber_rounded, color: Colors.white),
              const SizedBox(width: 8),
              Expanded(child: Text(loc.translate('terms_error'), style: const TextStyle(fontWeight: FontWeight.bold))),
            ],
          ),
          backgroundColor: Colors.red.shade700,
          behavior: SnackBarBehavior.floating,
        ),
      );
      return;
    }

    if (!isFormValid) return; // Nếu có ô lỗi, lập tức dừng lại, không gửi đơn!

    // NẾU HỢP LỆ TOÀN BỘ -> HIỂN THỊ HỘP THOẠI NGHIỆM THU THÀNH CÔNG
    _showSuccessDialog(loc);
  }

  void _resetForm() {
    _formKey.currentState!.reset();
    _fullNameController.clear();
    _emailController.clear();
    _phoneController.clear();
    setState(() {
      _selectedClub = _tluClubs.first;
      _experienceLevel = 'Beginner';
      _agreeToTerms = false;
    });
  }

  void _showSuccessDialog(AppLocalizations loc) {
    showDialog(
      context: context,
      barrierDismissible: false,
      builder: (ctx) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: Row(
          children: [
            const Icon(Icons.check_circle_rounded, color: Colors.green, size: 30),
            const SizedBox(width: 10),
            Expanded(child: Text(loc.translate('success_title'), style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 17))),
          ],
        ),
        content: SingleChildScrollView(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            mainAxisSize: MainAxisSize.min,
            children: [
              Text('👤 ${loc.translate('fullname_label')}: ${_fullNameController.text.trim()}'),
              const SizedBox(height: 6),
              Text('📧 Email: ${_emailController.text.trim()}'),
              const SizedBox(height: 6),
              Text('📱 Phone: ${_phoneController.text.trim()}'),
              const SizedBox(height: 6),
              Text('🏷️ CLB: $_selectedClub', style: const TextStyle(fontWeight: FontWeight.bold, color: Colors.teal)),
              const SizedBox(height: 6),
              Text('🎯 Trình độ: $_experienceLevel'),
              const Divider(height: 24),
              const Text('Hồ sơ của bạn đã được ghi nhận vào hệ thống Campus TLU. Ban chủ nhiệm CLB sẽ liên hệ qua Email trong 24h tới!', style: TextStyle(fontStyle: FontStyle.italic, fontSize: 12)),
            ],
          ),
        ),
        actions: [
          ElevatedButton(
            onPressed: () {
              Navigator.pop(ctx);
              _resetForm();
            },
            style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
            child: const Text('HOÀN TẤT & ĐÓNG'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final loc = AppLocalizations(widget.currentLocale);

    return Scaffold(
      appBar: AppBar(
        title: Text(loc.translate('app_title'), style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
        actions: [
          // NÚT CHUYỂN ĐỔI NGÔN NGỮ (VI <-> EN)
          PopupMenuButton<String>(
            icon: const Icon(Icons.language_rounded, size: 26),
            tooltip: 'Đổi ngôn ngữ / Change Language',
            onSelected: (String langCode) {
              widget.onLocaleChanged(Locale(langCode));
            },
            itemBuilder: (ctx) => [
              PopupMenuItem(value: 'vi', child: Row(children: [const Text('🇻🇳 '), Text(loc.translate('lang_vi'))])),
              PopupMenuItem(value: 'en', child: Row(children: [const Text('🇺🇸 '), Text(loc.translate('lang_en'))])),
            ],
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Form(
            key: _formKey, // BỌC TOÀN BỘ Ô NHẬP TRONG KEY VÀNG
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                // 1. TRƯỜNG HỌ VÀ TÊN
                TextFormField(
                  controller: _fullNameController,
                  textInputAction: TextInputAction.next, // Bấm Next trên bàn phím nhảy xuống ô dưới
                  decoration: InputDecoration(
                    labelText: loc.translate('fullname_label'),
                    hintText: loc.translate('fullname_hint'),
                    prefixIcon: const Icon(Icons.person_rounded),
                    border: const OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(12))),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().length < 3) {
                      return loc.translate('fullname_error');
                    }
                    return null; // Trả về null nghĩa là dữ liệu hoàn toàn hợp lệ!
                  },
                ),
                const SizedBox(height: 16),

                // 2. TRƯỜNG EMAIL VỚI REGEX VALIDATION
                TextFormField(
                  controller: _emailController,
                  keyboardType: TextInputType.emailAddress,
                  textInputAction: TextInputAction.next,
                  decoration: InputDecoration(
                    labelText: loc.translate('email_label'),
                    hintText: loc.translate('email_hint'),
                    prefixIcon: const Icon(Icons.email_rounded),
                    border: const OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(12))),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().isEmpty) return loc.translate('email_error');
                    // Biểu thức Regex kiểm tra định dạng email
                    final emailRegex = RegExp(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$');
                    if (!emailRegex.hasMatch(value.trim())) {
                      return loc.translate('email_error');
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 16),

                // 3. TRƯỜNG SỐ ĐIỆN THOẠI (CHỈ CHO NHẬP SỐ)
                TextFormField(
                  controller: _phoneController,
                  keyboardType: TextInputType.phone,
                  inputFormatters: [
                    FilteringTextInputFormatter.digitsOnly, // Chỉ cho phép gõ chữ số 0-9
                    LengthLimitingTextInputFormatter(10), // Giới hạn đúng 10 số
                  ],
                  decoration: InputDecoration(
                    labelText: loc.translate('phone_label'),
                    hintText: loc.translate('phone_hint'),
                    prefixIcon: const Icon(Icons.phone_android_rounded),
                    border: const OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(12))),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().length != 10) {
                      return loc.translate('phone_error');
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 20),

                // 4. CHỌN CÂU LẠC BỘ (DROPDOWN)
                DropdownButtonFormField<String>(
                  value: _selectedClub,
                  decoration: InputDecoration(
                    labelText: loc.translate('club_label'),
                    prefixIcon: const Icon(Icons.groups_rounded),
                    border: const OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(12))),
                  ),
                  items: _tluClubs.map((club) => DropdownMenuItem(value: club, child: Text(club, style: const TextStyle(fontSize: 14)))).toList(),
                  onChanged: (newVal) {
                    if (newVal != null) setState(() => _selectedClub = newVal);
                  },
                ),
                const SizedBox(height: 20),

                // 5. CHỌN TRÌNH ĐỘ (RADIO BUTTONS)
                Text(loc.translate('experience_label'), style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14, color: Colors.teal)),
                const SizedBox(height: 8),
                Card(
                  elevation: 1,
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                  child: Column(
                    children: [
                      RadioListTile<String>(
                        title: Text(loc.translate('exp_beginner'), style: const TextStyle(fontSize: 13)),
                        value: 'Beginner',
                        groupValue: _experienceLevel,
                        onChanged: (val) => setState(() => _experienceLevel = val!),
                      ),
                      RadioListTile<String>(
                        title: Text(loc.translate('exp_intermediate'), style: const TextStyle(fontSize: 13)),
                        value: 'Intermediate',
                        groupValue: _experienceLevel,
                        onChanged: (val) => setState(() => _experienceLevel = val!),
                      ),
                      RadioListTile<String>(
                        title: Text(loc.translate('exp_advanced'), style: const TextStyle(fontSize: 13)),
                        value: 'Advanced',
                        groupValue: _experienceLevel,
                        onChanged: (val) => setState(() => _experienceLevel = val!),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 16),

                // 6. ĐỒNG Ý ĐIỀU KHOẢN (CHECKBOX)
                CheckboxListTile(
                  title: Text(loc.translate('agree_terms'), style: TextStyle(fontSize: 13, fontWeight: _agreeToTerms ? FontWeight.bold : FontWeight.normal, color: _agreeToTerms ? Colors.teal : Colors.black87)),
                  value: _agreeToTerms,
                  activeColor: Colors.teal,
                  controlAffinity: ListTileControlAffinity.leading,
                  onChanged: (val) => setState(() => _agreeToTerms = val ?? false),
                ),
                const SizedBox(height: 24),

                // 7. CÁC NÚT HÀNH ĐỘNG GỬI & LÀM MỚI
                ElevatedButton.icon(
                  onPressed: () => _submitRegistration(loc),
                  icon: const Icon(Icons.send_rounded),
                  label: Text(loc.translate('submit_btn'), style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 15)),
                  style: ElevatedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 16),
                    backgroundColor: Colors.teal,
                    foregroundColor: Colors.white,
                    elevation: 4,
                  ),
                ),
                const SizedBox(height: 12),
                OutlinedButton.icon(
                  onPressed: _resetForm,
                  icon: const Icon(Icons.refresh_rounded),
                  label: Text(loc.translate('reset_btn'), style: const TextStyle(fontWeight: FontWeight.bold)),
                  style: OutlinedButton.styleFrom(padding: const EdgeInsets.symmetric(vertical: 14)),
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

---

### Bước 4. Lắp ráp Điểm khởi chạy Đa ngôn ngữ (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'ui/registration_form_screen.dart';

void main() => runApp(const Lab04FormApp());

class Lab04FormApp extends StatefulWidget {
  const Lab04FormApp({super.key});

  @override
  State<Lab04FormApp> createState() => _Lab04FormAppState();
}

class _Lab04FormAppState extends State<Lab04FormApp> {
  Locale _currentLocale = const Locale('vi'); // Mặc định là Tiếng Việt

  void _changeLanguage(Locale newLocale) {
    setState(() {
      _currentLocale = newLocale;
    });
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Club Registration',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      // CẤU HÌNH ĐA NGÔN NGỮ CHÍNH THỨC CỦA FLUTTER
      locale: _currentLocale,
      supportedLocales: const [
        Locale('vi', ''),
        Locale('en', ''),
      ],
      localizationsDelegates: const [
        GlobalMaterialLocalizations.delegate,
        GlobalWidgetsLocalizations.delegate,
        GlobalCupertinoLocalizations.delegate,
      ],
      home: RegistrationFormScreen(
        currentLocale: _currentLocale,
        onLocaleChanged: _changeLanguage,
      ),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Màn hình Đăng ký CLB xuất hiện bằng Tiếng Việt. Thử bấm ngay nút **[GỬI ĐƠN ĐĂNG KÝ NGAY]** khi bỏ trống ô nhập -> 3 dòng chữ đỏ cảnh báo hiện ra đồng loạt! Bấm biểu tượng quả địa cầu trên `AppBar` chọn **English** -> Toàn bộ biểu mẫu tự động dịch sang tiếng Anh trong tích tắc!

---

### 🔬 PHÂN TÍCH VI KIẾN TRÚC & GIẢNG GIẢI CẶN KẼ BẢN CHẤT CÔNG NGHỆ (`LINE-BY-LINE PEDAGOGICAL & ENGINE ANATOMY`)

#### 1. Bóc tách Lập trình Hướng đối tượng Nâng cao (`Advanced OOP & Memory Model`)
- **Hàm kiến tạo nhà máy `factory constructor` (`factory Service.fromJson(Map<String, dynamic> json)`)**:
  - *Tại sao không dùng constructor thường?* Constructor thường (`Service(...)`) bắt buộc phải luôn tạo và trả về một vùng nhớ đối tượng hoàn toàn mới trong RAM (`New Instance`).
  - `factory constructor` cho phép lập trình viên kiểm soát luồng tạo đối tượng: Bạn có thể trả về một đối tượng con của lớp cha (`Subtype / Polymorphism`), hoặc trả về một instance cũ đang được lưu trong bộ nhớ đệm (`Cache / Singleton pattern`) thay vì cấp phát mới, giúp tối ưu hóa bộ nhớ cho các ứng dụng Campus lớn.
- **Lớp niêm phong `sealed class` (Dart 3.0+):**
  - Khi khai báo `sealed class CampusState {}`, bạn hạn chế việc kế thừa chỉ trong phạm vi cùng một tệp lệnh. Khi dùng trong lệnh `switch (state)`, trình biên dịch Dart sẽ kiểm tra triệt để (`Exhaustiveness Check`): Nếu bạn xử lý thiếu trường hợp `CampusLoadingState`, trình biên dịch sẽ báo lỗi đỏ ngay lập tức mà không cần lệnh `default:`. Đây là chuẩn mực tối thượng để xây dựng kiến trúc State Management không bao giờ bị sót lỗi logic!

#### 2. Cơ chế Thực thi `Future` và `Microtask Queue`
- Trong máy ảo Dart, mỗi luồng (`Isolate`) sở hữu 2 hàng đợi: `Microtask Queue` (Độ ưu tiên cao tuyệt đối) và `Event Queue` (Độ ưu tiên bình thường cho I/O, Network, Timer).
- Khi một `Future` hoàn thành, khối lệnh `then()` hoặc sau `await` sẽ được đẩy vào `Microtask Queue`. Dart VM sẽ xử lý sạch sẽ toàn bộ `Microtask Queue` trước khi cho phép hệ thống vẽ lại màn hình hay nhận sự kiện chạm của người dùng (`Event Queue`). Hiểu rõ điều này giúp lập trình viên tránh viết các vòng lặp `async` vô tận làm đơ cứng giao diện ứng dụng!

---

## V. BÀI TẬP TỰ LUYỆN & MỞ RỘNG (`HOMEWORK & EXTRA CHALLENGES`)

### 1. Thử thách Cơ bản (Bắt buộc)
1. Thêm một trường nhập liệu thứ 4: **"Mã sinh viên TLU (*)"** sử dụng `TextFormField`. Cấu hình thuộc tính `validator` sao cho:
   - Không được để trống.
   - Phải bắt đầu bằng chữ số (Ví dụ `22...` hoặc `23...`).
   - Phải có độ dài chính xác **8 chữ số** (Ví dụ `22511720`).
2. Thêm khóa dịch từ điển mới vào cả 2 khối `'en'` và `'vi'` trong `AppLocalizations` cho trường Mã sinh viên vừa tạo.

### 2. Thử thách Nâng cao (Khuyến khích)
Tạo trường mật khẩu hiển thị/ẩn (`Password Toggle Field`). Thêm một `TextFormField` nhập mật khẩu tài khoản sinh viên với thuộc tính `obscureText: _isObscure`. Ở phần `suffixIcon` của `InputDecoration`, đặt một `IconButton` hình con mắt (`Icons.visibility / Icons.visibility_off`). Khi bấm vào con mắt, gọi `setState` đảo ngược giá trị `_isObscure` để cho phép sinh viên xem hoặc ẩn mật khẩu vừa gõ!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm Validation:** Tại sao khi muốn thực hiện kiểm tra dữ liệu hợp lệ cho toàn bộ biểu mẫu cùng một lúc, chúng ta bắt buộc phải sử dụng `GlobalKey<FormState>` gắn vào widget `Form` thay vì tự kiểm tra thủ công từng `TextEditingController.text` bằng các lệnh `if/else` rời rạc?
2. **Quản lý bộ nhớ:** Giải thích lý do kỹ thuật vì sao nếu một lập trình viên khởi tạo `TextEditingController` nhưng quên không viết phương thức `dispose()` trong `StatefulWidget`, ứng dụng sau khi mở đi mở lại màn hình đó khoảng 50 lần sẽ bị đứng máy hoặc crash vì cạn kiệt bộ nhớ RAM?
3. **Đa ngôn ngữ (`i18n`):** Khi người dùng bấm chọn ngôn ngữ tiếng Anh trên `AppBar`, cơ chế nào giúp cho toàn bộ các nhãn chữ trên màn hình `RegistrationFormScreen` tự động vẽ lại (`Rebuild`) bằng tiếng Anh mà không cần khởi động lại ứng dụng?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab04.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab04/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_form_validation_error.png`: Ảnh chụp màn hình khi vừa bấm Gửi lúc bỏ trống, hiển thị đồng loạt 3-4 dòng chữ đỏ thông báo lỗi từ Validator.
- [ ] `02_form_success_vi.png`: Ảnh chụp màn hình hiển thị Hộp thoại nghiệm thu thành công bằng **Tiếng Việt** với thông tin đã nhập đầy đủ.
- [ ] `03_form_switch_en.png`: Ảnh chụp màn hình biểu mẫu sau khi đã chuyển sang ngôn ngữ **English**.
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`A RenderFlex overflowed by xxx pixels on the bottom` khi bàn phím ảo bật lên gõ chữ** | Bàn phím ảo trên điện thoại nhô lên chiếm 40% màn hình phía dưới, đẩy các ô `TextFormField` lên trên vượt quá giới hạn chiều dọc nếu màn hình không cho phép cuộn. | Bọc toàn bộ widget `Form` bên trong một widget `SingleChildScrollView(padding: ..., child: Form(...))` để màn hình tự động trượt lên khi bàn phím xuất hiện. |
| **`TextEditingController` bị mất toàn bộ dữ liệu vừa gõ mỗi khi màn hình vẽ lại hoặc chuyển đổi ngôn ngữ** | Bạn khai báo `final _emailController = TextEditingController();` ở bên trong phương thức `build()` thay vì khai báo làm thuộc tính của lớp `_State`. | **Nhớ quy tắc thép:** Luôn khai báo `Controller` ở phạm vi thuộc tính của lớp `State<T>`, KHÔNG BAO GIỜ khởi tạo mới bên trong hàm `build()`. |
| **Bấm nút Gửi nhưng `_formKey.currentState` bị báo lỗi `Null check operator used on a null value` (`NullPointerException`)** | Bạn đã tạo ra chìa khóa `_formKey` ở trên, nhưng ở tầng giao diện bạn **quên không gán nó vào thuộc tính `key: _formKey`** của widget `Form`. | Kiểm tra dòng khai báo widget `Form` đảm bảo đã viết chính xác: `Form(key: _formKey, child: Column(...))` trước khi gọi `validate()`. |
| **`TextFormField` không cho nhập số điện thoại hoặc gõ được cả chữ cái `ABCD...` vào ô SĐT** | Bạn chưa thiết lập thuộc tính bàn phím và bộ lọc định dạng cho trường số điện thoại. | Thêm `keyboardType: TextInputType.phone` và `inputFormatters: [FilteringTextInputFormatter.digitsOnly, LengthLimitingTextInputFormatter(10)]` vào `TextFormField`. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Xây dựng biểu mẫu và kiểm tra dữ liệu (`Build a form with validation`):** [https://docs.flutter.dev/cookbook/forms/validation](https://docs.flutter.dev/cookbook/forms/validation)
2. **Quản lý và giải phóng `TextEditingController`:** [https://docs.flutter.dev/cookbook/forms/text-field-changes](https://docs.flutter.dev/cookbook/forms/text-field-changes)
3. **Hướng dẫn đa ngôn ngữ chính thức (`Internationalizing Flutter apps`):** [https://docs.flutter.dev/ui/accessibility-and-localization/internationalization](https://docs.flutter.dev/ui/accessibility-and-localization/internationalization)
4. **Biểu thức chính quy trong Dart (`RegExp Class`):** [https://api.dart.dev/stable/dart-core/RegExp-class.html](https://api.dart.dev/stable/dart-core/RegExp-class.html)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 04)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 04**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm một trường nhập liệu mới vào RegistrationFormScreen: "Số điện thoại liên hệ (Phone Number)" với ràng buộc validator kiểm tra chỉ chứa số thập phân và độ dài chính xác từ 10-11 ký tự (RegExp(r'^[0-9]{10,11}$')).
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Áp dụng AutomaticKeepAliveClientMixin cho lớp _RegistrationFormScreenState để khi sinh viên nhập dở dữ liệu trong form ở tab "ĐĂNG KÝ MỚI" rồi chuyển sang tab "DANH SÁCH" hoặc "LỊCH SỬ", dữ liệu gõ trong form vẫn được giữ nguyên không bị xóa trắng.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 04: HỆ THỐNG KHẢO SÁT & ĐÁNH GIÁ CHẤT LƯỢNG GIẢNG DẠY TLU ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Xây dựng một biểu mẫu khảo sát ý kiến sinh viên đa bước (`Multi-Step Form` sử dụng widget `Stepper` hoặc `DefaultTabController` 3 bước) nhằm thu thập đánh giá cuối kỳ về học phần Phát triển ứng dụng Mobile.
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Tại bước 1: Yêu cầu nhập Mã sinh viên, Họ tên và chọn Tên giảng viên từ `DropdownButtonFormField`. Tại bước 2: Sử dụng các `Slider` (1-10 điểm) và `Radio/Checkbox` để chấm điểm 4 tiêu chí (Chất lượng bài giảng, Tài liệu thực hành, Sự nhiệt tình, Cơ sở vật chất).
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Tại bước 3: Hộp nhập ý kiến đóng góp (`TextFormField` nhiều dòng). Áp dụng hệ thống `FormValidation` đa ngôn ngữ (Tiếng Việt / Tiếng Anh) kiểm tra nghiêm ngặt: Không cho phép bỏ trống các trường bắt buộc, độ dài ý kiến đóng góp tối thiểu 20 ký tự và không chứa các từ ngữ vi phạm.

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 04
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 04: Đăng ký học phần & Kiểm tra ràng buộc Biểu mẫu đa ngôn ngữ () - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
