# BÀI 09. CƠ SỞ DỮ LIỆU CỤC BỘ SQLITE & CẤU TRÚC REPOSITORY (`SQFLITE & REPOSITORY PATTERN`)

**Thời lượng:** 180 phút  
**Sản phẩm đạt được:** `Campus Academic Tracker` - Sổ tay Quản lý Môn học & Điểm số Sinh viên TLU (`Offline Academic Grades Database App`) tích hợp cơ sở dữ liệu quan hệ `SQLite` lưu trữ cục bộ trên điện thoại, áp dụng thiết kế **Mẫu Kiến trúc Kho chứa (`Repository Pattern`)** để tách biệt tầng giao diện khỏi tầng truy vấn SQL (`CRUD Operations`), bảo đảm dữ liệu môn học luôn an toàn 100% ngay cả khi mất điện hay không có mạng Wifi.

---

## 📖 CÂU CHUYỆN DẪN NHẬP: "CUỐN SỔ CÁI DÀY CỘP CỦA BÁC KẾ TOÁN TRƯỜNG"

> *"Khi bạn có vài mẩu giấy ghi chú, hãy cất chúng vào chiếc tủ khóa SharedPreferences. Nhưng khi bạn phải quản lý điểm số, tín chỉ và lịch sử của hàng chục môn học qua 8 học kỳ... bạn cần một Cuốn Sổ Cái Kế Toán thực thụ!"*

Hãy tưởng tượng bạn đang muốn viết một ứng dụng giúp sinh viên Đại học Thủy Lợi tự tính điểm trung bình học kỳ (`GPA`) và ghi nhớ những môn học cần thi lại. Mỗi môn học có: *Tên môn, Mã môn (`CSE441`), Số tín chỉ (`3`), Điểm số (`3.8`), và Trạng thái hoàn thành (`Passed/Failed`).*

Nếu bạn dùng `SharedPreferences` (Bài 07), bạn sẽ phải chuyển đổi toàn bộ danh sách môn học đó thành một chuỗi văn bản khổng lồ rồi nhét vào một ngăn tủ. Mỗi khi muốn tìm xem môn nào có điểm dưới 2.0 để đăng ký học lại, bạn phải lấy cả chuỗi khổng lồ đó ra, đọc hết từ đầu đến cuối (`Linear Search`) — vừa chậm vừa dễ sai sót!

Đó là lúc bạn cần đến **`SQLite` (`sqflite`)** — cỗ máy cơ sở dữ liệu quan hệ (`Relational Database`) nhỏ gọn được tích hợp sẵn bên trong hệ điều hành Android và iOS. `SQLite` giống như cuốn sổ cái được kẻ bảng (`Tables`), chia cột (`Columns`) và đánh số dòng (`Rows`) cực kỳ khoa học. Bạn có thể ra lệnh cho nó bằng những câu thần chú `SQL` đầy uy lực:
- *"Hãy liệt kê cho tôi tất cả các môn học thuộc khoa CNTT có điểm lớn hơn 3.5 và sắp xếp theo số tín chỉ giảm dần!"* (`SELECT * FROM courses WHERE score >= 3.5 ORDER BY credits DESC`). Cỗ máy sẽ trả về đúng 5 môn học chỉ trong `1 mili-giây`!

Nhưng làm thế nào để giao diện ứng dụng (`UI`) không bị rối rắm bởi những câu lệnh SQL dài dòng? Bạn thuê một **"Người thủ kho chuyên nghiệp" (`Repository Pattern`)**. Giao diện chỉ cần bảo người thủ kho: *"Bác ơi, thêm giúp cháu môn Flutter vào sổ nhé!"* (`repository.insertCourse(course)`). Người thủ kho sẽ tự mang môn học đó xuống hầm CSDL, tự viết câu lệnh SQL và cất gọn gàng vào đúng ngăn kệ. Giao diện sạch sẽ, dữ liệu an toàn, và cấu trúc ứng dụng đạt chuẩn doanh nghiệp!

---

## I. MỤC TIÊU HỌC PHẦN & BÀI THỰC HÀNH
Sau khi hoàn thành bài thực hành này, bạn sẽ làm chủ các năng lực:
- **Làm chủ Cơ sở dữ liệu SQLite (`Database Helper Mastery`):** Cài đặt `sqflite` và `path`, xây dựng lớp quản lý kết nối (`Singleton DatabaseHelper`) thực hiện các lệnh khởi tạo bảng (`CREATE TABLE`) và nâng cấp phiên bản (`onUpgrade`).
- **Triển khai Mẫu Kho chứa (`Repository Pattern Architecture`):** Đóng gói toàn bộ các thao tác `CRUD` (*Create - Read - Update - Delete*) bên trong một lớp Repository độc lập, giúp tách biệt logic truy vấn khỏi các màn hình `Widget`.
- **Thực thi các lệnh SQL cốt lõi (`Core SQL Operations`):** Viết mã Dart thực hiện trơn tru 4 thao tác: `db.insert(...)`, `db.query(...)` (kèm điều kiện `WHERE`), `db.update(...)`, và `db.delete(...)`.
- **Hiển thị Dữ liệu Động & Tự tính GPA (`Dynamic Academic UI`):** Lắp ráp giao diện quản lý môn học, hiển thị tổng số tín chỉ tích lũy và tính toán điểm trung bình học kỳ tự động ngay khi có thay đổi trong CSDL.

---

## II. CHUẨN BỊ TRƯỚC BUỔI THỰC HÀNH

> [!IMPORTANT]
> **KIỂM TRA HIỂU BIẾT VỀ SQL TRƯỚC KHI LÀM LAB**  
> Hãy ôn tập nhanh 4 câu lệnh SQL tiêu chuẩn để không bị bỡ ngỡ khi viết mã Dart:

1. **Tạo bảng dữ liệu môn học:**  
   `CREATE TABLE academic_courses (id INTEGER PRIMARY KEY AUTOINCREMENT, code TEXT, title TEXT, credits INTEGER, score REAL, is_passed INTEGER)`
   *(Lưu ý: Trong SQLite không có kiểu dữ liệu `boolean` riêng, ta sử dụng `INTEGER` với giá trị `1 = true (Đạt)` và `0 = false (Trượt)`).*
2. **Quy tắc `Singleton Pattern` cho `DatabaseHelper`:** Một ứng dụng di động **chỉ được phép có duy nhất 01 kết nối (`Instance`)** tới tệp cơ sở dữ liệu `courses.db` trong suốt chu trình sống. Nếu mở 2 kết nối cùng lúc, dữ liệu sẽ bị khóa (`Database Locked Exception`) và gây crash ứng dụng!
3. Khởi tạo sẵn project thực hành số 09 bằng lệnh: `flutter create cse441_lab09`.

---

## III. CÔNG CỤ & THƯ VIỆN ĐỒ CHÌNH (`TOOLCHAIN`)
- **Runtime & Khung làm việc:** Flutter SDK (`v3.19+`), Dart SDK (`v3.3+`).
- **Package Cơ sở dữ liệu:** `sqflite: ^2.3.2` và `path: ^1.9.0` (dùng để định vị chính xác đường dẫn tệp `.db` trên hệ điều hành Android/iOS).
- **Mô hình Dữ liệu (`Models`):** Lớp `CourseModel` với 2 hàm ánh xạ `toMap()` và `fromMap()`.
- **Thiết bị chạy thử:** Android Emulator hoặc điện thoại thật.

---

## IV. NỘI DUNG THỰC HIỆN TỪNG BƯỚC (`STEP-BY-STEP`)

### 🎨 Sơ đồ Trực quan Giao diện & Kiến trúc Repository (`UI Wireframe & SQLite Architecture`)

#### 0. Hình ảnh Giao diện Thực tế Ứng dụng (`Real App Screenshot`)
![Giao diện thực tế ứng dụng Lab 09](../assets/images/lab_09_ui.png)


Ứng dụng **TLU Academic Course Tracker (`cse441_lab09`)** áp dụng triệt để mô hình **Repository Pattern** tách biệt hoàn toàn tầng Giao diện (`UI Screen`) khỏi tầng Cơ sở dữ liệu quan hệ (`SQLite / SQFLITE`). Dưới đây là sơ đồ trực quan:

#### 1. Mô phỏng Trực quan Giao diện Màn hình (`ASCII Phone Wireframe`)
```text
+-------------------------------------------------------+
|  12:00                                      [4G] [100%]|
+-------------------------------------------------------+
|  [=== APP BAR ===]                                    |
|  [📚] SỔ TAY HỌC PHẦN TLU (OFFLINE SQLITE)     [🔍]  |
+-------------------------------------------------------+
|                                                       |
|   BIỂU MẪU THÊM KHÓA HỌC MỚI (`Course Form`)          |
|   +-----------------------------------------------+   |
|   | Mã học phần: [ CSE441                     ]   |   |
|   | Tên môn học: [ Lập trình di động Flutter  ]   |   |
|   | Số tín chỉ : [ 3                          ]   |   |
|   |                                               |   |
|   |      [➕ THÊM VÀO CƠ SỞ DỮ LIỆU SQLITE]       |   |
|   +-----------------------------------------------+   |
|                                                       |
|   DANH SÁCH MÔN HỌC ĐÃ LƯU TRONG CSDL (`ListView`)    |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|   | [ID: 1] CSE441 - Lập trình di động Flutter    |   |
|   |         Số tín chỉ: 3 tín | Trạng thái: Đang học |   |
|   |                      [✏️ Sửa]        [🗑️ Xóa]   |   |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|   | [ID: 2] CSE480 - Trí tuệ nhân tạo (AI)        |   |
|   |         Số tín chỉ: 3 tín | Trạng thái: Đã hoàn  |   |
|   |                      [✏️ Sửa]        [🗑️ Xóa]   |   |
|   + - - - - - - - - - - - - - - - - - - - - - - - +   |
|                                                       |
+-------------------------------------------------------+
|  [=== DB STATUS ===] Database: tlu_academic.db        |
+-------------------------------------------------------+
```

#### 2. Sơ đồ Kiến trúc Repository Pattern & SQLite (`Mermaid SQFLITE Architecture`)
```mermaid
graph TD
    subgraph UI_Layer [📱 Tầng Giao diện UI]
        A[CourseTrackerScreen : StatefulWidget]
    end

    subgraph Repository_Layer [🔄 Tầng Trung gian Repository Pattern]
        B[CourseRepository]
    end

    subgraph Database_Layer [💾 Tầng Cơ sở dữ liệu SQLite]
        C[DatabaseHelper : Singleton]
        D[(SQLite Database file: tlu_academic.db)]
    end

    A -->|1. Người dùng bấm Thêm / Sửa / Xóa| B
    B -->|2. Gọi hàm CRUD: insert / update / delete| C
    C -->|3. Thực thi câu lệnh SQL / SQFLITE Query| D
    D -->>|4. Trả về kết quả rows / ID| C
    C -->>|5. Trả về List<CourseModel>| B
    B -->>|6. Trả dữ liệu sạch cho UI| A
    A -->|7. setState rebuild danh sách môn học| A

    style UI_Layer fill:#e6f2f2,stroke:#006666,stroke-width:2px
    style Repository_Layer fill:#fff8e7,stroke:#ff9900,stroke-width:2px
    style Database_Layer fill:#f0f0f5,stroke:#333,stroke-width:2px
```

---

### Bước 1. Cài đặt Package `sqflite` & `path`

#### 1. Yêu cầu thực hiện
1. Mở project `cse441_lab09` trên VS Code.
2. Mở Terminal, chạy bộ đôi lệnh cài đặt cỗ máy SQLite:
```powershell
flutter pub add sqflite
flutter pub add path
```
3. Chạy lệnh `flutter pub get` để kiểm tra các phụ thuộc.

---

### Bước 2. Mô hình hóa Môn học (`CourseModel Class`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/models/course_model.dart`. Lớp này sẽ chứa thuộc tính môn học và cung cấp 2 phương thức cầu nối (`Bridge Methods`): `toMap()` (chuyển Dart sang Map/SQL) và `fromMap()` (chuyển Map/SQL sang Dart):

#### 2. Mã nguồn `CourseModel`
```dart
// Tệp: lib/models/course_model.dart
class CourseModel {
  final int? id; // ID tự tăng do SQLite cấp phát, có thể null khi mới tạo
  final String code; // Mã môn: CSE441
  final String title; // Tên môn: Phát triển Mobile
  final int credits; // Số tín chỉ: 3
  final double score; // Điểm tổng kết (hệ 4.0): 3.8
  final bool isPassed; // Đạt hay Trượt

  const CourseModel({
    this.id,
    required this.code,
    required this.title,
    required this.credits,
    required this.score,
    required this.isPassed,
  });

  // 1. CHUYỂN DART MODEL SANG MAP ĐỂ LƯU VÀO SQLITE
  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'code': code,
      'title': title,
      'credits': credits,
      'score': score,
      // SQLite không có bool, phải biến đổi: true -> 1, false -> 0
      'is_passed': isPassed ? 1 : 0,
    };
  }

  // 2. CHUYỂN MAP TỪ SQLITE TRẢ VỀ SANG DART MODEL
  factory CourseModel.fromMap(Map<String, dynamic> map) {
    return CourseModel(
      id: map['id'] as int?,
      code: map['code'] as String,
      title: map['title'] as String,
      credits: map['credits'] as int,
      score: (map['score'] as num).toDouble(),
      // Biến đổi ngược từ số nguyên SQL sang bool Dart: 1 -> true, 0 -> false
      isPassed: map['is_passed'] == 1,
    );
  }

  // Tạo bản sao đối tượng với một vài thuộc tính thay đổi (dùng khi cập nhật)
  CourseModel copyWith({
    int? id,
    String? code,
    String? title,
    int? credits,
    double? score,
    bool? isPassed,
  }) {
    return CourseModel(
      id: id ?? this.id,
      code: code ?? this.code,
      title: title ?? this.title,
      credits: credits ?? this.credits,
      score: score ?? this.score,
      isPassed: isPassed ?? this.isPassed,
    );
  }
}
```

---

### Bước 3. Xây dựng Cỗ máy Kết nối CSDL (`Singleton DatabaseHelper`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/database/database_helper.dart`. Lớp này áp dụng kiến trúc `Singleton` bảo đảm chỉ có duy nhất 1 kết nối database, khởi tạo tệp `tlu_academic.db`, và chạy lệnh `CREATE TABLE` khi mở app lần đầu:

#### 2. Mã nguồn `DatabaseHelper`
```dart
// Tệp: lib/database/database_helper.dart
import 'package:sqflite/sqflite.dart';
import 'package:path/path.dart';

class DatabaseHelper {
  // CÁC HẰNG SỐ QUY ĐỊNH CẤU TRÚC BẢNG
  static const String _databaseName = 'tlu_academic.db';
  static const int _databaseVersion = 1;
  static const String tableName = 'academic_courses';

  static const String colId = 'id';
  static const String colCode = 'code';
  static const String colTitle = 'title';
  static const String colCredits = 'credits';
  static const String colScore = 'score';
  static const String colIsPassed = 'is_passed';

  // KIẾN TRÚC SINGLETON: CHỈ MỘT THỰC THỂ DUY NHẤT TỒN TẠI
  DatabaseHelper._privateConstructor();
  static final DatabaseHelper instance = DatabaseHelper._privateConstructor();

  static Database? _database;

  // CỔNG TRUY CẬP AN TOÀN VÀO DATABASE
  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDatabase();
    return _database!;
  }

  // Khởi tạo tệp cơ sở dữ liệu trên ổ cứng điện thoại
  Future<Database> _initDatabase() async {
    final String dbPath = await getDatabasesPath();
    final String path = join(dbPath, _databaseName);

    return await openDatabase(
      path,
      version: _databaseVersion,
      onCreate: _onCreate,
    );
  }

  // Hàm chạy 1 lần duy nhất khi tệp .db chưa tồn tại (Tạo Bảng)
  Future<void> _onCreate(Database db, int version) async {
    await db.execute('''
      CREATE TABLE $tableName (
        $colId INTEGER PRIMARY KEY AUTOINCREMENT,
        $colCode TEXT NOT NULL,
        $colTitle TEXT NOT NULL,
        $colCredits INTEGER NOT NULL,
        $colScore REAL NOT NULL,
        $colIsPassed INTEGER NOT NULL
      )
    ''');
  }

  // Đóng kết nối khi không dùng (Tùy chọn)
  Future<void> close() async {
    final db = await database;
    db.close();
  }
}
```

---

### Bước 4. Xây dựng Kho chứa Nghiệp vụ (`CourseRepository Class`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/repositories/course_repository.dart`. Lớp Repository này là tầng trung gian duy nhất được phép gọi vào `DatabaseHelper`, cung cấp các phương thức nghiệp vụ sạch sẽ (`Clean API`) cho tầng Giao diện sử dụng:

#### 2. Mã nguồn `CourseRepository`
```dart
// Tệp: lib/repositories/course_repository.dart
import 'package:sqflite/sqflite.dart';
import '../database/database_helper.dart';
import '../models/course_model.dart';

class CourseRepository {
  final DatabaseHelper _dbHelper = DatabaseHelper.instance;

  // 1. CREATE: Thêm một môn học mới vào sổ SQLite
  Future<int> insertCourse(CourseModel course) async {
    final Database db = await _dbHelper.database;
    // conflictAlgorithm.replace: Nếu trùng ID, tự động ghi đè bản ghi cũ
    return await db.insert(
      DatabaseHelper.tableName,
      course.toMap(),
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }

  // 2. READ: Lấy toàn bộ danh sách môn học, sắp xếp theo ID mới nhất lên đầu
  Future<List<CourseModel>> getAllCourses() async {
    final Database db = await _dbHelper.database;
    final List<Map<String, dynamic>> maps = await db.query(
      DatabaseHelper.tableName,
      orderBy: '${DatabaseHelper.colId} DESC',
    );

    return maps.map((map) => CourseModel.fromMap(map)).toList();
  }

  // 3. READ BY FILTER: Lấy danh sách chỉ các môn đã Đạt (is_passed = 1)
  Future<List<CourseModel>> getPassedCourses() async {
    final Database db = await _dbHelper.database;
    final List<Map<String, dynamic>> maps = await db.query(
      DatabaseHelper.tableName,
      where: '${DatabaseHelper.colIsPassed} = ?',
      whereArgs: [1],
    );
    return maps.map((map) => CourseModel.fromMap(map)).toList();
  }

  // 4. UPDATE: Cập nhật điểm số hoặc thông tin môn học
  Future<int> updateCourse(CourseModel course) async {
    final Database db = await _dbHelper.database;
    return await db.update(
      DatabaseHelper.tableName,
      course.toMap(),
      where: '${DatabaseHelper.colId} = ?',
      whereArgs: [course.id],
    );
  }

  // 5. DELETE: Xóa môn học khỏi sổ theo ID
  Future<int> deleteCourse(int id) async {
    final Database db = await _dbHelper.database;
    return await db.delete(
      DatabaseHelper.tableName,
      where: '${DatabaseHelper.colId} = ?',
      whereArgs: [id],
    );
  }

  // 6. BUSINESS CALCULATION: Tính điểm trung bình GPA tự động từ SQL
  Future<double> calculateCumulativeGpa() async {
    final courses = await getAllCourses();
    if (courses.isEmpty) return 0.0;

    double totalScoreCredits = 0.0;
    int totalCredits = 0;

    for (final c in courses) {
      totalScoreCredits += (c.score * c.credits);
      totalCredits += c.credits;
    }

    return totalCredits > 0 ? (totalScoreCredits / totalCredits) : 0.0;
  }
}
```

---

### Bước 5. Xây dựng Màn hình Sổ tay Điểm số (`AcademicTrackerScreen`)

#### 1. Yêu cầu thực hiện
Tạo tệp `lib/ui/academic_tracker_screen.dart`. Màn hình này kết nối với `CourseRepository`, hiển thị bảng thống kê tổng tín chỉ và GPA, cho phép thêm mới môn học qua Hộp thoại (`Dialog`), và vuốt xóa/cập nhật môn học:

#### 2. Mã nguồn `AcademicTrackerScreen`
```dart
// Tệp: lib/ui/academic_tracker_screen.dart
import 'package:flutter/material.dart';
import '../models/course_model.dart';
import '../repositories/course_repository.dart';

class AcademicTrackerScreen extends StatefulWidget {
  const AcademicTrackerScreen({super.key});

  @override
  State<AcademicTrackerScreen> createState() => _AcademicTrackerScreenState();
}

class _AcademicTrackerScreenState extends State<AcademicTrackerScreen> {
  final CourseRepository _repository = CourseRepository();
  
  List<CourseModel> _courses = [];
  double _currentGpa = 0.0;
  int _totalCredits = 0;
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _refreshData();
  }

  // Tải lại dữ liệu từ SQLite và tự động tính toán lại GPA
  Future<void> _refreshData() async {
    setState(() => _isLoading = true);
    final courses = await _repository.getAllCourses();
    final gpa = await _repository.calculateCumulativeGpa();
    
    int credits = 0;
    for (final c in courses) {
      credits += c.credits;
    }

    setState(() {
      _courses = courses;
      _currentGpa = gpa;
      _totalCredits = credits;
      _isLoading = false;
    });
  }

  // Mở Hộp thoại Thêm / Sửa môn học
  void _showCourseDialog({CourseModel? existingCourse}) {
    final codeController = TextEditingController(text: existingCourse?.code ?? '');
    final titleController = TextEditingController(text: existingCourse?.title ?? '');
    final creditsController = TextEditingController(text: existingCourse?.credits.toString() ?? '3');
    final scoreController = TextEditingController(text: existingCourse?.score.toString() ?? '');

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        title: Row(
          children: [
            Icon(existingCourse == null ? Icons.post_add_rounded : Icons.edit_rounded, color: Colors.teal),
            const SizedBox(width: 10),
            Text(existingCourse == null ? 'THÊM MÔN HỌC MỚI' : 'CẬP NHẬT ĐIỂM SỐ', style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
          ],
        ),
        content: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                controller: codeController,
                decoration: const InputDecoration(labelText: 'Mã học phần (VD: CSE441)', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 12),
              TextField(
                controller: titleController,
                decoration: const InputDecoration(labelText: 'Tên môn học (*)', border: OutlineInputBorder()),
              ),
              const SizedBox(height: 12),
              Row(
                children: [
                  Expanded(
                    child: TextField(
                      controller: creditsController,
                      keyboardType: TextInputType.number,
                      decoration: const InputDecoration(labelText: 'Số tín chỉ', border: OutlineInputBorder()),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: TextField(
                      controller: scoreController,
                      keyboardType: const TextInputType.numberWithOptions(decimal: true),
                      decoration: const InputDecoration(labelText: 'Điểm số (0 - 4.0)', border: OutlineInputBorder()),
                    ),
                  ),
                ],
              ),
            ],
          ),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Hủy')),
          ElevatedButton.icon(
            onPressed: () async {
              final code = codeController.text.trim().toUpperCase();
              final title = titleController.text.trim();
              final credits = int.tryParse(creditsController.text.trim()) ?? 3;
              final score = double.tryParse(scoreController.text.trim()) ?? 0.0;

              if (code.isEmpty || title.isEmpty || score < 0 || score > 4.0) {
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(content: Text(' [!] Dữ liệu nhập không hợp lệ! Vui lòng kiểm tra lại.'), backgroundColor: Colors.red),
                );
                return;
              }

              Navigator.pop(ctx);

              final newCourse = CourseModel(
                id: existingCourse?.id,
                code: code,
                title: title,
                credits: credits,
                score: score,
                isPassed: score >= 2.0, // Điểm D trở lên là Đạt
              );

              if (existingCourse == null) {
                await _repository.insertCourse(newCourse);
              } else {
                await _repository.updateCourse(newCourse);
              }

              _refreshData(); // Cập nhật lại giao diện ngay!
            },
            icon: const Icon(Icons.save_rounded),
            label: const Text('LƯU VÀO CSDL'),
            style: ElevatedButton.styleFrom(backgroundColor: Colors.teal, foregroundColor: Colors.white),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade100,
      appBar: AppBar(
        title: const Text('SỔ TAY HỌC TẬP TLU (SQLITE)', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
        backgroundColor: Theme.of(context).colorScheme.primaryContainer,
        centerTitle: true,
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator(color: Colors.teal))
          : Column(
              children: [
                // 1. THẺ TỔNG QUAN GPA VÀ TÍN CHỈ
                Container(
                  padding: const EdgeInsets.all(20),
                  decoration: BoxDecoration(
                    gradient: LinearGradient(colors: [Colors.teal.shade700, Colors.blue.shade800]),
                    borderRadius: const BorderRadius.vertical(bottom: Radius.circular(24)),
                    boxShadow: const [BoxShadow(color: Colors.black26, blurRadius: 10, offset: Offset(0, 4))],
                  ),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.spaceAround,
                    children: [
                      Column(
                        children: [
                          const Text('ĐIỂM TRUNG BÌNH (GPA)', style: TextStyle(color: Colors.white70, fontSize: 12, fontWeight: FontWeight.bold)),
                          const SizedBox(height: 6),
                          Text(
                            _currentGpa.toStringAsFixed(2),
                            style: const TextStyle(color: Colors.amber, fontSize: 32, fontWeight: FontWeight.w900),
                          ),
                        ],
                      ),
                      Container(width: 1, height: 50, color: Colors.white30),
                      Column(
                        children: [
                          const Text('TỔNG TÍN CHỈ TÍCH LŨY', style: TextStyle(color: Colors.white70, fontSize: 12, fontWeight: FontWeight.bold)),
                          const SizedBox(height: 6),
                          Text(
                            '$_totalCredits TC',
                            style: const TextStyle(color: Colors.white, fontSize: 32, fontWeight: FontWeight.w900),
                          ),
                        ],
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 12),

                // 2. DANH SÁCH MÔN HỌC TỪ SQLITE
                Expanded(
                  child: _courses.isEmpty
                      ? Center(
                          child: Column(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              Icon(Icons.storage_rounded, size: 64, color: Colors.grey.shade400),
                              const SizedBox(height: 12),
                              Text('Chưa có môn học nào trong cơ sở dữ liệu SQLite.\nHãy bấm dấu (+) bên dưới để thêm môn học!', textAlign: TextAlign.center, style: TextStyle(color: Colors.grey.shade600)),
                            ],
                          ),
                        )
                      : ListView.builder(
                          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                          itemCount: _courses.length,
                          itemBuilder: (context, index) {
                            final course = _courses[index];
                            return Dismissible(
                              key: Key(course.id.toString()),
                              direction: DismissDirection.endToStart,
                              background: Container(
                                margin: const EdgeInsets.only(bottom: 12),
                                decoration: BoxDecoration(color: Colors.red.shade600, borderRadius: BorderRadius.circular(16)),
                                alignment: Alignment.centerRight,
                                padding: const EdgeInsets.only(right: 20),
                                child: const Icon(Icons.delete_forever_rounded, color: Colors.white, size: 28),
                              ),
                              onDismissed: (_) async {
                                await _repository.deleteCourse(course.id!);
                                _refreshData();
                                if (!context.mounted) return;
                                ScaffoldMessenger.of(context).showSnackBar(
                                  SnackBar(content: Text('Đã xóa môn "${course.title}" khỏi cơ sở dữ liệu SQLite!'), backgroundColor: Colors.orange),
                                );
                              },
                              child: Card(
                                elevation: 2,
                                margin: const EdgeInsets.only(bottom: 12),
                                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                                child: ListTile(
                                  contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                                  leading: CircleAvatar(
                                    radius: 26,
                                    backgroundColor: course.isPassed ? Colors.green.shade100 : Colors.red.shade100,
                                    child: Text(
                                      course.score.toStringAsFixed(1),
                                      style: TextStyle(fontWeight: FontWeight.w900, color: course.isPassed ? Colors.green.shade800 : Colors.red.shade800),
                                    ),
                                  ),
                                  title: Text(course.title, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
                                  subtitle: Text('${course.code} | ${course.credits} Tín chỉ - ${course.isPassed ? "Đạt (Passed)" : "Học lại (Failed)"}', style: TextStyle(fontSize: 13, color: course.isPassed ? Colors.grey.shade700 : Colors.red)),
                                  trailing: IconButton(
                                    icon: const Icon(Icons.edit_rounded, color: Colors.teal),
                                    onPressed: () => _showCourseDialog(existingCourse: course),
                                  ),
                                ),
                              ),
                            );
                          },
                        ),
                ),
              ],
            ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _showCourseDialog(),
        backgroundColor: Colors.teal,
        foregroundColor: Colors.white,
        icon: const Icon(Icons.add_rounded),
        label: const Text('Thêm học phần', style: TextStyle(fontWeight: FontWeight.bold)),
      ),
    );
  }
}
```

---

### Bước 6. Lắp ráp Điểm khởi chạy (`main.dart`)

```dart
// Tệp: lib/main.dart
import 'package:flutter/material.dart';
import 'ui/academic_tracker_screen.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const Lab09SqliteApp());
}

class Lab09SqliteApp extends StatelessWidget {
  const Lab09SqliteApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'TLU SQLite Academic Tracker',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.teal),
        useMaterial3: true,
      ),
      home: const AcademicTrackerScreen(),
    );
  }
}
```

> **Checkpoint A, B & C:** Khởi chạy `flutter run`. Bấm nút **[Thêm học phần]**, nhập môn `CSE441 - Phát triển Mobile`, `3 tín chỉ`, điểm `3.8` -> Bấm **[LƯU VÀO CSDL]**. Môn học xuất hiện và điểm GPA tự động nhảy lên `3.80`! Thêm tiếp môn `Toán cao cấp A1`, điểm `1.5` -> Hệ thống nhận diện màu đỏ **Học lại (Failed)** và tính lại GPA tổng!  
> **Thử nghiệm ngắt pin / Khởi động lại:** Tắt toàn bộ ứng dụng mở lại -> Mọi dữ liệu điểm số vẫn được khôi phục 100% từ SQLite!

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
Thêm nút lọc nhanh trên `AppBar`: **"Chỉ xem môn học lại"**. Thêm một biến state `bool _showOnlyFailed = false` trong màn hình chính. Khi bật lọc, gọi truy vấn SQL bên trong `CourseRepository`: `SELECT * FROM academic_courses WHERE is_passed = 0` để chỉ hiển thị những môn sinh viên cần đăng ký thi lại!

### 2. Thử thách Nâng cao (Khuyến khích)
Tìm hiểu cơ chế nâng cấp phiên bản cơ sở dữ liệu (`Database Migration`). Tăng `_databaseVersion` lên con số `2`, và viết thêm thuộc tính `onUpgrade: _onUpgrade` trong hàm `openDatabase()`. Khi nâng cấp lên v2, tự động thêm một cột mới vào bảng bằng lệnh SQL: `ALTER TABLE academic_courses ADD COLUMN semester TEXT DEFAULT 'Học kỳ 1 - 2026/2027'` để cho phép phân loại môn học theo từng học kỳ!

---

## VI. ĐÁNH GIÁ KẾT QUẢ & CÂU HỎI KIỂM TRA

1. **Khái niệm ORM / Mapping:** Tại sao trong SQLite chúng ta không thể lưu trực tiếp kiểu dữ liệu `bool isPassed` mà bắt buộc phải chuyển đổi thành `isPassed ? 1 : 0` trong phương thức `toMap()`?
2. **Mẫu Kho chứa (`Repository Pattern`):** Việc chúng ta tách toàn bộ các câu lệnh SQL (`insert`, `query`, `delete`) ra khỏi widget `AcademicTrackerScreen` và đặt vào `CourseRepository` đem lại những lợi ích to lớn gì trong việc bảo trì mã nguồn và viết kiểm thử tự động (`Unit Testing`) sau này?
3. **Quản lý kết nối (`Singleton`):** Nếu một lập trình viên mới vào nghề khởi tạo mới `DatabaseHelper()` bằng từ khóa `new` ở 5 màn hình khác nhau cùng một lúc khi ứng dụng đang chạy, lỗi nghiêm trọng gì có thể xảy ra đối với tệp `.db`?

---

## VII. MINH CHỨNG PHẢI NỘP (`DELIVERABLES CHECKLIST`)

Sinh viên nộp bài thực hành theo cấu trúc thư mục nén `2251172_NguyenVanA_Lab09.zip` bao gồm:
- [ ] Thư mục mã nguồn `cse441_lab09/` *(Đã dọn dẹp thư mục `build/`)*.
- [ ] `01_sqlite_empty_state.png`: Ảnh chụp màn hình ứng dụng lúc vừa mở lần đầu (chưa có môn học nào).
- [ ] `02_sqlite_added_courses.png`: Ảnh chụp màn hình sau khi đã thêm thành công ít nhất 03 môn học (có cả môn Đạt màu xanh và môn Trượt màu đỏ) cùng điểm GPA tổng cộng.
- [ ] `03_reboot_persistence.mp4`: Video ngắn hoặc ảnh chụp chứng minh tắt hoàn toàn ứng dụng mở lại thì toàn bộ môn học SQLite vẫn nằm nguyên vẹn ở đó!
- [ ] `reflection.md`: Tệp trả lời ngắn gọn 3 câu hỏi ở phần VI (Đánh giá kết quả).

---

## VIII. LỖI THƯỜNG GẶP & CÁCH XỬ LÝ (`TROUBLESHOOTING GUIDE`)

| Triệu chứng / Báo lỗi trên IDE | Nguyên nhân cốt lõi | Cách xử lý triệt để (`Solution`) |
| :--- | :--- | :--- |
| **`DatabaseException(no such table: academic_courses)...`** | Bạn đã sửa đổi lệnh `CREATE TABLE` hoặc tên bảng (`tableName`) sau khi tệp `tlu_academic.db` cũ đã được tạo ra trên điện thoại. Hàm `_onCreate` chỉ chạy 1 lần duy nhất lúc tệp `.db` chưa tồn tại! | **Cách sửa nhanh:** Mở điện thoại/máy ảo -> Gỡ bỏ hoàn toàn (`Uninstall`) ứng dụng để xóa sạch tệp `.db` cũ, sau đó chạy lại `flutter run`. |
| **`type 'int' is not a subtype of type 'double'` trong hàm `fromMap`** | Trong SQL, nếu bạn nhập điểm số là số nguyên (ví dụ `4`), SQLite sẽ lưu dưới dạng `int`. Khi đọc ra và gán cho `score` có kiểu `double`, trình biên dịch Dart sẽ báo lỗi cast type! | **Luôn nhớ quy tắc an toàn số học:** Trong `fromMap()`, thay vì gán `map['score'] as double`, hãy dùng `(map['score'] as num).toDouble()` để tự động dịch cả `int` và `double` sang `double` chuẩn. |
| **`Unhandled Exception: Database locked...`** | Có hai hay nhiều luồng bất đồng bộ (`Future`) đang cố gắng ghi dữ liệu (`insert/update`) vào bảng cùng một mili-giây mà chưa đóng kết nối trước đó. | Luôn tuân thủ tuyệt đối cấu trúc `Singleton instance` của `DatabaseHelper` như đã hướng dẫn trong Bước 3! |
| **Thêm hoặc Xóa môn học xong, nhưng danh sách trên màn hình vẫn đứng im không thay đổi** | Sau khi gọi lệnh `await _repository.insertCourse(...)`, bạn **quên không gọi lại phương thức `_refreshData()`** để tải lại danh sách mới từ SQLite lên biến `_courses`. | Luôn nhớ gọi `_refreshData();` (có chứa `setState`) ngay sau mỗi thao tác thêm, sửa hoặc xóa dữ liệu thành công. |

---

## IX. TÀI LIỆU THAM KHẢO (`REFERENCES`)
1. **Lưu trữ dữ liệu với SQLite (`Persist data with SQLite`):** [https://docs.flutter.dev/cookbook/persistence/sqlite](https://docs.flutter.dev/cookbook/persistence/sqlite)
2. **Tài liệu chính thức của package `sqflite`:** [https://pub.dev/packages/sqflite](https://pub.dev/packages/sqflite)
3. **Thiết kế kiến trúc sạch ứng dụng Flutter (`Repository Pattern & Architecture`):** [https://docs.flutter.dev/app-architecture](https://docs.flutter.dev/app-architecture)
4. **Nguyên tắc Singleton Pattern trong Dart:** [https://dart.dev/language/constructors#factory-constructors](https://dart.dev/language/constructors#factory-constructors)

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

## MỤC 1: NHIỆM VỤ TODO TỰ HOÀN THIỆN TRÊN MÃ NGUỒN HƯỚNG DẪN (LAB 09)
Sinh viên tải mã nguồn nền (`Starter Code`) hoặc mã nguồn đã làm theo phần hướng dẫn bên trên, sau đó tự viết thêm mã nguồn để hoàn thiện 2 nhiệm vụ TODO bắt buộc dưới đây:

> [!TIP]
> **BẢNG YÊU CẦU TODO BẮT BUỘC - LAB 09**
> - **TODO 1 (Cơ bản - Yêu cầu bắt buộc - 1.0đ)**: Thêm trường dữ liệu semester (Học kỳ — kiểu TEXT, ví dụ: "Kỳ 1 (2026-2027)") vào bảng courses trong DatabaseHelper._onCreate(). Cập nhật các phương thức insertCourse và updateCourse để lưu/sửa trường này vào CSDL.
> - **TODO 2 (Nâng cao - Thử thách chuyên sâu - 1.5đ)**: Xây dựng tính năng "Tìm kiếm môn học theo Mã hoặc Tên": Thêm TextField tìm kiếm trên thanh AppBar hoặc đầu màn hình. Viết hàm truy vấn SQL DatabaseHelper.searchCourses(String keyword) sử dụng mệnh đề WHERE code LIKE ? OR title LIKE ? với đối số ['%$keyword%', '%$keyword%'] để tự động lọc kết quả theo từ khóa nhập vào.

---

## MỤC 2: BÀI TẬP TỰ NGHIÊN CỨU & PHÁT TRIỂN ĐỘC LẬP (`INDEPENDENT RESEARCH PROJECT`)
Bên cạnh bài tập thực hành theo hướng dẫn ở Mục 1, để đạt điểm khá/giỏi và kiểm chứng năng lực lập trình độc lập thực tế, sinh viên **BẮT BUỘC** phải khởi tạo một dự án mới hoàn toàn từ đầu (`flutter create`), tự nghiên cứu, thiết kế kiến trúc và giải quyết bài toán độc lập sau:

> [!IMPORTANT]
> **ĐỒ ÁN ĐỘC LẬP LAB 09: HỆ THỐNG QUẢN LÝ THƯ VIỆN CÁ NHÂN & MƯỢN TRẢ SÁCH TLU ()**
> - **Yêu cầu Khởi tạo & Thiết kế Giao diện**: Xây dựng cơ sở dữ liệu quan hệ cục bộ hoàn chỉnh bằng `SQLite` (`sqflite`) với mô hình 2 bảng có liên kết: Bảng `books` (`id, title, author, category, isbn, total_copies`) và bảng `loans` (`id, book_id, student_id, borrow_date, due_date, is_returned`).
> - **Yêu cầu Nghiên cứu & Xử lý Logic cốt lõi**: Áp dụng mô hình `Repository Pattern` và `DatabaseHelper` Singleton. Xây dựng giao diện cho phép sinh viên: Thêm sách mới vào thư viện cá nhân, tìm kiếm sách theo Tên hoặc Tác giả, và làm thủ tục ghi nhận mượn sách từ Thư viện ĐHTL.
> - **Yêu cầu Thử thách Nâng cao & Tích hợp**: Tại màn hình `Sách đang mượn (`Active Loans`)`, tự động so sánh ngày hẹn trả (`due_date`) với thời gian hiện tại (`DateTime.now()`). Nếu cuốn sách nào đã quá hạn trả mà chưa bấm nút `Hoàn trả (`Return`)`, thẻ sách đó sẽ tự động được viền đỏ đậm, nháy icon cảnh báo và tính toán số ngày quá hạn để nhắc nhở sinh viên!

---

## MỤC 3: KỊCH BẢN QUAY VIDEO OBS BẢO VỆ (5 - 7 PHÚT FOR BOTH SECTIONS)
Sinh viên cấu hình OBS Studio ghi hình lại quá trình báo cáo và bảo vệ cho cả Mục 1 và Mục 2 theo đúng kịch bản thời gian chuẩn sau:

```
[00:00 - 00:45] BƯỚC 1: GIỚI THIỆU & ĐỊNH DANH (45 Giây)
 ├── Nhìn thẳng Webcam chào Thầy/Cô và các bạn, nêu Họ tên, MSV, Lớp, Tên bài Lab 09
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
- **Tiêu đề Video**: `[CSE441 - 2026] Báo cáo Lab 09: Sổ tay học tập TLU — CSDL quan hệ SQLite () & Mô hình Repository - [Họ Tên SV] - [MSV]`
- **Phần mô tả (`Description`)**: Dán link GitHub chứa mã nguồn cả 2 phần bài Lab và mục lục thời gian (`Timestamps`).
- **⚠️ LƯU Ý KỶ LUẬT**: Giảng viên chấm điểm qua video và kiểm tra đối chiếu mã nguồn. Nếu phát hiện dùng **giọng nói AI lồng tiếng**, **quay không có Webcam**, **dùng chung video/code với bạn khác** hoặc **gõ code vẹt không hiểu bản chất**, bài thực hành nhận **điểm 0 (0/10)** và xử lý vi phạm quy chế học thuật.
