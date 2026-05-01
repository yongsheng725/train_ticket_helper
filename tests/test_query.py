import unittest

from ticket_helper.query import build_query_routes


class QueryPlanTest(unittest.TestCase):
    def test_builds_routes_from_explicit_cli_values(self):
        routes = build_query_routes(["2026-01-01", "2026-01-02"], ["北京南", "北京西"], ["上海虹桥"])

        self.assertEqual(
            routes,
            [
                ("2026-01-01", "北京南", "上海虹桥"),
                ("2026-01-01", "北京西", "上海虹桥"),
                ("2026-01-02", "北京南", "上海虹桥"),
                ("2026-01-02", "北京西", "上海虹桥"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
