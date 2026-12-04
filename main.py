
from tien_dien import (
    TIERS,
    make_customers,
    bill,
    breakdown,
    total_bill,
    top_user,
    update_reading
)


# Định dạng tiền điện có dấu chấm phân cách hàng nghìn
def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


# Tìm hộ theo mã khách hàng
def find_customer(customers, customer_id, index=0):
    if index >= len(customers):
        return None

    customer = customers[index]

    if customer["id"].lower() == customer_id.strip().lower():
        return customer

    return find_customer(customers, customer_id, index + 1)


# Hiển thị tất cả hộ dân
def show_all(customers, index=0):
    if index >= len(customers):
        return

    customer = customers[index]
    kwh = customer["new"] - customer["old"]
    money = bill(kwh)

    print(
        f'{customer["id"]} | {customer["name"]} | '
        f'{kwh} kWh | {format_money(money)}'
    )

    show_all(customers, index + 1)


# Hiển thị chi tiết các bậc điện
def show_breakdown(customer):
    kwh = customer["new"] - customer["old"]

    details = breakdown(kwh)

    if not details:
        print("Tháng này không dùng điện.")
        return

    def display(details, index=0):
        if index >= len(details):
            return

        used, money = details[index]

        print(
            f"Bậc {index + 1}: {used} kWh = {format_money(money)}"
        )

        display(details, index + 1)

    display(details)


# Chức năng xem tiền điện
def view_bill(customers):
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        show_all(customers)

    elif choice == "2":
        customer_id = input("Mã khách hàng: ").strip()
        customer = find_customer(customers, customer_id)

        if customer is None:
            print("Không tìm thấy mã khách hàng.")
        else:
            show_breakdown(customer)

    else:
        print("Lựa chọn không hợp lệ.")


# Chức năng ghi chỉ số mới
def enter_reading(customers):
    customer_id = input("Mã khách hàng: ").strip()

    raw_reading = input("Chỉ số mới: ").strip()

    # Chỉ chấp nhận chuỗi biểu diễn số nguyên không âm
    if not raw_reading.isdigit():
        print("Chỉ số mới phải là số nguyên không âm.")
        return

    new_reading = int(raw_reading)

    result = update_reading(customers, customer_id, new_reading)

    if not result[0]:
        print(result[1])
        return

    customer = result[1]
    kwh = result[2]
    money = bill(kwh)

    print(
        f'Đã ghi {customer["id"]}: {kwh} kWh, {format_money(money)}.'
    )


# Chức năng tổng tiền cả tổ
def show_total(customers):
    amount = total_bill(customers)
    print(f"Tổng tiền điện cả tổ: {format_money(amount)}")


# Chức năng hộ dùng nhiều điện nhất
def show_top_user(customers):
    customer = top_user(customers)

    if customer is None:
        print("Chưa có dữ liệu hộ dân.")
        return

    kwh = customer["new"] - customer["old"]

    print(
        f'Hộ dùng nhiều điện nhất: {customer["id"]} | '
        f'{customer["name"]} | {kwh} kWh'
    )


# Chương trình chính
def main():
    customers = make_customers()

    while True:
        print("\n===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
        print("1. Xem tiền điện")
        print("2. Ghi chỉ số mới")
        print("3. Tổng tiền cả tổ")
        print("4. Hộ dùng nhiều điện nhất")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_bill(customers)

        elif choice == "2":
            enter_reading(customers)

        elif choice == "3":
            show_total(customers)

        elif choice == "4":
            show_top_user(customers)

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
