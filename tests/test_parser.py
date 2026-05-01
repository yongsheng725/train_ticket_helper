import unittest

from ticket_helper.parser import parse_left_ticket_results


class ParserTest(unittest.TestCase):
    def test_parses_left_ticket_fields_into_train_options(self):
        fields = [""] * 33
        fields[3] = "G1128"
        fields[6] = "VNP"
        fields[7] = "AOH"
        fields[8] = "18:06"
        fields[9] = "21:26"
        fields[10] = "03:20"
        fields[30] = "有"
        fields[31] = "无"
        fields[32] = "1"

        options = parse_left_ticket_results(["|".join(fields)], "2026-05-01", {"VNP": "北京南", "AOH": "上海虹桥"})

        self.assertEqual(options[0].train_no, "G1128")
        self.assertEqual(options[0].from_station, "北京南")
        self.assertEqual(options[0].to_station, "上海虹桥")
        self.assertEqual(options[0].seats, {"二等座": "有", "一等座": "无", "商务座": "1"})


if __name__ == "__main__":
    unittest.main()
