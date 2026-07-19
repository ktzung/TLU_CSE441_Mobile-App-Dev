# Quy tắc tạo prompt AI cho mọi hình Bài 04–15

Mỗi mục `## Hình XX.Y` trong `images/bai_04` đến `images/bai_15` là **phần nội dung riêng của prompt**. Prompt hoàn chỉnh cho hình đó được tạo bằng cách ghép nguyên văn đặc tả dưới heading với template bắt buộc sau. Nhờ vậy mỗi hình có tên, mục tiêu, nội dung, bố cục, phong cách/chú thích, alt text và prompt AI tái lập mà không lặp một đoạn style dài hàng chục lần.

## Template prompt bắt buộc

```text
Tạo một infographic giáo dục kỹ thuật dạng vector phẳng cho sinh viên năm đầu,
tỷ lệ 16:9, độ phân giải 1600×900, bố cục thoáng, nền trung tính dùng được khi
đặt trong slide sáng hoặc tối. Dùng font sans-serif rõ, mọi nhãn chính tối thiểu
24 px, đường nối/mũi tên dứt khoát. Dùng bảng màu xanh lam–xanh lục cho luồng
hợp lệ, cam/đỏ cho cảnh báo, nhưng mọi phân biệt màu phải có thêm hình dạng,
biểu tượng hoặc kiểu nét để người mù màu vẫn hiểu. Không thêm hình trang trí,
không dùng ảnh chụp, không tạo mã nguồn dài hoặc chữ siêu nhỏ. Giữ đúng thuật
ngữ Dart/Flutter được cung cấp, không tự thêm API. Nội dung và bố cục riêng:
[DÁN NGUYÊN VĂN ĐẶC TẢ CỦA HÌNH XX.Y TẠI ĐÂY]
Chừa vùng caption phía dưới. Kết quả phải hỗ trợ trực tiếp mục tiêu sư phạm.
```

## Negative prompt

```text
photorealistic, 3D render, decorative stock illustration, illegible text,
tiny code, random icons, gradients with low contrast, color-only distinction,
incorrect arrows, invented APIs, extra panels, watermark, logo, UI screenshot
```

## Quy trình cho từng hình

1. Lấy đúng phần mô tả ngay dưới heading Hình; không ghép mô tả hình khác.
2. Thay placeholder trong template; thêm các nhãn được backtick trong đặc tả.
3. Sinh SVG nếu công cụ hỗ trợ; nếu chỉ raster, PNG 1600×900.
4. Đối chiếu hướng mũi tên, text, trạng thái đúng/sai với bài học.
5. Kiểm contrast, kích thước chữ và khả năng hiểu khi chuyển grayscale.
6. Gắn caption theo tên hình và alt text đã nêu trong đặc tả. Nếu đặc tả chỉ mô tả alt text ngắn, biên tập thành một đến ba câu mô tả quan hệ chính.
7. Không sử dụng hình nếu model sinh sai code/API; sửa prompt hoặc dựng lại bằng công cụ vector.

## Ví dụ ghép prompt

Với Hình 07.4, thay placeholder bằng đoạn “Request A cũ bắt đầu trước nhưng hoàn tất sau B; generation guard gạch response A...”. Prompt kết quả phải tạo đúng hai lane A/B và phân biệt “bỏ response” với “hủy network”; không được minh họa A đã bị cancel.

## Metadata lưu cùng asset

```text
lesson: 07
figure: 07.4
source_spec: images/bai_07/Dac_ta_hinh_Bai_07.md
generator: <tên công cụ/model>
generated_at: <ISO date>
reviewed_by: <người kiểm>
accessibility_checked: true|false
technical_accuracy_checked: true|false
```

Hình chưa qua hai bước accessibility và technical accuracy không được xem là asset phát hành, dù trông đẹp. Đặc tả văn bản vẫn là nguồn chuẩn khi chưa tạo bitmap/vector thực tế.
