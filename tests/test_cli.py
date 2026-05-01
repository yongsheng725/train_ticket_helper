import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from ticket_helper.cli import main


class CliTest(unittest.TestCase):
    def test_search_offline_sample_prints_filtered_options(self):
        output = io.StringIO()

        with redirect_stdout(output):
            exit_code = main(["search", "--offline-sample"])

        self.assertEqual(exit_code, 0)
        self.assertIn("G1234 北京南 -> 上海虹桥", output.getvalue())
        self.assertIn("K123 北京西 -> 上海", output.getvalue())
        self.assertNotIn("商务座", output.getvalue())

    def test_search_requires_route_arguments_without_offline_sample(self):
        with self.assertRaises(SystemExit) as raised:
            main(["search"])

        self.assertEqual(raised.exception.code, 2)

    def test_watch_rejects_intervals_under_five_minutes(self):
        output = io.StringIO()

        with redirect_stdout(output):
            exit_code = main(["watch", "--interval", "60", "--offline-sample", "--once"])

        self.assertEqual(exit_code, 2)
        self.assertIn("watch interval must be at least 300 seconds", output.getvalue())

    def test_watch_flushes_each_output(self):
        with patch("builtins.print") as fake_print:
            exit_code = main(["watch", "--offline-sample", "--once"])

        self.assertEqual(exit_code, 0)
        self.assertTrue(all(call.kwargs["flush"] for call in fake_print.call_args_list))

    def test_watch_prints_heartbeat(self):
        output = io.StringIO()

        with redirect_stdout(output):
            exit_code = main(["watch", "--offline-sample", "--once"])

        self.assertEqual(exit_code, 0)
        self.assertIn("checking at", output.getvalue())
        self.assertIn("next check", output.getvalue())


if __name__ == "__main__":
    unittest.main()
