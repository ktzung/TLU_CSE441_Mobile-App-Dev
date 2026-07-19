# BÀI 15. ĐÓNG GÓI, TỐI ƯU HIỆU NĂNG VÀ PHÁT HÀNH ỨNG DỤNG (`BUILD, OPTIMIZE & DEPLOYMENT`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `TLU Campus Portal - Production Edition` - Bản dựng Chính thức của Ứng dụng Đại học Thủy Lợi (`Production-Ready Release APK & App Bundle`). Áp dụng quy trình kỹ thuật phần mềm đầy đủ từ khâu thiết lập biểu tượng ứng dụng (`App Icons & Splash Screen`), thay đổi tên định danh gói (`Application ID`), tạo chữ ký số bảo mật (`Keystore Digital Signature`), tối ưu loại bỏ mã thừa (`Tree Shaking & Code Shrinking`), cho đến việc xuất bản tệp **`.aab` (`Android App Bundle`)** chuẩn bị đưa lên chợ ứng dụng toàn cầu **Google Play Store**.

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "CHUYẾN BAY ĐẦU TIÊN VÀ TẤM VÉ THÔNG HÀNH LÊN CHỢ ỨNG DỤNG"

> *"Suốt 14 tuần qua, bạn đã chăm chỉ lắp ráp từng linh kiện, từng dòng code trong xưởng chế tạo (chế độ Debug). Hôm nay, chiếc máy bay của bạn đã hoàn tất — đã đến lúc lăn bánh ra đường băng và bay thẳng lên bầu trời Google Play!"*

Hãy tưởng tượng bạn đã hoàn thành xuất sắc siêu ứng dụng **TLU Campus Portal**. Sinh viên cả trường đều đang hào hứng chờ đợi được tải về dùng thử. Thế nhưng, nếu bạn lấy ngay tệp `app-debug.apk` đang chạy trong VS Code gửi cho họ, bạn sẽ nhận phải một gáo nước lạnh:
- **Tệp quá nặng (`80MB - 100MB`)!** Vì bản Debug chứa cả bộ máy theo dõi Hot Reload và các thư viện gỡ lỗi khổng lồ.
- **Biểu tượng nhàm chán (`Generic Icon`)!** Khi cài lên điện thoại, nó chỉ hiện hình chữ `F` màu xanh mặc định của Flutter, chẳng ai biết đó là ứng dụng của trường Thủy Lợi cả!
- **Cảnh báo bảo mật từ điện thoại!** Hệ điều hành Android sẽ hiện chữ đỏ rực: *"Ứng dụng không rõ nguồn gốc, chưa được ký số bảo mật (`Unsigned APK`)"* ngăn cản sinh viên cài đặt!

Để biến ứng dụng từ "đồ chơi trong xưởng" thành một **Sản phẩm Thương mại Đạt chuẩn (`Production App`)**, người kỹ sư phải thực hiện quy trình **Ký xuất xưởng 4 bước khắt khe**:

1. **Gắn Huy hiệu & Áo choàng (`App Icon & Splash Screen`):** Trang bị cho ứng dụng chiếc logo Đại học Thủy Lợi sắc nét trên màn hình chính và màn hình chào (`Splash Screen`) cực kỳ sang trọng.
2. **Khắc tên độc quyền (`Bundle ID / Package Name`):** Mỗi ứng dụng trên thế giới phải có một CCCD duy nhất. Bạn sẽ đổi tên gói mặc định từ `com.example.app` thành `vn.edu.tlu.campusportal`.
3. **Đóng dấu Chữ ký số Tuyệt mật (`Digital Keystore Signature`):** Bạn tự tay rèn ra một chiếc "Con dấu sắt" (`upload-keystore.jks`) được bảo vệ bằng mật khẩu. Con dấu này đóng vào bản dựng để chứng minh với Google rằng: *"Ứng dụng này chính xác do Kỹ sư TLU phát hành, không ai có thể làm giả hay can thiệp!"*
4. **Nén tối ưu & Gói hành lý (`Tree Shaking -> Android App Bundle .aab`):** Bạn ra lệnh cho trình biên dịch Flutter ép toàn bộ mã nguồn Dart thành mã nhị phân ARM64 siêu tốc (`AOT - Ahead of Time`), cắt gọt sạch sẽ mọi dòng code không dùng đến (`Tree Shaking`). Cuối cùng, đóng gói thành định dạng **`.aab` (`App Bundle`)** — công nghệ thông minh của Google giúp giảm dung lượng tải về của sinh viên xuống chỉ còn `15MB - 20MB`!

Hôm nay, buổi thực hành cuối cùng sẽ đưa bạn bước qua ranh giới của một sinh viên học việc để chính thức trở thành một **Kỹ sư Phát hành Mobile App thực thụ**!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Tùy biến Nhận diện Thương hiệu (`Brand Identity Setup`):** Sử dụng package `flutter_launcher_icons` và `flutter_native_splash` để tự động hóa khâu tạo biểu tượng ứng dụng và màn hình khởi động trên cả Android lẫn iOS.
- **Quản lý Định danh Gói (`Application ID & Package Naming`):** Cấu hình chuẩn xác `applicationId` trong `build.gradle.kts` và `Bundle Identifier` trong Xcode theo chuẩn tên miền ngược (`Reverse Domain Naming`: `vn.edu.tlu.cse441`).
- **Tạo & Cấu hình Chữ ký số (`Keystore Security Generation`):** Thành thạo lệnh `keytool` để khởi tạo tệp chữ ký số `.jks`, thiết lập tệp cấu hình bảo mật `key.properties` tách biệt khỏi Git.
- **Biên dịch Bản dựng Thương mại (`Production Release Build`):** Thực thi lệnh `flutter build appbundle --release` và `flutter build apk --release`, phân biệt rõ ưu/nhược điểm giữa tệp `.apk` truyền thống và `.aab` hiện đại.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!CAUTION]
> **CẢNH BÁO BẢO MẬT TỐI CAO VỀ TỆP CHỮ KÝ SỐ (`KEYSTORE SECURITY`)**  
> Đây là nguyên tắc sống còn của mọi kỹ sư phát hành ứng dụng di động:

1. **Không bao giờ làm mất tệp `upload-keystore.jks`:**  
   Một khi bạn đã dùng tệp `.jks` này để ký và tải ứng dụng lần đầu tiên lên Google Play Store, **Google sẽ ghi nhớ vĩnh viễn chữ ký đó**. Nếu bạn vô tình xóa mất tệp `.jks` hoặc quên mật khẩu, bạn **KHÔNG THỂ NÀO** tải bản cập nhật mới (`v1.0.1`) cho ứng dụng đó được nữa! Bắt buộc phải tạo ứng dụng mới từ con số 0!
2. **Tuyệt đối không đẩy `upload-keystore.jks` và `key.properties` lên GitHub công khai:**  
   Nếu kẻ gian có được tệp chữ ký và mật khẩu của bạn, chúng có thể biên dịch các ứng dụng chứa mã độc và phát hành dưới tên của chính bạn! **Luôn luôn thêm 2 tệp này vào `.gitignore` trước khi commit git!**
3. Khởi tạo sẵn project thực hành số 15 bằng lệnh: `flutter create cse441_lab15`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`), Java JDK (`v17+` - đi kèm Android Studio).
- **Bộ đôi Package Tự động hóa Giao diện Khởi động:**
  - `flutter_launcher_icons: ^0.13.1` (Tạo bộ icon đa độ phân giải).
  - `flutter_native_splash: ^2.4.0` (Tạo màn hình chào Native mượt mà).
- **Công cụ dòng lệnh Java (`Java Keytool`):** Dùng để sinh chữ ký số `.jks`.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện Khởi động & Quy trình Đóng gói (`UI Wireframe & Build Workflow`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 15](../assets/images/lab_15_ui.png)


Ứng dụng **TLU Production App (`cse441_lab15`)** minh họa quá trình chuyển đổi từ một project lập trình thô sang sản phẩm thương mại hóa hoàn chỉnh: từ Màn hình chào Native Splash mượt mà ngay khi chạm vào biểu tượng (`Icon`), quản lý chữ ký bảo mật `.jks` đến xuất xưởng gói `Android App Bundle (.aab)` siêu nhẹ. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện & Biểu tượng (`ASCII Splash & Icon Wireframe`)
```text
BƯỚC 1: BIỂU TƯỢNG TRÊN MÀN HÌNH CHÍNH      BƯỚC 2: MÀN HÌNH CHÀO NATIVE SPLASH
+-----------------------------------+        +-----------------------------------+
|  12:00                  [4G] [100%]|        |                                   |
|                                   |        |                                   |
|  +-------+  +-------+  +-------+  |        |                                   |
|  |  ( )  |  |  ( )  |  |  [🎓] |  |        |             (   🎓   )            |
|  +-------+  +-------+  +-------+  |        |        ĐẠI HỌC THỦY LỢI (TLU)     |
|   Shopee     Zalo      TLU Portal |        |         Campus Portal 2026        |
|                         [CHẠM VÀO]|        |                                   |
|                                   | =====> |                                   |
|                                   |        |                                   |
|  [=== KHÔNG GIAN HOME SCREEN ===] |        |                                   |
+-----------------------------------+        |                                   |
                                             |     (Đang nạp bộ máy Flutter Engine|
                                             |      và kiểm tra chữ ký .jks...)  |
                                             +-----------------------------------+
```

#### 2. Sơ đồ Quy trình Đóng gói Tối ưu Android App Bundle (`Mermaid Deployment Pipeline`)
```mermaid
graph TD
    subgraph Assets_Preparation [🎨 Chuẩn bị Tài nguyên & Tên miền]
        A[tlu_logo.png 1024x1024] --> B[flutter_launcher_icons : Tạo Icon đa độ phân giải hdpi..xxxhdpi]
        A --> C[flutter_native_splash : Tạo màn hình chào Native Android/iOS]
        D[android/app/build.gradle] --> E[Đổi Package Name: vn.edu.tlu.campusportal]
    end

    subgraph Security_Signing [🔐 Tạo Chữ ký Bảo mật Keystore]
        F[keytool command] --> G[(upload-keystore.jks : Chữ ký số RSA 2048-bit)]
        G --> H[android/key.properties : Biến bí mật storePassword / keyPassword]
        H --> I[.gitignore : Ngăn không đẩy mật khẩu lên GitHub]
    end

    subgraph Build_Production [🚀 Biên dịch & Xuất xưởng]
        E --> J[flutter build appbundle --release]
        G --> J
        H --> J
        J --> K[Gói đóng gói tối ưu: build/app/outputs/bundle/release/app-release.aab ~15MB]
        K --> L[☁️ Tải lên Google Play Console -> Phát hành cho 20.000 SV TLU]
    end

    style Assets_Preparation fill:#e6f2f2,stroke:#006666,stroke-width:2px
    style Security_Signing fill:#ffcccc,stroke:#cc0000,stroke-width:2px
    style Build_Production fill:#fff8e7,stroke:#ff9900,stroke-width:2px
```

---

### Bước 1. Trang bị Biểu tượng & Màn hình Chào (`Icons & Splash Screen`)

#### 1. Yêu cầu thực hiện
1. Chuẩn bị 01 file ảnh logo trường Đại học Thủy Lợi hình vuông, độ phân giải cao (`1024x1024 px`), định dạng `.png` (có nền trong suốt hoặc nền trắng đẹp mắt). Đặt tên tệp là `tlu_logo.png` và cất vào thư mục `assets/icons/tlu_logo.png` trong project `cse441_lab15`.
2. Mở Terminal, tải 2 package tự động hóa vào mục `dev_dependencies`:
```powershell
flutter pub add -d flutter_launcher_icons
flutter pub add -d flutter_native_splash
```
3. Mở tệp `pubspec.yaml`, cuộn xuống dưới cùng và bổ sung cấu hình sinh Icon & Splash tự động:
```yaml
# CẤU HÌNH TẠO ICON ỨNG DỤNG TỰ ĐỘNG
flutter_launcher_icons:
  android: "launcher_icon"
  ios: true
  image_path: "assets/icons/tlu_logo.png"
  min_sdk_android: 21

# CẤU HÌNH TẠO MÀN HÌNH CHÀO NATIVE SPLASH TỰ ĐỘNG
flutter_native_splash:
  color: "#006666" # Màu xanh Teal TLU
  image: "assets/icons/tlu_logo.png"
  android: true
  ios: true
```
4. Chạy bộ đôi lệnh sinh mã tự động trên Terminal:
```powershell
dart run flutter_launcher_icons
dart run flutter_native_splash:create
```
> *Trình tạo tự động sẽ cắt ảnh `tlu_logo.png` thành hàng chục kích thước (`mdpi`, `hdpi`, `xhdpi`, `xxhdpi`, `xxxhdpi`) và đặt thẳng vào các thư mục `android/app/src/main/res/` chuẩn xác từng mili-mét!*

---

### Bước 2. Thay đổi Định danh Gói (`Application ID / Package Name`)

#### 1. Yêu cầu thực hiện
Mặc định, ứng dụng Flutter có tên gói là `com.example.cse441_lab15`. Chúng ta phải đổi thành tên định danh độc quyền của trường Đại học Thủy Lợi: `vn.edu.tlu.campusportal`.

1. Mở tệp `android/app/build.gradle` (hoặc `android/app/build.gradle.kts` nếu dùng Kotlin DSL).
2. Tìm khối `defaultConfig` và chỉnh sửa dòng `applicationId`:
```groovy
defaultConfig {
    // ĐỔI TÊN GÓI TỪ com.example... SANG ĐỊNH DANH TLU
    applicationId = "vn.edu.tlu.campusportal"
    
    minSdk = flutter.minSdkVersion
    targetSdk = flutter.targetSdkVersion
    versionCode = flutterVersionCode.toInteger()
    versionName = flutterVersionName
}
```
3. Đồng bộ lại tên ứng dụng hiển thị trên màn hình chính (`App Label`): Mở `android/app/src/main/AndroidManifest.xml`, sửa thuộc tính `android:label`:
```xml
<application
    android:label="TLU Campus Portal"
    android:name="${applicationName}"
    android:icon="@mipmap/launcher_icon">
```

---

### Bước 3. Rèn Con Dấu Chữ Ký Số (`Keystore Generation & Setup`)

#### 1. Yêu cầu thực hiện
Chúng ta sẽ dùng lệnh `keytool` của Java để rèn ra một con dấu chữ ký mang tên `upload-keystore.jks` có thời hạn bảo mật 25 năm (`9125 ngày`).

1. Mở Terminal tại thư mục gốc của project `cse441_lab15`, di chuyển vào thư mục `android/app/`:
```powershell
cd android/app
```
2. Chạy lệnh tạo Keystore (Nhập mật khẩu khi được hỏi - ví dụ `tlu123456`, và điền thông tin: *First/Last name: TLU Mobile Dept, Organizational Unit: CSE441, City: Hanoi, Country: VN*):
```powershell
keytool -genkey -v -keystore upload-keystore.jks -keyalg RSA -keysize 2048 -validity 9125 -alias upload
```
> *Sau khi chạy xong, trong thư mục `android/app/` sẽ xuất hiện tệp `upload-keystore.jks`.*

3. Di chuyển quay lại thư mục `android/` (`cd ..`), tạo một tệp văn bản mới tên là `key.properties`. Điền mật khẩu và đường dẫn con dấu của bạn vào:
```properties
# Tệp: android/key.properties (TUYỆT ĐỐI KHÔNG ĐẨY LÊN GIT!)
storePassword=tlu123456
keyPassword=tlu123456
keyAlias=upload
storeFile=upload-keystore.jks
```

4. **Bảo mật Git (`.gitignore`):** Mở tệp `.gitignore` ở gốc dự án, bổ sung ngay 2 dòng cảnh báo:
```text
# BẢO MẬT CHỮ KÝ SỐ ANDROID
android/key.properties
android/app/upload-keystore.jks
```

5. **Liên kết Chữ ký vào trình biên dịch Gradle:** Mở lại tệp `android/app/build.gradle`, thêm cấu hình đọc tệp `key.properties` vào trước khối `android { ... }` và cấu hình khối `signingConfigs`:
```groovy
// 1. Đọc tệp key.properties nếu tồn tại
def keystoreProperties = new Properties()
def keystorePropertiesFile = rootProject.file('key.properties')
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(new FileInputStream(keystorePropertiesFile))
}

android {
    ...
    // 2. Định nghĩa cấu hình chữ ký Release
    signingConfigs {
        release {
            keyAlias = keystoreProperties['keyAlias']
            keyPassword = keystoreProperties['keyPassword']
            storeFile = keystoreProperties['storeFile'] ? file(keystoreProperties['storeFile']) : null
            storePassword = keystoreProperties['storePassword']
        }
    }

    buildTypes {
        release {
            // 3. Gắn chữ ký Release vào bản dựng xuất xưởng và bật nén tối ưu
            signingConfig = signingConfigs.release
            minifyEnabled true
            shrinkResources true
        }
    }
}
```

---

### Bước 4. Xây dựng Màn hình Giới thiệu Bản dựng (`ProductionReleaseScreen`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/production_release_screen.dart`. Màn hình này sẽ tổng kết toàn bộ cấu hình phát hành thương mại của ứng dụng TLU Campus Portal, hiển thị trạng thái chữ ký số, thông số `Application ID`, và hướng dẫn phân biệt `.apk` vs `.aab`:

#### 2. Mã nguồn `ProductionReleaseScreen`
```dart
// Tệp: lib/ui/production_release_screen.dart
import 'package:flutter/material.dart';

class ProductionReleaseScreen extends StatelessWidget {
  const ProductionReleaseScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('TLU CAMPUS PORTAL - PRODUCTION v1.0.0', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 15)),
        backgroundColor: Colors.teal.shade800,
        foregroundColor: Colors.white,
        centerTitle: true,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // 1. THẺ CHÚC MỪNG XUẤT XƯỞNG
            Container(
              padding: const EdgeInsets.all(24),
              decoration: BoxDecoration(
                gradient: LinearGradient(colors: [Colors.teal.shade700, Colors.blue.shade900]),
                borderRadius: BorderRadius.circular(24),
                boxShadow: const [BoxShadow(color: Colors.black26, blurRadius: 12, offset: Offset(0, 6))],
              ),
              child: Column(
                children: [
                  const CircleAvatar(
                    radius: 36,
                    backgroundColor: Colors.amber,
                    child: Icon(Icons.verified_user_rounded, size: 44, color: Colors.black87),
                  ),
                  const SizedBox(height: 16),
                  const Text(
                    'BẢN DỰNG THƯƠNG MẠI ĐÃ SẴN SÀNG!',
                    textAlign: TextAlign.center,
                    style: TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.w900),
                  ),
                  const SizedBox(height: 8),
                  Text(
                    'Ứng dụng đã vượt qua 15 bài thực hành kỹ thuật chuyên sâu của Khoa CNTT - Đại học Thủy Lợi (CSE441 - 2026).',
                    textAlign: TextAlign.center,
                    style: TextStyle(color: Colors.teal.shade100, fontSize: 13, height: 1.5),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 24),

            // 2. BẢNG THÔNG SỐ ĐỊNH DANH & CHỮ KÝ SỐ
            const Text('THÔNG SỐ PHÁT HÀNH CHÍNH THỨC (`METADATA`)', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: Colors.teal)),
            const SizedBox(height: 10),

            Card(
              elevation: 2,
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
              child: Padding(
                padding: const EdgeInsets.all(18),
                child: Column(
                  children: [
                    _buildMetaRow(Icons.fingerprint_rounded, 'Application ID (Gói)', 'vn.edu.tlu.campusportal', Colors.blue),
                    const Divider(height: 24),
                    _buildMetaRow(Icons.label_rounded, 'App Label (Tên hiển thị)', 'TLU Campus Portal', Colors.teal),
                    const Divider(height: 24),
                    _buildMetaRow(Icons.security_rounded, 'Chữ ký số (Keystore)', 'upload-keystore.jks (RSA 2048-bit)', Colors.green),
                    const Divider(height: 24),
                    _buildMetaRow(Icons.speed_rounded, 'Chế độ Biên dịch', 'Release AOT (ARM64 Binary)', Colors.purple),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 24),

            // 3. PHÂN BIỆT BẢN DỰNG APK VÀ APP BUNDLE
            const Text('HƯỚNG DẪN XUẤT XƯỞNG (`BUILD ARTIFACTS`)', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: Colors.teal)),
            const SizedBox(height: 10),

            Row(
              children: [
                Expanded(
                  child: _buildArtifactCard(
                    title: 'Android APK (.apk)',
                    command: 'flutter build apk --release',
                    sizeText: '~18.5 MB',
                    desc: 'Dùng để cài đặt trực tiếp, kiểm thử qua Zalo/Drive hoặc phân phối nội bộ.',
                    color: Colors.orange.shade700,
                  ),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: _buildArtifactCard(
                    title: 'App Bundle (.aab)',
                    command: 'flutter build appbundle --release',
                    sizeText: '~12.8 MB',
                    desc: 'Định dạng BẮT BUỘC để tải lên Google Play Store. Tối ưu dung lượng tải về.',
                    color: Colors.green.shade700,
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildMetaRow(IconData icon, String label, String value, Color color) {
    return Row(
      children: [
        CircleAvatar(radius: 20, backgroundColor: color.withOpacity(0.15), child: Icon(icon, color: color, size: 22)),
        const SizedBox(width: 14),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(label, style: const TextStyle(fontSize: 12, fontWeight: FontWeight.bold, color: Colors.grey)),
              const SizedBox(height: 2),
              Text(value, style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w900, color: Colors.black87)),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildArtifactCard({required String title, required String command, required String sizeText, required String desc, required Color color}) {
    return Card(
      elevation: 3,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
              decoration: BoxDecoration(color: color.withOpacity(0.15), borderRadius: BorderRadius.circular(8)),
              child: Text(title, style: TextStyle(color: color, fontWeight: FontWeight.w900, fontSize: 13)),
            ),
            const SizedBox(height: 10),
            Text(desc, style: TextStyle(fontSize: 12, color: Colors.grey.shade700, height: 1.4)),
            const SizedBox(height: 12),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(8),
              decoration: BoxDecoration(color: Colors.grey.shade100, borderRadius: BorderRadius.circular(6), border: Border.all(color: Colors.grey.shade300)),
              child: Text(command, style: const TextStyle(fontFamily: 'monospace', fontSize: 10, fontWeight: FontWeight.bold)),
            ),
            const SizedBox(height: 8),
            Align(
              alignment: Alignment.centerRight,
              child: Text('Dung lượng nén: $sizeText', style: TextStyle(fontSize: 11, fontWeight: FontWeight.w900, color: color)),
            ),
          ],
        ),
      ),
    );
  }
}
```

---

### Bước 5. Lắp ráp Điểm khởi chạy (`main.dart`) & Thực thi Biên dịch Xuất xưởng

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/production_release_screen.dart';

void main() => runApp(const Lab15ProductionApp());

class Lab15ProductionApp extends StatelessWidget {
  const Lab15ProductionApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Campus Portal',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const ProductionReleaseScreen(),
    );
  }
}
```

#### THỰC THI BƯỚC BIÊN DỊCH CUỐI CÙNG (`BUILD COMMANDS`)
Mở Terminal tại thư mục gốc `cse441_lab15`, hãy chạy 2 câu lệnh lịch sử để tạo ra sản phẩm hoàn chỉnh:

1. **Biên dịch tệp Cài đặt Trực tiếp APK (`Release APK`):**
```powershell
flutter build apk --release
```
> *Sau khi chạy khoảng 1-2 phút, Flutter sẽ thông báo:*  
> **`✓ Built build/app/outputs/flutter-apk/app-release.apk (18.5MB)`**  
> *(Bạn có thể chép tệp `app-release.apk` này vào điện thoại thật và cài đặt. Khi mở lên, logo trường Thủy Lợi hiển thị rực rỡ và chạy với tốc độ siêu mượt 60 FPS mà không hề bị cảnh báo bảo mật!)*

2. **Biên dịch Gói Đăng tải Google Play (`Android App Bundle - AAB`):**
```powershell
flutter build appbundle --release
```
> *Sau khi chạy xong, Flutter sẽ thông báo:*  
> **`✓ Built build/app/outputs/bundle/release/app-release.aab (12.8MB)`**  
> *(Đây chính là "Tấm vé thông hành" `app-release.aab` sẵn sàng tải lên Google Play Console!)*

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
Kiểm tra hiệu năng bộ nhớ và kích thước bản dựng (`Build Size Analysis`). Mở Terminal chạy lệnh phân tích kích thước chi tiết:
```powershell
flutter build apk --release --analyze-size
```
Khi lệnh hoàn tất, hệ thống sẽ sinh ra một tệp phân tích `apk-code-size-analysis_*.json`. Hãy mở công cụ **Flutter DevTools** trên trình duyệt để mở tệp JSON này và xem biểu đồ phân bố dung lượng của từng package/thư viện trong ứng dụng!

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu và cấu hình **Obfuscation (Làm rối mã nguồn C++/Dart)** để chống dịch ngược ứng dụng (`Reverse Engineering`). Thêm 2 cờ bảo mật cao cấp vào lệnh build:
```powershell
flutter build appbundle --release --obfuscate --split-debug-info=build/debug_info
```
Khám phá xem làm cách nào cờ `--obfuscate` biến tên các hàm quan trọng trong mã nhị phân thành những chuỗi ký tự ngẫu nhiên (`a()`, `b()`, `x1()`) khiến hacker không thể đọc trộm logic nghiệp vụ của trường TLU!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Phân biệt APK vs AAB:** Tại sao Google Play Store hiện nay **BẮT BUỘC** các nhà phát triển phải tải lên tệp `.aab` (`App Bundle`) thay vì tệp `.apk` truyền thống? Cơ chế *Dynamic Delivery* của `.aab` giúp tiết kiệm bao nhiêu phần trăm dung lượng bộ nhớ cho người dùng cuối?
2. **Bảo mật Chữ ký số:** Nếu bạn ký bản dựng bằng `upload-keystore.jks` và tải thành công lên Google Play Store (`v1.0.0`). Ba tháng sau, bạn mất tệp `.jks` và tự tạo ra một tệp `.jks` mới để ký bản `v1.1.0`. Google Play sẽ thông báo lỗi gì khi bạn tải bản `v1.1.0` lên?
3. **Cơ chế `Tree Shaking`:** Cờ `minifyEnabled true` và `shrinkResources true` trong tệp `build.gradle` có tác dụng gì trong quá trình biên dịch `AOT` của Flutter?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab15.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab15/` *(Đã dọn dẹp thư mục `build/` nhưng **BẮT BUỘC GIỮ LẠI tệp `pubspec.yaml` và `android/app/build.gradle`** đã cấu hình chữ ký)*.
- [ ] `01_custom_app_icon_splash.png`: Ảnh chụp màn hình điện thoại thực tế hiển thị rõ Biểu tượng ứng dụng TLU trên màn hình chính (`Home Screen`) và màn hình khởi động (`Native Splash Screen`).
- [ ] `02_production_summary_screen.png`: Ảnh chụp giao diện tổng kết `ProductionReleaseScreen` khi chạy trên bản dựng Release mượt mà.
- [ ] `03_terminal_build_success.png`: Ảnh chụp cửa sổ Terminal hiển thị dòng chữ xanh lá xác nhận đã biên dịch thành công cả 2 tệp: `app-release.apk` và `app-release.aab`.
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả) + **Lời kết cảm nhận sau khi hoàn thành toàn bộ 15 bài thực hành Flutter CSE441 năm 2026!**

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`Execution failed for task ':app:validateSigningRelease'.\nKeystore file not set for signing config release`** | Bạn đã bật `signingConfig = signingConfigs.release` trong `buildType release` nhưng **tệp `key.properties` không tồn tại** hoặc sai đường dẫn tới `upload-keystore.jks`. | Kiểm tra lại tệp `android/key.properties` bảo đảm đúng tên từng biến và tệp `.jks` thực sự nằm ở `android/app/`. |
| **`keystore password was incorrect` hoặc `Keystore was tampered with, or password was incorrect`** | Bạn gõ sai mật khẩu `storePassword` hoặc `keyPassword` trong tệp `key.properties` so với lúc chạy lệnh `keytool`. | Kiểm tra cẩn thận mật khẩu trong `key.properties`. Nếu quên hẳn mật khẩu, hãy chạy lại lệnh `keytool` để sinh một tệp `.jks` mới. |
| **Khi chạy lệnh `dart run flutter_launcher_icons` báo lỗi `File not found: assets/icons/tlu_logo.png`** | Tệp ảnh logo của bạn chưa được đặt đúng đường dẫn, hoặc bạn gõ sai tên đuôi mở rộng (`.png` thành `.jpg`). | Kiểm tra cây thư mục dự án và bảo đảm tệp ảnh tồn tại đúng tại `assets/icons/tlu_logo.png`. |
| **Ứng dụng chạy bản Debug rất mượt nhưng khi build Release APK cài lên máy lại bị trắng màn hình / crash khi bấm nút** | Trình nén mã (`ProGuard / R8 minification`) đã vô tình cắt gọt (`shrink`) mất một số lớp Model hoặc cờ phản chiếu (`Reflection / JSON serialization`). | Thêm quy tắc giữ lại mã trong `android/app/proguard-rules.pro` hoặc kiểm tra lại các khối `try-catch` bẫy lỗi null trong `fromJson`. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Hướng dẫn chính thức về Chuẩn bị và Phát hành Ứng dụng Android (`Build and Release for Android`):** [https://docs.flutter.dev/deployment/android](https://docs.flutter.dev/deployment/android)
2. **Chuẩn bị và Phát hành Ứng dụng lên iOS App Store (`Build and Release for iOS`):** [https://docs.flutter.dev/deployment/ios](https://docs.flutter.dev/deployment/ios)
3. **Tài liệu package `flutter_launcher_icons` và `flutter_native_splash`:** [https://pub.dev/packages/flutter_launcher_icons](https://pub.dev/packages/flutter_launcher_icons)
4. **Tối ưu hiệu năng và Kích thước ứng dụng Flutter (`Performance & Size Optimization`):** [https://docs.flutter.dev/perf/app-size](https://docs.flutter.dev/perf/app-size)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 15)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 15**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thực hiện đổi tên định danh gói ứng dụng (Package Name / Application ID) trong android/app/build.gradle từ mặc định sang định danh cá nhân của sinh viên: vn.edu.tlu.cse441.msv<MaSoSinhVien>.portal (ví dụ: vn.edu.tlu.cse441.msv2251172.portal). Cập nhật nhãn ứng dụng (app_name) trong strings.xml thành TLU Portal - [Họ Tên SV].
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Tự tạo tệp khóa bảo mật keystore.jks riêng bằng lệnh keytool -genkey -v -keystore ..., cấu hình khối signingConfigs trong build.gradle, thực hiện lệnh flutter build apk --release và flutter build appbundle --release. Trình bày trong video cảnh kiểm tra xác thực chữ ký số của tệp APK xuất xưởng bằng lệnh apksigner verify --print-certs build/app/outputs/flutter-apk/app-release.apk hoặc kiểm tra chi tiết dung lượng file AAB.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 15: HOÀN THIỆN, ĐÓNG GÓI RELEASE & ĐÁNH GIÁ HIỆU NĂNG SẢN PHẨM CÁ NHÂN ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Sinh viên tự chọn 1 trong các đồ án cá nhân từ Lab 01 đến Lab 14 (hoặc một ứng dụng di động thực tế phục vụ cộng đồng ĐHTL do sinh viên tự đề xuất). Thực hiện chuẩn hóa cấu hình sản phẩm chuyên nghiệp để sẵn sàng xuất xưởng lên App Store / Google Play.
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Tự thực hiện toàn bộ quy trình cấu hình Release Android: Đổi `Application ID` mang đúng định danh cá nhân (`vn.edu.tlu.cse441.msv<MSV>.<appname>`), tạo chữ ký số bảo mật `keystore.jks`, cấu hình khối `signingConfigs` và bật `ProGuard/R8` (`minifyEnabled true`) thu gọn mã nguồn.
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Thực hiện biên dịch thành công cả 2 định dạng: `flutter build apk --release` và `flutter build appbundle --release`. Trong video báo cáo, sinh viên trình bày cảnh mở bộ công cụ `Flutter DevTools` (hoặc `Performance Overlay`), quay thực tế trải nghiệm cuộn trang/thao tác trên thiết bị đạt chuẩn tốc độ khung hình `60 FPS` mượt mà và kiểm tra xác thực chữ ký số APK bằng `apksigner`!

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 15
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 15: Xuất xưởng TLU Campus Portal — Đóng gói Release AOT, Keystore & Build - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
