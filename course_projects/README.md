# Tài liệu Requirements & Design cho 30 Đề tài BTL Cuối kỳ
## CSE441 - Phát triển ứng dụng di động (Flutter) | Năm học 2025-2026

---

## Cấu trúc tài liệu

Mỗi file `.md` trong thư mục này chứa đầy đủ:
- **Yêu cầu chức năng** (User Stories + Acceptance Criteria theo định dạng GIVEN/WHEN/THEN)
- **Yêu cầu phi chức năng** (Performance, Security, Availability)
- **Kiến trúc hệ thống** (ASCII diagram Mobile + Web + Firebase)
- **Mô hình dữ liệu** (Dart entity classes với tất cả fields)
- **Luồng giao diện** (UI Flow cho từng vai trò)
- **Công nghệ sử dụng** (Flutter packages cụ thể)
- **Điểm kỹ thuật quan trọng** (5 điểm chuyên sâu cần trình bày)

---

## Danh sách 30 Đề tài

### 🌾 Nhóm 1: AgriTech & Food Chain (Đề 1-4)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL01_AgriTrace_Pro.md](BTL01_AgriTrace_Pro.md) | AgriTrace Pro - Truy xuất Nguồn gốc & Nhật ký Đồng ruộng | Offline-first SQLite, Auto-sync, QR Generator |
| [BTL02_FisheryLog_ColdChain.md](BTL02_FisheryLog_ColdChain.md) | FisheryLog - Nhật ký Khai thác Thủy sản & Chuỗi lạnh | GPS Geofencing, BLE Simulation, e-Logbook PDF |
| [BTL03_AgriDoctor.md](BTL03_AgriDoctor.md) | AgriDoctor - Chẩn đoán Bệnh hại Cây trồng | ML Kit on-device, GIS Heatmap, Expert Routing |
| [BTL04_FarmToTable.md](BTL04_FarmToTable.md) | Farm-to-Table Direct Dispatch | Realtime Bidding, Route Optimization, Fleet Tracking |

### 🏙️ Nhóm 2: Urban & EnviroTech (Đề 5-8)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL05_UrbanPatrol.md](BTL05_UrbanPatrol.md) | UrbanPatrol - Phản ánh Sự cố Hạ tầng | Tamper-Proof Photo, SLA Countdown, FCM Alerts |
| [BTL06_EcoRecycle.md](BTL06_EcoRecycle.md) | EcoRecycle - Thu gom Rác Tái chế & Điểm Xanh | QR Tracking, Atomic Point Transaction, CO2 Calc |
| [BTL07_SmartParking_EV.md](BTL07_SmartParking_EV.md) | SmartParking & EV Charger | Atomic Slot Booking, Countdown Timer, Sensor Sim |
| [BTL08_FloodAlert.md](BTL08_FloodAlert.md) | FloodAlert - Cảnh báo Ngập lụt | Crowdsource Validation, Route Avoidance, SOS |

### 🏥 Nhóm 3: HealthTech & Social (Đề 9-12)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL09_GeriatricCare.md](BTL09_GeriatricCare.md) | GeriatricCare - Chăm sóc Người cao tuổi | Shake SOS, TTS Reminder, Background Service |
| [BTL10_BloodLink.md](BTL10_BloodLink.md) | BloodLink - Điều phối Hiến máu Khẩn cấp | Geospatial Matching, 84-day Lock, Batch FCM |
| [BTL11_CommunityHealth.md](BTL11_CommunityHealth.md) | CommunityHealth - Tiêm chủng Offline | SQLite FTS, Tiered Sync, Vaccine Due Calc |
| [BTL12_AccessAble.md](BTL12_AccessAble.md) | AccessAble - Bản đồ Tiếp cận NKT | WCAG Accessibility, GPS Watermark, Rating Calc |

### 🏗️ Nhóm 4: Industrial & Safety (Đề 13-16)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL13_SiteSafety.md](BTL13_SiteSafety.md) | SiteSafety - ATLĐ Công trường | Canvas Annotation, Photo Hash, Penalty Scoring |
| [BTL14_AssetTrack.md](BTL14_AssetTrack.md) | AssetTrack - Bảo trì Máy móc Nhà máy | QR Machine Passport, Run Hours Trigger, Checklist |
| [BTL15_WarehousePro.md](BTL15_WarehousePro.md) | WarehousePro - Kho vận Offline Tốc độ cao | High-speed Barcode, SQLite WAL, Batch Sync |
| [BTL16_EnergyMonitor.md](BTL16_EnergyMonitor.md) | EnergyMonitor - Kiểm toán Năng lượng & Carbon | OCR Meter Reading, Anomaly Detection, CO2 Report |

### 🚚 Nhóm 5: Logistics & Legal (Đề 17-20)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL17_ColdFleet.md](BTL17_ColdFleet.md) | ColdFleet - Chuỗi Vận tải Lạnh | GPS Foreground Service, Temp Alert, e-POD PDF |
| [BTL18_DisasterRescue.md](BTL18_DisasterRescue.md) | DisasterRescue - Cứu trợ Thiên tai | Offline SOS Retry, Sector Drawing, QR Supply |
| [BTL19_LegalAid.md](BTL19_LegalAid.md) | LegalAid - Tư vấn Pháp lý Người lao động | Anonymous Auth, AES-256 Encryption, Docx Template |
| [BTL20_FieldInspection.md](BTL20_FieldInspection.md) | FieldInspection - Giám định Bảo hiểm | 8-Angle Guided Camera, Fraud Detection, e-POD |

### 🎓 Nhóm 6: EdTech & Smart Campus (Đề 21-24)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL21_EduProctor.md](BTL21_EduProctor.md) | EduProctor - Giám thị Phòng thi | Dynamic QR HMAC, Offline Roster, Real-time Seat Map |
| [BTL22_CampusSpace.md](BTL22_CampusSpace.md) | CampusSpace - Mượn Phòng thực hành | Atomic Slot Booking, Timeline View, e-Ticket QR |
| [BTL23_ThesisLink.md](BTL23_ThesisLink.md) | ThesisLink - Quản lý Đồ án Tốt nghiệp | Kanban Realtime, PDF Annotation Overlay, Versioning |
| [BTL24_AlumniConnect.md](BTL24_AlumniConnect.md) | AlumniConnect - Mạng lưới Cựu sinh viên | Crowdfunding Transaction, Province Heatmap, In-App Chat |

### 🏞️ Nhóm 7: Smart Tourism & Heritage (Đề 25-28)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL25_HeritageTour.md](BTL25_HeritageTour.md) | HeritageTour - Hướng dẫn viên Di tích Ảo | GPS Geofencing Audio, 3D Model Viewer, Heatmap |
| [BTL26_HomestayHub.md](BTL26_HomestayHub.md) | HomestayHub - Quản trị Homestay Cộng đồng | Atomic Booking, Host TTS UI, Commission Split |
| [BTL27_SafeTrek.md](BTL27_SafeTrek.md) | SafeTrek - An toàn Leo núi | Offline Map Tiles, Trail Deviation Check, SOS Retry |
| [BTL28_EventFest.md](BTL28_EventFest.md) | EventFest - Điều phối Lễ hội Âm nhạc | Offline Wallet, Idempotent Check-in, Schedule Realtime |

### 🛒 Nhóm 8: Rural E-Commerce & Sharing Economy (Đề 29-30)
| File | Đề tài | Điểm nhấn kỹ thuật |
|---|---|---|
| [BTL29_AgriShare.md](BTL29_AgriShare.md) | AgriShare - Sàn Cho Thuê Máy Nông nghiệp | Geo Search, Booking Window, Server-side Timer |
| [BTL30_LocalMarket.md](BTL30_LocalMarket.md) | LocalMarket - Sàn Giao thương Chợ Đầu Mối | Price TTL, Realtime Board, Offline Debt Ledger |

---

## Lưu ý sử dụng cho sinh viên

1. **File này là tài liệu tham khảo** - Nhóm cần đọc kỹ và tùy chỉnh cho phù hợp với phạm vi thực hiện trong 15 tuần.
2. **Không copy nguyên văn** - Requirements cần được mở rộng/thu hẹp tùy khả năng nhóm; điều quan trọng là lý giải được các lựa chọn kỹ thuật.
3. **Ưu tiên triển khai** - Không cần làm đủ tất cả User Stories; chọn core features cho đủ độ phức tạp kỹ thuật theo Rubric.
4. **Property-based Testing** - Mỗi nhóm cần xác định ít nhất 3 correctness properties cho hệ thống và viết unit tests kiểm chứng.
5. **Tham chiếu Rubric** - Đảm bảo requirements cover đủ 4 tiêu chí: UI/UX (25%), State Management (25%), Firebase/API (25%), Git+Report+QA (25%).
