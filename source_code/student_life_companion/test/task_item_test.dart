import 'package:flutter_test/flutter_test.dart';
import 'package:student_life_companion/models/task_item.dart';

void main() {
  test('TaskItem chuyển JSON hai chiều', () {
    const original = TaskItem(id: '1', title: 'Nộp bài', note: 'Trước 17 giờ');
    final restored = TaskItem.fromJson(original.toJson());
    expect(restored.id, original.id);
    expect(restored.title, original.title);
    expect(restored.note, original.note);
  });
}
