# Đáp án và gợi ý Bài/Lab 14 — Persistence

## Đáp án trọng tâm

`toString` không phải schema. JSON decode trả dynamic, cần validation/mapping. Schema version khác app version. Unknown future version không được tự reset/overwrite. Enum index không ổn định. Save success chỉ sau awaited write. Timeout/app close không đảm bảo flush. Immutable snapshot ngăn mutation trong async gap. Cache có thể stale/evict; durable source có semantics khác. Restart test phải tạo repository/controller instance mới đọc cùng store.

## Khung bài tập

Mức 1 chọn store theo volume/query/security/transaction. Mức 2 codec settings có explicit enum/date mapping, invalid fixtures và fake store. Mức 3 sửa catch-empty, write race, enum index, migration overwrite. Mức 4 offline-first cần schema ladder, conflict, encryption threat model, backup/recovery và tests.

## Lời giải Lab 14

Task mapper validates id/title/dueAt/priority/completed; UTC ISO for instants, explicit enum wires. Envelope v1 has schemaVersion/savedAt/tasks. Codec validates root/list/items/duplicates. v0 migration converts `done`, adds medium priority; version 99 returns unsupported and no write.

`KeyValueStore` abstraction with SharedPreferencesAsync adapter and fake. Repository typed load results Empty/Success/Migrated/Corrupted/Unsupported/StorageFailure and save results. Startup states loading/empty/data/recovery. No catch→[]. Corrupted raw preserved/backup policy.

Save queue copies snapshot and serializes A/B; A failure cannot block B; “saved” only after success. Restart simulation creates controller B on same fake store and checks final state/Unicode/date.

## Lời giải thay thế

File/database accepted if repository contract and migration/tests equivalent. Skip-invalid-item policy accepted only if explicitly reports data loss; lab default fail whole. Legacy SharedPreferences API only if package/version/caching trade-off documented; current async API preferred.

## Lỗi cần phản hồi

- direct plugin calls in UI/domain;
- blind JSON casts;
- localized date string/enum index;
- unknown version treated corrupt/reset;
- mutable list captured for write;
- concurrent write order;
- prefs used for secrets;
- real plugin in all unit tests.

## Checklist đáp án

Schema document, fixtures/migrations, source/tests, typed result/state diagrams, write timeline, restart video/test, security/storage rationale, analyzer, nhật ký và hai extensions.
