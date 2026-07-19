# Bài 10 — Widget phần 2: layout thích ứng, danh sách và sliver

## 1. Câu chuyện mở đầu: dashboard không có một “kích thước chuẩn”

Sau màn hình hồ sơ, Minh xây dashboard gồm bốn thẻ số liệu, lịch hôm nay và công việc sắp đến. Trên điện thoại dọc, hai cột vừa đẹp. Khi xoay ngang, card kéo dài; trên tablet, khoảng trống lớn; trên web khi thu nhỏ cửa sổ cạnh cửa sổ khác, layout vẫn nghĩ mình có toàn màn hình. Một `GridView` đặt trong `SingleChildScrollView` lại báo chiều cao vô hạn.

Vấn đề không được giải bằng danh sách tên thiết bị. Flutter có thể chạy trong split-screen, foldable, desktop window hoặc một component chỉ nhận nửa chiều rộng. Layout phải đáp ứng **constraints khả dụng** và nhu cầu tối thiểu của nội dung. Một số thay đổi chỉ co giãn (responsive), một số đổi cấu trúc/navigation (adaptive).

Bài này đi sâu vào LayoutBuilder, Flex/Wrap/Grid, scrollable lazy, slivers, breakpoints, text scaling và kiểm thử nhiều viewport. Trọng tâm là chọn một scroll owner, bảo vệ state qua thay đổi layout và dùng dữ liệu/component một nguồn.

## 2. Mục tiêu và bản đồ quyết định

Sau bài, người học có thể:

- phân biệt responsive và adaptive;
- thiết kế breakpoint theo content constraints;
- dùng `LayoutBuilder`, `MediaQuery` đúng phạm vi;
- phối hợp Flex, Wrap, Grid và Stack theo mục đích;
- hiểu viewport, lazy building và scroll constraints;
- chọn ListView/GridView/CustomScrollView/slivers;
- tránh nested scroll/unbounded height/shrinkWrap lạm dụng;
- xây navigation/layout khác nhau mà giữ state;
- hỗ trợ text scale, orientation, insets, max content width;
- test breakpoint boundaries, scrolling và layout errors.

```text
Một trục tuyến tính → Row/Column/Flex
Tự xuống dòng → Wrap
Lưới đều → Grid/SliverGrid
Chồng lớp → Stack
Danh sách dài → ListView.builder/SliverList
Nhiều loại vùng cùng scroll → CustomScrollView + slivers
Đổi cấu trúc theo width → LayoutBuilder + named breakpoints
```

## 3. Responsive và adaptive

Responsive: thành phần co giãn/đổi số cột/khoảng cách theo không gian. Adaptive: UI đổi pattern phù hợp môi trường, như bottom navigation thành navigation rail, dialog thành side sheet.

Không có ranh giới tuyệt đối, nhưng phân biệt giúp ra quyết định. Ví dụ:

- metric grid 2→4 cột: responsive;
- list/detail tách route trên phone nhưng cùng màn hình tablet: adaptive;
- padding 16→32: responsive;
- pointer hover/keyboard shortcuts trên desktop: adaptive input.

Không chỉ width. Text scale, locale, accessibility, platform conventions, input method và window posture đều ảnh hưởng. Tuy vậy, width khả dụng là tín hiệu chính cho composition layout.

Đừng làm `if (Platform.isAndroid)` để quyết định hai cột; đó là device/platform check không phản ánh constraints.

## 4. Breakpoint bắt nguồn từ nội dung

Giả sử một stat card cần tối thiểu 150 px; page padding hai bên 16 và gap 12. Hai cột cần `16*2 + 150*2 + 12 = 344 px`. Nếu viewport 320, hai cột không đủ khi text thường, càng không đủ text scale lớn. Điều này cho phép chọn một cột dưới 344 hoặc thiết kế card nhỏ hơn có căn cứ.

```dart
abstract final class AppBreakpoints {
  static const medium = 600.0;
  static const expanded = 1024.0;
}
```

Named constants truyền ý định; exact values là quyết định thiết kế, không chuẩn universal. Test ngay dưới/trên 599/600 và 1023/1024. Nếu content minimum thay, breakpoint cũng cần review.

Tránh quá nhiều breakpoints cho từng widget. Component có thể dùng intrinsic/flexible behavior; page composition dùng vài mức ổn định.

## 5. LayoutBuilder: nhìn constraints tại đúng vị trí

```dart
LayoutBuilder(
  builder: (context, constraints) {
    final width = constraints.maxWidth;
    if (width >= AppBreakpoints.expanded) {
      return const ExpandedDashboard();
    }
    if (width >= AppBreakpoints.medium) {
      return const MediumDashboard();
    }
    return const CompactDashboard();
  },
)
```

Builder chạy khi constraints thay. Nó không nên làm I/O hoặc mutate state. `maxWidth` có thể infinite trong một số contexts; thiết kế parent/bounds đúng trước.

LayoutBuilder tốt khi component nằm trong pane. MediaQuery window width có thể 1200 nhưng rail/sidebar khiến content chỉ 700. Dùng constraint thực.

Không rải LayoutBuilder mỗi card nếu parent đã quyết định grid. Một điểm quyết định composition giúp consistency và test.

## 6. MediaQuery: môi trường, không chỉ kích thước

```dart
final size = MediaQuery.sizeOf(context);
final padding = MediaQuery.paddingOf(context);
final viewInsets = MediaQuery.viewInsetsOf(context);
final textScaler = MediaQuery.textScalerOf(context);
```

Các method aspect-specific có thể rebuild ít hơn `MediaQuery.of` toàn object theo API hiện hành. MediaQuery dùng cho window/safe areas/keyboard/text scaling/platform brightness. `SafeArea` áp dụng padding hệ thống tiện lợi.

`orientation` chỉ so width/height, không nói device. Phone landscape có thể rộng nhưng thấp; tablet portrait rộng. Dùng available width và kiểm tra height/scroll khi cần.

Không vô hiệu hóa text scaling bằng MediaQuery override để “hết overflow”. Thiết kế phải thích ứng.

## 7. Flex sâu hơn: flex factors và bounded space

```dart
Row(
  crossAxisAlignment: CrossAxisAlignment.start,
  children: [
    Expanded(flex: 3, child: SchedulePanel()),
    const SizedBox(width: 16),
    Expanded(flex: 2, child: TaskPanel()),
  ],
)
```

Remaining width được chia 3:2 sau non-flex children/gaps. `Expanded` tight; `Flexible(loose)` child có thể nhỏ hơn phần phân. Nếu Row nhận unbounded width, flex children không có “remaining finite” và lỗi.

> [!WARNING]
> **Deep Dive: BoxConstraints và Lỗi "Unbounded Height/Width"**
> 
> Một quy tắc tối thượng trong Flutter: **"Constraints go down. Sizes go up. Parent sets position."**
> - **Constraints (Giới hạn):** Parent nói với Child: *"Con có thể rộng từ 0 đến 300px, cao từ 100 đến 500px"*. (Đây là `BoxConstraints`).
> - **Size (Kích thước):** Child tự quyết định kích thước của nó dựa trên giới hạn đó: *"Vậy con sẽ rộng 200px, cao 150px"*.
> - Vấn đề nảy sinh khi Parent cho một **unbounded constraint** (vô hạn). Ví dụ: Một `ListView` hoặc một `Column` nằm trong `SingleChildScrollView` sẽ nói với Child: *"Con muốn cao bao nhiêu tùy thích"*. Nếu Child bên trong lại là một `ListView` khác (cũng cố gắng phình to hết mức có thể), cả hai sẽ giằng co dẫn đến lỗi **RenderBox was not laid out** hoặc **unbounded height**. 
> - *Cách khắc phục:* Đặt Child vào một `Expanded`, `Flexible` hoặc cho nó một chiều cao cố định (`SizedBox`).

MainAxisAlignment chỉ phân phối **free space sau layout**, không cứu children overflow. `spaceBetween` với text dài vẫn overflow.

Ở compact, cùng panels chuyển Column. Đừng copy markup; tái sử dụng panel components, đổi composition. Flex lồng sâu có thể khó đọc; tách widgets có tên.

## 8. Wrap và flow content

Quick actions/chips số lượng và label thay đổi:

```dart
Wrap(
  spacing: 12,
  runSpacing: 12,
  children: actions
      .map((action) => ActionChip(
            avatar: Icon(action.icon),
            label: Text(action.label),
            onPressed: action.onPressed,
          ))
      .toList(),
)
```

Wrap đo children và chuyển run. Nó không virtualize; phù hợp vài chục item. Ordering đọc thường theo source order/runs. Với equal-width cards, Grid ổn định hơn Wrap. Với button tự theo content, Wrap tự nhiên hơn Grid.

`runAlignment`/`crossAxisAlignment` có semantics layout; kiểm tra RTL vì visual start/end thay. Dùng `EdgeInsetsDirectional`, AlignmentDirectional khi hỗ trợ locale RTL.

## 9. GridView và delegate

Fixed count:

```dart
GridView.builder(
  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
    crossAxisCount: 2,
    crossAxisSpacing: 12,
    mainAxisSpacing: 12,
    childAspectRatio: 1.5,
  ),
  itemCount: metrics.length,
  itemBuilder: (_, index) => MetricCard(metric: metrics[index]),
)
```

Max extent:

```dart
const SliverGridDelegateWithMaxCrossAxisExtent(
  maxCrossAxisExtent: 260,
  crossAxisSpacing: 12,
  mainAxisSpacing: 12,
  mainAxisExtent: 132,
)
```

MaxCrossAxisExtent chọn số cột theo available width. Nhưng `max` không phải minimum; tính card actual. `childAspectRatio` có thể cắt text scale lớn vì height bị ratio khóa. `mainAxisExtent` cũng fixed; thiết kế content/height và stress test.

GridView là scrollable. Nếu page đã scroll, cân nhắc sliver grid hoặc grid nhỏ shrinkWrap/non-scroll, biết chi phí.

## 10. Viewport và lazy building

Viewport chỉ layout/paint vùng thấy và cache extent. `ListView.builder` tạo children theo nhu cầu:

```dart
ListView.builder(
  itemCount: tasks.length,
  itemBuilder: (context, index) {
    final task = tasks[index];
    return TaskTile(key: ValueKey(task.id), task: task);
  },
)
```

`ListView(children: tasks.map(...).toList())` build tất cả; phù hợp list nhỏ. Builder cho dài/dynamic. `itemExtent`, `prototypeItem` có thể tối ưu khi heights biết, nhưng không đặt sai làm cắt content.

Lazy list giữ/recycle element theo viewport semantics; keys quan trọng cho reorder/state. Không giữ BuildContext/item widget reference ngoài lifecycle.

## 11. Một scroll owner

Thiết kế sai:

```dart
SingleChildScrollView(
  child: Column(
    children: [
      Header(),
      ListView.builder(...), // vertical viewport unbounded
    ],
  ),
)
```

Các sửa tùy yêu cầu:

1. Page có header cố định, list scroll: Column + Expanded(ListView).
2. Header và list cùng scroll: CustomScrollView + SliverToBoxAdapter + SliverList.
3. List rất nhỏ: ListView shrinkWrap + never scroll, nhưng build/measure toàn list.

NestedScrollView phù hợp app bar/tab phối hợp phức tạp, không phải giải pháp mặc định. Hai scrollables cùng axis gây gesture/physics/state khó.

Hỏi: user scroll vùng nào? Nội dung nào pinned? List dài bao nhiêu? Trả lời trước chọn widget.

## 12. Sliver là gì

Sliver là portion của scrollable có protocol layout theo scroll offset/remaining paint extent. `CustomScrollView` ghép nhiều slivers:

```dart
CustomScrollView(
  slivers: [
    const SliverAppBar(
      pinned: true,
      title: Text('Dashboard'),
    ),
    SliverToBoxAdapter(child: GreetingHeader()),
    SliverPadding(
      padding: const EdgeInsets.all(16),
      sliver: SliverGrid(...),
    ),
    SliverList.builder(
      itemCount: tasks.length,
      itemBuilder: (_, index) => TaskTile(task: tasks[index]),
    ),
  ],
)
```

Box widget dùng box constraints; sliver dùng sliver constraints/geometry. `SliverToBoxAdapter` cầu nối một box. Không bọc danh sách dài thành một adapter+Column, vì mất lazy benefit.

> [!NOTE]
> **Deep Dive: Hiểu đúng về Sliver**
> 
> "Sliver" trong tiếng Anh nghĩa là "một mảnh cắt mỏng". Trong Flutter, Sliver là một phần của vùng cuộn (`Scrollable area`).
> Điểm khác biệt lớn nhất giữa Box Protocol (như `Container`, `Row`) và Sliver Protocol là cách tính toán. Box chỉ quan tâm đến Width và Height. Còn Sliver quan tâm đến **Scroll Offset** (bạn cuộn được bao nhiêu rồi) và **Paint Extent** (phần hiển thị trên màn hình hiện tại).
> Đó là lý do Sliver có thể làm được những hiệu ứng cuộn mượt mà như `SliverAppBar` (cuộn lên thì thanh tiêu đề thu nhỏ dần rồi biến mất) hay gộp nhiều danh sách (Grid và List) cuộn chung một thanh cuộn mà vẫn giữ được tính năng **Lazy Loading**.

Sliver đáng dùng khi header/grid/list cần cùng một scroll. Với page đơn giản, ListView đủ; đừng tăng complexity không cần.

## 13. SliverAppBar và header behavior

`SliverAppBar` có pinned, floating, snap, expandedHeight/flexibleSpace. Tổ hợp ảnh hưởng scroll:

- pinned: phần toolbar ở lại;
- floating: xuất hiện khi scroll ngược dù chưa về đầu;
- snap: animate fully visible/hidden, thường cần floating;
- stretch: hiệu ứng overscroll theo platform/physics.

Không dùng animation chỉ trang trí; title/action phải accessible, contrast khi collapsed/expanded. Test scroll và finder/position. Với nested tabs, Sliver overlap absorbers/injectors phức tạp; đọc pattern chính thức của version.

## 14. Max width và đọc trên màn hình lớn

Responsive không nghĩa kéo content đầy 4K:

```dart
Center(
  child: ConstrainedBox(
    constraints: const BoxConstraints(maxWidth: 1440),
    child: dashboard,
  ),
)
```

Text line length và panel density cần giới hạn. Background có thể full width, content inner max. Dashboard expanded có rail + max content. Form thường max 600–720.

Desktop còn hover, keyboard, window resize và scrollbars. Adaptive design không chỉ tăng columns. `SelectionArea` cho text, focus traversal/shortcuts tùy app.

## 15. Navigation responsive và state preservation

Compact dùng NavigationBar, expanded dùng NavigationRail. Destination data một nguồn. State selected index ở shell parent chung.

Nếu branch thay toàn subtree:

```dart
return wide
    ? WideShell(key: const ValueKey('wide'), ...)
    : CompactShell(key: const ValueKey('compact'), ...);
```

State bên trong branch có thể mất khi type/key đổi. Nâng state cần giữ (selected tab, controller/data) lên parent hoặc dùng model/controller. Scroll state có PageStorageKey/controller; không dùng GlobalKey mù.

`IndexedStack` giữ tab subtrees nhưng tốn memory; nested navigators giữ stack riêng nhưng phức tạp. Chọn theo yêu cầu Bài 13.

## 16. Text scale và content-driven layout

Text scale lớn làm fixed card heights nguy hiểm. Ưu tiên:

- cho text wrap;
- không fixed height nếu content dynamic;
- chuyển Row→Column/Wrap ở constraint nhỏ;
- test long locale strings;
- giữ touch target;
- scroll thay vì clip.

Không dùng FittedBox để thu mọi text nhỏ; nó đánh bại accessibility. `maxLines/ellipsis` chỉ khi mất thông tin chấp nhận và có cách xem đầy đủ. Metric value có thể maxLines 1, label wrap hai dòng; design contract rõ.

TextScaler API thay đổi theo Flutter versions; dùng API hiện hành và test, không hard-code `textScaleFactor` deprecated nếu analyzer cảnh báo.

## 17. Orientation, keyboard và view insets

Orientation change là constraint change; layout builder rebuild. Không lưu “isLandscape” state thủ công. Form keyboard tạo `viewInsets.bottom`; Scaffold thường resize body. Dashboard ít keyboard nhưng search field/desktop resize cần test.

SafeArea áp dụng system padding; không cộng padding hai lần nếu Scaffold/AppBar đã xử lý. `MediaQuery.removePadding` dùng có lý do trong nested scroll.

Foldable/display features có thể chia vùng; app nâng cao đọc display features. Mốc học này ưu tiên window constraints, không giả định physical device.

## 18. ScrollController và lifecycle

```dart
class _PageState extends State<Page> {
  final _scrollController = ScrollController();

  @override
  void dispose() {
    _scrollController.dispose();
    super.dispose();
  }
}
```

Dùng controller để đọc/điều khiển offset, pagination, “về đầu”. Không tạo trong build. Listener thêm thì remove/dispose. `hasClients` trước animate nếu lifecycle chưa attach.

Pagination listener cần guard loading/end/retry và threshold; scroll callback có thể gọi nhiều lần. Không setState mỗi pixel nếu không cần; dùng NotificationListener/ValueListenable/animation thích hợp.

PrimaryScrollController có thể được Scaffold cung cấp; nested scrolls cần tránh nhiều primary cùng scope.

## 19. Empty, loading và error cũng là layout

Dashboard section phải có loading/data/empty/error. Placeholder không được fixed height quá thấp cho error dài. Refresh giữ data cũ có progress nhỏ để layout không nhảy.

List empty trong CustomScrollView dùng `SliverFillRemaining(hasScrollBody: false, child: EmptyView())` để căn giữa và vẫn pull refresh tùy setup. Error có retry touch target/semantics.

Skeleton phải gần kích thước data, tôn trọng reduced motion. Không chạy shimmer vô hạn trong tests/golden mà không kiểm soát.

## 20. Lỗi layout thường gặp và cách đọc

**RenderFlex overflow:** child total > constraint. Xác định axis/constraints; Flexible/wrap/scroll/redesign.

**Viewport unbounded:** scrollable trong parent không cấp max theo trục. Expanded hoặc một sliver/scroll owner.

**RenderBox was not laid out:** thường là hậu quả lỗi constraint trước; đọc error đầu tiên, không dòng cuối.

**ParentDataWidget Expanded/Positioned sai:** đặt dưới non-Flex/non-Stack.

**shrinkWrap chậm:** mỗi frame đo nhiều children. Dùng sliver/lazy single scroll.

**State reset khi resize:** state nằm trong branch bị thay. Lift state/controller/key đúng.

**ScrollController attached to multiple scroll views:** controller dùng cho nhiều scrollables đồng thời. Mỗi controller một position trừ use case hỗ trợ rõ.

**AspectRatio overflow text:** main extent không đáp ứng content. Content-driven/breakpoint.

## 21. Hiệu năng danh sách và hình ảnh

Builder/sliver lazy là nền. Stable keys, const subtrees, tránh work nặng trong item build. Image có cache dimensions phù hợp; không decode ảnh 4K cho thumbnail. `cacheWidth/cacheHeight` cân nhắc device pixels.

`addAutomaticKeepAlives`, repaint boundaries, semantic indexes có defaults trong delegates; thay chỉ khi profile. KeepAlive quá nhiều list items tăng memory. `AutomaticKeepAliveClientMixin` cần super.build và wantKeepAlive, nhưng không dùng mọi item.

Profile bằng DevTools: frame chart, rebuilds, raster. Đừng kết luận “Sliver nhanh hơn ListView” chung chung—ListView chính là sliver composition tiện ích.

## 22. Kiểm thử đa viewport

Test matrix 320, 600 boundary, 1024 boundary, 1440; text scale lớn; long data. Finder keys cho layout branches:

```dart
expect(find.byKey(const ValueKey('compact-dashboard')), findsOneWidget);
```

Sau pump, `tester.takeException()` phải null. Scroll:

```dart
await tester.scrollUntilVisible(
  find.text('Công việc cuối'),
  300,
  scrollable: find.byType(Scrollable).first,
);
```

Reset test view trong tearDown. Test structure (NavigationRail vs NavigationBar), number/placement, callbacks, empty/error; golden tests bổ sung visual. Boundary tests quan trọng hơn chỉ phone/tablet center values.

## 23. Hình minh họa và câu hỏi có đáp án

Hình đề xuất:

1. Compact/medium/expanded wireframes với cùng components.
2. Breakpoint calculation từ card min width + gaps + padding.
3. One scroll owner: sai nested vs CustomScrollView slivers.
4. Viewport lazy: visible/cache/unbuilt items.
5. Sliver protocol timeline theo scroll offset.

Câu hỏi:

1. Responsive khác adaptive? Co giãn vs đổi pattern/composition phù hợp môi trường.
2. Breakpoint lấy từ đâu? Minimum content/layout needs, không device name.
3. LayoutBuilder vs MediaQuery? Local constraints vs window/environment.
4. Vì sao shrinkWrap tốn? Phải đo/build nhiều/all children để biết extent.
5. Khi dùng CustomScrollView? Nhiều vùng khác loại cần cùng scroll/lazy.
6. SliverToBoxAdapter dùng gì? Đưa một box widget vào sliver list.
7. Grid fixed count vs max extent? Số cột explicit vs tự chọn theo max cell extent.
8. Text scale overflow sửa thế nào? Flexible/wrap/content height/change layout, không disable scale.
9. State mất qua breakpoint vì sao? Element subtree type/key bị thay; state owner quá thấp.
10. ListView.builder có xây tất cả item? Không, lazy theo viewport/cache.

## 24. Bài tập bốn mức và kết nối Lab 10

### Mức 1 — Nhận biết

Chọn Row/Wrap/Grid/List/Sliver cho 15 tình huống; tính card width ở bốn viewport; chẩn đoán năm unbounded errors.

### Mức 2 — Vận dụng

Xây metrics grid chuyển 1/2/4 cột theo minimum width, test boundaries và text scale 2.0.

### Mức 3 — Phân tích

Refactor dashboard SingleChildScrollView + nested ListViews thành CustomScrollView; so complexity, lazy building và scroll behavior.

### Mức 4 — Sáng tạo

Thiết kế adaptive shell phone/tablet/desktop, master-detail, keyboard, state preservation và sliver dashboard. Viết breakpoint rationale, accessibility/performance/test plan.

### Kết nối Lab 10

Lab 10 xây dashboard compact/medium/expanded, grid, two panels, navigation và states. Trước lab, tính minimum widths; trong lab, mọi breakpoint cần test ngay hai phía và mọi scrollable phải có owner được ghi rõ.
