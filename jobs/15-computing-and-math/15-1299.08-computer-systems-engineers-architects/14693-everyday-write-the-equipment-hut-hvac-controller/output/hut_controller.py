"""
hut_controller.py - HVAC controller for Kekionga Fiber equipment huts
Built to sequence NF-HVAC-014 Rev 3 (8 July 2026). Numbers in [brackets] in the
comments are paragraph numbers in that document.

One program, all nine huts. What differs between huts is in sites.json.
Runs on the RTU app runtime 2.4: Python 3.9, standard library only.

======================================================================================
STANDING IN THE HUT WITH THIS OPEN?  START HERE
======================================================================================
What the MODE on the RTU screen means (the highest one that applies is shown):

  SMOKE     Everything is off, exhaust fan too. Stays off until the smoke detector is
            clear AND someone presses RESET on the RTU door. Press it after the
            detector clears. A press or a held button from before that does not count.
  H2        Hydrogen at 2 % or more, or not yet 10 minutes since. Units off, exhaust on.
  NOSUPPLY  No AC, or under 60 s since AC came back or the transfer switch moved.
  SAFE      No good indoor sensor. Lead unit cools non-stop (fan only below 55 F outside).
  COOL2     Both compressors on.
  COOL1     One compressor on.
  FREE      Cooling with outdoor air. Damper open, fan on, compressors off.
  HEAT      Heat strip on.
  IDLE      Nothing on, or a unit is wanted and is waiting on one of the timers below.

"It's hot and the compressor won't start." Check in this order:
  1. MODE is SMOKE, H2 or NOSUPPLY        see above
  2. Alarm SVC_x                          service switch is in SERVICE
  3. Alarm UNIT_x_FAIL                    current switch never saw it run. It tries again
                                          30 min after the failure. RESET does not cut
                                          this short. Restarting the RTU app does, but
                                          then item 5 applies.
  4. Alarm UNIT_x_LOCKOUT                 three failures in 24 h. Press RESET, or turn the
                                          service switch to SERVICE and back.
  5. It stopped, or the RTU restarted, less than 5 min ago (7 min for Monroeville unit A)
  6. The other compressor started less than 60 s ago
  7. Heat was on in the last 10 min
  8. Alarm ON_GENERATOR                   at a one-compressor hut only the LEAD unit runs.
                                          If the other unit's current switch shows it
                                          running (welded contactor, alarm UNIT_x_STUCK),
                                          that takes the one place and the lead waits.

"It's cooled down and the compressor won't stop." It always runs at least 4 minutes.

======================================================================================
HOW THE PROGRAM IS LAID OUT
======================================================================================
  Settings          every temperature and delay, with its paragraph number
  OnDelay, Alarm    two small timers used all over
  Unit              what we remember about one wall unit
  HutController     step() runs every 5 seconds and goes through the jobs in order:
                      1 clock  2 sensors  3 smoke, hydrogen, supply  4 unit health
                      5 calls  6 lead and lag  7 compressors  8 free cooling  9 heat
                      10 fans  11 exhaust fan  12 alarms and mode

Delays run on "mono", which counts up from app start and never jumps. The wall clock
("now") is used only for the 09:00 changeover and the 24 hour failure count, because it
can be wrong until the RTU has synced.
"""

import math
from datetime import datetime, timedelta, timezone

LOCAL_TZ = "America/Indiana/Indianapolis"

try:
    from zoneinfo import ZoneInfo
    LOCAL = ZoneInfo(LOCAL_TZ)
except Exception:
    # No time zone table on this RTU. Use Eastern Standard all year, so the changeover
    # is at 10:00 instead of 09:00 in summer. Better than not starting.
    LOCAL = timezone(timedelta(hours=-5))


# ======================================================================================
# SETTINGS, the same in every hut. Change them here and nowhere else.
# Temperatures in degF, times in seconds. "SP" is the site's cool_sp_f.
# ======================================================================================
MINUTE = 60
HOUR = 3600

# Sensors [2]
INDOOR_GOOD = (0, 140)           # [2.1] outside this range the sensor is bad
OAT_GOOD = (-40, 140)            # [2.1]
OARH_GOOD = (1, 100)             # [2.1]
DISAGREE_F = 8                   # [2.4] more than this far apart ...
AGREE_F = 5                      # [2.4] ... until within this again
DISAGREE_S = 10 * MINUTE         # [2.4] for this long, both ways
SAFE_COOL_OAT_F = 55             # [2.5] no indoor sensor: cool at or above, fan below

# Cooling [3]
LEAD_ON = +2                     # [3] SP + 2
LEAD_OFF = -2                    # [3] SP - 2
LAG_ON = +5                      # [3] SP + 5 ...
LAG_ON_S = 3 * MINUTE            # [3] ... for this long
LAG_OFF = +1                     # [3] SP + 1
FAN_OVERRUN_S = 60               # [3.4] fan runs on after the compressor stops

# Free cooling [4]
FREE_OAT_ON, FREE_OAT_OFF = 60, 63       # [4.1] outdoor temperature
FREE_DEW_ON, FREE_DEW_OFF = 55, 58       # [4.1] outdoor dew point
FREE_GIVE_UP = +4                # [4.3] SP + 4 ...
FREE_GIVE_UP_S = 5 * MINUTE      # [4.3] ... for this long, go to the compressor

# Heating [5]
HEAT_ON_F, HEAT_OFF_F = 50, 55   # [5.1]
HEAT_COOL_GAP_S = 10 * MINUTE    # [5.2] between cooling and heating, either way

# Compressor protection [6], [7]. Minimum off time is per unit, in sites.json.
MIN_RUN_S = 4 * MINUTE           # [6.1]
STAGGER_S = 60                   # [6.3] one compressor start to the other
PROVE_S = 60                     # [7.1] called, no current for this long = failed
RETRY_S = 30 * MINUTE            # [7.1] failed unit is left out this long
LOCKOUT_FAILS = 3                # [7.2] this many failures ...
LOCKOUT_WINDOW_S = 24 * HOUR     # [7.2] ... inside this long = locked out
STUCK_S = 60                     # [7.3] current with no call for this long = welded

# Lead changeover [8], supply [9]
CHANGEOVER_HOUR = 9              # [8.1] local time
SUPPLY_WAIT_S = 60               # [9.2] after AC returns or the transfer switch moves

# Hydrogen and exhaust fan [10]
H2_CLEAR_S = 10 * MINUTE         # [10.1], [10.2]
EXH_ON_F, EXH_OFF_F = 88, 84     # [10.3] control temperature
EXH_START_COOLER_F = 5           # [10.3] outdoors at least this much cooler to start
EXH_STOP_COOLER_F = 2            # [10.3] outdoors less than this much cooler, stop

# Alarm levels and delays (Alarms tab of the points workbook)
TEMP_CRIT_ON_F, TEMP_CRIT_OFF_F, TEMP_CRIT_S = 100, 98, 30
TEMP_HIGH_ON_F, TEMP_HIGH_OFF_F, TEMP_HIGH_S = 90, 86, 5 * MINUTE
TEMP_LOW_ON_F, TEMP_LOW_OFF_F, TEMP_LOW_S = 45, 48, 10 * MINUTE
SENSOR_ALARM_S = 60              # SENSOR_ALL, SENSOR_FAIL, OAT_FAIL
NO_SUPPLY_ALARM_S = 30

# Housekeeping (not in the sequence)
CLOCK_OK_FROM = 1767225600       # 1 Jan 2026 UTC. Earlier than this = clock not set yet
CLOCK_OK_TO = 4102444800         # 1 Jan 2100 UTC
CLOCK_JUMP_S = 60                # clock moved more than this in one scan = it was reset
CLOCK_SYNC_S = 1 * HOUR          # the RTU should have its time by now
SAVE_RETRY_S = 10 * MINUTE       # wait before retrying a failed write to flash

LONG_AGO = -1.0e9                # "never, as far as we know", on the mono clock


# ======================================================================================
# SMALL TOOLS
# ======================================================================================
class OnDelay:
    """True once a condition has been true for so many seconds without a break."""

    def __init__(self, seconds):
        self.seconds = seconds
        self.since = None

    def update(self, condition, mono):
        if not condition:
            self.since = None
            return False
        if self.since is None:
            self.since = mono
        return mono - self.since >= self.seconds


class Alarm:
    """Goes on after "raise_if" has held for the delay. Goes off as soon as "clear_if"
    is true. In between it stays as it was."""

    def __init__(self, seconds):
        self.delay = OnDelay(seconds)
        self.on = False

    def update(self, raise_if, clear_if, mono):
        if self.delay.update(raise_if, mono):
            self.on = True
        elif clear_if:
            self.on = False
        return self.on


def good(value, limits):
    """Is this analog reading believable? A failed loop comes in as None."""
    return value is not None and limits[0] <= value <= limits[1]


def dew_point_f(temp_f, rh_pct):
    """Dew point, degF, from temperature and relative humidity (Magnus) [4.1]."""
    c = (temp_f - 32) / 1.8
    g = math.log(rh_pct / 100.0) + 17.625 * c / (243.04 + c)
    return 243.04 * g / (17.625 - g) * 1.8 + 32


class Unit:
    """One wall unit, A or B: what is fitted, what its relays are doing, its history."""

    def __init__(self, name, cfg):
        key = name.lower()
        self.name = name
        self.has_econ = bool(cfg["econ_" + key])
        self.has_heat = bool(cfg["heat_" + key])
        self.min_off_s = cfg["min_off_" + key + "_s"]

        # Relays as we last set them
        self.cool = False
        self.fan = False
        self.heat = False
        self.econ = False

        # Compressor history, on the mono clock
        self.last_start = LONG_AGO
        self.last_stop = LONG_AGO       # set on the first scan, see step()
        self.fan_until = LONG_AGO       # end of the 60 s fan run-on

        # Health [7]
        self.no_current_since = None    # called, but the current switch is open
        self.odd_current_since = None   # not called, but the current switch is closed
        self.out_until = None           # failed, waiting to retry
        self.locked_out = False
        self.failures = []              # [wall clock time, recorded since this restart?]
        self.stuck = False

        # Inputs this scan
        self.current = False            # FB_x
        self.service = False            # SVC_x
        self.available = True           # not in service, failed or locked out [3.3]

    @property
    def running_uncalled(self):
        """Current switch says it is running and we are not asking it to."""
        return self.current and not self.cool

    def start_compressor(self, mono):
        self.cool = True
        self.last_start = mono
        self.no_current_since = mono    # the 60 s to prove starts now
        self.odd_current_since = None

    def stop_compressor(self, mono):
        if self.cool:
            self.cool = False
            self.last_stop = mono       # the minimum off time starts now
            self.fan_until = mono + FAN_OVERRUN_S
            self.no_current_since = None
            self.odd_current_since = mono if self.current else None


# ======================================================================================
# THE CONTROLLER
# ======================================================================================
class HutController:

    def __init__(self, site, cfg, store):
        self.site = site
        self.cfg = cfg
        self.store = store

        self.sp = cfg["cool_sp_f"]
        self.A = Unit("A", cfg)
        self.B = Unit("B", cfg)
        self.units = (self.A, self.B)

        # Kept in flash, so a restart does not lose them [8.5]
        self.lead = self.A              # [8.4] a new RTU starts with A
        self.changeover_day = None      # day of the last 09:00 already dealt with
        self.smoke_shutdown = False
        self.h2_hold = False            # exhaust fan on for hydrogen [10.1]
        self.h2_hi_hold = False         # units off for high hydrogen [10.2]
        self._load()

        # Not kept: these start fresh after a restart
        self.first_scan = True
        self.clock_offset = None
        self.reset_was = True           # so a button held during boot is not a "press"
        self.lead_call = False
        self.lag_call = False
        self.heat_call = False
        self.cool_with = None           # this call is on "FREE", "COMP", or None = not yet
        self.outdoor_usable = False
        self.use_higher = False         # indoor sensors disagree [2.4]
        self.gen_was = None
        self.ac_was_lost = False
        self.supply_back_at = LONG_AGO  # when the 60 s wait started [9.2]
        self.no_ac = False
        self.supply_ok = True
        self.exh_for_heat = False       # exhaust fan on for temperature [10.3]
        self.last_cooling = LONG_AGO    # last scan with a compressor or damper on [5.2]
        self.last_heating = LONG_AGO

        self.t_lag = OnDelay(LAG_ON_S)
        self.t_free_give_up = OnDelay(FREE_GIVE_UP_S)
        self.t_apart = OnDelay(DISAGREE_S)
        self.t_together = OnDelay(DISAGREE_S)
        self.t_h2_clear = OnDelay(H2_CLEAR_S)
        self.t_h2_hi_clear = OnDelay(H2_CLEAR_S)

        self.a_temp_crit = Alarm(TEMP_CRIT_S)
        self.a_temp_high = Alarm(TEMP_HIGH_S)
        self.a_temp_low = Alarm(TEMP_LOW_S)
        self.a_sensor_all = Alarm(SENSOR_ALARM_S)
        self.a_sensor_fail = Alarm(SENSOR_ALARM_S)
        self.a_oat_fail = Alarm(SENSOR_ALARM_S)
        self.a_no_supply = Alarm(NO_SUPPLY_ALARM_S)

    def other(self, unit):
        return self.B if unit is self.A else self.A

    # ----------------------------------------------------------------------------------
    # Every 5 seconds
    # ----------------------------------------------------------------------------------
    def step(self, now, mono, inp):
        if self.first_scan:
            self.first_scan = False
            # [6.4] We don't know what was running before the restart, so take it that
            # both compressors stopped just now. That holds off heat for 10 min too [5.2].
            for u in self.units:
                u.last_stop = mono
            self.last_cooling = mono

        # What has been running up to this scan. Used for the 10 minute gap [5.2].
        if any(u.cool or u.econ for u in self.units):
            self.last_cooling = mono
        if any(u.heat for u in self.units):
            self.last_heating = mono

        # A RESET press is the button going from 0 to 1. Holding it, or a jammed button,
        # counts once.
        reset_pressed = bool(inp["RESET"]) and not self.reset_was
        self.reset_was = bool(inp["RESET"])

        self._clock(now, mono)                          # 1
        self._sensors(inp, mono)                        # 2
        self._smoke(inp, reset_pressed)                 # 3
        self._hydrogen(inp, mono)
        self._supply(inp, mono)
        self._unit_health(inp, now, mono, reset_pressed)  # 4

        # Order of priority [1.4]: smoke, high hydrogen and loss of supply open every
        # relay on both units, whatever anything below would like.
        self.units_allowed = (not self.smoke_shutdown and not self.h2_hi_hold
                              and self.supply_ok)

        self._calls(mono)                               # 5
        self._lead_and_lag(now, mono)                   # 6
        self._compressors(mono)                         # 7
        self._free_cooling(mono)                        # 8
        self._heat(mono)                                # 9
        self._fans(mono)                                # 10
        exhaust = self._exhaust_fan()                   # 11
        alarms = self._alarms(inp, mono)                # 12
        mode = self._mode()

        self._save_if_changed(mono)

        out = {"EXH": int(exhaust), "ALARMS": alarms, "LEAD": self.lead.name, "MODE": mode}
        for u in self.units:
            out["COOL_" + u.name] = int(u.cool)
            out["FAN_" + u.name] = int(u.fan)
            out["HEAT_" + u.name] = int(u.heat)
            out["ECON_" + u.name] = int(u.econ)
        return out

    # ----------------------------------------------------------------------------------
    # 1  Clock
    # ----------------------------------------------------------------------------------
    def _clock(self, now, mono):
        """Notice when the RTU's clock is corrected, usually just after a cold start."""
        self.clock_ok = CLOCK_OK_FROM <= now <= CLOCK_OK_TO
        offset = now - mono
        self.clock_moved = 0.0
        if self.clock_offset is not None and abs(offset - self.clock_offset) > CLOCK_JUMP_S:
            self.clock_moved = offset - self.clock_offset
            # Failures logged since this restart were stamped with the wrong time.
            # Move them by the same amount. Older ones from flash are left alone.
            for u in self.units:
                for f in u.failures:
                    if f[1]:
                        f[0] += self.clock_moved
        self.clock_offset = offset

    # ----------------------------------------------------------------------------------
    # 2  Sensors and control temperature [2]
    # ----------------------------------------------------------------------------------
    def _sensors(self, inp, mono):
        t1, t2 = inp["T1"], inp["T2"]
        self.t1_good = good(t1, INDOOR_GOOD)
        self.t2_good = self.cfg["t2_fitted"] and good(t2, INDOOR_GOOD)

        # [2.4] Two good sensors a long way apart: believe the higher one
        both = self.t1_good and self.t2_good
        apart = round(abs(t1 - t2), 2) if both else None
        if self.t_apart.update(both and apart > DISAGREE_F, mono):
            self.use_higher = True
        if self.t_together.update(both and apart <= AGREE_F, mono):
            self.use_higher = False

        # self.temp is the control temperature, or None with no good sensor [2.5].
        # (Rounded so that 79.99999 counts as 80.)
        if both:
            self.temp = max(t1, t2) if self.use_higher else round((t1 + t2) / 2, 2)
        elif self.t1_good:
            self.temp = t1
        elif self.t2_good:
            self.temp = t2
        else:
            self.temp = None

        # Outdoor probe
        self.oat = inp["OAT"] if good(inp["OAT"], OAT_GOOD) else None
        self.oarh = inp["OARH"] if good(inp["OARH"], OARH_GOOD) else None

        # [4.1] Can we use outdoor air? Easier to stay usable than to become usable.
        if self.oat is None or self.oarh is None:
            self.outdoor_usable = False
        else:
            dew = dew_point_f(self.oat, self.oarh)
            if self.outdoor_usable:
                self.outdoor_usable = self.oat <= FREE_OAT_OFF and dew <= FREE_DEW_OFF
            else:
                self.outdoor_usable = self.oat <= FREE_OAT_ON and dew <= FREE_DEW_ON

    # ----------------------------------------------------------------------------------
    # 3  Smoke [11], hydrogen [10], loss of supply [9]
    # ----------------------------------------------------------------------------------
    def _smoke(self, inp, reset_pressed):
        if inp["SMOKE"]:
            self.smoke_shutdown = True
        elif reset_pressed:
            self.smoke_shutdown = False

    def _hydrogen(self, inp, mono):
        # [10.4] No detector fitted: the inputs are loose wires, so ignore them
        fitted = self.cfg["h2_fitted"]
        self.h2_lo = fitted and bool(inp["H2_LO"])
        self.h2_hi = fitted and bool(inp["H2_HI"])

        # [10.1] Either level: exhaust fan, until both have been off 10 minutes
        if self.h2_lo or self.h2_hi:
            self.h2_hold = True
        if self.t_h2_clear.update(not (self.h2_lo or self.h2_hi), mono):
            self.h2_hold = False

        # [10.2] High level: units off as well, until it has been off 10 minutes
        if self.h2_hi:
            self.h2_hi_hold = True
        if self.t_h2_hi_clear.update(not self.h2_hi, mono):
            self.h2_hi_hold = False

        if not fitted:
            self.h2_hold = self.h2_hi_hold = False

    def _supply(self, inp, mono):
        self.on_gen = bool(inp["GEN_ON"])
        self.no_ac = not inp["MAINS"] and not self.on_gen                        # [9.1]

        # [9.3] The switch back to utility is too quick for us to see the power go off.
        # If GEN_ON has changed either way, the units have just been without power.
        transferred = self.gen_was is not None and self.on_gen != self.gen_was
        self.gen_was = self.on_gen

        # [9.2] AC has to have been back for 60 s before any unit relay may close.
        # The 60 s starts on the first scan that sees AC back, or sees the transfer.
        if self.no_ac:
            self.ac_was_lost = True
        elif self.ac_was_lost or transferred:
            self.ac_was_lost = False
            self.supply_back_at = mono
        self.supply_ok = (not self.no_ac
                          and mono - self.supply_back_at >= SUPPLY_WAIT_S)

    # ----------------------------------------------------------------------------------
    # 4  Unit health: service switch, proof of running, welded contactor [7]
    # ----------------------------------------------------------------------------------
    def _unit_health(self, inp, now, mono, reset_pressed):
        for u in self.units:
            u.current = bool(inp["FB_" + u.name])
            was_in_service = u.service
            u.service = bool(inp["SVC_" + u.name])

            # [7.2] RESET, or the service switch to SERVICE and back, clears a lockout
            # and the failure count. It does not shorten the 30 minute wait in [7.1].
            if reset_pressed or (was_in_service and not u.service):
                u.locked_out = False
                u.failures = []

            # If someone runs the compressor by hand in SERVICE, the minimum off time
            # counts from when it really stopped.
            if u.service and u.current:
                u.last_stop = mono

            # [7.1] Called, and no current for 60 s. Either it never started or it
            # dropped out later.
            if not u.cool or u.current:
                u.no_current_since = None
            elif u.no_current_since is None:
                u.no_current_since = mono
            elif mono - u.no_current_since >= PROVE_S:
                self._unit_failed(u, now, mono)

            if u.out_until is not None and mono >= u.out_until:
                u.out_until = None                      # 30 min is up, may be used again

            # [7.3] Not called, and current for 60 s: the contactor has welded shut.
            # The alarm stays until the current stops.
            if not u.current:
                u.odd_current_since = None
                u.stuck = False
            elif u.running_uncalled:
                if u.odd_current_since is None:
                    u.odd_current_since = mono
                elif mono - u.odd_current_since >= STUCK_S:
                    u.stuck = True

            u.available = not u.service and u.out_until is None and not u.locked_out

    def _unit_failed(self, u, now, mono):
        u.stop_compressor(mono)
        u.failures = [f for f in u.failures if now - f[0] <= LOCKOUT_WINDOW_S]
        u.failures.append([now, True])
        if len(u.failures) >= LOCKOUT_FAILS:
            u.locked_out = True                         # [7.2]
        else:
            u.out_until = mono + RETRY_S                # [7.1]

    # ----------------------------------------------------------------------------------
    # 5  Calls: what the temperature is asking for. Nothing is switched here.
    # ----------------------------------------------------------------------------------
    def _calls(self, mono):
        t, sp = self.temp, self.sp

        if t is None:
            # [2.5] No indoor sensor: no lag and no heat. The lead call is left as it
            # was, ready for when a sensor comes back.
            self.lag_call = False
            self.heat_call = False
            self.t_lag.update(False, mono)
            return

        # Lead stage [3]
        if t >= sp + LEAD_ON:
            self.lead_call = True
        elif t <= sp + LEAD_OFF:
            self.lead_call = False

        # Lag stage [3]. Does not depend on the lead running [3.2].
        # No lag if only one unit is available [3.3].
        two_units = self.A.available and self.B.available
        if self.t_lag.update(two_units and t >= sp + LAG_ON, mono):
            self.lag_call = True
        if t <= sp + LAG_OFF or not two_units:
            self.lag_call = False

        # Heat [5.1]
        if t <= HEAT_ON_F:
            self.heat_call = True
        elif t >= HEAT_OFF_F:
            self.heat_call = False

    # ----------------------------------------------------------------------------------
    # 6  Which unit leads [8]
    # ----------------------------------------------------------------------------------
    def _lead_and_lag(self, now, mono):
        # [8.3] Lead not available: the other one takes over at once and keeps the lead
        if not self.lead.available and self.other(self.lead).available:
            self.lead = self.other(self.lead)

        # [8.1] Daily changeover. We keep the date of the last 09:00 dealt with. When
        # there has been a newer 09:00 than that, one change is due, however late it is
        # and however many were missed [8.4].
        if not self.clock_ok:
            return                                      # clock not set, wait for it

        local = datetime.fromtimestamp(now, LOCAL)
        day = local.date()
        if local.hour < CHANGEOVER_HOUR:
            day -= timedelta(days=1)                    # today's 09:00 is still to come
        latest = day.isoformat()
        tomorrow = (day + timedelta(days=1)).isoformat()

        if self.changeover_day is None:
            # [8.4] New RTU: start with A and wait for the next 09:00
            self.changeover_day = latest
            self.new_rtu = True
        elif self.new_rtu and self.clock_moved:
            self.changeover_day = latest                # clock has just been put right
        elif self.changeover_day > tomorrow and mono > CLOCK_SYNC_S:
            # The date in flash is days ahead. It was saved while the clock was wrong,
            # and would block the changeover until that date came round.
            self.changeover_day = latest

        if latest <= self.changeover_day:
            return                                      # nothing due

        if not self.other(self.lead).available:
            self.changeover_day = latest                # [8.2] skip it until tomorrow
            return

        # [8.1] Wait until nothing is called for and no compressor is running
        busy = (self.lead_call or self.lag_call or self.heat_call
                or self._safe_cooling() or any(u.cool for u in self.units))
        if not busy:
            self.lead = self.other(self.lead)
            self.changeover_day = latest
            self.new_rtu = False

    # ----------------------------------------------------------------------------------
    # 7  Compressors [3], [6], [9.4]
    # ----------------------------------------------------------------------------------
    def _safe_cooling(self):
        """[2.5] No indoor sensor, and warm enough outside (or unknown) to need cooling."""
        return self.temp is None and (self.oat is None or self.oat >= SAFE_COOL_OAT_F)

    def _compressors(self, mono):
        lead, lag = self.lead, self.other(self.lead)

        self._choose_free_or_compressor(mono)

        # What we would like
        if self.temp is None:
            want_lead, want_lag = self._safe_cooling(), False                    # [2.5]
        else:
            on_free = self.cool_with == "FREE"
            want_lead = self.lead_call and not on_free
            want_lag = self.lag_call and not on_free                             # [4.5]

        # What we are allowed. The lead goes first, so if both are ready on the same
        # scan the lead starts and the lag waits out its 60 s [6.3].
        for u, wanted in ((lead, want_lead), (lag, want_lag)):
            if u.cool:
                min_run_done = mono - u.last_start >= MIN_RUN_S                  # [6.1]
                if (not self.units_allowed or not u.available
                        or self._over_generator_limit(u)
                        or (not wanted and min_run_done)):
                    u.stop_compressor(mono)
            elif wanted and self._may_start(u, mono):
                u.start_compressor(mono)

        if any(u.cool for u in self.units):
            self.cool_with = "COMP"         # [4.5] and stay on it until the call ends

    def _may_start(self, u, mono):
        """Every condition that has to be met before a compressor relay closes."""
        other = self.other(u)
        return (self.units_allowed                                      # [1.4]
                and u.available                                         # [3.3]
                and mono - u.last_stop >= u.min_off_s                   # [6.2]
                and mono - other.last_start >= STAGGER_S                # [6.3]
                and mono - self.last_heating >= HEAT_COOL_GAP_S         # [5.2]
                and self._generator_has_room(u))                        # [9.4]

    def _generator_has_room(self, u):
        """[9.4] This is the rule that keeps Grabill from tripping its generator.

        If gen_max_comp is 1, only the lead may start. The lag waits even while the lead
        is sitting out its minimum off time.

        A compressor with a welded contactor is a load on the generator even though we
        didn't ask for it, so the current switch counts as well as our own relay.
        """
        if not self.on_gen:
            return True
        if self.cfg["gen_max_comp"] < 2:
            other = self.other(u)
            return u is self.lead and not other.cool and not other.current
        return True

    def _over_generator_limit(self, u):
        """Already running on generator, and the other one turns out to be welded on."""
        return (self.on_gen and self.cfg["gen_max_comp"] < 2
                and self.other(u).stuck)

    # ----------------------------------------------------------------------------------
    # 8  Free cooling [4]
    # ----------------------------------------------------------------------------------
    def _free_unit(self):
        """The unit whose damper we would use, or None. Lead first, then the other."""
        if any(u.stuck for u in self.units):
            return None                     # [4.5] never with a compressor running
        for u in (self.lead, self.other(self.lead)):
            if u.has_econ and u.available:
                return u
        return None

    def _choose_free_or_compressor(self, mono):
        """Settle how this cooling call is met. Once it is on the compressor it stays
        there until the call ends [4.3], [4.4], [4.5]."""
        hot_on_free = self.t_free_give_up.update(
            self.temp is not None and self.temp >= self.sp + FREE_GIVE_UP
            and any(u.econ for u in self.units), mono)

        if self.temp is None:
            return                                      # [2.5] no free cooling
        if not self.lead_call:
            self.cool_with = None
        elif self.cool_with == "FREE":
            if hot_on_free or not self.outdoor_usable or self._free_unit() is None:
                self.cool_with = "COMP"                 # [4.3], [4.4]
        elif self.cool_with is None:
            if (self.outdoor_usable and self._free_unit() is not None
                    and not any(u.cool for u in self.units)):
                self.cool_with = "FREE"                 # [4.2]

    def _free_cooling(self, mono):
        damper = None
        if (self.cool_with == "FREE" and self.temp is not None
                and self.units_allowed
                and not any(u.cool for u in self.units)                          # [4.5]
                and mono - self.last_heating >= HEAT_COOL_GAP_S):                # [5.2]
            damper = self._free_unit()
        for u in self.units:
            u.econ = u is damper                        # one damper at a time [4.2]

    # ----------------------------------------------------------------------------------
    # 9  Heat [5]
    # ----------------------------------------------------------------------------------
    def _heat(self, mono):
        strip = None
        if (self.heat_call and self.units_allowed
                and not self.on_gen                                              # [5.3]
                and not any(u.cool or u.econ for u in self.units)
                and mono - self.last_cooling >= HEAT_COOL_GAP_S):                # [5.2]
            for u in (self.lead, self.other(self.lead)):                         # [5.1]
                if u.has_heat and u.available:
                    strip = u
                    break
        for u in self.units:
            u.heat = u is strip

    # ----------------------------------------------------------------------------------
    # 10  Indoor fans [3.4]
    # ----------------------------------------------------------------------------------
    def _fans(self, mono):
        for u in self.units:
            wanted = (u.cool or u.heat or u.econ
                      or mono < u.fan_until                      # 60 s run-on
                      or u.stuck)                                # [7.3] welded contactor
            if u is self.lead and u.available and self.temp is None \
                    and not self._safe_cooling():
                wanted = True                                    # [2.5] fan only
            # Service switch: no relay closes on that unit, someone may have hands in it
            u.fan = wanted and self.units_allowed and not u.service

    # ----------------------------------------------------------------------------------
    # 11  DC exhaust fan [10]
    # ----------------------------------------------------------------------------------
    def _exhaust_fan(self):
        no_unit = not self.A.available and not self.B.available

        # [10.3] For temperature, when the wall units can't do it
        if self.temp is None or self.oat is None:
            self.exh_for_heat = False
        else:
            cooler = round(self.temp - self.oat, 2)     # how much cooler it is outside
            if self.exh_for_heat:
                units_back = self.supply_ok and not no_unit
                if (self.temp <= EXH_OFF_F or cooler < EXH_STOP_COOLER_F or units_back):
                    self.exh_for_heat = False
            elif ((self.no_ac or no_unit)
                    and self.temp >= EXH_ON_F and cooler >= EXH_START_COOLER_F):
                self.exh_for_heat = True

        # Smoke beats everything [11.1]. Hydrogen runs it whatever the temperature [10.1].
        return (bool(self.cfg["exh_fitted"]) and not self.smoke_shutdown
                and (self.h2_hold or self.exh_for_heat))

    # ----------------------------------------------------------------------------------
    # 12  Alarms and mode (codes and delays from the points workbook)
    # ----------------------------------------------------------------------------------
    def _alarms(self, inp, mono):
        t = self.temp
        seen = t is not None        # no reading: a temperature alarm stays as it was
        no_indoor = t is None
        if self.cfg["t2_fitted"]:
            one_bad = self.t1_good != self.t2_good
        else:
            one_bad = False
        oat_bad = self.oat is None or self.oarh is None

        active = {
            "SMOKE": self.smoke_shutdown,
            "H2_HIGH": self.h2_hi,
            "H2_LOW": self.h2_lo,
            "TEMP_CRIT": self.a_temp_crit.update(
                seen and t >= TEMP_CRIT_ON_F, seen and t < TEMP_CRIT_OFF_F, mono),
            "TEMP_HIGH": self.a_temp_high.update(
                seen and t >= TEMP_HIGH_ON_F, seen and t < TEMP_HIGH_OFF_F, mono),
            "TEMP_LOW": self.a_temp_low.update(
                seen and t <= TEMP_LOW_ON_F, seen and t > TEMP_LOW_OFF_F, mono),
            "SENSOR_ALL": self.a_sensor_all.update(no_indoor, not no_indoor, mono),
            "SENSOR_FAIL": self.a_sensor_fail.update(one_bad, not one_bad, mono),
            "SENSOR_DISAGREE": self.use_higher,
            "OAT_FAIL": self.a_oat_fail.update(oat_bad, not oat_bad, mono),
            "NO_SUPPLY": self.a_no_supply.update(self.no_ac, not self.no_ac, mono),
            "ON_GENERATOR": self.on_gen,
        }
        for u in self.units:
            active["UNIT_" + u.name + "_FAIL"] = u.out_until is not None
            active["UNIT_" + u.name + "_LOCKOUT"] = u.locked_out
            active["UNIT_" + u.name + "_STUCK"] = u.stuck
            active["SVC_" + u.name] = u.service
        return [code for code, on in active.items() if on]

    def _mode(self):
        """The first one that applies, from the top (Modes tab)."""
        compressors = int(self.A.cool) + int(self.B.cool)
        if self.smoke_shutdown:
            return "SMOKE"
        if self.h2_hi_hold:
            return "H2"
        if not self.supply_ok:
            return "NOSUPPLY"
        if self.temp is None:
            return "SAFE"
        if compressors == 2:
            return "COOL2"
        if compressors == 1:
            return "COOL1"
        if self.A.econ or self.B.econ:
            return "FREE"
        if self.A.heat or self.B.heat:
            return "HEAT"
        return "IDLE"

    # ----------------------------------------------------------------------------------
    # Flash memory [8.5]. Written only when something in it changes, normally once a day.
    # ----------------------------------------------------------------------------------
    def _to_save(self):
        return {
            "lead": self.lead.name,
            "changeover_day": self.changeover_day,
            "smoke_shutdown": self.smoke_shutdown,
            "h2_hold": self.h2_hold,            # so a restart can't cut the 10 min short
            "h2_hi_hold": self.h2_hi_hold,
            "locked_out": {u.name: u.locked_out for u in self.units},
            "failures": {u.name: [round(f[0]) for f in u.failures] for u in self.units},
        }

    def _save_if_changed(self, mono):
        data = self._to_save()
        if data == self.saved or mono < self.next_save:
            return
        try:
            self.store.save(data)
            self.saved = data
        except Exception:
            # Bad flash must not stop the cooling. Carry on and try again later.
            self.next_save = mono + SAVE_RETRY_S

    def _load(self):
        self.saved = None
        self.next_save = LONG_AGO
        self.new_rtu = False
        try:
            d = self.store.load()
            if not d:
                return                          # new RTU: keep the starting values
            self.lead = self.B if d.get("lead") == "B" else self.A
            if isinstance(d.get("changeover_day"), str):
                self.changeover_day = d["changeover_day"]
            self.smoke_shutdown = bool(d.get("smoke_shutdown"))
            self.h2_hold = bool(d.get("h2_hold"))
            self.h2_hi_hold = bool(d.get("h2_hi_hold"))
            for u in self.units:
                u.locked_out = bool(d.get("locked_out", {}).get(u.name))
                u.failures = [[t, False] for t in d.get("failures", {}).get(u.name, [])]
            self.saved = d
        except Exception:
            # Unreadable flash: run on whatever we got rather than not run at all
            pass
