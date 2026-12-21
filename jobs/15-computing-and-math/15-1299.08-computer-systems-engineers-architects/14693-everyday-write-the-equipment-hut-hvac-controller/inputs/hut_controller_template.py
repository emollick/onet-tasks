"""
hut_controller.py - HVAC controller for Kekionga Fiber equipment huts
Skeleton for the RTU app runtime (runtime 2.4, Python 3.9, standard library only).

HOW THE RUNTIME CALLS US
  - At boot the runtime reads sites.json, picks out this RTU's site code, and does
        ctl = HutController(site, cfg, store)
  - Then every 5 seconds it does
        out = ctl.step(now, mono, inp)
    and writes the returned values to the relays. step() has 200 ms to return.
  - If step() raises, or is late, the runtime drops every relay and restarts the app.
  - From power-up or app restart to the first step() all relays are open.

  now    UTC, epoch seconds (float). Comes from NTP, so it can jump when the RTU
         syncs after a cold start.
  mono   seconds since the app started (float). Never jumps. Back to 0 at restart.
  inp    dict, one entry per input tag on the "Inputs" tab of the points workbook.
         Analogs are already scaled to degF / %RH. A failed loop comes in as None.
         Digitals are 0 or 1.
  out    dict, one entry per output tag on the "Outputs" tab, every tag every scan.
         Relays are 0 or 1. ALARMS is a list of the alarm codes active on this scan.

  store  small key/value area on the RTU's flash
             store.load()      -> the dict last saved, or {} on a new RTU
             store.save(dict)  -> must be JSON-serialisable
         Save when something worth keeping changes, not every scan. The flash is
         good for a few hundred writes a day, not 17,000.

SITES.JSON
  One object, keyed by three-letter site code. Every site has every key.

  {
    "XXX": {
      "name":          "Hut name",
      "cool_sp_f":     78,       cooling set point, degF
      "econ_a":        true,     economizer fitted AND working, unit A
      "econ_b":        true,
      "heat_a":        true,     heat strip fitted, unit A
      "heat_b":        true,
      "min_off_a_s":   300,      compressor minimum off time, seconds (sequence 6.2)
      "min_off_b_s":   300,
      "t2_fitted":     true,     second indoor sensor fitted
      "h2_fitted":     true,     hydrogen detector fitted
      "exh_fitted":    true,     DC exhaust fan fitted
      "gen_max_comp":  1         compressors allowed on generator, 1 or 2 (sequence 9.5)
    },
    ...
  }

Fleet-wide numbers (bands, delays) are not in sites.json. Keep them as named
constants at the top of the module so a change is made in one place.
"""

LOCAL_TZ = "America/Indiana/Indianapolis"


class HutController:

    def __init__(self, site, cfg, store):
        self.site = site
        self.cfg = cfg
        self.store = store

    def step(self, now, mono, inp):
        out = {
            "COOL_A": 0, "FAN_A": 0, "HEAT_A": 0, "ECON_A": 0,
            "COOL_B": 0, "FAN_B": 0, "HEAT_B": 0, "ECON_B": 0,
            "EXH": 0,
            "ALARMS": [], "LEAD": "A", "MODE": "IDLE",
        }
        return out
