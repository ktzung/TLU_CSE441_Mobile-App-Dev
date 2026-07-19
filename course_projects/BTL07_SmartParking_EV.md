# BTL07 - SmartParking & EV Charger Dispatch
## Điều phối Đỗ xe & Trạm sạc Xe điện Đô thị

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏙️ Urban & EnviroTech  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Tài xế Xe ô tô / EV (Mobile App)

#### User Story 1: Tìm và đặt chỗ đỗ xe
> *Là một tài xế, tôi muốn xem bản đồ các bãi đỗ gần tôi và đặt giữ chỗ trước, để không phải lái vòng mà vẫn có chỗ đậu.*

**Acceptance Criteria:**
- WHEN tài xế mở app, THEN bản đồ hiển thị các bãi đỗ xung quanh với màu sắc: xanh (còn chỗ), vàng (ít chỗ < 20%), đỏ (hết chỗ).
- WHEN tài xế click vào bãi đỗ, THEN xem sơ đồ slot 2D: các ô màu xanh (trống), xám (đã đặt), đỏ (đang dùng).
- WHEN tài xế chọn slot và nhấn "Đặt chỗ", THEN slot được giữ trong 15 phút với bộ đếm ngược hiển thị trên màn hình chính.
- WHEN hết 15 phút mà tài xế chưa check-in, THEN slot tự động hủy và mở lại cho người khác.

#### User Story 2: Check-in bằng QR tại bãi đỗ
> *Là một tài xế, tôi muốn quét QR tại cột để check-in và kích hoạt bộ đếm tiền đỗ xe, để không cần trả tiền mặt hay tìm nhân viên.*

**Acceptance Criteria:**
- WHEN tài xế đến slot đã đặt và quét QR trên cột, THEN app xác nhận check-in, bộ đếm thời gian và tính tiền bắt đầu chạy.
- WHEN tài xế quét QR khi rời đi (check-out), THEN bộ đếm dừng, tổng tiền hiển thị, tài xế xác nhận thanh toán (giả lập ví điện tử).
- IF tài xế check-in tại slot không đặt trước, THEN app cho phép check-in trực tiếp nếu slot đang trống.

#### User Story 3: Tìm và sử dụng trạm sạc EV
> *Là chủ xe điện, tôi muốn tìm trạm sạc còn hoạt động gần nhất và biết loại đầu cắm, để không lãng phí xăng tìm kiếm.*

**Acceptance Criteria:**
- WHEN tài xế EV lọc "Trạm sạc EV", THEN bản đồ hiển thị chỉ các trụ sạc với trạng thái: Khả dụng / Đang dùng / Hỏng / Bảo trì.
- WHEN tài xế click trụ sạc, THEN xem: loại đầu cắm (AC/DC, CCS/CHAdeMO), công suất (kW), giá/kWh, ETA di chuyển.
- WHEN tài xế đặt trụ sạc, THEN áp dụng cùng logic slot booking 15 phút như đỗ xe thường.

---

### 1.2 Phân hệ Bảo vệ / Quản lý Bãi xe (Mobile App)

#### User Story 4: Xác nhận xe vào/ra và giải quyết vi phạm
> *Là bảo vệ bãi xe, tôi muốn quét QR tấm vé điện tử của tài xế khi vào/ra, để kiểm soát và ngăn chặn đỗ không đặt trước.*

**Acceptance Criteria:**
- WHEN bảo vệ quét QR tấm vé của tài xế, THEN app hiển thị: tên chủ xe, biển số, slot đặt, thời gian còn lại.
- IF xe không có đặt trước hoặc slot đã hết hạn, THEN app hiển thị cảnh báo đỏ "Vi phạm" và yêu cầu bảo vệ xử lý.
- WHEN bảo vệ đánh dấu "Xe không phép", THEN Web Admin nhận alert.

#### User Story 5: Báo cáo trụ sạc hỏng
> *Là bảo vệ bãi xe, tôi muốn báo cáo trụ sạc bị hỏng ngay trên app, để trung tâm điều hành gửi thợ sửa kịp thời.*

**Acceptance Criteria:**
- WHEN bảo vệ quét QR trụ sạc và báo hỏng, THEN trụ tự động đổi trạng thái "Bảo trì" và không cho tài xế đặt nữa.
- THEN trung tâm điều hành nhận FCM alert ngay lập tức.

---

### 1.3 Phân hệ Trung tâm Vận hành Mạng lưới (Web Dashboard)

#### User Story 6: Giám sát tổng thể bãi đỗ và trạm sạc
> *Là cán bộ trung tâm điều hành, tôi muốn xem tổng quan tất cả bãi đỗ và trạm sạc trên một màn hình, để phát hiện vấn đề kịp thời.*

**Acceptance Criteria:**
- WHEN cán bộ mở Web, THEN thấy bản đồ với tất cả bãi đỗ và trụ sạc; KPI cards: Tổng slot, Đang dùng %, Trụ sạc hỏng, Doanh thu hôm nay.
- WHEN cán bộ click vào bãi đỗ, THEN xem chi tiết: sơ đồ slot real-time, danh sách xe đang đỗ, doanh thu ngày.

#### User Story 7: Phát hiện và xử lý trụ sạc lỗi
> *Là kỹ sư vận hành, tôi muốn nhận cảnh báo tự động khi cảm biến phát hiện trụ sạc bất thường, để gửi thợ đến sửa kịp trước khi ảnh hưởng khách hàng.*

**Acceptance Criteria:**
- WHEN cảm biến giả lập báo lỗi trụ sạc (over-temperature / no current flow), THEN Web Dashboard hiển thị alert đỏ và FCM gửi tới kỹ sư trực.
- WHEN kỹ sư tạo Work Order sửa chữa, THEN trạng thái trụ đổi thành "Đang sửa" và kỹ sư thực địa nhận việc trên app.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Slot Booking** | Xác nhận đặt chỗ trong ≤ 2 giây |
| **Map Refresh** | Trạng thái slot cập nhật trong ≤ 5 giây |
| **Concurrency** | 100 tài xế đặt chỗ cùng lúc không bị double-booking |
| **Billing Accuracy** | Tính tiền đúng đến phút, không làm tròn thiếu |
| **QR Scan** | Scan thành công trong ≤ 1.5 giây ở điều kiện ánh sáng bình thường |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│              SMARTPARKING & EV CHARGER SYSTEM                 │
├────────────────┬────────────────┬──────────────────────────┤
│  Driver Mobile │  Guard Mobile  │  Web Dashboard + Firebase │
│                │                │                           │
│  Map view      │  QR Scanner    │  Firestore:               │
│  Slot booking  │  Violation log │  - parking_lots           │
│  QR check-in   │  Charger fault │  - slots (real-time)      │
│  Payment sim   │  report        │  - bookings               │
│  Timer display │                │  - charger_stations       │
│                │                │  - sensor_readings (sim)  │
│                │                │                           │
│                │                │  Web Maps + Admin Tables  │
└────────────────┴────────────────┴──────────────────────────┘

Slot Booking (Atomic):
Tài xế chọn slot → Firestore Transaction:
  - Check slot.status == 'available'
  - Set slot.status = 'reserved'
  - Set slot.reservedBy = userId
  - Set slot.reservedUntil = now + 15min
  - Create booking record
→ Success: Show countdown
→ Fail (slot taken): Show error "Vừa bị người khác đặt mất"

Auto-Release Cloud Function:
- Runs every minute
- Query: bookings where status='reserved' AND reservedUntil < now
- Set slot.status = 'available', booking.status = 'expired'

Sensor Simulation (Cloud Function):
- Runs every 5 minutes
- Generates random anomaly for 5% of chargers
- Triggers FCM alert if anomaly detected
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: ParkingLot (Bãi đỗ xe)
```dart
class ParkingLot {
  final String id;
  final String name;
  final String address;
  final double lat;
  final double lng;
  final int totalSlots;
  final int availableSlots; // Cập nhật realtime
  final double hourlyRate;  // VNĐ/giờ
  final bool hasEvChargers;
  final Map<String, int> slotGrid; // rows x columns
}
```

### Entity: ParkingSlot (Ô đỗ xe)
```dart
class ParkingSlot {
  final String id;
  final String lotId;
  final String slotCode;       // A01, B15...
  final String slotType;       // 'car' | 'ev' | 'motorbike'
  final String status;         // 'available' | 'reserved' | 'occupied' | 'maintenance'
  final String? reservedBy;
  final DateTime? reservedUntil;
  final String? occupiedBy;
  final String qrCode;         // QR code của cột/slot này
}
```

### Entity: Booking (Đặt chỗ)
```dart
class Booking {
  final String id;
  final String userId;
  final String slotId;
  final String lotId;
  final String status;         // 'reserved' | 'active' | 'completed' | 'expired' | 'cancelled'
  final DateTime reservedAt;
  final DateTime reservedUntil;
  final DateTime? checkInAt;
  final DateTime? checkOutAt;
  final double? totalAmount;   // VNĐ
  final bool isPaid;
}
```

### Entity: ChargerStation (Trụ sạc EV)
```dart
class ChargerStation {
  final String id;
  final String lotId;
  final String stationCode;
  final String connectorType;  // 'CCS' | 'CHAdeMO' | 'Type2'
  final double powerKw;
  final double pricePerKwh;
  final String status;         // 'available' | 'charging' | 'faulted' | 'maintenance'
  final double? currentTempC;  // From simulated sensor
  final DateTime? lastSensorAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Driver App Flow:
```
Splash → Login/Register
    └── Home Map
            ├── Filter: Đỗ xe thường / EV Charger
            ├── Tap bãi đỗ → Bottom sheet
            │       ├── Thông tin: Giá, Khoảng cách, ETA
            │       ├── Sơ đồ Slot 2D (grid view)
            │       └── Chọn slot → Đặt chỗ
            ├── My Booking (Active Countdown)
            │       ├── Bộ đếm ngược 15 phút
            │       ├── [Nút] Gia hạn thêm 15 phút
            │       ├── [Nút] Quét QR Check-in
            │       └── [Nút] Quét QR Check-out → Thanh toán
            └── Lịch sử đỗ xe & Chi phí
```

### Web Dashboard:
```
Login
    └── Operations Center
            ├── KPI Overview (cards)
            ├── Live Map (tất cả bãi đỗ + trụ sạc)
            │       └── Click → Lot Detail (sơ đồ slot realtime)
            ├── EV Charger Status Grid
            │       └── Alert panel (chargers with faults)
            ├── Booking Activity Feed (realtime)
            └── Revenue Report (biểu đồ ngày/tuần/tháng)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x` |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **Timer** | `dart:async` Timer + `CountdownTimer` widget |
| **Firebase** | Auth, Firestore (Transactions), Functions |
| **Sensor Sim** | Cloud Functions scheduled |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Atomic Slot Booking**: Bắt buộc dùng Firestore Transaction để check + set `slot.status` cùng một lúc, tránh race condition khi 2 tài xế đặt cùng slot đồng thời.
2. **Countdown Timer**: Timer chạy client-side nhưng dựa trên `reservedUntil` từ Firestore, không dựa vào local device time để tránh sai lệch.
3. **Auto-release Function**: Cloud Scheduler chạy mỗi phút, dọn dẹp expired reservations — không cần client-side cleanup.
4. **Sensor Simulation**: Cloud Function chạy mỗi 5 phút, random pick 5% chargers và set anomaly flag → trigger FCM alert tới kỹ sư.
5. **QR Code per Slot**: Mỗi slot/cột có QR code tĩnh chứa `lotId + slotId` dưới dạng JWT, app verify signature để chống giả mạo.
