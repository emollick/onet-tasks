# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HVAC\_sequence\_rev3.docx

[Open the file](inputs/HVAC_sequence_rev3.docx) · Word document, 40 KB

| Kekionga Fiber & Telephone, Network Facilities | Document NF-HVAC-014, Rev 3                     |
|------------------------------------------------|-------------------------------------------------|
| Prepared by: Pamela Clark                      | 8 July 2026                                     |
| Reviewed by: Sven Grant, Monique Lee           | Applies to: CHR GRB HUN LEO MRV NHV OSS ROA WDB |

| **Rev** | **Date**    | **Change**                                                                          |
|---------|-------------|-------------------------------------------------------------------------------------|
| 1       | 12 May 2026 | First issue                                                                         |
| 2       | 9 June 2026 | Free cooling added. Rotation moved from weekly to daily.                            |
| 3       | 8 July 2026 | Generator section rewritten after the Grabill trip of 28 June. Start stagger added. |

#### 1 Equipment

1.1 Each hut has two packaged wall units, A and B. Each unit has one single-stage compressor and an indoor fan, and most have an electric heat strip and an economizer damper. The thermostats come out and the RTU switches each part of the unit directly.

1.2 Most huts also have a small exhaust fan on the -48 V plant. The RTU is on the -48 V plant as well, so both keep working with no AC in the hut.

1.3 One program runs in all nine huts. What differs from hut to hut is in sites.json.

1.4 Where rules conflict, the order is: smoke, high hydrogen, loss of supply, service switch, compressor protection and generator limit, then temperature.

#### 2 Control temperature

2.1 An indoor sensor is good when it reads between 0 and 140 F. Anything else is bad, and is dropped on the same scan. The same test for the outdoor probe is -40 to 140 F and 1 to 100 %RH.

2.2 Both good: control temperature is the average.

2.3 One good: use that one.

2.4 Both good but more than 8 F apart for 10 minutes: use the higher one and raise SENSOR_DISAGREE. Go back to the average, and clear the alarm, when they have been within 5 F for 10 minutes.

2.5 None good: run the lead unit in cooling all the time if the outdoor temperature is 55 F or more, or is bad. Below 55 F run the lead fan only. No lag, no heat, no free cooling. Sections 6 to 11 still apply, and cooling goes back to normal control when a sensor returns.

#### 3 Cooling

| **Stage** | **On**                        | **Off**         |
|-----------|-------------------------------|-----------------|
| Lead      | Set point + 2 F               | Set point - 2 F |
| Lag       | Set point + 5 F for 3 minutes | Set point + 1 F |

3.1 Set point is cool_sp_f for the site. A stage that has been called stays called until its off point.

3.2 The lag call does not depend on the lead running. If the lead is still in its off time when both are called, the lag may start first.

3.3 If a unit is unavailable (service switch, failed or locked out), the other is the lead and there is no lag.

3.4 The fan runs whenever that unit is cooling, heating or on free cooling, and for 60 s after the compressor stops. Otherwise it is off.

#### 4 Free cooling

4.1 Outdoor air may be used when it is 60 F or below and its dew point is 55 F or below. It stays usable until it goes above 63 F or the dew point goes above 58 F. If either outdoor reading is bad it is not usable. Dew point is worked out from OAT and OARH (Magnus).

4.2 When the lead stage is called and outdoor air is usable, open the damper and run the fan on the lead unit instead of the compressor. If the lead has no working economizer and the other available unit has, use that one. One damper at a time.

4.3 If the control temperature is at set point + 4 F or more for 5 minutes on free cooling, close the damper and go to the compressor. Stay on the compressor until the lead call ends.

4.4 If outdoor air stops being usable during a call, close the damper and carry on with the compressor until the lead call ends.

4.5 If outdoor air becomes usable during a call that is already on the compressor, stay on the compressor until that call ends. Free cooling and any compressor never run together. The lag stage is not started while free cooling is running.

#### 5 Heating

5.1 On at 50 F, off at 55 F. One strip only, on the lead unit. If the lead has no strip, use the other unit.

5.2 At least 10 minutes between the end of any cooling or free cooling and the start of heating, and the other way round.

5.3 No heat on generator.

#### 6 Compressor protection

6.1 Minimum run 4 minutes. This gives way to smoke, high hydrogen, loss of supply, the service switch, a failed unit (section 7) and the generator limit.

6.2 Minimum off is set per unit in sites.json: 300 s, or the manufacturer’s figure where that is longer. Nothing shortens it.

6.3 At least 60 s between one compressor starting and the other starting, on mains or generator.

6.4 After an RTU restart, treat both compressors as having just stopped.

#### 7 Proof of running

7.1 If the current switch has been open for 60 s with the compressor called, whether it never closed or dropped out later, the unit has failed. Drop it, raise UNIT_x_FAIL and leave it out for 30 minutes. It may then be used again.

7.2 A third failure inside 24 hours locks the unit out until RESET is pressed or its service switch goes to SERVICE and back. Either one also clears the failure count.

7.3 Current switch closed for 60 s with the compressor not called (welded contactor): raise UNIT_x_STUCK and run that unit’s fan for as long as the alarm is on.

#### 8 Lead and lag

8.1 The lead changes over once a day at 09:00 local time, when there is someone on shift. If there is any cooling, free cooling or heating call at 09:00, wait for the call to end. If that takes past the next 09:00 it is still one change. Never stop a running compressor to change over.

8.2 If the other unit is unavailable when the change is due, skip it until the next day.

8.3 If the lead becomes unavailable the other unit takes over as lead straight away, and keeps the lead until the next change is due.

8.4 If the RTU was off at 09:00, make the change after it comes back. One change only, however many days were missed. A new RTU starts with A and waits for the next 09:00.

8.5 The lead, the last changeover, lockouts with their failure times, and the smoke shutdown have to survive a restart. The 30 minute wait in 7.1 does not: the unit may be tried again.

#### 9 Loss of supply and generator

9.1 MAINS and GEN_ON both off means no AC in the hut. Open all unit relays on that scan. Minimum off time counts from there.

9.2 When either comes on, wait 60 s before closing any unit relay. The minimum off time still applies.

9.3 The ATS goes back to utility with a break shorter than one scan, so the RTU may never see it. Treat any change of GEN_ON as a loss of supply, the same as 9.1 and 9.2.

9.4 With GEN_ON on, run no more than gen_max_comp compressors. If that is 1, the place belongs to the lead, and the lag waits even if the lead is still in its off time.

9.5 gen_max_comp is 2 where the rectifier input plus both units comes to no more than 80 % of the generator’s standby kW. Otherwise it is 1. Rectifier input is DC load plus battery recharge limit, in amps, at 54 V, divided by rectifier efficiency. For a hut with no generator use the trailer.

#### 10 Hydrogen and the exhaust fan

10.1 H2_LO or H2_HI on: run the exhaust fan until both have been off for 10 minutes. The units carry on as normal for H2_LO.

10.2 H2_HI on: open all unit relays as well, until H2_HI has been off for 10 minutes.

10.3 The exhaust fan also runs when there is no AC in the hut or neither unit is available, if the control temperature is 88 F or more and outdoors is at least 5 F cooler. It stops at 84 F, when outdoors is less than 2 F cooler, when the units are back, or if the outdoor or both indoor readings are bad.

10.4 Where there is no hydrogen detector the H2 inputs are not wired. Ignore them.

#### 11 Smoke

11.1 SMOKE on: open every relay on that scan, exhaust fan included. Stay off until SMOKE is off and RESET is pressed.

## RTU\_points\_and\_alarms.xlsx

[Open the file](inputs/RTU_points_and_alarms.xlsx) · Excel workbook, 10 KB

**Sheet: Inputs**

| RTU points: inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Tag | Terminal | Type | Unit | Range | Description |
| T1 | AI-1 | Analog | degF | -40 to 180 | Rack intake aisle |
| T2 | AI-2 | Analog | degF | -40 to 180 | Return side. Reads None where not fitted |
| OAT | AI-3 | Analog | degF | -40 to 180 | Outdoor, north wall |
| OARH | AI-4 | Analog | %RH | 0 to 100 | Outdoor, same probe as OAT |
| MAINS | DI-1 | Digital |   |   | 1 = utility present at the ATS |
| GEN\_ON | DI-2 | Digital |   |   | 1 = ATS is on the emergency side and the generator is carrying the hut |
| SMOKE | DI-3 | Digital |   |   | 1 = smoke detector in alarm |
| H2\_LO | DI-4 | Digital |   |   | 1 = hydrogen at or above 1 % by volume |
| H2\_HI | DI-5 | Digital |   |   | 1 = hydrogen at or above 2 % by volume. H2\_LO stays on too |
| FB\_A | DI-6 | Digital |   |   | 1 = current switch on compressor A sees current |
| FB\_B | DI-7 | Digital |   |   | 1 = current switch on compressor B sees current |
| SVC\_A | DI-8 | Digital |   |   | 1 = unit A service switch is in SERVICE |
| SVC\_B | DI-9 | Digital |   |   | 1 = unit B service switch is in SERVICE |
| RESET | DI-10 | Digital |   |   | Pushbutton on the RTU door. 1 while held |

**Sheet: Outputs**

| RTU points: outputs |   |   |   |
|---|---|---|---|
| Tag | Terminal | Type | Description |
| COOL\_A | DO-1 | Relay | Unit A compressor contactor |
| FAN\_A | DO-2 | Relay | Unit A indoor fan |
| HEAT\_A | DO-3 | Relay | Unit A heat strip contactor |
| ECON\_A | DO-4 | Relay | Unit A economizer damper open (spring closes it) |
| COOL\_B | DO-5 | Relay | Unit B compressor contactor |
| FAN\_B | DO-6 | Relay | Unit B indoor fan |
| HEAT\_B | DO-7 | Relay | Unit B heat strip contactor |
| ECON\_B | DO-8 | Relay | Unit B economizer damper open (spring closes it) |
| EXH | DO-9 | Relay | DC exhaust fan, -48 V, runs with no AC in the hut |
| ALARMS | - | List of text | Codes from the Alarms tab, in any order |
| LEAD | - | Text | A or B, shown on the RTU screen and the NOC page |
| MODE | - | Text | One of the modes on the Modes tab |
| Relay 1 = energised = running. All relays open with the RTU off. |   |   |   |

**Sheet: Modes**

| MODE values, highest first |   |
|---|---|
| Mode | When |
| SMOKE | Smoke shutdown, until it is reset |
| H2 | High hydrogen shutdown (sequence 10.2) |
| NOSUPPLY | No AC in the hut, or still in the 60 s after it came back |
| SAFE | No good indoor sensor (sequence 2.5) |
| COOL2 | Both compressors commanded |
| COOL1 | One compressor commanded |
| FREE | Free cooling, damper open |
| HEAT | Heat strip on |
| IDLE | None of the above |
| If more than one applies, show the one nearest the top. |   |

**Sheet: Alarms**

| Alarm list for the NOC |   |   |   |   |
|---|---|---|---|---|
| Code | Severity | Condition | Delay | Clears |
| SMOKE | Critical | SMOKE on, or shutdown not yet reset | None | Reset (sequence 11) |
| H2\_HIGH | Critical | H2\_HI on | None | H2\_HI off |
| H2\_LOW | Major | H2\_LO on | None | H2\_LO off |
| TEMP\_CRIT | Critical | Control temperature 100 F or more | 30 s | Below 98 F |
| TEMP\_HIGH | Major | Control temperature 90 F or more | 5 min | Below 86 F |
| TEMP\_LOW | Major | Control temperature 45 F or less | 10 min | Above 48 F |
| SENSOR\_ALL | Critical | No good indoor sensor | 60 s | Any indoor sensor good |
| SENSOR\_FAIL | Minor | One fitted indoor sensor bad, the other good | 60 s | Both good, or neither |
| SENSOR\_DISAGREE | Minor | Sequence 2.4 | In 2.4 | In 2.4 |
| OAT\_FAIL | Minor | OAT or OARH bad | 60 s | Both good |
| NO\_SUPPLY | Critical | MAINS and GEN\_ON both off | 30 s | Either on |
| ON\_GENERATOR | Minor | GEN\_ON on | None | GEN\_ON off |
| UNIT\_A\_FAIL | Major | Unit A failed to prove, waiting to retry (sequence 7) | In 7 | Retry allowed, or locked out |
| UNIT\_B\_FAIL | Major | Same, unit B | In 7 | Same |
| UNIT\_A\_LOCKOUT | Major | Unit A locked out (sequence 7) | None | In 7 |
| UNIT\_B\_LOCKOUT | Major | Same, unit B | None | Same |
| UNIT\_A\_STUCK | Major | FB\_A on with compressor A not called | 60 s | FB\_A off |
| UNIT\_B\_STUCK | Major | Same, unit B | 60 s | Same |
| SVC\_A | Minor | Unit A switch in SERVICE | None | Switch back |
| SVC\_B | Minor | Same, unit B | None | Same |
| Delay = condition has to be true that long without a break before the alarm goes active. |   |   |   |   |

## hut\_controller\_template.py

[Open the file](inputs/hut_controller_template.py) · Python code, 3 KB

```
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
```

## hut\_survey\_2026-06.xlsx

[Open the file](inputs/hut_survey_2026-06.xlsx) · Excel workbook, 11 KB

**Sheet: Huts**

| Equipment hut survey, June 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Site | Hut | Location | Building | Built | Cooling set point, F | Notes | Surveyed | By |
| CHR | Churubusco | US 33 at Blue Lake Rd | 12x20 concrete | 2011 | 78 |   | 2026-06-09 | SG |
| GRB | Grabill | Page Rd, behind the substation | 12x20 concrete | 2009 | 78 |   | 2026-06-10 | SG |
| HUN | Huntertown | Lima Rd at Cedar Canyons | 12x28 concrete | 2017 | 75 | School corp. and county 911 colo. Contract says rack intake 80 or less, hence 75. | 2026-06-09 | SG |
| LEO | Leo-Cedarville | SR 1 north of Schwartz Rd | 12x20 concrete | 2012 | 78 |   | 2026-06-10 | SG |
| MRV | Monroeville | Monroeville Rd at the grain elevator | 10x12 concrete | 2006 | 78 | Smallest hut. Harvest dust, filters monthly Sep-Nov. | 2026-06-11 | MM |
| NHV | New Haven | Hartzell Rd | 12x28 concrete | 2018 | 75 | Wireless carrier colo, same 80 F clause as HUN. | 2026-06-11 | MM |
| OSS | Ossian | SR 1 at 850 N | 12x20 concrete | 2014 | 78 |   | 2026-06-16 | MM |
| ROA | Roanoke | US 24 frontage road | 12x20 steel | 2021 | 80 | LFP battery plant, vendor is fine with 80. | 2026-06-16 | MM |
| WDB | Woodburn | Bull Rapids Rd | 10x16 concrete | 2008 | 78 |   | 2026-06-17 | SG |
| SG = Sven Grant, MM = Mason Munoz. GRB generator note added after the 6/28 outage. |   |   |   |   |   |   |   |   |

**Sheet: HVAC units**

| HVAC units |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Site | Unit | Make | Model | Serial | Year | Tons | Running kW at 95 F (compressor + fan) | Compressor LRA | Heat strip, kW | Economizer | Mfr minimum off time, s | Notes |
| CHR | A | Calloway | CW30E-10 | C1104-2217 | 2011 | 2.5 | 3.4 | 73 | 5 | Yes | 300 |   |
| CHR | B | Calloway | CW30E-10 | C1104-2218 | 2011 | 2.5 | 3.4 | 73 | 5 | Yes, disabled | 300 | Damper motor seized shut, unplugged. WO 26-1187, part on order. |
| GRB | A | Calloway | CW30E-05 | C1906-0841 | 2019 | 2.5 | 3.3 | 73 | 5 | Yes | 300 |   |
| GRB | B | Calloway | CW30E-05 | C1906-0842 | 2019 | 2.5 | 3.3 | 73 | 5 | Yes | 300 |   |
| HUN | A | Harwick Wall-Pak | WP60-DE | T17-55310 | 2017 | 5 | 6.1 | 134 | 10 | Yes | 300 |   |
| HUN | B | Harwick Wall-Pak | WP60-DE | T17-55311 | 2017 | 5 | 6.1 | 134 | 10 | Yes | 300 |   |
| LEO | A | Calloway | CW30E-10 | C1205-1190 | 2012 | 2.5 | 3.4 | 73 | 5 | Yes | 300 |   |
| LEO | B | Calloway | CW36E-05 | C2307-3052 | 2023 | 3 | 3.9 | 77 | 5 | Yes | 300 | Replaced after hail, 3 ton was what they had in stock |
| MRV | A | Dunmore | DV18 | 88-40417 | 2006 | 1.5 | 2.3 | 48 | 0 | No | 420 | Reciprocating. Mfr wants 7 min off between runs. |
| MRV | B | Calloway | CW18E-05 | C2108-0077 | 2021 | 1.5 | 2 | 44 | 3 | No | 300 |   |
| NHV | A | Harwick Wall-Pak | WP60-DE | T18-60122 | 2018 | 5 | 6.1 | 134 | 10 | Yes | 300 |   |
| NHV | B | Harwick Wall-Pak | WP60-DE | T18-60123 | 2018 | 5 | 6.1 | 134 | 10 | Yes | 300 |   |
| OSS | A | Calloway | CW30E-10 | C1403-0655 | 2014 | 2.5 | 3.4 | 73 | 5 | Yes | 300 |   |
| OSS | B | Calloway | CW30E-10 | C1403-0656 | 2014 | 2.5 | 3.4 | 73 | 0 | Yes | 300 | Strip burnt out, removed Jan 2025. Not being replaced. |
| ROA | A | Harwick Wall-Pak | WP36-DE | T21-71904 | 2021 | 3 | 3.6 | 77 | 5 | Yes | 240 |   |
| ROA | B | Harwick Wall-Pak | WP36-DE | T21-71905 | 2021 | 3 | 3.6 | 77 | 5 | Yes | 240 |   |
| WDB | A | Calloway | CW24-05 | C0803-1412 | 2008 | 2 | 2.8 | 58 | 5 | No | 300 |   |
| WDB | B | Calloway | CW24-05 | C0803-1413 | 2008 | 2 | 2.8 | 58 | 5 | No | 300 |   |
| All units 208/230 V single phase, one compressor stage. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Power**

| DC plant and generator |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Site | DC load, A at 54 V | Battery recharge limit, A | Rectifier efficiency | Batteries | Generator | Standby kW on installed fuel | Fuel | Notes |
| CHR | 112 | 40 | 0.92 | VRLA | Northfield NG20 | 20 | Natural gas |   |
| GRB | 118 | 40 | 0.92 | VRLA | Northfield LP17 | 17 | LP | Tripped on overload 6/28, reset 11:40 pm |
| HUN | 236 | 80 | 0.94 | VRLA | Corbin 45D | 45 | Diesel |   |
| LEO | 96 | 40 | 0.92 | VRLA | Northfield LP22 | 22 | LP |   |
| MRV | 41 | 20 | 0.88 | VRLA | None |   |   | Inlet box only. Gets the 25 kW trailer. |
| NHV | 265 | 80 | 0.94 | VRLA | Corbin 35D | 35 | Diesel |   |
| OSS | 104 | 40 | 0.92 | VRLA | Northfield NG17 | 17 | Natural gas |   |
| ROA | 88 | 60 | 0.96 | LFP | Northfield NG25 | 25 | Natural gas |   |
| WDB | 63 | 30 | 0.88 | VRLA | Northfield LP14 | 14 | LP |   |
| DC load is the plant meter reading on the survey date. Recharge limit is the rectifier controller setting. |   |   |   |   |   |   |   |   |

**Sheet: Sensors and DC fan**

| Sensors and DC fan, as they will be wired to the new RTU |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Site | T1 indoor | T2 indoor | Outdoor temp / RH | H2 detector | DC exhaust fan | Notes |
| CHR | Yes | Yes | Yes | Yes | Yes |   |
| GRB | Yes | Yes | Yes | Yes | Yes |   |
| HUN | Yes | Yes | Yes | Yes | Yes |   |
| LEO | Yes | Yes | Yes | Yes | Yes |   |
| MRV | Yes | No | Yes | Yes | No | One indoor sensor, on the rack end. H2 relay runs a wall louver fan of its own, nothing for us to switch. |
| NHV | Yes | Yes | Yes | Yes | Yes |   |
| OSS | Yes | Yes | Yes | Yes | Yes |   |
| ROA | Yes | Yes | Yes | No | Yes | Lithium plant, no hydrogen detector. H2 inputs left open on the terminal strip. |
| WDB | Yes | Yes | Yes | Yes | Yes |   |

## hutsim.py

[Open the file](inputs/hutsim.py) · Python code, 11 KB

```
#!/usr/bin/env python3
"""
hutsim.py - runs a hut controller against a model of the Grabill hut.

  python3 hutsim.py --controller hut_controller.py --sites sites.json \
                    --replay replay_2026-06-27_to_30.csv --out grb_replay.csv

Only GRB is modelled. The controller gets the same calls it gets on the RTU (see the
docstring in hut_controller_template.py): HutController(site, cfg, store), then
step(now, mono, inp) every 5 s.

The trace has a row every minute, plus a row on any scan where an output, the mode, the
lead or the alarm list changes. Times in the trace are UTC, with local alongside.

Options for trying other things
  --events FILE        csv with header  t_utc,tag,value,duration_s
                       forces an input tag to a value for that long, e.g.
                         2026-06-27T18:00:00Z,SMOKE,1,600
                         2026-06-27T20:00:00Z,T2,bad,3600
                       (bad = failed loop, comes in as None)
  --restart-at T_UTC   restarts the controller app at that time (45 s with relays open).
                       Can be given more than once.
  --gen-fail           generator does not start

Model notes: two-node thermal model, constants fitted to the June trend by eye. Good
enough for sequencing, not for sizing. The generator drops out and stays out until the
mains returns if it is loaded past 90 % for 10 s or sees two compressors start within
10 s of each other.

S. Grant, 2 July 2026
"""
import argparse
import bisect
import csv
import importlib.util
import json
import random
from collections import Counter, deque
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

SCAN_S = 5
LOCAL = ZoneInfo("America/Indiana/Indianapolis")

# ---- Grabill plant ------------------------------------------------------------
IT_HEAT_BTUH = 23600.0      # 118 A at 54 V, plus rectifier loss
UA = 120.0                  # walls, roof, door, BTU/h/F
SOLAR = 2800.0              # roof and west wall on a clear hot day, BTU/h
C_AIR = 900.0               # air, racks, ducts, BTU/F
C_MASS = 9000.0             # slab and walls
H_MASS = 2000.0             # air to slab and walls, BTU/h/F
SENS_95 = 22000.0           # one unit, sensible BTU/h at 95 F outdoor
ECON_CFM = 1000.0
EXH_CFM = 600.0
HEAT_BTUH = 17060.0         # 5 kW strip
COMP_KW_95 = 2.9
FAN_KW = 0.4
GEN_KW = 17.0
GEN_START_S = 20            # mains lost to generator carrying the hut
RETRANSFER_S = 600          # mains must be good this long before the ATS goes back
RECT_KW = 6.93
RECHARGE_KW = 2.35          # for the first two hours after an outage starts

RELAYS = ["COOL_A", "FAN_A", "HEAT_A", "ECON_A",
          "COOL_B", "FAN_B", "HEAT_B", "ECON_B", "EXH"]


def parse_t(s):
    return datetime.strptime(s.strip(), "%Y-%m-%dT%H:%M:%SZ").replace(
        tzinfo=timezone.utc).timestamp()


def fmt_t(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Store:
    def __init__(self):
        self._text = "{}"
        self.saves = 0

    def load(self):
        return json.loads(self._text)

    def save(self, d):
        self._text = json.dumps(d)
        self.saves += 1


class Replay:
    def __init__(self, path):
        self.t, self.oat, self.rh, self.mains = [], [], [], []
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                self.t.append(parse_t(r["ts_utc"]))
                self.oat.append(float(r["oat_f"]) if r["oat_f"] else None)
                self.rh.append(float(r["oa_rh_pct"]) if r["oa_rh_pct"] else None)
                self.mains.append(int(r["mains"]))

    def at(self, t):
        i = max(0, bisect.bisect_right(self.t, t) - 1)
        return self.oat[i], self.rh[i], self.mains[i]


def load_events(path):
    ev = []
    if path:
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                t0 = parse_t(r["t_utc"])
                v = r["value"].strip().lower()
                v = None if v == "bad" else float(v)
                tag = r["tag"].strip()
                if v is not None and tag not in ("T1", "T2", "OAT", "OARH"):
                    v = int(v)
                ev.append((t0, t0 + float(r["duration_s"]), tag, v))
    return ev


def load_controller(path):
    spec = importlib.util.spec_from_file_location("hut_controller", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.HutController


def main():
    ap = argparse.ArgumentParser(description="Run a hut controller against the GRB model")
    ap.add_argument("--controller", required=True)
    ap.add_argument("--sites", required=True)
    ap.add_argument("--replay", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--events")
    ap.add_argument("--restart-at", action="append", default=[])
    ap.add_argument("--gen-fail", action="store_true")
    a = ap.parse_args()

    cls = load_controller(a.controller)
    with open(a.sites) as f:
        cfg = json.load(f)["GRB"]
    rp = Replay(a.replay)
    events = load_events(a.events)
    restarts = deque(sorted(parse_t(s) for s in a.restart_at))
    rng = random.Random(1187)

    store = Store()
    ctl = cls("GRB", cfg, store)
    t0 = rp.t[0]
    boot = t0
    down_until = None

    air, mass = 78.5, 78.0
    oat_phys = 75.0
    comp = {"A": 0, "B": 0}
    last_stop = {"A": -1e9, "B": -1e9}
    last_start = {"A": -1e9, "B": -1e9}
    on_gen, gen_tripped = False, False
    mains_lost = mains_back = outage_start = None
    overload = 0
    relays = {k: 0 for k in RELAYS}
    shown = {"LEAD": "", "MODE": "", "ALARMS": []}

    starts, run_s = Counter(), Counter()
    kwh = 0.0
    over85 = 0
    t_max, t_sum, n = -99.0, 0.0, 0
    short, trips, both_on_gen = 0, 0, 0

    fo = open(a.out, "w", newline="")
    w = csv.writer(fo)
    w.writerow(["ts_utc", "ts_local", "t1_f", "t2_f", "oat_f", "oa_rh_pct", "mains", "gen_on",
                "fb_a", "fb_b"] + [k.lower() for k in RELAYS] + ["lead", "mode", "alarms"])
    last_sig = None

    t = t0
    while t <= rp.t[-1]:
        # --- supply
        oat, rh, mains = rp.at(t)
        if oat is not None:
            oat_phys = oat
        brk = False
        if not mains:
            mains_back = None
            if mains_lost is None:
                mains_lost = t
                if outage_start is None:
                    outage_start = t
            if not on_gen and not a.gen_fail and not gen_tripped \
                    and t - mains_lost >= GEN_START_S:
                on_gen = True
        else:
            mains_lost = None
            if on_gen:
                if mains_back is None:
                    mains_back = t
                if t - mains_back >= RETRANSFER_S:
                    on_gen, brk = False, True      # ATS break, shorter than a scan
            else:
                gen_tripped = False
        live = bool(mains or on_gen)

        # --- inputs
        inp = {
            "T1": round(air + 0.7 + rng.gauss(0, 0.06), 1),
            "T2": round(air - 0.7 + rng.gauss(0, 0.06), 1),
            "OAT": oat, "OARH": rh,
            "MAINS": mains, "GEN_ON": int(on_gen),
            "SMOKE": 0, "H2_LO": 0, "H2_HI": 0,
            "FB_A": comp["A"] if live and not brk else 0,
            "FB_B": comp["B"] if live and not brk else 0,
            "SVC_A": 0, "SVC_B": 0, "RESET": 0,
        }
        for e0, e1, tag, v in events:
            if e0 <= t < e1:
                inp[tag] = v

        # --- controller
        if restarts and t >= restarts[0]:
            restarts.popleft()
            down_until = t + 45
            ctl = None
        if down_until is not None and t >= down_until:
            down_until = None
            boot = t
            ctl = cls("GRB", cfg, store)
        if ctl is None:
            relays = {k: 0 for k in RELAYS}
            shown = {"LEAD": "", "MODE": "RESTART", "ALARMS": []}
        else:
            out = ctl.step(t, t - boot, dict(inp))
            relays = {k: int(bool(out[k])) for k in RELAYS}
            shown = {k: out[k] for k in ("LEAD", "MODE", "ALARMS")}

        # --- compressors
        for u in "AB":
            want = relays["COOL_" + u] if live else 0
            if brk and comp[u]:
                comp[u] = 0
                last_stop[u] = t - 1
            if want and not comp[u]:
                if t - last_stop[u] < 180:
                    short += 1
                starts[u] += 1
                last_start[u] = t
            elif comp[u] and not want:
                last_stop[u] = t
            comp[u] = want

        # --- load
        kw_hvac = 0.0
        for u in "AB":
            if comp[u]:
                kw_hvac += COMP_KW_95 * (1 + 0.009 * (oat_phys - 95))
                run_s[u] += SCAN_S
            if live and relays["FAN_" + u]:
                kw_hvac += FAN_KW
            if live and relays["HEAT_" + u]:
                kw_hvac += 5.0
        kwh += kw_hvac * SCAN_S / 3600
        if on_gen:
            rech = RECHARGE_KW if outage_start and t - outage_start < 7200 else 0.0
            overload = overload + SCAN_S if RECT_KW + rech + kw_hvac > 0.9 * GEN_KW else 0
            twin = comp["A"] and comp["B"] and abs(last_start["A"] - last_start["B"]) <= 10
            if comp["A"] and comp["B"]:
                both_on_gen += SCAN_S
            if overload >= 10 or twin:
                trips += 1
                on_gen, gen_tripped, overload = False, True, 0
        elif mains:
            outage_start, overload = None, 0

        # --- thermal
        dt = SCAN_S / 3600
        hour = datetime.fromtimestamp(t, LOCAL).hour
        q = IT_HEAT_BTUH + UA * (oat_phys - air) + (SOLAR if 9 <= hour < 19 and oat_phys > 82 else 0)
        for u in "AB":
            fan = live and relays["FAN_" + u]
            if comp[u] and fan:
                q -= SENS_95 * (1 - 0.006 * (oat_phys - 95))
            if fan and relays["ECON_" + u]:
                q -= 1.08 * ECON_CFM * (air - oat_phys)
            if fan and relays["HEAT_" + u]:
                q += HEAT_BTUH
        if relays["EXH"]:
            q -= 1.08 * EXH_CFM * (air - oat_phys)
        flow = H_MASS * (air - mass)
        air += (q - flow) * dt / C_AIR
        mass += flow * dt / C_MASS

        t_max, t_sum, n = max(t_max, air), t_sum + air, n + 1
        over85 += SCAN_S if air > 85 else 0

        # --- trace
        alarms = ";".join(sorted(shown["ALARMS"]))
        sig = (tuple(relays.values()), shown["LEAD"], shown["MODE"], alarms)
        if sig != last_sig or (t - t0) % 60 == 0:
            last_sig = sig
            w.writerow([fmt_t(t), datetime.fromtimestamp(t, LOCAL).strftime("%Y-%m-%d %H:%M:%S")]
                       + ["" if inp[k] is None else inp[k] for k in
                          ("T1", "T2", "OAT", "OARH", "MAINS", "GEN_ON", "FB_A", "FB_B")]
                       + [relays[k] for k in RELAYS] + [shown["LEAD"], shown["MODE"], alarms])
        t += SCAN_S
    fo.close()

    print(f"GRB  {fmt_t(t0)} to {fmt_t(rp.t[-1])}")
    print(f"  hut temperature     avg {t_sum / n:.1f} F, max {t_max:.1f} F, {over85 / 60:.0f} min above 85 F")
    for u in "AB":
        print(f"  compressor {u}        {run_s[u] / 3600:.1f} h, {starts[u]} starts")
    print(f"  HVAC energy         {kwh:.1f} kWh")
    print(f"  restarts < 3 min    {short}")
    print(f"  generator trips     {trips}")
    print(f"  both on generator   {both_on_gen / 60:.1f} min")
    print(f"  flash writes        {store.saves}")


if __name__ == "__main__":
    main()
```

## replay\_2026-06-27\_to\_30.csv

[Open the file](inputs/replay_2026-06-27_to_30.csv) · CSV table, 146 KB

| ts\_utc | oat\_f | oa\_rh\_pct | mains |
|---|---|---|---|
| 2026-06-27T04:00:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:01:00Z | 76.1 | 82 | 1 |
| 2026-06-27T04:02:00Z | 76.1 | 82 | 1 |
| 2026-06-27T04:03:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:04:00Z | 75.9 | 82 | 1 |
| 2026-06-27T04:05:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:06:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:07:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:08:00Z | 75.9 | 82 | 1 |
| 2026-06-27T04:09:00Z | 75.9 | 82 | 1 |
| 2026-06-27T04:10:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:11:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:12:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:13:00Z | 76.1 | 82 | 1 |
| 2026-06-27T04:14:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:15:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:16:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:17:00Z | 76.0 | 82 | 1 |
| 2026-06-27T04:18:00Z | 76.1 | 82 | 1 |
| 2026-06-27T04:19:00Z | 75.9 | 82 | 1 |
| 2026-06-27T04:20:00Z | 75.9 | 82 | 1 |
| 2026-06-27T04:21:00Z | 75.9 | 82 | 1 |
| 2026-06-27T04:22:00Z | 75.9 | 82 | 1 |
| 2026-06-27T04:23:00Z | 75.8 | 83 | 1 |
| 2026-06-27T04:24:00Z | 75.8 | 83 | 1 |
| 2026-06-27T04:25:00Z | 75.8 | 83 | 1 |
| 2026-06-27T04:26:00Z | 75.7 | 83 | 1 |
| 2026-06-27T04:27:00Z | 75.6 | 84 | 1 |
| 2026-06-27T04:28:00Z | 75.7 | 83 | 1 |
| 2026-06-27T04:29:00Z | 75.7 | 83 | 1 |
| 2026-06-27T04:30:00Z | 75.7 | 83 | 1 |
| 2026-06-27T04:31:00Z | 75.7 | 83 | 1 |
| 2026-06-27T04:32:00Z | 75.7 | 83 | 1 |
| 2026-06-27T04:33:00Z | 75.7 | 83 | 1 |
| 2026-06-27T04:34:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:35:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:36:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:37:00Z | 75.5 | 83 | 1 |
| 2026-06-27T04:38:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:39:00Z | 75.5 | 83 | 1 |
| 2026-06-27T04:40:00Z | 75.3 | 84 | 1 |
| 2026-06-27T04:41:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:42:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:43:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:44:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:45:00Z | 75.6 | 83 | 1 |
| 2026-06-27T04:46:00Z | 75.5 | 83 | 1 |
| 2026-06-27T04:47:00Z | 75.4 | 83 | 1 |
| 2026-06-27T04:48:00Z | 75.4 | 83 | 1 |
| 2026-06-27T04:49:00Z | 75.4 | 83 | 1 |
| 2026-06-27T04:50:00Z | 75.4 | 83 | 1 |
| 2026-06-27T04:51:00Z | 75.5 | 83 | 1 |
| 2026-06-27T04:52:00Z | 75.4 | 84 | 1 |
| 2026-06-27T04:53:00Z | 75.4 | 84 | 1 |
| 2026-06-27T04:54:00Z | 75.4 | 84 | 1 |
| 2026-06-27T04:55:00Z | 75.3 | 84 | 1 |
| 2026-06-27T04:56:00Z | 75.2 | 84 | 1 |
| 2026-06-27T04:57:00Z | 75.1 | 84 | 1 |
| 2026-06-27T04:58:00Z | 75.2 | 84 | 1 |

… (4,622 more rows in the original file)
