# BÀI 14. THIẾT KẾ ĐÁP ỨNG ĐA MÀN HÌNH (`RESPONSIVE DESIGN`) VÀ KIỂM THỬ TỰ ĐỘNG (`UNIT TEST & WIDGET TEST`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Responsive Dashboard` - Bảng điều khiển Tổng quan Đại học Thủy Lợi (`Responsive Analytics & Testing App`) tự động co giãn và biến đổi bố cục linh hoạt khi chạy trên Điện thoại dọc (`Mobile Portrait < 600px`), Máy tính bảng ngang (`Tablet Landscape 600-900px`) hoặc Màn hình Web lớn (`Desktop > 900px`) bằng `LayoutBuilder & MediaQuery`. Đồng thời kèm theo bộ kiểm thử tự động (`Automated Test Suite`) bảo đảm tính chính xác 100% cho thuật toán tính học phí (`Unit Test`) và giao diện (`Widget Test`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "CHIẾC ÁO THUN CO GIÃN MA THUẬT VÀ NGƯỜI KIỂM ĐỊNH KHẮT KHE"

> *"Một ứng dụng tuyệt vời không thể chỉ đẹp trên chiếc iPhone nhỏ bé của bạn mà lại vỡ vụn khi mở trên iPad hay trình duyệt Web. Nó phải giống như một chiếc áo thun co giãn ma thuật — tự điều chỉnh để vừa vặn hoàn hảo với mọi vóc dáng!"*

Hãy tưởng tượng bạn vừa viết xong Cổng thông tin Campus TLU cực kỳ đẹp mắt. Trên điện thoại cầm tay (`Phone`), các thẻ thông tin được xếp dọc từng hàng một (`Column`). Nhưng khi thầy Hiệu trưởng mở ứng dụng trên chiếc iPad Pro 12.9 inch hoặc máy tính bàn (`Desktop Web`), nếu giao diện vẫn bị kéo dài thòng lọng ra giữa màn hình trống hoác bên trái và bên phải... trải nghiệm người dùng sẽ trở nên thảm họa!

Để ứng dụng của bạn trở thành "Chiếc áo thun ma thuật", Flutter cung cấp 2 chiếc thước đo kỹ thuật số:
1. **`MediaQuery` (Chiếc thước đo toàn cục):** Hỏi hệ điều hành kích thước tổng thể của màn hình (`MediaQuery.of(context).size.width`). Nếu chiều rộng `< 600px`, ứng dụng tự hiểu đang chạy trên Điện thoại để hiện thanh điều hướng bên dưới (`BottomNavigationBar`). Nếu chiều rộng `> 600px`, ứng dụng tự chuyển sang hiện cột điều hướng bên trái (`NavigationRail`)!
2. **`LayoutBuilder` (Chiếc thước đo cục bộ):** Khác với `MediaQuery` đo cả màn hình, `LayoutBuilder` chỉ đo kích thước của chính chiếc hộp chứa nó (`constraints.maxWidth`). Nhờ đó, nếu hộp rộng, nó tự xếp thành 3 cột (`GridView 3 crossAxisCount`), nếu hộp hẹp, nó tự thu về 1 cột (`ListView`) cực kỳ thông minh!

Nhưng làm sao để biết "Chiếc áo thun" của bạn không bị rách khi cắt may lại? Hoặc làm sao để biết thuật toán tính học phí TLU ($480.000 \times \text{Tín chỉ}$) không bị tính sai khi nâng cấp mã nguồn? Bạn thuê một **"Người kiểm định khắt khe" (`Automated Testing Suite`)**:
- **Kiểm thử Đơn vị (`Unit Test` - `test/tuition_calculator_test.dart`):** Người kiểm định cho chạy thử hàm tính học phí với 100 trường hợp giả định chỉ trong `0.05 giây`. Nếu tính ra sai 1 đồng, ông ta thổi còi báo động màu đỏ ngay lập tức (`Test Failed`)!
- **Kiểm thử Giao diện (`Widget Test` - `test/widget_test.dart`):** Người kiểm định dùng một ngón tay robot ảo bấm thử vào nút **"Đổi sang chế độ Tablet"** trên màn hình, rồi tự động kiểm tra xem cột `NavigationRail` có thực sự xuất hiện đúng như thiết kế hay không (`expect(find.byType(NavigationRail), findsOneWidget)`).

Hôm nay, bạn sẽ làm chủ nghệ thuật thiết kế đáp ứng đa thiết bị và xây dựng hệ thống phòng thủ kiểm thử vững chắc cho mã nguồn!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Làm chủ Thước đo Không gian (`Responsive Layout Architecture`):** Vận dụng thành thạo bộ đôi `MediaQuery.of(context)` và `LayoutBuilder` để thiết lập các điểm chia giao diện (`Breakpoints: Mobile < 600px, Tablet < 900px, Desktop >= 900px`).
- **Xây dựng Bố cục Thích ứng (`Adaptive Components`):** Tự động chuyển đổi linh hoạt giữa các widget điều hướng (`BottomNavigationBar` vs `NavigationRail` vs `Drawer`) tùy thuộc vào kích thước màn hình.
- **Kiểm thử Đơn vị Thuật toán (`Unit Testing Mastery`):** Cài đặt và viết các kịch bản kiểm thử cho lớp xử lý nghiệp vụ (`TuitionCalculator Class`) bằng package `test`, sử dụng hàm `expect()` để xác minh kết quả.
- **Kiểm thử Giao diện Tự động (`Widget Testing`):** Viết mã mô phỏng thao tác của người dùng (`tester.tap`, `tester.pumpAndSettle`) trong bộ kiểm thử `flutter_test` để tự động xác minh sự hiện diện của các widget trên màn hình.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA HIỂU BIẾT VỀ RESPONSIVE & TESTING TRƯỚC KHI LÀM LAB**  
> Hãy nắm vững bảng quy chuẩn Điểm chia giao diện (`Breakpoints Standard`) dưới đây để áp dụng nhất quán:

| Kích thước Chiều rộng (`Width Breakpoint`) | Phân loại Thiết bị (`Device Class`) | Bố cục Điều hướng Chuẩn (`Navigation Pattern`) | Cấu trúc Lưới (`GridView Layout`) |
| :--- | :--- | :--- | :--- |
| **`width < 600 px`** | Điện thoại (`Mobile Phone`) | Thanh tab ngang dưới đáy (`BottomNavigationBar`) hoặc Menu trượt (`Drawer`). | `1 cột` (hoặc `ListView` dọc). |
| **`600 px <= width < 900 px`** | Máy tính bảng (`Tablet / Foldable`) | Cột điều hướng thu gọn bên trái (`NavigationRail`). | `2 cột` song song (`crossAxisCount: 2`). |
| **`width >= 900 px`** | Màn hình Máy tính (`Desktop Web / macOS`) | Thanh menu cố định mở rộng bên trái (`Sidebar / Drawer fixed`). | `3 - 4 cột` (`crossAxisCount: 3 or 4`). |

Khởi tạo sẵn project thực hành số 14 bằng lệnh: `flutter create cse441_lab14`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Kiểm thử:** Thư viện `test: ^1.24.0` và `flutter_test` (được tích hợp sẵn trong `dev_dependencies` của `pubspec.yaml`).
- **Mô hình Thuật toán (`Logic Class`):** Lớp `TuitionCalculator` chuyên xử lý học phí ĐH Thủy Lợi (có tính giảm giá học bổng).
- **Thiết bị chạy thử:** Android Emulator (có thể bấm kéo co giãn kích thước cửa sổ để test Responsive trực tiếp).

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Kiến trúc Bố cục Đáp ứng (`UI Wireframe & Responsive Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 14](../assets/images/lab_14_ui.png)


Ứng dụng **TLU Responsive Campus Dashboard (`cse441_lab14`)** sử dụng `LayoutBuilder` để tự động biến đổi giao diện theo kích thước màn hình từ Điện thoại (< 600px) sang Máy tính bảng/Desktop (>= 600px). Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Responsive Wireframes`)
```text
TRƯỜNG HỢP 1: ĐIỆN THOẠI (`Width < 600px`)   TRƯỜNG HỢP 2: TABLET / PC (`Width >= 600px`)
+-----------------------------------+        +-----------------------------------------------+
| [=== APP BAR ===]                 |        | [=== APP BAR ===]                             |
| BẢNG ĐIỀU KHIỂN TLU (RESPONSIVE)  |        | BẢNG ĐIỀU KHIỂN TLU (RESPONSIVE)              |
+-----------------------------------+        +-----------------------------------------------+
|                                   |        | [☰ NAV RAIL] | NỘI DUNG CHÍNH (GRID 2 CỘT)    |
| CARD THỐNG KÊ 1 (1 CỘT DỌC)       |        |             |                               |
| +-------------------------------+ |        | (o) Trang   | +-----------------+ +---------+ |
| | 👥 Sinh viên K65 CNTT : 1.250 | |        |     chủ     | | 👥 Sinh viên:   | | 📚 Môn: | |
| +-------------------------------+ |        |             | | 1.250 K65 CNTT  | | 42 môn  | |
| CARD THỐNG KÊ 2                   |        | ( ) Học     | +-----------------+ +---------+ |
| +-------------------------------+ |        |     phần    | +-----------------+ +---------+ |
| | 📚 Môn học đang mở: 42 môn    | |        |             | | 🏆 Học bổng:    | | ⚙️ Cài: | |
| +-------------------------------+ |        | ( ) Cài     | | 150 suất HK II  | | Hệ thống| |
|                                   |        |     đặt     | +-----------------+ +---------+ |
+-----------------------------------+        |             |                               |
| [BOTTOM NAV] (o) Home ( ) Courses |        |             | [Bố cục tự động mở rộng bên phải] |
+-----------------------------------+        +-----------------------------------------------+
```

#### 2. Sơ đồ Luồng Kiểm tra Kích thước & Cây Kiểm thử (`Mermaid Responsive & Testing Flow`)
```mermaid
graph TD
    subgraph Responsive_UI [📐 Tầng Bố cục Đáp ứng LayoutBuilder]
        A[LayoutBuilder] --> B{constraints.maxWidth < 600 ?}
        B -->|true: Mobile| C[Scaffold + BottomNavigationBar + GridView crossAxisCount 1]
        B -->|false: Tablet/PC| D[Scaffold + Row NavigationRail + GridView crossAxisCount 2/3]
    end

    subgraph Testing_Layer [🧪 Tầng Kiểm thử Tự động Automated Testing]
        E[Unit Test : test_tuition_calculator.dart]
        E -->|Kiểm chứng Toán học| F[TuitionCalculator.calculateTuition 3 credits -> 1.440.000đ]
        
        G[Widget Test : test_responsive_dashboard.dart]
        G -->|Mô phỏng Robot kích thước màn hình| H[WidgetTester checks find.byType BottomNavigationBar vs NavigationRail]
    end

    style Responsive_UI fill:#e6f2f2,stroke:#006666,stroke-width:2px
    style Testing_Layer fill:#fff8e7,stroke:#ff9900,stroke-width:2px
```

---

### PHẦN 1: THIẾT KẾ ĐÁP ỨNG ĐA MÀN HÌNH (`RESPONSIVE DASHBOARD`)

#### Bước 1. Xây dựng Lớp Logic Tính Học phí (`TuitionCalculator Class`)

##### 1. Yêu cầu thực hiện
Tạo tệp `lib/utils/tuition_calculator.dart`. Lớp này chuyên xử lý toán học: tính tổng tiền dựa trên số tín chỉ ($480.000\text{ VNĐ/TC}$), trừ đi chiết khấu học bổng (`Scholarship Discount`), và bẫy lỗi khi số tín chỉ bị âm:

##### 2. Mã nguồn `TuitionCalculator`
```dart
// Tệp: lib/utils/tuition_calculator.dart
class TuitionCalculator {
  static const double costPerCredit = 480000.0; // 480k / tín chỉ

  // Tính tổng học phí cơ bản
  double calculateBaseTuition(int credits) {
    if (credits < 0) {
      throw ArgumentError('Số tín chỉ không được là số âm!');
    }
    return credits * costPerCredit;
  }

  // Tính học phí sau khi áp dụng học bổng (discountPercentage từ 0.0 đến 100.0)
  double calculateFinalTuition({required int credits, required double discountPercentage}) {
    if (credits < 0) throw ArgumentError('Số tín chỉ không hợp lệ!');
    if (discountPercentage < 0 || discountPercentage > 100) {
      throw ArgumentError('Tỷ lệ học bổng phải nằm trong khoảng 0% - 100%!');
    }

    final double baseTuition = calculateBaseTuition(credits);
    final double discountAmount = baseTuition * (discountPercentage / 100);
    return baseTuition - discountAmount;
  }

  // Xác định phân loại học bổng sinh viên TLU theo GPA
  String getScholarshipRank(double gpa) {
    if (gpa < 0.0 || gpa > 4.0) throw ArgumentError('GPA phải từ 0.0 đến 4.0!');
    if (gpa >= 3.6) return 'Xuất sắc (Học bổng 100%)';
    if (gpa >= 3.2) return 'Giỏi (Học bổng 50%)';
    if (gpa >= 2.5) return 'Khá (Không có học bổng)';
    return 'Trung bình / Yếu (Cần cố gắng)';
  }
}
```

---

#### Bước 2. Xây dựng Bảng Điều khiển Đáp ứng (`ResponsiveDashboardScreen`)

##### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/responsive_dashboard_screen.dart`. Sử dụng `LayoutBuilder` để đo chiều rộng thực tế. Nếu `< 600px` (`Mobile`), hiển thị `BottomNavigationBar` bên dưới và lưới 1 cột. Nếu `>= 600px` (`Tablet/Desktop`), hiển thị `NavigationRail` bên trái và lưới 2-3 cột:

##### 2. Mã nguồn `ResponsiveDashboardScreen`
```dart
// Tệp: lib/ui/responsive_dashboard_screen.dart
import 'package:flutter/material.dart';

class ResponsiveDashboardScreen extends StatefulWidget {
  const ResponsiveDashboardScreen({super.key});

  @override
  State<ResponsiveDashboardScreen> createState() => _ResponsiveDashboardScreenState();
}

class _ResponsiveDashboardScreenState extends State<ResponsiveDashboardScreen> {
  int _selectedIndex = 0;

  final List<Map<String, dynamic>> _summaryCards = [
    {'title': 'Sinh viên Đang học', 'value': '14.520', 'icon': Icons.groups_rounded, 'color': Colors.teal},
    {'title': 'Học phần Mở HK2', 'value': '342 môn', 'icon': Icons.menu_book_rounded, 'color': Colors.blue},
    {'title': 'Giảng đường Hoạt động', 'value': '98 phòng', 'icon': Icons.business_rounded, 'color': Colors.orange},
    {'title': 'Tỷ lệ Có việc làm K65', 'value': '96.8 %', 'icon': Icons.work_rounded, 'color': Colors.purple},
    {'title': 'Quỹ Học bổng 2026', 'value': '12.5 Tỷ VNĐ', 'icon': Icons.workspace_premium_rounded, 'color': Colors.red},
    {'title': 'Dự án Nghiên cứu AI', 'value': '45 đề tài', 'icon': Icons.biotech_rounded, 'color': Colors.green},
  ];

  @override
  Widget build(BuildContext context) {
    // LAYOUT BUILDER: ĐO ĐẠC CHIỀU RỘNG HỘP CHỨA ĐỂ CHIA GIAO DIỆN
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('TLU RESPONSIVE CAMPUS PORTAL', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      body: LayoutBuilder(
        builder: (context, constraints) {
          // 1. CHẾ ĐỘ ĐIỆN THOẠI (< 600px)
          if (constraints.maxWidth < 600) {
            return _buildMobileLayout();
          }
          // 2. CHẾ ĐỘ MÁY TÍNH BẢNG / DESKTOP (>= 600px)
          else {
            return _buildTabletAndDesktopLayout(constraints.maxWidth);
          }
        },
      ),
      // NẾU LÀ MOBILE -> HIỆN BOTTOM NAVIGATION BAR Ở DƯỚI ĐÁY
      bottomNavigationBar: MediaQuery.of(context).size.width < 600
          ? BottomNavigationBar(
              currentIndex: _selectedIndex,
              onTap: (idx) => setState(() => _selectedIndex = idx),
              selectedItemColor: Colors.teal,
              unselectedItemColor: Colors.grey,
              items: const [
                BottomNavigationBarItem(icon: Icon(Icons.dashboard_rounded), label: 'Tổng quan'),
                BottomNavigationBarItem(icon: Icon(Icons.school_rounded), label: 'Đào tạo'),
                BottomNavigationBarItem(icon: Icon(Icons.person_rounded), label: 'Hồ sơ'),
              ],
            )
          : null,
    );
  }

  // GIAO DIỆN DÀNH CHO ĐIỆN THOẠI (MOBILE LAYOUT)
  Widget _buildMobileLayout() {
    return Column(
      children: [
        Container(
          width: double.infinity,
          padding: const EdgeInsets.all(16),
          color: Colors.amber.shade100,
          child: const Row(
            children: [
              Icon(Icons.phone_android_rounded, color: Colors.amber),
              SizedBox(width: 10),
              Expanded(child: Text('Chế độ Điện thoại (Width < 600px) | 1 Cột dọc', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13))),
            ],
          ),
        ),
        Expanded(
          child: ListView.builder(
            padding: const EdgeInsets.all(16),
            itemCount: _summaryCards.length,
            itemBuilder: (context, index) => _buildDashboardCard(_summaryCards[index], isMobile: true),
          ),
        ),
      ],
    );
  }

  // GIAO DIỆN DÀNH CHO TABLET / DESKTOP (NAVIGATION RAIL + GRIDVIEW)
  Widget _buildTabletAndDesktopLayout(double width) {
    // Nếu chiều rộng >= 900px (Desktop) -> 3 cột, nếu 600-900px (Tablet) -> 2 cột
    final int gridColumns = width >= 900 ? 3 : 2;

    return Row(
      children: [
        // CỘT ĐIỀU HƯỚNG BÊN TRÁI (NAVIGATION RAIL)
        NavigationRail(
          selectedIndex: _selectedIndex,
          onDestinationSelected: (idx) => setState(() => _selectedIndex = idx),
          labelType: NavigationRailLabelType.all,
          selectedLabelTextStyle: const TextStyle(color: Colors.teal, fontWeight: FontWeight.bold),
          unselectedLabelTextStyle: const TextStyle(color: Colors.grey),
          leading: const Padding(
            padding: EdgeInsets.symmetric(vertical: 12),
            child: CircleAvatar(radius: 22, backgroundColor: Colors.teal, child: Icon(Icons.school_rounded, color: Colors.white)),
          ),
          destinations: const [
            NavigationRailDestination(icon: Icon(Icons.dashboard_outlined), selectedIcon: Icon(Icons.dashboard_rounded, color: Colors.teal), label: Text('Tổng quan')),
            NavigationRailDestination(icon: Icon(Icons.school_outlined), selectedIcon: Icon(Icons.school_rounded, color: Colors.teal), label: Text('Đào tạo')),
            NavigationRailDestination(icon: Icon(Icons.person_outlined), selectedIcon: Icon(Icons.person_rounded, color: Colors.teal), label: Text('Hồ sơ')),
          ],
        ),
        const VerticalDivider(thickness: 1, width: 1),

        // NỘI DUNG LƯỚI BÊN PHẢI
        Expanded(
          child: Column(
            children: [
              Container(
                width: double.infinity,
                padding: const EdgeInsets.all(16),
                color: Colors.teal.shade100,
                child: Row(
                  children: [
                    Icon(width >= 900 ? Icons.desktop_mac_rounded : Icons.tablet_mac_rounded, color: Colors.teal.shade900),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        width >= 900
                            ? 'Chế độ Desktop Web (Width >= 900px) | Lưới $gridColumns Cột'
                            : 'Chế độ Máy tính bảng Tablet (600px <= Width < 900px) | Lưới $gridColumns Cột',
                        style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14, color: Colors.teal.shade900),
                      ),
                    ),
                  ],
                ),
              ),
              Expanded(
                child: GridView.builder(
                  padding: const EdgeInsets.all(20),
                  gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
                    crossAxisCount: gridColumns,
                    crossAxisSpacing: 16,
                    mainAxisSpacing: 16,
                    childAspectRatio: width >= 900 ? 1.6 : 1.3,
                  ),
                  itemCount: _summaryCards.length,
                  itemBuilder: (context, index) => _buildDashboardCard(_summaryCards[index], isMobile: false),
                ),
              ),
            ],
          ),
        ),
      ],
    );
  }

  // Thẻ thông tin chung cho cả 2 chế độ
  Widget _buildDashboardCard(Map<String, dynamic> card, {required bool isMobile}) {
    final Color color = card['color'] as Color;
    return Card(
      elevation: 3,
      margin: isMobile ? const EdgeInsets.only(bottom: 14) : EdgeInsets.zero,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                CircleAvatar(
                  radius: 24,
                  backgroundColor: color.withOpacity(0.15),
                  child: Icon(card['icon'] as IconData, color: color, size: 28),
                ),
                Icon(Icons.arrow_forward_ios_rounded, size: 16, color: Colors.grey.shade400),
              ],
            ),
            const Spacer(),
            Text(card['title'] as String, style: TextStyle(fontSize: 13, fontWeight: FontWeight.bold, color: Colors.grey.shade600)),
            const SizedBox(height: 4),
            Text(card['value'] as String, style: TextStyle(fontSize: isMobile ? 22 : 24, fontWeight: FontWeight.w900, color: Colors.black87)),
          ],
        ),
      ),
    );
  }
}
```

---

### PHẦN 2: VIẾT KIỂM THỬ TỰ ĐỘNG (`AUTOMATED TESTING SUITE`)

#### Bước 3. Viết Kiểm thử Đơn vị (`Unit Test` trong `test/tuition_calculator_test.dart`)

##### 1. Yêu cầu thực hiện
Tạo tệp `test/tuition_calculator_test.dart` (lưu ý: nằm trong thư mục `test/` ngoài cùng, **không nằm trong `lib/`**). Viết 4 kịch bản kiểm thử cho lớp `TuitionCalculator` bằng hàm `test()` và `expect()`:

##### 2. Mã nguồn `tuition_calculator_test.dart`
```dart
// Tệp: test/tuition_calculator_test.dart
import 'package:test/test.dart';
import 'package:cse441_lab14/utils/tuition_calculator.dart'; // Thay bằng tên project thật của bạn

void main() {
  // KHỞI TẠO NHÓM KIỂM THỬ CHO LỚP TUITION CALCULATOR
  group('Kiểm thử Thuật toán Học phí TLU (TuitionCalculator Tests)', () {
    late TuitionCalculator calculator;

    // setUp() chạy trước mỗi hàm test() bên dưới
    setUp(() {
      calculator = TuitionCalculator();
    });

    test('1. Kiểm thử tính học phí cơ bản với 15 tín chỉ (480k/TC)', () {
      final double result = calculator.calculateBaseTuition(15);
      // Kỳ vọng: 15 * 480.000 = 7.200.000 VNĐ
      expect(result, equals(7200000.0));
    });

    test('2. Kiểm thử tính học phí khi được giảm giá học bổng 50%', () {
      final double result = calculator.calculateFinalTuition(
        credits: 10, // Học phí gốc: 4.800.000 VNĐ
        discountPercentage: 50.0, // Giảm 50% -> Còn 2.400.000 VNĐ
      );
      expect(result, equals(2400000.0));
    });

    test('3. Kiểm thử phân loại học bổng theo điểm GPA chuẩn xác', () {
      expect(calculator.getScholarshipRank(3.8), equals('Xuất sắc (Học bổng 100%)'));
      expect(calculator.getScholarshipRank(3.3), equals('Giỏi (Học bổng 50%)'));
      expect(calculator.getScholarshipRank(2.8), equals('Khá (Không có học bổng)'));
    });

    test('4. Kiểm thử ném ngoại lệ ArgumentError khi nhập số tín chỉ âm (-5)', () {
      // Khi kiểm thử ngoại lệ, ta bọc lời gọi hàm trong một callback () => ...
      expect(() => calculator.calculateBaseTuition(-5), throwsArgumentError);
    });
  });
}
```

---

#### Bước 4. Viết Kiểm thử Giao diện (`Widget Test` trong `test/widget_test.dart`)

##### 1. Yêu cầu thực hiện
Mở tệp `test/widget_test.dart`, viết mã mô phỏng robot kiểm tra xem tiêu đề `TLU RESPONSIVE CAMPUS PORTAL` và thanh `BottomNavigationBar` có hiển thị đúng khi chạy ở kích thước điện thoại hay không:

##### 2. Mã nguồn `widget_test.dart`
```dart
// Tệp: test/widget_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:cse441_lab14/ui/responsive_dashboard_screen.dart'; // Thay bằng tên project của bạn

void main() {
  testWidgets('Kiểm thử Giao diện Bảng điều khiển Đáp ứng trên màn hình Mobile', (WidgetTester tester) async {
    // 1. Khởi tạo kích thước màn hình ảo Điện thoại (Width: 400px, Height: 800px)
    tester.view.physicalSize = const Size(400, 800);
    tester.view.devicePixelRatio = 1.0;

    // 2. Cho robot bơm (pump) widget vào máy ảo kiểm thử
    await tester.pumpWidget(
      const MaterialApp(
        home: ResponsiveDashboardScreen(),
      ),
    );

    // 3. KIỂM TRA: Tiêu đề AppBar có xuất hiện đúng 1 lần không?
    expect(find.text('TLU RESPONSIVE CAMPUS PORTAL'), findsOneWidget);

    // 4. KIỂM TRA: Vì Width = 400px < 600px -> BottomNavigationBar bắt buộc phải xuất hiện!
    expect(find.byType(BottomNavigationBar), findsOneWidget);

    // 5. KIỂM TRA: Cột NavigationRail không được phép xuất hiện trên Mobile!
    expect(find.byType(NavigationRail), findsNothing);

    // Trả kích thước màn hình ảo về ban đầu khi test xong
    addTearDown(tester.view.resetPhysicalSize);
  });
}
```

---

### Bước 5. Lắp ráp Điểm khởi chạy (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/responsive_dashboard_screen.dart';

void main() => runApp(const Lab14ResponsiveApp());

class Lab14ResponsiveApp extends StatelessWidget {
  const Lab14ResponsiveApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Responsive & Testing',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const ResponsiveDashboardScreen(),
    );
  }
}
```

> **Checkpoint A, B & C (Kiểm chứng kết quả):**  
> 1. **Chạy ứng dụng (`flutter run -d chrome` hoặc `android`):** Khi cửa sổ hẹp, app hiện thanh `BottomNavigationBar` ở đáy và 1 cột thẻ. Dùng chuột kéo rộng cửa sổ vượt qua mốc `600px` -> Trong tích tắc, thanh dưới đáy biến mất, thay bằng cột `NavigationRail` bên trái và các thẻ tự xếp thành Lưới 2-3 cột!  
> 2. **Chạy bộ kiểm thử tự động trên Terminal:** Mở Terminal gõ lệnh:
```powershell
flutter test
```
> -> Hệ thống tự động chạy cả 5 kịch bản (`4 Unit Test + 1 Widget Test`) trong `~1.5 giây` và hiển thị thông báo xanh lá rực rỡ: **`All tests passed!`** 🎉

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
Thêm một kịch bản kiểm thử đơn vị thứ 5 vào `test/tuition_calculator_test.dart` để kiểm chứng khi sinh viên có điểm `GPA = 2.0`, hàm `getScholarshipRank(2.0)` phải trả về đúng chuỗi `'Trung bình / Yếu (Cần cố gắng)'`. Chạy lại `flutter test` để xác minh!

### 2. Thử thách Nâng cao (Khuyến khích)
Viết thêm một `testWidgets` mô phỏng máy tính bảng Tablet (`physicalSize = Size(800, 1000)`). Kiểm chứng rằng trên màn hình `800px`, widget `NavigationRail` tìm thấy đúng 1 lần (`findsOneWidget`) và `BottomNavigationBar` hoàn toàn không tìm thấy (`findsNothing`)!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **`MediaQuery` vs `LayoutBuilder`:** Sự khác biệt cốt lõi giữa việc dùng `MediaQuery.of(context).size.width` và `constraints.maxWidth` của `LayoutBuilder` là gì? Khi bạn đặt một widget con bên trong một `Dialog` rộng `400px` trên màn hình Desktop rộng `1920px`, công cụ nào sẽ đo ra con số `400px` và công cụ nào đo ra `1920px`?
2. **Kiểm thử Đơn vị (`Unit Test`):** Tại sao các lớp logic toán học và nghiệp vụ (`TuitionCalculator`) lại nên được tách riêng ra khỏi các lớp Giao diện (`Widget / State`)? Việc này đem lại lợi ích gì khi viết `test()`?
3. **Mục tiêu của `Widget Test`:** Khi viết kiểm thử giao diện bằng `tester.pumpWidget()`, tại sao chúng ta luôn phải bọc widget cần kiểm thử bên trong một `MaterialApp(home: ...)` thay vì khởi tạo trực tiếp widget đó một mình?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab14.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab14/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_mobile_layout_portrait.png`: Ảnh chụp màn hình khi chạy ở kích thước Điện thoại (`< 600px`) với `BottomNavigationBar` và 1 cột.
- [ ] `02_desktop_layout_grid.png`: Ảnh chụp màn hình khi chạy ở kích thước rộng (`>= 600px`) với `NavigationRail` bên trái và Lưới 2-3 cột.
- [ ] `03_terminal_all_tests_passed.png`: Ảnh chụp cửa sổ Terminal hiển thị dòng thông báo chạy kiểm thử tự động thành công 100%: **`+5: All tests passed!`**.
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`No MediaQuery widget ancestor found...` khi viết Widget Test** | Trong file `widget_test.dart`, bạn đã gọi `tester.pumpWidget(const ResponsiveDashboardScreen())` mà **quên không bọc trong `MaterialApp`**. | Luôn nhớ bọc widget kiểm thử trong `MaterialApp`: `await tester.pumpWidget(const MaterialApp(home: MyScreen()));`. |
| **Khi test trên Terminal báo lỗi `Target of URI doesn't exist: 'package:cse441_lab14/...'`** | Tên project trong tệp `pubspec.yaml` của bạn khác với tên package được `import` trong tệp `test/*.dart`. | Kiểm tra dòng `name: ...` ở đầu tệp `pubspec.yaml` và chỉnh lại đường dẫn `import 'package:<tên_project_thật>/...';` cho khớp. |
| **Màn hình trên điện thoại thật hiển thị cột `NavigationRail` dù chiều rộng rõ ràng rất nhỏ** | Bạn vô tình sử dụng toán tử sai: `constraints.maxWidth > 600` ngược dấu hoặc kiểm tra nhầm `maxHeight`. | Luôn kiểm tra kỹ mốc chiều rộng (`width < 600` -> Mobile, `width >= 600` -> Tablet/Desktop). |
| **`Test failed: Expected: <7200000.0>, Actual: <7200000>` trong Unit Test** | Trong Dart, số `7200000` (không có `.0`) là kiểu `int`, trong khi kết quả hàm trả về là `double`. Hàm `equals()` so sánh chặt chẽ cả kiểu dữ liệu! | Luôn viết rõ phần thập phân cho `double` trong hàm expect: `expect(result, equals(7200000.0));`. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Hướng dẫn chính thức về Xây dựng Giao diện Đáp ứng (`Responsive & Adaptive Design`):** [https://docs.flutter.dev/ui/layout/responsive/adaptive-responsive](https://docs.flutter.dev/ui/layout/responsive/adaptive-responsive)
2. **Giới thiệu về Kiểm thử trong Flutter (`Testing Flutter Apps`):** [https://docs.flutter.dev/testing/overview](https://docs.flutter.dev/testing/overview)
3. **Viết Kiểm thử Đơn vị (`Unit Testing Cookbook`):** [https://docs.flutter.dev/cookbook/testing/unit/introduction](https://docs.flutter.dev/cookbook/testing/unit/introduction)
4. **Viết Kiểm thử Giao diện (`Widget Testing Cookbook`):** [https://docs.flutter.dev/cookbook/testing/widget/introduction](https://docs.flutter.dev/cookbook/testing/widget/introduction)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 14)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 14**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm điểm gãy thứ ba (Breakpoint) vào logic kiểm tra MediaQuery.of(context).size.width: Chế độ Máy tính bảng (Tablet Layout: 600dp <= width < 1024dp). Ở chế độ Tablet, hiển thị lưới thông tin GridView với crossAxisCount: 3 (thay vì 1 của Mobile và 4 của Desktop).
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Xây dựng thanh điều hướng tự động biến đổi theo thiết bị: Sử dụng NavigationBar (M3 Bottom Navigation Bar) khi ở chế độ Mobile (< 600dp), nhưng tự động chuyển đổi mượt mà sang NavigationRail (Thanh điều hướng dọc bên trái) khi ở chế độ Tablet/Desktop (>= 600dp), đảm bảo trạng thái màn hình con (selectedIndex) không bị reset.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 14: BẢNG ĐIỀU KHIỂN HỌC TẬP TỔNG HỢP ĐA NỀN TẢNG ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Thiết kế một ứng dụng Dashboard học tập thích ứng mượt mà (`Adaptive & Responsive Architecture`), hoạt động trơn tru trên cả 3 nền tảng kích thước: Điện thoại di động (`Mobile: < 600dp`), Máy tính bảng (`Tablet: 600dp <= width < 1024dp`) và Màn hình máy tính (`Desktop Web/Windows: >= 1024dp`).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Xây dựng hệ thống điều hướng tự động biến đổi: Ở chế độ Mobile sử dụng `NavigationBar` (thanh dưới cùng); ở chế độ Tablet chuyển sang `NavigationRail` (thanh dọc bên trái thu gọn); ở chế độ Desktop chuyển sang `NavigationDrawer` (sidebar mở rộng đầy đủ chữ và icon) mà không làm mất trạng thái trang đang chọn (`selectedIndex`).
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Tại màn hình chính, bố cục các thẻ thông tin (Lịch học hôm nay, Tiến độ tín chỉ, Thông báo mới, Điểm trung bình GPA) tự động sắp xếp: 1 cột trên Mobile, lưới 2x2 trên Tablet, và lưới chia 3 cột chuyên nghiệp trên Desktop với các hiệu ứng `Hover` mượt mà!

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 14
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 14: TLU Responsive Campus Portal — Bố cục thích ứng () - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
