# BTL23 - ThesisLink
## Quản lý Đồ án Tốt nghiệp & Kiểm soát Tiến độ

**Học phần:** CSE441 - Phát triển ứng dụng di động (Flutter)  
**Nhóm lĩnh vực:** 🎓 EdTech & Smart Campus  
**Nền tảng:** Web + Mobile App  

---

## I. YÊU CẦU CHỨC NĂNG

### 1.1 Phân hệ Sinh viên (Web + Mobile)

#### User Story 1: Quản lý đầu việc Kanban
> *Là sinh viên đang làm đồ án, tôi muốn quản lý các đầu việc theo dạng Kanban để theo dõi tiến độ rõ ràng, và dễ báo cáo với giảng viên.*

**Acceptance Criteria:**
- WHEN sinh viên mở "Bảng công việc", THEN thấy Kanban board với 4 cột: Todo / In Progress / In Review / Done.
- WHEN thêm task mới, THEN nhập: tiêu đề, mô tả, deadline, gắn tag (Design/Code/Report/Test).
- WHEN kéo thả task sang cột mới, THEN trạng thái cập nhật realtime cả trên Mobile và Web.
- WHEN task được kéo sang "In Review", THEN giảng viên nhận FCM thông báo.

#### User Story 2: Nộp báo cáo tiến độ định kỳ
> *Là sinh viên, tôi muốn nộp báo cáo tiến độ (file PDF/Word) lên hệ thống tại các mốc quy định, để giảng viên xem xét và có version history rõ ràng.*

**Acceptance Criteria:**
- WHEN đến mốc báo cáo, THEN FCM nhắc nhở sinh viên "Còn 48 giờ đến hạn nộp báo cáo [mốc X]".
- WHEN sinh viên nộp file, THEN file được lưu với version số (v1, v2, v3...) không ghi đè phiên bản cũ.
- WHEN nộp thành công, THEN giảng viên nhận FCM "Sinh viên [Tên] đã nộp báo cáo mốc X".

---

### 1.2 Phân hệ Giảng viên Hướng dẫn (Web Dashboard)

#### User Story 3: Xem tổng quan tiến độ nhiều sinh viên
> *Là giảng viên hướng dẫn 10 sinh viên cùng lúc, tôi muốn xem bảng tổng hợp tiến độ tất cả trên một màn hình, để phát hiện sinh viên nào đang bị tụt hậu.*

**Acceptance Criteria:**
- WHEN mở Web, THEN bảng danh sách sinh viên với: tên, tên đề tài, mốc hiện tại, % hoàn thành (tính từ tasks Done/Total), ngày hoạt động cuối, trạng thái (On track / At risk / Overdue).
- WHEN "At risk" (chưa nộp trước deadline 3 ngày), THEN hàng đó bôi vàng.
- WHEN "Overdue" (đã qua deadline chưa nộp), THEN hàng đó bôi đỏ.

#### User Story 4: Xem và ghi chú báo cáo PDF
> *Là giảng viên, tôi muốn xem báo cáo PDF trong trình duyệt và highlight + comment trực tiếp trên file, để sinh viên sửa đúng chỗ mà không cần email đi lại.*

**Acceptance Criteria:**
- WHEN giảng viên mở báo cáo, THEN file PDF hiển thị inline trong Web với toolbar: Highlight / Comment.
- WHEN giảng viên highlight một đoạn văn và thêm comment, THEN comment được lưu vào Firestore liên kết với page + position.
- WHEN sinh viên mở báo cáo, THEN thấy các highlight và comment của giảng viên overlay lên PDF.
- WHEN giảng viên gửi feedback tổng hợp, THEN sinh viên nhận FCM.

---

### 1.3 Phân hệ Hội đồng Bảo vệ (Web)

#### User Story 5: Xem hồ sơ đồ án để chuẩn bị phản biện
> *Là thành viên hội đồng, tôi muốn xem báo cáo cuối và thông tin đồ án của từng sinh viên trước buổi bảo vệ, để chuẩn bị câu hỏi phản biện.*

**Acceptance Criteria:**
- WHEN thành viên HĐ được grant access cho buổi bảo vệ, THEN xem được: tên đề tài, mô tả, file báo cáo cuối, lịch sử tiến độ.
- THEN quyền truy cập tự động hết hạn 24 giờ sau buổi bảo vệ.

---

## II. YÊU CẦU PHI CHỨC NĂNG

| Thuộc tính | Yêu cầu |
|---|---|
| **File Versioning** | Tối đa 20 phiên bản/đề tài; tự động archive phiên bản cũ |
| **PDF Annotation** | Annotation sync realtime giữa giảng viên và sinh viên |
| **Notification Timing** | FCM nhắc deadline trước 48 giờ chính xác |
| **Mobile Performance** | Kanban board render 50 tasks trong ≤ 2 giây |

---

## III. KIẾN TRÚC HỆ THỐNG

```
┌──────────────────────────────────────────────────────────────┐
│                    THESISLINK SYSTEM                          │
├─────────────────┬────────────────────────────────────────────┤
│  Mobile + Web   │  Firestore + Cloud Storage                  │
│  (Sinh viên)    │                                             │
│                 │  Firestore:                                 │
│  Kanban board   │  - projects (đề tài)                       │
│  File upload    │  - tasks (Kanban items)                     │
│  Notifications  │  - milestones (mốc tiến độ)                │
│                 │  - submissions (file nộp)                   │
│  Web only:      │  - pdf_annotations                         │
│  - PDF viewer   │                                             │
│  - Annotations  │  Cloud Storage:                            │
│  (PDF.js embed) │  - reports/{projectId}/v{n}/               │
│                 │                                             │
│  Supervisor Web │  Scheduled FCF: deadline reminders         │
└─────────────────┴────────────────────────────────────────────┘

PDF Annotation Storage:
annotation = {
  submissionId, page, x, y, width, height,
  type: 'highlight' | 'comment',
  color: 'yellow',
  content: "Cần làm rõ thêm chỗ này...",
  authorId: supervisorId
}
```

---

## IV. MÔ HÌNH DỮ LIỆU

### Entity: ThesisProject (Đề tài đồ án)
```dart
class ThesisProject {
  final String id;
  final String title;
  final String description;
  final String studentId;
  final String supervisorId;
  final String semester;
  final List<String> councilMemberIds;
  final List<ProjectMilestone> milestones;
  final String status;             // 'active' | 'submitted' | 'defended' | 'passed' | 'failed'
  final DateTime createdAt;
}
```

### Entity: KanbanTask (Đầu việc Kanban)
```dart
class KanbanTask {
  final String id;
  final String projectId;
  final String title;
  final String description;
  final String column;             // 'todo' | 'in_progress' | 'in_review' | 'done'
  final String tag;                // 'design' | 'code' | 'report' | 'test'
  final DateTime? deadline;
  final int position;              // Thứ tự trong cột (cho kéo thả)
  final DateTime createdAt;
  final DateTime? completedAt;
}
```

### Entity: Submission (Bài nộp)
```dart
class Submission {
  final String id;
  final String projectId;
  final String milestoneId;
  final int version;               // 1, 2, 3...
  final String fileUrl;
  final String fileName;
  final double fileSizeMb;
  final String uploadedBy;
  final String status;             // 'pending_review' | 'reviewed' | 'accepted'
  final DateTime submittedAt;
}
```

### Entity: PdfAnnotation (Ghi chú PDF)
```dart
class PdfAnnotation {
  final String id;
  final String submissionId;
  final int page;
  final double xPercent;           // Relative position (0-100%)
  final double yPercent;
  final double widthPercent;
  final double heightPercent;
  final String type;               // 'highlight' | 'comment'
  final String? content;           // Text nội dung comment
  final String color;
  final String authorId;
  final DateTime createdAt;
}
```

---

## V. LUỒNG GIAO DIỆN (UI FLOW)

### Student App/Web Flow:
```
Login
    └── My Thesis
            ├── Kanban Board
            │       ├── Drag & drop tasks between columns
            │       └── Add/edit tasks
            ├── Milestones Timeline
            │       ├── List mốc với deadline
            │       └── Upload file → version tracking
            └── Notifications
```

### Supervisor Web Flow:
```
Login
    └── Supervisor Dashboard
            ├── Student Progress Table (color-coded)
            ├── Pending Submissions (to review)
            │       └── PDF Viewer
            │               ├── PDF.js inline
            │               ├── Highlight tool
            │               └── Comment sidebar
            └── Thesis History per Student
```

---

## VI. CÔNG NGHỆ SỬ DỤNG

| Layer | Package/Technology |
|---|---|
| **State Management** | `riverpod ^2.x` |
| **Kanban Drag & Drop** | `flutter_kanban ^0.x` hoặc custom `DraggableScrollableSheet` |
| **File Upload** | `file_picker ^6.x` |
| **PDF Viewer (Web)** | PDF.js embedded via `webview_flutter` hoặc iframe |
| **Firebase** | Auth, Firestore (realtime), Cloud Storage |
| **Push Notification** | `firebase_messaging ^14.x` |
| **Scheduled Reminders** | Cloud Scheduler + Firebase Functions |

---

## VII. CÁC ĐIỂM KỸ THUẬT QUAN TRỌNG

1. **Kanban Real-time Sync**: Dùng Firestore `snapshots()` cho `tasks` collection của project → cả Mobile và Web cập nhật ngay khi ai kéo task.
2. **Task Position Management**: Khi kéo task, cập nhật `position` integer (float để tránh re-index toàn bộ khi chèn giữa). Dùng kỹ thuật fractional indexing.
3. **PDF Annotation Overlay**: Web dùng PDF.js render PDF, overlay `<div>` absolute positioned theo phần trăm để hiển thị annotations từ Firestore.
4. **Deadline Reminder Function**: Cloud Scheduler chạy hàng ngày 8:00 → query milestones `dueDate == today + 2 days` → gửi FCM reminder cho sinh viên liên quan.
5. **File Version Chain**: Mỗi submission giữ `version` integer tăng dần; Cloud Storage path: `reports/{projectId}/{milestoneId}/v{version}/{filename}`. Không xóa phiên bản cũ.
