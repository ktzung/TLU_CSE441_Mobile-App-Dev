# BTL19 - LegalAid
## Hỗ trợ Tư vấn Pháp lý & Bảo vệ Quyền lợi Người lao động Yếu thế

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🚚 Logistics & Legal  
**Nền tảng:** Mobile App + Web Admin  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Người Lao động (Mobile App)

#### User Story 1: Đăng ký ẩn danh và gửi yêu cầu tư vấn
> *Là công nhân bị sa thải trái luật, tôi muốn đăng ký tài khoản ẩn danh và gửi yêu cầu tư vấn mà không tiết lộ danh tính thật, để không sợ bị trả thù.*

**Acceptance Criteria:**
- WHEN người dùng chọn "Đăng ký ẩn danh", THEN chỉ cần số điện thoại xác minh OTP (không yêu cầu CCCD, không hiện tên thật với luật sư).
- WHEN gửi yêu cầu tư vấn, THEN điền: loại vấn đề pháp lý (Sa thải / Nợ lương / Tai nạn lao động / Bạo hành), mô tả tóm tắt, tỉnh/thành (để ghép luật sư phù hợp).
- THEN yêu cầu được gửi với ID ẩn danh, luật sư không thấy tên thật hay số điện thoại.

#### User Story 2: Lưu trữ chứng cứ an toàn trên đám mây
> *Là người lao động, tôi muốn tải lên ảnh/file hợp đồng, bảng lương, tin nhắn làm chứng cứ và lưu an toàn, để không bị mất khi điện thoại hỏng.*

**Acceptance Criteria:**
- WHEN người dùng mở "Két an toàn chứng cứ", THEN có thể upload: ảnh chụp, file PDF, voice recording.
- WHEN upload, THEN file được mã hóa AES-256 trước khi lưu Cloud Storage; chỉ người dùng và luật sư được phân quyền mới đọc được.
- WHEN người dùng chia sẻ chứng cứ với luật sư, THEN tạo share link có TTL 7 ngày, không public.

#### User Story 3: Tạo đơn khởi kiện từ form chuẩn
> *Là người lao động, tôi muốn điền form thông tin để app tự động tạo file đơn khiếu nại/khởi kiện chuẩn định dạng pháp lý, để không cần trả tiền thuê người viết.*

**Acceptance Criteria:**
- WHEN người dùng chọn "Tạo đơn", THEN chọn loại đơn: Đơn khiếu nại sa thải / Đơn yêu cầu thanh toán lương / Đơn tố cáo bạo hành.
- WHEN điền form hướng dẫn từng bước (tên/bí danh, tên công ty, mô tả sự việc, yêu cầu), THEN app điền vào template Word/PDF chuẩn.
- WHEN hoàn thành, THEN file Word/PDF được tạo, người dùng có thể xem trước, tải về, hoặc gửi thẳng cho luật sư.

---

### 1.2 Phân hệ Luật sư Tình nguyện (Web Admin)

#### User Story 4: Nhận và xử lý ca tư vấn
> *Là luật sư tình nguyện, tôi muốn xem danh sách ca đang chờ tư vấn và nhận ca phù hợp chuyên môn, để hỗ trợ người lao động hiệu quả nhất.*

**Acceptance Criteria:**
- WHEN luật sư đăng nhập Web, THEN thấy danh sách ca chờ lọc theo: loại vấn đề, tỉnh/thành, thời gian gửi.
- WHEN luật sư nhận ca, THEN ca được lock cho luật sư đó trong 24 giờ; trong thời gian này có thể xem chứng cứ được chia sẻ.
- WHEN luật sư gửi tư vấn, THEN người dùng nhận FCM với nội dung tư vấn ngắn và hướng dẫn tiếp theo.

#### User Story 5: Theo dõi tiến độ hồ sơ vụ án
> *Là luật sư, tôi muốn ghi chú tiến độ xử lý từng ca trong Web, để theo dõi nhiều ca cùng lúc không bị lẫn lộn.*

**Acceptance Criteria:**
- WHEN luật sư mở ca, THEN có thể thêm: ghi chú nội bộ (người dùng không thấy), trạng thái (Đang tư vấn / Đang chờ phản hồi / Đã hoàn thành).
- WHEN cập nhật trạng thái, THEN người dùng nhận FCM thông báo tương ứng.

---

### 1.3 Phân hệ Cán bộ Công đoàn / Hội Phụ nữ (Web Dashboard)

#### User Story 6: Thống kê ca tư vấn theo loại vi phạm
> *Là cán bộ Công đoàn, tôi muốn xem thống kê các loại vi phạm quyền lao động theo tỉnh/thành, để đề xuất chính sách can thiệp.*

**Acceptance Criteria:**
- WHEN mở Web, THEN thấy biểu đồ: top loại vi phạm, phân bố theo tỉnh, xu hướng theo tháng.
- THEN dữ liệu là ẩn danh hoàn toàn, không có thông tin định danh người dùng.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **Privacy** | Tên thật không bao giờ xuất hiện trên Web của luật sư |
| **Evidence Encryption** | AES-256 encryption cho tất cả file chứng cứ |
| **Anonymity** | Không lưu IP address; chỉ lưu OTP-verified phone hash |
| **Data Retention** | Xóa ca sau 2 năm kể từ ngày đóng (GDPR-like) |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                     LEGALAID SYSTEM                           │
├──────────────────┬───────────────────────────────────────────┤
│  Mobile App      │  Lawyer Web + Firebase                    │
│  (Người lao động)│                                           │
│                  │  Firestore:                               │
│  Anonymous Auth  │  - cases (ẩn danh)                       │
│  Evidence vault  │  - lawyer_notes (private)                 │
│  Legal form gen  │  - legal_templates                        │
│  FCM receiver    │                                           │
│                  │  Cloud Storage:                           │
│                  │  - evidence files (encrypted)             │
│                  │  - generated_documents                    │
│                  │                                           │
│                  │  Firebase Security Rules:                 │
│                  │  - Case read: owner OR assigned lawyer    │
│                  │  - Evidence read: same as case            │
└──────────────────┴───────────────────────────────────────────┘

Privacy Architecture:
- Phone number → SHA-256 hash → stored only in Firebase Auth (private)
- Displayed name: "Người dùng #[random 4 digits]"
- Lawyer sees: Alias, Province, Case type, Evidence (if shared)
- Lawyer NEVER sees: real name, real phone, exact address
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: LegalCase (Ca pháp lý)
```dart
class LegalCase {
  final String id;
  final String userAlias;           // "Người dùng #4521" - auto-generated
  final String userId;              // Firebase UID (anonymous)
  final String caseType;            // 'wrongful_dismissal' | 'wage_theft' | 'work_accident' | 'harassment'
  final String description;
  final String province;
  final String status;              // 'pending' | 'assigned' | 'consulting' | 'closed'
  final String? assignedLawyerId;
  final List<String> evidenceIds;   // IDs của file chứng cứ được chia sẻ
  final DateTime createdAt;
  final DateTime? closedAt;
}
```

### Entity: Evidence (Chứng cứ)
```dart
class Evidence {
  final String id;
  final String userId;
  final String fileName;
  final String fileType;            // 'image' | 'pdf' | 'audio'
  final String encryptedStoragePath;
  final String encryptionKeyId;     // Key ID để giải mã (key lưu server-side)
  final List<String> sharedWithCaseIds;
  final DateTime uploadedAt;
}
```

### Entity: LegalTemplate (Template đơn pháp lý)
```dart
class LegalTemplate {
  final String id;
  final String name;
  final String caseType;
  final String templateDocxUrl;     // Template .docx với placeholder
  final List<TemplateField> fields; // Các trường cần điền
}

class TemplateField {
  final String key;                 // placeholder trong template: {{FIELD_KEY}}
  final String label;               // "Tên/Bí danh của bạn"
  final String type;                // 'text' | 'date' | 'textarea'
  final bool isRequired;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Mobile App Flow:
```
Onboarding → "Thông tin bạn được bảo mật 100%"
    └── Anonymous Registration (phone OTP only)
            └── Home
                    ├── Gửi yêu cầu tư vấn
                    │       ├── Chọn loại vấn đề
                    │       ├── Mô tả tóm tắt
                    │       └── Submit → Pending
                    ├── Ca tư vấn của tôi
                    │       └── Chi tiết ca → Lịch sử liên lạc với LS
                    ├── Két an toàn chứng cứ
                    │       ├── Upload file/ảnh/recording
                    │       └── Share với ca đang mở
                    └── Tạo đơn pháp lý
                            ├── Chọn loại đơn
                            ├── Điền form từng bước
                            └── Preview → Download PDF/Word
```

### Lawyer Web Dashboard:
```
Login
    └── Case Management
            ├── Danh sách ca chờ (filter: loại, tỉnh)
            │       └── Nhận ca → View detail
            ├── Ca đang xử lý
            │       ├── View description + evidence
            │       ├── Ghi chú nội bộ
            │       └── Gửi tư vấn → FCM to user
            └── Thống kê đóng góp
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Anonymous Auth** | Firebase Anonymous Auth + Phone OTP |
| **File Encryption** | `encrypt ^5.x` (AES-256) |
| **Document Generation** | `docx_template ^0.x` hoặc `pdf ^3.x` |
| **File Picker** | `file_picker ^6.x` |
| **Voice Recording** | `record ^5.x` |
| **Firebase** | Auth, Firestore, Cloud Storage (server-side encrypted) |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Charts (Web)** | `fl_chart ^0.66.x` |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Client-Side Encryption Before Upload**: Encrypt file bằng AES-256 trên device trước khi upload lên Cloud Storage — ngay cả Firebase admin cũng không đọc được raw content.
2. **Anonymous Auth + Phone Verification**: Dùng Firebase `signInWithPhoneNumber` → sau xác minh, liên kết với anonymous account để tăng bảo mật; vẫn giữ ẩn danh với luật sư.
3. **Docx Template Fill**: Dùng `replace` placeholders trong DOCX XML template thay vì render PDF từ đầu — nhanh hơn và cho phép người dùng edit trước khi gửi.
4. **Firestore Security Rules**: `cases` document: `request.auth.uid == resource.data.userId` (owner) OR `request.auth.uid == resource.data.assignedLawyerId` — không ai khác đọc được.
5. **Case Anonymization**: `userAlias` được gen bằng `"Người dùng #" + (uid.hashCode % 9000 + 1000).toString()` — deterministc nhưng không reverse-engineerable.
