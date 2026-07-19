import 'package:flutter/material.dart';

import '../data/task_repository.dart';
import '../models/task_item.dart';
import '../services/news_service.dart';
import 'news_screen.dart';
import 'task_form_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({
    required this.taskRepository,
    required this.newsService,
    super.key,
  });

  final TaskRepository taskRepository;
  final NewsService newsService;

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  var _tasks = <TaskItem>[];
  var _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadTasks();
  }

  Future<void> _loadTasks() async {
    final tasks = await widget.taskRepository.load();
    if (!mounted) return;
    setState(() {
      _tasks = tasks;
      _isLoading = false;
    });
  }

  Future<void> _saveTasks() => widget.taskRepository.save(_tasks);

  Future<void> _openForm([TaskItem? task]) async {
    final result = await Navigator.of(context).push<TaskItem>(
      MaterialPageRoute(builder: (_) => TaskFormScreen(initialTask: task)),
    );
    if (result == null) return;
    setState(() {
      final index = _tasks.indexWhere((item) => item.id == result.id);
      if (index == -1) {
        _tasks = [..._tasks, result];
      } else {
        _tasks = [..._tasks]..[index] = result;
      }
    });
    await _saveTasks();
  }

  Future<void> _toggle(TaskItem task, bool? value) async {
    final index = _tasks.indexOf(task);
    setState(() {
      _tasks = [..._tasks]..[index] = task.copyWith(isDone: value ?? false);
    });
    await _saveTasks();
  }

  Future<void> _delete(TaskItem task) async {
    setState(
      () => _tasks = _tasks.where((item) => item.id != task.id).toList(),
    );
    await _saveTasks();
  }

  @override
  Widget build(BuildContext context) {
    final completed = _tasks.where((task) => task.isDone).length;
    return Scaffold(
      appBar: AppBar(
        title: const Text('Student Life Companion'),
        actions: [
          IconButton(
            tooltip: 'Thông báo từ mạng',
            onPressed: () => Navigator.of(context).push<void>(
              MaterialPageRoute(
                builder: (_) => NewsScreen(newsService: widget.newsService),
              ),
            ),
            icon: const Icon(Icons.cloud_outlined),
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: _openForm,
        icon: const Icon(Icons.add),
        label: const Text('Thêm việc'),
      ),
      body: SafeArea(
        child: _isLoading
            ? const Center(child: CircularProgressIndicator())
            : CustomScrollView(
                slivers: [
                  SliverToBoxAdapter(
                    child: Padding(
                      padding: const EdgeInsets.all(16),
                      child: _SummaryCard(
                        total: _tasks.length,
                        completed: completed,
                      ),
                    ),
                  ),
                  if (_tasks.isEmpty)
                    const SliverFillRemaining(
                      hasScrollBody: false,
                      child: _EmptyTasks(),
                    )
                  else
                    SliverList.builder(
                      itemCount: _tasks.length,
                      itemBuilder: (context, index) {
                        final task = _tasks[index];
                        return Dismissible(
                          key: ValueKey(task.id),
                          background: Container(
                            color: Theme.of(context).colorScheme.errorContainer,
                          ),
                          onDismissed: (_) => _delete(task),
                          child: ListTile(
                            leading: Checkbox(
                              value: task.isDone,
                              onChanged: (value) => _toggle(task, value),
                            ),
                            title: Text(task.title),
                            subtitle: task.note.isEmpty
                                ? null
                                : Text(task.note),
                            onTap: () => _openForm(task),
                          ),
                        );
                      },
                    ),
                  const SliverPadding(padding: EdgeInsets.only(bottom: 88)),
                ],
              ),
      ),
    );
  }
}

class _SummaryCard extends StatelessWidget {
  const _SummaryCard({required this.total, required this.completed});
  final int total;
  final int completed;

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Wrap(
          spacing: 24,
          runSpacing: 8,
          children: [Text('Tổng: $total'), Text('Hoàn thành: $completed')],
        ),
      ),
    );
  }
}

class _EmptyTasks extends StatelessWidget {
  const _EmptyTasks();

  @override
  Widget build(BuildContext context) {
    return const Center(
      child: Padding(
        padding: EdgeInsets.all(24),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(Icons.task_alt, size: 64),
            SizedBox(height: 12),
            Text('Chưa có công việc. Hãy thêm việc đầu tiên.'),
          ],
        ),
      ),
    );
  }
}
