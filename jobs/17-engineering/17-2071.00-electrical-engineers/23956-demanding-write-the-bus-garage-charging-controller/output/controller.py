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
            building_kw = sum(x[2] for x in recent) / len(recent)
            # The meter already sees the lost chargers. Only allow for any that may
            # still be about to start.
            outside_a = outside_kw = 0.0
            for name in lost_a:
                drawing = dispensers[name].get("dc_kw") or 0.0
                age = now - self.record_times[name][1]
                if drawing < self.fallback_kw and age < self.watchdog_s + HANDSHAKE + 60:
                    outside_a += lost_a[name]
                    outside_kw += ac_kw(self.fallback_kw)
        else:
            building_a, building_kw = self.worst_building(now)
            outside_a, outside_kw = sum(lost_a.values()), self.lost_kw

        panel_a = {}
        for panel, names in self.cfg["electrical"]["panels"].items():
            panel_a[panel] = (self.panel_set_a - sum(lost_a.get(n, 0.0) for n in names)
                              - IDLE_A * sum(n not in lost for n in names))
        idle = len(dispensers) - len(lost)
        return Room(self.main_set_a - building_a - outside_a - IDLE_A * idle, panel_a,
                    self.half_hour_room(now) - building_kw - outside_kw - IDLE_KW * idle,
                    volts, self.cfg["electrical"]["cabinet_dc_kw"])

    def half_hour_room(self, now):
        """Total garage kW allowed now so that this clock half hour averages no
        more than the ceiling. A little can be caught up, within 30 kW."""
        ceiling = self.plan.ceiling - self.cfg["demand"]["margin_kw"]
        start = now - now % 1800
        if self.memory["half_start"] != start:
            return ceiling
        hours_left = (start + 1800 - now) / 3600
        return min(ceiling + 30, (ceiling * 0.5 - self.memory["half_kwh"]) / hours_left)

    def track_half_hour(self, now, meter, power):
        """Add up the energy used in this clock half hour. After a restart, the time
        we were off is counted at the higher of the load before and the load now."""
        m = self.memory
        if meter:
            total = meter["kw"]
        else:
            total = self.worst_building(now)[1] + self.lost_kw + sum(ac_kw(p) for p in power.values())
        start = now - now % 1800
        if m["half_start"] != start:
            if m["half_start"] == start - 1800:
                self.check_budget(now, m["half_kwh"] * 2, m["half_guessed"])
            m["half_start"], m["half_kwh"], m["half_at"] = start, 0.0, start
            m["half_guessed"] = False
        m["half_guessed"] = m["half_guessed"] or meter is None
        gap = max(0.0, now - m["half_at"])
        m["half_kwh"] += (total if gap <= 10 else max(total, m["last_kw"] or 0.0)) * gap / 3600
        m["half_at"], m["last_kw"] = now, total

    def check_budget(self, now, average_kw, guessed):
        """A clock half hour has just ended. Say so if it set a new high over budget."""
        told = self.memory["over_budget"]
        if told and now - told[0] > 12 * 3600:
            told = None
        if average_kw > self.budget_kw and (told is None or average_kw > told[1] + 5):
            self.memory["over_budget"] = [now, average_kw]
            about = ("may have averaged as much as" if guessed else "averaged about") + f" {average_kw:.0f} kW"
            why = (" The power meter was out, so this is an estimate on the high side." if guessed
                   else " This was needed to get the blocks out.")
            self.tell(now, "OVER POWER BUDGET", "", "",
                      f"The half hour that ended at {clock(now - now % 1800)} {about}, over the {self.budget_kw} kW "
                      f"budget.{why} Nothing to do tonight. Pass it to the budget manager.")

    # ---- 3. charger faults -----------------------------------------------------
    def handle_faults(self, now, dispensers, lost, meter):
        """Returns the dispensers to reset now. Three tries, then it is left alone."""
        resets, faults = [], self.memory["faults"]
        for name, rec in dispensers.items():
            if name in lost:
                continue
            known = faults.get(name)
            if known and known["bus"] != rec.get("bus") and rec.get("state") != "FAULTED":
                del faults[name]            # bus gone, clean sheet
                known = None
            if rec.get("state") != "FAULTED":
                if known:
                    known["active"] = False
                continue
            code = rec.get("fault") or "unknown"
            if known is None or known["code"] != code:
                known = faults[name] = dict(code=code, bus=rec.get("bus"), tries=0,
                                            active=False, at=now, gave_up=False)
                self.next_plan = min(self.next_plan, now + 5)
            if not known["active"]:
                known.update(active=True, at=now)
            waits = WAIT_BEFORE_RESET.get(code, ())
            if known["tries"] >= len(waits):
                if not known["gave_up"]:
                    known["gave_up"] = True
                    self.next_plan = min(self.next_plan, now)
            elif now - known["at"] >= waits[known["tries"]]:
                if code == "E12" and (meter is None or meter["vll"] < 432):
                    continue                # wait for healthy voltage
                known["tries"] += 1
                known["active"] = False
                resets.append(name)
        return resets

    # ---- 4. planning -------------------------------------------------------------
    def season(self, t):
        month = (EPOCH + dt.timedelta(seconds=t)).month
        return ("Dec-Feb" if month in (12, 1, 2) else "Mar-May" if month <= 5
                else "Jun-Sep" if month <= 9 else "Oct-Nov")

    def new_bus(self, number, dispenser, trip, now):
        """A Bus with the fixed facts filled in from the settings and dispatch."""
        info = self.cfg["buses"].get(str(number))
        if info is None:            # not in our table: assume the smallest 40-foot bus
            info = {"model": "G40", "usable_kwh": min(
                b["usable_kwh"] for b in self.cfg["buses"].values() if b["model"] == "G40")}
            self.tell_once(now, f"unknown bus {number}", "CHECK BUS LIST", number, dispenser,
                           f"Bus {number} is not in the charging software's bus list. It will be "
                           "charged to 90%. Ask IT to add it.")
        bus = Bus(number, dispenser, self.curves[info["model"]], info["usable_kwh"])
        bus.panel = self.panel_of[dispenser]
        rules = self.cfg["dispatch"]
        bus.must = bus.need = bus.goal = rules["routine_soc"]
        if trip is None:            # no pullout given: treat as an early one
            bus.leave = now - now % 86400 + 4 * 3600
            if bus.leave < now:
                bus.leave += 86400
            return bus
        bus.leave = service_time(trip["out_service_day"], trip["pullout"])
        bus.block = trip["block"]
        block = self.cfg["blocks"].get(str(bus.block))
        if block is None:
            self.tell_once(now, f"unknown block {bus.block}", "CHECK BLOCK LIST", number, dispenser,
                           f"Block {bus.block} is not in the charging software's block list. Bus "
                           f"{number} will be charged to 90%. Check that is enough.")
            return bus
        bus.diesel_ok = block["diesel_ok"]
        bus.block_pct = self.block_use(bus, bus.block)
        bus.must = rules["reserve_soc"] + bus.block_pct
        bus.need = min(100, math.ceil(bus.must))
        bus.goal = max(rules["routine_soc"], bus.need)
        if bus.must > 100:
            self.tell_once(now, f"too long {number} {bus.leave}", "BLOCK TOO LONG", number, dispenser,
                           f"Bus {number} cannot run block {bus.block} in this season and come home with "
                           f"{rules['reserve_soc']}%, even from a full charge. Reassign it.")
        return bus

    def block_use(self, bus, block):
        """Percent of this bus's battery that a block uses at the season's P90."""
        model = self.cfg["buses"].get(str(bus.number), {"model": "G40"})["model"]
        rate = self.cfg["models"][model]["p90_kwh_per_mile"][self.season(bus.leave)]
        return 100 * self.cfg["blocks"][str(block)]["miles"] * rate / bus.kwh

    def list_buses(self, now, dispatch, dispensers, lost):
        """Every bus that is connected or still expected before its next pullout."""
        trips = {}                  # bus number -> its next pullout
        for trip in dispatch:
            try:
                leave = service_time(trip["out_service_day"], trip["pullout"])
                service_time(trip["in_service_day"], trip["eta"])
                number, _ = trip["bus"], float(trip["soc_est"])
            except (KeyError, TypeError, ValueError, AttributeError):
                number = trip.get("bus") if isinstance(trip, dict) else None
                self.tell_once(now, f"bad line {number}", "CHECK DISPATCH SHEET", number, "",
                               f"The dispatch line for bus {number or '(no number)'} cannot be read. Its block is "
                               "not being planned for. Correct the line.")
                continue
            if leave > now and (number not in trips or leave < trips[number][0]):
                trips[number] = (leave, trip)

        buses = []
        for name, rec in dispensers.items():
            number = rec.get("bus")
            if number is None:
                continue
            # A lost dispenser keeps showing its bus after the bus has left.
            if name in lost and number not in trips:
                continue
            trip = trips.pop(number, (0, None))[1]
            bus = self.new_bus(number, name, trip, now)
            bus.connected = True
            bus.arrive = now
            if is_number(rec.get("soc")):       # rounded down: 74 means 74.0 to 74.9
                bus.soc = min(100.0, rec["soc"] + 0.5)
            else:
                bus.soc = float(trip["soc_est"]) if trip else 0.0
            bus.started = rec.get("state") in ("CHARGING", "SUSPENDED")
            bus.asleep = rec.get("state") == "ASLEEP"
            accepts = rec.get("ev_max_kw")
            if is_number(accepts) and rec.get("state") == "CHARGING":
                bus.accepts_now = accepts
                if bus.soc <= 70:       # flat part of the curve: is it up to its curve?
                    bus.derate = max(0.1, min(1.0, accepts / bus.curve.accepts(bus.soc)))
            if name in lost:
                bus.lost_kw = lost[name]
                age = now - self.record_times[name][1]
                bus.soc = min(100.0, bus.soc + 100 * self.fallback_kw * age / 3600 / bus.kwh)
            self.add_timers(now, bus, rec)
            buses.append(bus)

        for leave, trip in trips.values():
            if trip["dispenser"] not in self.panel_of:
                continue
            bus = self.new_bus(trip["bus"], trip["dispenser"], trip, now)
            eta = service_time(trip["in_service_day"], trip["eta"])
            bus.arrive = eta if eta > now else now + 600        # overdue
            bus.eta = eta
            bus.soc = float(trip["soc_est"])
            fault = self.memory["faults"].get(bus.dispenser)
            bus.stuck = bool(fault and fault["active"] and fault["gave_up"])
            if bus.dispenser in lost:       # if it is here, it started by itself
                bus.lost_kw = self.fallback_kw
                bus.arrive = eta
                bus.soc += 100 * self.fallback_kw * max(0.0, now - eta) / 3600 / bus.kwh
            buses.append(bus)
        return buses

    def add_timers(self, now, bus, rec):
        """Fault, pause and sleep timers for a connected bus."""
        m, name = self.memory, bus.dispenser
        fault = m["faults"].get(name)
        if rec.get("state") == "FAULTED":
            bus.stuck = True
            if fault and not fault["gave_up"]:      # expect it back after the wait
                wait = WAIT_BEFORE_RESET[fault["code"]][min(fault["tries"], 2)]
                bus.stuck_until = fault["at"] + wait + HANDSHAKE
        if rec.get("state") == "SUSPENDED":
            m["paused"].setdefault(name, now)
            bus.paused_for = now - m["paused"][name]
        elif name in m["paused"]:
            del m["paused"][name]
            m["resumed"][name] = now
        just_back = now - m["resumed"].get(name, 0) < RUN_BETWEEN_PAUSES
        bus.must_run = bus.paused_for >= PAUSE_LIMIT or (bus.started and just_back)

    def building_ahead(self, now, t):
        """Expected building (amps, kW) at time t. The settings table gives the busiest
        night on record. For the next hour, shift it by how far the last half hour was
        from the table, but not below the load there is now."""
        if self.no_meter_since is not None or not self.recent_load:
            return self.worst_building(t)
        table_kw, table_a = self.on_record(t)[2:]
        if t - now >= 3600:
            return table_a, table_kw
        n = len(self.recent_load)
        off_a = sum(a - self.on_record(when)[3] for when, a, kw in self.recent_load) / n
        off_kw = sum(kw - self.on_record(when)[2] for when, a, kw in self.recent_load) / n
        last = self.recent_load[-60:]           # five minutes
        live_a = sum(x[1] for x in last) / len(last)
        live_kw = sum(x[2] for x in last) / len(last)
        return (max(table_a + off_a, min(live_a, table_a)),
                max(table_kw + off_kw, min(live_kw, table_kw)))

    def night(self, now, buses, volts):
        return Night(now, buses, volts, self.building_ahead, self.planner.hopeless(now, buses))

    def make_plan(self, now, buses, volts):
        """Every 5 minutes: does the present plan still get every block out?"""
        if not buses:
            self.plan, self.forecast_now, self.search = Plan("fill", self.budget_kw), {}, None
            return
        night = self.night(now, buses, volts)
        self.lost_cause = night.lost_cause
        numbers = {b.number for b in buses}
        released = numbers & self.fixed(now)
        # A bus that cannot make it gets power last. Its block takes a diesel, if one can.
        no_choice = released | {b.number for b in buses if b.number in night.lost_cause and b.block}
        plan = self.plan.but(diesel=(self.plan.diesel & numbers) | no_choice, released=released)

        result = self.planner.best_mode(night, plan)
        while result.missing <= 0 and result.plan.ceiling > self.budget_kw:     # still needed?
            lower = self.planner.best_mode(night, result.plan.but(
                ceiling=max(self.budget_kw, result.plan.ceiling - 10)))
            if lower.missing > 0:
                break
            result = lower
        self.use(buses, result)
        self.count_short(now, buses)

        left = self.diesels_left(now)
        plain = Plan("fill", self.budget_kw, no_choice)
        works = (result.missing <= 0 and self.planner.blocks_lost(buses, result.plan, left)
                 <= self.planner.blocks_lost(buses, plain, left))
        self.failing_since = None if works else self.failing_since or now
        cheapest = result.plan.ceiling == self.budget_kw and result.plan.diesel == no_choice
        due = now >= self.next_search or (not works and self.search is None)
        if due and not (works and cheapest):
            self.search = self.planner.search(night, result, frozenset(no_choice), left)
            self.next_search = now + SEARCH_EVERY

    def fixed(self, now):
        """Buses whose block was given to a diesel on the 2:15 list, not yet due out."""
        return {number for number, leave in self.memory["diesel_fixed"] if leave > now}

    def diesels_left(self, now):
        """Ready-line diesels not already out on the road this morning."""
        out = sum(1 for _, leave in self.memory["diesel_fixed"] if now - 43200 < leave <= now)
        return self.cfg["dispatch"]["diesels"] - out

    def use(self, buses, result):
        """Take up a plan. A bus that gets power last but will be ready all the same
        does not need its diesel."""
        ready = {b.number for b in buses if result.track[b.number][-1][1] >= b.must}
        self.plan = result.plan.but(diesel=(result.plan.diesel - ready) | result.plan.released)
        self.forecast_now = result.track
        self.memory["plan"] = [self.plan.mode, self.plan.ceiling, sorted(self.plan.diesel),
                               sorted(self.plan.push.items())]

    def continue_search(self, now, buses, volts):
        """A little of the search on every step, so that no step takes long."""
        if self.search is None:
            return
        try:
            for _ in range(TRIES_PER_STEP):
                next(self.search)
            return
        except StopIteration as finished:
            self.search, found = None, finished.value
        if found is None:
            return
        plan = found.plan
        if plan.ceiling > max(self.plan.ceiling, self.budget_kw):
            # One pessimistic forecast must not cost a month's bill. Late in the night
            # there is no time left to wait and see.
            wait = 0 if now > self.night_clock(buses, "final_list_at", now) - 1800 else 1800
            waited = self.failing_since is not None and now - self.failing_since >= wait
            if not waited or now < self.night_clock(buses, "lanes_fixed_at", now):
                self.next_search = min(self.next_search, now + 900)
                return
        numbers = {b.number for b in buses}
        released = numbers & self.fixed(now)
        plan = plan.but(diesel=(plan.diesel & numbers) | released, released=released)
        self.history(now, "plan", f"{plan.mode}, {plan.ceiling} kW, diesel for {sorted(plan.diesel)}")
        self.use(buses, self.planner.best_mode(self.night(now, buses, volts), plan))

    # ---- 5. limits ---------------------------------------------------------------
    def to_limits(self, now, here, power, dispensers, lost):
        """One whole-kW limit for every dispenser."""
        limits = {name: 0 for name in dispensers}
        for bus in here:
            kw = math.floor(power.get(bus.number, 0.0) + 1e-6)
            limits[bus.dispenser] = kw if kw >= self.min_kw else 0
        for name in lost:           # same figure whether or not it can hear us
            limits[name] = self.fallback_kw
        for name, kw in limits.items():
            self.recent_limits[name] = (self.recent_limits.get(name, []) + [kw])[-5:]
        return limits

    # ---- 6. messages for dispatch --------------------------------------------------
    def tell(self, now, code, bus, dispenser, text):
        self.alerts.append(dict(code=code, bus=bus or "", dispenser=dispenser or "", text=text))
        self.history(now, "alert", f"{code}: {text}")

    def tell_once(self, now, key, code, bus, dispenser, text):
        """Send a message unless the same one went out in the last 20 hours."""
        if key not in self.memory["told"]:
            self.memory["told"][key] = now
            self.tell(now, code, bus, dispenser, text)
            self.next_save = 0.0

    def told(self, key):
        return key in self.memory["told"]

    def forget(self, key):
        self.memory["told"].pop(key, None)

    def night_clock(self, buses, setting, now):
        """A clock time from the settings, on the night before the next pullouts."""
        first = min([b.leave for b in buses if b.block], default=now + 86400)
        midnight = first - first % 86400
        t = service_time("2000-01-01", self.cfg["dispatch"][setting]) + midnight
        return t - 86400 if t > first else t

    def count_short(self, now, buses):
        """How many plans in a row have said a bus will not be ready."""
        counts = {}
        for bus in buses:
            if bus.block is None:
                continue
            key = str(bus.number)
            short = self.is_short(now, bus)
            old = self.memory["short_count"].get(key, 0)
            counts[key] = (max(old, 0) + 1) if short else (min(old, 0) - 1)
        self.memory["short_count"] = counts

    def is_short(self, now, bus):
        """Is it expected to miss its need? Missing only the planner's cushion, worth
        about a point, is not short."""
        track = self.forecast_now.get(bus.number)
        return track is not None and track[-1][1] < bus.must - bus.cushion(now) / CUSHION

    def expected(self, bus):
        track = self.forecast_now.get(bus.number)
        return int(track[-1][1]) if track else int(bus.soc)

    def tell_about_buses(self, now, buses):
        """Who needs a diesel, who is late, and the 2:15 list."""
        if not buses:
            return
        lanes_fixed = self.night_clock(buses, "lanes_fixed_at", now)
        final_at = self.night_clock(buses, "final_list_at", now)
        first_out = min(b.leave for b in buses)
        for bus in buses:
            if (not bus.connected and bus.lost_kw is None and now > bus.eta + 1200
                    and now >= lanes_fixed):
                self.tell_once(now, f"late {bus.number} {bus.leave}", "BUS NOT PLUGGED IN", bus.number,
                               bus.dispenser,
                               f"Bus {bus.number} for block {bus.block} ({clock(bus.leave)}) was due at "
                               f"{clock(bus.eta)} and is not on a charger. Check it is here and plugged in at "
                               f"{bus.dispenser}.")
        if now < lanes_fixed:
            return                  # lanes can still change, too early to call

        final_key = f"final {first_out - first_out % 86400}"
        final_due = final_at <= now < first_out and not self.told(final_key)
        if final_due and not self.forecast_now:
            return
        counts = self.memory["short_count"]

        def sure(bus):
            """Is it time to say so? A dead charger at once. Otherwise after several
            plans in a row, 5 minutes apart. Before the 2:15 list, a trip no diesel
            can save is only called when no plan can save it either."""
            plans = counts.get(str(bus.number), 0)
            if bus.stuck or bus.asleep:
                return plans >= 1
            if now >= final_at:
                return plans >= 2
            return plans >= 6 and (bus.diesel_ok or bus.number in self.lost_cause)

        short = [b for b in buses if b.block and self.is_short(now, b) and sure(b)]
        fixed = self.fixed(now)
        left = self.diesels_left(now)
        # Diesels go to the blocks already promised one, then in pullout order.
        coverable = sorted((b for b in short if b.diesel_ok),
                           key=lambda b: (b.number not in fixed, not self.told(self.diesel_key(b)), b.leave))
        with_diesel = coverable[:left]
        for bus in short:
            # Before the list, the planner may still save a bus with no diesel left.
            if bus in with_diesel or now >= final_at or bus.number in self.lost_cause:
                self.tell_short(now, bus, bus in with_diesel, buses, short, len(with_diesel) < left)
        for bus in buses:
            if bus.block and counts.get(str(bus.number), 0) <= -3 and bus.number not in fixed:
                was_told = [k for k in (self.diesel_key(bus), self.risk_key(bus)) if self.told(k)]
                if was_told:
                    had_diesel = self.told(self.diesel_key(bus))
                    for key in was_told:
                        self.forget(key)
                    self.tell(now, "BUS OK AGAIN", bus.number, bus.dispenser,
                              f"Bus {bus.number} should now be ready for block {bus.block} at "
                              f"{clock(bus.leave)}. {'No diesel needed.' if had_diesel else 'Run it as planned.'}")
        if final_due:
            self.memory["diesel_fixed"] = [[b.number, b.leave] for b in with_diesel]
            self.final_list(now, final_key, buses, short, with_diesel)
        if final_at <= now:         # a new problem after the list still takes a diesel
            for bus in with_diesel:
                if bus.number not in self.fixed(now):
                    self.memory["diesel_fixed"].append([bus.number, bus.leave])

    @staticmethod
    def diesel_key(bus):
        return f"diesel {bus.number} {bus.leave}"

    @staticmethod
    def risk_key(bus):
        return f"risk {bus.number} {bus.leave}"

    def tell_short(self, now, bus, gets_diesel, buses, short, spare_diesel):
        soc = self.expected(bus)
        facts = (f"Bus {bus.number}, block {bus.block}, {clock(bus.leave)} pullout: expect {soc}%, "
                 f"needs {bus.need}%. ")
        if bus.lost_kw is not None:
            facts += "This assumes its charger stays out of contact. "
        deadline = self.night_clock(buses, "decision_deadline", now)
        hurry = f" This came up after {clock(deadline)}, so act now." if now > deadline else ""
        if gets_diesel:
            if not self.told(self.diesel_key(bus)):
                self.tell_once(now, self.diesel_key(bus), "USE DIESEL", bus.number, bus.dispenser,
                               facts + f"Put a ready-line diesel on block {bus.block}.{hurry}")
                self.forget(self.risk_key(bus))
        elif not self.told(self.risk_key(bus)):
            if bus.diesel_ok:
                advice = "No diesel is left for it. Find another bus or annul the trip."
            else:
                advice = self.swap_advice(bus, buses, short, spare_diesel)
            self.tell_once(now, self.risk_key(bus), "TRIP AT RISK", bus.number, bus.dispenser,
                           facts + advice + hurry)

    def swap_advice(self, bus, buses, short, spare_diesel):
        """A 51 bus will be short. Look for another electric that could run it."""
        options = []
        for other in buses:
            if other in short or not other.diesel_ok or not other.connected or other.leave < bus.leave:
                continue
            track = self.forecast_now.get(other.number, [(0, 0)])
            at_pullout = [s for t, s in track if t <= bus.leave][-1]
            extra = at_pullout - self.cfg["dispatch"]["reserve_soc"] - self.block_use(other, bus.block)
            if extra >= 0:
                options.append((extra, other, int(at_pullout)))
        if options and not spare_diesel:
            return (f"No diesel can run the 51, and none is left to free up another electric. Plan to annul "
                    f"{bus.block}.")
        if options:
            _, other, soc = max(options, key=lambda o: o[0])
            return (f"No diesel can run the 51. Bus {other.number} at {other.dispenser} should have "
                    f"{soc}% by then, enough for {bus.block}. If it can get out of its lane, send it and put a "
                    f"diesel on its block {other.block}. If not, annul {bus.block}.")
        return f"No diesel can run the 51 and no other electric will have enough. Plan to annul {bus.block}."

    def final_list(self, now, key, buses, short, with_diesel):
        """One message at 2:15 with the whole morning on it."""
        good = sum(1 for b in buses if b.block and b not in short)
        parts = [f"{good} electric buses ready or on track."]
        if with_diesel:
            parts.append("Diesel on: " + ", ".join(
                f"block {b.block} {clock(b.leave)} (bus {b.number}, {self.expected(b)}%)" for b in with_diesel) + ".")
        others = [b for b in short if b not in with_diesel]
        if others:
            parts.append("At risk, no diesel: " + ", ".join(
                f"block {b.block} {clock(b.leave)} (bus {b.number}, {self.expected(b)}%)" for b in others) + ".")
        if not short:
            parts.append("No diesels needed.")
        self.tell_once(now, key, "MORNING LIST", "", "", " ".join(parts))

    def check_lanes(self, now, buses, volts):
        """Before 8 pm: two late buses on one cabinet can be more than it can do.
        No plan can help that, but the lane sheet can still be changed."""
        if now >= self.night_clock(buses, "lanes_fixed_at", now):
            return
        plan = Plan("needs", 10000)

        def enough(pair):
            track = self.planner.forecast(Night(now, pair, volts, lambda *_: (0.0, 0.0), set()), plan)
            return all(track[b.number][-1][1] >= b.need for b in pair)

        pairs = {}
        for bus in buses:
            pairs.setdefault(bus.cabinet, []).append(bus)
        for cabinet, pair in pairs.items():
            if len(pair) != 2 or enough(pair) or not (enough(pair[:1]) and enough(pair[1:])):
                continue
            key = f"lanes {pair[0].number} {pair[1].number} {pair[0].leave}"
            if self.told(key):
                continue
            swap = self.find_swap(pair, pairs, enough)
            hint = (f"Swapping bus {swap[0].number} with bus {swap[1].number} (planned for "
                    f"{swap[1].dispenser}) would fix it." if swap else "Move one of them if you can.")
            self.tell_once(now, key, "CHANGE LANES", pair[0].number, pair[0].dispenser,
                           f"Buses {pair[0].number} and {pair[1].number} are both late and share one charger "
                           f"({pair[0].dispenser}, {pair[1].dispenser}). It cannot fill both by "
                           f"{clock(min(b.leave for b in pair))}. {hint} Do it before the lanes fill.")

    @staticmethod
    def find_swap(pair, pairs, enough):
        """Another bus, not yet here, that could trade places with one of the pair.
        Earliest arrival first: an early bus can be done before the late one comes."""
        others = sorted((b for group in pairs.values() for b in group
                         if b not in pair and not b.connected), key=lambda b: b.arrive)
        for mover in pair:
            stays = pair[1] if mover is pair[0] else pair[0]
            for other in others:
                mate = [b for b in pairs[other.cabinet] if b is not other]
                first, second = other.copy(), mover.copy()
                first.cabinet, first.panel = mover.cabinet, mover.panel
                second.cabinet, second.panel = other.cabinet, other.panel
                if not mover.connected and enough([stays, first]) and enough(mate + [second]):
                    return mover, other
        return None

    def tell_about_equipment(self, now, meter, lost, dispensers, buses):
        """Meter, network and charger trouble, in terms of buses."""
        by_dispenser = {b.dispenser: b for b in buses}

        if meter is None and now - self.no_meter_since > 120:
            self.tell_once(now, "meter", "METER LOST", "", "",
                           "The main power meter stopped reporting. Charging goes on at a reduced, safe rate. "
                           "You will get a message for any bus this makes short. Call maintenance to look at "
                           "the meter and switch NS-1 in the switchboard room.")
        elif meter is not None and self.told("meter"):
            self.forget("meter")
            self.tell(now, "METER BACK", "", "", "The main power meter is reporting again. Nothing to do.")

        silent = sorted(n for n in lost if now - self.record_times[n][1] > 120)
        new = [n for n in silent if not self.told(f"lost {n}")]
        if new:
            for name in new:
                self.memory["told"][f"lost {name}"] = now
            who = ", ".join(f"{n} (bus {by_dispenser[n].number}, block {by_dispenser[n].block or 'not on the sheet'})"
                            if n in by_dispenser else n for n in new)
            self.tell(now, "CHARGERS NOT ANSWERING", "", new[0] if len(new) == 1 else "",
                      f"No contact with {who}. They keep charging slowly by themselves. You will get a message "
                      "for any bus this makes short. Call IT or maintenance to check the charger network.")
            self.next_plan = min(self.next_plan, now + 5)
        back = [n for n in dispensers if n not in lost and self.told(f"lost {n}")]
        if back:
            for name in back:
                self.forget(f"lost {name}")
            self.tell(now, "CHARGERS BACK", "", "", "Back in contact with " + ", ".join(sorted(back)) + ".")
            self.next_plan = min(self.next_plan, now + 5)
            self.search = None
            self.plan = self.plan.but(diesel=self.fixed(now))   # think again from the start

        for name, fault in self.memory["faults"].items():
            if fault["active"] and fault["gave_up"]:
                self.tell_fault(now, name, fault["code"], by_dispenser.get(name))
        for bus in buses:
            if bus.asleep and bus.block and bus.soc < bus.need and bus.number not in self.plan.diesel:
                self.tell_once(now, f"asleep {bus.number} {bus.leave}", "REPLUG BUS", bus.number, bus.dispenser,
                               f"Bus {bus.number} for block {bus.block} ({clock(bus.leave)}) has gone to sleep at "
                               f"{int(bus.soc)}% and needs {bus.need}%. Someone must unplug it and plug it back in.")

    def tell_fault(self, now, name, code, bus):
        """A charger is out for the night. Say what happens to its bus."""
        why = PLAIN_FAULT.get(code, "it reports a fault it cannot clear")
        unsafe = code not in WAIT_BEFORE_RESET
        hands_off = " Do not use this charger until maintenance has checked it." if unsafe else ""
        if bus is None:
            self.tell_once(now, f"fault {name} empty", "CHARGER OUT", "", name,
                           f"Charger {name} is out: {why}. No bus is due on it tonight.{hands_off}")
        elif bus.block is None:     # late leaving, or not on the dispatch sheet
            self.tell_once(now, f"fault {name} {bus.number}", "CHARGER OUT", bus.number, name,
                           f"Charger {name} is out: {why}. Bus {bus.number} on it has {int(bus.soc)}% and is not on "
                           f"the dispatch sheet for a block.{hands_off}")
        elif not bus.connected:
            self.tell_once(now, f"fault {name} {bus.number}", "CHARGER OUT", bus.number, name,
                           f"Charger {name} is out: {why}. Bus {bus.number} for block {bus.block} is due there at "
                           f"{clock(bus.arrive)}. Send it to another charger.{hands_off}")
        elif bus.soc >= bus.need:
            self.tell_once(now, f"fault {name} {bus.number}", "CHARGER OUT", bus.number, name,
                           f"Charger {name} stopped: {why}. Bus {bus.number} already has {int(bus.soc)}%, enough "
                           f"for block {bus.block}. It can go as planned.{hands_off}")
        else:
            fix = hands_off or " If someone can reach it, unplug the bus and plug it back in."
            self.tell_once(now, f"fault {name} {bus.number}", "CHARGER OUT", bus.number, name,
                           f"Charger {name} is out: {why}. Bus {bus.number} for block {bus.block} "
                           f"({clock(bus.leave)}) is stopped at {int(bus.soc)}% and needs {bus.need}%. "
                           f"What to do about the block follows in a separate message.{fix}")

    def note_restart(self, now):
        off_for = now - self.memory["saved_at"]
        if off_for > 90:
            self.tell(now, "CONTROLLER RESTARTED", "", "",
                      f"The charging controller was off from about {clock(self.memory['saved_at'])} to {clock(now)} "
                      "and is running again. The chargers kept going slowly by themselves. You will get a "
                      "message for any bus this makes short. Tell IT in the morning.")

    def note_departures(self, now, buses):
        """Write down what each bus left with, for the morning review."""
        here = {}
        for bus in buses:
            if bus.connected:
                before = self.were_here.get(bus.number)
                # A bus leaving late has no pullout any more. Keep the one it had.
                job = (bus.block, bus.need) if bus.block or not before else before[1:]
                here[bus.number] = (int(bus.soc), *job)
        for number, (soc, block, need) in self.were_here.items():
            if number not in here:
                self.history(now, "left", f"bus {number}, block {block}, {soc}%, needed {need}%")
        self.were_here = here

    # ---- 7. memory -----------------------------------------------------------------
    def save_memory(self, now):
        self.memory["saved_at"] = now
        told = self.memory["told"]
        for key in [k for k, t in told.items() if now - t > 20 * 3600]:
            del told[key]
        try:
            with open(self.state_file + ".new", "w", encoding="utf-8") as f:
                json.dump(self.memory, f)
            os.replace(self.state_file + ".new", self.state_file)   # never half written
        except OSError:
            pass                    # a full disk must not stop charging
        self.next_save = now + 60

    def load_memory(self):
        try:
            with open(self.state_file, encoding="utf-8") as f:
                saved = json.load(f)
        except (OSError, ValueError):
            return                  # first run, or unreadable: start clean
        for key in self.memory:
            if key in saved:
                self.memory[key] = saved[key]
        if self.memory["plan"]:
            mode, ceiling, diesel, push = self.memory["plan"]
            self.plan = Plan(mode, max(ceiling, self.budget_kw), diesel, push=dict(push))

    def history(self, now, kind, text):
        """One line per event, for IT and for the morning review."""
        try:
            with open(self.history_file, "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([(EPOCH + dt.timedelta(seconds=now)).isoformat(), kind, text])
        except OSError:
            pass
