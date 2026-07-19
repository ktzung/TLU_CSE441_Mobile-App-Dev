# BTL21 - EduProctor
## Hệ thống Giám thị Phòng thi & Phát hiện Bất thường

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🎓 EdTech & Smart Campus  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Giám thị Coi thi (Mobile App)

#### User Story 1: Điểm danh sinh viên bằng QR offline
> *Là giám thị, tôi muốn quét QR thẻ sinh viên để điểm danh vào phòng thi kể cả khi phòng mất mạng, để không phải ký sổ tay và tránh sai sót.*

**Acceptance Criteria:**
- WHEN giám thị mở "Bắt đầu điểm danh", THEN danh sách sinh viên phòng thi đã được tải sẵn vào SQLite offline.
- WHEN quét QR thẻ sinh viên, THEN trong 1 giây: xác nhận đúng/sai phòng thi, hiển thị ảnh và tên sinh viên để xác minh thủ công.
- IF sinh viên đúng phòng, THEN check-in với timestamp; số đếm hiện diện cập nhật trên màn hình.
- IF sinh viên sai phòng, THEN cảnh báo đỏ "Sai phòng thi - Phòng đúng: [X]".
- WHEN có mạng, THEN dữ liệu điểm danh tự động sync lên Firebase realtime.

#### User Story 2: Lập biên bản vi phạm bằng ảnh
> *Là giám thị, tôi muốn lập biên bản vi phạm thi cử ngay lập tức với ảnh bằng chứng, để báo cáo lên Ban thanh tra mà không làm gián đoạn phòng thi.*

**Acceptance Criteria:**
- WHEN giám thị nhấn "Lập biên bản vi phạm", THEN chụp ảnh bằng chứng (GPS + timestamp watermark).
- WHEN điền form vi phạm: mã sinh viên, loại vi phạm (Tài liệu / Thiết bị điện tử / Gian lận / Khác), mô tả.
- WHEN gửi biên bản, THEN Web Dashboard của Ban Thanh tra nhận alert đỏ ngay lập tức.
- WHEN sinh viên ký xác nhận biên bản trên màn hình, THEN chữ ký được nhúng vào biên bản điện tử.

---

### 1.2 Phân hệ Trưởng điểm thi / Ban Thanh tra (Web Dashboard)

#### User Story 3: Xem sơ đồ phòng thi real-time
> *Là trưởng điểm thi, tôi muốn xem sơ đồ từng phòng với trạng thái có mặt/vắng mặt của từng thí sinh cập nhật liên tục, để điều hành kỳ thi chặt chẽ.*

**Acceptance Criteria:**
- WHEN mở Web, THEN thấy danh sách phòng thi với KPI: Tổng thí sinh, Đã vào, Chưa vào, Vi phạm.
- WHEN click vào phòng, THEN sơ đồ chỗ ngồi 2D hiển thị: xanh (có mặt), xám (vắng mặt), đỏ (vi phạm).
- THEN số liệu cập nhật real-time qua Firestore snapshots.

#### User Story 4: Nhận và xử lý cảnh báo vi phạm
> *Là Ban Thanh tra, tôi muốn nhận cảnh báo tức thì khi có vi phạm trong bất kỳ phòng nào, để xuống xử lý kịp thời.*

**Acceptance Criteria:**
- WHEN vi phạm được lập, THEN banner đỏ nổi bật trên Web kèm FCM đến điện thoại thanh tra viên trực.
- WHEN thanh tra viên đến xử lý, THEN cập nhật kết quả (Đình chỉ / Nhắc nhở / Cho tiếp tục thi).

---

### 1.3 Phân hệ Sinh viên (Mobile App)

#### User Story 5: Xem lịch thi và mã QR dự thi
> *Là sinh viên, tôi muốn xem lịch thi của mình và QR code để giám thị quét điểm danh, để không cần in thẻ giấy.*

**Acceptance Criteria:**
- WHEN sinh viên mở app, THEN thấy lịch thi sắp tới: môn học, ngày giờ, phòng, ca thi.
- WHEN nhấn "Vào phòng thi", THEN QR code động (dynamic QR, hết hạn sau 30 phút, refresh mỗi 5 phút) hiển thị to rõ.
- THEN QR chứa: studentId + examId + timestamp + HMAC signature để chống giả mạo.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Offline Reliability** | Điểm danh hoạt động 100% offline; sync khi có mạng |
| **QR Scan Speed** | Quét và xác nhận trong ≤ 1 giây |
| **Dynamic QR Security** | QR hết hạn sau 30 phút, không thể screenshot dùng lại |
| **Real-time Dashboard** | Số liệu điểm danh cập nhật trên Web trong ≤ 3 giây |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                   EDUPROCTOR SYSTEM                           │
├──────────────┬─────────────────┬────────────────────────────┤
│ Invigilator  │  Student        │  Admin Web + Firebase       │
│ Mobile       │  Mobile         │                             │
│              │                 │  Firestore:                 │
│ SQLite       │  Dynamic QR     │  - exam_sessions            │
│ (student     │  generation     │  - exam_rooms               │
│  roster)     │  (HMAC-signed)  │  - attendance_records       │
│              │                 │  - violations               │
│ Offline scan │  Exam schedule  │                             │
│ Camera (viol)│  view           │  Web: Room maps +           │
│ Sync service │                 │  Real-time stats +          │
│              │                 │  Alert panel                │
└──────────────┴─────────────────┴────────────────────────────┘

Dynamic QR Security:
QR = base64(JSON({
  studentId: "SV001",
  examId: "EXAM_2025_CS101",
  issuedAt: 1720000000,  // Unix timestamp
  expiresAt: 1720001800, // +30 minutes
  hmac: SHA256(studentId + examId + issuedAt + SECRET_KEY)
}))

Invigilator validation:
1. Decode QR JSON
2. Check expiresAt > now()
3. Verify HMAC with server SECRET_KEY
4. Lookup studentId in local SQLite roster for this examId
5. Check not already checked in
→ Pass all: Mark attendance
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: ExamSession (Kỳ thi)
```dart
class ExamSession {
  final String id;
  final String examName;
  final String subjectCode;
  final DateTime startTime;
  final DateTime endTime;
  final List<String> roomIds;
}
```

### Entity: ExamRoom (Phòng thi)
```dart
class ExamRoom {
  final String id;
  final String examId;
  final String roomName;
  final int rows;
  final int cols;
  final List<SeatAssignment> seatMap;
  final String invigilatorId;
  final int totalStudents;
  final int presentCount;         // Real-time
  final int violationCount;       // Real-time
}
```

### Entity: AttendanceRecord (Điểm danh)
```dart
class AttendanceRecord {
  final String id;
  final String examId;
  final String roomId;
  final String studentId;
  final String studentName;
  final String seatCode;
  final DateTime checkInTime;
  final String invigilatorId;
  final String syncStatus;        // 'local' | 'synced'
}
```

### Entity: ViolationReport (Biên bản vi phạm)
```dart
class ViolationReport {
  final String id;
  final String examId;
  final String roomId;
  final String studentId;
  final String violationType;    // 'document' | 'device' | 'cheating' | 'other'
  final String description;
  final String evidencePhotoUrl;
  final String studentSignatureBase64;
  final String invigilatorId;
  final String? resolution;      // 'suspended' | 'warned' | 'continued'
  final DateTime reportedAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Invigilator App Flow:
```
Login
    └── Today's Exam Rooms
            └── Select Room → Pre-session Setup
                    ├── Download student roster (offline cache)
                    ├── [Nút] Bắt đầu điểm danh
                    │       └── Continuous QR scan
                    │               └── Student popup (ảnh + tên + ghế)
                    │                       └── ✓ Check-in / ✗ Wrong room
                    ├── Room Status (live count)
                    └── [Nút] Lập biên bản
                            ├── Camera
                            ├── Vi phạm form
                            └── Sinh viên ký → Submit
```

### Student App Flow:
```
Login (Student account)
    └── My Exams
            ├── Upcoming exams list
            └── Exam Day
                    └── [Nút] Lấy QR vào phòng thi
                            └── Dynamic QR display (auto-refresh 5min)
                                └── Countdown to expiry
```

### Web Dashboard (Admin):
```
Login
    └── Exam Control Center
            ├── Exam Overview (all rooms KPI)
            ├── Room Detail
            │       └── Seat map (real-time color)
            ├── Violations Feed (real-time alerts)
            │       └── Detail → Update resolution
            └── Attendance Reports (export)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **QR Generator** | `qr_flutter ^4.x` (Dynamic, auto-refresh) |
| **Local DB** | `sqflite ^2.x` (offline roster) |
| **HMAC** | `crypto ^3.x` (QR signing/verification) |
| **Camera** | `camera ^0.10.x` (violation photo) |
| **Signature** | `signature ^5.x` |
| **Firebase** | Auth, Firestore (realtime), FCM |
| **Timer** | `dart:async` (QR refresh countdown) |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Dynamic QR with HMAC**: QR payload được ký HMAC-SHA256 với server secret; giám thị app verify chữ ký với key được tải khi download roster — hoạt động offline.
2. **QR Expiry Enforcement**: App sinh viên dùng Timer 5 phút regenerate QR (với `issuedAt` mới); giám thị app check `expiresAt > DateTime.now()` trước khi accept.
3. **Offline-First Roster**: Toàn bộ danh sách sinh viên + sơ đồ chỗ ngồi của phòng được tải vào SQLite trước khi thi bắt đầu (khi có WiFi); không cần mạng trong buổi thi.
4. **Real-time Seat Map**: Firestore `attendance_records` listener → update `room.presentCount` và map màu sắc từng ô ghế.
5. **Violation FCM Priority**: Biên bản vi phạm trigger Cloud Function → gửi FCM `priority: high` tới thiết bị Ban Thanh tra, bất kể app foreground/background.
