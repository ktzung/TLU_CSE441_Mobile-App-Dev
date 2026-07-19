import 'package:flutter/material.dart';

import 'data/task_repository.dart';
import 'screens/home_screen.dart';
import 'services/news_service.dart';

class StudentLifeApp extends StatelessWidget {
  const StudentLifeApp({
    required this.taskRepository,
    required this.newsService,
    super.key,
  });

  final TaskRepository taskRepository;
  final NewsService newsService;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Student Life Companion',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: HomeScreen(
        taskRepository: taskRepository,
        newsService: newsService,
      ),
    );
  }
}
