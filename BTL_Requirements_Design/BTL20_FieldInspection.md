# BTL20 - FieldInspection
## Giám định Hiện trường & Thẩm định Bồi thường Bảo hiểm Tức thì

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🚚 Logistics & Legal  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Khách hàng / Giám định viên (Mobile App)

#### User Story 1: Chụp ảnh hư hỏng theo khung hướng dẫn
> *Là giám định viên bảo hiểm tại hiện trường, tôi muốn chụp đủ 8 góc xe hư hỏng theo khung viền hướng dẫn trên app, để hồ sơ đầy đủ tiêu chuẩn ngay tại chỗ.*

**Acceptance Criteria:**
- WHEN giám định viên mở "Bắt đầu giám định", THEN hướng dẫn chụp 8 góc hiện ra lần lượt: Mặt trước / Mặt sau / Bên trái / Bên phải / Góc trước trái / Góc trước phải / Góc sau trái / Góc sau phải.
- WHEN chụp từng góc, THEN overlay khung viền màu xanh hiển thị trên camera để căn chỉnh; sau khi chụp xong hiện preview.
- WHEN ảnh được chụp, THEN tự động nhúng: tọa độ GPS, timestamp, tên giám định viên — không thể chỉnh sửa.
- IF giám định viên cố dùng ảnh từ Gallery, THEN app không cho phép (camera only).
- WHEN đủ 8 ảnh, THEN "Hoàn thành chụp ảnh" mở khóa.

#### User Story 2: Điền checklist và tạo báo giá sơ bộ tại hiện trường
> *Là giám định viên, tôi muốn tick vào danh sách phụ tùng/bộ phận xe bị hư hỏng và app tự tính báo giá bồi thường sơ bộ, để khách hàng biết sơ bộ ngay tại chỗ.*

**Acceptance Criteria:**
- WHEN mở checklist hư hỏng, THEN danh sách phụ tùng xe ô tô tiêu chuẩn hiển thị (Đèn trước / Cản trước / Nắp capô / Cửa trái / Cửa phải / Kính / Vành bánh...).
- WHEN tick vào phụ tùng, THEN mức độ hư hỏng cần chọn: Xước nhẹ / Móp / Vỡ / Hỏng hoàn toàn.
- WHEN chọn xong, THEN báo giá bồi thường sơ bộ tự động tính dựa trên giá phụ tùng trong database nội bộ + mức độ.
- WHEN tổng báo giá hiển thị, THEN phân tách: Phụ tùng, Công sửa chữa (tính %), Thuế.

#### User Story 3: Khách hàng xác nhận tại hiện trường
> *Là khách hàng, tôi muốn xác nhận thông tin giám định bằng chữ ký điện tử ngay tại hiện trường, để không phải ký giấy tờ phức tạp.*

**Acceptance Criteria:**
- WHEN giám định hoàn tất, THEN khách hàng xem tóm tắt: tổng ảnh, danh sách hư hỏng, báo giá sơ bộ.
- WHEN khách hàng ký tên trên màn hình cảm ứng, THEN chữ ký được nhúng vào hồ sơ.
- WHEN xác nhận, THEN hồ sơ gửi lên Firestore + Cloud Storage, mã hồ sơ hiển thị cho khách hàng.

---

### 1.2 Phân hệ Trưởng phòng Thẩm định tại Trụ sở (Web Dashboard)

#### User Story 4: Xem và duyệt hồ sơ bồi thường
> *Là trưởng phòng thẩm định, tôi muốn xem xét hồ sơ giám định từ hiện trường và duyệt chi trả ngay trên Web, để rút ngắn thời gian từ 7 ngày xuống còn 24 giờ.*

**Acceptance Criteria:**
- WHEN hồ sơ đến, THEN hiển thị trong hàng chờ duyệt với: mã hồ sơ, tên khách hàng, loại xe, tổng báo giá sơ bộ, thời gian giám định.
- WHEN trưởng phòng click mở hồ sơ, THEN xem được: 8 ảnh từng góc (zoomable), checklist hư hỏng, báo giá chi tiết, chữ ký khách hàng.
- WHEN trưởng phòng điều chỉnh báo giá (nếu cần), THEN nhập giá thực tế phê duyệt kèm lý do điều chỉnh.
- WHEN nhấn "Duyệt chi trả", THEN hồ sơ chuyển thành approved + ghi log người duyệt + timestamp.

#### User Story 5: Phát hiện hồ sơ gian lận
> *Là chuyên viên kiểm soát rủi ro, tôi muốn xem metadata ảnh để phát hiện ảnh đã qua chỉnh sửa hay ảnh từ tai nạn cũ, để chống gian lận bảo hiểm.*

**Acceptance Criteria:**
- WHEN mở hồ sơ nghi vấn, THEN thấy được: hash ảnh, GPS coordinates từng ảnh, timestamp, loại thiết bị chụp.
- IF GPS của ảnh khác với GPS báo cáo tai nạn > 500m, THEN hệ thống tự động gắn flag "Nghi vấn địa điểm".
- IF timestamp ảnh trước ngày tai nạn khai báo, THEN gắn flag "Nghi vấn thời gian".

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Photo Integrity** | Ảnh không thể chỉnh sửa sau khi nhúng GPS+timestamp (hash verify) |
| **Offline Capability** | Tạo hồ sơ offline khi không có mạng tại hiện trường |
| **Upload Speed** | 8 ảnh HD upload trong ≤ 30 giây trên 4G |
| **PDF Generation** | Hồ sơ PDF hoàn chỉnh tạo trong ≤ 10 giây |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                  FIELDINSPECTION SYSTEM                        │
├───────────────────┬──────────────────────────────────────────┤
│  Inspector Mobile │  Adjuster Web + Firebase                  │
│                   │                                           │
│  Camera (8-angle) │  Firestore:                              │
│  GPS Watermark    │  - claims (hồ sơ)                        │
│  Checklist form   │  - claim_photos                          │
│  Price calculator │  - damage_items                          │
│  Signature pad    │  - part_prices (catalog)                 │
│  PDF viewer       │                                           │
│  Offline queue    │  Cloud Storage:                          │
│  (SQLite)         │  - photos/{claimId}/                     │
│                   │  - pdfs/{claimId}.pdf                    │
│                   │                                           │
│                   │  Web: Photo viewer + Review + Approval   │
└───────────────────┴──────────────────────────────────────────┘

Fraud Detection (Cloud Function):
On claim photos uploaded:
1. Extract EXIF GPS from image
2. Compare with claim.location (GPS when claim started)
3. If distance > 500m → set claim.geoFlag = true
4. Extract EXIF timestamp from image
5. If timestamp < claim.incidentDate → set claim.timeFlag = true
6. Either flag → send alert to fraud control team
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: InsuranceClaim (Hồ sơ bảo hiểm)
```dart
class InsuranceClaim {
  final String id;
  final String claimCode;          // Mã hồ sơ (e.g. "HN-2025-00234")
  final String customerId;
  final String customerName;
  final String vehiclePlate;
  final String vehicleModel;
  final String inspectorId;
  final double incidentLat;
  final double incidentLng;
  final String incidentAddress;
  final DateTime incidentDate;
  final String status;             // 'draft' | 'submitted' | 'under_review' | 'approved' | 'rejected'
  final double estimatedAmount;
  final double? approvedAmount;
  final String? adjustmentReason;
  final String customerSignatureBase64;
  final bool geoFlag;              // Fraud: GPS mismatch
  final bool timeFlag;             // Fraud: timestamp mismatch
  final String? pdfUrl;
  final DateTime? approvedAt;
  final String? approvedBy;
}
```

### Entity: ClaimPhoto (Ảnh hồ sơ)
```dart
class ClaimPhoto {
  final String id;
  final String claimId;
  final String angleCode;          // 'front' | 'rear' | 'left' | 'right' | 'fl' | 'fr' | 'rl' | 'rr'
  final String photoUrl;
  final String photoHash;          // SHA-256 tamper detection
  final double photoLat;
  final double photoLng;
  final DateTime photoTimestamp;
  final String deviceModel;
}
```

### Entity: DamageItem (Phụ tùng hư hỏng)
```dart
class DamageItem {
  final String id;
  final String claimId;
  final String partId;
  final String partName;
  final String severity;           // 'scratch' | 'dent' | 'crack' | 'total_loss'
  final double unitPrice;          // Từ catalog
  final double laborCostPercent;
  final double totalCost;          // = unitPrice * (1 + laborCostPercent/100)
}
```

### Entity: PartPrice (Danh mục giá phụ tùng)
```dart
class PartPrice {
  final String id;
  final String partName;
  final String category;           // 'body' | 'glass' | 'wheel' | 'light' | 'interior'
  final Map<String, double> priceByBrand; // {Toyota: 1200000, Honda: 980000, ...}
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Inspector App Flow:
```
Login
    └── My Claims
            ├── Active / Submitted / Approved
            └── [FAB] Hồ sơ mới
                    ├── Bước 1: Thông tin cơ bản
                    │       ├── Biển số xe (tìm trong DB hoặc nhập tay)
                    │       └── GPS incident location (auto)
                    ├── Bước 2: Chụp ảnh 8 góc
                    │       └── Camera overlay guide → 8/8 ✓
                    ├── Bước 3: Checklist hư hỏng
                    │       └── Tick phụ tùng + mức độ
                    │               └── Báo giá sơ bộ tự tính
                    ├── Bước 4: Xác nhận khách hàng
                    │       ├── Khách hàng xem tóm tắt
                    │       └── Ký tên trên màn hình
                    └── Submit → Upload → Hồ sơ gửi đi
```

### Adjuster Web Dashboard:
```
Login
    └── Claims Center
            ├── Review Queue (pending claims)
            │       └── Claim Detail
            │               ├── 8 photos (grid, click to zoom)
            │               ├── Damage checklist + estimated cost
            │               ├── Fraud flags (nếu có)
            │               ├── Adjust amount (optional) + reason
            │               └── [Approve] / [Request More Info] / [Reject]
            ├── Approved Claims (payment status tracking)
            └── Fraud Detection Alerts (flagged claims)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Camera** | `camera ^0.10.x` (guided capture, no gallery) |
| **GPS** | `geolocator ^10.x` |
| **Signature** | `signature ^5.x` |
| **Image Compression** | `image ^4.x` (resize trước upload) |
| **Hash** | `crypto ^3.x` (SHA-256 per photo) |
| **PDF** | `pdf ^3.x` (hồ sơ hoàn chỉnh) |
| **Offline** | `sqflite ^2.x` (draft claims offline) |
| **Firebase** | Auth, Firestore, Cloud Storage, Functions |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **8-Angle Guided Camera**: Mỗi góc có overlay guide (semi-transparent SVG) cho biết vị trí cần chụp; camera không cho phép chuyển góc tiếp theo nếu ảnh hiện tại bị quá tối/mờ (check luminance).
2. **Photo Hash Chain**: Mỗi ảnh tính SHA-256 hash ngay sau chụp; hash lưu kèm ảnh trong Firestore. Web adjuster có thể verify hash để đảm bảo không bị swap sau submit.
3. **Fraud GPS Check**: Cloud Function extract GPS EXIF từ ảnh raw JPEG (EXIF metadata) bằng `exif` npm package → compare với claim GPS → flag nếu sai.
4. **Price Catalog Lookup**: `PartPrice.priceByBrand` lookup trên device từ Firestore cache (offline copy) để tính báo giá tức thì mà không cần mạng.
5. **Offline Draft**: Claim draft lưu vào SQLite với `status = 'draft'`; ảnh lưu file system local; khi có WiFi/4G tốt → upload ảnh batch → sau đó tạo Firestore document.
