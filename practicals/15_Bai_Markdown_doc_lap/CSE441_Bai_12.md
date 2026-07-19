# BÀI 12. DỊCH VỤ ĐỊNH VỊ GPS VÀ THUẬT TOÁN ĐIỂM DANH KHOẢNG CÁCH (`GEOLOCATION & GEOFENCING`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus GPS Attendance Check-in` - Ứng dụng Điểm danh Sinh viên Thông minh theo Tọa độ GPS (`GPS Geofencing Attendance App`) cho phép truy xuất chính xác tọa độ thời gian thực của thiết bị (`Latitude / Longitude`), tính toán khoảng cách toán học cực nhanh đến tâm Trường Đại học Thủy Lợi bằng **Công thức Haversine**, và tự động khóa/mở khóa nút **"Điểm Danh Vào Lớp"** dựa trên bán kính cho phép (`Geofence Radius <= 300m`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "CHIẾC LA BÀN ĐỊNH VỊ VÀ NGƯỜI GÁC CỔNG BÁN KÍNH 300 MÉT"

> *"Làm thế nào để thầy giáo biết bạn đang ngồi trong hội trường T45 thật sự, chứ không phải đang nằm trùm chăn ở phòng trọ và bấm nút Điểm danh hộ bạn bè? Câu trả lời nằm ở những vệ tinh GPS bay cách chúng ta 20.000 kilômét trên bầu trời!"*

Hãy tưởng tượng Đại học Thủy Lợi triển khai hệ thống điểm danh tự động trên app sinh viên để thay thế việc gọi tên từng người mất 15 phút đầu giờ. Bài toán đặt ra: Nếu nút "Điểm Danh" cứ sáng rực trên app ở bất kỳ đâu, sinh viên đang đi chơi hoặc ở nhà vẫn có thể bấm điểm danh thành công!

Chúng ta cần cử ra một **"Người gác cổng bán kính 300 mét" (`Geofence Gatekeeper`)**. Người gác cổng này hoạt động theo 3 bước chặt chẽ:

1. **Khảo sát tọa độ mục tiêu (`Target Coordinates`):** Cột cờ trung tâm của trường Đại học Thủy Lợi (Số 175 Tây Sơn, Đống Đa, Hà Nội) được xác định chính xác ở tọa độ Vĩ độ `21.0074° N` và Kinh độ `105.8248° E`.
2. **Hỏi thăm vệ tinh lấy tọa độ hiện tại (`geolocator.getCurrentPosition`):** Khi sinh viên mở app, ứng dụng sẽ gửi tín hiệu lên các vệ tinh GPS ngoài vũ trụ để đo tọa độ hiện tại của chiếc điện thoại trong tay sinh viên (`User Latitude / Longitude`). Nhưng trước khi đo, bạn phải vượt qua khâu kiểm tra an ninh khắt khe: *Bật định vị của máy (`Location Service`)* và *Xin quyền truy cập địa điểm (`Location Permission`)*.
3. **Áp dụng thước đo hình cầu Haversine (`Haversine Distance Formula`):** Trái Đất của chúng ta hình cầu chứ không phải mặt phẳng! Bạn không thể dùng định lý Pytago đơn giản để tính khoảng cách giữa 2 tọa độ GPS. Người gác cổng sử dụng công thức toán học **Haversine** (hoặc hàm `Geolocator.distanceBetween()`) để đo chính xác từng mét khoảng cách từ điện thoại đến tâm trường học:
   - Nếu khoảng cách tính ra là `125 mét` ($\le 300m$): Người gác cổng cười tươi, nút **[ĐIỂM DANH NGAY]** chuyển màu xanh lá rực rỡ và cho phép điểm danh!
   - Nếu khoảng cách tính ra là `4.5 kilômét` ($> 300m$): Người gác cổng lắc đầu, nút điểm danh bị khóa xám (`Disabled`) kèm dòng thông báo: *"Bạn đang ở quá xa trường học (`4.5 km`). Vui lòng di chuyển vào khu vực khuôn viên TLU để điểm danh!"*

Hôm nay, bạn sẽ chính thức nắm giữ chìa khóa định vị không gian và làm chủ thuật toán địa lý trong Flutter!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Làm chủ Thư viện Định vị (`Geolocator Mastery`):** Cài đặt và khai thác package `geolocator` để kiểm tra trạng thái bật/tắt GPS hệ thống (`isLocationServiceEnabled`) và xử lý luồng xin quyền địa điểm (`checkPermission / requestPermission`).
- **Lấy Tọa độ Thời gian thực (`GPS Positioning`):** Thực thi phương thức `getCurrentPosition` với độ chính xác cao (`LocationAccuracy.high`) và lắng nghe sự thay đổi tọa độ liên tục khi sinh viên di chuyển (`getPositionStream`).
- **Toán học Địa lý & Hàng rào ảo (`Geofencing Algorithm`):** Vận dụng hàm `Geolocator.distanceBetween()` để tính toán khoảng cách thực tế giữa thiết bị và tâm trường Đại học Thủy Lợi, xây dựng logic kiểm soát nút bấm dựa trên bán kính cho phép.
- **Xử lý Ngoại lệ Định vị (`Location Exception Handling`):** Bẫy an toàn các tình huống sinh viên tắt GPS, từ chối quyền vĩnh viễn (`LocationPermission.deniedForever`), hoặc mất tín hiệu trong tầng hầm KTX.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA HIỂU BIẾT VÀ MÁY ẢO TRƯỚC KHI LÀM LAB**  
> Hãy chú ý 2 điểm cực kỳ quan trọng khi lập trình GPS:

1. **Ma trận Quyền Định vị (`Location Permissions Matrix`):**  
   Khi xin quyền GPS, hệ điều hành sẽ trả về 1 trong 4 trạng thái sau. Bạn phải xử lý đúng từng trường hợp:

| Trạng thái quyền (`LocationPermission`) | Ý nghĩa thực tế | Hành động cần làm của App |
| :--- | :--- | :--- |
| **`whileInUse` / `always`** | Sinh viên đã cho phép truy cập GPS! | Khởi chạy `getCurrentPosition()` và tính toán khoảng cách ngay. |
| **`denied` (Từ chối tạm thời)** | Sinh viên vừa bấm nút "Không cho phép" lần 1. | Gọi lại lệnh `requestPermission()` khi họ bấm nút "Thử lại". |
| **`deniedForever` (Từ chối vĩnh viễn)** | Sinh viên đã chọn "Không bao giờ hỏi lại". | **Bắt buộc** gọi hàm `Geolocator.openAppSettings()` đưa họ vào Cài đặt máy để bật tay. |
| **`unableToDetermine`** | Trạng thái chưa rõ ràng ban đầu. | Tiến hành xin quyền như bình thường. |

2. **Cách giả lập tọa độ GPS trên Android Emulator:**  
   Khi chạy trên máy ảo, GPS mặc định có thể nằm ở Silicon Valley (Mỹ)! Để đưa máy ảo về đúng Đại học Thủy Lợi, hãy bấm vào nút **Dấu 3 chấm (`...`)** trên thanh công cụ bên phải máy ảo -> Chọn **Location** -> Nhập tọa độ `Latitude: 21.0074`, `Longitude: 105.8248` -> Bấm nút **[SET LOCATION]**!

Khởi tạo sẵn project thực hành số 12 bằng lệnh: `flutter create cse441_lab12`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Định vị & GPS:** `geolocator: ^11.0.0` (hoặc mới nhất).
- **Tọa độ Trung tâm TLU (`TLU Campus Landmark`):**
  - Vĩ độ (`Latitude`): `21.0074`
  - Kinh độ (`Longitude`): `105.8248`
  - Bán kính hợp lệ (`Geofence Radius`): `300 mét` ($0.3\text{ km}$).
- **Thiết bị chạy thử:** Android Emulator có cấu hình Location hoặc điện thoại thật bật GPS.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Luồng Định vị Geofencing (`UI Wireframe & GPS Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 12](../assets/images/lab_12_ui.png)


Ứng dụng **TLU Campus Attendance Geofencing (`cse441_lab12`)** định vị chính xác tọa độ GPS thời gian thực của sinh viên, đo khoảng cách tới tâm trường Đại học Thủy Lợi và tự động khóa/mở khóa nút Điểm danh nếu khoảng cách $\le 300m$. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [📍] ĐIỂM DANH GPS KHUÔN VIÊN TLU              [🔄]  |
+-------------------------------------------------------+
|                                                       |
|   CARD TỌA ĐỘ TRUNG TÂM & HIỆN TẠI                    |
|   +-----------------------------------------------+   |
|   | 🎯 TỌA ĐỘ ĐẠI HỌC THỦY LỢI (TLU):              |   |
|   |    21.0074° N, 105.8248° E                    |   |
|   | 📱 TỌA ĐỘ HIỆN TẠI CỦA BẠN:                  |   |
|   |    21.0075° N, 105.8249° E                    |   |
|   +-----------------------------------------------+   |
|                                                       |
|   CARD KHOẢNG CÁCH & TRẠNG THÁI GEOFENCING            |
|   +-----------------------------------------------+   |
|   | 📏 KHOẢNG CÁCH TỚI TÂM TRƯỜNG:        45.2 m  |   |
|   |                                               |   |
|   | [HUY HIỆU TRẠNG THÁI]                         |   |
|   |  ✅ TRONG KHUÔN VIÊN TLU (BÁN KÍNH < 300M)     |   |
|   |  Bạn đủ điều kiện điểm danh học phần!        |   |
|   +-----------------------------------------------+   |
|   * Nếu ở xa > 300m -> Huy hiệu đỏ & Khóa nút bên dưới!|
|                                                       |
|       +---------------------------------------+       |
|       |    [✋ XÁC NHẬN ĐIỂM DANH HÔM NAY]     |       |
|       +---------------------------------------+       |
|                                                       |
+-------------------------------------------------------+
|  [=== GPS BAR ===] Geolocation API v11.0.0            |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Luồng Kiểm tra Quyền & Tính toán Haversine (`Mermaid Geolocation Flow`)
```mermaid
sequenceDiagram
    autonumber
    actor Student as 🧑‍💻 Sinh viên
    participant UI as 📱 AttendanceScreen
    participant Geo as 📍 Geolocator Plugin
    participant OS as 🤖 Android / iOS GPS Chip

    Student->>UI: Bấm nút "[🔄 CẬP NHẬT TỌA ĐỘ GPS]"
    UI->>Geo: Geolocator.checkPermission()
    
    alt Quyền bị từ chối (denied)
        Geo-->>UI: LocationPermission.denied
        UI->>Geo: Geolocator.requestPermission()
        Geo->>OS: Hiện hộp thoại hệ thống xin quyền "Allow App to use Location?"
    end

    alt Quyền bị từ chối vĩnh viễn (deniedForever)
        Geo-->>UI: LocationPermission.deniedForever
        UI->>Geo: Geolocator.openAppSettings() (Đưa vào Cài đặt hệ điều hành)
    else Quyền hợp lệ (whileInUse / always)
        Geo->>OS: Geolocator.getCurrentPosition(accuracy: LocationAccuracy.high)
        OS-->>Geo: Trả về Position(latitude: 21.0075, longitude: 105.8249)
        Geo-->>UI: Trả về đối tượng `Position`
        
        Note over UI: TÍNH TOÁN KHOẢNG CÁCH HAVERSINE FORMULA
        UI->>UI: Geolocator.distanceBetween(21.0074, 105.8248, pos.latitude, pos.longitude)
        UI->>UI: Khoảng cách = 45.2m <= 300m -> _isWithinZone = true
        UI->>UI: setState() -> Rebuild UI bật sáng nút [XÁC NHẬN ĐIỂM DANH]!
    end
```

---

### Bước 1. Cài đặt Package `geolocator` & Cấu hình Quyền Android/iOS

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab12` trên VS Code.
2. Mở Terminal, tải thư viện định vị mạnh mẽ nhất của cộng đồng Flutter:
```powershell
flutter pub add geolocator
```
3. **Cấu hình Quyền cho Android (`android/app/src/main/AndroidManifest.xml`):**  
Thêm các thẻ quyền truy cập định vị chính xác vào ngay trên thẻ `<application>`:
```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <!-- Quyền truy cập định vị chính xác (GPS) và định vị sơ bộ (Wifi/Cellular) -->
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
    
    <application ...>
```

---

### Bước 2. Xây dựng Dịch vụ Định vị (`LocationService Class`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/services/location_service.dart`. Lớp này sẽ đóng gói quy trình 3 bước kiểm tra và xin quyền an toàn, lấy vị trí hiện tại của thiết bị, và cung cấp phương thức tính khoảng cách đến trường TLU:

#### 2. Mã nguồn `LocationService`
```dart
// Tệp: lib/services/location_service.dart
import 'package:geolocator/geolocator.dart';

class LocationService {
  // TỌA ĐỘ TRUNG TÂM ĐẠI HỌC THỦY LỢI (SỐ 175 TÂY SƠN, HÀ NỘI)
  static const double tluLatitude = 21.0074;
  static const double tluLongitude = 105.8248;
  
  // BÁN KÍNH CHO PHÉP ĐIỂM DANH (MÉT)
  static const double maxAllowedRadiusInMeters = 300.0;

  // 1. KIỂM TRA DỊCH VỤ GPS VÀ XIN QUYỀN TRUY CẬP AN TOÀN
  Future<Position> getVerifiedCurrentPosition() async {
    bool serviceEnabled;
    LocationPermission permission;

    // Bước A: Kiểm tra xem người dùng đã bật GPS trên điện thoại chưa
    serviceEnabled = await Geolocator.isLocationServiceEnabled();
    if (!serviceEnabled) {
      throw Exception('Dịch vụ định vị (GPS) đang bị tắt. Vui lòng bật GPS trên điện thoại!');
    }

    // Bước B: Kiểm tra trạng thái quyền truy cập địa điểm
    permission = await Geolocator.checkPermission();
    if (permission == LocationPermission.denied) {
      // Nếu bị từ chối, tiến hành hỏi xin quyền
      permission = await Geolocator.requestPermission();
      if (permission == LocationPermission.denied) {
        throw Exception('Quyền truy cập địa điểm bị từ chối. Không thể điểm danh!');
      }
    }

    // Bước C: Xử lý khi bị từ chối vĩnh viễn
    if (permission == LocationPermission.deniedForever) {
      throw Exception('Quyền địa điểm bị từ chối vĩnh viễn. Hãy vào Cài đặt máy để mở quyền cho ứng dụng!');
    }

    // Bước D: Mọi thứ đã hợp lệ -> Lấy tọa độ với độ chính xác cao nhất
    return await Geolocator.getCurrentPosition(
      desiredAccuracy: LocationAccuracy.high,
    );
  }

  // 2. TÍNH KHOẢNG CÁCH TỪ TỌA ĐỘ HIỆN TẠI ĐẾN TRƯỜNG TLU (MÉT)
  double calculateDistanceToTLU(double currentLat, double currentLng) {
    return Geolocator.distanceBetween(
      currentLat,
      currentLng,
      tluLatitude,
      tluLongitude,
    );
  }

  // 3. KIỂM TRA XEM CÓ NẰM TRONG VÙNG ĐIỂM DANH HỢP LỆ KHÔNG
  bool isInsideTLUCampus(double distanceInMeters) {
    return distanceInMeters <= maxAllowedRadiusInMeters;
  }
}
```

---

### Bước 3. Xây dựng Màn hình Điểm danh GPS (`GpsCheckInScreen`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/gps_check_in_screen.dart`. Màn hình này sẽ hiển thị tọa độ GPS thời gian thực, khoảng cách chính xác đến trường TLU, trạng thái hàng rào ảo (`In Campus / Out of Campus`), và tự động khóa/mở nút Điểm danh lớp học:

#### 2. Mã nguồn `GpsCheckInScreen`
```dart
// Tệp: lib/ui/gps_check_in_screen.dart
import 'package:flutter/material.dart';
import 'package:geolocator/geolocator.dart';
import '../services/location_service.dart';

class GpsCheckInScreen extends StatefulWidget {
  const GpsCheckInScreen({super.key});

  @override
  State<GpsCheckInScreen> createState() => _GpsCheckInScreenState();
}

class _GpsCheckInScreenState extends State<GpsCheckInScreen> {
  final LocationService _locationService = LocationService();

  Position? _currentPosition;
  double _distanceToTLU = 0.0;
  bool _isInCampus = false;
  bool _isLoading = false;
  String _errorMessage = '';

  @override
  void initState() {
    super.initState();
    _fetchLocationAndCheckGeofence();
  }

  // Lấy tọa độ và tính toán khoảng cách
  Future<void> _fetchLocationAndCheckGeofence() async {
    setState(() {
      _isLoading = true;
      _errorMessage = '';
    });

    try {
      final position = await _locationService.getVerifiedCurrentPosition();
      final distance = _locationService.calculateDistanceToTLU(position.latitude, position.longitude);
      final inCampus = _locationService.isInsideTLUCampus(distance);

      setState(() {
        _currentPosition = position;
        _distanceToTLU = distance;
        _isInCampus = inCampus;
      });
    } catch (e) {
      setState(() {
        _errorMessage = e.toString();
      });
    } finally {
      if (mounted) {
        setState(() {
          _isLoading = false;
        });
      }
    }
  }

  // Xử lý sự kiện khi bấm nút Điểm danh hợp lệ
  void _performCheckIn() {
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: const Row(
          children: [
            Icon(Icons.verified_rounded, color: Colors.green, size: 30),
            SizedBox(width: 10),
            Text('ĐIỂM DANH THÀNH CÔNG!', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 16)),
          ],
        ),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text('Hệ thống đã ghi nhận bạn đang có mặt tại khuôn viên trường Đại học Thủy Lợi.', style: TextStyle(fontSize: 14)),
            const Divider(height: 20),
            Text('Tọa độ của bạn: ${_currentPosition!.latitude.toStringAsFixed(5)}, ${_currentPosition!.longitude.toStringAsFixed(5)}', style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 12)),
            Text('Khoảng cách đến tâm TLU: ${_distanceToTLU.toStringAsFixed(1)} mét', style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 12, color: Colors.teal)),
            Text('Thời gian ghi nhận: ${DateTime.now().toString().substring(0, 19)}', style: TextStyle(color: Colors.grey.shade700, fontSize: 12)),
          ],
        ),
        actions: [
          ElevatedButton(
            onPressed: () => Navigator.pop(ctx),
            style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
            child: const Text('Xác nhận & Hoàn tất'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('ĐIỂM DANH GPS CAMPUS TLU', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
        actions: [
          IconButton(
            icon: const Icon(Icons.my_location_rounded),
            tooltip: 'Cập nhật vị trí GPS mới',
            onPressed: _isLoading ? null : _fetchLocationAndCheckGeofence,
          ),
        ],
      ),
      body: _isLoading
          ? const Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  CircularProgressIndicator(color: Colors.teal),
                  SizedBox(height: 16),
                  Text('Đang kết nối vệ tinh GPS & Đo khoảng cách...', style: TextStyle(fontWeight: FontWeight.bold)),
                ],
              ),
            )
          : SingleChildScrollView(
              padding: const EdgeInsets.all(20),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  // 1. THÔNG BÁO LỖI NẾU CÓ
                  if (_errorMessage.isNotEmpty)
                    Container(
                      padding: const EdgeInsets.all(16),
                      margin: const EdgeInsets.only(bottom: 20),
                      decoration: BoxDecoration(color: Colors.red.shade50, borderRadius: BorderRadius.circular(16), border: Border.all(color: Colors.red.shade300)),
                      child: Column(
                        children: [
                          const Icon(Icons.gpp_bad_rounded, size: 48, color: Colors.red),
                          const SizedBox(height: 8),
                          const Text('KHÔNG THỂ LẤY VỊ TRÍ GPS', style: TextStyle(fontWeight: FontWeight.w900, color: Colors.red)),
                          const SizedBox(height: 4),
                          Text(_errorMessage, textAlign: TextAlign.center, style: TextStyle(color: Colors.red.shade900, fontSize: 13)),
                          const SizedBox(height: 12),
                          if (_errorMessage.contains('vĩnh viễn'))
                            ElevatedButton.icon(
                              onPressed: () => Geolocator.openAppSettings(),
                              icon: const Icon(Icons.settings_rounded),
                              label: const Text('Mở Cài đặt Hệ thống'),
                              style: ElevatedButton.styleFrom(backgroundColor: Colors.red, foregroundColor: Colors.white),
                            )
                          else
                            ElevatedButton.icon(
                              onPressed: _fetchLocationAndCheckGeofence,
                              icon: const Icon(Icons.refresh_rounded),
                              label: const Text('Thử lại ngay'),
                              style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
                            ),
                        ],
                      ),
                    ),

                  // 2. THẺ TRẠNG THÁI HÀNG RÀO ẢO (GEOFENCE STATUS CARD)
                  if (_currentPosition != null) ...[
                    Card(
                      elevation: 6,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(24),
                        side: BorderSide(color: _isInCampus ? Colors.green : Colors.orange, width: 3),
                      ),
                      child: Padding(
                        padding: const EdgeInsets.all(24),
                        child: Column(
                          children: [
                            CircleAvatar(
                              radius: 40,
                              backgroundColor: _isInCampus ? Colors.green.shade100 : Colors.orange.shade100,
                              child: Icon(
                                _isInCampus ? Icons.beenhere_rounded : Icons.location_off_rounded,
                                size: 48,
                                color: _isInCampus ? Colors.green.shade700 : Colors.orange.shade800,
                              ),
                            ),
                            const SizedBox(height: 16),
                            Text(
                              _isInCampus ? 'BẠN ĐANG Ở TRONG TRƯỜNG' : 'BẠN ĐANG Ở NGOÀI TRƯỜNG',
                              style: TextStyle(
                                fontSize: 18,
                                fontWeight: FontWeight.w900,
                                color: _isInCampus ? Colors.green.shade800 : Colors.orange.shade900,
                              ),
                            ),
                            const SizedBox(height: 6),
                            Text(
                              _isInCampus
                                  ? 'Tọa độ hợp lệ. Bạn được phép bấm nút điểm danh!'
                                  : 'Bạn cách tâm trường ${_distanceToTLU.toStringAsFixed(0)} mét (Yêu cầu <= 300m)',
                              textAlign: TextAlign.center,
                              style: TextStyle(fontSize: 13, color: Colors.grey.shade700),
                            ),
                            const Divider(height: 30),

                            // Bảng tọa độ chi tiết
                            Row(
                              mainAxisAlignment: MainAxisAlignment.spaceAround,
                              children: [
                                _buildInfoColumn('VĨ ĐỘ (LAT)', _currentPosition!.latitude.toStringAsFixed(4)),
                                Container(width: 1, height: 40, color: Colors.grey.shade300),
                                _buildInfoColumn('KINH ĐỘ (LNG)', _currentPosition!.longitude.toStringAsFixed(4)),
                                Container(width: 1, height: 40, color: Colors.grey.shade300),
                                _buildInfoColumn('KHOẢNG CÁCH', '${_distanceToTLU.toStringAsFixed(0)}m'),
                              ],
                            ),
                          ],
                        ),
                      ),
                    ),
                    const SizedBox(height: 24),

                    // 3. THẺ HƯỚNG DẪN TỌA ĐỘ TLU
                    Card(
                      color: Colors.teal.shade50,
                      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                      child: const Padding(
                        padding: EdgeInsets.all(16),
                        child: Row(
                          children: [
                            Icon(Icons.school_rounded, color: Colors.teal, size: 36),
                            SizedBox(width: 14),
                            Expanded(
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Text('TÂM ĐỊNH VỊ ĐẠI HỌC THỦY LỢI', style: TextStyle(fontWeight: FontWeight.w800, color: Colors.teal)),
                                  SizedBox(height: 4),
                                  Text('175 Tây Sơn, Đống Đa, Hà Nội\nTọa độ: 21.0074° N, 105.8248° E | Bán kính: 300m', style: TextStyle(fontSize: 12)),
                                ],
                              ),
                            ),
                          ],
                        ),
                      ),
                    ),
                    const SizedBox(height: 36),

                    // 4. NÚT ĐIỂM DANH (TỰ ĐỘNG KHÓA NẾU Ở NGOÀI CAMPUS)
                    SizedBox(
                      height: 60,
                      child: ElevatedButton.icon(
                        // NẾU _isInCampus == false -> THUỘC TÍNH onPressed = null (NÚT TỰ ĐỘNG BỊ KHÓA XÁM!)
                        onPressed: _isInCampus ? _performCheckIn : null,
                        icon: Icon(_isInCampus ? Icons.check_circle_rounded : Icons.lock_rounded, size: 28),
                        label: Text(
                          _isInCampus ? 'XÁC NHẬN ĐIỂM DANH LỚP HỌC' : 'KHÓA NÚT (DO Ở QUÁ XA TRƯỜNG)',
                          style: const TextStyle(fontWeight: FontWeight.w900, fontSize: 15),
                        ),
                        style: ElevatedButton.styleFrom(
                          backgroundColor: Colors.green.shade700,
                          foregroundColor: Colors.white,
                          disabledBackgroundColor: Colors.grey.shade400,
                          disabledForegroundColor: Colors.grey.shade800,
                          elevation: _isInCampus ? 8 : 0,
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                        ),
                      ),
                    ),
                  ],
                ],
              ),
            ),
    );
  }

  Widget _buildInfoColumn(String label, String value) {
    return Column(
      children: [
        Text(label, style: const TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.grey)),
        const SizedBox(height: 4),
        Text(value, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w900, color: Colors.teal)),
      ],
    );
  }
}
```

---

### Bước 4. Lắp ráp Điểm khởi chạy (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/gps_check_in_screen.dart';

void main() => runApp(const Lab12GpsApp());

class Lab12GpsApp extends StatelessWidget {
  const Lab12GpsApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU GPS Check-in',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const GpsCheckInScreen(),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run` trên máy ảo Emulator.  
> 1. Mở menu giả lập vị trí của máy ảo (`... -> Location`), gõ tọa độ tâm TLU (`21.0074, 105.8248`) -> Bấm **[SET LOCATION]** rồi bấm nút Cập nhật vị trí trên `AppBar`.  
> -> Thẻ trạng thái chuyển sang màu Xanh rực rỡ: **"BẠN ĐANG Ở TRONG TRƯỜNG (Khoảng cách 0 mét)"**. Nút **[XÁC NHẬN ĐIỂM DANH]** được mở khóa!  
> 2. Thử đổi tọa độ máy ảo sang Hồ Gươm (`21.0285, 105.8542`) -> Bấm cập nhật -> Thẻ trạng thái lập tức báo màu Cam: **"BẠN ĐANG Ở NGOÀI TRƯỜNG (Khoảng cách ~3838 mét)"**. Nút Điểm danh ngay lập tức bị khóa xám bảo mật!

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
Thêm chức năng **Lắng nghe vị trí theo thời gian thực (`Location Stream`)**. Thay vì bắt sinh viên phải bấm icon trên `AppBar` mới cập nhật, hãy sử dụng `Geolocator.getPositionStream(...)` trong `initState()` để cứ mỗi khi sinh viên di chuyển vài mét đi bộ tiến gần vào cổng trường TLU, con số khoảng cách và trạng thái nút Điểm danh tự động đếm ngược theo thời gian thực!

### 2. Thử thách Nâng cao (Khuyến khích)
Tạo tính năng **"Danh sách Chi nhánh Điểm danh Đa cơ sở (`Multi-Campus Check-in`)"**. Ngoài trụ sở chính Tây Sơn (Hà Nội), trường Đại học Thủy Lợi còn có Cơ sở Phố Hiến (Hưng Yên) tại tọa độ `20.6611° N, 106.0592° E`. Hãy cho phép sinh viên chọn cơ sở học tập của mình từ một `DropdownButton`, và hệ thống tự động thay đổi tọa độ tâm `Target` tương ứng để tính toán khoảng cách Geofencing!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Công thức Haversine:** Tại sao trong lập trình GPS chúng ta không thể dùng công thức tính khoảng cách mặt phẳng $d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$ mà bắt buộc phải dùng hàm `Geolocator.distanceBetween()` dựa trên hình cầu Trái Đất?
2. **Luồng xin quyền (`Permissions Flow`):** Sự khác biệt giữa trạng thái quyền `LocationPermission.denied` và `LocationPermission.deniedForever` là gì? Tại sao khi bị `deniedForever`, gọi lệnh `Geolocator.requestPermission()` sẽ hoàn toàn vô tác dụng mà phải dùng `openAppSettings()`?
3. **Tiết kiệm Pin (`LocationAccuracy`):** Thuộc tính `desiredAccuracy: LocationAccuracy.high` có ưu điểm và nhược điểm gì về mức tiêu thụ pin so với `LocationAccuracy.low` hoặc `LocationAccuracy.lowest`? Khi nào ứng dụng nên dùng `high` và khi nào chỉ cần dùng `low`?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab12.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab12/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_in_campus_success.png`: Ảnh chụp màn hình khi đặt tọa độ tại trường TLU (`21.0074, 105.8248`), thẻ hiển thị màu Xanh lá và nút Điểm danh được mở khóa.
- [ ] `02_out_of_campus_locked.png`: Ảnh chụp màn hình khi đặt tọa độ ở xa trường ($> 300m$), thẻ hiển thị màu Cam và nút Điểm danh bị khóa xám (`Disabled`).
- [ ] `03_checkin_verified_dialog.png`: Ảnh chụp màn hình Hộp thoại xác nhận điểm danh thành công hiển thị rõ tọa độ và thời gian ghi nhận.
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`User denied permissions to access the device's location`** | Sinh viên đã bấm "Từ chối" hoặc chưa cấp quyền định vị trong `AndroidManifest.xml` / `Info.plist`. | Kiểm tra mã xin quyền từng bước (`checkPermission -> requestPermission`) và đảm bảo đã khai báo `ACCESS_FINE_LOCATION`. |
| **Khi chạy trên máy ảo Android Emulator, tọa độ luôn hiển thị ở `37.4219° N, -122.0840° W` (Google HQ, California)** | Bạn chưa cấu hình vị trí giả lập trên trình điều khiển máy ảo AVD. | Mở AVD -> `... -> Location` -> Nhập tọa độ Tây Sơn Hà Nội (`21.0074, 105.8248`) -> Bấm **SET LOCATION**. |
| **`MissingPluginException(No implementation found for method... on channel flutter.baseflow.com/geolocator)`** | Bạn vừa cài đặt `flutter pub add geolocator` khi ứng dụng đang chạy và chỉ bấm Hot Reload (`r`). | Bấm **Stop** tắt hoàn toàn ứng dụng rồi khởi chạy lại bằng lệnh `flutter run` từ đầu (`Cold Boot`). |
| **Nút Điểm danh không tự động mở khóa màu xanh dù khoảng cách đã hiển thị `< 300m`** | Bạn đã cập nhật biến `_isInCampus = true` nhưng **quên đặt lệnh đó bên trong `setState(() { ... })`** khiến UI không vẽ lại. | Bọc toàn bộ logic cập nhật trạng thái trong `setState()` như đã minh họa ở Bước 3! |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Tài liệu chính thức của package `geolocator`:** [https://pub.dev/packages/geolocator](https://pub.dev/packages/geolocator)
2. **Quy tắc xin quyền địa điểm trên Android 10+ (`Location Permissions Guide`):** [https://developer.android.com/training/location/permissions](https://developer.android.com/training/location/permissions)
3. **Công thức toán học Haversine tính khoảng cách địa lý (`Haversine Formula`):** [https://en.wikipedia.org/wiki/Haversine_formula](https://en.wikipedia.org/wiki/Haversine_formula)
4. **Xây dựng hệ thống Geofencing trong ứng dụng di động:** [https://developer.android.com/training/location/geofencing](https://developer.android.com/training/location/geofencing)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 12)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 12**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Viết hàm tính toán khoảng cách thực tế (Geolocator.distanceBetween) từ vị trí hiện tại của sinh viên tới 3 cơ sở đào tạo của Đại học Thủy Lợi (Cơ sở Hà Nội - Tây Sơn, Cơ sở Phố Hiến - Hưng Yên, và Cơ sở Ninh Thuận). Hiển thị tên cơ sở gần sinh viên nhất kèm khoảng cách chi tiết bằng mét/km.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Bổ sung tính năng "Đánh dấu lịch sử điểm danh (Check-in History Marker)": Khi sinh viên bấm nút điểm danh trong vùng hợp lệ (<= 150m), lưu lại tọa độ và thời gian điểm danh vào danh sách cục bộ, đồng thời tự động vẽ thêm một ghim màu xanh (BitmapDescriptor.hueAzure) tại chính tọa độ điểm danh đó trên bản đồ GoogleMap.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 12: ỨNG DỤNG CẢNH BÁO VÙNG AN TOÀN & NHẮC NHỞ LỊCH HỌC THEO VỊ TRÍ ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Sử dụng `Google Maps` (`google_maps_flutter`) và dịch vụ định vị vệ tinh `Geolocator` để xây dựng hệ thống trợ lý điều hướng thông minh cho tân sinh viên trong khuôn viên Đại học Thủy Lợi.
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Vẽ vùng ranh giới ảo (`Circle Geo-Fence`) bao quanh khu vực ĐHTL tại 175 Tây Sơn với bán kính `250 mét`. Lắng nghe luồng di chuyển thời gian thực (`Geolocator.getPositionStream`). Khi tọa độ sinh viên bước vào vùng bán kính `250 mét` này trong khung giờ học (từ 6h45 đến 17h30), tự động hiển thị lời chào và nhắc nhở vào lớp hợp lệ!
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Trên bản đồ, đánh dấu ghim (`Marker` với icon tùy biến) các điểm trọng yếu của trường: `Nhà A1 (Khối giảng đường)`, `Nhà A4 (Khoa CNTT & Phòng máy)`, `Thư viện TLU`, `Sân bóng đá Ký túc xá`. Khi chạm vào ghim nào, hiển thị bảng thông tin chi tiết (`InfoWindow / BottomSheet`) hướng dẫn đường đi và chức năng của tòa nhà đó.

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 12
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 12: Điểm danh GPS Campus TLU — Bản đồ Google Maps & - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
