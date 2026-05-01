import unittest

from ticket_helper.models import TrainOption
from ticket_helper.rendering import render_options


class RenderingTest(unittest.TestCase):
    def test_renders_only_matching_seats_for_each_option(self):
        options = [
            TrainOption("2026-05-01", "G1128", "北京南", "上海虹桥", "18:06", "21:26", "02:56", {"二等座": "有", "商务座": "1"}),
            TrainOption("2026-04-30", "T8302", "北京西", "上海", "12:01", "19:17", "07:16", {"硬座": "有", "软卧": "有"}),
        ]

        output = render_options(options)

        self.assertIn("2026-05-01 G1128 北京南 -> 上海虹桥 18:06-21:26 二等座:有", output)
        self.assertIn("2026-04-30 T8302 北京西 -> 上海 12:01-19:17 硬座:有", output)
        self.assertNotIn("商务座", output)
        self.assertNotIn("软卧", output)

    def test_hides_unavailable_allowed_seats(self):
        options = [
            TrainOption("2026-04-30", "T152", "北京西", "上海", "10:43", "18:10", "07:27", {"硬卧": "无", "硬座": "2", "无座": "1"}),
        ]

        output = render_options(options)

        self.assertIn("硬座:2", output)
        self.assertNotIn("无座", output)
        self.assertNotIn("硬卧", output)


if __name__ == "__main__":
    unittest.main()
