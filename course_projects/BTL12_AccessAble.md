# BTL12 - AccessAble
## Bản đồ Hỗ trợ Tiếp cận & Tiện ích cho Người khuyết tật

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏥 HealthTech & Social  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Người khuyết tật / Tình nguyện viên (Mobile App)

#### User Story 1: Tìm công trình tiếp cận được trên bản đồ
> *Là người đi xe lăn, tôi muốn xem bản đồ các công trình công cộng gần tôi với đánh giá tiếp cận, để lên kế hoạch hành trình mà không gặp bất ngờ.*

**Acceptance Criteria:**
- WHEN người dùng mở app, THEN bản đồ hiển thị markers màu sắc theo điểm tiếp cận: xanh (≥4 sao), vàng (2-3 sao), đỏ (≤1 sao).
- WHEN tap vào công trình, THEN xem: tên, địa chỉ, điểm số, ảnh minh chứng, loại tiện ích (đường dốc, thang máy, toilet, bãi đỗ xe).
- WHEN tìm kiếm, THEN lọc được theo: loại công trình (bệnh viện/trường/ngân hàng), tiện ích cụ thể (có đường dốc / có thang máy).

#### User Story 2: Đánh giá mức độ tiếp cận công trình
> *Là tình nguyện viên, tôi muốn chấm điểm tiếp cận của một công trình và chụp ảnh minh chứng, để giúp cộng đồng người khuyết tật có thông tin chính xác.*

**Acceptance Criteria:**
- WHEN tình nguyện viên tạo đánh giá mới, THEN:
  - Chụp ảnh minh chứng trực tiếp (GPS watermark bắt buộc)
  - Đánh giá từng tiêu chí: Đường vào (có dốc/thang?), Cửa vào (rộng ≥ 90cm?), Thang máy (nếu nhiều tầng), Toilet (phòng riêng?), Biển hiệu (Braille/chữ lớn?).
  - Mỗi tiêu chí: Yes / No / Partial.
- WHEN lưu đánh giá, THEN điểm tổng (1-5 sao) tự động tính từ số tiêu chí đạt.

#### User Story 3: Giao diện hỗ trợ người khiếm thị
> *Là người khiếm thị, tôi muốn dùng app với tính năng đọc màn hình để nghe thông tin công trình, để không cần nhờ người khác xem hộ.*

**Acceptance Criteria:**
- WHEN người dùng bật TalkBack (Android) hoặc VoiceOver (iOS), THEN tất cả element trên app có `semanticsLabel` mô tả rõ ràng bằng tiếng Việt.
- WHEN người dùng nghe danh sách công trình, THEN mỗi item đọc: "[Tên công trình], [Loại], [Điểm X sao], cách [Y] mét".
- THEN contrast ratio của text với background ≥ 7:1 (WCAG AAA).

---

### 1.2 Phân hệ Ban quản lý Công trình / Sở Xây dựng (Web Dashboard)

#### User Story 4: Xem bản đồ nhiệt công trình chưa đạt chuẩn
> *Là cán bộ Sở Xây dựng, tôi muốn xem bản đồ nhiệt các công trình có điểm tiếp cận thấp theo quận/huyện, để ưu tiên công trình cần cải tạo.*

**Acceptance Criteria:**
- WHEN cán bộ mở Web, THEN bản đồ nhiệt hiển thị mật độ công trình thấp điểm (≤2 sao) theo khu vực.
- WHEN cán bộ lọc theo loại công trình (trường học, bệnh viện), THEN bản đồ cập nhật.

#### User Story 5: Quản lý và duyệt đánh giá cộng đồng
> *Là quản trị viên hệ thống, tôi muốn kiểm duyệt các đánh giá từ tình nguyện viên trước khi hiển thị công khai, để ngăn thông tin sai lệch.*

**Acceptance Criteria:**
- WHEN đánh giá mới được gửi, THEN hiển thị trong hàng chờ duyệt với: ảnh, điểm số, tiêu chí đánh giá, tọa độ.
- WHEN admin duyệt, THEN đánh giá xuất hiện trên bản đồ cộng đồng.
- WHEN admin từ chối, THEN tình nguyện viên nhận FCM lý do từ chối.

#### User Story 6: Xuất báo cáo công trình cần cải tạo
> *Là cán bộ Sở, tôi muốn xuất danh sách công trình có điểm thấp kèm ảnh minh chứng thành file Excel/PDF, để trình lên Hội đồng phê duyệt cải tạo ngân sách.*

**Acceptance Criteria:**
- WHEN cán bộ chọn "Xuất báo cáo", THEN chọn được: quận/huyện, loại công trình, ngưỡng điểm (≤X sao).
- WHEN xuất, THEN file Excel/PDF bao gồm: tên công trình, địa chỉ, điểm, số đánh giá, ảnh thumbnail, danh sách tiêu chí chưa đạt.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Accessibility** | WCAG 2.1 AA compliance; hỗ trợ TalkBack + VoiceOver |
| **Contrast** | Text contrast ratio ≥ 4.5:1 (AA); ưu tiên 7:1 (AAA) |
| **Font Size** | Hỗ trợ Dynamic Text Scaling lên đến 200% |
| **Map Load** | Load 500 markers trên bản đồ trong ≤ 3 giây |
| **Review Moderation** | Admin duyệt đánh giá trong vòng 24 giờ làm việc |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    ACCESSABLE SYSTEM                          │
├───────────────────────┬──────────────────────────────────────┤
│  Mobile App           │  Web Dashboard + Firebase            │
│  (Người KT/TNV)       │                                       │
│                       │  Firestore:                          │
│  Map View             │  - facilities (công trình)           │
│  (Google Maps)        │  - reviews (đánh giá)                │
│  Accessibility        │  - review_queue (chờ duyệt)          │
│  Layer (TTS/high      │                                       │
│  contrast)            │  Cloud Storage:                      │
│                       │  - review photos                     │
│  Review Form          │                                       │
│  (Camera + GPS)       │  Web: Maps + Heatmap                 │
│  Rating Widget        │  + Admin Review Panel                │
└───────────────────────┴──────────────────────────────────────┘
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Facility (Công trình công cộng)
```dart
class Facility {
  final String id;
  final String name;
  final String type;              // 'hospital' | 'school' | 'bank' | 'government' | 'other'
  final String address;
  final double lat;
  final double lng;
  final double averageRating;     // Trung bình điểm từ các đánh giá được duyệt
  final int reviewCount;
  final DateTime lastReviewAt;
}
```

### Entity: AccessibilityReview (Đánh giá tiếp cận)
```dart
class AccessibilityReview {
  final String id;
  final String facilityId;
  final String reviewerId;
  final Map<String, AccessScore> criteria; // key = tiêu chí
  final double totalScore;         // 1-5 sao, tính từ criteria
  final List<String> photoUrls;
  final String notes;
  final String status;             // 'pending' | 'approved' | 'rejected'
  final String? rejectionReason;
  final DateTime submittedAt;
  final DateTime? reviewedAt;
}

enum AccessScore { yes, partial, no }
// Mapping: yes=1.0, partial=0.5, no=0.0
// Score = (sum of scores / count of criteria) * 5
```

### Tiêu chí đánh giá chuẩn:
```
- entrance_ramp: Đường dốc lên vào cửa
- door_width: Cửa rộng ≥ 90cm
- elevator: Thang máy (nếu nhiều tầng)
- accessible_toilet: Nhà vệ sinh chuyên dụng
- parking: Bãi đỗ xe cho người khuyết tật
- braille_signage: Biển hiệu Braille/chữ nổi
- staff_assistance: Nhân viên hỗ trợ
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Splash → [Chọn chế độ: Bình thường / Tương phản cao / TTS]
    └── Home Map
            ├── Filter bar: loại CT, tiện ích, điểm sao
            ├── Facility markers (color-coded)
            │       └── Tap → Facility Card
            │               ├── Ảnh, Điểm, Địa chỉ
            │               ├── Danh sách tiêu chí (tick/cross)
            │               ├── Gallery ảnh đánh giá
            │               └── [Nút] Thêm đánh giá của tôi
            └── [FAB] Thêm công trình mới
                    └── Form: tên, loại, địa chỉ (GPS auto)
                            └── Submit → Pending approval

Review Form:
    ├── Bước 1: Chụp ảnh tổng quan (bắt buộc GPS)
    ├── Bước 2: Đánh giá từng tiêu chí (Yes/Partial/No)
    ├── Bước 3: Tổng hợp điểm + Ghi chú
    └── Submit
```

### Web Dashboard:
```
Login
    └── Admin Dashboard
            ├── Bản đồ nhiệt (điểm thấp theo khu vực)
            ├── Hàng chờ duyệt đánh giá
            │       └── Chi tiết: ảnh, tiêu chí, vị trí GPS
            │               └── Duyệt / Từ chối + lý do
            ├── Quản lý công trình (CRUD)
            └── Xuất báo cáo (Filter + Export Excel/PDF)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x` |
| **GPS** | `geolocator ^10.x` |
| **Camera** | `camera ^0.10.x` (GPS watermark) |
| **Accessibility** | `Semantics` widget, `ExcludeSemantics`, `flutter_tts ^3.x` |
| **Firebase** | Auth, Firestore, Cloud Storage |
| **Charts** | `fl_chart ^0.66.x` |
| **Export** | `excel ^4.x`, `pdf ^3.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Accessibility-First Design**: Bọc tất cả custom widgets bằng `Semantics(label: '...', child: ...)`. Test với TalkBack bật trước khi submit.
2. **High Contrast Theme**: Tạo `AppTheme.highContrast` sử dụng `Colors.black` background + `Colors.white` text, toggle được từ Settings.
3. **Review Score Calculation**: `score = (sum(criteria.values.map(v => v == yes ? 1.0 : v == partial ? 0.5 : 0.0)) / criteria.length) * 5`. Round đến 0.5 nearest.
4. **GPS Watermark on Photos**: Overlay Canvas trên ảnh, vẽ transparent box chứa coordinates + timestamp trước khi upload.
5. **Heatmap for Low Scores**: Chỉ đưa facilities với `averageRating <= 2.0` vào heatmap layer để highlight vùng cần cải thiện.
