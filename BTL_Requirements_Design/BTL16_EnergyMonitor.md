# BTL16 - EnergyMonitor
## Kiểm toán Tiêu thụ Năng lượng & Dấu chân Carbon Nhà xưởng

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🏗️ Industrial & Safety  
**Nền tảng:** Mobile App + Web Dashboard  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Trưởng ca Phân xưởng (Mobile App)

#### User Story 1: Đọc và ghi nhận chỉ số đồng hồ điện
> *Là trưởng ca, tôi muốn đi đọc chỉ số đồng hồ điện tại các khu vực máy và ghi vào app, để không phải ghi tay vào sổ giấy dễ mất.*

**Acceptance Criteria:**
- WHEN trưởng ca mở "Ghi chỉ số ca hôm nay", THEN danh sách đồng hồ điện cần đọc (theo ca: sáng/chiều/tối) xuất hiện.
- WHEN trưởng ca nhập chỉ số cho từng đồng hồ, THEN có thể chọn: nhập số tay hoặc chụp ảnh đồng hồ (OCR tự động nhận dạng số).
- WHEN lưu, THEN dữ liệu gửi lên Firestore và tiêu thụ điện được tính: `consumption = reading - previousReading`.
- IF chỉ số nhập thấp hơn lần trước, THEN cảnh báo "Chỉ số có vẻ sai, vui lòng kiểm tra lại".

#### User Story 2: Nhận cảnh báo tiêu thụ bất thường
> *Là trưởng ca đang trực, tôi muốn nhận cảnh báo khi điện tiêu thụ đột tăng bất thường, để điều tra nguyên nhân ngay.*

**Acceptance Criteria:**
- WHEN tiêu thụ điện của khu vực vượt ngưỡng cảnh báo (> 120% mức bình thường cùng khung giờ), THEN FCM gửi tới trưởng ca với: khu vực, mức tiêu thụ hiện tại, mức bình thường.
- WHEN trưởng ca nhận alert, THEN có thể mở app, xem biểu đồ tiêu thụ theo giờ của khu vực đó và ghi chú nguyên nhân.

---

### 1.2 Phân hệ Kỹ sư Năng lượng / Giám đốc Nhà máy (Web Dashboard)

#### User Story 3: Xem biểu đồ tiêu thụ năng lượng real-time
> *Là kỹ sư năng lượng, tôi muốn xem biểu đồ tiêu thụ điện theo phân xưởng và theo giờ, để phát hiện khung giờ cao điểm lãng phí.*

**Acceptance Criteria:**
- WHEN mở Web, THEN biểu đồ line chart hiển thị tiêu thụ điện 24 giờ qua cho từng phân xưởng, cập nhật mỗi 15 phút.
- WHEN kỹ sư hover vào điểm trên biểu đồ, THEN tooltip hiển thị: giờ, kWh, so sánh với cùng giờ hôm qua.
- WHEN tiêu thụ vượt ngưỡng, THEN đường biểu đồ đổi màu đỏ tại điểm đó.

#### User Story 4: Phân tích xu hướng và đặt ngưỡng cảnh báo
> *Là kỹ sư năng lượng, tôi muốn thiết lập ngưỡng cảnh báo tiêu thụ cho từng khu vực theo khung giờ, để cảnh báo chính xác theo profile tiêu thụ thực tế.*

**Acceptance Criteria:**
- WHEN kỹ sư mở "Cấu hình ngưỡng", THEN chọn được khu vực + khung giờ + ngưỡng kWh.
- WHEN ngưỡng được lưu, THEN Cloud Function sử dụng ngưỡng mới để đánh giá các chỉ số mới.

#### User Story 5: Xuất báo cáo Carbon Footprint
> *Là giám đốc nhà máy, tôi muốn xuất báo cáo phát thải CO2 tương đương từ điện tiêu thụ, để nộp báo cáo ESG cho đối tác và cơ quan quản lý.*

**Acceptance Criteria:**
- WHEN mở "Báo cáo CO2", THEN chọn kỳ báo cáo (tháng/quý/năm) và hệ số phát thải (mặc định: 0.6 kgCO2/kWh theo Việt Nam).
- WHEN tạo báo cáo, THEN file PDF gồm: tổng kWh, tổng CO2 (tấn), breakdown theo phân xưởng, biểu đồ theo tháng, chữ ký số người duyệt.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **OCR Accuracy** | Nhận dạng số đồng hồ điện đúng ≥ 90% |
| **Anomaly Detection** | Alert trong ≤ 5 phút sau khi chỉ số bất thường được ghi |
| **Chart Performance** | Biểu đồ 24 giờ dữ liệu render trong ≤ 2 giây |
| **Report Generation** | PDF báo cáo tạo trong ≤ 10 giây |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                  ENERGYMONITOR SYSTEM                         │
├──────────────────┬───────────────────────────────────────────┤
│  Mobile App      │  Web Dashboard + Firebase                  │
│  (Trưởng ca)     │                                            │
│                  │  Firestore:                                │
│  Meter List      │  - meters (danh sách đồng hồ)             │
│  Reading Input   │  - readings (chỉ số đọc)                  │
│  OCR Camera      │  - consumption_aggregates                  │
│  Alert Receive   │  - alert_thresholds                        │
│                  │                                            │
│                  │  Cloud Functions:                          │
│                  │  - Calculate consumption on new reading    │
│                  │  - Anomaly detection (compare baseline)    │
│                  │  - CO2 calculation                         │
│                  │                                            │
│                  │  Web: Charts + Reports + Config            │
└──────────────────┴───────────────────────────────────────────┘

Anomaly Detection Logic (Cloud Function):
On new reading:
1. Calculate consumption = reading - previousReading
2. Get baseline = average consumption same hour, last 7 days
3. If consumption > baseline * 1.2 (20% above average):
   → Create alert record
   → Send FCM to shift supervisor of that zone
4. Update consumption_aggregates (hourly, daily rollups)
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: Meter (Đồng hồ điện)
```dart
class Meter {
  final String id;
  final String name;
  final String zone;              // Khu vực / Phân xưởng
  final String meterCode;         // Mã đồng hồ
  final String readingSchedule;   // 'morning' | 'afternoon' | 'night' | 'all_shifts'
  final double lastReading;
  final DateTime lastReadAt;
  final double alertThresholdKwh; // Ngưỡng cảnh báo
}
```

### Entity: MeterReading (Chỉ số đọc)
```dart
class MeterReading {
  final String id;
  final String meterId;
  final double reading;           // Chỉ số kWh
  final double consumption;       // = reading - previousReading
  final String readBy;
  final String inputMethod;       // 'manual' | 'ocr'
  final String? photoUrl;         // Ảnh đồng hồ (nếu OCR)
  final String shift;             // 'morning' | 'afternoon' | 'night'
  final DateTime recordedAt;
}
```

### Entity: EnergyAlert (Cảnh báo năng lượng)
```dart
class EnergyAlert {
  final String id;
  final String meterId;
  final String meterName;
  final String zone;
  final double consumption;
  final double baselineConsumption;
  final double percentageIncrease;
  final String status;            // 'active' | 'acknowledged' | 'resolved'
  final String? notes;            // Ghi chú nguyên nhân từ trưởng ca
  final DateTime triggeredAt;
}
```

### Entity: ConsumptionAggregate (Tổng hợp tiêu thụ)
```dart
class ConsumptionAggregate {
  final String id;
  final String zone;
  final String period;            // 'hourly' | 'daily' | 'monthly'
  final DateTime periodStart;
  final double totalKwh;
  final double totalCo2Kg;        // = totalKwh * emissionFactor
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Login
    └── Shift Dashboard
            ├── Ca hôm nay: Sáng / Chiều / Tối
            ├── Tiến độ đọc đồng hồ (X/Y hoàn thành)
            ├── [Nút] Ghi chỉ số ca này
            │       └── List đồng hồ cần đọc
            │               └── Click đồng hồ
            │                       ├── Nhập số tay
            │                       └── [Nút Camera] OCR → Preview → Confirm
            ├── Cảnh báo chưa xử lý (badge)
            │       └── Alert Detail → Ghi chú nguyên nhân
            └── Lịch sử đọc của tôi (tuần này)
```

### Web Dashboard Flow:
```
Login
    └── Energy Center
            ├── Live Consumption Charts
            │       ├── Multi-line: mỗi zone một màu (24h)
            │       ├── Hover tooltip
            │       └── Zoom & Pan
            ├── Alert Feed (anomalies real-time)
            ├── Zone Config (thresholds, meters CRUD)
            ├── CO2 Report Generator
            │       ├── Select period + emission factor
            │       └── Generate PDF → Download
            └── Historical Analysis
                    └── Compare periods, export Excel
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **OCR** | `google_mlkit_text_recognition ^0.12.x` |
| **Camera** | `camera ^0.10.x` |
| **Firebase** | Auth, Firestore, Cloud Functions (Scheduled) |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts** | `fl_chart ^0.66.x` (Line Chart, real-time) |
| **PDF** | `pdf ^3.x`, `printing ^5.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **ML Kit OCR for Meter Reading**: Chụp ảnh đồng hồ → `RecognizedText` → extract bounding box chứa số → parse float. Cần crop ROI (region of interest) trước OCR để tăng accuracy.
2. **Baseline Calculation**: Cloud Function tính baseline từ `ConsumptionAggregate hourly` của 7 ngày trước, cùng giờ, cùng zone — tránh false alarm vào đầu tuần/đầu tháng sản xuất cao.
3. **Real-time Chart**: Dùng Firestore `snapshots()` listener trên `consumption_aggregates` → update chart data stream → `fl_chart` re-renders với AnimatedLineSeries.
4. **CO2 Emission Factor**: Hệ số mặc định 0.6 kgCO2/kWh (EVN 2023); admin có thể cập nhật từ Web. Lưu trong Firestore `config/emission_factor`.
5. **Shift-based Reading Enforcement**: Mỗi đồng hồ chỉ cần đọc đúng ca được giao; Cloud Function kiểm tra `shift + date` trùng nhau để tránh ghi đè.
