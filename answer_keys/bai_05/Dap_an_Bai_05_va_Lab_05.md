# Đáp án và gợi ý Bài/Lab 05 — Trừu tượng và đa hình

## Đáp án câu hỏi trọng tâm

`extends` nhận type + implementation và chỉ nên dùng cho quan hệ is-a/substitutable. `implements` nhận contract, lớp phải cài members. Compile-time type giới hạn member; runtime type chọn override. Card vượt hạn mức không vi phạm Liskov nếu contract `pay` cho phép typed failure; ném lỗi bất ngờ/siết input ngoài contract mới vi phạm. Sealed result phù hợp tập success/failure đóng; interface phù hợp extension point mở. Composition thích hợp FeePolicy/Logger vì chúng là collaborators thay đổi độc lập.

## Khung lời giải bài tập

Mức 1 phải dự đoán Card override dù biến kiểu PaymentMethod. Mức 2 NotificationChannel có `send` typed result, implementations Email/SMS/InApp và contract tests. Mức 3 ReportExporter: nếu exporters là extension mở, polymorphism; nếu data variants đóng và operations nhiều, cân nhắc sealed/visitor nhưng nêu trade-off. Mức 4 tách PaymentGateway, FeePolicy, DiscountPolicy và Receipt mapper; Checkout phụ thuộc interfaces.

## Lời giải Lab 05

Hợp đồng dùng `abstract interface class PaymentMethod` với label/calculateFee/pay. Amount dùng int đồng. `PaymentResult` sealed: success(amount, fee, reference), failure(reason). Cash fee 0. Wallet fee `max(ceil(1%),1000)`, locked trả failure. Card fee ceil 2%, total≤limit success; lastFour đúng bốn chữ số.

`CheckoutService` gọi `method.pay`, pattern-match result; không `is CashPayment`, runtimeType hoặc switch subtype. Test fake method mới chứng minh service không sửa.

Contract tests: amount không dương bị từ chối nhất quán; fee không âm; success total=amount+fee. Tests riêng kiểm 50.000/100.000/100.100 wallet, card đúng limit và vượt một đồng, locked/invalid card.

## Những lời giải thay thế được chấp nhận

`abstract class` hợp lệ nếu có validation/implementation chung thật. Record result được chấp nhận nếu xử lý đầy đủ, nhưng sealed rõ variants hơn. Async `pay` được chấp nhận nếu test không dùng network thật. Không bắt buộc inheritance; implements + composition thường tốt.

## Lỗi cần phản hồi

- Checkout switch concrete types: mở rộng không đóng, logic đặt sai.
- Base class chỉ để reuse helper: đề nghị composition/top-level helper.
- `UnsupportedError` cho method interface: interface quá rộng/Liskov.
- Fee double/int rounding không ghi policy: yêu cầu boundaries.
- Lưu toàn số thẻ/log: lỗi privacy/security.

## Checklist đáp án

Có contract/result diagram, decision table, implementation 3 methods, contract tests, 12 test matrix, output, nhật ký 3 lỗi và hai extensions không sửa CheckoutService.
