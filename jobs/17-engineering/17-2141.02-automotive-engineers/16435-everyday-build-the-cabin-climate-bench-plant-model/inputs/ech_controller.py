"""
ech_controller.py  -  Engine-Off CabinHold (ECH) climate control
Dutch Kills Mobile Power LLC

Line-for-line Python port of ech_ctrl.c / ech_lvd.c, firmware 0.9.2, for the desk bench.
Port: O. Graham  2026-02-27.   Call step() once per second.

0.9.0  2026-01-16  first cut, thermostat + LVD
0.9.1  2026-02-06  soft current limit added
0.9.2  2026-02-25  no-start retry counter, NTC range check debounce
"""

# ---- calibrations (cal file ech_092.cal) -------------------------------------
RPM_MIN, RPM_MAX = 1800.0, 5000.0
K_P = 650.0               # rpm / degC
K_I = 0.9                 # rpm / (degC s)
DB_OFF_C = 1.0            # shut compressor off this far below setpoint
DB_ON_C = 1.0             # restart this far above setpoint
T_MIN_OFF_S = 180         # compressor anti-short-cycle
I_SOFT_LIM_A = 95.0       # pack current above which rpm is pulled back
K_ILIM = 12.0             # rpm / (A s)
LVD_TRIP_V, LVD_TRIP_S = 12.25, 30
LVD_REC_V, LVD_REC_S = 12.50, 60
NTC_LO_C, NTC_HI_C, NTC_DEB_S = -30.0, 85.0, 5
NOSTART_S = 20            # commanded on, no speed feedback
NOSTART_MAX = 3

OFF, COOL, LVD, FAULT = "OFF", "COOL", "LVD", "FAULT"


class EchController:
    def __init__(self, setpoint_C=22.0):
        self.sp = setpoint_C
        self.state = OFF
        self.fault_code = ""
        self.off_timer = T_MIN_OFF_S      # allowed to start straight away at key-on
        self.integ = 0.0
        self.ilim_rpm = RPM_MAX
        self.t_lvd = self.t_rec = self.t_ntc = self.t_nostart = 0
        self.nostart_count = 0

    def _stop(self, new_state):
        self.state = new_state
        self.off_timer = 0
        self.integ = 0.0
        self.ilim_rpm = RPM_MAX
        self.t_nostart = 0

    def step(self, T_cabin_ntc_C, V_sense_V, I_batt_A, comp_rpm_fb):
        """Returns (comp_rpm_cmd, blower_lvl_cmd)."""
        # NTC range check
        bad = T_cabin_ntc_C < NTC_LO_C or T_cabin_ntc_C > NTC_HI_C
        self.t_ntc = self.t_ntc + 1 if bad else 0
        if self.t_ntc >= NTC_DEB_S and self.state != FAULT:
            self._stop(FAULT)
            self.fault_code = "NTC_RANGE"

        # low-voltage disconnect
        self.t_lvd = self.t_lvd + 1 if V_sense_V < LVD_TRIP_V else 0
        if self.t_lvd >= LVD_TRIP_S and self.state in (OFF, COOL):
            self._stop(LVD)
            self.t_rec = 0

        if self.state == FAULT:
            return 0.0, 0

        if self.state == LVD:
            self.t_rec = self.t_rec + 1 if V_sense_V > LVD_REC_V else 0
            self.off_timer += 1
            if self.t_rec >= LVD_REC_S:
                self.state = OFF
            return 0.0, 0

        err = T_cabin_ntc_C - self.sp

        if self.state == OFF:
            self.off_timer += 1
            if err >= DB_ON_C and self.off_timer >= T_MIN_OFF_S:
                self.state = COOL
            else:
                return 0.0, 1             # blower stays on low so the NTC sees cabin air

        # COOL
        if err <= -DB_OFF_C and not bad:
            self._stop(OFF)
            return 0.0, 1

        if comp_rpm_fb < 500.0:
            self.t_nostart += 1
            if self.t_nostart >= NOSTART_S:
                self.nostart_count += 1
                if self.nostart_count >= NOSTART_MAX:
                    self._stop(FAULT)
                    self.fault_code = "COMP_NOSTART"
                    return 0.0, 0
                self._stop(OFF)
                return 0.0, 1
        else:
            self.t_nostart = 0
            self.nostart_count = 0

        # soft current limit
        self.ilim_rpm -= K_ILIM * (I_batt_A - I_SOFT_LIM_A)
        self.ilim_rpm = min(RPM_MAX, max(RPM_MIN, self.ilim_rpm))

        # PI on cabin temperature, clamped integrator
        raw = RPM_MIN + K_P * err + self.integ
        if RPM_MIN < raw < RPM_MAX or (raw >= RPM_MAX and err < 0) or (raw <= RPM_MIN and err > 0):
            self.integ += K_I * err
        rpm = min(self.ilim_rpm, min(RPM_MAX, max(RPM_MIN, raw)))

        blower = 3 if err > 4.0 else (2 if err > -0.5 else 1)
        return rpm, blower
