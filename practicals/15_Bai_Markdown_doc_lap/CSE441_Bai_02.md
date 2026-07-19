# BÀI 02. NGÔN NGỮ DART ỨNG DỤNG & KIẾN TRÚC WIDGET CĂN BẢN

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Profile Card` - Thẻ định danh sinh viên kỹ thuật số thông minh (`Digital Student ID App`) tích hợp mô hình dữ liệu Dart chuẩn OOP và cây kiến trúc Widget lồng nhau (`Nested Widget Tree`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "BẢN VẼ KỸ THUẬT VÀ NHỮNG VIÊN GẠCH LEGO"

> *"Trong thế giới Flutter, mọi thứ bạn nhìn thấy trên màn hình — từ một dòng chữ nhỏ, một nút bấm, cho đến cả một màn hình phức tạp — đều là những viên gạch LEGO mang tên Widget."*

Hãy tưởng tượng bạn được giao nhiệm vụ lắp ráp một mô hình ngôi trường Đại học Thủy Lợi (TLU) bằng gạch LEGO cho ngày hội trường. Để làm được điều này một cách hoàn hảo, bạn cần 2 thứ:

1. **Bản vẽ kỹ thuật & Sách hướng dẫn lắp ráp (Chính là Ngôn ngữ Dart):** Bạn không thể cắm bừa các khối LEGO vào nhau được. Sách hướng dẫn sẽ quy định rõ: *Khối màu đỏ là tường (`String`), khối màu vàng là cửa sổ (`int`), và quy tắc ghép nối chúng ra sao (`Class` và `Object`).* Ngôn ngữ Dart với cơ chế **An toàn kiểu dữ liệu (`Type Safety`)** và **An toàn null (`Null Safety`)** chính là người kỹ sư trưởng khó tính — ông ấy sẽ báo động ngay lập tức từ lúc bạn viết mã nếu bạn định "ghép một khối cửa sổ tròn vào một lỗ tường vuông"!
2. **Những viên gạch LEGO thần kỳ (Chính là Kiến trúc Widget):** Trong Flutter, bạn lắp ráp giao diện không phải bằng việc vẽ từng đoạn thẳng trên màn hình, mà bằng cách ghép nối các khối LEGO (Widget) lại với nhau:
   - Bạn lấy một tấm đế lớn `Scaffold` làm nền móng ngôi nhà.
   - Bên trên tấm đế, bạn đặt một cột trụ dọc `Column`.
   - Bên trong cột trụ, bạn xếp các viên gạch con `Container`, `Text`, `Icon` và `Card`.

Điều kỳ diệu nhất? Mỗi khi bạn muốn thay đổi màu sắc của một viên gạch, bạn không cần phải đập đi xây lại cả ngôi nhà! Cỗ máy Flutter sẽ chỉ khéo léo rút đúng viên gạch đó ra và thay viên gạch màu mới vào (`Widget Rebuild`). Hôm nay, bạn sẽ chính thức học cách đọc bản vẽ Dart và tự tay lắp ráp chiếc thẻ định danh sinh viên kỹ thuật số bằng những viên gạch LEGO đầu tiên!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Tư duy Ngôn ngữ Dart chuyên nghiệp:** Vận dụng thành thạo biến (`var`, `final`, `const`), các kiểu dữ liệu cốt lõi (`int`, `double`, `String`, `bool`, `List`, `Map`), và hiểu sâu triết lý **Null Safety (`?`, `!`, `??`)**.
- **Mô hình hóa Hướng đối tượng (`Dart OOP`):** Xây dựng lớp thực thể (`Class`), hàm khởi tạo có tên (`Named Constructors`), thuộc tính chỉ đọc và ghi (`Getters / Setters`).
- **Phân biệt 2 trụ cột Widget:** Hiểu sâu sắc sự khác biệt bản chất và vòng đời giữa **`StatelessWidget`** (Khối LEGO tĩnh bất biến) và **`StatefulWidget`** (Khối LEGO động có khả năng ghi nhớ và biến đổi trạng thái).
- **Lắp ráp cây Widget (`Widget Tree`):** Tự tay thiết kế và triển khai ứng dụng Thẻ sinh viên Campus (`Campus Profile Card`) với bố cục cấu trúc rõ ràng, đẹp mắt.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA CÔNG CỤ TRƯỚC KHI BẮT ĐẦU**  
> Trước khi viết những dòng mã Dart đầu tiên, hãy bảo đảm môi trường của bạn đã sẵn sàng 100%:

1. Mở Terminal, chạy lệnh `flutter doctor -v` để chắc chắn rằng cả `Flutter SDK` và `VS Code / Android Studio` đều đạt dấu kiểm `[✓]` màu xanh.
2. Mở trình duyệt Web, truy cập công cụ soạn thảo Dart trực tuyến **DartPad** tại đường dẫn: [https://dartpad.dev](https://dartpad.dev). Đây là "phòng thí nghiệm nhanh" giúp bạn kiểm chứng các đoạn mã Dart logic chỉ trong 1 giây mà không cần tạo project lớn!
3. Chuẩn bị sẵn thông tin cá nhân của bạn (Họ tên, Mã sinh viên, Khoa, Điểm GPA kỳ trước) để đưa vào dữ liệu của ứng dụng Thẻ sinh viên.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Phòng thí nghiệm Dart:** DartPad Online (`https://dartpad.dev`) & VS Code.
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Thiết bị chạy thử:** Android Emulator hoặc điện thoại thật kết nối qua cáp USB (`USB Debugging`).

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Cây Kiến trúc Widget (`UI Wireframe & Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 02](../assets/images/lab_02_ui.png)


Ứng dụng **Campus Profile Card & Coffee Order (`cse441_lab02`)** kết hợp giữa Thẻ định danh sinh viên kỹ thuật số và Hệ thống đặt món nhanh tại Căng-tin TLU. Dưới đây là sơ đồ bố cục trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [☕]  CĂNG-TIN TLU & THẺ SINH VIÊN             [🎒]  |
+-------------------------------------------------------+
|                                                       |
|   +-----------------------------------------------+   |
|   | [THẺ SINH VIÊN OOP] (StatelessWidget)         |   |
|   |  ( 🧑‍💻 ) NGUYỄN VĂN A - MSV: 2251172           |   |
|   |        Khoa CNTT | Điểm GPA: 3.82 / 4.0        |   |
|   +-----------------------------------------------+   |
|                                                       |
|   DANH SÁCH ĐẶT MÓN CĂNG-TIN (StatefulWidget)         |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|   | [☕] Cà phê Sữa đá TLU          [25.000đ]      |   |
|   |     Số lượng: [ - ]   ( 2 )   [ + ]           |   |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|   | [🍵] Trà Đào Cam Sả A1            [30.000đ]      |   |
|   |     Số lượng: [ - ]   ( 1 )   [ + ]           |   |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|                                                       |
|   +-----------------------------------------------+   |
|   | TỔNG TIỀN THANH TOÁN:              80.000 VNĐ |   |
|   | [💳 THANH TOÁN THẺ TLU]    [🔄 ĐẶT LẠI]      |   |
|   +-----------------------------------------------+   |
|                                                       |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Cây Kiến trúc Widget (`Mermaid Widget Tree Diagram`)
```mermaid
graph TD
    A[MaterialApp] --> B[Scaffold]
    B --> C[AppBar: CĂNG-TIN TLU & THẺ SINH VIÊN]
    B --> D[Body: SingleChildScrollView]
    D --> E[Column]
    
    E -->|Khối 1: Tĩnh| F[StudentProfileCard : StatelessWidget]
    F --> F1[Card -> Row & Column]
    F1 --> F2[Avatar & Dart OOP Student Object Info]
    
    E -->|Khối 2: Động| G[CoffeeOrderSection : StatefulWidget]
    G --> G1[State: _CoffeeOrderSectionState]
    G1 --> G2[ListView of CoffeeItems]
    G1 --> G3[Row: Total Cost & Checkout Buttons]
    G3 -->|onPressed + / -| H[setState : Rebuild stateful subtree only]
    
    style A fill:#006666,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#008080,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#e6f2f2,stroke:#006666,stroke-width:2px
    style G fill:#fff8e7,stroke:#ff9900,stroke-width:2px
    style H fill:#ffcc00,stroke:#333,stroke-width:1px
```

---

### Bước 1. Làm chủ Ngôn ngữ Dart Core & Triết lý `Null Safety` trên DartPad

#### 1. Yêu cầu thực hiện
1. Mở trang web [https://dartpad.dev](https://dartpad.dev), xóa mã mẫu và tự tay gõ đoạn mã thí nghiệm về kiểu dữ liệu và Null Safety bên dưới.
2. Chạy thử (`Run`) và quan sát kết quả in ra trên Console. Thử bỏ dấu `?` ở biến `middleName` để xem trình biên dịch Dart báo lỗi "khó tính" như thế nào!

#### 2. Mã nguồn thí nghiệm & Giảng giải sâu
```dart
// Thí nghiệm 1: Khám phá Dart Type System & Null Safety trên DartPad
void main() {
  // 1. BIẾN VÀ KIỂU DỮ LIỆU (VARIABLES & TYPES)
  // 'final' dùng cho giá trị chỉ gán 1 lần lúc chạy; 'const' là hằng số cố định từ lúc biên dịch
  final String studentName = 'Nguyễn Văn A';
  const String university = 'Đại học Thủy Lợi (TLU)';
  int enrollmentYear = 2022;
  double currentGpa = 3.65;
  bool isEligibleForScholarship = currentGpa >= 3.6;

  print('🎓 Sinh viên: $studentName - $university');
  print('📊 Điểm GPA: $currentGpa | Học bổng: ${isEligibleForScholarship ? "CÓ" : "KHÔNG"}');

  // 2. CƠ CHẾ AN TOÀN NULL (NULL SAFETY - BẢO VỆ CRASH ỨNG DỤNG)
  // Trong Dart, mặc định các biến KHÔNG ĐƯỢC PHÉP chứa giá trị null.
  // Nếu muốn một biến có thể null (ví dụ: sinh viên không có tên đệm), bạn phải thêm dấu '?'
  String? middleName = null; // Hợp lệ vì có dấu '?'
  
  // Toán tử '??' (Null Coalescing): Nếu middleName là null, lấy chuỗi bên phải
  String displayName = middleName ?? 'Không có tên đệm';
  print('📝 Tên đệm: $displayName');

  // 3. COLLECTION (DANH SÁCH & BẢNG ÁNH XẠ)
  List<String> registeredCourses = ['Phát triển Mobile', 'Cấu trúc dữ liệu', 'Cơ sở dữ liệu'];
  Map<String, dynamic> studentMetadata = {
    'id': '2251172',
    'faculty': 'Công nghệ Thông tin',
    'totalCredits': 85,
  };

  registeredCourses.add('Trí tuệ nhân tạo');
  print('📚 Môn học đăng ký (${registeredCourses.length} môn): $registeredCourses');
  print('🔑 Mã sinh viên từ Map: ${studentMetadata["id"]}');
}
```

> [!WARNING]
> **Hiểm họa `NullPointerException` trong lập trình truyền thống:**  
> Ở các ngôn ngữ đời cũ như Java hoặc C++ thời đầu, lỗi `NullPointerException` (được mệnh danh là "Sai lầm tỷ đô") là nguyên nhân số 1 khiến ứng dụng bị crash đột ngột khi người dùng bấm vào một trường dữ liệu trống. Trong Dart 3, cơ chế **Null Safety** sẽ ngăn chặn tuyệt đối lỗi này ngay trong lúc bạn gõ phím trên IDE! Nếu một biến không có dấu `?`, nó được bảo đảm 100% luôn luôn có dữ liệu an toàn.

---

### Bước 2. Mô hình hóa Hướng đối tượng (`Dart OOP`) - Tạo lớp Thực thể Sinh viên

#### 1. Yêu cầu thực hiện
Vẫn trên DartPad (hoặc trong tệp Dart mới `student_model.dart`), hãy xây dựng một lớp `CampusStudent` áp dụng đầy đủ tính đóng gói (`Encapsulation`), constructor có tham số định danh (`Named Parameters`), và Getter/Setter:

```dart
// Thí nghiệm 2: Lập trình Hướng đối tượng (OOP) trong Dart
class CampusStudent {
  // Các thuộc tính riêng tư (Private attributes - bắt đầu bằng dấu gạch dưới '_')
  final String _studentId;
  String _fullName;
  double _gpa;
  final String _major;

  // Constructor với tham số định danh (Named Parameters) dùng từ khóa 'required'
  CampusStudent({
    required String studentId,
    required String fullName,
    required double gpa,
    String major = 'Công nghệ Phần mềm', // Giá trị mặc định nếu không truyền
  })  : _studentId = studentId,
        _fullName = fullName,
        _gpa = gpa,
        _major = major;

  // GETTERS (Cung cấp cổng đọc dữ liệu an toàn ra ngoài)
  String get studentId => _studentId;
  String get fullName => _fullName;
  double get gpa => _gpa;
  String get major => _major;

  // SETTERS (Kiểm tra tính hợp lệ của dữ liệu trước khi cho phép cập nhật)
  set gpa(double newGpa) {
    if (newGpa < 0.0 || newGpa > 4.0) {
      print(' [!] LỖI: Điểm GPA $newGpa không hợp lệ (Phải từ 0.0 đến 4.0)!');
      return;
    }
    _gpa = newGpa;
  }

  // Phương thức nghiệp vụ (Business Method)
  String getAcademicRanking() {
    if (_gpa >= 3.6) return 'Xuất sắc ⭐';
    if (_gpa >= 3.2) return 'Giỏi 🥇';
    if (_gpa >= 2.5) return 'Khá 🥈';
    return 'Trung bình 🥉';
  }

  @override
  String toString() => 'Student [ID: $_studentId | Name: $_fullName | GPA: $_gpa (${getAcademicRanking()})]';
}

void main() {
  // Khởi tạo đối tượng sinh viên bằng Named Constructor (rất rõ ràng, không sợ nhầm thứ tự tham số!)
  final studentA = CampusStudent(
    studentId: '2251172',
    fullName: 'Nguyễn Văn A',
    gpa: 3.75,
    major: 'Hệ thống Thông tin',
  );

  print('Thực thể vừa tạo: $studentA');

  // Thử cập nhật GPA sai quy định để kiểm tra sức mạnh của Setter
  studentA.gpa = 5.0; // Sẽ bị chặn ngay bởi lệnh kiểm tra if!
  studentA.gpa = 3.85; // Hợp lệ
  print('Sau khi cập nhật GPA mới: ${studentA.gpa} -> Xếp loại: ${studentA.getAcademicRanking()}');
}
```

> **Checkpoint A:** Mã nguồn OOP chạy trên DartPad thành công, in ra đúng thông báo chặn lỗi khi thử gán điểm `GPA = 5.0`.

---

### Bước 3. Khởi tạo Dự án Flutter & Phân biệt `Stateless` vs `Stateful` Widget

#### 1. Yêu cầu thực hiện
Mở Terminal tại thư mục `D:/CSE441_Flutter`, khởi tạo dự án thực hành số 02:
```powershell
flutter create cse441_lab02
cd cse441_lab02
code .
```

#### 2. Giảng giải kiến trúc: Hai anh em trong gia đình Widget

| Tiêu chí | `StatelessWidget` (Khối LEGO Tĩnh) | `StatefulWidget` (Khối LEGO Động) |
| :--- | :--- | :--- |
| **Bản chất** | Là cấu trúc **Bất biến (`Immutable`)**. Một khi đã vẽ lên màn hình, nó sẽ đứng im mãi mãi như một bức tranh tĩnh. | Là cấu trúc **Có thể thay đổi (`Mutable State`)**. Nó có khả năng lắng nghe hành động và vẽ lại chính mình (`Rebuild`). |
| **Thành phần cấu tạo** | Chỉ có 01 lớp duy nhất kế thừa `StatelessWidget` chứa phương thức `build()`. | Gồm **02 lớp gắn liền nhau**: Lớp Widget (bất biến) + Lớp `State` (nơi lưu trữ biến động và phương thức `build()`). |
| **Hàm kích hoạt vẽ lại** | KHÔNG CÓ. | Phương thức **`setState(() { ... })`**. |
| **Ví dụ ứng dụng thực tế** | Nhãn văn bản (`Text`), Biểu tượng (`Icon`), Thẻ tiêu đề, Dải màu nền không đổi. | Nút thả tim thay đổi màu sắc khi bấm (`Favorite Button`), Giỏ hàng tăng số lượng, Ô nhập văn bản (`TextField`). |

> [!NOTE]
> **Quy tắc Vàng khi chọn Widget:**  
> Luôn luôn bắt đầu bằng việc tạo **`StatelessWidget`** cho tất cả các thành phần giao diện! Chỉ khi nào bạn nhận thấy thành phần đó *thực sự cần thay đổi màu sắc, chữ viết hoặc số liệu* khi người dùng chạm vào (mà không muốn vẽ lại cả màn hình cha), lúc đó hãy nhấp chuột phải vào tên Widget trên VS Code và chọn **Convert to StatefulWidget**.

---

### Bước 4. Lắp ráp Cây Kiến trúc Widget - Màn hình Thẻ Sinh viên (`Campus Profile Card`)

#### 1. Yêu cầu thực hiện
Mở tệp `lib/main.dart` của dự án `cse441_lab02`, xóa toàn bộ mã cũ và gõ đoạn mã hoàn chỉnh dưới đây. Hãy chú ý cách các Widget được xếp lồng vào nhau (`Scaffold -> Column -> Card -> Row/ListTile`) như những viên gạch LEGO:

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';

void main() => runApp(const Lab02ProfileApp());

class Lab02ProfileApp extends StatelessWidget {
  const Lab02ProfileApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Student Profile',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.blueAccent),
        useMaterial3: true,
      ),
      home: const CampusProfileScreen(),
    );
  }
}

// Màn hình chính là StatefulWidget vì có chức năng "Thả tim" (Favorite) thay đổi trạng thái
class CampusProfileScreen extends StatefulWidget {
  const CampusProfileScreen({super.key});

  @override
  State<CampusProfileScreen> createState() => _CampusProfileScreenState();
}

class _CampusProfileScreenState extends State<CampusProfileScreen> {
  // Trạng thái động của màn hình (Dynamic State Variables)
  bool _isLiked = false;
  int _likeCount = 128;

  void _toggleLike() {
    // BẮT BUỘC: Mọi thay đổi biến muốn hiển thị lên màn hình phải được bọc trong setState()
    setState(() {
      if (_isLiked) {
        _isLiked = false;
        _likeCount--;
      } else {
        _isLiked = true;
        _likeCount++;
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    // SƠ ĐỒ CÂY WIDGET: Scaffold -> SafeArea -> SingleChildScrollView -> Column -> Card
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('THẺ ĐỊNH DANH SINH VIÊN TLU', style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // 1. THẺ AVATAR & THÔNG TIN CHÍNH (LEGO CARD BLOCK)
              Card(
                elevation: 4,
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
                child: Padding(
                  padding: const EdgeInsets.all(24),
                  child: Column(
                    children: [
                      // Khung Avatar có viền nổi bật
                      Container(
                        padding: const EdgeInsets.all(4),
                        decoration: BoxDecoration(
                          shape: BoxShape.circle,
                          border: Border.all(color: Colors.blueAccent, width: 3),
                        ),
                        child: const CircleAvatar(
                          radius: 54,
                          backgroundColor: Colors.blueAccent,
                          child: Icon(Icons.school_rounded, size: 64, color: Colors.white),
                        ),
                      ),
                      const SizedBox(height: 16),
                      
                      const Text(
                        'NGUYỄN VĂN A',
                        style: TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: Colors.black87),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        'Khoa Công nghệ Thông tin - TLU',
                        style: TextStyle(fontSize: 15, fontWeight: FontWeight.w600, color: Colors.grey.shade700),
                      ),
                      const SizedBox(height: 16),

                      // Dải huy hiệu trạng thái học tập
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
                        decoration: BoxDecoration(
                          color: Colors.green.shade50,
                          borderRadius: BorderRadius.circular(20),
                          border: Border.all(color: Colors.green.shade400),
                        ),
                        child: const Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Icon(Icons.verified_rounded, color: Colors.green, size: 18),
                            SizedBox(width: 6),
                            Text('Tình trạng: Đang học tập (Active)', style: TextStyle(color: Colors.green, fontWeight: FontWeight.bold, fontSize: 13)),
                          ],
                        ),
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 20),

              // 2. DANH SÁCH CHI TIẾT THÔNG TIN (WIDGET COMPOSITION)
              _buildInfoTile(Icons.badge_rounded, 'Mã sinh viên', '2251172 (Khóa K64)', Colors.blue),
              _buildInfoTile(Icons.class_rounded, 'Chuyên ngành', 'Kỹ thuật Phần mềm Mobile', Colors.orange),
              _buildInfoTile(Icons.email_rounded, 'Email trường', '2251172@tlu.edu.vn', Colors.teal),
              _buildInfoTile(Icons.phone_android_rounded, 'Số điện thoại', '0987.654.321', Colors.purple),
              const SizedBox(height: 24),

              // 3. KHUNG TƯƠNG TÁC ĐỘNG (INTERACTIVE STATEFUL BLOCK)
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(16),
                  border: Border.all(color: Colors.grey.shade300),
                ),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        const Text('Độ phổ biến Campus', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 15)),
                        Text('Đã có $_likeCount lượt thích hồ sơ này', style: TextStyle(color: Colors.grey.shade600, fontSize: 13)),
                      ],
                    ),
                    
                    // Nút bấm tương tác kích hoạt setState
                    InkWell(
                      onTap: _toggleLike,
                      borderRadius: BorderRadius.circular(30),
                      child: Container(
                        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                        decoration: BoxDecoration(
                          color: _isLiked ? Colors.red.shade50 : Colors.grey.shade100,
                          borderRadius: BorderRadius.circular(30),
                          border: Border.all(color: _isLiked ? Colors.red : Colors.grey.shade400),
                        ),
                        child: Row(
                          children: [
                            Icon(
                              _isLiked ? Icons.favorite_rounded : Icons.favorite_border_rounded,
                              color: _isLiked ? Colors.red : Colors.grey.shade700,
                            ),
                            const SizedBox(width: 8),
                            Text(
                              _isLiked ? 'Đã thích' : 'Thả tim',
                              style: TextStyle(fontWeight: FontWeight.bold, color: _isLiked ? Colors.red : Colors.grey.shade800),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  // Hàm helper tạo viên gạch thông tin dùng chung (Thẻ ListTile tối ưu mã nguồn)
  Widget _buildInfoTile(IconData icon, String title, String value, Color color) {
    return Card(
      margin: const EdgeInsets.only(bottom: 12),
      elevation: 1,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      child: ListTile(
        leading: Container(
          padding: const EdgeInsets.all(10),
          decoration: BoxDecoration(color: color.withOpacity(0.15), borderRadius: BorderRadius.circular(10)),
          child: Icon(icon, color: color),
        ),
        title: Text(title, style: TextStyle(fontSize: 13, color: Colors.grey.shade600)),
        subtitle: Text(value, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.black87)),
      ),
    );
  }
}
```

> **Checkpoint B & C:** Khởi chạy `flutter run`. Màn hình Thẻ định danh sinh viên hiện lên sắc nét. Bấm vào nút `[Thả tim]` -> Icon trái tim lập tức chuyển sang màu đỏ và số lượt thích nhảy lên `129` nhờ phép thuật của `setState()`!

---

### 🔬 PHÂN TÍCH VI KIẾN TRÚC & GIẢNG GIẢI CẶN KẼ BẢN CHẤT CÔNG NGHỆ (`LINE-BY-LINE PEDAGOGICAL & ENGINE ANATOMY`)

#### 1. Bóc tách Cơ chế An toàn Vùng nhớ: `Null Safety` (`The Null Safety Engine`)
- **Sự khác biệt bản chất giữa `String?` và `String`:**
  - Trước năm 2021 (Trước Dart 2.12), mọi biến đối tượng đều có thể chứa giá trị `null`. Điều này dẫn đến lỗi kinh điển `NullPointerException` làm sập hàng triệu ứng dụng trên toàn cầu.
  - Với **Sound Null Safety** hiện tại, trình biên dịch Dart chia bộ nhớ thành 2 thế giới tách biệt hoàn toàn: Thế giới tuyệt đối không null (`Non-nullable: String name`) và Thế giới chấp nhận null (`Nullable: String? phone`). Trình biên dịch sẽ **ngăn chặn ngay từ lúc gõ code (`Compile-time check`)** nếu bạn cố tình gọi hàm `.length` trên một biến `String?` mà chưa kiểm tra null (`if (phone != null)`).
- **Sự nguy hiểm chết người của toán tử `!` (`Bang Operator` / `Null Assertion`):**
  - Khi viết `phone!.length`, bạn đang ký một tờ giấy cam kết với máy ảo Dart: *"Tôi lấy danh dự lập trình viên đảm bảo lúc này `phone` chắc chắn không null! Hãy bỏ qua kiểm tra an toàn và chạy thẳng đi!"*. Nếu tại thời điểm chạy (`Runtime`), `phone` vô tình bằng `null`, ứng dụng sẽ **Crash văng ngay lập tức**.
  - *Giải pháp sư phạm chuẩn mực:* Khuyên sinh viên tuyệt đối hạn chế dùng `!`. Hãy thay thế bằng toán tử điều hướng an toàn `?.` (`phone?.length`) và toán tử gán mặc định `??` (`phone ?? 'Chưa có SĐT'`).

#### 2. Vòng lặp Sự kiện & Vùng nhớ Bất biến (`Event Loop & Memory Allocation`)
- **Cơ chế `async / await` bên trong Dart Event Loop:**
  - Dart là ngôn ngữ đơn luồng (`Single-threaded`). Khi ứng dụng phải tải dữ liệu từ mạng hoặc đọc file nặng, thay vì khóa nghẽn luồng chính (`Block Main UI Thread`) khiến màn hình bị đơ cứng, Dart đẩy tác vụ đó vào **Hàng đợi Sự kiện (`Event Queue`)**.
  - Từ khóa `await` không làm dừng toàn bộ chương trình! Nó chỉ tạm dừng thực thi của riêng hàm `async` hiện tại để **trả lại quyền điều khiển cho luồng chính tiếp tục vẽ giao diện 60fps**. Khi dữ liệu mạng tải xong, vòng lặp sự kiện (`Event Loop`) sẽ nhặt hàm đó lên và chạy tiếp từ dòng sau `await`.
- **Phân biệt cặn kẽ `final` vs `const`:**
  - `final`: Hằng số khởi tạo một lần tại **thời điểm chạy (`Runtime`)**. Dùng cho biến phụ thuộc vào kết quả tính toán hoặc API (VD: `final now = DateTime.now();`).
  - `const`: Hằng số bất biến tại **thời điểm biên dịch (`Compile-time`)**. Dùng cho các giá trị cố định vĩnh viễn (VD: `const pi = 3.14159;` hoặc `const Text('Hi')`). Dùng `const` giúp giảm tối đa công việc cho bộ thu dọn rác bộ nhớ (`Garbage Collector`).

---

## V. BÀI TẬP TỰ LUYỆN & MỞ RỘNG (`HOMEWORK & EXTRA CHALLENGES`)

### 1. Thử thách Cơ bản (Bắt buộc)
1. Hãy sửa toàn bộ thông tin trong hàm `_buildInfoTile(...)` thành thông tin thực tế của cá nhân bạn (Mã sinh viên thật, Khoa thật, Email Thủy Lợi thật).
2. Thêm một viên gạch `_buildInfoTile` thứ 5 hiển thị **"Điểm rèn luyện"** (Ví dụ: `92/100 - Xuất sắc`).

### 2. Thử thách Nâng cao (Khuyến khích)
Tách viên gạch `_buildInfoTile` ra khỏi hàm và biến nó thành một lớp riêng biệt kế thừa **`StatelessWidget`** có tên là `StudentInfoCard`. Sau đó, truyền các thuộc tính `icon`, `title`, `value`, `color` vào `constructor` của lớp đó. Đây là kỹ thuật chuẩn hóa mã nguồn chuyên nghiệp (`Clean Widget Extraction`) mà các kỹ sư Flutter thực thụ luôn áp dụng!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Ngôn ngữ Dart:** Trong lớp `CampusStudent`, việc chúng ta đặt dấu gạch dưới `_` ở trước tên biến (ví dụ `_studentId`) mang ý nghĩa kỹ thuật gì trong lập trình hướng đối tượng Dart? Làm thế nào để các lớp khác ở ngoài tệp có thể đọc được giá trị đó mà không thể tự ý sửa đổi?
2. **Kiến trúc Widget:** Hãy giải thích vòng đời hoạt động khi bạn bấm vào nút Thả tim trong `CampusProfileScreen`. Tại sao phương thức `setState(() { ... })` lại là "công tắc" bắt buộc phải có khi muốn giao diện cập nhật con số lượt thích?
3. **Tối ưu hóa giao diện:** Tại sao trong hàm `build()` của màn hình chính, chúng ta lại phải bọc cột `Column` bên trong widget `SingleChildScrollView`? Nếu bỏ `SingleChildScrollView` đi và xoay ngang điện thoại sang chế độ ngang (`Landscape`), hiện tượng gì sẽ xảy ra ở đáy màn hình?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành vào hệ thống e-learning theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab02.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab02/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_dartpad_oop.png`: Ảnh chụp màn hình DartPad chạy thành công Thí nghiệm 2 về Lớp `CampusStudent` và cơ chế kiểm tra `Setter` GPA.
- [ ] `02_profile_card_default.png`: Ảnh chụp màn hình ứng dụng Thẻ sinh viên lúc mới khởi động (chưa bấm thả tim).
- [ ] `03_profile_card_liked.png`: Ảnh chụp màn hình ứng dụng sau khi đã bấm nút **[Thả tim]** (trái tim sáng đỏ, số đếm tăng lên).
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`A RenderFlex overflowed by xxx pixels on the bottom` (Xuất hiện dải băng màu vàng đen cảnh báo dưới đáy màn hình)** | Cột `Column` chứa các thẻ `Card` có tổng chiều cao vượt quá kích thước dọc của màn hình điện thoại (đặc biệt khi chạy trên điện thoại màn hình nhỏ hoặc xoay ngang). | Bọc toàn bộ widget `Column` bên trong một widget `SingleChildScrollView(child: Column(...))` để cho phép người dùng cuộn ngón tay lên xuống khi nội dung dài. |
| **Bấm nút Thả tim rất mạnh nhưng biểu tượng không thay đổi màu và số lượng không tăng lên** | Trong hàm `_toggleLike()`, bạn đã cập nhật biến `_isLiked = true; _likeCount++;` nhưng **quên không bọc chúng bên trong khối lệnh `setState(() { ... })`**. | Kiểm tra và bọc ngay toàn bộ các dòng gán giá trị biến động vào trong `setState(() { _isLiked = !_isLiked; ... });`. |
| **`Error: Non-nullable instance field '_fullName' must be initialized.`** | Bạn khai báo một thuộc tính trong lớp Dart (ví dụ `String _fullName;`) nhưng không gán giá trị khởi tạo ngay lúc khai báo, đồng thời quên đưa nó vào hàm khởi tạo `Constructor`. | **Quy tắc Null Safety:** Nếu biến không có dấu `?`, bạn bắt buộc phải khởi tạo nó trong `Constructor` (sử dụng từ khóa `required` nếu là `Named Parameters`), hoặc gán giá trị mặc định ngay lúc khai báo (`String _fullName = 'Chưa đặt tên';`). |
| **`The method 'setState' isn't defined for the type 'CampusProfileScreen'`** | Bạn đang cố gắng gọi hàm `setState()` bên trong một lớp kế thừa từ `StatelessWidget` thay vì `StatefulWidget`. | Nhấp chuột phải vào tên lớp `StatelessWidget` trong VS Code -> Chọn **Refactor / Code Actions -> Convert to StatefulWidget**. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Ngôn ngữ Dart cốt lõi & Null Safety:** [https://dart.dev/null-safety](https://dart.dev/null-safety)
2. **Khái niệm Hướng đối tượng trong Dart (`Dart Classes & Objects`):** [https://dart.dev/language/classes](https://dart.dev/language/classes)
3. **Phân biệt chi tiết `Stateless` vs `Stateful` Widget:** [https://docs.flutter.dev/ui/interactive](https://docs.flutter.dev/ui/interactive)
4. **Hướng dẫn tối ưu hóa bố cục cơ bản (`Introduction to Layouts`):** [https://docs.flutter.dev/ui/layout](https://docs.flutter.dev/ui/layout)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 02)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 02**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Bổ sung thuộc tính _trainingScore (Điểm rèn luyện — kiểu int, thang 100) vào lớp CampusStudent. Viết getter trainingScore và setter kiểm tra tính hợp lệ (0 <= _trainingScore <= 100, nếu ngoài vùng này phải throw ArgumentError).
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Viết phương thức String evaluateHonorRoll() trả về danh hiệu tổng hợp giữa gpa và trainingScore: Nếu gpa >= 3.6 && trainingScore >= 90 ➔ "Sinh viên Xuất sắc toàn diện"; nếu gpa >= 3.2 && trainingScore >= 80 ➔ "Sinh viên Giỏi"; còn lại ➔ "Sinh viên Đạt chuẩn". Hiển thị danh hiệu này trực tiếp trên thẻ UI (Lab02ProfileApp).

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 02: HỆ THỐNG QUẢN LÝ VÀ TÍNH TOÁN HỌC PHÍ SINH VIÊN TLU ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Tự thiết kế cấu trúc lớp hướng đối tượng (`OOP Dart Modeling`) bao gồm: Lớp trừu tượng `Course` (`mã môn, tên môn, số tín chỉ`), 2 lớp dẫn xuất `TheoryCourse` (học phí 350,000 VNĐ/tín chỉ) và `PracticalCourse` (học phí 450,000 VNĐ/tín chỉ).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Xây dựng lớp `StudentTuitionAccount` quản lý danh sách môn đăng ký (`List<Course>`) và viết logic tính toán tổng học phí phải nộp (`calculateTotalTuition()`), cho phép áp dụng mức giảm giá ưu đãi (`Discount Policy`: giảm 10% nếu đăng ký sớm, giảm 50% cho sinh viên diện chính sách).
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Xây dựng giao diện ứng dụng hiển thị hóa đơn học phí chi tiết: Bảng danh sách các môn học sinh viên đã chọn, tổng số tín chỉ, tổng chi phí lý thuyết/thực hành, số tiền được giảm giá và số tiền thực nộp hiển thị rõ ràng với định dạng tiền tệ VNĐ (`NumberFormat`).

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 02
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 02: Lập trình Hướng đối tượng OOP trong Dart & Thẻ định danh sinh viên TLU - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
