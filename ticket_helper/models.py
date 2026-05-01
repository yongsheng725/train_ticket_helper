from dataclasses import dataclass


@dataclass(frozen=True)
class TrainOption:
    date: str
    train_no: str
    from_station: str
    to_station: str
    depart_time: str
    arrive_time: str
    duration: str
    seats: dict[str, str]
