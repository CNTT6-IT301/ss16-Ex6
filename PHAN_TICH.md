# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | Không | `SRM0101 x2, TONER22 x1` (giỏ trống in `Giỏ trống.`) | Không có lỗi |
| 2. Thêm sản phẩm | Dòng `SKU xSỐ` (str) | `Giỏ có SRM0101 x5.` | Bẫy 1: `srm0101 x3` cộng vào SRM0101, vẫn đứng đầu giỏ. Bẫy 2: `Lỗi: Mỗi sản phẩm tối đa 50 cái: SRM0101`, số lượng cũ giữ nguyên. Bẫy 4: `Lỗi: Dòng sản phẩm sai dạng: <dòng>` (thiếu x, SKU quá ngắn hoặc có ký tự lạ, số lượng 0, 51, thập phân, dòng rỗng) |
| 3. Bỏ sản phẩm | SKU (str, không phân biệt hoa thường) | `Đã bỏ 1 sản phẩm.` (số lượng đã bỏ) | `Lỗi: Giỏ không có <SKU>` |
| 4. Dán nhiều dòng | Các dòng cách nhau dấu `;` (str) | `Đã gộp 3 dòng. Giỏ có 4 sản phẩm.` | Bẫy 3: dòng nào lỗi cũng in thông báo của dòng đó (sai dạng hoặc vượt 50), giỏ không đổi kể cả các dòng đúng đứng trước |
| 5. Đo bộ nhớ | Không (n = 1.000, 10.000, 100.000) | Bảng `n \| list \| set \| dict` | Không có lỗi |
| 6. Thoát | Không | `Đã lưu giỏ hàng. Tạm biệt!` | Chọn menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```
cart = {"SRM0101": 2, "TONER22": 1}
lặp mãi:
    in menu, đọc lựa chọn
    1: in từng cặp SKU xSỐ theo thứ tự trong dict
    2: đọc dòng
       sku, qty = parse_line(dòng)            (sai dạng thì báo lỗi)
       tổng = cart.get(sku, 0) + qty
       tổng > 50 thì báo lỗi, giỏ không đổi
       cart[sku] = tổng                       (khóa cũ giữ vị trí, khóa mới nằm cuối)
    3: đọc SKU, chuẩn hóa chữ hoa
       không có trong giỏ thì báo lỗi, ngược lại cart.pop(sku)
    4: tách theo ";", sao chép giỏ thành temp_cart
       thêm từng dòng vào temp_cart             (dòng nào lỗi thì dừng, giỏ thật chưa bị đụng)
       đủ hết dòng mới cart.update(temp_cart)
    5: với mỗi n tạo n SKU khác nhau, đo getsizeof của list, set, dict, in bảng
    6: in lời chào, thoát
    khác: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.
Mọi lỗi nghiệp vụ (ValueError) được bắt, in "Lỗi: ..." rồi quay lại menu.
```

## 3. Số đo bộ nhớ trên máy của bạn

Đo bằng Python 3.12.3, chỉ tính vùng chứa, không tính các chuỗi SKU.

| n | list (byte) | set (byte) | dict (byte) |
|---|---|---|---|
| 1000 | 8856 | 32984 | 26032 |
| 10000 | 85176 | 524504 | 207616 |
| 100000 | 800984 | 4194520 | 3844864 |

Set tốn gấp khoảng 3,7 đến 6,2 lần list, dict gấp khoảng 2,4 đến 4,8 lần list (tùy n, vì bảng băm tăng kích thước theo từng bậc).

## 4. Dict so với list các cặp

Dict dùng bảng băm: khóa SKU được băm ra vị trí, nên tìm, thêm và sửa một khóa đều O(1) trung bình. Từ Python 3.7, dict còn ghi nhớ thứ tự thêm khóa (các khóa nằm trong một mảng theo thứ tự thêm, bảng băm chỉ trỏ tới mảng này). Khóa đã có thì chỉ cập nhật giá trị nên vị trí cũ không đổi, đúng yêu cầu "gộp trùng nhưng vẫn đứng đầu giỏ".

List các cặp phải duyệt từ đầu để tìm SKU trùng nên mỗi lần thêm là O(n) với n là số sản phẩm trong giỏ.

| Cách làm | Mỗi lần thêm | 100.000 lần thêm vào giỏ 20.000 sản phẩm |
|---|---|---|
| List các cặp | O(n) | tối đa khoảng 100.000 × 20.000 = 2 × 10^9 phép so sánh |
| Dict SKU -> số lượng | O(1) | khoảng 100.000 phép |

## 5. Đánh đổi bộ nhớ và tốc độ

Với 100.000 SKU, dict tốn khoảng 3,8 MB, list khoảng 0,8 MB, chênh khoảng 3 MB. Số tiền đó rất nhỏ so với bộ nhớ máy hiện nay, trong khi thời gian giảm từ cỡ vài giây xuống chưa tới một giây, nên đổi bộ nhớ lấy tốc độ ở đây là đáng. Giỏ hàng thật thường chỉ vài chục đến vài nghìn sản phẩm, chênh lệch bộ nhớ gần như không đáng kể. Nếu dữ liệu cực lớn, chỉ lưu một lần và hầu như không cần tra thì list mới là lựa chọn tiết kiệm hơn.
