class TaskItem {
  const TaskItem({
    required this.id,
    required this.title,
    this.note = '',
    this.dueDate,
    this.isDone = false,
  });

  final String id;
  final String title;
  final String note;
  final DateTime? dueDate;
  final bool isDone;

  TaskItem copyWith({
    String? title,
    String? note,
    DateTime? dueDate,
    bool? isDone,
  }) {
    return TaskItem(
      id: id,
      title: title ?? this.title,
      note: note ?? this.note,
      dueDate: dueDate ?? this.dueDate,
      isDone: isDone ?? this.isDone,
    );
  }

  Map<String, Object?> toJson() => {
    'id': id,
    'title': title,
    'note': note,
    'dueDate': dueDate?.toIso8601String(),
    'isDone': isDone,
  };

  factory TaskItem.fromJson(Map<String, Object?> json) {
    return TaskItem(
      id: json['id'] as String,
      title: json['title'] as String,
      note: json['note'] as String? ?? '',
      dueDate: switch (json['dueDate']) {
        final String value => DateTime.tryParse(value),
        _ => null,
      },
      isDone: json['isDone'] as bool? ?? false,
    );
  }
}
