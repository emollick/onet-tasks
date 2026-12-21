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
