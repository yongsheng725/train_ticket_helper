import unittest

from ticket_helper.models import TrainOption
from ticket_helper.query import dedupe_options


class DedupeTest(unittest.TestCase):
    def test_dedupes_same_train_route_and_time(self):
        options = [
            TrainOption("2026-04-30", "T8302", "北京西", "上海", "12:01", "19:17", "07:16", {"无座": "有"}),
            TrainOption("2026-04-30", "T8302", "北京西", "上海", "12:01", "19:17", "07:16", {"无座": "有"}),
        ]

        result = dedupe_options(options)

        self.assertEqual(len(result), 1)


if __name__ == "__main__":
    unittest.main()
