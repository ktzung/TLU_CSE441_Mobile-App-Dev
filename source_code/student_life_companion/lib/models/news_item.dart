class NewsItem {
  const NewsItem({required this.id, required this.title, required this.body});

  final int id;
  final String title;
  final String body;

  factory NewsItem.fromJson(Map<String, Object?> json) {
    return NewsItem(
      id: json['id'] as int,
      title: json['title'] as String,
      body: json['body'] as String,
    );
  }
}
