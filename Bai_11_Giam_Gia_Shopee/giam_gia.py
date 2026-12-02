"""Áp dụng giảm giá hàng loạt cho gian hàng trên Shopee."""


def discounted_price(price, percent):
    """Giá sau giảm, làm tròn xuống nghìn đồng và tối thiểu 1.000đ."""
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
    # Tính bằng số nguyên để không bị sai số dấu phẩy động.
    new_price = (price * (100 - percent) // 100000) * 1000
    return max(1000, new_price)


def apply_discount_in_place(prices, percent):
    """Cập nhật ngay list hiện có, không tạo list mới."""
    # Kiểm tra trước để tránh lỗi percent làm cập nhật dở dang.
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)


def discounted_copy(prices, percent):
    """Tạo danh sách xem trước, giữ nguyên prices."""
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
    result = []
    for price in prices:
        result.append(discounted_price(price, percent))
    return result


def total_after_discount(prices, percent):
    """Chỉ lưu biến tổng, không tạo list mới."""
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
    total = 0
    for price in prices:
        total += discounted_price(price, percent)
    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]
    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))
    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)
    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))
    print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))
    print("Giá sau khi áp dụng:", prices)
    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))
    try:
        discounted_copy(prices, 95)
    except ValueError as error:
        print("Giảm 95%:", error)
