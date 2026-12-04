
# Bảng giá điện minh họa, chưa gồm VAT
TIERS = [
    (50, 1893),
    (50, 1956),
    (100, 2271),
    (100, 2860),
    (100, 3197),
    (None, 3302)
]


# Tạo dữ liệu mẫu cho 4 hộ dân
def make_customers():
    return [
        {
            "id": "PE001",
            "name": "Nguyễn Văn Hòa",
            "old": 1000,
            "new": 1230
        },
        {
            "id": "PE002",
            "name": "Trần Thị Lan",
            "old": 2000,
            "new": 2040
        },
        {
            "id": "PE003",
            "name": "Lê Minh Tâm",
            "old": 3000,
            "new": 3400
        },
        {
            "id": "PE004",
            "name": "Đỗ Khánh Vy",
            "old": 1500,
            "new": 1500
        }
    ]


# Tính tiền điện bằng đệ quy
def bill(kwh, tiers=TIERS):
    # Trường hợp dữ liệu không hợp lệ hoặc không dùng điện
    if kwh <= 0 or not tiers:
        return 0

    limit, price = tiers[0]

    # Bậc cuối không giới hạn
    if limit is None:
        return kwh * price

    # Số điện nằm hoàn toàn trong bậc hiện tại
    if kwh <= limit:
        return kwh * price

    # Tính tiền bậc hiện tại và đệ quy phần còn lại
    return limit * price + bill(kwh - limit, tiers[1:])


# Trả về chi tiết tiền điện từng bậc
def breakdown(kwh, tiers=TIERS):
    # Trường hợp cơ sở
    if kwh <= 0 or not tiers:
        return []

    limit, price = tiers[0]

    # Bậc cuối không giới hạn
    if limit is None:
        return [(kwh, kwh * price)]

    # Số điện chưa vượt bậc hiện tại
    if kwh <= limit:
        return [(kwh, kwh * price)]

    # Kết quả bậc hiện tại
    current = (limit, limit * price)

    # Kết quả các bậc tiếp theo
    return [current] + breakdown(kwh - limit, tiers[1:])


# Tính tổng tiền điện của cả tổ
def total_bill(customers, index=0):
    # Đã duyệt hết danh sách
    if index >= len(customers):
        return 0

    customer = customers[index]
    kwh = customer["new"] - customer["old"]

    # Tiền hộ hiện tại cộng tổng tiền các hộ còn lại
    return bill(kwh) + total_bill(customers, index + 1)


# Tìm hộ sử dụng nhiều điện nhất
def top_user(customers, index=0, best=None):
    # Danh sách rỗng
    if not customers:
        return None

    # Khởi tạo hộ đầu tiên làm hộ dùng nhiều nhất
    if best is None:
        best = customers[0]

    # Điều kiện dừng
    if index >= len(customers):
        return best

    customer = customers[index]

    current_kwh = customer["new"] - customer["old"]
    best_kwh = best["new"] - best["old"]

    # Chỉ thay khi dùng nhiều hơn, bằng nhau giữ hộ đứng trước
    if current_kwh > best_kwh:
        best = customer

    return top_user(customers, index + 1, best)


# Ghi chỉ số mới cho một hộ
def update_reading(customers, customer_id, new_reading):
    """
    Cập nhật chỉ số mới của khách hàng.

    Trả về:
    - (True, customer, kwh): cập nhật thành công.
    - (False, message): mã không tồn tại, chỉ số không hợp lệ
      hoặc chỉ số mới nhỏ hơn chỉ số cũ.

    Dữ liệu chỉ thay đổi khi tất cả điều kiện hợp lệ.
    """

    # Kiểm tra kiểu dữ liệu chỉ số mới
    if type(new_reading) is not int or new_reading < 0:
        return False, "Chỉ số mới phải là số nguyên không âm."

    # Tìm khách hàng bằng đệ quy
    def find_customer(index):
        if index >= len(customers):
            return None

        customer = customers[index]

        if customer["id"].lower() == str(customer_id).strip().lower():
            return customer

        return find_customer(index + 1)

    customer = find_customer(0)

    if customer is None:
        return False, "Không tìm thấy mã khách hàng."

    if new_reading < customer["old"]:
        return False, "Chỉ số mới không được nhỏ hơn chỉ số cũ."

    # Chỉ cập nhật khi dữ liệu hợp lệ
    customer["new"] = new_reading

    kwh = new_reading - customer["old"]

    return True, customer, kwh
