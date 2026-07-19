# Lab 05 — Thiết kế hệ thống phương thức thanh toán bằng trừu tượng và đa hình

## 1. Bối cảnh và yêu cầu nghiệp vụ

Căng tin của trường muốn cho sinh viên thanh toán học liệu bằng tiền mặt, ví điện tử hoặc thẻ ngân hàng. Phiên bản đầu dùng một hàm dài với nhiều nhánh `if (type == ...)`. Mỗi khi thêm phương thức mới, nhóm phải sửa hàm trung tâm, dễ làm hỏng các nhánh cũ. Bạn được giao refactor thành một mô hình có thể mở rộng bằng abstraction và polymorphism.

Mỗi giao dịch có số tiền dương. Tiền mặt không thu phí; ví điện tử thu 1% nhưng tối thiểu 1.000 đồng; thẻ ngân hàng thu 2% và có thể bị từ chối nếu vượt hạn mức. Hệ thống phải tính tổng khách cần trả, thực hiện thanh toán, trả kết quả có kiểu và in biên nhận. Một danh sách gồm nhiều phương thức cụ thể phải được xử lý qua cùng kiểu trừu tượng, không kiểm tra runtime type trong vòng lặp.

Sản phẩm bàn giao:

- abstraction `PaymentMethod` mô tả hợp đồng chung;
- ba implementation `CashPayment`, `EWalletPayment`, `CardPayment`;
- result object hoặc sealed hierarchy biểu diễn thành công/thất bại;
- `CheckoutService` phụ thuộc abstraction;
- test cho công thức phí, hạn mức, đa hình và extension mới;
- sơ đồ lớp, bảng quyết định nghiệp vụ và nhật ký lỗi.

## 2. Mục tiêu, kiến thức nền và chuẩn hoàn thành

Sau lab, người học phải phân biệt được kế thừa để tái sử dụng implementation với triển khai interface để tuân theo hợp đồng; giải thích dynamic dispatch; nhận diện Liskov Substitution Principle; và chọn composition khi một quan hệ không thực sự là “is-a”.

Bạn cần hoàn thành Bài 04, biết class, constructor, private state, enum/record căn bản và unit test. Tạo package:

```text
dart create -t console-full payment_demo
cd payment_demo
dart pub add dev:test
```

Một bài đạt yêu cầu khi: không có `if (method is CashPayment)` trong checkout; mọi implementation giữ hợp đồng chung; số tiền dùng kiểu số nhất quán; lỗi nghiệp vụ không bị nuốt; analyzer và test xanh; thêm một phương thức mới không cần sửa `CheckoutService`.

## 3. Phân tích miền và thiết kế hợp đồng

Tạo bảng quyết định trước khi code:

| Phương thức | Phí | Điều kiện từ chối | Dữ liệu riêng |
|---|---:|---|---|
| Tiền mặt | 0 | Không | Không |
| Ví điện tử | max(1%, 1.000) | Ví bị khóa | Tên nhà cung cấp |
| Thẻ | 2% | Tổng vượt hạn mức | 4 số cuối, hạn mức |

Không dùng `double` cho tiền nếu yêu cầu chính xác tuyệt đối; lab dùng `int` biểu diễn đồng để tránh sai số dấu phẩy động. Invariant: `amount > 0`, fee không âm và total bằng amount + fee.

Sơ đồ dự kiến:

```text
PaymentMethod (abstract interface class)
  label
  calculateFee(amount)
  pay(amount) -> PaymentResult
       ↑              ↑              ↑
  CashPayment   EWalletPayment   CardPayment

CheckoutService ---> PaymentMethod
```

`CheckoutService` không cần biết phí được tính thế nào. Nó gửi thông điệp `pay` tới object hiện tại; runtime chọn implementation tương ứng. Đây là dynamic dispatch.

## 4. Checkpoint 1 — Định nghĩa kiểu kết quả và hợp đồng

Tạo `lib/payment_result.dart`:

```dart
sealed class PaymentResult {
  const PaymentResult();
}

final class PaymentSuccess extends PaymentResult {
  const PaymentSuccess({
    required this.amount,
    required this.fee,
    required this.reference,
  });

  final int amount;
  final int fee;
  final String reference;
  int get total => amount + fee;
}

final class PaymentFailure extends PaymentResult {
  const PaymentFailure(this.reason);
  final String reason;
}
```

Sau đó tạo hợp đồng:

```dart
abstract interface class PaymentMethod {
  String get label;
  int calculateFee(int amount);
  PaymentResult pay(int amount);
}
```

Tại sao không trả `bool`? `bool` nói được thành/bại nhưng không mang phí, mã tham chiếu hay lý do. Tại sao không ném exception cho thẻ vượt hạn mức? Đây là kết quả nghiệp vụ có thể dự đoán; result object giúp caller xử lý tường minh. Dữ liệu lập trình sai như amount âm vẫn có thể ném `ArgumentError`.

Điểm dừng: code compile dù chưa có implementation; viết một test pattern matching hoặc `switch` result và xác nhận sealed type buộc xử lý đủ nhánh.

## 5. Checkpoint 2 — Tiền mặt và quy tắc validation chung

Tạo `CashPayment` triển khai hợp đồng. Trước khi tính phí hay trả kết quả, amount phải dương. Để tránh lặp, có thể dùng hàm top-level private trong cùng library hoặc một validator dùng chung; chưa cần tạo abstract base class chỉ để chia sẻ một dòng.

```dart
final class CashPayment implements PaymentMethod {
  @override
  String get label => 'Tiền mặt';

  @override
  int calculateFee(int amount) {
    _requirePositive(amount);
    return 0;
  }

  @override
  PaymentResult pay(int amount) {
    final fee = calculateFee(amount);
    return PaymentSuccess(
      amount: amount,
      fee: fee,
      reference: 'CASH-$amount',
    );
  }
}
```

Test amount `100000` có fee 0, total 100000; amount 0 và âm ném `ArgumentError`. Không test private helper; test hành vi công khai.

Điểm dừng: implementation có thể gán vào biến `PaymentMethod`; caller chỉ dùng member trong hợp đồng.

## 6. Checkpoint 3 — Ví điện tử và công thức làm tròn

`EWalletPayment` nhận `provider` và `isLocked`. Validation provider không rỗng. Phí là 1% của amount, tối thiểu 1.000 đồng. Vì tiền là `int`, ghi rõ quy tắc làm tròn; ví dụ dùng `(amount * 1 / 100).ceil()`.

Kiểm thử biên:

- amount 50.000 → 1% là 500, phí tối thiểu 1.000;
- amount 100.000 → phí 1.000;
- amount 100.100 → phí 1.001 nếu làm tròn lên;
- ví khóa → `PaymentFailure`, không tạo success;
- provider trắng → constructor từ chối.

Không trả fee âm hoặc âm thầm coi ví khóa là thành công. `pay` có thể gọi `calculateFee`, nhưng chỉ sau khi kiểm tra trạng thái khóa nếu bạn muốn tránh tính toán thừa. Hãy giữ `calculateFee` thuần để dễ test.

Điểm dừng: công thức được ghi trong README và test tại điểm ngay dưới, đúng và trên ngưỡng tối thiểu.

## 7. Checkpoint 4 — Thẻ ngân hàng và invariant hạn mức

`CardPayment` nhận `lastFourDigits` và `limit`. Chỉ nhận đúng bốn chữ số; limit phải dương. Phí 2%, quy tắc làm tròn lên. Điều kiện duyệt cần nói rõ: hạn mức áp dụng cho amount gốc hay total gồm phí. Trong lab này, dùng `amount + fee <= limit`.

```dart
@override
PaymentResult pay(int amount) {
  final fee = calculateFee(amount);
  final total = amount + fee;
  if (total > limit) {
    return const PaymentFailure('Vượt hạn mức thẻ.');
  }
  return PaymentSuccess(
    amount: amount,
    fee: fee,
    reference: 'CARD-$lastFourDigits',
  );
}
```

Test total đúng bằng limit phải thành công; lớn hơn một đồng phải thất bại. Test mã thẻ có chữ, ba số hoặc năm số bị từ chối. Không lưu toàn bộ số thẻ và không in dữ liệu nhạy cảm.

Điểm dừng: biên hạn mức được chứng minh bằng hai test sát nhau; failure không chứa `PaymentSuccess` nửa vời.

## 8. Checkpoint 5 — Checkout đa hình, không rẽ nhánh theo subtype

Tạo `CheckoutService`:

```dart
class CheckoutService {
  const CheckoutService();

  String checkout(PaymentMethod method, int amount) {
    final result = method.pay(amount);
    return switch (result) {
      PaymentSuccess(:final fee, :final total, :final reference) =>
        '${method.label}: tổng $total, phí $fee, mã $reference',
      PaymentFailure(:final reason) => '${method.label}: thất bại — $reason',
    };
  }
}
```

Tạo `List<PaymentMethod>` chứa ba object cụ thể và duyệt cùng một vòng lặp. Tuyệt đối không viết nhánh theo `runtimeType`; khác biệt hành vi đã nằm trong object.

Test với một fake method do test định nghĩa, trả success có phí cố định. Nếu service xử lý fake mà không sửa code production, thiết kế đã thể hiện Open/Closed ở mức phù hợp.

Điểm dừng: tìm toàn project với từ khóa `is CashPayment`, `runtimeType` và tên subtype trong `CheckoutService`; kết quả phải rỗng.

## 9. Checkpoint 6 — Kiểm tra nguyên tắc thay thế

Một subtype hợp lệ không được siết precondition trái với hợp đồng hoặc phá postcondition. Hợp đồng nói mọi method nhận amount dương; implementation thẻ không được yêu cầu amount phải trên 100.000 nếu điều đó không được công bố. `calculateFee` của mọi implementation phải trả số không âm. `pay` phải trả một `PaymentResult`, không trả null hoặc ném lỗi bất ngờ cho từ chối nghiệp vụ.

Viết contract test dùng factory:

```dart
void paymentContract(
  String name,
  PaymentMethod Function() create,
) {
  group('$name follows PaymentMethod contract', () {
    test('rejects non-positive amounts', () {
      expect(() => create().calculateFee(0), throwsArgumentError);
    });

    test('never produces a negative fee', () {
      expect(create().calculateFee(100000), greaterThanOrEqualTo(0));
    });
  });
}
```

Gọi contract test cho từng implementation. Test riêng vẫn cần cho quy tắc đặc thù; contract test bảo vệ hành vi chung.

Điểm dừng: thêm implementation mới có thể tái sử dụng contract test mà không copy test nền.

## 10. Tích hợp console và kết quả mong đợi

Trong `bin/payment_demo.dart`, tạo ba phương thức và gọi service với cùng amount. Sau đó tạo một giao dịch vượt hạn mức. Output có thể khác câu chữ nhưng phải chứa label, total/fee khi thành công và lý do khi thất bại:

```text
Tiền mặt: tổng 100000, phí 0, mã CASH-100000
Ví MoMo: tổng 101000, phí 1000, mã WALLET-MOMO
Thẻ •••• 4242: thất bại — Vượt hạn mức thẻ.
```

Presentation được phép format tiền; domain vẫn dùng `int`. Không nhúng `print` trong implementation vì việc đó làm test khó và buộc domain vào console.

Chạy `dart format .`, `dart analyze`, `dart test`, `dart run`. Lưu output và kết quả test vào bằng chứng nộp bài.

## 11. Ma trận kiểm thử bắt buộc

| Mã | Tình huống | Kết quả |
|---|---|---|
| T01 | amount 0/âm với mọi method | `ArgumentError` |
| T02 | cash 100.000 | fee 0, success |
| T03 | wallet 50.000 | fee tối thiểu 1.000 |
| T04 | wallet 100.100 | fee 1.001 |
| T05 | wallet bị khóa | failure đúng lý do |
| T06 | card total = limit | success |
| T07 | card total = limit + 1 | failure |
| T08 | lastFourDigits sai | constructor từ chối |
| T09 | list ba subtype | cùng checkout API, đúng hành vi |
| T10 | fake method mới | service không cần sửa |
| T11 | mọi subtype | fee không âm |
| T12 | success | total = amount + fee |

Ngoài assert loại result, kiểm tra field bên trong. Với failure, kiểm tra state của method không bị thay đổi ngoài ý muốn nếu bạn thêm balance hoặc transaction counter.

## 12. Lỗi thường gặp và quy trình chẩn đoán

**Service chứa chuỗi if theo loại:** abstraction chưa thực sự được dùng. Chuyển công thức và quyết định vào implementation.

**Dùng kế thừa chỉ để lấy validator:** tạo quan hệ “is-a” giả. Ưu tiên helper hoặc composition; chỉ tạo abstract base khi có invariant và implementation chung có ý nghĩa.

**Phí sai một đồng:** quy tắc làm tròn chưa thống nhất. Viết test quanh biên và ghi chính sách `ceil`, `floor` hay round.

**Thẻ vượt hạn mức vẫn success:** code so amount thay vì total. Đặt biến `total` có tên rõ và test sát biên.

**Failure bị ném exception:** phân biệt lỗi nghiệp vụ dự kiến với lỗi lập trình. Dùng result cho từ chối bình thường.

**Override quên annotation:** code có thể chạy nhưng dễ sai tên method. Dùng `@override`; analyzer sẽ phát hiện chữ ký không khớp.

**Ép kiểu trong vòng lặp:** dấu hiệu caller biết quá nhiều về subtype. Thêm hành vi cần thiết vào hợp đồng hoặc tạo collaborator phù hợp.

Nhật ký lỗi tối thiểu ba dòng theo mẫu: triệu chứng → giả thuyết → test nhỏ nhất → kết luận → sửa. Ít nhất một dòng phải liên quan thiết kế, không chỉ cú pháp.

## 13. Thử thách mở rộng

Chọn tối thiểu hai:

1. thêm `BankTransferPayment` mà không sửa service;
2. thêm `DiscountPolicy` bằng composition, áp trước phí;
3. tạo `FeePolicy` để nhiều ví dùng công thức khác nhau;
4. mô hình hóa pending transaction ngoài success/failure;
5. thêm idempotency key và giải thích vì sao cần khi retry;
6. tạo receipt object thay vì chuỗi presentation;
7. thêm async gateway giả để chuẩn bị cho HTTP;
8. dùng extension type hoặc value object cho `Money` và ngăn cộng khác đơn vị tiền.

Mỗi mở rộng phải có ít nhất hai test: happy path và boundary/failure. Nếu thêm subtype mà phải sửa một `switch` theo subtype trong service, hãy giải thích vì sao; thông thường đó là dấu hiệu extension chưa đúng mục tiêu.

## 14. Rubric 100 điểm

| Hạng mục | Điểm |
|---|---:|
| Hợp đồng `PaymentMethod` rõ và dùng đúng | 15 |
| Result model biểu diễn đủ success/failure | 10 |
| Cash và wallet đúng công thức/biên | 15 |
| Card validation và hạn mức đúng | 15 |
| Checkout đa hình, không type-check subtype | 15 |
| Contract test và unit test đặc thù | 15 |
| Cấu trúc, format, analyzer, tài liệu | 5 |
| Nhật ký lỗi và giải thích nguyên tắc thay thế | 5 |
| Hai mở rộng có test | 5 |
| **Tổng** | **100** |

Điểm liệt: không compile; hard-code kết quả theo subtype trong service; hoặc dùng `dynamic` để né hợp đồng. Việc test xanh không cứu một thiết kế vi phạm yêu cầu đa hình cốt lõi.

## 15. Gợi ý đáp án, câu hỏi bảo vệ và nộp bài

Đáp án có thể dùng `abstract class` thay cho `abstract interface class` nếu người học giải thích rằng lớp nền cung cấp implementation chung và không tạo diamond ambiguity. Sealed result có thể thay bằng record, nhưng sealed hierarchy dễ mở rộng và pattern match rõ. `PaymentMethod.pay` có thể async trong mở rộng; phần lõi giữ sync để tập trung vào polymorphism.

Câu hỏi bảo vệ:

1. Dynamic dispatch diễn ra ở dòng nào?
2. Vì sao `CheckoutService` không cần biết loại ví?
3. Trường hợp nào khiến subtype vi phạm Liskov?
4. Vì sao composition thích hợp cho fee policy?
5. Nếu thêm refund, nó thuộc hợp đồng hiện tại hay một capability riêng?

Nộp `lib`, `bin`, `test`, `pubspec.yaml`, README, sơ đồ lớp, bảng quyết định, output và nhật ký lỗi. README ghi rõ đơn vị tiền và quy tắc làm tròn.

Checklist cuối:

- [ ] Amount không dương bị từ chối nhất quán.
- [ ] Fee và total có test biên.
- [ ] Không lưu hoặc in toàn bộ số thẻ.
- [ ] Checkout không rẽ nhánh theo subtype.
- [ ] Mọi implementation chạy qua contract test.
- [ ] Thêm fake/new method không cần sửa service.
- [ ] Analyzer, test và console đều chạy thành công.
- [ ] Hai mở rộng có test và giải thích.

Lab hoàn thành khi bạn không chỉ “dùng được extends/implements”, mà chứng minh được abstraction làm giảm tri thức giữa các thành phần và cho phép thay implementation mà caller vẫn giữ nguyên.
