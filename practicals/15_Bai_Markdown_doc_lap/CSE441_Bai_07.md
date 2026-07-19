# BÀI 07. LƯU TRỮ CỤC BỘ VỚI SHAREDPREFERENCES & XỬ LÝ BẤT ĐỒNG BỘ (`ASYNC/AWAIT`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Personal Settings` - Ứng dụng Cài đặt Cá nhân Sinh viên (`Student Preferences & Theme Manager App`) có khả năng ghi nhớ vĩnh viễn cấu hình người dùng (Chế độ tối/sáng, Thông báo, Mã sinh viên mặc định) xuống ổ cứng điện thoại bằng `shared_preferences`, và xử lý các luồng dữ liệu bất đồng bộ với `FutureBuilder`.

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "CHIẾC TỦ KHÓA NHỎ VÀ NGƯỜI PHỤC VỤ BÀN KIÊN NHẪN"

> *"Bộ nhớ RAM giống như một chiếc bảng đen — khi tắt điện thoại đi, mọi thứ bạn viết trên đó đều bị xóa sạch. Muốn giữ lại, bạn phải có một chiếc tủ khóa trên tường!"*

Hãy tưởng tượng bạn đang xây dựng ứng dụng Cổng thông tin cho sinh viên Đại học Thủy Lợi. Bạn cho phép sinh viên chọn **Chế độ Ban đêm (`Dark Mode`)** để đỡ mỏi mắt khi học bài khuya, và cho nhập sẵn Mã sinh viên `2251172` để không phải gõ lại mỗi khi mở app.

Nếu bạn chỉ gán những thông tin này vào các biến thông thường trong bộ nhớ RAM (`bool isDarkMode = true;`), điều gì sẽ xảy ra? Ngay khi sinh viên tắt ứng dụng hoặc khởi động lại điện thoại, chiếc "bảng đen" RAM lập tức bị lau sạch. Lần tới mở app lên, nền lại trắng toát và ô mã sinh viên trống rỗng khiến người dùng cực kỳ ức chế!

Để giải quyết bài toán này, bạn cần 2 trợ thủ đắc lực:

1. **Chiếc tủ khóa nhỏ trên tường (`SharedPreferences`):** Đây là một hòm thư nhỏ gọn nằm an toàn bên trong bộ nhớ ROM cố định của điện thoại. Bạn có thể cất các mẩu giấy ghi chú theo dạng cặp `Khóa - Giá trị` (`Key - Value`) vào đó:
   - Ngăn `'theme_mode'` -> cất giá trị `true` (Dark mode).
   - Ngăn `'saved_student_id'` -> cất chuỗi `'2251172'`.
   Dù sinh viên có tắt máy hay hết pin, những mẩu giấy trong tủ khóa này vẫn nằm nguyên vẹn ở đó suốt nhiều năm cho đến khi họ tự tay xóa app!

2. **Người phục vụ bàn kiên nhẫn (`Async / Await` & `FutureBuilder`):** Việc đi bộ ra ổ cứng mở chiếc tủ khóa và lấy mẩu giấy ra mất một chút thời gian (vài mili-giây). Trong thế giới lập trình, nếu bạn bắt giao diện ứng dụng phải "đứng hình" chờ đợi cho đến khi lấy xong tờ giấy... toàn bộ màn hình sẽ bị đơ cứng như một bức tượng!
   Thay vì thế, Flutter phái một người phục vụ bàn kiên nhẫn (`Async / Await`). Người phục vụ bảo với màn hình: *"Cậu cứ vẽ vòng xoay loading lên cho sinh viên xem trước đi! Tôi ra ổ cứng lấy dữ liệu đây (`Future`). Khi nào lấy xong (`Snapshot hasData`), tôi sẽ quay lại gọi cậu vẽ dữ liệu lên ngay lập tức!"*

Hôm nay, bạn sẽ làm chủ nghệ thuật lưu trữ cục bộ và xử lý luồng bất đồng bộ trong Flutter!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Tư duy Lập trình Bất đồng bộ (`Asynchronous Programming`):** Hiểu sâu bản chất vòng lặp sự kiện (`Event Loop`) trong Dart, vận dụng thành thạo từ khóa `Future`, `async`, `await` để xử lý các tác vụ tốn thời gian mà không làm đơ giao diện (`UI Freeze`).
- **Khai thác Lưu trữ Cục bộ (`Key-Value Storage`):** Cài đặt và sử dụng package `shared_preferences` để lưu và đọc 4 kiểu dữ liệu cơ bản: `String`, `int`, `bool`, và `List<String>`.
- **Trình diễn Dữ liệu với `FutureBuilder`:** Xây dựng cấu trúc điều hướng trạng thái tải (`Loading State Matrix`): *Đang tải (`ConnectionState.waiting`)* -> *Có lỗi (`hasError`)* -> *Có dữ liệu (`hasData`)*.
- **Quản lý Cấu hình Ứng dụng (`App Settings Management`):** Tự tay xây dựng màn hình Cài đặt Cá nhân hóa cho sinh viên TLU, ghi nhớ giao diện Dark/Light mode theo thời gian thực.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA KIẾN THỨC BẮT BUỘC TRƯỚC KHI LÀM LAB**  
> Hãy ghi nhớ bảng phân biệt dưới đây để chọn đúng công cụ lưu trữ cho từng bài toán thực tế:

| Công cụ Lưu trữ | Bản chất Kỹ thuật | Nên dùng khi nào? | KHÔNG NÊN dùng khi nào? |
| :--- | :--- | :--- | :--- |
| **`SharedPreferences`** | Lưu tệp văn bản XML/JSON nhỏ theo cặp `Key - Value` trên hệ điều hành. | Cài đặt cấu hình (Dark mode, Ngôn ngữ), Mã sinh viên, Token đăng nhập, Cờ đã xem hướng dẫn (`isFirstLaunch`). | **Tuyệt đối không dùng** để lưu danh sách hàng nghìn sinh viên hoặc dữ liệu cần tìm kiếm phức tạp! |
| **`SQLite / Room / Drift`** | Cơ sở dữ liệu quan hệ hoàn chỉnh có bảng (`Table`), cột và truy vấn `SQL`. | Lưu lịch sử giao dịch, Danh sách hàng nghìn môn học offline, Dữ liệu có quan hệ lồng nhau. | Cấu hình nhỏ nhặt (làm phình to cấu trúc không cần thiết). |

Khởi tạo sẵn project thực hành số 07 bằng lệnh: `flutter create cse441_lab07`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Lưu trữ cục bộ:** `shared_preferences: ^2.2.2`.
- **Thiết bị chạy thử:** Android Emulator hoặc điện thoại thật.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Luồng Lưu trữ Bất đồng bộ (`UI Wireframe & Async Storage Flow`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 07](../assets/images/lab_07_ui.png)


Ứng dụng **TLU Settings Manager (`cse441_lab07`)** cho phép sinh viên lưu trữ mã sinh viên, trạng thái Dark Mode và tự động phục hồi cấu hình khi khởi động lại ứng dụng nhờ `SharedPreferences`. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===] (Theme tự động chuyển Dark/Light)  |
|  [⚙️] CẤU HÌNH CÁ NHÂN TLU 2026                 [💾]  |
+-------------------------------------------------------+
|                                                       |
|   1. THÔNG IN ĐỊNH DANH SINH VIÊN                     |
|   +-----------------------------------------------+   |
|   | Mã Sinh Viên TLU:                             |   |
|   | [ 2251172                         ] (TextField)   |
|   | Họ và Tên:                                    |   |
|   | [ Nguyễn Văn A                    ] (TextField)   |
|   +-----------------------------------------------+   |
|                                                       |
|   2. TÙY CHỌN GIAO DIỆN & THÔNG BÁO                   |
|   +-----------------------------------------------+   |
|   | [🌙] Chế độ Giao diện Tối (Dark Mode)  [o==] ON|   |
|   | [🔔] Nhận thông báo từ Nhà trường     [==o] OFF|   |
|   +-----------------------------------------------+   |
|                                                       |
|   +-----------------------------------------------+   |
|   | [💾 LƯU CẤU HÌNH VÀO TỦ KHÓA (ASYNC/AWAIT)]    |   |
|   +-----------------------------------------------+   |
|                                                       |
|   +-----------------------------------------------+   |
|   | Trạng thái: 💾 Đã lưu cấu hình vào 14:32:05   |   |
|   +-----------------------------------------------+   |
|                                                       |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Luồng Lưu trữ Bất đồng bộ (`Mermaid Async/Await Flow`)
```mermaid
sequenceDiagram
    autonumber
    actor User as 🧑‍💻 Sinh viên TLU
    participant UI as 📱 SettingsScreen (StatefulWidget)
    participant Service as 🗄️ PreferencesService
    participant Disk as 💾 SharedPreferences (XML/JSON)

    Note over UI,Disk: BƯỚC ĐỌC DỮ LIỆU KHI MỞ APP (INIT STATE)
    UI->>Service: loadSettings() [async]
    Service->>Disk: await SharedPreferences.getInstance()
    Disk-->>Service: Trả về instance của tủ khóa SharedPreferences
    Service->>Disk: prefs.getString('student_id'), prefs.getBool('dark_mode')
    Disk-->>Service: Trả về ('2251172', true)
    Service-->>UI: Cập nhật state qua setState() -> UI chuyển sang Dark Mode!

    Note over UI,Disk: BƯỚC GHI DỮ LIỆU KHI BẤM NÚT LƯU
    User->>UI: Nhập MSV mới & Bấm nút "LƯU CẤU HÌNH"
    UI->>Service: saveSettings('2251172', true) [async]
    Service->>Disk: await prefs.setString('student_id', '2251172')
    Service->>Disk: await prefs.setBool('dark_mode', true)
    Disk-->>Service: Ghi vào ổ cứng thành công (true)
    Service-->>UI: Hiển thị SnackBar "Đã lưu cấu hình vào tủ khóa!"
```

---

### Bước 1. Cài đặt Package `shared_preferences`

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab07` trên VS Code.
2. Mở Terminal, chạy lệnh tải thư viện lưu trữ của Google:
```powershell
flutter pub add shared_preferences
```
3. Khởi động lại ứng dụng hoặc chạy `flutter clean && flutter pub get` để bảo đảm liên kết Native được cập nhật.

---

### Bước 2. Xây dựng Trợ lý Lưu trữ (`PreferencesService Class`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/services/preferences_service.dart`. Lớp này đóng gói toàn bộ các thao tác đọc/ghi vào `SharedPreferences` dưới dạng các phương thức `async / await` an toàn, tránh việc viết rải rác khóa (`Keys`) khắp nơi trong ứng dụng:

#### 2. Mã nguồn `PreferencesService`
```dart
// Tệp: lib/services/preferences_service.dart
import 'package:shared_preferences/shared_preferences.dart';

class PreferencesService {
  // Định nghĩa các Khóa cố định (Constants Keys) tránh gõ nhầm chữ
  static const String keyDarkMode = 'tlu_dark_mode';
  static const String keyStudentId = 'tlu_student_id';
  static const String keyNotifications = 'tlu_push_notif';
  static const String keyFavoriteCourses = 'tlu_fav_courses';

  // 1. ĐỌC / GHI CHẾ ĐỘ GIAO DIỆN (BOOL)
  Future<bool> getDarkMode() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getBool(keyDarkMode) ?? false; // Mặc định là false (Light Mode)
  }

  Future<void> saveDarkMode(bool isDark) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(keyDarkMode, isDark);
  }

  // 2. ĐỌC / GHI MÃ SINH VIÊN (STRING)
  Future<String> getStudentId() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString(keyStudentId) ?? '2251172';
  }

  Future<void> saveStudentId(String studentId) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(keyStudentId, studentId);
  }

  // 3. ĐỌC / GHI TRẠNG THÁI THÔNG BÁO (BOOL)
  Future<bool> getNotifications() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getBool(keyNotifications) ?? true; // Mặc định bật thông báo
  }

  Future<void> saveNotifications(bool enabled) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(keyNotifications, enabled);
  }

  // 4. XÓA SẠCH DỮ LIỆU (RESET ALL SETTINGS)
  Future<void> clearAllSettings() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.clear();
  }
}
```

---

### Bước 3. Xây dựng Màn hình Cài đặt (`SettingsScreen` với `FutureBuilder`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/settings_screen.dart`. Màn hình này sử dụng `FutureBuilder` để tải dữ liệu cấu hình từ ổ cứng lên khi vừa mở app, đồng thời có các công tắc `Switch` và ô `TextField` cho phép cập nhật lại:

#### 2. Mã nguồn `SettingsScreen`
```dart
// Tệp: lib/ui/settings_screen.dart
import 'package:flutter/material.dart';
import '../services/preferences_service.dart';

class SettingsScreen extends StatefulWidget {
  final Function(bool) onThemeChanged;
  const SettingsScreen({super.key, required this.onThemeChanged});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  final PreferencesService _prefsService = PreferencesService();
  final TextEditingController _studentIdController = TextEditingController();

  // Biến trạng thái cục bộ sau khi tải từ SharedPreferences
  bool _isDarkMode = false;
  bool _isNotifEnabled = true;

  @override
  void dispose() {
    _studentIdController.dispose();
    super.dispose();
  }

  // Phương thức tải toàn bộ cấu hình ban đầu
  Future<Map<String, dynamic>> _loadAllPreferences() async {
    // Giả lập độ trễ mạng/ổ cứng 600ms để quan sát vòng xoay Loading rõ hơn
    await Future.delayed(const Duration(milliseconds: 600));

    final isDark = await _prefsService.getDarkMode();
    final studentId = await _prefsService.getStudentId();
    final notif = await _prefsService.getNotifications();

    // Cập nhật vào biến State
    _isDarkMode = isDark;
    _isNotifEnabled = notif;
    _studentIdController.text = studentId;

    return {
      'isDark': isDark,
      'studentId': studentId,
      'notif': notif,
    };
  }

  // Xử lý khi thay đổi Dark Mode
  void _toggleDarkMode(bool value) async {
    setState(() => _isDarkMode = value);
    await _prefsService.saveDarkMode(value);
    widget.onThemeChanged(value); // Báo lên main.dart để đổi màu toàn app!
  }

  // Xử lý lưu Mã sinh viên
  void _saveStudentId() async {
    final newId = _studentIdController.text.trim();
    if (newId.isEmpty) return;
    
    await _prefsService.saveStudentId(newId);
    if (!mounted) return;
    
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text('Đã lưu mã sinh viên mặc định: "$newId" vào bộ nhớ vĩnh viễn!'),
        backgroundColor: Colors.teal,
        behavior: SnackBarBehavior.floating,
      ),
    );
  }

  // Xử lý Khôi phục cài đặt gốc
  void _resetDefaults() async {
    await _prefsService.clearAllSettings();
    setState(() {
      _isDarkMode = false;
      _isNotifEnabled = true;
      _studentIdController.text = '2251172';
    });
    widget.onThemeChanged(false);
    
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('Đã khôi phục toàn bộ cài đặt về mặc định!'), backgroundColor: Colors.orange),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('CÀI ĐẶT HỆ THỐNG TLU', style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      // FUTUREBUILDER: NGƯỜI PHỤC VỤ KIÊN NHẪN QUẢN LÝ 3 TRẠNG THÁI TẢI
      body: FutureBuilder<Map<String, dynamic>>(
        future: _loadAllPreferences(),
        builder: (context, snapshot) {
          // 1. TRẠNG THÁI ĐANG CHỜ TẢI (WAITING)
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  CircularProgressIndicator(color: Colors.teal),
                  SizedBox(height: 16),
                  Text('Đang đọc cấu hình từ ổ cứng điện thoại...', style: TextStyle(fontWeight: FontWeight.bold)),
                ],
              ),
            );
          }

          // 2. TRẠNG THÁI CÓ LỖI (ERROR)
          if (snapshot.hasError) {
            return Center(child: Text(' [!] Lỗi khi đọc dữ liệu: ${snapshot.error}', style: const TextStyle(color: Colors.red)));
          }

          // 3. TRẠNG THÁI CÓ DỮ LIỆU THÀNH CÔNG (HAS DATA)
          return SingleChildScrollView(
            padding: const EdgeInsets.all(20),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text('CẤU HÌNH GIAO DIỆN & THÔNG BÁO', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: Colors.teal)),
                const SizedBox(height: 10),

                Card(
                  elevation: 2,
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  child: Column(
                    children: [
                      // Công tắc Dark Mode
                      SwitchListTile(
                        title: const Text('Chế độ Ban đêm (Dark Mode)', style: TextStyle(fontWeight: FontWeight.bold)),
                        subtitle: const Text('Giao diện tối màu bảo vệ mắt khi học khuya'),
                        secondary: Icon(_isDarkMode ? Icons.dark_mode_rounded : Icons.light_mode_rounded, color: Colors.amber),
                        value: _isDarkMode,
                        activeColor: Colors.teal,
                        onChanged: _toggleDarkMode,
                      ),
                      const Divider(height: 1),
                      // Công tắc Thông báo
                      SwitchListTile(
                        title: const Text('Nhận thông báo Campus', style: TextStyle(fontWeight: FontWeight.bold)),
                        subtitle: const Text('Báo khẩn cấp, lịch thi và điểm danh KTX'),
                        secondary: const Icon(Icons.notifications_active_rounded, color: Colors.blue),
                        value: _isNotifEnabled,
                        activeColor: Colors.teal,
                        onChanged: (val) async {
                          setState(() => _isNotifEnabled = val);
                          await _prefsService.saveNotifications(val);
                        },
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 24),

                const Text('THÔNG TIN ĐỊNH DANH SINH VIÊN', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: Colors.teal)),
                const SizedBox(height: 10),

                Card(
                  elevation: 2,
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                  child: Padding(
                    padding: const EdgeInsets.all(16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        TextField(
                          controller: _studentIdController,
                          decoration: const InputDecoration(
                            labelText: 'Mã sinh viên mặc định',
                            hintText: 'VD: 2251172',
                            prefixIcon: Icon(Icons.badge_rounded),
                            border: OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(12))),
                          ),
                        ),
                        const SizedBox(height: 12),
                        ElevatedButton.icon(
                          onPressed: _saveStudentId,
                          icon: const Icon(Icons.save_rounded),
                          label: const Text('LƯU MÃ SINH VIÊN VĨNH VIỄN', style: TextStyle(fontWeight: FontWeight.bold)),
                          style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white, padding: const EdgeInsets.symmetric(vertical: 14)),
                        ),
                      ],
                    ),
                  ),
                ),
                const SizedBox(height: 36),

                // Nút Khôi phục mặc định
                Center(
                  child: OutlinedButton.icon(
                    onPressed: _resetDefaults,
                    icon: const Icon(Icons.restore_rounded, color: Colors.red),
                    label: const Text('Khôi phục toàn bộ cài đặt gốc', style: TextStyle(color: Colors.red, fontWeight: FontWeight.bold)),
                    style: OutlinedButton.styleFrom(side: const BorderSide(color: Colors.red), padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12)),
                  ),
                ),
              ],
            ),
          );
        },
      ),
    );
  }
}
```

---

### Bước 4. Lắp ráp Điểm khởi chạy có Nhận diện Dark Mode (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'services/preferences_service.dart';
import 'ui/settings_screen.dart';

void main() async {
  // BẮT BUỘC: Bảo đảm kết nối giữa Flutter Engine và Native OS trước khi đọc SharedPreferences lúc chạy main()
  WidgetsFlutterBinding.ensureInitialized();
  
  final prefsService = PreferencesService();
  final initialDarkMode = await prefsService.getDarkMode();

  runApp(Lab07StorageApp(initialDarkMode: initialDarkMode));
}

class Lab07StorageApp extends StatefulWidget {
  final bool initialDarkMode;
  const Lab07StorageApp({super.key, required this.initialDarkMode});

  @override
  State<Lab07StorageApp> createState() => _Lab07StorageAppState();
}

class _Lab07StorageAppState extends State<Lab07StorageApp> {
  late bool _isDark;

  @override
  void initState() {
    super.initState();
    _isDark = widget.initialDarkMode;
  }

  void _updateThemeMode(bool isDark) {
    setState(() {
      _isDark = isDark;
    });
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Preferences Manager',
      // CHUYỂN ĐỔI THEME TOÀN APP DỰA TRÊN STATE
      themeMode: _isDark ? ThemeMode.dark : ThemeMode.light,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal, brightness: Brightness.light),
        useMaterial3: true,
      ),
      darkTheme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal, brightness: Brightness.dark),
        useMaterial3: true,
      ),
      home: SettingsScreen(onThemeChanged: _updateThemeMode),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Màn hình hiện vòng xoay Loading trong `0.6 giây` rồi hiển thị giao diện. Bật công tắc **Chế độ Ban đêm** -> Toàn bộ ứng dụng chuyển màu tối sang trọng! Nhập MSV thật của bạn -> Bấm **[LƯU MÃ SINH VIÊN]**.  
> **Thử nghiệm phép màu:** Nhấn phím `R` hoa trong Terminal (Hot Restart) hoặc tắt app mở lại -> Giao diện vẫn tối và MSV của bạn vẫn nằm nguyên ở đó, không bị mất đi!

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
Thêm một tính năng lưu chữ **"Ghi chú nhanh mục tiêu học kỳ"** (ví dụ: *"Học kỳ này quyết tâm đạt GPA 3.8"*). Thêm một phương thức `savePersonalNote(String note)` vào `PreferencesService`, và thêm một ô `TextField` nhập ghi chú trong `SettingsScreen` để lưu trữ dữ liệu này xuống `SharedPreferences`!

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu cách lưu trữ một danh sách chuỗi (`List<String>`) bằng phương thức `prefs.setStringList('fav_courses', list)` và `prefs.getStringList('fav_courses')`. Tạo một danh sách 3 môn học yêu thích (`CSE441, CSE381, CSE485`) và viết mã lưu danh sách này vào tủ khóa `SharedPreferences`!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm Async/Await:** Tại sao khi đọc dữ liệu từ `SharedPreferences`, chúng ta bắt buộc phải dùng từ khóa `await` trong một phương thức `async` thay vì gọi lệnh đồng bộ như một biến thông thường? Nếu bỏ từ khóa `await` đi, biến nhận được sẽ có kiểu dữ liệu gì (`Future<T>` hay `T`)?
2. **Khởi tạo Engine (`WidgetsFlutterBinding`):** Giải thích lý do kỹ thuật vì sao trong hàm `main()` của ứng dụng, trước khi gọi lệnh `await SharedPreferences.getInstance()`, chúng ta bắt buộc phải gọi dòng lệnh thần chú: `WidgetsFlutterBinding.ensureInitialized();`?
3. **Cơ chế `FutureBuilder`:** Nếu trong `FutureBuilder`, bạn quên không xử lý nhánh `snapshot.connectionState == ConnectionState.waiting`, màn hình của sinh viên trong 0.5 giây đầu tiên tải dữ liệu sẽ hiển thị ra cái gì? Tại sao điều này lại gây trải nghiệm xấu?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab07.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab07/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_loading_spinner.png`: Ảnh chụp màn hình vòng xoay `CircularProgressIndicator` khi ứng dụng đang đọc cấu hình từ ổ cứng.
- [ ] `02_settings_saved_dark.png`: Ảnh chụp màn hình ứng dụng đang ở **Chế độ Ban đêm (`Dark Mode`)** với Mã sinh viên thật của bạn đã được lưu lại.
- [ ] `03_relaunch_persistence.mp4`: Video ngắn (5-10 giây) hoặc 2 ảnh chứng minh: Tắt ứng dụng (`Kill App`) -> Mở lại -> Giao diện tối màu và Mã sinh viên cũ vẫn được khôi phục thành công!
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`Binding has not yet been initialized.\nThe 'instance' getter on ServicesBinding was called before...`** | Bạn gọi hàm bất đồng bộ `async` ngay trong `void main()` trước khi khởi chạy `runApp()`, nhưng chưa thông báo cho Flutter Engine biết để kết nối với hệ điều hành. | Thêm dòng `WidgetsFlutterBinding.ensureInitialized();` vào dòng đầu tiên của hàm `main()` là xong! |
| **Bấm bật công tắc Dark Mode nhưng `Switch` cứ nhấp nháy rồi quay về chỗ cũ, màu sắc app không đổi** | Bạn đã gọi `_prefsService.saveDarkMode(value)` nhưng **quên không gọi `setState(() => _isDarkMode = value)`** hoặc quên báo lên `widget.onThemeChanged(value)`. | Bảo đảm cập nhật cả 3 nơi: Biến State cục bộ + Lưu vào `SharedPreferences` + Gọi callback đổi Theme toàn app. |
| **`FutureBuilder` lặp đi lặp lại việc tải dữ liệu (`loadAllPreferences`) liên tục mỗi lần màn hình cuộn hoặc bấm nút** | Bạn truyền trực tiếp lời gọi hàm `future: _loadAllPreferences()` vào thuộc tính `future:` bên trong hàm `build()`. Mỗi lần `build` lại, `Future` lại chạy lại từ đầu! | **Quy tắc vàng của FutureBuilder:** Luôn khởi tạo biến `late Future<T> _myFuture;` trong `initState()`, và gán `future: _myFuture` bên trong `build()`. |
| **Lỗi `MissingPluginException(No implementation found for method getAll on channel ...)`** | Bạn vừa mới chạy lệnh `flutter pub add shared_preferences` khi ứng dụng đang chạy, sau đó chỉ bấm `Hot Reload` (`r`). | Hot Reload không thể tiêm các thư viện nhị phân Native C++/Java mới vào máy ảo! Bắt buộc phải bấm **Stop** tắt app rồi chạy lại lệnh `flutter run` từ đầu (`Cold Boot`). |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Lưu trữ cấu hình với SharedPreferences (`Store key-value data`):** [https://docs.flutter.dev/cookbook/persistence/key-value](https://docs.flutter.dev/cookbook/persistence/key-value)
2. **Lập trình bất đồng bộ trong Dart (`Asynchronous programming: futures, async, await`):** [https://dart.dev/codelabs/async-await](https://dart.dev/codelabs/async-await)
3. **Làm chủ `FutureBuilder` (`FutureBuilder Widget Guide`):** [https://api.flutter.dev/flutter/widgets/FutureBuilder-class.html](https://api.flutter.dev/flutter/widgets/FutureBuilder-class.html)
4. **Trình bày giao diện Dark Mode & Theme (`Using Themes`):** [https://docs.flutter.dev/cookbook/design/themes](https://docs.flutter.dev/cookbook/design/themes)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 07)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 07**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm tùy chọn cấu hình mới lưu vào SharedPreferences: "Tự động khóa màn hình sau 5 phút (Auto-Lock)" với widget SwitchListTile. Đọc lại giá trị này khi khởi động ứng dụng và khôi phục đúng trạng thái công tắc.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Xây dựng tính năng "Khôi phục cài đặt gốc (Reset to Default)": Thêm nút OutlinedButton màu đỏ ở cuối màn hình. Khi bấm vào, hiển thị AlertDialog xác nhận, nếu người dùng chọn "Đồng ý" thì gọi prefs.clear(), đặt lại toàn bộ công tắc về giá trị mặc định và hiển thị SnackBar thông báo thành công.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 07: SỔ TAY CHI TIÊU SINH VIÊN NGOẠI TRÚ TLU ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Tự xây dựng ứng dụng quản lý tài chính cá nhân dành riêng cho sinh viên TLU ngoại trú/nội trú. Cho phép ghi nhận các khoản chi hàng ngày phân theo 4 nhóm chính: Tiền thuê phòng/KTX, Tiền ăn uống, Tiền mua tài liệu/học phí, Tiền giải trí/khác.
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Sử dụng `SharedPreferences` hoặc `flutter_secure_storage` để tự động lưu trữ vĩnh viễn toàn bộ danh sách giao dịch chi tiêu và cấu hình cá nhân xuống bộ nhớ thiết bị, đảm bảo khi tắt hoàn toàn ứng dụng mở lại dữ liệu vẫn hiển thị đầy đủ.
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Thiết lập tính năng `Hạn mức chi tiêu tháng (`Monthly Budget Limit`)` trong trang Cài đặt. Trên màn hình chính hiển thị thanh tiến độ (`LinearProgressIndicator`). Nếu tổng chi tiêu vượt quá 80% hạn mức, thanh tiến độ chuyển sang Màu vàng; nếu vượt quá 100%, tự động nhấp nháy Màu đỏ kèm thông báo cảnh báo!

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 07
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 07: Cài đặt hệ thống TLU — Lưu trữ cấu hình với - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
