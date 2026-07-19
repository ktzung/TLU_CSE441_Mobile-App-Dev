class Book {
  Book({required this.id, required this.title, required this.author});

  final String id;
  String title;
  final String author;
  bool _isBorrowed = false;

  bool get isBorrowed => _isBorrowed;

  bool borrow() {
    if (_isBorrowed) return false;
    _isBorrowed = true;
    return true;
  }

  void giveBack() => _isBorrowed = false;

  @override
  String toString() =>
      '$title – $author (${_isBorrowed ? 'đã mượn' : 'có sẵn'})';
}

void main() {
  final book = Book(id: 'D01', title: 'Dart cho người mới', author: 'Cô Minh');
  print(book);
  print('Mượn lần 1: ${book.borrow()}');
  print('Mượn lần 2: ${book.borrow()}');
}
