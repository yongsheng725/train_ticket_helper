import unittest

from ticket_helper.preferences import filter_candidates
from ticket_helper.models import TrainOption


class PreferenceFilteringTest(unittest.TestCase):
    def test_keeps_high_speed_second_class_only(self):
        options = [
            TrainOption("2026-05-01", "G1128", "北京南", "上海虹桥", "18:06", "21:26", "02:56", {"二等座": "有"}),
            TrainOption("2026-05-01", "G568", "北京南", "上海虹桥", "06:05", "08:34", "02:29", {"商务座": "1"}),
        ]

        result = filter_candidates(options)

        self.assertEqual([option.train_no for option in result], ["G1128"])

    def test_keeps_daytime_regular_hard_seat_but_not_no_seat(self):
        options = [
            TrainOption("2026-04-30", "T8302", "北京西", "上海", "12:01", "19:17", "07:16", {"无座": "有"}),
            TrainOption("2026-04-30", "K1236", "上海", "南京", "10:15", "10:46", "00:31", {"硬座": "10"}),
            TrainOption("2026-04-30", "K492", "上海", "南京", "10:34", "11:09", "00:35", {"软卧": "有"}),
        ]

        result = filter_candidates(options)

        self.assertEqual([option.train_no for option in result], ["K1236"])

    def test_keeps_night_regular_hard_sleeper_only(self):
        options = [
            TrainOption("2026-05-01", "K1", "北京西", "上海", "22:20", "06:10", "07:50", {"硬卧": "有"}),
            TrainOption("2026-05-01", "K2", "北京西", "上海", "22:20", "06:10", "07:50", {"硬座": "有"}),
            TrainOption("2026-05-01", "K3", "北京西", "上海", "22:20", "06:10", "07:50", {"无座": "有"}),
        ]

        result = filter_candidates(options)

        self.assertEqual([option.train_no for option in result], ["K1"])

    def test_excludes_midnight_departure_but_allows_midnight_arrival(self):
        options = [
            TrainOption("2026-05-01", "G1", "北京南", "上海虹桥", "06:59", "09:34", "02:35", {"二等座": "有"}),
            TrainOption("2026-05-01", "K1", "北京西", "上海", "22:20", "06:10", "07:50", {"硬卧": "有"}),
            TrainOption("2026-05-01", "G2", "北京南", "上海虹桥", "20:48", "23:11", "02:23", {"二等座": "有"}),
        ]

        result = filter_candidates(options)

        self.assertEqual([option.train_no for option in result], ["K1", "G2"])


if __name__ == "__main__":
    unittest.main()
