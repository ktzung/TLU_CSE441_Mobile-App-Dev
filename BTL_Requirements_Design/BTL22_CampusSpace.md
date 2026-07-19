# BTL22 - CampusSpace
## Điều phối Không gian Học tập & Mượn Phòng thực hành

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🎓 EdTech & Smart Campus  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Sinh viên / Câu lạc bộ (Mobile App)

#### User Story 1: Xem lịch trống và đặt phòng
> *Là trưởng CLB, tôi muốn xem lịch trống của các phòng học nhóm và đặt phòng cho buổi sinh hoạt, để không phải đến phòng CTSV xếp hàng.*

**Acceptance Criteria:**
- WHEN sinh viên mở "Đặt phòng", THEN chọn ngày → danh sách phòng với Timeline view (dải thời gian 6h-22h), ô trống màu xanh, ô đã đặt màu xám.
- WHEN tap vào ô trống, THEN form đặt phòng: tên sự kiện, số người tham dự, mục đích sử dụng, ghi chú yêu cầu thiết bị.
- WHEN gửi, THEN yêu cầu vào hàng chờ duyệt của Ban Quản lý.
- WHEN được duyệt, THEN FCM thông báo kèm e-Ticket có mã QR.
- IF phòng được duyệt nhưng sinh viên hủy trước 2 giờ, THEN hủy miễn phí; sau đó bị ghi nhận "Hủy muộn".

#### User Story 2: Nhận và sử dụng e-Ticket
> *Là sinh viên, tôi muốn trình e-Ticket QR cho bảo vệ để nhận khóa phòng mà không cần ký sổ giấy.*

**Acceptance Criteria:**
- WHEN sinh viên nhấn "Vé của tôi", THEN thấy danh sách vé sắp tới và đã qua.
- WHEN mở vé active, THEN QR code lớn hiển thị để bảo vệ quét.
- THEN vé chỉ active trong ± 30 phút quanh giờ đặt (trước 30 phút đến sau 30 phút kết thúc).

---

### 1.2 Phân hệ Ban Quản lý Giảng đường (Web Admin)

#### User Story 3: Duyệt yêu cầu mượn phòng
> *Là cán bộ quản lý giảng đường, tôi muốn xem danh sách yêu cầu và duyệt/từ chối nhanh trên Web, để không mất nhiều thời gian xử lý.*

**Acceptance Criteria:**
- WHEN mở Web, THEN hàng chờ duyệt hiển thị: tên người đặt, phòng, thời gian, mục đích, số người.
- WHEN click vào yêu cầu, THEN xem thêm: lịch sử đặt phòng của người đó (có hủy muộn không?).
- WHEN duyệt, THEN e-Ticket tự động tạo và gửi FCM cho người đặt.
- WHEN từ chối, THEN nhập lý do → sinh viên nhận FCM từ chối kèm lý do.

#### User Story 4: Quản lý danh sách phòng và thiết bị
> *Là cán bộ, tôi muốn quản lý danh sách phòng học nhóm với thông tin sức chứa và thiết bị, để sinh viên chọn đúng phòng phù hợp nhu cầu.*

**Acceptance Criteria:**
- WHEN cán bộ thêm phòng mới, THEN nhập: tên phòng, tòa nhà, tầng, sức chứa (người), danh sách thiết bị (máy chiếu / TV / máy tính / bảng từ).
- WHEN cán bộ đặt phòng trong bảo trì, THEN slot của phòng đó khóa, không cho đặt.

---

### 1.3 Phân hệ Bảo vệ Tòa nhà (Mobile App)

#### User Story 5: Quét QR nhận phòng và nghiệm thu
> *Là bảo vệ, tôi muốn quét QR e-Ticket của sinh viên khi nhận phòng và khi trả phòng, để kiểm soát và xác nhận thiết bị đầy đủ.*

**Acceptance Criteria:**
- WHEN bảo vệ quét QR e-Ticket, THEN app xác nhận hợp lệ, hiển thị: tên người đặt, phòng, thời gian, danh sách thiết bị cần bàn giao.
- WHEN bảo vệ tick "Đã bàn giao thiết bị", THEN ghi nhận check-in.
- WHEN sinh viên trả phòng, THEN bảo vệ quét lại QR → tick từng thiết bị đã thu lại → "Nghiệm thu xong" → đóng booking.
- IF thiết bị bị thiếu, THEN bảo vệ ghi chú "Thiếu [X]" và báo cáo lên Web Admin.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Double Booking** | Atomic slot reservation để không xảy ra đặt cùng slot 2 người |
| **QR Validity** | e-Ticket QR chỉ hoạt động trong window ± 30 phút |
| **Notification** | Duyệt/từ chối gửi FCM trong ≤ 30 giây |
| **Timeline View** | Timeline phòng render mượt khi có 50 phòng |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                   CAMPUSSPACE SYSTEM                          │
├────────────────┬────────────────┬────────────────────────────┤
│ Student Mobile │ Guard Mobile   │ Admin Web + Firebase        │
│                │                │                             │
│ Timeline view  │ QR Scanner     │ Firestore:                  │
│ Booking form   │ Check-in logic │ - rooms                     │
│ e-Ticket (QR)  │ Equipment list │ - bookings                  │
│ Notifications  │ Return audit   │ - equipment                 │
│                │                │ - users (students)          │
│                │                │                             │
│                │                │ Web: Approval queue +       │
│                │                │ Calendar view + CRUD rooms  │
└────────────────┴────────────────┴────────────────────────────┘

e-Ticket QR Security:
ticket_payload = {
  bookingId, roomId, studentId,
  validFrom: bookingStartTime - 30min,
  validUntil: bookingEndTime + 30min,
  hmac: HMAC(bookingId + studentId + validFrom, SECRET)
}

Guard validation:
1. Decode QR
2. Verify HMAC
3. Check now() between validFrom and validUntil
4. Check booking.status = 'approved'
→ Pass all: Show equipment checklist
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Room (Phòng)
```dart
class Room {
  final String id;
  final String name;
  final String building;
  final int floor;
  final int capacity;
  final List<String> equipment;    // ['projector', 'tv', 'whiteboard']
  final bool isActive;
  final String? maintenanceNote;
}
```

### Entity: Booking (Đặt phòng)
```dart
class Booking {
  final String id;
  final String roomId;
  final String studentId;
  final String studentName;
  final String purpose;
  final int attendeeCount;
  final DateTime startTime;
  final DateTime endTime;
  final String status;             // 'pending' | 'approved' | 'rejected' | 'active' | 'completed' | 'cancelled'
  final String? rejectionReason;
  final String? eTicketQr;         // Generated after approval
  final String? checkInBy;         // Guard ID
  final DateTime? checkInAt;
  final DateTime? checkOutAt;
  final bool hasEquipmentIssue;
  final String? equipmentIssueNote;
  final DateTime requestedAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Student App Flow:
```
Login
    └── Home
            ├── Vé đang active (nếu có)
            ├── [Tab] Đặt phòng
            │       ├── Chọn ngày (date picker)
            │       ├── Chọn loại phòng (học nhóm / seminar / lab)
            │       └── Timeline view các phòng
            │               └── Tap slot trống → Booking form → Submit
            ├── [Tab] Vé của tôi
            │       ├── Upcoming (có QR)
            │       └── History
            └── [Tab] Thông báo
```

### Web Admin Flow:
```
Login
    └── Space Management
            ├── Approval Queue
            │       └── Quick approve/reject with reason
            ├── Room Calendar (all rooms timeline view)
            │       └── See all bookings across rooms
            ├── Room Management (CRUD + equipment)
            └── Booking Analytics (peak hours, popular rooms)
```

### Guard App Flow:
```
Login (Guard account)
    └── Today's Activity
            ├── [Nút] Scan QR check-in/check-out
            │       └── Booking detail + Equipment checklist
            └── Recent scans log
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **QR Generator** | `qr_flutter ^4.x` |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **Timeline View** | `table_calendar ^3.x` + custom `TimelineWidget` |
| **HMAC** | `crypto ^3.x` |
| **Firebase** | Auth, Firestore (Transactions for atomic booking), FCM |
| **Push Notification** | `firebase_messaging ^14.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Atomic Slot Booking**: Firestore Transaction check `booking.status = null` cho `roomId + date + timeSlot` trước khi tạo booking mới — tránh double booking.
2. **Timeline View Custom Widget**: Vẽ `CustomPainter` Timeline 6h-22h; mỗi phòng một hàng, booking hiển thị dải màu theo giờ.
3. **e-Ticket QR với Time Window**: Guard app check `DateTime.now().isAfter(validFrom) && DateTime.now().isBefore(validUntil)` — không cần server call để validate.
4. **Conflict Detection**: Trước khi hiển thị slot trống, query Firestore để loại trừ slots đã có booking `status in ['approved', 'pending']` trong ngày/phòng đó.
5. **Late Cancellation Tracking**: Cloud Function on booking.status = 'cancelled' → check if cancelled within 2 hours of start → update `user.lateCancellationCount++`.
