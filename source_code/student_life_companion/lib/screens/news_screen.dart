import 'dart:async';

import 'package:flutter/material.dart';

import '../models/news_item.dart';
import '../services/news_service.dart';

class NewsScreen extends StatefulWidget {
  const NewsScreen({required this.newsService, super.key});
  final NewsService newsService;

  @override
  State<NewsScreen> createState() => _NewsScreenState();
}

class _NewsScreenState extends State<NewsScreen> {
  late Future<List<NewsItem>> _request;

  @override
  void initState() {
    super.initState();
    _request = widget.newsService.fetchNews();
  }

  void _retry() => setState(() => _request = widget.newsService.fetchNews());

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Thông báo tham khảo')),
      body: FutureBuilder<List<NewsItem>>(
        future: _request,
        builder: (context, snapshot) {
          if (snapshot.connectionState != ConnectionState.done) {
            return const Center(child: CircularProgressIndicator());
          }
          if (snapshot.hasError) {
            final message = snapshot.error is TimeoutException
                ? 'Yêu cầu quá thời gian.'
                : 'Không tải được dữ liệu.';
            return _ErrorState(message: message, onRetry: _retry);
          }
          final news = snapshot.data ?? [];
          if (news.isEmpty) {
            return const Center(child: Text('Chưa có thông báo.'));
          }
          return ListView.separated(
            padding: const EdgeInsets.all(12),
            itemCount: news.length,
            separatorBuilder: (_, _) => const Divider(),
            itemBuilder: (context, index) {
              final item = news[index];
              return ListTile(
                title: Text(item.title),
                subtitle: Text(item.body),
              );
            },
          );
        },
      ),
    );
  }
}

class _ErrorState extends StatelessWidget {
  const _ErrorState({required this.message, required this.onRetry});
  final String message;
  final VoidCallback onRetry;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          const Icon(Icons.cloud_off, size: 56),
          const SizedBox(height: 12),
          Text(message),
          const SizedBox(height: 12),
          FilledButton(onPressed: onRetry, child: const Text('Thử lại')),
        ],
      ),
    );
  }
}
