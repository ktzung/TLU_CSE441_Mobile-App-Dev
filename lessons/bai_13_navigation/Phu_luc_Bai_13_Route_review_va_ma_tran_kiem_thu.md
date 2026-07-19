# Phụ lục Bài 13 — Route review và ma trận kiểm thử navigation

## 1. Route review trước khi đọc mã

Ghi mỗi route trên một thẻ với sáu thuộc tính: điều kiện vào, argument, source dữ liệu, kết quả trả về, trạng thái lỗi và hành vi back. Sau đó mô phỏng create thành công, edit bị hủy, delete thất bại và deep link tới id đã xóa. Nếu câu trả lời phải dùng cụm “tự quay về đâu đó” hoặc page cần đọc biến toàn cục mới hiểu dữ liệu, route contract vẫn chưa rõ.

Routing package có thể rút ngắn cấu hình nhưng không thay route graph, ownership hay failure policy. Một khai báo typed route vẫn có thể sai nếu bottom navigation push liên tục hoặc detail giữ snapshot stale. Reviewer cần đọc cả cấu hình và data flow.

## 2. Ma trận bằng chứng

| Cạnh route | Argument | Result | Lỗi cần test | Back mong đợi |
|---|---|---|---|---|
| Tasks → Detail | `TaskId` | deleted/null | id vắng, load lỗi | về đúng list state |
| Detail → Edit | `TaskId` | updated/null | task bị xóa, save lỗi | về detail hiện tại |
| Tasks → Create | mode create | created/null | validation/save lỗi | về list, không duplicate |
| Deep link → Detail | path id | không bắt buộc | malformed/id vắng | về shell/tasks |

Mỗi cạnh phải có ít nhất một widget hoặc integration test kích hoạt qua UI/location thật. `NavigatorObserver` chỉ chứng minh push/pop đã xảy ra; assertion cuối phải xác nhận page, data và back stack đúng. Với async flow, dùng fake repository và Completer để kiểm tra page bị dispose trước completion, không dùng delay tùy ý.

## 3. Checklist review nhóm

- Top-level tab là selection hay route push?
- Route arguments/results có kiểu và nullable contract rõ không?
- Saved domain state có đúng một source không?
- Unknown path khác missing resource ra sao?
- Cold deep link tạo parent stack nào?
- Dialog dùng navigator gần nhất hay root navigator?
- Sau mọi `await`, context có còn mounted không?
- Delete dùng pop result hay push một list mới?
- Back từ dirty/submitting form có policy nào?
- Mỗi đường success, cancel, error, unknown và back đã có bằng chứng kiểm thử chưa?

Phụ lục này là một phần bắt buộc khi tự đánh giá Bài 13 và Lab 13; nó biến sơ đồ navigation thành contract có thể kiểm chứng thay vì tài liệu minh họa đơn thuần.
