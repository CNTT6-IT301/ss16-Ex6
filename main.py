"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def show_cart(cart):
    """Chức năng 1: in giỏ theo thứ tự thêm."""
    if not cart:
        print("Giỏ trống.")
        return
    print(", ".join(f"{sku} x{qty}" for sku, qty in cart.items()))


def add(cart):
    """Chức năng 2: thêm một sản phẩm."""
    text = input("Sản phẩm: ")
    try:
        sku, qty = add_item(cart, text)
        print(f"Giỏ có {sku} x{qty}.")
    except ValueError as error:
        print("Lỗi: " + str(error))


def remove(cart):
    """Chức năng 3: bỏ một sản phẩm."""
    text = input("Sản phẩm cần bỏ: ")
    try:
        print(f"Đã bỏ {remove_item(cart, text)} sản phẩm.")
    except ValueError as error:
        print("Lỗi: " + str(error))


def paste(cart):
    """Chức năng 4: dán nhiều dòng cách nhau dấu chấm phẩy."""
    text = input("Dán các dòng (cách nhau dấu ;): ")
    try:
        count = merge_lines(cart, text)
        print(f"Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm.")
    except ValueError as error:
        print("Lỗi: " + str(error))


def show_memory():
    """Chức năng 5: in bảng bộ nhớ list, set, dict."""
    print("n | list (byte) | set (byte) | dict (byte)")
    for n, list_size, set_size, dict_size in memory_report(SIZES):
        print(f"{n} | {list_size} | {set_size} | {dict_size}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    cart = {"SRM0101": 2, "TONER22": 1}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        match choice:
            case "1":
                show_cart(cart)
            case "2":
                add(cart)
            case "3":
                remove(cart)
            case "4":
                paste(cart)
            case "5":
                show_memory()
            case "6":
                print("Đã lưu giỏ hàng. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
