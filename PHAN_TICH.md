# Phân tích lỗi: xem lịch sử đơn hàng theo trang

## 1. Công thức số trang

| Số đơn | n_orders // size | Số trang đúng |
|---|---|---|
| 6 | 2 | 2 |
| 7 | 2 | 3 |
| 0 | 0 | 0 |

Công thức làm tròn lên: `(n_orders + size - 1) // size` (với điều kiện `n_orders >= 0` và `size > 0`).

* Giải thích: Phép chia nguyên `7 // 3` trả về `2`, làm mất phần dư `1` đơn của trang cuối. Cộng thêm `size - 1` trước khi chia nguyên giúp tự động làm tròn lên thêm `1` trang khi có phần dư, và giữ nguyên kết quả nếu `n_orders` chia hết cho `size` hoặc bằng `0`.

## 2. start của trang 1 và công thức đúng

* Với `page = 1` và `size = 3`, code cũ tính `start = 1 * 3 = 3`, khiến trang 1 bắt đầu lấy từ phần tử thứ 4 (`DH8004`) và bỏ lỡ 3 đơn hàng mới nhất ở đầu danh sách đảo ngược (`DH8007`, `DH8006`, `DH8005`).
* Đơn mới nhất nằm ở chỉ số **`0`** trong danh sách đảo ngược `newest_first`.
* Vì số trang `page` bắt đầu từ `1` (trang 1 tương ứng với `0` trang trước đó), công thức đúng phải là:
  `start = (page - 1) * size`

## 3. Vì sao trang 0 hiện đơn; điều kiện cần kiểm tra

* **Nguyên nhân:** Với `page = 0` và `size = 3`, code cũ tính `start = 0 * 3 = 0` và `start + size = 3`. Phép cắt `newest_first[0:3]` trả về đúng 3 đơn hàng đầu tiên (3 đơn mới nhất) thay vì danh sách rỗng `[]`.
* **Điều kiện cần kiểm tra trước khi lấy đơn:**
  * Nếu `size <= 0` hoặc `page <= 0` (trang 0 hoặc số âm) $\rightarrow$ trả về `[]`.
  * Nếu `n_orders == 0` hoặc `page > total_pages(n_orders, size)` (vượt quá tổng số trang hiện có) $\rightarrow$ trả về `[]`.

## 4. Bộ nhớ phụ của orders[::-1]

* Biểu thức `orders[::-1]` tạo ra một danh sách mới trong bộ nhớ chứa toàn bộ bản sao các phần tử theo thứ tự ngược lại.
* Với khách hàng có `50.000` đơn hàng, `orders[::-1]` sẽ tạo thêm một list mới gồm **`50.000` phần tử** (chiếm bộ nhớ phụ tỉ lệ thuận với tổng số đơn hàng, tức $O(n)$).

## 5. Vị trí đơn mới nhất của trang page; chạy tay trang 2

* Gọi `n = len(orders)`. Khi duyệt ngược từ cuối danh sách `orders` về đầu mà không tạo bản sao, vị trí (chỉ số) của đơn hàng mới nhất thuộc trang `page` là:
  `newest_idx = n - 1 - (page - 1) * size`
* Chạy tay với `orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]` (`n = 7`), `size = 3`, `page = 2`:
  * `newest_idx = 7 - 1 - (2 - 1) * 3 = 3` (`orders[3] = "DH8004"`).
  * Duyệt lùi tối đa `size = 3` phần tử với bước nhảy `-1` (dừng trước chỉ số `max(-1, 3 - 3) = 0`):

| Lượt | i | Đơn thêm vào kết quả |
|---|---|---|
| 1 | 3 | "DH8004" |
| 2 | 2 | "DH8003" |
| 3 | 1 | "DH8002" |

* Kết quả trang 2 thu được: `["DH8004", "DH8003", "DH8002"]`.

## 6. Bảng độ phức tạp

| | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước khi sửa | $O(n)$ | $O(n)$ |
| Sau khi sửa | $O(\text{size})$ | $O(\text{size})$ |

* *(Với $n$ là tổng số đơn hàng `len(orders)`, và $\text{size}$ là số đơn tối đa trên một trang)*.