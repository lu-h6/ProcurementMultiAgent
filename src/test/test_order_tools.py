import unittest
from decimal import Decimal
from unittest.mock import patch

from mcp_server.tools.order_tools import _prepare_request


class OrderRequestPreparationTests(unittest.TestCase):
    def test_partial_update_does_not_add_order_number_or_order_time(self):
        request_data = _prepare_request({
            "remark": "仅更新备注",
            "totalAmount": Decimal("12.50"),
        })

        self.assertEqual(request_data, {
            "remark": "仅更新备注",
            "totalAmount": 12.5,
        })

    @patch("mcp_server.tools.order_tools._generate_order_number", return_value="PO20261210001")
    @patch("mcp_server.tools.order_tools.datetime")
    def test_create_still_adds_order_defaults(self, mock_datetime, _mock_number):
        mock_datetime.now.return_value.strftime.return_value = "2026-12-10T14:00:00."
        mock_datetime.now.return_value.microsecond = 123000

        request_data = _prepare_request({"orderDetail": []}, add_create_defaults=True)

        self.assertEqual(request_data["orderNumber"], "PO20261210001")
        self.assertEqual(request_data["orderTime"], "2026-12-10T14:00:00.123")


if __name__ == "__main__":
    unittest.main()
