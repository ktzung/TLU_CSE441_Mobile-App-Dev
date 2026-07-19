# Bài 09 — Widget phần 1: tư duy khai báo, cây giao diện và constraints

## 1. Câu chuyện mở đầu: màn hình hồ sơ chỉ đẹp trên một máy

Minh dựng màn hình hồ sơ bằng một `Column`, nhiều `Container` và kích thước cố định. Trên emulator 390 px, giao diện giống mockup. Trên máy 320 px, email dài tạo sọc vàng–đen; khi tăng cỡ chữ, GPA card cắt mất nhãn; trên tablet, nội dung kéo rộng khó đọc. Minh thử thêm `width: double.infinity`, `height: 600` và nhiều `Expanded`, lỗi lại đổi dạng.

Flutter không bố trí theo tọa độ tuyệt đối mặc định. Widget cha truyền constraints xuống; child chọn size trong constraints; parent đặt vị trí. UI được mô tả bằng cây widget bất biến; framework giữ element/render objects để cập nhật hiệu quả. Khi state/input đổi, `build` tạo cấu hình mới, không “sửa màn hình” từng pixel.

Bài này xây nền tư duy: widget là gì, BuildContext là gì, cây được cập nhật ra sao, constraints chạy thế nào và cách composition tạo component. Đây là nền cho responsive, state, form và navigation ở các bài sau.

## 2. Mục tiêu và bản đồ khái niệm

Sau bài, người học có thể:

- giải thích declarative UI và hàm `UI = f(state)`;
- phân biệt Widget, Element và RenderObject;
- hiểu `runApp`, `MaterialApp`, `Scaffold` và `build`;
- sử dụng StatelessWidget và constructor data;
- dùng BuildContext để tra inherited dependencies;
- phân tích quy tắc constraints go down, sizes go up, parents set positions;
- dùng Row, Column, Expanded, Flexible, Stack, Padding, Align, Center;
- thiết kế scroll/layout không overflow;
- dùng Theme, const, keys và semantics ở mức nền;
- viết widget test render/layout đơn giản.

```text
State/input
  ↓ build
Widget tree (configuration)
  ↕ framework reconciliation
Element tree (identity/lifecycle)
  ↔ Render tree (layout/paint/hit test)
  ↓ pixels + semantics
```

## 3. Declarative UI: mô tả kết quả, không ra lệnh từng bước

Imperative tư duy: tạo label, đặt text, khi state đổi tìm label rồi sửa. Flutter declarative:

```dart
Widget build(BuildContext context) {
  return Text(isCompleted ? 'Đã hoàn tất' : 'Chưa hoàn tất');
}
```

Khi `isCompleted` đổi và framework rebuild, build trả mô tả mới. Framework so theo type/key/vị trí để update elements/render objects phù hợp. `build` có thể chạy nhiều lần, nên phải nhanh và không có side effects như gọi API, ghi database, subscribe stream hoặc `setState`.

`UI = f(state)` là mô hình: cùng state/config/theme/constraints nên cho UI tương ứng. Build không nhất thiết pure tuyệt đối vì đọc inherited context, nhưng hãy giữ side effects ở lifecycle/controller/callback.

Sai:

```dart
Widget build(BuildContext context) {
  repository.load(); // rebuild tạo request lặp
  return ...;
}
```

## 4. Widget là cấu hình bất biến

```dart
class ProfileHeader extends StatelessWidget {
  const ProfileHeader({super.key, required this.name});
  final String name;

  @override
  Widget build(BuildContext context) => Text(name);
}
```

Widget fields thường `final`; widget object ngắn hạn, nhẹ, được tạo lại. Không đặt mutable runtime state trong StatelessWidget field. `const` widget có compile-time arguments có thể canonicalized và giúp framework/reader biết subtree config không đổi, nhưng const không “ngăn mọi rebuild” hay tự tối ưu logic nặng.

Constructor là API component. Dữ liệu bắt buộc dùng `required`; callback nullable khi action tùy chọn; assert invariant presentation nếu hợp lý. Không để widget tự đọc global profile nếu data có thể truyền rõ.

Widget composition ưu tiên hơn subclassing widget sâu: tạo component từ Row/Text/Padding thay vì kế thừa Button để sửa nhỏ.

## 5. Widget, Element và RenderObject

- **Widget:** Bản thiết kế (blueprint) tĩnh, rẻ tiền, có thể bị vứt đi và tạo lại liên tục ở tốc độ 60fps.
- **Element:** Người quản lý (manager). Nó so sánh Widget cũ và mới, quyết định xem có nên giữ lại hay vứt đi. Nó cũng chính là `BuildContext` mà bạn hay dùng.
- **RenderObject:** Cỗ máy thực sự. Nó làm công việc nặng nhọc: tính toán kích thước (Layout), vẽ lên màn hình (Paint), và bắt sự kiện chạm (Hit testing).

> [!TIP]
> **Deep Dive: Kiến trúc 3 Cây (Three Trees Architecture)**
> 
> Tại sao Flutter lại phức tạp hóa bằng 3 cây thay vì 1? Giả sử bạn có một nút bấm đổi màu từ Đỏ sang Xanh. Nếu chỉ có 1 cây, khi nút đổi màu, hệ thống sẽ phải vứt toàn bộ cấu trúc nút bấm cũ, cấp phát bộ nhớ mới, vẽ lại từ đầu -> Rất tốn kém (như cách DOM của web từng hoạt động).
> 
> Trong Flutter:
> 1. Bạn tạo ra một `Widget` Đỏ.
> 2. `Element` Tree được sinh ra, gắn với `RenderObject` Đỏ.
> 3. Bạn đổi màu. Một `Widget` Xanh (mới tinh) được tạo ra.
> 4. `Element` (người quản lý) nhìn thấy Widget Xanh và Đỏ có cùng "loại" (cùng là nút bấm), nó nói: *"À, không cần vứt cái `RenderObject` đi đâu, chỉ cần bảo nó đổi màu sơn thôi!"*.
> 5. Vậy là `RenderObject` cũ tái sử dụng, bộ nhớ được tối ưu. Nhờ vậy Flutter đạt được 60FPS mượt mà!

Khi build mới trả widget cùng runtimeType/key tại cùng vị trí, element thường được update thay vì thay mới. Nếu khác type/key, subtree có thể bị thay. Đây là nền cho keys và state preservation.

Không truy cập element/render object tùy tiện để “điều khiển UI”; dùng widgets/layout. Hiểu ba cây giúp giải thích: widget được tạo nhiều không đồng nghĩa render object tạo lại toàn bộ; State sống với element, không sống trong widget config.

## 6. `runApp`, MaterialApp và Scaffold

```dart
void main() {
  runApp(const StudentLifeApp());
}

class StudentLifeApp extends StatelessWidget {
  const StudentLifeApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Student Life Companion',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: const ProfilePage(),
    );
  }
}
```

`runApp` gắn root widget. `MaterialApp` cung cấp Navigator, Theme, localization/directionality và Material conventions. `Scaffold` cung cấp cấu trúc page: appBar, body, floatingActionButton, bottomNavigationBar, SnackBar messenger context.

Không lồng MaterialApp cho mỗi page; điều đó tạo navigator/theme mới ngoài ý muốn. Widget preview/test có thể bọc MaterialApp tối thiểu.

## 7. BuildContext: vị trí trong cây

`BuildContext` là interface của Element/vị trí. `Theme.of(context)`, `MediaQuery.sizeOf(context)`, `Navigator.of(context)` tìm ancestor gần nhất từ vị trí đó.

```dart
final colors = Theme.of(context).colorScheme;
```

Context không phải global handle và không nên lưu dài hạn. Context phía trên một provider/scaffold không thấy descendant vừa tạo trong cùng build:

```dart
return Scaffold(
  body: Builder(
    builder: (innerContext) => ElevatedButton(
      onPressed: () => ScaffoldMessenger.of(innerContext).showSnackBar(...),
      child: const Text('Lưu'),
    ),
  ),
);
```

API hiện đại ScaffoldMessenger thường tìm được scope từ MaterialApp, nhưng nguyên tắc ancestor scope vẫn quan trọng. Sau async gap, context có thể unmounted; kiểm tra `context.mounted` trước navigation/UI.

## 8. Quy tắc constraints–size–position

Khẩu quyết:

> Constraints đi xuống. Sizes đi lên. Parent đặt vị trí.

Parent nói child width/height tối thiểu–tối đa. Child chọn size trong khoảng. Parent nhận size và position. Child không thể “muốn bao nhiêu cũng được”.

Ví dụ `Center` nhận tight full-screen constraints, cho child loose constraints đến max, Text chọn intrinsic size, Center đặt giữa. `SizedBox(width: 100)` cố tight width 100 nhưng vẫn phải nằm trong parent constraints.

Nếu parent cấp maxWidth 320 mà child width 500, constraint thắng hoặc overflow tùy render behavior. Không giải overflow bằng đoán; dùng inspector/LayoutBuilder và truy constraints từ ancestor.

Unbounded không nghĩa vô hạn pixels; nghĩa parent không đặt max theo trục, thường trong scroll. Flex child Expanded cần bounded remaining space, nên lỗi trong scroll axis.

## 9. SizedBox, ConstrainedBox, Center và Align

`SizedBox` tạo fixed/tight size hoặc khoảng trống. `ConstrainedBox` thêm constraints nhưng kết hợp với constraints cha; không thể nới vượt cha. `Center/Align` position child và có thể làm constraints loose.

```dart
Center(
  child: ConstrainedBox(
    constraints: const BoxConstraints(maxWidth: 720),
    child: profileContent,
  ),
)
```

Trên màn hình rộng, content max 720; trên phone, nó co theo parent. Đây tốt hơn `width: 720` cứng.

`FractionallySizedBox` theo tỷ lệ available size; `AspectRatio` cố ratio trong constraints. Không dùng aspect ratio cho card chứa text không đoán được ở text scale lớn; content-driven height thường an toàn.

## 10. Padding, DecoratedBox và Container

`Padding` thêm space bên trong quanh child. `SizedBox` thường cho gap giữa siblings. `DecoratedBox` vẽ nền/border. `Container` kết hợp nhiều chức năng tiện lợi nhưng che ý định nếu dùng mọi nơi.

```dart
DecoratedBox(
  decoration: BoxDecoration(
    color: colors.surfaceContainerHighest,
    borderRadius: BorderRadius.circular(16),
  ),
  child: const Padding(
    padding: EdgeInsets.all(16),
    child: Text('Nội dung'),
  ),
)
```

Margin của Container thực chất layout ngoài. Flutter không collapse margins như CSS. Dùng spacing tokens để consistency; đừng rải 13, 17, 23 tùy mắt.

## 11. Row, Column và Flex

Row/Column là Flex theo main axis. `mainAxisAlignment` phân phối space; `crossAxisAlignment` căn trục chéo; `mainAxisSize` min/max.

```dart
Row(
  crossAxisAlignment: CrossAxisAlignment.start,
  children: [
    const Icon(Icons.email_outlined),
    const SizedBox(width: 12),
    Expanded(child: Text(longEmail)),
  ],
)
```

Không Expanded, Text có thể nhận unbounded horizontal trong Row và overflow. Expanded buộc child dùng remaining space. `Flexible(fit: FlexFit.loose)` cho child tối đa remaining nhưng có thể nhỏ hơn; Expanded là tight flex.

Flex layout giản lược: lay out non-flex children, tính remaining, chia theo flex, lay out flex children, xác định size/position. Nếu non-flex đã vượt max, overflow.

Không đặt Expanded trong Column nằm trong vertical scroll vì remaining height unbounded.

## 12. Wrap khi dòng cần xuống hàng

Row không tự wrap. Chip/action thay đổi độ dài dùng `Wrap`:

```dart
Wrap(
  spacing: 8,
  runSpacing: 8,
  children: tags.map((tag) => Chip(label: Text(tag))).toList(),
)
```

Wrap đặt children theo runs khi hết width. Không phù hợp virtualized list hàng nghìn item; dùng grid/list. Với buttons, thứ tự đọc/focus phải hợp visual order.

Đừng cố Row + Flexible mỗi item nếu số item không cố định; card sẽ quá hẹp. Chọn Wrap/Grid theo semantics.

## 13. Stack và positioned layout

Stack chồng children:

```dart
Stack(
  clipBehavior: Clip.none,
  children: [
    const CircleAvatar(radius: 44),
    Positioned(
      right: -2,
      bottom: -2,
      child: StatusBadge(),
    ),
  ],
)
```

Non-positioned children xác định size stack theo fit; Positioned đặt edge constraints. Stack phù hợp overlay/badge, không phải công cụ thay toàn bộ layout bằng tọa độ. Absolute positions dễ vỡ với screen/text/localization.

Clip none cho phần vượt bounds nhưng hit testing/semantics có thể bất ngờ; đảm bảo parent space/touch target. Dùng `Positioned.fill`, `Align` khi ý định rõ.

## 14. Scroll, viewport và lỗi unbounded

Nội dung profile dài dùng:

```dart
SingleChildScrollView(
  padding: const EdgeInsets.all(16),
  child: Column(children: ...),
)
```

Phù hợp ít children. Danh sách lớn dùng `ListView.builder` lazy. `SingleChildScrollView` build toàn bộ content; không dùng cho 10.000 rows.

Lỗi thường gặp:

```text
Vertical viewport was given unbounded height.
```

ListView trong Column không Expanded hoặc scroll lồng không có bounds. Sửa: một scroll owner, bọc Expanded khi Column có bounded height, hoặc dùng CustomScrollView/slivers. `shrinkWrap: true` đo toàn content, giải được layout nhỏ nhưng tốn hiệu năng; không là băng dính mặc định.

## 15. MediaQuery và LayoutBuilder

`MediaQuery` cung cấp window/view info: size, padding, text scaler, platform brightness, insets. `LayoutBuilder` cung cấp constraints parent cấp:

```dart
LayoutBuilder(
  builder: (context, constraints) {
    return constraints.maxWidth >= 600
        ? const WideProfile()
        : const NarrowProfile();
  },
)
```

Với component nằm trong sidebar/split, window width 1200 nhưng available width 400; LayoutBuilder đúng hơn. MediaQuery dùng cho safe area/text scale/global environment. Breakpoint dựa content minimum, không device model.

Responsive/adaptive được đào sâu Bài 10, nhưng ngay từ đây tránh fixed screen assumptions.

## 16. Theme và inherited dependencies

```dart
final theme = Theme.of(context);
Text(
  profile.fullName,
  style: theme.textTheme.headlineSmall,
);
```

Theme là InheritedWidget-like dependency; khi relevant theme đổi, dependent elements rebuild. Dùng `ColorScheme`/TextTheme thay hard-code black/white để dark mode/contrast.

InheritedWidget truyền data hiệu quả xuống subtree. `of(context)` đăng ký dependency theo implementation. Provider/state packages xây trên cơ chế tương tự. Không gọi Theme.of từ context trên MaterialApp cung cấp Theme; cần descendant context.

Typography semantic (`titleLarge`, `bodyMedium`) tốt hơn font size rải rác. App spacing/token riêng vừa đủ.

## 17. Tách widget theo trách nhiệm

Tách khi:

- subtree có tên/domain concept;
- tái sử dụng;
- build phức tạp/test riêng;
- cần const boundary;
- thay đổi với lý do riêng.

Không tách mỗi Padding/Text thành file. Private widgets cùng file phù hợp component chỉ local. Function trả Widget có thể dùng cho helper rất nhỏ, nhưng widget class có key/context/rebuild diagnostics/const tốt hơn.

```dart
class ProfileInfoRow extends StatelessWidget {
  const ProfileInfoRow({
    super.key,
    required this.icon,
    required this.label,
    required this.value,
  });
  // ...
}
```

API component nhận data/callback, không truy global. Component nhỏ không đồng nghĩa architecture fragment; giữ cohesion.

## 18. Keys ở mức nền tảng

Framework ghép widgets theo runtimeType/key/vị trí. Không cần key mọi widget. Key quan trọng khi list reorder/insert/delete hoặc cần identity/test.

```dart
TaskTile(
  key: ValueKey(task.id),
  task: task,
)
```

`ValueKey` theo stable domain id. `UniqueKey` luôn mới, buộc thay element/state—thường sai nếu đặt trong build. `ObjectKey` theo object identity/equality; `GlobalKey` cho identity toàn cây/access state/context nhưng đắt và dễ lạm dụng.

Bài 11 đào sâu. Ở Bài 09, dùng key cho list/data component và test finders có ý nghĩa, không dùng text duy nhất giả định.

## 19. Accessibility và semantics từ đầu

UI không chỉ pixels. Material controls có semantics/touch targets mặc định, nhưng custom icon/badge cần label:

```dart
IconButton(
  tooltip: 'Chỉnh sửa hồ sơ',
  onPressed: onEdit,
  icon: const Icon(Icons.edit_outlined),
)
```

Text scale có thể lên 2.0+; không khóa height. Trạng thái không chỉ màu—thêm text/icon/semantics. `Semantics`, `ExcludeSemantics`, `MergeSemantics` dùng có chủ ý để tránh đọc lặp.

SafeArea tránh system intrusions. Contrast theo ColorScheme. Thứ tự focus/reading thường theo tree; Stack/visual reorder phải kiểm tra. Accessibility là constraint thiết kế, không add-on cuối.

## 20. Hiệu năng: build rẻ và đo trước tối ưu

Build có thể chạy thường xuyên. Tránh I/O, parse lớn, sort nặng, tạo controller/subscription trong build. Tách computation/controller hoặc cache derived data có căn cứ. Const widgets giúp reuse config nhưng không thay architecture.

Không tối ưu bằng cách biến mọi widget thành const/class nhỏ mà bỏ qua list virtualization/images. Dùng DevTools performance/rebuild tracking. `RepaintBoundary` chỉ khi paint isolation thực sự cần, không rải mù.

Widget creation rẻ; render/layout/paint/IO thường đáng chú ý hơn. Code rõ trước, profile jank sau.

## 21. Ví dụ hoàn chỉnh: ProfilePage

```dart
class ProfilePage extends StatelessWidget {
  const ProfilePage({super.key, required this.profile});
  final StudentProfile profile;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Hồ sơ')),
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 720),
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  ProfileHeader(profile: profile),
                  const SizedBox(height: 24),
                  ProfileStats(profile: profile),
                  const SizedBox(height: 24),
                  ProfileInfoSection(profile: profile),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
```

Input: immutable profile + inherited theme/constraints. Processing: Scaffold structure; SafeArea; Center/max width; scroll; composition. Output: widget configuration. Layout runtime: constraints từ body xuống Center/ConstrainedBox/scroll/Column/components; sizes quay lên; positions đặt. Không I/O/state mutation trong build.

## 22. Lỗi thường gặp và cách đọc

**RenderFlex overflowed by N pixels:** Row/Column children vượt max. Xác định axis; bọc text Flexible/Expanded, wrap/scroll hoặc redesign; không chỉ clip.

**Incorrect use of ParentDataWidget:** Expanded/Positioned đặt dưới parent sai (Expanded cần Flex; Positioned cần Stack). Đọc ownership chain trong error.

**Vertical viewport unbounded:** scrollable không có bounded dimension trong non-scroll axis/Column. Chọn scroll owner/Expanded/sliver.

**No Material widget found:** Material control cần Material ancestor. Bọc Scaffold/MaterialApp trong app/test.

**No Directionality widget found:** Text/layout cần directionality; MaterialApp cung cấp.

**Theme.of context sai:** context ở trên Theme provider. Tạo descendant Builder/widget.

**Network image test lỗi:** không phụ thuộc Internet; asset/memory/fake image provider.

Đọc Flutter error từ dòng tóm tắt, “relevant error-causing widget”, constraints/ownership chain, rồi tạo minimal reproduction.

## 23. Widget test cơ bản

```dart
testWidgets('renders profile fields', (tester) async {
  await tester.pumpWidget(
    MaterialApp(home: ProfilePage(profile: sampleProfile)),
  );

  expect(find.text(sampleProfile.fullName), findsOneWidget);
  expect(find.text(sampleProfile.email), findsOneWidget);
});
```

Layout test viewport nhỏ:

```dart
tester.view.physicalSize = const Size(320, 568);
tester.view.devicePixelRatio = 1;
addTearDown(tester.view.resetPhysicalSize);
await tester.pumpWidget(...);
expect(tester.takeException(), isNull);
```

API test viewport thay đổi theo Flutter version; dùng cách hiện hành/analyzer. Test scroll tới widget cuối, callback button, semantics/tooltip, dark theme/text scale. Không assert implementation tree quá chi tiết; assert user-visible behavior.

## 24. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. Widget–Element–RenderObject ba cây và update arrows.
2. Constraint pipeline cha→con, size con→cha, position tại cha.
3. Row overflow trước/sau Expanded.
4. Scroll owner: Column+Expanded ListView vs scroll lồng sai.
5. Context ancestor lookup Theme/Navigator.

Câu hỏi:

1. Widget có phải pixel object? Không; immutable configuration.
2. State sống ở đâu? Gắn với Element qua State object, không trong config widget.
3. Build có thể chạy nhiều lần? Có; giữ nhanh/không side effect.
4. Constraints đi hướng nào? Parent xuống child; size lên; parent position.
5. Vì sao Row text overflow? Non-flex child có thể yêu cầu width vượt remaining; dùng Flexible/Expanded/wrap.
6. Expanded dùng trong vertical scroll? Thường không theo scroll axis unbounded.
7. LayoutBuilder khác MediaQuery? Constraints thực từ parent vs môi trường/window.
8. Container có bắt buộc? Không; dùng widget cụ thể cho ý định rõ.
9. Khi cần key? Identity qua reorder/insert/delete hoặc access/test có chủ ý.
10. Const có chặn rebuild? Không tuyệt đối; nó là immutable canonical config/optimization hint.

## 25. Bài tập bốn mức và kết nối Lab 09

### Mức 1 — Nhận biết

Vẽ widget tree của ProfilePage; phân loại 20 widgets layout/paint/input; dự đoán constraints và error cho năm cây sai.

### Mức 2 — Vận dụng

Xây contact card dùng theme, Row+Expanded, semantics và long-text tests ở 320 px/dark mode.

### Mức 3 — Phân tích

Nhận màn hình dùng fixed sizes/Stack tọa độ/network image/build side effects. Chẩn đoán overflow/lifecycle/testability và refactor component tree.

### Mức 4 — Sáng tạo

Thiết kế profile component library có header/stats/info/actions, responsive constraints, localization/accessibility/golden strategy. Giải thích API và performance trade-offs.

### Kết nối Lab 09

Lab 09 dựng hồ sơ sinh viên hoàn chỉnh, test màn hình nhỏ/text scale/dark theme và semantics. Trước khi code, vẽ constraint path cho header, stat row và email row. Khi overflow, ghi parent constraint thay vì thử thêm kích thước ngẫu nhiên.
