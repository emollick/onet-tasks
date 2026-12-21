"""Pricing rules for the monthly billing run.

Ported from modRating in the old Access database, with the 24-hour day rate
added (billing rules section 3).   K. Abebe, Nov 2026
"""
import math
from dataclasses import dataclass, field
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

LOCAL = ZoneInfo("America/New_York")


def to_local(stamp):
    """'2026-11-03T14:05:21Z' from the car -> Burlington time."""
    utc = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return utc.astimezone(LOCAL)


@dataclass
class Trip:
    trip_id: str
    member_no: str
    car: str
    start: datetime
    end: datetime
    miles: int

    @classmethod
    def from_row(cls, row):
        return cls(
            trip_id=row["trip_id"],
            member_no=row["member_no"],
            car=row["car"],
            start=to_local(row["start_utc"]),
            end=to_local(row["end_utc"]),
            miles=int(row["odo_end"]) - int(row["odo_start"]),
        )

    @property
    def period(self):
        """Trips are billed in the month they end."""
        return self.end.strftime("%Y-%m")


@dataclass
class Line:
    trip: Trip
    plan: str
    car_class: str
    quarters: int
    time_charge: float
    mileage_charge: float


@dataclass
class MemberCharges:
    """One driver's month."""
    lines: list = field(default_factory=list)
    time: float = 0.0
    mileage: float = 0.0
    discount: float = 0.0


def money(x):
    return round(x, 2)


def quarters_used(trip, minimum):
    """Quarter hours, part quarters rounded up, never less than the minimum."""
    seconds = (trip.end - trip.start).total_seconds()
    return max(minimum, math.ceil(seconds / 900))


def time_charge(quarters, rate):
    """Hourly price, with no 24 hours from the start costing more than the day rate."""
    days, rest = divmod(quarters, 96)
    return money(days * rate["day"] + min(rest * rate["hour"] / 4, rate["day"]))


def price_trip(trip, plan, car_class, card, minimum):
    rate = card["plans"][plan][car_class]
    q = quarters_used(trip, minimum)
    return Line(
        trip=trip,
        plan=plan,
        car_class=car_class,
        quarters=q,
        time_charge=time_charge(q, rate),
        mileage_charge=money(trip.miles * rate["mile"]),
    )


def add_up(lines, rule):
    """Totals for a driver, including the usage discount."""
    mc = MemberCharges(lines=lines)
    mc.time = money(sum(l.time_charge for l in lines))
    mc.mileage = money(sum(l.mileage_charge for l in lines))
    if mc.time > rule["over"]:
        mc.discount = money((mc.time - rule["over"]) * rule["rate"])
    return mc
