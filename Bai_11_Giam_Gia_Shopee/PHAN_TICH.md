# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | `price`: int, `percent`: int | int: giá sau giảm làm tròn xuống nghìn, tối thiểu 1000 | `percent` ngoài 1..90: `ValueError("Phần trăm giảm phải từ 1 đến 90.")`; giá nhỏ được nâng lên 1000 |
| `apply_discount_in_place(prices, percent)` | `prices`: list[int], `percent`: int | `None`, thay đổi từng phần tử trong list gốc | List rỗng: vẫn trả `None`; phần trăm sai: `ValueError` và list chưa thay đổi |
| `discounted_copy(prices, percent)` | `prices`: list[int], `percent`: int | list[int] mới theo thứ tự gốc; không thay đổi list cũ | List rỗng: `[]` mới; phần trăm sai: `ValueError`, không sửa giá gốc |
| `total_after_discount(prices, percent)` | `prices`: list[int], `percent`: int | int: tổng giá sau giảm | List rỗng: `0`; phần trăm sai: `ValueError` |

Các bẫy được xử lý: kiểm tra phần trăm trước; làm tròn **xuống** (không làm tròn gần nhất); áp giá sàn 1000; bản xem trước độc lập với giá gốc; áp dụng tại chỗ trả `None`. Do đó không được viết `prices = apply_discount_in_place(prices, 15)` vì sẽ làm biến `prices` thành `None`.

## 2. Công thức làm tròn xuống đến nghìn đồng

Dùng toàn số nguyên:

```python
new_price = (price * (100 - percent) // 100000) * 1000
result = max(1000, new_price)
```

Chia 100 để áp dụng phần trăm và chia tiếp 1000 để làm tròn xuống nghìn: tổng mẫu số là `100000`. Không có sai số số thực.

| Giá gốc | Giảm 15% (chưa làm tròn) | Sau làm tròn và áp giá sàn |
|---|---|---|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

Nếu giá sau làm tròn xuống thấp hơn 1000 thì nâng lên 1000.

## 3. Hình các list trong bộ nhớ sau mỗi hàm

Giả sử `prices` là list 4 phần tử:

**`apply_discount_in_place`**:

```text
prices ──> List gốc [220000, 84000, 1266000, 1000]
             (thay trực tiếp, chỉ có 1 list; trả về None)
```

**`discounted_copy`**:

```text
prices ──> List gốc [259000, 99000, 1490000, 1500]
result ──> List mới [220000, 84000, 1266000, 1000]
             (có 2 list, mỗi list n phần tử)
```

**`total_after_discount`**:

```text
prices ──> List gốc [259000, 99000, 1490000, 1500]
total  ──> 1571000 (chỉ là một số nguyên; chỉ có 1 list)
```

## 4. Độ phức tạp

Đặt `n` là số sản phẩm.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `discounted_price` | O(1) | O(1) |
| `apply_discount_in_place` | O(n) | O(1) |
| `discounted_copy` | O(n) | O(n) |
| `total_after_discount` | O(n) | O(1) |

Với 200.000 sản phẩm, chỉ `discounted_copy` tạo list mới chứa 200.000 giá để hiển thị song song với giá cũ. Hai hàm `apply_discount_in_place` và `total_after_discount` không tạo list. Màn hình "Áp dụng" không dùng `discounted_copy` rồi gán đè vì như vậy tốn O(n) bộ nhớ phụ; hơn nữa gán `prices = ...` chỉ chuyển tên biến sang list mới, không cập nhật list gốc mà các phần khác đang sử dụng.

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không

`discounted_price` kiểm tra `percent` mỗi lần gọi. Với 200.000 phần tử, `discounted_copy` gọi nó 200.000 lần nên kiểm tra này cũng chạy 200.000 lần, cộng thêm một lần kiểm tra trước vòng lặp trong cách triển khai hiện tại. Đây chỉ là công việc O(1) mỗi phần tử, nên cả hàm vẫn có thời gian O(n).

Trong `apply_discount_in_place`, kiểm tra `percent` **trước vòng lặp**. Nếu sai, hàm báo `ValueError` ngay, list gốc chưa bị thay đổi phần tử nào; không xảy ra tình trạng giá bị giảm dở dang. Nếu không kiểm tra trước mà chỉ dựa vào kiểm tra trong `discounted_price`, phần trăm sai cũng bị phát hiện ở lần gọi đầu tiên, trước khi gán phần tử đầu, nhưng kiểm tra trước rõ ràng hơn và còn xử lý đúng khi list rỗng.
