# Bài 05 — Kế thừa, trừu tượng, giao diện và đa hình trong Dart

## 1. Câu chuyện mở đầu: hàm thanh toán ngày càng dài

Căng tin trường ban đầu chỉ nhận tiền mặt. Minh viết `checkout(amount)` và mọi thứ ổn. Khi thêm ví điện tử, thẻ ngân hàng và chuyển khoản, hàm xuất hiện chuỗi `if/else`: kiểm tra loại, tính phí, xác thực hạn mức và tạo biên nhận. Mỗi phương thức mới buộc sửa hàm trung tâm; một lần thêm voucher vô tình làm nhánh tiền mặt tính phí hai lần.

Điều khác nhau không phải dữ liệu đơn thuần mà là **hành vi**. Nếu mọi phương thức tuân theo một hợp đồng `pay`, checkout có thể gửi cùng thông điệp và object cụ thể tự quyết định cách xử lý. Đây là đa hình. Abstract class/interface mô tả hợp đồng; implementation cung cấp hành vi; kế thừa có thể chia sẻ implementation khi tồn tại quan hệ thật sự.

Tuy nhiên, kế thừa dễ bị lạm dụng. `Car extends Engine` sai vì xe **có** động cơ, không **là** động cơ. Bài này đặt `extends`, `implements`, `mixin` và composition vào cùng bức tranh để chọn công cụ theo quan hệ, không theo thói quen.

## 2. Mục tiêu và bản đồ quyết định

Sau bài, người học có thể:

- giải thích superclass, subclass, override và dynamic dispatch;
- dùng `abstract class`, `abstract interface class`, `interface class`, `base`, `final`, `sealed` ở mức phù hợp;
- phân biệt `extends`, `implements`, `with` và composition;
- gọi constructor cha, hiểu initialization order;
- áp dụng substitutability/Liskov trong thiết kế;
- dùng sealed hierarchy và pattern matching cho tập kiểu đóng;
- nhận diện fragile base class, type-check branching và inheritance sai quan hệ;
- thiết kế hệ thống mở rộng mà caller phụ thuộc abstraction;
- test contract chung và hành vi subtype.

```text
Cần nhiều object cùng hành vi?
  ├─ Chỉ cần hợp đồng → interface/abstract interface
  ├─ Có implementation + invariant chung thật → base/abstract class
  ├─ Chia sẻ capability ngang → mixin
  └─ Một object sử dụng object khác → composition (ưu tiên mặc định)
```

## 3. Kế thừa và quan hệ “is-a”

```dart
class PaymentMethod {
  PaymentMethod(this.label);
  final String label;
}

class CashPayment extends PaymentMethod {
  CashPayment() : super('Tiền mặt');
}
```

`CashPayment` kế thừa member public/protected-by-library có thể truy cập từ `PaymentMethod` và là một `PaymentMethod` về kiểu. Biến kiểu cha có thể giữ object con:

```dart
PaymentMethod method = CashPayment();
print(method.label);
```

Kế thừa tạo coupling mạnh: subclass phụ thuộc cấu trúc/hành vi lớp cha. Chỉ dùng để reuse vài dòng thường dẫn đến hierarchy giả. Hỏi: “mọi CashPayment có thể thay PaymentMethod ở mọi nơi mà contract không vỡ không?” Nếu có, quan hệ is-a có cơ sở.

Không nhầm type hierarchy với taxonomy đời thực. Mô hình phục vụ hành vi phần mềm; đôi khi composition phù hợp hơn dù ngôn ngữ tự nhiên nói “là một”.

## 4. Override và dynamic dispatch

```dart
abstract class PaymentMethod {
  const PaymentMethod(this.label);
  final String label;

  int calculateFee(int amount) => 0;
}

final class CardPayment extends PaymentMethod {
  const CardPayment() : super('Thẻ');

  @override
  int calculateFee(int amount) => (amount * 0.02).ceil();
}
```

Khi gọi qua biến kiểu cha:

```dart
PaymentMethod method = const CardPayment();
print(method.calculateFee(100000)); // 2000
```

Compile-time type quyết định member nào được phép gọi; runtime type quyết định implementation override nào chạy. Trình tự:

1. Compiler xác nhận `PaymentMethod` có `calculateFee`.
2. Runtime nhìn object là `CardPayment`.
3. Method override của CardPayment được gọi.
4. Kết quả trả về caller.

> [!NOTE]
> **Deep Dive: Cơ chế Virtual Method Table (V-Table)**
> 
> Tại sao Runtime lại biết phải gọi hàm `calculateFee` của `CardPayment` chứ không phải của `PaymentMethod`? 
> Đó là nhờ cơ chế **V-Table (Virtual Method Table)**. Dưới nắp ca-pô (Under-the-hood), mỗi khi bạn tạo một Class có các phương thức có thể bị ghi đè (override), trình biên dịch Dart sẽ tạo ra một mảng ngầm chứa con trỏ (pointers) trỏ tới các hàm thực tế của class đó.
> Khi biến `method` (kiểu `PaymentMethod`) nhưng chứa object `CardPayment` gọi hàm, hệ thống sẽ tra cứu V-Table của object thực tế (V-Table của `CardPayment`) và gọi đúng địa chỉ hàm đã được override. Nhờ V-Table, đa hình hoạt động mượt mà dù phải trả giá bằng một chi phí cực nhỏ (overhead) cho việc tra cứu mảng ở runtime.

`@override` không bắt buộc runtime nhưng giúp analyzer bắt sai tên/chữ ký. Không overload theo kiểu tham số như Java; Dart chọn method theo tên, optional/named parameters và type system.

## 5. Abstract class và abstract member

Abstract class không thể được instantiate trực tiếp và có thể chứa cả contract lẫn implementation:

```dart
abstract class PaymentMethod {
  const PaymentMethod(this.label);

  final String label;
  int calculateFee(int amount);

  void validateAmount(int amount) {
    if (amount <= 0) {
      throw ArgumentError.value(amount, 'amount', 'phải dương');
    }
  }
}
```

Subclass `extends` thừa hưởng `validateAmount` và phải cài abstract `calculateFee`, trừ khi nó cũng abstract. Lớp nền phù hợp khi implementation chung liên quan invariant chung có nghĩa.

Sai lầm: tạo `AbstractBaseService` chỉ có helper logging/validation rồi bắt mọi service kế thừa. Điều này khóa single inheritance và tạo quan hệ không tự nhiên. Helper/composed collaborator thường linh hoạt hơn.

Câu kiểm tra: nếu thay implementation chung bằng collaborator, hierarchy còn ý nghĩa is-a không? Nếu không, composition có thể tốt hơn.

## 6. Interface trong Dart và class modifiers

Mọi class Dart truyền thống đều định nghĩa một interface ngầm, nhưng class modifiers làm ý định và quyền mở rộng rõ hơn.

```dart
abstract interface class PaymentGateway {
  Future<PaymentResult> pay(int amount);
}
```

`abstract interface class` dùng làm hợp đồng; code ngoài library có thể `implements` nhưng không `extends` để thừa hưởng implementation. `interface class` có thể được tạo nếu không abstract nhưng bị giới hạn extends ngoài library. `base class` yêu cầu subtype ngoài library tiếp tục base/final/sealed, bảo vệ implementation inheritance. `final class` không cho extends/implements ngoài library. `sealed class` đóng tập direct subtypes trong cùng library và hỗ trợ exhaustiveness.

Modifiers có tương tác và quy tắc phiên bản; hãy dựa analyzer/tài liệu Dart hiện hành khi thiết kế package public. Trong ứng dụng nội bộ, dùng modifier để truyền ý định, không cần phô diễn mọi loại.

## 7. `implements`: nhận hợp đồng, không nhận implementation

```dart
abstract interface class FeePolicy {
  int feeFor(int amount);
}

final class PercentageFee implements FeePolicy {
  const PercentageFee(this.percent);
  final double percent;

  @override
  int feeFor(int amount) => (amount * percent).ceil();
}
```

Khi `implements`, lớp phải cung cấp mọi member của interface, kể cả member concrete trong class được implements (vì không thừa hưởng body). Điều này giảm coupling implementation.

Một class có thể implements nhiều interfaces:

```dart
final class WalletGateway implements PaymentGateway, Closable { ... }
```

Tránh interface “béo” buộc implementation giả/throw `UnsupportedError`. Interface Segregation: chia capability theo consumer. Nếu một gateway chỉ đọc mà interface bắt `refund`, contract có thể quá rộng.

## 8. Constructor cha và thứ tự khởi tạo

Constructor không được kế thừa tự động. Subclass gọi constructor cha trong initializer list:

```dart
class CardPayment extends PaymentMethod {
  CardPayment({required this.lastFour, required this.limit})
      : assert(lastFour.length == 4),
        super('Thẻ •••• $lastFour');

  final String lastFour;
  final int limit;
}
```

Thứ tự khái niệm:

1. arguments được evaluate;
2. initializer của subclass chạy theo quy tắc ngôn ngữ;
3. constructor superclass hoàn tất trước body subclass;
4. body subclass chạy;
5. object hoàn chỉnh được trả.

Không gọi overridable method từ constructor lớp nền: subtype fields có thể chưa sẵn sàng, dynamic dispatch chạy vào override quá sớm. Constructor nên thiết lập invariant trực tiếp/private helpers không override.

`super` cũng gọi implementation cha khi override muốn mở rộng:

```dart
@override
void validateAmount(int amount) {
  super.validateAmount(amount);
  if (amount > limit) throw StateError('Vượt hạn mức');
}
```

Nhưng siết precondition như vậy có thể vi phạm substitutability nếu contract cha chấp nhận mọi amount dương.

## 9. Nguyên tắc thay thế Liskov

Một subtype phải dùng được ở nơi cần supertype mà không phá kỳ vọng hợp lý. Không chỉ “compile được”. Xét contract:

```dart
abstract interface class PaymentMethod {
  /// Với mọi amount > 0, trả success/failure nghiệp vụ; không ném lỗi loại phương thức.
  PaymentResult pay(int amount);
}
```

Subtype vi phạm nếu chỉ chấp nhận amount > 100.000 mà contract không nói; trả null; fee âm; hoặc ném `UnimplementedError`. Quy tắc thường diễn đạt:

- không siết precondition;
- không làm yếu postcondition;
- giữ invariant của supertype;
- không tạo side effect bất ngờ.

Card có hạn mức vẫn có thể hợp lệ nếu `pay` contract cho phép typed failure; nó không ném exception trái kỳ vọng. Đây là lý do result type quan trọng.

Contract tests chạy cùng test suite cho mọi implementation giúp biến Liskov thành bằng chứng thực thi.

## 10. Đa hình thay cho type-check branching

Thiết kế yếu:

```dart
int fee(Object method, int amount) {
  if (method is CashPayment) return 0;
  if (method is CardPayment) return (amount * .02).ceil();
  throw UnsupportedError('Unknown payment');
}
```

Mỗi subtype mới sửa hàm. Thiết kế đa hình:

```dart
int total(PaymentMethod method, int amount) {
  return amount + method.calculateFee(amount);
}
```

Danh sách heterogeneous vẫn type-safe:

```dart
final methods = <PaymentMethod>[
  const CashPayment(),
  CardPayment(lastFour: '4242', limit: 500000),
];

for (final method in methods) {
  print(total(method, 100000));
}
```

Không phải mọi `switch` theo type đều xấu. Với sealed algebraic data type và operation thuộc consumer, exhaustive pattern matching có thể rõ hơn. Vấn đề là tập subtype mở nhưng central switch phải sửa liên tục, hoặc logic đáng lẽ thuộc object.

## 11. Sealed classes và pattern matching

Result có tập trạng thái đóng:

```dart
sealed class PaymentResult {
  const PaymentResult();
}

final class PaymentSuccess extends PaymentResult {
  const PaymentSuccess(this.receipt);
  final Receipt receipt;
}

final class PaymentFailure extends PaymentResult {
  const PaymentFailure(this.reason);
  final String reason;
}
```

Pattern match:

```dart
String message(PaymentResult result) => switch (result) {
  PaymentSuccess(:final receipt) => 'Thành công: ${receipt.reference}',
  PaymentFailure(:final reason) => 'Thất bại: $reason',
};
```

Analyzer kiểm tra exhaustiveness vì direct subtypes nằm cùng library. Sealed hierarchy phù hợp state/result/commands có tập biến thể do thư viện kiểm soát. Interface phù hợp extension point mở cho third-party implementations. Đừng sealed mọi abstraction nếu mục tiêu là plugin mở rộng.

## 12. Mixin: capability tái sử dụng có điều kiện

Mixin chia sẻ implementation ngang hierarchy:

```dart
mixin TransactionLogging on PaymentMethod {
  void logAttempt(int amount) {
    print('[$label] amount=$amount');
  }
}

class DebugCardPayment extends CardPayment with TransactionLogging { ... }
```

`on PaymentMethod` yêu cầu host có interface/member cần dùng. Mixin không có generative constructor và không nên trở thành nơi giấu state/lifecycle phức tạp khó thấy.

Ví dụ thực tế Flutter: nhiều State classes dùng mixin như ticker provider. 

> [!WARNING]
> **Deep Dive: Ranh giới sinh tử giữa Interface (`implements`) và Mixin (`with`)**
> 
> Điểm chung là cả hai đều cho phép bạn tái sử dụng trên nhiều Class mà không bị trói buộc bởi hệ thống đơn kế thừa (Single Inheritance). Nhưng sự khác biệt cốt lõi là:
> - **Interface (`implements`)**: Chỉ cung cấp **Hợp đồng (Contract)**. Nó bắt buộc Class của bạn phải tự viết code thực thi (implementation). Dùng khi bạn muốn định nghĩa các loại cổng thanh toán khác nhau nhưng logic bên trong hoàn toàn khác biệt.
> - **Mixin (`with`)**: Cung cấp cả **Hợp đồng lẫn Code thực thi (Implementation)**. Dùng khi bạn có một khối logic chung (như Tracking, Animation) muốn "tiêm" thẳng vào nhiều Class khác nhau mà không phải viết lại mã.
> 
> *Quy tắc ngón cái:* Đừng bao giờ dùng Mixin để định nghĩa một Object. Mixin chỉ đóng vai trò như "gia vị" thêm thắt khả năng cho một Object chính.

Nếu logging cần cấu hình, sink, redaction và test, injected `Logger` thường tốt hơn mixin vì dependency tường minh.

## 13. Composition over inheritance

Phí là policy có thể thay đổi độc lập:

```dart
final class CardPayment implements PaymentMethod {
  CardPayment({required FeePolicy feePolicy}) : _feePolicy = feePolicy;
  final FeePolicy _feePolicy;

  @override
  PaymentResult pay(int amount) {
    final fee = _feePolicy.feeFor(amount);
    // authorize and create result
  }
}
```

`CardPayment has-a FeePolicy`. Có thể thay `PercentageFee`, `FreePromotionFee`, fake trong test mà không tạo `FreePromotionCardPayment extends...`. Composition tránh explosion của các tổ hợp: Card+Logging+Discount+Retry.

Ưu điểm: dependency tường minh, thay runtime, test riêng, không phụ thuộc protected internals. Chi phí: nhiều object/delegation. Kế thừa vẫn hữu ích cho taxonomy ổn định và invariant/implementation chung thực sự.

Heuristic: ưu tiên composition; chọn inheritance khi subtype contract và substitutability đã rõ, không chỉ để giảm copy-paste.

## 14. Ví dụ hoàn chỉnh: checkout theo abstraction

```dart
abstract interface class PaymentMethod {
  String get label;
  PaymentResult pay(int amount);
}

final class CheckoutService {
  const CheckoutService();

  ReceiptView checkout(PaymentMethod method, int amount) {
    if (amount <= 0) {
      return const ReceiptView.error('Số tiền phải dương.');
    }
    final result = method.pay(amount);
    return switch (result) {
      PaymentSuccess(:final receipt) => ReceiptView.success(
          title: method.label,
          total: receipt.total,
          reference: receipt.reference,
        ),
      PaymentFailure(:final reason) => ReceiptView.error(reason),
    };
  }
}
```

Input–processing–output:

- Input: abstraction `PaymentMethod`, amount.
- Validation: service kiểm tra rule chung amount dương.
- Dispatch: gọi `method.pay`; runtime chọn Cash/Wallet/Card.
- Domain result: subtype trả success/failure.
- Mapping: switch kín chuyển result thành view data.
- Output: `ReceiptView`, không print trong domain.

Thêm `BankTransferPayment` chỉ cần implementation + tests; service không đổi nếu contract đủ. Nếu service phải sửa, hỏi operation mới thuộc result mapping hay contract chưa đủ.

## 15. Lỗi compiler/runtime và cách đọc

**Missing concrete implementation**

```text
Missing concrete implementation of 'PaymentMethod.pay'.
```

Class concrete implements/extends abstract contract nhưng chưa override đúng chữ ký. Kiểm tra tên, return type, named parameters và `@override`.

**Invalid override**

```text
'CardPayment.pay' isn't a valid override of 'PaymentMethod.pay'.
```

Subtype đổi parameter/return không tương thích. Đọc cả hai signatures; không dùng `dynamic` để né.

**Abstract class instantiated**

```text
Abstract classes can't be instantiated.
```

Caller đang `PaymentMethod()`. Tạo concrete implementation hoặc factory có chủ ý.

**Exhaustive switch thiếu case**

Analyzer báo switch expression không bao phủ subtype mới. Đây là lợi ích sealed: buộc cập nhật consumer.

**NoSuchMethod do dynamic**

Dữ liệu bị ép dynamic và gọi member không tồn tại. Giữ collection kiểu `List<PaymentMethod>`, không `List<dynamic>`.

**UnsupportedError từ subtype**

Không phải lỗi compiler nhưng là mùi interface quá rộng/Liskov vi phạm. Tách interface hoặc thiết kế typed capability.

## 16. Khi dùng và không dùng từng công cụ

| Công cụ | Dùng khi | Tránh khi |
|---|---|---|
| `extends` | is-a, substitutable, cần implementation/invariant chung | chỉ muốn helper/code reuse |
| `implements` | cần contract và nhiều implementation | muốn kế thừa body |
| abstract class | contract + state/implementation chung | class nền rỗng không ý nghĩa |
| sealed class | tập subtype đóng, exhaustive switch | extension point plugin mở |
| mixin | capability implementation ngang | dependency/state/lifecycle phức tạp |
| composition | has-a/uses-a, policy thay được | delegation quá vụn không mang giá trị |

Đừng thiết kế hierarchy sâu. Hai–ba tầng đã cần lý do mạnh. Prefer leaf classes `final` khi không thiết kế cho subclassing; subclassing là API contract cần bảo trì.

## 17. Kiểm thử đa hình và contract

```dart
void paymentContract(
  String name,
  PaymentMethod Function() create,
) {
  group('$name contract', () {
    test('rejects non-positive amount consistently', () {
      expect(() => create().pay(0), throwsArgumentError);
    });

    test('success never has a negative fee', () {
      final result = create().pay(100000);
      if (result case PaymentSuccess(:final receipt)) {
        expect(receipt.fee, greaterThanOrEqualTo(0));
      }
    });
  });
}
```

Chạy contract cho Cash/Wallet/Card. Test đặc thù kiểm tra phí/hạn mức. Test CheckoutService bằng fake implementation mới để chứng minh caller không type-check concrete types.

Không mock method nội bộ của subtype. Test public contract. Mutation test: thêm branch type-check vào service hoặc fee âm, xem test nào bắt. Nếu không test nào đỏ, evidence còn yếu.

## 18. Hình minh họa, câu hỏi và tự học

Hình đề xuất:

1. **Dynamic dispatch:** biến `PaymentMethod` trỏ Card object; call đi vào override Card.
2. **Inheritance vs composition:** cây subtype bên trái, object graph `Card → FeePolicy → Logger` bên phải.
3. **Open/closed extension:** CheckoutService gọi interface; ba implementation và implementation thứ tư được cắm thêm.
4. **Sealed result:** success/failure branches hội tụ tại exhaustive switch.

Câu hỏi có đáp án:

1. `extends` khác `implements`? `extends` thừa hưởng implementation/type; `implements` chỉ nhận contract và phải cài members.
2. Compile-time vs runtime type? Kiểu compile quyết định member hợp lệ; runtime quyết định override.
3. Vì sao `@override` nên dùng? Analyzer phát hiện chữ ký/tên sai và truyền ý định.
4. Card limit có vi phạm Liskov? Không nếu contract cho typed failure; có thể vi phạm nếu ném lỗi ngoài contract/siết input.
5. Khi sealed tốt hơn interface? Khi library kiểm soát tập biến thể và cần exhaustive handling.
6. Mixin khác composition? Mixin chèn implementation vào class; composition giữ collaborator object tường minh.
7. Vì sao inheritance for reuse nguy hiểm? Coupling base internals và quan hệ is-a giả.
8. Interface quá rộng gây gì? Implementation giả/throw unsupported, vi phạm substitutability.

Tự học: lấy hierarchy “Employee–Manager–Contractor”, viết contract rồi tìm một subtype không thay thế được. Refactor capability thành interfaces/composition.

## 19. Bài tập bốn mức và kết nối Lab 05

### Mức 1 — Nhận biết

Với 12 khai báo, xác định extends/implements/mixin/composition và dự đoán override được gọi. Giải thích ba compiler errors về abstract member.

### Mức 2 — Vận dụng

Xây `NotificationChannel` với Email/SMS/InApp. Caller gửi qua interface; result có sent/failure; contract tests chung và test riêng.

### Mức 3 — Phân tích

Refactor `ReportExporter` dùng `if type` cho PDF/CSV/JSON. Quyết định operation thuộc subtype hay visitor/sealed switch. Chỉ ra Liskov risks và extension scenario.

### Mức 4 — Sáng tạo

Thiết kế checkout có FeePolicy, DiscountPolicy, PaymentGateway và Receipt. Vẽ object graph; nêu lifecycle; thêm gateway mới không sửa service; viết contract/property tests và phân tích bảo mật/idempotency.

### Kết nối Lab 05

Lab 05 hiện thực Cash/Wallet/Card, typed PaymentResult, CheckoutService đa hình, contract test và hai extensions. Trước lab, hãy viết bảng precondition/postcondition cho `pay`; trong lab, dùng bảng đó để review từng subtype thay vì chỉ kiểm tra output đẹp.
