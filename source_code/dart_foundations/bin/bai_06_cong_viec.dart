class Task {
  const Task(this.title, {this.isDone = false, required this.priority});

  final String title;
  final bool isDone;
  final int priority;
}

List<T> sortedCopy<T>(List<T> items, int Function(T, T) compare) {
  return [...items]..sort(compare);
}

void main() {
  const tasks = <Task>[
    Task('Nộp bài Flutter', priority: 1),
    Task('Đọc chương Dart', isDone: true, priority: 2),
    Task('Mua giáo trình', priority: 3),
  ];
  final pending = tasks.where((task) => !task.isDone).toList();
  final ordered = sortedCopy(
    pending,
    (a, b) => a.priority.compareTo(b.priority),
  );
  for (final task in ordered) {
    print('${task.priority}. ${task.title}');
  }
}
