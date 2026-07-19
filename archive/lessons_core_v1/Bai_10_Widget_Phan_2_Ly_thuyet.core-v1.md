# BÀI 10 – WIDGET CĂN BẢN, PHẦN 2: BỐ CỤC VÀ CONSTRAINTS

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | Widget nội dung/hộp/theme Bài 09 |
| Công cụ | Flutter Inspector/Layout Explorer, widget tests |
| Sản phẩm | Dashboard thích ứng màn hình hẹp/rộng, không overflow tại viewport yêu cầu |
| Vị trí | Giải thích layout trước danh sách cuộn Bài 11 và form Bài 12 |

## 2. CÂU CHUYỆN MỞ ĐẦU

Ba thẻ “Công việc–Chi tiêu–Lịch học” nằm đẹp trên laptop. An mở điện thoại 360 px,
Flutter hiện sọc vàng/đen: “A RenderFlex overflowed by 86 pixels”. Nhóm giảm font
cho vừa, nhưng khi bật chữ lớn lỗi quay lại. Sửa triệu chứng bằng số cứng không giải
quy tắc layout.

Flutter layout là cuộc thương lượng: parent cho giới hạn, child chọn kích thước, parent
đặt vị trí. Hiểu constraints giúp chọn Row/Column/Flex/Wrap và breakpoint theo không
gian. Cuối bài, cùng nội dung xếp dọc khi hẹp, ngang/lưới khi rộng.

## 3. MỤC TIÊU

- Nhận biết Row, Column, Stack, Expanded, Flexible, Spacer, Wrap, SafeArea, MediaQuery,
  LayoutBuilder và constraints.
- Giải thích “constraints xuống, size lên, parent đặt vị trí”.
- Áp dụng Flex, alignment, responsive breakpoint và giới hạn chiều rộng.
- Phân tích overflow/unbounded constraints bằng log/Inspector.
- Tạo/test dashboard tại nhiều viewport/text scale.

## 4. BẢN ĐỒ KIẾN THỨC

```text
Parent constraints(min/max width/height)
 → Child chooses permitted size
 → Parent positions child

Một trục: Row/Column + Expanded/Flexible/Spacer
Tự xuống dòng: Wrap
Chồng lớp: Stack/Positioned
Thích ứng: LayoutBuilder/MediaQuery
Vùng hệ thống: SafeArea
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
Row(children: [
  DashboardCard(title: 'Công việc cần hoàn thành trong tuần'),
  DashboardCard(title: 'Chi tiêu'),
  DashboardCard(title: 'Lịch học'),
])
```

Row cho non-flex children tự lấy chiều rộng theo nội dung; tổng vượt maxWidth. Không
có phép co/chuyển dòng. Cần hỏi: child nào được co, nội dung có thể xuống hàng hay
cả bố cục phải đổi theo width?

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Box constraints

Constraints gồm min/max width/height. Tight: min=max; loose: khoảng lựa chọn. Child
không thể chọn ngoài giới hạn. `double.infinity` không tạo vô hạn thật nếu parent
không cho; trong unbounded axis, yêu cầu infinity gây lỗi.

Ví dụ Center thường cho loose constraints; SizedBox.expand tight; ListView cho child
unbounded theo scroll direction. Dùng Inspector xem size/constraints thay phỏng đoán.

### 6.2. Row và Column

Row đặt child ngang, Column dọc. `mainAxisAlignment` phân bố trên trục chính;
`crossAxisAlignment` trục chéo. `mainAxisSize.min` co theo children nếu constraints
cho phép. Không nhầm `center` hai trục.

Text trong Row cần constraint chiều rộng để wrap/ellipsis. Bọc vùng text Expanded/
Flexible, không bọc toàn Row trong SingleChildScrollView ngang nếu UX không cần scroll.

### 6.3. Expanded, Flexible và Spacer

Expanded = Flexible fit tight: nhận phần không gian flex được phân và lấp đầy. Flexible
fit loose: được tối đa phần đó nhưng có thể nhỏ hơn. `flex` chia tỷ lệ. Spacer là
Expanded của khoảng trống.

Expanded chỉ hợp descendant của Flex theo đường widget phù hợp; đặt trong Stack/
ListView sai gây ParentData/unbounded. Không dùng Expanded trong Column nằm trong
vertical scroll unbounded.

### 6.4. Wrap

Wrap đặt items theo run và chuyển dòng khi hết chỗ; phù hợp chips/actions/cards có
kích thước tự nhiên. `spacing` giữa item, `runSpacing` giữa hàng. Wrap không virtualize
danh sách dài và không thay responsive grid khi cần cột bằng nhau.

### 6.5. Stack và Positioned

Stack chồng children; non-positioned quyết size, positioned bám cạnh. Phù hợp badge/
overlay, không để xây form/layout thường vì chồng khi text scale/locale đổi. Clip
behavior và semantics order cần kiểm tra. Positioned phải ở đúng Stack parent data.

### 6.6. SafeArea

SafeArea dùng MediaQuery padding để tránh notch/status/navigation bar. Không bọc lặp
nhiều lớp vô cớ vì padding có thể tích lũy tùy cấu trúc. Scaffold/AppBar đã xử lý
một số vùng; test thiết bị thực/emulator.

### 6.7. MediaQuery

Cho size, padding, textScaler, brightness, orientation và accessibility. Dùng khi
quyết định dựa toàn cửa sổ/hệ thống. Không lưu size một lần trong initState; window
có thể resize/rotate. `MediaQuery.sizeOf(context)` giảm rebuild dependency cụ thể.

### 6.8. LayoutBuilder

Builder nhận constraints tại vị trí widget, phù hợp component nằm panel chứ không
toàn màn hình:

```dart
LayoutBuilder(builder: (context, constraints) {
  return constraints.maxWidth >= 600
      ? Row(children: cards.map((c) => Expanded(child: c)).toList())
      : Column(children: cards);
});
```

Breakpoint 600 là quyết định nội dung: nơi ba card còn đọc tốt. Đừng gọi phone/tablet
như chân lý; test quanh 599/600/601.

### 6.9. Responsive và adaptive

Responsive thay bố cục theo không gian; adaptive thay component/hành vi theo platform/
context. Bài này responsive. Giới hạn maxWidth trên màn hình rất rộng giúp dòng text
không quá dài. Có thể dùng Center→ConstrainedBox(maxWidth:1200).

### 6.10. Overflow

Sọc overflow là debug signal; log cho trục/pixel. Quy trình: tìm RenderFlex→xem trục
→ constraints parent→child lớn nào→chọn co/wrap/reflow/scroll đúng ý nghĩa. Không
che bằng ClipRect nếu nội dung bắt buộc. Không giảm font dưới chuẩn accessibility.

### 6.11. Unbounded constraints và scroll

Scrollable cho child không giới hạn theo trục cuộn. Column trong SingleChildScrollView
không thể chứa Expanded theo chiều dọc vì “phần còn lại” là vô hạn. Danh sách dài
dùng ListView Bài 11; nội dung ngắn có thể scroll với Column không Expanded.

### 6.12. Responsive testing

Widget test đặt surface size, pump, kiểm tra `tester.takeException()` null và widget
layout mong muốn. Test text scale, orientation và tên dài. Screenshot chỉ bằng chứng
trực quan, không thay assertions/log.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
class DashboardLayout extends StatelessWidget {
  const DashboardLayout({required this.cards, super.key});
  final List<Widget> cards;

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, constraints) {
        if (constraints.maxWidth < 600) {
          return Column(
            children: [for (final card in cards) Padding(
              padding: const EdgeInsets.only(bottom: 12), child: card)],
          );
        }
        return Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [for (final card in cards) Expanded(child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 6), child: card))],
        );
      },
    );
  }
}
```

Constraints cục bộ quyết branch; Expanded chỉ ở Row; spacing không hard-code width.

## 8. VÍ DỤ HƯỚNG DẪN

Tái hiện overflow; dùng Expanded cho text; Wrap chips; LayoutBuilder đổi card layout;
Stack badge; SafeArea/maxWidth; test 360/599/600/800 và scale 1.5. Mỗi thay đổi giải
thích nguyên nhân, không chỉ “hết sọc”.

## 9. PHÂN TÍCH MÃ

Window→parent width→LayoutBuilder constraints→branch→Flex constraints→card size→
Text layout. Resize gọi builder lại; data không đổi. At 599 Column; 600 Row. Nếu
Row card minimum content vẫn quá lớn, breakpoint hoặc thiết kế card phải đổi.

## 10. SO SÁNH

| Nhu cầu | Chọn | Không mặc định chọn |
|---|---|---|
| chia phần còn lại | Expanded/Flexible | width tính tay |
| chips xuống dòng | Wrap | Row overflow/scroll ngang |
| badge chồng | Stack | Stack cho toàn form |
| component theo panel | LayoutBuilder | screen MediaQuery |
| dữ liệu hệ thống/window | MediaQuery | cache size initState |
| nội dung dài | đúng scroll widget | clip/giảm font |

## 11. LỖI THƯỜNG GẶP

RenderFlex overflow; unbounded height; Incorrect use of ParentDataWidget do Expanded
sai parent; Positioned ngoài Stack; nested SafeArea/padding; breakpoint theo device
name; fixed width đẹp một máy; Stack che text; test chỉ một viewport.

## 12. GHI NHỚ

Constraints xuống, size lên, parent đặt; Flex cần bounded remaining space; Wrap tự
xuống run; Stack chỉ chồng thật; responsive theo available space; overflow là dữ liệu
chẩn đoán; accessibility có thể thay kích thước nội dung.

## 13. CÂU HỎI

1. Expanded trong vertical scroll vì sao lỗi? **Remaining height unbounded.**
2. Wrap khác Row? **Có nhiều run.**
3. LayoutBuilder width là gì? **Constraints tại vị trí, không luôn screen.**
4. Clip có sửa overflow? **Chỉ che; có thể mất nội dung.**
5. Flexible loose có buộc lấp đầy? **Không.**
6. Test quanh breakpoint vì sao? **Bắt off-by-one/branch.**

## 14. BÀI TẬP BỐN MỨC

Sửa Row text; Wrap tags; dashboard hai layout; mở rộng ba breakpoint, RTL, scale2,
maxWidth, widget tests; phân tích một lỗi unbounded có stack trace.

## 15. KẾT NỐI BÀI TIẾP THEO

Dashboard thích ứng nhưng 200 nhiệm vụ trong Column được tạo cùng lúc và không cuộn
đúng. Bài 11 chọn ListView/GridView/lazy builder và empty state.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Constraints arrows; before/after overflow; breakpoint snapshots; Flex allocation.
Tự học bằng Inspector: ghi constraints/size của ba widget. Sẵn sàng khi giải thích
được nguyên nhân overflow thay vì chỉ đưa một wrapper làm sọc biến mất.
