# BTL08 - FloodAlert & Urban Drainage Watch
## Cảnh báo Ngập lụt Đô thị & Lộ trình An toàn

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏙️ Urban & EnviroTech  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Người dân / Cộng đồng (Mobile App)

#### User Story 1: Báo cáo điểm ngập
> *Là một người dân đang tham gia giao thông, tôi muốn báo cáo điểm ngập trên đường ngay trên điện thoại, để cộng đồng xung quanh tránh được.*

**Acceptance Criteria:**
- WHEN người dùng nhấn "Báo cáo ngập", THEN map zooms vào vị trí hiện tại, người dùng tap vào điểm ngập trên bản đồ (hoặc dùng GPS auto).
- WHEN người dùng chọn mức độ ngập: Vàng (< 20cm), Cam (20-50cm), Đỏ (> 50cm / Mái nhà), THEN marker được tạo và xuất hiện trên bản đồ cộng đồng ngay.
- WHEN người dùng tùy chọn chụp ảnh minh chứng, THEN ảnh được upload kèm với report.
- THEN mỗi report có thời hạn 3 giờ, sau đó tự động ẩn (expiry) trừ khi được confirm bởi người dùng khác.

#### User Story 2: Gợi ý lộ trình tránh ngập
> *Là người dân cần đi từ A đến B, tôi muốn ứng dụng gợi ý đường tránh các điểm ngập đỏ/cam, để không bị kẹt xe hoặc chết máy.*

**Acceptance Criteria:**
- WHEN người dùng nhập điểm đến, THEN app gợi ý tối đa 3 lộ trình với icon an toàn: Xanh (không qua điểm ngập), Vàng (qua điểm ngập nhẹ), Đỏ (qua điểm ngập nặng).
- WHEN người dùng chọn lộ trình an toàn, THEN chuyển sang chế độ dẫn đường từng bước (turn-by-turn basic).
- IF không có lộ trình an toàn, THEN app hiển thị cảnh báo "Tất cả đường đều ngập, hạn chế ra ngoài".

#### User Story 3: Nút khẩn cấp gọi xe cứu hộ
> *Là người dân bị kẹt trong ngập lụt, tôi muốn gửi tín hiệu cầu cứu khẩn cấp với tọa độ chính xác của tôi, để xe cứu hộ biết đường đến.*

**Acceptance Criteria:**
- WHEN người dùng nhấn giữ nút SOS 3 giây, THEN tọa độ GPS và thông tin người dùng gửi lên hệ thống, Web Dashboard nhận alert đỏ khẩn cấp.
- WHEN SOS được gửi, THEN người dùng thấy màn hình "Đang chờ cứu hộ" với tọa độ và hướng dẫn giữ an toàn.

#### User Story 4: Theo dõi bản đồ ngập cộng đồng
> *Là người dân, tôi muốn xem bản đồ tổng thể tình trạng ngập trong thành phố, để quyết định có nên ra ngoài không.*

**Acceptance Criteria:**
- WHEN người dùng mở app, THEN bản đồ hiển thị tất cả điểm ngập đang active với màu sắc mức độ.
- WHEN người dùng tap vào điểm ngập, THEN xem được: mức ngập, thời gian báo cáo, số người confirm, ảnh (nếu có).
- THEN ứng dụng không yêu cầu đăng nhập để xem bản đồ và báo cáo (anonymous allowed).

---

### 1.2 Phân hệ Công ty Thoát nước Đô thị (Web Dashboard)

#### User Story 5: Giám sát toàn bộ điểm ngập thành phố
> *Là cán bộ thoát nước, tôi muốn xem bản đồ tất cả điểm ngập có xác nhận từ cộng đồng, để ưu tiên điều phối xe bơm đến đúng nơi.*

**Acceptance Criteria:**
- WHEN cán bộ mở Web, THEN thấy bản đồ tổng hợp với heatmap ngập; bảng danh sách điểm ngập nặng nhất (sort by severity).
- WHEN cán bộ click vào điểm ngập, THEN thấy: mức ngập, số báo cáo, ảnh, lịch sử ngập trong quá khứ tại điểm đó.

#### User Story 6: Điều phối xe bơm hút nước
> *Là điều phối viên, tôi muốn phân công xe bơm đến các điểm ngập nặng, để giải quyết tắc nghẽn hiệu quả nhất.*

**Acceptance Criteria:**
- WHEN điều phối viên chọn điểm ngập và nhấn "Điều xe bơm", THEN chọn xe từ danh sách xe có sẵn (hiển thị vị trí và trạng thái).
- WHEN xe được điều phối, THEN tài xế xe bơm nhận FCM thông báo với địa chỉ và mức ngập.
- WHEN tài xế báo hoàn thành bơm, THEN điểm ngập được đánh dấu "Đang xử lý" trên bản đồ cộng đồng.

#### User Story 7: Xác minh và quản lý báo cáo cộng đồng
> *Là cán bộ thoát nước, tôi muốn xem xét và đánh dấu các báo cáo ngập là xác thực hoặc không, để bản đồ cộng đồng chính xác hơn.*

**Acceptance Criteria:**
- WHEN cán bộ xem report trong Web, THEN có thể: Xác nhận (trusted), Từ chối (spam/sai), Nâng cấp mức độ ngập.
- WHEN report được cán bộ xác nhận, THEN hiển thị badge "Đã kiểm chứng" trên bản đồ cộng đồng.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Map Update** | Báo cáo ngập mới xuất hiện trên bản đồ ≤ 5 giây sau khi gửi |
| **Route Calculation** | Gợi ý lộ trình tránh ngập trong ≤ 3 giây |
| **Report Expiry** | Auto-cleanup sau 3 giờ nếu không được confirm |
| **SOS Latency** | Tín hiệu SOS xuất hiện trên Web Dashboard ≤ 2 giây |
| **Crowd Validation** | Report có ≥ 3 confirm từ người dùng khác được đánh dấu tin cậy |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                   FLOODALERT SYSTEM                           │
├────────────────────┬──────────────────┬──────────────────────┤
│  Mobile App        │  Web Dashboard   │  Firebase Backend    │
│  (Người dân)       │  (Thoát nước)    │                      │
│                    │                  │  Firestore:          │
│  Map View          │  Map View        │  - flood_reports     │
│  Report Form       │  (Google Maps)   │  - sos_alerts        │
│  Route Suggestion  │  Admin Tables    │  - pump_trucks       │
│  SOS Button        │  Truck Dispatch  │                      │
│                    │  Report Moderation│  Firebase Functions: │
│  GPS               │                  │  - Auto-expire 3hr   │
│  Geolocator        │                  │  - Crowd validation  │
│                    │                  │  - SOS broadcast     │
└────────────────────┴──────────────────┴──────────────────────┘

Crowdsource Validation Flow:
Report created → flood_reports (status: unverified, confirmCount: 1)
Other user confirms → Firestore Transaction: confirmCount++
When confirmCount >= 3 → status: crowd_verified
When official confirms → status: official_verified

Route Avoidance Logic (Client-side):
1. Get user's origin & destination
2. Fetch active flood reports (status: crowd_verified OR official_verified, severity: orange/red)
3. Get flood point coordinates as array of LatLng
4. Request Google Directions API with avoid waypoints near flood points
5. Score routes by flood exposure, present top 3
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: FloodReport (Báo cáo ngập)
```dart
class FloodReport {
  final String id;
  final String reporterId;           // UID (anonymous OK)
  final double lat;
  final double lng;
  final String address;
  final String severity;             // 'yellow' | 'orange' | 'red'
  final String? photoUrl;
  final String status;               // 'unverified' | 'crowd_verified' | 'official_verified' | 'resolved' | 'rejected'
  final int confirmCount;
  final List<String> confirmedByIds;
  final bool isOfficiallyVerified;
  final DateTime reportedAt;
  final DateTime expiresAt;          // reportedAt + 3 hours
}
```

### Entity: SosAlert (Cầu cứu khẩn cấp)
```dart
class SosAlert {
  final String id;
  final String userId;
  final String userName;
  final String? userPhone;
  final double lat;
  final double lng;
  final String situation;            // 'trapped_car' | 'flooding_home' | 'injured'
  final String status;               // 'active' | 'responded' | 'resolved'
  final String? respondedBy;         // ID xe cứu hộ
  final DateTime createdAt;
}
```

### Entity: PumpTruck (Xe bơm hút nước)
```dart
class PumpTruck {
  final String id;
  final String plateNumber;
  final String driverName;
  final String driverPhone;
  final double currentLat;
  final double currentLng;
  final String status;               // 'available' | 'dispatched' | 'working' | 'offline'
  final String? assignedReportId;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Splash (no login required)
    └── Home Map
            ├── Flood markers (color-coded pins)
            ├── My location indicator
            ├── [FAB] Báo cáo ngập
            │       ├── Map tap to place marker
            │       ├── Chọn mức độ (Yellow/Orange/Red)
            │       ├── Optional: chụp ảnh
            │       └── Submit
            ├── [Button] Tìm đường tránh ngập
            │       ├── Nhập điểm đến
            │       └── 3 lộ trình options (xanh/vàng/đỏ)
            └── [SOS Button - góc trái dưới]
                    └── Hold 3s → Confirm → Sending...

Login Screen (optional, for full features)
    ├── View own report history
    └── Receive personalized alerts
```

### Web Dashboard:
```
Login (Thoát nước staff)
    └── Flood Command Center
            ├── Live Flood Map (heatmap + pins)
            ├── Active Reports Table
            │       ├── Filter: severity, verified status, time
            │       └── Row action: Xác nhận / Từ chối / Điều xe bơm
            ├── SOS Alerts Panel (real-time, badge count)
            │       └── SOS Detail → Assign rescue team
            ├── Pump Truck Fleet Status
            │       └── Each truck: location, status, assigned report
            └── Flood History Analytics
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x`, Google Maps JS API (Web) |
| **GPS** | `geolocator ^10.x` |
| **Directions API** | Google Directions API (lộ trình) |
| **Firebase** | Auth (Anonymous), Firestore, Cloud Functions |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` |
| **Image Picker** | `image_picker ^1.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Anonymous Firebase Auth**: Người dùng chưa đăng nhập vẫn có UID (anonymous) để báo cáo, tránh spam bằng rate limiting: mỗi anonymous UID chỉ tạo 3 reports/giờ.
2. **Crowd Validation Transaction**: Dùng Firestore Transaction khi confirm report để tránh confirmCount bị race condition.
3. **Route Flood Avoidance**: Google Directions API không hỗ trợ avoid custom points, nên cần tự implement: tạo "waypoints dự phòng" lệch khỏi điểm ngập, hoặc dùng GraphHopper open-source.
4. **Report Auto-Expiry**: Cloud Scheduler mỗi 30 phút query `flood_reports where expiresAt < now AND status != resolved` và set `status = expired`.
5. **SOS Real-time**: SOS alerts dùng Firestore `snapshots()` listener trên Web Dashboard để cập nhật ngay không cần polling.
