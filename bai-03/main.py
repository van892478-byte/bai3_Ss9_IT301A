"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            print("1. Toàn bộ  2. Một trang 3 khách")
            cach_xem = input("Chọn cách xem: ").strip()
            if cach_xem == "1":
                print(customers.to_text())
                print(f"Tổng: {customers.count()} khách")
            elif cach_xem == "2":
                tu_vi_tri = input("Từ vị trí: ")
                try:
                    for vi_tri, ma in page(customers, tu_vi_tri):
                        print(f"{vi_tri}. {ma}")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif chon == "2":
            ma_nhap = input("Mã khách: ")
            try:
                ma, vi_tri = deposit(customers, ma_nhap)
                print(f"Đã nhận cọc của {ma}, vị trí {vi_tri}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "3":
            ma_nhap = input("Mã khách: ")
            vi_tri_nhap = input("Vị trí: ")
            try:
                ma, vi_tri = prioritize(customers, ma_nhap, vi_tri_nhap)
                print(f"Đã chèn {ma} vào vị trí {vi_tri}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "4":
            vi_tri_nhap = input("Vị trí: ")
            try:
                ma, vi_tri = cancel_at(customers, vi_tri_nhap)
                print(f"Đã hủy suất của {ma} (vị trí {vi_tri}).")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
