# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## controller.py

[Open the file](output/controller.py) · Python code, 76 KB

```
"""
controller.py    Bus charging controller, Antioch Pike Garage, HVTA
                 Caney Fork Electric Company, Job 25-1187
                 Python 3.9 or later, standard library only.

The charger gateway calls Controller.step() every 5 seconds with the latest
readings. step() returns a power limit for every dispenser, any fault resets,
and any messages for the dispatch alert screen.

What one step does, in order:

  1. read      Work out which readings can be trusted. The gateway keeps serving
               the last record it got, so a dead meter or charger looks alive
               unless its time stamp is checked.
  2. measure   Building load = main meter minus what the chargers are drawing.
               With no meter, use the highest load on record for that hour.
  3. faults    Reset the faults that clear by themselves. Never the unsafe ones.
  4. plan      Every 5 minutes play the rest of the night forward and check that
               every block goes out. If not, or if it could be done cheaper, look
               for a better plan: the order, which blocks get a diesel, and the
               demand ceiling. See Controller.make_plan() and Planner.search().
  5. allocate  Share out the power that is free right now in the plan's order.
               The breaker limits are applied here, on every step, no matter
               what the plan says. See Room and allocate().
  6. tell      Messages for dispatch: bus, block, what to do.
  7. save      Memory goes to state_dir/state.json so a restart can carry on.

Files it writes in state_dir: state.json (memory; its age also shows whether the
program is alive, it is rewritten every minute), history.csv (messages, plans and
what each bus left with), errors.txt (program faults, for IT).

Rules that must survive any future change:

  * Main and panel amps come first. Nothing else may override them.
  * Never set a bus that still needs charge to 0 for 15 minutes. It goes to
    sleep and only a person can wake it (Voltara manual 2.2).
  * Always send a limit to every dispenser, 0 if empty. A dispenser that hears
    nothing changes itself to the fallback power (manual 3).
  * E18, E31 and E40 are never reset from here. Someone has to look first.

All settings are in site_config.json. Times inside the program are seconds.
"""
import csv
import datetime as dt
import json
import math
import os
import random
import traceback

# ---- Fixed by the equipment or by the way this program works ---------------
STALE_AFTER = 20            # s without a new record before we stop trusting it
PLAN_EVERY = 300            # s between plans
SEARCH_EVERY = 1800         # s between searches for a cheaper plan
TRIES_PER_STEP = 15         # plans tried on one step while searching
PLAN_STEP = 600             # s, time step when playing the night forward
PAUSE_LIMIT = 600           # s, longest pause for a bus we need (it sleeps at 900)
RUN_BETWEEN_PAUSES = 180    # s a bus runs before it can be paused again
SLEEP_AFTER = 900           # s, vehicle sleep timer, manual 2.2
CUSHION = 120               # s before pullout by which the planner wants a bus done
HANDSHAKE = 45              # s from first limit to current, manual 2.1
A_POINT_OR_TWO = 8          # kWh short in all. Not worth giving up a block for
WORTH_IMPROVING = 250       # kWh short. More than this, reordering will not fix it
START_KW = 40               # do not open a new session for less than this
STARTED_BONUS = 2700        # s of extra urgency for a session already running
NO_TIME_LEFT = 600          # s. A bus with less time to spare than this goes first
TOO_LATE = -300             # s. Less than this and no plan can get it ready
IDLE_KW, IDLE_A = 0.15, 0.2 # each dispenser not charging
WAIT_BEFORE_RESET = {"E07": (30, 60, 300),      # handshake timeout, one-off
                     "E12": (60, 120, 300),     # supply dip
                     "E04": (720, 900, 1200)}   # too hot, cools in 10 min
PLAIN_FAULT = {"E04": "it overheated",
               "E07": "it cannot start a charge on this bus",
               "E12": "its supply voltage dipped",
               "E18": "its power contactor is not working properly",
               "E31": "it found an electrical leak to ground",
               "E40": "its emergency stop was pressed"}


# ---- Time and number helpers ------------------------------------------------
EPOCH = dt.datetime(2000, 1, 1)


def seconds(text):
    """'2026-04-28T21:14:05' -> seconds. Local time, no time zone."""
    return (dt.datetime.fromisoformat(text) - EPOCH).total_seconds()


def service_time(day, clock):
    """Service-day time to seconds. '25:22' is 1:22 am on the next calendar day."""
    hour, minute = [int(x) for x in clock.split(":")[:2]]
    return seconds(day) + hour * 3600 + minute * 60


def clock(t):
    """Seconds -> '4:15 AM', for messages."""
    return (EPOCH + dt.timedelta(seconds=t)).strftime("%I:%M %p").lstrip("0")


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


# ---- Charger electrical model, manual table 1.1 -----------------------------
def ac_kw(dc):
    return 1.042 * dc + 1.5 if dc > 0 else IDLE_KW


def power_factor(dc):
    return 0.985 if dc >= 60 else 0.96 if dc >= 30 else 0.92


def ac_amps(dc, volts):
    return ac_kw(dc) / power_factor(dc) * 1000 / (math.sqrt(3) * volts) if dc > 0 else IDLE_A


def dc_for_amps(amps, volts):
    """Most DC kW one dispenser can deliver on this many AC amps."""
    for pf, top in ((0.985, 180.0), (0.96, 59.9), (0.92, 29.9)):
        dc = (amps * math.sqrt(3) * volts / 1000 * pf - 1.5) / 1.042
        if dc >= {0.985: 60, 0.96: 30, 0.92: 0}[pf]:
            return min(dc, top)
    return 0.0


class Curve:
    """Charge curve of one bus model: what it accepts, and how long that takes."""

    def __init__(self, points):
        self.points = points
        self.cumulative = [0.0]         # hours per usable kWh from 0 % to n %
        for pct in range(100):
            self.cumulative.append(self.cumulative[-1] + 0.01 / self.accepts(pct + 0.5))

    def accepts(self, soc):
        for (s1, k1), (s2, k2) in zip(self.points, self.points[1:]):
            if soc <= s2:
                return k1 + (k2 - k1) * (soc - s1) / (s2 - s1)
        return self.points[-1][1]

    def _hours_from_zero(self, soc):
        soc = max(0.0, min(100.0, soc))
        n = min(99, int(soc))
        return self.cumulative[n] + (self.cumulative[n + 1] - self.cumulative[n]) * (soc - n)

    def hours(self, soc, target, kwh):
        """Hours from soc to target at the most the bus will accept."""
        return max(0.0, self._hours_from_zero(target) - self._hours_from_zero(soc)) * kwh


# ---- What the planner knows about one bus -----------------------------------
class Bus:
    """One bus, connected or still expected. The planner works on copies."""

    def __init__(self, number, dispenser, curve, kwh):
        self.number = number
        self.dispenser = dispenser
        self.cabinet = (int(dispenser[1:]) + 1) // 2
        self.panel = None
        self.curve = curve
        self.kwh = kwh
        self.block = None
        self.diesel_ok = False
        self.block_pct = 0.0        # % of battery the block uses at P90
        self.must = 90.0            # % it must have to run its block
        self.need = 90              # the same, rounded up: where we stop charging
        self.goal = 90              # % we would like it to have
        self.leave = 0.0
        self.eta = 0.0              # from dispatch
        self.arrive = 0.0           # when it is, was or should be plugged in
        self.connected = False
        self.soc = 0.0
        self.derate = 1.0           # below 1 if it accepts less than its curve
        self.accepts_now = None     # kW, from the charger
        self.started = False        # session open
        self.asleep = False
        self.stuck = False          # charger has a fault
        self.stuck_until = None     # when the fault should have cleared
        self.lost_kw = None         # set when we have no contact: what it may draw
        self.paused_for = 0.0       # s
        self.must_run = False       # close to the sleep limit, do not pause
        self.hours = None           # planner only: length of this time step

    def copy(self):
        twin = Bus.__new__(Bus)
        twin.__dict__.update(self.__dict__)
        return twin

    def wants(self, target):
        """Most DC kW worth giving it now. 15 is the least a charger can run at."""
        accepts = self.curve.accepts(self.soc) * self.derate
        if self.accepts_now is not None:
            accepts = self.accepts_now + 1
        if self.hours:              # playing forward: no more than finishes the job
            accepts = min(accepts, (target - self.soc + 0.1) * self.kwh / 100 / self.hours)
        return max(15.0, accepts)

    def spare_time(self, target, now):
        """Seconds it could wait and still reach target by pullout."""
        hours = self.curve.hours(self.soc, target, self.kwh) / self.derate
        return self.leave - max(now, self.arrive) - hours * 3600

    def cushion(self, now):
        """Seconds before pullout by which the planner wants it done. Small surprises
        even out over a night but not in the last three hours. It shrinks to nothing
        as pullout comes."""
        left = self.leave - now
        return min(CUSHION, max(0, left) / 15) if left < 3 * 3600 else 0


class Plan:
    """How to charge for the rest of the night.

    mode      "fill"   take each bus to its goal, most urgent first
              "needs"  block needs first, then goals, keeping every bus awake
              "lean"   block needs first. A bus that has what its block needs may
                       be switched off for good to free power for the others
    ceiling   billed half-hour kW to stay under
    diesel    buses that get power last, because a diesel will cover the block or
              because the block cannot be saved
    released  the ones among them dispatch has been told for certain. Only these
              may be allowed to go to sleep
    push      {bus number: seconds} moved up (or down) the queue by improve()
    """

    def __init__(self, mode, ceiling, diesel=(), released=(), push=None):
        self.mode, self.ceiling = mode, ceiling
        self.diesel, self.released = frozenset(diesel), frozenset(released)
        self.push = dict(push or {})

    def but(self, **changes):
        """A copy with some items changed."""
        return Plan(**{**self.__dict__, **changes})

    def rank_and_target(self, bus):
        if bus.number in self.diesel:
            return 2, bus.goal
        if self.mode == "fill":
            return 0, bus.goal
        return (0, bus.need) if bus.soc < bus.need else (1, bus.goal)

    def keeps_awake(self, bus):
        if bus.number in self.diesel:
            return bus.number not in self.released
        return self.mode != "lean" or bus.soc < bus.need


class Room:
    """Power still free in each place that has a limit. Every grant goes through
    here, so no combination of buses can add up to more than a breaker allows."""

    def __init__(self, main_a, panel_a, kw, volts, cabinet_dc):
        self.main_a, self.panel_a, self.kw = main_a, dict(panel_a), kw
        self.volts, self.cabinet_dc = volts, cabinet_dc
        self.cabinet = {}

    def most(self, bus, have, want, ignore_kw=False):
        """Most DC kW this dispenser could have, counting what it has already."""
        amps = min(self.main_a, self.panel_a[bus.panel]) + ac_amps(have, self.volts)
        dc = min(want, dc_for_amps(amps, self.volts),
                 self.cabinet_dc - self.cabinet.get(bus.cabinet, 0.0) + have)
        if not ignore_kw:
            dc = min(dc, (self.kw + ac_kw(have) - 1.5) / 1.042)
        return dc

    def take(self, bus, have, get):
        amps = ac_amps(get, self.volts) - ac_amps(have, self.volts)
        self.main_a -= amps
        self.panel_a[bus.panel] -= amps
        self.kw -= ac_kw(get) - ac_kw(have)
        self.cabinet[bus.cabinet] = self.cabinet.get(bus.cabinet, 0.0) + get - have


def allocate(buses, room, plan, now, min_kw):
    """Share out the free power. Returns {bus number: DC kW}.

    Used both for the real limits and for playing the night forward, so the
    plan and what then happens follow the same rules."""
    ranked = []
    for bus in buses:
        if bus.stuck or bus.asleep or bus.lost_kw is not None or bus.soc >= bus.goal:
            continue
        rank, target = plan.rank_and_target(bus)
        spare = bus.spare_time(target, now)
        urgency = spare - plan.push.get(bus.number, 0) - (STARTED_BONUS if bus.started else 0)
        if TOO_LATE < spare < NO_TIME_LEFT:     # must charge flat out from now on
            urgency = min(urgency, spare - 86400)
        ranked.append((rank, urgency, bus.number, bus, target))
    ranked.sort(key=lambda item: item[:3])
    queue = [item[3] for item in ranked]
    want = {item[2]: item[3].wants(item[4]) for item in ranked}
    power = {bus.number: 0.0 for bus in queue}

    # First the least power that keeps open sessions awake. If even that does not
    # fit, the least urgent are paused, and must_run brings them back in turn.
    for bus in sorted(queue, key=lambda b: not b.must_run):
        if bus.started and plan.keeps_awake(bus):
            if room.most(bus, 0.0, min_kw, ignore_kw=bus.must_run) >= min_kw:
                room.take(bus, 0.0, min_kw)
                power[bus.number] = min_kw

    # Then everything that is left, most urgent first.
    for bus in queue:
        have = power[bus.number]
        get = room.most(bus, have, want[bus.number])
        least = min_kw if bus.started else min(START_KW, want[bus.number])
        if get > have and get >= least:
            room.take(bus, have, get)
            power[bus.number] = get
    return power


class Night:
    """Everything the planner needs to know, as it is at this moment."""

    def __init__(self, now, buses, volts, building, lost_cause, cushion=True):
        self.now, self.buses, self.volts = now, buses, volts
        self.building = building        # function (now, t) -> building amps, kW
        self.lost_cause = lost_cause    # bus numbers no plan can get ready
        self.cushion = cushion          # plan to be done a little before pullout


class Planner:
    """Looks for the best way to charge by playing the rest of the night forward."""

    def __init__(self, config, main_set_a, panel_set_a, min_kw, fallback_kw):
        self.cfg = config
        self.main_set_a, self.panel_set_a = main_set_a, panel_set_a
        self.min_kw, self.fallback_kw = min_kw, fallback_kw
        self.budget_kw = config["demand"]["budget_kw"]
        self.searches = 0

    def forecast(self, night, plan):
        """Play the rest of the night forward under a plan.
        Returns {bus number: [(time, soc), ...]}, the last entry at its pullout."""
        now, sims = night.now, [b.copy() for b in night.buses]
        for bus in sims:
            bus.must_run = False
            bus.accepts_now = None
            if bus.stuck and bus.stuck_until is not None:
                bus.stuck, bus.started, bus.arrive = False, False, bus.stuck_until
            bus.done_by = bus.leave - (bus.cushion(now) if night.cushion else 0)
        track = {b.number: [(now, b.soc)] for b in sims}
        ceiling = plan.ceiling - self.cfg["demand"]["margin_kw"]
        cabinet_dc = self.cfg["electrical"]["cabinet_dc_kw"]
        end = max([b.leave for b in sims], default=now)
        t = now if any(b.connected for b in sims) else max(now, min([b.arrive for b in sims], default=now))
        while t < end:
            here = []
            for bus in sims:
                first = bus.arrive if bus.started else bus.arrive + HANDSHAKE
                bus.hours = (min(t + PLAN_STEP, bus.done_by) - max(t, first)) / 3600
                if bus.hours > 0:
                    here.append(bus)
            amps, kw = night.building(now, t + PLAN_STEP / 2)
            room = Room(self.main_set_a - amps - 3, {p: self.panel_set_a - 2 for p in
                        self.cfg["electrical"]["panels"]}, ceiling - kw - 2.4, night.volts, cabinet_dc)
            for bus in here:
                if bus.lost_kw is not None and bus.soc < 100:
                    room.take(bus, 0.0, self.fallback_kw)
            power = allocate(here, room, plan, t, self.min_kw)
            for bus in here:
                kw = power.get(bus.number, 0.0)
                if bus.lost_kw is not None:
                    kw = self.fallback_kw
                if kw > 0:
                    before = bus.curve.accepts(bus.soc) * bus.derate
                    after = bus.curve.accepts(bus.soc + 100 * min(kw, before) * bus.hours / bus.kwh)
                    bus.soc = min(100.0, bus.soc + 100 * bus.hours / bus.kwh
                                  * min(kw, (before + after * bus.derate) / 2))
                    bus.started, bus.paused_for = True, 0.0
                elif bus.started:
                    bus.paused_for += PLAN_STEP
                    bus.asleep = bus.asleep or bus.paused_for > SLEEP_AFTER
                track[bus.number].append((min(t + PLAN_STEP, bus.leave), bus.soc))
            t += PLAN_STEP
        return track

    def kwh_short(self, buses, plan, track, margin=0.0):
        """kWh by which each bus misses what its block needs. {} is a good plan.
        Buses whose block goes to a diesel are left out."""
        short = {}
        for bus in buses:
            missing = min(bus.goal, bus.must + margin) - track[bus.number][-1][1]
            if bus.block and bus.number not in plan.diesel and missing > 0:
                short[bus.number] = missing * bus.kwh / 100
        return short

    def hopeless(self, now, buses):
        """Buses that cannot be ready under any plan, for example with a dead
        charger. They get power last, so that they do not pull others down."""
        out = set()
        for bus in buses:
            if bus.lost_kw is not None or bus.asleep or (bus.stuck and bus.stuck_until is None):
                hours = (bus.leave - max(now, bus.arrive)) / 3600
                gain = 100 * bus.lost_kw * hours / bus.kwh if bus.lost_kw else 0
                if bus.soc + gain < bus.must:
                    out.add(bus.number)
            elif bus.soc < bus.must and bus.spare_time(bus.must, now) < TOO_LATE:
                out.add(bus.number)
        return out

    def blocks_lost(self, buses, plan, diesels):
        """Blocks in the plan's diesel list that no diesel is there to cover."""
        coverable = sum(b.diesel_ok for b in buses if b.number in plan.diesel)
        return len(plan.diesel) - coverable + max(0, coverable - diesels)

    def cost(self, buses, plan, diesels):
        """What a plan costs HVTA, worst item first. The order of the last two is the
        diesels_before_budget setting."""
        over, used = plan.ceiling - self.budget_kw, len(plan.diesel)
        if not self.cfg["demand"]["diesels_before_budget"]:
            over, used = used, over
        return self.blocks_lost(buses, plan, diesels), over, used

    def judge(self, night, plan, margin=0.0):
        """Play one plan. Returns Result. missing is kWh short on blocks that could
        still be saved. 0 means every block goes out."""
        track = self.forecast(night, plan)
        short = self.kwh_short(night.buses, plan, track, margin)
        missing = sum(kwh for number, kwh in short.items() if number not in night.lost_cause)
        below_goal = sum(max(0.0, b.goal - track[b.number][-1][1]) for b in night.buses)
        return Result(round(missing, 1), round(below_goal, 1), plan, track)

    def best_mode(self, night, plan, margin=0.0, modes=("fill", "needs", "lean")):
        return min((self.judge(night, plan.but(mode=m), margin) for m in modes),
                   key=lambda r: (r.missing, r.below_goal))

    def improve(self, night, result, tries, margin, dice):
        """Move one bus at a time up or down the queue and play the night again. Keep
        the change if it helps. Simple, and it gets within a few percent of the
        mathematical best."""
        movable = sorted(b.number for b in night.buses if b.number not in result.plan.diesel)
        for _ in range(tries):
            if result.missing <= 0 or result.missing > WORTH_IMPROVING or not movable:
                break
            push = dict(result.plan.push)
            bus = dice.choice(movable)
            push[bus] = push.get(bus, 0) + dice.choice((-5400, -1800, 1800, 5400))
            new = self.judge(night, result.plan.but(push=push), margin)
            if (new.missing, new.below_goal) <= (result.missing, result.below_goal):
                result = new
            yield                   # pause here, see Controller.continue_search()
        return result

    def search(self, night, present, no_choice, diesels):
        """Look for a plan that gets every block out at the least cost:

          1. everyone on electric, inside the demand budget
          2. inside the budget, one block on a diesel, then two
          3. over the budget, by as little as gets every block out
          4. on a very bad night, give up the fewest blocks that saves the rest

        With diesels_before_budget false, 3 is tried before 2. If the present plan
        works, only cheaper ones are tried. diesels is how many are left, and
        no_choice the buses that take one in any case. Returns a Result, or None if
        nothing better turned up.

        This is a generator. It yields often, so that the work can be spread over
        many steps and the chargers never wait for it."""
        self.searches += 1
        dice = random.Random(self.searches)         # numbered, so a run can be repeated
        buses = night.buses
        blank = present.plan.but(mode="lean", diesel=no_choice, ceiling=self.budget_kw, push={})
        limit = self.cost(buses, present.plan, diesels) if present.missing <= 0 else None
        # In a rescue, aim one point high so the next small surprise does not undo it.
        # Taking back a diesel that dispatch may have been told about needs 2 points.
        rescue = limit is None or limit[0] > self.blocks_lost(buses, blank, diesels)
        safe = 1.0 if rescue else 2.0
        best = present

        def too_dear(plan):
            return limit is not None and self.cost(buses, plan, diesels) >= limit

        if limit is None:                           # first try to rescue the present plan
            result = yield from self.improve(night, self.judge(night, present.plan, safe), 150, safe, dice)
            best = self.judge(night, result.plan)
            if best.missing <= 0:
                return best

        def polish(result, tries):
            """improve() with the margin, then say how it does without (rescue only)."""
            result = yield from self.improve(night, result, tries, safe, dice)
            return self.judge(night, result.plan) if rescue else result

        def electric_only():
            return (yield from polish(self.best_mode(night, blank, safe), 100))

        diesels_first = self.cfg["demand"]["diesels_before_budget"]

        def with_diesels():
            """Every block that can take a diesel, then pairs built on the best three.
            If the budget gives way before a second diesel, try that after the first."""
            nonlocal starts
            ranked = []
            choices = sorted(b.number for b in buses if b.block and b.diesel_ok
                             and b.number not in no_choice)
            spoken_for = sum(b.diesel_ok for b in buses if b.number in no_choice)
            for _ in range(diesels - spoken_for):
                tried = {}
                for start in starts:
                    for number in choices:
                        plan = blank.but(diesel=start | {number})
                        if number in start or plan.diesel in tried or too_dear(plan):
                            continue
                        tried[plan.diesel] = self.judge(night, plan, safe)
                        yield
                ranked = sorted(tried.values(), key=lambda r: (r.missing, sorted(r.plan.diesel)))[:3]
                for result in ranked:
                    result = yield from polish(result, 150)
                    if result.missing <= 0:
                        return result
                starts = [r.plan.diesel for r in ranked] or starts
                for start in [] if diesels_first else starts:
                    result = yield from over_budget(start)
                    if result is not None:
                        return result
            return ranked[0] if ranked else None

        def over_budget(diesel):
            """Lowest ceiling, in 10 kW steps, that gets every block out."""
            low, high, found = self.budget_kw, self.cfg["demand"]["highest_kw"], None
            if not rescue:
                high = min(high, present.plan.ceiling)
            while high - low > 10:
                middle = (low + high) // 20 * 10
                result = self.judge(night, blank.but(diesel=diesel, ceiling=middle))
                result = yield from self.improve(night, result, 60, 0.0, dice)
                if result.missing <= 0:
                    high, found = middle, result
                else:
                    low = middle
            return found

        def without_cushion():
            """Do not give up a block for the planner's cushion or for a point or two."""
            night.cushion = False
            result = self.judge(night, best.plan)
            if result.missing > 0:
                result = (yield from over_budget(given_last)) or result
            if result.missing <= A_POINT_OR_TWO:
                result.missing = 0.0
            return result

        def give_up_some():
            """Not every block can be saved. Charging them all a little would lose them
            all, so give power last to one bus after another until the rest make it."""
            given_up, highest = given_last, self.cfg["demand"]["highest_kw"]
            for _ in range(len(buses)):
                options = []
                for bus in buses:
                    if bus.block and bus.number not in given_up and bus.number not in night.lost_cause:
                        options.append(self.judge(night, blank.but(
                            diesel=given_up | {bus.number}, ceiling=highest)))
                        yield
                if not options:
                    return None
                can_take_diesel = {b.number for b in buses if b.diesel_ok}
                result = min(options, key=lambda r: (
                    r.missing, len(r.plan.diesel - can_take_diesel), r.below_goal))
                result = yield from self.improve(night, result, 60, 0.0, dice)
                given_up = result.plan.diesel
                if result.missing <= 0:
                    return (yield from over_budget(given_up)) or result
            return None

        starts = [frozenset(no_choice)]
        stages = [electric_only, with_diesels, lambda: over_budget(starts[0])]
        if not diesels_first:
            stages.insert(1, stages[2])
        if rescue:
            # Stay with the choice already made. Changing which bus gets power last
            # half way through the night can lose both.
            given_last = present.plan.diesel | no_choice
            stages += [lambda: over_budget(given_last), without_cushion, give_up_some]
        for stage in stages:
            result = yield from stage()
            if result is None:
                continue
            if result.missing <= 0 and not too_dear(result.plan):
                return result
            if limit is None and result.missing < best.missing - 5:
                best = result
        return best if limit is None else None


class Result:
    """How one plan turned out when the night was played forward."""

    def __init__(self, missing, below_goal, plan, track):
        self.missing = missing          # kWh short on blocks that could be saved
        self.below_goal = below_goal    # sum of % below the 90 % goal
        self.plan = plan
        self.track = track              # {bus: [(time, soc), ...]}, last is at pullout


# =============================================================================
class Controller:

    def __init__(self, config, state_dir):
        self.cfg = config
        self.state_file = os.path.join(state_dir, "state.json")
        self.history_file = os.path.join(state_dir, "history.csv")
        self.error_file = os.path.join(state_dir, "errors.txt")

        e, d = config["electrical"], config["demand"]
        self.main_set_a = e["main_limit_a"] - e["main_margin_a"]
        self.panel_set_a = e["panel_limit_a"] - e["panel_margin_a"]
        self.min_kw = float(e["dispenser_min_kw"])
        self.panel_of = {name: p for p, names in e["panels"].items() for name in names}
        self.budget_kw = d["budget_kw"]
        self.fallback_kw = float(config["charger_settings"]["fallback_kw"])
        self.watchdog_s = float(config["charger_settings"]["watchdog_s"])
        self.curves = {m: Curve(v["curve"]) for m, v in config["models"].items()}
        self.planner = Planner(config, self.main_set_a, self.panel_set_a, self.min_kw, self.fallback_kw)

        # Short memory, rebuilt within a minute of a restart
        self.last_now = None
        self.record_times = {}      # record name -> (ts, when it last changed)
        self.recent_load = []       # (time, building amps, building kW)
        self.recent_limits = {}     # dispenser -> last few limits sent
        self.plan = Plan("fill", self.budget_kw)
        self.forecast_now = {}
        self.next_plan = self.next_search = 0.0
        self.search = None          # a search in progress
        self.failing_since = None   # since when no plan gets every block out
        self.next_save = 0.0
        self.alerts = []
        self.last_error_hour = None
        self.lost_kw = 0.0          # AC kW the lost chargers may be drawing
        self.no_meter_since = None
        self.were_here = {}
        self.lost_cause = set()     # buses that no plan can get ready

        # Long memory, kept in state.json
        self.memory = {"saved_at": None, "half_start": None, "half_kwh": 0.0, "half_guessed": False,
                       "half_at": 0.0, "last_kw": None, "building": None, "paused": {}, "resumed": {},
                       "faults": {}, "diesel_fixed": [], "plan": None, "over_budget": None,
                       "told": {}, "short_count": {}}
        self.load_memory()

    # ---- entry point ---------------------------------------------------------
    def step(self, readings):
        """Called by the gateway every 5 s. Must always return something safe."""
        self.alerts = []
        try:
            limits, resets = self.run_step(readings)
        except Exception:
            limits, resets = self.safe_answer(readings), []
        return {"limits": limits, "resets": resets, "alerts": self.alerts}

    def safe_answer(self, readings):
        """Something in this program failed. Give every charger the fallback power,
        which is safe at any building load, and keep trying on the next step."""
        if self.log_error(readings.get("now", "")):
            self.alerts.append(dict(
                code="CHARGING SLOWED", bus="", dispenser="",
                text="The charging software has a problem. All buses are charging slowly "
                     "and safely, and some will not be ready. Call Caney Fork Electric now, "
                     "and check each bus's charge before pullout."))
        return {name: self.fallback_kw for name in self.panel_of}

    def log_error(self, now_text):
        """Write the fault to errors.txt, at most once an hour. True if written."""
        if now_text[:13] == self.last_error_hour:
            return False
        self.last_error_hour = now_text[:13]
        try:
            with open(self.error_file, "a", encoding="utf-8") as f:
                f.write(f"{now_text}\n{traceback.format_exc()}\n")
        except OSError:
            pass
        return True

    def carry_on(self, readings, job, *args):
        """Run a job the chargers can do without. If it fails, charging goes on."""
        try:
            job(*args)
        except Exception:
            self.search = None
            self.log_error(readings["now"])

    def run_step(self, readings):
        now = seconds(readings["now"])
        if self.last_now is not None and now < self.last_now:
            # Clock set back (daylight saving, or IT). Timers would hang.
            self.next_plan = self.next_search = self.next_save = 0.0
            self.search = self.failing_since = None
            self.record_times = {}
            self.memory["paused"], self.memory["resumed"] = {}, {}
        if self.last_now is None and self.memory["saved_at"] is not None:
            self.note_restart(now)
        self.last_now = now

        # A dispenser with no record at all is treated like one that has gone silent.
        dispensers = {name: readings["dispensers"].get(name) or {} for name in self.panel_of}
        lost = self.find_lost(now, dispensers)
        meter = self.good_meter(now, readings.get("meter") or {}, dispensers, lost)
        volts = meter["vll"] if meter else self.cfg["electrical"]["volts_if_unknown"]
        self.measure_building(now, meter, dispensers, lost, volts)
        resets = self.handle_faults(now, dispensers, lost, meter)
        buses = self.list_buses(now, readings.get("dispatch") or [], dispensers, lost)

        if now >= self.next_plan:
            self.next_plan = now + PLAN_EVERY
            self.carry_on(readings, self.make_plan, now, buses, volts)
            self.carry_on(readings, self.check_lanes, now, buses, volts)
        elif buses:
            self.carry_on(readings, self.continue_search, now, buses, volts)

        room = self.room_now(now, meter, dispensers, lost, volts, buses)
        here = [b for b in buses if b.connected]
        power = allocate(here, room, self.plan, now, self.min_kw)
        limits = self.to_limits(now, here, power, dispensers, lost)

        self.track_half_hour(now, meter, power)
        self.carry_on(readings, self.tell_about_equipment, now, meter, lost, dispensers, buses)
        self.carry_on(readings, self.tell_about_buses, now, buses)
        self.carry_on(readings, self.note_departures, now, buses)
        if now >= self.next_save:
            self.save_memory(now)
        return limits, resets

    # ---- 1. which readings can be trusted --------------------------------------
    def age(self, name, ts, now):
        """Seconds since this record last changed. Compares the record with its own
        last value, so a clock that has drifted does not matter."""
        seen = self.record_times.get(name)
        if seen is None:
            fresh = ts is not None and abs(now - seconds(ts)) <= STALE_AFTER
            since = now if fresh else (seconds(ts) if ts and seconds(ts) < now
                                       else now - STALE_AFTER - 1)
            seen = self.record_times[name] = (ts, since)
        elif seen[0] != ts:
            seen = self.record_times[name] = (ts, now)
        return now - seen[1]

    def find_lost(self, now, dispensers):
        """Dispensers we cannot steer, with the most each may be drawing (DC kW).

        Lost means the record stopped changing, or the charger reports a limit
        higher than anything we sent lately. It holds its last limit until its
        watchdog runs out, then goes to the fallback power by itself."""
        lost = {}
        for name, rec in dispensers.items():
            age = self.age(name, rec.get("ts"), now)
            limit = rec.get("limit_kw") or 0.0
            sent = self.recent_limits.get(name, [])
            ignores_us = (len(sent) >= 4 and limit > max(sent) + 1
                          and rec.get("state") != "VACANT")
            if age > STALE_AFTER:
                settled = age > self.watchdog_s + STALE_AFTER
                lost[name] = self.fallback_kw if settled else max(limit, self.fallback_kw)
            elif ignores_us:
                lost[name] = max(limit, self.fallback_kw)
        return lost

    def good_meter(self, now, meter, dispensers, lost):
        """The meter record if it is fresh and makes sense, otherwise None."""
        good = self.check_meter(now, meter, dispensers, lost)
        self.no_meter_since = None if good else self.no_meter_since or now
        return meter if good else None

    def check_meter(self, now, meter, dispensers, lost):
        if self.age("meter", meter.get("ts"), now) > STALE_AFTER:
            return False
        if not all(is_number(meter.get(k)) for k in ("ia", "ib", "ic", "vll", "kw")):
            return False
        # Less than the chargers alone, or an impossible voltage: do not believe it.
        charging = sum(ac_kw(r.get("dc_kw") or 0.0) for n, r in dispensers.items() if n not in lost)
        return (380 <= meter["vll"] <= 530 and meter["kw"] >= 0.6 * charging
                and max(meter["ia"], meter["ib"], meter["ic"]) >= 20)

    # ---- 2. building load ------------------------------------------------------
    def on_record(self, now):
        """The building-load row in site_config.json for this hour: worst amps, worst
        kW, then the busiest night's average kW and amps."""
        hour = (EPOCH + dt.timedelta(seconds=now)).hour
        return self.cfg["building_load"][f"{hour:02d}"]

    def measure_building(self, now, meter, dispensers, lost, volts):
        """Building amps (highest phase) and kW. The chargers load all three phases
        alike, so the highest building phase is the one that limits.

        A lost charger cannot be subtracted, so its draw stays in this figure."""
        if meter:
            known = [r.get("dc_kw") or 0.0 for n, r in dispensers.items() if n not in lost]
            amps = max(meter["ia"], meter["ib"], meter["ic"]) - sum(ac_amps(k, volts) for k in known)
            kw = meter["kw"] - sum(ac_kw(k) for k in known)
            self.recent_load = [x for x in self.recent_load if now - 1800 < x[0] <= now]
            self.recent_load.append((now, max(0.0, amps), max(0.0, kw)))
            if not lost:            # kept for the first hours after a meter loss
                self.memory["building"] = [max(x[1] for x in self.recent_load),
                                           max(x[2] for x in self.recent_load), now]

    def worst_building(self, t):
        """Building (amps, kW) to assume at time t when there is no meter: the highest
        on record, or what was last measured if that is more and not two hours old."""
        amps, kw = self.on_record(t)[:2]
        last = self.memory["building"]
        if last and 0 <= t - last[2] < 7200:
            amps, kw = max(amps, last[0]), max(kw, last[1])
        return amps, kw

    def room_now(self, now, meter, dispensers, lost, volts, buses):
        """Power free for the chargers this second, after building load and after
        the chargers we cannot steer."""
        lost_a = {name: ac_amps(kw, volts) for name, kw in lost.items()
                  if dispensers[name].get("state") not in ("FAULTED", "ASLEEP")}
        self.lost_kw = sum(ac_kw(lost[b.dispenser]) for b in buses if b.dispenser in lost_a
                           and b.arrive <= now and b.soc < 100)
        if meter:
            # Highest of the last 15 s, so one odd reading cannot open the gate.
            recent = [x for x in self.recent_load if now - x[0] <= 15]
            building_a = max(x[1] for x in recent)

… (the rest is in the original file)
```

## handover.docx

[Open the file](output/handover.docx) · Word document, 43 KB

For Tamika Ramirez, Clyde Fernandez and Judy Larson, Harpeth Valley Transit Authority. From the Controls Group, Caney Fork Electric Company. Job 25-1187. May 2026.

**On the ordinary night every bus left at 90 percent. On the arena night 14 buses left with enough for their blocks, two blocks needed Clyde’s two diesels, and only one bus reached 90 percent.** Every block could go out on both nights. Nothing was overloaded, and the garage stayed under 580 kW.

**Tamika, please change what the board expects.** Ninety percent every morning is not possible on arena nights: the buses come in too empty and too late for the power there is. It is also the wrong test, because block 2703 can need more than 90. What we can stand behind is: “Every bus we send out has enough for its block. On ordinary nights that means 90 percent.”

These results are from Voltara’s bench program. The software has not yet run a real charger.

#### To decide or change before June 15

| **Who**             | **What**                                                                                                                                                                              | **Our advice**                                                                                                                                                                                                                                    |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tamika, Judy        | **Arena nights: use diesels, or pay for more power?** As delivered, the software uses the two diesels first. It goes over 580 kW only if a block would otherwise be lost.             | Keep it. Replaying April 30 with power first took 617 kW (\$617 more that month) and still needed both diesels. Getting down to one diesel took a lane change and 657 kW (\$1,297 more). Both times a diesel was called after the 2:30 AM cutoff. |
| Judy                | **Budget for June to September.** Buses use more energy in summer. April 30 replayed with summer figures took both diesels and 597 kW.                                                | Carry 600 kW, \$337 a month more than 580. One high half hour sets the whole month. Equipment trouble on an arena night can push it higher.                                                                                                       |
| Clyde               | **Lane sheet.** Two dispensers share one 180 kW cabinet (D01 with D02, and so on). On April 30 two buses due about 1:45 AM were on D11 and D12. One cabinet cannot fill both by 4:15. | Never pair two late buses, above all with a 51. The software warns you before 8 PM and suggests a swap.                                                                                                                                           |
| Clyde               | **Bus 2404 on block 2703.** It is the weakest of the 40-foot buses, on the longest block. It needs 96% now and 99% from June.                                                         | Put 2404 on a short block. Use 2407 or 2409 for 2703 (92% in summer).                                                                                                                                                                             |
| HVTA IT             | **Dispatch must be told when the controller is silent.** A dead controller cannot send its own alarm.                                                                                 | Alarm in dispatch if state.json is over 5 minutes old. Start the program automatically at power-up. Keep the PC clock right.                                                                                                                      |
| Caney Fork, Voltara | **Load the cabinet settings (page 3) before any bus is plugged in,** then test at the site.                                                                                           | Test loss of network, meter and controller with buses connected. Clamp both charger feeders and compare with the software.                                                                                                                        |

#### What the software does

- Every 5 seconds it reads the meter and chargers and sets a power limit for each bus, so that the main, both feeders, each cabinet and the half-hour demand all stay inside their limits.

- Every 5 minutes it plays the rest of the night forward. Buses go in the order that gets the most blocks out. It fills to 90 percent when there is power to spare, and above 90 only when a block needs it.

- It tells dispatch the bus, the block and what to do: “Put a ready-line diesel on block 1801.” A full list comes at 2:15 AM, in time for the 2:30 cutoff. If a 51 bus will be short it looks for another electric to swap in.

#### How the two nights came out

Pullout times are AM. Charge is percent of each bus’s battery, as read by Voltara’s bench. Both nights use the spring energy figures.

| **April 28, ordinary weeknight** |           |         |          |             |            | **April 30, arena night** |           |         |          |             |            |
|----------------------------------|-----------|---------|----------|-------------|------------|---------------------------|-----------|---------|----------|-------------|------------|
| **Leaves**                       | **Block** | **Bus** | **In %** | **Needs %** | **Left %** | **Leaves**                | **Block** | **Bus** | **In %** | **Needs %** | **Left %** |
| 4:08                             | 5101      | 2401    | 31.2     | 82          | 90.0       | 4:08                      | 5101      | 2405    | 21.5     | 82          | 82.0       |
| 4:12                             | 7601      | 2456    | 41.8     | 75          | 90.0       | 4:12                      | 7601      | 2408    | 29.0     | 72          | 72.0       |
| 4:15                             | 1801      | 2405    | 33.6     | 76          | 90.0       | 4:15                      | 1801      | 2406    | 15.7     | 75          | 15.7 \*    |
| 4:23                             | 5102      | 2402    | 27.4     | 85          | 90.0       | 4:23                      | 5102      | 2409    | 17.7     | 84          | 84.2       |
| 4:31                             | 2701      | 2454    | 37.1     | 74          | 90.0       | 4:31                      | 2701      | 2456    | 35.6     | 74          | 74.0       |
| 4:38                             | 5103      | 2408    | 36.6     | 77          | 90.0       | 4:38                      | 5103      | 2407    | 28.2     | 77          | 77.3       |
| 4:45                             | 1802      | 2404    | 38.4     | 76          | 90.0       | 4:45                      | 1802      | 2402    | 19.1     | 72          | 72.3       |
| 4:53                             | 5104      | 2409    | 29.3     | 85          | 90.0       | 4:53                      | 5104      | 2410    | 27.1     | 85          | 87.9       |
| 5:01                             | 2702      | 2452    | 38.6     | 79          | 90.0       | 5:01                      | 2702      | 2455    | 31.2     | 78          | 78.0       |
| 5:08                             | 5105      | 2403    | 34.7     | 84          | 90.0       | 5:08                      | 5105      | 2401    | 21.1     | 84          | 88.2       |
| 5:15                             | 1803      | 2406    | 36.2     | 79          | 90.0       | 5:15                      | 1803      | 2403    | 22.1     | 81          | 81.0       |
| 5:20                             | 3401      | 2451    | 42.0     | 69          | 90.0       | 5:20                      | 3401      | 2451    | 28.0     | 69          | 69.0       |
| 5:31                             | 2703      | 2407    | 25.7     | 90          | 90.0       | 5:31                      | 2703      | 2404    | 19.7     | 96          | 26.8 \*    |
| 5:42                             | 7602      | 2410    | 39.7     | 68          | 90.0       | 5:42                      | 7602      | 2454    | 26.3     | 72          | 90.0       |
| 5:50                             | 3402      | 2453    | 40.7     | 73          | 90.0       | 5:50                      | 3402      | 2452    | 22.1     | 74          | 74.0       |
| 6:20                             | 3403      | 2455    | 35.7     | 77          | 90.0       | 6:20                      | 3403      | 2453    | 29.4     | 76          | 79.9       |

\* A diesel covers this block. Dispatch is told at 8:00 PM, and again on the 2:15 AM list. The bus stays on its charger and fills after the morning pullout. “Needs” is Clyde’s rule: the whole block with deadhead at P90 energy, and 15 percent left.

| **Highest reading**                               | **Limit**  | **April 28** | **April 30** |
|---------------------------------------------------|------------|--------------|--------------|
| Main breaker, most loaded phase, 1-minute average | 960 A      | 834 A        | 831 A        |
| Charger feeders DP-1 / DP-2, 1-minute average     | 400 A each | 391 / 391 A  | 389 / 391 A  |
| Highest clock half hour                           | 580 kW     | 577 kW       | 577 kW       |

**Why 960 and not 1,200 amps.** Charging runs for hours, and a standard breaker may carry only 80 percent of its rating that long. That makes the main 960 A and each 500 A charger feeder 400 A. The software holds back a few amps more, and watches the most loaded phase, because the building’s lighting and outlets load phase C hardest.

**Judy:** 580 kW is \$9,773 a month in demand charges, against \$5,695 at last August’s high of 338 kW. Ordinary nights also come within 3 kW of 580, so treat it as what you will pay, not as a ceiling with room in it. June’s bill will carry the full amount even with a June 15 start.

**Clyde: your screen on April 30.** Four messages in all. Before the lanes filled: “Buses 2406 and 2409 are both late and share one charger (D11, D12). It cannot fill both by 4:15 AM. Swapping bus 2406 with bus 2451 (planned for D02) would fix it.” At 8:00 PM, one for each diesel: “Bus 2406, block 1801, 4:15 AM pullout: expect 13%, needs 75%. Put a ready-line diesel on block 1801.” At 2:15 AM, the whole morning: “14 electric buses ready or on track. Diesel on: block 1801 4:15 AM (bus 2406, 15%), block 2703 5:31 AM (bus 2404, 27%).” On April 28 there was one message: “16 electric buses ready or on track. No diesels needed.” The bench followed the lane sheet as it was, so the swap was not made. When we tried that swap on its own, the night still took two diesels, because power was then the limit.

#### If something quits

| **If this quits**                                         | **What happens**                                                                                                                                             | **On the bench**                                                                                                                                                 |
|-----------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Main meter                                                | Assumes the highest building load on record for that hour and charges within what is left.                                                                   | Out all night. April 28: every bus ready. April 30: the same two diesels, no more.                                                                               |
| Network switch NS-1 (meter and D01–D08) or NS-2 (D09–D16) | Those chargers drop to 16 kW by themselves. The software runs the rest within what is left and names each bus that will be short.                            | NS-1 out 11 PM to midnight. April 28: every bus ready. April 30: two diesels, 622 kW. NS-2 out from midnight on: six buses short on either night.                |
| One charger                                               | Faults that clear by themselves are reset, up to three tries. An emergency stop, a ground leak or a contactor fault is never reset. Someone must look first. | Ground leak under a 51 bus at 8:10 PM, April 28: dispatch is told which bus to send instead, if it can get out of its lane, and which block then takes a diesel. |
| The controller                                            | Chargers drop to 16 kW by themselves. On restart it picks up where it was and says it was off.                                                               | Off for 30 minutes at 11:30 PM. April 28: every bus ready. April 30: two diesels, 637 kW.                                                                        |

#### Settings the Voltara technician loads

Same for all 8 cabinets and 16 dispensers: **watchdog_s = 30** and **fallback_kw = 16**. These are what a charger does alone when it hears nothing: wait 30 seconds, then go to 16 kW. They are also in site_config.json under charger_settings, and the two must match.

| **Check with all 16 dispensers at 16 kW**                                                 | **Adds up to** | **Limit** |
|-------------------------------------------------------------------------------------------|----------------|-----------|
| Each feeder: 8 × 24 A                                                                     | 192 A          | 400 A     |
| Main: 16 × 24 A, plus 510 A, the building’s highest reading in the April meter log        | 894 A          | 960 A     |
| Demand overnight: 16 × 18.2 kW, plus 286 kW, the building’s highest night-time 15 minutes | 577 kW         | 580 kW    |

At 17 kW the overnight demand would be 593. At 20 kW the main could reach 982 A. If the controller quits during the working day, demand could reach 627 kW, but nothing overloads. Zero is no good either: a bus that has started charging goes to sleep after 15 minutes without power, and then needs a person to unplug it. Thirty seconds is six missed messages, enough to ride out a hiccup but not to leave chargers long at high power. **The factory fallback of 180 kW must not stay in:** eight cabinets at full power draw 1,848 A on a 1,200 A main. Record the settings and the time to fallback in section 7 of the Voltara manual.

#### What it cannot do

- **Make up a long outage.** With the controller dead from midnight to morning, 7 of 16 buses were short on the ordinary night and 11 on the arena night, because 16 kW is all that is safe without it. Someone has to be called.

- **Promise 580 kW.** To save a block it may go higher, on the bench up to 697 kW when we added a large building load to the arena night. It never passed 960 A or 400 A.

- **Wake a sleeping bus or move one.** It will say what is needed. After 11:30 PM no one is there to do it.

- **See the feeders.** They have no meters. The software works out their amps from what the chargers report.

- **Beat winter.** At December energy figures no bus you own can run block 2703 or 5104 and keep 15 percent, even from 100. Only 2407 and 2409 can run 5102. Diesels cannot cover the 51, so shorten those blocks before the winter pick.

- **Notice changes.** IT must update site_config.json at every pick, after every battery test, and if the number of ready-line diesels changes.

## site\_config.json

[Open the file](output/site_config.json) · JSON data, 5 KB

```
{
  "about": "Antioch Pike Garage charging controller settings. Job 25-1187. Times are 24-hour local time. Restart the controller after any change.",

  "charger_settings": {
    "watchdog_s": 30,
    "fallback_kw": 16
  },

  "electrical": {
    "about": "Both limits are 80 % of a standard-rated breaker (1200 A main, 500 A each 52-EV1 and 52-EV2). Do not raise them. The margins are held back for compressor starts and for the panel currents being calculated, not metered.",
    "main_limit_a": 960,
    "main_margin_a": 15,
    "panel_limit_a": 400,
    "panel_margin_a": 8,
    "cabinet_dc_kw": 180,
    "dispenser_min_kw": 15,
    "volts_if_unknown": 475,
    "panels": {
      "DP-1": ["D01", "D02", "D03", "D04", "D05", "D06", "D07", "D08"],
      "DP-2": ["D09", "D10", "D11", "D12", "D13", "D14", "D15", "D16"]
    }
  },

  "demand": {
    "about": "budget_kw is billed demand, the highest clock half hour. With diesels_before_budget true, a spare diesel is used before the garage goes over budget. With false, the garage goes over budget before a diesel is used. highest_kw is as far as the software may ever go.",
    "budget_kw": 580,
    "margin_kw": 5,
    "highest_kw": 750,
    "diesels_before_budget": true
  },

  "dispatch": {
    "about": "Ready means the whole block at P90 energy with reserve_soc left. diesels is the number on the ready line each night.",
    "reserve_soc": 15,
    "routine_soc": 90,
    "diesels": 2,
    "lanes_fixed_at": "20:00",
    "final_list_at": "02:15",
    "decision_deadline": "02:30"
  },

  "models": {
    "G40": {
      "curve": [[0, 150], [75, 150], [80, 130], [87, 95], [93, 55], [97, 24], [100, 8]],
      "p90_kwh_per_mile": {"Dec-Feb": 2.83, "Mar-May": 2.28, "Jun-Sep": 2.37, "Oct-Nov": 2.25}
    },
    "R35": {
      "curve": [[0, 120], [78, 120], [84, 96], [90, 64], [95, 32], [98, 15], [100, 6]],
      "p90_kwh_per_mile": {"Dec-Feb": 2.34, "Mar-May": 1.86, "Jun-Sep": 1.95, "Oct-Nov": 1.84}
    }
  },

  "buses_about": "Usable kWh from the last capacity test. Update after each test.",
  "buses": {
    "2401": {"model": "G40", "usable_kwh": 421},
    "2402": {"model": "G40", "usable_kwh": 424},
    "2403": {"model": "G40", "usable_kwh": 418},
    "2404": {"model": "G40", "usable_kwh": 398},
    "2405": {"model": "G40", "usable_kwh": 426},
    "2406": {"model": "G40", "usable_kwh": 431},
    "2407": {"model": "G40", "usable_kwh": 433},
    "2408": {"model": "G40", "usable_kwh": 429},
    "2409": {"model": "G40", "usable_kwh": 434},
    "2410": {"model": "G40", "usable_kwh": 432},
    "2451": {"model": "R35", "usable_kwh": 322},
    "2452": {"model": "R35", "usable_kwh": 319},
    "2453": {"model": "R35", "usable_kwh": 326},
    "2454": {"model": "R35", "usable_kwh": 327},
    "2455": {"model": "R35", "usable_kwh": 325},
    "2456": {"model": "R35", "usable_kwh": 329}
  },

  "blocks_about": "Electric blocks, pick effective 2026-04-13. Miles include deadhead. Update at every pick.",
  "blocks": {
    "1801": {"miles": 112.6, "diesel_ok": true},
    "1802": {"miles": 105.1, "diesel_ok": true},
    "1803": {"miles": 119.9, "diesel_ok": true},
    "2701": {"miles": 103.1, "diesel_ok": true},
    "2702": {"miles": 108.7, "diesel_ok": true},
    "2703": {"miles": 140.6, "diesel_ok": true},
    "3401": {"miles": 93.3, "diesel_ok": true},
    "3402": {"miles": 100.0, "diesel_ok": true},
    "3403": {"miles": 106.6, "diesel_ok": true},
    "5101": {"miles": 123.6, "diesel_ok": false},
    "5102": {"miles": 129.8, "diesel_ok": false},
    "5103": {"miles": 116.1, "diesel_ok": false},
    "5104": {"miles": 132.5, "diesel_ok": false},
    "5105": {"miles": 126.2, "diesel_ok": false},
    "7601": {"miles": 105.6, "diesel_ok": true},
    "7602": {"miles": 100.0, "diesel_ok": true}
  },

  "building_load_about": "By hour of day, from the main meter log 2026-04-12 to 05-02 (and the 494 A clamp reading of 2026-03-11). Columns: highest amps on any phase, highest 15-minute kW, busiest night's hourly kW, busiest night's hourly amps. The first two are used when the meter is lost, the last two for planning ahead.",
  "building_load": {
    "00": [460, 281, 265, 405],
    "01": [450, 277, 253, 386],
    "02": [295, 170, 150, 232],
    "03": [265, 151, 144, 225],
    "04": [360, 217, 212, 317],
    "05": [360, 222, 214, 320],
    "06": [395, 253, 228, 338],
    "07": [510, 336, 315, 454],
    "08": [510, 335, 326, 470],
    "09": [510, 336, 326, 470],
    "10": [510, 332, 327, 471],
    "11": [510, 336, 328, 472],
    "12": [510, 336, 326, 470],
    "13": [510, 335, 326, 469],
    "14": [510, 336, 329, 474],
    "15": [510, 333, 326, 469],
    "16": [510, 331, 326, 470],
    "17": [475, 313, 265, 387],
    "18": [495, 270, 223, 341],
    "19": [465, 285, 270, 412],
    "20": [460, 282, 270, 411],
    "21": [460, 277, 269, 410],
    "22": [460, 286, 270, 411],
    "23": [460, 281, 273, 416]
  }
}
```
