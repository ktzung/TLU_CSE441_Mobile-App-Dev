# Đáp án và gợi ý Bài/Lab 09 — Widget và constraints

## Đáp án trọng tâm

Widget là immutable configuration; Element giữ vị trí/lifecycle và State; RenderObject layout/paint/hit test. `build` có thể chạy nhiều lần nên không I/O/side effects. Constraints đi parent→child, size child→parent, parent position. Row text dài cần Flexible/Expanded hoặc layout khác. Expanded không phù hợp theo trục unbounded của scroll. LayoutBuilder đọc local constraints, MediaQuery đọc window/environment. Const không đảm bảo subtree không rebuild. Keys giữ identity, không cần mọi widget.

## Khung bài tập

Mức 1 vẽ tree và constraint path. Mức 2 contact card dùng Theme, Row+Expanded, semantics, long email 320 px/dark tests. Mức 3 bỏ fixed coordinates/network/build side effects, tách components, scroll/max width. Mức 4 component library phải có API, responsive/accessibility/golden strategy chứ không chỉ nhiều files.

## Lời giải Lab 09

`StudentProfile` immutable truyền qua constructor. `MaterialApp` Material 3/theme; Page Scaffold/AppBar/SafeArea/Center/ConstrainedBox max 720/SingleChildScrollView/Column. Components: ProfileHeader, ProfileStats, ProfileInfoSection/Row.

Avatar asset/initials có fallback và semantics. Stats Row Expanded bình thường nhưng test text scale; có thể Wrap ở width nhỏ. Info Row icon + SizedBox + Expanded(Column label/SelectableText value). Theme colors/text, spacing tokens, FilledButton action.

Tests: fields render; width 320 no exception + scroll bottom; long name/email; stat format; button callback; semantics/tooltip; dark; text scale. Không network images.

## Lời giải thay thế

Private components cùng file được chấp nhận. LayoutBuilder/MediaQuery chọn theo scope. Asset, initials hoặc injected ImageProvider đều đúng. SingleChildScrollView phù hợp ít fields; CustomScrollView không bắt buộc.

## Lỗi cần phản hồi

- fixed height/width cắt text;
- Expanded sai parent/unbounded scroll;
- theme hard-code trắng/đen;
- hint thay label;
- Container cho mọi node;
- network image trong tests;
- split mỗi Text thành class/file không trách nhiệm.

## Checklist đáp án

Wireframe, tree/constraint notes, source/test/assets, screenshots 320/normal/dark hoặc text scale, analyzer, accessibility checklist, nhật ký ba lỗi và hai extensions.
