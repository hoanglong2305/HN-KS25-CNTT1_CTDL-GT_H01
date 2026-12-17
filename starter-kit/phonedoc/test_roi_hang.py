"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    # Arrange: Tạo hàng đợi mới và thêm 3 máy
    hang = LinkedQueue()
    hang.enqueue("MAY_A")
    hang.enqueue("MAY_B")
    hang.enqueue("MAY_C")

    # Act: Cho máy cuối hàng rời hàng
    ket_qua = hang.roi_hang("MAY_C")

    # Thêm máy mới vào hàng
    hang.enqueue("MAY_D")

    # Assert: Kiểm tra kết quả và thứ tự các máy
    assert ket_qua is True
    assert hang.to_list() == ["MAY_A", "MAY_B", "MAY_D"]


def test_roi_may_dau_hang():
    # Arrange: Tạo hàng đợi mới và thêm 2 máy
    hang = LinkedQueue()
    hang.enqueue("MAY_A")
    hang.enqueue("MAY_B")

    # Act: Cho máy đầu hàng rời hàng
    ket_qua = hang.roi_hang("MAY_A")

    # Assert: Kiểm tra kết quả trả về
    assert ket_qua is True

    # Kiểm tra máy tiếp theo được lấy ra
    assert hang.dequeue() == "MAY_B"
