HIGH_SPEED_PREFIXES = ("G", "D", "C")
DAYTIME_REGULAR_SEATS = {"硬座", "硬卧"}
NIGHT_REGULAR_SEATS = {"硬卧"}


def filter_candidates(options):
    return [option for option in options if is_candidate(option)]


def is_candidate(option):
    if _is_midnight_departure(option.depart_time):
        return False
    return _has_available_seat(option, allowed_seats_for(option))


def allowed_seats_for(option):
    if option.train_no.startswith(HIGH_SPEED_PREFIXES):
        return {"二等座"}
    return NIGHT_REGULAR_SEATS if _is_night_trip(option) else DAYTIME_REGULAR_SEATS


def has_ticket(value):
    return value not in ("", "无", "--", "*")


def _has_available_seat(option, allowed_seats):
    return any(seat in allowed_seats and has_ticket(value) for seat, value in option.seats.items())


def _is_midnight_departure(time_text):
    return int(time_text[:2]) < 7


def _is_night_trip(option):
    return int(option.depart_time[:2]) >= 20 or int(option.arrive_time[:2]) < 8
