# BTL30 - LocalMarket
## Sàn Giao thương Nông sản Sỉ Chợ Đầu Mối

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🛒 Rural E-Commerce & Sharing Economy  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Chủ vườn (Mobile App)

#### User Story 1: Đăng giá bán nông sản theo ngày
> *Là chủ vườn, tôi muốn cập nhật giá bán và số lượng nông sản mỗi ngày, để thương lái biết tôi có hàng gì và báo giá trực tiếp thay vì qua điện thoại.*

**Acceptance Criteria:**
- WHEN chủ vườn mở "Cập nhật giá hàng", THEN chọn loại nông sản từ danh sách chuẩn → nhập giá bán (VNĐ/kg), số lượng sẵn có (kg), ngày hàng sẵn sàng.
- WHEN lưu, THEN giá hiển thị trên bảng giá chợ đầu mối cho thương lái xem ngay.
- THEN giá tự động hết hạn sau 24 giờ nếu không được cập nhật lại.

#### User Story 2: Xem giá thị trường và định giá
> *Là chủ vườn, tôi muốn xem giá cùng loại nông sản của các vườn khác trong ngày, để định giá cạnh tranh và không bị thiệt.*

**Acceptance Criteria:**
- WHEN chủ vườn mở "Bảng giá thị trường", THEN thấy bảng: loại nông sản, giá thấp nhất/cao nhất/trung bình của ngày hôm nay.
- WHEN xem biểu đồ lịch sử giá (7 ngày), THEN nhận ra xu hướng giá lên/xuống.

---

### 1.2 Phân hệ Thương lái / Tiểu thương (Mobile/Web)

#### User Story 3: Tra cứu giá và liên hệ chủ vườn
> *Là thương lái chợ đầu mối, tôi muốn xem bảng giá cập nhật mỗi ngày và liên hệ nhanh với chủ vườn có hàng phù hợp, để mua được hàng sớm nhất.*

**Acceptance Criteria:**
- WHEN thương lái mở app lúc 3-4 giờ sáng (giờ chợ đầu mối), THEN bảng giá cập nhật realtime, lọc được theo loại nông sản và khu vực.
- WHEN tap vào một mục, THEN xem: tên chủ vườn, giá, số lượng, địa chỉ vườn, nút gọi điện/nhắn tin trực tiếp.

#### User Story 4: Quản lý sổ công nợ điện tử
> *Là tiểu thương, tôi muốn ghi chép công nợ với từng chủ vườn trên app thay vì sổ giấy dễ rách, để tránh tranh chấp và theo dõi dễ hơn.*

**Acceptance Criteria:**
- WHEN tiểu thương tạo giao dịch công nợ, THEN nhập: tên chủ vườn, số tiền, loại hàng, ngày giao dịch.
- WHEN xem danh sách công nợ, THEN thấy tổng còn nợ với từng đối tác.
- WHEN thanh toán xong, THEN đánh dấu "Đã thanh toán" với ghi chú.
- IF tổng nợ với một chủ vườn > 10 triệu, THEN cảnh báo nhắc nhở "Cần thanh toán sớm".

#### User Story 5: So sánh giá và mua hàng từ nhiều vườn
> *Là thương lái cần mua lớn, tôi muốn so sánh giá từ nhiều chủ vườn cùng lúc và đặt hàng từ nhiều nguồn, để tối ưu chi phí.*

**Acceptance Criteria:**
- WHEN thương lái thêm nông sản vào giỏ so sánh, THEN bảng compare: giá, chất lượng (rating), khoảng cách, tổng tiền theo từng chủ vườn.
- WHEN đặt hàng từ nhiều vườn, THEN tạo nhiều đơn hàng riêng, mỗi đơn tới một chủ vườn.

---

### 1.3 Phân hệ Quản lý Chợ (Web Admin)

#### User Story 6: Quản lý bảng giá tham chiếu
> *Là ban quản lý chợ đầu mối, tôi muốn cập nhật giá tham chiếu chính thức hàng ngày cho từng loại nông sản, để làm cơ sở định giá cho toàn chợ.*

**Acceptance Criteria:**
- WHEN admin mở "Bảng giá chính thức", THEN nhập giá min-max cho từng loại nông sản theo ngày.
- WHEN cập nhật, THEN giá tham chiếu hiển thị riêng trên bảng giá của thương lái.

#### User Story 7: Thống kê giao dịch và xu hướng
> *Là quản lý chợ, tôi muốn xem thống kê khối lượng giao dịch và xu hướng giá hàng tuần, để lập kế hoạch hạ tầng và báo cáo cơ quan.*

**Acceptance Criteria:**
- WHEN mở báo cáo, THEN thấy: tổng khối lượng giao dịch (tấn/ngày), giá trị giao dịch (VNĐ), top nông sản nhiều giao dịch nhất.
- WHEN xuất báo cáo Excel theo tuần, THEN file có đủ dữ liệu theo ngày.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Price Update Speed** | Bảng giá cập nhật cho thương lái trong ≤ 5 giây |
| **Early Morning Load** | App hoạt động tốt lúc 3-5 giờ sáng khi 500 thương lái online |
| **Debt Record Offline** | Ghi công nợ offline, sync khi có mạng |
| **Price Expiry** | Giá tự động hết hạn chính xác sau 24 giờ không lag |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    LOCALMARKET SYSTEM                         │
├────────────────────┬─────────────────────────────────────────┤
│  Mobile Apps       │  Admin Web + Firebase                    │
│  (Farmer + Trader) │                                          │
│                    │  Firestore:                              │
│  Farmer:           │  - price_listings (TTL 24h)             │
│  - Price update    │  - reference_prices (admin)             │
│  - Market view     │  - orders                               │
│                    │  - debt_records                         │
│  Trader:           │  - price_history (daily aggregate)      │
│  - Price board     │                                          │
│  - Debt ledger     │  Cloud Functions:                       │
│  - Compare cart    │  - Auto-expire listings after 24h       │
│  - Orders          │  - Daily price aggregation              │
│                    │                                          │
│                    │  Web: Admin + Reports                    │
└────────────────────┴─────────────────────────────────────────┘

Price Board Realtime:
Firestore `price_listings` collection with compound index on:
(productType, isActive, expiresAt)
Trader listener: .where('isActive', true)
                 .where('expiresAt', isGreaterThan: now)
                 .orderBy('pricePerKg')
→ Real-time updates as farmers update prices

Price Expiry Function:
Cloud Scheduler runs hourly:
Query price_listings where expiresAt < now AND isActive = true
→ batch update isActive = false
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: PriceListing (Bảng giá chủ vườn)
```dart
class PriceListing {
  final String id;
  final String farmerId;
  final String farmerName;
  final String farmerPhone;
  final String province;
  final String district;
  final String productType;        // 'tomato' | 'watermelon' | 'rice' | ...
  final double pricePerKg;         // VNĐ
  final double availableKg;
  final DateTime availableFrom;
  final bool isActive;
  final DateTime expiresAt;        // = createdAt + 24 hours
  final DateTime updatedAt;
}
```

### Entity: DebtRecord (Công nợ)
```dart
class DebtRecord {
  final String id;
  final String traderId;
  final String partnerName;        // Tên chủ vườn (free text)
  final String? partnerPhone;
  final double amount;             // VNĐ - dương = tôi nợ họ, âm = họ nợ tôi
  final String productDescription;
  final String status;             // 'pending' | 'paid'
  final String? notes;
  final String syncStatus;         // 'local' | 'synced'
  final DateTime transactionDate;
}
```

### Entity: MarketOrder (Đơn hàng)
```dart
class MarketOrder {
  final String id;
  final String traderId;
  final String listingId;
  final String farmerId;
  final double quantityKg;
  final double agreedPricePerKg;
  final String status;             // 'pending' | 'confirmed' | 'delivered' | 'cancelled'
  final DateTime orderedAt;
}
```

### Entity: ReferencePriceEntry (Giá tham chiếu chính thức)
```dart
class ReferencePriceEntry {
  final String id;
  final String productType;
  final double minPrice;
  final double maxPrice;
  final DateTime date;
  final String setBy;              // Admin ID
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Farmer App Flow:
```
Login
    └── My Farm Dashboard
            ├── Hàng đang rao bán (active listings)
            ├── [Nút] Cập nhật/Thêm giá hàng
            │       ├── Chọn loại nông sản
            │       ├── Nhập giá + số lượng + ngày sẵn sàng
            │       └── Submit → Active 24 giờ
            ├── Bảng giá thị trường hôm nay
            │       └── So sánh với giá của tôi
            └── Đơn đặt hàng (nếu có)
```

### Trader App/Web Flow:
```
Login
    └── Market Board (Bảng giá chính)
            ├── Filter: loại SP, khu vực, giá
            ├── Live price list (realtime Firestore)
            │       └── Tap item → Chi tiết → Order / Call
            ├── Compare cart
            │       └── Side-by-side so sánh nhiều chủ vườn
            ├── Sổ công nợ
            │       ├── Danh sách đối tác + tổng nợ
            │       ├── [Nút] Ghi giao dịch mới (offline)
            │       └── Chi tiết lịch sử mỗi đối tác
            └── Đơn hàng của tôi
```

### Admin Web Flow:
```
Login
    └── Market Management
            ├── Cập nhật giá tham chiếu hàng ngày
            ├── Farmer listing activity (live)
            ├── Báo cáo thống kê giao dịch
            │       └── Export Excel theo tuần
            └── Quản lý tài khoản (CRUD)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Realtime Board** | Firestore `snapshots()` listener |
| **Offline Debt Ledger** | `sqflite ^2.x` |
| **Charts** | `fl_chart ^0.66.x` (giá lịch sử + volume) |
| **Firebase** | Auth, Firestore (realtime), Functions (expiry) |
| **Export** | `excel ^4.x` |
| **Push Notification** | `firebase_messaging ^14.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Price TTL with expiresAt**: Thay vì dùng Firestore TTL (chưa production-ready), dùng `expiresAt` field + Cloud Scheduler hourly để deactivate expired listings; client-side filter by `expiresAt > now`.
2. **Realtime Price Board**: `collection('price_listings').where('isActive', true).orderBy('pricePerKg')` với `.snapshots()` listener — cập nhật ngay khi farmer update giá.
3. **Offline Debt Ledger**: DebtRecord ghi SQLite trước; `SyncService` upload lên Firestore khi có mạng. Không cần realtime sync vì debt là private data của trader.
4. **Early Morning Load Testing**: Thiết kế Firestore indexes cho compound query (productType + isActive + expiresAt) để đảm bảo performance lúc 3-5h sáng khi nhiều trader online đồng thời.
5. **Price History Aggregation**: Cloud Function chạy 23:00 mỗi ngày → aggregate `price_listings` của ngày đó → tạo `price_history/{date}/{productType}` với min/max/avg → biểu đồ lịch sử đọc từ đây thay vì scan toàn bộ listings.
