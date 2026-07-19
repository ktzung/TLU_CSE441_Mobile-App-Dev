# Design — Nâng cấp chất lượng nội dung Bài 01–03

## Overview

Spec này bổ sung 4 loại hồ sơ còn thiếu cho Bài 01–03 (Phiếu thông tin/tự kiểm tra,
Đáp án, Rubric, Đặc tả hình), đồng thời nâng cấp nội dung bài giảng và lab để đạt
chuẩn 17/14 phần bắt buộc. Kết quả sau khi hoàn thành: Bài 01–03 đạt cùng quality
gate với Bài 04–15 và toàn bộ học phần có một chỉ mục hồ sơ thống nhất.

Đây là dự án tạo/chỉnh sửa **tài liệu giảng dạy dạng Markdown**. Không có code runtime
nào được build hay deploy. Toàn bộ "đầu ra" là các file `.md` tuân theo cấu trúc đã
định sẵn.

---

## Architecture

### Cây thư mục mục tiêu (chỉ phần thay đổi)

```
E:\CSE441_Flutter\
├── lessons\
│   ├── bai_01_gioi_thieu_flutter\
│   │   ├── Bai_01_Gioi_thieu_Flutter_Ly_thuyet.md      ✅ ĐẦY ĐỦ 17 phần
│   │   └── Phieu_thong_tin_va_tu_kiem_tra_Bai_01.md    🆕 CẦN TẠO
│   ├── bai_02_dart\
│   │   ├── Bai_02_Ngon_ngu_Dart_Ly_thuyet.md           ⚠️  THIẾU phần 17 → CẦN NÂNG CẤP
│   │   └── Phieu_thong_tin_va_tu_kiem_tra_Bai_02.md    🆕 CẦN TẠO
│   └── bai_03_ham\
│       ├── Bai_03_Ham_trong_Dart_Ly_thuyet.md          ⚠️  THIẾU phần 17 → CẦN NÂNG CẤP
│       └── Phieu_thong_tin_va_tu_kiem_tra_Bai_03.md    🆕 CẦN TẠO
├── labs\
│   ├── lab_01_ung_dung_dau_tien\
│   │   └── Lab_01_Ung_dung_dau_tien_Thuc_hanh.md      ✅ ĐẦY ĐỦ 14 phần
│   ├── lab_02_dart\
│   │   └── Lab_02_Theo_doi_chi_tieu_Thuc_hanh.md      ⚠️  THIẾU 3 phần → CẦN NÂNG CẤP
│   └── lab_03_ham\
│       └── Lab_03_Cong_cu_tinh_diem_Thuc_hanh.md      ⚠️  THIẾU 4 phần → CẦN NÂNG CẤP
├── answer_keys\
│   ├── bai_01\
│   │   └── Dap_an_Bai_01_va_Lab_01.md                 🆕 CẦN TẠO
│   ├── bai_02\
│   │   └── Dap_an_Bai_02_va_Lab_02.md                 🆕 CẦN TẠO
│   └── bai_03\
│       └── Dap_an_Bai_03_va_Lab_03.md                 🆕 CẦN TẠO
├── rubrics\
│   ├── bai_01\
│   │   └── Rubric_Bai_01_va_Lab_01.md                 🆕 CẦN TẠO
│   ├── bai_02\
│   │   └── Rubric_Bai_02_va_Lab_02.md                 🆕 CẦN TẠO
│   └── bai_03\
│       └── Rubric_Bai_03_va_Lab_03.md                 🆕 CẦN TẠO
├── images\
│   ├── bai_01\
│   │   └── Dac_ta_hinh_Bai_01.md                      🆕 CẦN TẠO (đã có nội dung trong phần 16 bài giảng)
│   ├── bai_02\
│   │   └── Dac_ta_hinh_Bai_02.md                      🆕 CẦN TẠO
│   └── bai_03\
│       └── Dac_ta_hinh_Bai_03.md                      🆕 CẦN TẠO
└── course_overview\
    └── Chi_muc_ho_so_Bai_01_15.md                     🆕 CẦN TẠO
```

---

## Components and Interfaces

### Nhóm A — Hồ sơ Phiếu thông tin/tự kiểm tra (3 file)

**Mẫu tham chiếu:** `lessons/bai_04_lop_doi_tuong/Phieu_thong_tin_va_tu_kiem_tra_Bai_04.md`

**Cấu trúc bắt buộc:**

```markdown
# Phiếu bắt buộc Bài XX — Thông tin và tự kiểm tra

## Thông tin bài học
- Thời lượng: ...
- Tiên quyết: ...
- Công cụ: ...
- Sản phẩm: ...
- Vị trí: ...
- Chuẩn đầu ra đo được: ...

## Câu hỏi đa dạng và đáp án
(6 câu: đúng/sai, lựa chọn, dự đoán, tìm lỗi, giải thích bằng lời, tình huống)

## Checklist và kết nối
(điều kiện đạt + vấn đề dẫn sang bài tiếp)
```

**Ràng buộc nội dung:**
- Thông tin bài học phải nhất quán với phần 1 của bài giảng tương ứng.
- Câu hỏi phải bao gồm đủ 6 thể loại.
- Câu hỏi tìm lỗi phải có đoạn code minh họa lỗi thực tế liên quan đến nội dung bài.
- Checklist dùng câu "Người học đạt khi..." và kết thúc bằng vấn đề chuyển tiếp sang bài sau.

---

### Nhóm B — Hồ sơ Đáp án (3 file)

**Mẫu tham chiếu:** `answer_keys/bai_04/Dap_an_Bai_04_va_Lab_04.md`

**Cấu trúc bắt buộc:**

```markdown
# Đáp án và gợi ý Bài/Lab XX — [Tên bài]

## Đáp án câu hỏi trọng tâm
(giải thích ngắn gọn cho 5–6 câu hỏi chủ chốt)

## Khung lời giải bài tập bốn mức
### Mức 1 (Làm quen)
### Mức 2 (Củng cố)
### Mức 3 (Vận dụng)
### Mức 4 (Mở rộng)

## Lời giải tham khảo Lab XX
(cấu trúc, các assertion bắt buộc, không chấp nhận gì)

## Gợi ý mở rộng

## Lỗi cần phản hồi khi chấm

## Checklist đáp án nộp
```

**Ràng buộc nội dung:**
- Mức 3 và 4 không cung cấp giải pháp hoàn chỉnh — chỉ gợi ý hướng đi.
- Lời giải tham khảo Lab XX phải nêu rõ điều "không chấp nhận" để hỗ trợ chấm điểm.

---

### Nhóm C — Hồ sơ Rubric (3 file)

**Mẫu tham chiếu:** `rubrics/bai_04/Rubric_Bai_04_va_Lab_04.md`

**Cấu trúc bắt buộc:**

```markdown
# Rubric Bài/Lab XX — 100 điểm

| Tiêu chí | Điểm | Đạt | Xuất sắc |
|---|---:|---|---|
| ... | ... | ... | ... |

Điểm liệt: ...

Thang phản hồi: 0–49 ...; 50–64 ...; 65–79 ...; 80–89 ...; 90–100 ...
```

**Ràng buộc nội dung:**
- Tổng điểm bằng đúng 100.
- Phải có ít nhất một điều kiện điểm liệt.
- Thang phản hồi phải có đủ 5 mức và nhất quán với `rubrics/Quy_tac_5_muc_ap_dung_Bai_04_15.md`.
- Mỗi tiêu chí phải mô tả hành vi cụ thể đo được, không chung chung.

---

### Nhóm D — Hồ sơ Đặc tả hình (3 file)

**Mẫu tham chiếu:** `images/bai_04/Dac_ta_hinh_Bai_04.md`

**Cấu trúc mỗi hình:**

```markdown
## Hình XX.N — [Tên hình]

Mục tiêu sư phạm: ...
Nội dung: ...
Bố cục: ...
Alt text: "..."
Prompt AI: "..."
```

**Ràng buộc nội dung:**
- Mỗi bài cần ít nhất 3 hình.
- **Bài 01:** Sử dụng trực tiếp nội dung từ phần 16 của `Bai_01_Gioi_thieu_Flutter_Ly_thuyet.md` (đã có 3 hình: luồng khởi chạy, widget tree, hot reload).
- **Bài 02:** Ít nhất phải có: bảng truy vết biến, sơ đồ null safety, sơ đồ luồng input→output.
- **Bài 03:** Ít nhất phải có: hình "hàm như máy", sơ đồ call stack, bảng so sánh cách truyền tham số.
- Mỗi hình phải kết thúc bằng prompt AI để tạo hình bằng công cụ AI.
- Không có hình chỉ để trang trí.

---

### Nhóm E — Nâng cấp bài giảng (2 file)

#### E.1 — Bài 02: Bổ sung phần 17

**Tệp cần chỉnh sửa:** `lessons/bai_02_dart/Bai_02_Ngon_ngu_Dart_Ly_thuyet.md`

**Hiện trạng:** Phần 16 (`## 16. HÌNH MINH HỌA VÀ TỰ HỌC`) có nội dung gạch đầu dòng
ngắn gọn, phần 17 chưa tồn tại.

**Thay đổi cần thực hiện:**
1. Mở rộng phần 16 thành đặc tả hình đầy đủ gồm tên hình, mục đích, nội dung, bố cục, alt text và prompt AI.
2. Thêm phần `## 17. TỰ HỌC VÀ TỰ ĐÁNH GIÁ` sau phần 16.

**Cấu trúc phần 17 mẫu** (theo Bài 01):

```markdown
## 17. TỰ HỌC VÀ TỰ ĐÁNH GIÁ

[Hướng dẫn hoạt động tự học cụ thể — không học thuộc, mà làm thử]
[Cách ghi nhật ký lỗi]
[Tiêu chí tự kiểm tra: "Nếu bạn có thể... thì bạn đã sẵn sàng sang Bài 03"]
```

#### E.2 — Bài 03: Bổ sung phần 17

**Tệp cần chỉnh sửa:** `lessons/bai_03_ham/Bai_03_Ham_trong_Dart_Ly_thuyet.md`

**Hiện trạng:** Phần 16 có nội dung ngắn, phần 17 chưa tồn tại.

**Thay đổi cần thực hiện:** Tương tự E.1 nhưng nội dung xoay quanh hàm/callback và
chuẩn bị cho Bài 04 (lớp và đối tượng).

---

### Nhóm F — Nâng cấp lab (2 file)

#### F.1 — Lab 02: Bổ sung các phần còn thiếu

**Tệp cần chỉnh sửa:** `labs/lab_02_dart/Lab_02_Theo_doi_chi_tieu_Thuc_hanh.md`

**Hiện trạng Lab 02 (13 phần thực tế):**

| Phần | Tên hiện tại | Trạng thái |
|---:|---|---|
| 1 | TÊN VÀ BỐI CẢNH | ⚠️ Gộp 2 phần — cần tách |
| 2 | MỤC TIÊU | ✅ |
| 3 | SẢN PHẨM MẪU | ✅ |
| 4 | CHUẨN BỊ MÔI TRƯỜNG | ✅ |
| 5 | PHÂN TÍCH YÊU CẦU | ✅ |
| 6 | THIẾT KẾ GIẢI PHÁP | ✅ |
| 7 | QUY TRÌNH THỰC HIỆN | ✅ |
| 8 | BẢNG TRUY VẾT VÀ ĐIỂM DỪNG | ✅ |
| 9 | KIỂM THỬ SẢN PHẨM | ✅ |
| 10 | LỖI THƯỜNG GẶP | ✅ |
| 11 | BÀI TẬP MỞ RỘNG | ✅ |
| 12 | RUBRIC 100 ĐIỂM | ✅ |
| 13 | ĐÁP ÁN, NỘP BÀI VÀ TỰ ĐÁNH GIÁ | ⚠️ Gộp 2 phần — cần tách |

**Thay đổi cần thực hiện:**
1. Tách phần 1 thành `## 1. TÊN BÀI THỰC HÀNH` và `## 2. BỐI CẢNH THỰC TẾ`.
2. Dịch chuyển số thứ tự các phần tiếp theo tăng 1 (2→3, 3→4, ...).
3. Tách phần cuối (hiện là 13) thành `## 13. ĐÁP ÁN THAM KHẢO VÀ TỰ ĐÁNH GIÁ` và `## 14. HỒ SƠ NỘP BÀI`.
4. Kiểm tra mỗi bước trong phần QUY TRÌNH THỰC HIỆN có đủ 8 thành phần theo chuẩn.

#### F.2 — Lab 03: Bổ sung các phần còn thiếu

**Tệp cần chỉnh sửa:** `labs/lab_03_ham/Lab_03_Cong_cu_tinh_diem_Thuc_hanh.md`

**Hiện trạng Lab 03 (11 phần thực tế):**

| Phần | Tên hiện tại | Trạng thái |
|---:|---|---|
| 1 | BỐI CẢNH VÀ SẢN PHẨM | ⚠️ Gộp 3 phần — cần tách |
| 2 | MỤC TIÊU | ✅ |
| 3 | CHUẨN BỊ | ⚠️ Thiếu chi tiết |
| 4 | PHÂN TÍCH VÀ THIẾT KẾ | ⚠️ Gộp 2 phần — cần tách |
| 5 | QUY TRÌNH TỪNG BƯỚC | ✅ |
| 6 | PHÂN TÍCH LUỒNG | — (không có trong chuẩn) |
| 7 | KIỂM THỬ SẢN PHẨM | ✅ |
| 8 | LỖI THƯỜNG GẶP | ✅ |
| 9 | BÀI TẬP MỞ RỘNG | ✅ |
| 10 | RUBRIC 100 ĐIỂM | ✅ |
| 11 | ĐÁP ÁN VÀ NỘP BÀI | ⚠️ Gộp 2 phần — cần tách |

**Thay đổi cần thực hiện:**
1. Tách phần 1 thành `## 1. TÊN BÀI THỰC HÀNH`, `## 2. BỐI CẢNH THỰC TẾ`, `## 3. MỤC TIÊU THỰC HÀNH`.
2. Mở rộng phần CHUẨN BỊ (thành `## 5`) với hướng dẫn đầy đủ: lệnh kiểm tra, tạo package, cấu trúc thư mục.
3. Thêm phần `## 4. SẢN PHẨM MẪU` mô tả giao diện console đầu vào/ra và các trạng thái.
4. Tách PHÂN TÍCH VÀ THIẾT KẾ thành `## 6. PHÂN TÍCH YÊU CẦU` và `## 7. THIẾT KẾ GIẢI PHÁP`.
5. Tách phần cuối thành `## 13. ĐÁP ÁN THAM KHẢO VÀ TỰ ĐÁNH GIÁ` và `## 14. HỒ SƠ NỘP BÀI`.
6. Thêm bảng kiểm thử đầy đủ 8 ca (hiện chỉ có 8 ca nhưng thiếu ca biên trọng số).

---

### Nhóm G — Chỉ mục hồ sơ (1 file)

**Tệp cần tạo:** `course_overview/Chi_muc_ho_so_Bai_01_15.md`

**Nguồn dữ liệu:** Mở rộng `Chi_muc_ho_so_Bai_04_15.md` thêm 3 hàng đầu cho Bài 01–03.

**Cấu trúc:**

```markdown
# Chỉ mục hồ sơ hoàn chỉnh Bài/Lab 01–15

[Mô tả ngắn]

| Bài | Bài giảng | Phiếu bắt buộc | Lab | Đáp án | Rubric | Hình |
|---:|---|---|---|---|---|---|
| 01 | [link] | [link] | [link] | [link] | [link] | [link] |
| 02 | [link] | [link] | [link] | [link] | [link] | [link] |
| 03 | [link] | [link] | [link] | [link] | [link] | [link] |
| 04 | ... (từ file cũ) |
| ... |
| 15 | ... |

## Tài liệu dùng chung
[giống file cũ]
```

---

## Data Models

Không có mô hình dữ liệu runtime. Mỗi file Markdown là một "đơn vị nội dung" với:

- **Tên file:** theo quy ước `[Loại]_Bai_XX_[Tên].md`
- **Đường dẫn:** cố định theo nhóm thư mục
- **Cấu trúc nội dung:** theo template của nhóm tương ứng (A–G)
- **Liên kết tham chiếu:** đường dẫn tương đối từ thư mục chứa file

---

## Correctness Properties

Tính chất của dự án này (tạo tài liệu Markdown, không có logic runtime) không phù hợp
với property-based testing. Các acceptance criteria tập trung vào việc kiểm tra sự
tồn tại và cấu trúc của file, không phải hành vi của code. Property-based testing
không áp dụng cho spec này.

Thay vào đó, chiến lược kiểm thử phù hợp là:

- **Checklist thủ công:** So sánh từng file tạo mới với template tham chiếu.
- **Grep/search test:** Kiểm tra sự tồn tại của các tiêu đề bắt buộc trong mỗi file.
- **Review đồng nghiệp:** Đọc nội dung từ góc nhìn sinh viên chưa biết lập trình.

### Property 1: Không áp dụng

Spec này tạo tài liệu tĩnh, không có hành vi runtime có thể kiểm tra bằng property-based testing. Xem Testing Strategy để biết phương pháp kiểm thử phù hợp.

**Validates: Requirements 1.1, 2.1, 3.1** (kiểm tra tính đầy đủ của file — không dùng PBT)

---

## Error Handling

| Loại vấn đề | Cách xử lý |
|---|---|
| Nội dung phần 16/17 của bài giảng mâu thuẫn nhau | Ưu tiên phần 17 TỰ HỌC, phần 16 chỉ là đặc tả hình |
| Rubric tổng không đúng 100 điểm | Kiểm tra và điều chỉnh trước khi lưu |
| Đường dẫn tương đối sai trong chỉ mục | Kiểm tra từng link bằng cách đọc file mục tiêu |
| Nội dung Phiếu mâu thuẫn với bài giảng | Bài giảng là nguồn chính xác |

---

## Testing Strategy

**Kiểm thử từng file sau khi tạo:**

1. Đọc lại file vừa tạo và đối chiếu với template tương ứng.
2. Kiểm tra tổng điểm rubric = 100.
3. Kiểm tra đường dẫn trong chỉ mục trỏ đúng file.
4. Đọc phần nội dung từ góc nhìn sinh viên chưa biết lập trình.
5. Xác nhận không có thuật ngữ kỹ thuật chưa được định nghĩa.

**Kiểm thử tích hợp:**

Sau khi hoàn tất tất cả file, kiểm tra quality gate toàn phần bằng cách duyệt checklist
trong `course_overview/Quality_gate_bai_hoc_day_du.md` cho từng cặp Bài/Lab 01–03.
