double calculateAverage({
  required double assignment,
  required double midterm,
  required double finalExam,
}) {
  return assignment * 0.2 + midterm * 0.3 + finalExam * 0.5;
}

String classify(double average) {
  if (average >= 8.5) return 'Giỏi';
  if (average >= 7) return 'Khá';
  if (average >= 5) return 'Đạt';
  return 'Cần cố gắng';
}

void main() {
  final average = calculateAverage(assignment: 9, midterm: 7.5, finalExam: 8);
  print('Điểm: ${average.toStringAsFixed(1)} - ${classify(average)}');
}
