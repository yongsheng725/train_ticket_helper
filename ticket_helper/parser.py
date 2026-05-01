from ticket_helper.models import TrainOption

SEAT_FIELDS = {
    "商务座": 32,
    "一等座": 31,
    "二等座": 30,
    "软卧": 23,
    "硬卧": 28,
    "硬座": 29,
    "无座": 26,
}


def parse_left_ticket_results(results, travel_date, station_names):
    options = []
    for result in results:
        fields = result.split("|")
        if len(fields) < 33:
            continue
        seats = {seat: fields[index] for seat, index in SEAT_FIELDS.items() if fields[index]}
        options.append(
            TrainOption(
                travel_date,
                fields[3],
                station_names.get(fields[6], fields[6]),
                station_names.get(fields[7], fields[7]),
                fields[8],
                fields[9],
                fields[10],
                seats,
            )
        )
    return options
