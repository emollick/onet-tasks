VOLTARA SITE BENCH, DEPOT EDITION                          build 2.3.1
Antioch Pike Garage set, prepared by Noah Morales, 2026-05-06

WHAT IT IS
  depot_bench.py        the bench
  example_controller.py shows the calls, nothing more (15 kW to everyone)
  scenarios/            two nights rebuilt from HVTA bus-location records
                        and the main meter log
      night_apr28.json  Tuesday 28 April, ordinary weeknight
      night_apr30.json  Thursday 30 April, arena event night

RUNNING IT
  python3 depot_bench.py --controller example_controller.py \
      --config my_site_config.json \
      --scenario scenarios/night_apr28.json --out runs/apr28

  One night takes a few seconds plus whatever your controller uses.
  Output folder gets log.csv (one row a minute), alerts.csv and
  summary.json. The bench reports what happened. It has no opinion on
  whether it was acceptable.

WHAT YOUR FILE MUST HAVE
  class Controller:
      def __init__(self, config, state_dir)
          config     the parsed site_config.json. Layout is up to you except
                     for "charger_settings", below.
          state_dir  a folder that survives a restart of the controller.
      def step(self, readings) -> dict
          Called every 5 seconds.

  readings = {
    "now":   "2026-04-28T21:14:05",
    "meter": {"ts", "ia", "ib", "ic", "vll", "kw", "kvar", "kwh"},
             main power meter, whole service, building and chargers
    "dispensers": {"D01": {"ts", "state", "bus", "soc", "dc_kw",
                           "ev_max_kw", "limit_kw", "fault"}, ... "D16"},
    "dispatch": [{"bus", "dispenser", "in_service_day", "eta", "soc_est",
                  "out_service_day", "block", "pullout"}, ...]
  }
  eta and pullout are service-day times counted from midnight of the
  service day named in the same record. eta can pass 24:00. eta and
  soc_est are estimates from the bus-location system.

  return {
    "limits": {"D01": 120, ...}   DC kW. Leaving a dispenser out sends it
                                  nothing.
    "resets": ["D05", ...]        optional
    "alerts": [{"code", "bus", "dispenser", "text"}, ...]   optional, shown
                                  on the dispatch alert screen once each
                                  time you return it
  }

SITE CONFIG
  "charger_settings": {"watchdog_s": ..., "fallback_kw": ...} is loaded into
  every dispenser before the run, as it would be at startup. Without it the
  bench uses the factory values.

EVENTS
  Both nights ship with an empty "events" list. These can be added. Times are
  service-day times.
    {"type": "meter_loss",  "from": "22:00", "to": "23:00"}
    {"type": "comm_loss",   "from": "22:00", "to": "23:00",
                            "dispensers": ["D01", "D02"]}
    {"type": "load_step",   "from": "22:00", "to": "22:30",
                            "amps": [120, 120, 120]}      added building load
    {"type": "charger_fault", "at": "23:10", "dispenser": "D03",
                            "code": "E07", "persist": false}
                            persist true means it trips again after a reset
    {"type": "controller_restart", "at": "25:00", "down_s": 120}
                            25:00 is 1 am on the next calendar day.
                            Memory is lost, state_dir is kept.

NOT MODELED
  Breaker trip curves, voltage dips, harmonics, network delay, ground faults
  as such, buses parked in the wrong lane, people.
