# BTL29 - AgriShare
## Sàn Cho Thuê & Dùng Chung Máy Nông Nghiệp

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🛒 Rural E-Commerce & Sharing Economy  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Chủ Máy Nông nghiệp (Mobile App)

#### User Story 1: Đăng ký máy cho thuê
> *Là chủ máy cày, tôi muốn đăng ký máy lên sàn cho thuê và thiết lập lịch sẵn sàng, để tăng thu nhập khi máy không dùng.*

**Acceptance Criteria:**
- WHEN chủ máy tạo listing, THEN nhập: loại máy (cày/gặt/phun thuốc/drone), model, năm sản xuất, ảnh thực tế, giá thuê (VNĐ/giờ hoặc VNĐ/công), vùng hoạt động (xã/huyện), mô tả.
- WHEN điền lịch sẵn sàng, THEN chọn các ngày/khoảng thời gian trong tháng mà máy rảnh.
- WHEN listing hoàn tất, THEN hiển thị trên bản đồ sàn với vị trí GPS của máy.

#### User Story 2: Nhận và xác nhận yêu cầu thuê
> *Là chủ máy, tôi muốn nhận thông báo khi có nông dân muốn thuê và xác nhận qua app, để không cần thương lượng qua điện thoại.*

**Acceptance Criteria:**
- WHEN có yêu cầu thuê mới, THEN FCM + thông báo fullscreen: tên nông dân, ngày thuê, số giờ/công, địa chỉ, tổng tiền dự kiến.
- WHEN nhấn "Chấp nhận", THEN booking confirmed, nông dân nhận FCM + thông tin liên hệ chủ máy.
- WHEN nhấn "Từ chối", THEN dropdown lý do (Bận / Máy hỏng / Quá xa / Khác) → nông dân nhận FCM.

#### User Story 3: Giao nhận máy và xác nhận hoàn thành
> *Là chủ máy, tôi muốn ghi nhận thời điểm giao máy và kết thúc công việc để tính tiền chính xác, để tránh tranh chấp.*

**Acceptance Criteria:**
- WHEN giao máy cho nông dân, THEN chủ máy nhấn "Bắt đầu ca làm" → timer bắt đầu tính giờ.
- WHEN kết thúc, THEN nhấn "Hoàn thành" → tổng thời gian + tiền thanh toán hiện ra.
- WHEN nông dân xác nhận chất lượng và thanh toán, THEN booking đóng và review form mở.

---

### 1.2 Phân hệ Nông dân Thuê máy (Mobile App)

#### User Story 4: Tìm máy gần nhất theo nhu cầu
> *Là nông dân cần máy cày gấp cho vụ gieo, tôi muốn tìm máy sẵn sàng gần nhà trong ngày, để không phải đi xa tìm.*

**Acceptance Criteria:**
- WHEN nông dân mở "Tìm máy", THEN chọn loại máy, ngày cần, bán kính tìm kiếm (5/10/20km).
- WHEN tìm kiếm, THEN bản đồ hiển thị các máy sẵn sàng trong ngày + khoảng cách + giá.
- WHEN tap vào máy, THEN xem: ảnh, mô tả, rating chủ máy, lịch trống, số điện thoại (sau khi book).

#### User Story 5: Đánh giá chất lượng máy và chủ máy
> *Là nông dân sau khi thuê xong, tôi muốn đánh giá chất lượng dịch vụ, để giúp nông dân khác có thông tin khi chọn.*

**Acceptance Criteria:**
- WHEN booking hoàn thành, THEN form đánh giá: chất lượng máy (1-5 sao), chủ máy (1-5 sao), nhận xét văn bản.
- WHEN gửi đánh giá, THEN rating chủ máy được cập nhật và hiển thị trên listing.

---

### 1.3 Phân hệ Quản trị viên Sàn (Web Admin)

#### User Story 6: Duyệt đăng ký máy mới
> *Là admin sàn, tôi muốn xem xét hình ảnh và thông tin máy trước khi duyệt listing, để đảm bảo chất lượng trên sàn.*

**Acceptance Criteria:**
- WHEN chủ máy submit listing, THEN vào hàng chờ duyệt với ảnh và thông tin chi tiết.
- WHEN admin duyệt, THEN listing hiển thị; khi từ chối, chủ máy nhận FCM lý do.

#### User Story 7: Xử lý khiếu nại và quản lý gian lận
> *Là admin, tôi muốn xem xét khiếu nại tranh chấp giữa chủ máy và nông dân, để phân xử công bằng.*

**Acceptance Criteria:**
- WHEN người dùng gửi khiếu nại, THEN admin thấy: mô tả, booking liên quan, ảnh bằng chứng từ cả 2 bên.
- WHEN admin phán quyết, THEN cập nhật trạng thái và thông báo cho cả 2 bên.
- WHEN chủ máy bị khiếu nại nhiều lần, THEN tự động gắn cờ và review tài khoản.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **GPS Accuracy** | Vị trí máy chính xác ≤ 100m để hiển thị bản đồ đúng |
| **Booking Confirmation** | Chủ máy confirm/reject trong window 2 giờ; sau đó auto-reject |
| **Rating Trust** | Rating chỉ cập nhật sau khi booking hoàn thành (không fake) |
| **Map Scale** | Hỗ trợ tìm kiếm bán kính 20km với 500 listings không lag |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    AGRISHARE SYSTEM                           │
├────────────────────┬─────────────────────────────────────────┤
│  Mobile Apps       │  Admin Web + Firebase                    │
│  (Owner + Renter)  │                                          │
│                    │  Firestore:                              │
│  Owner:            │  - machine_listings                     │
│  - Listing CRUD    │  - bookings                             │
│  - Booking confirm │  - reviews                              │
│  - Timer service   │  - disputes                             │
│  - FCM receiver    │                                          │
│                    │  GeoFlutterFire (geo queries)           │
│  Renter:           │                                          │
│  - Map search      │  Web: Listing approval +                │
│  - Book machine    │  Dispute resolution + Analytics         │
│  - Review          │                                          │
└────────────────────┴─────────────────────────────────────────┘
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: MachineListing (Danh sách máy cho thuê)
```dart
class MachineListing {
  final String id;
  final String ownerId;
  final String machineType;        // 'plow' | 'harvester' | 'pesticide' | 'drone'
  final String model;
  final int yearOfManufacture;
  final List<String> photoUrls;
  final double pricePerHour;       // VNĐ
  final double? pricePerTask;      // Giá theo công (optional)
  final double lat;
  final double lng;
  final String operatingArea;      // Xã/huyện
  final double rating;
  final int reviewCount;
  final String status;             // 'pending' | 'active' | 'paused' | 'rejected'
  final List<DateRange> availableDates;
}
```

### Entity: MachineBooking (Đặt thuê)
```dart
class MachineBooking {
  final String id;
  final String listingId;
  final String renterId;
  final String ownerId;
  final DateTime requestedDate;
  final int estimatedHours;
  final String fieldAddress;
  final double totalEstimatedCost;
  final String status;             // 'pending' | 'confirmed' | 'in_progress' | 'completed' | 'cancelled' | 'rejected'
  final DateTime? startedAt;
  final DateTime? completedAt;
  final double? actualHours;
  final double? finalCost;
  final DateTime requestedAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Owner App Flow:
```
Login
    └── My Machines
            ├── [Nút] Đăng ký máy mới
            │       └── Multi-step form: info + photos + pricing + schedule
            ├── Booking Requests (badge count)
            │       └── Fullscreen alert → Confirm / Reject
            ├── Active Booking
            │       └── Timer running → Hoàn thành
            └── Rating & Thu nhập
```

### Renter App Flow:
```
Login
    └── Tìm máy
            ├── Bản đồ (filter: loại máy, ngày, bán kính)
            │       └── Tap máy → Detail
            │               ├── Ảnh gallery + thông tin
            │               ├── Lịch trống
            │               └── [Đặt thuê] → Form → Submit
            ├── Booking của tôi
            │       └── Chi tiết + Timer (khi active)
            └── Đánh giá đã gửi
```

### Admin Web Flow:
```
Login
    └── AgriShare Admin
            ├── Pending Listings (duyệt)
            ├── Active Bookings monitoring
            ├── Dispute Center
            │       └── Case detail + Adjudicate
            └── Platform Analytics
                    ├── GMV (Gross Merchandise Value)
                    └── Machine types popularity map
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps & Geo Query** | `google_maps_flutter ^2.x`, `geoflutterfire_plus` |
| **GPS** | `geolocator ^10.x` |
| **Image Picker** | `image_picker ^1.x`, `image ^4.x` (compress) |
| **Timer Service** | `dart:async` Timer + local storage |
| **Firebase** | Auth, Firestore (Transactions), Cloud Storage, FCM |
| **Charts** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Geo Search**: Dùng `geoflutterfire_plus` để query `machine_listings` trong radius mà không cần custom Cloud Function — package tự convert radius thành GeoHash query.
2. **Booking Confirmation Window**: Cloud Function scheduled mỗi 15 phút → query bookings `status='pending' AND requestedAt < (now - 2h)` → auto-reject và notify renter.
3. **Timer Accuracy**: Start time lưu server-side (Firestore `booking.startedAt = FieldValue.serverTimestamp()`); tránh dùng client clock để chủ máy không gian lận giờ.
4. **Rating After Completion**: Firestore Security Rules: chỉ cho phép tạo `review` khi `booking.status == 'completed'` — enforce server-side.
5. **Machine Photo Moderation**: Cloud Function trigger on new listing photo → call Google Vision API Safe Search → reject listing nếu ảnh không phải máy móc thực.
