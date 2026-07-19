# BTL15 - WarehousePro
## Quản lý Kho vận Xuất Nhập Tồn Ngoại tuyến Tốc độ cao

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏗️ Industrial & Safety  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Thủ kho / Nhân viên Lái xe nâng (Mobile App)

#### User Story 1: Quét mã vạch hàng loạt tốc độ cao offline
> *Là thủ kho, tôi muốn quét mã vạch liên tục hàng trăm sản phẩm trong kho không có sóng mà không bị delay, để hoàn thành kiểm kê nhanh nhất có thể.*

**Acceptance Criteria:**
- WHEN thủ kho mở chế độ "Quét liên tục", THEN camera scanner hoạt động không cần nhấn nút; tự động nhận diện và ghi nhận mã vạch kế tiếp ngay sau khi xử lý mã trước.
- WHEN quét thành công, THEN âm thanh beep + thông tin sản phẩm (tên, mã, tồn hiện tại) flash lên trong 1 giây trước khi sẵn sàng quét tiếp.
- THEN tất cả dữ liệu ghi vào SQLite cục bộ, không cần mạng.
- THEN tốc độ xử lý ≥ 5 sản phẩm/giây không bị lag.

#### User Story 2: Nhập kho và xuất kho
> *Là thủ kho, tôi muốn ghi nhận phiếu nhập kho hoặc xuất kho bằng cách quét mã từng sản phẩm, để tồn kho cục bộ luôn chính xác.*

**Acceptance Criteria:**
- WHEN thủ kho tạo phiếu nhập kho, THEN quét hoặc tìm kiếm từng sản phẩm, nhập số lượng nhận thực tế.
- WHEN lưu phiếu, THEN `product.localStock += quantity` trong SQLite ngay lập tức.
- WHEN tạo phiếu xuất kho, THEN tương tự với `localStock -= quantity`.
- IF số lượng xuất > tồn kho cục bộ, THEN cảnh báo đỏ "Tồn kho không đủ: còn [X], cần [Y]".

#### User Story 3: Đồng bộ tự động khi ra khỏi kho
> *Là thủ kho, tôi muốn dữ liệu tự động đồng bộ lên server khi điện thoại có mạng WiFi, để kế toán thấy số liệu mới nhất.*

**Acceptance Criteria:**
- WHEN thiết bị kết nối mạng, THEN SyncService tự động đẩy tất cả phiếu `sync_status = pending` lên Firestore.
- WHEN đồng bộ xong, THEN thông báo "Đã đồng bộ X phiếu lúc [giờ]".
- WHEN đồng bộ xong, THEN pull tồn kho mới nhất từ server xuống SQLite (giải quyết lệch do phiếu của người khác).

#### User Story 4: Kiểm kê nhanh theo vị trí kho
> *Là nhân viên kiểm kê, tôi muốn kiểm đếm tồn kho thực tế từng vị trí kho và so sánh với sổ sách, để phát hiện hàng mất hoặc đặt sai vị trí.*

**Acceptance Criteria:**
- WHEN chọn khu vực kho (A1, B2...), THEN app hiển thị danh sách sản phẩm theo sổ sách tại vị trí đó.
- WHEN quét mã sản phẩm thực tế, THEN đánh dấu sản phẩm và nhập số lượng đếm được.
- WHEN hoàn thành khu vực, THEN app tự tổng hợp: sản phẩm khớp (xanh), dư (xanh nhạt), thiếu (đỏ), không trong sổ sách (vàng).

---

### 1.2 Phân hệ Kế toán Trưởng Kho (Web Admin)

#### User Story 5: Xem bảng đối soát xuất nhập tồn tức thì
> *Là kế toán kho, tôi muốn xem bảng tổng hợp xuất nhập tồn realtime theo ngày/tháng, để đối chiếu với sổ sách kế toán.*

**Acceptance Criteria:**
- WHEN mở Web Admin, THEN bảng xuất nhập tồn hiển thị mỗi sản phẩm: tồn đầu kỳ, tổng nhập, tổng xuất, tồn cuối kỳ.
- WHEN lọc theo khoảng thời gian, THEN bảng cập nhật ngay không reload.
- WHEN hàng có lệch tồn (thực tế vs sổ sách), THEN bôi đỏ để kế toán chú ý.

#### User Story 6: Xuất báo cáo Excel và tạo lệnh xuất hàng
> *Là kế toán, tôi muốn xuất báo cáo tồn kho ra Excel và tạo lệnh xuất hàng điện tử gửi xuống kho, để không dùng giấy tờ.*

**Acceptance Criteria:**
- WHEN nhấn "Xuất Excel", THEN file .xlsx download về máy với định dạng chuẩn: mã hàng, tên, ĐVT, tồn đầu, nhập, xuất, tồn cuối.
- WHEN kế toán tạo lệnh xuất hàng, THEN nhập: khách hàng, danh sách sản phẩm + số lượng, ngày xuất.
- WHEN lệnh được gửi, THEN thủ kho nhận FCM và thấy lệnh trong app để thực hiện.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Scan Speed** | ≥ 5 mã vạch/giây không lag (continuous scan mode) |
| **Offline Capacity** | SQLite xử lý tốt 100,000 sản phẩm không chậm |
| **Sync Reliability** | Zero data loss khi sync; transaction-safe |
| **Barcode Support** | EAN-13, EAN-8, Code 128, QR Code, DataMatrix |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                   WAREHOUSEPRO SYSTEM                         │
├─────────────────────┬────────────────────────────────────────┤
│  Mobile App         │  Web Admin + Firebase                   │
│  (Offline-first)    │                                         │
│                     │  Firestore:                             │
│  High-speed         │  - products (master catalog)            │
│  Barcode Scanner    │  - stock_transactions                   │
│  (ML Kit / ZXing)   │  - inventory_snapshots                  │
│                     │  - picking_orders (lệnh xuất)           │
│  SQLite DB          │                                         │
│  (products,         │  Web:                                   │
│   transactions,     │  - Stock Report Table                   │
│   pending_sync)     │  - Excel Export                        │
│                     │  - Picking Order Management             │
│  Background Sync    │                                         │
│  (Connectivity)     │                                         │
└─────────────────────┴────────────────────────────────────────┘

Offline-Online Sync Flow:
1. All writes → SQLite (localStock updated immediately)
2. SyncService monitors connectivity
3. On connect: push pending transactions to Firestore (batch write)
4. After push: pull latest product master + stock adjustments from server
5. Reconcile: if server stock ≠ local stock → flag discrepancy for review
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Product (Sản phẩm)
```dart
class Product {
  final String id;
  final String barcode;           // EAN/Code128
  final String name;
  final String unit;              // 'cái' | 'kg' | 'thùng'
  final String category;
  final String warehouseLocation; // Vị trí kho: 'A1-01'
  final int localStock;           // Tồn kho cục bộ (SQLite)
  final int serverStock;          // Tồn kho server (sau sync)
  final DateTime lastSyncAt;
}
```

### Entity: StockTransaction (Giao dịch kho)
```dart
class StockTransaction {
  final String id;
  final String type;              // 'import' | 'export' | 'adjustment'
  final String voucherId;         // Mã phiếu
  final String productId;
  final String productBarcode;
  final String productName;
  final int quantity;             // Dương = nhập, Âm = xuất
  final String performedBy;
  final String? reference;        // Số hóa đơn, lệnh xuất...
  final String syncStatus;        // 'pending' | 'synced'
  final DateTime createdAt;
}
```

### Entity: PickingOrder (Lệnh xuất hàng)
```dart
class PickingOrder {
  final String id;
  final String customerName;
  final List<PickingItem> items;
  final String status;            // 'pending' | 'in_progress' | 'completed'
  final String? warehousemanId;
  final DateTime requestedDate;
  final DateTime? completedAt;
}

class PickingItem {
  final String productId;
  final String productName;
  final int requestedQuantity;
  final int? pickedQuantity;
  final bool isShortage;
}
```

### Entity: StockCount (Phiếu kiểm kê)
```dart
class StockCount {
  final String id;
  final String location;           // Khu vực kho
  final String performedBy;
  final List<CountItem> items;
  final DateTime performedAt;
  final String status;             // 'draft' | 'submitted'
}

class CountItem {
  final String productId;
  final int bookStock;             // Tồn theo sổ sách
  final int actualCount;           // Thực tế đếm được
  final int difference;            // = actualCount - bookStock
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Login
    └── Warehouse Dashboard
            ├── Trạng thái đồng bộ (pending count badge)
            ├── [Nút] Nhập kho
            │       ├── Tạo phiếu nhập → Quét mã + nhập SL → Lưu
            ├── [Nút] Xuất kho
            │       ├── Tạo phiếu xuất / Chọn lệnh xuất → Quét + confirm
            ├── [Nút] Quét hàng loạt (kiểm kê)
            │       ├── Chọn khu vực → Continuous scan → So sánh
            ├── Tra cứu sản phẩm
            │       └── Barcode search / Text search → Stock detail
            └── [Nút] Đồng bộ ngay
```

### Web Admin Flow:
```
Login
    └── Inventory Dashboard
            ├── Stock Overview Table (realtime)
            │       ├── Search, Filter by category/location
            │       └── Click row: Transaction history
            ├── Stock In/Out Reports
            │       └── Date filter + Export Excel
            ├── Picking Orders
            │       ├── Tạo lệnh xuất → Gửi kho
            │       └── Status: Pending / In Progress / Done
            └── Discrepancy Report (hàng lệch tồn)
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Barcode Scanner** | `mobile_scanner ^3.x` (ZXing based, continuous mode) |
| **Local Database** | `sqflite ^2.x` + WAL mode (Write-Ahead Logging) |
| **Sync** | `connectivity_plus ^5.x` + custom SyncService |
| **Firebase** | Auth, Firestore (batch writes) |
| **Export Excel** | `excel ^4.x` |
| **Push Notification** | `firebase_messaging ^14.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **High-Speed Scanning**: Dùng `MobileScannerController` với `autoStart=true` và `detectionSpeed=DetectionSpeed.normal`; debounce 300ms để tránh double-scan cùng mã.
2. **SQLite WAL Mode**: Bật `PRAGMA journal_mode=WAL` để read/write không block nhau, cải thiện tốc độ concurrent operations.
3. **Batch Sync**: Gom tất cả pending transactions thành một Firestore `WriteBatch` (max 500 ops/batch), không gửi từng cái một để tiết kiệm writes quota.
4. **Stock Reconciliation**: Sau sync, so sánh `localStock` với `serverStock` cho từng sản phẩm; nếu khác nhau → tạo `discrepancy_record` để kế toán review.
5. **Picking Order Workflow**: Lệnh xuất hàng gồm nhiều sản phẩm → thủ kho quét lần lượt từng sản phẩm trong lệnh → app tick hoàn thành từng dòng → khi tất cả tick xong → complete order.
