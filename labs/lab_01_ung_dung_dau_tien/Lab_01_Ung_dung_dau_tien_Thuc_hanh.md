# LAB 01 – CÀI ĐẶT FLUTTER VÀ XÂY ỨNG DỤNG ĐẦU TIÊN

## 1. TÊN BÀI THỰC HÀNH

**Xây dựng màn hình chào tương tác cho Student Life Companion**

Thời lượng dự kiến: 180 phút tại lớp và 60–90 phút hoàn thiện. Lab độc lập: người
học có thể làm theo mà không cần mở bài giảng, nhưng nên đọc Bài 01 trước.

## 2. BỐI CẢNH THỰC TẾ

An cần trình bày ý tưởng trước câu lạc bộ vào cuối ngày. Phiên bản tối thiểu phải
chạy được, có tên sản phẩm, lời chào, biểu tượng học tập và nút đổi thông điệp. Người
xem mở ứng dụng, đọc lời chào, nhấn nút và thấy phản hồi ngay.

Chúng ta chưa xây đăng nhập, database hay API. Giới hạn này có chủ đích: mục tiêu
đầu tiên là chứng minh chuỗi công cụ hoạt động và hiểu UI cập nhật.

## 3. MỤC TIÊU THỰC HÀNH

Sau lab, bạn có thể:

- kiểm tra Flutter SDK, Dart SDK và thiết bị chạy;
- tạo/mở đúng thư mục project;
- thay mã mẫu bằng widget tree có ý nghĩa;
- thêm state cục bộ và gọi `setState` khi nhấn nút;
- dùng hot reload/hot restart đúng tình huống;
- chạy formatter, analyzer và test;
- chẩn đoán lỗi PATH, device, import, cú pháp và state cơ bản;
- mở rộng giao diện mà không làm mất chức năng đã có.

## 4. SẢN PHẨM MẪU

Màn hình có AppBar “Student Life Companion”. Chính giữa là icon trường học, lời
chào “Xin chào, An!”, một thông điệp và nút “Đổi lời nhắn”. Lần nhấn đầu đổi thông
điệp thành “Hãy hoàn thành một việc nhỏ hôm nay.” Các lần sau luân phiên hai lời nhắn.

Trạng thái cần kiểm tra:

| Trạng thái | Điều quan sát được |
|---|---|
| Mới mở | Thông điệp mặc định, số lần nhấn 0 |
| Sau một lần nhấn | Thông điệp mới, số lần nhấn 1 |
| Sau nhiều lần | Không crash, số đếm đúng, lời nhắn luân phiên |
| Hot reload sau đổi màu | Số đếm đang có được giữ |
| Hot restart | Số đếm trở về 0 |

Tiêu chí hoàn thành: chạy trên Chrome hoặc Android; không có exception; analyzer
không có lỗi; nút cập nhật state; giao diện không overflow ở 360 px.

## 5. CHUẨN BỊ MÔI TRƯỜNG

Mở PowerShell tại thư mục bạn muốn chứa project. Không tạo project trong thư mục
Flutter SDK.

### 5.1. Kiểm tra SDK

```powershell
flutter --version
flutter doctor -v
```

Lệnh đầu cho biết phiên bản. Lệnh doctor kiểm tra chuỗi công cụ. Dấu `[✓]` là sẵn
sàng; `[!]` là cảnh báo cần đọc; `[✗]` là thành phần thiếu. Trong khóa này, Chrome
hoặc Android toolchain cần sẵn sàng. Cảnh báo iOS trên Windows không chặn lab.

Nếu `flutter` không được nhận diện, chạy `where.exe flutter`. Không có kết quả nghĩa
PATH chưa chứa thư mục `flutter\bin`. Thêm PATH, đóng toàn bộ terminal và mở lại.

### 5.2. Kiểm tra thiết bị

```powershell
flutter devices
```

Kết quả đúng có ít nhất Chrome hoặc emulator. Muốn dùng Android, mở Android Studio
→ Device Manager → Start. Nếu máy yếu hoặc emulator không khởi động trong 10 phút,
dùng Chrome và ghi lại vấn đề để xử lý sau; đừng để cài đặt chặn toàn bộ bài học.

### 5.3. Tạo project

```powershell
flutter create hello_student
cd hello_student
code .
```

`flutter create` sinh cấu trúc project; `cd` chuyển terminal vào project; `code .`
mở thư mục hiện tại trong VS Code. Kết quả đúng có `pubspec.yaml`, `lib/main.dart`,
`test/` và thư mục platform.

## 6. PHÂN TÍCH YÊU CẦU

Chức năng bắt buộc:

1. Hiển thị tên ứng dụng.
2. Hiển thị icon và lời chào cá nhân hóa.
3. Hiển thị thông điệp hiện tại và số lần nhấn.
4. Khi nhấn nút, thay thông điệp và tăng số đếm.
5. Khởi động lại đưa dữ liệu trong bộ nhớ về giá trị đầu.

Dữ liệu cần quản lý: `message` kiểu String và `pressCount` kiểu int. Hành động duy
nhất: nhấn nút. Ngoại lệ: nhấn nhanh nhiều lần vẫn không crash. Lab không lưu state
sau khi đóng app; persistence được học ở Bài 14.

## 7. THIẾT KẾ GIẢI PHÁP

```text
StudentGreetingApp (StatelessWidget)
└── MaterialApp
    └── GreetingScreen (StatefulWidget)
        └── Scaffold
            ├── AppBar
            └── SafeArea
                └── Center
                    └── Padding
                        └── Column
                            ├── Icon
                            ├── Text: lời chào
                            ├── Text: message
                            ├── Text: pressCount
                            └── FilledButton
```

`StudentGreetingApp` giữ cấu hình toàn app, không cần state. `GreetingScreen` sở hữu
state vì nó vừa hiển thị vừa thay đổi message/count. Đây là thiết kế nhỏ; Bài 08 sẽ
giải thích kiến trúc và vị trí state sâu hơn.

## 8. QUY TRÌNH THỰC HIỆN TỪNG BƯỚC

### BƯỚC 1 – Chạy project mẫu

**Mục tiêu:** xác nhận môi trường trước khi thay mã.

```powershell
flutter run -d chrome
```

Nếu id thiết bị khác, lấy đúng id từ `flutter devices`. Lần đầu có thể tải/build lâu.
Kết quả đúng là ứng dụng counter mẫu. Nhấn `+` để xác nhận tương tác.

**Điểm dừng:** chưa chuyển bước nếu app mẫu không chạy. Đọc terminal; chạy doctor;
không sửa mã để “đoán” lỗi môi trường.

**Thử thách nhỏ:** xác định file chứa chữ trên màn hình và tìm `runApp`.

### BƯỚC 2 – Tạo khung tối thiểu

Mở `lib/main.dart`, thay toàn bộ nội dung bằng:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const StudentGreetingApp());
}

class StudentGreetingApp extends StatelessWidget {
  const StudentGreetingApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: const GreetingScreen(),
    );
  }
}

class GreetingScreen extends StatelessWidget {
  const GreetingScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Student Life Companion')),
      body: const Center(child: Text('Xin chào, An!')),
    );
  }
}
```

Lưu file và hot reload. Dữ liệu đi từ literal “Xin chào, An!” vào Text rồi ra màn
hình. `home` chứa màn hình đầu. `const GreetingScreen` hợp lệ vì chưa có state.

**Kết quả:** AppBar và lời chào giữa màn hình. **Cách kiểm tra:** đổi “An” thành tên
bạn; hot reload phải cập nhật.

**Điều gì xảy ra nếu bỏ import?** Analyzer không nhận ra các class Material.

### BƯỚC 3 – Tạo bố cục nội dung

Thay `body` bằng:

```dart
body: const SafeArea(
  child: Center(
    child: Padding(
      padding: EdgeInsets.all(24),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(Icons.school_outlined, size: 72),
          SizedBox(height: 16),
          Text(
            'Xin chào, An!',
            style: TextStyle(fontSize: 26, fontWeight: FontWeight.bold),
            textAlign: TextAlign.center,
          ),
          SizedBox(height: 8),
          Text(
            'Hôm nay bạn muốn hoàn thành điều gì?',
            textAlign: TextAlign.center,
          ),
        ],
      ),
    ),
  ),
),
```

Column xếp child theo chiều dọc; `mainAxisSize.min` chỉ dùng chiều cao cần thiết;
Padding tránh sát cạnh; SafeArea tránh vùng hệ thống. Những widget layout này được
học sâu ở Bài 09–10.

**Điểm dừng:** không có overflow ở cửa sổ hẹp. **Thử thách:** đổi icon và dự đoán
vị trí trước khi chạy.

### BƯỚC 4 – Thêm state và nút tương tác

Đổi `GreetingScreen extends StatelessWidget` thành một StatefulWidget. Thay toàn bộ
class GreetingScreen bằng:

```dart
class GreetingScreen extends StatefulWidget {
  const GreetingScreen({super.key});

  @override
  State<GreetingScreen> createState() => _GreetingScreenState();
}

class _GreetingScreenState extends State<GreetingScreen> {
  var _message = 'Hôm nay bạn muốn hoàn thành điều gì?';
  var _pressCount = 0;

  void _changeMessage() {
    setState(() {
      _pressCount++;
      _message = _pressCount.isOdd
          ? 'Hãy hoàn thành một việc nhỏ hôm nay.'
          : 'Mỗi bước nhỏ đều đưa bạn tiến lên.';
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Student Life Companion')),
      body: SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                const Icon(Icons.school_outlined, size: 72),
                const SizedBox(height: 16),
                Text(
                  'Xin chào, An!',
                  style: Theme.of(context).textTheme.headlineSmall,
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 8),
                Text(_message, textAlign: TextAlign.center),
                const SizedBox(height: 8),
                Text('Bạn đã nhấn $_pressCount lần.'),
                const SizedBox(height: 20),
                FilledButton.icon(
                  onPressed: _changeMessage,
                  icon: const Icon(Icons.refresh),
                  label: const Text('Đổi lời nhắn'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
```

Khi nhấn nút, framework gọi `_changeMessage`. Hai biến đổi nằm trong `setState`, nên
framework lên lịch gọi build lại. `isOdd` quyết định lời nhắn theo số lẻ/chẵn.

**Kết quả:** count tăng đúng một và message đổi. **Điểm dừng:** nhấn 10 lần không
crash. **Điều gì xảy ra nếu bỏ setState nhưng vẫn tăng biến?** Dữ liệu đổi trong
object State, nhưng UI không được báo cần build lại.

### BƯỚC 5 – So sánh hot reload và hot restart

Nhấn nút ba lần. Đổi seedColor rồi lưu/hot reload: count thường vẫn 3. Sau đó dùng
hot restart: count trở về 0. Ghi quan sát vào nhật ký. Nếu kết quả khác, ghi rõ thao
tác và môi trường thay vì sửa kết luận để khớp tài liệu.

### BƯỚC 6 – Format, analyze và test thủ công

```powershell
dart format .
flutter analyze
```

Format chuẩn hóa trình bày. Analyze kiểm tra lỗi kiểu, API và lint mà chưa cần chạy
mọi luồng. Kết quả đạt: `No issues found!`.

### BƯỚC 7 – Quản lý tài nguyên tĩnh (Assets & Fonts) - Nâng cao

**Mục tiêu:** Thêm phông chữ tùy chỉnh để thấy sự thay đổi cấu hình dự án.
1. Mở file `pubspec.yaml`.
2. Thêm thư viện `google_fonts` vào phần `dependencies`:
   ```yaml
   dependencies:
     flutter:
       sdk: flutter
     google_fonts: ^6.1.0
   ```
3. Chạy lệnh `flutter pub get` trong terminal.
4. Thêm import `import 'package:google_fonts/google_fonts.dart';` vào đầu file `main.dart`.
5. Đổi `style` của `Text('Xin chào, An!')` thành `style: GoogleFonts.roboto(fontSize: 26, fontWeight: FontWeight.bold)`.
6. Lưu và Hot Reload. Nếu phông chữ chưa đổi, hãy dùng **Hot Restart**.

### BƯỚC 8 – Troubleshooting chuyên sâu: Bẫy cấu hình

**Cố ý tạo lỗi:** Mở `pubspec.yaml`, xóa một khoảng trắng (space) ở trước chữ `google_fonts:` để làm sai thụt lề (indentation).
Chạy `flutter pub get`. Bạn sẽ nhận được một Exception màu đỏ (ví dụ: `Error on line...`).
**Bài học (Deep Dive):** File YAML sử dụng khoảng trắng để phân cấp. Việc sai thụt lề là lỗi phổ biến nhất của kỹ sư mới. Hãy luôn chú ý đến cây phân cấp (hierarchy) trong `pubspec.yaml`. Hãy sửa lại lỗi bằng cách thêm phím Space và chạy lại `flutter pub get`.

## 9. KIỂM THỬ SẢN PHẨM

| Mã | Thao tác | Kết quả mong đợi |
|---|---|---|
| T01 | Mở app | count 0, lời nhắn mặc định |
| T02 | Nhấn một lần | count 1, lời nhắn thứ nhất |
| T03 | Nhấn hai lần | count 2, lời nhắn thứ hai |
| T04 | Nhấn nhanh 20 lần | count 20, không crash |
| T05 | Hot reload sau đổi màu | màu đổi, count đang có được giữ |
| T06 | Hot restart | count về 0 |
| T07 | Viewport rộng 360 px | không overflow ngang |
| T08 | Tăng text scale | nội dung còn đọc/scroll được; ghi lỗi nếu chưa đạt |

Nếu T08 overflow theo chiều dọc trên màn hình rất thấp, đây là dữ liệu cho bài
mở rộng: bọc nội dung phù hợp bằng scroll. Không che lỗi bằng giảm font quá nhỏ.

## 10. LỖI THƯỜNG GẶP TRONG LAB

1. **`Expected to find ')'`**: thường thiếu ngoặc ở widget trước dòng báo. Chạy
   formatter, thu gọn từng khối và kiểm tra trailing comma.
2. **`The method 'setState' isn't defined`**: bạn vẫn đang ở StatelessWidget hoặc
   đặt hàm sai class. Kiểm tra `_GreetingScreenState extends State<GreetingScreen>`.
3. **UI không đổi**: callback null hoặc biến đổi nằm ngoài setState. Đặt breakpoint/
   print tạm để biết callback có được gọi.
4. **`No devices found`**: chạy `flutter devices`, mở Chrome/emulator.
5. **App cũ vẫn hiện**: chắc chắn terminal đang ở đúng project, file đã lưu và xem
   log hot reload; thử hot restart sau khi kiểm tra.

## 11. BÀI TẬP MỞ RỘNG

1. **Giao diện:** thêm Card chứa lời nhắn, giữ tương phản và spacing nhất quán.
2. **Dữ liệu:** tạo List ba lời nhắn và chọn theo count modulo chiều dài.
3. **Chức năng:** thêm nút Reset; nút disabled khi count bằng 0.
4. **Trải nghiệm:** thêm tooltip/semantic label và kiểm tra font lớn.
5. **Refactor:** tách `GreetingCard` nhận message/count/callback qua constructor.
6. **Tích hợp:** hiển thị lời chào theo một biến tên người dùng; chuẩn bị tư duy Bài 02.

## 12. RUBRIC 100 ĐIỂM

| Tiêu chí | Điểm | Chưa đạt | Đạt | Xuất sắc |
|---|---:|---|---|---|
| Cài đặt/chạy | 15 | Không chạy | Chạy một đích | Chạy Chrome và Android, ghi cách tái lập |
| Chức năng | 25 | Nút/count sai | Đúng yêu cầu | Đúng cả ca nhấn nhanh/reset mở rộng |
| State/lỗi | 15 | Crash/không setState | Cập nhật đúng | Giải thích và test lỗi cố ý |
| UI/UX | 15 | Overflow/khó đọc | Rõ ở 360 px | Theme, text scale, semantics tốt |
| Tổ chức mã | 15 | Trùng/lẫn khối | Class/hàm hợp lý | Tách widget có input/callback rõ |
| Format/analyze/giải thích | 10 | Có lỗi | Sạch, tên rõ | Nhật ký lỗi và giải thích luồng tốt |
| Mở rộng | 5 | Không có | Một mở rộng đúng | Mở rộng có kiểm thử/lý do |

Mức “Đạt một phần” nằm giữa Chưa đạt–Đạt; “Tốt” nằm giữa Đạt–Xuất sắc. Giảng viên
ghi minh chứng cụ thể.

## 13. ĐÁP ÁN THAM KHẢO VÀ TỰ ĐÁNH GIÁ

Mã hoàn chỉnh là kết quả cuối Bước 4. Các cách khác vẫn đúng nếu nút cập nhật state,
không có lỗi analyzer và người học giải thích được. Có thể dùng danh sách lời nhắn
thay toán tử lẻ/chẵn; có thể tách widget sớm hơn.

Trước khi nộp, tự trả lời:

- Tôi có thể chỉ vào nơi state được tạo, đọc và đổi không?
- Tôi giải thích được vì sao cần setState không?
- Tôi biết lệnh nào chứng minh analyzer sạch không?
- Tôi đã tự sửa ít nhất một lỗi và ghi lại bằng chứng chưa?

## 14. HỒ SƠ NỘP BÀI

Nộp thư mục source (không kèm build), hai ảnh trạng thái 0/1, output `flutter
analyze`, bảng T01–T08 và nhật ký một lỗi. Không nộp chỉ ảnh mà thiếu mã; không nộp
chỉ mã mà chưa có bằng chứng chạy.
