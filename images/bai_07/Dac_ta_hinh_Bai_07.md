# Đặc tả hình minh họa Bài 07

## Hình 07.1 — Event-loop timeline

Trục thời gian có sync stack `A/B`, await gap, I/O completion và continuation. Microtask/event lanes riêng, không mô tả Future như thread. Alt text nêu async function nhường quyền khi await.

## Hình 07.2 — Tuần tự và đồng thời

Hai cặp bars Weather/AQI: nối tiếp tổng A+B và khởi động chung tổng gần max. Có call markers trước await; không dùng “parallel CPU”.

## Hình 07.3 — Future và Stream

Future lane kết thúc một value hoặc error; Stream lane data1/data2/error/data3/done, subscription cancel cắt events sau. Dùng shapes ngoài màu.

## Hình 07.4 — Race A/B

Request A cũ bắt đầu trước nhưng hoàn tất sau B; generation guard gạch response A. Alt text giải latest-wins không hủy network.

## Hình 07.5 — Ownership

Gateway/controller/subscription graph với nhãn create/listen/cancel/close và lifecycle boundary. Xuất SVG+PNG 1600×900, font ≥24 px, alt text độc lập màu.
