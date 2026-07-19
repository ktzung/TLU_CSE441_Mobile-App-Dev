# BTL13 - SiteSafety
## Giám sát An toàn Lao động & Thẩm định Công trường Xây dựng

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏗️ Industrial & Safety  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Kỹ sư HSE / Tổ trưởng Thi công (Mobile App)

#### User Story 1: Ghi nhận vi phạm an toàn tức thì
> *Là kỹ sư HSE đang tuần tra công trường, tôi muốn chụp ảnh vi phạm và tạo phiếu vi phạm ngay tại chỗ, để có bằng chứng và nhà thầu sửa ngay.*

**Acceptance Criteria:**
- WHEN kỹ sư nhấn "Ghi nhận vi phạm", THEN camera mở; sau khi chụp, ảnh hiển thị trên màn hình canvas.
- WHEN kỹ sư vẽ khoanh vùng đỏ trên ảnh, THEN có thể zoom/pan canvas và vẽ rectangle/circle annotation.
- WHEN điền thông tin vi phạm: loại vi phạm (từ danh sách chuẩn), mức độ (Nhẹ/Nghiêm trọng/Nguy hiểm chết người), nhà thầu phụ, hạn khắc phục.
- WHEN lưu, THEN phiếu vi phạm tạo trên Firestore, nhà thầu phụ liên quan nhận FCM.

#### User Story 2: Theo dõi phiếu vi phạm được phân công
> *Là kỹ sư HSE, tôi muốn xem danh sách vi phạm chưa khắc phục, để theo dõi và đôn đốc nhà thầu.*

**Acceptance Criteria:**
- WHEN kỹ sư mở "Vi phạm đang mở", THEN danh sách sắp theo hạn khắc phục gần nhất; bôi đỏ các phiếu quá hạn.
- WHEN click vào phiếu, THEN xem chi tiết: ảnh vi phạm annotated, thông tin nhà thầu, hạn, ảnh khắc phục (nếu có).

#### User Story 3: Thực hiện checklist an toàn định kỳ
> *Là tổ trưởng thi công, tôi muốn hoàn thành checklist an toàn sáng sớm trước khi bắt đầu ca làm, để đảm bảo đủ điều kiện an toàn.*

**Acceptance Criteria:**
- WHEN tổ trưởng mở "Checklist ca sáng", THEN danh sách hạng mục cần kiểm tra hiện lên (5-10 mục: bảo hộ cá nhân, cáp giàn giáo, nguồn điện...).
- WHEN tick từng mục, THEN có thể ghi chú và tùy chọn chụp ảnh.
- WHEN hoàn thành toàn bộ, THEN checklist được lock và gửi lên Firestore với timestamp.
- IF có mục FAIL, THEN bắt buộc chụp ảnh và ca làm bị đánh dấu "Có vấn đề" → alert tới Kỹ sư HSE.

---

### 1.2 Phân hệ Nhà thầu Phụ (Mobile App)

#### User Story 4: Xem phiếu vi phạm và gửi ảnh khắc phục
> *Là đại diện nhà thầu phụ, tôi muốn nhận phiếu vi phạm về điện thoại và gửi ảnh khắc phục sau khi sửa, để đóng phiếu và không bị trừ điểm oan.*

**Acceptance Criteria:**
- WHEN nhận FCM về phiếu vi phạm mới, THEN mở app hiển thị chi tiết phiếu: ảnh vi phạm, mô tả, hạn khắc phục.
- WHEN nhà thầu đã khắc phục, THEN chụp ảnh "sau khi sửa" bằng camera (GPS watermark) và submit.
- WHEN kỹ sư duyệt chấp nhận, THEN phiếu đóng và nhà thầu nhận FCM xác nhận.

---

### 1.3 Phân hệ Giám đốc Dự án / Chủ đầu tư (Web Dashboard)

#### User Story 5: Xem tổng quan an toàn công trình
> *Là giám đốc dự án, tôi muốn xem dashboard an toàn với biểu đồ vi phạm theo nhà thầu và thời gian, để nắm bức tranh tổng thể mà không cần xuống công trường.*

**Acceptance Criteria:**
- WHEN mở Web, THEN KPI cards: Tổng vi phạm mở, Vi phạm quá hạn, Số ngày không tai nạn, Điểm an toàn trung bình công trình.
- WHEN xem biểu đồ vi phạm theo nhà thầu (bar chart), THEN thấy rõ nhà thầu nào vi phạm nhiều nhất.
- WHEN xem biểu đồ theo thời gian (line chart), THEN thấy xu hướng vi phạm trong 30 ngày.

#### User Story 6: Đánh giá và xếp hạng nhà thầu phụ
> *Là chủ đầu tư, tôi muốn xem điểm an toàn của từng nhà thầu dựa trên số vi phạm, để ra quyết định có gia hạn hoặc cắt hợp đồng.*

**Acceptance Criteria:**
- WHEN mở "Đánh giá nhà thầu", THEN bảng xếp hạng: tên nhà thầu, tổng vi phạm, vi phạm nghiêm trọng, điểm an toàn (100 - penalty_points), xếp loại A/B/C/D.
- WHEN click vào nhà thầu, THEN xem toàn bộ lịch sử phiếu vi phạm.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Canvas Performance** | Annotation trên ảnh full-HD không bị lag (60FPS) |
| **Photo Evidence** | Ảnh không thể chỉnh sửa sau khi submit (hash verification) |
| **Offline** | Tạo phiếu vi phạm offline nếu công trường mất WiFi |
| **FCM Priority** | Vi phạm "Nguy hiểm chết người" gửi FCM priority=high |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    SITESAFETY SYSTEM                          │
├─────────────────┬──────────────────┬─────────────────────────┤
│  HSE Mobile     │  Contractor      │  PM Web + Firebase       │
│                 │  Mobile          │                          │
│  Camera         │  FCM Receiver    │  Firestore:              │
│  Canvas Annot.  │  Camera (fix)    │  - violations            │
│  GPS watermark  │  Submit fix      │  - checklists            │
│                 │                  │  - contractors           │
│  Offline queue  │                  │  - penalty_scores        │
│  (sqflite)      │                  │                          │
│                 │                  │  Web Charts + Tables     │
└─────────────────┴──────────────────┴─────────────────────────┘

Penalty Scoring:
- Minor violation: -2 points
- Serious violation: -5 points  
- Critical violation: -10 points
- Closed on time: +1 point bonus
- Overdue: additional -3 points per day

Contractor score = 100 + sum(all point events)
Grade A: ≥85, B: 70-84, C: 50-69, D: <50
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Violation (Phiếu vi phạm)
```dart
class Violation {
  final String id;
  final String projectId;
  final String reportedBy;        // HSE engineer UID
  final String contractorId;
  final String violationType;     // From standardized list
  final String severity;          // 'minor' | 'serious' | 'critical'
  final String description;
  final String photoUrl;          // Annotated photo
  final String photoHash;
  final double lat;
  final double lng;
  final DateTime dueDate;
  final String status;            // 'open' | 'remediation_submitted' | 'closed' | 'overdue'
  final String? remediationPhotoUrl;
  final DateTime? remediationSubmittedAt;
  final DateTime? closedAt;
  final DateTime reportedAt;
}
```

### Entity: SafetyChecklist (Checklist ca)
```dart
class SafetyChecklist {
  final String id;
  final String projectId;
  final String completedBy;
  final String shift;              // 'morning' | 'afternoon'
  final List<ChecklistItem> items;
  final bool hasIssues;
  final DateTime completedAt;
}

class ChecklistItem {
  final String itemName;
  final bool isPassed;
  final String? notes;
  final String? photoUrl;
}
```

### Entity: ContractorScore (Điểm nhà thầu)
```dart
class ContractorScore {
  final String contractorId;
  final String projectId;
  final int currentScore;          // 0-100+
  final String grade;              // A/B/C/D
  final int totalViolations;
  final int criticalViolations;
  final List<ScoreEvent> history;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### HSE Mobile App:
```
Login
    └── Dashboard
            ├── KPI: Vi phạm mở, Quá hạn, Ngày không tai nạn
            ├── [FAB] Ghi nhận vi phạm
            │       ├── Camera → Canvas Annotation
            │       ├── Form: loại, mức độ, nhà thầu, hạn
            │       └── Submit → FCM to contractor
            ├── Danh sách vi phạm
            │       ├── Tab: Đang mở / Chờ duyệt / Đã đóng
            │       └── Chi tiết → Duyệt/Từ chối ảnh khắc phục
            └── Checklist ca sáng/chiều
                    └── Tick items → Photo (if fail) → Submit
```

### Web Dashboard - PM:
```
Login
    └── Safety Dashboard
            ├── KPI Overview Cards
            ├── Violations Timeline Chart
            ├── Violations by Contractor (bar)
            ├── Open Violations Table
            │       └── Detail view + audit trail
            └── Contractor Ranking Table
                    └── Drill into contractor history
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Canvas Annotation** | `flutter_drawing_board ^0.5.x` hoặc custom `CustomPainter` |
| **Camera** | `camera ^0.10.x` |
| **GPS Watermark** | `geolocator ^10.x` + `image ^4.x` (canvas overlay) |
| **Offline Queue** | `sqflite ^2.x` |
| **Firebase** | Auth, Firestore, Cloud Storage |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Canvas Annotation với CustomPainter**: Vẽ `Rect` và `Circle` annotation lên `Image` widget bằng `GestureDetector` + `CustomPainter`; flatten canvas thành PNG trước khi upload.
2. **Photo Tamper Detection**: SHA-256 hash bytes ảnh gốc trước khi flatten annotation; lưu hash vào Firestore. Web có thể display hash để verify.
3. **Offline Violation Queue**: Violation được lưu SQLite trước, `SyncService` upload khi có WiFi; tránh mất dữ liệu ở công trường có sóng yếu.
4. **Penalty Score Cloud Function**: Trigger on Violation write/update → tính lại `contractor_score.currentScore` và `grade` — không tính trên client để tránh gian lận.
5. **Violation Type Standardization**: Danh sách loại vi phạm (20-30 loại) load từ Firestore `violation_types` collection, không hardcode, admin có thể cập nhật từ Web.
