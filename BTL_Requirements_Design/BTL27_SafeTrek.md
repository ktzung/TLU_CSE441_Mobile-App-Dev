# BTL27 - SafeTrek
## Giám sát An toàn Leo núi & Cứu hộ Đám mây

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏞️ Smart Tourism & Heritage  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Du khách / Người Dẫn đường (Mobile App)

#### User Story 1: Bật GPS tracking và tải bản đồ offline
> *Là du khách chuẩn bị leo núi, tôi muốn tải bản đồ địa hình offline trước khi vào rừng mất sóng, để có thể xem bản đồ suốt hành trình.*

**Acceptance Criteria:**
- WHEN du khách chọn cung đường leo núi, THEN app hiển thị: độ dài, độ cao lên/xuống, thời gian ước tính, mức độ khó.
- WHEN nhấn "Tải bản đồ offline", THEN map tiles của khu vực được tải về (bản đồ địa hình Mapbox offline hoặc tiles pre-downloaded).
- WHEN bắt đầu trek, THEN GPS bắt đầu ghi tracklog (vị trí + timestamp + altitude mỗi 30 giây) vào SQLite.

#### User Story 2: Cảnh báo chệch đường
> *Là du khách đang leo, tôi muốn nhận cảnh báo ngay khi tôi đi lạc quá xa khỏi cung đường đã đặt, để quay lại kịp trước khi trời tối.*

**Acceptance Criteria:**
- WHEN du khách lệch khỏi cung đường đã chọn quá 50m, THEN app rung + âm thanh cảnh báo "Bạn đang chệch cung đường! Hãy quay lại".
- WHEN cảnh báo, THEN mũi tên chỉ hướng quay về điểm gần nhất trên cung đường xuất hiện trên bản đồ.
- THEN cảnh báo hoạt động hoàn toàn offline.

#### User Story 3: Gửi SOS khi có sóng chập chờn
> *Là người dẫn đường bị thương trong rừng, tôi muốn gửi tín hiệu cầu cứu nhỏ nhất có thể qua kết nối 1 vạch, để đội cứu hộ biết vị trí.*

**Acceptance Criteria:**
- WHEN du khách nhấn "SOS", THEN app cố gắng gửi packet tối thiểu (tọa độ GPS cuối + trạng thái khẩn cấp) lên Firebase.
- THEN nếu không gửi được, lưu SQLite và retry mỗi 30 giây cho đến khi gửi thành công.
- WHEN SOS gửi thành công, THEN cả trạm kiểm lâm và app của toàn đoàn nhận được ngay.

#### User Story 4: Chia sẻ vị trí trong đoàn
> *Là người dẫn đường, tôi muốn xem vị trí của tất cả thành viên trong đoàn trên bản đồ, để không ai bị lạc.*

**Acceptance Criteria:**
- WHEN một đoàn được tạo, THEN tất cả thành viên chia sẻ vị trí GPS trong nhóm real-time (nếu có mạng) hoặc lưu offline + sync khi có sóng.
- WHEN một thành viên không cập nhật vị trí trong 30 phút, THEN người dẫn đường nhận cảnh báo.

---

### 1.2 Phân hệ Trạm Kiểm lâm / Cứu hộ (Web Dashboard)

#### User Story 5: Giám sát tất cả đoàn đang hoạt động
> *Là kiểm lâm viên trực, tôi muốn xem tất cả đoàn leo núi đang hoạt động trên bản đồ, để giám sát an toàn.*

**Acceptance Criteria:**
- WHEN mở Web, THEN bản đồ địa hình hiển thị tất cả đoàn: icon nhóm người với màu theo trạng thái (xanh = OK, vàng = chưa cập nhật 1h, đỏ = SOS).
- WHEN click vào đoàn, THEN xem: số thành viên, vị trí cuối, thời gian dự kiến về.

#### User Story 6: Điều phối cứu hộ khi có SOS
> *Là chỉ huy cứu hộ, tôi muốn thấy vị trí SOS và điều phối đội cứu hộ gần nhất đến hỗ trợ, để rút ngắn thời gian phản ứng.*

**Acceptance Criteria:**
- WHEN SOS xuất hiện, THEN alert đỏ nổi bật kèm FCM tới toàn đội cứu hộ trực.
- WHEN chỉ huy chọn "Phân công cứu hộ", THEN chọn đội cứu hộ từ danh sách (hiển thị vị trí và khoảng cách đến SOS); đội được phân công nhận FCM với tọa độ.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Offline Duration** | App hoạt động đầy đủ (bản đồ + tracking + SOS queue) khi offline 72 giờ |
| **Deviation Detection** | Phát hiện chệch đường trong ≤ 30 giây sau GPS update |
| **SOS Packet Size** | Gói tin SOS ≤ 500 bytes để gửi qua mạng 1 vạch |
| **Tracklog Storage** | 1 ngày trek ≈ 2,880 GPS points ≈ 230KB SQLite |
| **Battery Optimization** | GPS 30s interval + accuracy.low ≈ 4% pin/giờ |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    SAFETREK SYSTEM                            │
├─────────────────────┬────────────────────────────────────────┤
│  Mobile App         │  Ranger Web + Firebase                  │
│  (Offline-first)    │                                         │
│                     │  Firestore:                             │
│  Offline Map Tiles  │  - treks (active journeys)              │
│  SQLite Tracklog    │  - member_locations (realtime)          │
│  Deviation Check    │  - sos_alerts                           │
│  SOS Retry Queue    │  - rescue_teams                         │
│  Group Location     │                                         │
│  Sharing            │  Web: Topographic Map                   │
│                     │  + Fleet tracking                       │
│                     │  + SOS command center                   │
└─────────────────────┴────────────────────────────────────────┘

Trail Deviation Check (Mobile, offline):
1. Current GPS position
2. Find nearest point on trail polyline
3. Calculate perpendicular distance
4. If distance > 50m → trigger alert
(All polyline math runs locally, no server needed)
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Trail (Cung đường)
```dart
class Trail {
  final String id;
  final String name;
  final String mountain;
  final double lengthKm;
  final int elevationGainM;
  final String difficulty;         // 'easy' | 'moderate' | 'hard' | 'extreme'
  final int estimatedHours;
  final List<LatLng> pathCoordinates; // Polyline của cung đường
  final String mapTilesPath;       // Path của offline tiles
}
```

### Entity: Trek (Chuyến leo núi)
```dart
class Trek {
  final String id;
  final String leaderId;
  final String trailId;
  final List<String> memberIds;
  final String groupCode;          // Mã nhóm để thành viên join
  final String status;             // 'active' | 'completed' | 'emergency'
  final DateTime startedAt;
  final DateTime? completedAt;
  final DateTime? expectedReturn;
}
```

### Entity: Tracklog (Nhật ký GPS)
```dart
class Tracklog {
  final String id;                 // {trekId}_{memberId}_{timestamp}
  final String trekId;
  final String memberId;
  final double lat;
  final double lng;
  final double? altitudeM;
  final double? accuracyM;
  final bool isSynced;
  final DateTime recordedAt;
}
```

### Entity: SosAlert
```dart
class SosAlert {
  final String id;
  final String trekId;
  final String senderId;
  final double lat;
  final double lng;
  final String emergencyType;    // 'injured' | 'lost' | 'weather' | 'medical'
  final String status;           // 'active' | 'rescue_assigned' | 'resolved'
  final String? assignedTeamId;
  final DateTime triggeredAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Login
    └── Home
            ├── [Tab] Cung đường
            │       ├── Danh sách trail (filter: khó, vùng)
            │       └── Trail Detail → Download offline map
            ├── [Tab] Trek của tôi
            │       ├── Tạo đoàn mới (generate group code)
            │       ├── Join đoàn (nhập group code)
            │       └── Active Trek
            │               ├── Bản đồ offline + tracklog
            │               ├── Vị trí thành viên đoàn
            │               ├── Cảnh báo chệch đường (if any)
            │               └── [SOS Button - góc dưới phải]
            └── [Tab] Lịch sử chuyến
```

### Ranger Web Dashboard:
```
Login
    └── Mountain Watch Center
            ├── Topographic Map
            │       ├── Active trek icons
            │       └── SOS pins (red flashing)
            ├── Active Treks Table
            │       └── Click trek: member locations + track
            ├── SOS Alerts (priority feed)
            │       └── Assign rescue team + FCM dispatch
            └── Rescue Team Status Board
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Offline Maps** | `flutter_map ^6.x` + Mbtiles offline tiles |
| **GPS Tracking** | `geolocator ^10.x` + Background mode |
| **Trail Math** | Custom Dart: Haversine + Point-to-Line distance |
| **SQLite** | `sqflite ^2.x` (tracklog storage) |
| **Firebase** | Auth, Firestore, FCM |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Point-to-Line Distance**: Để check chệch cung đường, tính `perpendicular distance from GPS point to trail polyline`. Iterate qua tất cả segments của polyline, lấy min distance. Pure Dart, offline.
2. **MBTiles Offline Maps**: Download `.mbtiles` file của khu vực leo núi (từ OpenStreetMap/Mapbox tilesets); `flutter_map` đọc trực tiếp từ SQLite-based MBTiles.
3. **Group Location Sharing**: Firestore `member_locations/{trekId}/{memberId}` document — mỗi member write chính location của mình mỗi 2 phút; other members listen realtime.
4. **Tracklog Batch Upload**: Mỗi 100 GPS points → batch write lên Firestore; không upload từng point một để tiết kiệm bandwidth khi mạng yếu.
5. **SOS Retry Mechanism**: SQLite queue với `attempts` counter; Worker lắng nghe `connectivity` event → khi có mạng (kể cả 1 bar) → attempt gửi SOS packet tối thiểu.
