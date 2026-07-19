typedef WeatherResult = ({double temperature, String description});

Future<WeatherResult> fetchWeather({bool fail = false}) async {
  await Future<void>.delayed(const Duration(milliseconds: 300));
  if (fail) throw Exception('Không thể kết nối máy chủ');
  return (temperature: 31.5, description: 'Có mây');
}

Future<void> main() async {
  print('Đang tải...');
  try {
    final (:temperature, :description) = await fetchWeather();
    print('$description, $temperature°C');
  } catch (error) {
    print('Có lỗi: $error');
  } finally {
    print('Đã kết thúc yêu cầu.');
  }
}
