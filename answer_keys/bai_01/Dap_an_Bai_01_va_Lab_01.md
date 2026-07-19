# Đáp án và gợi ý Bài/Lab 01 — Giới thiệu Flutter

## 1. Đáp án câu hỏi trọng tâm

**Câu 1: Flutter SDK, framework và engine khác nhau thế nào?**

SDK là toàn bộ "hộp công cụ": gồm Dart SDK, framework, engine và các lệnh CLI (`flutter create`, `flutter run`, `flutter analyze`). Framework là tập hợp API và widget mà lập trình viên viết mã dựa vào — khi ta gõ `Scaffold`, `Text`, `Column`, đó là framework. Engine là lớp thực thi bên dưới: nhận cây widget đã build, thực hiện layout/paint và đưa pixel lên màn hình. Ba thứ này phân cấp: SDK bao gồm framework và engine; khi dùng Flutter, cả ba đều tham gia, nhưng lập trình viên chủ yếu làm việc với framework.

**Câu 2: Tại sao `print('Xin chào')` không tạo giao diện Flutter?**

`print` ghi dữ liệu ra stdout/console của máy phát triển — đây là kênh debug, không phải kênh giao diện. Giao diện Flutter cần một cây mô tả (widget tree) mô tả từng phần tử nhìn thấy, vị trí và kích thước của chúng. `print` không tạo widget, không gắn vào cây, và không kết nối với Flutter rendering pipeline. Để chữ xuất hiện trên màn hình, cần một `Text` widget được đặt trong cây thông qua `runApp`.

**Câu 3: `runApp` nhận gì và làm gì?**

`runApp` nhận một widget (ví dụ `runApp(const StudentGreetingApp())`) và gắn widget đó làm gốc của cây Flutter. Sau khi nhận, framework yêu cầu widget đó gọi `build` để tạo mô tả UI, rồi thực hiện layout và paint ra màn hình. Không có `runApp`, chương trình Dart khởi chạy nhưng Flutter không biết widget gốc là gì, dẫn đến không có giao diện.

**Câu 4: Hot reload khác hot restart ở điểm nào quan trọng nhất?**

Điểm khác biệt quan trọng nhất là **state**: hot reload nạp thay đổi mã Dart vào ứng dụng đang chạy và cố giữ nguyên state đang có trong bộ nhớ (biến counter, nội dung form, vị trí scroll). Hot restart chạy lại toàn bộ `main()` từ đầu, xóa mọi state Dart. Hệ quả thực tế: dùng hot reload khi chỉnh UI/logic và muốn xem kết quả ngay; dùng hot restart khi state hiện tại không còn hợp lệ hoặc cần kiểm tra logic khởi động. Full rebuild (dừng hẳn rồi chạy lại) cần thiết khi thay đổi code native, pubspec hoặc asset.

**Câu 5: StatefulWidget cần thiết khi nào?**

StatefulWidget cần thiết khi widget phải lưu dữ liệu có thể thay đổi trong suốt vòng đời của nó và khi thay đổi đó cần kích hoạt build lại UI. Dấu hiệu nhận biết: có biến sẽ đổi giá trị do tương tác người dùng (nhấn nút, nhập chữ) hoặc do sự kiện bên ngoài (timer, response mạng), và UI phải phản ánh giá trị mới. StatelessWidget đủ khi widget chỉ render dữ liệu nhận từ bên ngoài qua constructor và không tự giữ state biến đổi.

---

## 2. Khung lời giải bài tập bốn mức

### Mức 1 (Làm quen) — Đổi tên, lời chào, icon và seed color

Mức này có giải pháp tham khảo đầy đủ vì mục tiêu là kiểm tra môi trường và làm quen với hot reload, không đánh giá thiết kế.

**Giải pháp tham khảo:**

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
      title: 'Trợ lý sinh viên',           // ← đổi tên ứng dụng
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.teal,           // ← đổi seed color
        ),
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
      appBar: AppBar(title: const Text('Trợ lý sinh viên')),
      body: const Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(Icons.menu_book_outlined, size: 72), // ← đổi icon
            SizedBox(height: 16),
            Text('Xin chào, Minh!'),                  // ← đổi lời chào
          ],
        ),
      ),
    );
  }
}
```

**Quan sát cần ghi lại:** sau khi đổi `seedColor` và hot reload, màu AppBar thay đổi ngay mà không mất giao diện. Đây là bằng chứng hot reload hoạt động. Danh sách icon có thể tra tại [Material Icons](https://fonts.google.com/icons).

---

### Mức 2 (Củng cố) — Hoàn thành Column còn thiếu, sửa import và cặp ngoặc sai

**Giải pháp tham khảo:**

Đoạn code lỗi điển hình cần sửa:

```dart
// ❌ Lỗi 1: thiếu import
// Sửa: thêm dòng đầu
import 'package:flutter/material.dart';

// ❌ Lỗi 2: Column thiếu children
Column(
  // children: [],  ← bị xóa hoặc quên
)

// ✅ Sửa:
Column(
  mainAxisSize: MainAxisSize.min,
  children: [
    const Icon(Icons.school_outlined, size: 72),
    const SizedBox(height: 16),
    const Text('Xin chào!'),
  ],
)

// ❌ Lỗi 3: ngoặc đóng sai vị trí / thiếu trailing comma
Padding(
  padding: const EdgeInsets.all(24),
  child: Column(
    children: [
      const Text('A'),
      const Text('B')   // ← thiếu trailing comma
    ]                    // ← thiếu ) đóng Column
  )                      // ← thiếu ) đóng Padding

// ✅ Sửa: chạy dart format . để định dạng, sau đó kiểm tra từng khối
Padding(
  padding: const EdgeInsets.all(24),
  child: Column(
    children: [
      const Text('A'),
      const Text('B'),
    ],
  ),
)
```

**Kỹ năng cần luyện:** đọc thông báo lỗi của analyzer theo format `file:dòng:cột — mô tả`, sau đó chạy `dart format .` trước khi sửa tay để loại bỏ vấn đề trình bày.

---

### Mức 3 (Vận dụng) — Tạo thẻ chào cho câu lạc bộ sinh viên

> **Mức 3 chỉ gợi ý hướng, không cung cấp giải pháp hoàn chỉnh.**

**Bài toán:** Tạo màn hình chào với tên câu lạc bộ (do bạn tự chọn), slogan, logo hoặc icon đại diện, và tên người dùng. Không sao chép nguyên văn ví dụ trong bài.

**Gợi ý hướng đi:**

- Bắt đầu từ khung tối giản của Bước 2 (Lab 01), đổi tên và nội dung, sau đó thêm dần.
- Dùng `Card` widget để bọc nội dung thẻ — `Card` tự thêm shadow và border radius.
- Đặt `Column` bên trong `Card` > `Padding` để có spacing nội bộ hợp lý.
- Chọn icon phù hợp từ `Icons.*` thay vì icon mặc định. Tra Google Fonts Icons để tìm.
- Nghĩ về **bố cục từ ngoài vào trong**: Scaffold → SafeArea → Center → Card → Padding → Column → các phần tử.
- Kiểm tra ở viewport 360 px: thẻ có bị cắt hay tràn không?

**Câu hỏi tự kiểm tra trước khi nộp:**
- Màn hình có chứa ít nhất 3 thông tin khác nhau (tên, slogan, icon)?
- Không có nội dung tràn ra ngoài màn hình khi thu nhỏ cửa sổ?
- Analyzer báo "No issues found!"?

---

### Mức 4 (Mở rộng) — Counter/lựa chọn thông điệp, tách GreetingCard, kiểm tra viewport

> **Mức 4 chỉ gợi ý hướng, không cung cấp giải pháp hoàn chỉnh.**

**Hướng 4a — Thêm counter hoặc danh sách lời nhắn:**
- Tạo `List<String>` chứa 3–5 lời nhắn khác nhau.
- Dùng `_pressCount % messages.length` làm index để chọn lời nhắn.
- So sánh với cách dùng `isOdd` trong Lab 01: cách nào mở rộng dễ hơn khi thêm lời nhắn thứ 4?

**Hướng 4b — Tách widget `GreetingCard`:**
- Tạo một `StatelessWidget` tên `GreetingCard` nhận `message`, `pressCount` và `onPressed` qua constructor.
- `GreetingScreen` chỉ giữ state, truyền dữ liệu xuống `GreetingCard`.
- Lợi ích: `GreetingCard` có thể tái sử dụng ở màn hình khác mà không cần state logic.
- Câu hỏi định hướng: constructor của `GreetingCard` cần `final` hay `const`?

**Hướng 4c — Kiểm tra viewport và accessibility:**
- Mở DevTools → Flutter Inspector, thu nhỏ viewport xuống 360 × 640 px.
- Có widget nào overflow không? Cách sửa: bọc `Column` bằng `SingleChildScrollView` hoặc điều chỉnh `mainAxisSize`.
- Thêm `Semantics` hoặc `Tooltip` cho nút để hỗ trợ screen reader. Thử tăng text scale lên 200% và quan sát.

**Hướng 4d — Nút Reset:**
- Thêm nút thứ hai "Đặt lại". Nút này chỉ active khi `_pressCount > 0` (dùng `onPressed: _pressCount > 0 ? _reset : null`).
- Gợi ý: khi `onPressed` là `null`, `FilledButton` tự render ở trạng thái disabled.

---

## 3. Lời giải tham khảo Lab 01

### Kết quả cuối Bước 4 — Code hoàn chỉnh có thể biên dịch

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

### Các assertion bắt buộc khi kiểm tra

| Mã | Điều kiện kiểm tra | Kết quả bắt buộc |
|---|---|---|
| T01 | Mở app lần đầu | `_pressCount == 0`, message là lời nhắn mặc định |
| T02 | Nhấn nút 1 lần | `_pressCount == 1`, message = lời nhắn lẻ |
| T03 | Nhấn nút 2 lần | `_pressCount == 2`, message = lời nhắn chẵn |
| T04 | Nhấn nhanh 20 lần | `_pressCount == 20`, không có exception trong console |
| T05 | Hot reload sau đổi seedColor | màu thay đổi, `_pressCount` vẫn giữ giá trị cũ |
| T06 | Hot restart | `_pressCount` trở về 0, message về mặc định |
| T07 | Viewport rộng 360 px | không có RenderFlex overflow |
| T08 | Tăng text scale lên 200% | nội dung vẫn đọc được hoặc scroll được; ghi lỗi nếu chưa đạt |

### Các trường hợp không chấp nhận

- **Biến đổi ngoài `setState`:** nếu `_pressCount++` hoặc `_message = ...` đặt bên ngoài khối `setState(() { ... })`, dữ liệu thay đổi trong object State nhưng UI không được lên lịch build lại — nút không có phản hồi nhìn thấy.
- **Thiếu `SafeArea`:** nội dung có thể bị che bởi thanh trạng thái hệ thống (notch, camera) trên thiết bị thật hoặc emulator.
- **Vẫn dùng `StatelessWidget` cho `GreetingScreen`:** `StatelessWidget` không có `State` object, không thể gọi `setState`, và sẽ sinh lỗi compile `The method 'setState' isn't defined`.

---

## 4. Gợi ý mở rộng

1. **Card cho lời nhắn:** bọc `Text(_message)` trong `Card` với `Padding` nội bộ và `elevation: 2` để tạo cảm giác nổi. Chú ý giữ màu text đủ tương phản với màu card.
2. **Danh sách lời nhắn:** tạo `final List<String> _messages = [...]` với 3–5 mục, chọn bằng `_messages[_pressCount % _messages.length]`. Cách này dễ thêm lời nhắn hơn logic `isOdd`.
3. **Nút Reset:** thêm `OutlinedButton` với `onPressed: _pressCount > 0 ? _reset : null`; khi `onPressed == null` nút tự hiện trạng thái disabled.
4. **Semantic label:** thêm `Semantics(label: 'Đổi lời nhắn, đã nhấn $_pressCount lần', child: ...)` hoặc `Tooltip(message: '...', child: ...)` cho nút để hỗ trợ screen reader.
5. **Tách `GreetingCard`:** đưa icon, lời chào, message và count ra một `StatelessWidget` riêng nhận data qua constructor — thực hành tư duy tách trình bày khỏi logic state.

---

## 5. Lỗi cần phản hồi khi chấm

### Lỗi A — Biến đổi ngoài `setState`

**Triệu chứng:** nhấn nút không thấy UI đổi, nhưng không có lỗi compile hay exception.

**Cách nhận biết:** tìm dòng `_pressCount++` hoặc `_message = ...` nằm ngoài khối `setState(() { ... })`. Ví dụ lỗi:

```dart
// ❌ Sai: đổi biến ngoài setState
void _changeMessage() {
  _pressCount++;            // framework không biết cần rebuild
  _message = 'Lời nhắn mới';
}

// ✅ Đúng: đổi biến bên trong setState
void _changeMessage() {
  setState(() {
    _pressCount++;
    _message = 'Lời nhắn mới';
  });
}
```

**Phản hồi khi chấm:** "UI không cập nhật vì `setState` chưa được gọi. Framework chỉ lên lịch build lại khi được thông báo qua `setState`. Đặt toàn bộ thay đổi biến vào trong khối `setState(() { ... })`."

---

### Lỗi B — Thiếu `SafeArea`

**Triệu chứng:** trên thiết bị thật (hoặc emulator có notch/camera-cutout), phần nội dung phía trên bị che khuất bởi thanh trạng thái hoặc camera. Trên Chrome thường không thấy vấn đề này.

**Ảnh hưởng:** AppBar tự xử lý padding hệ thống, nhưng nếu `body` không bọc `SafeArea`, nội dung có thể vẽ vào vùng hệ điều hành kiểm soát.

**Phản hồi khi chấm:** "Thiếu `SafeArea` bọc body. Bọc nội dung trong `SafeArea` để tránh vùng bị che bởi notch, thanh trạng thái hoặc thanh điều hướng của hệ điều hành."

---

### Lỗi C — `StatelessWidget` không đổi được state

**Triệu chứng:** lỗi compile `The method 'setState' isn't defined for the class 'GreetingScreen'`, hoặc khai báo biến instance `var _count = 0` nhưng gọi nó trong `StatelessWidget`.

**Nguyên nhân:** `StatelessWidget` không có `State` object và không có lifecycle phù hợp để giữ state có thể đổi. Mọi dữ liệu trong `StatelessWidget.build` phải đến từ bên ngoài (constructor).

**Phản hồi khi chấm:** "Cần chuyển `GreetingScreen` từ `StatelessWidget` sang `StatefulWidget`. Tạo class `_GreetingScreenState extends State<GreetingScreen>` và chuyển các biến `_message`, `_pressCount` cùng hàm `_changeMessage` vào class State đó."

---

## 6. Checklist đáp án nộp

Trước khi nộp, xác nhận:

- [ ] **Source code:** nộp thư mục project đầy đủ; **không** kèm thư mục `build/` (thêm vào `.gitignore` hoặc xóa trước khi nén).
- [ ] **Hai ảnh chụp màn hình:** trạng thái ban đầu (count = 0) và sau ít nhất một lần nhấn (count ≥ 1).
- [ ] **Output `flutter analyze`:** chụp/paste kết quả terminal cho thấy `No issues found!`.
- [ ] **Bảng T01–T08:** điền kết quả quan sát thực tế cho từng ca kiểm thử (không điền "đúng như mong đợi" mà ghi kết quả cụ thể đo được).
- [ ] **Nhật ký một lỗi:** ghi theo mẫu — kỳ vọng, quan sát thực tế, dòng lỗi/thông báo liên quan, giả thuyết nguyên nhân, thay đổi đã thử, kết quả sau sửa.
- [ ] **Không nộp:** chỉ ảnh mà không có mã nguồn; chỉ mã nguồn mà không có bằng chứng chạy.
