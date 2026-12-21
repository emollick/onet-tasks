# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## governor.py

[Open the file](output/governor.py) · Python code, 23 KB

```
# governor.py    pump panel governor, J1214 Walnut Fork brush tender
#
# Runs in bench_sim.py rev D.  Called every 50 ms.  Plain python, standard math only.
#
# THE IDEA
#   A centrifugal pump makes pressure as speed squared.  From the two transducers
#   and engine speed we can work out, every 50 ms, the engine speed that would give
#   the set pressure with the nozzles exactly as they are right now:
#
#       needed_rpm = 1000 * sqrt( ((set / psi) * (intake + A*krpm^2) - intake) / A )
#
#   When psi = set this comes out equal to the speed we are already at, so it
#   settles on the setting with no offset.  There is no integrator, so there is
#   nothing to wind up while the water is gone (the J1187 code wound up to 2,400 rpm).
#
# WHAT SITS ON TOP OF IT
#   - PARKED (brake set, neutral, not moving): TSC1 mode 1, engine holds pressure.
#   - ROLLING (anything else with the pump in): TSC1 mode 3 ONLY.  The driver's foot
#     runs the engine, the panel just caps it.  The panel never drives the truck.
#   - Suction guard: backs engine off when the intake nears the point where the
#     pump starves.  More throttle makes less pressure past that point.
#   - Water-lost guard: goes to the speed that cannot make more than the set
#     pressure even with every nozzle shut, and waits there for the water.
#   - Bad discharge signal: holds engine speed.  Does NOT drop to idle on a crew.
#   - Red IDLE button, brake, neutral or PTO lost: to idle and STAYS there until
#     somebody pushes IDLE and turns the selector OFF and back on.
#
# EXTRA OUTPUTS for the port (the simulator ignores them)
#   buzzer -> DO-1 panel and DO-2 cab, both.   ok_light -> DO-3.
#   psi, intake -> scaled readings for the panel screen.

import math

DT = 0.05                  # s, task time.  Everything below is built around 50 ms.

# ---- this truck ---------------------------------------------------------------
DISCH_LO, DISCH_HI = 0.0, 500.0        # AI-1 range, psi at 4 / 20 mA (J1187 was 600)
INTAKE_LO, INTAKE_HI = -15.0, 185.0    # AI-2 range, psi at 4 / 20 mA (J1187 was 285)
A_PUMP = 52.55             # psi per (1000 engine rpm)^2, shakedown run 1
H_TANK = 1.31              # psi at the pump intake, tank valve open, no flow
SUCT_AVAIL = 13.25         # psi, barometer less vapor pressure, runs 9 and 10
SUCT_NEED = 0.96           # psi per (1000 engine rpm)^2, runs 9 and 10
IDLE = 700.0               # rpm
N_MAX = 2260.0             # rpm.  x 1.32 = 2,983 at the PTO, which is good to 3,000
N_PTO_LIMIT = 2273.0       # rpm.  x 1.32 = 3,000

# ---- rolling ------------------------------------------------------------------
ROLL_CAP = 1118.0          # rpm = 2.92 mph, 1st gear LOW range, converter locked
LOW_RATIO = 330.0          # rpm per mph.  1st low is 382, reverse low 361, next lowest 204
ROLL_MPH = 3.0             # mph, do not pass

# ---- pressure control ---------------------------------------------------------
SET_MIN, SET_MAX = 70.0, 300.0         # psi, spec 7.3
SET_RATE = 25.0            # psi per s, how fast the working set point is allowed to climb
T_FILT = 0.10              # s, filter on pressures and speed
T_XDCR = 0.10              # s, transducer lag.  Speed is delayed the same so they line up
T_SMOOTH = 0.60            # s, extra smoothing on small corrections
BIG_MOVE = 25.0            # rpm, anything bigger than this skips the smoothing
LEAD_S = 0.90              # s, look-ahead while nozzles are closing
T_TREND = 0.20             # s, filter used to see which way the needed speed is going
TREND_MIN = 40.0           # rpm per s, ignore anything slower than this (noise)
LEAD_MAX = 350.0           # rpm, most the look-ahead may take off
OVER_SHUTOFF = 500.0       # rpm above the no-flow speed, hard ceiling in PSI mode
PSI_CEILING = 300.0        # psi, RPM mode will not go over this

# ---- suction guard and water lost ---------------------------------------------
GUARD_ON = 0.9             # psi above the starving point: start backing off
GUARD_OFF = 1.4            # psi above the starving point: OK to come back up
GUARD_DN = 350.0           # rpm per s, backing off at full starve
GUARD_UP = 40.0            # rpm per s, coming back
LOST_RATIO = 0.45          # under this share of what the pump should make = losing water
BACK_RATIO = 0.55          # over this share = water is back
DRY_RATIO = 0.08           # under this share there is nothing in the pump at all
DRY_WAIT = 10.0            # s dry, then idle and stay there

# ---- limits on signals --------------------------------------------------------
MA_LOW, MA_HIGH = 3.85, 20.2   # mA, outside this the wire or transducer is bad
FROZEN_MA = 0.005          # mA.  Both signals on this truck jitter more than this ...
FROZEN_D_S = 0.6           # s      ... within this long, discharge
FROZEN_I_S = 1.0           # s      ... within this long, intake (quieter signal)
JITTER_MIN = 10            # jitters seen at idle before we trust the "dead steady" check
STUCK_RPM = 100.0          # or: engine moved this much and the reading did not budge
TOO_HIGH_PSI = 40.0        # psi over the most this pump can make at this speed


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def ramp_to(x, target, step):
    return clamp(target, x - step, x + step)


def shutoff_rpm(psi, head):
    """engine speed that makes psi with nothing flowing"""
    return 1000.0 * math.sqrt(max(0.0, psi - head) / A_PUMP)


class Governor:
    def __init__(self):
        # filtered readings
        self.psi = None            # discharge, psi
        self.pin = H_TANK          # intake, psi
        self.n_x = IDLE            # engine rpm, delayed like the transducer
        self.n = IDLE              # engine rpm, delayed and filtered to match psi
        self.head = H_TANK         # intake pressure we have been running on, slow
        self.n_last = IDLE         # last believable engine speed
        # interlocks
        self.parked = False
        self.t_brake = 9.0         # s the brake switch has read "off"
        self.t_move = 9.0          # s of neutral lost or truck moving
        self.t_pto = 9.0           # s of PTO lost
        self.armed = False         # IDLE pushed since the last trip
        self.running = False
        self.prev_mode = "OFF"
        self.trip = ""             # why we stopped, for the screen
        # rolling
        self.t_low = 0.0           # s of proof that we are in low range
        self.t_high = 0.0
        self.low_ok = False
        self.roll_trim = 0.0
        self.roll_stop = False     # red button pushed while rolling
        self.t_over = 0.0
        # pressure control
        self.start_run(H_TANK, IDLE)
        # signal checks
        self.bad_d = 0.0
        self.bad_i = 0.0
        self.hold = False          # discharge signal bad, speed held
        self.anchor = 0.0
        self.t_frozen = 0.0
        self.n_anchor = IDLE
        self.jit_d = 0
        self.anchor_i = 0.0
        self.t_frozen_i = 0.0
        self.jit_i = 0
        self.t_toohigh = 0.0
        self.t_bus = 0.0
        self.t_nofollow = 0.0
        self.t_overspeed = 0.0
        self.t_overpsi = 0.0
        self.t_short = 0.0
        # buzzer
        self.old_alarms = []
        self.t_buzz = 0.0

    def start_run(self, psi, n):
        """called each time the governor takes hold of the engine"""
        self.sp = psi              # working set point starts from the pressure we have
        self.cmd = n
        self.need = n              # needed speed
        self.slow = n              # same, slower, gives the trend
        self.cap = N_MAX           # suction guard ceiling
        self.lost = False
        self.t_lost = 0.0
        self.t_back = 0.0
        self.t_dry = 0.0
        self.hold = False
        self.keep_new = n          # command up to 1 s ago
        self.keep_old = n          # command 1 to 2 s ago, what HOLD goes back to
        self.t_keep = 0.0

    def stop_run(self, why):
        self.running = False
        self.armed = False
        self.trip = why

    # ---------------------------------------------------------------------------
    def step(self, t, inp):
        alarms = []

        # 1. ENGINE SPEED --------------------------------------------------------
        n_raw = inp["n_eng_rpm"]
        if n_raw is None or not (300.0 < n_raw < 3500.0):
            self.t_bus += DT
            n_raw = self.n_last            # ride through on the last good one
        else:
            self.t_bus = 0.0
            self.n_last = n_raw
        bus_bad = self.t_bus >= 0.5
        if bus_bad:
            alarms.append("NO ENGINE SPEED")

        # 2. TRANSDUCERS ---------------------------------------------------------
        ma = inp["p_disch_ma"]
        mi = inp["p_intake_ma"]

        # A live transducer jitters.  Count it while we sit at idle.  If a replacement
        # transducer turns out to be dead smooth, the "dead steady" check stays off.
        at_idle = not self.running and n_raw < IDLE + 30.0

        # intake.  Off scale or dead steady is bad.  Carry on using plain tank head.  The
        # suction guard is blind then, but the water-lost guard and the OVER_SHUTOFF
        # ceiling still stop a runaway.
        if abs(mi - self.anchor_i) > FROZEN_MA:
            self.anchor_i = mi
            self.t_frozen_i = 0.0
            if at_idle:
                self.jit_i = min(1000, self.jit_i + 1)
        else:
            self.t_frozen_i += DT
        if mi < MA_LOW or mi > MA_HIGH or (self.t_frozen_i >= FROZEN_I_S
                                              and self.jit_i >= JITTER_MIN):
            self.bad_i = min(1.0, self.bad_i + DT)
        else:
            self.bad_i = max(0.0, self.bad_i - DT)
        intake_bad = self.bad_i >= 0.15
        if intake_bad:
            alarms.append("INTAKE GAUGE BAD")
            self.pin = H_TANK
            self.head = H_TANK
        elif self.bad_i == 0.0:
            p = INTAKE_LO + (mi - 4.0) / 16.0 * (INTAKE_HI - INTAKE_LO)
            self.pin += (p - self.pin) * DT / (T_FILT + DT)

        # engine speed delayed the same as the pressure reading
        self.n_x += (n_raw - self.n_x) * DT / (T_XDCR + DT)
        self.n += (self.n_x - self.n) * DT / (T_FILT + DT)

        # discharge.  Three ways to be bad: off scale, dead steady, or higher than
        # this pump can make at this speed
        off_scale = ma < MA_LOW or ma > MA_HIGH
        if abs(ma - self.anchor) > FROZEN_MA:
            self.anchor = ma
            self.n_anchor = n_raw
            self.t_frozen = 0.0
            if at_idle:
                self.jit_d = min(1000, self.jit_d + 1)
        else:
            self.t_frozen += DT
        p = DISCH_LO + (ma - 4.0) / 16.0 * (DISCH_HI - DISCH_LO)
        most = max(self.pin, self.head) + A_PUMP * (self.n / 1000.0) ** 2
        if p > most + TOO_HIGH_PSI and not intake_bad:
            self.t_toohigh += DT
        else:
            self.t_toohigh = 0.0
        frozen = self.t_frozen >= FROZEN_D_S and (
            self.jit_d >= JITTER_MIN or abs(n_raw - self.n_anchor) > STUCK_RPM)
        bad_now = off_scale or frozen or self.t_toohigh >= 0.75
        if bad_now:
            self.bad_d = 1.0
        else:
            self.bad_d = max(0.0, self.bad_d - DT)    # needs 1 s of good signal to clear
        disch_bad = self.bad_d > 0.0
        if disch_bad:
            alarms.append("DISCHARGE GAUGE BAD")
        if not bad_now:
            if self.psi is None:
                self.psi = p
            self.psi += (p - self.psi) * DT / (T_FILT + DT)
        psi = max(0.0, self.psi or 0.0)

        # 3. INTERLOCKS ----------------------------------------------------------
        # The brake switch on this truck drops out for up to 0.15 s at a time above
        # about 1,900 rpm (11/5 log).  With the trans still in neutral and the truck
        # still, give it half a second.  Neutral lost or wheels turning gets 0.15 s.
        mph = inp["mph"]
        self.t_brake = 0.0 if inp["park_brake"] else self.t_brake + DT
        self.t_move = 0.0 if (inp["neutral"] and mph < 0.5) else self.t_move + DT
        self.t_pto = 0.0 if inp["pto_engaged"] else self.t_pto + DT
        pto_on = self.t_pto < 0.12
        self.parked = self.t_brake < 0.5 and self.t_move < 0.12

        if self.running:
            if not pto_on:
                self.stop_run("PTO OUT")
            elif self.t_move >= 0.12:
                self.stop_run("IN GEAR OR MOVING")
            elif not self.parked:
                self.stop_run("PARK BRAKE OFF")
        if not (self.parked and pto_on):
            self.armed = False             # parking again takes a fresh push of IDLE

        # red button: idle now, and stay there
        if inp["idle_btn"]:
            if self.running:
                self.running = False
                self.trip = "IDLE PUSHED"
            if self.parked and pto_on:
                self.armed = True
            elif pto_on:
                self.roll_stop = True      # man alongside wants it slowed down

        # start only on the selector leaving OFF
        mode = inp["mode"]
        if mode == "OFF" or self.parked:
            self.roll_stop = False
        if mode == "OFF":
            self.running = False
            if self.armed:
                self.trip = ""
        elif self.prev_mode == "OFF" and self.armed and not inp["idle_btn"]:
            self.running = True
            self.trip = ""
            self.start_run(psi, clamp(self.n, IDLE, N_MAX))
        self.prev_mode = mode
        if mode == "OFF" or self.parked or not pto_on:
            self.low_ok = False            # low range has to be proven again each time
            self.t_low = 0.0
            self.t_high = 0.0

        # engine overspeeding the PTO (driver's foot, or downhill)
        if pto_on and n_raw > N_PTO_LIMIT + 15.0:
            self.t_overspeed += DT
        else:
            self.t_overspeed = 0.0
        if self.t_overspeed >= 0.5:
            alarms.append("PTO OVERSPEED")

        # 4. PICK WHAT TO DO -----------------------------------------------------
        if not pto_on:
            # pump out of gear: let go of the engine altogether
            if mode != "OFF" and self.trip == "PTO OUT":
                alarms.append("PTO OUT")
            out_mode, rpm, state = 0, 0.0, "PTO OUT"

        elif mode == "OFF":
            # driver has the pedal.  Cap it so the PTO cannot be over-sped.
            out_mode, rpm, state = 3, N_MAX, "OFF"

        elif not self.parked:
            out_mode, rpm, state = self.rolling(inp, n_raw, mph, alarms)

        elif not self.running:
            if self.trip == "" or self.trip == "IDLE PUSHED":
                alarms.append("SELECTOR OFF, PUSH IDLE, THEN ON")
            else:
                alarms.append(self.trip + " - SELECTOR OFF, PUSH IDLE, THEN ON")
            out_mode, rpm, state = 1, IDLE, "IDLE"

        else:
            out_mode, rpm, state = self.pumping(inp, mode, psi, intake_bad,
                                                disch_bad, bus_bad, alarms)

        # 5. WARNINGS THAT DO NOT CHANGE THE ENGINE --------------------------------
        on_tank = self.head < 5.0
        if pto_on and mode != "OFF" and on_tank:
            if inp["tank_pct"] <= 0:
                alarms.append("TANK ALMOST EMPTY")
            elif inp["tank_pct"] <= 25:
                alarms.append("TANK LOW")

        if out_mode == 1 and abs(n_raw - rpm) > 150.0:
            self.t_nofollow += DT
        else:
            self.t_nofollow = 0.0
        if self.t_nofollow >= 8.0:
            alarms.append("ENGINE NOT FOLLOWING PANEL")

        # buzzer: 5 s on each new alarm, steady while the crew's water is at risk
        for a in alarms:
            if a not in self.old_alarms:
                self.t_buzz = 5.0
        self.old_alarms = list(alarms)
        self.t_buzz = max(0.0, self.t_buzz - DT)
        steady = self.hold or (self.running and self.lost)
        buzzer = self.t_buzz > 0.0 or steady
        ok_light = self.parked and pto_on

        return dict(tsc1_mode=out_mode, tsc1_rpm=rpm, state=state, alarms=alarms,
                    buzzer=buzzer, ok_light=ok_light, psi=psi, intake=self.pin)

    # ---------------------------------------------------------------------------
    def rolling(self, inp, n_raw, mph, alarms):
        """Pump in, not parked.  Mode 3 only: a cap on the driver's foot."""
        # Road speed is locked to engine speed, so rpm per mph tells us the range.
        # Until low range is proven the cap stays at idle (1.8 mph in low).
        if mph >= 0.5:
            if n_raw / mph > LOW_RATIO:
                self.t_low += DT
                self.t_high = 0.0
                if self.t_low >= 1.0:
                    self.low_ok = True
            else:
                self.t_high += DT
                self.t_low = 0.0
                if self.t_high >= 0.15:
                    self.low_ok = False
        if inp["neutral"]:
            self.low_ok = False            # range can only be changed in neutral
            self.t_low = 0.0
            self.t_high = 0.0

        if self.t_high >= 0.5:
            alarms.append("USE 1ST GEAR LOW RANGE")

        # safety net if the truck still goes over 3 (steep downhill, wrong tires)
        if mph > ROLL_MPH + 0.05:
            self.roll_trim = min(400.0, self.roll_trim + 40.0 * DT)
            self.t_over += DT
        else:
            self.roll_trim = max(0.0, self.roll_trim - 10.0 * DT)
            self.t_over = 0.0
        if self.t_over >= 1.0:
            alarms.append("OVER 3 MPH")

        cap = IDLE
        if self.roll_stop:
            alarms.append("IDLE PUSHED - SELECTOR OFF TO CLEAR")
        elif self.low_ok:
            cap = ROLL_CAP - self.roll_trim
            if inp["mode"] == "PSI":       # and never enough to pass the set pressure
                cap = min(cap, shutoff_rpm(clamp(inp["set_psi"], SET_MIN, SET_MAX), self.pin))
            else:
                cap = min(cap, inp["set_rpm"])
        return 3, max(IDLE, cap), "ROLLING"

    # ---------------------------------------------------------------------------
    def pumping(self, inp, mode, psi, intake_bad, disch_bad, bus_bad, alarms):
        """Parked and running.  Returns a mode 1 speed request."""
        if mode == "RPM":
            target = PSI_CEILING           # same control, pressure only as a ceiling
            n_top = clamp(inp["set_rpm"], IDLE, N_MAX)
        else:
            target = clamp(inp["set_psi"], SET_MIN, SET_MAX)
            n_top = N_MAX

        # 4a. Discharge signal bad: go back to the speed we were running 1 to 2 s
        # before it went and stay there.  RPM mode simply runs at the rpm asked for.
        if disch_bad or bus_bad:
            if mode == "RPM":
                self.cmd = ramp_to(self.cmd, n_top, 200.0 * DT)
                return 1, self.cmd, "RPM"
            if not self.hold:
                self.hold = True
                self.cmd = clamp(self.keep_old, IDLE, N_MAX)
            alarms.append("SPEED HELD, GO TO RPM")
            return 1, self.cmd, "HOLD"
        if self.hold:                      # signal is back: pick up gently from here
            self.start_run(psi, self.cmd)

        krpm2 = (self.n / 1000.0) ** 2
        makes = max(1.0, self.pin + A_PUMP * krpm2)       # psi with nothing lost
        share = psi / makes

        # intake pressure we have been living on (tank, hydrant or another tender)
        if not self.lost and self.cap >= N_MAX:
            self.head += (self.pin - self.head) * DT / (3.0 + DT)
        head = max(H_TANK, self.head)

        # no-flow speed for the set pressure: cannot overpressure anybody
        n_safe = clamp(shutoff_rpm(target, head), IDLE, n_top)

        if mode == "PSI":
            # 4b. Water lost: the pump is not making what it should at this speed
            if not self.lost:
                self.t_lost = self.t_lost + DT if share < LOST_RATIO else 0.0
                if self.t_lost >= 0.3:
                    self.lost = True
                    self.t_back = 0.0
            else:
                self.t_back = self.t_back + DT if share > BACK_RATIO else 0.0
                if self.t_back >= 0.3:
                    self.start_run(min(psi, target), self.cmd)
                    self.cap = self.cmd            # and come back up slowly
            if self.lost:
                self.cmd = min(self.cmd, n_safe)
                # Some water still moving: stay here, the crew needs what there is.
                # Pump dry 10 s: go to idle, it is only hurting itself.
                self.t_dry = self.t_dry + DT if share < DRY_RATIO else 0.0
                if self.t_dry >= DRY_WAIT:
                    self.stop_run("NO WATER")
                    self.cmd = IDLE
                alarms.append("NO WATER" if self.t_dry > 0.0 else "LOSING WATER")
                return 1, self.cmd, "WATER LOST"

            # 4c. Suction guard: how far the intake is above the starving point
            margin = self.pin + SUCT_AVAIL - SUCT_NEED * krpm2
            if margin < GUARD_ON and not intake_bad:
                self.cap = min(self.cap, self.n + 20.0)
                self.cap -= GUARD_DN * DT * clamp((GUARD_ON - margin) / GUARD_ON, 0.0, 1.0)
                self.cap = max(self.cap, min(n_safe, self.n))
            elif margin > GUARD_OFF and self.cap < N_MAX:
                self.cap = min(N_MAX, self.cap + GUARD_UP * DT)
        else:
            self.lost = False
            if share < LOST_RATIO:
                alarms.append("NO WATER")          # warn only, he may be priming

        # 4d. Working set point climbs at SET_RATE, drops at once
        if target < self.sp:
            self.sp = target
        else:
            self.sp = min(target, self.sp + SET_RATE * DT)

        # 4e. Speed needed for the set pressure with the nozzles as they are
        s = max(share, LOST_RATIO)
        need = 1000.0 * math.sqrt(max(0.0, self.sp / s - self.pin) / A_PUMP)
        need = clamp(need, IDLE, N_MAX)

        # smooth small corrections, pass big ones straight through
        if abs(need - self.need) > BIG_MOVE:
            self.need = need
        else:
            self.need += (need - self.need) * DT / (T_SMOOTH + DT)

        # look-ahead, down only.  The engine is about 0.8 s behind us, so while the
        # nozzles are closing ask for where the speed is going to be.
        self.slow += (need - self.slow) * DT / (T_TREND + DT)
        trend = (need - self.slow) / T_TREND           # rpm per s
        lead = 0.0
        if trend < -TREND_MIN:
            lead = clamp((trend + TREND_MIN) * LEAD_S, -LEAD_MAX, 0.0)
        cmd = self.need + lead

        # ceilings
        if mode == "PSI":
            n_top = min(n_top, n_safe + OVER_SHUTOFF, self.cap)
        self.cmd = clamp(cmd, IDLE, max(IDLE, n_top))

        # remember what we were doing 1 to 2 s ago for HOLD
        self.t_keep += DT
        if self.t_keep >= 1.0:
            self.t_keep = 0.0
            self.keep_old = self.keep_new
            self.keep_new = self.cmd

        # 4f. Tell the operator when we cannot do what he asked
        state = mode
        if mode == "PSI":
            if self.cap < N_MAX and self.cmd >= self.cap - 1.0:
                state = "SUCTION LIMIT"
                alarms.append("INTAKE STARVING, CUT FLOW")
            self.t_overpsi = self.t_overpsi + DT if psi > target + 20.0 else 0.0
            if self.t_overpsi >= 3.0:
                alarms.append("PRESSURE OVER SETTING")
            self.t_short = self.t_short + DT if psi < target - 10.0 else 0.0
            if self.t_short >= 10.0:
                alarms.append("CANNOT REACH SETTING")
        return 1, self.cmd, state
```

## J1214\_governor\_design\_note.docx

[Open the file](output/J1214_governor_design_note.docx) · Word document, 184 KB

For Margaret Abebe and Homer Pena. Friday, November 13, 2026. Build sheet rev 4, spec WF-2026-03 with Amendment 1.

#### Where we are

- **The governor is written and works in Homer’s simulator. It has not been on the truck.** Every pressure figure for the new governor in this note is a simulator figure.

- **As the truck sits today it would fail the pressure rise test (7.4), going about 17 psi over the limit at 150 and 19 over at 90.** The fault is an engine setting, not the code. The repair order says the engine slows at 300 rpm per second. The November 5 log shows it slowing at 60, every time, which is the factory value. Crystal can fix it Tuesday. **She needs the list on page 2 by noon Monday, November 16.** After that she has no bay until the second week of December.

- **Two things in section 7 can’t be met by any governor on this truck:** 300 psi from the tank (7.3), and 100 psi at 3 mph (7.6). The Chief needs both exceptions in writing before the 24th. He can refuse them, and the last 40 percent (\$114,960) rides on acceptance. Wording is on page 2.

- **Elm Bend’s truck needs attention now.** The log shows its governor caused the August surge, not the nozzleman. That truck is in service with the same code. See page 4.

#### Section 7, line by line

| **Spec** | **What it asks**                                    | **Truck as it sits** | **After the dealer visit** | **What I found**                                                                    |
|----------|-----------------------------------------------------|----------------------|----------------------------|-------------------------------------------------------------------------------------|
| 7.1      | Pressure and rpm modes, one operator                | Meets                | Meets                      | Both modes in the code.                                                             |
| 7.2      | Works in neutral, brake set                         | Meets                | Meets                      | After any trip it takes selector OFF, push IDLE, selector on.                       |
| 7.3      | Hold any setting, 70 to 300 psi                     | **No**               | **No. Exception**          | Holds 70 to 250 from the tank, 265 with only the reel or turret open. Stops at 269. |
| 7.4 A    | 500 gpm at 150: rise 30 or less                     | **Fails, +47**       | Meets, +26                 | Worst case, everything shut in 3 seconds. At 5 seconds: +31 now, +17 after.         |
| 7.4 B    | 500 gpm at 90: rise 30 or less                      | **Fails, +49**       | Meets, +23                 | At 5 seconds: +35 now, +14 after.                                                   |
| 7.4 C    | 250 gpm at 250: rise 30 or less                     | Meets, +11           | Meets, +11                 | Needs 2,249 engine rpm. The most I allow is 2,260. No room to spare.                |
| 7.5      | Within 5 psi at steady flow                         | Meets                | Meets                      | Within 1 psi.                                                                       |
| 7.6      | 60 gpm at 100 psi, 3 mph or less, set pressure held | **No**               | **No. Exception**          | At the 3 mph cap: 66 psi at the pump, 49 gpm at the turret. 100 psi takes 3.6 mph.  |
| 7.7      | Second line: within 10 psi in 10 s                  | Meets                | Meets                      | At 150, dips 13 psi and is back within 10 in 2.4 seconds.                           |
| 7.8      | Panel shows set, pressure, rpm, alarm words         | Homer’s port         | Homer’s port               | The code hands him all of it. The screen is still to do.                            |

Yellow means it passes but is tight, or isn’t finished. 7.4 A has about 4 psi to spare in the simulator, and the simulator leaves out hose stretch, water hammer and engine droop. Prove it on the truck before the Chief sees it.

#### What to send Crystal, by noon Monday

For the K55 on RO 60418, coming in Tuesday 11/17 at 8:00 for the step recall:

| **Parameter**             | **Repair order says** | **Set it to** | **Why**                                                                                          |
|---------------------------|-----------------------|---------------|--------------------------------------------------------------------------------------------------|
| 4416 ramp down            | 300                   | **400**       | The log shows 60, so the 300 never took. 300 would also pass, with less room.                    |
| 4413 maximum              | 2600                  | **2270**      | 2,600 turns the PTO at 3,432 rpm. It is rated 3,000. This is the backstop behind my 2,260 limit. |
| 4410 remote speed control | Enabled               | leave         | Panel is source address 07, which the bulletin allows.                                           |
| 4412 minimum              | 700                   | leave         | Same as idle.                                                                                    |
| 4415 ramp up              | 200                   | leave         | The log confirms 200.                                                                            |
| 4420 cruise raises idle   | Disabled              | leave         |                                                                                                  |

Ask her to do three more things:

- Before she changes anything, **read all six back and write down what is really in there**.

- If the truck gets any software update, do that first and these settings last.

- Key off for a full 60 seconds (the bulletin says changes don’t take until then), key on, read all six again, and send the printout home with the truck.

#### Exceptions for the Chief (your signature, not mine)

Paragraph 1.3 wants each one in writing, saying what he gets instead, in his hands before the test. I’d send them Monday. Suggested wording:

**7.3.** “Pumping from the tank, the governor will hold any setting from 70 to 250 psi, and up to 265 psi with only the booster reel or bumper turret flowing. Settings up to 300 psi are accepted but are reached only with about 35 psi or more of supply pressure at the pump intake. At 300 psi from the tank the PTO would turn 3,147 rpm against a 3,000 rpm rating.”

**7.6.** “With the truck moving at not more than 3 mph, in low range first gear, the pump will make about 65 psi and the bumper turret will flow about 49 gpm. While the truck is moving the driver’s foot controls engine speed and the governor limits the truck to 3 mph. It does not hold set pressure. With the truck stopped, parking brake set and transmission in neutral, the governor holds set pressure.”

**Why 7.6 can’t be coded around.** With the PTO in, the converter is locked, so engine speed sets road speed and pump speed together. Making 100 psi at 60 gpm takes 1,377 rpm. In the lowest gear on the truck that is 3.6 mph; in high range it is 9.5. If the panel held 100 psi on the move, it would be driving the truck with the pedal dead and a man on foot beside it. The computer would allow that (bulletin, section 2), so the code has to refuse.

**If he turns 7.6 down,** there are two ways to go. (1) He accepts 3.6 mph with nobody on foot. That is two numbers in the code (ROLL_CAP 1385, ROLL_MPH 3.7) and the knob at 105. I ran it and got 101 psi and 60 gpm. (2) A PTO of about 165 percent would make 100 psi at 3 mph and still pass the parked tests inside 3,000 rpm. I don’t know that one exists for this transmission. Ask Dunmore before anybody offers it.

#### How it works

**Parked.** Pump pressure goes with the square of speed. Twenty times a second the governor takes pump pressure, intake pressure and engine speed, and works out the engine speed that would give the set pressure with the nozzles exactly as they are. It asks for that speed (TSC1 mode 1). When pressure is on the setting, the answer is the speed it already has, so it sits still. Homer’s Elm Bend code adds up error over time instead. I dropped that because a running total is what wound the engine up when the water went away.

The engine runs about 0.8 second behind any request. So when nozzles are closing, the governor looks at how fast the needed speed is falling and asks for where it will be 0.9 second later. Going up, it raises its target by no more than 25 psi per second, so a line fills without a kick.

**Rolling.** Brake off, out of neutral, or wheels turning, with the pump in: the panel only sends a limit (TSC1 mode 3). The driver’s foot does the rest. The limit stays at idle until road speed against engine speed proves the truck is in low range first. Then it goes to 1,118 rpm, 2.9 mph. In high range it stays at idle and the buzzer sounds, but idle in high range is still 4.8 mph, so low range has to be part of his training. The red button also works while rolling, for the man on foot.

**Selector OFF with the pump in.** The driver has the pedal, capped at 2,260 rpm so a heavy foot can’t overspeed the PTO.

(picture)

Left: why the dealer setting matters. A governor that knew the future would still rise 45 psi at 60 rpm per second. Right: the Elm Bend log against this governor with the suction choked the same way. The small bump at 20 seconds is the nozzle being shut.

#### How I set it up

plant_J1214.json is the truck **as pumped on 11/5**, slow ramp and all. plant_J1214_after_dealer.json is the same truck with 4413 and 4416 changed. Don’t treat the second one as true until Crystal’s readback and a step test agree.

| **What**                   | **J1187**      | **J1214**        | **Where it came from**                            |
|----------------------------|----------------|------------------|---------------------------------------------------|
| Pressure per (1,000 rpm)²  | 61.0           | 52.55            | Run 1, eight speeds, no flow                      |
| Loss in pump and plumbing  | 0.00014        | 0.00024          | Runs 2 to 8, flow from pitot and tip (29.7 d² √p) |
| Tank head / tank line loss | 1.6 / 0.000021 | 1.31 / 0.0000331 | Intake transducer, checked to the compound gauge  |
| Suction available / needed | 13.7 / 1.10    | 13.25 / 0.96     | Runs 9 and 10, the “gravel” runs                  |
| Engine dead time / lag, s  | 0.15 / 0.25    | 0.45 / 0.30      | Run 1 steps                                       |
| Ramp up / down, rpm/s      | 400 / 400      | 200 / 60         | Run 1 and all ten shut-downs                      |
| Transducers, psi           | 0–600, –15–285 | 0–500, –15–185   | Build sheet, Panel IO tab                         |

Put back through the simulator, these numbers land within 1 psi of Homer’s test gauge and half an inch of vacuum on all nine flow runs. Runs 9 and 10 were the pump starving for water. The gauges and the pitot were fine. At 500 gpm and 150 psi it sits 2.3 psi clear of that point.

#### What it does when something goes wrong

Two rules. If a signal dies while a crew is on a line, **keep the water where it is and make noise**. If anything says the truck might move, or somebody pushes red, **go to idle and stay there** until a person restarts it: selector OFF, push IDLE, selector on. Alarms go to the panel buzzer and the new cab buzzer together (spec 4.3).

| **What happens**                                              | **What it does**                                                                                                                                                                                                                         | **Panel says**                               |
|---------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| Suction choked, air, too many lines open                      | Backs the engine down to where the pump stops starving. Won’t throttle up into it. Comes back at 40 rpm per second.                                                                                                                      | INTAKE STARVING, CUT FLOW                    |
| Pressure collapses                                            | Goes to the speed that can’t beat the setting even with every nozzle shut. Waits there, feeding what water there is.                                                                                                                     | LOSING WATER                                 |
| Pump dry 10 seconds                                           | Idle, and stays there.                                                                                                                                                                                                                   | NO WATER                                     |
| Discharge transducer open, shorted, stuck or reading too high | Holds the speed it had a second or two earlier. A stuck signal can move pressure up to 30 psi for a few seconds before it is caught. **While held, nobody is watching pressure:** shut everything from 500 gpm and it goes to about 218. | DISCHARGE GAUGE BAD / SPEED HELD, GO TO RPM  |
| Intake transducer bad                                         | Keeps holding pressure. A cruder speed ceiling stands in for the suction guard.                                                                                                                                                          | INTAKE GAUGE BAD                             |
| Brake switch flickers                                         | Rides through up to half a second, only in neutral with the wheels still.                                                                                                                                                                | (nothing)                                    |
| Brake, neutral or PTO really lost                             | Idle (or lets go of the engine if the PTO is out). Stays there.                                                                                                                                                                          | PARK BRAKE OFF / IN GEAR OR MOVING / PTO OUT |
| Asked for more than the truck has                             | Runs to 2,260 rpm and no further.                                                                                                                                                                                                        | CANNOT REACH SETTING                         |
| Hydrant pressure alone is over the setting                    | Idles. It can’t bleed off pressure, and there is no relief valve.                                                                                                                                                                        | PRESSURE OVER SETTING                        |
| Engine speed missing from the bus                             | Holds the last request.                                                                                                                                                                                                                  | NO ENGINE SPEED                              |
| Engine ignores the panel 8 seconds                            | Keeps asking. Expect this one on every big speed drop until the dealer fixes 4416.                                                                                                                                                       | ENGINE NOT FOLLOWING PANEL                   |

**What it can’t help.** A hydrant opened fast goes straight through: with 60 psi of supply at the intake, +22 over 2 seconds, +11 over 5. Without a relief valve, opening it slowly is the only protection.

#### Elm Bend (J1187)

From the August 14 panel log: at 17:23:59 the intake went from zero to 11 psi of vacuum in under two seconds. Something choked the suction. The tank read half. Pressure dropped from 130 to 99, the governor read that as “more throttle,” and ran the engine from 1,507 to 2,400 rpm, where it made **less** pressure, 70 psi. It sat there ten seconds. At 17:24:17 the suction cleared and the pump hit **325 psi on a 130 setting**. The same nozzle opening before and after reproduces that in the simulator (327). The nozzleman didn’t cause it, and no alarm sounded.

Running the Elm Bend code, I found two more faults: a broken discharge wire reads as zero pressure and sends the engine to full throttle, and the red IDLE button only works while it is held down. My recommendation: **call Elm Bend Monday.** Tell them not to leave the panel unattended in PSI mode, fix the code, and look for what choked the suction (tank valve, sump, loose baffle or debris). The log can’t say which. Don’t load that code on J1214 either: it would read this truck’s transducer wrong and hold 125 psi on a 150 setting.

#### Homer: porting it

- **Send TSC1 every 10 ms from its own task,** repeating the last step() result. step() itself runs at 50 ms, and every timer assumes that. Mode 1 is override bits 01, mode 3 is bits 11. A 500 ms gap drops the engine to the pedal, which with a crew on a line means idle.

- step() returns four extra items the simulator ignores. **buzzer** drives DO-1 and DO-2 together, **ok_light** drives DO-3, **psi** and **intake** go to the screen.

- **When the selector goes to RPM, load the rpm set point with the engine speed you have right then.** Otherwise an operator going from HOLD to RPM gets whatever was dialed in last.

- After a controller restart it comes up at idle and wants IDLE and the selector again. Keep it that way.

- **The brake switch is dropping out.** Fourteen times in the 11/5 log, up to 0.15 second each, never below about 1,890 rpm. Looks like vibration. Please find it. The code rides through it, but that is a patch.

- Rolling needs the bus speed signal to read down to about 0.5 mph. If this chassis drops to zero below that, the cap just stays at idle. That’s safe, but find out before the 24th.

- scenarios_J1214.json has 19 runs with the answer each one should give. Run your port against them with plant_J1214_after_dealer.json.

#### On the truck, between the 17th and the 24th

In this order. Use a monitor on a ground base, with nobody holding a line. 500 gpm empties our tank in 72 seconds, so set up a supply tank at equal head.

1.  **Ramp.** From the laptop, step 2,000 to 1,400 rpm. It should settle in about 3 seconds; today it takes more than 10. If it’s still slow, call Crystal that day.

2.  **250 gpm at 250 psi.** Nobody ran it on the 5th and it has 11 rpm to spare. If it won’t hold, we need to know before the Chief does.

3.  **All-shut at A, B and C.** Start at 5 seconds, then 3. Log it. How evenly the valves close matters: with most of the closing bunched at the end of a 3-second pull, the simulator gives about +40. The same pull over 5 seconds gives +24. **On the 24th, close evenly and take about 5 seconds.** The spec allows 3 to 10.

4.  **Choke test.** One line at 130 psi. Ease the tank-to-pump valve toward shut until it starves, then open it fast. Pressure should not pass 160.

5.  **Faults.** At 150 psi, unplug AI-1, then the brake switch, then push the red button. Compare with page 4.

6.  **Rolling.** Empty lot, low range, first gear, nobody on foot. Check 1,118 rpm against a measured 3 mph and read the turret pressure.

#### What I assumed

- The PTO switch is in the cab. The Chief’s page tells his driver to use it to get full pedal back in a hurry. **Please confirm before you send that page.** If it isn’t, that line has to change.

- The driver can hold the shifter in first. If the transmission shifts up in low range, the cap drops to idle and the buzzer sounds.

- I asked the dealer for 400 on ramp down, not the 300 on Homer’s form. It is the top of the range. It buys about 1 psi on the all-shut test and gets the engine to idle sooner when the truck is put in gear.

#### Your pump: what it does parked, and what it does rolling

For Chief Alexander, Walnut Fork Rural Fire District No. 4. From Ninnescah Apparatus Works.

**The short version.** Parked, it holds the pressure you set. Rolling, it holds the truck to 3 mph, and the pump makes about 65 psi, not 100. That isn’t what you asked for, so here is why and how to use it.

##### Parked

Brake set, neutral, pump in gear at idle. Push the red IDLE button, turn the selector to PSI, set the knob. It comes up in under 10 seconds and holds. From the tank it will hold any setting from 70 to 250 psi.

- **Open a second line:** pressure dips and is back in about 3 seconds.

- **Shut one handline fast:** about 5 psi of rise. Shut everything over 3 seconds from 500 gallons a minute: about 25 psi. Your spec allows 30.

- **Booster reel at 300:** no. That would turn the drive to the pump faster than its maker allows. 250 is fine, and 265 is the top.

##### Rolling

One engine turns both the wheels and the pump. At 3 mph the engine is only turning fast enough for about 65 psi, which puts about 49 gallons a minute out of the turret. To make 100 psi the truck has to go 3.6 mph. We won’t have the pump speed the truck up next to a man on foot, so **the driver’s foot runs it and the pump panel keeps it under 3 mph.**

**To roll:** push IDLE and let the engine come all the way down. Stopped and in neutral, shift the transfer case to LOW. Leave the selector on PSI. Put it in first and hold it there. Release the brake, put your foot flat on the floor, and watch the fire. It won’t pass 3 mph on its own power, and the brakes work as always.

- **Always use low range.** In high range the truck goes almost 5 mph at idle. A buzzer will tell the driver.

- **Crosslay with a man walking:** 65 psi will be weak. For a real line, stop, set the brake, go to neutral, turn the selector OFF, push IDLE, and turn it back to PSI. You’ll have 100 psi in about 5 seconds.

- **The man on foot can push the red button** on the panel, and the engine drops to idle.

- **If you have to get out of there:** switch the pump off in the cab, put it in Drive, and go. The pedal is all yours again in a few seconds. You’ll still be in low range until you can stop and shift out of it.

##### If the water quits

You asked about a line that goes soft and comes back hard. If this pump loses its water, the engine does not race. It drops to a speed that can’t make more than your setting even with the nozzle shut, and sounds a buzzer at the panel and in the cab. When the water comes back, pressure builds back to your setting. If the pump is dry for 10 seconds it goes to idle and stays there until somebody restarts it. If a pressure gauge fails, it keeps the engine where it was and sounds the buzzer. When you hear that buzzer, get somebody to the panel.

One thing it can’t do is stop a surge from a hydrant. This truck has no relief valve, so **open hydrants slowly.** As for Elm Bend, they should hear about their truck from us first. Margaret will talk to you about it.

##### Where it stands

These numbers come from our shop simulator, set up with the pump test we ran on your truck November 5. We will prove them on the truck before you come, and you’ll see it for yourself on the 24th. Two items won’t match your specification: 300 psi from the tank, and 100 psi at 3 mph. Margaret is sending you both in writing, and it’s up to you whether to accept them.

## J1214\_governor\_design\_note.pdf

[Open the file](output/J1214_governor_design_note.pdf) · PDF, 251 KB

```
--- page 1 of 6 ---
J1214 pump governor: design note
For Margaret Abebe and Homer Pena.  Friday, November 13, 2026.  Build sheet rev 4, spec WF-2026-03 with Amendment 1.
Where we are

The governor is written and works in Homer’s simulator. It has not been on the truck. Every pressure figure 
for the new governor in this note is a simulator figure.

As the truck sits today it would fail the pressure rise test (7.4), going about 17 psi over the limit at 150 and 
19 over at 90. The fault is an engine setting, not the code. The repair order says the engine slows at 300 rpm 
per second. The November 5 log shows it slowing at 60, every time, which is the factory value. Crystal can fix it 
Tuesday. She needs the list on page 2 by noon Monday, November 16. After that she has no bay until the 
second week of December.

Two things in section 7 can’t be met by any governor on this truck: 300 psi from the tank (7.3), and 100 psi at 
3 mph (7.6). The Chief needs both exceptions in writing before the 24th. He can refuse them, and the last 40 
percent ($114,960) rides on acceptance. Wording is on page 2.

Elm Bend’s truck needs attention now. The log shows its governor caused the August surge, not the 
nozzleman. That truck is in service with the same code. See page 4.
Section 7, line by line
Spec
What it asks
Truck as it sits
After the dealer 
visit
What I found
7.1
Pressure and rpm modes, one 
operator
Meets
Meets
Both modes in the code.
7.2
Works in neutral, brake set
Meets
Meets
After any trip it takes selector OFF, push IDLE, 
selector on.
7.3
Hold any setting, 70 to 300 psi
No
No. Exception
Holds 70 to 250 from the tank, 265 with only 
the reel or turret open. Stops at 269.
7.4 A
500 gpm at 150: rise 30 or less
Fails, +47
Meets, +26
Worst case, everything shut in 3 seconds. At 5 
seconds: +31 now, +17 after.
7.4 B
500 gpm at 90: rise 30 or less
Fails, +49
Meets, +23
At 5 seconds: +35 now, +14 after.
7.4 C
250 gpm at 250: rise 30 or less
Meets, +11
Meets, +11
Needs 2,249 engine rpm. The most I allow is 
2,260. No room to spare.
7.5
Within 5 psi at steady flow
Meets
Meets
Within 1 psi.
7.6
60 gpm at 100 psi, 3 mph or 
less, set pressure held
No
No. Exception
At the 3 mph cap: 66 psi at the pump, 49 gpm 
at the turret. 100 psi takes 3.6 mph.
7.7
Second line: within 10 psi in 10 
s
Meets
Meets
At 150, dips 13 psi and is back within 10 in 2.4 
seconds.
7.8
Panel shows set, pressure, 
rpm, alarm words
Homer’s port
Homer’s port
The code hands him all of it. The screen is still 
to do.
Yellow means it passes but is tight, or isn’t finished. 7.4 A has about 4 psi to spare in the simulator, and the 
simulator leaves out hose stretch, water hammer and engine droop. Prove it on the truck before the Chief sees it.
J1214 Walnut Fork brush tender   |   page 1

--- page 2 of 6 ---
What to send Crystal, by noon Monday
For the K55 on RO 60418, coming in Tuesday 11/17 at 8:00 for the step recall:
Parameter
Repair order says
Set it to
Why
4416  ramp down
300
400
The log shows 60, so the 300 never took. 300 would also 
pass, with less room.
4413  maximum
2600
2270
2,600 turns the PTO at 3,432 rpm. It is rated 3,000. This is 
the backstop behind my 2,260 limit.
4410  remote speed control
Enabled
leave
Panel is source address 07, which the bulletin allows.
4412  minimum
700
leave
Same as idle.
4415  ramp up
200
leave
The log confirms 200.
4420  cruise raises idle
Disabled
leave
Ask her to do three more things:

Before she changes anything, read all six back and write down what is really in there.

If the truck gets any software update, do that first and these settings last.

Key off for a full 60 seconds (the bulletin says changes don’t take until then), key on, read all six again, and 
send the printout home with the truck.
Exceptions for the Chief (your signature, not mine)
Paragraph 1.3 wants each one in writing, saying what he gets instead, in his hands before the test. I’d send them 
Monday. Suggested wording:
7.3. “Pumping from the tank, the governor will hold any setting from 70 to 250 psi, and up to 265 psi with only the 
booster reel or bumper turret flowing. Settings up to 300 psi are accepted but are reached only with about 35 psi 
or more of supply pressure at the pump intake. At 300 psi from the tank the PTO would turn 3,147 rpm against a 
3,000 rpm rating.”
7.6. “With the truck moving at not more than 3 mph, in low range first gear, the pump will make about 65 psi and 
the bumper turret will flow about 49 gpm. While the truck is moving the driver’s foot controls engine speed and 
the governor limits the truck to 3 mph. It does not hold set pressure. With the truck stopped, parking brake set 
and transmission in neutral, the governor holds set pressure.”
Why 7.6 can’t be coded around. With the PTO in, the converter is locked, so engine speed sets road speed and 
pump speed together. Making 100 psi at 60 gpm takes 1,377 rpm. In the lowest gear on the truck that is 3.6 mph; 
in high range it is 9.5. If the panel held 100 psi on the move, it would be driving the truck with the pedal dead and 
a man on foot beside it. The computer would allow that (bulletin, section 2), so the code has to refuse.
If he turns 7.6 down, there are two ways to go. (1) He accepts 3.6 mph with nobody on foot. That is two numbers 
in the code (ROLL_CAP 1385, ROLL_MPH 3.7) and the knob at 105. I ran it and got 101 psi and 60 gpm. (2) A PTO of 
about 165 percent would make 100 psi at 3 mph and still pass the parked tests inside 3,000 rpm. I don’t know that 
one exists for this transmission. Ask Dunmore before anybody offers it.
How it works
Parked. Pump pressure goes with the square of speed. Twenty times a second the governor takes pump pressure, 
intake pressure and engine speed, and works out the engine speed that would give the set pressure with the 
nozzles exactly as they are. It asks for that speed (TSC1 mode 1). When pressure is on the setting, the answer is the 
speed it already has, so it sits still. Homer’s Elm Bend code adds up error over time instead. I dropped that because 
a running total is what wound the engine up when the water went away.
The engine runs about 0.8 second behind any request. So when nozzles are closing, the governor looks at how fast 
the needed speed is falling and asks for where it will be 0.9 second later. Going up, it raises its target by no more 
than 25 psi per second, so a line fills without a kick.
J1214 Walnut Fork brush tender   |   page 2

--- page 3 of 6 ---
Rolling. Brake off, out of neutral, or wheels turning, with the pump in: the panel only sends a limit (TSC1 mode 3). 
The driver’s foot does the rest. The limit stays at idle until road speed against engine speed proves the truck is in 
low range first. Then it goes to 1,118 rpm, 2.9 mph. In high range it stays at idle and the buzzer sounds, but idle in 
high range is still 4.8 mph, so low range has to be part of his training. The red button also works while rolling, for 
the man on foot.
Selector OFF with the pump in. The driver has the pedal, capped at 2,260 rpm so a heavy foot can’t overspeed the 
PTO.
Left: why the dealer setting matters. A governor that knew the future would still rise 45 psi at 60 rpm per second. Right: the Elm Bend 
log against this governor with the suction choked the same way. The small bump at 20 seconds is the nozzle being shut.
How I set it up
plant_J1214.json is the truck as pumped on 11/5, slow ramp and all. plant_J1214_after_dealer.json is the same 
truck with 4413 and 4416 changed. Don’t treat the second one as true until Crystal’s readback and a step test 
agree.
What
J1187
J1214
Where it came from
Pressure per (1,000 rpm)²
61.0
52.55
Run 1, eight speeds, no flow
Loss in pump and plumbing
0.00014
0.00024
Runs 2 to 8, flow from pitot and tip (29.7 d² 
√p)
Tank head / tank line loss
1.6 / 0.000021
1.31 / 0.0000331
Intake transducer, checked to the compound 
gauge
Suction available / needed
13.7 / 1.10
13.25 / 0.96
Runs 9 and 10, the “gravel” runs
Engine dead time / lag, s
0.15 / 0.25
0.45 / 0.30
Run 1 steps
Ramp up / down, rpm/s
400 / 400
200 / 60
Run 1 and all ten shut-downs
Transducers, psi
0–600, –15–285
0–500, –15–185
Build sheet, Panel IO tab
Put back through the simulator, these numbers land within 1 psi of Homer’s test gauge and half an inch of vacuum 
on all nine flow runs. Runs 9 and 10 were the pump starving for water. The gauges and the pitot were fine. At 500 
gpm and 150 psi it sits 2.3 psi clear of that point.
J1214 Walnut Fork brush tender   |   page 3

--- page 4 of 6 ---
What it does when something goes wrong
Two rules. If a signal dies while a crew is on a line, keep the water where it is and make noise. If anything says the 
truck might move, or somebody pushes red, go to idle and stay there until a person restarts it: selector OFF, push 
IDLE, selector on. Alarms go to the panel buzzer and the new cab buzzer together (spec 4.3).
What happens
What it does
Panel says
Suction choked, air, too many 
lines open
Backs the engine down to where the pump stops starving. Won’t 
throttle up into it. Comes back at 40 rpm per second.
INTAKE STARVING, CUT FLOW
Pressure collapses
Goes to the speed that can’t beat the setting even with every nozzle 
shut. Waits there, feeding what water there is.
LOSING WATER
Pump dry 10 seconds
Idle, and stays there.
NO WATER
Discharge transducer open, 
shorted, stuck or reading too 
high
Holds the speed it had a second or two earlier. A stuck signal can 
move pressure up to 30 psi for a few seconds before it is caught. 
While held, nobody is watching pressure: shut everything from 500 
gpm and it goes to about 218.
DISCHARGE GAUGE BAD / 
SPEED HELD, GO TO RPM
Intake transducer bad
Keeps holding pressure. A cruder speed ceiling stands in for the 
suction guard.
INTAKE GAUGE BAD
Brake switch flickers
Rides through up to half a second, only in neutral with the wheels 
still.
(nothing)
Brake, neutral or PTO really lost
Idle (or lets go of the engine if the PTO is out). Stays there.
PARK BRAKE OFF / IN GEAR OR 
MOVING / PTO OUT
Asked for more than the truck 
has
Runs to 2,260 rpm and no further.
CANNOT REACH SETTING
Hydrant pressure alone is over 
the setting
Idles. It can’t bleed off pressure, and there is no relief valve.
PRESSURE OVER SETTING
Engine speed missing from the 
bus
Holds the last request.
NO ENGINE SPEED
Engine ignores the panel 8 
seconds
Keeps asking. Expect this one on every big speed drop until the dealer 
fixes 4416.
ENGINE NOT FOLLOWING 
PANEL
What it can’t help. A hydrant opened fast goes straight through: with 60 psi of supply at the intake, +22 over 2 
seconds, +11 over 5. Without a relief valve, opening it slowly is the only protection.
Elm Bend (J1187)
From the August 14 panel log: at 17:23:59 the intake went from zero to 11 psi of vacuum in under two seconds. 
Something choked the suction. The tank read half. Pressure dropped from 130 to 99, the governor read that as 
“more throttle,” and ran the engine from 1,507 to 2,400 rpm, where it made less pressure, 70 psi. It sat there ten 
seconds. At 17:24:17 the suction cleared and the pump hit 325 psi on a 130 setting. The same nozzle opening 
before and after reproduces that in the simulator (327). The nozzleman didn’t cause it, and no alarm sounded.
Running the Elm Bend code, I found two more faults: a broken discharge wire reads as zero pressure and sends 
the engine to full throttle, and the red IDLE button only works while it is held down. My recommendation: call Elm 
Bend Monday. Tell them not to leave the panel unattended in PSI mode, fix the code, and look for what choked 
the suction (tank valve, sump, loose baffle or debris). The log can’t say which. Don’t load that code on J1214 
either: it would read this truck’s transducer wrong and hold 125 psi on a 150 setting.
J1214 Walnut Fork brush tender   |   page 4

--- page 5 of 6 ---
Homer: porting it

Send TSC1 every 10 ms from its own task, repeating the last step() result. step() itself runs at 50 ms, and 
every timer assumes that. Mode 1 is override bits 01, mode 3 is bits 11. A 500 ms gap drops the engine to the 
pedal, which with a crew on a line means idle.

step() returns four extra items the simulator ignores. buzzer drives DO-1 and DO-2 together, ok_light drives 
DO-3, psi and intake go to the screen.

When the selector goes to RPM, load the rpm set point with the engine speed you have right then. 
Otherwise an operator going from HOLD to RPM gets whatever was dialed in last.

After a controller restart it comes up at idle and wants IDLE and the selector again. Keep it that way.

The brake switch is dropping out. Fourteen times in the 11/5 log, up to 0.15 second each, never below about 
1,890 rpm. Looks like vibration. Please find it. The code rides through it, but that is a patch.

Rolling needs the bus speed signal to read down to about 0.5 mph. If this chassis drops to zero below that, the 
cap just stays at idle. That’s safe, but find out before the 24th.

scenarios_J1214.json has 19 runs with the answer each one should give. Run your port against them with 
plant_J1214_after_dealer.json.
On the truck, between the 17th and the 24th
In this order. Use a monitor on a ground base, with nobody holding a line. 500 gpm empties our tank in 72 
seconds, so set up a supply tank at equal head.
1.
Ramp. From the laptop, step 2,000 to 1,400 rpm. It should settle in about 3 seconds; today it takes more than 
10. If it’s still slow, call Crystal that day.
2.
250 gpm at 250 psi. Nobody ran it on the 5th and it has 11 rpm to spare. If it won’t hold, we need to know 
before the Chief does.
3.
All-shut at A, B and C. Start at 5 seconds, then 3. Log it. How evenly the valves close matters: with most of the 
closing bunched at the end of a 3-second pull, the simulator gives about +40. The same pull over 5 seconds 
gives +24. On the 24th, close evenly and take about 5 seconds. The spec allows 3 to 10.
4.
Choke test. One line at 130 psi. Ease the tank-to-pump valve toward shut until it starves, then open it fast. 
Pressure should not pass 160.
5.
Faults. At 150 psi, unplug AI-1, then the brake switch, then push the red button. Compare with page 4.
6.
Rolling. Empty lot, low range, first gear, nobody on foot. Check 1,118 rpm against a measured 3 mph and read 
the turret pressure.
What I assumed

The PTO switch is in the cab. The Chief’s page tells his driver to use it to get full pedal back in a hurry. Please 
confirm before you send that page. If it isn’t, that line has to change.

The driver can hold the shifter in first. If the transmission shifts up in low range, the cap drops to idle and the 
buzzer sounds.

I asked the dealer for 400 on ramp down, not the 300 on Homer’s form. It is the top of the range. It buys 
about 1 psi on the all-shut test and gets the engine to idle sooner when the truck is put in gear.
J1214 Walnut Fork brush tender   |   page 5

--- page 6 of 6 ---
Your pump: what it does parked, and what it does rolling
For Chief Alexander, Walnut Fork Rural Fire District No. 4.  From Ninnescah Apparatus Works.
The short version. Parked, it holds the pressure you set. Rolling, it holds the truck to 3 mph, and the pump makes 
about 65 psi, not 100. That isn’t what you asked for, so here is why and how to use it.
Parked
Brake set, neutral, pump in gear at idle. Push the red IDLE button, turn the selector to PSI, set the knob. It comes 
up in under 10 seconds and holds. From the tank it will hold any setting from 70 to 250 psi.

Open a second line: pressure dips and is back in about 3 seconds.

Shut one handline fast: about 5 psi of rise. Shut everything over 3 seconds from 500 gallons a minute: about 
25 psi. Your spec allows 30.

Booster reel at 300: no. That would turn the drive to the pump faster than its maker allows. 250 is fine, and 
265 is the top.
Rolling
One engine turns both the wheels and the pump. At 3 mph the engine is only turning fast enough for about 65 psi, 
which puts about 49 gallons a minute out of the turret. To make 100 psi the truck has to go 3.6 mph. We won’t 
have the pump speed the truck up next to a man on foot, so the driver’s foot runs it and the pump panel keeps it 
under 3 mph.
To roll: push IDLE and let the engine come all the way down. Stopped and in neutral, shift the transfer case to 
LOW. Leave the selector on PSI. Put it in first and hold it there. Release the brake, put your foot flat on the floor, 
and watch the fire. It won’t pass 3 mph on its own power, and the brakes work as always.

Always use low range. In high range the truck goes almost 5 mph at idle. A buzzer will tell the driver.

Crosslay with a man walking: 65 psi will be weak. For a real line, stop, set the brake, go to neutral, turn the 
selector OFF, push IDLE, and turn it back to PSI. You’ll have 100 psi in about 5 seconds.

The man on foot can push the red button on the panel, and the engine drops to idle.

If you have to get out of there: switch the pump off in the cab, put it in Drive, and go. The pedal is all yours 
again in a few seconds. You’ll still be in low range until you can stop and shift out of it.
If the water quits
You asked about a line that goes soft and comes back hard. If this pump loses its water, the engine does not race. 
It drops to a speed that can’t make more than your setting even with the nozzle shut, and sounds a buzzer at the 
panel and in the cab. When the water comes back, pressure builds back to your setting. If the pump is dry for 10 
seconds it goes to idle and stays there until somebody restarts it. If a pressure gauge fails, it keeps the engine 
where it was and sounds the buzzer. When you hear that buzzer, get somebody to the panel.
One thing it can’t do is stop a surge from a hydrant. This truck has no relief valve, so open hydrants slowly. As for 
Elm Bend, they should hear about their truck from us first. Margaret will talk to you about it.
Where it stands
These numbers come from our shop simulator, set up with the pump test we ran on your truck November 5. We 
will prove them on the truck before you come, and you’ll see it for yourself on the 24th. Two items won’t match 
your specification: 300 psi from the tank, and 100 psi at 3 mph. Margaret is sending you both in writing, and it’s up 
to you whether to accept them.
J1214 Walnut Fork brush tender   |   page 6
```

## plant\_J1214.json

[Open the file](output/plant_J1214.json) · JSON data, 1 KB

```
{
  "_truck": "J1214 Walnut Fork brush tender, as pumped 11/5/2026 (rev 4 build sheet)",
  "a_psi_krpm2": 52.55,
  "b_psi_gpm2": 0.00024,
  "h_tank_psi": 1.31,
  "ks_psi_gpm2": 0.0000331,
  "atm_less_vap_psi": 13.25,
  "npshr_psi_krpm2": 0.96,
  "dead_s": 0.45,
  "tau_s": 0.3,
  "ramp_up_rpm_s": 200,
  "ramp_dn_rpm_s": 60,
  "idle_rpm": 700,
  "ecm_max_rpm": 2600,
  "disch_lo_psi": 0,
  "disch_hi_psi": 500,
  "intake_lo_psi": -15,
  "intake_hi_psi": 185,
  "xdcr_lag_s": 0.1,
  "noise_psi": 1.2,
  "tank_gal": 600,
  "r_first": 3.75,
  "r_axle": 4.44,
  "r_low": 2.64,
  "tire_rev_mile": 522
}
```

## plant\_J1214\_after\_dealer.json

[Open the file](output/plant_J1214_after_dealer.json) · JSON data, 1 KB

```
{
  "_truck": "J1214 as it should be AFTER the dealer sets 4413=2270 and 4416=400 - not true until checked on the truck",
  "a_psi_krpm2": 52.55,
  "b_psi_gpm2": 0.00024,
  "h_tank_psi": 1.31,
  "ks_psi_gpm2": 0.0000331,
  "atm_less_vap_psi": 13.25,
  "npshr_psi_krpm2": 0.96,
  "dead_s": 0.45,
  "tau_s": 0.3,
  "ramp_up_rpm_s": 200,
  "ramp_dn_rpm_s": 400,
  "idle_rpm": 700,
  "ecm_max_rpm": 2270,
  "disch_lo_psi": 0,
  "disch_hi_psi": 500,
  "intake_lo_psi": -15,
  "intake_hi_psi": 185,
  "xdcr_lag_s": 0.1,
  "noise_psi": 1.2,
  "tank_gal": 600,
  "r_first": 3.75,
  "r_axle": 4.44,
  "r_low": 2.64,
  "tire_rev_mile": 522
}
```

## scenarios\_J1214.json

[Open the file](output/scenarios_J1214.json) · JSON data, 7 KB

```
[
  {"name": "A_500_at_150_shut_3s", "expect": "after dealer: peak 173-176.  ramp-down 60: about 197", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 40.82, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 30, "set": {"cv": 0}, "ramp": 3}]},
  {"name": "B_500_at_90_shut_3s", "expect": "after dealer: peak 112-113.  ramp-down 60: about 139", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 52.7, "set_psi": 90}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 30, "set": {"cv": 0}, "ramp": 3}]},
  {"name": "C_250_at_250_shut_3s", "expect": "peak 260-261, rpm never over 2260", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 15.81, "set_psi": 250}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 30, "set": {"cv": 0}, "ramp": 3}]},
  {"name": "second_line_150", "expect": "dips to about 137, back within 10 psi in 2.4 s", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 8.2, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 30, "set": {"cv": 24.5}, "ramp": 2}]},
  {"name": "hold_70", "expect": "70, steady", "t_end": 45, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 12, "set_psi": 70}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}]},
  {"name": "hold_265_reel", "expect": "265, about 2240 rpm", "t_end": 45, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 2, "set_psi": 265}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}]},
  {"name": "ask_300_from_tank", "expect": "stops at 269 psi, 2260 rpm, CANNOT REACH SETTING", "t_end": 45, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 2, "set_psi": 300}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}]},
  {"name": "suction_choke_130", "expect": "never over 130 when the water comes back, about 146 when the nozzle snaps shut at 60.5 s, engine sits at about 1565 rpm during the choke", "t_end": 90, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 22, "set_psi": 130}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 40, "set": {"suction_open": 0.28}, "ramp": 1.0}, {"t": 57.5, "set": {"suction_open": 1.0}, "ramp": 0.2}, {"t": 60.5, "set": {"cv": 0}, "ramp": 0.5}]},
  {"name": "tank_runs_dry", "expect": "NO WATER, idle 10 s after it is dry, stays there", "t_end": 70, "init": {"mode": "OFF", "tank_gal": 300, "cv": 40.82, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}]},
  {"name": "disch_wire_off", "expect": "HOLD, stays within 1 psi of 150", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 22, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 40, "set": {"disch_ma_force": 0.0}}]},
  {"name": "disch_stuck_8mA", "expect": "peak about 165 then HOLD at 150", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 22, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 40, "set": {"disch_ma_force": 8.0}}]},
  {"name": "intake_wire_off", "expect": "INTAKE GAUGE BAD, pressure stays 150", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 22, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 40, "set": {"intake_ma_force": 0.0}}]},
  {"name": "brake_switch_chatter", "expect": "nothing happens", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 22, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 40, "set": {"park_brake": false}}, {"t": 40.15, "set": {"park_brake": true}}]},
  {"name": "brake_released", "expect": "goes to idle and stays there", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 22, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 40, "set": {"park_brake": false}}, {"t": 45, "set": {"park_brake": true}}]},
  {"name": "red_button", "expect": "goes to idle and stays there", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 22, "set_psi": 150}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 40, "set": {"idle_btn": true}}, {"t": 40.5, "set": {"idle_btn": false}}]},
  {"name": "roll_low_range", "expect": "foot on the floor: 1118 rpm, 2.92 mph, about 66 psi, 49 gpm", "t_end": 70, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 6, "set_psi": 100}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 25, "set": {"idle_btn": true}}, {"t": 25.5, "set": {"idle_btn": false}}, {"t": 29, "set": {"park_brake": false}}, {"t": 30, "set": {"neutral": false, "gear": "1L"}}, {"t": 32, "set": {"pedal_rpm": 2800}}]},
  {"name": "roll_high_range", "expect": "stays at idle, 4.83 mph, USE 1ST GEAR LOW RANGE", "t_end": 70, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 6, "set_psi": 100}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 25, "set": {"idle_btn": true}}, {"t": 25.5, "set": {"idle_btn": false}}, {"t": 29, "set": {"park_brake": false}}, {"t": 30, "set": {"neutral": false, "gear": "1H"}}, {"t": 32, "set": {"pedal_rpm": 2800}}]},
  {"name": "roll_red_button", "expect": "drops to idle and stays until the selector goes OFF", "t_end": 70, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 6, "set_psi": 100}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 25, "set": {"idle_btn": true}}, {"t": 25.5, "set": {"idle_btn": false}}, {"t": 29, "set": {"park_brake": false}}, {"t": 30, "set": {"neutral": false, "gear": "1L"}}, {"t": 32, "set": {"pedal_rpm": 2800}}, {"t": 45, "set": {"idle_btn": true}}, {"t": 45.3, "set": {"idle_btn": false}}]},
  {"name": "roll_pto_out", "expect": "mode 0, pedal is all the driver's", "t_end": 60, "init": {"mode": "OFF", "tank_gal": 20000, "cv": 6, "set_psi": 100}, "events": [{"t": 1.0, "set": {"idle_btn": true}}, {"t": 1.5, "set": {"idle_btn": false}}, {"t": 2.0, "set": {"mode": "PSI"}}, {"t": 25, "set": {"idle_btn": true}}, {"t": 25.5, "set": {"idle_btn": false}}, {"t": 29, "set": {"park_brake": false}}, {"t": 30, "set": {"neutral": false, "gear": "1L"}}, {"t": 32, "set": {"pedal_rpm": 2800}}, {"t": 45, "set": {"pto_engaged": false}}]}
]
```
