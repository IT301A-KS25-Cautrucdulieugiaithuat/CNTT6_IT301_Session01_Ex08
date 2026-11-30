"""Xem lịch sử đơn hàng theo trang trong ứng dụng Shopee."""


def total_pages(n_orders, size):
    if n_orders <= 0 or size <= 0:
        return 0
    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    n_orders = len(orders)
    max_pages = total_pages(n_orders, size)
    if page <= 0 or size <= 0 or page > max_pages:
        return []
    newest_idx = n_orders - 1 - (page - 1) * size
    stop_idx = max(-1, newest_idx - size)
    result = []
    for i in range(newest_idx, stop_idx, -1):
        result.append(orders[i])
    return result


if __name__ == "__main__":
    orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]
    print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
    print("Trang 1:", get_page(orders, 1, 3))
    print("Trang 2:", get_page(orders, 2, 3))
    print("Trang 3:", get_page(orders, 3, 3))
    print("Trang 0:", get_page(orders, 0, 3))
    print("Trang 4:", get_page(orders, 4, 3))
    print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))
