# BTL06 - EcoRecycle
## Điều phối Thu gom Rác Tái chế Tuần hoàn & Đổi điểm xanh

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏙️ Urban & EnviroTech  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Hộ gia đình (Mobile App)

#### User Story 1: Đăng ký điểm thu gom rác tái chế
> *Là một hộ gia đình, tôi muốn đăng ký lô rác tái chế cần bán/cho đi trên app, để người thu gom biết và đến lấy mà không cần gọi điện.*

**Acceptance Criteria:**
- WHEN hộ gia đình tạo đăng ký thu gom, THEN chọn được loại rác: Giấy/Carton / Nhựa / Kim loại / Điện tử; nhập khối lượng ước tính (kg) và ghi chú.
- WHEN đăng ký hoàn tất, THEN điểm thu gom xuất hiện trên bản đồ app dành cho người thu gom, hiển thị trong 48 giờ.
- WHEN người thu gom đã nhận, THEN điểm thu gom biến mất khỏi bản đồ và hộ gia đình nhận thông báo.

#### User Story 2: Xem và đổi Điểm Xanh
> *Là một hộ gia đình, tôi muốn xem số điểm xanh tích lũy và đổi lấy voucher giảm giá, để có thêm động lực tham gia phân loại rác.*

**Acceptance Criteria:**
- WHEN hộ gia đình mở "Ví Điểm xanh", THEN thấy: tổng điểm hiện tại, lịch sử giao dịch điểm (cộng/trừ), huy hiệu thành tích.
- WHEN hộ gia đình xem "Đổi điểm", THEN danh sách voucher hiển thị: tên voucher, nhà cung cấp, số điểm cần, hạn sử dụng.
- WHEN hộ gia đình đổi voucher, THEN mã voucher được tạo và lưu trong mục "Voucher của tôi".

---

### 1.2 Phân hệ Người thu gom rác (Mobile App)

#### User Story 3: Xem bản đồ điểm thu gom
> *Là người thu gom rác, tôi muốn xem bản đồ tất cả điểm có rác trong ngày, để lập kế hoạch lộ trình thu gom hiệu quả nhất.*

**Acceptance Criteria:**
- WHEN người thu gom mở app, THEN bản đồ hiển thị tất cả điểm thu gom trong bán kính 3km với icon phân loại theo màu sắc loại rác.
- WHEN người thu gom click vào điểm, THEN xem: địa chỉ, loại rác, khối lượng ước tính, ghi chú của hộ gia đình.
- WHEN người thu gom nhận điểm, THEN điểm đó được lock 30 phút để người thu gom khác không đến trùng.

#### User Story 4: Xác nhận thu gom bằng QR
> *Là người thu gom, tôi muốn quét QR của hộ gia đình khi hoàn thành thu gom, để xác nhận giao dịch và ghi nhận điểm xanh cho họ.*

**Acceptance Criteria:**
- WHEN người thu gom đến nhà, THEN quét QR định danh của hộ gia đình (QR tĩnh, in sẵn hoặc hiện trên màn hình).
- WHEN QR được quét, THEN form xác nhận hiện ra: điều chỉnh khối lượng thực tế (kg), chọn loại rác.
- WHEN xác nhận gửi, THEN điểm xanh tự động cộng vào tài khoản hộ gia đình (tỷ lệ: 1 kg giấy = 10 điểm, 1 kg nhựa = 15 điểm).
- THEN chuyến thu gom được ghi nhận trong Firestore và đồng bộ lên Web Admin.

---

### 1.3 Phân hệ Công ty Môi trường / Trạm Trung chuyển (Web Admin)

#### User Story 5: Quản lý luồng rác tái chế
> *Là quản lý trạm trung chuyển, tôi muốn xem thống kê lượng rác thu gom mỗi ngày theo loại, để lên kế hoạch vận chuyển đến nhà máy tái chế.*

**Acceptance Criteria:**
- WHEN quản lý mở Web Admin, THEN thấy dashboard: tổng kg thu gom hôm nay, biểu đồ theo loại rác, biểu đồ theo khu vực (quận/huyện).
- WHEN quản lý chọn khoảng thời gian, THEN biểu đồ cập nhật dữ liệu lịch sử.

#### User Story 6: Quản lý chương trình Voucher
> *Là nhân viên marketing công ty môi trường, tôi muốn tạo và quản lý các voucher đổi điểm, để vận hành chương trình khuyến khích.*

**Acceptance Criteria:**
- WHEN nhân viên tạo voucher mới, THEN nhập: tên voucher, mô tả, số điểm cần, số lượng phát hành, ngày hết hạn, hình ảnh.
- WHEN voucher được đổi bởi người dùng, THEN số lượng còn lại giảm đi 1 và không cho đổi khi hết.

#### User Story 7: Thống kê CO2 tiết kiệm
> *Là kỹ sư môi trường, tôi muốn xem tổng lượng CO2 tiết kiệm được từ rác tái chế, để báo cáo tác động môi trường cho cơ quan quản lý.*

**Acceptance Criteria:**
- WHEN mở tab "Tác động môi trường", THEN hiển thị tổng CO2 equivalent đã giảm (tính theo hệ số: 1kg giấy = 1.1 kg CO2, 1kg nhựa = 2.5 kg CO2).
- WHEN xuất báo cáo PDF, THEN báo cáo gồm: tổng kg từng loại, biểu đồ theo tháng, tổng CO2.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Map Latency** | Điểm thu gom mới hiện trên bản đồ người thu gom trong ≤ 10 giây |
| **QR Scan Speed** | Quét QR xác nhận trong ≤ 2 giây |
| **Point Calculation** | Điểm xanh cộng ngay sau khi xác nhận, không delay |
| **Voucher Integrity** | Voucher không thể đổi 2 lần bởi cùng người dùng (idempotency) |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                     ECORECYCLE SYSTEM                         │
├───────────────┬─────────────────┬────────────────────────────┤
│  Mobile App   │  Mobile App     │  Web Admin + Firebase      │
│  (Hộ GĐ)     │  (Thu gom)      │                            │
│               │                 │  Firestore:                │
│  Register     │  Map view       │  - collection_requests     │
│  pickup point │  (pickup pins)  │  - collections (confirmed) │
│  Green wallet │  QR Scanner     │  - green_points (user pts) │
│  Voucher      │  Route view     │  - vouchers                │
│  redemption   │                 │  - redemptions             │
│               │                 │                            │
│               │                 │  Web Charts & Tables       │
└───────────────┴─────────────────┴────────────────────────────┘

Green Points Flow:
Hộ GĐ đăng ký → collection_requests (pending)
Thu gom xác nhận QR → collection_requests (completed) + points transaction
Cloud Function → update user.greenPoints += calculated_points
Hộ GĐ đổi voucher → redemptions + deduct points (atomic transaction)
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: CollectionRequest (Yêu cầu thu gom)
```dart
class CollectionRequest {
  final String id;
  final String householdId;
  final String householdQrCode;    // QR định danh hộ gia đình
  final List<WasteItem> wasteItems;
  final double estimatedTotalKg;
  final double lat;
  final double lng;
  final String address;
  final String status;             // 'open' | 'locked' | 'completed' | 'expired'
  final String? collectorId;       // ID người thu gom nhận việc
  final DateTime createdAt;
  final DateTime expiresAt;        // +48 giờ
}

class WasteItem {
  final String wasteType;   // 'paper' | 'plastic' | 'metal' | 'electronic'
  final double estimatedKg;
  final String notes;
}
```

### Entity: Collection (Giao dịch thu gom đã xác nhận)
```dart
class Collection {
  final String id;
  final String requestId;
  final String collectorId;
  final String householdId;
  final List<WasteItem> actualWaste;  // Khối lượng thực tế
  final double totalPointsAwarded;
  final DateTime collectedAt;
}
```

### Entity: GreenPointAccount (Ví Điểm Xanh)
```dart
class GreenPointAccount {
  final String userId;
  final double totalPoints;
  final List<PointTransaction> transactions;
}

class PointTransaction {
  final String id;
  final double points;         // Dương = cộng, Âm = trừ khi đổi
  final String reason;         // 'collection' | 'redemption'
  final String? collectionId;
  final DateTime timestamp;
}
```

### Entity: Voucher (Phần thưởng)
```dart
class Voucher {
  final String id;
  final String title;
  final String description;
  final String imageUrl;
  final double pointsRequired;
  final int totalQuantity;
  final int remainingQuantity;
  final DateTime expiresAt;
  final bool isActive;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App - Household Flow:
```
Splash → Register/Login
    └── Home
            ├── Điểm xanh của tôi (badge số điểm)
            ├── [Nút] Đăng ký thu gom
            │       ├── Chọn loại rác (multi-select)
            │       ├── Nhập khối lượng ước tính
            │       ├── Xác nhận địa chỉ (GPS auto-fill)
            │       └── Submit → Xem QR định danh
            ├── Yêu cầu đang chờ
            └── Ví Điểm Xanh
                    ├── Tổng điểm + lịch sử
                    └── Đổi điểm → Danh sách voucher → Xác nhận → Mã voucher
```

### Mobile App - Collector Flow:
```
Login (Collector account)
    └── Collector Dashboard
            ├── Bản đồ điểm thu gom (radius slider: 1-5km)
            │       └── Pin detail → Nhận điểm (lock 30 phút)
            ├── Điểm đã nhận hôm nay
            │       └── Xác nhận thu gom → Camera QR → Form khối lượng → Submit
            └── Thu nhập hôm nay (tổng kg + điểm mua lại)
```

### Web Admin:
```
Login
    └── Admin Dashboard
            ├── KPI: Tổng kg hôm nay, tuần, tháng
            ├── Biểu đồ theo loại rác (pie/bar chart)
            ├── Bản đồ mật độ thu gom (heatmap)
            ├── Quản lý Voucher (CRUD)
            └── Báo cáo CO2 → Export PDF
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x` |
| **GPS** | `geolocator ^10.x` |
| **QR** | `qr_flutter ^4.x` (generate), `mobile_scanner ^3.x` (scan) |
| **Firebase** | Auth, Firestore, Cloud Functions (atomic points transaction) |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` |
| **PDF Export** | `pdf ^3.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Atomic Points Transaction**: Dùng Firestore Transaction khi đổi voucher để đảm bảo `deduct points` và `create redemption` xảy ra cùng lúc hoặc cả hai fail — tránh race condition.
2. **QR Định danh Hộ GĐ**: QR tĩnh được tạo từ `userId` + HMAC secret khi đăng ký, không thể làm giả. Collector app verify HMAC trước khi xử lý.
3. **Collection Point Locking**: Khi collector nhận điểm, dùng Firestore Transaction đổi `status = locked` với `lockedBy = collectorId, lockedUntil = now+30min` — tránh 2 người cùng đến.
4. **CO2 Calculation**: Cloud Function tính toán CO2 realtime theo hệ số từng loại rác, lưu vào `env_impact` collection để Web Dashboard đọc nhanh.
5. **Point Expiry**: Điểm xanh có hiệu lực 2 năm từ ngày tạo. Scheduler Cloud Function hàng tuần archive các điểm hết hạn.
