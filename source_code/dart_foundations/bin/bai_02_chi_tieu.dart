void main() {
  const studentName = 'Bình';
  final expenses = <double>[25000, 18000, 32000];
  var total = 0.0;

  for (final expense in expenses) {
    if (expense < 0) {
      print('Bỏ qua khoản chi không hợp lệ: $expense');
      continue;
    }
    total += expense;
  }

  final status = total <= 100000 ? 'trong ngân sách' : 'vượt ngân sách';
  print('$studentName đã chi ${total.toStringAsFixed(0)} đồng: $status.');
}
