# BTL10 - BloodLink
## Mạng lưới Điều phối Hiến máu Khẩn cấp & Ngân hàng Máu sống

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏥 HealthTech & Social  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Người Tình nguyện Hiến máu (Mobile App)

#### User Story 1: Đăng ký hồ sơ hiến máu
> *Là người tình nguyện, tôi muốn đăng ký hồ sơ với thông tin sức khỏe và nhóm máu, để hệ thống tìm được tôi khi bệnh viện cần gấp.*

**Acceptance Criteria:**
- WHEN người dùng đăng ký, THEN bắt buộc nhập: họ tên, tuổi, nhóm máu (A/B/AB/O + Rh), cân nặng (≥ 50kg), số điện thoại.
- WHEN đăng ký thành công, THEN tài khoản được phê duyệt sau khi xác minh số điện thoại.
- WHEN người dùng bật "Sẵn sàng hiến", THEN vị trí GPS của họ được cập nhật vào Firestore mỗi giờ.

#### User Story 2: Nhận và phản hồi yêu cầu khẩn cấp
> *Là người tình nguyện, tôi muốn nhận thông báo khẩn khi bệnh viện gần tôi cần nhóm máu của tôi, để quyết định có đến hiến ngay không.*

**Acceptance Criteria:**
- WHEN nhận FCM yêu cầu khẩn, THEN app hiển thị màn hình fullscreen: bệnh viện cần, nhóm máu, số lượng đơn vị, khoảng cách, ETA di chuyển.
- WHEN người dùng nhấn "Đang đến", THEN bệnh viện thấy thông tin + vị trí di chuyển của người hiến trên Web.
- WHEN người dùng nhấn "Không thể đến lần này", THEN hệ thống tìm người khác; không phạt người từ chối.
- THEN yêu cầu hết hạn sau 30 phút nếu không có phản hồi.

#### User Story 3: Theo dõi lịch sử và quy tắc phục hồi
> *Là người tình nguyện, tôi muốn xem khi nào tôi có thể hiến máu lần tiếp theo, để tự giác tuân thủ thời gian phục hồi.*

**Acceptance Criteria:**
- WHEN người dùng mở "Hồ sơ hiến máu", THEN thấy: số lần đã hiến, ngày hiến gần nhất, ngày được phép hiến tiếp (= ngày cuối + 84 ngày).
- WHEN chưa đến ngày được phép hiến, THEN trạng thái tài khoản hiển thị "Đang phục hồi" và không nhận yêu cầu mới.
- WHEN đủ 84 ngày, THEN FCM nhắc "Bạn đã đủ điều kiện hiến máu trở lại!".

---

### 1.2 Phân hệ Trung tâm Huyết học / Bệnh viện (Web Dashboard)

#### User Story 4: Phát yêu cầu khẩn cấp
> *Là nhân viên ngân hàng máu, tôi muốn phát yêu cầu tìm người hiến khẩn cấp theo nhóm máu và vị trí, để giải quyết ca phẫu thuật cấp cứu trong thời gian ngắn nhất.*

**Acceptance Criteria:**
- WHEN nhân viên tạo yêu cầu khẩn, THEN chọn: nhóm máu cần, số đơn vị, mức độ khẩn (1h / 3h / 6h), ghi chú lý do.
- WHEN yêu cầu được gửi, THEN hệ thống tự động tìm tất cả người hiến phù hợp (nhóm máu khớp, trong bán kính 10km, trạng thái available) và gửi FCM đồng loạt.
- WHEN yêu cầu đang active, THEN Web Dashboard cập nhật real-time: số người nhận FCM, số người xác nhận đang đến, ETA người đầu tiên đến.

#### User Story 5: Theo dõi người hiến đang trên đường đến
> *Là nhân viên ngân hàng máu, tôi muốn xem vị trí người hiến đang di chuyển đến bệnh viện, để chuẩn bị giường và kit lấy máu.*

**Acceptance Criteria:**
- WHEN người hiến nhấn "Đang đến", THEN Web hiển thị icon di chuyển trên bản đồ kèm ETA.
- WHEN ETA ≤ 10 phút, THEN Web hiển thị cảnh báo "Người hiến sắp đến - Chuẩn bị".

#### User Story 6: Xác nhận và ghi nhận sau khi hiến
> *Là nhân viên ngân hàng máu, tôi muốn ghi nhận kết quả hiến máu vào hệ thống, để cập nhật hồ sơ tình nguyện viên.*

**Acceptance Criteria:**
- WHEN người hiến đến và hoàn thành, THEN nhân viên bấm "Xác nhận hiến thành công" + nhập số đơn vị lấy được.
- WHEN xác nhận, THEN hệ thống tự động: cộng 1 vào số lần hiến, cập nhật `nextEligibleDate = now + 84 days`, gửi FCM cảm ơn + huy hiệu thành tích cho người hiến.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Matching Speed** | Tìm và gửi FCM tới tất cả người phù hợp trong ≤ 10 giây |
| **Geo Radius** | Hỗ trợ tìm kiếm trong bán kính 5km, 10km, 20km |
| **Data Privacy** | Địa chỉ nhà người hiến không được chia sẻ; chỉ chia sẻ tọa độ khi họ đang di chuyển đến BV |
| **84-day Lock** | Tuyệt đối không nhận yêu cầu cho người chưa đủ 84 ngày (enforce server-side) |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                     BLOODLINK SYSTEM                          │
├─────────────────┬────────────────────┬────────────────────────┤
│  Donor Mobile   │  Hospital Web      │  Firebase Backend       │
│                 │                    │                         │
│  Profile & GPS  │  Request Form      │  Firestore:             │
│  Alert response │  Donor Map View    │  - donors               │
│  Location track │  Status Dashboard  │  - blood_requests       │
│  Donation log   │  Confirm donation  │  - donor_responses      │
│                 │                    │                         │
│                 │                    │  Cloud Functions:       │
│                 │                    │  - Geospatial matching  │
│                 │                    │  - FCM batch send       │
│                 │                    │  - 84-day enforcement   │
└─────────────────┴────────────────────┴────────────────────────┘

Matching Algorithm (Cloud Function):
1. Query donors where:
   - bloodType MATCHES required type (compatibility rules)
   - isAvailable = true
   - nextEligibleDate <= now
   - lastKnownLat/Lng within radius
2. Sort by distance ascending
3. Send FCM to top 20 closest donors (batch)
4. Monitor responses via donor_responses collection

Blood Compatibility:
O- can donate to: ALL
O+ can donate to: O+, A+, B+, AB+
A- can donate to: A+, A-, AB+, AB-
A+ can donate to: A+, AB+
B- can donate to: B+, B-, AB+, AB-
B+ can donate to: B+, AB+
AB- can donate to: AB+, AB-
AB+ can donate to: AB+ only
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Donor (Người hiến)
```dart
class Donor {
  final String uid;
  final String fullName;
  final String phone;
  final int age;
  final String bloodType;       // 'A+' | 'A-' | 'B+' | 'B-' | 'AB+' | 'AB-' | 'O+' | 'O-'
  final double weightKg;
  final bool isAvailable;       // User-controlled toggle
  final double? lastKnownLat;
  final double? lastKnownLng;
  final DateTime? lastLocationUpdate;
  final int totalDonations;
  final DateTime? lastDonationDate;
  final DateTime? nextEligibleDate; // = lastDonationDate + 84 days
  final List<String> achievements;  // Badge IDs
}
```

### Entity: BloodRequest (Yêu cầu khẩn)
```dart
class BloodRequest {
  final String id;
  final String hospitalId;
  final String hospitalName;
  final double hospitalLat;
  final double hospitalLng;
  final String bloodTypeNeeded;
  final int unitsNeeded;
  final String urgency;         // '1h' | '3h' | '6h'
  final String reason;          // Ghi chú lý do
  final String status;          // 'active' | 'fulfilled' | 'expired' | 'cancelled'
  final int notifiedCount;      // Số người đã nhận FCM
  final int respondedCount;     // Số người xác nhận đang đến
  final DateTime createdAt;
  final DateTime expiresAt;
}
```

### Entity: DonorResponse (Phản hồi người hiến)
```dart
class DonorResponse {
  final String id;
  final String requestId;
  final String donorId;
  final String response;        // 'coming' | 'declined' | 'no_response'
  final DateTime? estimatedArrival;
  final double? currentLat;     // Cập nhật khi di chuyển
  final double? currentLng;
  final bool isDonationConfirmed; // Bệnh viện xác nhận đã lấy máu
  final DateTime respondedAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Donor App Flow:
```
Register/Login
    └── Home
            ├── Trạng thái: "Sẵn sàng / Đang phục hồi" (toggle)
            ├── Countdown ngày hiến tiếp theo (nếu đang phục hồi)
            ├── Thông báo khẩn (badge)
            │       └── Alert Screen (fullscreen)
            │               ├── Chi tiết yêu cầu
            │               ├── Bản đồ bệnh viện + ETA
            │               └── [Đang đến] / [Không thể]
            └── Hồ sơ hiến máu
                    ├── Lịch sử hiến
                    ├── Huy hiệu thành tích
                    └── Ngày được phép hiến tiếp
```

### Hospital Web Dashboard:
```
Login (Hospital staff)
    └── Blood Bank Dashboard
            ├── [Nút] Phát yêu cầu khẩn cấp
            │       └── Form: nhóm máu, số đơn vị, khẩn, lý do
            ├── Yêu cầu đang active
            │       ├── Real-time: X người nhận FCM, Y người đang đến
            │       └── Bản đồ: icons người hiến di chuyển đến BV
            ├── Lịch sử yêu cầu
            └── Donor Database (read-only, chỉ xem nhóm máu + khoảng cách)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **GPS** | `geolocator ^10.x` |
| **Maps** | `google_maps_flutter ^2.x` |
| **Firebase** | Auth, Firestore, Functions, FCM |
| **Geospatial Query** | Firebase GeoFlutterFire hoặc manual haversine Cloud Function |
| **Push Notification** | `firebase_messaging ^14.x` (high priority) |
| **Charts** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Geospatial Matching**: Firestore không hỗ trợ native geo queries; dùng `geoflutterfire_plus` package để query donors trong radius hiệu quả.
2. **Blood Compatibility Matrix**: Viết function `getCompatibleDonorTypes(String receiverType)` trả về danh sách các nhóm máu có thể cho, không hardcode nhiều điều kiện.
3. **84-Day Enforcement**: Enforce BOTH client-side (ẩn toggle) và server-side (Firestore Security Rules kiểm tra `nextEligibleDate`), không cho create `donor_responses` nếu chưa đủ ngày.
4. **Batch FCM**: Dùng Firebase Admin SDK trong Cloud Function để gửi FCM cho tối đa 500 tokens/batch hiệu quả.
5. **Privacy**: Tọa độ chi tiết của người hiến chỉ chia sẻ với bệnh viện khi người đó đã nhấn "Đang đến", không expose trước đó.
