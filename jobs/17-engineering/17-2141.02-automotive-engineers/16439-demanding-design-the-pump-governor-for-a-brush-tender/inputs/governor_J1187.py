# governor_J1187.py    panel governor as shipped on Elm Bend tender   HP 5/2026
# ported 1:1 to the panel controller. J1187 is stationary pumping only.

KP = 2.2          # rpm per psi
KI = 3.0          # rpm per psi-sec
IDLE = 650.0
NMAX = 2400.0
DISCH_SPAN = 600.0
DT = 0.05


class Governor:
    def __init__(self):
        self.i = IDLE
        self.state = "IDLE"

    def step(self, t, inp):
        alarms = []
        ok = inp["park_brake"] and inp["neutral"] and inp["pto_engaged"]
        ma = inp["p_disch_ma"]

        # anything wrong = back to idle, same as every other machine we build
        if not ok or inp["idle_btn"] or inp["mode"] == "OFF":
            self.i = IDLE
            return dict(tsc1_mode=0, tsc1_rpm=0.0, state="IDLE", alarms=alarms)
        if ma > 20.4:
            self.i = IDLE
            return dict(tsc1_mode=1, tsc1_rpm=IDLE, state="FAULT", alarms=["XDCR"])

        if inp["mode"] == "RPM":
            self.i = inp["set_rpm"]
            return dict(tsc1_mode=1, tsc1_rpm=min(NMAX, inp["set_rpm"]), state="RPM", alarms=alarms)

        psi = (ma - 4.0) / 16.0 * DISCH_SPAN
        err = inp["set_psi"] - psi
        self.i += KI * err * DT
        self.i = max(IDLE, min(NMAX, self.i))
        cmd = max(IDLE, min(NMAX, self.i + KP * err))
        return dict(tsc1_mode=1, tsc1_rpm=cmd, state="PSI", alarms=alarms)
