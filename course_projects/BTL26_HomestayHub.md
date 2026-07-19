# BTL26 - HomestayHub
## Quản trị Homestay Dựa trên Cộng đồng & Trải nghiệm Bản địa

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏞️ Smart Tourism & Heritage  
**Nền tảng:** Web + Mobile App  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Du khách (Mobile/Web)

#### User Story 1: Tìm và đặt phòng homestay
> *Là du khách muốn trải nghiệm văn hóa địa phương, tôi muốn tìm và đặt phòng homestay theo khu vực và ngày, để có nơi ở đã xác nhận trước khi đi.*

**Acceptance Criteria:**
- WHEN du khách tìm kiếm, THEN lọc được: tỉnh/huyện, ngày check-in/check-out, số khách, loại phòng.
- WHEN xem homestay, THEN thấy: ảnh, mô tả, tiện nghi, giá/đêm, rating, vị trí bản đồ, lịch trống (calendar).
- WHEN đặt phòng, THEN chọn ngày → xác nhận → giao dịch thanh toán giả lập → nhận e-Booking confirmation với mã QR.

#### User Story 2: Đặt trải nghiệm bản địa
> *Là du khách, tôi muốn đặt các "Trải nghiệm" như đan lát, hái chè, nấu ăn cùng người dân địa phương, ngoài việc đặt phòng.*

**Acceptance Criteria:**
- WHEN du khách xem "Trải nghiệm", THEN danh sách các hoạt động với: tên, mô tả, thời lượng, số người tối đa, giá/người.
- WHEN đặt trải nghiệm, THEN chọn ngày, số người, thanh toán → nhận confirmation.
- WHEN đặt cả phòng + trải nghiệm, THEN hiển thị itinerary tổng hợp.

#### User Story 3: Đánh giá sau khi rời khỏi
> *Là du khách, tôi muốn để lại đánh giá và điểm rating sau chuyến đi, để giúp du khách khác quyết định và khuyến khích chủ homestay cải thiện.*

**Acceptance Criteria:**
- WHEN booking kết thúc, THEN FCM nhắc du khách "Hãy chia sẻ trải nghiệm của bạn về [Tên homestay]".
- WHEN đánh giá, THEN chấm điểm 1-5 sao (5 tiêu chí: Vệ sinh, Không khí, Chủ nhà, Vị trí, Giá trị) + nhận xét văn bản.

---

### 1.2 Phân hệ Chủ Homestay Người Bản địa (Mobile App - UI đơn giản)

#### User Story 4: Nhận và xác nhận đặt phòng
> *Là chủ homestay người H'Mông ít quen công nghệ, tôi muốn nhận thông báo đặt phòng và xác nhận bằng 1-2 nút bấm, không cần điều hướng phức tạp.*

**Acceptance Criteria:**
- WHEN có đặt phòng mới, THEN FCM phát âm thanh lớn + thông báo fullscreen với: tên khách, ngày đến/đi, số người, số tiền.
- WHEN chủ nhà nhấn "Xác nhận", THEN booking status = confirmed, khách nhận FCM.
- WHEN nhấn "Từ chối", THEN nhập lý do đơn giản (dropdown: Phòng bận / Vắng nhà / Khác) → khách nhận FCM từ chối.
- THEN giao diện: chữ to, màu sắc tương phản cao, tối đa 3-4 nút trên màn hình chính.

#### User Story 5: Báo cáo dọn phòng xong
> *Là chủ homestay, sau khi dọn phòng xong, tôi muốn bấm một nút để báo phòng sẵn sàng đón khách tiếp theo, để quản lý tình trạng phòng.*

**Acceptance Criteria:**
- WHEN chủ nhà nhấn "Phòng đã dọn xong", THEN room status = available và hiển thị lại trên lịch của du khách.
- THEN thao tác này chỉ được thực hiện sau khi booking trước đã checkout.

---

### 1.3 Phân hệ Hợp tác xã Du lịch (Web Admin)

#### User Story 6: Quản lý doanh thu và chia tiền hàng tháng
> *Là kế toán HTX du lịch, tôi muốn xem tổng doanh thu của tất cả homestay thành viên và tính toán chia tiền cuối tháng, để thanh toán minh bạch.*

**Acceptance Criteria:**
- WHEN mở Web, THEN bảng tổng hợp: tên chủ homestay, số đêm đã đặt, tổng doanh thu gộp, phí nền tảng (10%), tiền thực nhận.
- WHEN chọn tháng, THEN bảng cập nhật số liệu tháng đó.
- WHEN xuất "Bảng quyết toán", THEN file Excel với từng giao dịch của từng chủ homestay.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Host UI Simplicity** | Chủ homestay hoàn thành confirm/reject ≤ 3 bước |
| **Double Booking** | Atomic booking để tránh 2 khách đặt cùng phòng cùng ngày |
| **Language Support** | App du khách: Việt/Anh; App chủ homestay: Việt + hỗ trợ TTS |
| **Calendar Accuracy** | Lịch trống cập nhật ngay sau khi booking được confirm |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                   HOMESTAYHUB SYSTEM                          │
├────────────────────┬─────────────────────────────────────────┤
│  Mobile Apps       │  Admin Web + Firebase                    │
│  (Guest + Host)    │                                          │
│                    │  Firestore:                              │
│  Guest: Search     │  - homestays                            │
│  Booking flow      │  - rooms                                │
│  Experience book   │  - bookings (atomic)                    │
│  Review            │  - experiences                          │
│                    │  - transactions                         │
│  Host: Big button  │  - reviews                              │
│  Confirm/Reject    │                                          │
│  Room status       │  Cloud Storage: homestay photos         │
│                    │                                          │
│                    │  Web: Revenue dashboard + Settlement     │
└────────────────────┴─────────────────────────────────────────┘
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Homestay
```dart
class Homestay {
  final String id;
  final String hostId;
  final String name;
  final String description;
  final String province;
  final String village;
  final double lat;
  final double lng;
  final List<String> photoUrls;
  final double rating;
  final int reviewCount;
  final List<String> amenities;
}
```

### Entity: Room (Phòng)
```dart
class Room {
  final String id;
  final String homestayId;
  final String name;
  final int maxGuests;
  final double pricePerNight;
  final List<DateTime> blockedDates; // Ngày không cho đặt
}
```

### Entity: Booking
```dart
class Booking {
  final String id;
  final String guestId;
  final String homestayId;
  final String roomId;
  final DateTime checkIn;
  final DateTime checkOut;
  final int guestCount;
  final double totalAmount;
  final String status;         // 'pending' | 'confirmed' | 'rejected' | 'completed' | 'cancelled'
  final String? rejectionReason;
  final String? eBookingQr;
  final DateTime createdAt;
}
```

### Entity: ExperienceBooking (Đặt trải nghiệm)
```dart
class ExperienceBooking {
  final String id;
  final String guestId;
  final String experienceId;
  final DateTime date;
  final int participants;
  final double totalAmount;
  final String status;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Guest App/Web Flow:
```
Login
    └── Khám phá
            ├── Bản đồ homestay (Google Maps pins)
            ├── Danh sách homestay (filter: vùng, giá, rating)
            │       └── Homestay Detail
            │               ├── Ảnh gallery
            │               ├── Phòng + giá + lịch trống
            │               ├── Trải nghiệm đi kèm
            │               ├── Đánh giá khách trước
            │               └── [Đặt ngay] → Booking form → Pay
            └── Bookings của tôi
                    └── e-Booking + QR check-in
```

### Host App Flow (đơn giản):
```
Login → Trang chủ CỰC ĐƠN GIẢN
    ├── [1] Đặt phòng mới (badge số)
    │       └── Fullscreen alert → [Xác nhận] / [Từ chối]
    ├── [2] Lịch phòng (calendar view)
    │       └── Tap ngày → chi tiết booking
    └── [3] Thu nhập tháng này (số tiền lớn)
```

### Admin Web Flow:
```
Login
    └── HTX Dashboard
            ├── Revenue Table (by homestay, by month)
            ├── Settlement Calculation
            │       └── Filter month → Tính chia tiền → Export Excel
            ├── Homestay Applications (duyệt chủ nhà mới)
            └── Experience Catalog Management
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x` |
| **Calendar** | `table_calendar ^3.x` |
| **Image Gallery** | `photo_view ^0.14.x` |
| **TTS (Host App)** | `flutter_tts ^3.x` (đọc thông báo đặt phòng) |
| **Payment Mock** | Custom UI + Firestore Transaction |
| **Firebase** | Auth, Firestore (Transaction booking), Cloud Storage |
| **Excel Export** | `excel ^4.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Atomic Booking + Date Block**: Firestore Transaction: check room dates không conflict → create booking → add `checkIn to checkOut` vào `room.blockedDates`.
2. **Calendar Availability**: Query `bookings where roomId = X AND status in ['confirmed'] AND checkIn <= targetDate <= checkOut` để generate blocked dates cho calendar display.
3. **Host TTS Notification**: Khi FCM đến thiết bị chủ homestay → `flutter_tts.speak("Có khách đặt phòng từ [ngày] đến [ngày], ${guestCount} người")` → không cần đọc màn hình.
4. **Commission Calculation**: Cloud Function on booking.status = 'completed' → `transaction.hostRevenue = totalAmount * 0.9; transaction.platformFee = totalAmount * 0.1`.
5. **Host UI Simplicity Test**: Measure task completion rate: chủ homestay confirm booking trong < 30 giây (KPI của nhóm QA).
