# Đáp án và gợi ý Bài/Lab 10 — Layout thích ứng

## Đáp án trọng tâm

Responsive co giãn/đổi mật độ; adaptive đổi pattern/composition. Breakpoint phải bắt nguồn minimum content width, không tên thiết bị. LayoutBuilder đọc constraints parent; MediaQuery đọc window/environment. ListView.builder lazy; shrinkWrap phải đo nhiều/all children. CustomScrollView dùng khi header/grid/list cần cùng scroll. Text scale overflow phải đổi layout/wrap/height, không vô hiệu hóa scale. State qua breakpoint phải sống ở parent/controller nếu branch bị thay.

## Khung bài tập

Mức 1 chọn widget theo contract và tính width từ padding+gap+cell. Mức 2 metrics grid có 1/2/4 columns, boundary tests và long text. Mức 3 thay nested scroll bằng slivers, so lazy/cost. Mức 4 adaptive shell phải có tab state, master-detail, keyboard, max width, accessibility và performance evidence.

## Lời giải Lab 10

Named breakpoints 600/1024 hoặc giá trị khác có phép tính. Dashboard parent dùng LayoutBuilder và ba branches; branch widgets tái sử dụng MetricCard/Schedule/Task/QuickActions. Compact NavigationBar, expanded NavigationRail; selectedIndex ở shell chung.

Summary dùng SliverGrid/GridView với delegate; one scroll owner. Expanded panels Row flex 3:2, compact Column. Task section có loading/data/empty/error/retry. Center+maxWidth 1440 trên desktop. Test viewports 320, 599/600, 1023/1024, 1440, text scale 2.0, long/error state.

## Lời giải thay thế

CustomScrollView+slivers khuyến nghị cho cùng scroll; SingleChildScrollView+small shrinkWrap grid được chấp nhận nếu item ít/cost giải thích. Breakpoint khác chấp nhận. Rail từ medium hoặc expanded tùy minimum content.

## Lỗi cần phản hồi

- MediaQuery window trong pane nhỏ;
- orientation/device-name branching;
- nested ListView unbounded;
- shrinkWrap list lớn;
- copied markup cho ba layouts;
- state reset khi resize;
- fixed aspect/height cắt text.

## Checklist đáp án

Wireframes ba mức, breakpoint calculation, scroll-owner diagram, source/tests, 8 viewport matrix, screenshots states, analyzer, nhật ký constraint và hai extensions.
