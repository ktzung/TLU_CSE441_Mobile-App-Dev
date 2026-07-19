# KẾ HOẠCH TỔNG THỂ HỌC PHẦN DART VÀ FLUTTER

**Phạm vi:** Giai đoạn 1 – Khảo sát và chuẩn hóa; Giai đoạn 2 – Thiết kế chương trình  
**Phiên bản:** 0.1 – Bản đề xuất chờ phê duyệt  
**Ngày khảo sát:** 19/07/2026  
**Ngôn ngữ:** Tiếng Việt

Tài liệu này chỉ trình bày các phần A–J theo yêu cầu. Chưa viết đầy đủ Bài 01 hoặc bất kỳ bài học nào.

---

## PHẦN A. PHÂN TÍCH YÊU CẦU VÀ CÁC GIẢ ĐỊNH

### A1. Kết quả cần tạo

Bộ học liệu cuối cùng gồm 15 cặp bài giảng–bài thực hành, mã nguồn tăng dần theo từng bước, đáp án, rubric và đặc tả hình minh họa. Toàn khóa học phát triển một sản phẩm xuyên suốt thay vì 15 ví dụ rời rạc.

Mỗi bài phải giúp người mới đi qua chu trình:

> Quan sát vấn đề → dự đoán → khám phá kiến thức → đọc và chạy mã → thay đổi mã → tự giải quyết bài toán → kiểm thử → phản tư.

Ba yêu cầu chi phối thiết kế là:

1. **Đúng kỹ thuật:** mã chạy được trên baseline đã chốt, không dùng API lỗi thời, có lint và kiểm thử.
2. **Đúng sư phạm:** không dùng khái niệm trước khi giới thiệu; tăng dần độ khó; mục tiêu đo lường được theo Bloom.
3. **Có sản phẩm quan sát được:** mỗi bài tạo ra một thay đổi mà người học có thể chạy, nhìn thấy và kiểm chứng.

### A2. Baseline kỹ thuật đã khảo sát

- **Flutter:** dùng nhánh stable `3.44.x`; môi trường hiện có `3.44.6`.
- **Dart:** dùng `3.12.x`; môi trường hiện có `3.12.2`.
- **Hệ điều hành hướng dẫn chính:** Windows 11, vì đây là môi trường đang dùng và phù hợp với đối tượng lớp học dự kiến.
- **Đích chạy bắt buộc:** Chrome và Android Emulator. Thiết bị Android thật là lựa chọn bổ sung.
- **Đích không dùng để đánh giá bắt buộc:** iOS/macOS, vì cần phần cứng và công cụ của Apple.
- **Thiết kế giao diện:** Material 3; khả năng tiếp cận, trạng thái rỗng, tải và lỗi được xem là yêu cầu chức năng.
- **Quản lý trạng thái:** `setState` và truyền dữ liệu qua constructor là nền tảng. Chỉ giới thiệu tổng quan các giải pháp lớn hơn; không buộc người mới học một package quản lý trạng thái trong học phần này.

Baseline này phù hợp với tài liệu chính thức: trang phát hành Flutter hiện phản ánh Flutter 3.44.0, Dart 3.12 được phát hành ngày 18/05/2026. Bản vá Flutter có thể thay đổi trong khi biên soạn, vì vậy mỗi đợt xuất bản phải chạy lại checklist tương thích.

### A3. Các quyết định nhằm tránh API lỗi thời

| Chủ đề | Quyết định biên soạn |
|---|---|
| Lưu cấu hình đơn giản | Dùng `SharedPreferencesAsync`; API `SharedPreferences` cũ chỉ xuất hiện trong mục đọc mã cũ/chuyển đổi. |
| Điều hướng | Dạy `Navigator.push`, `Navigator.pop`, `MaterialPageRoute` làm trục chính. Named routes được thực hành ngắn để hiểu mã hiện hữu và nêu rõ hạn chế; không trình bày là lựa chọn mặc định. |
| Radio | Ví dụ mới tuân theo API `RadioGroup` của baseline, không sao chép mẫu `groupValue`/`onChanged` đã lỗi thời trên từng `Radio`. |
| Dropdown biểu mẫu | Dùng `initialValue` thay cho tham số `value` đã bị deprecate trong `DropdownButtonFormField`. |
| Màu có độ trong suốt | Ưu tiên API hiện hành như `withValues(alpha: ...)` khi baseline yêu cầu; tránh sao chép `withOpacity` từ tài liệu cũ. |
| HTTP | Truyền một `http.Client` vào service và đóng client đúng vòng đời để dễ kiểm thử; tránh phụ thuộc khắp nơi vào hàm top-level. |
| Lint | Giữ `flutter_lints` do mẫu dự án tạo ra và bắt buộc chạy `flutter analyze`. |

Danh sách này không thay thế việc kiểm tra migration guide trước từng lần xuất bản.

### A4. Chuẩn mã nguồn và kiểm chứng

- Tuân theo Effective Dart và Dart Style Guide; dùng `dart format`.
- Bật null safety; không dùng toán tử `!` nếu chưa giải thích và chưa chứng minh giá trị không null.
- Tên file dùng `snake_case`, lớp dùng `UpperCamelCase`, biến/hàm dùng `lowerCamelCase`.
- Mỗi checkpoint kỹ thuật chạy tối thiểu: `flutter pub get`, `dart format --output=none --set-exit-if-changed .`, `flutter analyze`, `flutter test`.
- Mỗi lab có kiểm thử thủ công trên Chrome và Android Emulator. Bài có persistence/network phải kiểm thử thêm đóng–mở lại, timeout, dữ liệu rỗng và lỗi kết nối.
- Mã minh họa Dart thuần chạy bằng `dart run`; mã Flutter chạy bằng `flutter run`.
- Không tuyên bố một nền tảng đã hoạt động nếu chưa chạy thực tế trên nền tảng đó.

### A5. Giả định sư phạm

- Người học có thể chưa biết biến, hàm, lớp, terminal, cấu trúc thư mục hoặc thông báo lỗi.
- Người học biết thao tác tệp cơ bản, cài phần mềm và dùng trình duyệt; nếu chưa biết terminal, Lab 01 có phần làm quen ngắn.
- Lớp có trợ giảng hoặc giảng viên trong buổi lab, nhưng tài liệu vẫn phải đủ độc lập để tự học.
- Mỗi người học có máy RAM tối thiểu 8 GB; nếu máy không chạy emulator tốt, Chrome là đường lui chính thức.
- Tiếng Anh đọc hiểu ở mức cơ bản; thuật ngữ chuyên môn được giữ trong ngoặc và giải thích bằng tiếng Việt ở lần xuất hiện đầu.
- Dữ liệu minh họa là dữ liệu giả; không thu thập thông tin nhạy cảm thật.

### A6. Ranh giới nội dung

Học phần tạo nền tảng, không cố bao phủ toàn bộ hệ sinh thái. Các chủ đề sau chỉ giới thiệu hoặc để mở rộng: Riverpod/BLoC, declarative routing nâng cao, SQLite đầy đủ, xác thực thật, bảo mật credential, CI/CD, phát hành store, native integration và kiểm thử tích hợp quy mô lớn.

### A7. Rủi ro và cách giảm thiểu

| Rủi ro | Biện pháp |
|---|---|
| Cài SDK/emulator chiếm hết buổi đầu | Có checklist trước khóa, video ngắn, phương án Chrome và giờ hỗ trợ cài đặt. |
| Quá tải vì Dart và Flutter cùng lúc | Bài 02–07 dùng Dart thuần; mỗi khái niệm được tái sử dụng có chủ đích ở Bài 08–15. |
| Sao chép mã mà không hiểu | Bắt buộc dự đoán đầu ra, thay đổi nhỏ, lỗi cố ý và giải thích bằng lời. |
| Dùng API cũ từ Internet | Khóa baseline trong từng nhánh mã, trích nguồn chính thức, rà breaking changes trước khi xuất bản. |
| API thực hành không ổn định | Service có fake data/`MockClient`; kết quả học tập không phụ thuộc một dịch vụ công cộng duy nhất. |
| Khác biệt thiết bị và kích thước màn hình | Kiểm thử ít nhất hai viewport; dạy constraints và overflow trước màn hình phức tạp. |

---

## PHẦN B. ĐỐI TƯỢNG, THỜI LƯỢNG VÀ CÁCH TỔ CHỨC HỌC PHẦN

### B1. Chân dung người học

Đối tượng chính là sinh viên năm nhất hoặc năm hai chưa từng lập trình, hoặc mới chỉ biết một ít cú pháp. Người học muốn tạo được ứng dụng chạy thật nhưng cần được giải thích cả “vì sao” và “làm thế nào”.

Điểm xuất phát kỳ vọng:

- Thao tác được với tệp và thư mục.
- Có thể cài ứng dụng theo hướng dẫn.
- Chưa cần biết OOP, bất đồng bộ, Git hoặc thiết kế giao diện.

### B2. Thời lượng đề xuất

- **15 tuần**, mỗi tuần một bài và một lab tương ứng.
- **75 giờ có hướng dẫn:** 30 giờ lý thuyết + 45 giờ thực hành.
- **45 giờ tự học:** trung bình 3 giờ/tuần.
- **Tổng khối lượng:** 120 giờ.

Một tuần chuẩn:

1. Trước lớp, 30–45 phút: đọc câu chuyện, xem từ khóa và trả lời câu dự đoán.
2. Buổi lý thuyết, 120 phút: khám phá khái niệm, live coding ngắn, tìm lỗi và kiểm tra nhanh.
3. Buổi lab, 180 phút: xây sản phẩm theo checkpoint, kiểm thử chéo theo cặp và thử thách mở rộng.
4. Sau lớp, 90–135 phút: hoàn thiện bài tập, nhật ký lỗi và phản tư.

### B3. Mô hình tổ chức

- **Trước lớp:** tài liệu đọc ngắn, ảnh/sơ đồ, câu hỏi dự đoán; không chấm nặng.
- **Trong lớp:** giảng viên kể tiếp tình huống, cho người học dự đoán, chạy mã, đối chiếu và khái quát nguyên lý.
- **Trong lab:** cá nhân là đơn vị nộp bài; làm việc theo cặp được dùng ở bước đọc lỗi và kiểm thử, không dùng để thay thế sản phẩm cá nhân.
- **Sau lab:** người học nộp mã, ảnh/chụp kết quả, checklist kiểm thử và đoạn phản tư 100–150 từ.
- **Đầu bài sau:** nhắc lại sản phẩm hiện có bằng một sơ đồ hoặc demo 3 phút.

### B4. Đánh giá học phần đề xuất

| Thành phần | Tỷ trọng |
|---|---:|
| Câu hỏi tự kiểm tra và bài chuẩn bị | 10% |
| Lab 01–07 | 20% |
| Lab 08–13 | 25% |
| Lab 14–15 | 15% |
| Sản phẩm cuối khóa Student Life Companion | 25% |
| Nhật ký lỗi, tự đánh giá và phản hồi đồng đẳng | 5% |

Điều kiện tối thiểu: chạy được sản phẩm cuối khóa, đạt ít nhất 50% điểm phần chức năng và không chứa dữ liệu nhạy cảm hard-code.

### B5. Cơ chế hỗ trợ người mới

- Mọi lệnh đều ghi rõ chạy ở thư mục nào và dấu hiệu thành công.
- Mỗi bước lab có điểm dừng; chưa đạt thì không chuyển bước.
- Có “đường lui” dùng Chrome khi emulator lỗi.
- Có bảng thuật ngữ tăng dần, nhật ký lỗi mẫu và checklist tự cứu trợ 5 bước: đọc dòng đầu có ích → tìm file/dòng → mô tả kỳ vọng → thu nhỏ thay đổi → chạy lại.
- Bài tập có bốn mức; Mức 1–2 bảo đảm nền tảng, Mức 3–4 tạo không gian phân hóa.

---

## PHẦN C. CÂU CHUYỆN XUYÊN SUỐT TOÀN KHÓA

### C1. Bối cảnh và nhân vật

Nhóm sinh viên **An**, **Bình** và **Chi** muốn xây dựng **Student Life Companion – Trợ lý đời sống sinh viên**. An thường quên hạn nộp bài, Bình muốn theo dõi chi tiêu, còn Chi cần một nơi tổng hợp lịch học và thông báo. Cô Minh, cố vấn học tập, đóng vai người đặt câu hỏi và giúp nhóm kiểm thử với người dùng.

Nhóm bắt đầu bằng một màn hình chào đơn giản. Mỗi tuần, một khó khăn thật xuất hiện và buộc sản phẩm phải trưởng thành. Kiến thức mới không xuất hiện vì “đến chương này phải học”, mà vì phiên bản hiện tại chưa giải quyết được nhu cầu của nhóm.

### C2. Hành trình sản phẩm

| Chặng | Bài | Sự trưởng thành của sản phẩm |
|---|---|---|
| Khởi động | 01 | Ứng dụng chạy được và giới thiệu người dùng. |
| Xây lõi Dart | 02–07 | Xử lý chi tiêu, tách hàm, mô hình hóa dữ liệu, quản lý danh sách và giả lập tải dữ liệu. |
| Tổ chức ứng dụng | 08 | Chuyển mã thành cấu trúc model–view–service/repository vừa sức. |
| Tạo trải nghiệm | 09–11 | Tạo dashboard, danh sách công việc và bố cục thích ứng. |
| Nhập và di chuyển | 12–13 | Thêm dữ liệu hợp lệ, xem chi tiết, chỉnh sửa và quay lại. |
| Giữ và đồng bộ dữ liệu | 14–15 | Dữ liệu tồn tại sau khi tắt ứng dụng và có thể lấy từ API. |

### C3. Nhịp kể chuyện của mỗi bài

Mỗi bài duy trì năm nhịp:

1. **Sản phẩm đang có:** demo ngắn phiên bản tuần trước.
2. **Sự cố mới:** một nhân vật gặp trở ngại có thể quan sát.
3. **Câu hỏi dẫn đường:** “Ta cần thay đổi điều gì và vì sao?”
4. **Bản nâng cấp:** kiến thức và lab giải quyết sự cố.
5. **Móc nối:** bản nâng cấp làm lộ ra vấn đề của bài tiếp theo.

### C4. Kết thúc câu chuyện

Ở Bài 15, nhóm trình diễn một ứng dụng có dashboard, danh sách nhiệm vụ, biểu mẫu, điều hướng, lưu cục bộ và dữ liệu mạng. Người học đóng vai thành viên thứ tư: giải thích một quyết định thiết kế, trình diễn một trường hợp lỗi, và đề xuất backlog cho phiên bản tiếp theo. Sản phẩm cuối khóa không cần là ứng dụng thương mại, nhưng phải chứng minh người học biết phân tích, xây dựng, kiểm thử và cải tiến.

---

## PHẦN D. MA TRẬN 15 BÀI

**Quy ước thời lượng:** giờ tiếp xúc trực tiếp; LT = lý thuyết, TH = thực hành. Mỗi bài còn có khoảng 3 giờ tự học.

| STT | Tên bài | Vấn đề trong câu chuyện | Kiến thức trọng tâm | Sản phẩm lý thuyết | Sản phẩm thực hành | Tiên quyết | LT | TH | Độ khó | Kết nối bài tiếp theo |
|---:|---|---|---|---|---|---|---:|---:|---|---|
| 01 | Giới thiệu về Flutter | Nhóm có ý tưởng nhưng chưa có ứng dụng chạy được trên thiết bị. | Native/cross-platform/web; SDK; widget ở mức trực giác; `main`, `runApp`, `MaterialApp`, `Scaffold`; hot reload/restart; cấu trúc dự án; cài đặt. | Sơ đồ khởi chạy và bản “Xin chào Flutter” có thay đổi trực tiếp. | Cài môi trường, tạo ứng dụng chào cá nhân hóa có văn bản, biểu tượng, nút và kiểm thử trên Chrome/Android. | Không. | 2h | 3h | Nhập môn | Nội dung đang hard-code; muốn tính toán và thay đổi dữ liệu cần Dart. |
| 02 | Ngôn ngữ lập trình Dart | Chi phí của Bình nằm trong ghi chú rời, không thể tính tổng hoặc phân loại. | Biến, kiểu, `var/final/const`, toán tử, chuỗi, rẽ nhánh, vòng lặp, null safety, ép kiểu, I/O console, theo dõi giá trị. | Chương trình console tính hóa đơn có bảng truy vết biến. | Công cụ theo dõi chi tiêu một ngày, kiểm tra đầu vào và in báo cáo. | Bài 01; terminal cơ bản. | 2h | 3h | Nhập môn | Mã tính toán lặp lại cho nhiều khoản; cần hàm. |
| 03 | Hàm trong Dart | Mỗi lần tính tổng/giảm giá nhóm lại sao chép cùng đoạn mã. | Khai báo/gọi hàm; tham số positional/named/required/optional/default; return; arrow; anonymous; callback nhập môn; scope; phân rã bài toán. | Bộ hàm xử lý đơn hàng và sơ đồ call stack đơn giản. | Công cụ tính điểm sinh viên được tách thành các hàm nhỏ, có test ca biên bằng `assert`/unit test nhập môn. | Bài 02. | 2h | 3h | Cơ bản | Nhiều sinh viên/nhiệm vụ có cùng cấu trúc; cần lớp và đối tượng. |
| 04 | Lớp và đối tượng | Nhiều biến rời khiến nhóm gán nhầm tên, hạn và trạng thái của nhiệm vụ. | Mô hình hóa; class/object; field/method; constructor/named constructor; getter/setter; đóng gói; static; `toString`; equality ở mức phù hợp. | Mô hình `Student`, `Task`, `Expense` và sơ đồ đối tượng. | Chương trình quản lý sách hoặc sinh viên bằng các đối tượng có quy tắc hợp lệ. | Bài 03. | 2h | 3h | Cơ bản | Các loại mục có phần chung nhưng hành vi khác; cần đa hình và composition. |
| 05 | Kế thừa, lớp trừu tượng và giao diện | Thông báo bài tập, học phí và sự kiện lặp dữ liệu nhưng xử lý khác nhau. | `extends`, `super`, override, polymorphism, abstract class, `implements`, interface Dart, mixin chọn lọc; inheritance so với composition. | Cây quan hệ và bảng quyết định inheritance/composition. | Hệ thống phương thức thanh toán hoặc thông báo đa hình, có một refactor từ thiết kế sai. | Bài 04. | 2h | 3h | Trung bình | Một đối tượng chưa đủ; sản phẩm cần danh sách, tra cứu và biến đổi an toàn. |
| 06 | Generic và Collection | Ứng dụng phải quản lý nhiều nhiệm vụ, tránh trùng môn và tra cứu theo mã. | `List`, `Set`, `Map`, `Iterable`; duyệt; `map/where/reduce/fold`; sort; spread; collection if/for; generic class/function; null safety. | Bảng chọn collection và pipeline biến đổi dữ liệu. | Trình quản lý công việc/giỏ hàng có lọc, sắp xếp, thống kê và generic repository trong bộ nhớ. | Bài 05. | 2h | 3h | Trung bình | Dữ liệu hiện xuất hiện tức thì; thực tế phải chờ và có thể lỗi. |
| 07 | Bất đồng bộ và Record | Màn hình bị “đứng” khi giả lập tải thời tiết; nhóm cần trả cả dữ liệu và thời điểm cập nhật. | Sync/async; `Future`, `async/await`; `try-catch-finally`; delayed; loading/success/error; Stream nhập môn; record; destructuring; quên `await`. | Timeline bất đồng bộ và state diagram tải dữ liệu. | Trình giả lập tải thời tiết/người dùng với ba trạng thái và record trả nhiều giá trị. | Bài 06. | 2h | 3h | Trung bình | Logic Dart đã đủ, nhưng đưa hết vào `main.dart` sẽ khó bảo trì. |
| 08 | Kiến trúc ứng dụng Flutter | Bản thử nghiệm dồn model, xử lý và giao diện vào một file dài. | Model/view/service/repository nhập môn; state; Stateless/Stateful; `setState`; luồng dữ liệu; single responsibility; tách/tái dùng widget; tổng quan state management. | Sơ đồ phụ thuộc và kế hoạch refactor. | Refactor ứng dụng công việc từ một file thành feature nhỏ nhiều file, vẫn giữ nguyên hành vi. | Bài 01–07. | 2h | 3h | Trung bình | Cấu trúc đã sạch nhưng giao diện chưa truyền đạt thông tin tốt. |
| 09 | Widget căn bản – Phần 1: Nội dung và hộp | Dashboard còn là văn bản thô, không có phân cấp thị giác. | Widget tree; `Text`, `Icon`, `Image`, `Container`, `SizedBox`, `Padding`, `Center`, `Align`, `Card`, `ListTile`, `Divider`, button; AppBar; theme/typography nhập môn. | Widget tree của thẻ hồ sơ và dashboard. | Màn hình hồ sơ sinh viên có thẻ thông tin, theme và semantics cơ bản. | Bài 08. | 2h | 3h | Cơ bản–TB | Các thẻ cần được sắp xếp theo hàng/cột mà không overflow. |
| 10 | Widget căn bản – Phần 2: Bố cục và constraints | Dashboard vỡ bố cục trên màn hình hẹp, nội dung tràn cạnh. | `Row`, `Column`, `Stack`, `Expanded`, `Flexible`, `Spacer`, `Wrap`; constraints; overflow; `SafeArea`; `MediaQuery`; responsive nhập môn. | Bài phân tích constraints và ba phương án sửa overflow. | Dashboard thích ứng cho hai kích thước màn hình, có layout card thống kê. | Bài 09. | 2h | 3h | Trung bình | Dữ liệu dài cần cuộn và xây lười thay vì đặt tất cả trong Column. |
| 11 | Widget căn bản – Phần 3: Danh sách và điều hướng cấp cao | Danh sách nhiệm vụ dài làm màn hình chậm và khó chuyển nhóm nội dung. | `ListView.builder`, `GridView`, `SingleChildScrollView` đúng chỗ, TextField mức hiển thị, NavigationBar/Drawer; danh sách động; key nhập môn; empty state. | Bảng chọn scroll widget và sơ đồ màn hình. | Màn hình cửa hàng/danh sách nhiệm vụ có tìm kiếm hiển thị, list/grid và navigation shell. | Bài 10. | 2h | 3h | Trung bình | Người dùng nhìn thấy dữ liệu nhưng chưa nhập và xác thực được dữ liệu mới. |
| 12 | Cử chỉ tương tác và Form | An nhập nhiệm vụ thiếu tiêu đề/ngày; ứng dụng vẫn chấp nhận dữ liệu sai. | Callback tương tác; `GestureDetector`, `InkWell`; TextField/controller; Form/GlobalKey; validator; autovalidate; focus; checkbox, `RadioGroup`, switch, dropdown, date picker; SnackBar/Dialog; dispose controller. | Sơ đồ vòng đời dữ liệu form và bảng quy tắc validation. | Biểu mẫu thêm nhiệm vụ/đặt lịch có validation, xác nhận và phản hồi lỗi. | Bài 11. | 2h | 3h | Trung bình | Thêm dữ liệu cần màn hình riêng, truyền dữ liệu và nhận kết quả quay về. |
| 13 | Navigator và Routing | Dashboard, danh sách, chi tiết và biểu mẫu đang chồng trong một màn hình. | Route/screen; navigation stack; push/pop; `MaterialPageRoute`; truyền/nhận dữ liệu; kết quả trả về; named routes và hạn chế; context; deep linking giới thiệu. | Navigation stack và bảng chọn cách routing. | Ứng dụng nhiều màn hình: danh sách, chi tiết, thêm, sửa; cập nhật sau khi pop. | Bài 12. | 2h | 3h | Trung bình–khá | Mọi thay đổi mất sau khi đóng ứng dụng; cần persistence. |
| 14 | Persistence | Sau khi khởi động lại, toàn bộ nhiệm vụ biến mất. | Dữ liệu tạm/lâu dài; `SharedPreferencesAsync`; JSON encode/decode; lưu danh sách; CRUD; lỗi I/O; version dữ liệu; giới hạn key-value; an toàn dữ liệu; database giới thiệu. | Sơ đồ vòng đời dữ liệu và quyết định preferences/file/database. | Danh sách công việc lưu cục bộ, khôi phục khi mở app và xử lý dữ liệu hỏng ở mức cơ bản. | Bài 13; async Bài 07. | 2h | 3h | Khá | Dữ liệu chỉ nằm trên thiết bị; nhóm muốn lấy thông báo/tin từ server. |
| 15 | Networking và HTTP | Ứng dụng cần dữ liệu mới nhưng mạng chậm, mất kết nối và server có thể trả lỗi. | Client/server; REST; endpoint/method/status/header; JSON→model; `http.Client`; GET/POST phù hợp; timeout; loading/error/empty; retry có kiểm soát; test bằng `MockClient`; bí mật. | Sơ đồ request–response và state machine mạng. | Tích hợp danh sách bài viết/thông báo vào Student Life Companion với loading, lỗi, rỗng, retry và kiểm thử. | Bài 07, 08, 13, 14. | 2h | 3h | Khá | Kết thúc bằng demo, phản tư và backlog: xác thực, đồng bộ, state management, routing nâng cao. |

### D1. Quan hệ bài giảng–lab

- Bài giảng tạo mô hình tinh thần, cú pháp và ví dụ nhỏ.
- Lab không lặp lại nguyên ví dụ; lab chuyển kiến thức sang một phần của Student Life Companion hoặc bối cảnh gần kề.
- Mỗi lab nhận một “gói khởi đầu” tại checkpoint 0 và tạo commit/checkpoint logic sau từng chức năng.
- Bài 09–11 dùng cùng một dự án giao diện nhưng mỗi lab vẫn có hướng dẫn độc lập và trạng thái khởi đầu riêng.

---

## PHẦN E. CHUẨN ĐẦU RA CỦA HỌC PHẦN

Sau khi hoàn thành, người học có thể:

| Mã | Chuẩn đầu ra đo lường được | Mức Bloom | Minh chứng chính |
|---|---|---|---|
| CLO1 | **Nhận diện và mô tả** vai trò của Dart, Flutter SDK, framework, engine, widget và quy trình khởi chạy ứng dụng. | Nhớ/Hiểu | Câu hỏi, sơ đồ Bài 01. |
| CLO2 | **Viết và theo dõi** chương trình Dart dùng biến, kiểu, điều kiện, vòng lặp, hàm và null safety để giải bài toán đời sống. | Áp dụng | Lab 02–03. |
| CLO3 | **Mô hình hóa** dữ liệu bằng lớp, đối tượng, composition/inheritance phù hợp, generic và collection. | Áp dụng/Phân tích | Lab 04–06 và giải thích quyết định. |
| CLO4 | **Xây dựng và xử lý** tác vụ bất đồng bộ có trạng thái tải, thành công, rỗng và lỗi. | Áp dụng/Phân tích | Lab 07, 14, 15. |
| CLO5 | **Phân rã** ứng dụng Flutter thành model, view/widget, service và repository vừa sức; giải thích luồng dữ liệu và state. | Phân tích | Lab 08 và sơ đồ kiến trúc. |
| CLO6 | **Tạo** giao diện Material thích ứng bằng widget bố cục, danh sách và theme; tránh overflow ở các viewport quy định. | Áp dụng/Tạo | Lab 09–11, test hai viewport. |
| CLO7 | **Xây dựng** form có tương tác, validation, focus và phản hồi lỗi; quản lý controller đúng vòng đời. | Áp dụng/Tạo | Lab 12. |
| CLO8 | **Tổ chức** luồng nhiều màn hình, truyền dữ liệu và nhận kết quả bằng Navigator; so sánh cách routing. | Áp dụng/Đánh giá | Lab 13 và bảng quyết định. |
| CLO9 | **Lưu, đọc và phiên bản hóa ở mức cơ bản** dữ liệu cục bộ không nhạy cảm; giải thích giới hạn của key-value storage. | Áp dụng/Phân tích | Lab 14 và test đóng–mở app. |
| CLO10 | **Gọi và kiểm thử** REST API bằng HTTP client, chuyển JSON thành model và xử lý timeout/lỗi/mất mạng. | Áp dụng/Tạo | Lab 15, `MockClient`, demo lỗi. |
| CLO11 | **Đọc thông báo lỗi, khoanh vùng, sửa và phòng tránh** lỗi cú pháp, kiểu, null, layout, context, async, persistence và network thường gặp. | Phân tích/Đánh giá | Nhật ký lỗi và lỗi cố ý mỗi bài. |
| CLO12 | **Thiết kế, xây dựng, kiểm thử và trình bày** một ứng dụng Flutter nhiều màn hình hoàn chỉnh ở mức nhập môn. | Tạo/Đánh giá | Student Life Companion cuối khóa. |

### E1. Tiêu chí đạt sản phẩm cuối khóa

Sản phẩm đạt khi:

- Chạy trên ít nhất Chrome và một Android Emulator/thiết bị Android, hoặc có biên bản lý do kỹ thuật được giảng viên xác nhận.
- Có tối thiểu bốn màn hình/luồng tương đương, một form validation, persistence và một chức năng HTTP.
- Có trạng thái loading, empty và error.
- `flutter analyze` không có lỗi; toàn bộ test bắt buộc vượt qua.
- Người học giải thích được một luồng dữ liệu, một quyết định cấu trúc và một lỗi đã sửa.

---

## PHẦN F. CẤU TRÚC THƯ MỤC BỘ TÀI LIỆU

```text
dart_flutter_learning_pack/
├── README.md
├── CHANGELOG.md
├── LICENSE.md
├── course_overview/
│   ├── Ke_hoach_hoc_phan_A-J.md
│   ├── Chuan_dau_ra.md
│   ├── Ma_tran_CLO_bai_hoc_danh_gia.md
│   ├── Storyline.md
│   ├── Huong_dan_giang_vien.md
│   └── Huong_dan_nguoi_hoc.md
├── references/
│   ├── Nguon_chinh_thuc.md
│   ├── Bang_thuat_ngu.md
│   ├── Compatibility_matrix.md
│   └── Deprecated_API_watchlist.md
├── lessons/
│   ├── bai_01_gioi_thieu_flutter/
│   │   ├── Bai_01_Gioi_thieu_Flutter_Ly_thuyet.md
│   │   ├── assets/
│   │   └── image_prompts.md
│   └── bai_02_..._den_bai_15_.../
├── labs/
│   ├── lab_01_ung_dung_dau_tien/
│   │   ├── Lab_01_Ung_dung_dau_tien_Thuc_hanh.md
│   │   ├── starter/
│   │   └── checkpoints/
│   └── lab_02_..._den_lab_15_.../
├── source_code/
│   ├── bai_01/
│   │   ├── step_01_minimum/
│   │   ├── step_02_first_feature/
│   │   ├── step_03_analysis/
│   │   ├── step_04_extension/
│   │   ├── step_05_complete/
│   │   └── step_06_refactor/
│   ├── lab_01/
│   │   ├── starter/
│   │   └── solution/
│   └── ... bai_02/lab_02 den bai_15/lab_15 ...
├── student_life_companion/
│   ├── milestone_01/
│   ├── milestone_02/
│   └── ... milestone_15/
├── answer_keys/
│   ├── bai_01/
│   │   ├── Cau_hoi_tu_kiem_tra_Dap_an.md
│   │   └── Bai_tap_Goi_y_Dap_an.md
│   └── ... bai_15/
├── rubrics/
│   ├── bai_01/Rubric_Lab_01.md
│   └── ... bai_15/
├── images/
│   ├── bai_01/
│   │   ├── diagrams/
│   │   ├── mockups/
│   │   ├── screenshots/
│   │   ├── alt_text.md
│   │   └── image_manifest.md
│   └── ... bai_15/
├── tests/
│   ├── verification_scripts/
│   ├── manual_test_checklists/
│   └── compatibility_reports/
└── templates/
    ├── Template_Bai_giang_Ly_thuyet.md
    ├── Template_Lab_Thuc_hanh.md
    ├── Template_Rubric_100_diem.md
    ├── Template_Image_Spec.md
    └── Template_Verification_Report.md
```

Quy tắc:

- Thư mục và file mã dùng ASCII để tránh lỗi công cụ; nội dung tài liệu dùng tiếng Việt Unicode.
- Mỗi `step_*` là một trạng thái chạy được, không chỉ là mảnh mã rời.
- Ảnh phải có `alt_text`, chú thích, mục tiêu sư phạm và nguồn/quyền sử dụng.
- Đáp án tách khỏi tài liệu người học để giảng viên có thể phân phối theo thời điểm.

---

## PHẦN G. TEMPLATE CHUẨN CỦA BÀI GIẢNG LÝ THUYẾT

```markdown
# BÀI XX – [TÊN BÀI]

## 1. Thông tin bài học
- Thời lượng:
- Kiến thức tiên quyết:
- Công cụ/phần mềm:
- Sản phẩm cuối bài:
- Vị trí trong học phần:
- Phiên bản SDK/package đã kiểm chứng:

## 2. Sản phẩm chúng ta đang có
- Tóm tắt milestone trước.
- Ảnh/demo hiện trạng.

## 3. Câu chuyện mở đầu
- Nhân vật và bối cảnh.
- Vấn đề quan sát được.
- Điều kiến thức hiện tại chưa giải quyết.
- Câu hỏi gợi mở.
- Liên hệ sản phẩm cuối bài.

## 4. Mục tiêu học tập
### Nhận biết
### Giải thích
### Áp dụng
### Phân tích
### Tạo sản phẩm

## 5. Bản đồ kiến thức
- Điểm bắt đầu → nền tảng → mở rộng → sản phẩm.
- Hình/sơ đồ và alt text.

## 6. Tình huống có vấn đề
- Mã/giao diện/yêu cầu chưa hoàn chỉnh.
- Câu hỏi quan sát, dự đoán và khoanh vùng.

## 7. Khám phá kiến thức mới
### 7.N. [Khái niệm]
1. Trực giác và liên hệ đời sống.
2. Vấn đề khiến ta cần khái niệm.
3. Khái niệm là gì.
4. Cú pháp tối thiểu.
5. Dự đoán trước khi chạy.
6. Ví dụ tối giản chạy được.
7. Luồng thực thi/dữ liệu.
8. Ví dụ thực tế trong storyline.
9. Biến thể thường gặp.
10. Ví dụ sai và cách đọc lỗi.
11. Khi nên/không nên dùng.
12. Kết hợp với kiến thức đã học.
13. Câu hỏi nhanh.
14. Thay đổi nhỏ.
15. Vận dụng độc lập.

## 8. Cú pháp và nguyên lý
- Cú pháp tổng quát và ý nghĩa từng thành phần.
- Thành phần bắt buộc/tùy chọn.
- Null safety, hiệu năng, bảo trì và trường hợp đặc biệt.

## 9. Ví dụ thực tế có hướng dẫn
### Bước N – [Tên bước]
- Mục tiêu.
- File và vị trí.
- Mã đầy đủ của bước.
- Giải thích từng khối.
- Dữ liệu vào/xử lý/đầu ra.
- Lệnh chạy.
- Kết quả dự kiến.
- Cách kiểm tra.
- Điều gì xảy ra nếu...?
- Lỗi cố ý để tự sửa.

## 10. Phân tích mã nguồn
- Sơ đồ luồng xử lý và dữ liệu.
- Quan hệ lớp/widget và widget tree.
- Thứ tự gọi hàm.
- Vòng đời/state/render nếu có.

## 11. So sánh và lựa chọn
| Cách | Ưu điểm | Hạn chế | Nên dùng | Không nên dùng | Hợp người mới |

## 12. Lỗi thường gặp
### Lỗi N – [Tên lỗi]
- Mã gây lỗi và thông báo mẫu.
- Cách đọc thông báo.
- Nguyên nhân, cách sửa, cách phòng tránh.
- Biến thể để người học tự sửa.

## 13. Kiến thức cần ghi nhớ
- Ý chính, cú pháp, nguyên lý, nhầm lẫn.
- Checklist “Tôi có thể...”.

## 14. Câu hỏi tự kiểm tra
- Đúng/sai; lựa chọn; dự đoán; tìm lỗi; giải thích; tình huống.
- Liên kết đáp án và giải thích trong answer_keys/.

## 15. Bài tập bốn mức
- Mức 1: Làm quen.
- Mức 2: Củng cố.
- Mức 3: Vận dụng.
- Mức 4: Mở rộng/refactor.

## 16. Sản phẩm đã được nâng cấp thế nào?
- Trước/sau và tiêu chí quan sát được.

## 17. Kết nối bài tiếp theo
- Vấn đề mới chưa giải quyết và câu hỏi chuyển tiếp.

## 18. Hình minh họa đề xuất
- Với từng hình: tên, mục tiêu sư phạm, nội dung, bố cục, chú thích,
  alt text, prompt AI nếu cần.

## 19. Tự kiểm tra chất lượng và kiểm chứng
- Checklist 20 mục.
- Đã chạy ở đâu, bằng phiên bản nào.
- Nội dung đã kiểm chứng/chưa kiểm thử thêm.
- Nguồn chính thức và ngày truy cập.
```

---

## PHẦN H. TEMPLATE CHUẨN CỦA BÀI THỰC HÀNH

```markdown
# LAB XX – [TÊN SẢN PHẨM CỤ THỂ]

## 1. Bối cảnh thực tế
- Ai cần sản phẩm, vấn đề, thao tác chính, phiên bản tối thiểu.

## 2. Mục tiêu thực hành
- Thiết lập, tổ chức, xây dựng, chạy, kiểm thử, sửa lỗi, mở rộng.

## 3. Sản phẩm mẫu và tiêu chí hoàn thành
- Đầu vào, thao tác, đầu ra.
- Trạng thái bình thường/loading/empty/error nếu áp dụng.
- Wireframe, user flow, widget tree, data flow.

## 4. Chuẩn bị môi trường
- Phiên bản Flutter/Dart/IDE/extension/thiết bị.
- Lệnh kiểm tra; chạy ở đâu; kết quả đúng; cách xử lý lỗi.
- Lệnh tạo/mở/chạy dự án.

## 5. Phân tích yêu cầu
- Chức năng, màn hình, dữ liệu, hành động, luồng, điều kiện hợp lệ,
  ngoại lệ và ngoài phạm vi.

## 6. Thiết kế giải pháp
- Cấu trúc thư mục, file và vai trò.
- Model, widget tree, navigation, data flow.
- Persistence/API nếu có.

## 7. Quy trình từng bước
### BƯỚC N – [Tên bước]
**Mục tiêu:**
**Thao tác:** file, vị trí, lệnh.
**Mã nguồn:** mã đầy đủ của phần đang làm.
**Giải thích:** từng khối, input → processing → output.
**Kết quả mong đợi:**
**Cách kiểm tra:**
**Điểm dừng:** điều kiện bắt buộc trước bước sau.
**Lỗi thường gặp:** cú pháp/đường dẫn/import/package/emulator/logic.
**Thử thách nhỏ:** một thay đổi phải tự thực hiện.

## 8. Hoàn thiện và refactor
- So sánh trước/sau; lý do refactor; không đổi hành vi ngoài dự kiến.

## 9. Kiểm thử sản phẩm
| Mã ca | Tiền điều kiện | Thao tác | Kết quả mong đợi | Kết quả thực tế |
- Bao phủ bình thường, rỗng, sai, lặp thao tác, chậm/mất mạng,
  đóng–mở, quay lại và hai viewport nếu áp dụng.
- Chạy format, analyze, test.

## 10. Bài tập mở rộng
- Ít nhất 5 bài: giao diện, dữ liệu, chức năng, UX, refactor,
  tích hợp kiến thức trước.

## 11. Rubric 100 điểm
| Tiêu chí | Trọng số | Chưa đạt | Đạt một phần | Đạt | Tốt | Xuất sắc |
- Tổng đúng 100; mô tả hành vi quan sát được ở mọi mức.

## 12. Nộp bài và tự đánh giá
- Mã nguồn, ảnh/video, kết quả test, checklist, nhật ký lỗi, phản tư.

## 13. Đáp án tham khảo
- Đặt trong answer_keys/: cấu trúc, mã hoàn chỉnh, giải thích,
  phương án thay thế và các lời giải khác vẫn đúng.

## 14. Báo cáo kiểm chứng của người biên soạn
- Thiết bị/nền tảng, phiên bản, lệnh đã chạy, kết quả,
  giới hạn và nội dung cần kiểm thử thêm.
```

### H1. Khung rubric mặc định 100 điểm

| Tiêu chí | Điểm |
|---|---:|
| Chương trình build và chạy | 15 |
| Đúng chức năng bắt buộc | 25 |
| Xử lý trạng thái và trường hợp lỗi | 15 |
| Giao diện, responsive và khả năng sử dụng | 15 |
| Tổ chức mã và khả năng bảo trì | 15 |
| Đặt tên, format, lint và giải thích mã | 10 |
| Mở rộng có chủ đích | 5 |
| **Tổng** | **100** |

Trọng số có thể điều chỉnh theo lab nhưng phải giữ tổng 100 và công bố trước khi người học bắt đầu.

---

## PHẦN I. CÔNG NGHỆ, PACKAGE VÀ CÔNG CỤ DỰ KIẾN

### I1. Công nghệ cốt lõi

| Hạng mục | Baseline/phiên bản | Vai trò | Bài dùng |
|---|---|---|---|
| Flutter SDK | `3.44.x` stable; máy khảo sát `3.44.6` | Framework, CLI, widget, test. | 01, 08–15 |
| Dart SDK | `3.12.x`; máy khảo sát `3.12.2` | Ngôn ngữ và chương trình console. | 02–15 |
| Material 3 | Theo Flutter baseline | Thiết kế giao diện. | 09–15 |
| JSON (`dart:convert`) | SDK | Encode/decode không cần package ngoài. | 14–15 |

### I2. Package

| Package | Phiên bản khảo sát | Loại | Quyết định sử dụng |
|---|---:|---|---|
| `flutter_lints` | `^6.0.0` | dev dependency, publisher `flutter.dev` | Giữ cấu hình mẫu; dùng cùng analyzer. |
| `shared_preferences` | `^2.5.5` | dependency, publisher `flutter.dev` | Bài 14; dùng `SharedPreferencesAsync`, chỉ lưu dữ liệu đơn giản, không dùng cho dữ liệu quan trọng/nhạy cảm. |
| `http` | `^1.6.0` | dependency, publisher `dart.dev` | Bài 15; dùng `http.Client`, timeout, parse JSON và `MockClient`. |
| `flutter_test` | Theo SDK | dev dependency | Unit/widget test cơ bản. |

Nguyên tắc khóa phiên bản:

- Tài liệu ghi lệnh `flutter pub add <package>` và lưu `pubspec.lock` cho ứng dụng mẫu.
- Không hard-code số phiên bản vào mọi đoạn hướng dẫn; số phiên bản được quản lý ở compatibility matrix và cập nhật theo đợt.
- Không thêm package chỉ để tránh dạy một khái niệm nền tảng mà SDK đã hỗ trợ.

### I3. Công cụ phát triển

- **VS Code** làm IDE chính; extension Dart và Flutter.
- **Android Studio** để cài Android SDK, Device Manager và emulator; có thể dùng làm IDE thay thế.
- **Chrome** là thiết bị chạy nhanh và đường lui khi emulator không khả dụng.
- **Android Emulator** là đích kiểm thử di động chính.
- **DartPad** chỉ dùng cho thử nghiệm Dart nhỏ; không thay thế dự án thật ở lab.
- **Flutter DevTools** dùng chọn lọc cho widget inspector, layout và performance ở mức nhập môn.
- **Git** được khuyến nghị cho checkpoint, nhưng không phải chuẩn đầu ra lập trình chính; Lab 01 có phụ lục thao tác tối thiểu.
- **Postman/Bruno hoặc client HTTP tương đương** là tùy chọn để quan sát request/response ở Bài 15; tài liệu không phụ thuộc độc quyền một công cụ.

### I4. Lệnh chuẩn

```powershell
flutter doctor -v
flutter devices
flutter create student_life_companion
flutter pub get
dart format --output=none --set-exit-if-changed .
flutter analyze
flutter test
flutter run -d chrome
```

Mỗi lệnh khi xuất hiện trong bài chính thức sẽ có: mục đích, thư mục chạy, đầu ra mong đợi và nhánh xử lý lỗi.

### I5. Bảng nguồn tham khảo chính thức

| Chủ đề | Nguồn ưu tiên | Dùng để xác minh |
|---|---|---|
| Phiên bản và thay đổi Flutter | [Flutter releases](https://docs.flutter.dev/release), [Flutter 3.44 release notes](https://docs.flutter.dev/release/release-notes/release-notes-3.44.0), [Breaking changes](https://docs.flutter.dev/release/breaking-changes) | Baseline, migration, API deprecation. |
| Cài đặt Windows/VS Code | [Install with VS Code](https://docs.flutter.dev/install/with-vs-code), [Android setup](https://docs.flutter.dev/platform-integration/android/setup) | SDK, PATH, doctor, Android SDK/emulator. |
| Dart 3.12 | [Dart changelog](https://dart.dev/changelog), [What’s new](https://dart.dev/resources/whats-new) | Phiên bản ngôn ngữ và thay đổi. |
| Dart language | [Dart language tour](https://dart.dev/language), [Records](https://dart.dev/language/records), [Effective Dart](https://dart.dev/effective-dart) | Cú pháp, records, style. |
| Kiến trúc | [Flutter app architecture guide](https://docs.flutter.dev/app-architecture/guide) | Phân tách trách nhiệm và luồng dữ liệu. |
| Widget và layout | [Flutter UI](https://docs.flutter.dev/ui), [Widget catalog](https://docs.flutter.dev/ui/widgets) | API và mẫu bố cục. |
| Điều hướng | [Navigation overview](https://docs.flutter.dev/ui/navigation), [Named routes](https://docs.flutter.dev/cookbook/navigation/named-routes) | Navigator và giới hạn named routes. |
| Kiểm thử | [Testing Flutter apps](https://docs.flutter.dev/testing/overview) | Unit/widget/integration test. |
| Persistence | [`shared_preferences`](https://pub.dev/packages/shared_preferences) | API mới, kiểu hỗ trợ và giới hạn lưu trữ. |
| Networking | [`http`](https://pub.dev/packages/http), [Fetch data cookbook](https://docs.flutter.dev/cookbook/networking/fetch-data) | Client, request, JSON, test. |
| Lint | [`flutter_lints`](https://pub.dev/packages/flutter_lints) | Analyzer và quy tắc mặc định. |

Nguồn blog không rõ tác giả không được dùng làm căn cứ chính. Mỗi bài sẽ có ngày truy cập và phiên bản kiểm chứng.

---

## PHẦN J. THÔNG TIN CẦN NGƯỜI DÙNG XÁC NHẬN

Kế hoạch có thể chuyển sang Giai đoạn 3–4 sau khi các quyết định dưới đây được xác nhận. Giá trị in đậm là mặc định đề xuất nếu không yêu cầu thay đổi.

1. **Đối tượng:** sinh viên năm 1–2, bắt đầu từ số 0.
2. **Lịch học:** **15 tuần, 2 giờ lý thuyết + 3 giờ lab/tuần, 3 giờ tự học/tuần**.
3. **Ngôn ngữ:** **100% tiếng Việt**, giữ thuật ngữ tiếng Anh quan trọng trong ngoặc.
4. **Môi trường chính:** **Windows 11 + VS Code + Android Studio tooling**.
5. **Đích bắt buộc:** **Chrome và Android**; iOS/macOS chỉ chú thích khác biệt.
6. **Baseline:** **Flutter 3.44.x stable + Dart 3.12.x**, khóa lại số bản vá tại thời điểm bắt đầu viết mã.
7. **Dự án xuyên suốt:** **Student Life Companion**, với nhiệm vụ là module trung tâm; chi tiêu/thời tiết/thông báo là module hỗ trợ.
8. **Persistence:** **`SharedPreferencesAsync` + JSON cho mục tiêu nhập môn**; database chỉ so sánh/giới thiệu, chưa triển khai SQLite đầy đủ.
9. **Routing:** **Navigator imperative làm chính**; named routes để nhận biết và so sánh; routing package nâng cao chỉ giới thiệu.
10. **Quản lý trạng thái:** **`setState` và truyền dữ liệu rõ ràng**; không bắt buộc Provider/Riverpod/BLoC.
11. **API Bài 15:** cần xác nhận dùng API do đơn vị đào tạo cung cấp hay API công cộng. Mặc định là **fake/MockClient để học và một endpoint công cộng có phương án dự phòng**.
12. **Hình thức đầu ra:** trước mắt **Markdown + source code**; xác nhận có cần xuất thêm DOCX, PDF hoặc LaTeX.
13. **Đánh giá:** xác nhận tỷ trọng ở B4 và yêu cầu thi giữa kỳ/cuối kỳ của cơ sở đào tạo.
14. **Quy mô lớp và cấu hình máy:** cần số người học, RAM trung bình, quyền cài phần mềm và mức ổn định Internet để hoàn thiện phương án lab.
15. **Khả năng tiếp cận:** xác nhận yêu cầu riêng về phông chữ, tương phản, phụ đề, trình đọc màn hình hoặc người học có nhu cầu hỗ trợ.
16. **Phạm vi kiểm thử:** xác nhận có thiết bị Android thật dùng chung và phiên bản Android tối thiểu cần hỗ trợ.
17. **Bản quyền/phân phối:** xác nhận giấy phép bộ tài liệu, quy định dùng ảnh AI và việc công khai đáp án.
18. **Thứ tự phê duyệt:** đề xuất phê duyệt kế hoạch A–J → storyline/đề cương chi tiết 15 bài → viết và kiểm chứng Bài 01 làm mẫu → chuẩn hóa → triển khai các bài còn lại.

### J1. Tiêu chí sẵn sàng chuyển giai đoạn

Chỉ bắt đầu viết đầy đủ Bài 01 khi đã chốt tối thiểu các mục 2, 4–12 và 17. Những mục còn lại có thể dùng mặc định đề xuất nhưng phải được ghi vào biên bản giả định.

---

## KẾT LUẬN GIAI ĐOẠN 1–2

Kế hoạch đã xác định baseline kỹ thuật, đối tượng, thời lượng, storyline, ma trận 15 bài, chuẩn đầu ra, cấu trúc xuất bản, template, công cụ và các quyết định cần phê duyệt. Bước hợp lệ tiếp theo là nhận phản hồi cho Phần J, sau đó xây dựng storyline chi tiết và đề cương từng bài; chưa chuyển sang viết đầy đủ Bài 01.
