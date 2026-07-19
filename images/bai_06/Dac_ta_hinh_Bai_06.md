# Đặc tả hình minh họa Bài 06

## Hình 06.1 — Generic substitution

Template `Repository<T, ID>` ở giữa; hai thẻ `T=StudyTask`, `ID=TaskId` điền vào signatures `Map<ID,T>`, `findById(ID)→T?`. Một ví dụ sai String id bị analyzer chặn. Alt text nêu quan hệ hai type parameters.

## Hình 06.2 — Chọn collection

Decision tree: cần thứ tự/duplicate→List; uniqueness/membership→Set; key→value lookup→Map. Mỗi leaf có icon và operation điển hình. Không gắn complexity là lý do duy nhất.

## Hình 06.3 — Lazy iterable

Timeline source→where→map (hộp nét đứt “chưa chạy”)→toList trigger; từng item chảy pipeline. So với materialized snapshot.

## Hình 06.4 — Aliasing và sort

Hai references cùng list; sort qua alias thay nguồn (đỏ). Phía phải copy list rồi sort, nguồn giữ order (xanh).

## Hình 06.5 — Shallow immutability

Unmodifiable Map outer có khóa, nhưng mũi tên vào mutable List value vẫn sửa được; bản đúng bọc từng nested list. Alt text giải thích bất biến nông.

Xuất SVG + PNG 1600×900, font ≥24 px, ký hiệu hình dạng ngoài màu và alt text đầy đủ.
