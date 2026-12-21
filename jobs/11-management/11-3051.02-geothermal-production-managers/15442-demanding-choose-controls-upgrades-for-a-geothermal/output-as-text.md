# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AB1\_change\_sheet\_setpoints\_and\_logic.docx

[Open the file](output/AB1_change_sheet_setpoints_and_logic.docx) · Word document, 46 KB

Alkali Bench Unit 1. For Jessica Crabtree and Christian Soto. Old values are from the control loop schedule, configuration of record 1 May 2026.

**Part A is for now, with the unit running. Part B is for the October 12 to 17 outage and the restart.** Do not load Part A until Denise releases it. Do not load Part B until Halden has approved the work. Make one change at a time, in the order shown.

| **Released by**        | **Part A** | **Part B** |
|------------------------|------------|------------|
| **Name and signature** |            |            |
| **Date**               |            |            |

#### All changes on one page

| **No.** | **Tag**          | **What**               | **Old**                | **New**                                                                         | **When**                   |
|---------|------------------|------------------------|------------------------|---------------------------------------------------------------------------------|----------------------------|
| **A1**  | FIC-305 / FV-305 | Valve position         | 40% open, stuck        | 0%                                                                              | Now                        |
| **A2**  | PI-401           | New early high alarm   | None                   | 2.15 bara, HIGH                                                                 | Now                        |
| **A2**  | PI-401           | New low alarm          | None                   | 0.90 bara, MED                                                                  | Now                        |
| **A2**  | TI-601           | New low alarm          | None                   | 68.5 °C, MED                                                                    | Now                        |
| **A2**  | PDAH-117         | Alarm priority         | MED                    | HIGH                                                                            | Now                        |
| **A2**  | ZI-305           | New “not closed” alarm | None                   | Over 5% for 10 min with FI-300 over 400 t/h, MED                                | Now                        |
| **A3**  | PIC-401          | Setpoint               | 1.20 bara              | 1.00 bara                                                                       | Now                        |
| **A3**  | PIC-401          | Setpoint low limit     | 0.70 bara              | 0.90 bara                                                                       | Now                        |
| **A4**  | TIC-310          | Setpoint               | 78 °C                  | 74 °C                                                                           | Now                        |
| **A4**  | TIC-310          | Setpoint low limit     | 55 °C                  | 72 °C                                                                           | Now                        |
| **B1**  | LIC-201          | Gain / reset / deriv   | 0.9 / 170 s / 0        | 1.8 / 200 s / 0 to start, then set from the bump test                           | Restart                    |
| **B2**  | TDC-210          | Setpoint               | 9.0 °C                 | 6.0 °C, in three steps                                                          | Restart + 1 day            |
| **B2**  | TDC-210          | Setpoint low limit     | 3.0 °C                 | 5.0 °C                                                                          | Restart + 1 day            |
| **B2**  | TDI-210          | Low alarm              | Record as found        | 4.5 °C, HIGH                                                                    | Restart + 1 day            |
| **B2**  | TDI-210          | New low-low alarm      | None                   | 3.5 °C, CRIT                                                                    | Restart + 1 day            |
| **B3**  | TIC-310          | Setpoint source        | Fixed, 74 °C (from A4) | From new block TIC-601, 72 to 78 °C, with an exhaust pressure override to 84 °C | Last, after B2 has settled |

#### Leave these alone

| **Tag**                  | **Value that stays**                            | **Why**                                                                                                                                |
|--------------------------|-------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **JIC-100**              | 4,500 kW, AUTO                                  | Contract and interconnection limit. Expect it to be active for days at a time in cool weather once the changes are in. That is normal. |
| **PSHH-401**             | 2.50 bara trip, 2.30 bara alarm                 | Vantor does not support a higher trip.                                                                                                 |
| **PSLL-118, PSL-118**    | 1.0 barg trip with 0.2 s delay, 1.4 barg alarm  | Nothing wrong with them. The trips came from contactors dropping out.                                                                  |
| **Relay 11-M1**          | 27P1 at 0.88 pu, 2.00 s, and all other settings | Belongs to the interconnection agreement. It has never tripped the unit.                                                               |
| **VSHH-121X, AI-702A/B** | As they are                                     | Protection.                                                                                                                            |
| **FIC-305 setpoint**     | 220 m³/h total, limits 110 and 400              | Minimum flow for both injection pumps.                                                                                                 |
| **PIC-401 staging**      | ±0.04 bara, 3 min, 3 fans minimum               | Works as it should.                                                                                                                    |
| **TDC-210 tuning**       | 0.3 / 600 s / 0                                 | Slow trim. Fine as it is.                                                                                                              |
| **HIC-500**              | As set                                          | Well test speed.                                                                                                                       |

**No trip is bypassed or forced for any step here. If a step seems to need it, stop and call Denise.**

#### Before you start

- Save a full DCS configuration backup and note the file name in the record table at the end.

- Compare every “old” value above with the live value. If one is different, write it down and stop until you know why.

- Trend at 5 s: PI-401, NI-400, TI-310, TI-601, TDI-210, LIC-201 (PV, SP, output), FI-201, PI-202, PI-203, ZI-305, JI-300, JI-101, JIC-100, PI-604.

- Write down the normal pressure at PI-604 and how many INJ-2 pressure alarms you have had this month. That is your baseline for scaling.

- Do not start a step when it is over 30 °C, when wind is gusting over 10 m/s, when a trip alarm is in, or within an hour of shift change.

#### Assumed, please check at the keyboard

- The present TDI-210, LAH-201 and LAL-201 alarm values are not in our papers. Record them before you change anything.

- PIC-401, TIC-310 and TDC-210 are working as the loop schedule describes. FIC-305 output is not in the historian, so we could not tell whether the valve is stuck or being told to open. A1 settles it.

- LIC-201 starting tuning comes from the 19 May trend, the pump curve and a 50:1 equal-percentage valve. The bump test replaces it.

- Delay to INJ-2 is under an hour, from the March test in hourly data. If you see longer, halve the trim gain.

#### Part A. Now, with the unit running

##### A1. FV-305: get it shut

FV-305 went to 40% on 19 February at 14:00 and has stayed there. Injection pump power rose from 213 to 278 kW at the same time. Brine flow is about twice the pumps’ minimum, so the valve should be closed.

[TABLE]

##### A2. Alarms

Load these before any setpoint moves. Force nothing in the field: test each one by moving the alarm limit past the live value, see it come in, then put the limit back. ZI-305 can only clear once A1 has worked.

| **Alarm**                  | **What to do when it comes in**                                                                                                                                                                                                                                                                                                                                |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **PI-401 high, 2.15 bara** | Raise TIC-310 setpoint to 80 °C. At 2.25 bara go to 84 °C. Check that all 18 fans are running. Return to the old setpoint 1 °C at a time once PI-401 has been under 2.00 for 15 minutes. Closing the governor does not help: the vapor goes through XV-102 to the same condenser. Both heat trips last summer gave 21 minutes of warning after the 2.30 alarm. |
| **PI-401 low, 0.90 bara**  | Fans are not dropping off. Raise PIC-401 setpoint to 1.10 and check staging. Outside air is about 0.83 bara here. Never let the condenser get there, or it draws air in.                                                                                                                                                                                       |
| **TI-601 low, 68.5 °C**    | Raise TIC-310 setpoint by 2 °C. The change takes up to an hour to reach INJ-2.                                                                                                                                                                                                                                                                                 |
| **PDAH-117, oil filter**   | Change over to the clean filter on the first alarm. On 30 September the unit tripped 5 h 20 min after this alarm.                                                                                                                                                                                                                                              |
| **ZI-305 not closed**      | Check FIC-305 output and pump flow, as in A1.                                                                                                                                                                                                                                                                                                                  |

##### A3. PIC-401: condenser pressure 1.20 to 1.00 bara

[TABLE]

##### A4. TIC-310: brine outlet 78 to 74 °C

[TABLE]

#### Part B. October outage and restart

Kowalski’s work comes first: LV-201 rebuilt with new digital positioner, FV-305 rebuilt if still needed, feed pump impellers trimmed to 305 mm, hold-in modules on ACC-1 to ACC-18 and LOP-A/B.

##### Checks before restart (no DCS change)

| **Check**                                                                             | **Pass**                                                              |
|---------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| LV-201 and FV-305 stroke, 0 to 100% and back in 5% steps, with signature test         | Follows every step within 1%. Moves on a 0.5% step in both directions |
| Each hold-in module, one starter at a time: interrupt 120 VAC control power for 0.2 s | Contactor stays in. Run feedback does not flicker in the DCS          |
| Same starter: local stop, DCS stop and emergency stop                                 | Drops out at once, every time                                         |
| Same starter: interrupt control power for over 2 s                                    | Drops out and does not restart by itself                              |
| LOP-A stopped with LOP-B in standby, turbine down                                     | LOP-B starts and PSL-118 clears. Note the time it takes               |
| Feed pump report                                                                      | Both at 305 mm, balanced, with as-found sizes recorded                |

##### B1. LIC-201: tuning for the new pumps

The present tuning suits a healthy valve. It is the trim that changes things: with about 2 bar across LV-201 in place of 6.5, the same movement passes less than half the change in flow, so the loop needs more gain. If the trim is put off, leave the tuning at 0.9 / 170 s and do steps 2 to 6 only.

[TABLE]

##### B2. TDC-210: superheat 9 to 6 °C

[TABLE]

##### B3. TIC-310: hold the INJ-2 wellhead at 70 °C

Brine loses 3 to 5 °C on the way to INJ-2, more on cold days. This block moves the TIC-310 setpoint so the far wellhead stays at 70 °C in all weather. The name TIC-601 is ours. Use another if it is taken.

**Build it like this**

| **Part**                       | **Setting**                                                                                                                                                                                                                                                                                  |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Base setpoint**              | 70 + 4.68 - 0.06 x TI-001 (°C). TI-001 filtered over 30 minutes                                                                                                                                                                                                                              |
| **Trim controller TIC-601**    | PV TI-601, filtered over 5 minutes. Setpoint 70.0 °C, limits 69.0 and 76.0. Gain 0.2, reset 3,600 s, deriv 0. TI-601 below setpoint raises the output. Output limited to -2.0 and +2.0 °C                                                                                                    |
| **Output to TIC-310 setpoint** | Base plus trim, held between 72.0 and 78.0 °C. Moves no faster than 2 °C an hour                                                                                                                                                                                                             |
| **Exhaust pressure override**  | PI-401 over 2.15 bara for 60 s: raise TIC-310 setpoint 1 °C a minute, up to 84.0, until PI-401 is under 2.10, then hold. PI-401 under 2.00 for 15 minutes: come back at 0.5 °C a minute. This takes priority over the 78 °C limit and the 2 °C an hour rate. Trim is held while it is active |
| **Bad signal**                 | TI-601 or TI-001 bad, or frozen for 2 hours: TIC-310 setpoint goes to 76.0 and holds. MED alarm. PI-401 bad: override off, MED alarm                                                                                                                                                         |
| **Low flow**                   | FI-301 under 300 t/h or turbine stop valve closed: TIC-310 setpoint 78.0, trim reset to 0                                                                                                                                                                                                    |
| **Switch-over**                | TIC-310 in AUTO uses the operator’s number. In CAS it uses this block. Going either way must not bump: the block tracks the TIC-310 setpoint while in AUTO                                                                                                                                   |
| **Trend tags to add**          | TIC-601 output, override active, TIC-310 remote setpoint                                                                                                                                                                                                                                     |

| **Outdoor temp, °C**              | **-10** | **0** | **10** | **20** | **30** | **36** |
|-----------------------------------|---------|-------|--------|--------|--------|--------|
| **Base setpoint for TIC-310, °C** | 75.3    | 74.7  | 74.1   | 73.5   | 72.9   | 72.5   |

[TABLE]

**Simulation test for B3**

| **Put in**               | **Should see**                                                                                                            | **Seen / initials** |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------|---------------------|
| TI-001 = 0, TI-601 = 70  | TIC-310 setpoint goes to 74.7, at no more than 2 °C an hour                                                               |                     |
| TI-001 = -30             | Stops at 76.5                                                                                                             |                     |
| TI-001 = 50              | Stops at 72.0, not lower                                                                                                  |                     |
| TI-601 = 68              | Trim goes to +0.4, then climbs to +2.0 and stops. Takes about 4 hours, so shorten the reset for this test and put it back |                     |
| PI-401 = 2.20 for 60 s   | Setpoint climbs 1 °C a minute and stops at 84.0                                                                           |                     |
| PI-401 = 1.95 for 15 min | Setpoint comes back at 0.5 °C a minute                                                                                    |                     |
| TI-601 bad quality       | Setpoint 76.0, alarm in                                                                                                   |                     |
| FI-301 = 250             | Setpoint 78.0                                                                                                             |                     |
| CAS to AUTO and back     | No bump in either direction                                                                                               |                     |

#### Order for the restart week

| **When**                   | **What**                                                                                                                                                        |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Before start**           | Stroke tests, hold-in module tests, B1 tuning loaded, B3 block loaded and simulated. PIC-401 at 1.00, TIC-310 AUTO at 78, TDC-210 at 9.0                        |
| **On line, first 4 hours** | FV-305: confirm it opens while injection flow is under 220 m³/h on the way up and shuts after. JI-300 at about 213 kW. Feed pump power about 475 kW at 655 m³/h |
| **Same day**               | TIC-310 to 74 in 1 °C steps, one hour each. Then the B1 bump test                                                                                               |
| **Day 2 to 5**             | B2 superheat steps                                                                                                                                              |
| **Day 6 on**               | B3 to CAS                                                                                                                                                       |
| **Day 14**                 | Send Denise one week of trends and the as-left table                                                                                                            |

**If something goes wrong and you cannot tell what:** PIC-401 to 1.20, TIC-310 to AUTO at 78, TDC-210 to 9.0. That is how the plant runs today. All three are setpoint entries and can be done in any order. Keep LIC-201 at its post-trim tuning.

#### Record

| **No.** | **Tag and item**                 | **As found** | **As left** | **Date, time** | **By** |
|---------|----------------------------------|--------------|-------------|----------------|--------|
| **-**   | Configuration backup file        |              |             |                |        |
| **A1**  | FIC-305 output / ZI-305 / JI-300 |              |             |                |        |
| **A2**  | Alarms loaded and tested         |              |             |                |        |
| **A3**  | PIC-401 setpoint, low limit      |              |             |                |        |
| **A4**  | TIC-310 setpoint, low limit      |              |             |                |        |
| **A4**  | PI-604 baseline                  |              |             |                |        |
| **B1**  | LIC-201 gain, reset              |              |             |                |        |
| **B1**  | Flow per 1% of output            |              |             |                |        |
| **B2**  | TDC-210 setpoint, low limit      |              |             |                |        |
| **B2**  | TDI-210 alarm values             |              |             |                |        |
| **B3**  | TIC-601 gain, reset, limits      |              |             |                |        |
| **B3**  | TIC-310 in CAS                   |              |             |                |        |

## AB1\_improvement\_evaluation.xlsx

[Open the file](output/AB1_improvement_evaluation.xlsx) · Excel workbook, 17.4 MB

**Sheet: Summary**

| Alkali Bench Unit 1: electrical and controls improvements, October 2026 outage |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Los Feliz Plant Services for Halden Alkali Bench. Value is first-year contract revenue on the last 12 months of plant data. Register R-01 to R-08; additions N-1 to N-4. |   |   |   |   |   |   |   |   |   |
| The answer |   |   |   |   |   |   |   |   |   |
| Approve for the October outage, contingency included |   |   |   | 92690 |   |   |   |   |   |
| First-year revenue added |   |   |   | 197061 |   |   |   |   |   |
| Payback on the whole package, years |   |   |   | 0.4704 |   |   |   |   |   |
| Budget left unspent |   |   |   | 307310 |   |   |   |   |   |
| Revenue: recorded last 12 months |   |   |   | 2,449,634.70 |   |   |   |   |   |
| Revenue: a full year as the plant runs today (FV-305 stuck open) |   |   |   | 2,416,811.03 |   |   |   |   |   |
| Revenue: a full year with everything recommended |   |   |   | 2,613,872.10 |   |   |   |   |   |
| Hours a year at the 4,500 kW paid limit: today, then after |   |   |   | 0 | 4832 |   |   |   |   |
| No. | Idea | Decision | Cost, \$ (DO items include 15% contingency) | Value on its own, \$/yr | Value on top of everything else recommended, \$/yr | Payback on that, years | Meets the 3-year rule? | Claimed value, \$/yr | Why |
| R-03 | Lower condenser pressure | DO, at 1.00 bara not 0.75. Now | 0 | 58369.3 | 6082.59 | No cost | Under \$5,000 | 283300 | Setpoint entry, no new logic. Below 1.00 adds nothing once the rest is in. 0.75 is below outside air pressure at this site (0.83 bara) and would draw air in. |
| R-04 | Lower brine outlet temperature | DO, modified. 74 °C now, wellhead control in October | 6670 | 57626.5 | 29219.3 | 0.2283 | Yes | 315500 | 60 °C would drop silica out in the injection line. Hold the far wellhead at 70 °C instead. |
|   | of which the new logic, over a free fixed 74 °C | Included above | 6670 | - | 3197.55 | 2.086 | Yes | - | The logic has to earn its own keep. It does, and it also protects the well on cold nights and the turbine on hot days. |
| N-1 | Rebuild LV-201, then superheat 9 to 6 °C | DO (replaces R-05) | 13110 | 21247.2 | 10126 | 1.2947 | Yes | - | The valve sticks. Fixing it stops the swing that forces the high superheat setting. |
| N-2 | Hold-in modules on 20 starters | DO (replaces R-06 and R-07) | 26450 | 24099.8 | 26006.5 | 1.0171 | Yes | - | 9 of 14 trips came from line dips under 0.2 s that dropped fan and oil pump contactors. |
| N-3 | Trim feed pump impellers to 305 mm | DO (replaces R-02) | 33350 | 56498.3 | 28411.8 | 1.1738 | Yes | - | Takes out most of the 6.5 bar that LV-201 burns off, for a sixth of the price of drives. |
| N-4 | Free or rebuild FV-305 | DO. Try to close it now, rebuild in October | 13110 | 39587.8 | 19813.9 | 0.6617 | Yes | - | Recirculation valve stuck 40% open since 19 February. Costs 65 kW around the clock. |
| R-01 | Drives on 18 condenser fans | SKIP | 337000 | 44073.4 | -3613.13 | Never | No | 167500 | Fans already cycle off in cool weather and the plant is at its paid limit then. In hot weather they must run flat out and a drive only adds losses. |
| R-02 | Drives on feed pumps | SKIP. Do N-3 | 161000 | 84968.2 | 11379 | 14.1489 | No | 173500 | Cost shown is the extra over the trim. Also needs the capacitor bank dealt with, and the drives would trip on the same line dips. |
| R-05 | Tuning specialist for LIC-201 | SKIP. Do N-1 | 9000 | 0 | 0 | Never | No | - | Tuning cannot cure a sticking valve. Two tunings already lasted a week each. |
| R-06 | New lube oil pumps and accumulator | SKIP. Do N-2 | 84000 | 0 | 0 | Never | No | - | The pumps are sound. With oil pressure held the fans still drop out and the unit still trips, as on 29 July and 5 February. The other oil trip was a plugged filter. |
| R-07 | Longer delay on relay 11-M1 | SKIP | 3200 | 0 | 0 | Never | Under \$5,000 | - | The relay has never tripped the unit. Utility approval takes up to 120 days. |
| R-08 | LoopWise optimizer | SKIP | 62000 | - | 0 | Never | No | 75700 | It writes the same setpoints we are fixing for free. Value shown is what a lower pressure still adds. \$18,000 a year after year one. |
| Total recommended |   |   | 92690 |   | 197061 | 0.4704 |   |   | The package total is larger than the column above adds to. Each line shows what is lost if only that item is dropped, and the others then fill part of the gap up to the 4,500 kW limit. |
| If the value comes in low |   |   |   |   |   |   |   |   |   |
| No. | Item |   | Cost with contingency, \$ | Value, \$/yr | Payback at 70% of value, years | Value can fall by, before it fails |   |   |   |
| R-04 | Wellhead control logic |   | 6670 | 3197.55 | 2.98 | 0.3047 |   |   |   |
| N-1 | LV-201 and superheat |   | 13110 | 10126 | 1.8496 | 0.5684 |   |   |   |
| N-2 | Hold-in modules |   | 26450 | 26006.5 | 1.4529 | 0.661 |   |   |   |
| N-3 | Impeller trim |   | 33350 | 28411.8 | 1.6769 | 0.6087 |   |   |   |
| N-4 | FV-305 |   | 13110 | 19813.9 | 0.9452 | 0.7794 |   |   |   |
| What waiting until October costs (15 June to 11 October, on last year’s weather and prices) |   |   |   |   |   |   |   |   |   |
| Setpoints: 1.00 bara and 74 °C entered now |   |   |   | 24226.5 |   |   |   |   |   |
| FV-305 closed now |   |   |   | 15051.5 |   |   |   |   |   |
| Recorded loss to FV-305 so far, 19 February to 31 May |   |   |   | 8940.61 |   |   |   |   |   |

**Sheet: Register review**

| Register review: what was claimed, what the records show |   |   |   |   |   |
|---|---|---|---|---|---|
| Claims as submitted in the register of 5 June 2026. |   |   |   |   |   |
| No. | Idea | Claim | What we checked | What we found | Decision |
| R-01 | VFDs on all 18 condenser fans | 260 kW, \$167,500 a year, \$318,000, 1.9 years | Historian fan power by hour; data book 4.4; PPA 4.6; one-line E-101 | The proposal takes 18 fans at full power all year. Recorded average is about 280 kW because PIC-401 already drops fans in cool weather. All 18 run flat out above about 16 °C, where a drive saves nothing. In the cool hours where drives do save, the recommended plant is already at 4,500 kW net and … | Skip |
| R-02 | VFDs on feed pumps FWP-A/B | 269 kW, \$173,500 a year, \$171,000, 1.0 year | Data book 4.7 pump curve; PI-202 and PI-203 | Jessica is right that LV-201 wastes a lot: 6.5 bar. But the pumps must still reach vaporizer pressure, so speed can only drop to about 89%, not 80%, and the cube law does not apply. Real saving is about half the claim. Trimming the impellers gets about 70% of that for \$29,000. The drives trip at … | Skip. Trim instead (N-3) |
| R-03 | Lower condenser pressure setpoint | 0.75 bara, 440 kW, \$283,300 a year, \$5,800 | Data book 4.1, 4.3, 4.4; site elevation; hourly model | Direction is right, the number is not. Above about 16 °C the fans are already flat out, so the setpoint changes nothing. The output curve goes flat below about 0.90 bara. Outside air at 5,380 ft is about 0.83 bara: under that, air leaks in, there is only a manual vent, and air with isopentane is a … | Do, at 1.00 bara |
| R-04 | Lower brine outlet temperature setpoint | 60 °C, 490 kW, \$315,500 a year, no cost | OVA-26-2217; TI-601; 10 to 12 March data | The 108 mg/L is silicon. As silica it is 231 mg/L, against about 210 at 60 °C, so the brine would scale. The far wellhead runs 3 to 5 °C colder than TIC-310. The March gain holds up (about 21 kW per degree after allowing for colder weather), but most added winter output is above the paid limit. … | Do, modified |
| R-05 | Retune LIC-201 | Stops level cycling, \$9,000 | LIC-201 trend and bump test, 19 May | In manual the output moved 2.5% and flow did not follow, then jumped 20 m3/h. The valve sticks over a 3% band. Superheat swings from 12 down to 3.7 °C with a 3.0 °C turbine limit, so this is a reliability repair as well. | Skip. Rebuild the valve (N-1) |
| R-06 | Replace lube oil pumps and add accumulator | Stops 8 of 14 trips, \$84,000 | DCS journal to the millisecond; relay log | Seven of the eight oil trips came within 2 s of a line dip that dropped the 120 V control contactor. The eighth was a plugged filter with 5 h 20 min of warning. On 29 July and 5 February the oil pump held and the unit still tripped because all the fans had dropped. New pumps would prevent none of … | Skip. Hold-in modules (N-2) |
| R-07 | Extend undervoltage delay on relay 11-M1 | Stops losing the unit on dips, \$3,200 | Relay history; SGIA Attachment 3 | 27P1 picked up 14 times and timed out 0 times. Longest dip 0.18 s against a 2 s delay. Nothing to fix. The setting belongs to the interconnection agreement: written approval, coordination study, up to 120 days. | Skip |
| R-08 | LoopWise plant optimizer | 118 kW, \$75,700 a year, \$62,000 | Scenarios S01 and S20 | It writes condenser, brine and superheat setpoints. Those are the three we are setting. With them in place, lower pressure adds nothing, superheat is held by the turbine limit and brine by silica. The 3% is an average from other plants and is not guaranteed. \$18,000 a year follows. | Skip |
| N-1 | Rebuild LV-201, then lower superheat | Added by us | LIC-201 trend; data book 4.6 | Repack, rebuild actuator, new digital positioner. Then superheat from 9 to 6 °C in steps. Keeps 3 °C above the turbine limit; today’s low points are only 0.7 °C above it. 5 °C later would add about \$3,000 a year if the valve proves steady. | Do |
| N-2 | Contactor hold-in modules | Added by us | Trips sheet; Kowalski item 10 | Modules hold through a dip to 25% volts for up to 2 s. Worst dip on record 54% and 0.18 s. All 20 starters are needed: oil pumps alone would leave the fans dropping out. Cheaper alternative looked at: oil pump modules plus automatic fan restart logic, about \$8,100. Not chosen: it relies on … | Do |
| N-3 | Trim feed pump impellers | Added by us | Feed pumps sheet; Kowalski item 17 | 330 to 305 mm. Leaves about 2 bar across LV-201. Needs four working days, so it sets the length of the outage. | Do |
| N-4 | FV-305 stuck open | Added by us | ZI-305 and JI-300 | Position went from 0 to 40% on 19 February at 14:00 and has not moved. Injection pumps went from 213 to 278 kW at the same hour with no change in brine flow. Try it from the DCS now. If it frees and seals, the rebuild money is not spent. | Do |
| - | Filter alarm response | Added by us, no cost | Journal, 29 to 30 September | Change over the lube oil filter at the first PDAH-117 alarm. Would have saved one trip. | Do, operating instruction |
| - | Automatic runback on high exhaust pressure as its own project | Looked at | Journal 17 July and 21 August | Both trips had 21 minutes of warning. Worth about \$2,700 a year together. Built into the R-04 logic as a pressure override, so no separate spend and no value claimed. | Folded into R-04 |

**Sheet: Costs**

| Costs |   |   |   |   |   |
|---|---|---|---|---|---|
| Kowalski 2026 schedule: installed, with parts, tax and travel, during a planned outage, held to 31 Dec 2026. Pacific Rim: PR-26-0518, valid to 31 July 2026. |   |   |   |   |   |
| Kowalski item | Description | Unit price, \$ |   |   |   |
| 7 | Capacitor bank C-1: disconnect and lock off | 2500 |   |   |   |
| 9 | Power system study with harmonics | 16500 |   |   |   |
| 10 | Contactor hold-in module, per starter | 1150 |   |   |   |
| 12 | Control valve rebuild, 6 to 8 inch, with new positioner | 11400 |   |   |   |
| 13 | Control valve replace complete | 38500 |   |   |   |
| 14 | DCS logic change, per loop | 5800 |   |   |   |
| 16 | Loop tuning specialist | 9000 |   |   |   |
| 17 | Feed pump impeller trim, per pump | 14500 |   |   |   |
| 18 | Lube oil pumps replace | 47000 |   |   |   |
| 19 | Accumulator skid | 37000 |   |   |   |
| 21 | Relay setting change and test | 3200 |   |   |   |
| PR-A | Fan drives (Option A) | 318000 |   |   |   |
| PR-B | Feed pump drives (Option B) | 171000 |   |   |   |
| PR-C | LoopWise (Option C), \$18,000 a year from month 13 | 62000 |   |   |   |
| Item | Quantity and basis | Quantity | Cost, \$ | Contingency, \$ | Total, \$ |
| R-03 modified | Setpoint, limit and alarm entries by plant staff | 0 | 0 | 0 | 0 |
| R-04 modified | Wellhead temperature control on TIC-310, one loop | 1 | 5800 | 870 | 6670 |
| N-1 LV-201 rebuild | One valve | 1 | 11400 | 1710 | 13110 |
| N-2 Hold-in modules | 18 fan starters and 2 lube oil pump starters | 20 | 23000 | 3450 | 26450 |
| N-3 Impeller trim | Two pumps to 305 mm | 2 | 29000 | 4350 | 33350 |
| N-4 FV-305 rebuild | One valve, taken as 6 to 8 inch | 1 | 11400 | 1710 | 13110 |
| Recommended for October |   |   | 80600 | 12090 | 92690 |
| Budget left |   |   |   |   | 307310 |
| Not recommended | What the cost has to include |   | Cost, \$ |   |   |
| R-01 | Drives, C-1 taken off the bus, power system study (study and bus compatibility are the customer's, note 4) |   | 337000 |   |   |
| R-02 | Same extras. Combined order discount would not change the answer |   | 190000 |   |   |
| R-05 | Tuning specialist |   | 9000 |   |   |
| R-06 | Pumps and accumulator |   | 84000 |   |   |
| R-07 | Relay change only. Coordination study for the utility would be extra |   | 3200 |   |   |
| R-08 | First-year price only |   | 62000 |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = typed from a source document or a judgment. Black = formula. Change a blue cell and everything recalculates. |   |   |   |
| Input | Value | Unit | Source / why |
| Contract |   |   |   |
| Contract price | 73.5 | \$/MWh | PPA 4.2 |
| Paid limit on net output | 4500 | kW | PPA 1.31 and 4.6, SGIA 1.5. Nothing is paid above this in any hour |
| Summer peak factor | 1.9 |   | PPA 4.3, 1 Jun to 30 Sep, HE17 to HE21 |
| Summer off-peak factor | 0.95 |   | PPA 4.3 |
| Winter peak factor | 1.25 |   | PPA 4.3, 1 Oct to end Feb, HE17 to HE21 |
| Winter off-peak factor | 0.9 |   | PPA 4.3 |
| Spring peak factor | 1.1 |   | PPA 4.3, 1 Mar to 31 May, HE17 to HE21 |
| Spring midday factor | 0.4 |   | PPA 4.3, HE09 to HE16 |
| Spring off-peak factor | 0.85 |   | PPA 4.3 |
| Daylight time ends (PST clock) | 2025-11-02 01:00 |   | Historian stays on PST all year; contract hours are prevailing time, so summer rows shift by one hour |
| Daylight time starts (PST clock) | 2026-03-08 02:00 |   | As above |
| Owner's limits |   |   |   |
| Outage budget, contingency included | 400000 | \$ | Halden |
| Longest payback allowed | 3 | years | Halden |
| Payback rule applies above | 5000 | \$ | Halden |
| Contingency | 0.15 | of cost | Judgment. Fixed prices, but two valves and two pumps are being opened up |
| Plant model |   |   |   |
| Gross at reference condition | 5930 | kW | Data book 4.2 |
| Reference brine flow | 443 | t/h | Data book 4.2 |
| Reference brine inlet | 168 | °C | Data book 4.2 |
| Gross change per °C of brine outlet | 0.005 | per °C lower | Data book 4.5 (1.5% per 3 °C) |
| Gross change per °C of superheat | 0.0022 | per °C lower | Data book 4.6 (0.44% per 2 °C) |
| Gross change per 1.00 of brine flow ratio | 0.906 |   | Fitted to 8,500 running hours in the historian |
| Gross change per °C of brine inlet | 0.0104 | per °C | Fitted to the historian |
| Condenser approach, 18 fans, reference duty | 17 | °C | Data book 4.4 |
| Approach exponent on fans running | 0.75 |   | Fits every point of data book 4.4 within 0.1 °C |
| Approach exponent on heat duty | 0.6 |   | Data book 4.4 |
| All 18 fans at full speed | 396 | kW | Data book 4.1; historian shows 22.0 kW per fan |
| Fewest fans allowed, share of 18 | 0.1667 |   | Loop schedule PIC-401: minimum 3 |
| Average pressure held at the 1.20 setpoint | 1.18 | bara | Historian average while fans are staging. Step control rides just under setpoint |
| Isopentane flow at reference | 655 | m3/h | Historian average, running |
| Isopentane flow change per °C of brine outlet | 0.0044 | per °C lower | Historian: 10 to 12 March against neighbors |
| Isopentane flow change per °C of superheat | 0.004 | per °C lower | Heat balance: vapor specific heat over enthalpy rise |
| Injection pumps, FV-305 shut | 213 | kW | Historian 1 Jun to 19 Feb |
| Injection pumps, FV-305 at 40% | 278 | kW | Historian since 19 Feb 14:00 |
| Other loads when not recorded (trip hours) | 671 | kW | Production pumps 552 + misc. 79 + transformer 40, data book 4.1 |
| Drive efficiency | 0.97 |   | Typical for a 6-pulse low-voltage drive with reactor and filter |
| Brine outlet control (R-04 as modified) |   |   |   |
| INJ-2 wellhead temperature to hold | 70 | °C | Silica sheet: saturation at a 5% high lab result, plus about 1 °C |
| Pipeline drop at 0 °C ambient | 4.68 | °C | Historian fit, TI-310 less TI-601 |
| Pipeline drop change per °C of ambient | -0.06 | °C per °C | Historian fit |
| TIC-310 lowest setpoint | 72 | °C | Judgment, see Silica sheet |
| TIC-310 normal highest setpoint | 78 | °C | Today’s setpoint |
| No brine gain counted when exhaust pressure was above | 2.05 | bara | Hot hours: the pressure override hands the gain back |

**Sheet: Curves**

| Data book curves used |   |   |   |   |   |
|---|---|---|---|---|---|
| AB1-CDB-04 section 4.3. The fine table interpolates between the data book points so each hour can be looked up. |   |   |   |   |   |
| Exhaust pressure, bara | Condensing temp, °C | Gross factor | Condensing temp, °C | Gross factor | Exhaust pressure, bara |
| 0.75 | 19.4 | 1.0742 | 15 | 1.0742 | 0.6278 |
| 0.8 | 21.2 | 1.0726 | 15.05 | 1.0742 | 0.6292 |
| 0.85 | 22.8 | 1.0687 | 15.1 | 1.0742 | 0.6306 |
| 0.9 | 24.5 | 1.0628 | 15.15 | 1.0742 | 0.6319 |
| 0.95 | 26 | 1.0551 | 15.2 | 1.0742 | 0.6333 |
| 1 | 27.5 | 1.0458 | 15.25 | 1.0742 | 0.6347 |
| 1.05 | 28.9 | 1.0352 | 15.3 | 1.0742 | 0.6361 |
| 1.1 | 30.3 | 1.0234 | 15.35 | 1.0742 | 0.6375 |
| 1.15 | 31.6 | 1.0115 | 15.4 | 1.0742 | 0.6389 |
| 1.2 | 32.9 | 1 | 15.45 | 1.0742 | 0.6403 |
| 1.25 | 34.1 | 0.9889 | 15.5 | 1.0742 | 0.6417 |
| 1.3 | 35.3 | 0.9781 | 15.55 | 1.0742 | 0.6431 |
| 1.4 | 37.6 | 0.9574 | 15.6 | 1.0742 | 0.6444 |
| 1.6 | 41.8 | 0.9193 | 15.65 | 1.0742 | 0.6458 |
| 1.8 | 45.7 | 0.8847 | 15.7 | 1.0742 | 0.6472 |
| 2 | 49.2 | 0.8529 | 15.75 | 1.0742 | 0.6486 |
| 2.2 | 52.5 | 0.8234 | 15.8 | 1.0742 | 0.65 |
| 2.4 | 55.5 | 0.7959 | 15.85 | 1.0742 | 0.6514 |
|   |   |   | 15.9 | 1.0742 | 0.6528 |
|   |   |   | 15.95 | 1.0742 | 0.6542 |
|   |   |   | 16 | 1.0742 | 0.6556 |
|   |   |   | 16.05 | 1.0742 | 0.6569 |
|   |   |   | 16.1 | 1.0742 | 0.6583 |
|   |   |   | 16.15 | 1.0742 | 0.6597 |
|   |   |   | 16.2 | 1.0742 | 0.6611 |
|   |   |   | 16.25 | 1.0742 | 0.6625 |
|   |   |   | 16.3 | 1.0742 | 0.6639 |
|   |   |   | 16.35 | 1.0742 | 0.6653 |
|   |   |   | 16.4 | 1.0742 | 0.6667 |
|   |   |   | 16.45 | 1.0742 | 0.6681 |
|   |   |   | 16.5 | 1.0742 | 0.6694 |
|   |   |   | 16.55 | 1.0742 | 0.6708 |
|   |   |   | 16.6 | 1.0742 | 0.6722 |
|   |   |   | 16.65 | 1.0742 | 0.6736 |
|   |   |   | 16.7 | 1.0742 | 0.675 |
|   |   |   | 16.75 | 1.0742 | 0.6764 |
|   |   |   | 16.8 | 1.0742 | 0.6778 |
|   |   |   | 16.85 | 1.0742 | 0.6792 |
|   |   |   | 16.9 | 1.0742 | 0.6806 |
|   |   |   | 16.95 | 1.0742 | 0.6819 |
|   |   |   | 17 | 1.0742 | 0.6833 |
|   |   |   | 17.05 | 1.0742 | 0.6847 |
|   |   |   | 17.1 | 1.0742 | 0.6861 |
|   |   |   | 17.15 | 1.0742 | 0.6875 |
|   |   |   | 17.2 | 1.0742 | 0.6889 |
|   |   |   | 17.25 | 1.0742 | 0.6903 |
|   |   |   | 17.3 | 1.0742 | 0.6917 |
|   |   |   | 17.35 | 1.0742 | 0.6931 |
|   |   |   | 17.4 | 1.0742 | 0.6944 |
|   |   |   | 17.45 | 1.0742 | 0.6958 |
|   |   |   | 17.5 | 1.0742 | 0.6972 |
|   |   |   | 17.55 | 1.0742 | 0.6986 |
|   |   |   | 17.6 | 1.0742 | 0.7 |
|   |   |   | 17.65 | 1.0742 | 0.7014 |
|   |   |   | 17.7 | 1.0742 | 0.7028 |
|   |   |   | 17.75 | 1.0742 | 0.7042 |
|   |   |   | 17.8 | 1.0742 | 0.7056 |

… (844 more rows in the original file)

**Sheet: Feed pumps**

| Feed pumps: what the valve wastes, and the trim against drives |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pump curve read from data book 4.7: head = 462 m x (diameter/330)² - 0.000777 x flow². That reproduces all four printed curves. |   |   |   |   |   |   |   |   |   |   |   |
| Where the pressure goes today (historian averages) |   |   |   |   |   |   |   |   |   |   |   |
| Pump discharge header PI-202, bara | 23.9225 |   |   |   |   |   |   |   |   |   |   |
| After LV-201 PI-203, bara | 17.4237 |   |   |   |   |   |   |   |   |   |   |
| Lost across LV-201, bar | 6.4988 |   |   |   |   |   |   |   |   |   |   |
| Density, kg/m3 | 605 |   |   |   |   |   |   |   |   |   |   |
| Flow per pump today, m3/h | 327.5 |   |   |   |   |   |   |   |   |   |   |
| Head today from curve, m | 378.662 |   |   |   |   |   |   |   |   |   |   |
| Implied suction pressure, bara | 1.4487 |   |   |   |   |   |   |   |   |   |   |
| Suction pressure once condenser runs at 1.00 bara | 1.2487 |   |   |   |   |   |   |   |   |   |   |
| Motor efficiency | 0.95 |   |   |   |   |   |   |   |   |   |   |
| Flow per pump after the other changes, m3/h | 337.194 |   |   |   |   |   |   |   |   |   |   |
| Pressure needed after LV-201, bara | 17.4237 |   |   |   |   |   |   |   |   |   |   |
| Option | Impeller, mm | Head at new flow, m | Pressure left across LV-201, bar | Same at 5% more flow, bar | Pump efficiency | Pump kW at 655 m3/h | Pump kW at 685 m3/h | kW per m3/h | Pump kW at new flow | Saving against today’s impeller, kW | Note |
| 330 (today) | 330 | 373.655 | 6.0016 | 5.4642 | 0.7593 | 568.679 | 580.926 | 0.4082 | 576.593 | 0 | As installed |
| 315 | 315 | 332.61 | 3.5655 | 3.0281 | 0.744 | 512.636 | 528.71 | 0.5358 | 523.024 | 53.5694 | Leaves money on the table |
| 305 | 305 | 306.307 | 2.0044 | 1.467 | 0.7388 | 475.916 | 490.042 | 0.4709 | 485.045 | 91.5481 | Recommended. Keeps more than 1 bar for the valve to work with at 5% extra flow |
| 300 | 300 | 293.473 | 1.2428 | 0.7053 | 0.7361 | 457.934 | 471.1 | 0.4389 | 466.443 | 110.151 | Saves a little more, but under 1 bar left at 5% extra flow, and metal cannot be put back |
| 280 | 280 | 244.261 | -1.678 | -2.2154 | 0.7242 | 388.504 | 399.176 | 0.3557 | 395.401 | 181.193 | Too small. Cannot feed the vaporizer |
| VFD | VFD | 273.376 | 0.05 | 0.05 | 0.7193 | 429.172 | 453.463 | 0.8097 | 444.87 | 131.723 | LV-201 locked open, speed set by level. 0.05 bar left across the open valve |
| Pump efficiency read from the data book chart (330 mm) |   |   |   |   |   |   |   |   |   |   |   |
| Flow per pump, m3/h | Efficiency, % |   |   |   |   |   |   |   |   |   |   |
| 0 | 5.5 |   |   |   |   |   |   |   |   |   |   |
| 50 | 24.5 |   |   |   |   |   |   |   |   |   |   |
| 100 | 41.1 |   |   |   |   |   |   |   |   |   |   |
| 150 | 54.5 |   |   |   |   |   |   |   |   |   |   |
| 200 | 64.5 |   |   |   |   |   |   |   |   |   |   |
| 250 | 71.5 |   |   |   |   |   |   |   |   |   |   |
| 300 | 75 |   |   |   |   |   |   |   |   |   |   |
| 340 | 76 |   |   |   |   |   |   |   |   |   |   |
| 400 | 73.3 |   |   |   |   |   |   |   |   |   |   |
| 440 | 69 |   |   |   |   |   |   |   |   |   |   |
| 480 | 62.7 |   |   |   |   |   |   |   |   |   |   |
| Speed the drives would really run at (proposal assumed 80%) | 0.8848 |   |   |   |   |   |   |   |   |   |   |
| Power law check: model at today’s flow against historian JI-200 | 568.679 | 567.552 |   |   |   |   |   |   |   |   |   |

**Sheet: Trips**

| Trips: 14 turbine trips matched to 14 intertie relay events |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trip times from the DCS journal (local time). Relay times are UTC. Hour columns are on the historian clock (PST). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Trip time, local | First-out | Relay event | Relay time, UTC | UTC offset, h | Relay time, local | Trip after dip, s | VA, pu | VB, pu | VC, pu | Lowest phase, pu | Dip length, cycles | Dip length, s | Cause group | What happened |
| 1 | 2025-06-24 16:42 | PSLL-118 | 1 | 2025-06-24 23:42 | 7 | 2025-06-24 16:42 | 1.455 | 0.85 | 0.58 | 0.6 | 0.58 | 7 | 0.1167 | Line dip | Fans and lube pump contactors dropped out. Oil pressure fell to trip in 1 to 2 s |
| 2 | 2025-07-08 18:05 | PSLL-118 | 3 | 2025-07-09 01:05 | 7 | 2025-07-08 18:05 | 1.543 | 0.67 | 0.55 | 0.58 | 0.55 | 6 | 0.1 | Line dip | Fans and lube pump contactors dropped out. Oil pressure fell to trip in 1 to 2 s |
| 3 | 2025-07-17 15:48 | PSHH-401 | none | - | 7 | - | - | - | - | - | - | - | - | Heat and wind | 36 °C and gusting. High exhaust pressure alarm 21 min before the trip |
| 4 | 2025-07-29 17:22 | PSHH-401 | 4 | 2025-07-30 00:21 | 7 | 2025-07-29 17:21 | 67.97 | 0.82 | 0.66 | 0.69 | 0.66 | 6 | 0.1 | Line dip | All fans dropped out, lube pump held. Exhaust pressure reached trip in about 70 to 90 s |
| 5 | 2025-08-12 15:33 | PSLL-118 | 5 | 2025-08-12 22:33 | 7 | 2025-08-12 15:33 | 1.327 | 0.76 | 0.61 | 0.63 | 0.61 | 9 | 0.15 | Line dip | Fans and lube pump contactors dropped out. Oil pressure fell to trip in 1 to 2 s |
| 6 | 2025-08-21 16:27 | PSHH-401 | none | - | 7 | - | - | - | - | - | - | - | - | Heat and wind | 36 °C and gusting. High exhaust pressure alarm 21 min before the trip |
| 7 | 2025-09-03 19:11 | PSLL-118 | 7 | 2025-09-04 02:11 | 7 | 2025-09-03 19:11 | 1.144 | 0.76 | 0.57 | 0.58 | 0.57 | 8 | 0.1333 | Line dip | Fans and lube pump contactors dropped out. Oil pressure fell to trip in 1 to 2 s |
| 8 | 2025-09-30 02:14 | PSLL-118 | none | - | 7 | - | - | - | - | - | - | - | - | Oil filter | Plugged lube oil filter. DP alarm 5 h 20 min earlier. LOP-B started and pressure still fell |
| 9 | 2025-11-17 21:40 | PSLL-118 | 9 | 2025-11-18 05:40 | 8 | 2025-11-17 21:40 | 1.546 | 0.54 | 0.58 | 0.75 | 0.54 | 11 | 0.1833 | Line dip | Fans and lube pump contactors dropped out. Oil pressure fell to trip in 1 to 2 s |
| 10 | 2025-12-21 04:52 | PSLL-118 | 10 | 2025-12-21 12:52 | 8 | 2025-12-21 04:52 | 1.485 | 0.8 | 0.59 | 0.62 | 0.59 | 8 | 0.1333 | Line dip | Fans and lube pump contactors dropped out. Oil pressure fell to trip in 1 to 2 s |
| 11 | 2026-01-28 13:06 | AI-702B | none | - | 8 | - | - | - | - | - | - | - | - | Gas detector | Gas detector at feed pump skid |
| 12 | 2026-02-05 23:29 | PSHH-401 | 12 | 2026-02-06 07:28 | 8 | 2026-02-05 23:28 | 88.442 | 0.8 | 0.67 | 0.69 | 0.67 | 5 | 0.0833 | Line dip | All fans dropped out, lube pump held. Exhaust pressure reached trip in about 70 to 90 s |
| 13 | 2026-04-14 10:17 | VSHH-121X | none | - | 7 | - | - | - | - | - | - | - | - | Vibration | Drive-end bearing vibration |
| 14 | 2026-05-12 17:54 | PSLL-118 | 14 | 2026-05-13 00:54 | 7 | 2026-05-12 17:54 | 1.369 | 0.71 | 0.56 | 0.58 | 0.56 | 7 | 0.1167 | Line dip | Fans and lube pump contactors dropped out. Oil pressure fell to trip in 1 to 2 s |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Line dip trips | 9 |
| All 14 relay events. The relay picked up every time and never timed out, so it never tripped the unit (R-07). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event | Time, UTC | VA, pu | VB, pu | VC, pu | Cycles | Lowest phase, pu | Relay timed out? | Relay setting, s | Dip, s | Did the unit trip? |   |   |   |   |   |
| 1 | 2025-06-24 23:42 | 0.85 | 0.58 | 0.6 | 7 | 0.58 | No | 2 | 0.1167 | Yes |   |   |   |   |   |
| 2 | 2025-07-09 00:22 | 1 | 0.81 | 0.84 | 5 | 0.81 | No | 2 | 0.0833 | No |   |   |   |   |   |
| 3 | 2025-07-09 01:05 | 0.67 | 0.55 | 0.58 | 6 | 0.55 | No | 2 | 0.1 | Yes |   |   |   |   |   |
| 4 | 2025-07-30 00:21 | 0.82 | 0.66 | 0.69 | 6 | 0.66 | No | 2 | 0.1 | Yes |   |   |   |   |   |
| 5 | 2025-08-12 22:33 | 0.76 | 0.61 | 0.63 | 9 | 0.61 | No | 2 | 0.15 | Yes |   |   |   |   |   |
| 6 | 2025-08-12 23:58 | 0.78 | 0.79 | 0.88 | 4 | 0.78 | No | 2 | 0.0667 | Unit already down |   |   |   |   |   |
| 7 | 2025-09-04 02:11 | 0.76 | 0.57 | 0.58 | 8 | 0.57 | No | 2 | 0.1333 | Yes |   |   |   |   |   |
| 8 | 2025-10-27 13:31 | 0.81 | 0.74 | 0.77 | 6 | 0.74 | No | 2 | 0.1 | No |   |   |   |   |   |
| 9 | 2025-11-18 05:40 | 0.54 | 0.58 | 0.75 | 11 | 0.54 | No | 2 | 0.1833 | Yes |   |   |   |   |   |
| 10 | 2025-12-21 12:52 | 0.8 | 0.59 | 0.62 | 8 | 0.59 | No | 2 | 0.1333 | Yes |   |   |   |   |   |
| 11 | 2026-01-07 04:14 | 0.88 | 0.84 | 0.87 | 9 | 0.84 | No | 2 | 0.15 | No |   |   |   |   |   |
| 12 | 2026-02-06 07:28 | 0.8 | 0.67 | 0.69 | 5 | 0.67 | No | 2 | 0.0833 | Yes |   |   |   |   |   |
| 13 | 2026-03-19 22:40 | 0.76 | 0.77 | 0.94 | 7 | 0.76 | No | 2 | 0.1167 | No |   |   |   |   |   |
| 14 | 2026-05-13 00:54 | 0.71 | 0.56 | 0.58 | 7 | 0.56 | No | 2 | 0.1167 | Yes |   |   |   |   |   |
| Highest dip that tripped the unit, pu |   |   |   |   |   | 0.67 |   |   |   |   |   |   |   |   |   |
| Lowest dip it rode through, pu |   |   |   |   |   | 0.74 |   |   |   |   |   |   |   |   |   |
| Longest dip, s (hold-in module covers 2 s) |   |   |   |   |   | 0.1833 |   |   |   |   |   |   |   |   |   |
| Deepest dip, pu (module covers down to 0.25) |   |   |   |   |   | 0.54 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Silica**

| Silica: how cold the brine can go |   |   |   |   |
|---|---|---|---|---|
| The lab reports silicon (Si). Scaling limits are quoted as silica (SiO2), which is 2.14 times higher for the same water. |   |   |   |   |
| Item | Value | Basis |   |   |
| Silicon, injection header, mg/L | 108 | OVA-26-2217, 12 May 2026 |   |   |
| Silica per unit of silicon | 2.1393 | Molecular weights |   |   |
| Silica in the brine, mg/L | 231.043 |   |   |   |
| Allowance for lab error | 0.05 | Judgment; lab control sample 101%, spike 96% |   |   |
| Silica with allowance, mg/L | 242.595 |   |   |   |
| Saturation temperature, as reported, °C | 65.8555 | Amorphous silica, Fournier: log10(mg/kg) = 4.52 - 731/T. Gives 212 at 60 °C, the same limit the register quotes |   |   |
| Saturation temperature with allowance, °C | 69.2198 |   |   |   |
| Coldest wellhead hour on 10 to 12 March at 74 °C outlet | 68.6 | Historian TI-601 |   |   |
| Wellhead temperature to hold at INJ-2, °C | 70 | Saturation with allowance plus about 1 °C |   |   |
| Margin over saturation as reported, °C | 4.1445 |   |   |   |
| Worst pipeline drop, °C (ambient -11.5 °C) | 5.37 |   |   |   |
| Wellhead at the 72 °C low limit on the coldest night, °C | 66.63 | Still above saturation as reported |   |   |
| Brine outlet setpoint, °C | Wellhead on a 0 °C day, °C | Silica that stays dissolved there, mg/L | Silica in brine, share of limit | Verdict |
| 78 | 73.32 | 257.128 | 0.8986 | Clear |
| 76 | 71.32 | 249.977 | 0.9243 | Clear |
| 74 | 69.32 | 242.944 | 0.951 | Clear |
| 72 | 67.32 | 236.03 | 0.9789 | Inside lab error |
| 70 | 65.32 | 229.235 | 1.0079 | Scales |
| 68 | 63.32 | 222.558 | 1.0381 | Scales |
| 66 | 61.32 | 216 | 1.0696 | Scales |
| 63 | 58.32 | 206.382 | 1.1195 | Scales |
| 60 | 55.32 | 197.029 | 1.1726 | Scales |
| R-04 compares 108 mg/L of silicon with a limit written for silica. On the same basis the brine holds 231 mg/L against about 210 at 60 °C, and the far wellhead is 3 to 5 °C colder again. Scale in the injection line or well is not something a setpoint change can undo. |   |   |   |   |
| Weather check on the 10 to 12 March test |   |   |   |   |
|   | 7 to 9 March | 10 to 12 March |   |   |
| Net output, kW | 4169.92 | 4279.31 |   |   |
| Ambient, °C | 6.5986 | 3.4 |   |   |
| Gain per °C of brine after weather, kW (fitted, 24 Feb to 9 Apr) |   | 21 |   |   |
| Same fit applied to this model, kW |   | 24 |   |   |
| The register says 27. Part of that was colder weather. The gap between 21 and 24 is inside the 70% case on the Summary. |   |   |   |   |

**Sheet: LV-201**

| LV-201: the valve sticks, the tuning is fine |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LIC-201 trend, 19 May 2026, 08:00 to 11:30, five-second data. |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Bump test in manual (every third reading) |   |   |
| Time of jump | Loop mode | Direction | Controller output at the jump, % | Flow before, m3/h | Flow after, m3/h | Lowest superheat until next jump, °C | Highest, °C | Jump in flow, m3/h | Time | Output, % | Flow, m3/h |
| 2026-05-19 08:04 | AUTO | Opens | 41.31 | 646.7 | 667.6 | 4.3 | 11.16 | 20.9 | 2026-05-19 09:43 | 38.4 | 648.3 |
| 2026-05-19 08:08 | AUTO | Closes | 38.24 | 667.9 | 647.4 | 5.37 | 11.95 | -20.5 | 2026-05-19 09:44 | 38.4 | 648.6 |
| 2026-05-19 08:18 | AUTO | Opens | 41.25 | 647.1 | 666.9 | 4.54 | 11.03 | 19.8 | 2026-05-19 09:44 | 38.4 | 647 |
| 2026-05-19 08:23 | AUTO | Closes | 38.24 | 667.6 | 647.1 | 5.49 | 11.94 | -20.5 | 2026-05-19 09:44 | 38.4 | 646.6 |
| 2026-05-19 08:32 | AUTO | Opens | 41.32 | 647.1 | 668.1 | 4.22 | 10.92 | 21 | 2026-05-19 09:44 | 38.9 | 646.1 |
| 2026-05-19 08:36 | AUTO | Closes | 38.29 | 668 | 647.5 | 5.27 | 11.83 | -20.5 | 2026-05-19 09:45 | 38.9 | 647.5 |
| 2026-05-19 08:45 | AUTO | Opens | 41.32 | 647.5 | 668.3 | 4.25 | 10.81 | 20.8 | 2026-05-19 09:45 | 38.9 | 647 |
| 2026-05-19 08:49 | AUTO | Closes | 38.24 | 668.1 | 647.2 | 5.18 | 12 | -20.9 | 2026-05-19 09:45 | 38.9 | 647.5 |
| 2026-05-19 08:58 | AUTO | Opens | 41.39 | 647.4 | 668.7 | 4.11 | 10.98 | 21.3 | 2026-05-19 09:45 | 39.4 | 646.6 |
| 2026-05-19 09:03 | AUTO | Closes | 38.35 | 668.1 | 648.4 | 5.02 | 11.6 | -19.7 | 2026-05-19 09:46 | 39.4 | 649.3 |
| 2026-05-19 09:11 | AUTO | Opens | 41.42 | 648.1 | 668.7 | 3.96 | 10.6 | 20.6 | 2026-05-19 09:46 | 39.4 | 648.1 |
| 2026-05-19 09:16 | AUTO | Closes | 38.4 | 668.4 | 648.5 | 4.78 | 11.49 | -19.9 | 2026-05-19 09:46 | 39.4 | 648 |
| 2026-05-19 09:25 | AUTO | Opens | 41.42 | 648.9 | 668.2 | 3.98 | 10.52 | 19.3 | 2026-05-19 09:46 | 39.9 | 647.1 |
| 2026-05-19 09:30 | AUTO | Closes | 38.33 | 668.9 | 647.9 | 4.86 | 11.69 | -21 | 2026-05-19 09:47 | 39.9 | 647.3 |
| 2026-05-19 09:37 | AUTO | Opens | 41.39 | 648 | 668.9 | 4 | 10.65 | 20.9 | 2026-05-19 09:47 | 39.9 | 647.7 |
| 2026-05-19 09:43 | AUTO | Closes | 38.25 | 668.6 | 647.8 | 5.09 | 11.95 | -20.8 | 2026-05-19 09:47 | 39.9 | 648.5 |
| 2026-05-19 09:49 | MAN | Opens | 41.4 | 647.5 | 668.5 | 4.03 | 10.83 | 21 | 2026-05-19 09:47 | 40.4 | 647.3 |
| 2026-05-19 09:56 | MAN | Closes | 38.4 | 668.2 | 648.5 | 4.92 | 11.47 | -19.7 | 2026-05-19 09:48 | 40.4 | 648.4 |
| 2026-05-19 10:08 | AUTO | Opens | 41.42 | 648.8 | 668.5 | 3.9 | 10.41 | 19.7 | 2026-05-19 09:48 | 40.4 | 648.1 |
| 2026-05-19 10:19 | AUTO | Closes | 38.33 | 668.6 | 647.7 | 4.83 | 11.67 | -20.9 | 2026-05-19 09:48 | 40.4 | 648.1 |
| 2026-05-19 10:26 | AUTO | Opens | 41.46 | 648.1 | 669 | 3.87 | 10.7 | 20.9 | 2026-05-19 09:48 | 40.9 | 648 |
| 2026-05-19 10:32 | AUTO | Closes | 38.3 | 668.9 | 647.8 | 4.77 | 11.79 | -21.1 | 2026-05-19 09:49 | 40.9 | 648.1 |
| 2026-05-19 10:37 | AUTO | Opens | 41.48 | 647.3 | 669.2 | 3.67 | 10.76 | 21.9 | 2026-05-19 09:49 | 40.9 | 647.4 |
| 2026-05-19 10:43 | AUTO | Closes | 38.42 | 669.1 | 648.5 | 4.8 | 11.33 | -20.6 | 2026-05-19 09:49 | 40.9 | 646.7 |
| 2026-05-19 10:50 | AUTO | Opens | 41.44 | 649 | 668.8 | 3.89 | 10.54 | 19.8 | 2026-05-19 09:49 | 41.4 | 667 |
| 2026-05-19 10:56 | AUTO | Closes | 38.44 | 668.9 | 649.2 | 4.83 | 11.29 | -19.7 | 2026-05-19 09:50 | 41.4 | 669.3 |
| 2026-05-19 11:03 | AUTO | Opens | 41.5 | 649.3 | 669.6 | 3.65 | 10.26 | 20.3 | 2026-05-19 09:50 | 41.4 | 667.6 |
| 2026-05-19 11:08 | AUTO | Closes | 38.41 | 669.6 | 648.8 | 4.64 | 11.37 | -20.8 | 2026-05-19 09:50 | 41.4 | 667.7 |
| 2026-05-19 11:15 | AUTO | Opens | 41.49 | 648.9 | 669.4 | 3.67 | 10.39 | 20.5 | 2026-05-19 09:50 | 41.4 | 667.4 |
| 2026-05-19 11:20 | AUTO | Closes | 38.45 | 669.2 | 649.1 | 4.74 | 11.27 | -20.1 | 2026-05-19 09:51 | 41.4 | 668.1 |
| 2026-05-19 11:27 | AUTO | Opens | 41.56 | 648.8 | 669.7 | 3.93 | 10.33 | 20.9 | 2026-05-19 09:51 | 41.4 | 668.7 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:51 | 41.4 | 668.4 |
| Output where the valve lets go, opening, % |   |   | 41.4106 |   |   |   |   |   | 2026-05-19 09:51 | 40.9 | 668.6 |
| Output where it lets go, closing, % |   |   | 38.3393 |   |   |   |   |   | 2026-05-19 09:52 | 40.9 | 666.9 |
| Stuck band, % of output |   |   | 3.0713 |   |   |   |   |   | 2026-05-19 09:52 | 40.9 | 668.9 |
| Average flow jump, m3/h |   |   | 20.6 |   |   |   |   |   | 2026-05-19 09:52 | 40.9 | 668.6 |
| Lowest superheat in the trend, °C (limit 3.0) |   |   | 3.65 |   |   |   |   |   | 2026-05-19 09:52 | 40.4 | 669.2 |
| Highest superheat in the trend, °C |   |   | 12 |   |   |   |   |   | 2026-05-19 09:53 | 40.4 | 668.5 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:53 | 40.4 | 668.7 |
| In manual (09:43 to 10:06) the controller was out of the picture. Output was stepped from 38.4% to 40.9% and flow did not move. At 41.4% it jumped. Coming back it did not move again until 38.4%. Level cycles because the valve sits still and then jumps. A tuning specialist (R-05, \$9,000) would be … |   |   |   |   |   |   |   |   | 2026-05-19 09:53 | 40.4 | 668.6 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:53 | 39.9 | 667.2 |
| Starting tuning for LIC-201 after the rebuild and the impeller trim |   |   |   |   |   |   |   |   | 2026-05-19 09:54 | 39.9 | 669.2 |
| Level rate per m3/h of flow imbalance, % per s |   |   | 0.0009 | Trend: level slope changes 1.1 %/min for a 20.5 m3/h step |   |   |   |   | 2026-05-19 09:54 | 39.9 | 667 |
| Flow per 1% of output, healthy valve today, m3/h |   |   | 14.6 | 20.5 m3/h needs 1.4% on an equal-percentage valve (50:1) at 6.5 bar |   |   |   |   | 2026-05-19 09:54 | 39.9 | 669 |
| Flow per 1% of output after trim, m3/h |   |   | 6.2 | Same valve with about 2 bar across it |   |   |   |   | 2026-05-19 09:54 | 39.4 | 667.1 |
| Damping today, gain 0.9 reset 170 s |   |   | 0.707 | Healthy valve, present tuning: well damped, no need to retune |   |   |   |   | 2026-05-19 09:55 | 39.4 | 668.9 |
| Damping after trim, old tuning |   |   | 0.4607 | Sluggish and prone to swing |   |   |   |   | 2026-05-19 09:55 | 39.4 | 668.5 |
| Damping after trim, gain 1.8 reset 200 s |   |   | 0.7067 | Back to where it was. Used on the change sheet |   |   |   |   | 2026-05-19 09:55 | 39.4 | 669.5 |
| Gain x flow per 1%: field rule |   |   | 11.16 | Measure flow per 1% on the bump test, divide 11 by it |   |   |   |   | 2026-05-19 09:55 | 38.9 | 667.9 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:56 | 38.9 | 668.9 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:56 | 38.9 | 667.8 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:56 | 38.9 | 667.3 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:56 | 38.4 | 646.9 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:57 | 38.4 | 648.8 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:57 | 38.4 | 647.4 |
|   |   |   |   |   |   |   |   |   | 2026-05-19 09:57 | 38.4 | 649 |

… (36 more rows in the original file)

(1 chart on this sheet)

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Check | Result | Compare with | OK? | Note |
| Hours in data | 8760 | 8760 | OK | One full year, no gaps |
| Model of today against recorded net, running hours, kW average | 4049.68 | 4053.79 | OK | FV-305 effect put back for the hours before it stuck |
| Running hours modeled | 8511 | 8511 | OK | The rest are outages or part hours and keep their recorded output |
| Recorded delivered energy, MWh | 34544.7 | 26000 | OK | PPA 4.9 floor |
| Highest net output in any hour, recommended, kW | 4500 | 4500 | OK | Export limit untouched |
| Most the generator can be asked for, kW | 6265.33 | 6500 | OK | Turbine continuous rating, data book 4.1 |
| Standard air pressure at 1,640 m, bara | 0.8311 | 0.96 | OK | Compared with the lowest the fans let pressure fall at a 1.00 setpoint (0.04 under) |
| Budget | 92690 | 400000 | OK |   |
| Fault level at MCC-1 480 V, MVA | 27.6569 |   | - | SWG-1 135 MVA and T-2, 2,000 kVA at 5.75% |
| Resonance of C-1 with the system, harmonic number | 6.7893 | 7 | Near 7th | 6-pulse drives produce the 5th and 7th. Rules out drives with C-1 as it stands |
| Trips matched to a relay event within 100 s | 9 | 9 | OK | Clock shift UTC to local is right |
| Pump model at 655 m3/h against JI-200, kW | 568.679 | 567.552 | OK |   |

**Sheet: Assumptions**

| Assumptions and what would change the answer |   |   |
|---|---|---|
| No. | Assumption | If it is wrong |
| 1 | Last 12 months is the typical year, including last October’s outage and the trips that had nothing to do with line dips. | Nine dips a year drives N-2. At five a year it would still pay back in under 3 years. |
| 2 | “Today” means FV-305 stuck open all year, because that is how the plant runs now. It was only stuck for 3½ months of the recorded year. | Only N-4’s stand-alone value and the package total depend on this. No other item’s payback changes. |
| 3 | Gross output follows the data book corrections. Checked against 8,500 hours: average error is under 0.5%. | Payback at 70% of value is on the Summary. |
| 4 | Output above 4,500 kW net earns nothing and cannot be raised (PPA 4.6, SGIA 1.6). | If the limit were ever raised, every item would be worth more and R-01 should be looked at again. |
| 5 | Power bought from the grid during trips is not in the papers, so it is left out. | N-2 is worth slightly more than shown. |
| 6 | With fan and oil pump contactors held in, the unit rides through. Feed and injection pump starters run on 125 VDC and the DCS on UPS-1. No sign in the journal that they or the well pump drives dropped first. | Dips below about 0.65 might still trip the well pump drives. Ask for their settings before October. |
| 7 | Feed pumps can give up 25 mm of impeller. The suction pressure is assumed to fall with condenser pressure, the cautious case. | Kowalski confirms diameter and measures the impellers as found before cutting. |
| 8 | FV-305 is taken as a 6 to 8 inch valve. Its size is not in the papers. | Price may differ a little. |
| 9 | Contingency of 15% covers normal surprises. It does not cover replacing a valve outright (\$38,500 in place of \$11,400). | Come back to Halden before spending beyond the approved total. |
| 10 | Silica at 108 mg/L of silicon is one sample. Solubility is for amorphous silica, the form that scales injection lines. | Resample at INJ-2 monthly for three months. If silica rises over 240 mg/L, raise the wellhead setpoint. |
| 11 | The power contract allows planned outages in October. Buyer needs 60 days’ notice for anything over 24 hours. | Notice must go out by 13 August 2026. |
| 12 | R-04 logic is priced as one loop. It includes the exhaust pressure override, which is not given any value. | A second loop would add \$5,800 and the logic would no longer meet the rule. Fixed 74 °C is the fallback. |
| 13 | Hours above 2.05 bara recorded exhaust pressure get no brine gain, since the override gives it back. | Small. |
| 14 | Hold-in prices and valve prices are for work in the planned outage. Outside it Kowalski adds \$2,750 per call-out. | If Kowalski can fit the modules earlier with the unit running, one starter at a time, summer dips are avoided. |

**Sheet: Scenarios**

| Scenarios: the same 8,760 hours, one change at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue cells are the switches. Each block uses the same three formulas: condensing temperature, fan power, net output (held at the 4,500 kW paid limit). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To test something, change the blue cells in the last block. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario |   |   | S00 |   |   | S01 |   |   | S02 |   |   | S03 |   |   | S04 |
| What it is |   |   | Today: as running now, FV-305 stuck open |   |   | Everything recommended |   |   | Recommended without R-03 (pressure) |   |   | Recommended without R-04 (brine at 78) |   |   | Recommended, brine fixed at 74, no new logic |
| Exhaust pressure held, bara |   |   | 1.18 |   |   | 1 |   |   | 1.18 |   |   | 1 |   |   | 1 |
| Condensing temp at that pressure, °C |   |   | 32.38 |   |   | 27.5 |   |   | 32.38 |   |   | 27.5 |   |   | 27.5 |
| Brine outlet, °C (TRACK = wellhead control) |   |   | 78 |   |   | TRACK |   |   | TRACK |   |   | 78 |   |   | 74 |
| Superheat, °C |   |   | 9 |   |   | 6 |   |   | 6 |   |   | 6 |   |   | 6 |
| Feed pump option |   |   | 330 (today) |   |   | 305 |   |   | 305 |   |   | 305 |   |   | 305 |
| Pump kW at 655 m3/h |   |   | 568.679 |   |   | 475.916 |   |   | 475.916 |   |   | 475.916 |   |   | 475.916 |
| Pump kW per m3/h |   |   | 0.4082 |   |   | 0.4709 |   |   | 0.4709 |   |   | 0.4709 |   |   | 0.4709 |
| Injection pumps, kW |   |   | 278 |   |   | 213 |   |   | 213 |   |   | 213 |   |   | 213 |
| Rides through line dips? 1=yes |   |   | 0 |   |   | 1 |   |   | 1 |   |   | 1 |   |   | 1 |
| Fan drives? 1=yes |   |   | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |   | 0 |
| Revenue, \$/yr |   |   | 2,416,811.03 |   |   | 2,613,872.10 |   |   | 2,607,789.51 |   |   | 2,584,652.77 |   |   | 2,610,674.55 |
| Delivered, MWh/yr |   |   | 34113.8 |   |   | 36825.8 |   |   | 36730.9 |   |   | 36443.7 |   |   | 36786.8 |
| Hours at the paid limit |   |   | 0 |   |   | 4832 |   |   | 2949 |   |   | 4144 |   |   | 4826 |
| Revenue against today, \$/yr |   |   | 0 |   |   | 197061 |   |   | 190978 |   |   | 167842 |   |   | 193864 |
| Start of hour, PST | Cond. temp, °C | Fans, kW | Net paid, kW | Cond. temp, °C | Fans, kW | Net paid, kW | Cond. temp, °C | Fans, kW | Net paid, kW | Cond. temp, °C | Fans, kW | Net paid, kW | Cond. temp, °C | Fans, kW | Net paid, kW |
| 2025-06-01 | 32.38 | 339.629 | 4152.21 | 30.7605 | 396 | 4500 | 32.38 | 351.986 | 4452.76 | 30.2968 | 396 | 4403.81 | 30.746 | 396 | 4496.29 |
| 2025-06-01 01:00 | 32.38 | 319.615 | 4135.95 | 29.8595 | 396 | 4500 | 32.38 | 331.118 | 4434.51 | 29.4003 | 396 | 4411.72 | 29.851 | 396 | 4500 |
| 2025-06-01 02:00 | 32.38 | 340.076 | 4106.66 | 30.7769 | 396 | 4449.64 | 32.38 | 352.382 | 4405.45 | 30.3158 | 396 | 4357.48 | 30.7644 | 396 | 4449.17 |
| 2025-06-01 03:00 | 32.38 | 319.312 | 4159.55 | 29.8505 | 396 | 4500 | 32.38 | 330.779 | 4459.29 | 29.3934 | 396 | 4436.32 | 29.842 | 396 | 4500 |
| 2025-06-01 04:00 | 32.38 | 365.726 | 4158.56 | 31.7961 | 396 | 4476.06 | 32.38 | 379.153 | 4460.04 | 31.326 | 396 | 4378.7 | 31.7768 | 396 | 4471.03 |
| 2025-06-01 05:00 | 32.38 | 349.232 | 4206.62 | 31.151 | 396 | 4500 | 32.38 | 361.935 | 4500 | 30.6854 | 396 | 4446.69 | 31.1371 | 396 | 4500 |
| 2025-06-01 06:00 | 33.5876 | 396 | 4025.93 | 34.0687 | 396 | 4315.66 | 34.0687 | 396 | 4315.66 | 33.5876 | 396 | 4219.06 | 34.0375 | 396 | 4307.7 |
| 2025-06-01 07:00 | 34.1 | 396 | 4026.38 | 34.5888 | 396 | 4315.68 | 34.5888 | 396 | 4315.68 | 34.1 | 396 | 4219.43 | 34.5502 | 396 | 4308.63 |
| 2025-06-01 08:00 | 35.9917 | 396 | 3917.66 | 36.4929 | 396 | 4206.64 | 36.4929 | 396 | 4206.64 | 35.9917 | 396 | 4109.91 | 36.4422 | 396 | 4196.79 |
| 2025-06-01 09:00 | 38.2171 | 396 | 3805.56 | 38.7359 | 396 | 4092.33 | 38.7359 | 396 | 4092.33 | 38.2171 | 396 | 3996.95 | 38.6678 | 396 | 4081.31 |
| 2025-06-01 10:00 | 40.0207 | 396 | 3692.9 | 40.5477 | 396 | 3978.71 | 40.5477 | 396 | 3978.71 | 40.0207 | 396 | 3883.69 | 40.471 | 396 | 3965.93 |
| 2025-06-01 11:00 | 43.1325 | 396 | 3528.99 | 43.6798 | 396 | 3815.21 | 43.6798 | 396 | 3815.21 | 43.1325 | 396 | 3718.72 | 43.5825 | 396 | 3798.09 |
| 2025-06-01 12:00 | 44.6699 | 396 | 3415.2 | 45.2281 | 396 | 3698.14 | 45.2281 | 396 | 3698.14 | 44.6699 | 396 | 3604.26 | 45.1196 | 396 | 3681.61 |
| 2025-06-01 13:00 | 45.3327 | 396 | 3406.82 | 45.8937 | 396 | 3692.28 | 45.8937 | 396 | 3692.28 | 45.3327 | 396 | 3595.74 | 45.7824 | 396 | 3672.62 |
| 2025-06-01 14:00 | 45.0939 | 396 | 3445.05 | 45.658 | 396 | 3732.3 | 45.658 | 396 | 3732.3 | 45.0939 | 396 | 3634.16 | 45.5446 | 396 | 3711.88 |
| 2025-06-01 15:00 | 46.894 | 396 | 3328.13 | 47.4671 | 396 | 3612.59 | 47.4671 | 396 | 3612.59 | 46.894 | 396 | 3516.32 | 47.3454 | 396 | 3591.11 |
| 2025-06-01 16:00 | 46.1033 | 396 | 3362.6 | 46.6705 | 396 | 3647.66 | 46.6705 | 396 | 3647.66 | 46.1033 | 396 | 3551.25 | 46.5527 | 396 | 3626.74 |
| 2025-06-01 17:00 | 45.6659 | 396 | 3396.26 | 46.2286 | 396 | 3678.1 | 46.2286 | 396 | 3678.1 | 45.6659 | 396 | 3585.01 | 46.1165 | 396 | 3661.19 |
| 2025-06-01 18:00 | 44.106 | 396 | 3451.75 | 44.6607 | 396 | 3737.49 | 44.6607 | 396 | 3737.49 | 44.106 | 396 | 3641 | 44.5555 | 396 | 3718.86 |
| 2025-06-01 19:00 | 41.5462 | 396 | 3595.07 | 42.082 | 396 | 3880.51 | 42.082 | 396 | 3880.51 | 41.5462 | 396 | 3785.24 | 41.9961 | 396 | 3865.74 |
| 2025-06-01 20:00 | 39.965 | 396 | 3688.27 | 40.4971 | 396 | 3975.27 | 40.4971 | 396 | 3975.27 | 39.965 | 396 | 3879.07 | 40.4151 | 396 | 3961.22 |
| 2025-06-01 21:00 | 38.3834 | 396 | 3746.29 | 38.8943 | 396 | 4033.1 | 38.8943 | 396 | 4033.1 | 38.3834 | 396 | 3937.55 | 38.8325 | 396 | 4020.9 |
| 2025-06-01 22:00 | 35.2464 | 396 | 3912.05 | 35.7436 | 396 | 4200.44 | 35.7436 | 396 | 4200.44 | 35.2464 | 396 | 4104.37 | 35.6964 | 396 | 4191.4 |
| 2025-06-01 23:00 | 33.9793 | 396 | 4016.64 | 34.4674 | 396 | 4307.76 | 34.4674 | 396 | 4307.76 | 33.9793 | 396 | 4209.51 | 34.4301 | 396 | 4298.3 |
| 2025-06-02 | 32.5421 | 396 | 4082.98 | 33.0207 | 396 | 4374.32 | 33.0207 | 396 | 4374.32 | 32.5421 | 396 | 4276.38 | 32.9921 | 396 | 4366.97 |
| 2025-06-02 01:00 | 33.9018 | 396 | 4019.4 | 34.3865 | 396 | 4307.38 | 34.3865 | 396 | 4307.38 | 33.9018 | 396 | 4212.47 | 34.3514 | 396 | 4301.19 |
| 2025-06-02 02:00 | 33.5777 | 396 | 4015.04 | 34.0643 | 396 | 4305.66 | 34.0643 | 396 | 4305.66 | 33.5777 | 396 | 4208.01 | 34.0277 | 396 | 4296.37 |
| 2025-06-02 03:00 | 33.4027 | 396 | 4051.97 | 33.8889 | 396 | 4340.36 | 33.8889 | 396 | 4340.36 | 33.4027 | 396 | 4245.11 | 33.853 | 396 | 4334.03 |
| 2025-06-02 04:00 | 33.8584 | 396 | 3979.17 | 34.3362 | 396 | 4264.43 | 34.3362 | 396 | 4264.43 | 33.8584 | 396 | 4171.97 | 34.3077 | 396 | 4259.97 |
| 2025-06-02 05:00 | 32.38 | 387.964 | 4123.35 | 32.5898 | 396 | 4420.48 | 32.5898 | 396 | 4420.48 | 32.115 | 396 | 4325.01 | 32.5646 | 396 | 4416.67 |
| 2025-06-02 06:00 | 34.5361 | 396 | 3992.01 | 35.029 | 396 | 4280.97 | 35.029 | 396 | 4280.97 | 34.5361 | 396 | 4184.68 | 34.9871 | 396 | 4273.13 |
| 2025-06-02 07:00 | 35.3341 | 396 | 3918.8 | 35.8332 | 396 | 4207.53 | 35.8332 | 396 | 4207.53 | 35.3341 | 396 | 4111.05 | 35.7846 | 396 | 4198.14 |
| 2025-06-02 08:00 | 37.6891 | 396 | 3818.19 | 38.1988 | 396 | 4106.22 | 38.1988 | 396 | 4106.22 | 37.6891 | 396 | 4009.76 | 38.1395 | 396 | 4094.48 |
| 2025-06-02 09:00 | 39.3446 | 396 | 3715.08 | 39.8643 | 396 | 4002.84 | 39.8643 | 396 | 4002.84 | 39.3446 | 396 | 3906.04 | 39.7944 | 396 | 3988.78 |
| 2025-06-02 10:00 | 40.5497 | 396 | 3663.95 | 41.0797 | 396 | 3949.59 | 41.0797 | 396 | 3949.59 | 40.5497 | 396 | 3854.54 | 40.9997 | 396 | 3936.13 |
| 2025-06-02 11:00 | 40.5951 | 396 | 3694.27 | 41.1277 | 396 | 3981.04 | 41.1277 | 396 | 3981.04 | 40.5951 | 396 | 3884.95 | 41.0456 | 396 | 3967.02 |
| 2025-06-02 12:00 | 41.1473 | 396 | 3612.69 | 41.6868 | 396 | 3899.05 | 41.6868 | 396 | 3899.05 | 41.1473 | 396 | 3802.96 | 41.5974 | 396 | 3883.56 |
| 2025-06-02 13:00 | 42.7653 | 396 | 3546.43 | 43.3111 | 396 | 3832.58 | 43.3111 | 396 | 3832.58 | 42.7653 | 396 | 3736.14 | 43.2157 | 396 | 3815.85 |
| 2025-06-02 14:00 | 42.0134 | 396 | 3580.66 | 42.5525 | 396 | 3866.54 | 42.5525 | 396 | 3866.54 | 42.0134 | 396 | 3770.68 | 42.4643 | 396 | 3851.34 |
| 2025-06-02 15:00 | 40.926 | 396 | 3628.99 | 41.461 | 396 | 3918.06 | 41.461 | 396 | 3918.06 | 40.926 | 396 | 3819.54 | 41.3752 | 396 | 3900.5 |

… (8,720 more rows and more columns in the original file)

… (1 more sheets in the original file: Hourly)

## AB1\_memo\_to\_Halden\_Oct2026\_outage.docx

[Open the file](output/AB1_memo_to_Halden_Oct2026_outage.docx) · Word document, 40 KB

| **To**      | Ann Walker, Halden Alkali Bench, LLC                           |
|-------------|----------------------------------------------------------------|
| **From**    | Denise Fox, Los Feliz Plant Services, Inc.                     |
| **Date**    | June 11, 2026                                                  |
| **Subject** | Alkali Bench Unit 1: what to do in the October 12 to 17 outage |

**Please approve \$92,690 for five jobs in the October outage.** They add about \$197,000 a year in contract revenue and pay for themselves in about six months. That leaves \$307,310 of your \$400,000 unspent. The figure includes a 15% contingency. A full year as the plant runs today would bring in about \$2.42 million; with this work, \$2.61 million. (The last 12 months brought \$2.45 million. One valve has since stuck open and is costing you money.)

**Please also agree that we change two settings now.** They cost nothing, and waiting until October would give up about \$24,000.

We recommend against the fan drives, the pump drives, the new oil pumps, the relay change, the tuning visit and the optimizer software. The fan drives, which you have asked about, would add nothing once the rest is done.

#### What we recommend

| **Job**                                                    | **What it fixes**                                                                                                                                                                                                                         | **Cost**     | **Added per year** | **Payback** |
|------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|--------------------|-------------|
| **Ride-through modules on 20 motor starters (N‑2)**        | Nine of last year’s 14 shutdowns began with a flicker on the utility line lasting under a fifth of a second. It made the cooling fans and oil pumps let go, and the plant was down for 6 to 11 hours each time. The modules hold them in. | \$26,450     | \$26,000           | 1.0 yr      |
| **Trim the feed pump impellers (N‑3)**                     | The pumps make far more pressure than the plant needs and a valve burns off the excess. Smaller impellers stop making it.                                                                                                                 | \$33,350     | \$28,400           | 1.2 yr      |
| **Rebuild the stuck recirculation valve (N‑4)**            | It has been 40% open since February 19, so the injection pumps move the same water twice.                                                                                                                                                 | \$13,110     | \$19,800           | 0.7 yr      |
| **Rebuild the feed control valve (N‑1)**                   | It sticks and jumps, so operators keep a wide temperature margin at the turbine. A smooth valve lets us use part of that margin.                                                                                                          | \$13,110     | \$10,100           | 1.3 yr      |
| **Automatic control of the used brine temperature (R‑04)** | We can take more heat from the brine, but only until silica starts to settle in the injection pipe. This holds it at a safe limit day and night.                                                                                          | \$6,670      | \$3,200            | 2.1 yr      |
| **Two setting changes, now (R‑03, R‑04)**                  | Run the condenser at lower pressure (1.20 to 1.00 bara) and the brine outlet cooler (78 to 74 °C).                                                                                                                                        | None         | See note           | None        |
| **Total**                                                  |                                                                                                                                                                                                                                           | **\$92,690** | **\$197,000**      | **0.5 yr**  |

**How to read “added per year”.** Each figure is what you would lose if you dropped that one job and kept the rest, which is the test you set. The figures add up to less than the total because the jobs overlap. The brine figure is only what the automatic control adds over the free setting. On the same test, the two free settings add about \$6,000 (condenser) and \$26,000 (brine).

#### Why the gains are smaller than the claims

The contract pays for at most 4,500 kW in any hour, and the utility will not let the plant send out more. On cold days the plant is already close to that. With our package it reaches the limit in about 4,800 hours a year, up from about 55 last year. From then on, saving more power in those hours earns nothing. Most of the claims in the register ignore this and price every kilowatt at \$73.50 in every hour. We priced each hour at its contract rate.

#### What we recommend you skip

| **Idea**                                 | **Cost**  | **Why not**                                                                                                                                                                                                                                   |
|------------------------------------------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Drives on the 18 cooling fans (R‑01)** | \$337,000 | The sales case assumes all fans run all year. They already switch off in cool weather. The savings left fall in hours when the plant is at the paid limit, and in hot weather the fans must run flat out. Adds nothing on top of our package. |
| **Drives on the feed pumps (R‑02)**      | \$190,000 | The impeller trim gets about 70% of the saving for \$29,000. The extra \$161,000 would take about 14 years to pay back. The drives would also shut down on the same line flickers.                                                            |
| **New oil pumps and accumulator (R‑06)** | \$84,000  | The pumps are sound. Seven of the eight oil-pressure shutdowns were line flickers, and the eighth was a plugged filter.                                                                                                                       |
| **Optimizer software (R‑08)**            | \$62,000  | It would adjust the same settings we are changing for free, then cost \$18,000 a year.                                                                                                                                                        |
| **Tuning specialist (R‑05)**             | \$9,000   | The valve is at fault, not the tuning. Two earlier tunings each lasted a week.                                                                                                                                                                |
| **Longer relay delay (R‑07)**            | \$3,200   | This relay has not caused a single shutdown. The utility must also approve any change, which can take 120 days.                                                                                                                               |

Drive costs include a required study (\$16,500) and disconnecting a capacitor bank that conflicts with them (\$2,500). Neither is in the vendor’s price.

Two register ideas go ahead with safer numbers. Condenser pressure was proposed at 0.75 bara, which is below outside air pressure at the site and would draw air into a flammable system. Brine was proposed at 60 °C. That relied on a lab figure for silicon being read as silica. Corrected, the brine is over the limit at 60 °C and could scale up the injection wells.

#### What could change these numbers

- **Value.** If every job brought in only 70% of what we expect, each would still pay back within three years. The brine control would only just make it.

- **Line flickers.** We assume nine shutdowns a year, as last year. Five would still meet your rule. We have not confirmed how the well pump drives behave in a deep dip and will check before October.

- **The valves.** The price is for rebuilding them. If one has to be replaced, that is \$27,100 more and we would come back to you first.

- **The recirculation valve.** We will try to free it now. If that works you keep the \$13,110 and gain about \$15,000 more by October 11.

- **Outage length.** The pump work needs four working days out of six, so there is little slack.

#### What we need from you

| **Decision**                                                       | **By**                                          |
|--------------------------------------------------------------------|-------------------------------------------------|
| Approve \$92,690 for the October outage, contingency included      | June 30, so Kowalski can order parts (our date) |
| Agree to the two setting changes now                               | As soon as you can                              |
| Send Sierra Crest the outage notice. The contract requires 60 days | August 13 at the latest                         |

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

The workbook that goes with this memo has the calculation for every item, hour by hour. The numbers in brackets above match it.
