# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:**Hoàng Tuấn Long
- **Lớp:**CNTT1
- **Link repository:**https://github.com/hoanglong2305/HN-KS25-CNTT1_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).
https://chatgpt.com/c/6b234ae4-9ed8-83ec-9a37-7b875b328ac3
- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest
https://chatgpt.com/c/6b234c68-255c-83ec-960a-b0fd10e0b38a
> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.01s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng | |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng |Đúng | |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới |Đúng | |
| TH4. Mã bảo hành không có trong hàng | Đúng| |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) | Có thể phải duyệt toàn bộ hàng.|
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) | Đã biết node cần xóa và node đứng trước.|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?
Danh sách liên kết đôi không giúp giảm độ phức tạp tổng thể trong bài này vì bước tìm kiếm vẫn là O(n).

