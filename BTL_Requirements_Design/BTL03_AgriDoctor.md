# BTL03 - AgriDoctor
## Cảnh báo Sớm & Chẩn đoán Bệnh hại Cây trồng Tuyến cơ sở

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🌾 AgriTech & Food Chain  
**Nền tảng:** Mobile App (Flutter) + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Nông dân (Mobile App)

#### User Story 1: Chụp ảnh và gửi ca bệnh
> *Là một nông dân, tôi muốn chụp ảnh lá/thân cây bị bệnh và gửi lên hệ thống, để nhận tư vấn từ chuyên gia nhanh nhất có thể.*

**Acceptance Criteria:**
- WHEN nông dân nhấn "Báo cáo ca bệnh", THEN app mở camera và hướng dẫn chụp đủ 3 góc: toàn cây, lá bệnh gần, gốc cây.
- WHEN ảnh được chụp, THEN app chạy phân tích sơ bộ bằng ML Kit on-device để gợi ý tên bệnh có thể.
- WHEN nông dân xác nhận gửi, THEN ca bệnh được tạo với: ảnh, tọa độ GPS, loại cây trồng, mô tả triệu chứng, timestamp và đẩy lên Firestore.
- THEN nông dân nhận FCM notification khi chuyên gia đã xem xét và phản hồi.

#### User Story 2: Theo dõi lịch phun thuốc
> *Là một nông dân, tôi muốn nhận lịch nhắc phun thuốc theo đơn kê của chuyên gia, để không quên và đảm bảo đúng thời điểm cách ly trước thu hoạch.*

**Acceptance Criteria:**
- WHEN chuyên gia kê đơn, THEN app nông dân tự động tạo lịch nhắc với: tên thuốc, liều lượng, ngày phun, thời gian cách ly.
- WHEN đến ngày phun, THEN Push Notification nhắc nhở vào lúc 6:00 sáng.
- WHEN nông dân đã phun xong, THEN bấm "Đã hoàn thành" để ghi nhận và tính ngày cách ly bắt đầu.
- WHEN đến ngày hết cách ly, THEN Push Notification thông báo "Có thể thu hoạch an toàn".

#### User Story 3: Xem lịch sử ca bệnh và đơn thuốc
> *Là một nông dân, tôi muốn xem lại lịch sử các ca bệnh đã được tư vấn, để tham khảo và phòng ngừa trong vụ sau.*

**Acceptance Criteria:**
- WHEN nông dân mở "Lịch sử ca bệnh", THEN hiển thị danh sách ca bệnh theo thứ tự thời gian với trạng thái: Chờ tư vấn / Đã kê đơn / Đã xử lý.
- WHEN nông dân nhấn vào ca bệnh, THEN xem được: ảnh gốc, chẩn đoán của chuyên gia, đơn thuốc, ghi chú theo dõi.

---

### 1.2 Phân hệ Chuyên gia / Bác sĩ Cây trồng (Web Dashboard)

#### User Story 4: Nhận và xử lý ca bệnh
> *Là một chuyên gia bảo vệ thực vật, tôi muốn xem xét ảnh ca bệnh và kê đơn tư vấn từ xa, để hỗ trợ nhiều nông dân cùng lúc không cần đến tận nơi.*

**Acceptance Criteria:**
- WHEN chuyên gia đăng nhập Web, THEN thấy danh sách ca bệnh đang chờ xử lý, sắp xếp theo mức độ khẩn cấp và thời gian gửi.
- WHEN chuyên gia xem ca bệnh, THEN có thể zoom ảnh, xem gợi ý ML sơ bộ, tra cứu cơ sở dữ liệu bệnh tích hợp.
- WHEN chuyên gia kê đơn, THEN điền: tên bệnh xác định, loại thuốc đề nghị, liều lượng, lịch phun (số ngày), thời gian cách ly trước thu hoạch.
- WHEN đơn được lưu, THEN nông dân nhận FCM ngay lập tức.

#### User Story 5: Giao ca cho chuyên gia khác
> *Là một chuyên gia, tôi muốn giao ca bệnh phức tạp cho chuyên gia cấp cao hơn, để đảm bảo nông dân nhận được tư vấn chính xác nhất.*

**Acceptance Criteria:**
- WHEN chuyên gia chọn "Chuyển ca", THEN chọn được từ danh sách chuyên gia khác có online trên hệ thống.
- WHEN ca được chuyển, THEN chuyên gia nhận ca nhận FCM thông báo ngay lập tức.

---

### 1.3 Phân hệ Trạm Bảo vệ Thực vật (Web)

#### User Story 6: Xem bản đồ nhiệt dịch bệnh
> *Là cán bộ trạm bảo vệ thực vật, tôi muốn xem bản đồ nhiệt các ổ dịch theo vùng địa lý, để ra cảnh báo và điều phối kịp thời.*

**Acceptance Criteria:**
- WHEN cán bộ mở Web, THEN hiển thị bản đồ nhiệt (heatmap) với các điểm ca bệnh được báo cáo trong 30 ngày gần nhất.
- WHEN cán bộ chọn lọc theo loại bệnh hoặc loại cây, THEN bản đồ cập nhật hiển thị chỉ các ổ dịch liên quan.
- WHEN cán bộ click vào một điểm nóng, THEN xem được danh sách ca bệnh tại vùng đó (ẩn tên nông dân vì bảo mật, chỉ hiện xã/thôn).

#### User Story 7: Phát cảnh báo diện rộng
> *Là cán bộ trạm bảo vệ thực vật, tôi muốn phát thông báo cảnh báo dịch bệnh tới tất cả nông dân trong vùng, để ngăn chặn lây lan.*

**Acceptance Criteria:**
- WHEN cán bộ tạo cảnh báo, THEN chọn được: vùng địa lý (tỉnh/huyện/xã), loại cây, loại dịch bệnh, nội dung cảnh báo.
- WHEN cảnh báo được gửi, THEN tất cả nông dân trong vùng nhận FCM Push Notification khẩn.
- THEN cảnh báo hiển thị banner đỏ trên màn hình chính app mobile của nông dân trong 7 ngày.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **ML Response** | Phân tích ảnh on-device trong ≤ 3 giây |
| **Image Quality** | Ảnh tối thiểu 1MP, tối đa 5MB/ảnh |
| **Notification Delivery** | FCM gửi đến trong ≤ 30 giây sau khi trigger |
| **Availability** | Web Dashboard available 99% thời gian |
| **Privacy** | Tọa độ GPS của nông dân chỉ hiện cho chuyên gia trong district, ẩn với public |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌─────────────────────────────────────────────────────────────┐
│                      AGRIDOCTOR SYSTEM                       │
├───────────────┬─────────────────┬──────────────────────────┤
│  Mobile App   │  Web Dashboard  │  Backend (Firebase)       │
│  (Nông dân)   │  (Chuyên gia +  │                          │
│               │   Trạm BVTV)    │  Firestore               │
│  Camera       │                 │  Cloud Storage (ảnh)     │
│  ML Kit       │  Image Viewer   │  FCM                     │
│  (on-device)  │  (zoom/annotate)│  Firebase Auth           │
│               │                 │                          │
│  Geo tagging  │  Heatmap        │  Cloud Functions:        │
│  (geolocator) │  (Google Maps)  │  - Resize images         │
│               │                 │  - Send FCM              │
│  SQLite       │  Charts         │  - ML API call (optional)│
│  (cases cache)│  (statistics)   │                          │
└───────────────┴─────────────────┴──────────────────────────┘

Case Flow:
Nông dân chụp ảnh → ML Kit on-device (sơ bộ) → Upload Firestore
→ Chuyên gia nhận FCM → Xem case Web → Kê đơn → Nông dân nhận FCM
→ Lịch phun thuốc tự tạo → Nhắc nhở theo ngày

Heatmap Flow:
Cases Firestore → Aggregate by geo (Cloud Function hourly)
→ HeatmapData collection → Web Dashboard reads → Google Maps Heatmap Layer
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: DiseaseCase (Ca bệnh)
```dart
class DiseaseCase {
  final String id;
  final String farmerId;
  final String cropType;         // Loại cây: 'rice' | 'durian' | 'coffee'
  final List<String> imageUrls;  // URLs ảnh Cloud Storage
  final double lat;
  final double lng;
  final String province;
  final String district;
  final String symptoms;         // Mô tả triệu chứng
  final String? mlSuggestion;    // Gợi ý ML sơ bộ (nullable)
  final String status;           // 'pending' | 'in_review' | 'prescribed' | 'closed'
  final String? assignedExpertId;
  final DateTime createdAt;
}
```

### Entity: Prescription (Đơn thuốc)
```dart
class Prescription {
  final String id;
  final String caseId;
  final String expertId;
  final String diseaseName;       // Tên bệnh xác định
  final List<TreatmentItem> treatments;
  final String notes;
  final DateTime issuedAt;
}

class TreatmentItem {
  final String pesticide;        // Tên thuốc
  final String dosage;           // Liều lượng
  final List<DateTime> spraySchedule; // Lịch phun
  final int withdrawalDays;      // Ngày cách ly
}
```

### Entity: SprayReminder (Lịch nhắc)
```dart
class SprayReminder {
  final String id;
  final String prescriptionId;
  final String farmerId;
  final String pesticide;
  final DateTime scheduledDate;
  final bool isCompleted;
  final DateTime? completedAt;
  final DateTime safeHarvestDate; // = scheduledDate + withdrawalDays
}
```

### Entity: Expert (Chuyên gia)
```dart
class Expert {
  final String uid;
  final String fullName;
  final String specialization;  // Cây trồng chuyên môn
  final String district;
  final bool isOnline;
  final int pendingCaseCount;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App - Farmer Flow:
```
Login
    └── Home Dashboard
            ├── Banner cảnh báo dịch (nếu có)
            ├── [Nút] Báo cáo ca bệnh
            │       ├── Camera (3 góc chụp)
            │       ├── ML suggestion card
            │       ├── Form: loại cây, mô tả triệu chứng
            │       └── Submit → Upload ảnh → Tạo case
            ├── Ca bệnh của tôi
            │       └── Case Detail
            │               ├── Ảnh gốc
            │               ├── Kết quả chẩn đoán
            │               └── Đơn thuốc + lịch phun
            └── Lịch nhắc phun thuốc
                    └── Calendar View → Mark complete
```

### Web Dashboard - Expert Flow:
```
Login
    └── Expert Dashboard
            ├── Queue ca bệnh chờ tư vấn (sorted by urgency)
            │       └── Case Detail
            │               ├── Ảnh (zoom, compare side-by-side)
            │               ├── ML suggestion
            │               ├── Thông tin nông dân + tọa độ
            │               └── Form kê đơn → Submit
            ├── Ca bệnh đang xử lý
            └── Thống kê ca bệnh trong tháng

Web - BVTV Flow:
Login
    └── BVTV Dashboard
            ├── Bản đồ nhiệt dịch bệnh (Google Maps + Heatmap)
            │       └── Filter: loại bệnh, thời gian, loại cây
            ├── Tạo cảnh báo diện rộng
            └── Báo cáo thống kê tháng/quý
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Camera** | `camera ^0.10.x`, `image_picker ^1.x` |
| **ML On-Device** | `google_mlkit_image_labeling ^0.10.x` |
| **GPS** | `geolocator ^10.x` |
| **Maps & Heatmap** | `google_maps_flutter ^2.x` + Maps JS API (Web) |
| **Cloud** | Firebase Auth, Firestore, Cloud Storage |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Image Viewer** | `photo_view ^0.14.x` (zoom/pan) |
| **Charts** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **ML Kit Image Labeling**: Dùng `ImageLabeler` với custom model bệnh cây trồng (hoặc Google AutoML model) để gợi ý sơ bộ ngay trên thiết bị không cần server.
2. **Heatmap Data Aggregation**: Cloud Function chạy hourly aggregate cases theo grid 1km², tạo `heatmap_points` collection để Web Dashboard đọc hiệu quả.
3. **Expert Routing**: Khi case được tạo, Cloud Function tự động assign cho chuyên gia ít case nhất trong district và có `specialization` phù hợp với loại cây.
4. **Image Privacy**: Ảnh lưu Cloud Storage với path `cases/{caseId}/{farmerId}/` và Firestore Security Rules chỉ cho phép owner farmer + assigned expert + BVTV admin đọc.
5. **FCM Topic-Based Alerts**: BVTV gửi cảnh báo diện rộng qua FCM topic `district_{districtCode}_{cropType}` để target đúng nhóm nông dân.
