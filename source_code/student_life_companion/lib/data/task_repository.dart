import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

import '../models/task_item.dart';

class TaskRepository {
  TaskRepository({SharedPreferencesAsync? preferences})
    : _preferences = preferences ?? SharedPreferencesAsync();

  static const _storageKey = 'tasks.v1';
  final SharedPreferencesAsync _preferences;

  Future<List<TaskItem>> load() async {
    final encoded = await _preferences.getString(_storageKey);
    if (encoded == null || encoded.isEmpty) return [];
    try {
      final values = jsonDecode(encoded) as List<Object?>;
      return values
          .map((value) => TaskItem.fromJson(value! as Map<String, Object?>))
          .toList();
    } on FormatException {
      return [];
    } on TypeError {
      return [];
    }
  }

  Future<void> save(List<TaskItem> tasks) async {
    final encoded = jsonEncode(tasks.map((task) => task.toJson()).toList());
    await _preferences.setString(_storageKey, encoded);
  }
}
