# BTL01 - AgriTrace Pro
## Hệ thống Truy xuất Nguồn gốc & Nhật ký Đồng ruộng Thông minh

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🌾 AgriTech & Food Chain  
**Nền tảng:** Mobile App (Flutter) + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Nông dân / Chủ nhà vườn (Mobile App)

#### User Story 1: Ghi nhận nhật ký canh tác ngoại tuyến
> *Là một nông dân, tôi muốn ghi lại các hoạt động bón phân/phun thuốc ngay tại rẫy kể cả khi không có sóng mạng, để đảm bảo nhật ký đầy đủ và chính xác.*

**Acceptance Criteria:**
- WHEN nông dân mở app và chọn "Ghi nhật ký", THEN form nhập liệu phải hiển thị đầy đủ ngay cả khi device ở chế độ offline (không có kết nối mạng).
- WHEN nông dân điền thông tin (ngày, loại hoạt động, tên sản phẩm, liều lượng, thửa đất), THEN dữ liệu được lưu ngay lập tức vào SQLite cục bộ với trạng thái `sync_status = pending`.
- WHEN nông dân chụp ảnh bao bì thuốc bảo vệ thực vật, THEN ảnh được lưu vào bộ nhớ thiết bị và đường dẫn ảnh được ghi kèm vào bản ghi nhật ký.
- IF bản ghi đã được tạo offline, THEN ứng dụng hiển thị badge "Chưa đồng bộ" màu cam bên cạnh bản ghi đó.

#### User Story 2: Quản lý thông tin thửa đất
> *Là một chủ nhà vườn, tôi muốn quản lý danh sách các thửa đất/lô vườn của mình, để dễ dàng chọn khi ghi nhật ký và tổng hợp lịch sử canh tác theo từng thửa.*

**Acceptance Criteria:**
- WHEN chủ vườn thêm thửa đất mới, THEN hệ thống yêu cầu nhập: tên thửa, diện tích (m²), loại cây trồng, địa chỉ xã/huyện.
- WHEN chủ vườn xem danh sách thửa đất, THEN mỗi thửa hiển thị tóm tắt: tên, diện tích, cây trồng hiện tại, ngày hoạt động cuối.
- WHEN chủ vườn nhấn vào một thửa đất, THEN xem được toàn bộ lịch sử nhật ký canh tác của thửa đó theo dòng thời gian.

#### User Story 3: Tạo mã QR cho lô hàng xuất kho
> *Là một chủ nhà vườn, tôi muốn tạo mã QR cho từng lô hàng trước khi xuất kho, để người mua có thể truy xuất nguồn gốc.*

**Acceptance Criteria:**
- WHEN chủ vườn tạo lô hàng mới, THEN cần nhập: tên sản phẩm, khối lượng (kg), ngày thu hoạch, thửa đất nguồn gốc.
- WHEN lô hàng được tạo, THEN hệ thống tự động sinh mã QR duy nhất liên kết tới toàn bộ nhật ký canh tác của thửa đất đó trong 90 ngày trước thu hoạch.
- WHEN chủ vườn mở mã QR, THEN có thể chia sẻ/in mã QR dạng PNG hoặc PDF.

#### User Story 4: Đồng bộ tự động khi có mạng
> *Là một nông dân, tôi muốn dữ liệu tự động đồng bộ lên cloud khi thiết bị kết nối mạng, để không phải thao tác thủ công.*

**Acceptance Criteria:**
- WHEN thiết bị kết nối Wi-Fi hoặc 4G, THEN app tự động đẩy tất cả bản ghi có `sync_status = pending` lên Firebase trong vòng 30 giây.
- WHEN đồng bộ thành công, THEN trạng thái bản ghi cập nhật thành `sync_status = synced` và badge "Chưa đồng bộ" biến mất.
- IF đồng bộ thất bại, THEN app retry tối đa 3 lần với backoff 1 phút, sau đó thông báo lỗi cho người dùng.

---

### 1.2 Phân hệ Kỹ sư Khuyến nông / Thanh tra (Web Dashboard)

#### User Story 5: Giám sát nhật ký hàng loạt nông trại
> *Là một kỹ sư khuyến nông, tôi muốn xem nhật ký canh tác của nhiều nông trại trên một dashboard, để phát hiện sớm các bất thường về việc sử dụng hóa chất.*

**Acceptance Criteria:**
- WHEN kỹ sư đăng nhập Web Dashboard, THEN hiển thị danh sách tất cả nông trại trong vùng quản lý với tổng số nhật ký, ngày cập nhật gần nhất.
- WHEN kỹ sư lọc theo khoảng thời gian hoặc loại cây trồng, THEN danh sách cập nhật ngay lập tức không cần reload trang.
- WHEN kỹ sư click vào một nông trại, THEN xem được chi tiết toàn bộ nhật ký canh tác kèm ảnh bao bì.

#### User Story 6: Cấp chứng nhận điện tử VietGAP
> *Là một thanh tra viên, tôi muốn duyệt và cấp chứng nhận điện tử cho lô hàng đạt tiêu chuẩn VietGAP, để tạo bằng chứng pháp lý minh bạch.*

**Acceptance Criteria:**
- WHEN thanh tra viên xem xét hồ sơ lô hàng, THEN phải thấy đầy đủ: nhật ký bón phân/phun thuốc, kết quả kiểm nghiệm dư lượng (nếu có), ảnh thực địa.
- WHEN thanh tra nhấn "Duyệt cấp chứng nhận", THEN hệ thống ghi nhận chữ ký số (tên, mã số cán bộ, timestamp) và cập nhật trạng thái lô hàng thành `certified`.
- WHEN lô hàng được chứng nhận, THEN QR code của lô hàng đó khi quét sẽ hiển thị badge "Đạt VietGAP" màu xanh.

---

### 1.3 Phân hệ Khách hàng / Siêu thị (Mobile/Web)

#### User Story 7: Truy xuất nguồn gốc qua QR
> *Là một người tiêu dùng, tôi muốn quét mã QR trên sản phẩm để xem lịch sử canh tác, để yên tâm về an toàn thực phẩm.*

**Acceptance Criteria:**
- WHEN người dùng quét QR bằng camera điện thoại, THEN trong vòng 2 giây hiển thị trang truy xuất với thông tin: tên sản phẩm, tên nhà vườn, địa chỉ, ngày thu hoạch.
- WHEN người dùng xem chi tiết, THEN thấy dòng thời gian (timeline) các hoạt động canh tác từ gieo hạt đến thu hoạch, bao gồm tên hóa chất sử dụng và số ngày cách ly.
- IF lô hàng có chứng nhận VietGAP, THEN hiển thị badge chứng nhận kèm thông tin thanh tra viên và ngày cấp.
- THEN trang truy xuất không yêu cầu đăng nhập, mọi người dùng đều xem được.

---

## II. YÊU CẦU PHI CHỨC NĂNG (NON-FUNCTIONAL REQUIREMENTS)

| Thuộc tính | Yêu cầu |
|---|---|
| **Hiệu năng** | App mobile khởi động trong ≤ 3 giây; ghi nhật ký offline trong ≤ 1 giây |
| **Offline** | Toàn bộ tính năng ghi nhật ký và xem lịch sử hoạt động ổn định khi không có mạng |
| **Bảo mật** | Firebase Authentication (email/password); Firestore Security Rules phân quyền theo role |
| **Đồng bộ** | Background sync khi app ở chế độ nền (Isolate / WorkManager) |
| **Hỗ trợ thiết bị** | Android 8.0+, iOS 13+; Responsive cho cả phone và tablet |

---

## III. KIẾN TRÚC HỆ THỐNG (SYSTEM ARCHITECTURE)

```
┌─────────────────────────────────────────────────────────────┐
│                    AGRITRACE PRO SYSTEM                      │
├─────────────────┬───────────────────┬───────────────────────┤
│  Mobile App     │   Web Dashboard   │   Backend (Firebase)  │
│  (Flutter)      │   (Flutter Web)   │                       │
│                 │                   │                       │
│ ┌─────────────┐ │ ┌───────────────┐ │ ┌───────────────────┐ │
│ │  UI Layer   │ │ │  Admin UI     │ │ │  Firebase Auth    │ │
│ │  (Screens/  │ │ │  (Charts,     │ │ │  Firestore DB     │ │
│ │   Widgets)  │ │ │   Tables)     │ │ │  Cloud Storage    │ │
│ └──────┬──────┘ │ └──────┬────────┘ │ │  Cloud Functions  │ │
│        │        │        │          │ └───────────────────┘ │
│ ┌──────▼──────┐ │ ┌──────▼────────┐ │                       │
│ │  State Mgmt │ │ │  State Mgmt   │ │  ┌─────────────────┐  │
│ │  (Riverpod) │ │ │  (Riverpod)   │ │  │  FCM Push Notif │  │
│ └──────┬──────┘ │ └──────┬────────┘ │  └─────────────────┘  │
│        │        │        │          │                       │
│ ┌──────▼──────┐ │        │          │                       │
│ │  Repository │◄├────────┘          │                       │
│ │  Layer      │ │                   │                       │
│ └──────┬──────┘ │                   │                       │
│        │        │                   │                       │
│ ┌──────▼──────┐ │                   │                       │
│ │  Local DB   │ │                   │                       │
│ │  (sqflite)  │◄├──── Sync ────────►│                       │
│ └─────────────┘ │                   │                       │
└─────────────────┴───────────────────┴───────────────────────┘
```

### Luồng đồng bộ Offline → Online:
1. Nông dân ghi nhật ký → lưu vào SQLite với `sync_status = pending`
2. `SyncService` lắng nghe thay đổi kết nối mạng (`connectivity_plus`)
3. Khi có mạng: đọc tất cả records `pending` → đẩy lên Firestore theo batch
4. Firestore trigger Cloud Function → generate QR URL cho lô hàng
5. Cập nhật `sync_status = synced` trong SQLite

---

## IV. MÔ HÌNH DỮ LIỆU (DATA MODEL)

### Entity: Farm (Nông trại)
```dart
class Farm {
  final String id;           // UUID
  final String ownerId;      // Firebase Auth UID
  final String name;         // Tên nông trại
  final String address;      // Địa chỉ (xã/huyện/tỉnh)
  final double areaSqm;      // Diện tích (m²)
  final DateTime createdAt;
}
```

### Entity: Plot (Thửa đất)
```dart
class Plot {
  final String id;
  final String farmId;
  final String name;          // Tên thửa (e.g. "Lô A - Sầu riêng")
  final double areaSqm;
  final String cropType;      // Loại cây trồng
  final String season;        // Vụ mùa hiện tại
}
```

### Entity: FarmLog (Nhật ký canh tác)
```dart
class FarmLog {
  final String id;
  final String plotId;
  final DateTime activityDate;
  final String activityType;  // 'fertilize' | 'spray' | 'harvest' | 'irrigate'
  final String productName;   // Tên phân bón/thuốc
  final double quantity;      // Liều lượng
  final String unit;          // kg/lít/gói
  final String? photoPath;    // Đường dẫn ảnh bao bì (nullable)
  final String notes;
  final String syncStatus;    // 'pending' | 'synced' | 'error'
  final DateTime createdAt;
}
```

### Entity: Batch (Lô hàng xuất kho)
```dart
class Batch {
  final String id;
  final String plotId;
  final String productName;
  final double weightKg;
  final DateTime harvestDate;
  final String qrCodeUrl;     // URL trang truy xuất
  final String status;        // 'pending_review' | 'certified' | 'rejected'
  final String? certifiedBy;  // ID thanh tra viên
  final DateTime? certifiedAt;
}
```

### Entity: User (Người dùng)
```dart
class AppUser {
  final String uid;
  final String email;
  final String fullName;
  final String role;          // 'farmer' | 'inspector' | 'consumer'
  final String? farmId;       // chỉ dùng khi role = 'farmer'
  final String? district;     // chỉ dùng khi role = 'inspector'
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App - Farmer Flow:
```
Splash Screen
    └── Login Screen (Firebase Auth)
            └── Home Dashboard
                    ├── [Tab 1] Thửa đất của tôi
                    │       └── Plot Detail → Log History Timeline
                    ├── [Tab 2] Ghi nhật ký
                    │       ├── Chọn thửa đất
                    │       ├── Chọn loại hoạt động
                    │       ├── Nhập thông tin + chụp ảnh
                    │       └── Lưu (offline/online)
                    ├── [Tab 3] Lô hàng & QR
                    │       ├── Danh sách lô hàng
                    │       ├── Tạo lô hàng mới
                    │       └── Xem/Chia sẻ QR
                    └── [Tab 4] Đồng bộ & Cài đặt
                            ├── Trạng thái đồng bộ
                            └── Thông tin tài khoản
```

### Web Dashboard - Inspector Flow:
```
Login Page
    └── Dashboard Overview
            ├── Danh sách Nông trại (Search + Filter)
            │       └── Farm Detail → Log List → Log Detail + Ảnh
            ├── Duyệt Lô hàng
            │       ├── Pending Batches List
            │       └── Batch Review → Approve/Reject + Chữ ký số
            └── Báo cáo thống kê
                    ├── Biểu đồ nhật ký theo tuần
                    └── Tỷ lệ đạt chứng nhận
```

---

## VI. CÔNG NGHỆ SỬ DỤNG (TECH STACK)

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` (AsyncNotifierProvider) |
| **Local Database** | `sqflite ^2.x` + `path_provider` |
| **Cloud Backend** | Firebase (Auth, Firestore, Cloud Storage) |
| **Camera & Image** | `camera ^0.10.x`, `image_picker ^1.x` |
| **QR Code** | `qr_flutter ^4.x` (generate), `mobile_scanner ^3.x` (scan) |
| **Network Monitor** | `connectivity_plus ^5.x` |
| **Background Sync** | `workmanager ^0.5.x` |
| **Navigation** | `go_router ^12.x` |
| **Charts (Web)** | `fl_chart ^0.66.x` |
| **Push Notification** | `firebase_messaging ^14.x` (FCM) |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG CẦN TRÌNH BÀY

1. **Offline-first pattern**: Repository layer quyết định đọc từ SQLite hay Firestore; write luôn vào SQLite trước.
2. **Conflict resolution**: Nếu cùng record được sửa offline trên nhiều thiết bị, dùng `last-write-wins` với timestamp server.
3. **QR Security**: QR URL là JWT signed URL có TTL 2 năm, không thể giả mạo mà không có private key server.
4. **Image compression**: Nén ảnh trước khi lưu SQLite (≤ 500KB/ảnh) để tránh đầy bộ nhớ.
5. **Firestore Security Rules**: 
   - Farmer chỉ đọc/ghi farm và logs của mình.
   - Inspector chỉ đọc logs và write certificates trong district của mình.
   - Consumer chỉ đọc public batch info (no auth required cho truy xuất QR).
