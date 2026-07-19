import 'package:test/test.dart';

import '../bin/bai_03_tinh_diem.dart';
import '../bin/bai_04_sach.dart';
import '../bin/bai_07_thoi_tiet.dart';

void main() {
  test('tính điểm theo đúng trọng số', () {
    expect(calculateAverage(assignment: 10, midterm: 10, finalExam: 10), 10);
  });

  test('không thể mượn sách hai lần liên tiếp', () {
    final book = Book(id: '1', title: 'Dart', author: 'An');
    expect(book.borrow(), isTrue);
    expect(book.borrow(), isFalse);
  });

  test('weather trả record hợp lệ', () async {
    final weather = await fetchWeather();
    expect(weather.temperature, greaterThan(-100));
  });
}
