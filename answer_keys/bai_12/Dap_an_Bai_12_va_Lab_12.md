# Đáp án và gợi ý Bài/Lab 12 — Tương tác và Form

## Đáp án trọng tâm

TextFormField thêm FormField validation/onSaved. `validate()` không gọi `save()`. GlobalKey Form tạo một lần trong State. Validator phải đồng bộ/pure; async server check ở submit/debounced flow. TextFormField không dùng controller và initialValue cùng lúc. Owner controller/focus dispose. Double submit ngăn bằng guard + disabled control; server idempotency là lớp khác. Dirty nên so normalized current với initial. Mounted chỉ guard UI sau await.

## Khung bài tập

Mức 1 phân loại rule field/cross/server. Mức 2 registration form validators boundary/focus/password confirmation/fake submit. Mức 3 sửa mất input, cursor jump, async stale và double submit bằng single sources/state machine. Mức 4 multi-step autosave phải có debounce cleanup, restoration, attachment policy và race tests.

## Lời giải Lab 12

TaskFormPage dùng create/edit; controllers/focus init/dispose. Form key stable. Pure validators title 3..100, course pattern, description ≤500. Autovalidate disabled tới submit lỗi rồi onUserInteraction.

Due DateTime state từ pickers, cancel giữ value; injected clock; due ≥ now+15 minutes. Priority enum control. Draft trims strings, uppercases course, giữ DateTime/enum typed. Dirty compares all normalized fields.

Submit: guard `_isSubmitting`; validate field+date; set loading; await typed callback; mounted; map field/general failures; preserve input; reset state in structured try/finally. Back PopScope policy clean/dirty/submitting/saved. Tests use Completer and fixed clock.

## Lời giải thay thế

Controller pattern hoặc initialValue+onSaved đều chấp nhận nếu một source/lifecycle. Form trả TaskDraft qua Navigator hoặc gọi use case callback đều được với ownership rõ. Dropdown/radio/segmented priority adaptive.

## Lỗi cần phản hồi

- GlobalKey/controller tạo build;
- validator gọi API/setState;
- keyboard hidden fixed button;
- DateTime parse từ localized text;
- server error làm clear controllers;
- double-submit call count >1;
- dirty chỉ title;
- PopScope/API deprecated ignored.

## Checklist đáp án

State diagram, field contract table, source/test, validator boundaries, keyboard/focus/date tests, async failure/double-submit/dispose/back tests, screenshots, analyzer, nhật ký và hai extensions.
