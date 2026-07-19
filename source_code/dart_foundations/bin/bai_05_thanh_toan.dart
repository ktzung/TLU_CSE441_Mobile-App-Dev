abstract interface class PaymentMethod {
  String pay(int amount);
}

class CashPayment implements PaymentMethod {
  @override
  String pay(int amount) => 'Đã thu $amount đồng tiền mặt';
}

class StudentCardPayment implements PaymentMethod {
  StudentCardPayment(this.balance);

  int balance;

  @override
  String pay(int amount) {
    if (amount > balance) return 'Số dư không đủ';
    balance -= amount;
    return 'Đã trừ $amount đồng; còn $balance đồng';
  }
}

void checkout(PaymentMethod method, int amount) => print(method.pay(amount));

void main() {
  checkout(CashPayment(), 30000);
  checkout(StudentCardPayment(50000), 30000);
}
