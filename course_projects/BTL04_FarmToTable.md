# BTL04 - Farm-to-Table Direct Dispatch
## Điều phối & Tiêu thụ Nông sản Trực tiếp cắt giảm Trung gian

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🌾 AgriTech & Food Chain  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Hợp tác xã / Nhà vườn (Mobile App)

#### User Story 1: Đăng bán lô hàng nông sản
> *Là một chủ HTX, tôi muốn đăng thông tin lô hàng nông sản cần bán, để các siêu thị thấy và đặt hàng trực tiếp mà không qua thương lái.*

**Acceptance Criteria:**
- WHEN HTX tạo lô hàng, THEN phải điền: tên nông sản, số lượng (kg), đơn giá đề nghị (VNĐ/kg), địa chỉ nhà vườn, ngày sẵn sàng giao, ảnh sản phẩm.
- WHEN lô hàng đăng xong, THEN hiển thị trên Web Dashboard của các siêu thị trong vòng 30 giây.
- WHEN có siêu thị đặt hàng, THEN HTX nhận FCM notification với thông tin đơn hàng.

#### User Story 2: Quản lý đơn hàng và xác nhận giao
> *Là một chủ HTX, tôi muốn quản lý tất cả đơn hàng từ các siêu thị trong app, để biết cần chuẩn bị bao nhiêu hàng cho mỗi đơn.*

**Acceptance Criteria:**
- WHEN HTX mở "Đơn hàng của tôi", THEN thấy danh sách đơn với trạng thái: Chờ xác nhận / Đã xác nhận / Đang vận chuyển / Hoàn thành.
- WHEN HTX xác nhận đơn, THEN tài xế logistics trong khu vực được thông báo để nhận chuyến.
- WHEN hàng được giao xong, THEN HTX xem được xác nhận nhận hàng từ siêu thị.

---

### 1.2 Phân hệ Tài xế Logistics (Mobile App)

#### User Story 3: Nhận và thực hiện chuyến hàng
> *Là một tài xế, tôi muốn xem các chuyến hàng cần vận chuyển gần vị trí tôi, để nhận chuyến phù hợp và tối ưu quãng đường.*

**Acceptance Criteria:**
- WHEN tài xế bật app và cập nhật vị trí, THEN thấy danh sách chuyến hàng trong bán kính 20km, sắp xếp theo khoảng cách.
- WHEN tài xế nhận chuyến, THEN app tính toán lộ trình từ nhà vườn → các điểm giao → siêu thị đích, hiển thị trên bản đồ.
- WHEN tài xế đến nhà vườn lấy hàng, THEN quét QR lô hàng để xác nhận nhận hàng.
- WHEN tài xế giao đến siêu thị, THEN nhân viên siêu thị ký xác nhận trên màn hình tài xế.

#### User Story 4: Tính toán chi phí và thu nhập
> *Là một tài xế, tôi muốn xem ước tính thu nhập cho mỗi chuyến trước khi nhận, để quyết định có nhận không.*

**Acceptance Criteria:**
- WHEN chuyến được hiển thị, THEN bao gồm: tổng quãng đường (km), ước tính thời gian, phí vận chuyển nhận được (VNĐ), ước tính chi phí xăng.
- WHEN tài xế hoàn thành chuyến, THEN thu nhập được cộng vào ví trong app.

---

### 1.3 Phân hệ Siêu thị / Trung tâm Điều phối (Web Dashboard)

#### User Story 5: Đặt hàng và đấu giá lô nông sản
> *Là nhân viên thu mua siêu thị, tôi muốn xem và đặt hàng lô nông sản từ nhiều HTX trên dashboard, để mua được giá tốt và đảm bảo nguồn cung.*

**Acceptance Criteria:**
- WHEN nhân viên mở Web, THEN thấy bảng danh sách lô hàng đang được rao bán, lọc được theo: loại nông sản, tỉnh/vùng, giá đề nghị.
- WHEN nhân viên muốn đặt hàng, THEN có thể đặt theo giá HTX đề nghị hoặc đặt giá counter-offer (giá đề nghị ngược).
- WHEN HTX chấp nhận giá, THEN đơn hàng được tạo tự động.

#### User Story 6: Ghép đơn chung xe để tiết kiệm
> *Là nhân viên điều phối, tôi muốn ghép nhiều đơn hàng nhỏ từ cùng vùng địa lý vào một chuyến xe, để tiết kiệm chi phí vận chuyển.*

**Acceptance Criteria:**
- WHEN có nhiều đơn hàng từ cùng huyện/vùng trong ngày, THEN hệ thống gợi ý "Ghép đơn" với ước tính tiết kiệm vận chuyển.
- WHEN nhân viên xác nhận ghép đơn, THEN tạo một chuyến xe chung với lộ trình tối ưu qua nhiều nhà vườn.

#### User Story 7: Theo dõi xe vận chuyển thời gian thực
> *Là nhân viên điều phối, tôi muốn xem vị trí tất cả xe đang vận chuyển hàng về siêu thị, để ước tính thời gian hàng về và chuẩn bị nhân sự nhận hàng.*

**Acceptance Criteria:**
- WHEN nhân viên mở tab "Vận chuyển", THEN bản đồ hiển thị tất cả xe đang chạy với icon màu sắc theo tiến độ.
- WHEN nhân viên click vào xe, THEN xem được: tài xế, lô hàng đang chở, ETA (thời gian dự kiến đến).
- THEN bản đồ cập nhật vị trí xe mỗi 30 giây qua Firebase Realtime.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Realtime Latency** | Cập nhật vị trí xe lên bản đồ trong ≤ 5 giây |
| **Concurrency** | Web Dashboard hỗ trợ tối thiểu 50 siêu thị xem cùng lúc |
| **Route Accuracy** | Tính toán lộ trình chênh lệch ≤ 5% so với Google Maps |
| **Payment Security** | Phí vận chuyển được escrow trong hệ thống, không trả trực tiếp |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌───────────────────────────────────────────────────────────────────┐
│                   FARM-TO-TABLE DISPATCH SYSTEM                    │
├──────────────────┬──────────────────┬──────────────────────────────┤
│  HTX Mobile      │  Driver Mobile   │  Supermarket Web + Firebase  │
│                  │                  │                              │
│  Product Listing │  Job Board       │  Firestore:                  │
│  Order Tracking  │  Route Map       │  - products                  │
│  Notifications   │  QR Scanner      │  - orders                    │
│                  │  GPS Tracking    │  - trips                     │
│                  │  Signature Pad   │  - drivers_location          │
│                  │                  │                              │
│                  │  GPS → Firebase  │  Web Map (Google Maps JS)    │
│                  │  (every 30s)     │  Charts (doanh số)           │
└──────────────────┴──────────────────┴──────────────────────────────┘

Order Flow:
HTX tạo lô hàng → Firestore products
Siêu thị đặt hàng → Firestore orders (status: pending)
HTX xác nhận → orders (status: confirmed)
Driver nhận chuyến → trips (assigned driverId)
Driver GPS stream → drivers_location (realtime)
Web Dashboard reads → Map display

Bidding Flow:
Supermarket sends counter_offer → Firestore order.counterOffer
HTX nhận FCM → xem đề nghị giá → accept/reject
If accept → order status = confirmed
If reject → order stays open for other supermarkets
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: ProductListing (Lô hàng rao bán)
```dart
class ProductListing {
  final String id;
  final String htxId;
  final String htxName;
  final String productName;
  final String category;          // 'vegetable' | 'fruit' | 'grain'
  final double quantityKg;
  final double pricePerKg;        // Giá đề nghị (VNĐ)
  final String originAddress;     // Địa chỉ nhà vườn
  final LatLng coordinates;
  final String province;
  final List<String> imageUrls;
  final DateTime availableFrom;
  final String status;            // 'open' | 'sold' | 'expired'
  final DateTime createdAt;
}
```

### Entity: Order (Đơn hàng)
```dart
class Order {
  final String id;
  final String listingId;
  final String htxId;
  final String supermarketId;
  final double quantityKg;
  final double agreedPricePerKg;
  final double? counterOfferPrice;  // Giá đề nghị ngược
  final String status;              // 'pending' | 'confirmed' | 'dispatched' | 'delivered'
  final String? tripId;
  final DateTime createdAt;
}
```

### Entity: Trip (Chuyến vận chuyển)
```dart
class Trip {
  final String id;
  final String driverId;
  final List<String> orderIds;          // Danh sách đơn ghép chung xe
  final List<LatLng> routeWaypoints;    // Tọa độ các điểm dừng
  final double totalDistanceKm;
  final double driverFee;               // Phí tài xế (VNĐ)
  final String status;                  // 'pending' | 'active' | 'completed'
  final DateTime? startedAt;
  final DateTime? completedAt;
}
```

### Entity: DriverLocation (Vị trí xe real-time)
```dart
class DriverLocation {
  final String driverId;
  final double lat;
  final double lng;
  final double speedKmh;
  final DateTime updatedAt;
  final String? activeTripId;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App - HTX Flow:
```
Login
    └── HTX Dashboard
            ├── Đăng lô hàng mới
            │       ├── Form: tên, số lượng, giá, ảnh
            │       └── Xác nhận → Published
            ├── Đơn hàng đến
            │       ├── Danh sách đơn (badge số mới)
            │       └── Chi tiết đơn → Xác nhận / Từ chối / Counter
            └── Lịch sử & Thu nhập
```

### Mobile App - Driver Flow:
```
Login → Cập nhật vị trí (GPS ON)
    └── Driver Dashboard
            ├── Danh sách chuyến gần tôi (radius 20km)
            │       └── Chi tiết chuyến → Nhận chuyến
            ├── Chuyến đang thực hiện
            │       ├── Bản đồ lộ trình + Navigation
            │       ├── Điểm dừng lấy hàng → Quét QR
            │       └── Điểm giao hàng → Nhận chữ ký
            └── Thu nhập & Lịch sử
```

### Web Dashboard - Supermarket Flow:
```
Login
    └── Supermarket Dashboard
            ├── Bảng nông sản đang rao bán
            │       ├── Search & Filter (loại, vùng, giá)
            │       └── Chi tiết lô → Đặt hàng / Counter-offer
            ├── Ghép đơn chung xe
            │       └── Gợi ý ghép → Xác nhận
            ├── Theo dõi vận chuyển (Map)
            │       └── Vehicle tracking với ETA
            └── Báo cáo mua vào theo tháng
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x` (Mobile), Google Maps JS API (Web) |
| **GPS Tracking** | `geolocator ^10.x`, `background_locator_2` |
| **Route Calculation** | Google Directions API |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **Signature** | `signature ^5.x` |
| **Firebase** | Auth, Firestore (Realtime), Cloud Storage |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Image Picker** | `image_picker ^1.x`, `image ^4.x` (compression) |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Route Optimization (TSP)**: Dùng Google Directions API với waypoints để tính lộ trình ghép xe qua nhiều nhà vườn tối ưu chi phí.
2. **Realtime Driver Tracking**: Driver ghi vị trí GPS mỗi 30 giây vào Firestore `drivers_location/{driverId}`, Web Dashboard dùng `snapshots()` stream.
3. **Bidding Logic**: Đặt giá counter-offer không block lô hàng, HTX có 2 giờ để phản hồi; hết 2 giờ tự động expire counter-offer.
4. **Batch Order Grouping**: Thuật toán clustering đơn hàng theo khoảng cách địa lý (k-means đơn giản) để gợi ý ghép xe hiệu quả.
5. **Driver GPS Battery Optimization**: Chỉ stream vị trí khi tài xế có chuyến đang active, dừng stream khi chuyến hoàn thành.
