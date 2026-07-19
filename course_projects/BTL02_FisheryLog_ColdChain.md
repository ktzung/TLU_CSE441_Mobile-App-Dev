# BTL02 - FisheryLog & Cold Chain Monitor
## Nhật ký Khai thác Thủy sản & Giám sát Chuỗi lạnh

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🌾 AgriTech & Food Chain  
**Nền tảng:** Mobile/Tablet App (Flutter) + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Thuyền trưởng / Ngư dân (Mobile/Tablet App)

#### User Story 1: Ghi nhật ký khai thác từng mẻ lưới
> *Là một thuyền trưởng, tôi muốn ghi lại tọa độ và thông tin từng mẻ lưới ngay khi khai thác, để đáp ứng yêu cầu truy xuất nguồn gốc IUU của EU.*

**Acceptance Criteria:**
- WHEN thuyền trưởng nhấn "Thả lưới", THEN app tự động ghi nhận tọa độ GPS hiện tại (lat/lng), thời gian, đưa thiết bị về chế độ theo dõi.
- WHEN thuyền trưởng nhấn "Thu lưới", THEN app ghi nhận tọa độ kết thúc và yêu cầu nhập: loài cá, khối lượng ước tính (kg), ghi chú.
- THEN toàn bộ dữ liệu lưới được lưu vào SQLite ngay cả khi không có kết nối vệ tinh/4G.
- WHEN có kết nối, THEN dữ liệu tự động đồng bộ lên server.

#### User Story 2: Cảnh báo ranh giới vùng biển (Geofencing)
> *Là một thuyền trưởng, tôi muốn nhận cảnh báo khi tàu sắp vượt ranh giới vùng biển thuộc chủ quyền, để tránh vi phạm pháp luật.*

**Acceptance Criteria:**
- WHEN tàu tiếp cận trong phạm vi 5 hải lý đến ranh giới vùng cấm, THEN app phát cảnh báo rung + âm thanh liên tục.
- WHEN tàu tiếp cận trong phạm vi 2 hải lý, THEN cảnh báo đỏ khẩn cấp toàn màn hình, không tắt được trừ khi tàu quay đầu.
- THEN các vùng ranh giới được tải sẵn vào SQLite offline để hoạt động khi không có tín hiệu.

#### User Story 3: Giám sát nhiệt độ hầm lạnh (BLE Simulation)
> *Là một thuyền trưởng, tôi muốn theo dõi nhiệt độ hầm lạnh trên màn hình tablet, để đảm bảo hải sản không bị hỏng trong hành trình về bờ.*

**Acceptance Criteria:**
- WHEN app kết nối với cảm biến BLE (giả lập), THEN hiển thị nhiệt độ thời gian thực của từng hầm lạnh cập nhật mỗi 30 giây.
- IF nhiệt độ hầm lạnh vượt ngưỡng cảnh báo (> -15°C), THEN app phát cảnh báo âm thanh và ghi log sự kiện với timestamp.
- WHEN không kết nối được BLE, THEN app cho phép nhập nhiệt độ thủ công và đánh dấu là "Nhập tay".

#### User Story 4: Xuất e-Logbook khi về cảng
> *Là một thuyền trưởng, tôi muốn xuất báo cáo khai thác điện tử khi về cảng, để nộp cho kiểm ngư mà không cần sổ giấy.*

**Acceptance Criteria:**
- WHEN thuyền trưởng chọn "Kết thúc chuyến biển", THEN app tổng hợp toàn bộ nhật ký lưới + log nhiệt độ thành báo cáo e-Logbook.
- WHEN thuyền trưởng ký xác nhận trên màn hình cảm ứng, THEN chữ ký số được nhúng vào báo cáo PDF.
- WHEN kiểm ngư cảng quét QR trên báo cáo, THEN xác minh được tính hợp lệ của chữ ký.

---

### 1.2 Phân hệ Cán bộ Kiểm ngư Cảng biển (Web Admin)

#### User Story 5: Giám sát tọa độ tàu cá thời gian thực
> *Là một cán bộ kiểm ngư, tôi muốn xem vị trí tất cả tàu cá đang khai thác trên bản đồ, để phát hiện tàu vi phạm vùng biển.*

**Acceptance Criteria:**
- WHEN kiểm ngư mở Web Dashboard, THEN bản đồ hiển thị icon tàu cá với màu sắc theo trạng thái: xanh (đang khai thác hợp lệ), vàng (gần ranh giới), đỏ (vi phạm).
- WHEN kiểm ngư click vào tàu, THEN xem được: chủ tàu, giấy phép, lịch sử tọa độ hôm nay, nhiệt độ hầm lạnh gần nhất.
- THEN bản đồ cập nhật vị trí tàu mỗi 5 phút qua Firestore real-time listener.

#### User Story 6: Kiểm tra và duyệt e-Logbook
> *Là một cán bộ kiểm ngư, tôi muốn xem xét và duyệt e-Logbook của tàu khi về cảng, để cấp phép lên hàng.*

**Acceptance Criteria:**
- WHEN tàu gửi e-Logbook, THEN Web Admin nhận thông báo real-time và hiển thị hồ sơ trong hàng chờ duyệt.
- WHEN kiểm ngư xem xét hồ sơ, THEN thấy: danh sách mẻ lưới với tọa độ, tổng sản lượng, log nhiệt độ, chữ ký thuyền trưởng.
- WHEN kiểm ngư duyệt, THEN ký số xác nhận và trạng thái tàu chuyển thành "Đã duyệt - Được lên hàng".

---

### 1.3 Phân hệ Nhà máy Chế biến Xuất khẩu (Web)

#### User Story 7: Tra cứu chứng nhận nguồn gốc
> *Là nhân viên nhà máy, tôi muốn xác minh hải sản mua vào có chứng nhận khai thác hợp pháp, để đảm bảo xuất khẩu đúng quy định EC.*

**Acceptance Criteria:**
- WHEN nhân viên nhập mã lô hàng hoặc quét QR trên thùng cá, THEN hệ thống hiển thị chứng nhận: tàu cá, vùng biển khai thác, ngày khai thác, tên kiểm ngư duyệt.
- IF lô hàng chưa có chứng nhận, THEN hệ thống hiển thị cảnh báo đỏ "Chưa được kiểm ngư duyệt".

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **GPS Accuracy** | Độ chính xác GPS ≤ 10 mét khi tàu đang di chuyển |
| **Offline Duration** | App hoạt động tối thiểu 30 ngày không cần sync |
| **Battery** | GPS tracking background tối ưu pin, không quá 10%/giờ |
| **BLE Range** | Kết nối cảm biến BLE trong bán kính 10m |
| **Signature Security** | Chữ ký số không thể giả mạo hoặc xóa khỏi PDF |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│              FISHERYLOG & COLD CHAIN MONITOR                  │
├──────────────────┬──────────────────┬────────────────────────┤
│  Tablet App      │  Web Dashboard   │  Backend               │
│  (Tàu cá)        │  (Kiểm ngư)      │  (Firebase + Server)   │
│                  │                  │                        │
│  GPS Service     │  Map View        │  Firestore             │
│  BLE Service     │  (Google Maps)   │  Cloud Storage         │
│  SQLite DB       │  Admin Tables    │  Firebase Auth         │
│  Sync Queue      │  Charts          │  Cloud Functions       │
│                  │                  │  FCM                   │
│  ← Offline ──────├──── Sync ───────►│                        │
│     Operation    │                  │                        │
└──────────────────┴──────────────────┴────────────────────────┘

GPS Flow:
Tablet GPS → LocationService → SQLite (log mỗi 5 phút)
           → ConnectivityCheck → Firebase (khi có mạng)
           → Web Dashboard (Realtime Map)

BLE Flow:
BLE Sensor (simulated) → BLEService → TempReading → SQLite
                                    → Alert if > threshold
                                    → Firebase sync
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Vessel (Tàu cá)
```dart
class Vessel {
  final String id;
  final String registrationNumber; // Số đăng ký tàu
  final String captainId;          // Firebase UID thuyền trưởng
  final String captainName;
  final String homePort;
  final double lengthMeters;
  final String licenseNumber;
  final DateTime licenseExpiry;
}
```

### Entity: Trip (Chuyến biển)
```dart
class Trip {
  final String id;
  final String vesselId;
  final DateTime departureTime;
  final DateTime? returnTime;
  final String status; // 'active' | 'returned' | 'approved'
  final String? approvedBy;  // kiểm ngư ID
  final String? eLogbookPdfUrl;
}
```

### Entity: CatchRecord (Nhật ký mẻ lưới)
```dart
class CatchRecord {
  final String id;
  final String tripId;
  final double netDropLat;
  final double netDropLng;
  final DateTime netDropTime;
  final double netHaulLat;
  final double netHaulLng;
  final DateTime netHaulTime;
  final String fishSpecies;
  final double weightKg;
  final String notes;
  final String syncStatus; // 'pending' | 'synced'
}
```

### Entity: TempReading (Đọc nhiệt độ)
```dart
class TempReading {
  final String id;
  final String tripId;
  final String holdId;     // Tên hầm lạnh (e.g. "Hầm A")
  final double tempCelsius;
  final DateTime recordedAt;
  final String inputMethod; // 'ble' | 'manual'
  final bool isAlert;       // true nếu vượt ngưỡng
}
```

### Entity: GeoFenceZone (Vùng cấm)
```dart
class GeoFenceZone {
  final String id;
  final String name;
  final List<LatLng> boundary; // Polygon vertices
  final String zoneType;       // 'restricted' | 'warning'
  final double warningRadiusNm; // Hải lý
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Tablet App - Captain Flow:
```
Splash → Login
    └── Home (Màn hình chính - Trạng thái chuyến biển)
            ├── Bản đồ GPS (vị trí tàu + ranh giới)
            ├── Nhiệt độ hầm lạnh (real-time gauge)
            ├── [Nút] Thả lưới → Form mẻ lưới → Lưu offline
            ├── [Nút] Thu lưới → Nhập sản lượng → Lưu offline
            ├── Nhật ký mẻ lưới (list)
            └── Kết thúc chuyến
                    └── Xem tổng kết → Ký tên → Xuất e-Logbook PDF
```

### Web Admin - Inspector Flow:
```
Login
    └── Dashboard
            ├── Bản đồ Fleet (tất cả tàu real-time)
            │       └── Click tàu → Popup thông tin + lịch sử hôm nay
            ├── Hàng đợi duyệt e-Logbook
            │       └── Chi tiết hồ sơ → Duyệt + Ký số
            ├── Danh sách tàu (quản lý đăng ký)
            └── Báo cáo vi phạm vùng biển
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Local Database** | `sqflite ^2.x` |
| **GPS Tracking** | `geolocator ^10.x`, `background_locator_2` |
| **Geofencing** | `flutter_background_geolocation ^4.x` |
| **BLE (Simulation)** | `flutter_blue_plus ^1.x` (giả lập sensor) |
| **Maps** | `google_maps_flutter ^2.x` |
| **PDF Generation** | `pdf ^3.x`, `printing ^5.x` |
| **Signature** | `signature ^5.x` (canvas chữ ký tay) |
| **Charts** | `fl_chart ^0.66.x` (biểu đồ nhiệt độ) |
| **Cloud** | Firebase Auth, Firestore, Cloud Storage |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **GPS Background Tracking**: Sử dụng Foreground Service trên Android để GPS hoạt động khi màn hình tắt.
2. **Geofencing Algorithm**: Sử dụng thuật toán Ray Casting để xác định tàu có nằm trong vùng cấm không.
3. **BLE Simulation**: Tạo `MockBLEDevice` phát sinh nhiệt độ ngẫu nhiên để demo khi không có thiết bị thật.
4. **PDF Digital Signature**: Mã hóa hash của nội dung PDF + timestamp + UID thuyền trưởng, nhúng vào PDF metadata.
5. **Offline Map Tiles**: Cache tiles bản đồ Biển Đông khi có mạng để xem offline ngoài khơi.
