from ticket_helper.preferences import allowed_seats_for, has_ticket


def render_options(options):
    if not options:
        return "没有符合偏好的余票。"
    return "\n".join(_render_option(option) for option in options)


def _render_option(option):
    seats = [f"{seat}:{value}" for seat, value in option.seats.items() if seat in allowed_seats_for(option) and has_ticket(value)]
    return f"{option.date} {option.train_no} {option.from_station} -> {option.to_station} {option.depart_time}-{option.arrive_time} {'/'.join(seats)}"
