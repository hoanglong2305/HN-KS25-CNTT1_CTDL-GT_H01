# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:*Hoàng Tuấn Long*
- **Lớp:*CNTT1*
- **Link repository:*https://github.com/hoanglong2305/HN-KS25-CNTT1_CTDL-GT_H01*
- **Hệ điều hành (Windows/macOS):*Windows*
- **Phiên bản Python (gõ `python --version`):*3.14.5*

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_may |**O(1)** | Do hàm `tim_may` chỉ cần duyệt và tìm ra giá trị `ma_bao_hanh` -> độ phức tạp thời gian là **O(1)**|
| loc_trung | **O(n)**| Do hàm `loc_trung` sau khi duyệt thì cần phải loại bỏ các mã bị trùng, đồng thời còn phải giữ thứ tự cho lần xuất hiện đầu tiên -> độ phức tạp thời gian là **O(n)**|
| goi_het | **O(n)**| Do hàm `goi_het` phải duyệt lần lượt đến khi hết máy -> độ phức tạp thời gian là **O(n)**|

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [ ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [ ] huy_bao_hanh
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

Do chỉ xét độ dài và không xét kí tự --> trả về true
