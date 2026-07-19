# BÀI 06. DANH SÁCH ĐỘNG, GRIDVIEW, CARD & QUẢN LÝ TRẠNG THÁI CỤC BỘ

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Dormitory Notice Board` - Bảng tin Ký túc xá Đại học Thủy Lợi (`Dynamic List & Grid Management App`) hỗ trợ hiển thị hàng nghìn thông báo theo dạng Danh sách (`ListView.builder`) hoặc Lưới (`GridView.builder`), tích hợp bộ lọc tìm kiếm theo thời gian thực và quản lý thao tác vuốt xóa (`Dismissible Item`) cực kỳ mượt mà.

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "BẢNG TIN KÝ TÚC XÁ VÀ NGƯỜI THỦ KHO THÔNG THÁI"

> *"Khi bạn có 10 thông báo, hãy xếp chúng lên bàn. Nhưng khi bạn có 10.000 thông báo, nếu bạn trải hết chúng ra cùng một lúc... chiếc bàn của bạn sẽ sập ngay lập tức!"*

Hãy tưởng tượng bạn được Ban quản lý Ký túc xá Đại học Thủy Lợi giao cho việc quản lý Bảng tin thông báo chung cho 5.000 sinh viên ở 11 tòa nhà. Mỗi ngày có hàng trăm thông tin mới: *Lịch cắt điện bảo trì, Thông báo thu tiền phòng, Tìm đồ thất lạc, Đăng ký hiến máu nhân đạo...*

Nếu bạn dùng cách làm thô sơ là in toàn bộ 10.000 tờ giấy thông báo ra và dán hết lên bức tường (`ListView` thường hoặc `SingleChildScrollView + Column`), điều gì sẽ xảy ra với chiếc điện thoại của sinh viên? Cỗ máy Flutter sẽ phải tốn hàng gigabyte RAM để vẽ và ghi nhớ màu sắc, chữ viết của cả 10.000 tờ thông báo cùng một lúc dù sinh viên mới chỉ nhìn thấy 4 tờ ở đầu màn hình! Kết quả: Ứng dụng bị giật lag, máy nóng ran và bật ngửa ra crash!

Để giải quyết bài toán này, Flutter mang đến cho bạn **"Người thủ kho thông thái" (`ListView.builder` và `GridView.builder`)**. Người thủ kho này áp dụng triết lý **"Nhìn thấy đến đâu, vẽ ra đến đó" (`Lazy Loading & Recycling`)**:

- Ông ta chỉ vẽ đúng 5 hoặc 6 tờ thông báo đang xuất hiện trong tầm mắt sinh viên trên màn hình điện thoại.
- Khi sinh viên vuốt ngón tay trượt màn hình lên trên, tờ thông báo số 1 vừa khuất khỏi đỉnh màn hình lập tức bị tháo ra khỏi bộ nhớ (`Recycled`). Ngay sau đó, phần khung trống đó được ông thủ kho tái chế, lập tức "thay áo" điền dữ liệu của tờ thông báo số 7 vào ở dưới đáy màn hình!
- Nhờ cơ chế tái chế kỳ diệu này, dù danh sách của bạn có dài đến 1 triệu dòng hay 10 triệu dòng, ứng dụng vẫn chỉ tốn bộ nhớ cho đúng 6 chiếc thẻ (`Card`) và chạy siêu mượt với tốc độ 60 khung hình/giây!

Hôm nay, bạn sẽ học cách huấn luyện "Người thủ kho thông thái" và xây dựng bảng tin Ký túc xá thông minh, linh hoạt chuyển đổi giữa góc nhìn Danh sách và góc nhìn Lưới chỉ với một cú chạm!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Hiệu năng Danh sách (`List Performance Mastery`):** Phân biệt sâu sắc cơ chế cấp phát bộ nhớ giữa `ListView` (Vẽ tĩnh toàn bộ) và `ListView.builder` / `ListView.separated` (Vẽ động lazy loading).
- **Thiết kế Lưới Đa hướng (`Grid Layout Design`):** Triển khai `GridView.builder` kết hợp `SliverGridDelegateWithFixedCrossAxisCount` để tự động chia cột giao diện theo kích thước màn hình.
- **Tương tác Vuốt xóa & Cánh báo (`Dismissible UX`):** Áp dụng widget `Dismissible` cho phép sinh viên vuốt ngang để xóa thông báo, kèm theo cơ chế hoàn tác (`Undo Action`) trong `SnackBar`.
- **Quản lý Trạng thái Cục bộ (`Local State Filtering`):** Xây dựng thanh tìm kiếm (`Search Bar`) và bộ lọc danh mục động bằng `setState()`, cập nhật danh sách tức thì khi gõ phím.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA KIẾN THỨC BẮT BUỘC TRƯỚC KHI LÀM LAB**  
> Hãy ghi nhớ 3 quy tắc vàng về Danh sách động trong Flutter:

1. **Thuộc tính `itemCount` là bắt buộc:** Khi sử dụng `ListView.builder(itemCount: ..., itemBuilder: ...)`, bạn **LUÔN LUÔN PHẢI TRUYỀN `itemCount: myList.length`**. Nếu quên `itemCount`, trình tạo danh sách sẽ lặp đi lặp lại vô tận cho đến khi tràn chỉ số (`IndexOutOfBoundException`)!
2. **Quy tắc `Key` trong `Dismissible`:** Khi bạn bọc một thẻ thông báo bằng widget `Dismissible(key: Key(item.id), ...)` để làm chức năng vuốt xóa, giá trị `key:` **BẮT BUỘC PHẢI LÀ DUY NHẤT** cho từng phần tử (chẳng hạn như ID thông báo `item.id`). Nếu dùng `Key` trùng nhau hoặc dùng chỉ số `index`, danh sách sẽ bị rối loạn và xóa nhầm thẻ!
3. Khởi tạo sẵn project thực hành số 06 bằng lệnh: `flutter create cse441_lab06`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Mô hình Dữ liệu (`Models`):** Lớp `DormNotice` mô tả thông tin thông báo KTX TLU.
- **Trình soạn thảo (`IDE`):** VS Code hoặc Android Studio.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Cơ chế Danh sách Động (`UI Wireframe & List Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 06](../assets/images/lab_06_ui.png)


Ứng dụng **TLU Notice Board & Gallery (`cse441_lab06`)** minh họa cơ chế vuốt xóa (`Dismissible`) trên danh sách `ListView.builder` siêu tiết kiệm RAM và chuyển đổi sang dạng lưới `GridView.builder`. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [📢]  BẢNG TIN & THÔNG BÁO TLU          [Lưới Grid ⊞]|
+-------------------------------------------------------+
|                                                       |
|   CHẾ ĐỘ 1: DANH SÁCH DỌC (`ListView.builder`)        |
|   +-----------------------------------------------+   |
|   | [CARD THÔNG BÁO 1 - VUỐT TRÁI ĐỂ XÓA <--- ]   |   |
|   |   🔥 [Khẩn cấp] Lịch cắt điện bảo trì KTX A1  |   |
|   |   BQL Ký túc xá - 14:30 Hôm nay               |   |
|   +-----------------------------------------------+   |
|   | [CARD THÔNG BÁO 2 - VUỐT PHẢI ĐỂ LƯU ---> ]   |   |
|   |   ℹ️ [Thông báo] Đăng ký phòng KTX Học kỳ 2   |   |
|   |   Phòng CT&CTSV - Ngày mai                    |   |
|   +-----------------------------------------------+   |
|                                                       |
|   CHẾ ĐỘ 2: KHI BẤM NÚT ĐỔI SANG LƯỚI (`GridView`)    |
|   +---------------------+   +---------------------+   |
|   | [🔥 Khẩn cấp]       |   | [ℹ️ Thông báo]      |   |
|   | Lịch cắt điện...    |   | Đăng ký phòng...    |   |
|   +---------------------+   +---------------------+   |
|   +---------------------+   +---------------------+   |
|   | [⭐ Sự kiện]        |   | [🎒 Học vụ]         |   |
|   | Hội thao sinh viên  |   | Lịch thi hết môn    |   |
|   +---------------------+   +---------------------+   |
|                                                       |
+-------------------------------------------------------+
|  [=== BOTTOM STATUS ===] Đang hiển thị: 8 thông báo   |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Cây Kiến trúc Danh sách Động (`Mermaid Lazy Loading Architecture`)
```mermaid
graph TD
    A[Scaffold] -->|appBar| B[AppBar: Toggle View Icon]
    B -->|onPressed| C[setState: _isGridView = !_isGridView]
    
    A -->|body| D{Kiểm tra _isGridView ?}
    
    D -->|false| E[ListView.builder]
    E -->|itemBuilder index 0..N| F[Dismissible : Key item.id]
    F -->|background Left/Right| G[Swipe Action Icons: Delete / Archive]
    F -->|child| H[Card: NoticeItemWidget]
    F -->|onDismissed| I[setState: _noticeList.removeAt index]
    
    D -->|true| J[GridView.builder : crossAxisCount 2]
    J -->|itemBuilder index 0..N| K[Card: GridNoticeCard]
    
    style A fill:#006666,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#ffcc00,stroke:#333,stroke-width:2px
    style E fill:#e6f2f2,stroke:#006666,stroke-width:2px
    style J fill:#fff8e7,stroke:#ff9900,stroke-width:2px
    style I fill:#ff3333,stroke:#333,stroke-width:1px,color:#fff
```

---

### Bước 1. Mô hình hóa Thông báo Ký túc xá (`DormNotice Model`)

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab06`, tạo tệp `lib/models/dorm_notice.dart`.
2. Định nghĩa lớp `DormNotice` và tạo sẵn một danh sách 8 thông báo mẫu thực tế với độ ưu tiên khác nhau:

#### 2. Mã nguồn `DormNotice`
```dart
// Tệp: lib/models/dorm_notice.dart
import 'package:flutter/material.dart';

enum NoticePriority { low, normal, urgent }

class DormNotice {
  final String id;
  final String title;
  final String content;
  final String category; // 'Điện/Nước', 'An ninh', 'Học tập', 'Sự kiện'
  final String date;
  final NoticePriority priority;
  bool isRead;

  DormNotice({
    required this.id,
    required this.title,
    required this.content,
    required this.category,
    required this.date,
    required this.priority,
    this.isRead = false,
  });

  // Màu sắc đại diện cho mức độ khẩn cấp
  Color get priorityColor {
    switch (priority) {
      case NoticePriority.urgent:
        return Colors.red.shade600;
      case NoticePriority.normal:
        return Colors.orange.shade700;
      case NoticePriority.low:
        return Colors.teal.shade600;
    }
  }

  String get priorityText {
    switch (priority) {
      case NoticePriority.urgent:
        return 'KHẨN CẤP';
      case NoticePriority.normal:
        return 'QUAN TRỌNG';
      case NoticePriority.low:
        return 'THÔNG TIN';
    }
  }
}

// Danh sách dữ liệu mẫu ban đầu
final List<DormNotice> initialDormNotices = [
  DormNotice(
    id: 'NOT_01',
    title: 'Lịch cắt điện bảo trì trạm biến áp T45',
    content: 'Ký túc xá thông báo sẽ tạm ngưng cung cấp điện toàn bộ cụm nhà K1, K2, K3 từ 08h00 đến 12h00 sáng Chủ Nhật (26/10) để bảo trì trạm biến áp mùa đông.',
    category: 'Điện/Nước',
    date: '24/10/2026',
    priority: NoticePriority.urgent,
  ),
  DormNotice(
    id: 'NOT_02',
    title: 'Đăng ký danh sách giữ xe đạp/xe máy Tháng 11',
    content: 'Sinh viên đang lưu trú tại KTX khẩn trương mang thẻ sinh viên và đăng ký xe xuống phòng BQL (Tầng 1 Nhà K2) để gia hạn thẻ xe tự động trước ngày 30/10.',
    category: 'An ninh',
    date: '23/10/2026',
    priority: NoticePriority.normal,
  ),
  DormNotice(
    id: 'NOT_03',
    title: 'Ngày hội Dọn dẹp & Xanh hóa phòng ở KTX',
    content: 'Chương trình thi đua phòng ở sạch đẹp toàn trường. Các phòng trưởng nhận túi rác sinh học miễn phí tại sảnh tầng 1 và cùng tổng vệ sinh vào 16h00 chiều nay.',
    category: 'Sự kiện',
    date: '22/10/2026',
    priority: NoticePriority.low,
  ),
  DormNotice(
    id: 'NOT_04',
    title: 'Phát hiện & Tìm chủ nhân thẻ ATM rơi tại Căn tin KTX',
    content: 'Bác bảo vệ nhà K4 có nhặt được 01 thẻ ATM Vietcombank mang tên NGUYEN VAN A. Bạn sinh viên nào đánh rơi vui lòng mang CCCD xuống phòng bảo vệ nhận lại.',
    category: 'An ninh',
    date: '21/10/2026',
    priority: NoticePriority.normal,
  ),
  DormNotice(
    id: 'NOT_05',
    title: 'Thông báo mở lớp ôn tập Toán cao cấp A1 miễn phí',
    content: 'CLB Học thuật TLU tổ chức chuỗi 3 buổi giải đề thi học kỳ Toán cao cấp dành cho sinh viên K68 tại Phòng sinh hoạt chung tầng 2 nhà K1 vào 19h30 tối thứ 5.',
    category: 'Học tập',
    date: '20/10/2026',
    priority: NoticePriority.low,
  ),
  DormNotice(
    id: 'NOT_06',
    title: 'CẢNH BÁO: Hiện tượng kẻ gian giả danh nhân viên thu tiền nước',
    content: 'Hiện nay xuất hiện đối tượng lạ vào các phòng thu tiền nước sinh hoạt. BQL khẳng định toàn bộ chi phí được trừ trực tiếp qua App trường, KHÔNG thu tiền mặt!',
    category: 'An ninh',
    date: '19/10/2026',
    priority: NoticePriority.urgent,
  ),
];
```

---

### Bước 2. Xây dựng Thẻ Thông báo (`NoticeCard Widget`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/widgets/notice_card.dart`. Thẻ này hiển thị huy hiệu ưu tiên, tiêu đề, danh mục, và có nút đánh dấu "Đã đọc / Chưa đọc" (`Mark as Read`):

#### 2. Mã nguồn `NoticeCard`
```dart
// Tệp: lib/ui/widgets/notice_card.dart
import 'package:flutter/material.dart';
import '../../models/dorm_notice.dart';

class NoticeCard extends StatelessWidget {
  final DormNotice notice;
  final VoidCallback onToggleRead;

  const NoticeCard({
    super.key,
    required this.notice,
    required this.onToggleRead,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      elevation: notice.isRead ? 1 : 4,
      color: notice.isRead ? Colors.grey.shade100 : Colors.white,
      margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: BorderSide(
          color: notice.isRead ? Colors.transparent : notice.priorityColor.withOpacity(0.4),
          width: 1.5,
        ),
      ),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Dải trên: Huy hiệu khẩn cấp & Thời gian
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                  decoration: BoxDecoration(
                    color: notice.priorityColor.withOpacity(0.15),
                    borderRadius: BorderRadius.circular(20),
                  ),
                  child: Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Icon(Icons.label_important_rounded, size: 14, color: notice.priorityColor),
                      const SizedBox(width: 4),
                      Text(
                        notice.priorityText,
                        style: TextStyle(color: notice.priorityColor, fontWeight: FontWeight.w900, fontSize: 11),
                      ),
                    ],
                  ),
                ),
                Text(notice.date, style: TextStyle(fontSize: 12, color: Colors.grey.shade600)),
              ],
            ),
            const SizedBox(height: 10),

            // Tiêu đề thông báo
            Text(
              notice.title,
              style: TextStyle(
                fontSize: 16,
                fontWeight: notice.isRead ? FontWeight.w600 : FontWeight.w900,
                color: notice.isRead ? Colors.grey.shade700 : Colors.black87,
                decoration: notice.isRead ? TextDecoration.lineThrough : TextDecoration.none,
              ),
            ),
            const SizedBox(height: 6),

            // Nội dung chi tiết (cắt ngắn maxLines 3)
            Text(
              notice.content,
              maxLines: 3,
              overflow: TextOverflow.ellipsis,
              style: TextStyle(fontSize: 13, color: Colors.grey.shade700, height: 1.4),
            ),
            const Divider(height: 20),

            // Dải dưới: Danh mục & Nút đánh dấu đã đọc
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                  decoration: BoxDecoration(color: Colors.blue.shade50, borderRadius: BorderRadius.circular(6)),
                  child: Text(notice.category, style: TextStyle(color: Colors.blue.shade800, fontWeight: FontWeight.bold, fontSize: 11)),
                ),
                InkWell(
                  onTap: onToggleRead,
                  borderRadius: BorderRadius.circular(20),
                  child: Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                    child: Row(
                      children: [
                        Icon(
                          notice.isRead ? Icons.mark_email_read_rounded : Icons.mark_email_unread_rounded,
                          size: 18,
                          color: notice.isRead ? Colors.green : Colors.blue,
                        ),
                        const SizedBox(width: 4),
                        Text(
                          notice.isRead ? 'Đã hiểu' : 'Chưa đọc',
                          style: TextStyle(fontSize: 12, fontWeight: FontWeight.bold, color: notice.isRead ? Colors.green : Colors.blue),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
```

---

### Bước 3. Xây dựng Bảng tin Tổng (`DormNoticeBoardScreen`) - Chuyển đổi List/Grid & Vuốt Xóa

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/dorm_notice_board_screen.dart`. Màn hình này quản lý danh sách thông báo bằng `setState`, có thanh tìm kiếm lọc theo tên/nội dung, có nút chuyển đổi góc nhìn (`ListView <-> GridView`), và cho phép vuốt sang phải để xóa thông báo (`Dismissible`):

#### 2. Mã nguồn `DormNoticeBoardScreen`
```dart
// Tệp: lib/ui/dorm_notice_board_screen.dart
import 'package:flutter/material.dart';
import '../models/dorm_notice.dart';
import 'widgets/notice_card.dart';

class DormNoticeBoardScreen extends StatefulWidget {
  const DormNoticeBoardScreen({super.key});

  @override
  State<DormNoticeBoardScreen> createState() => _DormNoticeBoardScreenState();
}

class _DormNoticeBoardScreenState extends State<DormNoticeBoardScreen> {
  // Danh sách gốc chứa toàn bộ thông báo
  final List<DormNotice> _allNotices = List.from(initialDormNotices);
  
  // Danh sách kết quả sau khi lọc theo từ khóa tìm kiếm
  List<DormNotice> _filteredNotices = [];
  
  // Trạng thái góc nhìn: false = ListView, true = GridView
  bool _isGridView = false;
  
  // Từ khóa tìm kiếm hiện tại
  String _searchQuery = '';
  String _selectedCategory = 'Tất cả';

  final List<String> _categories = ['Tất cả', 'Điện/Nước', 'An ninh', 'Học tập', 'Sự kiện'];

  @override
  void initState() {
    super.initState();
    _applyFilter();
  }

  // Phương thức lọc thông báo theo Từ khóa và Danh mục
  void _applyFilter() {
    setState(() {
      _filteredNotices = _allNotices.where((notice) {
        final matchesQuery = notice.title.toLowerCase().contains(_searchQuery.toLowerCase()) ||
                             notice.content.toLowerCase().contains(_searchQuery.toLowerCase());
        final matchesCategory = _selectedCategory == 'Tất cả' || notice.category == _selectedCategory;
        return matchesQuery && matchesCategory;
      }).toList();
    });
  }

  // Đảo trạng thái Đã đọc / Chưa đọc
  void _toggleReadStatus(DormNotice notice) {
    setState(() {
      notice.isRead = !notice.isRead;
    });
  }

  // Xóa thông báo với cơ chế Hoàn tác (Undo)
  void _deleteNotice(DormNotice notice, int index) {
    setState(() {
      _allNotices.removeWhere((item) => item.id == notice.id);
      _applyFilter();
    });

    // Hiện SnackBar cho phép bấm Hoàn tác
    ScaffoldMessenger.of(context).clearSnackBars();
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text('Đã gỡ thông báo: "${notice.title}"'),
        behavior: SnackBarBehavior.floating,
        action: SnackBarAction(
          label: 'HOÀN TÁC (UNDO)',
          textColor: Colors.amber,
          onPressed: () {
            setState(() {
              _allNotices.insert(index, notice);
              _applyFilter();
            });
          },
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('BẢNG TIN KÝ TÚC XÁ TLU', style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
        actions: [
          // NÚT CHUYỂN ĐỔI GÓC NHÌN (LIST vs GRID)
          IconButton(
            icon: Icon(_isGridView ? Icons.view_list_rounded : Icons.grid_view_rounded, size: 26),
            tooltip: _isGridView ? 'Chuyển sang dạng Danh sách' : 'Chuyển sang dạng Lưới',
            onPressed: () {
              setState(() {
                _isGridView = !_isGridView;
              });
            },
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: Column(
        children: [
          // 1. THANH TÌM KIẾM & BỘ LỌC DANH MỤC
          Container(
            padding: const EdgeInsets.all(16),
            color: Colors.white,
            child: Column(
              children: [
                TextField(
                  onChanged: (value) {
                    _searchQuery = value;
                    _applyFilter();
                  },
                  decoration: InputDecoration(
                    hintText: 'Tìm từ khóa (VD: cắt điện, thẻ ATM...)...',
                    prefixIcon: const Icon(Icons.search_rounded, color: Colors.teal),
                    suffixIcon: _searchQuery.isNotEmpty
                        ? IconButton(
                            icon: const Icon(Icons.clear_rounded),
                            onPressed: () {
                              _searchQuery = '';
                              _applyFilter();
                            },
                          )
                        : null,
                    border: OutlineInputBorder(borderRadius: BorderRadius.circular(12)),
                    contentPadding: const EdgeInsets.symmetric(horizontal: 16),
                  ),
                ),
                const SizedBox(height: 12),
                
                // Dải chọn danh mục (Category Chips)
                SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: Row(
                    children: _categories.map((category) {
                      final isSelected = _selectedCategory == category;
                      return Padding(
                        padding: const EdgeInsets.only(right: 8),
                        child: ChoiceChip(
                          label: Text(category, style: TextStyle(fontWeight: isSelected ? FontWeight.bold : FontWeight.normal)),
                          selected: isSelected,
                          selectedColor: Colors.teal.shade100,
                          onSelected: (selected) {
                            if (selected) {
                              _selectedCategory = category;
                              _applyFilter();
                            }
                          },
                        ),
                      );
                    }).toList(),
                  ),
                ),
              ],
            ),
          ),

          // 2. HIỂN THỊ DANH SÁCH HOẶC LƯỚI THÔNG BÁO
          Expanded(
            child: _filteredNotices.isEmpty
                ? Center(
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Icon(Icons.inbox_rounded, size: 64, color: Colors.grey.shade400),
                        const SizedBox(height: 12),
                        Text('Không tìm thấy thông báo nào phù hợp!', style: TextStyle(color: Colors.grey.shade600, fontSize: 16)),
                      ],
                    ),
                  )
                : (_isGridView ? _buildGridView() : _buildListView()),
          ),
        ],
      ),
    );
  }

  // Xây dựng góc nhìn Danh sách (ListView.builder)
  Widget _buildListView() {
    return ListView.builder(
      padding: const EdgeInsets.only(top: 8, bottom: 24),
      itemCount: _filteredNotices.length,
      itemBuilder: (context, index) {
        final notice = _filteredNotices[index];
        // BỌC TRONG DISMISSIBLE ĐỂ VUỐT XÓA
        return Dismissible(
          key: Key(notice.id), // KEY BẮT BUỘC KHÔNG ĐƯỢC TRÙNG NHAU
          direction: DismissDirection.endToStart, // Chỉ cho phép vuốt từ phải sang trái
          background: Container(
            margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
            decoration: BoxDecoration(color: Colors.red.shade600, borderRadius: BorderRadius.circular(16)),
            alignment: Alignment.centerRight,
            padding: const EdgeInsets.only(right: 24),
            child: const Icon(Icons.delete_sweep_rounded, color: Colors.white, size: 32),
          ),
          onDismissed: (direction) {
            _deleteNotice(notice, index);
          },
          child: NoticeCard(
            notice: notice,
            onToggleRead: () => _toggleReadStatus(notice),
          ),
        );
      },
    );
  }

  // Xây dựng góc nhìn Lưới 2 cột (GridView.builder)
  Widget _buildGridView() {
    return GridView.builder(
      padding: const EdgeInsets.all(16),
      gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
        crossAxisCount: 2, // 2 cột nằm ngang
        crossAxisSpacing: 12,
        mainAxisSpacing: 12,
        childAspectRatio: 0.72, // Tỷ lệ chiều rộng/chiều cao của từng ô Lưới
      ),
      itemCount: _filteredNotices.length,
      itemBuilder: (context, index) {
        final notice = _filteredNotices[index];
        return NoticeCard(
          notice: notice,
          onToggleRead: () => _toggleReadStatus(notice),
        );
      },
    );
  }
}
```

---

### Bước 4. Lắp ráp Điểm khởi chạy (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/dorm_notice_board_screen.dart';

void main() => runApp(const Lab06ListGridApp());

class Lab06ListGridApp extends StatelessWidget {
  const Lab06ListGridApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Dorm Notice Board',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const DormNoticeBoardScreen(),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Bảng tin Ký túc xá xuất hiện. Hãy thử gõ chữ `"cắt điện"` vào ô tìm kiếm -> Ngay lập tức chỉ còn lại đúng 1 thông báo hiển thị! Thử bấm icon trên `AppBar` để chuyển sang dạng Lưới 2 cột cực kỳ đẹp mắt. Vuốt ngang một thông báo sang trái -> Thẻ biến mất kèm theo thông báo và nút **[HOÀN TÁC (UNDO)]**!

---

### 🔬 PHÂN TÍCH VI KIẾN TRÚC & GIẢNG GIẢI CẶN KẼ BẢN CHẤT CÔNG NGHỆ (`LINE-BY-LINE PEDAGOGICAL & ENGINE ANATOMY`)

Để đảm bảo chất lượng giảng dạy chuyên sâu, dưới đây là phân tích vi kiến trúc và hướng dẫn giải quyết tận gốc các vấn đề kỹ thuật trọng tâm của bài thực hành:

#### 1. Bóc tách Cơ chế Vận hành cốt lõi (`Engine & Architecture Dissection`)
- **Nguyên lý Ràng buộc Kích thước từ Lớp Cha (`Constraints Go Down, Sizes Go Up, Parent Sets Position`):**
  - Trong kiến trúc bố cục (`Layout Pipeline`) của Flutter, một Widget con không bao giờ có thể tự quyết định kích thước tuyệt đối của nó! Quy trình luôn diễn ra theo 3 bước chặt chẽ:
    1. Widget cha gửi các ràng buộc (`BoxConstraints: minWidth, maxWidth, minHeight, maxHeight`) xuống cho con.
    2. Widget con tính toán kích thước mong muốn của mình bên trong khung ràng buộc đó, rồi báo cáo kích thước ngược lên cho cha (`Sizes Go Up`).
    3. Widget cha quyết định đặt con ở tọa độ `(x, y)` nào trên màn hình (`Parent Sets Position`).
  - *Việc thấu hiểu nguyên lý này giúp giảng viên giải thích tận gốc tại sao `Container(width: 1000)` bên trong một `SizedBox(width: 200)` vẫn chỉ có thể rộng tối đa `200px`!*

#### 2. Phân tích Lỗi Kỹ thuật Thường gặp & Phương pháp Tối ưu (`Micro-Debugging & Optimization`)
- **Tránh thảm họa Vẽ lại Dư thừa (`Unnecessary Widget Rebuilds` & `markNeedsBuild`):**
  - Khi một Widget gọi `setState()`, toàn bộ hàm `build()` của Widget đó và tất cả các con cháu bên dưới sẽ bị gọi lại để tạo cây Widget mới.
  - *Chiến lược tối ưu chuẩn Đại học:*
    1. Tách nhỏ Widget (`Widget Decomposition`): Nếu chỉ cần đổi màu một nút bấm nhỏ, hãy tách riêng nút bấm đó thành một `StatefulWidget` nhỏ độc lập thay vì gọi `setState` trên toàn bộ màn hình `Scaffold`.
    2. Tận dụng triệt để từ khóa `const`: Các Widget `const` sẽ được cỗ máy `Element Tree` bỏ qua hoàn toàn trong quá trình so sánh (`Diffing Phase`), giảm tải 80% công việc cho CPU/GPU!
    3. Dùng `RepaintBoundary` khi có các khối đồ họa phức tạp (như biểu đồ, bản đồ) để tách lớp vẽ GPU (`Skia Render Layer`), ngăn chặn việc vẽ lại khi các thành phần xung quanh thay đổi.

---

## V. BÀI TẬP TỰ LUYỆN & MỞ RỘNG (`HOMEWORK & EXTRA CHALLENGES`)

### 1. Thử thách Cơ bản (Bắt buộc)
1. Thêm 02 thông báo mới vào danh sách `initialDormNotices` liên quan đến phòng ở hoặc chuyên ngành thực tế của bạn.
2. Sửa thuộc tính `direction` trong `Dismissible` thành `DismissDirection.horizontal` để cho phép sinh viên vuốt xóa được sang **CẢ HAI BÊN** (trái và phải).

### 2. Thử thách Nâng cao (Khuyến khích)
Sử dụng `ListView.separated` thay vì `ListView.builder`. Phương thức `separated` có thêm thuộc tính `separatorBuilder: (context, index) => ...`. Hãy dùng thuộc tính này để chèn một đường kẻ ngang `Divider(color: Colors.teal.shade200)` hoặc một banner quảng cáo nhỏ vào giữa mỗi 3 thẻ thông báo!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Lazy Loading:** Tại sao `ListView.builder` lại tiêu thụ bộ nhớ RAM ít gấp hàng trăm lần so với việc dùng `SingleChildScrollView + Column(children: myList.map(...))` khi ứng dụng cần hiển thị một danh sách chứa 5.000 phần tử?
2. **Quy tắc `Key`:** Trong widget `Dismissible`, điều gì sẽ xảy ra với ứng dụng nếu bạn gán thuộc tính `key: Key(index.toString())` thay vì dùng ID duy nhất `key: Key(notice.id)` khi thực hiện thao tác vuốt xóa phần tử đầu tiên?
3. **GridView Layout:** Thuộc tính `childAspectRatio: 0.72` bên trong `SliverGridDelegateWithFixedCrossAxisCount` mang ý nghĩa gì? Nếu bạn đổi con số này từ `0.72` lên `1.5`, hình dáng của các thẻ thông báo trong dạng Lưới sẽ bị biến đổi như thế nào?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab06.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab06/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_list_view_filter.png`: Ảnh chụp màn hình khi đang gõ từ khóa lọc trên ô tìm kiếm ở chế độ Danh sách.
- [ ] `02_grid_view_display.png`: Ảnh chụp màn hình khi đã chuyển sang góc nhìn Lưới (`GridView` 2 cột).
- [ ] `03_dismissible_undo.png`: Ảnh chụp khoảnh khắc vừa vuốt xóa một thông báo kèm thanh `SnackBar` chứa nút **HOÀN TÁC (UNDO)**.
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`A Dismissible widget is still part of the tree.\nMake sure to check out the Dismissible.onDismissed handler`** | Trong hàm `onDismissed: (direction) { ... }`, bạn đã hiển thị thông báo nhưng **quên không xóa phần tử đó khỏi danh sách gốc (`_allNotices.remove(...)`)** hoặc quên gọi bên trong `setState()`. | Luôn đảm bảo xóa phần tử khỏi mảng dữ liệu trong `setState(() { _allNotices.removeWhere(...); })` ngay khi sự kiện `onDismissed` kích hoạt. |
| **`Duplicate keys found.\nIf multiple widgets inside a tree share the same key...`** | Bạn sử dụng `Key` không duy nhất cho `Dismissible` (ví dụ gán cùng một ID cho nhiều thẻ hoặc dùng giá trị mặc định cố định). | Kiểm tra và bảo đảm rằng mỗi đối tượng `DormNotice` có một `id` duy nhất (`NOT_01`, `NOT_02`...) và gán `key: Key(notice.id)`. |
| **Các thẻ trong `GridView` bị ép lùn lại khiến chữ bên trong bị tràn hoặc che khuất** | Thuộc tính `childAspectRatio` (Tỷ lệ Rộng/Cao) đang được đặt con số quá lớn (ví dụ `1.0` hoặc `1.2` - hình vuông/chữ nhật ngang). | Giảm nhỏ con số `childAspectRatio` xuống tầm `0.68 - 0.75` để thẻ Lưới có hình chữ nhật đứng, tạo đủ không gian dọc cho chữ viết. |
| **Gõ từ khóa vào ô tìm kiếm nhưng danh sách bên dưới đứng im không cập nhật kết quả** | Bạn đã lọc ra danh sách mới `_filteredNotices = ...` nhưng **quên không đặt khối lệnh lọc đó bên trong phương thức `setState(() { ... })`**. | Bọc toàn bộ logic lọc danh sách vào bên trong `setState(() { _filteredNotices = ... });` để yêu cầu giao diện vẽ lại. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Làm việc với danh sách dài trong Flutter (`Long Lists`):** [https://docs.flutter.dev/cookbook/lists/long-lists](https://docs.flutter.dev/cookbook/lists/long-lists)
2. **Tạo lưới giao diện với GridView (`Create a grid`):** [https://docs.flutter.dev/cookbook/lists/grid-lists](https://docs.flutter.dev/cookbook/lists/grid-lists)
3. **Tạo hiệu ứng vuốt xóa phần tử (`Dismissible Item`):** [https://docs.flutter.dev/cookbook/gestures/dismissible](https://docs.flutter.dev/cookbook/gestures/dismissible)
4. **Quản lý trạng thái và danh sách (`Stateful Lists`):** [https://api.flutter.dev/flutter/widgets/ListView-class.html](https://api.flutter.dev/flutter/widgets/ListView-class.html)

---

---

# PHẦN VI: NHIỆM VỤ THỰC HÀNH BẮT BUỘC & QUAY VIDEO BẢO VỆ (`PHÒNG CHỐNG AI & COPY`)

> [!CAUTION]
> **QUY ĐỊNH BẮT BUỘC VỀ TRUNG THỰC HỌC THUẬT & QUAY VIDEO OBS STUDIO**
> Để phòng chống tuyệt đối tình trạng sinh viên lười làm bài tập, copy-paste mã nguồn của bạn khác hoặc lạm dụng AI sinh code mà không hiểu bản chất kỹ thuật, sinh viên **BẮT BUỘC** phải thực hiện đầy đủ 2 mục nhiệm vụ dưới đây và quay video giải thích trực tiếp trên phần mềm **OBS Studio**:
> - **Bố cục OBS Studio (`Three-Source Layout`)**: Bắt buộc mở đồng thời 3 cửa sổ: (1) Trình VS Code/Android Studio (`60%`); (2) Máy ảo Emulator đang chạy app (`25%`); (3) **Webcam sinh viên PiP (`15%` góc phải dưới - bắt buộc hiển thị rõ mặt thật suốt video)**.
> - **Thuyết minh giọng nói thật (`Live Voiceover`)**: Giải thích mạch lạc bằng tiếng Việt. **NGHIÊM CẤM 100%** sử dụng giọng lồng tiếng AI (Google Translate, FPT AI, ElevenLabs...), quay video im lặng hoặc nhờ người khác đọc hộ.
> - **Thử thách Live Code & Hot Reload**: Trong video, sinh viên **BẮT BUỘC** thực hiện chỉnh sửa trực tiếp (`Live modification`) ít nhất 1 chi tiết code (ví dụ: đổi tiêu đề `AppBar` hoặc màu sắc) và nhấn `Ctrl + S` (`Hot Reload`) để chứng minh ứng dụng cập nhật tức thì trên Emulator từ đúng code đang mở!

---

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 06)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 06**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm mức độ ưu tiên mới vào enum NoticePriority: critical (Tối khẩn). Cập nhật logic trong widget NoticeCard để nếu thông báo thuộc mức critical, màu viền và nhãn sẽ có màu Tím đậm (Colors.purple) kèm icon cảnh báo nguy hiểm (Icons.dangerous).
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Xây dựng tính năng "Đánh dấu đã đọc (Mark as Read)": Thêm thuộc tính bool isRead = false vào lớp DormNotice. Khi người dùng nhấn giữ (onLongPress) vào thẻ NoticeCard, đổi trạng thái isRead = true, làm nhạt màu nền thẻ (Colors.grey.shade200) và hiển thị icon dấu tích kép (Icons.done_all).

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 06: ỨNG DỤNG ĐẶT SÂN THỂ THAO & CÂU LẠC BỘ CAMPUS TLU ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Sử dụng kiểu liệt kê `Enum` (`FieldStatus: available, booked, maintenance`) và quản lý trạng thái tương tác cục bộ để xây dựng sơ đồ đặt sân bóng đá và sân cầu lông trong Khu liên hợp thể thao ĐHTL.
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Hiển thị sơ đồ sân trực quan dạng lưới (`GridView`). Sinh viên chạm vào một sân đang trống (`available` - Màu xanh biển) để chọn giờ đá, hệ thống chuyển sân đó sang trạng thái `Đang chọn (`selected` - Màu vàng)`. Khi bấm nút xác nhận đặt sân phía dưới, sân lập tức chuyển sang trạng thái `Đã đặt (`booked` - Màu đỏ chìm)`.
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Tích hợp chức năng hiển thị tóm tắt đơn đặt sân phía dưới: Hiển thị danh sách các sân đang được chọn, tổng thời lượng và tự động tính toán số tiền thuê sân phải thanh toán (ví dụ: Sân bóng đá 7 người - 300,000 VNĐ/ca 90 phút).

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 06
 └── Chỉ chuột vào thanh địa chỉ thư mục dự án mang đúng tên MSV của mình trên IDE và comment chữ ký số

[00:45 - 03:00] BƯỚC 2: PHÂN TÍCH CODE & GIẢI THÍCH TODO MỤC 1 (2 Phút 15 Giây)
 ├── Mở tệp lib/main.dart của bài Lab hướng dẫn, trình bày logic luồng hoạt động chính
 └── Chỉ rõ từng dòng code vừa tự viết để hoàn thiện TODO 1 và TODO 2, giải thích vì sao dùng cú pháp đó

[03:00 - 05:30] BƯỚC 3: LIVE DEMO & PHÂN TÍCH BÀI TẬP ĐỘC LẬP MỤC 2 (2 Phút 30 Giây)
 ├── Chuyển sang dự án Bài tập Tự nghiên cứu & Phát triển độc lập (Independent Project)
 ├── Live Demo trực tiếp các chức năng đã tự xây dựng trên Emulator (nhập form, cuộn danh sách, test lỗi validation)
 ├── THỬ THÁCH LIVE CODE: Sửa trực tiếp 1 chi tiết code (ví dụ: đổi text tiêu đề AppBar hoặc màu sắc) ngay trên video
 └── Nhấn Ctrl + S / Hot Reload để chứng minh giao diện ứng dụng lập tức thay đổi tức thì trên màn hình

[05:30 - 06:00] BƯỚC 4: TỔNG KẾT & TỰ ĐÁNH GIÁ (30 Giây)
 ├── Nêu 2 kiến thức đúc kết và 1 khó khăn thực tế tự debug thành công
 └── Lời cảm ơn và kết thúc báo cáo
```

---

## MỤC 4: QUY CHUẨN NỘP BÀI TRÊN YOUTUBE & MINH CHỨNG TRUNG THỰC
- **Định dạng video**: Xuất video `.MP4` (`1080p/720p`, `30 FPS`), tải lên kênh **YouTube cá nhân** dưới chế độ **Không công khai (`Unlisted`)** hoặc **Công khai (`Public`)**.
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 06: Bảng tin Ký túc xá TLU — Kiểu liệt kê () & Quản lý trạng thái cục bộ - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
