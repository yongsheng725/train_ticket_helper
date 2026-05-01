import argparse
import time
from datetime import datetime, timedelta

from ticket_helper.models import TrainOption
from ticket_helper.preferences import filter_candidates
from ticket_helper.query import fetch_options
from ticket_helper.rendering import render_options

MIN_WATCH_INTERVAL = 300


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ticket-helper")
    subparsers = parser.add_subparsers(dest="command", required=True)
    search = subparsers.add_parser("search")
    _add_route_arguments(search)
    search.add_argument("--offline-sample", action="store_true")
    watch = subparsers.add_parser("watch")
    _add_route_arguments(watch)
    watch.add_argument("--offline-sample", action="store_true")
    watch.add_argument("--once", action="store_true")
    watch.add_argument("--interval", type=int, default=MIN_WATCH_INTERVAL)

    args = parser.parse_args(argv)
    if args.command == "search":
        _require_route_arguments(parser, args)
        print(_search(args), flush=True)
        return 0
    if args.command == "watch":
        if args.interval < MIN_WATCH_INTERVAL:
            print("watch interval must be at least 300 seconds")
            return 2
        _require_route_arguments(parser, args)
        while True:
            checked_at = datetime.now()
            print(f"checking at {checked_at:%Y-%m-%d %H:%M:%S}", flush=True)
            print(_search(args), flush=True)
            next_check = checked_at + timedelta(seconds=args.interval)
            print(f"next check {next_check:%Y-%m-%d %H:%M:%S}", flush=True)
            if args.once:
                return 0
            time.sleep(args.interval)
    return 1


def _add_route_arguments(parser):
    parser.add_argument("--date", action="append", dest="dates")
    parser.add_argument("--from", action="append", dest="from_stations")
    parser.add_argument("--to", action="append", dest="to_stations")


def _require_route_arguments(parser, args):
    if args.offline_sample:
        return
    if not args.dates or not args.from_stations or not args.to_stations:
        parser.error("search/watch require --date, --from, and --to unless --offline-sample is used")


def _search(args):
    options = _offline_sample() if args.offline_sample else fetch_options(args.dates, args.from_stations, args.to_stations)
    return render_options(filter_candidates(options))


def _offline_sample():
    return [
        TrainOption("2026-01-01", "G1234", "北京南", "上海虹桥", "08:00", "12:30", "04:30", {"二等座": "有", "商务座": "1"}),
        TrainOption("2026-01-01", "K123", "北京西", "上海", "10:00", "20:00", "10:00", {"硬座": "有", "软卧": "有"}),
        TrainOption("2026-01-01", "G5678", "北京南", "上海虹桥", "09:00", "13:30", "04:30", {"商务座": "1"}),
    ]
