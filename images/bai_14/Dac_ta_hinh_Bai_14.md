# Đặc tả hình minh họa Bài 14

## Hình 14.1 — Persistence layers

Domain Task↔Mapper↔Payload Codec↔KeyValueStore↔SharedPreferencesAsync, với trust boundary/error labels. UI không nối trực tiếp plugin.

## Hình 14.2 — Migration ladder

v0(done/no priority)→v1(isCompleted/priority)→future; unknown version đi nhánh Protect/Update, không reset.

## Hình 14.3 — Corruption decision

Absent→Empty, Valid→Loaded, Migratable→Migrated, Broken→Backup/Recovery, Future→Unsupported. Dùng distinct shapes.

## Hình 14.4 — Write race

A old/B new completions đảo gây old final; serialized queue A→B cho new final. Snapshot icon khóa list tại schedule.

## Hình 14.5 — Restart proof

Controller A save/dispose; durable store ở giữa; Controller B new load same state. Phân biệt hot memory và durable. Xuất SVG/PNG, font ≥24 px, alt text đầy đủ.
