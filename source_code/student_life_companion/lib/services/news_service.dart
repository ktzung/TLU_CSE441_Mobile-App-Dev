import 'dart:convert';

import 'package:http/http.dart' as http;

import '../models/news_item.dart';

class NewsService {
  NewsService({http.Client? client}) : _client = client ?? http.Client();

  final http.Client _client;

  Future<List<NewsItem>> fetchNews() async {
    final uri = Uri.https('jsonplaceholder.typicode.com', '/posts', {
      '_limit': '10',
    });
    final response = await _client.get(uri).timeout(const Duration(seconds: 8));
    if (response.statusCode != 200) {
      throw NewsException('Máy chủ trả mã ${response.statusCode}.');
    }
    final values = jsonDecode(utf8.decode(response.bodyBytes)) as List<Object?>;
    return values
        .map((value) => NewsItem.fromJson(value! as Map<String, Object?>))
        .toList();
  }

  void close() => _client.close();
}

class NewsException implements Exception {
  const NewsException(this.message);
  final String message;

  @override
  String toString() => message;
}
