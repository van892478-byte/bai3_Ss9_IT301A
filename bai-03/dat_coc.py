"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        so_luong = 0
        hien_tai = self.head
        while hien_tai is not None:
            so_luong += 1
            hien_tai = hien_tai.next
        return so_luong

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        node_moi = Node(value)
        if self.head is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            # Nối node mới vào sau tail rồi dời tail sang node mới
            self.tail.next = node_moi
            self.tail = node_moi

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        vi_tri = 0
        hien_tai = self.head
        while hien_tai is not None:
            if vi_tri == index:
                return hien_tai.value
            hien_tai = hien_tai.next
            vi_tri += 1
        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            # Chèn vào đầu: node mới trỏ tới head cũ, danh sách rỗng thì cập nhật cả tail
            node_moi = Node(value, self.head)
            self.head = node_moi
            if self.tail is None:
                self.tail = node_moi
            return

        vi_tri = 0
        hien_tai = self.head
        while hien_tai is not None and vi_tri < index - 1:
            hien_tai = hien_tai.next
            vi_tri += 1

        if hien_tai is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Gắn next của node mới trước rồi mới nối hien_tai tới node mới
        node_moi = Node(value, hien_tai.next)
        hien_tai.next = node_moi
        if hien_tai is self.tail:
            self.tail = node_moi

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            gia_tri = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return gia_tri

        vi_tri = 0
        hien_tai = self.head
        while hien_tai is not None and vi_tri < index - 1:
            hien_tai = hien_tai.next
            vi_tri += 1

        if hien_tai is None or hien_tai.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        node_bi_xoa = hien_tai.next
        gia_tri = node_bi_xoa.value
        hien_tai.next = node_bi_xoa.next
        # Nếu xóa đúng node cuối thì lùi tail về hien_tai
        if node_bi_xoa is self.tail:
            self.tail = hien_tai
        return gia_tri


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    ma_khach = str(text).strip().upper()
    if len(ma_khach) != 5 or not ma_khach.startswith("KH") or not ma_khach[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    hien_tai = customers.head
    while hien_tai is not None:
        if hien_tai.value == ma_khach:
            raise ValueError(f"Khách {ma_khach} đã có trong danh sách")
        hien_tai = hien_tai.next

    return ma_khach


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    try:
        vi_tri = int(str(text).strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")

    if vi_tri < 1 or vi_tri > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")

    return vi_tri


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    ma_khach = check_code(customers, text)
    customers.add_last(ma_khach)
    return ma_khach, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    ma_khach = check_code(customers, text)
    so_luong = customers.count()
    vi_tri = parse_position(position_text, so_luong + 1)
    customers.insert_at(vi_tri - 1, ma_khach)
    return ma_khach, vi_tri


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    so_luong = customers.count()
    if so_luong == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    vi_tri = parse_position(position_text, so_luong)
    ma_khach = customers.remove_at(vi_tri - 1)
    return ma_khach, vi_tri


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    so_luong = customers.count()
    if so_luong == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    bat_dau = parse_position(start_text, so_luong)
    ket_qua = []
    hien_tai = customers.head
    vi_tri = 1

    while hien_tai is not None and vi_tri < bat_dau:
        hien_tai = hien_tai.next
        vi_tri += 1

    while hien_tai is not None and len(ket_qua) < PAGE_SIZE:
        ket_qua.append((vi_tri, hien_tai.value))
        hien_tai = hien_tai.next
        vi_tri += 1

    return ket_qua
