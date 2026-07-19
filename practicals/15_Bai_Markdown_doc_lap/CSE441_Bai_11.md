# BÀI 11. TƯƠNG TÁC CAMERA / THƯ VIỆN ẢNH VÀ XÂY DỰNG PHIẾU BÁO CÁO SỰ CỐ (`DEVICE HARDWARE`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Incident Reporter` - Ứng dụng Báo cáo Sự cố Khuôn viên Trường học (`Campus Incident Management App`) cho phép sinh viên gọi phần cứng **Máy ảnh (`Camera`)** để chụp ảnh minh chứng tại chỗ hoặc chọn từ **Thư viện (`Gallery`)**, nén tối ưu dung lượng ảnh (`Image Optimization`), và gửi phiếu báo cáo sự cố cơ sở vật chất về cho Ban Quản lý Đại học Thủy Lợi kèm kiểm tra hợp lệ (`Form Validation`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "ĐÔI MẮT CỦA CHIẾC SMARTPHONE VÀ BẰNG CHỨNG HIỆN TRƯỜNG"

> *"Một bức ảnh có giá trị bằng một nghìn lời nói. Trong quản lý cơ sở vật chất, bạn không thể chỉ nói 'Bóng đèn giảng đường bị hỏng' — bạn phải cho mọi người nhìn thấy bức ảnh hiện trường thực tế!"*

Hãy tưởng tượng bạn đang đi học ở nhà A1 Đại học Thủy Lợi thì phát hiện một chiếc điều hòa trong giảng đường bị rò rỉ nước chảy tràn ra sàn, hoặc một chiếc ghế bàn học bị gãy chân. Nếu sinh viên chỉ gửi một dòng tin nhắn văn bản về cho phòng Quản trị: *"Phòng 302 nhà A1 bị hỏng đồ"*, các bác kỹ thuật viên sẽ không biết chính xác thiết bị nào bị hỏng, mức độ nghiêm trọng ra sao để chuẩn bị đúng phụ tùng thay thế!

Chúng ta cần "mượn" **Đôi mắt của chiếc smartphone** — chính là cụm camera sắc nét và thư viện đa phương tiện. Nhưng khi lập trình di động với phần cứng máy ảnh, bạn phải đối mặt với 3 thách thức kỹ thuật lớn:

1. **Người gác cổng quyền riêng tư (`Runtime Permissions`):** Hệ điều hành Android và iOS cực kỳ nghiêm khắc! Bạn không thể tự ý bật camera của người dùng nếu họ chưa cho phép. Trước khi gọi camera, bạn phải gõ cửa xin quyền trong tệp cấu hình (`AndroidManifest.xml` / `Info.plist`).
2. **Chiếc cầu nối đa nền tảng (`XFile` vs `File`):** Trên web, trên iOS và trên Android, cách lưu trữ tệp tin khác hẳn nhau. Để lập trình viên không phải viết 3 đoạn mã khác nhau cho 3 hệ điều hành, Flutter tạo ra một chiếc cầu nối ma thuật mang tên **`XFile` (`Cross-platform File`)**. Khi sinh viên bấm chụp xong một tấm hình, ứng dụng nhận về một chiếc thẻ `XFile` chuẩn hóa, dùng được trên mọi thiết bị!
3. **Bài toán nén ảnh tiết kiệm băng thông (`Image Optimization`):** Một bức ảnh chụp từ camera 48MP của điện thoại hiện đại có dung lượng lên đến `15MB - 20MB`! Nếu 1.000 sinh viên cùng gửi báo cáo có ảnh gốc chưa qua nén, máy chủ của trường sẽ bị đầy ổ cứng và sập mạng chỉ sau vài ngày! Người kỹ sư thông minh luôn biết cách dùng tham số `imageQuality: 70` và `maxWidth: 1200` để ép dung lượng bức ảnh xuống chỉ còn `150KB` mà vẫn giữ được độ sắc nét rõ ràng từng chi tiết hiện trường!

Hôm nay, bạn sẽ làm chủ cách tương tác với phần cứng máy ảnh và xây dựng ứng dụng báo cáo sự cố chuyên nghiệp!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Tương tác Phần cứng (`Device Hardware Integration`):** Cài đặt package `image_picker`, gọi phần cứng Máy ảnh (`ImageSource.camera`) để chụp ảnh mới hoặc chọn ảnh có sẵn từ Thư viện (`ImageSource.gallery`).
- **Quản lý Quyền Hệ thống (`Permissions Management`):** Hiểu và thiết lập cấu trúc quyền truy cập camera và thư viện ảnh chuẩn mực trong `AndroidManifest.xml` (Android) và `Info.plist` (iOS).
- **Tối ưu Hóa Dữ liệu Ảnh (`Client-side Image Compression`):** Áp dụng các kỹ thuật thu nhỏ kích thước ảnh (`maxWidth/maxHeight`) và giảm tỷ lệ nén (`imageQuality`) để tối ưu dung lượng bộ nhớ.
- **Xây dựng Biểu mẫu Kèm Minh chứng (`Incident Form UX`):** Xây dựng giao diện báo cáo sự cố, hiển thị ảnh xem trước ngay sau khi chụp, xử lý thay thế/xóa ảnh minh chứng, và ràng buộc biểu mẫu (`Validation`).

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA KIẾN THỨC VÀ CẤU HÌNH TRƯỚC KHI LÀM LAB**  
> Hãy chú ý các điểm cốt lõi dưới đây về tương tác phần cứng:

1. **Xử lý giá trị `null` từ Camera:** Khi gọi lệnh `await _picker.pickImage(source: ImageSource.camera)`, sinh viên có thể bấm mở máy ảnh lên rồi **đổi ý bấm nút Cancel/Quay lại** mà không chụp ảnh! Khi đó, kết quả trả về sẽ là `null`. Bạn **BẮT BUỘC PHẢI KIỂM TRA `if (pickedFile != null)`** trước khi cập nhật vào UI để tránh lỗi crash!
2. **Cấu hình Máy ảo (`AVD Emulator`):** Nếu bạn chạy trên máy ảo Android Emulator, hãy vào **AVD Manager -> Advanced Settings -> Camera**, chuyển cả `Front` và `Back` sang chế độ **Emulated** hoặc **Webcam0** (giả lập camera bằng webcam máy tính). Nếu dùng điện thoại thật, trải nghiệm chụp ảnh sẽ sống động và nhanh nhất!
3. Khởi tạo sẵn project thực hành số 11 bằng lệnh: `flutter create cse441_lab11`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Tương tác Camera:** `image_picker: ^1.0.7` (hoặc mới nhất).
- **Mô hình Dữ liệu (`Models`):** Lớp `IncidentReport` lưu trữ thông tin báo cáo kèm đường dẫn ảnh `XFile`.
- **Thiết bị chạy thử:** Android Emulator / Điện thoại thật có Camera.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Luồng Xử lý Camera (`UI Wireframe & Hardware Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 11](../assets/images/lab_11_ui.png)


Ứng dụng **TLU Campus Incident Reporter (`cse441_lab11`)** cho phép sinh viên chụp ảnh minh chứng sự cố cơ sở vật chất bằng Camera hoặc chọn từ Thư viện ảnh, hiển thị xem trước (`Preview`) và nén ảnh tự động. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [📷] BÁO CÁO SỰ CỐ TLU (CAMERA & ẢNH)          [⚠️]  |
+-------------------------------------------------------+
|                                                       |
|   KHUNG HIỂN THỊ ẢNH MINH CHỨNG (`Image Preview Box`) |
|   +-----------------------------------------------+   |
|   |                  [CHƯA CÓ ẢNH]                |   |
|   |                  (   📷   )                   |   |
|   |         Chạm nút bên dưới để chụp ngay!        |   |
|   +-----------------------------------------------+   |
|   * Khi đã chụp/chọn ảnh -> Khung trên sẽ hiện ảnh thật|
|     kèm huy hiệu: [Đã nén ảnh xuống còn ~150KB]       |
|                                                       |
|   THÔNG TIN SỰ CỐ (`Incident Details Form`)           |
|   +-----------------------------------------------+   |
|   | Khu vực: [ Tòa nhà T45 - Phòng 201         ]   |   |
|   | Mô tả  : [ Điều hòa bị rò rỉ nước xuống bàn  ]   |   |
|   +-----------------------------------------------+   |
|                                                       |
|   THANH CÔNG CỤ CHỤP / CHỌN ẢNH                       |
|   +-----------------------+   +-----------------------+
|   | [📷 CHỤP BẰNG CAMERA] |   | [🖼️ CHỌN TỪ THƯ VIỆN] |
|   +-----------------------+   +-----------------------+
|                                                       |
|       +---------------------------------------+       |
|       |     [📤 GỬI BÁO CÁO CHO PHÒNG QT]     |       |
|       +---------------------------------------+       |
|                                                       |
+-------------------------------------------------------+
|  [=== STATUS ===] Sẵn sàng ghi nhận minh chứng        |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Luồng Tương tác Camera & Nén ảnh (`Mermaid Hardware Integration Flow`)
```mermaid
sequenceDiagram
    autonumber
    actor Student as 🧑‍💻 Sinh viên TLU
    participant UI as 📱 IncidentReportScreen
    participant Picker as 🛠️ ImagePicker (Package)
    participant OS as 🤖 Android / iOS Camera Hardware

    Student->>UI: Bấm nút "[📷 CHỤP BẰNG CAMERA]"
    UI->>Picker: _picker.pickImage(source: ImageSource.camera, maxWidth: 1200, imageQuality: 75)
    Picker->>OS: Xin quyền Camera & Kích hoạt ứng dụng máy ảnh gốc (`Native Camera App`)
    
    alt Người dùng bấm Hủy (Cancel)
        OS-->>Picker: Trả về null
        Picker-->>UI: pickedFile = null
        UI->>UI: Kiểm tra `if (pickedFile == null) return;` -> Không làm gì cả!
    else Người dùng bấm Chụp & Đồng ý (OK)
        OS->>OS: Nén ảnh xuống chiều ngang tối đa 1200px & chất lượng 75% (~150KB)
        OS-->>Picker: Trả về tệp ảnh nén tạm thời (`Temp Cache File path`)
        Picker-->>UI: Trả về đối tượng `XFile`
        UI->>UI: setState(() => _selectedImage = File(pickedFile.path))
        UI->>UI: Rebuild -> Hiển thị ảnh minh chứng lên Card Image Preview mượt mà!
    end
```

---

### Bước 1. Cài đặt Package & Cấu hình Quyền (`Permissions`)

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab11` trên VS Code.
2. Mở Terminal, cài đặt thư viện gọi camera của Google:
```powershell
flutter pub add image_picker
```
3. **Cấu hình Android Permissions (`android/app/src/main/AndroidManifest.xml`):**  
Thêm các thẻ xin quyền truy cập Máy ảnh và Bộ nhớ vào ngay trên thẻ `<application>`:
```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <!-- Quyền truy cập Máy ảnh -->
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-feature android:name="android.hardware.camera" android:required="false" />
    <uses-feature android:name="android.hardware.camera.autofocus" android:required="false" />
    
    <!-- Quyền đọc ghi ảnh từ thư viện -->
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
    
    <application ...>
```

---

### Bước 2. Mô hình hóa Phiếu Báo cáo Sự cố (`IncidentReport Class`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/models/incident_report.dart`. Lớp này sẽ chứa thông tin về phòng học/khu vực xảy ra sự cố, mức độ khẩn cấp, mô tả chi tiết, và đối tượng ảnh chụp (`XFile`):

#### 2. Mã nguồn `IncidentReport`
```dart
// Tệp: lib/models/incident_report.dart
import 'package:image_picker/image_picker.dart';

class IncidentReport {
  final String title;
  final String location; // 'Phòng 302 - Nhà A1', 'Giảng đường T45'...
  final String category; // 'Điện/Đèn', 'Điều hòa/Quạt', 'Bàn ghế', 'Khác'
  final String description;
  final String urgencyLevel; // 'Bình thường', 'Cần gấp', 'Khẩn cấp nguy hiểm'
  final XFile? imageEvidence; // Ảnh minh chứng (XFile hỗ trợ đa nền tảng)
  final DateTime timestamp;

  const IncidentReport({
    required this.title,
    required this.location,
    required this.category,
    required this.description,
    required this.urgencyLevel,
    this.imageEvidence,
    required this.timestamp,
  });
}
```

---

### Bước 3. Xây dựng Khung Lựa chọn & Xem trước Ảnh (`ImagePickerBox Widget`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/widgets/image_picker_box.dart`. Widget này hiển thị một khung đứt đoạn (`Border.all`) nếu chưa có ảnh, khi bấm vào sẽ mở ra Menu lật dưới (`showModalBottomSheet`) cho sinh viên chọn **Chụp từ Camera** hoặc **Chọn từ Thư viện**. Nếu đã có ảnh, hiển thị ảnh xem trước sắc nét kèm nút Xóa/Chụp lại:

#### 2. Mã nguồn `ImagePickerBox`
```dart
// Tệp: lib/ui/widgets/image_picker_box.dart
import 'dart:io';
import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';

class ImagePickerBox extends StatelessWidget {
  final XFile? selectedImage;
  final Function(ImageSource source) onPickImage;
  final VoidCallback onRemoveImage;

  const ImagePickerBox({
    super.key,
    required this.selectedImage,
    required this.onPickImage,
    required this.onRemoveImage,
  });

  // Mở Menu lật dưới cho phép chọn nguồn ảnh
  void _showImageSourceSheet(BuildContext context) {
    showModalBottomSheet(
      context: context,
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(24))),
      builder: (ctx) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 20, horizontal: 16),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              const Text('CHỌN MINH CHỨNG SỰ CỐ', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 16)),
              const SizedBox(height: 16),
              ListTile(
                leading: const CircleAvatar(backgroundColor: Colors.teal, child: Icon(Icons.camera_alt_rounded, color: Colors.white)),
                title: const Text('Chụp ảnh trực tiếp từ Camera', style: TextStyle(fontWeight: FontWeight.bold)),
                subtitle: const Text('Mở máy ảnh chụp hiện trường sự cố ngay lập tức'),
                onTap: () {
                  Navigator.pop(ctx);
                  onPickImage(ImageSource.camera);
                },
              ),
              const Divider(),
              ListTile(
                leading: const CircleAvatar(backgroundColor: Colors.blue, child: Icon(Icons.photo_library_rounded, color: Colors.white)),
                title: const Text('Chọn ảnh từ Thư viện máy', style: TextStyle(fontWeight: FontWeight.bold)),
                subtitle: const Text('Lấy ảnh đã chụp từ trước trong Album'),
                onTap: () {
                  Navigator.pop(ctx);
                  onPickImage(ImageSource.gallery);
                },
              ),
            ],
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const Text('ẢNH MINH CHỨNG HIỆN TRƯỜNG (*)', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: Colors.teal)),
        const SizedBox(height: 8),

        // TRẠNG THÁI 1: CHƯA CÓ ẢNH (HIỆN KHUNG CHỌN)
        if (selectedImage == null)
          InkWell(
            onTap: () => _showImageSourceSheet(context),
            borderRadius: BorderRadius.circular(16),
            child: Container(
              height: 180,
              width: double.infinity,
              decoration: BoxDecoration(
                color: Colors.teal.shade50.withOpacity(0.5),
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: Colors.teal.shade400, width: 2, style: BorderStyle.solid),
              ),
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Icon(Icons.add_a_photo_rounded, size: 52, color: Colors.teal.shade600),
                  const SizedBox(height: 12),
                  const Text('Chạm vào đây để chụp hoặc tải ảnh lên', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 15, color: Colors.black87)),
                  const SizedBox(height: 4),
                  Text('Hỗ trợ JPG/PNG - Tự động nén tối ưu dưới 200KB', style: TextStyle(fontSize: 12, color: Colors.grey.shade600)),
                ],
              ),
            ),
          )
        // TRẠNG THÁI 2: ĐÃ CÓ ẢNH (HIỆN ẢNH XEM TRƯỚC VÀ NÚT THAY ĐỔI)
        else
          Stack(
            children: [
              ClipRRect(
                borderRadius: BorderRadius.circular(16),
                child: Image.file(
                  File(selectedImage!.path),
                  height: 240,
                  width: double.infinity,
                  fit: BoxFit.cover,
                ),
              ),
              // Nút xóa ảnh góc trên bên phải
              Positioned(
                top: 10,
                right: 10,
                child: CircleAvatar(
                  backgroundColor: Colors.black.withOpacity(0.7),
                  child: IconButton(
                    icon: const Icon(Icons.delete_rounded, color: Colors.white, size: 20),
                    tooltip: 'Xóa ảnh này',
                    onPressed: onRemoveImage,
                  ),
                ),
              ),
              // Nút chụp lại ảnh góc dưới bên phải
              Positioned(
                bottom: 10,
                right: 10,
                child: ElevatedButton.icon(
                  onPressed: () => _showImageSourceSheet(context),
                  icon: const Icon(Icons.change_circle_rounded, size: 18),
                  label: const Text('Đổi ảnh khác', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12)),
                  style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white, elevation: 4),
                ),
              ),
            ],
          ),
      ],
    );
  }
}
```

---

### Bước 4. Xây dựng Màn hình Báo cáo (`IncidentReportScreen`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/incident_report_screen.dart`. Màn hình này chứa biểu mẫu (`GlobalKey<FormState>`), xử lý gọi `ImagePicker.pickImage` với tham số nén `maxWidth: 1200` và `imageQuality: 75`, và hiển thị thông báo tổng kết khi gửi thành công:

#### 2. Mã nguồn `IncidentReportScreen`
```dart
// Tệp: lib/ui/incident_report_screen.dart
import 'dart:io';
import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';
import '../models/incident_report.dart';
import 'widgets/image_picker_box.dart';

class IncidentReportScreen extends StatefulWidget {
  const IncidentReportScreen({super.key});

  @override
  State<IncidentReportScreen> createState() => _IncidentReportScreenState();
}

class _IncidentReportScreenState extends State<IncidentReportScreen> {
  final _formKey = GlobalKey<FormState>();
  final _titleController = TextEditingController();
  final _locationController = TextEditingController();
  final _descriptionController = TextEditingController();

  String _selectedCategory = 'Điện/Đèn';
  String _selectedUrgency = 'Bình thường';
  
  // Biến lưu trữ tệp ảnh đã chọn (XFile)
  XFile? _selectedImage;
  
  final ImagePicker _picker = ImagePicker();

  final List<String> _categories = ['Điện/Đèn', 'Điều hòa/Quạt', 'Bàn ghế', 'Khung cửa/Kính', 'Khác'];
  final List<String> _urgencyLevels = ['Bình thường', 'Cần gấp', 'Khẩn cấp nguy hiểm'];

  @override
  void dispose() {
    _titleController.dispose();
    _locationController.dispose();
    _descriptionController.dispose();
    super.dispose();
  }

  // PHƯƠNG THỨC GỌI CAMERA / THƯ VIỆN KÈM NÉN ẢNH
  Future<void> _pickImageWithOptimization(ImageSource source) async {
    try {
      final XFile? pickedFile = await _picker.pickImage(
        source: source,
        // NÉN ẢNH TỐI ƯU: Thu nhỏ kích thước tối đa xuống 1200px và giảm độ phân giải xuống 75%
        maxWidth: 1200,
        maxHeight: 1200,
        imageQuality: 75,
      );

      // Nếu người dùng bấm Quản lại (không chọn ảnh) -> Trả về
      if (pickedFile == null) return;

      setState(() {
        _selectedImage = pickedFile;
      });
    } catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text(' [!] Lỗi truy cập Camera/Thư viện: $e'), backgroundColor: Colors.red),
      );
    }
  }

  // Hàm xử lý gửi Phiếu báo cáo sự cố
  void _submitReport() async {
    // 1. Kiểm tra tính hợp lệ của các trường văn bản
    if (!_formKey.currentState!.validate()) return;

    // 2. Kiểm tra bắt buộc phải có ảnh minh chứng
    if (_selectedImage == null) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text(' [!] Vui lòng chụp hoặc chọn 01 bức ảnh minh chứng hiện trường!'),
          backgroundColor: Colors.orange,
          behavior: SnackBarBehavior.floating,
        ),
      );
      return;
    }

    // Tính toán dung lượng tệp thực tế sau khi nén
    final file = File(_selectedImage!.path);
    final int bytes = await file.length();
    final double kbSize = bytes / 1024;

    final report = IncidentReport(
      title: _titleController.text.trim(),
      location: _locationController.text.trim(),
      category: _selectedCategory,
      description: _descriptionController.text.trim(),
      urgencyLevel: _selectedUrgency,
      imageEvidence: _selectedImage,
      timestamp: DateTime.now(),
    );

    if (!mounted) return;

    // HIỂN THỊ HỘP THOẠI TỔNG KẾT THÀNH CÔNG
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: const Row(
          children: [
            Icon(Icons.check_circle_rounded, color: Colors.green, size: 28),
            SizedBox(width: 10),
            Text('ĐÃ GỬI BÁO CÁO!', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 16)),
          ],
        ),
        content: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              ClipRRect(
                borderRadius: BorderRadius.circular(12),
                child: Image.file(File(report.imageEvidence!.path), height: 160, width: double.infinity, fit: BoxFit.cover),
              ),
              const SizedBox(height: 12),
              Text('Khu vực: ${report.location}', style: const TextStyle(fontWeight: FontWeight.bold)),
              Text('Danh mục: ${report.category} | Mức độ: ${report.urgencyLevel}', style: TextStyle(color: Colors.grey.shade700, fontSize: 13)),
              const Divider(height: 16),
              Text('Chi tiết: "${report.description}"', style: const TextStyle(fontStyle: FontStyle.italic, fontSize: 13)),
              const SizedBox(height: 8),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                decoration: BoxDecoration(color: Colors.green.shade50, borderRadius: BorderRadius.circular(8)),
                child: Text('Dung lượng ảnh sau nén: ${kbSize.toStringAsFixed(1)} KB (Siêu tối ưu!)', style: TextStyle(color: Colors.green.shade800, fontWeight: FontWeight.bold, fontSize: 12)),
              ),
            ],
          ),
        ),
        actions: [
          ElevatedButton(
            onPressed: () {
              Navigator.pop(ctx);
              _resetForm(); // Xóa trắng form cho báo cáo tiếp theo
            },
            style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
            child: const Text('Hoàn tất & Làm mới'),
          ),
        ],
      ),
    );
  }

  void _resetForm() {
    _titleController.clear();
    _locationController.clear();
    _descriptionController.clear();
    setState(() {
      _selectedImage = null;
      _selectedCategory = 'Điện/Đèn';
      _selectedUrgency = 'Bình thường';
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('BÁO CÁO SỰ CỐ CAMPUS TLU', style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // 1. KHUNG CHỌN ẢNH MINH CHỨNG
              ImagePickerBox(
                selectedImage: _selectedImage,
                onPickImage: _pickImageWithOptimization,
                onRemoveImage: () => setState(() => _selectedImage = null),
              ),
              const SizedBox(height: 24),

              // 2. BIỂU MẪU THÔNG TIN SỰ CỐ
              const Text('THÔNG TIN CHI TIẾT SỰ CỐ', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: Colors.teal)),
              const SizedBox(height: 10),

              Card(
                elevation: 2,
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: Column(
                    children: [
                      // Tiêu đề ngắn gọn
                      TextFormField(
                        controller: _titleController,
                        decoration: const InputDecoration(labelText: 'Tóm tắt sự cố (VD: Hỏng quạt trần)', border: OutlineInputBorder(), prefixIcon: Icon(Icons.title_rounded)),
                        validator: (value) => value == null || value.trim().isEmpty ? 'Vui lòng nhập tóm tắt sự cố' : null,
                      ),
                      const SizedBox(height: 14),

                      // Địa điểm phòng
                      TextFormField(
                        controller: _locationController,
                        decoration: const InputDecoration(labelText: 'Vị trí cụ thể (VD: Phòng 302 - Nhà A1)', border: OutlineInputBorder(), prefixIcon: Icon(Icons.room_rounded)),
                        validator: (value) => value == null || value.trim().isEmpty ? 'Vui lòng nhập vị trí phòng học' : null,
                      ),
                      const SizedBox(height: 14),

                      // Chọn danh mục & mức độ khẩn cấp
                      Row(
                        children: [
                          Expanded(
                            child: DropdownButtonFormField<String>(
                              value: _selectedCategory,
                              decoration: const InputDecoration(labelText: 'Danh mục', border: OutlineInputBorder()),
                              items: _categories.map((c) => DropdownMenuItem(value: c, child: Text(c, style: const TextStyle(fontSize: 13)))).toList(),
                              onChanged: (val) => setState(() => _selectedCategory = val!),
                            ),
                          ),
                          const SizedBox(width: 12),
                          Expanded(
                            child: DropdownButtonFormField<String>(
                              value: _selectedUrgency,
                              decoration: const InputDecoration(labelText: 'Độ khẩn cấp', border: OutlineInputBorder()),
                              items: _urgencyLevels.map((u) => DropdownMenuItem(value: u, child: Text(u, style: const TextStyle(fontSize: 13)))).toList(),
                              onChanged: (val) => setState(() => _selectedUrgency = val!),
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 14),

                      // Mô tả chi tiết
                      TextFormField(
                        controller: _descriptionController,
                        maxLines: 3,
                        decoration: const InputDecoration(labelText: 'Mô tả chi tiết hiện trạng thiết bị...', border: OutlineInputBorder()),
                        validator: (value) => value == null || value.trim().isEmpty ? 'Vui lòng mô tả chi tiết hiện trạng' : null,
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 30),

              // 3. NÚT GỬI PHIẾU BÁO CÁO
              SizedBox(
                width: double.infinity,
                child: ElevatedButton.icon(
                  onPressed: _submitReport,
                  icon: const Icon(Icons.send_rounded),
                  label: const Text('GỬI PHIẾU BÁO CÁO SỰ CỐ', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
                  style: ElevatedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 18),
                    backgroundColor: Colors.teal,
                    foregroundColor: Colors.white,
                    elevation: 6,
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
                  ),
                ),
              ),
            ],
          ),
        ),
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
import 'ui/incident_report_screen.dart';

void main() => runApp(const Lab11HardwareApp());

class Lab11HardwareApp extends StatelessWidget {
  const Lab11HardwareApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Campus Incident Reporter',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const IncidentReportScreen(),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run` trên điện thoại ảo/thật.  
> 1. Bấm vào nút gửi khi chưa có ảnh -> Ứng dụng hiện cảnh báo màu cam bắt buộc phải có ảnh!  
> 2. Chạm vào khung chụp ảnh -> Menu lật dưới xuất hiện. Chọn **Chụp ảnh trực tiếp từ Camera** -> Cấp quyền cho app -> Bấm nút chụp ảnh và xác nhận OK.  
> 3. Ảnh chụp sắc nét lập tức xuất hiện trên giao diện. Nhập thông tin sự cố và bấm **[GỬI PHIẾU BÁO CÁO SỰ CỐ]**. Hộp thoại thành công hiện lên cho thấy bức ảnh đã được nén tối ưu chỉ còn `~145.2 KB` cực kỳ nhẹ nhàng!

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
Thêm chức năng **"Chọn nhiều ảnh cùng lúc (`pickMultiImage`)"**. Tìm hiểu phương thức `await _picker.pickMultiImage(imageQuality: 70)` của `image_picker`. Cho phép sinh viên chọn tối đa 03 bức ảnh minh chứng từ thư viện và hiển thị chúng thành một chuỗi ảnh nằm ngang (`ListView` ngang) bên dưới tiêu đề!

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu và triển khai thêm tính năng **Quay video sự cố ngắn tối đa 15 giây (`pickVideo`)**. Sử dụng phương thức `await _picker.pickVideo(source: ImageSource.camera, maxDuration: const Duration(seconds: 15))` để cho phép sinh viên ghi hình lại cảnh điều hòa đang nhỏ giọt hoặc quạt đang kêu to để Ban quản lý có hình ảnh trực quan nhất!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm `XFile`:** Tại sao `image_picker` lại trả về đối tượng `XFile` thay vì đối tượng `File` thông thường của thư viện `dart:io`? Nếu chạy ứng dụng trên nền tảng Web (`Flutter Web`), đối tượng `File` của `dart:io` có hoạt động được không?
2. **Quản lý dung lượng ảnh:** Khi gọi `pickImage`, nếu bạn bỏ qua hai tham số `maxWidth: 1200` và `imageQuality: 75` mà giữ nguyên ảnh gốc `48MP` từ camera điện thoại hiện đại, những rủi ro nào sẽ xảy ra khi sinh viên gửi báo cáo sự cố qua mạng 3G/4G yếu?
3. **Quyền riêng tư:** Điều gì sẽ xảy ra nếu bạn gọi lệnh `pickImage(source: ImageSource.camera)` trên thiết bị iOS (iPhone/iPad) mà bạn lại **quên chưa thêm key `NSCameraUsageDescription`** trong tệp `ios/Runner/Info.plist`?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab11.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab11/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_camera_permission_prompt.png`: Ảnh chụp màn hình điện thoại khi hệ điều hành vừa hiện hộp thoại hỏi xin quyền truy cập Camera/Thư viện ảnh (`Allow / Deny`).
- [ ] `02_incident_form_preview.png`: Ảnh chụp màn hình biểu mẫu báo cáo sự cố đã điền đầy đủ thông tin và hiển thị rõ ảnh xem trước vừa chụp từ camera.
- [ ] `03_submit_success_dialog.png`: Ảnh chụp màn hình Hộp thoại tổng kết báo cáo thành công hiển thị rõ dung lượng ảnh sau khi đã nén tối ưu (ví dụ `~150.4 KB`).
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **Ứng dụng bị Crash ngầm / Văng ra ngay lập tức khi bấm vào nút Mở Camera trên thiết bị thật iOS/Android** | Bạn **quên chưa thêm quyền (`Permissions`)** vào tệp `AndroidManifest.xml` hoặc `Info.plist`. Hệ điều hành tự động tiêu diệt (`Kill`) ngay lập tức các ứng dụng cố tình gọi camera trái phép! | Kiểm tra lại tệp `AndroidManifest.xml` (Android) và bổ sung key `NSCameraUsageDescription` trong `ios/Runner/Info.plist` (iOS). |
| **`Null check operator used on a null value` (`pickedFile!.path`) sau khi bấm mở camera rồi quay lại không chụp** | Trong hàm chụp ảnh, khi người dùng đổi ý bấm nút Back/Cancel, `pickImage()` sẽ trả về `null`. Bạn lại dùng dấu `!` để ép kiểu không null (`pickedFile!.path`) gây crash! | **Luôn nhớ quy tắc kiểm tra Null:** Thêm dòng kiểm tra `if (pickedFile == null) return;` ngay sau dòng `await pickImage()`. |
| **Ảnh chụp hiển thị bị xoay ngang 90 độ hoặc ngược đầu trên một số dòng điện thoại Samsung/Xiaomi** | Cảm biến chiều (`EXIF Orientation`) của camera một số hãng không tự đồng bộ với UI của Flutter. | Sử dụng widget `Image.file(File(path), fit: BoxFit.cover)` và kết hợp với tham số nén `maxWidth/maxHeight` của `image_picker` sẽ tự động quay chuẩn chiều ảnh EXIF. |
| **Lỗi `PlatformException(channel-error, Unable to establish connection on channel...)` khi vừa tải thêm package vào** | Bạn vừa mới chạy lệnh `flutter pub add image_picker` khi ứng dụng đang chạy, sau đó chỉ bấm `Hot Reload` (`r`). | Các package giao tiếp phần cứng Camera/GPS/File đều chứa mã nhị phân Native C++/Java. Bắt buộc phải bấm **Stop** tắt hẳn app rồi chạy lại từ đầu (`Cold Boot`). |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Tài liệu chính thức của `image_picker`:** [https://pub.dev/packages/image_picker](https://pub.dev/packages/image_picker)
2. **Hướng dẫn chụp ảnh từ Camera trong Flutter (`Cookbook`):** [https://docs.flutter.dev/cookbook/plugins/picture-using-camera](https://docs.flutter.dev/cookbook/plugins/picture-using-camera)
3. **Quy định về Quyền riêng tư và Xin quyền truy cập máy ảnh của Android (`Camera Permissions`):** [https://developer.android.com/training/camera](https://developer.android.com/training/camera)
4. **Hiểu về đối tượng `XFile` và tương tác tệp đa nền tảng:** [https://pub.dev/packages/cross_file](https://pub.dev/packages/cross_file)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 11)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 11**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Nâng cấp chức năng chọn ảnh từ thô sơ (pickImage) lên "Chọn nhiều ảnh minh chứng sự cố cùng lúc (pickMultiImage)", hiển thị danh sách các ảnh vừa chụp/chọn dưới dạng lưới GridView cuộn ngang.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Thêm trường chọn "Mức độ nghiêm trọng của sự cố (Severity Level)" bằng DropdownButtonFormField với 3 mức: Nhẹ (Sửa trong tuần), Trung bình (Sửa trong 24h), Khẩn cấp - Nguy hiểm (Sửa ngay lập tức). Cảnh báo màu đỏ và yêu cầu bắt buộc phải chụp ảnh minh chứng nếu người dùng chọn mức Khẩn cấp - Nguy hiểm.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 11: ỨNG DỤNG GIÁM ĐỊNH & ĐÁNH GIÁ TÌNH TRẠNG PHÒNG Ở KÝ TÚC XÁ ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Sử dụng gói `image_picker` và cấu hình quyền truy cập phần cứng Camera/Thư viện ảnh trên `AndroidManifest.xml` và `Info.plist` để xây dựng biên bản kiểm tra tình trạng tài sản phòng Ký túc xá ĐHTL đầu năm học.
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Thiết lập danh sách kiểm kê tài sản phòng (`Checklist` gồm: Bàn học cá nhân, Giường tầng, Tủ quần áo, Hệ thống đèn điện, Quạt trần). Đối với mỗi hạng mục, sinh viên chọn trạng thái (`Tốt`, `Hỏng nhẹ`, `Cần thay thế khẩn cấp`) và **bắt buộc phải chụp/chọn ít nhất 1-3 bức ảnh minh chứng thực tế** đính kèm.
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Xây dựng chức năng `Tổng hợp & Xuất biên bản (`Inspection Summary Report`)`: Trình bày toàn bộ kết quả giám định dưới dạng một báo cáo tổng thể trực quan, hiển thị rõ số lượng tài sản hư hỏng, các ảnh minh chứng đã chụp kèm theo thời gian chụp thực tế để chuẩn bị gửi lên Ban Quản lý Ký túc xá.

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 11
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 11: Báo cáo sự cố Campus TLU — Truy cập Máy ảnh () & Phần cứng - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
