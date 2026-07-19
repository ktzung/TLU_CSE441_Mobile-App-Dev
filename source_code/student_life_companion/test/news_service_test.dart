import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:student_life_companion/services/news_service.dart';

void main() {
  test('parse danh sách tin khi server trả 200', () async {
    final client = MockClient(
      (_) async => http.Response.bytes(
        utf8.encode('[{"id":1,"title":"Lịch học","body":"Phòng A"}]'),
        200,
      ),
    );
    final service = NewsService(client: client);
    final news = await service.fetchNews();
    expect(news.single.title, 'Lịch học');
    service.close();
  });

  test('ném NewsException khi status khác 200', () async {
    final service = NewsService(
      client: MockClient((_) async => http.Response('Error', 500)),
    );
    expect(service.fetchNews(), throwsA(isA<NewsException>()));
    service.close();
  });
}
