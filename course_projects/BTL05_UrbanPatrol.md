# BTL05 - UrbanPatrol
## Thanh tra & Phản ánh Sự cố Hạ tầng Đô thị Thời gian thực

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏙️ Urban & EnviroTech  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Người dân / Công nhân Bảo trì (Mobile App)

#### User Story 1: Báo cáo sự cố hạ tầng với ảnh chống giả mạo
> *Là một người dân, tôi muốn chụp ảnh sự cố và gửi báo cáo ngay tại hiện trường, để không phải tìm kiếm số điện thoại hay đường link phức tạp.*

**Acceptance Criteria:**
- WHEN người dùng nhấn "Báo cáo sự cố", THEN camera mở ngay lập tức (không cho chọn ảnh từ Gallery).
- WHEN ảnh được chụp, THEN hệ thống tự động nhúng metadata: tọa độ GPS (lat/lng độ chính xác cao), thời gian chụp (timestamp milliseconds), tên thiết bị — không thể chỉnh sửa.
- WHEN người dùng điền form, THEN chọn loại sự cố: Hố ga / Đèn đường / Cây đổ / Ngập nước / Khác; thêm mô tả ngắn.
- WHEN nhấn gửi, THEN sự cố được tạo trên Firestore và người dùng nhận mã theo dõi.
- THEN sự cố hiển thị trên bản đồ ngay lập tức (public map không cần đăng nhập để xem).

#### User Story 2: Theo dõi tiến độ sự cố đã báo cáo
> *Là người đã báo cáo sự cố, tôi muốn biết sự cố của tôi đang ở trạng thái nào, để yên tâm rằng đã được tiếp nhận.*

**Acceptance Criteria:**
- WHEN người dùng mở "Sự cố của tôi", THEN thấy danh sách tất cả sự cố đã báo cáo với badge trạng thái màu sắc: Xám (Tiếp nhận) / Vàng (Phân công) / Xanh dương (Đang thi công) / Xanh lá (Hoàn tất).
- WHEN trạng thái sự cố thay đổi, THEN người dùng nhận Push Notification thông báo.

#### User Story 3: Công nhân ghi nhận hoàn thành thi công
> *Là một công nhân bảo trì, tôi muốn ghi nhận đã sửa xong sự cố với ảnh minh chứng, để đóng ticket và nhận xác nhận từ trung tâm.*

**Acceptance Criteria:**
- WHEN công nhân nhấn "Hoàn thành sửa chữa", THEN bắt buộc chụp ảnh "sau khi sửa" bằng camera (không cho chọn từ Gallery).
- WHEN ảnh được chụp, THEN tự động gắn GPS watermark tương tự lúc báo cáo.
- WHEN nhấn xác nhận, THEN sự cố chuyển sang trạng thái "Chờ kiểm tra" và trung tâm nhận FCM.

---

### 1.2 Phân hệ Trung tâm Đô thị Thông minh (Web Dashboard)

#### User Story 4: Tổng quan sự cố trên bản đồ
> *Là cán bộ trung tâm đô thị, tôi muốn xem tổng thể tất cả sự cố đang mở trên bản đồ thành phố, để phân công xử lý hiệu quả.*

**Acceptance Criteria:**
- WHEN cán bộ mở Web, THEN bản đồ hiển thị pins màu theo trạng thái sự cố; có thể lọc theo: loại sự cố, quận/huyện, trạng thái, khoảng thời gian.
- WHEN cán bộ click vào pin, THEN popup hiển thị: ảnh, loại sự cố, địa chỉ, người báo cáo (ẩn danh tùy chọn), thời gian, nút "Phân công".

#### User Story 5: Phân công và quản lý Workflow
> *Là cán bộ trung tâm, tôi muốn phân công sự cố cho đội bảo trì và theo dõi tiến độ xử lý, để đảm bảo không sự cố nào bị bỏ sót.*

**Acceptance Criteria:**
- WHEN cán bộ nhấn "Phân công", THEN dropdown chọn được đội/công nhân từ danh sách.
- WHEN phân công xong, THEN công nhân nhận FCM với thông tin sự cố và vị trí trên bản đồ.
- WHEN trung tâm xem danh sách sự cố, THEN cột "SLA" hiển thị bộ đếm ngược thời gian còn lại để xử lý theo loại sự cố.

#### User Story 6: Cảnh báo SLA quá hạn
> *Là cán bộ trung tâm, tôi muốn nhận cảnh báo khi sự cố sắp hoặc đã quá hạn SLA, để ưu tiên điều phối ngay.*

**Acceptance Criteria:**
- WHEN sự cố còn ≤ 1 giờ trước khi hết SLA, THEN banner vàng xuất hiện trên Web Dashboard cho cán bộ đang trực.
- WHEN sự cố đã quá SLA, THEN row trong bảng đổi màu đỏ và FCM gửi tới supervisor.
- THEN SLA theo loại sự cố: Hố ga mất nắp = 6h, Đèn đường hỏng = 24h, Cây đổ = 4h.

#### User Story 7: Kiểm tra và đóng sự cố
> *Là cán bộ trung tâm, tôi muốn xem xét ảnh hoàn thành từ công nhân và đóng sự cố, để xác nhận công việc đã thực sự hoàn tất.*

**Acceptance Criteria:**
- WHEN công nhân gửi ảnh hoàn thành, THEN sự cố vào hàng "Chờ kiểm tra" trong Web Admin.
- WHEN cán bộ xem ảnh trước/sau side-by-side, THEN có thể bấm "Duyệt hoàn tất" hoặc "Yêu cầu làm lại" kèm ghi chú.
- WHEN duyệt hoàn tất, THEN người dân nhận FCM thông báo "Sự cố của bạn đã được xử lý xong".

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Report Submission** | Gửi báo cáo trong ≤ 3 giây khi có mạng |
| **GPS Accuracy** | GPS lock trong vòng ≤ 10 giây, độ chính xác ≤ 5m |
| **Tamper Proof** | Ảnh không thể bị chỉnh sửa sau khi gửi (hash verification) |
| **Map Performance** | Bản đồ Web load ≤ 3 giây kể cả khi có 500 pins |
| **Notification** | FCM gửi trong ≤ 30 giây |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌─────────────────────────────────────────────────────────────┐
│                    URBANPATROL SYSTEM                         │
├─────────────────┬────────────────────┬──────────────────────┤
│  Mobile App     │   Web Dashboard    │   Firebase Backend   │
│  (Người dân/    │   (Trung tâm ĐT)  │                      │
│   Công nhân)    │                    │  Firestore           │
│                 │   Google Maps      │  Cloud Storage       │
│  Camera         │   (Flutter Web)    │  Firebase Auth       │
│  GPS (forced)   │   Data Tables      │  Cloud Functions:    │
│  FCM receiver   │   Charts           │  - SLA countdown     │
│  Offline queue  │   Filter panels    │  - FCM dispatch      │
│                 │   Before/After img │  - Image hash        │
└─────────────────┴────────────────────┴──────────────────────┘

Incident Lifecycle:
REPORTED → ASSIGNED → IN_PROGRESS → PENDING_REVIEW → CLOSED
    ↓           ↓           ↓              ↓              ↓
  FCM(city)  FCM(worker)  SLA timer   FCM(supervisor)  FCM(citizen)

SLA Cloud Function:
- Scheduled every 5 minutes
- Checks incidents where (now - assignedAt) > slaLimit
- Sends FCM alert to supervisor if exceeded
- Marks incident.isSlaBreached = true
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Incident (Sự cố)
```dart
class Incident {
  final String id;
  final String reporterId;        // UID người báo cáo (có thể anonymous)
  final String incidentType;      // 'manhole' | 'streetlight' | 'fallen_tree' | 'flood' | 'other'
  final String description;
  final String photoUrl;          // Cloud Storage URL ảnh báo cáo
  final String photoHash;         // SHA-256 hash để chống chỉnh sửa
  final double lat;
  final double lng;
  final String address;           // Reverse geocode
  final String district;
  final String status;            // 'reported' | 'assigned' | 'in_progress' | 'pending_review' | 'closed'
  final String? assignedWorkerId;
  final String? completionPhotoUrl;
  final bool isSlaBreached;
  final DateTime reportedAt;
  final DateTime? assignedAt;
  final DateTime? completedAt;
  final DateTime slaDeadline;     // reportedAt + slaHours theo type
}
```

### Entity: Worker (Công nhân bảo trì)
```dart
class Worker {
  final String uid;
  final String fullName;
  final String teamName;
  final String district;
  final String phone;
  final bool isAvailable;
  final int activeIncidentCount;
}
```

### Entity: SlaConfig (Cấu hình SLA)
```dart
class SlaConfig {
  final String incidentType;
  final int slaHours;        // Số giờ xử lý tối đa
  final String description;
}
// Default: manhole=6h, streetlight=24h, fallen_tree=4h, flood=2h
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App - Citizen Flow:
```
Splash (no login required for reporting)
    └── Home
            ├── Bản đồ sự cố công khai (cluster pins)
            ├── [FAB] Báo cáo sự cố
            │       ├── Camera bắt buộc mở
            │       ├── GPS auto-capture
            │       ├── Form: loại sự cố, mô tả
            │       └── Gửi → Nhận mã theo dõi
            └── [Nếu đăng nhập] Sự cố của tôi
                    └── Timeline trạng thái

Mobile App - Worker Flow:
Login (Worker account)
    └── Worker Dashboard
            ├── Sự cố được phân công cho tôi
            │       └── Chi tiết → Bản đồ chỉ đường
            └── Hoàn thành sự cố
                    ├── Camera bắt buộc
                    └── Submit → Chờ duyệt
```

### Web Dashboard - Admin Flow:
```
Login
    └── Dashboard
            ├── KPI Cards: Tổng mở / Quá hạn SLA / Hoàn thành hôm nay
            ├── Bản đồ sự cố (Google Maps với layer filter)
            ├── Bảng sự cố (sortable, filterable)
            │       └── Chi tiết sự cố
            │               ├── Ảnh báo cáo
            │               ├── Timeline lịch sử
            │               ├── Phân công công nhân
            │               └── Duyệt/Yêu cầu làm lại (khi có ảnh hoàn thành)
            └── Báo cáo thống kê (biểu đồ theo tuần/tháng)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Camera** | `camera ^0.10.x` (forced camera, no gallery) |
| **GPS** | `geolocator ^10.x` (high accuracy) |
| **Maps** | `google_maps_flutter ^2.x` (Mobile), Google Maps JS API (Web) |
| **Image Hashing** | `crypto ^3.x` (SHA-256) |
| **Clustering** | `google_maps_cluster_manager ^3.x` |
| **Firebase** | Auth, Firestore, Cloud Storage, Functions |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Tamper-Proof Photo**: Tính SHA-256 hash của bytes ảnh gốc trước khi upload, lưu hash vào Firestore. Cloud Function khi cần có thể verify lại.
2. **Forced Camera**: Dùng `CameraController` trực tiếp thay vì `ImagePicker.pickImage()` để buộc người dùng chụp live, không chọn từ thư viện.
3. **SLA Cloud Function**: Cloud Scheduler chạy mỗi 5 phút, query incidents `status in ['assigned', 'in_progress'] AND slaDeadline < now()` → cập nhật và gửi FCM.
4. **Map Clustering**: Khi có nhiều pins trùng vùng địa lý, gộp thành cluster hiển thị số lượng để tránh overload bản đồ.
5. **Anonymous Reporting**: Cho phép báo cáo không cần đăng nhập (dùng Firebase Anonymous Auth), chỉ yêu cầu login để theo dõi sự cố của mình.
