# BÀI 13. QUẢN LÝ TRẠNG THÁI TẬP TRUNG VỚI PROVIDER (`GLOBAL STATE MANAGEMENT`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Course Registration Portal` - Cổng Đăng ký Học phần Đại học Thủy Lợi (`Global State Course Cart App`) áp dụng mô hình quản lý trạng thái tập trung **Provider & ChangeNotifier**. Cho phép sinh viên chọn đăng ký các học phần từ Danh sách Môn học (`Course Catalog Screen`), tự động cộng dồn số tín chỉ và tính học phí ngay lập tức trên Giỏ Học phần (`Course Cart Screen`) mà không cần truyền dữ liệu thủ công qua lại từng tầng Constructor (`Constructor Drilling`).

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "HỆ THỐNG LOA PHÁT THANH TOÀN TRƯỜNG VÀ NGƯỜI QUẢN LÝ KHO TỔNG"

> *"Khi bạn muốn thông báo một tin khẩn cấp cho cả 10.000 sinh viên, thay vì đi gõ cửa nói thầm vào tai từng người, hãy bật Hệ thống Loa Phát thanh Toàn trường lên!"*

Hãy tưởng tượng bạn đang viết ứng dụng Cổng Đăng ký Tín chỉ cho sinh viên Đại học Thủy Lợi. Ứng dụng của bạn có 3 màn hình nằm ở 3 nhánh khác nhau:
1. **Màn hình Danh sách môn học (`CourseCatalogScreen`):** Nơi sinh viên bấm nút **"Đăng ký"** môn *Phát triển Mobile (3 TC)*.
2. **Màn hình Giỏ học phần (`CourseCartScreen`):** Nơi hiển thị danh sách các môn đã chọn và tổng học phí cần nộp.
3. **Màn hình Hồ sơ sinh viên (`StudentProfileScreen`):** Nơi hiển thị huy hiệu số tín chỉ đã đăng ký trong học kỳ này.

Nếu bạn chỉ dùng `setState()` (Bài 06), mỗi widget là một "căn phòng kín". Khi sinh viên bấm nút **"Đăng ký"** ở Màn hình 1, làm cách nào để Màn hình 2 và Màn hình 3 biết được biến số tín chỉ vừa tăng lên để cập nhật?
Nếu dùng cách truyền thống là chuyền tay tham số qua từng tầng `Constructor` (`Screen 1 -> Main -> Screen 2 -> Screen 3` - gọi là hiện tượng *Prop Drilling / Constructor Drilling*), mã nguồn của bạn sẽ rối như một mớ tơ vò, cực kỳ khó bảo trì!

Đó là lúc bạn cần thuê một **"Người quản lý Kho tổng" (`ChangeNotifier`)** kết hợp với **"Hệ thống Loa Phát thanh" (`Provider`)**:

- **Người quản lý Kho tổng (`CourseCartProvider extends ChangeNotifier`):** Ông ta ngồi ở vị trí cao nhất trên đỉnh cây ứng dụng (`MultiProvider`). Bên trong kho của ông ta có danh sách các môn học đã chọn (`_registeredCourses`) và tổng số tín chỉ (`totalCredits`).
- **Phát thanh tin tức (`notifyListeners()`):** Bất cứ khi nào sinh viên ở Màn hình 1 bấm nút Đăng ký, Màn hình 1 chỉ cần gọi điện cho ông Quản lý kho: *"Bác ơi, thêm giúp cháu môn Mobile vào giỏ nhé!"* (`context.read<CourseCartProvider>().addCourse(course)`). Ngay lập tức, ông Quản lý kho cất môn học vào sổ rồi bấm nút bật hệ thống loa phát thanh: **`notifyListeners()!`**
- **Lắng nghe và tự động biến đổi (`context.watch / Consumer`):** Màn hình 2 (Giỏ học phần) và Màn hình 3 (Hồ sơ) đang đeo tai nghe phát thanh (`context.watch` hoặc `Consumer`). Ngay khi nghe thấy tiếng loa `notifyListeners()` vang lên, chúng tự động vẽ lại chính mình (`Re-build`) trong tích tắc với con số tín chỉ và học phí mới nhất! Không cần chuyền tay từng biến, không cần viết mã cồng kềnh — mọi thứ đồng bộ hoàn hảo!

Hôm nay, bạn sẽ làm chủ kiến trúc quản lý trạng thái hiện đại và mạnh mẽ bậc nhất trong thế giới Flutter!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Tư duy Quản lý Trạng thái Tập trung (`State Management Architecture`):** Hiểu rõ sự khác biệt giữa Trạng thái Cục bộ (`Local State - setState`) và Trạng thái Toàn cục (`Global App State - Provider`), nhận diện và loại bỏ hiện tượng `Constructor Drilling`.
- **Xây dựng Kho dữ liệu Động (`ChangeNotifier Mastery`):** Định nghĩa lớp `CourseCartProvider extends ChangeNotifier`, triển khai các phương thức nghiệp vụ (`addCourse`, `removeCourse`, `clearCart`) và kích hoạt `notifyListeners()`.
- **Phân phối Trạng thái (`MultiProvider Setup`):** Lắp ráp `MultiProvider` và `ChangeNotifierProvider` ở gốc cây ứng dụng (`main.dart`), bảo đảm mọi widget con đều có thể truy cập kho dữ liệu chung.
- **Tiêu thụ Trạng thái (`Watch vs Read vs Consumer`):** Phân biệt chính xác khi nào dùng `context.watch<T>()` (Lắng nghe để vẽ lại UI), `context.read<T>()` (Chỉ gọi lệnh xử lý, không vẽ lại), và widget `Consumer<T>`.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA KIẾN THỨC BẮT BUỘC TRƯỚC KHI LÀM LAB**  
> Hãy ghi nhớ tuyệt đối 3 quy tắc vàng dưới đây để không bị crash ứng dụng hoặc giật lag:

1. **Phân biệt `context.watch` vs `context.read`:**
   - **`context.watch<CourseCartProvider>()` (hoặc `Provider.of<...>(context, listen: true)`):** Dùng bên trong hàm `build()` khi widget của bạn **CẦN VẼ LẠI** mỗi khi dữ liệu thay đổi (ví dụ: hiển thị số tín chỉ, hiển thị danh sách giỏ hàng).
   - **`context.read<CourseCartProvider>()` (hoặc `Provider.of<...>(context, listen: false)`):** Dùng bên trong các sự kiện bấm nút (`onPressed: () { ... }`) hoặc `initState()` khi bạn **CHỈ MUỐN GỌI HÀM** (`addCourse`, `removeCourse`) mà không cần widget đó phải vẽ lại.
   > [!WARNING]
   > **Lỗi chí mạng:** Nếu bạn gọi `context.watch` bên trong hàm `onPressed` hoặc `initState`, Flutter sẽ lập tức ném ra ngoại lệ `Tried to listen to a value exposed with provider, from outside of the widget tree`!

2. **Quy tắc `Consumer`:** Khi một màn hình lớn chỉ có một góc nhỏ (như số đếm trên `AppBar`) cần cập nhật khi giỏ hàng thay đổi, hãy bọc riêng góc nhỏ đó bằng `Consumer<CourseCartProvider>(builder: (context, cart, child) => ...)` thay vì dùng `context.watch` cho cả màn hình lớn để tối ưu hiệu năng tối đa!
3. Khởi tạo sẵn project thực hành số 13 bằng lệnh: `flutter create cse441_lab13`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Quản lý Trạng thái:** `provider: ^6.1.2` (hoặc mới nhất).
- **Mô hình Dữ liệu (`Models`):** Lớp `AcademicSubject` mô tả học phần ĐH Thủy Lợi.
- **Quy định Học phí TLU 2026:** Giá mỗi tín chỉ (`Cost per Credit`) = `480.000 VNĐ`.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Kiến trúc Quản lý Trạng thái (`UI Wireframe & Provider Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 13](../assets/images/lab_13_ui.png)


Ứng dụng **TLU Course Registration & Tuition Cart (`cse441_lab13`)** giải quyết bài toán chia sẻ dữ liệu giỏ học phần giữa Màn hình Danh sách Môn học và Màn hình Giỏ đăng ký học phí mà không cần truyền qua Constructor (`Constructor Drilling`). Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
MÀN HÌNH 1: DANH SÁCH MÔN HỌC TLU           MÀN HÌNH 2: GIỎ HỌC PHẦN & HỌC PHÍ
+-----------------------------------+        +-----------------------------------+
| [=== APP BAR ===]                 |        | [<-] GIỎ HỌC PHẦN ĐÃ CHỌN         |
| [🎓] ĐĂNG KÝ HỌC PHẦN TLU    [🛒 2]|        +-----------------------------------+
+-----------------------------------+        | DANH SÁCH ĐÃ ĐĂNG KÝ (Consumer)   |
|                                   |        | +-------------------------------+ |
| DANH SÁCH CÁC HỌC PHẦN MỞ         |        | | CSE441 - Lập trình Mobile     | |
| +-------------------------------+ |        | | 3 tín chỉ | 1.440.000 VNĐ [🗑️]| |
| | CSE441 - Lập trình Mobile     | |        | +-------------------------------+ |
| | 3 tín chỉ | 1.440.000 VNĐ     | |        | +-------------------------------+ |
| | [ ĐÃ THÊM VÀO GIỎ ✔️ ]        | |        | | CSE480 - Trí tuệ nhân tạo (AI)| |
| +-------------------------------+ |  PUSH  | | 3 tín chỉ | 1.440.000 VNĐ [🗑️]| |
| +-------------------------------+ | =====> | +-------------------------------+ |
| | CSE480 - Trí tuệ nhân tạo (AI)| |        |                                   |
| | 3 tín chỉ | 1.440.000 VNĐ     | |        | TỔNG KẾT HỌC PHÍ HỌC KỲ II:       |
| | [ ➕ THÊM VÀO GIỎ ]           | |        | +-------------------------------+ |
| +-------------------------------+ |        | | Tổng số tín chỉ: 6 TC         | |
|                                   |        | | Tổng học phí: 2.880.000 VNĐ   | |
|                                   |        | +-------------------------------+ |
|                                   |        | [🔥 XÁC NHẬN NỘP HỌC PHÍ TLU]   |
+-----------------------------------+        +-----------------------------------+
```

#### 2. Sơ đồ Cây Kiến trúc Provider & Phát thanh Sự kiện (`Mermaid ChangeNotifier Flow`)
```mermaid
graph TD
    A[main.dart : MultiProvider root] --> B[ChangeNotifierProvider : CourseCartProvider]
    B --> C[MaterialApp]
    C --> D[Screen 1: CourseCatalogScreen]
    C --> E[Screen 2: TuitionCartScreen]

    subgraph Provider_Central [🔄 Trung tâm Quản lý Trạng thái Global]
        B1[CourseCartProvider extends ChangeNotifier]
        B1 -->|List<AcademicSubject>| _items
        B1 -->|Getter| totalCredits & totalTuition
    end

    D -->|1. Consumer hiển thị Badge| B1
    D -->|2. Nút Thêm bấm context.read.addSubject| B1
    
    E -->|3. Consumer hiển thị danh sách giỏ| B1
    E -->|4. Nút Xóa bấm context.read.removeSubject| B1

    B1 -->|5. Phát thanh notifyListeners()| D
    B1 -->|5. Phát thanh notifyListeners()| E

    style A fill:#006666,stroke:#333,stroke-width:2px,color:#fff
    style Provider_Central fill:#fff8e7,stroke:#ff9900,stroke-width:2px
    style D fill:#e6f2f2,stroke:#006666,stroke-width:1px
    style E fill:#e6f2f2,stroke:#006666,stroke-width:1px
```

---

### Bước 1. Cài đặt Package `provider`

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab13` trên VS Code.
2. Mở Terminal, tải thư viện quản lý trạng thái tiêu chuẩn được Google khuyến nghị:
```powershell
flutter pub add provider
```
3. Chạy `flutter pub get` để cập nhật liên kết thư viện.

---

### Bước 2. Mô hình hóa Học phần (`AcademicSubject Class`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/models/academic_subject.dart`. Định nghĩa cấu trúc học phần gồm: ID, Tên môn học, Mã học phần (`CSE441`), Số tín chỉ (`3`), Khoa viện (`CNTT`), và Danh sách 6 môn học mẫu của Đại học Thủy Lợi:

#### 2. Mã nguồn `AcademicSubject`
```dart
// Tệp: lib/models/academic_subject.dart
class AcademicSubject {
  final String id;
  final String code;
  final String title;
  final int credits;
  final String department;

  const AcademicSubject({
    required this.id,
    required this.code,
    required this.title,
    required this.credits,
    required this.department,
  });
}

// Danh sách học phần TLU mẫu
final List<AcademicSubject> tluSubjectCatalog = [
  const AcademicSubject(id: 'SUB_1', code: 'CSE441', title: 'Phát triển Ứng dụng Di động (Flutter)', credits: 3, department: 'Khoa Công nghệ Thông tin'),
  const AcademicSubject(id: 'SUB_2', code: 'CSE485', title: 'Công nghệ Web tiên tiến (NodeJS/React)', credits: 3, department: 'Khoa Công nghệ Thông tin'),
  const AcademicSubject(id: 'SUB_3', code: 'CSE381', title: 'Trí tuệ Nhân tạo & Học máy (AI/ML)', credits: 3, department: 'Khoa Công nghệ Thông tin'),
  const AcademicSubject(id: 'SUB_4', code: 'MATH201', title: 'Toán cao cấp A1 & Đại số tuyến tính', credits: 4, department: 'Khoa Khoa học Cơ bản'),
  const AcademicSubject(id: 'SUB_5', code: 'ENG302', title: 'Tiếng Anh chuyên ngành Công nghệ', credits: 2, department: 'Khoa Ngoại ngữ'),
  const AcademicSubject(id: 'SUB_6', code: 'CIV105', title: 'Cơ học Thủy khí & Quản lý Tài nguyên Nước', credits: 3, department: 'Khoa Kỹ thuật Tài nguyên Nước'),
];
```

---

### Bước 3. Xây dựng Người Quản lý Kho Tổng (`CourseCartProvider`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/providers/course_cart_provider.dart`. Lớp này kế thừa từ `ChangeNotifier`, lưu giữ danh sách các học phần sinh viên đã đăng ký, và tự động phát thanh `notifyListeners()` mỗi khi có sự kiện Thêm, Xóa hoặc Hủy giỏ học phần:

#### 2. Mã nguồn `CourseCartProvider`
```dart
// Tệp: lib/providers/course_cart_provider.dart
import 'package:flutter/material.dart';
import '../models/academic_subject.dart';

class CourseCartProvider extends ChangeNotifier {
  // Danh sách riêng tư chứa các môn học đã chọn
  final List<AcademicSubject> _registeredSubjects = [];

  // Hằng số học phí Đại học Thủy Lợi: 480.000 VNĐ / 1 Tín chỉ
  static const double costPerCredit = 480000.0;
  
  // Giới hạn số tín chỉ tối đa được phép đăng ký trong 1 học kỳ
  static const int maxAllowedCredits = 24;

  // Cổng truy cập chỉ đọc (Read-only Getter)
  List<AcademicSubject> get registeredSubjects => List.unmodifiable(_registeredSubjects);

  // Tổng số lượng môn học đã chọn
  int get itemCount => _registeredSubjects.length;

  // Tổng số tín chỉ tích lũy
  int get totalCredits {
    int sum = 0;
    for (final s in _registeredSubjects) {
      sum += s.credits;
    }
    return sum;
  }

  // Tổng học phí phải nộp (VNĐ)
  double get totalTuitionFee => totalCredits * costPerCredit;

  // Kiểm tra xem một môn học đã có trong giỏ hay chưa
  bool isRegistered(String subjectId) {
    return _registeredSubjects.any((s) => s.id == subjectId);
  }

  // 1. THÊM MÔN HỌC VÀO GIỎ TÍN CHỈ
  bool addSubject(AcademicSubject subject) {
    if (isRegistered(subject.id)) return false; // Đã chọn rồi thì thôi
    
    if (totalCredits + subject.credits > maxAllowedCredits) {
      return false; // Vượt quá giới hạn 24 tín chỉ
    }

    _registeredSubjects.add(subject);
    
    // BẮT BUỘC: Phát thanh cho toàn bộ ứng dụng biết để vẽ lại UI
    notifyListeners();
    return true;
  }

  // 2. XÓA MÔN HỌC KHỎI GIỎ TÍN CHỈ
  void removeSubject(String subjectId) {
    _registeredSubjects.removeWhere((s) => s.id == subjectId);
    notifyListeners();
  }

  // 3. XÓA SẠCH GIỎ HỌC PHẦN (RESET)
  void clearCart() {
    _registeredSubjects.clear();
    notifyListeners();
  }
}
```

---

### Bước 4. Xây dựng Danh sách Môn học (`CourseCatalogScreen` với `Consumer`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/course_catalog_screen.dart`. Màn hình này hiển thị danh sách học phần TLU, sử dụng `Consumer<CourseCartProvider>` ở huy hiệu giỏ hàng trên `AppBar` để tự động đếm số môn, và dùng `context.watch / read` ở từng thẻ học phần để đổi trạng thái nút **[Đăng ký] <-> [Đã chọn]**:

#### 2. Mã nguồn `CourseCatalogScreen`
```dart
// Tệp: lib/ui/course_catalog_screen.dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../models/academic_subject.dart';
import '../providers/course_cart_provider.dart';
import 'course_cart_screen.dart';

class CourseCatalogScreen extends StatelessWidget {
  const CourseCatalogScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('ĐĂNG KÝ HỌC PHẦN TLU 2026', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
        actions: [
          // CONSUMER: CHỈ VẼ LẠI ĐÚNG CHIẾC HUY HIỆU NÀY KHI SỐ LƯỢNG THAY ĐỔI
          Consumer<CourseCartProvider>(
            builder: (context, cartProvider, child) {
              return Stack(
                alignment: Alignment.center,
                children: [
                  IconButton(
                    icon: const Icon(Icons.shopping_cart_rounded, size: 28, color: Colors.teal),
                    tooltip: 'Xem giỏ học phần đã chọn',
                    onPressed: () {
                      Navigator.push(
                        context,
                        MaterialPageRoute(builder: (context) => const CourseCartScreen()),
                      );
                    },
                  ),
                  if (cartProvider.itemCount > 0)
                    Positioned(
                      top: 8,
                      right: 8,
                      child: Container(
                        padding: const EdgeInsets.all(5),
                        decoration: const BoxDecoration(color: Colors.red, shape: BoxShape.circle),
                        child: Text(
                          '${cartProvider.itemCount}',
                          style: const TextStyle(color: Colors.white, fontSize: 11, fontWeight: FontWeight.w900),
                        ),
                      ),
                    ),
                ],
              );
            },
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: Column(
        children: [
          // Dải tổng quan nhanh số tín chỉ hiện tại
          Consumer<CourseCartProvider>(
            builder: (context, cart, child) => Container(
              padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 12),
              color: Colors.teal.shade800,
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Row(
                    children: [
                      const Icon(Icons.school_rounded, color: Colors.amber, size: 22),
                      const SizedBox(width: 8),
                      Text('Tín chỉ đã đăng ký: ${cart.totalCredits} / 24 TC', style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 14)),
                    ],
                  ),
                  Text(
                    '${(cart.totalTuitionFee / 1000000).toStringAsFixed(2)} Tr VNĐ',
                    style: const TextStyle(color: Colors.amber, fontWeight: FontWeight.w900, fontSize: 15),
                  ),
                ],
              ),
            ),
          ),

          // Danh sách học phần
          Expanded(
            child: ListView.builder(
              padding: const EdgeInsets.all(16),
              itemCount: tluSubjectCatalog.length,
              itemBuilder: (context, index) {
                final subject = tluSubjectCatalog[index];
                
                // WATCH: Lắng nghe trạng thái của môn này xem đã có trong giỏ chưa
                final isSelected = context.watch<CourseCartProvider>().isRegistered(subject.id);

                return Card(
                  elevation: isSelected ? 1 : 4,
                  color: isSelected ? Colors.teal.shade50 : Colors.white,
                  margin: const EdgeInsets.only(bottom: 14),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(16),
                    side: BorderSide(color: isSelected ? Colors.teal : Colors.transparent, width: 2),
                  ),
                  child: Padding(
                    padding: const EdgeInsets.all(16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceBetween,
                          children: [
                            Container(
                              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                              decoration: BoxDecoration(color: Colors.blue.shade50, borderRadius: BorderRadius.circular(20)),
                              child: Text(subject.code, style: TextStyle(color: Colors.blue.shade800, fontWeight: FontWeight.bold, fontSize: 12)),
                            ),
                            Text('${subject.credits} Tín chỉ', style: const TextStyle(fontWeight: FontWeight.w900, color: Colors.teal, fontSize: 14)),
                          ],
                        ),
                        const SizedBox(height: 10),
                        Text(subject.title, style: const TextStyle(fontWeight: FontWeight.w900, fontSize: 16, color: Colors.black87)),
                        const SizedBox(height: 4),
                        Text(subject.department, style: TextStyle(fontSize: 13, color: Colors.grey.shade600)),
                        const Divider(height: 24),

                        // Nút bấm Thêm / Xóa khỏi giỏ
                        Row(
                          mainAxisAlignment: MainAxisAlignment.end,
                          children: [
                            ElevatedButton.icon(
                              onPressed: () {
                                // READ: Gọi lệnh xử lý nghiệp vụ, không vẽ lại trong hàm onPressed
                                final provider = context.read<CourseCartProvider>();
                                if (isSelected) {
                                  provider.removeSubject(subject.id);
                                  ScaffoldMessenger.of(context).showSnackBar(
                                    SnackBar(content: Text('Đã hủy môn: ${subject.code}'), duration: const Duration(seconds: 1)),
                                  );
                                } else {
                                  final success = provider.addSubject(subject);
                                  if (!success) {
                                    ScaffoldMessenger.of(context).showSnackBar(
                                      const SnackBar(content: Text(' [!] Bạn đã vượt quá giới hạn 24 tín chỉ tối đa!'), backgroundColor: Colors.red),
                                    );
                                  } else {
                                    ScaffoldMessenger.of(context).showSnackBar(
                                      SnackBar(content: Text('🎉 Đã thêm ${subject.code} vào giỏ học phần!'), backgroundColor: Colors.teal, duration: const Duration(seconds: 1)),
                                    );
                                  }
                                }
                              },
                              icon: Icon(isSelected ? Icons.check_circle_rounded : Icons.add_circle_outline_rounded, size: 20),
                              label: Text(isSelected ? 'ĐÃ CHỌN (BẤM ĐỂ HỦY)' : 'ĐĂNG KÝ HỌC PHẦN', style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 13)),
                              style: ElevatedButton.styleFrom(
                                backgroundColor: isSelected ? Colors.green.shade700 : Colors.teal,
                                foregroundColor: Colors.white,
                                elevation: isSelected ? 0 : 3,
                                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                              ),
                            ),
                          ],
                        ),
                      ],
                    ),
                  ),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
```

---

### Bước 5. Xây dựng Giỏ Học phần (`CourseCartScreen` với `Watch / Read`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/course_cart_screen.dart`. Màn hình này hiển thị danh sách các học phần đã đăng ký, cho phép vuốt xóa từng môn, và có một nút **"XÁC NHẬN NỘP HỌC PHÍ"** mở hộp thoại tổng kết chính thức:

#### 2. Mã nguồn `CourseCartScreen`
```dart
// Tệp: lib/ui/course_cart_screen.dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/course_cart_provider.dart';

class CourseCartScreen extends StatelessWidget {
  const CourseCartScreen({super.key});

  @override
  Widget build(BuildContext context) {
    // WATCH: Đăng ký lắng nghe toàn bộ thay đổi từ CourseCartProvider
    final cart = context.watch<CourseCartProvider>();

    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('GIẢ BẤM ĐĂNG KÝ HỌC PHẦN', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
        actions: [
          if (cart.itemCount > 0)
            IconButton(
              icon: const Icon(Icons.delete_sweep_rounded, color: Colors.red),
              tooltip: 'Xóa sạch giỏ học phần',
              onPressed: () {
                // READ: Gọi lệnh xóa sạch giỏ
                context.read<CourseCartProvider>().clearCart();
              },
            ),
        ],
      ),
      body: cart.itemCount == 0
          ? Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Icon(Icons.remove_shopping_cart_rounded, size: 72, color: Colors.grey.shade400),
                  const SizedBox(height: 16),
                  const Text('Giỏ học phần của bạn đang trống!', style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.black87)),
                  const SizedBox(height: 8),
                  Text('Hãy quay lại danh sách môn học để chọn môn đăng ký.', style: TextStyle(color: Colors.grey.shade600, fontSize: 14)),
                ],
              ),
            )
          : Column(
              children: [
                // 1. THẺ THỐNG KÊ HỌC PHÍ TỔNG CỘNG
                Container(
                  padding: const EdgeInsets.all(20),
                  decoration: BoxDecoration(
                    gradient: LinearGradient(colors: [Colors.teal.shade800, Colors.blue.shade900]),
                    borderRadius: const BorderRadius.vertical(bottom: Radius.circular(24)),
                    boxShadow: const [BoxShadow(color: Colors.black26, blurRadius: 10, offset: Offset(0, 4))],
                  ),
                  child: Column(
                    children: [
                      const Text('TỔNG HỌC PHÍ HỌC KỲ II (2026/2027)', style: TextStyle(color: Colors.white70, fontSize: 12, fontWeight: FontWeight.bold)),
                      const SizedBox(height: 8),
                      Text(
                        '${(cart.totalTuitionFee).toStringAsFixed(0).replaceAllMapped(RegExp(r'(\d{1,3})(?=(\d{3})+(?!\d))'), (Match m) => '${m[1]}.')} VNĐ',
                        style: const TextStyle(color: Colors.amber, fontSize: 32, fontWeight: FontWeight.w900),
                      ),
                      const SizedBox(height: 12),
                      Row(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 4),
                            decoration: BoxDecoration(color: Colors.white24, borderRadius: BorderRadius.circular(20)),
                            child: Text('Đã chọn: ${cart.itemCount} học phần', style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 12)),
                          ),
                          const SizedBox(width: 12),
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 4),
                            decoration: BoxDecoration(color: Colors.amber.shade700, borderRadius: BorderRadius.circular(20)),
                            child: Text('Tổng: ${cart.totalCredits} / 24 Tín chỉ', style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold, fontSize: 12)),
                          ),
                        ],
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 12),

                // 2. DANH SÁCH CÁC MÔN ĐÃ CHỌN
                Expanded(
                  child: ListView.builder(
                    padding: const EdgeInsets.all(16),
                    itemCount: cart.registeredSubjects.length,
                    itemBuilder: (context, index) {
                      final subject = cart.registeredSubjects[index];
                      return Card(
                        elevation: 2,
                        margin: const EdgeInsets.only(bottom: 12),
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                        child: ListTile(
                          contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                          leading: CircleAvatar(
                            backgroundColor: Colors.teal.shade100,
                            foregroundColor: Colors.teal.shade900,
                            child: Text('${subject.credits}TC', style: const TextStyle(fontWeight: FontWeight.w900, fontSize: 12)),
                          ),
                          title: Text(subject.title, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15)),
                          subtitle: Text('${subject.code} - ${subject.department}', style: TextStyle(fontSize: 12, color: Colors.grey.shade600)),
                          trailing: IconButton(
                            icon: const Icon(Icons.remove_circle_rounded, color: Colors.red),
                            tooltip: 'Xóa môn này',
                            onPressed: () {
                              // READ: Gọi lệnh xóa học phần
                              context.read<CourseCartProvider>().removeSubject(subject.id);
                            },
                          ),
                        ),
                      );
                    },
                  ),
                ),

                // 3. NÚT XÁC NHẬN NỘP HỌC PHÍ
                Container(
                  padding: const EdgeInsets.all(16),
                  color: Colors.white,
                  child: SizedBox(
                    width: double.infinity,
                    child: ElevatedButton.icon(
                      onPressed: () {
                        showDialog(
                          context: context,
                          builder: (ctx) => AlertDialog(
                            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
                            title: const Row(
                              children: [
                                Icon(Icons.check_circle_rounded, color: Colors.green, size: 28),
                                SizedBox(width: 10),
                                Text('ĐĂNG KÝ THÀNH CÔNG!', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 16)),
                              ],
                            ),
                            content: Text(
                              'Hồ sơ đăng ký của bạn gồm ${cart.itemCount} học phần (${cart.totalCredits} tín chỉ) đã được gửi đến Phòng Đào tạo.\n\nVui lòng hoàn thành nộp học phí ${(cart.totalTuitionFee / 1000000).toStringAsFixed(2)} triệu VNĐ qua cổng thanh toán nhà trường trước ngày 30/11/2026.',
                              style: const TextStyle(height: 1.5, fontSize: 14),
                            ),
                            actions: [
                              ElevatedButton(
                                onPressed: () {
                                  Navigator.pop(ctx);
                                  context.read<CourseCartProvider>().clearCart();
                                  Navigator.pop(context); // Quay về danh sách chính
                                },
                                style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
                                child: const Text('Hoàn tất & Làm mới'),
                              ),
                            ],
                          ),
                        );
                      },
                      icon: const Icon(Icons.payment_rounded),
                      label: const Text('XÁC NHẬN ĐĂNG KÝ & THANH TOÁN', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 15)),
                      style: ElevatedButton.styleFrom(
                        padding: const EdgeInsets.symmetric(vertical: 18),
                        backgroundColor: Colors.teal,
                        foregroundColor: Colors.white,
                        elevation: 6,
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
                      ),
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

### Bước 6. Cấu hình `MultiProvider` ở Điểm khởi chạy (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'providers/course_cart_provider.dart';
import 'ui/course_catalog_screen.dart';

void main() {
  runApp(
    // MULTIPROVIDER NẰM TRÊN ĐỈNH CÂY ỨNG DỤNG ĐỂ PHÁT THANH CHO TOÀN BỘ CÁC MÀN HÌNH CON
    MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (context) => CourseCartProvider()),
      ],
      child: const Lab13ProviderApp(),
    ),
  );
}

class Lab13ProviderApp extends StatelessWidget {
  const Lab13ProviderApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU Course Cart Provider',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const CourseCatalogScreen(),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Bấm nút **[ĐĂNG KÝ HỌC PHẦN]** môn *Flutter (3TC)* và *Toán cao cấp A1 (4TC)*.  
> -> Ngay lập tức trên đỉnh màn hình `AppBar`, chiếc huy hiệu màu đỏ nhảy lên số `2`, và dải tổng quan bên dưới nhảy lên `7 / 24 TC` cùng học phí `3.36 Tr VNĐ`!  
> Bấm icon giỏ hàng mở sang màn hình `CourseCartScreen`. Bấm icon thùng rác màu đỏ để xóa môn Toán A1 -> Số tín chỉ tự động đếm ngược còn `3 TC`. Bấm quay lại màn hình trước -> Danh sách môn học cũ cũng tự động chuyển nút Toán A1 về trạng thái chưa chọn một cách thần kỳ!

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
Thêm một Provider thứ hai mang tên `ThemeProvider extends ChangeNotifier` quản lý chế độ Dark Mode (`bool isDarkMode`). Thêm `ChangeNotifierProvider(create: (_) => ThemeProvider())` vào bên trong `MultiProvider` ở `main.dart`, và tạo công tắc đổi giao diện sáng/tối ngay trên `AppBar` của `CourseCatalogScreen`!

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu cơ chế **`Selector<CourseCartProvider, int>`**. Nếu một widget con chỉ quan tâm đến đúng con số tổng tín chỉ `totalCredits` chứ không quan tâm đến danh sách môn học hay học phí, hãy dùng `Selector` thay cho `Consumer` để ngăn widget đó không bị vẽ lại thừa thãi (`Re-build`) khi danh sách thay đổi mà tổng tín chỉ giữ nguyên!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm Prop Drilling:** Hãy giải thích hiện tượng `Constructor Drilling` (hay `Prop Drilling`). Tại sao khi ứng dụng có trên 10 màn hình lồng nhau sâu sắc, việc dùng `Provider` lại giúp giảm thiểu 80% số dòng code thừa so với việc truyền dữ liệu qua constructor?
2. **Quy tắc `watch` vs `read`:** Nếu bạn vô tình viết dòng lệnh `context.watch<CourseCartProvider>().addSubject(subject);` vào bên trong thuộc tính `onPressed: () { ... }` của một nút `ElevatedButton`, thông báo lỗi chính xác nào sẽ xuất hiện trên Terminal và tại sao?
3. **Cơ chế `notifyListeners()`:** Bên trong lớp `CourseCartProvider`, điều gì sẽ xảy ra với màn hình `CourseCartScreen` nếu sau khi bạn gọi lệnh `_registeredSubjects.add(subject);` mà bạn **quên không gọi lệnh `notifyListeners();`** ở dòng cuối cùng?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab13.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab13/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_catalog_selected_badges.png`: Ảnh chụp màn hình Danh sách môn học khi đã chọn ít nhất 03 học phần, hiển thị rõ huy hiệu số `3` trên `AppBar` và học phí tổng trên dải màu xanh.
- [ ] `02_cart_screen_tuition.png`: Ảnh chụp màn hình Giỏ học phần hiển thị chi tiết các môn đã chọn và tổng học phí chuẩn xác (`VNĐ`).
- [ ] `03_state_sync_demo.mp4`: Video ngắn (10 giây) chứng minh khi xóa một môn trong Giỏ học phần rồi bấm quay trở lại màn hình Danh sách, nút của môn đó tự động chuyển về trạng thái **[ĐĂNG KÝ HỌC PHẦN]** đồng bộ tức thì!
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`ProviderNotFoundException (Error: Could not find the correct Provider<CourseCartProvider> above this CourseCatalogScreen Widget...)`** | Bạn đang gọi `context.watch<CourseCartProvider>()` nhưng widget đó lại **nằm cao hơn hoặc nằm ngoài nhánh của `ChangeNotifierProvider`** trong cây giao diện `main.dart`. | Luôn đảm bảo `MultiProvider / ChangeNotifierProvider` được bọc ở điểm cao nhất (ngay trên `MaterialApp` trong `main.dart`). |
| **`Tried to listen to a value exposed with provider, from outside of the widget tree`** | Bạn sử dụng `context.watch<T>()` bên trong hàm `onPressed: () { ... }`, `initState()` hoặc hàm xử lý sự kiện bất đồng bộ `async/await`. | **Nhớ quy tắc thép:** Trong `onPressed`, luôn dùng `context.read<T>()`! Chỉ dùng `context.watch<T>()` trực tiếp bên trong hàm `build()`. |
| **Thêm hoặc Xóa môn học trong `CourseCartProvider` xong, nhưng giao diện đứng im không cập nhật** | Trong phương thức `addSubject` hoặc `removeSubject`, bạn đã thao tác trên danh sách `_registeredSubjects` nhưng **quên không gọi `notifyListeners();`** ở dòng cuối cùng. | Kiểm tra lại toàn bộ các phương thức thay đổi dữ liệu trong Provider đảm bảo luôn kết thúc bằng lời gọi `notifyListeners();`. |
| **Lỗi `setState() or markNeedsBuild() called during build.` khi vừa mở màn hình lên** | Bạn vô tình gọi một phương thức thay đổi state (`provider.addSubject()`) ngay bên trong quá trình `build()` của một widget con. | Chuyển lời gọi hàm nghiệp vụ vào sự kiện bấm nút (`onTap/onPressed`) hoặc dùng `WidgetsBinding.instance.addPostFrameCallback((_) { ... });` trong `initState`. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Tài liệu chính thức của package `provider`:** [https://pub.dev/packages/provider](https://pub.dev/packages/provider)
2. **Hướng dẫn quản lý trạng thái của Flutter (`State Management Overview`):** [https://docs.flutter.dev/data-and-backend/state-mgmt/simple](https://docs.flutter.dev/data-and-backend/state-mgmt/simple)
3. **Làm chủ `ChangeNotifier` và nguyên lý Reactive Programming:** [https://api.flutter.dev/flutter/foundation/ChangeNotifier-class.html](https://api.flutter.dev/flutter/foundation/ChangeNotifier-class.html)
4. **Phân biệt `context.watch`, `context.read` và `Consumer` (`Best Practices`):** [https://docs.flutter.dev/data-and-backend/state-mgmt/options](https://docs.flutter.dev/data-and-backend/state-mgmt/options)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 13)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 13**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm chức năng "Bộ lọc môn học theo Khoa (Filter by Department)" trên màn hình CourseCatalogScreen sử dụng Consumer<CourseCartProvider>. Khi chọn khoa (ví dụ: Khoa CNTT, Khoa Kinh tế, Khoa Kỹ thuật tài nguyên nước), danh sách học phần hiển thị chỉ còn các môn thuộc khoa đó.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Viết logic kiểm tra "Trùng lịch học hoặc Vượt ngưỡng tín chỉ tối đa (Credits Limit Validation)" trong CourseCartProvider.addSubject(): Nếu tổng số tín chỉ sau khi thêm vượt quá 24 tín chỉ (hoặc môn học bị trùng mã), từ chối thêm vào giỏ hàng, giữ nguyên state và kích hoạt notifyListeners() để UI hiển thị SnackBar cảnh báo lỗi màu đỏ.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 13: ỨNG DỤNG ĐẶT MÓN NHÀ ĂN & THANH TOÁN VÍ SINH VIÊN ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Áp dụng mô hình `Provider` (`ChangeNotifierProvider`, `MultiProvider`) để quản lý trạng thái toàn cục cho ứng dụng đặt thức ăn nhanh và thanh toán tại nhà ăn sinh viên Campus.
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Xây dựng 2 Provider độc lập có tương tác với nhau: `CartProvider` (Quản lý giỏ hàng gồm danh sách món, số lượng từng món, tính tổng tiền đơn hàng, thêm/bớt món) và `WalletProvider` (Quản lý số dư ví tiền điện tử giả lập `TLU Pay`, hỗ trợ nạp tiền ảo vào ví).
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Thiết lập logic thanh toán đơn hàng chặt chẽ (`Checkout Flow`): Khi sinh viên bấm nút `Thanh toán ngay`, hệ thống kiểm tra nếu `balance < totalAmount` thì hiển thị `SnackBar` báo lỗi không đủ số dư yêu cầu nạp thêm tiền; nếu `balance >= totalAmount`, tiến hành khấu trừ số dư ví, chuyển đơn vào `Lịch sử đặt món` và xóa sạch giỏ hàng với `notifyListeners()`!

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 13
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 13: Đăng ký học phần TLU 2026 — Quản lý trạng thái toàn cục với - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
