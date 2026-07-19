import 'package:flutter/material.dart';

import 'app.dart';
import 'data/task_repository.dart';
import 'services/news_service.dart';

void main() {
  runApp(
    StudentLifeApp(
      taskRepository: TaskRepository(),
      newsService: NewsService(),
    ),
  );
}
