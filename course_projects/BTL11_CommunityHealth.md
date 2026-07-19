# BTL11 - CommunityHealth
## Sổ tay Tiêm chủng Ngoại tuyến & Giám sát Dịch tễ Vùng sâu

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏥 HealthTech & Social  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 1.1 Phân hệ Cán bộ Y tế Bản / Phụ huynh (Mobile App)

#### User Story 1: Tra cứu lịch sử tiêm chủng offline
> *Là cán bộ y tế đang tiêm lưu động tại bản vùng sâu không có sóng, tôi muốn tra cứu lịch sử tiêm của từng trẻ ngay trên điện thoại, để không bỏ sót hoặc tiêm trùng mũi.*

**Acceptance Criteria:**
- WHEN cán bộ mở app ở chế độ offline, THEN có thể tìm kiếm trẻ theo tên hoặc quét QR thẻ tiêm chủng, kết quả trả về từ SQLite cục bộ.
- WHEN tìm thấy trẻ, THEN hiển thị: tên, ngày sinh, danh sách vaccine đã tiêm (tên vaccine, ngày tiêm, mũi số bao nhiêu), mũi tiêm tiếp theo cần tiêm.
- THEN toàn bộ dữ liệu tiêm chủng đã được đồng bộ vào SQLite khi có mạng lần cuối.

#### User Story 2: Ghi nhận mũi tiêm mới offline
> *Là cán bộ y tế, tôi muốn ghi lại mũi tiêm vừa thực hiện ngay trên điện thoại dù không có mạng, để không dùng sổ giấy dễ mất.*

**Acceptance Criteria:**
- WHEN cán bộ chọn trẻ và nhấn "Ghi nhận tiêm mũi mới", THEN form xuất hiện với: vaccine đang tiêm (auto-suggest từ lịch), số lô vaccine, tên cán bộ tiêm, ghi chú phản ứng.
- WHEN lưu, THEN bản ghi được thêm vào SQLite với `sync_status = pending`.
- WHEN có mạng, THEN đồng bộ lên Firestore tự động.
- IF có thể tiêm vắc xin không đúng lịch, THEN app hiển thị cảnh báo "Trẻ này nên tiêm [X] trước, bạn có chắc muốn tiêm [Y]?" yêu cầu xác nhận.

#### User Story 3: Quản lý danh sách trẻ em trong vùng
> *Là cán bộ y tế, tôi muốn có danh sách đầy đủ trẻ em trong vùng phụ trách với trạng thái tiêm chủng, để lên kế hoạch tiêm lưu động hiệu quả.*

**Acceptance Criteria:**
- WHEN cán bộ mở danh sách, THEN lọc được theo: thôn/bản, độ tuổi, trạng thái tiêm (đầy đủ / còn thiếu mũi / đã trễ lịch).
- WHEN xem trẻ có mũi tiêm trễ, THEN thấy cụ thể: trễ vaccine gì, trễ bao nhiêu ngày.

#### User Story 4: Nhắc lịch tiêm cho phụ huynh
> *Là phụ huynh, tôi muốn nhận thông báo khi đến lịch tiêm mũi tiếp theo cho con, để không bỏ quên buổi tiêm.*

**Acceptance Criteria:**
- WHEN còn 7 ngày đến lịch tiêm, THEN phụ huynh nhận FCM: "Con bạn [tên] cần tiêm [vaccine] vào [ngày]".
- WHEN đến đúng ngày tiêm, THEN nhắc lại lần nữa vào 7:00 sáng.

---

### 1.2 Phân hệ Trung tâm Y tế Dự phòng (Web Admin)

#### User Story 5: Xem tỷ lệ phủ vaccine theo xã/huyện
> *Là cán bộ y tế dự phòng huyện, tôi muốn xem bảng tỷ lệ trẻ được tiêm đầy đủ theo từng xã, để biết xã nào cần ưu tiên tổ chức thêm buổi tiêm.*

**Acceptance Criteria:**
- WHEN mở Web Admin, THEN bảng hiển thị mỗi xã: tổng số trẻ 0-5 tuổi, số đã tiêm đủ, tỷ lệ %, màu: xanh (≥80%), vàng (60-80%), đỏ (<60%).
- WHEN click vào xã, THEN xem chi tiết từng vaccine: tỷ lệ trẻ đã tiêm mũi 1, mũi 2, mũi 3.

#### User Story 6: Quản lý kho vaccine và lên kế hoạch
> *Là cán bộ logistics y tế, tôi muốn xem số liệu trẻ chưa tiêm để dự trù số liều vaccine cần mang đi cho buổi tiêm lưu động tiếp theo.*

**Acceptance Criteria:**
- WHEN mở "Kế hoạch tiêm", THEN nhập: ngày buổi tiêm lưu động, xã mục tiêu → hệ thống tự tính số liều từng vaccine cần mang.
- WHEN lưu kế hoạch, THEN cán bộ y tế tại xã đó nhận FCM thông báo lịch tiêm lưu động sắp tới.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Offline Duration** | App hoạt động đầy đủ tối thiểu 30 ngày không sync |
| **Sync Reliability** | Batch sync hoàn thành trong ≤ 60 giây với 500 bản ghi |
| **Search Performance** | Tìm kiếm offline trong ≤ 1 giây với 10,000 bản ghi trẻ em |
| **Data Integrity** | Không mất dữ liệu tiêm khi app bị force-close giữa chừng |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                  COMMUNITYHEALTH SYSTEM                        │
├──────────────────────┬───────────────────────────────────────┤
│  Mobile App          │  Web Admin + Firebase                  │
│  (Offline-first)     │                                        │
│                      │  Firestore:                            │
│  SQLite DB           │  - children                            │
│  (Full dataset)      │  - vaccinations                        │
│                      │  - vaccine_schedules                   │
│  QR Scanner          │  - sync_batches                        │
│  (thẻ tiêm)          │                                        │
│                      │  Web Dashboard:                        │
│  SyncService         │  - Coverage maps                       │
│  (Background)        │  - Planning tools                      │
│                      │  - Admin CRUD                          │
│  ← Offline ──────────├──── Sync ──────────────────────────── │
└──────────────────────┴───────────────────────────────────────┘

Sync Strategy:
Pull: On app start / periodic (when network available)
  → Download new/updated children records from assigned commune
Push: When offline changes accumulated
  → Batch upload vaccinations with sync_status=pending
  → Server reconciles and updates sync_status=synced

Conflict Resolution:
- Children records: server wins (admin can edit)
- Vaccination records: offline record wins (only device on-site creates these)
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Child (Trẻ em)
```dart
class Child {
  final String id;
  final String qrCode;           // QR trên thẻ tiêm chủng
  final String fullName;
  final DateTime dateOfBirth;
  final String gender;
  final String motherName;
  final String motherPhone;
  final String village;          // Thôn/bản
  final String commune;          // Xã
  final String district;         // Huyện
  final DateTime lastSyncAt;
}
```

### Entity: VaccinationRecord (Bản ghi tiêm)
```dart
class VaccinationRecord {
  final String id;
  final String childId;
  final String vaccineId;        // ID từ VaccineSchedule
  final String vaccineName;
  final int doseNumber;          // Mũi thứ mấy
  final String lotNumber;        // Số lô vaccine
  final String administeredBy;   // Tên cán bộ tiêm
  final String? reactions;       // Phản ứng sau tiêm (nullable)
  final DateTime administeredAt;
  final String syncStatus;       // 'pending' | 'synced'
}
```

### Entity: VaccineSchedule (Lịch tiêm chuẩn)
```dart
class VaccineSchedule {
  final String id;
  final String vaccineName;
  final int doseNumber;
  final int ageMonths;           // Tuổi tiêm (tháng)
  final int toleranceDays;       // Dung sai (± ngày)
  final String description;
}
// Ví dụ: BCG - Mũi 1 - Sơ sinh (0 tháng)
//        DPT - Mũi 1 - 2 tháng
//        DPT - Mũi 2 - 3 tháng
```

### Entity: SyncBatch (Lô đồng bộ)
```dart
class SyncBatch {
  final String id;
  final String deviceId;
  final String healthworkerId;
  final List<String> vaccinationIds;
  final String status;           // 'uploaded' | 'processed' | 'error'
  final DateTime uploadedAt;
  final String? errorMessage;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Splash → Login (offline-capable: cache credentials)
    └── Home
            ├── Trạng thái đồng bộ (indicator)
            ├── [Tìm kiếm trẻ] (text search + QR scan)
            │       └── Kết quả → Child Detail
            │               ├── Thông tin cá nhân
            │               ├── Lịch tiêm chuẩn vs thực tế
            │               └── [Nút] Ghi nhận mũi tiêm mới
            ├── Danh sách trẻ (filter: xã, trạng thái)
            │       └── Highlight: trẻ cần tiêm sớm
            ├── [Nút] Đồng bộ ngay (manual trigger)
            └── Cài đặt
```

### Web Admin Flow:
```
Login
    └── Dashboard
            ├── Coverage Map (theo xã - choropleth)
            ├── Vaccine Coverage Tables
            │       └── Drill down: tỉnh → huyện → xã
            ├── Trẻ em chưa tiêm đủ (export Excel)
            ├── Kế hoạch tiêm lưu động
            │       └── Tạo kế hoạch → Tính số liều cần
            └── Quản lý danh mục (vaccine, xã/huyện)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Local Database** | `sqflite ^2.x` + FTS (Full-Text Search) cho tìm kiếm nhanh |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **Background Sync** | `workmanager ^0.5.x` |
| **Connectivity** | `connectivity_plus ^5.x` |
| **Firebase** | Auth, Firestore, FCM |
| **Charts (Web)** | `fl_chart` + Choropleth map custom |
| **Push Notification** | `firebase_messaging ^14.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **SQLite FTS (Full-Text Search)**: Tạo virtual table với FTS5 để tìm kiếm tên trẻ tiếng Việt (có dấu) nhanh hơn LIKE query.
2. **Tiered Sync**: Không pull toàn bộ database; chỉ pull trẻ em thuộc commune của cán bộ đó, giảm dữ liệu cần sync.
3. **Vaccine Due Calculation**: Function tính `vaccinesDue(child)`: với mỗi VaccineSchedule, tính `dueDate = dateOfBirth + ageMonths`, so sánh với actual vaccinations → liệt kê mũi thiếu.
4. **Offline Auth**: Lưu Firebase token vào SQLite (encrypted với `flutter_secure_storage`), dùng để authenticate khi sync.
5. **Batch Sync Atomicity**: Upload tất cả vaccinations trong một SyncBatch; nếu upload thất bại, không đánh dấu synced — retry toàn bộ batch lần sau.
