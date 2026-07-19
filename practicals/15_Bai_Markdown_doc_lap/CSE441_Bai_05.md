# BÀI 05. ĐIỀU HƯỚNG ĐA MÀN HÌNH & TRUYỀN NHẬN DỮ LIỆU (`MULTI-SCREEN NAVIGATION`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Event Explorer` - Ứng dụng Khám phá Sự kiện Đại học Thủy Lợi (`TLU Event Management App`) cho phép điều hướng qua lại giữa 3 màn hình (`Home -> Event Detail -> Booking Confirmation`) bằng cả 2 cơ chế: **Thực thể trực tiếp (`Direct Push`)** và **Định tuyến có tên (`Named Routes`)**, kèm theo khả năng truyền dữ liệu an toàn (`Data Passing & Return Arguments`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "CHUYẾN TÀU TỐC HÀNH CAMPUS VÀ NHỮNG TẤM VÉ THÔNG HÀNH"

> *"Điều hướng giữa các màn hình trong ứng dụng di động cũng giống như việc bạn xếp những chiếc đĩa sứ lên trên một chồng đĩa cao (`Stack`), rồi khéo léo lấy từng chiếc đĩa từ trên đỉnh xuống (`Push & Pop`)."*

Hãy tưởng tượng một chuyến tàu tốc hành chở sinh viên đi từ **Ga chính (`Home Screen`)** của Đại học Thủy Lợi đến **Ga Sự kiện Ký túc xá (`Detail Screen`)** để tham gia đêm nhạc chào tân sinh viên. Để chuyến đi diễn ra suôn sẻ và không bị lạc đường, người trưởng tàu (Chính là hệ thống `Navigator` trong Flutter) áp dụng các quy tắc vận hành sau:

1. **Thêm một toa tàu vào đường ray (`Navigator.push`):** Khi bạn đang ở màn hình Danh sách sự kiện và bấm vào một sự kiện âm nhạc, `Navigator` sẽ lấy màn hình Chi tiết sự kiện đặt chồng đè lên trên màn hình hiện tại. Lúc này, trên góc trái màn hình mới sẽ tự động xuất hiện một chiếc nút **Mũi tên quay lại (`Back Button`)**.
2. **Rời khỏi toa tàu, quay về ga cũ (`Navigator.pop`):** Khi bạn bấm nút quay lại (hoặc gọi lệnh `Navigator.pop(context)`), chiếc màn hình trên cùng sẽ được nhấc ra khỏi chồng đĩa, trả lại màn hình Danh sách sự kiện lúc nãy đang nằm chờ ở bên dưới.
3. **Tấm vé thông hành mang the quà (`Data Passing & Return`):** Bạn không thể đến tham gia sự kiện tay không! Khi `push` sang màn hình Chi tiết, bạn gửi theo một tấm vé chứa thông tin mã sự kiện (`Event ID: TLU_MUSIC_2026`). Và điều tuyệt vời nhất? Khi sinh viên bấm nút `"Đăng ký tham gia"` ở màn hình Chi tiết rồi quay về (`pop`), họ mang về cho màn hình Danh sách một hộp quà phản hồi: *"🎉 Bạn đã đăng ký thành công số ghế A12!"*. Màn hình Danh sách nhận được hộp quà, lập tức hiển thị một thông báo chúc mừng!
4. **Bản đồ các nhà ga có tên (`Named Routes`):** Thay vì mỗi lần đi tàu lại phải chỉ tay mô tả chi tiết: *"Hãy đưa tôi đến cái ga có tường màu vàng..."* (`Direct Push`), bạn chỉ cần đọc tên mã nhà ga: *"Cho tôi 1 vé đi `/event-detail`!"*. Hệ thống định tuyến (`Named Routes`) sẽ tự động tra cứu bản đồ (`routes table`) và đưa bạn đến đúng nơi chỉ trong 1 mili-giây!

Hôm nay, bạn sẽ chính thức trở thành người trưởng tàu tài ba điều khiển mọi luồng chuyển dịch trong ứng dụng Flutter của mình!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Làm chủ Lập trình Điều hướng (`Navigation Stack Mastery`):** Hiểu rõ cơ chế quản lý màn hình theo mô hình LIFO (`Last-In, First-Out`) thông qua các phương thức cốt lõi: `Navigator.push`, `Navigator.pop`, `Navigator.pushReplacement`.
- **Truyền & Nhận Dữ liệu Xuôi - Ngược (`Two-Way Data Flow`):** Thành thạo việc truyền tham số đối tượng (`EventModel`) từ màn hình cha sang màn hình con thông qua Constructor, và sử dụng `Async/Await/Future` để lắng nghe dữ liệu phản hồi khi màn hình con đóng lại.
- **Quản lý Định tuyến Chuyên nghiệp (`Named Routes Architecture`):** Xây dựng bảng định tuyến (`routes table`) và khai thác phương thức `onGenerateRoute` cùng `RouteSettings.arguments` để xử lý các đường dẫn phức tạp.
- **Thiết kế Trải nghiệm Điều hướng (`UX Navigation Design`):** Tích hợp `BottomNavigationBar` cho điều hướng tab ngang và xử lý an toàn sự kiện bấm nút Back của hệ điều hành Android (`PopScope / WillPop`).

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA HIỂU BIẾT TRƯỚC KHI BẮT ĐẦU**  
> Hãy đọc kỹ bảng phân biệt dưới đây để không bị nhầm lẫn khi chọn phương thức điều hướng:

| Phương thức điều hướng | Bản chất kỹ thuật (`Stack Behavior`) | Trường hợp ứng dụng thực tế |
| :--- | :--- | :--- |
| **`Navigator.push(context, ...)`** | Đặt màn hình mới (`Screen B`) chồng lên trên màn hình hiện tại (`Screen A`). | Từ Danh sách sản phẩm -> Xem chi tiết sản phẩm. (Có nút Back để quay lại). |
| **`Navigator.pop(context, [result])`** | Gỡ bỏ màn hình trên cùng (`Screen B`) khỏi chồng Stack, quay về (`Screen A`). | Đóng màn hình chi tiết, hoặc bấm nút Hủy/Lưu trên một Form. |
| **`Navigator.pushReplacement(context, ...)`** | Xóa màn hình hiện tại (`Screen A`) khỏi Stack và thay thế bằng màn hình mới (`Screen B`). | Từ Màn hình Đăng nhập (`Login`) -> Màn hình Trang chủ (`Home`). (Ngăn người dùng bấm Back quay lại Login!). |
| **`Navigator.pushAndRemoveUntil(...)`** | Xóa sạch toàn bộ lịch sử các màn hình cũ trong Stack và khởi tạo màn hình mới làm gốc. | Sau khi người dùng bấm Đăng xuất (`Logout`) -> Về màn hình Chào mừng. |

Khởi tạo sẵn project thực hành số 05 bằng lệnh: `flutter create cse441_lab05`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Mô hình Dữ liệu (`Models`):** Lớp `CampusEvent` mô tả chi tiết sự kiện và lớp `BookingConfirmation` mô tả kết quả đặt chỗ.
- **Trình soạn thảo (`IDE`):** VS Code hoặc Android Studio.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Luồng Điều hướng (`UI Wireframe & Navigation Flow`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 05](../assets/images/lab_05_ui.png)


Ứng dụng **TLU Event Explorer & Booking (`cse441_lab05`)** chuyển tiếp dữ liệu hai chiều qua lại giữa Màn hình Danh sách Sự kiện (`Screen A`) và Màn hình Chi tiết Đặt chỗ (`Screen B`). Dưới đây là sơ đồ trực quan luồng đi và về:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
MÀN HÌNH A: DANH SÁCH SỰ KIỆN TLU            MÀN HÌNH B: CHI TIẾT & ĐĂNG KÝ
+-----------------------------------+        +-----------------------------------+
| [=== APP BAR ===]                 |        | [<-] SỰ KIỆN CHI TIẾT             |
| SỰ KIỆN KHUÔN VIÊN TLU 2026       |        +-----------------------------------+
+-----------------------------------+        | [HÌNH ẢNH BANNER SỰ KIỆN TLU]     |
| [HUY HIỆU TRẠNG THÁI]             |        |                                   |
| 🎉 Bạn vừa đặt chỗ thành công!    |  PUSH  | 🎤 Hội thảo AI & Lập trình Mobile |
+-----------------------------------+ =====> | 📅 15/08/2026 | 📍 Hội trường T45 |
| CARD SỰ KIỆN 1                    | (Send  |                                   |
|  🎤 Hội thảo AI & Lập trình Mobile| Event  | CHI TIẾT NỘI DUNG:                |
|  📍 Hội trường T45 - 500 chỗ      | Data)  | Tham gia lắng nghe các chuyên gia |
|  [Đăng ký ngay ->]                |        | Google chia sẻ về Flutter 3.19... |
+-----------------------------------+        |                                   |
| CARD SỰ KIỆN 2                    |  POP   | BIỂU MẪU ĐĂNG KÝ VÉ:              |
|  ⚽ Chung kết Bóng đá TLU Cup     | <===== | Họ tên: [ Nguyễn Văn A        ]   |
|  📍 Sân vận động TLU              | (Return| Số điện thoại: [ 0912345678   ]   |
|  [Đăng ký ngay ->]                | Result)| +-------------------------------+ |
+-----------------------------------+        | | [🔥 XÁC NHẬN ĐĂNG KÝ THAM GIA] | |
|                                   |        | +-------------------------------+ |
+-----------------------------------+        +-----------------------------------+
```

#### 2. Sơ đồ Luồng Điều hướng & Truyền dữ liệu (`Mermaid Navigation Stack Diagram`)
```mermaid
sequenceDiagram
    autonumber
    actor Student as 🧑‍💻 Sinh viên
    participant ScreenA as 📱 Screen A: EventListScreen
    participant Stack as 📚 Navigator Stack
    participant ScreenB as 📱 Screen B: EventDetailScreen

    Student->>ScreenA: Bấm nút "Đăng ký ngay ->" trên Card Sự kiện 1
    ScreenA->>Stack: Navigator.push(context, MaterialPageRoute(builder: => EventDetailScreen(event: event1)))
    Stack-->>ScreenB: Khởi tạo Screen B trên đỉnh Stack (Nhận đối tượng event1 qua Constructor)
    
    Student->>ScreenB: Nhập Họ tên, SĐT & Bấm nút "XÁC NHẬN ĐĂNG KÝ"
    ScreenB->>ScreenB: Tạo đối tượng BookingConfirmation(ticketCode: 'TLU_9823', ...)
    ScreenB->>Stack: Navigator.pop(context, confirmationObject)
    Stack-->>ScreenA: Gỡ Screen B, quay về Screen A (Trả confirmationObject về lệnh await push)
    ScreenA->>ScreenA: setState() hiển thị Huy hiệu thông báo đặt thành công!
```

---

### Bước 1. Mô hình hóa Dữ liệu Sự kiện (`CampusEvent Model`)

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab05`, tạo tệp `lib/models/campus_event.dart`.
2. Định nghĩa đối tượng `CampusEvent` kèm danh sách 4 sự kiện mẫu cực kỳ sôi động của trường Thủy Lợi.

#### 2. Mã nguồn `CampusEvent`
```dart
// Tệp: lib/models/campus_event.dart
class CampusEvent {
  final String id;
  final String title;
  final String category;
  final String location;
  final String date;
  final int availableSeats;
  final String imageUrl;
  final String description;

  const CampusEvent({
    required this.id,
    required this.title,
    required this.category,
    required this.location,
    required this.date,
    required this.availableSeats,
    required this.imageUrl,
    required this.description,
  });
}

// Danh sách dữ liệu giả lập (Mock Data)
final List<CampusEvent> mockCampusEvents = [
  const CampusEvent(
    id: 'EVT_01',
    title: 'Đêm nhạc Acoustic "Thu Thủy Lợi & Khát vọng Tuổi trẻ"',
    category: 'Âm nhạc & Nghệ thuật',
    location: 'Hội trường T45 - Đại học Thủy Lợi',
    date: '20:00 - Thứ Bảy, 25/10/2026',
    availableSeats: 45,
    imageUrl: 'https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=600',
    description: 'Chương trình ca nhạc đặc biệt chào mừng tân sinh viên K68 với sự góp mặt của các ban nhạc sinh viên TLU và ca sĩ khách mời bí ẩn. Giao lưu và bốc thăm trúng thưởng hấp dẫn!',
  ),
  const CampusEvent(
    id: 'EVT_02',
    title: 'Hackathon "AI & Mobile App for Smart Campus 2026"',
    category: 'Công nghệ & Học thuật',
    location: 'Phòng máy Cầu thang 3 - Nhà A1',
    date: '08:00 - Chủ Nhật, 02/11/2026',
    availableSeats: 12,
    imageUrl: 'https://images.unsplash.com/photo-1504384308090-c894fdcc538d?w=600',
    description: 'Cuộc thi lập trình nhanh trong 24 giờ dành cho sinh viên Khoa CNTT. Xây dựng giải pháp di động thông minh giải quyết các vấn đề thực tế trong trường học. Tổng giải thưởng 20 triệu đồng!',
  ),
  const CampusEvent(
    id: 'EVT_03',
    title: 'Hội thảo: "Chinh phục nhà tuyển dụng Flutter & Mobile Developer"',
    category: 'Định hướng Nghề nghiệp',
    location: 'Phòng Hội thảo K1 - Nhà A4',
    date: '14:30 - Thứ Tư, 12/11/2026',
    availableSeats: 80,
    imageUrl: 'https://images.unsplash.com/photo-1542744173-8e7e53415bb0?w=600',
    description: 'Gặp gỡ trực tiếp các Tech Lead và Engineering Manager đến từ TopCV, FPT Software, và Google Developer Group. Lắng nghe bí quyết viết CV và phỏng vấn kỹ thuật thành công.',
  ),
];
```

---

### Bước 2. Xây dựng Ga Chính (`EventListScreen`) & Khám phá `Navigator.push`

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/event_list_screen.dart`. Màn hình này hiển thị danh sách các sự kiện. Khi bấm vào một sự kiện bất kỳ, ta sử dụng từ khóa `await Navigator.push(...)` để chuyển sang màn hình Chi tiết và **lắng nghe kết quả trả về khi sinh viên đặt vé xong**:

#### 2. Mã nguồn `EventListScreen`
```dart
// Tệp: lib/ui/event_list_screen.dart
import 'package:flutter/material.dart';
import '../models/campus_event.dart';
import 'event_detail_screen.dart';

class EventListScreen extends StatefulWidget {
  const EventListScreen({super.key});

  @override
  State<EventListScreen> createState() => _EventListScreenState();
}

class _EventListScreenState extends State<EventListScreen> {
  // Hàm điều hướng trực tiếp (Direct Push) có xử lý Async/Await chờ kết quả
  Future<void> _navigateToDetailAndAwaitResult(CampusEvent event) async {
    // 1. ĐẨY MÀN HÌNH CHI TIẾT LÊN STACK VÀ CHỜ ĐỢI (AWAIT)
    final dynamic returnedResult = await Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) => EventDetailScreen(event: event),
      ),
    );

    // 2. KIỂM TRA: NẾU MÀN HÌNH CHI TIẾT TRẢ VỀ DỮ LIỆU ĐẶT VÉ -> HIỆN THÔNG BÁO
    if (!mounted) return; // Bảo đảm widget vẫn còn trên màn hình trước khi dùng context

    if (returnedResult != null && returnedResult is Map<String, dynamic>) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Row(
            children: [
              const Icon(Icons.confirmation_num_rounded, color: Colors.white, size: 28),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    const Text('ĐẶT VÉ THÀNH CÔNG!', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 14)),
                    Text(
                      'Sự kiện: ${returnedResult['eventTitle']}\nSố lượng: ${returnedResult['ticketCount']} vé | Mã ghế: ${returnedResult['seatCode']}',
                      style: const TextStyle(fontSize: 12),
                    ),
                  ],
                ),
              ),
            ],
          ),
          backgroundColor: Colors.teal.shade700,
          behavior: SnackBarBehavior.floating,
          duration: const Duration(seconds: 5),
        ),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('SỰ KIỆN CAMPUS TLU 2026', style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      body: ListView.builder(
        padding: const EdgeInsets.all(16),
        itemCount: mockCampusEvents.length,
        itemBuilder: (context, index) {
          final event = mockCampusEvents[index];
          return Card(
            elevation: 4,
            margin: const EdgeInsets.only(bottom: 16),
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
            child: InkWell(
              onTap: () => _navigateToDetailAndAwaitResult(event),
              borderRadius: BorderRadius.circular(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  // Ảnh minh họa sự kiện
                  ClipRRect(
                    borderRadius: const BorderRadius.vertical(top: Radius.circular(16)),
                    child: Image.network(
                      event.imageUrl,
                      height: 160,
                      fit: BoxFit.cover,
                    ),
                  ),
                  Padding(
                    padding: const EdgeInsets.all(16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                          decoration: BoxDecoration(color: Colors.blue.shade50, borderRadius: BorderRadius.circular(20)),
                          child: Text(event.category, style: TextStyle(color: Colors.blue.shade800, fontWeight: FontWeight.bold, fontSize: 12)),
                        ),
                        const SizedBox(height: 8),
                        Text(event.title, style: const TextStyle(fontWeight: FontWeight.w900, fontSize: 17, color: Colors.black87)),
                        const SizedBox(height: 6),
                        Row(
                          children: [
                            const Icon(Icons.access_time_rounded, size: 16, color: Colors.teal),
                            const SizedBox(width: 4),
                            Text(event.date, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: Colors.teal)),
                          ],
                        ),
                        const SizedBox(height: 4),
                        Row(
                          children: [
                            Icon(Icons.location_on_rounded, size: 16, color: Colors.grey.shade600),
                            const SizedBox(width: 4),
                            Text(event.location, style: TextStyle(fontSize: 13, color: Colors.grey.shade700)),
                          ],
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          );
        },
      ),
    );
  }
}
```

---

### Bước 3. Xây dựng Ga Chi tiết (`EventDetailScreen`) & Phản hồi Dữ liệu bằng `Navigator.pop`

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/event_detail_screen.dart`. Màn hình này nhận đối tượng `CampusEvent` qua Constructor, hiển thị chi tiết, và khi sinh viên bấm nút **"XÁC NHẬN ĐẶT 2 VÉ"**, ta gọi `Navigator.pop(context, resultData)` gửi trả gói dữ liệu về cho Ga Chính:

#### 2. Mã nguồn `EventDetailScreen`
```dart
// Tệp: lib/ui/event_detail_screen.dart
import 'package:flutter/material.dart';
import '../models/campus_event.dart';

class EventDetailScreen extends StatelessWidget {
  final CampusEvent event;
  const EventDetailScreen({super.key, required this.event});

  // Hàm xử lý hoàn tất đặt vé và quay trở lại
  void _confirmBookingAndPop(BuildContext context) {
    // TẠO GÓI QUÀ DỮ LIỆU TRẢ VỀ (Map/Model)
    final Map<String, dynamic> bookingResult = {
      'eventTitle': event.title,
      'ticketCount': 2,
      'seatCode': 'A15, A16 (VIP)',
      'timestamp': DateTime.now().toString(),
    };

    // ĐẨY MÀN HÌNH NÀY KHỎI STACK VÀ TRẢ VỀ GÓI QUÀ CHO MÀN HÌNH CHA
    Navigator.pop(context, bookingResult);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: CustomScrollView(
        slivers: [
          // AppBar cuộn linh hoạt với hình ảnh lớn (SliverAppBar)
          SliverAppBar(
            expandedHeight: 250,
            pinned: true,
            flexibleSpace: FlexibleSpaceBar(
              title: Text(
                event.id,
                style: const TextStyle(fontWeight: FontWeight.w900, color: Colors.white, shadows: [Shadow(color: Colors.black, blurRadius: 8)]),
              ),
              background: Image.network(event.imageUrl, fit: BoxFit.cover),
            ),
          ),

          // Nội dung chi tiết bên dưới
          SliverToBoxAdapter(
            child: Padding(
              padding: const EdgeInsets.all(20),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(event.title, style: const TextStyle(fontSize: 22, fontWeight: FontWeight.w900)),
                  const SizedBox(height: 12),
                  
                  // Thẻ thông tin địa điểm & Thời gian
                  Card(
                    color: Colors.teal.shade50,
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                    child: Padding(
                      padding: const EdgeInsets.all(14),
                      child: Column(
                        children: [
                          Row(children: [const Icon(Icons.event_available_rounded, color: Colors.teal), const SizedBox(width: 10), Expanded(child: Text(event.date, style: const TextStyle(fontWeight: FontWeight.bold)))]),
                          const Divider(height: 16),
                          Row(children: [const Icon(Icons.place_rounded, color: Colors.teal), const SizedBox(width: 10), Expanded(child: Text(event.location, style: const TextStyle(fontWeight: FontWeight.bold)))]),
                        ],
                      ),
                    ),
                  ),
                  const SizedBox(height: 20),

                  const Text('MÔ TẢ SỰ KIỆN', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16, color: Colors.teal)),
                  const SizedBox(height: 8),
                  Text(event.description, style: TextStyle(fontSize: 15, height: 1.6, color: Colors.grey.shade800)),
                  const SizedBox(height: 30),

                  // Nút bấm xác nhận đặt vé quay ngược về màn hình trước
                  SizedBox(
                    width: double.infinity,
                    child: ElevatedButton.icon(
                      onPressed: () => _confirmBookingAndPop(context),
                      icon: const Icon(Icons.confirmation_num_rounded),
                      label: const Text('XÁC NHẬN ĐẶT 02 VÉ THAM GIA', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 15)),
                      style: ElevatedButton.styleFrom(
                        padding: const EdgeInsets.symmetric(vertical: 16),
                        backgroundColor: Colors.teal,
                        foregroundColor: Colors.white,
                        elevation: 6,
                      ),
                    ),
                  ),
                  const SizedBox(height: 12),
                  SizedBox(
                    width: double.infinity,
                    child: OutlinedButton(
                      onPressed: () => Navigator.pop(context), // Chỉ quay về không gửi quà
                      child: const Text('Quay lại (Không đặt vé)'),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}
```

---

### Bước 4. Lắp ráp Hệ thống Định tuyến có tên (`Named Routes` trong `main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/event_list_screen.dart';
import 'ui/event_detail_screen.dart';
import 'models/campus_event.dart';

void main() => runApp(const Lab05NavigationApp());

class Lab05NavigationApp extends StatelessWidget {
  const Lab05NavigationApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Campus Navigation',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      // 1. MÀN HÌNH KHỞI ĐỘNG GỐC CÓ TÊN '/home'
      initialRoute: '/home',

      // 2. BẢNG ĐỊNH TUYẾN TĨNH (STATIC ROUTES TABLE)
      routes: {
        '/home': (context) => const EventListScreen(),
      },

      // 3. ĐỊNH TUYẾN ĐỘNG CÓ THAM SỐ (DYNAMIC ON GENERATE ROUTE)
      onGenerateRoute: (settings) {
        if (settings.name == '/event-detail') {
          // Trích xuất đối tượng sự kiện được truyền qua thuộc tính arguments
          final eventArgs = settings.arguments as CampusEvent;
          return MaterialPageRoute(
            builder: (context) => EventDetailScreen(event: eventArgs),
          );
        }
        return null; // Trả về null nếu không tìm thấy route
      },
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Bấm vào sự kiện **Đêm nhạc Acoustic**. Màn hình Chi tiết trượt lên mượt mà. Bấm nút **[XÁC NHẬN ĐẶT 02 VÉ]** -> Màn hình Chi tiết đóng lại (`pop`) và ngay lập tức trên Danh sách xuất hiện dải thông báo màu xanh chúc mừng bạn đã đặt thành công 2 ghế VIP `A15, A16`!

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
Tạo thêm một màn hình thứ 3 có tên `AboutCampusScreen` (`/about`). Màn hình này giới thiệu lịch sử trường Đại học Thủy Lợi. Trên `AppBar` của `EventListScreen`, thêm một `IconButton` hình dấu hỏi (`Icons.help_outline_rounded`). Khi bấm vào icon này, sử dụng lệnh định tuyến có tên: `Navigator.pushNamed(context, '/about')` để chuyển sang màn hình giới thiệu!

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu và triển khai widget ngăn chặn quay lại vô ý (`PopScope` hoặc `WillPopScope`). Khi sinh viên đang ở màn hình `EventDetailScreen`, nếu họ bấm nút Back cứng của điện thoại hoặc vuốt lề để quay lại khi chưa đặt vé, hãy hiện lên một Hộp thoại (`AlertDialog`) hỏi: *"Bạn có chắc chắn muốn rời đi mà chưa đặt vé sự kiện này không?"* Nếu chọn **Có**, gọi `Navigator.pop(context, true)`, nếu chọn **Không**, gọi `Navigator.pop(context, false)` để giữ họ ở lại!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm Stack:** Hãy giải thích mô hình LIFO (`Last-In, First-Out`) trong hệ thống quản lý `Navigator Stack` của Flutter. Điều gì xảy ra với bộ nhớ của `EventListScreen` khi `EventDetailScreen` được `push` đè lên trên?
2. **Luồng dữ liệu ngược (`Return Data`):** Tại sao phương thức `_navigateToDetailAndAwaitResult` trong `EventListScreen` bắt buộc phải có từ khóa `async` và `await` ở trước lệnh `Navigator.push` thì mới có thể nhận được gói dữ liệu `bookingResult` trả về từ `EventDetailScreen`?
3. **Định tuyến (`Routes`):** Sự khác biệt cốt lõi giữa việc dùng bảng định tuyến tĩnh `routes: { ... }` và hàm định tuyến động `onGenerateRoute: (settings) { ... }` trong `MaterialApp` là gì? Khi nào ta buộc phải dùng `onGenerateRoute`?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab05.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab05/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_event_list.png`: Ảnh chụp màn hình Ga Chính hiển thị danh sách 3 sự kiện.
- [ ] `02_event_detail.png`: Ảnh chụp màn hình Ga Chi tiết hiển thị thông tin Đêm nhạc Acoustic và nút Đặt vé VIP.
- [ ] `03_booking_success_return.png`: Ảnh chụp khoảnh khắc quay trở về Ga Chính hiển thị rõ `SnackBar` thông báo **"ĐẶT VÉ THÀNH CÔNG... Mã ghế A15, A16"**.
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`Navigator operation requested with a context that does not include a Navigator`** | Bạn đang gọi `Navigator.push(context, ...)` ở ngay bên trong hàm `build()` của widget `MaterialApp` hoặc một widget chưa nằm bên dưới cây `Navigator` gốc. | Tách màn hình của bạn ra thành một `Widget` con riêng biệt bên trong thuộc tính `home:` hoặc `routes:` của `MaterialApp`, sau đó mới gọi `Navigator` bên trong `Widget` con đó. |
| **Bấm nút Đặt vé quay về nhưng biến kết quả `returnedResult` luôn bị `null`** | Trong màn hình chi tiết, bạn đã gọi lệnh `Navigator.pop(context);` trống rỗng mà **quên không truyền tham số thứ 2 là gói dữ liệu**: `Navigator.pop(context, bookingResult);`. | Kiểm tra lệnh `pop()` trong hàm `_confirmBookingAndPop()` đảm bảo đối tượng kết quả đã được gửi đi đúng cú pháp. |
| **`type 'Null' is not a subtype of type 'CampusEvent' in type cast` khi dùng Named Routes** | Bạn gọi `Navigator.pushNamed(context, '/event-detail')` nhưng quên không truyền thuộc tính `arguments: event` cho nó, khiến lệnh `settings.arguments as CampusEvent` bị crash! | Luôn nhớ truyền tham số khi gọi Named Routes: `Navigator.pushNamed(context, '/event-detail', arguments: myEvent);`. |
| **Sau khi `push` xong, quay về thì IDE báo cảnh báo `Don't use 'BuildContext' across async gaps.`** | Trong một hàm `async`, sau khi lệnh `await Navigator.push` chạy xong, người dùng có thể đã tắt ứng dụng hoặc rời khỏi màn hình khiến `context` bị mất hiệu lực. | Thêm dòng kiểm tra `if (!mounted) return;` ngay sau dòng `await ...` trước khi gọi bất kỳ lệnh nào liên quan đến `context` (như `ScaffoldMessenger`). |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Hướng dẫn toàn diện về Điều hướng và Định tuyến (`Navigation & Routing`):** [https://docs.flutter.dev/ui/navigation](https://docs.flutter.dev/ui/navigation)
2. **Truyền và trả về dữ liệu giữa các màn hình (`Return data from a screen`):** [https://docs.flutter.dev/cookbook/navigation/returning-data](https://docs.flutter.dev/cookbook/navigation/returning-data)
3. **Quản lý định tuyến có tên (`Navigate with named routes`):** [https://docs.flutter.dev/cookbook/navigation/named-routes](https://docs.flutter.dev/cookbook/navigation/named-routes)
4. **Xử lý sự kiện nút Back hệ điều hành (`PopScope Widget`):** [https://api.flutter.dev/flutter/widgets/PopScope-class.html](https://api.flutter.dev/flutter/widgets/PopScope-class.html)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 05)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 05**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Bổ sung chức năng lọc sự kiện theo danh mục (category): Tạo một thanh Wrap chứa các FilterChip (Tất cả, Học thuật, Sự kiện, Cuộc thi) ở phía dưới thanh tìm kiếm. Khi bấm chọn chip nào, danh sách phía dưới tự động lọc đúng các sự kiện thuộc danh mục đó.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Tại màn hình chi tiết sự kiện (EventDetailScreen), thêm nút bấm "Đăng ký tham gia ngay". Khi người dùng chạm vào, đổi màu nút sang Xanh lá (Colors.green), đổi dòng chữ thành "✓ Đã ghi nhận đăng ký thành công" và khóa nút không cho bấm nhiều lần (onPressed: null).

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 05: ỨNG DỤNG QUẢN LÝ LỊCH THI & ĐẾM NGƯỢC NHIỆM VỤ SINH VIÊN ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Tự thiết kế cấu trúc dữ liệu JSON biểu diễn danh sách Lịch thi học kỳ và Lịch nộp bài tập lớn (`Task/Exam models`) bao gồm các trường: Mã môn, Tên kỳ thi, Ngày giờ thi (`DateTime`), Phòng thi và Mức độ quan trọng (`high, medium, low`).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Xây dựng giao diện danh sách nhiệm vụ được phân loại màu sắc rõ ràng theo mức độ khẩn cấp. Đặc biệt tích hợp bộ đếm ngược thời gian thực (`Real-time Countdown Timer` dùng `Timer.periodic`) hiển thị chính xác số ngày, giờ, phút, giây còn lại cho đến thời điểm bắt đầu môn thi tiếp theo!
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Bổ sung thanh lọc dữ liệu (`Filter Bar`) ở đầu màn hình cho phép sinh viên nhanh chóng lọc danh sách theo các tiêu chí: `Tất cả`, `Hôm nay`, `Tuần này`, `Thi kết thúc học phần` hoặc `Bài bảo vệ Lab`.

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 05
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 05: Quản lý sự kiện Campus TLU 2026 — Mô hình hóa JSON & Bố cục nâng cao - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
