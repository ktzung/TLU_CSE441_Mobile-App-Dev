# BÀI 03. THIẾT KẾ GIAO DIỆN VỚI LAYOUT WIDGETS & XỬ LÝ SỰ KIỆN

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Course Showcase` - Ứng dụng Trình diễn Khóa học Đại học Thủy Lợi (`Course Catalog & Interactive UI App`) sử dụng thành thạo các bộ sắp xếp bố cục (`Container`, `Row`, `Column`, `Stack`, `Expanded`) và xử lý cử chỉ người dùng (`GestureDetector`, `InkWell`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "NGƯỜI SẮP XẾP KHO HÀNG VÀ CHIẾC HỘP THẦN KỲ"

> *"Một ứng dụng đẹp mắt không phải được vẽ bằng những đường cọ tự do, mà được xây dựng từ nghệ thuật sắp xếp các chiếc hộp vào đúng vị trí không gian."*

Hãy tưởng tượng bạn là người quản lý kho hàng tổng của Trường Đại học Thủy Lợi (TLU). Mỗi ngày, hàng trăm kiện hàng sách vở, thiết bị thí nghiệm và tài liệu học tập được chuyển đến. Để căn phòng kho luôn gọn gàng, khoa học và dễ tìm kiếm, bạn cần sử dụng 3 nguyên tắc sắp xếp cốt lõi:

1. **Chiếc hộp thần kỳ đa năng (`Container`):** Bạn không thể để cuốn sách nằm trơ trọi trên sàn nhà. Bạn đặt nó vào một chiếc hộp. Chiếc hộp này có thể được sơn màu (`color`), bo tròn các góc (`borderRadius`), vẽ đường viền nổi bật (`border`), tạo bóng râm sang trọng (`boxShadow`), và đệm một lớp mút bảo vệ bên trong (`padding`) để cuốn sách không bị va đập.
2. **Kệ để hàng ngang & Kệ để hàng dọc (`Row` & `Column`):**
   - Khi bạn muốn xếp 3 chiếc máy tính xách tay nằm ngang cạnh nhau trên bàn làm việc, bạn dùng **Kệ ngang (`Row`)**.
   - Khi bạn muốn chồng 5 cuốn sách giáo khoa từ dưới sàn lên tận trần nhà, bạn dùng **Kệ dọc (`Column`)**.
   - Và nếu một chiếc máy tính xách tay quá to, bạn muốn nó tự động co giãn chiếm hết toàn bộ khoảng trống còn lại trên bàn mà không đẩy các đồ vật khác rơi xuống đất? Bạn đeo cho nó chiếc đai co giãn **`Expanded`**!
3. **Kệ xếp chồng không gian 3D (`Stack`):** Một ngày nọ, bạn muốn dán một chiếc tem nhãn "GIẢM GIÁ 50%" nằm đè ngay lên góc trên cùng bên phải của hộp sách. Kệ ngang (`Row`) hay Kệ dọc (`Column`) không làm được điều đó vì chúng chỉ xếp đồ nối tiếp nhau. Bạn gọi ngay chiếc kệ **`Stack`** — nơi cho phép các đồ vật nằm chồng đè lên nhau trong không gian 3 chiều (`Z-axis`)!

Và cuối cùng, làm thế nào để khi sinh viên gõ nhẹ ngón tay vào một chiếc hộp, chiếc hộp ấy phát sáng và mở ra? Bạn bọc chiếc hộp đó trong "tấm áo choàng cảm ứng" mang tên **`GestureDetector`** hoặc **`InkWell`**. Hôm nay, bạn sẽ chính thức trở thành bậc thầy sắp xếp không gian giao diện của Flutter!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Làm chủ chiếc hộp đa năng (`Container Mastery`):** Thành thạo việc định dạng kích thước (`width/height`), canh lề trong/ngoài (`padding/margin`), và áp dụng kỹ thuật trang trí chuyên nghiệp với `BoxDecoration` (gradient, bo góc, bóng đổ).
- **Điều phối bố cục 1 chiều (`Row & Column`):** Vận dụng linh hoạt 2 thuộc tính căn chỉnh không gian cốt lõi: `mainAxisAlignment` (theo trục chính) và `crossAxisAlignment` (theo trục vuông góc).
- **Chinh phục bố cục co giãn & 3D (`Expanded, Flexible & Stack`):** Giải quyết triệt để bài toán tràn màn hình (`RenderFlex overflow`) và tạo các thẻ giao diện có huy hiệu đè góc (`Badge Overlay`).
- **Xử lý cử chỉ & Sự kiện (`Gestures & Events`):** Phân biệt và ứng dụng thành thạo `GestureDetector` (lắng nghe mọi loại chạm/vuốt) và `InkWell` (tạo hiệu ứng gợn sóng nước chuẩn Material Design).

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **YÊU CẦU CHUẨN BỊ BẮT BUỘC TẠI NHÀ**  
> Hãy ôn tập và ghi nhớ các quy tắc không gian sau để tránh bị vỡ bố cục khi thực hành:

1. **Hiểu rõ Trục chính vs Trục chéo:**  
   - Với **`Row` (Hàng ngang):** Trục chính (`MainAxis`) chạy ngang từ trái sang phải ➔. Trục chéo (`CrossAxis`) chạy dọc từ trên xuống dưới ⬇.
   - Với **`Column` (Cột dọc):** Trục chính (`MainAxis`) chạy dọc từ trên xuống dưới ⬇. Trục chéo (`CrossAxis`) chạy ngang từ trái sang phải ➔.
2. **Quy tắc cấm kỵ của `BoxDecoration`:** Trong Dart, nếu một `Container` đã sử dụng thuộc tính `decoration: BoxDecoration(...)`, bạn **TUYỆT ĐỐI KHÔNG ĐƯỢC** đặt thuộc tính `color: ...` ở bên ngoài `BoxDecoration`. Hãy chuyển màu nền vào bên trong `BoxDecoration(color: ...)` để tránh bị lỗi crash ngay lúc compile!
3. Khởi tạo sẵn project thực hành số 03 bằng lệnh: `flutter create cse441_lab03`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Trình soạn thảo (`IDE`):** VS Code (đã bật công cụ *Flutter Widget Inspector*) hoặc Android Studio.
- **Kiến trúc Layout mẫu:** Mô hình Thẻ khóa học trực quan (`Course Card Structure`) và Bảng điều khiển tương tác (`Action Panel`).

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Cây Kiến trúc Widget (`UI Wireframe & Layout Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 03](../assets/images/lab_03_ui.png)


Ứng dụng **TLU Course Showcase (`cse441_lab03`)** là một bài tập kinh điển về bố cục đa tầng, kết hợp giữa `Stack` (chồng lớp tem nhãn), `Row/Column` và `Expanded`. Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [📚]  TLU COURSE SHOWCASE & LAYOUTS            [🔍]  |
+-------------------------------------------------------+
|                                                       |
|   +===============================================+   |
|   | [STACK CONTAINER: HÌNH ẢNH / HEADER KHÓA HỌC]  |   |
|   |                                               |   |
|   |   +---------------------------------------+   |   |
|   |   |   KHOA CÔNG NGHỆ THÔNG TIN - TLU     |   |   |
|   |   +---------------------------------------+   |   |
|   |                                  [🔥 HOT 2026]|   |
|   +===============================================+   |
|                                                       |
|   +-----------------------------------------------+   |
|   | [COLUMN & ROW: THÔNG TIN CHI TIẾT KHÓA HỌC]   |   |
|   |                                               |   |
|   |  CSE441: Phát triển Ứng dụng Di động          |   |
|   |                                               |   |
|   |  (★) 4.9 (128 nhận xét)    [⏳ 180 phút / bài] |   |
|   +-----------------------------------------------+   |
|                                                       |
|   +-----------------------------------------------+   |
|   | [EXPANDED ROW: THANH ĐIỀU KHIỂN & INTERACTION]  |   |
|   |                                               |   |
|   |  +---------------+  +----------------------+  |   |
|   |  | [♡] YÊU THÍCH |  | [🚀 ĐĂNG KÝ HỌC PHẦN]|  |   |
|   |  |   (Flex: 1)   |  |      (Flex: 2)       |  |   |
|   |  +---------------+  +----------------------+  |   |
|   +-----------------------------------------------+   |
|                                                       |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Cây Kiến trúc Bố cục (`Mermaid Layout Diagram`)
```mermaid
graph TD
    A[MaterialApp] --> B[Scaffold]
    B --> C[AppBar: TLU COURSE SHOWCASE]
    B --> D[Body: SingleChildScrollView]
    D --> E[Column: Main Wrapper]
    
    E -->|Khối 1: Stack| F[Stack : Header Section]
    F --> F1[Container: Background Gradient Banner]
    F1 --> F2[Positioned Top-Left: Department Tag]
    F1 --> F3[Positioned Bottom-Right: HOT 2026 Badge]
    
    E -->|Khối 2: Column + Row| G[Container : Course Details Card]
    G --> G1[Column]
    G1 --> G2[Text: Course Title CSE441]
    G1 --> G3[Row: Rating & Duration]
    G3 --> G4[Icon + Text: ★ 4.9]
    G3 --> G5[Spacer / Expanded]
    G3 --> G6[Icon + Text: 180 phút]
    
    E -->|Khối 3: Flexbox Row| H[Row : Action Buttons]
    H -->|flex: 1| I[Expanded -> InkWell Button: Yêu thích]
    H -->|flex: 2| J[Expanded -> ElevatedButton: Đăng ký ngay]
    
    style A fill:#006666,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#008080,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#e6f2f2,stroke:#006666,stroke-width:2px
    style G fill:#fff,stroke:#008080,stroke-width:2px
    style H fill:#fff8e7,stroke:#ff9900,stroke-width:2px
```

---

### Bước 1. Nghệ thuật Trang trí với `Container` & `BoxDecoration`

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab03`, tạo tệp `lib/ui/widgets/custom_badge.dart`.
2. Tự tay thiết kế một chiếc huy hiệu chứng nhận chất lượng học phần (`Verified Badge`) sử dụng `Container` với hiệu ứng chuyển màu (`LinearGradient`), bo góc tròn và bóng râm 3D.

#### 2. Mã nguồn & Giảng giải sâu
```dart
// Tệp: lib/ui/widgets/custom_badge.dart
import 'package:flutter/material.dart';

class TluVerifiedBadge extends StatelessWidget {
  final String title;
  const TluVerifiedBadge({super.key, required this.title});

  @override
  Widget build(BuildContext context) {
    // CONTAINER: Chiếc hộp đa năng kiểm soát toàn diện hình dáng và khoảng cách
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 12),
      margin: const EdgeInsets.only(bottom: 16),
      decoration: BoxDecoration(
        // Dải chuyển màu Gradient cực kỳ hiện đại
        gradient: LinearGradient(
          colors: [Colors.teal.shade400, Colors.blue.shade600],
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
        ),
        borderRadius: BorderRadius.circular(30), // Bo tròn như chiếc viên nhộng
        boxShadow: [
          BoxShadow(
            color: Colors.teal.withOpacity(0.35),
            blurRadius: 10,
            offset: const Offset(0, 5), // Bóng đổ hắt xuống 5 điểm ảnh
          ),
        ],
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min, // Hộp chỉ co lại vừa đúng bằng nội dung bên trong
        children: [
          const Icon(Icons.verified_user_rounded, color: Colors.white, size: 22),
          const SizedBox(width: 8),
          Text(
            title.toUpperCase(),
            style: const TextStyle(
              color: Colors.white,
              fontWeight: FontWeight.w800,
              letterSpacing: 1.1,
              fontSize: 13,
            ),
          ),
        ],
      ),
    );
  }
}
```

> [!TIP]
> **Khác biệt `MainAxisSize.max` vs `MainAxisSize.min`:**  
> Khi bạn dùng `Row` hoặc `Column`, mặc định thuộc tính `mainAxisSize` được đặt là `.max` (nghĩa là chiếc kệ sẽ vươn dài ra chiếm hết 100% chiều dài màn hình). Khi tạo các huy hiệu nhỏ hoặc nút bấm, hãy gán `mainAxisSize: MainAxisSize.min` để chiếc kệ co nhỏ lại vừa vặn ôm lấy các món đồ bên trong!

---

### Bước 2. Căn chỉnh Không gian với `Row`, `Column` & Chinh phục `Expanded`

#### 1. Yêu cầu thực hiện
1. Xây dựng một chiếc thẻ hiển thị thông tin Khóa học (`CourseCard`) gồm hình ảnh/biểu tượng bên trái, thông tin mô tả ở giữa, và nút hành động bên phải.
2. Áp dụng kỹ thuật bọc `Expanded` vào phần thông tin ở giữa để ngăn chặn tuyệt đối lỗi tràn màn hình ngang (`A RenderFlex overflowed by xxx pixels on the right`).

#### 2. Mã nguồn & Giảng giải sâu
```dart
// Tệp: lib/ui/widgets/course_card.dart
import 'package:flutter/material.dart';

class CourseCard extends StatelessWidget {
  final String courseCode;
  final String title;
  final String instructor;
  final int credits;
  final VoidCallback onTap;

  const CourseCard({
    super.key,
    required this.courseCode,
    required this.title,
    required this.instructor,
    required this.credits,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      elevation: 3,
      margin: const EdgeInsets.only(bottom: 16),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.center,
          children: [
            // 1. KHỐI BÊN TRÁI: Biểu tượng Khóa học
            Container(
              width: 64,
              height: 64,
              decoration: BoxDecoration(
                color: Colors.blue.shade50,
                borderRadius: BorderRadius.circular(14),
                border: Border.all(color: Colors.blue.shade200),
              ),
              child: Center(
                child: Text(
                  courseCode,
                  style: TextStyle(fontWeight: FontWeight.w900, fontSize: 14, color: Colors.blue.shade800),
                ),
              ),
            ),
            const SizedBox(width: 14),

            // 2. KHỐI Ở GIỮA: BẮT BUỘC DÙNG EXPANDED ĐỂ CO GIÃN THEO MÀN HÌNH
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    title,
                    style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Colors.black87),
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis, // Tự động cắt chuỗi dài thành "..."
                  ),
                  const SizedBox(height: 4),
                  Row(
                    children: [
                      Icon(Icons.person_pin_circle_rounded, size: 16, color: Colors.grey.shade600),
                      const SizedBox(width: 4),
                      Text(instructor, style: TextStyle(fontSize: 13, color: Colors.grey.shade700)),
                    ],
                  ),
                  const SizedBox(height: 6),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                    decoration: BoxDecoration(color: Colors.orange.shade50, borderRadius: BorderRadius.circular(6)),
                    child: Text(
                      '$credits Tín chỉ',
                      style: TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.orange.shade800),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(width: 12),

            // 3. KHỐI BÊN PHẢI: Nút hành động xem chi tiết
            IconButton(
              onPressed: onTap,
              icon: const Icon(Icons.arrow_forward_ios_rounded, size: 20),
              color: Colors.blue.shade700,
              tooltip: 'Xem chi tiết khóa học',
            ),
          ],
        ),
      ),
    );
  }
}
```

> [!WARNING]
> **Hiểm họa `RenderFlex Overflow` (Dải băng cảnh báo vàng đen):**  
> Nếu bạn đặt một `Column` chứa chuỗi văn bản rất dài bên trong một `Row` mà **không bọc `Column` đó bằng `Expanded` hoặc `Flexible`**, chuỗi văn bản sẽ cứ thế vươn dài ra vô tận vượt qua ranh giới bên phải của màn hình điện thoại! `Expanded` chính là chiếc phanh an toàn bảo với `Column`: *"Cậu chỉ được phép mở rộng tối đa bằng đúng khoảng trống còn lại giữa Icon bên trái và Nút bấm bên phải thôi nhé!"*

---

### Bước 3. Xếp chồng Không gian 3D với `Stack` & `Positioned`

#### 1. Yêu cầu thực hiện
Thiết kế một tấm Banner Quảng bá Khóa học (`PromoBanner`) nơi có tiêu đề và nút bấm nằm trực tiếp trên hình nền màu sắc, đồng thời có một chiếc huy hiệu nhãn dán (`Sticker Tag`) "HOT 2026" gắn nổi bật ở góc trên cùng bên phải bằng `Stack`.

#### 2. Mã nguồn & Giảng giải sâu
```dart
// Tệp: lib/ui/widgets/promo_banner.dart
import 'package:flutter/material.dart';

class PromoBanner extends StatelessWidget {
  const PromoBanner({super.key});

  @override
  Widget build(BuildContext context) {
    // STACK: Cho phép các lớp Widget chồng đè lên nhau theo trục Z
    return Stack(
      clipBehavior: Clip.none, // Cho phép huy hiệu nhô nhẹ ra ngoài khung thẻ mà không bị cắt
      children: [
        // LỚP 0 (DƯỚI CÙNG): Khung nền Banner chính
        Container(
          width: double.infinity,
          padding: const EdgeInsets.all(20),
          decoration: BoxDecoration(
            color: Colors.indigo.shade900,
            borderRadius: BorderRadius.circular(20),
            image: const DecorationImage(
              image: NetworkImage('https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=600'),
              fit: BoxFit.cover,
              opacity: 0.25, // Tạo nền mờ nghệ thuật bên dưới
            ),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text(
                'HỌC PHẦN TRỌNG TÂM',
                style: TextStyle(color: Colors.amber, fontWeight: FontWeight.w800, fontSize: 12, letterSpacing: 1.2),
              ),
              const SizedBox(height: 8),
              const Text(
                'Phát Triển Ứng Dụng Di Động\nĐa Nền Tảng (CSE441)',
                style: TextStyle(color: Colors.white, fontWeight: FontWeight.w900, fontSize: 20, height: 1.3),
              ),
              const SizedBox(height: 16),
              ElevatedButton.icon(
                onPressed: () {},
                icon: const Icon(Icons.app_registration_rounded, size: 18),
                label: const Text('Đăng ký thực hành ngay', style: TextStyle(fontWeight: FontWeight.bold)),
                style: ElevatedButton.styleFrom(
                  backgroundColor: Colors.amber,
                  foregroundColor: Colors.indigo.shade900,
                ),
              ),
            ],
          ),
        ),

        // LỚP 1 (TRÊN CÙNG): Huy hiệu "HOT 2026" đặt chính xác bằng Positioned
        Positioned(
          top: -10, // Nhô lên phía trên thẻ 10 điểm ảnh
          right: 16, // Cách mép phải 16 điểm ảnh
          child: Container(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
            decoration: BoxDecoration(
              color: Colors.redAccent,
              borderRadius: BorderRadius.circular(20),
              boxShadow: const [BoxShadow(color: Colors.black26, blurRadius: 6, offset: Offset(0, 3))],
            ),
            child: const Row(
              mainAxisSize: MainAxisSize.min,
              children: [
                Icon(Icons.local_fire_department_rounded, color: Colors.white, size: 16),
                SizedBox(width: 4),
                Text('HOT 2026', style: TextStyle(color: Colors.white, fontWeight: FontWeight.w900, fontSize: 12)),
              ],
            ),
          ),
        ),
      ],
    );
  }
}
```

---

### Bước 4. Lắng nghe Sự kiện Chạm/Vuốt với `GestureDetector` & `InkWell`

#### 1. Yêu cầu thực hiện
1. Mở tệp `lib/main.dart`, lắp ráp toàn bộ các thành phần đã làm ở Bước 1, 2, 3 vào màn hình chính `CourseShowcaseScreen`.
2. Tạo một thanh hành động tương tác nhanh (`Interactive Toolbar`) so sánh trực tiếp hiệu ứng giữa `GestureDetector` (nhận mọi thao tác vuốt, nhấp đúp, giữ lâu) và `InkWell` (hiệu ứng gợn sóng nước chuẩn Material).

#### 2. Mã nguồn hoàn chỉnh `main.dart`
```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/widgets/custom_badge.dart';
import 'ui/widgets/course_card.dart';
import 'ui/widgets/promo_banner.dart';

void main() => runApp(const Lab03LayoutApp());

class Lab03LayoutApp extends StatelessWidget {
  const Lab03LayoutApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Course Showcase',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const CourseShowcaseScreen(),
    );
  }
}

class CourseShowcaseScreen extends StatefulWidget {
  const CourseShowcaseScreen({super.key});

  @override
  State<CourseShowcaseScreen> createState() => _CourseShowcaseScreenState();
}

class _CourseShowcaseScreenState extends State<CourseShowcaseScreen> {
  String _statusMessage = 'Sẵn sàng tương tác! Hãy thử bấm vào các thẻ bên dưới.';

  void _updateStatus(String newMessage) {
    setState(() {
      _statusMessage = newMessage;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('DANH MỤC HỌC PHẦN TLU', style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // 1. Huy hiệu Verified Badge (Từ Bước 1)
              const Center(child: TluVerifiedBadge(title: 'Hệ thống Đào tạo Tín chỉ')),
              const SizedBox(height: 12),

              // 2. Banner quảng bá bằng Stack (Từ Bước 3)
              const PromoBanner(),
              const SizedBox(height: 24),

              // 3. Khung thông báo phản hồi trạng thái cử chỉ
              Container(
                padding: const EdgeInsets.all(14),
                decoration: BoxDecoration(
                  color: Colors.teal.shade50,
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(color: Colors.teal.shade300),
                ),
                child: Row(
                  children: [
                    const Icon(Icons.touch_app_rounded, color: Colors.teal, size: 26),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Text(
                        _statusMessage,
                        style: TextStyle(fontWeight: FontWeight.bold, color: Colors.teal.shade900, fontSize: 13),
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 20),

              // 4. SO SÁNH GESTUREDETECTOR VS INKWELL
              Row(
                children: [
                  // Nút GestureDetector (Lắng nghe đa cử chỉ nhưng không có hiệu ứng sóng nước)
                  Expanded(
                    child: GestureDetector(
                      onTap: () => _updateStatus('⚡ Bạn vừa gõ nhanh (Tap) vào nút GestureDetector!'),
                      onDoubleTap: () => _updateStatus('🔥 Bạn vừa gõ đúp 2 lần (Double Tap) vào GestureDetector!'),
                      onLongPress: () => _updateStatus('🛡️ Bạn đang giữ lâu (Long Press) vào GestureDetector!'),
                      child: Container(
                        padding: const EdgeInsets.symmetric(vertical: 14),
                        decoration: BoxDecoration(
                          color: Colors.white,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(color: Colors.blueAccent, width: 2),
                        ),
                        child: const Column(
                          children: [
                            Icon(Icons.gesture_rounded, color: Colors.blueAccent),
                            SizedBox(height: 4),
                            Text('GestureDetector\n(Nhấn đúp/Giữ lâu)', textAlign: TextAlign.center, style: TextStyle(fontSize: 12, fontWeight: FontWeight.bold)),
                          ],
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 12),

                  // Nút InkWell (Tạo hiệu ứng gợn sóng nước chuẩn Material Design)
                  Expanded(
                    child: Material(
                      color: Colors.teal,
                      borderRadius: BorderRadius.circular(12),
                      child: InkWell(
                        onTap: () => _updateStatus('🌊 Bạn vừa bấm nút InkWell (Có sóng nước lan tỏa)!'),
                        borderRadius: BorderRadius.circular(12),
                        splashColor: Colors.white.withOpacity(0.4),
                        child: Container(
                          padding: const EdgeInsets.symmetric(vertical: 14),
                          child: const Column(
                            children: [
                              Icon(Icons.water_drop_rounded, color: Colors.white),
                              SizedBox(height: 4),
                              Text('InkWell Button\n(Hiệu ứng sóng nước)', textAlign: TextAlign.center, style: TextStyle(fontSize: 12, fontWeight: FontWeight.bold, color: Colors.white)),
                            ],
                          ),
                        ),
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 24),

              // 5. Danh sách Khóa học bằng CourseCard (Từ Bước 2)
              const Text('DANH SÁCH HỌC PHẦN NỔI BẬT', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 15, color: Colors.black87)),
              const SizedBox(height: 12),

              CourseCard(
                courseCode: 'CSE441',
                title: 'Phát triển ứng dụng di động đa nền tảng với Flutter',
                instructor: 'TS. Nguyễn Văn X',
                credits: 3,
                onTap: () => _updateStatus('📖 Đang xem chi tiết môn: CSE441 - Mobile Flutter'),
              ),
              CourseCard(
                courseCode: 'CSE381',
                title: 'Phát triển ứng dụng Web chuyên sâu (NodeJS/React)',
                instructor: 'ThS. Trần Thị Y',
                credits: 3,
                onTap: () => _updateStatus('📖 Đang xem chi tiết môn: CSE381 - Web React'),
              ),
              CourseCard(
                courseCode: 'CSE485',
                title: 'Trí tuệ Nhân tạo & Học máy ứng dụng (AI/Machine Learning)',
                instructor: 'PGS.TS. Lê Văn Z',
                credits: 4,
                onTap: () => _updateStatus('📖 Đang xem chi tiết môn: CSE485 - Trí tuệ Nhân tạo'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Màn hình Trình diễn Học phần hiện lên rực rỡ với Banner 3D và danh sách môn học. Hãy thử bấm nháy đúp và giữ lâu vào nút `GestureDetector`, sau đó bấm vào nút `InkWell` để quan sát hiệu ứng sóng nước lan tỏa cực đẹp!

---

### 🔬 PHÂN TÍCH VI KIẾN TRÚC & GIẢNG GIẢI CẶN KẼ BẢN CHẤT CÔNG NGHỆ (`LINE-BY-LINE PEDAGOGICAL & ENGINE ANATOMY`)

#### 1. Bóc tách Cấu trúc Dữ liệu Collections & Cơ chế Băm (`Hash-Table Under the Hood`)
- **`List` vs `Set` vs `Map` trong bộ nhớ Dart VM:**
  - `List<T>`: Lưu trữ phần tử theo chỉ số liên tục trong bộ nhớ (`Contiguous Memory Array`). Truy xuất bằng chỉ số `list[i]` cực nhanh với độ phức tạp $O(1)$, nhưng tìm kiếm `list.contains(item)` mất thời gian $O(N)$ vì phải quét qua từng phần tử.
  - `Set<T>`: Sử dụng cấu trúc Bảng Băm (`Hash Table`). Mỗi phần tử khi đưa vào sẽ được tính ra một số nguyên `hashCode`. Việc kiểm tra `set.contains(item)` diễn ra tức thì $O(1)$ bất kể tập dữ liệu có 10 hay 1 triệu phần tử! Dùng `Set` khi cần loại bỏ danh sách sinh viên bị trùng lặp mã MSV.
  - `Map<K, V>`: Ánh xạ khóa - giá trị. Khóa `Key` bắt buộc phải là đối tượng bất biến (`Immutable`) và có `hashCode` duy nhất.

#### 2. Cơ chế Biến đổi Dữ liệu `Iterable` và Tính Lười biếng (`Lazy Evaluation`)
- Khi gọi `list.where((s) => s.gpa > 3.2).map((s) => s.name)`, Dart VM **chưa hề thực hiện bất kỳ phép lặp hay lọc dữ liệu nào!** Nó chỉ tạo ra một đối tượng `Iterable` lười biếng (`Lazy Iterable`).
- Chỉ đến khi bạn gọi `.toList()` ở cuối chuỗi hàm, hoặc đưa vào `for (var x in ...)`, cỗ máy Dart mới thực sự duyệt qua danh sách đúng **MỘT LẦN DUY NHẤT (`Single Pass`)** để vừa lọc vừa biến đổi. Cơ chế `Lazy Evaluation` này giúp ứng dụng Campus Catalog xử lý hàng vạn bản ghi dịch vụ mà không bị tràn bộ nhớ đệm (`Buffer Overflow`).

---

## V. BÀI TẬP TỰ LUYỆN & MỞ RỘNG (`HOMEWORK & EXTRA CHALLENGES`)

### 1. Thử thách Cơ bản (Bắt buộc)
1. Thêm một thẻ `CourseCard` thứ 4 hiển thị môn **"Đồ án tốt nghiệp / Thực tập chuyên ngành"** với thông tin của chính GVHD hoặc môn học bạn yêu thích.
2. Sửa thuộc tính `Positioned` của huy hiệu `HOT 2026` trong `PromoBanner` chuyển sang nằm ở **Góc dưới cùng bên trái (`bottom: 12, left: 16`)** và đổi màu nhãn thành xanh lá cây `Colors.green`.

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu thuộc tính `flex` bên trong bộ công cụ co giãn. Thay vì dùng `Expanded(child: ...)` mặc định (`flex: 1`), hãy thiết lập một hàng ngang `Row` có 2 chiếc hộp màu sắc: Hộp bên trái dùng `Expanded(flex: 2, child: Container(color: Colors.red))` và hộp bên phải dùng `Expanded(flex: 1, child: Container(color: Colors.blue))`. Quan sát xem không gian màn hình được chia theo tỷ lệ **2:1** chính xác tuyệt đối như thế nào!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Bố cục 1 chiều (`Row & Column`):** Sự khác biệt giữa `mainAxisAlignment` và `crossAxisAlignment` trong một `Row` là gì? Nếu bạn muốn căn chỉnh các khối chữ nằm giữa theo chiều dọc trong một `Row`, bạn sẽ sử dụng thuộc tính nào?
2. **Xếp chồng không gian (`Stack`):** Tại sao khi dùng `Positioned` bên trong `Stack`, nếu ta truyền giá trị số âm (ví dụ `top: -10`), chiếc huy hiệu lại bị cắt mất phần trên nếu ta không bật `clipBehavior: Clip.none` trên `Stack`?
3. **Xử lý cử chỉ (`Gestures`):** Vì sao widget `InkWell` bắt buộc phải được đặt bên trong (hoặc có một tổ tiên gần là) widget `Material` thì mới có thể tạo ra được hiệu ứng gợn sóng nước (`Ripple Effect`) chuẩn xác?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab03.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab03/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_showcase_overview.png`: Ảnh chụp toàn bộ màn hình Trình diễn Học phần khi vừa khởi động.
- [ ] `02_gesture_interaction.png`: Ảnh chụp màn hình khi vừa nhấp đúp/giữ lâu vào nút `GestureDetector` (thanh trạng thái hiển thị thông điệp cử chỉ).
- [ ] `03_inkwell_ripple.png`: Ảnh chụp khoảnh khắc sóng nước lan tỏa khi bấm vào nút `InkWell` (hoặc quay đoạn video ngắn 5 giây `.mp4` / `.gif`).
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`Cannot provide both a color and a decoration\nTo provide both, use "decoration: BoxDecoration(color: color)"`** | Bạn đã viết `Container(color: Colors.red, decoration: BoxDecoration(...))` cùng một lúc. Trong Dart, hai thuộc tính này xung đột nhau. | Xóa thuộc tính `color: ...` ở bên ngoài `Container`, và đặt màu vào bên trong `BoxDecoration(color: Colors.red, ...)` là xong! |
| **`A RenderFlex overflowed by xxx pixels on the right` khi màn hình điện thoại hẹp** | Bạn đặt các chuỗi chữ quá dài hoặc nhiều viên gạch có kích thước ngang cố định (`width: 200`) ngang hàng nhau bên trong một `Row`. | Bọc các thành phần có chứa chữ hoặc muốn co giãn vào bên trong `Expanded(child: ...)` hoặc `Flexible(child: ...)` để chia sẻ không gian linh hoạt. |
| **Bấm vào `InkWell` không hề thấy sóng nước gợn lên, chỉ thấy màu xám hoặc không có phản ứng hình ảnh** | `InkWell` của bạn đang nằm trên một `Container` có màu nền mờ đục đè lên trên, hoặc thiếu widget `Material` bao bọc bên ngoài. | Bọc `InkWell` bên trong `Material(color: Colors.teal, child: InkWell(...))` như hướng dẫn ở Bước 4 để sóng nước hiện lên rực rỡ. |
| **Các phần tử bên trong `Stack` bị lệch vị trí lung tung trên các màn hình có độ phân giải khác nhau** | Bạn đang dùng các con số tọa độ cứng nhét bừa (`left: 150`, `top: 300`) thay vì kết hợp các góc căn chỉnh (`Alignment.topRight`). | Luôn ưu tiên dùng `Positioned(top: ..., right: ...)` neo chặt vào các góc cạnh thẻ, hoặc dùng `Align(alignment: Alignment.topRight, child: ...)` bên trong `Stack`. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Hướng dẫn toàn diện về Bố cục trong Flutter (`Flutter Layouts Guide`):** [https://docs.flutter.dev/ui/layout](https://docs.flutter.dev/ui/layout)
2. **Chi tiết về `Container` và `BoxDecoration`:** [https://api.flutter.dev/flutter/widgets/Container-class.html](https://api.flutter.dev/flutter/widgets/Container-class.html)
3. **Chinh phục Bố cục Flex với `Row`, `Column`, `Expanded`:** [https://docs.flutter.dev/ui/layout/constraints](https://docs.flutter.dev/ui/layout/constraints)
4. **Xử lý cử chỉ và Tương tác người dùng (`Tap, Drag & Gestures`):** [https://docs.flutter.dev/ui/interactivity/gestures](https://docs.flutter.dev/ui/interactivity/gestures)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 03)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 03**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm ít nhất 2 môn học mới thuộc đúng chuyên ngành/khóa học thực tế của sinh viên vào danh sách courses hiển thị trên màn hình chính bằng các thẻ CourseCard.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Thêm thuộc tính bool isPrerequisite (là môn tiên quyết bắt buộc) vào lớp CourseCard. Trong build() của CourseCard, nếu isPrerequisite == true, tự động bổ sung một Icon(Icons.warning_amber_rounded, color: Colors.red) kèm nhãn chú ý màu đỏ "MÔN TIÊN QUYẾT BẮT BUỘC" bên cạnh mã môn học.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 03: ỨNG DỤNG THỰC ĐƠN NHÀ ĂN KÝ TÚC XÁ TLU ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Xây dựng một bộ thư viện Component tùy biến (`Custom Component Library`) tái sử dụng cao cho Nhà ăn Campus bao gồm 3 widget tự viết: `FoodItemCard` (hiển thị món ăn), `CategoryBadge` (huy hiệu phân loại món) và `PriceTag` (thẻ giá niêm yết).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Thiết kế màn hình Thực đơn chính hiển thị danh sách ít nhất 8 món ăn thực tế tại nhà ăn ĐHTL (Cơm suất tự chọn, Bún bò Huế, Phở gà, Nước mía...) được phân loại theo các Tab/Huy hiệu (`Cơm`, `Bún/Phở`, `Đồ uống`, `Tráng miệng`).
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Trên mỗi thẻ `FoodItemCard`, tích hợp bộ đánh giá sao (`Interactive Star Rating`) cho phép người dùng chạm để chọn từ 1 đến 5 sao, kèm theo nhãn trạng thái động `Còn hàng (Màu xanh)` hoặc `Hết hàng (Màu đỏ chìm)`.

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 03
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 03: Danh mục học phần & Xây dựng Thư viện Widget tùy biến () - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
