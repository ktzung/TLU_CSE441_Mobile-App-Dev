# BTL24 - AlumniConnect
## Mạng lưới Cựu sinh viên & Gây quỹ Khởi nghiệp

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🎓 EdTech & Smart Campus  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Cựu sinh viên / Nhà đầu tư (Mobile App)

#### User Story 1: Đăng ký hồ sơ cựu sinh viên
> *Là cựu sinh viên, tôi muốn tạo hồ sơ nghề nghiệp trên mạng alumni, để kết nối với sinh viên cùng ngành cần định hướng.*

**Acceptance Criteria:**
- WHEN cựu SV đăng ký, THEN nhập: khóa học, ngành, chức danh hiện tại, công ty, tỉnh/thành đang làm việc, lĩnh vực chuyên môn, sẵn sàng mentorship (toggle).
- WHEN hồ sơ hoàn thành, THEN hiển thị trong bản đồ alumni (theo tỉnh) và danh sách mentor.

#### User Story 2: Tài trợ dự án khởi nghiệp sinh viên
> *Là cựu sinh viên muốn hỗ trợ trường, tôi muốn xem các dự án khởi nghiệp của sinh viên và tài trợ trực tiếp qua app, để góp phần xây dựng hệ sinh thái.*

**Acceptance Criteria:**
- WHEN cựu SV mở "Dự án khởi nghiệp", THEN danh sách dự án với: tên, mô tả, video pitch, tiến độ gây quỹ (X/Y triệu), số nhà tài trợ.
- WHEN nhấn "Tài trợ", THEN nhập số tiền (tối thiểu 50.000đ), chọn phương thức giả lập (MoMo/ZaloPay/Chuyển khoản).
- WHEN xác nhận, THEN giao dịch ghi vào Firestore; tiến độ gây quỹ cập nhật realtime.
- WHEN dự án đạt mục tiêu, THEN tất cả nhà tài trợ nhận FCM chúc mừng.

---

### 1.2 Phân hệ Sinh viên Hiện tại (Mobile App)

#### User Story 3: Tìm và kết nối với mentor
> *Là sinh viên năm 4, tôi muốn tìm cựu sinh viên cùng chuyên ngành đang làm đúng ngành để xin lời khuyên hoặc xin thực tập, để có định hướng rõ ràng trước khi ra trường.*

**Acceptance Criteria:**
- WHEN sinh viên tìm mentor, THEN lọc được theo: ngành học, tỉnh/thành, công ty, lĩnh vực.
- WHEN gửi lời kết nối kèm mục đích (Xin lời khuyên / Xin thực tập / Kết nối nghề nghiệp), THEN cựu SV nhận FCM.
- WHEN cựu SV chấp nhận, THEN cả hai có thể nhắn tin nội bộ trong app.

#### User Story 4: Đăng dự án khởi nghiệp gây quỹ
> *Là sinh viên có ý tưởng khởi nghiệp, tôi muốn đăng dự án lên sàn để kêu gọi tài trợ từ cựu sinh viên và nhà đầu tư, để có vốn triển khai prototype.*

**Acceptance Criteria:**
- WHEN sinh viên tạo dự án, THEN điền: tên dự án, mô tả, video pitch (link YouTube hoặc upload), mục tiêu tài trợ (triệu đồng), thời hạn gây quỹ (deadline).
- WHEN dự án được Ban Liên lạc duyệt, THEN hiển thị trên sàn crowdfunding.
- WHEN cập nhật tiến độ, THEN sinh viên đăng update bài viết; tất cả người đã tài trợ nhận FCM.

---

### 1.3 Phân hệ Ban Liên lạc Cựu SV (Web Admin)

#### User Story 5: Duyệt dự án khởi nghiệp
> *Là cán bộ Ban Liên lạc, tôi muốn xem xét và duyệt các dự án trước khi lên sàn, để đảm bảo chất lượng và nội dung phù hợp.*

**Acceptance Criteria:**
- WHEN dự án được nộp, THEN xuất hiện trong hàng chờ duyệt với: tên, mô tả, video preview.
- WHEN duyệt, THEN dự án lên sàn ngay; khi từ chối, sinh viên nhận FCM với lý do.

#### User Story 6: Xem bản đồ nhiệt và thống kê dòng tiền
> *Là Ban Liên lạc, tôi muốn xem heatmap alumni theo tỉnh/thành và thống kê tổng tiền đã tài trợ, để báo cáo tác động hoạt động alumni.*

**Acceptance Criteria:**
- WHEN mở Web, THEN bản đồ Việt Nam với bubble size theo số lượng alumni ở từng tỉnh.
- WHEN hover tỉnh, THEN tooltip: số alumni, số mentor đang active.
- WHEN xem "Báo cáo tài chính", THEN tổng tiền đã gây quỹ, số dự án thành công, số giao dịch.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Payment Simulation** | Giao dịch tài trợ atomic, không bị trừ tiền mà không ghi nhận |
| **Crowdfunding Progress** | Tiến độ cập nhật realtime khi có tài trợ mới |
| **Privacy** | Số điện thoại alumni ẩn với sinh viên chưa kết nối |
| **Map Performance** | Heatmap 63 tỉnh render trong ≤ 2 giây |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                   ALUMNICONNECT SYSTEM                        │
├────────────────────┬─────────────────────────────────────────┤
│  Mobile App        │  Web Admin + Firebase                    │
│  (Alumni + SV)     │                                          │
│                    │  Firestore:                              │
│  Alumni Profile    │  - alumni_profiles                      │
│  Mentor Search     │  - projects (startup)                   │
│  Crowdfunding      │  - donations (transactions)             │
│  In-app Chat       │  - connections (mentor-student)         │
│  FCM Receiver      │  - messages                             │
│                    │                                          │
│                    │  Web: Maps + Admin + Reports             │
└────────────────────┴─────────────────────────────────────────┘

Donation Transaction (Firestore):
runTransaction(() {
  // 1. Check project.currentAmount + amount <= project.targetAmount
  // 2. Create donation record
  // 3. Update project.currentAmount += amount
  // 4. Update project.donorCount += 1
})
→ Atomic: either all succeed or all fail
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: AlumniProfile (Hồ sơ cựu SV)
```dart
class AlumniProfile {
  final String uid;
  final String fullName;
  final String graduationYear;
  final String major;
  final String currentTitle;
  final String company;
  final String province;
  final List<String> expertiseAreas;
  final bool isMentor;
  final bool isPublicProfile;
}
```

### Entity: StartupProject (Dự án khởi nghiệp)
```dart
class StartupProject {
  final String id;
  final String studentId;
  final String title;
  final String description;
  final String? videoPitchUrl;
  final double targetAmountVnd;
  final double currentAmountVnd;   // Updated by transaction
  final int donorCount;
  final DateTime deadline;
  final String status;             // 'pending' | 'active' | 'funded' | 'expired' | 'rejected'
  final List<String> updatePostIds;
  final DateTime createdAt;
}
```

### Entity: Donation (Giao dịch tài trợ)
```dart
class Donation {
  final String id;
  final String projectId;
  final String donorId;
  final double amountVnd;
  final String paymentMethod;      // 'momo_sim' | 'zalopay_sim' | 'bank_transfer_sim'
  final String transactionRef;     // Mã giao dịch giả lập
  final DateTime donatedAt;
}
```

### Entity: MentorConnection (Kết nối mentor)
```dart
class MentorConnection {
  final String id;
  final String studentId;
  final String alumniId;
  final String purpose;            // 'advice' | 'internship' | 'networking'
  final String status;             // 'pending' | 'connected' | 'declined'
  final DateTime requestedAt;
  final DateTime? connectedAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Alumni Mobile App:
```
Login
    └── Home
            ├── Mentor Requests (badge count)
            ├── Dự án cần tài trợ (featured)
            │       └── Startup List → Detail → Tài trợ
            ├── Tin nhắn (connected students)
            └── Hồ sơ của tôi (edit profile)
```

### Student Mobile App:
```
Login
    └── Home
            ├── [Tab] Tìm Mentor
            │       └── Search + Filter → Profile → Connect request
            ├── [Tab] Gây quỹ Dự án
            │       ├── Danh sách dự án của tôi
            │       └── [Nút] Tạo dự án mới
            └── [Tab] Tin nhắn
```

### Web Admin Dashboard:
```
Login
    └── Alumni Network Center
            ├── Heatmap Việt Nam (alumni by province)
            ├── Project Approval Queue
            │       └── Review + Approve/Reject
            ├── Crowdfunding Transactions
            │       └── Ledger table + export
            └── Alumni Statistics
                    ├── Growth chart (new registrations)
                    └── Mentorship connections stats
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Maps (Heatmap)** | Google Maps JS API với custom overlay hoặc `flutter_map` |
| **In-App Chat** | Firestore `messages` subcollection real-time listener |
| **Payment Simulation** | Custom mock payment UI + Firestore transaction |
| **Video Player** | `youtube_player_flutter ^2.x` (cho video pitch YouTube) |
| **Firebase** | Auth, Firestore (Transactions), Storage, FCM |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Atomic Donation**: Firestore `runTransaction` cập nhật `project.currentAmount` và tạo `donation` record cùng lúc — tránh race condition khi nhiều người tài trợ đồng thời.
2. **In-App Chat**: Mỗi connection có Firestore subcollection `connections/{connectionId}/messages`; dùng `orderBy('timestamp').limit(50)` và paginate khi load thêm.
3. **Crowdfunding Goal Trigger**: Cloud Function watch `project.currentAmount` → khi `>= targetAmount` → set `status = 'funded'` → gửi FCM tới tất cả donors.
4. **Province Heatmap**: Aggregate alumni count per province vào Firestore `province_stats` collection (updated by Cloud Function on new alumni profile) để Web load nhanh.
5. **Privacy for Mentors**: Contact info của alumni chỉ visible sau khi connection `status = 'connected'`; trước đó chỉ hiện tên, chức danh, tỉnh.
