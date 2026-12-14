# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Menu phụ `1` hoặc `2` (`str`); nếu `2` nhập thêm `từ vị trí` (`str`) | `1`: chuỗi `to_text()` và `Tổng: <n> khách`. `2`: tối đa 3 dòng `<vị trí>. <mã>` | Bẫy 3: bắt đầu ở `n - 1` chỉ in 2 khách cuối. Bẫy 4: vị trí không phải số nguyên $\rightarrow$ `Lỗi: Vị trí phải là số nguyên`; ngoài `1..n` $\rightarrow$ `Lỗi: Vị trí phải từ 1 đến <n>`. Bẫy 5: danh sách trống $\rightarrow$ `Lỗi: Danh sách đặt cọc đang trống`; menu phụ sai $\rightarrow$ `Lựa chọn không hợp lệ.` |
| 2. Khách đặt cọc | `mã khách` (`str`, tự `strip().upper()`) | `Đã nhận cọc của <MÃ>, vị trí <n>.` | Bẫy 2: danh sách rỗng thì node mới vừa là `head` vừa là `tail`. Bẫy 5: sai dạng $\rightarrow$ `Lỗi: Mã khách phải có dạng KH và 3 chữ số`; trùng mã $\rightarrow$ `Lỗi: Khách <MÃ> đã có trong danh sách` |
| 3. Chèn khách ưu tiên | `mã khách` (`str`), `vị trí` (`str`) | `Đã chèn <MÃ> vào vị trí <k>.` | Bẫy 1 & 2: chèn ở `1` đổi `head` (rỗng đổi cả `tail`), chèn ở `n + 1` đổi `tail`. Bẫy 4 & 5: kiểm tra mã trước vị trí; vị trí ngoài `1..n+1` $\rightarrow$ `Lỗi: Vị trí phải từ 1 đến <n+1>`, không nguyên $\rightarrow$ `Lỗi: Vị trí phải là số nguyên` |
| 4. Hủy suất theo vị trí | `vị trí` (`str`) | `Đã hủy suất của <MÃ> (vị trí <k>).` | Bẫy 1 & 2: hủy vị trí `1` đổi `head` (nếu rỗng thì `tail = None`), hủy vị trí `n` lùi `tail` về node trước. Bẫy 4 & 5: danh sách trống $\rightarrow$ `Lỗi: Danh sách đặt cọc đang trống`; vị trí sai in đúng thông báo giới hạn `1..n` |
| 5. Thoát / menu sai | Lựa chọn menu chính `1..5` (`str`) | `5`: `Đã lưu danh sách đặt cọc. Tạm biệt!` và thoát | Bẫy 5: ngoài `1..5` $\rightarrow$ `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại menu |

## 2. Luồng chương trình

```text
1. Khởi tạo customers = make_list() (KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None).
2. Lặp vô hạn:
   a. In menu chính (show_menu) và đọc lựa chọn (1-5).
   b. Nếu chọn 1: in menu phụ; chọn 1 -> in to_text() + Tổng; chọn 2 -> đọc vị trí, gọi page() trong try/except; khác -> báo không hợp lệ.
   c. Nếu chọn 2: đọc mã khách -> gọi deposit() trong try/except -> in xác nhận hoặc "Lỗi: ...".
   d. Nếu chọn 3: đọc mã khách, đọc vị trí -> gọi prioritize() trong try/except -> in xác nhận hoặc "Lỗi: ...".
   e. Nếu chọn 4: đọc vị trí -> gọi cancel_at() trong try/except -> in xác nhận hoặc "Lỗi: ...".
   f. Nếu chọn 5: in lời chào tạm biệt và dừng vòng lặp.
   g. Ngược lại: báo lựa chọn không hợp lệ (1 đến 5).
```

## 3. Sơ đồ con trỏ khi chèn, hủy

**1) Chèn vào vị trí `1` (`index = 0`):**
- *Đổi:* `node_moi.next = head` rồi `head = node_moi`. Nếu danh sách ban đầu rỗng (`tail is None`) thì gán thêm `tail = node_moi`.
```text
Trước: head -> [A] -> [B] -> None (tail = B)
Bước 1: [MỚI].next -> [A]
Bước 2: head -> [MỚI] -> [A] -> [B] -> None (tail giữ nguyên B)
```

**2) Chèn vào giữa (ví dụ chèn `MỚI` sau `A`, trước `B`):**
- *Đổi:* `node_moi.next = A.next` trước, rồi `A.next = node_moi`. Không đổi `head`, `tail`.
```text
Trước: head -> [A] -> [B] -> None
Bước 1: [MỚI].next -> [B]   (nếu gán A.next trước sẽ mất phần sau [B])
Bước 2: [A].next -> [MỚI] -> [B] -> None
```

**3) Chèn vào vị trí `n + 1` (`index = count()`):**
- *Đổi:* `node_moi.next = None`, `tail.next = node_moi`, rồi **`tail = node_moi`**. Không đổi `head` (trừ trường hợp danh sách rỗng).
```text
Trước: head -> [A] -> [B] -> None (tail = B)
Sau:   head -> [A] -> [B] -> [MỚI] -> None (tail = MỚI)
```

**4) Hủy ở vị trí `n` (`index = count() - 1`):**
- Duyệt tới node `prev` ngay trước `tail` (node thứ `n - 1`).
- *Đổi:* `prev.next = None`, **`tail = prev`**. Nếu danh sách chỉ có 1 node (`index = 0`) thì cả `head = None` và `tail = None`.
```text
Trước: head -> [A] -> [B] -> [C] -> None (prev = B, tail = C)
Sau:   head -> [A] -> [B] -> None        (B.next = None, tail = B)
```

## 4. Số node đi qua và Big-O

Với $n$ là số khách hiện có và vị trí người dùng $k \in [1, n]$ (chỉ số $0$-based là $k - 1$):

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `get(index)` | Đi qua $k$ node (từ `head` bước $k - 1$ bước `next` để tới node ở `index = k - 1`) | $O(n)$ |
| `insert_at(index, value)` | Vị trí `1`: $0$ bước duyệt ($O(1)$); vị trí $k > 1$: đi qua $k - 1$ node để đứng tại `index - 1` | $O(n)$ (riêng đầu và cuối qua `add_last` là $O(1)$) |
| `remove_at(index)` | Vị trí `1`: không cần vòng lặp ($O(1)$); vị trí $k > 1$: đi qua $k - 1$ node để đứng tại `index - 1` | $O(n)$ |
| `page(customers, start_text)` | Đếm `count()` qua $n$ node, rồi đi tới vị trí $k$ và lấy tối đa `PAGE_SIZE = 3` node | $O(n)$ |

## 5. So với list Python

Khi chèn một khách ưu tiên vào **vị trí 1** (`index = 0`):
- **Danh sách liên kết (`PreorderList`):** Chỉ tạo một `Node` mới, trỏ `node_moi.next = head` và cập nhật `head = node_moi` (nếu rỗng thì cập nhật thêm `tail`). Không phải dịch bất kỳ phần tử nào khác, chi phí **$O(1)$**.
- **Python `list` (`insert(0, value)`):** Phải dịch toàn bộ $n$ phần tử hiện có sang phải 1 vị trí để chừa ô đầu tiên, chi phí **$O(n)$**. Do đó với thao tác chèn/xóa ở đầu, danh sách liên kết nhanh hơn rõ rệt khi $n$ lớn.
