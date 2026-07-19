# BTL17 - ColdFleet
## Sổ tay Tài xế & Giám sát Chuỗi Vận tải Lạnh Dược phẩm/Thực phẩm

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🚚 Logistics & Legal  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Tài xế Đường dài (Mobile App)

#### User Story 1: Bắt đầu chuyến và xác nhận niêm phong
> *Là tài xế xe lạnh, tôi muốn ghi nhận xuất bến với ảnh niêm phong thùng xe và GPS, để chứng minh hàng còn nguyên vẹn khi tôi nhận.*

**Acceptance Criteria:**
- WHEN tài xế nhấn "Bắt đầu chuyến", THEN bắt buộc chụp ảnh ổ khóa niêm phong thùng xe (GPS watermark tự động).
- WHEN ảnh được chụp, THEN nhập: nhiệt độ cài đặt (°C), số lượng thùng hàng, tên điểm giao hàng.
- WHEN chuyến bắt đầu, THEN GPS tracking bắt đầu gửi lên Firebase mỗi 5 phút, điều phối viên theo dõi được.

#### User Story 2: Cập nhật nhiệt độ định kỳ
> *Là tài xế, tôi muốn ghi lại nhiệt độ thùng xe định kỳ trong hành trình, để có nhật ký chứng minh nếu hàng bị khiếu nại hỏng.*

**Acceptance Criteria:**
- WHEN đến đúng giờ nhắc (mỗi 2 giờ), THEN FCM nhắc tài xế cập nhật nhiệt độ.
- WHEN tài xế nhập nhiệt độ, THEN dữ liệu ghi vào Firestore với timestamp + GPS.
- IF nhiệt độ nhập cao hơn ngưỡng cho phép (e.g. > -10°C cho hàng đông lạnh), THEN cảnh báo đỏ trên app + Web Dashboard của điều phối viên.

#### User Story 3: Hoàn thành giao hàng với e-POD
> *Là tài xế, tôi muốn để khách hàng ký xác nhận nhận hàng ngay trên điện thoại, để không cần phiếu giấy dễ mất.*

**Acceptance Criteria:**
- WHEN tài xế đến điểm giao, THEN chụp ảnh hàng thực tế đã giao (GPS watermark bắt buộc).
- WHEN khách hàng ký tên trên màn hình cảm ứng, THEN chữ ký được nhúng vào biên bản điện tử (e-POD).
- WHEN nhấn hoàn tất, THEN e-POD PDF được tạo và gửi lên Cloud Storage; điều phối viên và chủ hàng nhận FCM xác nhận giao hàng.

---

### 1.2 Phân hệ Điều phối viên / Chủ hàng (Web Dashboard)

#### User Story 4: Theo dõi đoàn xe lạnh thời gian thực
> *Là điều phối viên, tôi muốn xem vị trí và nhiệt độ của tất cả xe lạnh đang vận chuyển trên bản đồ, để phát hiện sự cố kịp thời.*

**Acceptance Criteria:**
- WHEN mở Web, THEN bản đồ hiển thị tất cả xe với icon màu: xanh (nhiệt độ OK), đỏ (nhiệt độ cảnh báo), xám (offline > 30 phút).
- WHEN click vào xe, THEN popup: tài xế, hàng hóa, điểm đến, nhiệt độ hiện tại, nhiệt độ lịch sử hôm nay (mini chart), GPS cuối.
- THEN bản đồ cập nhật mỗi 5 phút.

#### User Story 5: Nhận cảnh báo nhiệt độ vi phạm
> *Là điều phối viên, tôi muốn nhận cảnh báo ngay khi bất kỳ xe nào báo nhiệt độ thùng vượt ngưỡng, để liên hệ tài xế xử lý ngay.*

**Acceptance Criteria:**
- WHEN xe báo nhiệt độ vượt ngưỡng, THEN còi hú trên Web Dashboard + banner đỏ nổi bật.
- WHEN vi phạm kéo dài > 15 phút không khắc phục, THEN FCM gửi cho Giám đốc logistics.
- THEN khi sự cố được giải quyết, cảnh báo tự đóng.

#### User Story 6: Xem e-POD và xác nhận hoàn thành
> *Là chủ hàng, tôi muốn xem biên bản giao hàng điện tử ngay sau khi tài xế giao xong, để xác nhận đơn hàng hoàn tất.*

**Acceptance Criteria:**
- WHEN tài xế hoàn thành giao hàng, THEN chủ hàng nhận FCM và link xem e-POD PDF.
- WHEN mở e-POD, THEN thấy: ảnh hàng đã giao, chữ ký khách nhận, GPS điểm giao, timestamp.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **GPS Accuracy** | Vị trí xe chính xác ≤ 50m, cập nhật mỗi 5 phút |
| **Temp Alert Latency** | Cảnh báo nhiệt độ hiện trên Web trong ≤ 30 giây |
| **e-POD Generation** | PDF tạo và upload trong ≤ 5 giây |
| **Battery (Driver App)** | GPS background mode không quá 8% pin/giờ |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    COLDFLEET SYSTEM                           │
├──────────────────┬───────────────────────────────────────────┤
│  Driver Mobile   │  Dispatcher Web + Firebase                │
│                  │                                           │
│  GPS (background)│  Firestore:                              │
│  Temp logging    │  - trips                                  │
│  Camera + Sign   │  - temp_readings                          │
│  e-POD gen       │  - vehicle_locations (realtime)           │
│                  │  - epods                                   │
│                  │                                           │
│                  │  Cloud Functions:                         │
│                  │  - Temp threshold monitoring              │
│                  │  - e-POD PDF generation                   │
│                  │  - Alert escalation (15min rule)          │
│                  │                                           │
│                  │  Web: Fleet Map + Alerts + e-POD viewer  │
└──────────────────┴───────────────────────────────────────────┘
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Trip (Chuyến vận chuyển)
```dart
class Trip {
  final String id;
  final String driverId;
  final String vehiclePlate;
  final String cargoDescription;
  final double targetTempMin;      // Nhiệt độ mục tiêu min (°C)
  final double targetTempMax;      // Nhiệt độ mục tiêu max (°C)
  final List<DeliveryStop> stops;
  final String status;             // 'active' | 'completed' | 'cancelled'
  final String? sealPhotoUrl;      // Ảnh niêm phong xuất bến
  final DateTime startedAt;
  final DateTime? completedAt;
}
```

### Entity: TempReading (Bản ghi nhiệt độ)
```dart
class TempReading {
  final String id;
  final String tripId;
  final double tempCelsius;
  final double lat;
  final double lng;
  final bool isViolation;          // true nếu ngoài targetTemp range
  final DateTime recordedAt;
}
```

### Entity: VehicleLocation (Vị trí xe real-time)
```dart
class VehicleLocation {
  final String vehiclePlate;
  final String driverId;
  final String? activeTripId;
  final double lat;
  final double lng;
  final double speedKmh;
  final double? lastTempCelsius;
  final bool isTempAlert;
  final DateTime updatedAt;
}
```

### Entity: ElectronicPOD (Biên bản giao hàng điện tử)
```dart
class ElectronicPOD {
  final String id;
  final String tripId;
  final String stopId;
  final String recipientName;
  final String signatureBase64;    // Chữ ký tay dạng base64 PNG
  final String deliveryPhotoUrl;   // Ảnh hàng đã giao
  final double deliveryLat;
  final double deliveryLng;
  final String pdfUrl;             // Cloud Storage URL PDF hoàn chỉnh
  final DateTime deliveredAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Driver App Flow:
```
Login
    └── Driver Home
            ├── Chuyến hiện tại (nếu có active trip)
            │       ├── Tuyến đường + Next stop
            │       ├── Nhiệt độ hiện tại (gauge)
            │       ├── GPS tracking indicator
            │       └── [Nút] Cập nhật nhiệt độ
            ├── [Nút] Bắt đầu chuyến mới
            │       ├── Chụp ảnh niêm phong
            │       ├── Nhập thông tin chuyến
            │       └── Confirm start
            ├── Điểm giao hàng hiện tại
            │       ├── Chụp ảnh hàng giao
            │       ├── Signature pad (khách ký)
            │       └── Confirm → tạo e-POD
            └── Lịch sử chuyến
```

### Web Dashboard Flow:
```
Login
    └── Fleet Control Center
            ├── Live Fleet Map
            │       ├── Vehicle icons (color coded)
            │       └── Click vehicle → Detail popup
            ├── Temperature Alerts (real-time feed)
            │       └── Alert card: Vehicle, Current temp, Duration
            ├── Active Trips Table
            │       └── Drill in: temp history chart, stop status
            ├── e-POD Repository
            │       └── View/Download PDF proofs
            └── Trip Reports (daily/weekly)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **GPS Background** | `geolocator ^10.x` + `background_locator_2` |
| **Camera + Signature** | `camera ^0.10.x`, `signature ^5.x` |
| **PDF Generation** | `pdf ^3.x` (e-POD với ảnh + chữ ký) |
| **Firebase** | Auth, Firestore (realtime), Cloud Storage, Functions |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` (Temp trend line chart) |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **GPS Foreground Service**: Android `foreground service` với notification persistent để GPS tiếp tục khi tài xế lock màn hình; iOS Background Modes "Location updates".
2. **Temperature Alert Escalation**: Cloud Function watch `temp_readings` → nếu `isViolation = true` → start 15-minute timer → nếu next reading vẫn violation → gửi FCM escalation tới manager.
3. **e-POD PDF Assembly**: Dùng `pdf` package: đặt ảnh giao hàng + chữ ký base64 decoded + metadata (GPS, timestamp, trip info) → render PDF → upload to Cloud Storage.
4. **Offline Temp Logging**: Nếu tài xế mất mạng (đường hầm, vùng xa), temp readings lưu vào SQLite offline với `isPending = true` → sync khi có mạng.
5. **Fleet Map Efficiency**: Dùng Firestore `vehicle_locations` collection với `vehiclePlate` là document ID, Dispatcher Web dùng `collection.snapshots()` listener — không tạo subcollection mới mỗi update.
