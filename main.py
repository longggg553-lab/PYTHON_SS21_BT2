import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []


class ItemNotFoundError(Exception):
    """Lỗi khi mã đồ uống không tồn tại."""


class InvalidQuantityError(Exception):
    """Lỗi khi số lượng không hợp lệ."""


def format_money(amount):
    """Định dạng tiền có dấu phẩy."""
    return f"{amount:,}"


def show_menu():
    """Hiển thị menu chức năng."""
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def view_drink_menu():
    """Hiển thị thực đơn đồ uống."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - "
            f"{item['name']} - "
            f"{format_money(item['price'])} VNĐ"
        )


def add_to_order(drink_code, quantity):
    """Thêm món vào giỏ hàng."""

    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError(drink_code)

    if quantity <= 0:
        raise InvalidQuantityError(quantity)

    current_order.append(
        {
            "code": drink_code,
            "quantity": quantity
        }
    )

    logging.info(
        "Added %s of %s to order",
        quantity,
        drink_code
    )


def calculate_total(order):
    """Tính tổng tiền của giỏ hàng."""

    total = 0

    for item in order:
        price = DRINK_MENU[item["code"]]["price"]

        total += price * item["quantity"]

    return total


def handle_add_item():
    """Xử lý chức năng thêm món."""

    print("\n--- THÊM MÓN VÀO GIỎ ---")

    try:
        drink_code = input(
            "Nhập mã đồ uống: "
        )

        quantity = int(
            input("Nhập số lượng: ")
        )

        add_to_order(
            drink_code,
            quantity
        )

        code = drink_code.strip().upper()

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:
        logging.error(
            "ValueError - Invalid quantity input"
        )

        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

    except ItemNotFoundError as error:
        logging.warning(
            "ItemNotFoundError - Code: %s",
            error
        )

        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

    except InvalidQuantityError as error:
        logging.warning(
            "InvalidQuantityError - Quantity: %s",
            error
        )

        print("Số lượng phải lớn hơn 0!")


def view_order():
    """Hiển thị giỏ hàng."""

    if not current_order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món (Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")

    total = 0

    for item in current_order:
        drink = DRINK_MENU[item["code"]]

        subtotal = (
            drink["price"]
            * item["quantity"]
        )

        total += subtotal

        print(
            f"{item['code']} - "
            f"{drink['name']} - "
            f"{item['quantity']} ly - "
            f"{format_money(subtotal)} VNĐ"
        )

    print(
        f"\nTổng tiền cần thanh toán: "
        f"{format_money(total)} VNĐ"
    )


def checkout():
    """Thanh toán đơn hàng."""

    if not current_order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món (Chức năng 2)."
        )
        return

    total = calculate_total(current_order)

    print("\n--- THANH TOÁN ---")

    print(
        f"Tổng tiền cần thanh toán: "
        f"{format_money(total)} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{format_money(total)} VNĐ? (y/n): "
    ).lower()

    if confirm == "y":
        logging.info(
            "Checkout successful"
        )

        print("Thanh toán thành công.")

        current_order.clear()

        print("Giỏ hàng đã được làm trống.")

    elif confirm == "n":
        print(
            "Đã hủy thao tác thanh toán."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )


def main():
    """Chương trình chính."""

    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            view_drink_menu()

        elif choice == "2":
            handle_add_item()

        elif choice == "3":
            view_order()

        elif choice == "4":
            checkout()

        elif choice == "5":
            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "\nĐã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )


if __name__ == "__main__":
    main()