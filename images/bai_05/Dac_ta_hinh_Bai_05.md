# Đặc tả hình minh họa Bài 05

## Hình 05.1 — Dynamic dispatch

Biến `PaymentMethod method` trỏ object `CardPayment`; call `calculateFee` đi qua bảng dispatch vào override Card. Có hai nhãn compile-time member check và runtime implementation. Alt text mô tả hai giai đoạn.

## Hình 05.2 — Type branch trước/sau

Trái: Checkout có ba nhánh Cash/Wallet/Card và mũi tên sửa trung tâm khi thêm Bank. Phải: Checkout→PaymentMethod, bốn implementations cắm ngoài; mũi tên “không sửa caller”. Màu đỏ cho coupling, xanh abstraction.

## Hình 05.3 — Inheritance vs composition

Cây lớp sâu CardWithDiscountWithLogging bị gạch cảnh báo; object graph Card→FeePolicy, DiscountPolicy, Logger ở bên cạnh. Nhãn is-a vs has-a/uses-a.

## Hình 05.4 — Sealed result

Pay phát nhánh Success(receipt) hoặc Failure(reason), hội tụ exhaustive switch thành ReceiptView. Có dấu check “compiler checks all variants”.

Xuất SVG + PNG 1600×900; font slide ≥24 px; patterns/icon bổ sung màu để accessibility; alt text không phụ thuộc màu.
