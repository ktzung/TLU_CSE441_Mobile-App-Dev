# BTL14 - AssetTrack
## Quản lý Lý lịch Máy móc & Bảo trì Phòng ngừa Nhà máy

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏗️ Industrial & Safety  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Công nhân / Kỹ sư Cơ điện (Mobile App)

#### User Story 1: Tra cứu lý lịch máy qua QR
> *Là công nhân vận hành máy, tôi muốn quét QR trên thân máy để xem toàn bộ lý lịch bảo trì, để biết máy có đang trong tình trạng tốt không.*

**Acceptance Criteria:**
- WHEN công nhân quét QR trên máy, THEN trong 1 giây hiển thị: tên máy, mã tài sản, model, năm sản xuất, ngày bảo trì gần nhất, tổng giờ chạy, trạng thái hiện tại.
- WHEN cuộn xuống, THEN xem lịch sử bảo trì đầy đủ (danh sách các lần bảo dưỡng theo thứ tự thời gian).
- THEN tra cứu hoạt động offline nếu đã cache dữ liệu máy từ lần đồng bộ gần nhất.

#### User Story 2: Hoàn thành checklist bảo dưỡng định kỳ
> *Là kỹ sư cơ điện, tôi muốn hoàn thành checklist bảo dưỡng đúng theo quy trình và chụp ảnh linh kiện thay thế, để có bằng chứng đã thực hiện đúng.*

**Acceptance Criteria:**
- WHEN máy đến hạn bảo dưỡng (theo giờ chạy), THEN kỹ sư nhận FCM và thấy thông báo "Máy X cần bảo dưỡng lần Y".
- WHEN kỹ sư mở checklist, THEN từng hạng mục hiển thị với: mô tả, hướng dẫn kỹ thuật, ảnh tham chiếu.
- WHEN kỹ sư hoàn thành mục thay thế linh kiện, THEN bắt buộc chụp ảnh linh kiện mới đã lắp.
- WHEN hoàn thành toàn bộ checklist, THEN bảo trì được ghi nhận: giờ chạy hiện tại, kỹ sư thực hiện, ảnh minh chứng.

#### User Story 3: Báo hỏng đột xuất (Work Order khẩn)
> *Là công nhân phát hiện máy hỏng đột xuất, tôi muốn tạo phiếu sửa chữa khẩn trên app, để kỹ sư nhận và đến xử lý ngay mà không cần gọi điện.*

**Acceptance Criteria:**
- WHEN công nhân nhấn "Báo hỏng khẩn", THEN sau khi quét QR máy, form xuất hiện: mô tả triệu chứng hỏng, mức độ ảnh hưởng (Dừng máy / Giảm công suất / Cảnh báo).
- WHEN Work Order tạo, THEN Quản đốc nhận FCM priority=high.
- WHEN kỹ sư nhận xử lý, THEN cập nhật trạng thái và ghi kết quả sửa chữa.

---

### 1.2 Phân hệ Quản đốc Phân xưởng / Kỹ sư Trưởng (Web Dashboard)

#### User Story 4: Lập kế hoạch bảo trì hàng tháng
> *Là quản đốc, tôi muốn xem danh sách tất cả máy sắp đến hạn bảo dưỡng trong tháng, để phân công nhân lực và đặt hàng vật tư trước.*

**Acceptance Criteria:**
- WHEN mở Web, THEN thấy bảng "Lịch bảo trì tháng": mỗi hàng là một máy, cột là các ngày trong tháng, ô tô màu khi đến hạn.
- WHEN click vào máy, THEN xem chi tiết: số giờ hiện tại, số giờ đến hạn tiếp theo, checklist sẽ thực hiện, ước tính vật tư cần.

#### User Story 5: Quản lý vật tư phụ tùng
> *Là kỹ sư trưởng, tôi muốn theo dõi tồn kho phụ tùng thay thế và nhận cảnh báo khi sắp hết, để đặt hàng kịp thời không làm chậm bảo trì.*

**Acceptance Criteria:**
- WHEN mở "Kho vật tư", THEN thấy danh sách phụ tùng với: tên, tồn kho hiện tại, mức cảnh báo, đơn vị tính.
- WHEN tồn kho ≤ mức cảnh báo, THEN hàng đó bôi vàng trong bảng và banner cảnh báo xuất hiện trên Dashboard.

#### User Story 6: Ký duyệt phiếu sửa chữa điện tử
> *Là kỹ sư trưởng, tôi muốn xem xét và ký duyệt điện tử phiếu bảo trì hoàn thành, để xác nhận công việc đạt yêu cầu trước khi máy đưa vào vận hành lại.*

**Acceptance Criteria:**
- WHEN bảo trì hoàn thành, THEN phiếu xuất hiện trong hàng chờ duyệt của kỹ sư trưởng với đầy đủ ảnh và thông tin.
- WHEN kỹ sư trưởng ký duyệt (click "Duyệt" + nhập PIN xác nhận), THEN máy status đổi thành "Hoạt động bình thường" và ghi nhận chữ ký số.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **QR Scan** | Kết quả tra cứu máy sau quét ≤ 1 giây (offline cache) |
| **Offline** | Xem lý lịch máy offline; tạo Work Order offline |
| **Work Order FCM** | Phiếu hỏng khẩn gửi FCM trong ≤ 10 giây |
| **Maintenance Hours** | Tính toán giờ chạy chính xác đến giờ |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    ASSETTRACK SYSTEM                          │
├───────────────────┬────────────────────┬─────────────────────┤
│  Worker Mobile    │  Engineer Web      │  Firebase Backend    │
│                   │                    │                      │
│  QR Scanner       │  Maintenance       │  Firestore:          │
│  Offline Cache    │  Calendar View     │  - assets (machines) │
│  (sqflite)        │  Approval Workflow │  - maintenance_logs  │
│                   │  Spare Parts Inv.  │  - work_orders       │
│  Work Order       │  Charts & Reports  │  - spare_parts       │
│  creation         │                    │                      │
│                   │                    │  FCM (maintenance    │
│  Checklist form   │                    │  due, breakdown)     │
│  + photo capture  │                    │                      │
└───────────────────┴────────────────────┴─────────────────────┘

Maintenance Due Calculation:
Asset.runHours += hourly_increment (updated by operator or sensor sim)
When runHours >= nextMaintenanceAtHours:
  → Cloud Function triggers FCM to assigned engineer
  → Creates pending maintenance task

Hour Tracking:
Operator marks "Machine Running" → start_time recorded
Operator marks "Machine Stopped" → calculate elapsed hours
Sum all sessions → asset.totalRunHours
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Asset (Máy móc)
```dart
class Asset {
  final String id;
  final String qrCode;
  final String name;
  final String assetCode;          // Mã tài sản nội bộ
  final String model;
  final String manufacturer;
  final int yearOfManufacture;
  final String location;           // Phân xưởng / vị trí
  final double totalRunHours;      // Tổng giờ chạy
  final String status;             // 'running' | 'idle' | 'maintenance' | 'breakdown'
  final double nextMaintenanceAtHours; // Hạn bảo dưỡng tiếp theo (giờ)
  final String maintenanceIntervalHours; // Chu kỳ bảo dưỡng (e.g. "500h")
}
```

### Entity: MaintenanceLog (Lịch sử bảo trì)
```dart
class MaintenanceLog {
  final String id;
  final String assetId;
  final String type;               // 'preventive' | 'corrective'
  final String performedBy;
  final double runHoursAtMaintenance;
  final List<ChecklistResult> checklist;
  final List<SparePartUsed> spareParts;
  final List<String> photoUrls;
  final String status;             // 'pending_approval' | 'approved'
  final String? approvedBy;
  final DateTime performedAt;
  final DateTime? approvedAt;
}
```

### Entity: WorkOrder (Phiếu sửa chữa khẩn)
```dart
class WorkOrder {
  final String id;
  final String assetId;
  final String reportedBy;
  final String symptomDescription;
  final String severity;           // 'stopped' | 'reduced_capacity' | 'warning'
  final String status;             // 'open' | 'assigned' | 'in_progress' | 'resolved'
  final String? assignedEngineerId;
  final String? resolutionNotes;
  final double? downTimeHours;
  final DateTime createdAt;
  final DateTime? resolvedAt;
}
```

### Entity: SparePart (Vật tư phụ tùng)
```dart
class SparePart {
  final String id;
  final String name;
  final String partNumber;
  final String unit;
  final int currentStock;
  final int alertThreshold;
  final double unitCost;
  final List<String> compatibleAssetIds;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Login
    └── Dashboard
            ├── Thông báo: máy đến hạn bảo dưỡng (badge)
            ├── [Nút] Quét QR máy
            │       └── Asset Detail
            │               ├── Thông tin máy + trạng thái
            │               ├── Lịch sử bảo trì
            │               ├── [Nút] Bắt đầu bảo dưỡng → Checklist
            │               └── [Nút] Báo hỏng khẩn → Work Order form
            ├── Danh sách Work Order được phân công
            │       └── Chi tiết → Cập nhật tiến độ → Hoàn thành
            └── Lịch sử bảo trì của tôi
```

### Web Dashboard - Foreman:
```
Login
    └── Plant Maintenance Center
            ├── KPI: Máy đang hỏng, Bảo trì sắp hạn, MTBF trung bình
            ├── Maintenance Calendar (monthly view)
            ├── Open Work Orders (triage board)
            ├── Approval Queue (maintenance logs pending)
            │       └── Xem ảnh + checklist → Ký duyệt (PIN)
            ├── Spare Parts Inventory
            │       └── Cảnh báo hàng thấp
            └── Asset List (CRUD + QR generate)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **Offline Cache** | `sqflite ^2.x` |
| **Camera** | `camera ^0.10.x` |
| **Firebase** | Auth, Firestore, Cloud Storage |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` |
| **QR Generator** | `qr_flutter ^4.x` (Web: tạo QR cho từng máy) |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Run Hours Tracking**: Khi operator mark "Chạy/Dừng" → Cloud Function tính elapsed hours và atomic update `asset.totalRunHours += delta`.
2. **Maintenance Due Trigger**: Cloud Function watch `asset.totalRunHours` → khi vượt `nextMaintenanceAtHours` → tạo pending task và gửi FCM.
3. **Offline Machine Lookup**: Sync asset data vào SQLite khi có mạng; QR scan đọc từ SQLite trước, fallback Firestore nếu không tìm thấy.
4. **Digital Signature Approval**: PIN-based approval lưu `approvedBy + timestamp + PIN hash` trong Firestore như một lightweight digital signature.
5. **Spare Parts Alert**: Cloud Function watch `spare_parts` on update → kiểm tra `currentStock <= alertThreshold` → gửi FCM tới kỹ sư trưởng.
