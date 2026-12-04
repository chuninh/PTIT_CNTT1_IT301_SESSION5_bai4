1.Phân tích đầu vào và đầu ra

1.1. Đầu vào

Mỗi hộ dân có 4 thông tin:

- Mã khách hàng.
- Tên chủ hộ.
- Chỉ số điện cũ.
- Chỉ số điện mới.

Điện năng tiêu thụ:

kWh = Chỉ số mới - Chỉ số cũ.

Bảng giá điện:

| Bậc | Số kWh | Đơn giá |
|-----|-------:|--------:|
| 1   | 50     | 1.893đ  |
| 2   | 50     | 1.956đ  |
| 3   | 100    | 2.271đ  |
| 4   | 100    | 2.860đ  |
| 5   | 100    | 3.197đ  |


1.2. Đầu ra

Chương trình có 5 chức năng:

1. Xem tiền điện của tất cả hộ hoặc xem chi tiết từng bậc.
2. Ghi chỉ số mới cho một hộ.
3. Tính tổng tiền điện cả tổ.
4. Tìm hộ sử dụng nhiều điện nhất.
5. Thoát chương trình.

1.3. Các trường hợp đặc biệt

| Trường hợp                           | Xử lý |
|--------------------------------------|-----------------------------------------------------|
| 0 kWh                                | Tiền điện bằng 0, không có bậc                      |
| 50 kWh                               | Chỉ tính bậc 1                                      |
| 51 kWh                               | 50 kWh bậc 1 và 1 kWh bậc 2                         |
| 400 kWh                              | Dừng ở bậc 5                                        |
| Trên 400 kWh                         | Phần vượt 400 tính bậc 6                            |
| Mã khách hàng không tồn tại          | Thông báo không tìm thấy                            |
| Chỉ số không phải số nguyên không âm | Từ chối cập nhật                                    |
| Chỉ số mới nhỏ hơn chỉ số cũ         | Từ chối cập nhật                                    |
| Menu phụ sai                         | Lựa chọn không hợp lệ.                              |
| Menu chính sai                       | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

2.Thiết kế thuật toán đệ quy

2.1. Hàm bill(kwh, tiers)

Mục đích: Tính tổng tiền điện theo bậc thang.

- Trường hợp cơ sở:
  - kWh nhỏ hơn hoặc bằng 0: trả về 0.
  - Không còn bậc giá: trả về 0.
  - Gặp bậc cuối không giới hạn: lấy toàn bộ kWh còn lại nhân đơn giá.
  - Nếu kWh nằm trọn trong bậc hiện tại: lấy kWh nhân đơn giá.

- Bước đệ quy:
  - Tính tiền tối đa của bậc hiện tại.
  - Trừ số kWh đã tính.
  - Gọi lại bill với phần kWh còn lại và danh sách bậc tiếp theo.

- Điều kiện dừng: Khi đã tính hết kWh hoặc đến bậc cuối.

2.2. Chạy tay bill(230, TIERS)

Ban đầu: 230 kWh.

| Tầng | kWh còn lại | Phép tính   | Tiền     |
|------|------------:|-------------|---------:|
| 1    | 230         | 50 × 1.893  | 94.650đ  |
| 2    | 180         | 50 × 1.956  | 97.800đ  |
| 3    | 130         | 100 × 2.271 | 227.100đ |
| 4    | 30          | 30 × 2.860  | 85.800đ  |

Tổng tiền:

94.650 + 97.800 + 227.100 + 85.800 = 505.350đ.

Khi còn 30 kWh, số điện nằm trong giới hạn bậc hiện tại nên hàm trả kết quả trực tiếp và kết thúc đệ quy.
2.3. Hàm breakdown(kwh, tiers)

Mục đích: Trả về danh sách số kWh và số tiền ở từng bậc.

- Trường hợp cơ sở: kWh bằng 0 hoặc không còn bậc giá thì trả danh sách rỗng.
- Bước đệ quy: Tính phần điện ở bậc hiện tại, sau đó gọi lại hàm với phần điện còn lại.
- Điều kiện dừng: Khi không còn điện cần tính hoặc đã đến bậc phù hợp.

Ví dụ breakdown(230, TIERS) trả về:

```python
[
    (50, 94650),
    (50, 97800),
    (100, 227100),
    (30, 85800)
]
```

2.4. Hàm total_bill(customers)

Mục đích: Tính tổng tiền điện của tất cả hộ.

- Trường hợp cơ sở: Chỉ số vị trí lớn hơn hoặc bằng số hộ thì trả về 0.
- Bước đệ quy:
  - Tính tiền điện của hộ hiện tại.
  - Gọi lại total_bill với vị trí tiếp theo.
  - Cộng tiền hộ hiện tại với tổng tiền các hộ còn lại.
- Điều kiện dừng: Khi đã duyệt hết danh sách.

Công thức:

Tổng tiền = Tiền hộ hiện tại + Tổng tiền các hộ còn lại.

2.5. Hàm top_user(customers)

Mục đích: Tìm hộ sử dụng nhiều điện nhất.

- Trường hợp cơ sở: Danh sách rỗng trả về None; khi đã duyệt hết danh sách trả về hộ đang có mức tiêu thụ cao nhất.
- Bước đệ quy:
  - So sánh kWh hộ hiện tại với hộ đang đứng đầu.
  - Nếu hộ hiện tại dùng nhiều hơn thì cập nhật hộ đứng đầu.
  - Gọi lại hàm với vị trí tiếp theo.
- Điều kiện dừng: Khi vị trí đã vượt qua phần tử cuối.

Nếu hai hộ dùng bằng nhau, không cập nhật hộ đứng đầu. Vì vậy hộ xuất hiện trước được giữ lại.

3.Độ sâu đệ quy

3.1. Hàm bill

Độ sâu phụ thuộc vào số bậc điện phải đi qua, không phụ thuộc trực tiếp vào số kWh.

Với bảng giá có 6 bậc, số lần gọi đệ quy tối đa chỉ khoảng 6 tầng.

Dù khách hàng dùng 500 kWh hay 5.000 kWh, phần vượt 400 kWh đều được tính ở bậc cuối.

3.2. Hàm total_bill

Độ sâu phụ thuộc vào số lượng hộ dân.

Với N hộ, hàm cần khoảng N + 1 lần gọi, bao gồm lần gọi kết thúc.

Nếu tổ có 2.000 hộ, độ sâu đệ quy khoảng 2.001 lần gọi. Python có giới hạn độ sâu đệ quy mặc định khoảng 1.000, vì vậy có thể gặp RecursionError.

Có thể khắc phục bằng cách tăng giới hạn đệ quy hoặc chuyển sang cách xử lý khác. Tuy nhiên đề bài yêu cầu đệ quy nên cần lưu ý giới hạn này khi triển khai.

3.3. Hàm breakdown và top_user

- breakdown có độ sâu phụ thuộc số bậc cần tính, tối đa khoảng 6 tầng.
- top_user có độ sâu phụ thuộc số hộ, tương tự total_bill.

4. Luồng hoạt động chương trình

    1. Khởi tạo dữ liệu bằng make_customers().
    2. Hiển thị menu chính.
    3. Nhận lựa chọn từ người dùng.
    4. Nếu chọn 1:
    - Hiện menu phụ.
    - Chọn xem tất cả hộ hoặc chi tiết một hộ.
    5. Nếu chọn 2:
    - Nhập mã khách hàng.
    - Nhập chỉ số mới.
    - Kiểm tra dữ liệu.
    - Nếu hợp lệ thì cập nhật và hiển thị tiền điện.
    6. Nếu chọn 3: Tính tổng tiền điện cả tổ.
    7. Nếu chọn 4: Tìm và hiển thị hộ dùng nhiều điện nhất.
    8. Nếu chọn 5: Kết thúc chương trình.
    9. Nếu lựa chọn không hợp lệ: Hiển thị thông báo và quay lại menu chính.

5. Độ phức tạp

Gọi B là số bậc điện và N là số hộ.

| Hàm            | Thời gian | Bộ nhớ phụ / độ sâu |
|----------------|-----------|---------------------|
| bill           | O(B)      | O(B) |
| breakdown      | O(B)      | O(B) |
| total_bill     | O(N × B)  | O(N) |
| top_user       | O(N)      | O(N) |
| update_reading | O(N)      | O(N) |

Với bảng giá hiện tại, B = 6 là hằng số.

Do đó:
- bill và breakdown gần như O(1) theo số hộ.
- total_bill có thời gian O(N).
- top_user có thời gian O(N).
