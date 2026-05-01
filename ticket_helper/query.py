import json
import time
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar

from ticket_helper.parser import parse_left_ticket_results

QUERY_ENDPOINTS = ("queryG", "query", "queryZ")
STATION_URL = "https://kyfw.12306.cn/otn/resources/js/framework/station_name.js"
INIT_URL = "https://kyfw.12306.cn/otn/leftTicket/init"
QUERY_BASE_URL = "https://kyfw.12306.cn/otn/leftTicket"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Referer": INIT_URL,
    "Accept": "application/json,text/plain,*/*",
}


def build_query_routes(travel_dates, from_stations, to_stations):
    return [(travel_date, from_station, to_station) for travel_date in travel_dates for from_station in from_stations for to_station in to_stations]


def fetch_options(travel_dates, from_stations, to_stations):
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))
    opener.open(urllib.request.Request(INIT_URL, headers=HEADERS), timeout=20).read()
    name_to_code, code_to_name = fetch_station_maps(opener)
    options = []
    for travel_date, from_station, to_station in build_query_routes(travel_dates, from_stations, to_stations):
        results = fetch_route_results(opener, travel_date, from_station, to_station, name_to_code)
        options.extend(parse_left_ticket_results(results, travel_date, code_to_name))
        time.sleep(0.2)
    return dedupe_options(options)


def dedupe_options(options):
    seen = set()
    result = []
    for option in options:
        key = (option.date, option.train_no, option.from_station, option.to_station, option.depart_time, option.arrive_time)
        if key in seen:
            continue
        seen.add(key)
        result.append(option)
    return result


def fetch_station_maps(opener):
    text = opener.open(urllib.request.Request(STATION_URL, headers=HEADERS), timeout=20).read().decode("utf-8", "ignore")
    name_to_code = {}
    code_to_name = {}
    for part in text.split("@"):
        fields = part.split("|")
        if len(fields) >= 3:
            name_to_code[fields[1]] = fields[2]
            code_to_name[fields[2]] = fields[1]
    return name_to_code, code_to_name


def fetch_route_results(opener, travel_date, from_station, to_station, station_codes):
    params = urllib.parse.urlencode(
        {
            "leftTicketDTO.train_date": travel_date,
            "leftTicketDTO.from_station": station_codes[from_station],
            "leftTicketDTO.to_station": station_codes[to_station],
            "purpose_codes": "ADULT",
        }
    )
    for endpoint in QUERY_ENDPOINTS:
        url = f"{QUERY_BASE_URL}/{endpoint}?{params}"
        try:
            response = opener.open(urllib.request.Request(url, headers=HEADERS), timeout=20).read().decode("utf-8", "ignore")
            payload = json.loads(response)
        except Exception:
            continue
        results = payload.get("data", {}).get("result")
        if payload.get("status") and results is not None:
            return results
    return []
