# Lab 09 — Dựng màn hình hồ sơ sinh viên từ cây widget

## 1. Bối cảnh và sản phẩm

Student Life Companion bước sang giao diện Flutter. Màn hình đầu tiên là hồ sơ sinh viên gồm ảnh đại diện, họ tên, mã sinh viên, ngành học, thông tin liên hệ và các chỉ số học tập. Starter hiện dồn mọi widget vào một `build` dài, dùng khoảng cách ngẫu nhiên và vỡ bố cục khi tăng cỡ chữ.

Bạn sẽ dựng màn hình từ dữ liệu model bất biến, chia cây widget theo trách nhiệm, áp dụng theme và làm cho giao diện đọc được trên màn hình nhỏ. Lab tập trung widget composition, constraint cơ bản, `BuildContext`, const và widget test; chưa quản lý state thay đổi phức tạp.

Bàn giao:

- `StudentProfile` model và dữ liệu demo;
- màn hình `StudentProfilePage` theo Material 3;
- widget con tái sử dụng cho header, info row và stat card;
- layout cuộn được, không overflow với text scale lớn;
- semantics/accessibility cơ bản;
- widget tests, ảnh hai kích thước và README quyết định thiết kế.

## 2. Mục tiêu và quality gate

Sau lab, người học phải giải thích Flutter UI là cây widget mô tả cấu hình; phân biệt widget với element/render object ở mức khái niệm; hiểu parent truyền constraints xuống, child báo size lên và parent đặt vị trí; dùng `const` đúng; tách widget theo trách nhiệm thay vì theo số dòng; và viết widget test dựa trên hành vi.

Chuẩn hoàn thành:

- không hard-code dữ liệu profile ở nhiều widget;
- không overflow ở 320 px và text scale lớn;
- nội dung dài cuộn được;
- màu/chữ lấy từ theme, không rải magic style;
- widget có key/semantics hợp lý;
- analyzer và tests xanh;
- ảnh không phải nguồn Internet không ổn định trong test.

Tạo/tiếp tục Flutter app và xác nhận:

```text
flutter doctor
flutter pub get
flutter analyze
flutter test
```

## 3. Thiết kế dữ liệu và wireframe

Model presentation đơn giản:

```dart
@immutable
class StudentProfile {
  const StudentProfile({
    required this.id,
    required this.fullName,
    required this.major,
    required this.email,
    required this.phone,
    required this.completedCredits,
    required this.gpa,
  });

  final String id;
  final String fullName;
  final String major;
  final String email;
  final String phone;
  final int completedCredits;
  final double gpa;
}
```

Wireframe:

```text
┌ AppBar: Hồ sơ ──────────────┐
│       avatar                │
│   Nguyễn Minh Anh           │
│   CSE441 · CNTT             │
│ [Tín chỉ] [GPA]             │
│ Thông tin liên hệ           │
│ ✉ email                     │
│ ☎ phone                     │
│ [Chỉnh sửa hồ sơ]           │
└─────────────────────────────┘
```

Phân rã dự kiến: page sở hữu scaffold/scroll/padding; `ProfileHeader` sở hữu avatar và identity; `ProfileStats` bố trí các stat; `ProfileInfoSection` chứa các `ProfileInfoRow`. Không tách mỗi `Text` thành class riêng.

## 4. Checkpoint 1 — Theme và app shell

Trong `MaterialApp`, bật Material 3 và định nghĩa `ColorScheme.fromSeed`. Dùng `ThemeData` thay màu/text style cục bộ:

```dart
MaterialApp(
  title: 'Student Life Companion',
  theme: ThemeData(
    colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
    useMaterial3: true,
  ),
  home: StudentProfilePage(profile: demoProfile),
)
```

`StudentProfilePage` nhận profile qua constructor. Dùng `Scaffold` + `AppBar`. Đừng gọi model global bên trong page; constructor injection giúp preview/test với dữ liệu dài hoặc rỗng.

Test smoke: pump app, tìm title “Hồ sơ” và tên sinh viên đúng một lần. Dùng `MaterialApp` trong test để có theme/directionality.

Điểm dừng: đổi `demoProfile` thành fixture khác làm toàn màn hình cập nhật mà không sửa widget con.

## 5. Checkpoint 2 — Scroll, SafeArea và padding

Body:

```dart
SafeArea(
  child: SingleChildScrollView(
    padding: const EdgeInsets.all(16),
    child: ConstrainedBox(
      constraints: const BoxConstraints(maxWidth: 720),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [...],
      ),
    ),
  ),
)
```

Trên màn hình rộng, bọc ngoài bằng `Center` để max width có hiệu lực thẩm mỹ. `SafeArea` tránh vùng tai thỏ/thanh hệ thống; `SingleChildScrollView` xử lý chiều cao nhỏ/text lớn. Không đặt `Expanded` trực tiếp trong scroll view theo trục dọc vì constraint chiều cao không hữu hạn.

Widget test đặt surface size 320×568, pump và kéo tới nút cuối. Không được có exception overflow. Khôi phục surface size trong cleanup.

Điểm dừng: nội dung đầu và cuối đều truy cập được trên màn hình nhỏ.

## 6. Checkpoint 3 — Header và avatar có fallback

Tạo `ProfileHeader extends StatelessWidget`. Với lab tái lập, dùng asset local hoặc initials thay network image:

```dart
CircleAvatar(
  radius: 44,
  child: Text(
    initials(profile.fullName),
    style: theme.textTheme.headlineMedium,
  ),
)
```

Tên dùng `headlineSmall`, id/major dùng `bodyMedium` với `onSurfaceVariant`. Cho text `textAlign: center`, `maxLines` hợp lý và `overflow: TextOverflow.ellipsis` chỉ khi việc cắt không làm mất thông tin quan trọng. Với tên, ưu tiên wrap hai dòng.

Thêm `Semantics(label: 'Ảnh đại diện của ...', image: true)` nếu avatar initials không tự mô tả đủ. Không lặp semantic label và text visible khiến screen reader đọc hai lần; dùng `ExcludeSemantics` khi cần.

Test profile tên rất dài ở width nhỏ. Test initials cho tên hai từ và một từ; helper thuần có unit test riêng.

Điểm dừng: header không dùng width cứng; màu/style đến từ `Theme.of(context)`.

## 7. Checkpoint 4 — Stat cards linh hoạt

Tạo `ProfileStatCard(label, value, icon)`. Hai card nằm trong `Row` với `Expanded`, khoảng cách bằng `SizedBox(width: 12)`. Card dùng padding, icon, value và label; không đặt height cố định vì text scale.

```dart
Row(
  children: [
    Expanded(child: ProfileStatCard(...)),
    const SizedBox(width: 12),
    Expanded(child: ProfileStatCard(...)),
  ],
)
```

Nếu test text scale 2.0 gây chật ngang, chuyển value/label thành column có wrap hoặc dùng `Wrap` ở breakpoint. Đừng giảm font nhỏ tới mức khó đọc chỉ để hết overflow.

Format GPA ở presentation (`toStringAsFixed(2)`), nhưng không lưu GPA dưới dạng chuỗi trong model. Credits dùng số nguyên.

Điểm dừng: hai card cùng độ rộng bình thường; ở cỡ chữ lớn vẫn đọc được và không overflow.

## 8. Checkpoint 5 — Info rows tái sử dụng

`ProfileInfoRow` nhận icon, label, value và callback tùy chọn. Bố trí:

```dart
Row(
  crossAxisAlignment: CrossAxisAlignment.start,
  children: [
    Icon(icon, semanticLabel: label),
    const SizedBox(width: 12),
    Expanded(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [Text(label), SelectableText(value)],
      ),
    ),
  ],
)
```

`Expanded` quan trọng để text email dài nhận phần width còn lại và wrap. Nếu row có action copy, dùng `IconButton` với tooltip; touch target tối thiểu. Không dùng `Row(mainAxisAlignment: spaceBetween)` cho hai text dài vì cả hai có thể đòi width vô hạn tương đối.

Test email dài và phone. Dùng finder theo key nếu text có thể thay đổi theo locale. Kiểm tra tooltip/action nếu triển khai.

Điểm dừng: thông tin không bị cắt im lặng và có semantic label.

## 9. Checkpoint 6 — Khoảng cách và component consistency

Thay các số lẻ bằng token cục bộ:

```dart
abstract final class AppSpacing {
  static const xs = 4.0;
  static const sm = 8.0;
  static const md = 16.0;
  static const lg = 24.0;
  static const xl = 32.0;
}
```

Không cần tạo design system đồ sộ; năm token giúp màn hình có nhịp. Dùng `Divider`/section heading nhất quán. Button chỉnh sửa dùng `FilledButton.icon`; trong lab có thể callback giả hiển thị SnackBar, nhưng logic navigation để Bài 13.

Tìm `EdgeInsets` và `SizedBox` để review magic values. Một vài giá trị đặc thù như avatar radius có thể giữ nếu có lý do.

Điểm dừng: visual hierarchy rõ khi bỏ màu (header, stats, section, rows, action vẫn phân biệt bằng typography/spacing).

## 10. Checkpoint 7 — Widget test theo hành vi và accessibility

Viết tối thiểu:

1. render toàn bộ field từ fixture;
2. profile dài ở width 320 không có exception;
3. scroll tới nút cuối;
4. stat format đúng;
5. button callback/SnackBar hoạt động;
6. semantic label/avatar và tooltip tồn tại;
7. dark theme vẫn render;
8. text scale lớn không overflow.

Sau `pumpWidget`, kiểm tra `tester.takeException()` là null trong layout test. Với surface size, dùng `tester.view.physicalSize`/devicePixelRatio phù hợp phiên bản Flutter và reset bằng `addTearDown`.

Không assert toàn bộ cây widget chi tiết; test người dùng thấy và làm gì. Golden test là mở rộng, không thay behavioral tests.

Điểm dừng: test không tải network image, không phụ thuộc font/hệ điều hành ngoài kiểm soát.

## 11. Ma trận kiểm thử thủ công

| Kích thước/trạng thái | Kiểm tra |
|---|---|
| 320×568 | cuộn tới cuối, không sọc overflow |
| 390×844 | spacing/card cân đối |
| tablet >720 | content max width và centered |
| text scale 2.0 | text đọc đủ, controls không chồng |
| dark theme | contrast và surface hợp lý |
| tên/email dài | wrap, không đẩy icon khỏi màn hình |
| bàn phím/screen reader | thứ tự focus/semantics hợp lý |

Chụp ít nhất hai kích thước và một dark theme hoặc text-scale lớn. Ảnh phải dùng cùng fixture để so sánh có ý nghĩa.

## 12. Lỗi thường gặp và cách chẩn đoán

**RenderFlex overflow ngang:** child trong Row không được giới hạn. Bọc phần text bằng `Expanded/Flexible`; xem constraint bằng Flutter inspector.

**Expanded inside scroll view lỗi:** trục scroll có constraint vô hạn. Bỏ Expanded theo trục đó hoặc dùng layout khác.

**Mọi thứ hard-code trong build:** không test được dữ liệu biên. Đưa profile qua constructor và tách component.

**Dùng network image làm test treo/lỗi:** dùng asset/memory/fallback và tiêm image provider nếu cần.

**Quá nhiều Container:** Container chỉ tiện tổng hợp; dùng `Padding`, `DecoratedBox`, `SizedBox` khi ý định cụ thể rõ hơn.

**`const` báo lỗi:** một argument chưa constant. Không ép const bằng cách hard-code dữ liệu; dùng const ở subtree thực sự bất biến.

**Màu dark theme sai:** dùng `Colors.white/black` trực tiếp. Lấy `colorScheme.surface/onSurface`.

Nhật ký ít nhất ba lỗi, kèm screenshot inspector hoặc mô tả constraints gây lỗi.

## 13. Thử thách mở rộng

Chọn ít nhất hai:

1. responsive header chuyển row/column theo width;
2. avatar image provider có loading/error fallback;
3. copy email/phone và SnackBar accessible;
4. localization Việt/Anh, kiểm tra text dài;
5. golden tests cho light/dark;
6. skeleton loading profile;
7. component catalog page cho stat/info rows;
8. focus traversal rõ cho keyboard/web.

Mỗi mở rộng có test hoặc ảnh bằng chứng và giải thích constraint/theme/semantics liên quan.

## 14. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Model và truyền dữ liệu một nguồn | 10 |
| Cây widget/phân rã component hợp lý | 15 |
| Constraints, scroll, màn hình nhỏ | 20 |
| Theme, typography, spacing nhất quán | 15 |
| Stats/info rows và dữ liệu dài | 10 |
| Accessibility/semantics/touch target | 10 |
| Widget tests và các trạng thái biên | 10 |
| Analyzer, README, ảnh bằng chứng | 5 |
| Hai mở rộng | 5 |
| **Tổng** | **100** |

Điểm liệt: overflow ở kích thước bắt buộc; dữ liệu bị hard-code lặp; hoặc test phụ thuộc Internet.

## 15. Gợi ý đáp án, bảo vệ và nộp bài

Page có thể là `StatelessWidget` vì profile chưa thay đổi. Component có thể là private class trong cùng file khi chỉ dùng một nơi; tách file khi có trách nhiệm/tái sử dụng rõ. `LayoutBuilder` hoặc `MediaQuery.sizeOf` đều chấp nhận cho responsive, nhưng `LayoutBuilder` phản ánh constraint thực mà parent cấp.

Câu hỏi bảo vệ:

1. Parent nào cấp constraint gây overflow bạn từng gặp?
2. Vì sao `Expanded` sửa được text trong Row nhưng không phù hợp một số scroll view?
3. Bạn tách widget theo tiêu chí nào?
4. `const` cải thiện điều gì và không bảo đảm điều gì?
5. Test nào chứng minh accessibility/layout biên?

Nộp `lib`, `test`, assets cần thiết, README, wireframe, ảnh và nhật ký. README ghi phiên bản Flutter, lệnh chạy, breakpoint/max width, theme và mở rộng.

Checklist:

- [ ] Profile truyền qua constructor, không global/hard-code lặp.
- [ ] Cây widget có component trách nhiệm rõ.
- [ ] Màn hình 320 px và text scale lớn không overflow.
- [ ] Nội dung cuộn được, max width hợp lý.
- [ ] Màu/chữ/spacing nhất quán theo theme/token.
- [ ] Semantics, tooltip và touch target được kiểm tra.
- [ ] Widget tests không dùng Internet.
- [ ] `flutter analyze` và `flutter test` xanh.
- [ ] Có hai mở rộng và bằng chứng.

Lab hoàn thành khi UI không chỉ giống mockup ở một thiết bị, mà còn giải thích được cây widget, constraints và cách test bảo vệ trải nghiệm ở dữ liệu/kích thước biên.
