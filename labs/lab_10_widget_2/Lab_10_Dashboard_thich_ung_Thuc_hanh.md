# Lab 10 — Xây dashboard thích ứng bằng constraints và layout widgets

## 1. Bối cảnh và sản phẩm

Màn hình hồ sơ ở Lab 09 chủ yếu là một cột. Dashboard của Student Life Companion phức tạp hơn: thẻ tổng quan, lịch hôm nay, công việc sắp đến và thao tác nhanh phải bố trí tốt trên điện thoại dọc, ngang, tablet và cửa sổ web. Nếu chỉ dựa vào width thiết bị hoặc gán kích thước cứng, card sẽ quá hẹp, khoảng trống quá lớn hoặc overflow.

Bạn sẽ xây dashboard **adaptive theo constraints**. Cùng dữ liệu và component, layout chuyển từ một cột sang hai vùng, grid đổi số cột dựa trên độ rộng khả dụng, navigation đổi dạng ở breakpoint và text scale lớn vẫn sử dụng được.

Bàn giao:

- model dữ liệu demo và component dashboard;
- `DashboardPage` có compact/medium/expanded layout;
- grid card tự thích ứng, không magic device check;
- empty/loading/error variants cho ít nhất một section;
- widget tests ở nhiều viewport và text scale;
- bảng breakpoint, ảnh bằng chứng, nhật ký constraint.

## 2. Mục tiêu và quality gate

Sau lab, người học phải dùng được `LayoutBuilder`, `MediaQuery`, `Flex`, `Wrap`, `GridView`, `SliverGridDelegate`; phân biệt adaptive (đổi bố cục) với responsive (co giãn); hiểu bounded/unbounded constraints; chọn breakpoint từ nhu cầu nội dung; và test layout bằng cấu trúc/hành vi thay vì chỉ nhìn ảnh.

Quality gate:

- không rẽ nhánh theo tên model thiết bị hoặc orientation đơn thuần;
- breakpoint được đặt tên và có lý do;
- không dùng width/height cứng cho nội dung động;
- nested scrolling có chủ ý, không lỗi unbounded height;
- compact 320 px, tablet 800 px và expanded 1200 px đều không overflow;
- text scale 2.0, empty/error vẫn dùng được;
- analyzer/tests xanh.

## 3. Phân tích nội dung và chọn breakpoint

Wireframe compact:

```text
AppBar
[Greeting]
[Summary cards: 2 columns]
[Today's schedule]
[Upcoming tasks]
[Quick actions wrap]
Bottom navigation
```

Expanded:

```text
NavigationRail | Greeting + summary grid
               | ┌ schedule ─┬ tasks ────┐
               | └───────────┴───────────┘
               | quick actions
```

Đặt breakpoint dựa trên minimum comfortable widths. Ví dụ:

```dart
abstract final class AppBreakpoints {
  static const compact = 600.0;
  static const expanded = 1024.0;
}
```

`width < 600`: compact; `600–1023`: medium; `>=1024`: expanded. Đây là khởi điểm, không phải chuẩn universal. Nếu sidebar 80 px + hai panel tối thiểu 420 px cần hơn 920 px, breakpoint phải phản ánh phép tính này.

## 4. Checkpoint 1 — Component và dữ liệu độc lập layout

Tạo các model nhỏ: `DashboardMetric`, `ScheduleItem`, `TaskPreview`, `QuickAction`. Component nhận data qua constructor:

- `MetricCard(metric)`;
- `ScheduleSection(items)`;
- `UpcomingTaskSection(state)`;
- `QuickActions(actions)`.

Không để component tự đọc `MediaQuery` nếu chỉ parent cần quyết định bố cục lớn. Component nên thích ứng bên trong constraint được cấp, nhưng tránh mỗi node tự có breakpoint khác nhau.

`MetricCard` không đặt width; grid parent quyết định. Card dùng `FittedBox` rất hạn chế—nó có thể thu nhỏ text khó đọc. Ưu tiên wrap, maxLines hợp lý và layout thay đổi.

Test từng component với dữ liệu dài/rỗng. Điểm dừng: render component trong `SizedBox(width: 280)` và `500` đều không lỗi.

## 5. Checkpoint 2 — LayoutBuilder và ba nhánh bố cục

Trong body:

```dart
LayoutBuilder(
  builder: (context, constraints) {
    final width = constraints.maxWidth;
    if (width >= AppBreakpoints.expanded) {
      return ExpandedDashboard(...);
    }
    if (width >= AppBreakpoints.compact) {
      return MediumDashboard(...);
    }
    return CompactDashboard(...);
  },
)
```

Dùng `constraints.maxWidth`, không chỉ `MediaQuery.sizeOf(context).width`, vì page có thể nằm cạnh navigation rail hoặc trong split view và nhận width nhỏ hơn cửa sổ.

Ba widget layout tái sử dụng cùng section components. Không copy toàn bộ card markup vào từng nhánh. Compact là `CustomScrollView`/list một cột; medium có grid rộng hơn; expanded dùng Row/Flex cho main panels.

Widget tests đặt viewport ngay dưới/trên breakpoint (599, 600, 1023, 1024) và tìm key `compact-dashboard`, `medium-dashboard`, `expanded-dashboard`.

Điểm dừng: chỉ đúng một nhánh tồn tại; breakpoint boundary không mơ hồ.

## 6. Checkpoint 3 — Summary grid theo độ rộng khả dụng

Với số card cố định, dùng `GridView.builder`/`SliverGrid`. Compact hai cột nếu minimum card width cho phép; ở 320 px sau padding/gap, mỗi card khoảng 138 px—hãy kiểm tra nội dung. Có thể chuyển một cột khi text scale lớn.

Hai chiến lược:

```dart
SliverGridDelegateWithFixedCrossAxisCount(
  crossAxisCount: columns,
  crossAxisSpacing: 12,
  mainAxisSpacing: 12,
  childAspectRatio: aspectRatio,
)
```

hoặc:

```dart
SliverGridDelegateWithMaxCrossAxisExtent(
  maxCrossAxisExtent: 260,
  crossAxisSpacing: 12,
  mainAxisSpacing: 12,
  mainAxisExtent: 132,
)
```

`MaxCrossAxisExtent` tự chọn số cột nhưng vẫn cần kiểm tra card width nhỏ nhất. Tránh aspect ratio quá cứng khi text scale đổi; `mainAxisExtent` đủ lớn hoặc component co giãn tốt.

Nếu grid nằm trong `CustomScrollView`, dùng `SliverGrid`. Nếu nằm trong `SingleChildScrollView`, grid con thường cần `shrinkWrap: true` và `NeverScrollableScrollPhysics`, nhưng cách này tốn layout với danh sách lớn. Dashboard ít card có thể chấp nhận; ghi trade-off.

Điểm dừng: không có hai scroll views cùng tranh gesture theo một trục.

## 7. Checkpoint 4 — Hai panel bằng Flex

Expanded layout:

```dart
Row(
  crossAxisAlignment: CrossAxisAlignment.start,
  children: [
    Expanded(flex: 3, child: ScheduleSection(...)),
    const SizedBox(width: 16),
    Expanded(flex: 2, child: UpcomingTaskSection(...)),
  ],
)
```

Ở medium, có thể dùng một cột hoặc Row 1:1 tùy minimum width. Đừng đặt `width: 600` cho panel. Child phải được `Expanded/Flexible` để Row phân phối bounded width.

Nếu section có list, trong page scroll tổng, render số item giới hạn và nút “Xem tất cả” thay nested list dài. Nếu panel cần scroll độc lập ở desktop, phải cấp height bounded và thiết kế gesture/focus rõ.

Test title dài, 0 item, 10 item (chỉ preview N item) và text scale 2.0. Điểm dừng: hai panel thẳng hàng ở expanded, chuyển dọc ở compact.

## 8. Checkpoint 5 — Navigation thích ứng

Compact dùng `NavigationBar` dưới; expanded dùng `NavigationRail` bên trái; medium có thể chọn rail thu gọn hoặc bottom bar. Tách destination data một nguồn để label/icon không lệch:

```dart
const destinations = <AppDestination>[
  AppDestination(label: 'Trang chủ', icon: Icons.home_outlined),
  AppDestination(label: 'Công việc', icon: Icons.task_outlined),
  AppDestination(label: 'Hồ sơ', icon: Icons.person_outline),
];
```

State selected index thuộc shell, không phải từng destination. Lab có thể chỉ đổi body demo; navigation routing đầy đủ ở Bài 13.

Widget test tap destination ở compact và expanded, kiểm tra selected index/body. Semantics label phải giống nhau giữa hai dạng.

Điểm dừng: chuyển breakpoint không làm mất selection trong cùng stateful shell; nếu key/rebuild làm reset, đặt state ở parent chung.

## 9. Checkpoint 6 — Loading, empty và error trong section

Dashboard không phải lúc nào có dữ liệu. Mô hình `UpcomingTaskState` sealed hoặc enum + data. `UpcomingTaskSection` render:

- loading: skeleton/progress có semantic label;
- data: preview list;
- empty: thông điệp + action tạo task;
- error: thông điệp + retry.

Giữ kích thước section tương đối ổn để layout không nhảy quá mạnh, nhưng không đặt fixed height làm cắt text. Error message dài phải wrap.

Test mọi state ở compact và ít nhất error ở expanded. Retry callback được gọi đúng một lần. Không dùng spinner vô hạn trong golden mà không settle strategy.

Điểm dừng: empty không bị xem là error; action luôn có touch target/tooltip phù hợp.

## 10. Checkpoint 7 — Text scale, insets và scroll position

Dùng `MediaQuery.textScalerOf(context)` hoặc test wrapper để kiểm tra scale 2.0. Nếu metrics grid quá chật, tính column count dựa trên cả width và nhu cầu nội dung, hoặc chuyển card layout. Không vô hiệu hóa text scaling.

Tôn trọng `SafeArea`. Với keyboard không phải trọng tâm dashboard nhưng cửa sổ resize/web là bắt buộc. Dùng max content width, ví dụ 1440, để line length/panel không kéo vô tận:

```dart
Center(
  child: ConstrainedBox(
    constraints: const BoxConstraints(maxWidth: 1440),
    child: dashboard,
  ),
)
```

Nếu chuyển layout do resize, scroll position có thể reset khi thay subtree. Dùng cùng `PageStorageKey` hoặc giữ scroll controller ở parent nếu yêu cầu. Viết một test/ghi chú về hành vi mong muốn.

Điểm dừng: resize qua breakpoint không crash, selection giữ; scroll behavior được xác định.

## 11. Ma trận kiểm thử tự động

| Viewport | Mong đợi |
|---:|---|
| 320×568 | compact, scroll, không overflow |
| 599×800 | compact boundary |
| 600×800 | medium boundary |
| 800×900 | medium, grid/panels đúng |
| 1023×900 | medium boundary |
| 1024×900 | expanded, rail + two panels |
| 1440×1000 | max width, không kéo quá rộng |
| 320 + text 2.0 | accessible layout, không overflow |

Test thêm navigation selection, retry callback, empty state và long text. Sau mỗi pump, kiểm tra `tester.takeException()` là null. Reset viewport trong teardown.

Không assert pixel exact cho behavioral layout; finder key/loại navigation/số cột hoặc vị trí tương đối phù hợp hơn. Golden tests là mở rộng để bắt visual regression.

## 12. Kiểm thử thủ công và bằng chứng

Chạy emulator phone, tablet hoặc resize desktop/web. Dùng Flutter Inspector bật debug paint nếu cần. Chụp compact, medium, expanded và text-scale/dark. Với mỗi ảnh ghi viewport, device pixel ratio và state dữ liệu.

Thử:

- chuỗi tiếng Việt dài;
- 0/1/nhiều schedule items;
- lỗi section;
- rotate/resize liên tục;
- keyboard navigation trên desktop/web;
- contrast light/dark.

Điểm dừng: không chỉ ảnh happy path; có ít nhất một empty/error và một accessibility stress case.

## 13. Lỗi thường gặp

**Dùng `MediaQuery` sai scope:** lấy width cửa sổ trong child nằm cạnh rail. Dùng LayoutBuilder tại vùng cần layout.

**Vertical viewport was given unbounded height:** list/grid trong Column không có Expanded hoặc trong scroll view lồng. Chọn một scroll owner.

**ShrinkWrap ở list lớn:** layout toàn bộ item, giảm hiệu năng. Dùng sliver hoặc preview giới hạn.

**Breakpoint theo orientation:** tablet portrait vẫn rộng hơn phone landscape. Dựa vào available width/content.

**Aspect ratio làm cắt text:** card height bị khóa. Tăng extent hoặc thiết kế nội dung linh hoạt.

**Copy markup ba layout:** sửa component phải sửa ba nơi. Tái sử dụng section, chỉ thay composition.

**Resize reset state:** state nằm trong subtree bị thay. Nâng state lên shell chung/key phù hợp.

Nhật ký ít nhất bốn lỗi, trong đó hai lỗi phải giải thích constraints từ parent tới child.

## 14. Thử thách mở rộng

Chọn ít nhất hai:

1. custom `SliverPersistentHeader` cho greeting;
2. reorderable dashboard ở expanded;
3. keyboard shortcuts/focus traversal;
4. golden tests cho ba breakpoints;
5. animation chuyển layout tôn trọng reduced motion;
6. grid algorithm dựa minimum card width và text scaler;
7. drag-resizable split panels;
8. đo build/layout bằng DevTools và tối ưu hotspot.

Mở rộng phải có test/ảnh/đo đạc; animation không được làm mất semantics hoặc state.

## 15. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Component/data tách khỏi layout | 10 |
| Breakpoint có lý do, dùng constraints | 15 |
| Compact/medium/expanded composition | 20 |
| Grid/Flex/scroll đúng, không overflow | 20 |
| Navigation và state qua resize | 10 |
| Loading/empty/error/accessibility | 10 |
| Multi-viewport widget tests | 10 |
| README, ảnh, nhật ký | 3 |
| Hai mở rộng | 2 |
| **Tổng** | **100** |

Điểm liệt: overflow ở viewport bắt buộc; nested scroll lỗi; hoặc ba layout copy toàn bộ business/content markup.

## 16. Gợi ý đáp án, bảo vệ và nộp bài

Breakpoint khác mẫu được chấp nhận nếu có phép tính/content evidence. `CustomScrollView` + slivers phù hợp một scroll owner; `SingleChildScrollView` + shrink-wrapped grid chấp nhận cho dashboard rất nhỏ nếu giải thích cost. NavigationRail có thể xuất hiện từ medium nếu content còn đủ width.

Câu hỏi bảo vệ:

1. Vì sao LayoutBuilder đáng tin hơn device name?
2. Constraint gây lỗi unbounded của bạn đi qua những widget nào?
3. Khi nào dùng Wrap thay Row/Grid?
4. Breakpoint được suy ra từ minimum width nào?
5. State nào phải sống trên các layout branches?

Nộp source/test, bảng breakpoint, wireframe ba mức, ảnh, README và nhật ký.

Checklist:

- [ ] Dùng constraints khả dụng, không model thiết bị.
- [ ] Breakpoint boundary có test.
- [ ] Một nguồn component/data cho cả ba layout.
- [ ] Grid/panels/scroll không overflow hoặc unbounded.
- [ ] Navigation selection giữ qua resize.
- [ ] Loading/data/empty/error hoạt động.
- [ ] Text scale 2.0 và dữ liệu dài được kiểm tra.
- [ ] Analyzer/tests xanh; có hai mở rộng.

Lab hoàn thành khi dashboard thích ứng theo nhu cầu nội dung và có bằng chứng ở biên, không chỉ khi nó trông đẹp trên emulator mặc định.
