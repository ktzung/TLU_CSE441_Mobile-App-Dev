# BTL18 - DisasterRescue
## Hệ thống Điều phối & Định vị Cứu trợ Khẩn cấp Thiên tai Bão lũ

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🚚 Logistics & Legal  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Người dân / Thuyền Cứu hộ (Mobile App)

#### User Story 1: Gửi tín hiệu cầu cứu SOS khi bị cô lập
> *Là người dân bị lũ cô lập, tôi muốn gửi tín hiệu cầu cứu với tọa độ chính xác khi sóng chập chờn, để đội cứu hộ biết vị trí và tình trạng của tôi.*

**Acceptance Criteria:**
- WHEN người dân nhấn "Gửi SOS", THEN app ghi nhận GPS tốt nhất có thể (cache cuối nếu không lock được) và yêu cầu: số người cần cứu, tình trạng (Bình thường / Có người bị thương / Trẻ em / Nguy cấp), ghi chú địa chỉ.
- WHEN SOS được gửi, THEN lưu vào Firestore ngay; nếu offline, lưu SQLite và retry liên tục.
- WHEN SOS thành công gửi lên, THEN hiển thị "Đã gửi thành công - Mã cứu hộ: [CODE]" để người dân trích dẫn khi gọi điện.
- WHEN app gửi SOS, THEN gói tin tối thiểu (< 1KB) được tối ưu để gửi qua mạng yếu.

#### User Story 2: Xác nhận nhận cứu trợ bằng QR
> *Là thuyền trưởng cứu hộ, tôi muốn quét QR xác nhận khi phân phát cứu trợ cho hộ dân, để tránh một hộ nhận hai lần và có bằng chứng phân phối.*

**Acceptance Criteria:**
- WHEN thuyền trưởng nhận lệnh cứu trợ với danh sách hàng, THEN mỗi thùng hàng/áo phao có QR code in sẵn.
- WHEN quét QR tại hộ dân nhận, THEN nhập: số khẩu gia đình thực tế, xác nhận đã phát, chụp ảnh minh chứng tùy chọn.
- WHEN xác nhận, THEN hộ đó đánh dấu "Đã cứu trợ" trên bản đồ của Ban chỉ huy.
- IF thuyền trưởng cố quét QR hộ đã nhận, THEN cảnh báo "Hộ gia đình này đã nhận cứu trợ rồi".

#### User Story 3: Cập nhật vị trí thuyền real-time
> *Là thuyền trưởng đang hoạt động trong vùng lũ, tôi muốn vị trí thuyền luôn được gửi lên hệ thống, để Ban chỉ huy điều phối tôi đến đúng chỗ cần.*

**Acceptance Criteria:**
- WHEN thuyền đang hoạt động (chế độ "On Duty"), THEN GPS cập nhật lên Firestore mỗi 2 phút.
- WHEN Ban chỉ huy gửi lệnh điều động, THEN thuyền trưởng nhận FCM với: tọa độ điểm cần đến, mô tả tình huống.

---

### 1.2 Phân hệ Ban Chỉ huy Phòng chống Thiên tai (Web Dashboard)

#### User Story 4: Xem và quản lý các điểm SOS trên bản đồ
> *Là cán bộ Ban chỉ huy, tôi muốn xem tất cả điểm SOS theo mức độ khẩn cấp trên bản đồ, để ưu tiên điều thuyền cứu hộ đến đúng thứ tự.*

**Acceptance Criteria:**
- WHEN mở Web, THEN bản đồ hiển thị SOS pins: đỏ (Nguy cấp), cam (Có trẻ em/người già), vàng (Cần cứu trợ).
- WHEN click vào SOS pin, THEN xem: tọa độ, số người, tình trạng, thời gian gửi, thuyền cứu hộ đã được phân công chưa.
- WHEN kéo slider lọc theo thời gian, THEN chỉ hiện SOS trong khoảng X giờ vừa qua.

#### User Story 5: Phân chia Sector và điều phối thuyền
> *Là Tham mưu trưởng, tôi muốn vẽ khoanh vùng Sector trên bản đồ và phân công từng thuyền vào sector phụ trách, để không bỏ sót vùng nào.*

**Acceptance Criteria:**
- WHEN cán bộ dùng tool vẽ polygon trên bản đồ, THEN Sector được tạo với tên và danh sách thuyền phụ trách.
- WHEN kéo thả thuyền vào Sector (hoặc chọn từ dropdown), THEN lệnh phân công gửi FCM tới thuyền trưởng.
- THEN bản đồ hiển thị rõ ranh giới từng Sector với màu sắc khác nhau.

#### User Story 6: Theo dõi và thống kê cứu trợ
> *Là cán bộ thống kê, tôi muốn xem số hộ đã được cứu, số hộ chưa được tiếp cận, tổng hàng cứu trợ đã phát, để báo cáo lên cấp trên.*

**Acceptance Criteria:**
- WHEN mở tab "Thống kê", THEN thấy: Tổng SOS nhận, Đã cứu trợ, Chưa xử lý, Tổng thùng hàng đã phát.
- WHEN click vào biểu đồ, THEN breakdown theo xã/thôn.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **SOS Packet Size** | Gói tin SOS ≤ 1KB để gửi qua mạng 2G yếu |
| **SOS Delivery** | Retry tự động tối đa 10 lần, interval 1 phút |
| **Map Sectors** | Hỗ trợ vẽ polygon tối đa 20 sectors không lag |
| **Offline SOS** | Lưu SQLite và retry khi có kết nối |
| **Concurrent Users** | Web Dashboard chịu được 200 cán bộ cùng xem |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                  DISASTERRESCUE SYSTEM                        │
├───────────────────┬──────────────────────────────────────────┤
│  Mobile App       │  Command Web + Firebase                   │
│  (Người dân +     │                                           │
│   Thuyền CĐ)      │  Firestore:                              │
│                   │  - sos_alerts                             │
│  SOS Form         │  - sectors                                │
│  Retry Queue      │  - rescue_boats (real-time locations)     │
│  (SQLite)         │  - relief_distributions                   │
│                   │  - supply_items (QR inventory)            │
│  GPS tracking     │                                           │
│  QR scanner       │  Web: Drawing tool (sectors)             │
│  (cứu trợ)        │  + Fleet map + Stats                     │
└───────────────────┴──────────────────────────────────────────┘

SOS Offline Retry:
1. SOS created → SQLite with status='pending'
2. Retry service runs every 60 seconds
3. On each retry: check connectivity → attempt Firestore write
4. On success: SQLite status='sent', show success toast
5. Max 10 retries → after that: mark 'failed', show manual retry button
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: SosAlert (Tín hiệu cầu cứu)
```dart
class SosAlert {
  final String id;
  final String reporterId;         // anonymous ok
  final int numberOfPeople;
  final String severity;           // 'normal' | 'children_elderly' | 'critical'
  final String addressNote;        // Mô tả địa chỉ (vì GPS có thể không chính xác)
  final double lat;
  final double lng;
  final String status;             // 'pending' | 'assigned' | 'rescued' | 'cancelled'
  final String? assignedBoatId;
  final String rescueCode;         // 4-digit code cho người dân trích dẫn
  final DateTime createdAt;
  final DateTime? rescuedAt;
}
```

### Entity: RescueBoat (Thuyền cứu hộ)
```dart
class RescueBoat {
  final String id;
  final String name;
  final String captainName;
  final String captainPhone;
  final String status;             // 'standby' | 'on_duty' | 'offline'
  final double currentLat;
  final double currentLng;
  final String? assignedSectorId;
  final DateTime lastLocationAt;
}
```

### Entity: ReliefDistribution (Phân phát cứu trợ)
```dart
class ReliefDistribution {
  final String id;
  final String boatId;
  final String householdId;        // SOS ID or manual household ID
  final String householdAddress;
  final int actualFamilyMembers;
  final List<SupplyItem> itemsDistributed;
  final String? photoUrl;
  final double lat;
  final double lng;
  final DateTime distributedAt;
}
```

### Entity: Sector (Vùng phụ trách)
```dart
class Sector {
  final String id;
  final String name;
  final List<LatLng> polygonPoints; // Polygon vertices
  final List<String> assignedBoatIds;
  final String color;              // Hex color for map display
  final int pendingSosCount;       // Số SOS chưa xử lý trong sector
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App - Citizen Flow:
```
Home (no login required)
    ├── Live Flood Map (xem SOS của người khác)
    └── [SOS Button - lớn, đỏ]
            ├── GPS attempt
            ├── Form: số người, tình trạng, địa chỉ note
            └── Submit → Retry queue → Success screen (Code)
```

### Mobile App - Boat Captain Flow:
```
Login (Boat account)
    └── Captain Dashboard
            ├── [Toggle] On Duty / Off Duty (GPS start/stop)
            ├── Assigned Sector map
            ├── SOS Alerts in my sector (list)
            │       └── Navigate to SOS → Mark rescued
            ├── [Nút] Phân phát cứu trợ
            │       └── Quét QR hàng → Quét/chọn hộ → Confirm
            └── Lệnh điều phối từ BCH
```

### Web Dashboard:
```
Login
    └── Rescue Command Center
            ├── Live Map
            │       ├── SOS pins (color by severity)
            │       ├── Boat locations (real-time)
            │       └── Sector polygons (colored)
            ├── Sector Management
            │       ├── [Draw polygon tool]
            │       └── Assign boats to sectors
            ├── SOS Queue (unassigned alerts)
            │       └── Assign boat → FCM dispatch
            ├── Distribution Tracker
            │       └── Households reached vs total SOS
            └── Statistics Dashboard
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x` + Polygon drawing |
| **GPS** | `geolocator ^10.x` (best available mode khi GPS yếu) |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **Offline SOS Queue** | `sqflite ^2.x` + retry service |
| **Firebase** | Auth (anonymous), Firestore, FCM |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **GPS Best Effort**: Dùng `LocationAccuracy.low` khi GPS yếu để lấy tọa độ nhanh hơn, thay vì chờ lock chính xác cao quá lâu trong tình huống khẩn cấp.
2. **Minimal SOS Packet**: SOS Firestore document chỉ ghi các field tối thiểu (5 fields) khi offline, sau đó update thêm fields khi có mạng tốt hơn.
3. **Polygon Drawing on Map**: Dùng `GoogleMap` với `onTap` để thêm polygon vertices, `Polygon` widget để hiển thị. Store vertices dưới dạng `List<GeoPoint>` trong Firestore.
4. **Supply QR Code**: Mỗi thùng hàng/áo phao có QR chứa `supplyItemId + batchId`; khi quét, server check `distribution_records` để phát hiện duplicate.
5. **Idempotent SOS Retry**: SOS có `id` được gen client-side (UUID); Firestore `setDoc` với `merge: false` → nếu ID đã tồn tại thì set sẽ overwrite nhưng không tạo duplicate.
