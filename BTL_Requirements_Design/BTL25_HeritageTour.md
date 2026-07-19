# BTL25 - HeritageTour
## Hướng dẫn viên Ảo & Khám phá Di tích Lịch sử

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏞️ Smart Tourism & Heritage  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Khách du lịch (Mobile App)

#### User Story 1: Tự động phát audio thuyết minh theo vị trí
> *Là khách du lịch tham quan di tích, tôi muốn nghe thuyết minh tự động khi tôi đến gần từng hiện vật/khu vực, mà không cần nhấn nút hay nhờ hướng dẫn viên.*

**Acceptance Criteria:**
- WHEN du khách bật "Tham quan tự động", THEN app kích hoạt GPS monitoring và Geofencing.
- WHEN du khách bước vào bán kính 10m của một điểm thuyết minh, THEN audio tự động phát (ngôn ngữ theo cài đặt: Việt/Anh/Trung/Nhật).
- WHEN du khách rời khỏi bán kính, THEN audio dừng.
- IF du khách ở trong bán kính của 2 điểm thuyết minh cùng lúc, THEN ưu tiên điểm có bán kính nhỏ hơn (đang đứng gần hơn).
- THEN audio có thể tải sẵn offline trước khi vào khu di tích.

#### User Story 2: Xem mô hình 3D hiện vật
> *Là du khách, tôi muốn hướng camera vào tấm biển QR tại hiện vật để xem mô hình 3D phục dựng trên màn hình, để hình dung rõ hơn về lịch sử.*

**Acceptance Criteria:**
- WHEN du khách quét QR tại hiện vật, THEN app hiển thị mô hình 3D (GLB format) có thể xoay bằng tay bằng cử chỉ pinch/rotate.
- WHEN nhấn "Tìm hiểu thêm", THEN hiển thị card với: tên hiện vật, niên đại, thông tin lịch sử, ảnh so sánh (nguyên gốc và phục dựng).
- THEN model 3D được tải sẵn offline trong bundle app cho 10 hiện vật chính.

#### User Story 3: Xem bản đồ di tích và lên kế hoạch tham quan
> *Là du khách mới đến, tôi muốn xem bản đồ khu di tích với đánh dấu tất cả điểm tham quan, để lập lộ trình không bỏ sót điểm nào.*

**Acceptance Criteria:**
- WHEN du khách mở bản đồ, THEN thấy sơ đồ di tích với các điểm tham quan màu sắc: xanh (chưa ghé), xanh lá (đã nghe audio/quét QR), xám (đang bảo trì).
- WHEN tap vào điểm, THEN xem: tên, ảnh thumbnail, thời gian tham quan ước tính.
- WHEN du khách chọn "Gợi ý lộ trình", THEN app đề xuất thứ tự tham quan tối ưu từ vị trí hiện tại.

---

### 1.2 Phân hệ Ban Quản lý Di tích (Web Dashboard)

#### User Story 4: Xem bản đồ nhiệt lưu lượng du khách real-time
> *Là ban quản lý, tôi muốn xem bản đồ nhiệt du khách đang tập trung ở khu vực nào, để điều phối bảo vệ và nhân viên kịp thời tránh chen chúc.*

**Acceptance Criteria:**
- WHEN mở Web, THEN bản đồ di tích hiển thị heatmap theo lưu lượng người (cập nhật mỗi 2 phút từ GPS opt-in du khách).
- WHEN khu vực có > 50 người trong bán kính 20m, THEN cảnh báo "Quá tải khu [X]" trên Web và FCM gửi tới bảo vệ.

#### User Story 5: Quản lý nội dung thuyết minh và hiện vật
> *Là cán bộ quản lý, tôi muốn thêm/sửa nội dung thuyết minh và thông tin hiện vật từ Web, để cập nhật mà không cần cập nhật app.*

**Acceptance Criteria:**
- WHEN cán bộ thêm điểm thuyết minh mới, THEN nhập: tọa độ GPS, bán kính trigger (m), tên, file audio (vi/en/zh/ja), mô tả, ảnh.
- WHEN lưu, THEN du khách đang dùng app nhận nội dung mới ngay lần tham quan tiếp (no app update needed).

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Geofencing** | Trigger audio trong ≤ 3 giây khi vào bán kính |
| **Offline Audio** | Tải sẵn audio offline (tối đa 50MB/ngôn ngữ) |
| **3D Model Size** | Mỗi model GLB ≤ 5MB để load nhanh |
| **GPS Battery** | Geofencing monitoring không quá 5% pin/giờ |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    HERITAGETOUR SYSTEM                        │
├────────────────────┬─────────────────────────────────────────┤
│  Tourist Mobile    │  Admin Web + Firebase                    │
│                    │                                          │
│  GPS Geofencing    │  Firestore:                              │
│  Audio Player      │  - heritage_sites                       │
│  (offline cache)   │  - tour_points                          │
│  3D Model Viewer   │  - visitor_locations (opt-in)           │
│  QR Scanner        │                                          │
│  Map View          │  Cloud Storage:                          │
│                    │  - audio/{siteId}/{lang}/               │
│                    │  - models/{pointId}.glb                 │
│                    │  - images/                              │
│                    │                                          │
│                    │  Web: Map admin + Content CMS + Heatmap  │
└────────────────────┴─────────────────────────────────────────┘

Geofencing Logic (Mobile):
1. Load all tour_points from Firestore/SQLite cache
2. Every GPS update, calculate distance to each point
3. If distance <= point.radiusMeters AND not already playing:
   → Start audio playback
   → Mark point as "visited"
4. If distance > point.radiusMeters AND currently playing this point:
   → Stop audio
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: TourPoint (Điểm tham quan)
```dart
class TourPoint {
  final String id;
  final String siteId;             // Khu di tích
  final String name;
  final String description;
  final double lat;
  final double lng;
  final double radiusMeters;       // Bán kính trigger Geofencing
  final Map<String, String> audioUrls; // {vi: url, en: url, zh: url}
  final String? model3dUrl;        // GLB model URL (nullable)
  final String? qrCode;            // QR code tại hiện vật
  final String thumbnailUrl;
  final int estimatedDurationMin;  // Thời gian tham quan ước tính
  final bool isActive;
}
```

### Entity: VisitorSession (Phiên tham quan)
```dart
class VisitorSession {
  final String id;
  final String? visitorId;         // Anonymous nếu không login
  final String siteId;
  final List<String> visitedPointIds;
  final String language;
  final DateTime startedAt;
  final DateTime? endedAt;
  final bool isLocationShared;     // Opt-in để đóng góp heatmap
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Tourist App Flow:
```
Onboarding: Chọn ngôn ngữ + Bật vị trí (optional)
    └── Home
            ├── Chọn khu di tích gần đây
            │       └── Site Detail
            │               ├── Bản đồ + Tour Points
            │               ├── [Nút] Bắt đầu tham quan
            │               │       └── GPS active + Geofencing ON
            │               │               └── Auto-play audio khi vào điểm
            │               ├── [Nút] Quét QR hiện vật
            │               │       └── 3D Model Viewer
            │               └── Lộ trình gợi ý
            └── Offline Mode (đã tải sẵn audio/maps)
```

### Admin Web Flow:
```
Login
    └── Heritage CMS
            ├── Sites Overview
            │       └── Select site → Point Management
            │               ├── Map view (place/edit points)
            │               └── Upload audio + 3D model per point
            ├── Visitor Heatmap (real-time)
            │       └── Date filter + Overcrowd alerts
            └── Analytics
                    ├── Visitor count by hour
                    └── Most visited points chart
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps** | `google_maps_flutter ^2.x` |
| **GPS Geofencing** | `geolocator ^10.x` + custom radius check |
| **Audio Player** | `just_audio ^0.9.x` |
| **QR Scanner** | `mobile_scanner ^3.x` |
| **3D Model Viewer** | `model_viewer_plus ^1.x` (GLB/GLTF viewer) |
| **Offline Cache** | `sqflite ^2.x` + `flutter_cache_manager ^3.x` |
| **Firebase** | Auth, Firestore, Cloud Storage |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Efficient Geofencing**: Không dùng platform geofencing API (bị giới hạn số lượng); thay vào đó track GPS mỗi 5 giây và tính distance đến tất cả points client-side bằng Haversine formula.
2. **Audio Preloading**: Khi du khách chọn site, tự động download audio files về `flutter_cache_manager` local cache — tải trong background thread.
3. **3D Model Viewer**: `model_viewer_plus` dùng webview để render GLB model với Three.js; hỗ trợ touch rotate/pinch-zoom mà không cần AR.
4. **Battery-Efficient GPS**: Dùng `LocationAccuracy.balanced` thay vì `high` khi đang tham quan — đủ chính xác cho 10m radius trigger mà tiết kiệm pin hơn.
5. **Visitor Heatmap Data**: Du khách opt-in chia sẻ vị trí → GPS cập nhật `visitor_locations/{sessionId}` mỗi 2 phút; Cloud Function aggregate theo grid 5x5m tạo heatmap_data cho Web.
