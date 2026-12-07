
"""
BỘ KIỂM TRA BÀI EVN - TIỀN ĐIỆN TỔ DÂN PHỐ 12

Cách chạy:
    python kiem_tra.py

Gồm 6 bài kiểm tra:
1. bill()
2. breakdown()
3. total_bill()
4. top_user()
5. update_reading()
6. Chạy thử chương trình main.py
"""

import copy
import subprocess
import sys
import unittest
from pathlib import Path

from tien_dien import (
    bill,
    breakdown,
    total_bill,
    top_user,
    update_reading,
    make_customers,
)


HERE = Path(__file__).resolve().parent


class TestTienDien(unittest.TestCase):

    # 1. Kiểm tra tính tiền điện theo bậc
    def test_01_bill(self):
        self.assertEqual(bill(0), 0)

        # Đúng 50 kWh
        self.assertEqual(bill(50), 50 * 1893)

        # Vượt 50 kWh
        self.assertEqual(
            bill(51),
            50 * 1893 + 1 * 1956
        )

        # 230 kWh
        self.assertEqual(bill(230), 505350)

        # Đúng 400 kWh
        expected_400 = (
            50 * 1893
            + 50 * 1956
            + 100 * 2271
            + 100 * 2860
            + 100 * 3197
        )
        self.assertEqual(bill(400), expected_400)

        # Vượt 400 kWh
        self.assertEqual(bill(401), expected_400 + 3302)

    # 2. Kiểm tra chi tiết từng bậc điện
    def test_02_breakdown(self):
        self.assertEqual(breakdown(0), [])

        self.assertEqual(
            breakdown(230),
            [
                (50, 94650),
                (50, 97800),
                (100, 227100),
                (30, 85800),
            ]
        )

        self.assertEqual(
            breakdown(51),
            [
                (50, 94650),
                (1, 1956),
            ]
        )

        self.assertEqual(
            breakdown(401)[-1],
            (1, 3302)
        )

    # 3. Kiểm tra tổng tiền điện cả tổ
    def test_03_total_bill(self):
        customers = make_customers()

        expected = (
            bill(230)
            + bill(40)
            + bill(400)
            + bill(0)
        )

        self.assertEqual(
            total_bill(customers),
            expected
        )

    # 4. Kiểm tra hộ sử dụng nhiều điện nhất
    def test_04_top_user(self):
        customers = make_customers()

        self.assertEqual(
            top_user(customers)["id"],
            "PE003"
        )

        # Danh sách rỗng
        self.assertIsNone(top_user([]))

        # Hai hộ dùng bằng nhau, chọn hộ đứng trước
        tied_customers = [
            {
                "id": "PE_A",
                "name": "Hộ A",
                "old": 100,
                "new": 200,
            },
            {
                "id": "PE_B",
                "name": "Hộ B",
                "old": 500,
                "new": 600,
            },
        ]

        self.assertEqual(
            top_user(tied_customers)["id"],
            "PE_A"
        )

    # 5. Kiểm tra cập nhật chỉ số điện
    def test_05_update_reading(self):
        customers = make_customers()

        # Cập nhật hợp lệ
        result = update_reading(
            customers,
            "PE001",
            1240
        )

        self.assertTrue(result[0])
        self.assertEqual(result[2], 240)
        self.assertEqual(customers[0]["new"], 1240)

        # Tạo dữ liệu để kiểm tra các trường hợp lỗi
        unchanged = make_customers()
        original_data = copy.deepcopy(unchanged)

        invalid_cases = [
            (
                "UNKNOWN",
                1500,
                "Không tìm thấy mã khách hàng."
            ),
            (
                "PE001",
                -1,
                "Chỉ số mới phải là số nguyên không âm."
            ),
            (
                "PE001",
                999,
                "Chỉ số mới không được nhỏ hơn chỉ số cũ."
            ),
            (
                "PE001",
                12.5,
                "Chỉ số mới phải là số nguyên không âm."
            ),
            (
                "PE001",
                True,
                "Chỉ số mới phải là số nguyên không âm."
            ),
        ]

        for customer_id, reading, expected_message in invalid_cases:
            result = update_reading(
                unchanged,
                customer_id,
                reading
            )

            self.assertFalse(result[0])
            self.assertEqual(result[1], expected_message)

            # Dữ liệu không được thay đổi khi cập nhật lỗi
            self.assertEqual(unchanged, original_data)

    # 6. Kiểm tra chương trình main.py
    def test_06_main_cli(self):
        main_file = HERE / "main.py"

        if not main_file.exists():
            main_file = HERE / "main(1).py"

        self.assertTrue(
            main_file.exists(),
            "Không tìm thấy file main.py"
        )

        # Các lựa chọn đưa vào chương trình
        user_input = (
            "9\n"                 # Menu chính sai
            "1\n9\n"              # Menu phụ sai
            "2\nPE001\nabc\n"     # Chỉ số không hợp lệ
            "2\nPE001\n1240\n"    # Cập nhật hợp lệ
            "5\n"                 # Thoát
        )

        process = subprocess.run(
            [sys.executable, "-X", "utf8", str(main_file)],
            input=user_input,
            text=True,
            encoding="utf-8",
            capture_output=True,
            cwd=str(HERE),
            timeout=10,
        )

        output = process.stdout + process.stderr

        self.assertEqual(
            process.returncode,
            0,
            output
        )

        # Kiểm tra thông báo menu chính
        self.assertIn(
            "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
            output
        )

        # Kiểm tra thông báo menu phụ
        self.assertIn(
            "Lựa chọn không hợp lệ.",
            output
        )

        # Kiểm tra chỉ số không hợp lệ
        self.assertIn(
            "Chỉ số mới phải là số nguyên không âm.",
            output
        )

        # 240 kWh tương ứng 533.950đ
        self.assertIn(
            "Đã ghi PE001: 240 kWh, 533.950đ.",
            output
        )

        # Kiểm tra thoát chương trình
        self.assertIn(
            "Đã thoát chương trình.",
            output
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
