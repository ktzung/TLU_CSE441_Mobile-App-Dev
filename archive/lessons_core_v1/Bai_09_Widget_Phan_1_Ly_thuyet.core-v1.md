# BÀI 09 – WIDGET CĂN BẢN, PHẦN 1: NỘI DUNG VÀ HỘP

## 1. THÔNG TIN BÀI HỌC

| Nội dung | Thông tin |
|---|---|
| Thời lượng | 120 phút lý thuyết, 180 phút lab, 3 giờ tự học |
| Tiên quyết | Widget tree Bài 01; state/kiến trúc Bài 08 |
| Công cụ | Flutter 3.44.x, Widget Inspector, flutter_test |
| Sản phẩm | Màn hình hồ sơ sinh viên có theme, thẻ thông tin và accessibility cơ bản |
| Vị trí | Xây từ vựng UI; Bài 10 dùng chúng trong layout/constraints |

## 2. CÂU CHUYỆN MỞ ĐẦU

Ứng dụng đã tách file sạch, nhưng màn hình hồ sơ chỉ có năm dòng Text cùng cỡ. Chi
không biết đâu là tên, đâu là thông tin phụ; nút sửa chỉ là icon không tooltip; ảnh
lỗi làm mất cả vùng đầu trang. Kiến trúc tốt không tự tạo trải nghiệm tốt.

Nhóm cần biến thông tin thành cấu trúc thị giác: tiêu đề, avatar, thẻ, khoảng cách,
hành động và theme. Mỗi widget phải giải quyết một nhu cầu, không phải trang trí.
Cuối bài, mockup hồ sơ được ánh xạ rõ vào widget tree và vẫn đọc được khi không có ảnh.

## 3. MỤC TIÊU

- Nhận biết Text, Icon, Image, Container, SizedBox, Padding, Center, Align, Card,
  ListTile, Divider, button, AppBar và Theme.
- Giải thích parent/child, composition, const và sự khác nhau content/layout/style.
- Áp dụng typography, color scheme, spacing, asset/network image và fallback.
- Phân tích widget tree, semantics, contrast và lỗi asset.
- Tạo reusable profile widgets có test văn bản/callback.

## 4. BẢN ĐỒ KIẾN THỨC

```text
Nội dung → Text / Icon / Image
Khoảng cách/kích thước → Padding / SizedBox
Vị trí đơn giản → Center / Align
Hộp/trang trí → DecoratedBox / Container
Nhóm có ý nghĩa → Card / ListTile / Divider
Hành động → Filled/Outlined/Text/IconButton
Nhất quán toàn app → ThemeData / ColorScheme / TextTheme
```

## 5. TÌNH HUỐNG CÓ VẤN ĐỀ

```dart
Column(children: [
  Text('An Nguyễn'),
  Text('Công nghệ thông tin'),
  Text('3 nhiệm vụ'),
  Icon(Icons.edit),
])
```

Icon không tương tác; mọi Text cùng vai trò; không spacing; Column có thể sát cạnh;
không semantic label cho hành động. Ta không sửa bằng bọc mỗi thứ trong Container.
Trước hết xác định ý nghĩa và widget nhỏ nhất diễn tả ý đó.

## 6. KHÁM PHÁ KIẾN THỨC

### 6.1. Composition và widget tree

Flutter xây UI bằng ghép widget nhỏ. Parent truyền constraints/cấu hình; child trả
kích thước; parent đặt vị trí (Bài 10 đào sâu). Widget immutable là mô tả; framework
quản element/render object. Tách tree theo ý nghĩa giúp debug Inspector.

### 6.2. Text và typography

```dart
Text(
  student.name,
  style: Theme.of(context).textTheme.headlineSmall,
  textAlign: TextAlign.center,
  maxLines: 2,
  overflow: TextOverflow.ellipsis,
)
```

Text nhận String; style từ theme giữ nhất quán. `maxLines/overflow` là quyết định UX,
không mặc định cắt tên quan trọng. Không hard-code fontSize ở mọi nơi. TextSpan/
RichText dành nhiều style trong một đoạn; tránh nếu nhiều Text đơn giản rõ hơn.

### 6.3. Icon và IconButton

`Icon` chỉ hiển thị; `IconButton` có hit target/callback/tooltip. Icon không phải lúc
nào cũng tự giải nghĩa; thêm label hoặc tooltip. Màu nên lấy ColorScheme và đủ tương
phản. Nếu decorative, semantics có thể exclude; nếu mang thông tin, cung cấp label.

### 6.4. Image

`Image.asset`, `Image.network`, `Image.memory` khác nguồn. Asset phải khai báo pubspec,
đường dẫn/case đúng. Quy định width/height/fit tránh layout nhảy. Network image cần
loading/error fallback và alt/semanticLabel khi mang thông tin. Không dùng ảnh thật
chứa dữ liệu cá nhân trong học liệu.

```dart
ClipOval(
  child: Image.network(
    url,
    width: 88,
    height: 88,
    fit: BoxFit.cover,
    errorBuilder: (_, _, _) => const CircleAvatar(
      radius: 44,
      child: Icon(Icons.person, size: 44),
    ),
  ),
)
```

### 6.5. Padding và SizedBox

Padding tạo khoảng **bên trong quanh child**; SizedBox tạo khoảng trống hoặc kích
thước rõ. Margin không phải widget riêng; thường Padding quanh widget. Dùng hệ spacing
8/12/16/24 thay số ngẫu nhiên. Không dùng nhiều SizedBox để “đẩy” layout thay Spacer/
alignment phù hợp (Bài 10).

### 6.6. Center và Align

Center là Align alignment.center. Align đặt child trong không gian nó nhận. Nếu parent
không cho thêm không gian, Align không tạo phép màu. `widthFactor/heightFactor` đổi
cách Align tự lấy kích thước—chỉ dùng khi hiểu constraints.

### 6.7. Container

Container là convenience kết hợp alignment, padding, color/decoration, constraints,
margin, transform. Nó không bắt buộc cho mọi child. Nếu chỉ cần padding, dùng Padding;
chỉ kích thước, SizedBox; trang trí, DecoratedBox. Widget cụ thể làm ý định rõ và tree nhẹ.

Không đặt cả `color` và `decoration` cùng Container. Decoration cho border/radius/
gradient. Color có alpha dùng API hiện hành, tránh API deprecated theo baseline.

### 6.8. Card, ListTile và Divider

Card nhóm nội dung liên quan theo Material; elevation không thay thế spacing/hierarchy.
ListTile có leading/title/subtitle/trailing/onTap, phù hợp hàng thông tin/action.
Divider phân tách nhẹ; không đặt giữa mọi widget nếu khoảng trắng đã đủ. Card clickable
nên có InkWell/ListTile để ripple/hit behavior đúng Material.

### 6.9. Button

FilledButton là hành động chính; OutlinedButton phụ; TextButton mức nhấn thấp;
IconButton hành động icon. `onPressed:null` biểu diễn disabled. Label dùng động từ cụ
thể “Lưu hồ sơ”, không “OK”. Một màn hình không nên có quá nhiều primary actions.

### 6.10. AppBar

AppBar tạo title, leading/back, actions; Scaffold cung cấp Material context. Không
nhồi nội dung dài vào AppBar. Actions IconButton cần tooltip. Màu mặc định từ theme
thường thích ứng light/dark tốt hơn hard-code.

### 6.11. Theme, ColorScheme và TextTheme

```dart
ThemeData(
  colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
  useMaterial3: true,
)
```

Theme là single source cho màu/typography/component themes. `Theme.of(context)` phụ
thuộc vị trí dưới MaterialApp. Không lưu BuildContext trong service/model. ColorScheme
roles như primary/surface/error có ý nghĩa hơn `Colors.blue` khắp app.

### 6.12. Const và rebuild

Const widget có cấu hình compile-time không đổi và framework có thể reuse. Dùng const
khi hợp lệ; không biến code thành cuộc săn const làm mờ ý nghĩa. Dữ liệu runtime như
student.name không const. Const không thay thế architecture/performance đo lường.

### 6.13. Accessibility nhập môn

Đảm bảo text scale, contrast, hit target, tooltip/label và thứ tự đọc hợp lý. Không
dùng chỉ màu để báo trạng thái; thêm icon/text. Semantics widget gom/ghi nhãn khi
widget mặc định chưa đủ. Kiểm thử bằng font lớn và screen reader nếu môi trường có.

## 7. CÚ PHÁP VÀ NGUYÊN LÝ

```dart
class ProfileHeader extends StatelessWidget {
  const ProfileHeader({required this.name, required this.major, required this.onEdit, super.key});
  final String name;
  final String major;
  final VoidCallback onEdit;

  @override
  Widget build(BuildContext context) {
    return Card(
      child: ListTile(
        leading: const CircleAvatar(child: Icon(Icons.person)),
        title: Text(name, style: Theme.of(context).textTheme.titleLarge),
        subtitle: Text(major),
        trailing: IconButton(
          tooltip: 'Chỉnh sửa hồ sơ',
          onPressed: onEdit,
          icon: const Icon(Icons.edit_outlined),
        ),
      ),
    );
  }
}
```

Widget nhận input/callback, không sở hữu student toàn cục. ListTile tạo semantics/hit
structure; theme quyết typography. Test có thể pump widget và tap tooltip/icon.

## 8. VÍ DỤ HƯỚNG DẪN

Vẽ mockup→tree; dựng Scaffold/AppBar/SafeArea; ProfileHeader; statistic Card; contact
ListTile; theme; image fallback; tách widgets; test text/callback/font large. Mỗi bước
chụp kết quả và chỉ chuyển khi không exception/overflow cơ bản.

## 9. PHÂN TÍCH MÃ

Data Student từ Screen truyền xuống ProfileHeader; build tạo tree; tap IconButton
gọi onEdit lên owner. Widget không đổi model. Theme lookup qua context. Image error
builder thay subtree fallback, không làm Screen crash.

## 10. SO SÁNH

| Nhu cầu | Ưu tiên | Tránh |
|---|---|---|
| khoảng trong | Padding | Container chỉ vì padding |
| kích thước/khoảng | SizedBox | Container rỗng |
| hàng Material | ListTile | Row tự dựng thiếu semantics |
| hành động icon | IconButton | GestureDetector quanh Icon không tooltip/ripple |
| style nhất quán | Theme | hard-code từng widget |
| nhóm nội dung | Card/semantic section | elevation/trang trí vô nghĩa |

## 11. LỖI THƯỜNG GẶP

Unable to load asset: pubspec/path/case/indent; network image error không fallback;
Icon không onTap vì dùng Icon; tooltip thiếu; hard-code màu mất contrast dark mode;
Container lồng sâu; Text cắt nội dung quan trọng; dùng BuildContext ngoài subtree có Theme.

## 12. GHI NHỚ

Widget nhỏ nhất diễn tả ý định; content khác layout/style; theme là nguồn nhất quán;
asset/network có failure state; button phải có vai trò; accessibility là chức năng;
const hữu ích nhưng không phải mục tiêu.

## 13. CÂU HỎI

1. Icon có tự clickable? **Không.**
2. Chỉ cần padding dùng gì? **Padding.**
3. Theme.of lấy từ đâu? **Ancestor Theme/MaterialApp qua context.**
4. final image URL lỗi xử lý ở đâu? **errorBuilder/fallback.**
5. Vì sao label ngoài màu? **Người không phân biệt màu/screen reader.**
6. ListTile khi nào không hợp? **Bố cục không theo hàng chuẩn hoặc semantics khác rõ.**

## 14. BÀI TẬP BỐN MỨC

Đổi theme/text/icon; sửa asset/tooltip/contrast; dựng thẻ câu lạc bộ; mở rộng dark
theme, image fallback, semantics, reusable InfoTile và widget tests.

## 15. KẾT NỐI BÀI TIẾP THEO

Các thẻ đẹp trên màn hình rộng nhưng ba card đặt Row gây overflow trên điện thoại.
Bài 10 giải thích constraints, Flex và responsive thay vì sửa bằng số cứng.

## 16. HÌNH MINH HỌA VÀ TỰ HỌC

Mockup↔widget tree; component role sheet; contrast/fallback states. Tự học bằng cách
chụp một màn hình, gọi tên từng widget và lý do. Sẵn sàng khi tree phản ánh semantics,
theme và ảnh lỗi không phá sản phẩm.
