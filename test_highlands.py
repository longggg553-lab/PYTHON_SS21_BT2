import unittest

from main import (
    add_to_order,
    calculate_total,
    InvalidQuantityError,
    current_order
)


class TestHighlands(unittest.TestCase):
    """Kiểm thử chương trình Highlands."""

    def setUp(self):
        current_order.clear()

    def test_calculate_total(self):
        """Kiểm tra tính tổng tiền."""

        mock_order = [
            {
                "code": "P1",
                "quantity": 2
            },
            {
                "code": "F1",
                "quantity": 1
            }
        ]

        result = calculate_total(
            mock_order
        )

        self.assertEqual(
            result,
            125000
        )

    def test_invalid_quantity(self):
        """Kiểm tra số lượng âm."""

        with self.assertRaises(
            InvalidQuantityError
        ):
            add_to_order(
                "P1",
                -1
            )


if __name__ == "__main__":
    unittest.main()