"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    line = text.strip()
    words = line.split()
    if len(words) != 2:
        raise ValueError("Dòng sản phẩm sai dạng: " + line)
    sku = words[0].upper()
    qty_text = words[1][1:]
    if not (4 <= len(sku) <= 10 and sku.isalnum() and sku.isascii()):
        raise ValueError("Dòng sản phẩm sai dạng: " + line)
    if words[1][0] not in "xX" or not (qty_text.isdigit() and qty_text.isascii()):
        raise ValueError("Dòng sản phẩm sai dạng: " + line)
    qty = int(qty_text)
    if not 1 <= qty <= 50:
        raise ValueError("Dòng sản phẩm sai dạng: " + line)
    return sku, qty


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, qty = parse_line(text)
    total = cart.get(sku, 0) + qty
    if total > 50:
        raise ValueError("Mỗi sản phẩm tối đa 50 cái: " + sku)
    cart[sku] = total
    return sku, total


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError("Giỏ không có " + sku)
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    lines = pasted.split(";")
    temp_cart = dict(cart)
    for line in lines:
        add_item(temp_cart, line)
    cart.update(temp_cart)
    return len(lines)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    rows = []
    for n in sizes:
        skus = ["HS%06d" % i for i in range(n)]
        rows.append((n, sys.getsizeof(skus), sys.getsizeof(set(skus)), sys.getsizeof(dict.fromkeys(skus, 1))))
    return rows
