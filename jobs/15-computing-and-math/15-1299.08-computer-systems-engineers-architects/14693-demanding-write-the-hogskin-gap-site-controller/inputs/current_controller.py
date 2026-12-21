"""
hogskin controller, what is running up there today
LW / KO  first version 2019 for the AGM bank, ported to the new dicts Sept 2026

Start the generator when the bus is low, stop when it is full.
"""
START_V = 50.6      # was 47.0 on the AGMs, raised when the lithium went in
STOP_V = 55.1
SHED_V = 49.6       # drop CBRS
HTR_ON_C = 2.0
HTR_OFF_C = 6.0


class Controller:
    def __init__(self, state_path):
        self.run = False
        self.shed = False
        self.htr = False

    def step(self, t):
        v = t["bus_v"]
        if t["utility_ok"]:
            self.run = False
            self.shed = False
        else:
            if v < START_V:
                self.run = True
            if v >= STOP_V and t["rect_a"] < 30:
                self.run = False
            if v < SHED_V:
                self.shed = True

        if t["batt_temp_c"] < HTR_ON_C:
            self.htr = True
        if t["batt_temp_c"] > HTR_OFF_C:
            self.htr = False

        return {
            "gen_run": self.run,
            "xfer_gen": self.run and not t["utility_ok"],
            "rect_limit_a": 100,
            "relays": {
                "CORE": True, "ECD": True, "CBRS": not self.shed, "BHA": True,
                "SEC_NE": True, "SEC_WS": True, "BHB": True, "PTP": True,
                "CAM": True, "HTR": self.htr,
            },
            "alarms": ["ON_BATTERY"] if not t["utility_ok"] else [],
        }
