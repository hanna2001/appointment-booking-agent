from dataclasses import dataclass

@dataclass
class BookingRules:
    timezone: str = "India"
    workdays: set[int] = None
    day_start: str = "9:00"
    day_end: str = "17:00"
    lunch_start: str = "12:00"
    lunch_end: str = "13:00"
    duration_min: int = 30
    buffer_min: int = 5

def get_rules() -> BookingRules:
    return BookingRules(workdays={0,1,2,3,4,5})

