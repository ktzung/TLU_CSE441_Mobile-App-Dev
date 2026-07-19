# BTL28 - EventFest
## Điều phối Sự kiện Lễ hội Âm nhạc Ngoài trời

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏞️ Smart Tourism & Heritage  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Khán giả (Mobile App)

#### User Story 1: Mua vé và check-in sự kiện
> *Là khán giả muốn tham dự lễ hội, tôi muốn mua vé online và check-in bằng QR khi vào cổng, để không cần xếp hàng in vé giấy.*

**Acceptance Criteria:**
- WHEN khán giả mua vé, THEN chọn loại vé (Thường / VIP / Đứng / Ngồi), thanh toán giả lập, nhận e-Ticket với QR code.
- WHEN khán giả đến cổng, THEN nhân viên quét QR bằng app → xác nhận hợp lệ → đánh dấu "Đã vào".
- THEN QR chỉ hợp lệ 1 lần (idempotent check-in).

#### User Story 2: Mua đồ ăn/nước uống tại quầy offline
> *Là khán giả đang trong sự kiện khi 4G bị nghẽn, tôi muốn thanh toán mua nước tại quầy bằng QR ví đã nạp sẵn, mà không cần kết nối internet.*

**Acceptance Criteria:**
- WHEN khán giả nạp tiền vào "Ví lễ hội" trước sự kiện khi có WiFi, THEN balance lưu trong app (cả local SQLite và Firebase).
- WHEN khán giả mua hàng tại quầy, THEN quầy hiển thị QR thanh toán → khán giả quét → trừ tiền từ ví local ngay (offline transaction).
- WHEN có kết nối, THEN ví đồng bộ lên Firebase; nếu balance âm (conflict), khán giả phải nạp thêm.

#### User Story 3: Xem lịch biểu diễn và bản đồ sân khấu
> *Là khán giả, tôi muốn xem lịch các ban nhạc biểu diễn và vị trí sân khấu, để không bỏ lỡ tiết mục yêu thích.*

**Acceptance Criteria:**
- WHEN mở app, THEN schedule hiển thị dạng timeline: từng sân khấu là một hàng ngang, thời gian là trục dọc.
- WHEN tap vào set biểu diễn, THEN xem: tên nghệ sĩ, thể loại, sân khấu, giờ bắt đầu/kết thúc, mô tả.
- WHEN đặt "Nhắc nhở", THEN FCM nhắc 15 phút trước khi bắt đầu.

---

### 1.2 Phân hệ Nhân viên Soát vé / Bán hàng (Mobile App)

#### User Story 4: Soát vé tại cổng
> *Là nhân viên soát vé, tôi muốn quét QR vé của khán giả nhanh, để không gây tắc nghẽn ở cổng.*

**Acceptance Criteria:**
- WHEN nhân viên quét QR, THEN trong 1 giây: xác nhận hợp lệ (xanh) hoặc từ chối (đỏ + lý do: Vé giả / Đã dùng / Sai khu vực).
- THEN soát vé hoạt động offline với danh sách vé được tải sẵn vào SQLite.

#### User Story 5: Nhận thanh toán QR ví lễ hội
> *Là nhân viên bán hàng, tôi muốn hiển thị QR thanh toán cho khách quét, để thu tiền mà không cần mạng internet.*

**Acceptance Criteria:**
- WHEN nhân viên nhập số tiền và nhấn "Tạo QR thanh toán", THEN QR payment code xuất hiện to rõ trên màn hình.
- WHEN khán giả quét, THEN giao dịch offline trong app khán giả; nhân viên nhận xác nhận âm thanh beep.
- WHEN có mạng, THEN sync giao dịch lên Firebase để đối soát cuối ngày.

---

### 1.3 Phân hệ Ban Tổ chức Sự kiện (Web Dashboard)

#### User Story 6: Giám sát số lượng người và an ninh
> *Là ban tổ chức, tôi muốn theo dõi số lượng khán giả đã vào theo từng cổng và tổng thể, để đảm bảo không vượt công suất an toàn.*

**Acceptance Criteria:**
- WHEN mở Web, THEN KPI dashboard: Tổng đã check-in, Capacity % (e.g. 7,000/10,000), Check-in rate/phút, Phân bổ theo khu vực.
- WHEN capacity vượt 90%, THEN banner cảnh báo vàng "Sắp đầy" và dừng bán vé additional.
- WHEN vượt 100%, THEN alert đỏ + FCM tới đội an ninh.

#### User Story 7: Quản lý lịch biểu diễn và sân khấu
> *Là điều phối viên sân khấu, tôi muốn cập nhật lịch biểu diễn realtime từ Web khi có thay đổi last-minute, để app của khán giả cập nhật ngay.*

**Acceptance Criteria:**
- WHEN điều phối viên sửa lịch, THEN app của tất cả khán giả cập nhật trong vòng 1 phút (Firestore realtime).
- WHEN có thay đổi quan trọng (nghệ sĩ bị hủy), THEN gửi FCM broadcast tới tất cả người có vé hôm đó.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Offline Ticketing** | Soát vé offline cho 50,000 vé không chậm |
| **Payment Throughput** | 100 giao dịch ví/phút tại quầy đông nhất |
| **QR Scan Speed** | Soát vé 1 người/giây (throughput tại cổng) |
| **Wallet Sync** | Đồng bộ ví trong ≤ 10 giây khi có mạng |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    EVENTFEST SYSTEM                           │
├────────────────────┬─────────────────────────────────────────┤
│  Mobile Apps       │  Organizer Web + Firebase                │
│  (Guest + Staff)   │                                          │
│                    │  Firestore:                              │
│  Guest:            │  - events                               │
│  - Ticket QR       │  - tickets (batch pre-loaded)           │
│  - Offline Wallet  │  - checkins                             │
│  - Schedule view   │  - wallet_transactions                  │
│  - FCM reminders   │  - schedules (realtime)                 │
│                    │                                          │
│  Staff:            │  SQLite (Staff devices):                │
│  - QR Validator    │  - tickets snapshot (offline)           │
│  - Payment QR gen  │  - pending_transactions                 │
│                    │                                          │
│                    │  Web: Dashboard + Schedule CMS          │
└────────────────────┴─────────────────────────────────────────┘

Offline Wallet Design:
- Guest top-up → Firebase updates wallet.balance
- Guest device caches wallet.balance in SQLite
- Offline purchase → SQLite balance check → if ok → deduct locally + queue transaction
- Staff device shows payment QR (offline: just display amount + staffId QR)
- Sync on reconnect: replay queued transactions → Firebase validates
- If balance goes negative → flag for reconciliation
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Ticket (Vé)
```dart
class Ticket {
  final String id;
  final String eventId;
  final String guestId;
  final String ticketType;         // 'general' | 'vip' | 'standing' | 'seated'
  final String zone;               // Khu vực vào
  final String qrCode;             // Encoded ticket data + HMAC
  final String status;             // 'valid' | 'used' | 'cancelled' | 'refunded'
  final DateTime purchasedAt;
  final DateTime? checkedInAt;
  final String? checkedInGateId;
}
```

### Entity: EventWallet (Ví lễ hội)
```dart
class EventWallet {
  final String id;
  final String guestId;
  final String eventId;
  final double balance;
  final double localBalance;       // Offline balance (SQLite only)
  final List<WalletTransaction> pendingTransactions; // Chờ sync
}

class WalletTransaction {
  final String id;
  final double amount;             // Âm = chi tiêu, Dương = nạp
  final String description;
  final String vendorId;
  final bool isSynced;
  final DateTime createdAt;
}
```

### Entity: Performance (Tiết mục)
```dart
class Performance {
  final String id;
  final String eventId;
  final String stageId;
  final String artistName;
  final String genre;
  final DateTime startTime;
  final DateTime endTime;
  final String description;
  final String? imageUrl;
  final bool isCancelled;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Guest App Flow:
```
Login
    └── Event Home
            ├── [Vé của tôi] → QR display
            ├── Schedule (Timeline view)
            │       └── Performance detail → Set Reminder
            ├── [Ví lễ hội]
            │       ├── Số dư hiện tại
            │       ├── Nạp tiền (trước sự kiện, khi có mạng)
            │       └── Lịch sử giao dịch
            ├── Bản đồ sân khấu
            └── Tin tức sự kiện
```

### Staff App Flow:
```
Login (Staff account)
    └── Staff Mode
            ├── [Gate Staff] Soát vé
            │       └── Continuous QR scan → Green/Red
            └── [Vendor Staff] Bán hàng
                    ├── Nhập số tiền
                    └── Hiển thị QR thanh toán
```

### Organizer Web Dashboard:
```
Login
    └── Event Control Room
            ├── Live Attendance Dashboard
            │       ├── KPI: Total in / Capacity %
            │       ├── Gate-by-gate checkin rate chart
            │       └── Crowd density alert
            ├── Schedule Management
            │       └── CRUD performances (realtime push)
            ├── Revenue Dashboard
            │       ├── Ticket sales by type
            │       └── Wallet transactions by vendor
            └── Announcements (broadcast FCM)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **QR Scanner** | `mobile_scanner ^3.x` (continuous, fast mode) |
| **QR Generator** | `qr_flutter ^4.x` |
| **Timeline Schedule** | Custom `TimelineWidget` (CustomPainter) |
| **Offline Wallet** | `sqflite ^2.x` + `HMAC` verification |
| **Firebase** | Auth, Firestore (realtime), FCM |
| **Charts** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Pre-loaded Ticket Snapshot**: Trước khi sự kiện bắt đầu, toàn bộ vé hợp lệ được export JSON và tải vào SQLite của thiết bị soát vé — offline validation không cần Firebase.
2. **Ticket QR with HMAC**: QR = `base64(ticketId + eventId + zone + HMAC)`. Staff app verify HMAC offline → đủ tin cậy mà không cần server.
3. **Offline Wallet Double-Spend Prevention**: Deduct balance trong SQLite transaction (ACID); nếu balance < amount → reject offline. Khi sync, server verify total deductions ≤ total topups.
4. **Idempotent Check-in**: Mỗi ticket chỉ 1 check-in record (Firestore doc ID = ticketId). Nếu offline rồi sync, `setDoc` with `merge: false` sẽ fail nếu đã tồn tại — tránh double entry.
5. **Schedule Realtime Push**: Firestore `snapshots()` on `performances` collection → khi organizer update → tất cả guest apps cập nhật ngay không cần polling.
