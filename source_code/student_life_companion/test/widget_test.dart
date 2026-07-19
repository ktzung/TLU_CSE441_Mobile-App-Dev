import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:student_life_companion/screens/task_form_screen.dart';

void main() {
  testWidgets('form báo lỗi khi tiêu đề rỗng', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: TaskFormScreen()));
    await tester.tap(find.text('Lưu'));
    await tester.pump();
    expect(find.text('Hãy nhập tiêu đề.'), findsOneWidget);
  });
}
