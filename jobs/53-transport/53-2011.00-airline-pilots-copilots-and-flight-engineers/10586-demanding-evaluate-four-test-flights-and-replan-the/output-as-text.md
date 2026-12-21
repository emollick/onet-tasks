# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## N783SM\_Flight\_Evaluation\_Report\_T-01\_to\_T-04.docx

[Open the file](output/N783SM_Flight_Evaluation_Report_T-01_to_T-04.docx) · Word document, 131 KB

737-700 Maritime Surveillance Modification, project ST-2417. Test plan FTP-2417 Rev C. Work order FT-26-0217. 20 February 2026.

#### 1. Findings, decisions and TIA dates

**Blocks A-1, B-1 and B-2 stay open, and turning stalls are not the next flight.** Stall warning is short at one flap setting, one set of AFM speeds has to change, and parts of all three blocks must be flown again.

1.  **Flaps 5 stall warning: NOT MET, 25.207(c).** The shaker leads the stall by 4.9 kt at forward CG and 4.9 kt at aft CG. The rule needs 5.7 and 5.6 kt. A software change is needed. \[WARN-5-F\] \[WARN-5-A\]

2.  **Flaps 40 reference stall speed: up 2.1 %,** from 99.9 to 102.0 KCAS at 120,000 lb. The AFM Supplement needs new flaps 40 operating speeds. UP (136.7), 5 (115.5) and 15 (108.9) are within 1 % and stay at basic AFM speeds. \[VSR-40\]

3.  **Flaps 30 reference stall speed: OPEN.** Only 1 of 3 runs was in tolerance; two are needed. Warning at flaps 15 and 30, forward CG, is also OPEN: it was flown only on superseded software. \[VSR-30\] \[WARN-15-F\] \[WARN-30-F\]

4.  **Flaps 40 at aft CG: OPEN.** Roll after the stall reached 24.7 degrees against a limit of about 20, with 910 lb of fuel imbalance against a limit of 300 lb. No run counts. \[3-11\]

5.  **Airspeed and static calibration: OPEN, to be repeated.** The fairing below the lower static ports was reworked after T-01. As flown, flaps 40 altitude error was up to 124% of the 25.1325(e) limit. \[1-23\] \[STAT-40\]

##### Decisions needed from the Director, Flight Test

|     | **Decision**                                                                                                                                                                      | **When**                            |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| A   | Place the SMYD change order for flaps 5, asking for a margin of 6.5 kt. Keep it open to add flaps 15 or 30 if T-05 shows a need. \[ORD-4\]                                        | Today. Amendments close 27 February |
| B   | Release T-05 as forward CG stalls at flaps 30 and 15, not turning stalls at aft CG.                                                                                               | Today                               |
| C   | If T-05 is lost on 23 February, release K. Whitfield from the simulator on 24 and 25 February. The chance of meeting the amendment date rises from 72% to 92%. \[WX-9\] \[WX-10\] | Today, as a contingency             |
| D   | Approve a full repeat of A-1, before A-3 and D-1.                                                                                                                                 | Today                               |
| E   | Approve the three changes to the test plan in section 8, which include a two-part report.                                                                                         | Today                               |

##### TIA dates Flight Test can support

| **FAA flying**                                                   | **FAA start**              | **Company flying complete by** | **Chance on weather** | **Row** |
|------------------------------------------------------------------|----------------------------|--------------------------------|-----------------------|---------|
| Part 1: airspeed, RVSM, VMCA, stability, high speed (three days) | **Mon 30 March**           | Wed 11 March                   | 74%                   | TIA-3   |
|                                                                  | No later than Wed 1 April  | Fri 13 March                   | 91%                   | TIA-3   |
| Part 2: the whole stall block (two days)                         | **Mon 13 April**           | Wed 25 March                   | 85%                   | TIA-6   |
|                                                                  | No later than Thu 16 April | Mon 30 March                   | 95%                   | TIA-6   |

**No part can start in the 16 to 20 March window** (section 8). The chances allow for weather only, not for a further failed test. \[TIA-1\] \[TIA-2\]

#### 2. What was flown and what counts

| **Flight** | **Date**    | **Items**          | **CG**      | **Software** | **Fairing land** | **In tolerance**    |
|------------|-------------|--------------------|-------------|--------------|------------------|---------------------|
| T-01       | 27 January  | A-1, 23 points     | Mid, 21.8 % | 2417-003     | Before rework    | 22 of 23 \[CNT-01\] |
| T-02       | 29 January  | B-1, 15 runs       | Forward     | 2417-003     | Before rework    | 10 of 15 \[CNT-02\] |
| T-03       | 5 February  | B-2, 11 runs       | Aft         | 2417-004     | After rework     | 8 of 11 \[CNT-03\]  |
| T-04       | 11 February | B-1 repeat, 6 runs | Forward     | 2417-004     | After rework     | 6 of 6 \[CNT-04\]   |

Results were reduced from the recorded data by the method in section 7 of the plan. Speeds are calibrated airspeed unless marked KIAS. Every tag in square brackets is a row in the workbook; its sheet Report trace links each result to its cell.

Two changes to the airplane limit what the flights can show:

- **2 February:** the canoe fairing land, 0.030 in proud below the lower static ports, was dressed flush \[CFG-2\]. T-01 was flown before this. The cone and nose boom are not affected, so stall speeds from T-02 stay valid.

- **3 February:** SMYD software 2417-004 replaced 2417-003 \[CFG-3\]. It changed the angle-of-attack map used at every flap setting, so T-02 counts for stall speed but not for stall warning.

Nine records are out of tolerance. They are described here and do not count:

| **Run or point**       | **Out of tolerance**                                         | **Effect**                       |
|------------------------|--------------------------------------------------------------|----------------------------------|
| 2-03, 2-09, 2-11, 2-15 | Entry rate 1.5, 1.4, 1.5 and 1.5 kt/s; limit 1.0 \[LIM-1\]   | Flaps 30 loses a run             |
| 2-12                   | N1 53 %; limit 35 % \[LIM-2\]                                | Flaps 30 is left with one run    |
| 3-09, 3-10, 3-11       | Fuel imbalance 540, 730 and 910 lb; limit 300 lb \[LIM-3\]   | No flaps 40 run at aft CG counts |
| 1-15                   | Speed changed 5.6 kt over the record; limit 1.5 kt \[LIM-6\] | Flown again with the rest of A-1 |

#### 3. Dispositions

| **Paragraph**                                                 | **CG** | **UP**   | **5**       | **15**   | **30**   | **40**   | **Row** |
|---------------------------------------------------------------|--------|----------|-------------|----------|----------|----------|---------|
| 25.103 Reference stall speed                                  | Fwd    | **MET**  | **MET**     | **MET**  | **OPEN** | **MET**  | DISP-1  |
| 25.201 Stall demonstration                                    | Aft    | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-2  |
| 25.203(a), (b) Wings level                                    | Aft    | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-3  |
| 25.203(c) Turning                                             | Aft    | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-4  |
| 25.207(c) Warning, level idle                                 | Fwd    | **MET**  | **NOT MET** | **OPEN** | **OPEN** | **MET**  | DISP-5  |
| 25.207(c) Warning, level idle                                 | Aft    | **MET**  | **NOT MET** | **MET**  | **MET**  | **OPEN** | DISP-6  |
| 25.207(d) Warning above VSR                                   | Fwd    | **MET**  | **MET**     | **OPEN** | **OPEN** | **MET**  | DISP-7  |
| 25.207(a), (c) Warning, power on and turning                  | Aft    | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-8  |
| 25.207(f) Slow-down turns                                     | Any    | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-9  |
| 25.1323 Airspeed system                                       | Any    | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-10 |
| 25.1325(e) Static system                                      | Any    | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-11 |
| 25.149, 25.177, 25.181, 25.251, 25.253, RVSM (Part 91 App. G) | \-     | **OPEN** | **OPEN**    | **OPEN** | **OPEN** | **OPEN** | DISP-12 |

These apply to the airplane as it is today. A paragraph is OPEN where any flying it needs is missing, even if the part flown showed no shortfall. Nothing under C-1, C-2, D-1, A-2 or A-3 has been flown.

#### 4. Reference stall speeds and the AFM Supplement (25.103)

Values are at 120,000 lb and the forward CG limit of 8.0 % MAC \[LIM-23\], idle thrust.

| **Flaps** | **Runs that count** | **VSR, KCAS**   | **Basic AFM, KCAS** | **Change** | **Spread** | **AFM Supplement**       | **Row** |
|-----------|---------------------|-----------------|---------------------|------------|------------|--------------------------|---------|
| UP        | 4                   | **136.7**       | 136.4               | +0.3 %     | 0.3 kt     | Basic speeds stay        | VSR-UP  |
| 5         | 5                   | **115.5**       | 115.0               | +0.4 %     | 0.4 kt     | Basic speeds stay        | VSR-5   |
| 15        | 2                   | **108.9**       | 108.4               | +0.5 %     | 0.0 kt     | Basic speeds stay        | VSR-15  |
| 30        | 1                   | Not established | 102.8               | \-         | \-         | Basic speeds provisional | VSR-30  |
| 40        | 4                   | **102.0**       | 99.9                | +2.1 %     | 0.2 kt     | New speeds needed        | VSR-40  |

**Flaps 40.** Four runs on two flights agree. The increase is beyond the 1.0 % in section 7 of the plan \[LIM-7\], so every flaps 40 operating speed based on VSR must be re-derived, with the landing distance and climb data that depend on it. At 120,000 lb the lowest VREF (1.23 VSR) rises from 122.9 to 125.5 KCAS \[AFM-120\]. Flaps 40 stall speed is 93.1 KCAS at 100,000 lb and 106.2 KCAS at 130,000 lb \[AFM-100\] \[AFM-130\]. Until the Supplement is issued, test crews should add 3 kt to the basic flaps 40 VREF (2.6 kt, rounded up).

**Flaps 30.** The single run in tolerance reduces to 103.5 KCAS, +0.7 % above basic. Aft CG runs corrected forward give +0.9 % \[VSRX-30\]. Both are close to 1.0 %. T-05 could bring flaps 30 into the re-derivation, so its speeds should not be printed yet.

#### 5. Stall warning (25.207)

Shaker onset must lead the stall by 5 kt or 5 % of stall speed, whichever is greater. Above 100 kt the 5 % governs \[LIM-9\]. The table gives the lowest run that counts on software 2417-004, wings level, idle.

| **Flaps** | **Fwd CG margin, kt** | **Required** | **25.207(c)** | **Aft CG margin, kt** | **Required** | **25.207(c)** |
|-----------|-----------------------|--------------|---------------|-----------------------|--------------|---------------|
| UP        | 7.2                   | 6.8          | **MET**       | 7.4                   | 6.6          | **MET**       |
| 5         | 4.9                   | 5.7          | **NOT MET**   | 4.9                   | 5.6          | **NOT MET**   |
| 15        | No run                | \-           | **OPEN**      | 5.7                   | 5.2          | **MET**       |
| 30        | No run                | \-           | **OPEN**      | 5.6                   | 5.0          | **MET**       |
| 40        | 5.4                   | 5.0          | **MET**       | No run                | \-           | **OPEN**      |

**Flaps 5.** The new software cured the late shaker at UP and created the shortfall at flaps 5. Between T-02 and T-04 the forward CG margin went from 4.8 to 7.3 kt at UP, and from 6.1 to 4.9 kt at flaps 5 \[SW-UP\] \[SW-5\]. The margin above VSR, 25.207(d), is met at UP, 5 and 40.

**Change order.** Ask for 6.5 kt at flaps 5, 120,000 lb, forward CG. The rule needs 5.7 kt. More than about 6.9 kt would bring the shaker into a 30 degree banked turn at minimum V2, 25.143(h); the supplier should confirm that figure with thrust. \[ORD-2\] \[ORD-3\] \[ORD-4\]

**Flaps 15 and 30, forward CG.** The T-02 margins cannot be carried over. The software moved UP and flaps 5 in opposite directions, so its effect at 15 and 30 is not known until it is flown.

**Flaps UP.** The disposition takes the stall at the nose-down pitch, as the plan and 25.201(d)(1) do. If the FAA took it at the first maximum of lift, UP at forward CG would be 0.3 kt short. The definition should be agreed with the FAA before they fly stalls. \[WARN-UP-F\]

(picture)

Figure 1. Left: lowest run that counts, from sheet Warning and roll. Right: all T-03 runs, from sheet Stall runs.

#### 6. Stall demonstration and characteristics (25.201, 25.203)

**Level idle stalls, aft CG.** At UP, 5, 15 and 30 the stall was a clear nose-down pitch and every recovery was complete above 10,000 ft. The largest roll was 13.1 degrees, at flaps 30 \[ROLL-30\]. No shortfall was found. Two runs per setting count; the plan calls for three, so one more is added at each on T-07.

**Flaps 40, aft CG.** Left roll grew with left-heavy fuel: 17.5 degrees at 540 lb, 21.1 at 730 lb and 24.7 at 910 lb. Runs 3-10 and 3-11 went past the 20 degrees in 25.203(b) \[LIM-8\]. At forward CG with 100 lb or less on T-04 the roll was 10.1 to 11.0 degrees. This suggests that the imbalance drove the roll but does not prove it. The runs are out of tolerance, so they neither pass nor fail the airplane. If roll passes 20 degrees on T-07 with fuel in balance, flaps 40 becomes NOT MET and the dates in section 1 no longer hold.

The imbalance was 220 lb at run 3-08 and 540 lb at run 3-09, after the crossfeed was opened to even the tanks. It went on growing. The valve was checked and is normal \[CFG-4\]. The IMBAL alert is set at 1,000 lb \[LIM-16\] and cannot protect a 300 lb limit. From T-05 the crossfeed stays closed in the block and the FTE reads the tanks before each run.

**Not flown:** power-on, turning and accelerated stalls (B-3, B-4, B-5) at every setting.

#### 7. Airspeed and static systems (25.1323, 25.1325)

**As flown on T-01.** Airspeed error was within 5 kt or 3 % at every point; the largest was 4.2 kt at flaps 40. Altitude error referred to sea level was within 25.1325(e) at UP, 5, 15 and 30, and **NOT MET at flaps 40**: 45 to 58 ft against limits of 38 to 47 ft. \[1-20\] \[1-23\]

**Why it must be repeated.** The stall flights carry the same data in the trim segment before each run. At flaps 40 the airspeed error was -4.0 kt on T-02 and -2.5 kt on T-03 and T-04. Altitude error fell from -43 to -28 ft \[STAT-40\]. The change is largest at flaps 30 and 40 and matches the fairing rework. The cone drogue was also replaced on 28 January, but T-01 and T-02 agree, so it is not the cause. The new values look likely to meet the rule at flaps 40. They are not calibration points and do not show compliance.

A-3 and D-1 need A-1 released for the airplane as it will be flown (plan 8.1), so both wait for the repeat. The T-01 file carries no fuel quantities; the repeat should record them.

#### 8. Remaining program and TIA dates

| **Flight** | **Planned** | **CG** | **Items**                                                        | **PIC**   | **Depends on**                         |
|------------|-------------|--------|------------------------------------------------------------------|-----------|----------------------------------------|
| T-05       | Mon 23 Feb  | Fwd    | B-1 flaps 30 and 15                                              | Whitfield | Release of this report                 |
| T-06       | Tue 24 Feb  | Fwd    | A-1 repeat, A-2                                                  | Moore     | No earlier flight                      |
| T-07       | Mon 2 Mar   | Aft    | B-2 flaps 40; one more B-2 run at UP, 15, 30; C-1                | Whitfield | Ballast change 27 February             |
| T-08       | Wed 4 Mar   | Aft    | A-3                                                              | Moore     | T-06 released                          |
| T-09       | Thu 5 Mar   | Aft    | B-4 all settings; B-3 at UP, 5, 15, 30                           | Whitfield | T-07 released                          |
| T-10       | Tue 10 Mar  | Aft    | D-1                                                              | Moore     | T-06 released                          |
| T-11       | Wed 11 Mar  | Aft    | C-2; B-3 flaps 40; B-5 at UP, 5, 15, 30                          | Whitfield | T-09 released                          |
| T-12       | Tue 17 Mar  | Aft    | New software: B-2 and B-R flaps 5. B-5 flaps 40. 25.207(f) check | Whitfield | Software loaded 9 March; T-11 released |
| T-13       | Mon 23 Mar  | Fwd    | New software: B-1 flaps 5. One more run at UP and 40             | Whitfield | T-12 released; ballast change 20 March |

**Weather.** On the dispatcher's record for the same weeks of 2023 to 2025, 47% of days were good for stalls and 66% for the other items \[WX-3\]. The plan should lose about 8 working days and holds 11 in reserve to 25 March \[WX-7\] \[WX-8\]. Run against the actual weather of each of those three years, both TIA dates hold \[REP-2023\] \[REP-2024\] \[REP-2025\].

**Why not 16 March.** For Part 1, the last company flight would have to be on 27 February. That leaves 5 working days for 6 days of work in perfect weather \[T16-1\] \[T16-2\] \[T16-6\]. For the stall block, the report would be due by 5 March; corrected software arrives on 6 March and is loaded on 9 March \[T16-8\] \[T16-9\] \[T16-11\].

**Fallback.** If Part 1 is not complete by 13 March, fly both parts together from 13 April; the chance that all company flying supports that is 85% \[SIM-7\]. A stall block complete by 16 March would support FAA stalls on 2 and 3 April, but the chance is only 18% \[SIM-3\]. A second software revision would move the stall block to the window that opens on 27 April.

##### Changes to the test plan

No tolerance is relaxed and no planned point is dropped. Three changes are recommended:

- **Add a 25.207(f) check on T-12,** 0.5 h. The rule asks for enough warning in slow-down turns of at least 1.5 g and 2 kt/s \[LIM-11\]. The plan cites 25.207 but has no item for this paragraph, and B-5 does not cover it.

- **Move the end points of A-1** to 1.23 VSR and to VMO or VFE. T-01 stopped at 335 KIAS at UP (VMO 340), 166 at flaps 30 (VFE 175) and 151 at flaps 40 (VFE 162). 25.1323(c) runs to VMO and VFE \[LIM-12\] \[LIM-15\]. \[1-08\] \[1-19\] \[1-23\]

- **Issue the company report in two parts,** to match a two-part TIA. The plan assumes one report.

#### 9. Crew observations compared with the data

Crews called every run SAT. Their remarks are recorded here as observations and were not used in the results. The handling comments stand: conventional stalls, good nose-down break, prompt recovery with normal aileron.

| **Flight** | **Crew wrote**                                                                   | **Data show**                                                                   | **Row** |
|------------|----------------------------------------------------------------------------------|---------------------------------------------------------------------------------|---------|
| T-01       | Altimeter reads low of cone, 45 to 85 ft at flaps 30 and 40.                     | Agrees as read at 12,000 ft. At sea level flaps 40 is up to 124% of the limit.  | OBS-2   |
| T-02       | Stall speeds look like book or a touch lower, no speed penalty.                  | Flaps 40 is 2.1 % above book. The airspeed indicator read 4.0 kt low at trim.   | OBS-3   |
| T-02       | Run 2-12: second go at flaps 30, quick turnaround. About 1 kt/s.                 | N1 53 %, not idle. Does not count.                                              | OBS-4   |
| T-03       | IMBAL alert stayed out all flight.                                               | Alert is set at 1,000 lb. Imbalance reached 910 lb against a 300 lb test limit. | OBS-6   |
| T-03       | Run 3-11: left wing drop about 20. Never out of hand. Normal aileron every time. | Roll 24.7 deg left.                                                             | OBS-8   |
| T-03, T-04 | Shaker at 5 kt or better at every setting.                                       | Flaps 5 is 4.9 kt CAS. 5 % applies above 100 kt, so 5.7 kt is needed.           | OBS-9   |

#### 10. Open items

| **Open item**                                                                              | **Closed by**                                         |
|--------------------------------------------------------------------------------------------|-------------------------------------------------------|
| Flaps 5 stall warning, both CGs (NOT MET)                                                  | New software; T-12 and T-13                           |
| Flaps 30 reference stall speed; warning at flaps 15 and 30, forward CG                     | T-05                                                  |
| Flaps 40 warning and characteristics, aft CG                                               | T-07                                                  |
| Airspeed and static calibration of the airplane as it now is; ground run                   | T-06                                                  |
| Power-on, turning and accelerated stalls; warning in those conditions                      | T-09, T-11, T-12                                      |
| Warning in slow-down turns, 25.207(f)                                                      | T-12, if decision E is approved                       |
| VMCA, stability, high speed, RVSM                                                          | T-07, T-08, T-10, T-11                                |
| Flaps 1. Used for takeoff but not a test setting. The new software changed its shaker too. | ODA unit to agree how it is shown                     |
| Stall warning in icing, 25.207(e) and (h). Not in the plan.                                | ODA unit to confirm whether it applies to this change |

Approved for issue to the ODA unit:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Maxine Walker, Director, Flight Test

#### Annex A. Every calibration point, T-01

From sheet Calibration points; the point number is the row. Flown before the fairing rework of 2 February, so no point counts for the airplane as it is today. Errors are ship minus cone. Shaded cells are over the limit or out of tolerance.

| **Point** | **Flaps** | **KIAS** | **KCAS** | **Airspeed error, kt** | **Limit, kt** | **Altitude error at sea level, ft** | **Limit, ft** | **Share of limit** | **Speed change, kt** |
|-----------|-----------|----------|----------|------------------------|---------------|-------------------------------------|---------------|--------------------|----------------------|
| 1-01      | UP        | 171.7    | 172.8    | -1.1                   | 5.2           | -17                                 | 52            | 33%                | 0.6                  |
| 1-02      | UP        | 188.5    | 189.5    | -1.1                   | 5.7           | -18                                 | 57            | 32%                | 0.6                  |
| 1-03      | UP        | 208.5    | 209.5    | -1.0                   | 6.3           | -20                                 | 63            | 32%                | 0.6                  |
| 1-04      | UP        | 231.9    | 232.9    | -1.0                   | 7.0           | -21                                 | 70            | 31%                | 0.6                  |
| 1-05      | UP        | 258.9    | 259.9    | -1.0                   | 7.8           | -24                                 | 78            | 30%                | 0.6                  |
| 1-06      | UP        | 289.1    | 290.1    | -0.9                   | 8.7           | -27                                 | 87            | 31%                | 0.6                  |
| 1-07      | UP        | 318.9    | 319.8    | -1.0                   | 9.6           | -30                                 | 96            | 31%                | 0.5                  |
| 1-08      | UP        | 335.1    | 336.0    | -0.9                   | 10.1          | -32                                 | 101           | 32%                | 0.7                  |
| 1-09      | 5         | 142.7    | 144.3    | -1.6                   | 5.0           | -20                                 | 43            | 47%                | 0.7                  |
| 1-10      | 5         | 163.6    | 164.7    | -1.1                   | 5.0           | -17                                 | 49            | 35%                | 0.6                  |
| 1-11      | 5         | 189.2    | 189.9    | -0.8                   | 5.7           | -13                                 | 57            | 23%                | 0.6                  |
| 1-12      | 5         | 225.1    | 225.4    | -0.3                   | 6.8           | -6                                  | 68            | 9%                 | 0.7                  |
| 1-13      | 15        | 133.5    | 135.0    | -1.5                   | 5.0           | -18                                 | 41            | 45%                | 0.6                  |
| 1-14      | 15        | 149.3    | 150.5    | -1.2                   | 5.0           | -17                                 | 45            | 38%                | 0.6                  |
| 1-15      | 15        | 167.6    | 168.6    | -1.0                   | 5.1           | -16                                 | 51            | 31%                | 5.6                  |
| 1-16      | 15        | 193.1    | 193.8    | -0.7                   | 5.8           | -13                                 | 58            | 23%                | 0.6                  |
| 1-17      | 30        | 126.9    | 129.5    | -2.6                   | 5.0           | -30                                 | 39            | 78%                | 0.7                  |
| 1-18      | 30        | 142.6    | 145.3    | -2.6                   | 5.0           | -34                                 | 44            | 79%                | 0.6                  |
| 1-19      | 30        | 166.0    | 168.7    | -2.7                   | 5.1           | -41                                 | 51            | 82%                | 0.6                  |
| 1-20      | 40        | 121.0    | 125.1    | -4.1                   | 5.0           | -45                                 | 38            | 120%               | 0.6                  |
| 1-21      | 40        | 131.1    | 135.1    | -4.1                   | 5.0           | -49                                 | 41            | 121%               | 0.6                  |
| 1-22      | 40        | 140.2    | 144.3    | -4.1                   | 5.0           | -53                                 | 43            | 122%               | 0.5                  |
| 1-23      | 40        | 151.3    | 155.4    | -4.2                   | 5.0           | -58                                 | 47            | 124%               | 0.6                  |

#### Annex B. Every stall run

From sheet Stall runs; the run number is the row. VSR is at 120,000 lb and the forward CG limit. VSR from aft CG runs is for comparison only. Margin is shaker to stall, 25.207(c). Shaded cells are out of tolerance.

| **Run** | **Flaps** | **CG** | **Software** | **VSR, KCAS** | **Entry rate, kt/s** | **Highest N1, %** | **Fuel imbal., lb** | **Margin, kt** | **Required, kt** | **Roll, deg** | **Counts for** |
|---------|-----------|--------|--------------|---------------|----------------------|-------------------|---------------------|----------------|------------------|---------------|----------------|
| 2-01    | UP        | Fwd    | 2417-003     | 136.7         | 0.79                 | 32                | 20                  | 4.8            | 6.8              | -5.1          | VSR            |
| 2-02    | UP        | Fwd    | 2417-003     | 136.6         | 0.70                 | 32                | 40                  | 4.9            | 6.8              | -4.2          | VSR            |
| 2-03    | UP        | Fwd    | 2417-003     | 136.2         | 1.50                 | 32                | 40                  | 4.1            | 6.7              | -6.9          | **None**       |
| 2-04    | 5         | Fwd    | 2417-003     | 115.5         | 0.79                 | 32                | 60                  | 6.1            | 5.7              | -6.1          | VSR            |
| 2-05    | 5         | Fwd    | 2417-003     | 115.3         | 0.88                 | 32                | 60                  | 6.0            | 5.7              | -7.2          | VSR            |
| 2-06    | 5         | Fwd    | 2417-003     | 115.5         | 0.64                 | 32                | 80                  | 6.1            | 5.7              | -6.0          | VSR            |
| 2-07    | 15        | Fwd    | 2417-003     | 108.9         | 0.76                 | 32                | 80                  | 6.0            | 5.3              | -7.1          | VSR            |
| 2-08    | 15        | Fwd    | 2417-003     | 109.0         | 0.85                 | 32                | 100                 | 5.8            | 5.3              | -7.1          | VSR            |
| 2-09    | 15        | Fwd    | 2417-003     | 108.6         | 1.38                 | 32                | 110                 | 5.2            | 5.3              | -9.1          | **None**       |
| 2-10    | 30        | Fwd    | 2417-003     | 103.5         | 0.81                 | 32                | 110                 | 5.7            | 5.1              | -9.1          | VSR            |
| 2-11    | 30        | Fwd    | 2417-003     | 103.4         | 1.47                 | 32                | 130                 | 5.0            | 5.0              | -11.0         | **None**       |
| 2-12    | 30        | Fwd    | 2417-003     | 101.8         | 0.77                 | 53                | 140                 | 6.2            | 5.0              | -10.0         | **None**       |
| 2-13    | 40        | Fwd    | 2417-003     | 102.0         | 0.71                 | 32                | 150                 | 5.6            | 5.0              | -9.1          | VSR            |
| 2-14    | 40        | Fwd    | 2417-003     | 102.1         | 0.85                 | 32                | 150                 | 5.6            | 5.0              | -11.0         | VSR            |
| 2-15    | 40        | Fwd    | 2417-003     | 101.5         | 1.55                 | 32                | 170                 | 4.9            | 5.0              | -11.9         | **None**       |
| 3-01    | UP        | Aft    | 2417-004     | 136.9         | 0.79                 | 32                | 30                  | 7.4            | 6.6              | -6.0          | warning, roll  |
| 3-02    | UP        | Aft    | 2417-004     | 136.8         | 0.75                 | 32                | 50                  | 7.5            | 6.6              | -5.1          | warning, roll  |
| 3-03    | 5         | Aft    | 2417-004     | 115.3         | 0.83                 | 32                | 80                  | 4.9            | 5.6              | -8.0          | warning, roll  |
| 3-04    | 5         | Aft    | 2417-004     | 115.6         | 0.70                 | 32                | 100                 | 5.0            | 5.6              | -9.0          | warning, roll  |
| 3-05    | 15        | Aft    | 2417-004     | 108.7         | 0.85                 | 32                | 130                 | 5.7            | 5.2              | -8.0          | warning, roll  |
| 3-06    | 15        | Aft    | 2417-004     | 109.0         | 0.71                 | 32                | 160                 | 5.8            | 5.2              | -10.0         | warning, roll  |
| 3-07    | 30        | Aft    | 2417-004     | 103.8         | 0.75                 | 32                | 190                 | 5.7            | 5.0              | -11.9         | warning, roll  |
| 3-08    | 30        | Aft    | 2417-004     | 103.7         | 0.82                 | 32                | 220                 | 5.6            | 5.0              | -13.1         | warning, roll  |
| 3-09    | 40        | Aft    | 2417-004     | 101.9         | 0.81                 | 32                | 540                 | 5.7            | 5.0              | -17.5         | **None**       |
| 3-10    | 40        | Aft    | 2417-004     | 101.9         | 0.69                 | 32                | 730                 | 5.6            | 5.0              | -21.1         | **None**       |
| 3-11    | 40        | Aft    | 2417-004     | 101.9         | 0.89                 | 32                | 910                 | 5.4            | 5.0              | -24.7         | **None**       |
| 4-01    | UP        | Fwd    | 2417-004     | 136.9         | 0.79                 | 32                | 30                  | 7.2            | 6.8              | -5.1          | VSR, warning   |
| 4-02    | UP        | Fwd    | 2417-004     | 136.8         | 0.77                 | 32                | 40                  | 7.3            | 6.8              | -6.0          | VSR, warning   |
| 4-03    | 5         | Fwd    | 2417-004     | 115.4         | 0.80                 | 32                | 60                  | 4.9            | 5.7              | -6.9          | VSR, warning   |
| 4-04    | 5         | Fwd    | 2417-004     | 115.7         | 0.89                 | 32                | 70                  | 4.9            | 5.7              | -7.0          | VSR, warning   |
| 4-05    | 40        | Fwd    | 2417-004     | 101.9         | 0.74                 | 32                | 80                  | 5.5            | 5.0              | -10.1         | VSR, warning   |
| 4-06    | 40        | Fwd    | 2417-004     | 102.0         | 0.83                 | 32                | 100                 | 5.4            | 5.0              | -11.0         | VSR, warning   |

## N783SM\_Flight\_Evaluation\_Workbook.xlsx

[Open the file](output/N783SM_Flight_Evaluation_Workbook.xlsx) · Excel workbook, 107 KB

**Sheet: Read me**

| N783SM flight evaluation workbook, flights T-01 to T-04 and remaining program |   |
|---|---|
| Project ST-2417. Test plan FTP-2417 Rev C. Work order FT-26-0217. Supports the flight evaluation report dated 20 February 2026. |   |
| Sheet | What it holds |
| Report trace | Every result quoted in the report, linked to its cell. |
| Stall runs | 32 stall runs, one row each: whether it counts, reduced values, tolerance checks, data read from the files. |
| Calibration points | 23 airspeed and static points, one row each. |
| VSR summary | Reference stall speed by flap setting and the effect on the AFM Supplement. |
| AFM speeds | Basic AFM values and the new flaps 40 values by weight. |
| Warning and roll | Stall warning margins, effect of the software change, roll, change order values. |
| Static system check | Ship static error before and after the fairing land was dressed. |
| Dispositions | MET, NOT MET or OPEN by paragraph, flap setting and CG. |
| Flight schedule | T-05 to T-13: date, items, CG, crew, dependencies. |
| Calendar | Every working day from 23 February to 30 March, with the weather reserve. |
| Weather allowance | How weather was allowed for, simulation results and replay of three past years. |
| TIA dates | FAA windows tested against the report rule. |
| T-05 predictions | Speeds printed on the T-05 flight cards. |
| Limits and sources | Rule and plan limits used, configuration facts. |
| Crew observations | Crew remarks beside the measured result. |
| How the data were reduced |   |
| Source: the DAS files as supplied, 8 Hz for stalls and 1 Hz for calibration. No result was taken from the crew cards. |   |
| CAS from boom total less cone static pressure (qc), with compressibility. CL from nzw, weight and q. All traces smoothed over 9 samples, about 1.1 s. |   |
| VCLMAX is CAS at the maximum of smoothed CL before the break. VSR = VCLMAX / square root of nzw. Corrected to 120,000 lb and to 8.0 % MAC by the plan method. |   |
| Stall identified at the start of the nose-down pitch. No run held 2 s on the aft stop, so the pitch break came first on every run. Aft stop time is at 11.5 deg or more of 12.0. |   |
| Shaker speed is CAS at the first sample with SHKR = 1. Margins are within the run, CAS, with no weight correction. |   |
| Entry rate is the average from 1.1 VCLMAX to VCLMAX. Altitude checks use ship altitude. Cone altitude gives the same result. |   |
| Static error is ship pressure altitude less cone pressure altitude, referred to sea level by the standard atmosphere density ratio. |   |
| Colors |   |
| Blue text | Read from a source file, or a planning input |
| Black text | Calculated or text |

**Sheet: Report trace**

| Where each number in the report comes from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Value is a live link. The square-bracket tag in the report is the row name in the sheet shown. |   |   |   |   |   |   |   |
| No. | Report section | What the number is | Value in the report | Live value | Sheet | Cell | Row tag in report |
| 1 | 1. Summary | Lowest warning margin, flaps 5, forward CG | 4.9 | 4.8588 | Warning and roll | E6 | WARN-5-F |
| 2 | 1. Summary | Lowest warning margin, flaps 5, aft CG | 4.9 | 4.9479 | Warning and roll | E11 | WARN-5-A |
| 3 | 1. Summary | Required margin, flaps 5, forward CG | 5.7 | 5.7108 | Warning and roll | G6 | WARN-5-F |
| 4 | 1. Summary | Required margin, flaps 5, aft CG | 5.6 | 5.5617 | Warning and roll | G11 | WARN-5-A |
| 5 | 1. Summary | Change from basic AFM, percent, flaps 40 | 2.1 | 2.0989 | VSR summary | I9 | VSR-40 |
| 6 | 1. Summary | Basic AFM VSR, flaps 40 | 99.9 | 99.9 | VSR summary | G9 | VSR-40 |
| 7 | 1. Summary | VSR at 120,000 lb, flaps 40 | 102.0 | 101.997 | VSR summary | F9 | VSR-40 |
| 8 | 1. Summary | VSR at 120,000 lb, flaps UP | 136.7 | 136.744 | VSR summary | F5 | VSR-UP |
| 9 | 1. Summary | VSR at 120,000 lb, flaps 5 | 115.5 | 115.497 | VSR summary | F6 | VSR-5 |
| 10 | 1. Summary | VSR at 120,000 lb, flaps 15 | 108.9 | 108.946 | VSR summary | F7 | VSR-15 |
| 11 | 1. Summary | Runs that count for VSR, flaps 30 | 1 | 1 | VSR summary | D8 | VSR-30 |
| 12 | 1. Summary | Runs flown at forward CG, flaps 30 | 3 | 3 | VSR summary | C8 | VSR-30 |
| 13 | 1. Summary | Roll, run 3-11 | 24.7 | -24.7 | Stall runs | U30 | 3-11 |
| 14 | 1. Summary | Fuel imbalance, run 3-11 | 910 | 910 | Stall runs | AT30 | 3-11 |
| 15 | 1. Summary | Share of 25.1325(e) limit used, point 1-23 | 124% | 1.2439 | Calibration points | P27 | 1-23 |
| 16 | 1. Summary | Margin to order | 6.5 | 6.5 | Warning and roll | E41 | ORD-4 |
| 17 | 1. Summary | Chance T-05 flies by 26 February, two dates | 72% | 0.7178 | Weather allowance | D13 | WX-9 |
| 18 | 1. Summary | Same with four dates | 92% | 0.9203 | Weather allowance | D14 | WX-10 |
| 19 | 1. Summary | FAA window opens, Part 1 | Mon 30 March | 2026-03-30 | TIA dates | C7 | TIA-3 |
| 20 | 1. Summary | Last Part 1 flight for opening day | Wed 11 March | 2026-03-11 | TIA dates | I7 | TIA-3 |
| 21 | 1. Summary | Part 1 complete by 11 March | 74% | 0.7377 | Weather allowance | C19 | SIM-1 |
| 22 | 1. Summary | Last FAA start, Part 1 | Wed 1 April | 2026-04-01 | TIA dates | G7 | TIA-3 |
| 23 | 1. Summary | Last Part 1 flight for last start | Fri 13 March | 2026-03-13 | TIA dates | K7 | TIA-3 |
| 24 | 1. Summary | Part 1 complete by 13 March | 91% | 0.9104 | Weather allowance | C20 | SIM-2 |
| 25 | 1. Summary | FAA window opens, Part 2 | Mon 13 April | 2026-04-13 | TIA dates | C10 | TIA-6 |
| 26 | 1. Summary | Last stall flight for opening day | Wed 25 March | 2026-03-25 | TIA dates | I10 | TIA-6 |
| 27 | 1. Summary | Stall block complete by 25 March | 85% | 0.8538 | Weather allowance | C22 | SIM-4 |
| 28 | 1. Summary | Last FAA start, Part 2 | Thu 16 April | 2026-04-16 | TIA dates | G10 | TIA-6 |
| 29 | 1. Summary | Last stall flight for last start | Mon 30 March | 2026-03-30 | TIA dates | K10 | TIA-6 |
| 30 | 1. Summary | Stall block complete by 30 March | 95% | 0.9528 | Weather allowance | C23 | SIM-5 |
| 31 | 2. Basis | Entry rate, run 2-03 | 1.5 | 1.502 | Stall runs | W7 | 2-03 |
| 32 | 2. Basis | Entry rate, run 2-09 | 1.4 | 1.3801 | Stall runs | W13 | 2-09 |
| 33 | 2. Basis | Entry rate, run 2-11 | 1.5 | 1.4703 | Stall runs | W15 | 2-11 |
| 34 | 2. Basis | Entry rate, run 2-15 | 1.5 | 1.5497 | Stall runs | W19 | 2-15 |
| 35 | 2. Basis | Highest N1, run 2-12 | 53 | 53.1 | Stall runs | AQ16 | 2-12 |
| 36 | 2. Basis | Fuel imbalance, run 3-09 | 540 | 540 | Stall runs | AT28 | 3-09 |
| 37 | 2. Basis | Fuel imbalance, run 3-10 | 730 | 730 | Stall runs | AT29 | 3-10 |
| 38 | 2. Basis | Fuel imbalance, run 3-11 | 910 | 910 | Stall runs | AT30 | 3-11 |
| 39 | 2. Basis | Speed change over record, point 1-15 | 5.6 | 5.6 | Calibration points | R19 | 1-15 |
| 40 | 4. Reference stall speeds | Runs that count for VSR, flaps UP | 4 | 4 | VSR summary | D5 | VSR-UP |
| 41 | 4. Reference stall speeds | VSR at 120,000 lb, flaps UP | 136.7 | 136.744 | VSR summary | F5 | VSR-UP |
| 42 | 4. Reference stall speeds | Basic AFM VSR, flaps UP | 136.4 | 136.4 | VSR summary | G5 | VSR-UP |
| 43 | 4. Reference stall speeds | Change from basic AFM, percent, flaps UP | +0.3 | 0.2522 | VSR summary | I5 | VSR-UP |
| 44 | 4. Reference stall speeds | Spread between runs, flaps UP | 0.3 | 0.2629 | VSR summary | E5 | VSR-UP |
| 45 | 4. Reference stall speeds | Runs that count for VSR, flaps 5 | 5 | 5 | VSR summary | D6 | VSR-5 |
| 46 | 4. Reference stall speeds | VSR at 120,000 lb, flaps 5 | 115.5 | 115.497 | VSR summary | F6 | VSR-5 |
| 47 | 4. Reference stall speeds | Basic AFM VSR, flaps 5 | 115.0 | 115 | VSR summary | G6 | VSR-5 |
| 48 | 4. Reference stall speeds | Change from basic AFM, percent, flaps 5 | +0.4 | 0.4324 | VSR summary | I6 | VSR-5 |
| 49 | 4. Reference stall speeds | Spread between runs, flaps 5 | 0.4 | 0.372 | VSR summary | E6 | VSR-5 |
| 50 | 4. Reference stall speeds | Runs that count for VSR, flaps 15 | 2 | 2 | VSR summary | D7 | VSR-15 |
| 51 | 4. Reference stall speeds | VSR at 120,000 lb, flaps 15 | 108.9 | 108.946 | VSR summary | F7 | VSR-15 |
| 52 | 4. Reference stall speeds | Basic AFM VSR, flaps 15 | 108.4 | 108.4 | VSR summary | G7 | VSR-15 |
| 53 | 4. Reference stall speeds | Change from basic AFM, percent, flaps 15 | +0.5 | 0.5041 | VSR summary | I7 | VSR-15 |
| 54 | 4. Reference stall speeds | Spread between runs, flaps 15 | 0.0 | 0.0135 | VSR summary | E7 | VSR-15 |
| 55 | 4. Reference stall speeds | Runs that count for VSR, flaps 30 | 1 | 1 | VSR summary | D8 | VSR-30 |
| 56 | 4. Reference stall speeds | Basic AFM VSR, flaps 30 | 102.8 | 102.8 | VSR summary | G8 | VSR-30 |
| 57 | 4. Reference stall speeds | Runs that count for VSR, flaps 40 | 4 | 4 | VSR summary | D9 | VSR-40 |

… (73 more rows in the original file)

**Sheet: Stall runs**

| Stall runs, T-02 to T-04: one row per run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = read from the 8 Hz DAS files or the run log. Black = calculated in this sheet by the method in plan section 7. Speeds are KCAS unless marked KIAS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run |   |   |   |   |   |   | Disposition of the run |   |   |   |   | Reduced results |   |   |   |
| Run | Flight | Date | Plan item | Flap | CG case | SMYD OPS | Does the run count? | Counts for VSR (25.103) | Counts for stall warning (25.207) | Counts for characteristics, aft CG (25.201, 25.203) | Why | VSR at 120,000 lb, fwd CG limit | Change from basic AFM % | Warning margin to stall, 25.207(c) (kt) | Required, 5 kt or 5 % (kt) |
| 2-01 | T-02 | 2026-01-29 | B-1 | UP | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 136.669 | 0.1976 | 4.7538 | 6.774 |
| 2-02 | T-02 | 2026-01-29 | B-1 | UP | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 136.637 | 0.1735 | 4.8791 | 6.7693 |
| 2-03 | T-02 | 2026-01-29 | B-1 | UP | Forward | 2417-003 | No | No | No | No | Entry rate over 1.0 kt/s. | 136.18 | -0.1615 | 4.1177 | 6.7214 |
| 2-04 | T-02 | 2026-01-29 | B-1 | 5 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 115.51 | 0.4438 | 6.0849 | 5.7006 |
| 2-05 | T-02 | 2026-01-29 | B-1 | 5 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 115.313 | 0.2724 | 5.9531 | 5.6868 |
| 2-06 | T-02 | 2026-01-29 | B-1 | 5 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 115.541 | 0.4703 | 6.118 | 5.6828 |
| 2-07 | T-02 | 2026-01-29 | B-1 | 15 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 108.94 | 0.4978 | 5.975 | 5.3333 |
| 2-08 | T-02 | 2026-01-29 | B-1 | 15 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 108.953 | 0.5103 | 5.806 | 5.3227 |
| 2-09 | T-02 | 2026-01-29 | B-1 | 15 | Forward | 2417-003 | No | No | No | No | Entry rate over 1.0 kt/s. | 108.62 | 0.203 | 5.2009 | 5.2991 |
| 2-10 | T-02 | 2026-01-29 | B-1 | 30 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 103.514 | 0.6948 | 5.6783 | 5.0506 |
| 2-11 | T-02 | 2026-01-29 | B-1 | 30 | Forward | 2417-003 | No | No | No | No | Entry rate over 1.0 kt/s. | 103.365 | 0.5492 | 5.0321 | 5.0251 |
| 2-12 | T-02 | 2026-01-29 | B-1 | 30 | Forward | 2417-003 | No | No | No | No | Both N1 about 53 % against a 35 % limit. Residual thrust lowers the apparent stall speed. | 101.763 | -1.0089 | 6.2016 | 5 |
| 2-13 | T-02 | 2026-01-29 | B-1 | 40 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 101.997 | 2.0993 | 5.6189 | 5 |
| 2-14 | T-02 | 2026-01-29 | B-1 | 40 | Forward | 2417-003 | Yes | Yes | No | No | In tolerance. Counts for VSR only: warning was flown on superseded software 2417-003. | 102.117 | 2.2196 | 5.6038 | 5 |
| 2-15 | T-02 | 2026-01-29 | B-1 | 40 | Forward | 2417-003 | No | No | No | No | Entry rate over 1.0 kt/s. | 101.461 | 1.5624 | 4.9408 | 5 |
| 3-01 | T-03 | 2026-02-05 | B-2 | UP | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 136.851 | 0.3309 | 7.4144 | 6.5931 |
| 3-02 | T-03 | 2026-02-05 | B-2 | UP | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 136.823 | 0.3104 | 7.5323 | 6.5891 |
| 3-03 | T-03 | 2026-02-05 | B-2 | 5 | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 115.322 | 0.2799 | 4.9479 | 5.5617 |
| 3-04 | T-03 | 2026-02-05 | B-2 | 5 | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 115.599 | 0.5211 | 4.9694 | 5.554 |
| 3-05 | T-03 | 2026-02-05 | B-2 | 15 | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 108.729 | 0.3031 | 5.7472 | 5.2123 |
| 3-06 | T-03 | 2026-02-05 | B-2 | 15 | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 108.959 | 0.516 | 5.785 | 5.2086 |
| 3-07 | T-03 | 2026-02-05 | B-2 | 30 | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 103.765 | 0.9386 | 5.703 | 5 |
| 3-08 | T-03 | 2026-02-05 | B-2 | 30 | Aft | 2417-004 | Yes | No | Yes | Yes | In tolerance. Counts for warning and wings-level idle characteristics. Not a forward CG run, so not for VSR. | 103.652 | 0.8286 | 5.5671 | 5 |
| 3-09 | T-03 | 2026-02-05 | B-2 | 40 | Aft | 2417-004 | No | No | No | No | Fuel imbalance 540 lb, left heavy. Limit 300 lb. | 101.899 | 2.001 | 5.6594 | 5 |
| 3-10 | T-03 | 2026-02-05 | B-2 | 40 | Aft | 2417-004 | No | No | No | No | Fuel imbalance 730 lb, left heavy. Limit 300 lb. Roll passed 20 deg. | 101.923 | 2.0249 | 5.6047 | 5 |
| 3-11 | T-03 | 2026-02-05 | B-2 | 40 | Aft | 2417-004 | No | No | No | No | Fuel imbalance 910 lb, left heavy. Limit 300 lb. Roll passed 20 deg. | 101.917 | 2.0188 | 5.4428 | 5 |
| 4-01 | T-04 | 2026-02-11 | B-1 | UP | Forward | 2417-004 | Yes | Yes | Yes | No | In tolerance. Counts for VSR and for warning on the current software. | 136.9 | 0.3663 | 7.2199 | 6.7755 |
| 4-02 | T-04 | 2026-02-11 | B-1 | UP | Forward | 2417-004 | Yes | Yes | Yes | No | In tolerance. Counts for VSR and for warning on the current software. | 136.77 | 0.2715 | 7.3285 | 6.7704 |
| 4-03 | T-04 | 2026-02-11 | B-1 | 5 | Forward | 2417-004 | Yes | Yes | Yes | No | In tolerance. Counts for VSR and for warning on the current software. | 115.437 | 0.3798 | 4.9481 | 5.7108 |
| 4-04 | T-04 | 2026-02-11 | B-1 | 5 | Forward | 2417-004 | Yes | Yes | Yes | No | In tolerance. Counts for VSR and for warning on the current software. | 115.685 | 0.5958 | 4.8588 | 5.7022 |
| 4-05 | T-04 | 2026-02-11 | B-1 | 40 | Forward | 2417-004 | Yes | Yes | Yes | No | In tolerance. Counts for VSR and for warning on the current software. | 101.901 | 2.0026 | 5.5301 | 5.0141 |
| 4-06 | T-04 | 2026-02-11 | B-1 | 40 | Forward | 2417-004 | Yes | Yes | Yes | No | In tolerance. Counts for VSR and for warning on the current software. | 101.972 | 2.074 | 5.3606 | 5.0048 |

… (more columns in the original file)

**Sheet: Calibration points**

| Airspeed and static calibration points, T-01: one row per point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flown 27 January, before the canoe fairing land was dressed flush on 2 February (CL-068). Blue = mean over the record in the 1 Hz file. Altitude error is referred to sea level as 25.1325(e) requires. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Flap | Gear | UTC start | In tolerance (speed 1.5 kt, altitude 100 ft, CG) | Counts for the current airplane? | Why | KIAS | KCAS (boom and cone) | Airspeed error, IAS minus CAS (kt) | 25.1323(c) limit, 5 kt or 3 % (kt) | Within 25.1323(c) | Altitude error at test altitude, ship minus cone (ft) | Altitude error at sea level (ft) | 25.1325(e) limit, 30 ft per 100 kt (ft) | Share of limit used |
| 1-01 | UP | UP | 17:44:00 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 171.72 | 172.84 | -1.1198 | 5.1852 | Yes | -25.0461 | -17.3411 | 51.8519 | 0.3344 |
| 1-02 | UP | UP | 17:47:44 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 188.49 | 189.548 | -1.0575 | 5.6864 | Yes | -26.5735 | -18.4169 | 56.8643 | 0.3239 |
| 1-03 | UP | UP | 17:51:38 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 208.46 | 209.481 | -1.0214 | 6.2844 | Yes | -28.5874 | -19.7983 | 62.8444 | 0.315 |
| 1-04 | UP | UP | 17:55:23 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 231.93 | 232.902 | -0.9722 | 6.9871 | Yes | -30.7565 | -21.3248 | 69.8707 | 0.3052 |
| 1-05 | UP | UP | 17:59:00 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 258.94 | 259.89 | -0.9504 | 7.7967 | Yes | -34.2312 | -23.6848 | 77.9671 | 0.3038 |
| 1-06 | UP | UP | 18:02:59 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 289.13 | 290.074 | -0.9441 | 8.7022 | Yes | -38.6409 | -26.815 | 87.0222 | 0.3081 |
| 1-07 | UP | UP | 18:06:34 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 318.86 | 319.812 | -0.9516 | 9.5943 | Yes | -43.2718 | -30.0097 | 95.9435 | 0.3128 |
| 1-08 | UP | UP | 18:10:31 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 335.08 | 336.029 | -0.9485 | 10.0809 | Yes | -46.0398 | -31.8962 | 100.809 | 0.3164 |
| 1-09 | 5 | UP | 18:17:32 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 142.73 | 144.281 | -1.5509 | 5 | Yes | -29.1406 | -20.1855 | 43.2843 | 0.4663 |
| 1-10 | 5 | UP | 18:21:36 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 163.6 | 164.745 | -1.1452 | 5 | Yes | -24.8764 | -17.2698 | 49.4235 | 0.3494 |
| 1-11 | 5 | UP | 18:25:12 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 189.19 | 189.946 | -0.7559 | 5.6984 | Yes | -18.8991 | -13.1206 | 56.9838 | 0.2303 |
| 1-12 | 5 | UP | 18:29:09 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 225.1 | 225.392 | -0.2918 | 6.7618 | Yes | -8.6956 | -6.037 | 67.6176 | 0.0893 |
| 1-13 | 15 | DN | 18:35:50 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 133.52 | 135.015 | -1.4951 | 5 | Yes | -26.4209 | -18.2919 | 40.5045 | 0.4516 |
| 1-14 | 15 | DN | 18:39:29 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 149.3 | 150.532 | -1.2318 | 5 | Yes | -24.6767 | -17.089 | 45.1595 | 0.3784 |
| 1-15 | 15 | DN | 18:43:26 | No | No | Speed change over the record beyond 1.5 kt. Also superseded by CL-068. | 167.63 | 168.642 | -1.0117 | 5.0593 | Yes | -22.4601 | -15.5458 | 50.5925 | 0.3073 |
| 1-16 | 15 | DN | 18:47:03 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 193.11 | 193.839 | -0.7286 | 5.8152 | Yes | -19.1551 | -13.2547 | 58.1516 | 0.2279 |
| 1-17 | 30 | DN | 18:54:05 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 126.86 | 129.499 | -2.6394 | 5 | Yes | -43.9813 | -30.4934 | 38.8498 | 0.7849 |
| 1-18 | 30 | DN | 18:57:55 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 142.61 | 145.25 | -2.6404 | 5 | Yes | -49.6699 | -34.4448 | 43.5751 | 0.7905 |
| 1-19 | 30 | DN | 19:01:35 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 166.04 | 168.739 | -2.6986 | 5.0622 | Yes | -59.6146 | -41.3266 | 50.6216 | 0.8164 |
| 1-20 | 40 | DN | 19:08:25 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 121 | 125.061 | -4.0609 | 5 | Yes | -65.2518 | -45.167 | 37.5183 | 1.2039 |
| 1-21 | 40 | DN | 19:12:01 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 131.06 | 135.146 | -4.086 | 5 | Yes | -70.7161 | -49.0468 | 40.5438 | 1.2097 |
| 1-22 | 40 | DN | 19:15:54 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 140.22 | 144.343 | -4.1225 | 5 | Yes | -76.5945 | -53.0158 | 43.3027 | 1.2243 |
| 1-23 | 40 | DN | 19:19:42 | Yes | No | In tolerance, but the fairing land below the lower static ports changed after the flight (CL-068). | 151.26 | 155.439 | -4.1786 | 5 | Yes | -83.749 | -58.0049 | 46.6316 | 1.2439 |
| The T-01 file has no fuel quantity channel, so the 500 lb imbalance tolerance cannot be checked from the data. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coverage: 25.1323(c) runs from 1.23 VSR to VMO (340 KIAS) with flaps UP and to VFE with landing flaps (162 KIAS at flaps 40, 175 at flaps 30). T-01 stopped at 335, 151 and 166 KIAS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: VSR summary**

| Reference stall speed at 120,000 lb, forward CG limit (8.0 % MAC) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Runs that count for VSR only. Plan section 5 needs at least two runs in tolerance per flap setting. |   |   |   |   |   |   |   |   |   |   |   |
| Row | Flap | Runs flown at fwd CG | Runs that count | Highest less lowest (kt) | VSR, mean of runs that count (KCAS) | Basic AFM (KCAS) | Change (kt) | Change (%) | Over 1.0 %? | Disposition, 25.103 | Effect on the AFM Supplement |
| VSR-UP | UP | 5 | 4 | 0.2629 | 136.744 | 136.4 | 0.344 | 0.2522 | No | MET | None. Basic AFM speeds stay. |
| VSR-5 | 5 | 5 | 5 | 0.372 | 115.497 | 115 | 0.4973 | 0.4324 | No | MET | None. Basic AFM speeds stay. |
| VSR-15 | 15 | 3 | 2 | 0.0135 | 108.946 | 108.4 | 0.5464 | 0.5041 | No | MET | None. Basic AFM speeds stay. |
| VSR-30 | 30 | 3 | 1 | 0 | 103.514 | 102.8 | 0.7142 | 0.6948 | Open | OPEN | Not established. Basic AFM speeds stay provisional until T-05 is released. The value shown is one run only and is not a reference stall speed. |
| VSR-40 | 40 | 5 | 4 | 0.2167 | 101.997 | 99.9 | 2.0968 | 2.0989 | Yes | MET | Re-derive every flaps 40 operating speed that is based on VSR. See sheet AFM speeds. |
| Cross-check: aft CG runs on T-03, corrected to the forward limit by the plan method (not used for VSR) |   |   |   |   |   |   |   |   |   |   |   |
| Row | Flap | In tolerance |   |   | Mean (KCAS) | Forward CG result | Difference (kt) | Change from AFM (%) |   |   |   |
| VSRX-UP | UP | 2 |   |   | 136.837 | 136.744 | 0.0933 | 0.3206 |   |   |   |
| VSRX-5 | 5 | 2 |   |   | 115.461 | 115.497 | -0.0367 | 0.4005 |   |   |   |
| VSRX-15 | 15 | 2 |   |   | 108.844 | 108.946 | -0.1024 | 0.4096 |   |   |   |
| VSRX-30 | 30 | 2 |   |   | 103.708 | 103.514 | 0.1941 | 0.8836 |   |   |   |
| Records in tolerance, by flight |   |   |   |   |   |   |   |   |   |   |   |
| Row | Flight | Flown | In tolerance | Out of tolerance |   |   |   |   |   |   |   |
| CNT-01 | T-01 | 23 | 22 | 1 |   |   |   |   |   |   |   |
| CNT-02 | T-02 | 15 | 10 | 5 |   |   |   |   |   |   |   |
| CNT-03 | T-03 | 11 | 8 | 3 |   |   |   |   |   |   |   |
| CNT-04 | T-04 | 6 | 6 | 0 |   |   |   |   |   |   |   |

**Sheet: AFM speeds**

| Reference stall speeds: basic AFM and AFM Supplement effect |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Basic values from file 2417-R-011. Test values from sheet VSR summary. KCAS. |   |   |   |   |   |   |   |   |   |   |   |
| Row | Gross weight (lb) | Flaps UP | Flaps 5 | Flaps 15 | Flaps 30 | Flaps 40 basic | Flaps 40 modified airplane | Change (kt) | VREF 40 basic, 1.23 VSR | VREF 40 modified, 1.23 VSR | Change (kt) |
| AFM-100 | 100000 | 124.5 | 105 | 99 | 93.8 | 91.2 | 93.1099 | 1.9099 | 112.176 | 114.525 | 2.3492 |
| AFM-105 | 105000 | 127.6 | 107.6 | 101.4 | 96.2 | 93.4 | 95.4092 | 2.0092 | 114.882 | 117.353 | 2.4714 |
| AFM-110 | 110000 | 130.6 | 110.1 | 103.8 | 98.4 | 95.6 | 97.6545 | 2.0545 | 117.588 | 120.115 | 2.527 |
| AFM-115 | 115000 | 133.5 | 112.6 | 106.1 | 100.6 | 97.8 | 99.8492 | 2.0492 | 120.294 | 122.815 | 2.5206 |
| AFM-120 | 120000 | 136.4 | 115 | 108.4 | 102.8 | 99.9 | 101.997 | 2.0968 | 122.877 | 125.456 | 2.579 |
| AFM-125 | 125000 | 139.2 | 117.4 | 110.6 | 104.9 | 102 | 104.1 | 2.1 | 125.46 | 128.043 | 2.583 |
| AFM-130 | 130000 | 142 | 119.7 | 112.8 | 107 | 104 | 106.162 | 2.1616 | 127.92 | 130.579 | 2.6588 |
| Flaps 40 is the only setting over the 1.0 % limit in plan section 7, so its operating speeds are re-derived. UP, 5 and 15 stay at basic AFM values. Flaps 30 is open (one run in tolerance); basic values stay provisional. |   |   |   |   |   |   |   |   |   |   |   |
| The flaps 40 figures scale the measured 120,000 lb value by the square root of weight. 1.23 VSR is the 14 CFR 25.125 minimum for VREF. Field lengths and climb data that depend on VREF 40 also need to be re-derived. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Warning and roll**

| Stall warning on current software (OPS 2417-004) and wings-level roll |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Runs that count for stall warning only. Margins are CAS, within each run, shaker on to the nose-down pitch that identifies the stall. Lowest run governs. |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Flap | CG | Runs that count | Lowest margin, 25.207(c) (kt) | Mean margin (kt) | Highest requirement (kt) | Lowest excess (kt) | Disposition, 25.207(c), wings level idle | Lowest margin to VSR, 25.207(d) (kt) | Lowest excess (kt) | Disposition, 25.207(d) | Lowest excess if margin is taken to VCLMAX (kt) |
| WARN-UP-F | UP | Forward | 2 | 7.2199 | 7.2742 | 6.7755 | 0.4444 | MET | 5.8431 | 1.7365 | MET | -0.2516 |
| WARN-5-F | 5 | Forward | 2 | 4.8588 | 4.9035 | 5.7108 | -0.8434 | NOT MET | 3.8538 | 0.4023 | MET | -1.2678 |
| WARN-15-F | 15 | Forward | 0 | - | - | - | - | OPEN | - | - | OPEN | - |
| WARN-30-F | 30 | Forward | 0 | - | - | - | - | OPEN | - | - | OPEN | - |
| WARN-40-F | 40 | Forward | 2 | 5.3606 | 5.4453 | 5.0141 | 0.3558 | MET | 4.419 | 1.3879 | MET | 0.0115 |
| WARN-UP-A | UP | Aft | 2 | 7.4144 | 7.4734 | 6.5931 | 0.8213 | MET | - | - | fwd CG only | 0.2075 |
| WARN-5-A | 5 | Aft | 2 | 4.9479 | 4.9587 | 5.5617 | -0.6138 | NOT MET | - | - | fwd CG only | -0.8654 |
| WARN-15-A | 15 | Aft | 2 | 5.7472 | 5.7661 | 5.2123 | 0.5349 | MET | - | - | fwd CG only | -0.0057 |
| WARN-30-A | 30 | Aft | 2 | 5.5671 | 5.6351 | 5 | 0.5671 | MET | - | - | fwd CG only | 0.115 |
| WARN-40-A | 40 | Aft | 0 | - | - | - | - | OPEN | - | - | fwd CG only | - |
| Last column: if the first maximum of CL were read as the stall instead of the nose-down pitch, flaps UP at forward CG would fall just short. The plan and 25.201(d)(1) use the nose-down pitch. |   |   |   |   |   |   |   |   |   |   |   |   |
| Effect of OPS 2417-004 on the forward CG margin (runs in tolerance) |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Flap |   | Runs on 2417-003 | Mean margin, 2417-003 (kt) | Mean margin, 2417-004 (kt) | Change (kt) |   |   |   |   |   |   |
| SW-UP | UP |   | 2 | 4.8165 | 7.2742 | 2.4577 |   |   |   |   |   |   |
| SW-5 | 5 |   | 3 | 6.052 | 4.9035 | -1.1485 |   |   |   |   |   |   |
| SW-15 | 15 |   | 2 | 5.8905 | not flown | not known |   |   |   |   |   |   |
| SW-30 | 30 |   | 1 | 5.6783 | not flown | not known |   |   |   |   |   |   |
| SW-40 | 40 |   | 2 | 5.6113 | 5.4453 | -0.166 |   |   |   |   |   |   |
| Wings-level roll between stall and recovery, 25.203(b) limit approximately 20 deg. Aft CG. Idle thrust. |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Flap | Runs flown | Runs that count | Largest roll, all runs (deg) | Largest roll, runs that count (deg) | Largest fuel imbalance, all runs (lb) | Largest imbalance, runs that count (lb) |   |   |   |   |   |
| ROLL-UP | UP | 2 | 2 | 6 | 6 | 50 | 50 |   |   |   |   |   |
| ROLL-5 | 5 | 2 | 2 | 9 | 9 | 100 | 100 |   |   |   |   |   |
| ROLL-15 | 15 | 2 | 2 | 10 | 10 | 160 | 160 |   |   |   |   |   |
| ROLL-30 | 30 | 2 | 2 | 13.1 | 13.1 | 220 | 220 |   |   |   |   |   |
| ROLL-40 | 40 | 3 | 0 | 24.7 | none | 910 | none |   |   |   |   |   |
| All rolls were to the left. The left tank was the heavier on every run. |   |   |   |   |   |   |   |   |   |   |   |   |
| Change order values for flaps 5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Item |   |   | Value | Basis |   |   |   |   |   |   |   |
| ORD-1 | Speed at stall identification, 120,000 lb, fwd CG (KCAS) |   |   | 114.594 | VSR-5 times mean ratio of stall identification speed to VSR, runs 4-03 and 4-04 |   |   |   |   |   |   |   |
| ORD-2 | Lowest margin allowed by 25.207(c) (kt) |   |   | 5.7297 | 5 % |   |   |   |   |   |   |   |
| ORD-3 | Highest margin before shaker meets V2 minimum at 30 deg bank (kt) |   |   | 6.8611 | 25.143(h) check at V2 = 1.13 VSR. Supplier to confirm with thrust effect |   |   |   |   |   |   |   |
| ORD-4 | Margin to order (kt) |   |   | 6.5 | Judgment: between the two limits, clear of run-to-run scatter |   |   |   |   |   |   |   |
| ORD-5 | Margin to order (% of stall speed) |   |   | 5.6722 |   |   |   |   |   |   |   |   |

**Sheet: Static system check**

| Ship static error during the hands-off trim segment of each stall run, before and after CL-068 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method as the calibration points. Not calibration points and not used for compliance. T-02 was flown before the fairing land was dressed flush, T-03 and T-04 after. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Flap | Fairing land | KIAS | KCAS | Airspeed error (kt) | Altitude error at sea level (ft) | 25.1325(e) limit (ft) | qc (hPa) | Cone static (hPa) | Ship altitude (ft) | Row | Flap | Airspeed error before (kt) | Airspeed error after (kt) | Change (kt) |
| 2-01 | UP | Before | 169.39 | 170.459 | -1.0694 | -16.5512 | 51.1378 | 47.8876 | 575.034 | 14834.6 | STAT-UP | UP | -1.0766 | -0.9897 | 0.0869 |
| 2-02 | UP | Before | 169.18 | 170.262 | -1.082 | -16.5129 | 51.0786 | 47.7749 | 571.869 | 14971.6 | STAT-5 | 5 | -1.4656 | -1.4276 | 0.038 |
| 2-03 | UP | Before | 167.82 | 168.899 | -1.0785 | -16.4215 | 50.6695 | 47.0004 | 572.168 | 14958.8 | STAT-15 | 15 | -1.4171 | -1.2078 | 0.2093 |
| 2-04 | 5 | Before | 141.56 | 143.03 | -1.4696 | -18.9258 | 42.9089 | 33.551 | 571.638 | 14977.8 | STAT-30 | 30 | -2.5648 | -1.8624 | 0.7023 |
| 2-05 | 5 | Before | 141.23 | 142.687 | -1.4566 | -18.6016 | 42.806 | 33.3884 | 572.976 | 14920.3 | STAT-40 | 40 | -3.9511 | -2.5406 | 1.4105 |
| 2-06 | 5 | Before | 141.21 | 142.68 | -1.4705 | -18.4693 | 42.8041 | 33.3855 | 575.033 | 14831.6 |   |   |   |   |   |
| 2-07 | 15 | Before | 132.91 | 134.319 | -1.4087 | -17.1363 | 40.2956 | 29.548 | 572.79 | 14930.7 |   |   |   |   |   |
| 2-08 | 15 | Before | 132.51 | 133.937 | -1.427 | -17.1027 | 40.1811 | 29.3786 | 572.93 | 14924.7 |   |   |   |   |   |
| 2-09 | 15 | Before | 131.72 | 133.136 | -1.4155 | -17.1713 | 39.9407 | 29.0245 | 570.419 | 15033.5 |   |   |   |   |   |
| 2-10 | 30 | Before | 124.55 | 127.123 | -2.5731 | -29.0841 | 38.1369 | 26.4386 | 572.837 | 14909.7 |   |   |   |   |   |
| 2-11 | 30 | Before | 123.69 | 126.265 | -2.5749 | -28.9765 | 37.8795 | 26.0796 | 570.096 | 15028.7 |   |   |   |   |   |
| 2-12 | 30 | Before | 121.98 | 124.526 | -2.5462 | -28.3985 | 37.3579 | 25.36 | 575.335 | 14802.9 |   |   |   |   |   |
| 2-13 | 40 | Before | 120.44 | 124.403 | -3.963 | -43.636 | 37.3209 | 25.3094 | 572.953 | 14881.6 |   |   |   |   |   |
| 2-14 | 40 | Before | 120.01 | 123.963 | -3.9532 | -43.3393 | 37.189 | 25.1292 | 576.307 | 14737.4 |   |   |   |   |   |
| 2-15 | 40 | Before | 119.09 | 123.027 | -3.937 | -42.9058 | 36.9081 | 24.7478 | 570.327 | 14996.5 |   |   |   |   |   |
| 3-01 | UP | After | 165.04 | 166.031 | -0.9908 | -15.142 | 49.8092 | 45.3931 | 574.639 | 14853.9 |   |   |   |   |   |
| 3-02 | UP | After | 164.78 | 165.779 | -0.9993 | -15.0705 | 49.7338 | 45.2535 | 575.937 | 14798 |   |   |   |   |   |
| 3-03 | 5 | After | 138.03 | 139.504 | -1.4735 | -18.5095 | 41.8511 | 31.899 | 574.548 | 14852.5 |   |   |   |   |   |
| 3-04 | 5 | After | 137.98 | 139.435 | -1.4545 | -18.275 | 41.8304 | 31.8671 | 573.809 | 14884.8 |   |   |   |   |   |
| 3-05 | 15 | After | 130.03 | 131.249 | -1.2186 | -14.3048 | 39.3746 | 28.1996 | 572.123 | 14964.1 |   |   |   |   |   |
| 3-06 | 15 | After | 129.96 | 131.157 | -1.1969 | -14.4345 | 39.3471 | 28.1598 | 570.533 | 15032.9 |   |   |   |   |   |
| 3-07 | 30 | After | 122.7 | 124.57 | -1.8696 | -20.7252 | 37.3709 | 25.3778 | 569.937 | 15048.8 |   |   |   |   |   |
| 3-08 | 30 | After | 122.38 | 124.235 | -1.8553 | -20.639 | 37.2706 | 25.2406 | 570.096 | 15042 |   |   |   |   |   |
| 3-09 | 40 | After | 119.16 | 121.708 | -2.5484 | -27.6851 | 36.5125 | 24.2157 | 571.155 | 14984.8 |   |   |   |   |   |
| 3-10 | 40 | After | 119.06 | 121.594 | -2.5345 | -27.4978 | 36.4784 | 24.17 | 570.579 | 15010.1 |   |   |   |   |   |
| 3-11 | 40 | After | 118.68 | 121.222 | -2.5418 | -27.3298 | 36.3665 | 24.0208 | 576.19 | 14767.7 |   |   |   |   |   |
| 4-01 | UP | After | 169.51 | 170.505 | -0.9951 | -15.3195 | 51.1515 | 47.9137 | 574.917 | 14841.6 |   |   |   |   |   |
| 4-02 | UP | After | 169.27 | 170.244 | -0.9738 | -15.1985 | 51.0731 | 47.7645 | 570.832 | 15018.7 |   |   |   |   |   |
| 4-03 | 5 | After | 141.9 | 143.292 | -1.3917 | -17.8821 | 42.9875 | 33.6755 | 574.617 | 14850.5 |   |   |   |   |   |
| 4-04 | 5 | After | 141.59 | 142.981 | -1.3908 | -17.9119 | 42.8942 | 33.5278 | 572.422 | 14945.4 |   |   |   |   |   |
| 4-05 | 40 | After | 123.75 | 126.295 | -2.5452 | -28.6269 | 37.8885 | 26.0922 | 570.671 | 15004.3 |   |   |   |   |   |
| 4-06 | 40 | After | 123.43 | 125.963 | -2.533 | -28.4325 | 37.7889 | 25.9539 | 569.889 | 15038.6 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Dispositions**

| Disposition of each paragraph by flap setting and CG |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| MET, NOT MET or OPEN, current airplane (fairing land flush, OPS 2417-004). Only runs that count are used. |   |   |   |   |   |   |   |   |   |
| Row | Paragraph | Condition | CG | UP | 5 | 15 | 30 | 40 | What is missing or wrong |
| DISP-1 | 25.103 | Reference stall speed | Forward | MET | MET | MET | OPEN | MET | Flaps 30: one run in tolerance, two needed. T-05. |
| DISP-2 | 25.201 | Stall demonstration | Aft | OPEN | OPEN | OPEN | OPEN | OPEN | Level idle part complete at UP, 5, 15, 30. Flaps 40 level idle to repeat (T-07). Level power-on, turning and accelerated stalls not flown. |
| DISP-3 | 25.203(a), (b) | Characteristics, wings level | Aft | OPEN | OPEN | OPEN | OPEN | OPEN | Level idle roll within 20 deg at UP, 5, 15, 30. Flaps 40 reached 24.7 deg with fuel out of tolerance. Power-on not flown. |
| DISP-4 | 25.203(c) | Characteristics, turning | Aft | OPEN | OPEN | OPEN | OPEN | OPEN | Not flown. |
| DISP-5 | 25.207(c) | Warning, wings level idle | Forward | MET | NOT MET | OPEN | OPEN | MET | Flaps 5 short. Flaps 15 and 30 not flown on current software. T-05. |
| DISP-6 | 25.207(c) | Warning, wings level idle | Aft | MET | NOT MET | MET | MET | OPEN | Flaps 5 short. Flaps 40 fuel imbalance out of tolerance. |
| DISP-7 | 25.207(d) | Warning margin to VSR | Forward | MET | MET | OPEN | OPEN | MET | Flaps 15 and 30 not flown on current software. T-05. |
| DISP-8 | 25.207(a), (c) | Warning, power-on and turning | Aft | OPEN | OPEN | OPEN | OPEN | OPEN | Not flown. B-3, B-4, B-R. |
| DISP-9 | 25.207(f) | Warning in 1.5 g slow-down turns | Any | OPEN | OPEN | OPEN | OPEN | OPEN | No item in the plan. Added to T-12. |
| DISP-10 | 25.1323(b), (c) | Airspeed system error | Any | OPEN | OPEN | OPEN | OPEN | OPEN | T-01 within limits as tested, but airplane changed on 2 Feb. Repeat A-1. Ground run A-2 not flown. |
| DISP-11 | 25.1325(e) | Static system error | Any | OPEN | OPEN | OPEN | OPEN | OPEN | T-01 as tested: flaps 40 NOT MET, others within limits. Airplane changed on 2 Feb. Repeat A-1. |
| DISP-12 | 25.149, 25.177, 25.181, 25.251, 25.253, Part 91 App. G | C-1, C-2, D-1, A-3 | - | OPEN | OPEN | OPEN | OPEN | OPEN | Not flown. |
| Flaps 1 is used in service for takeoff but is not a test setting in the plan. OPS 2417-004 changed its shaker as well. It is carried as an open item. |   |   |   |   |   |   |   |   |   |

**Sheet: Flight schedule**

| Flight-by-flight schedule, Monday 23 February to completion of company testing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Planned dates include weather reserve (sheet Calendar). If a reserve day is not used, the next flight moves up. Earliest dates assume no day is lost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight | Planned date | Earliest date, no day lost | 80 % of weather cases flown by | Items | Plan hours (max 2.7) | CG / ballast | Weather type | PIC | SIC | FTE | Depends on | Not before | Planned date OK? | Crew, loading and test notes |
| T-05 | 2026-02-23 | 2026-02-23 | 2026-03-18 | B-1 at flaps 30 and 15, three runs each, OPS 2417-004. Up to two spare runs. | 1 | Forward | VMC, stall block | Whitfield | Ray | Bishop | Airplane released from 1A check. Report signed 20 Feb. | 2026-02-23 | Yes | Second date Thu 26 Feb. Whitfield is in the simulator 24 and 25 Feb. Data must be released by Fri 27 Feb to amend the SMYD order. If not flown by 26 Feb, fly these runs on T-13. |
| T-06 | 2026-02-24 | 2026-02-24 | 2026-02-25 | A-1 repeated in full, 23 points. A-2, two ground runs on a dry runway first. | 2.6 | Forward (any) | Above or between layers | Moore | Ray | Bishop | Fairing land as dressed on 2 Feb (CL-068). No earlier flight. | 2026-02-23 | Yes | Uses a day when Whitfield is away. Cool the brakes after A-2. If the runway is wet, A-2 moves to T-10 (2.1 h with D-1). |
| T-07 | 2026-03-02 | 2026-02-26 | 2026-03-04 | B-2 flaps 40, three runs. One more B-2 run at UP, 15 and 30. C-1. | 2.6 | Aft | VMC, stall block | Whitfield | Moore | Bishop | Ballast day. B-2 released at flaps 15 (T-03). | 2026-02-26 | Yes | Flaps 40 first, imbalance 300 lb or less before every run, crossfeed closed. Stop flaps 40 if roll passes 20 deg. C-1 last, at low weight. Check fuel against the hours. |
| T-08 | 2026-03-04 | 2026-02-27 | 2026-03-04 | A-3 RVSM survey, FL290 to FL410, two weights. | 2.4 | Aft (any) | Above or between layers | Moore | Ray | Bishop | T-06 released | 2026-02-26 | Yes | Needs A-1 released for the airplane as dressed. |
| T-09 | 2026-03-05 | 2026-03-02 | 2026-03-10 | B-4 all five settings, then B-3 at UP, 5, 15 and 30. | 2.6 | Aft | VMC, stall block | Whitfield | Moore | Bishop | T-07 released (B-2 at flaps 40) | 2026-03-04 | Yes | Ray on a line check on 5 March. Flaps 5 is flown for characteristics with the warning finding open (plan 8.1). |
| T-10 | 2026-03-10 | 2026-03-03 | 2026-03-11 | D-1 expansion to VDF/MDF, upset recoveries, buffet survey. | 1.7 | Aft (any) | Above or between layers | Moore | Ray | Bishop | T-06 released | 2026-02-26 | Yes |   |
| T-11 | 2026-03-11 | 2026-03-04 | 2026-03-16 | C-2. Then B-3 flaps 40 and B-5 at UP, 5, 15 and 30. | 2.7 | Aft | VMC, stall block | Whitfield | Moore | Bishop | T-09 released (B-3 at UP, 5, 15, 30) | 2026-03-09 | Yes | C-2 (1.3 h) flies on its own on any earlier day that is good for C-2 but not for stalls. Last Part 1 item. |
| T-12 | 2026-03-17 | 2026-03-10 | 2026-03-19 | B-2 flaps 5, three runs, and B-R flaps 5, on the new software. B-5 flaps 40. 25.207(f) check, all five settings (proposed). | 1.55 | Aft | VMC, stall block | Whitfield | Ray | Bishop | New SMYD software loaded 9 March. T-11 released (B-3 at flaps 40). | 2026-03-13 | Yes | 0.5 h allowed for the 25.207(f) check. If flaps 15 or 30 is added to the order, add 0.8 h each and expect one more flight. |
| T-13 | 2026-03-23 | 2026-03-12 | 2026-03-25 | B-1 flaps 5, three runs, on the new software. One more B-1 run at UP and 40. | 0.83 | Forward | VMC, stall block | Whitfield | Ray | Bishop | New SMYD software loaded. Ballast day after the last aft CG flight. | 2026-03-19 | Yes | Company testing complete. Brings every setting to three warning runs at each CG. Takes the T-05 runs (1.0 h) if they were lost. |
| Fixed days |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fri 20 Feb | SMYD change order placed for flaps 5, after signature. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fri 27 Feb | Ballast changed forward to aft. Close of day: last moment to amend the order. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fri 6 Mar | SMYD software delivered, ten working days after the order. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mon 9 Mar | SMYD software loaded, ground test, conformity. Airplane down. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fri 20 Mar | Ballast changed aft to forward. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rules used | Release is at close of the working day after a flight; a dependent flight goes no earlier than the second working day after (plan 8.1). One flight a working day, 2.7 h on condition, one day per ballast change (8.2). B-5 needs B-3 released at the setting; B-4 goes ahead of B-3. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumed | Ballast change and SMYD loading are not done on the same day. Hours are the plan section 4 values; one extra run is taken as a third of a setting (0.17 h). Added runs at UP, 15, 30 and 40 bring the count to the three per setting in section 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part 1 | A-1, A-2, A-3, C-1, C-2, D-1. Closes with T-11 on 11 March. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part 2 | All of Block B. Closes with T-13 on 23 March, reserve to 25 March. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calendar**

| Day-by-day plan, 23 February to 30 March 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every working day is given to a flight, a down day or a weather reserve. |   |   |   |   |   |   |   |   |
| Date | Use | Type | Airplane | What happens | If the 0900 weather call is NO-GO | Away | Sunrise | Sunset |
| 2026-02-23 | T-05 | Flight | Forward | B-1 flaps 30 and 15 | If it is good for Block A, fly T-06 instead and hold T-05 for 26 Feb |   | 07:08 | 17:39 |
| 2026-02-24 | T-06 | Flight | Forward | A-1 repeat, A-2 | Fly T-06 on 25 Feb | Whitfield (Simulator, recurrent) | 07:06 | 17:41 |
| 2026-02-25 | Reserve | Reserve | Forward | Second date for T-06 |   | Whitfield (Simulator, recurrent) | 07:04 | 17:43 |
| 2026-02-26 | Reserve | Reserve | Forward | Second date for T-05, last that can feed the order amendment | Move the T-05 runs to T-13 |   | 07:02 | 17:44 |
| 2026-02-27 | Ballast | Down | To aft | Forward to aft. SMYD order closes to amendment at close of day | No effect |   | 07:00 | 17:46 |
| 2026-03-02 | T-07 | Flight | Aft | B-2 flaps 40, added B-2 runs, C-1 | Use 3 March |   | 06:54 | 17:51 |
| 2026-03-03 | Reserve | Reserve | Aft | Weather reserve |   |   | 06:52 | 17:52 |
| 2026-03-04 | T-08 | Flight | Aft | A-3 RVSM survey | Use 6 March |   | 06:50 | 17:54 |
| 2026-03-05 | T-09 | Flight | Aft | B-4 all, B-3 at UP, 5, 15, 30 | Use 6 March | Ray (Line check, Seattle) | 06:48 | 17:55 |
| 2026-03-06 | Reserve | Reserve | Aft | Weather reserve. SMYD software delivered |   |   | 06:46 | 17:57 |
| 2026-03-09 | SMYD load | Down | Aft | New software loaded, ground test, conformity | No effect |   | 07:40 | 19:02 |
| 2026-03-10 | T-10 | Flight | Aft | D-1 high speed | Use 12 March |   | 07:38 | 19:03 |
| 2026-03-11 | T-11 | Flight | Aft | C-2, B-3 flaps 40, B-5 | If it is good for C-2 only, fly C-2 alone |   | 07:36 | 19:05 |
| 2026-03-12 | Reserve | Reserve | Aft | Weather reserve |   |   | 07:34 | 19:06 |
| 2026-03-13 | Reserve | Reserve | Aft | Weather reserve. Last day for a Part 1 item |   |   | 07:32 | 19:08 |
| 2026-03-16 | Reserve | Reserve | Aft | Weather reserve. Part 1 report issued |   |   | 07:26 | 19:12 |
| 2026-03-17 | T-12 | Flight | Aft | Flaps 5 on new software, B-5 flaps 40, 25.207(f) | Use 18 or 19 March |   | 07:23 | 19:14 |
| 2026-03-18 | Reserve | Reserve | Aft | Weather reserve |   |   | 07:21 | 19:16 |
| 2026-03-19 | Reserve | Reserve | Aft | Weather reserve |   | Moore (Leave) | 07:19 | 19:17 |
| 2026-03-20 | Ballast | Down | To forward | Aft to forward | No effect | Moore (Leave) | 07:17 | 19:19 |
| 2026-03-23 | T-13 | Flight | Forward | B-1 flaps 5 on new software. Company testing complete | Use 24 or 25 March |   | 07:11 | 19:23 |
| 2026-03-24 | Reserve | Reserve | Forward | Weather reserve |   |   | 07:08 | 19:25 |
| 2026-03-25 | Reserve | Reserve | Forward | Weather reserve. Last day that supports FAA stalls on Mon 13 April |   |   | 07:06 | 19:26 |
| 2026-03-26 | - | Report | Forward | Beyond plan. Stall report issued by 26 March if T-13 flew 23 March |   |   | 07:04 | 19:28 |
| 2026-03-27 | - | Margin | Forward | Beyond plan |   |   | 07:02 | 19:29 |
| 2026-03-30 | - | Margin | Forward | Last day for a stall flight that supports FAA stalls on Thu 16 April |   |   | 06:55 | 19:34 |

**Sheet: Weather allowance**

| How weather was allowed for |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Dispatcher 0900 decisions, 96 working days, 15 February to 31 March, 2023 to 2025. |   |   |   |   |   |   |   |   |
| Row | Measure | Blocks A and D, item C-2 | Block B, item C-1 | Note |   |   |   |   |
| WX-1 | Working days on record | 96 | 96 |   |   |   |   |   |
| WX-2 | GO days | 63 | 45 |   |   |   |   |   |
| WX-3 | Share of days GO | 0.6562 | 0.4688 |   |   |   |   |   |
| WX-4 | Working days needed per flight | 1.5238 | 2.1333 | Average days from ready to flown |   |   |   |   |
| WX-5 | Flights still to fly | 3 | 6 |   |   |   |   |   |
| WX-6 | Expected days lost | 1.5714 | 6.8 | Sum is on the next row |   |   |   |   |
| WX-7 | Expected days lost, all flights | 8.3714 |   |   |   |   |   |   |
| WX-8 | Reserve days in the plan to 25 March | 11 |   | More than the expected loss, because losses bunch |   |   |   |   |
| WX-9 | Chance T-05 flies by 26 Feb, two dates |   | 0.7178 | Whitfield available 23 and 26 Feb only |   |   |   |   |
| WX-10 | Same, if Whitfield is released from the simulator |   | 0.9203 | Four dates, 23 to 26 Feb |   |   |   |   |
| Simulation: 20,000 trials. Each working day draws one day at random from the 96 on record. The flights, dependencies, crew absences, ballast days and the 9 March down day are those in the schedule. |   |   |   |   |   |   |   |   |
| On each day the first flight that is ready and suits the weather is flown; ballast is changed on the first day it can be. Weather losses only: no allowance for unserviceability, a failed test or air traffic delay. Values below are simulation results (seed 2417). |   |   |   |   |   |   |   |   |
| Row | Result | Chance |   | Note | 2026 date | 2023 weather | 2024 weather | 2025 weather |
| SIM-1 | Part 1 complete by Wed 11 March | 0.7377 |   | Supports FAA flying from Mon 30 March | 2026-02-23 | weather | T-06 | weather |
| SIM-2 | Part 1 complete by Fri 13 March | 0.9104 |   | Supports FAA flying from Wed 1 April, the last day a three-day part fits the window | 2026-02-24 | weather | no flight ready | T-06 |
| SIM-3 | Stall block complete by Mon 16 March | 0.1782 |   | Would support FAA stalls on Thu 2 and Fri 3 April | 2026-02-25 | T-06 | T-08 | no flight ready |
| SIM-4 | Stall block complete by Wed 25 March | 0.8538 |   | Supports FAA stalls from Mon 13 April | 2026-02-26 | weather | weather | T-05 |
| SIM-5 | Stall block complete by Mon 30 March | 0.9528 |   | Supports FAA stalls from Thu 16 April, the last day a two-day part fits the window | 2026-02-27 | ballast to aft | ballast to aft | ballast to aft |
| SIM-6 | Part 1 by 13 March and stall block by 30 March | 0.878 |   | The recommended pair of dates, both held | 2026-03-02 | T-07 | weather | weather |
| SIM-7 | Everything complete by Wed 25 March | 0.8538 |   | Fallback: both parts together from Mon 13 April | 2026-03-03 | T-08 | T-07 | T-08 |
|   |   |   |   |   | 2026-03-04 | T-10 | T-10 | weather |
|   |   |   |   |   | 2026-03-05 | C-2 alone | weather | T-10 |
| Row | Flight complete by | 50 % of cases | 80 % of cases | 90 % of cases | 2026-03-06 | weather | weather | C-2 alone |
| PCT-1 | T-05 | 2026-02-26 | 2026-03-18 | 2026-03-23 | 2026-03-09 | SMYD load | SMYD load | SMYD load |
| PCT-2 | T-06 | 2026-02-24 | 2026-02-25 | 2026-02-25 | 2026-03-10 | weather | weather | weather |
| PCT-3 | T-07 | 2026-03-02 | 2026-03-04 | 2026-03-05 | 2026-03-11 | T-09 | T-09 | T-07 |
| PCT-4 | T-08 | 2026-03-02 | 2026-03-04 | 2026-03-05 | 2026-03-12 | no flight ready | weather | no flight ready |
| PCT-5 | T-09 | 2026-03-05 | 2026-03-10 | 2026-03-11 | 2026-03-13 | weather | T-11 (with C-2) | T-09 |
| PCT-6 | T-10 | 2026-03-05 | 2026-03-11 | 2026-03-12 | 2026-03-16 | T-11 | no flight ready | weather |
| PCT-7 | T-11 | 2026-03-11 | 2026-03-16 | 2026-03-17 | 2026-03-17 | no flight ready | weather | T-11 |
| PCT-8 | C-2 (T-11 or alone) | 2026-03-10 | 2026-03-11 | 2026-03-13 | 2026-03-18 | weather | no flight ready | weather |
| PCT-9 | T-12 | 2026-03-16 | 2026-03-19 | 2026-03-23 | 2026-03-19 | weather | T-12 | T-12 |
| PCT-10 | T-13 | 2026-03-19 | 2026-03-25 | 2026-03-27 | 2026-03-20 | weather | ballast to fwd | ballast to fwd |
| T-05 80 % and 90 % dates are late because runs lost on both February dates are carried to T-13. |   |   |   |   | 2026-03-23 | weather | T-13 | T-13 |
|   |   |   |   |   | 2026-03-24 | T-12 | complete | complete |
| Row | Replay of the actual weather sequence | Part 1 complete | Stall block complete | Both inside the recommended dates? | 2026-03-25 | ballast to fwd | complete | complete |
| REP-2023 | 2023 record from 23 February, day for day | 2026-03-05 | 2026-03-27 | Yes | 2026-03-26 | no flight ready | complete | complete |
| REP-2024 | 2024 record from 23 February, day for day | 2026-03-13 | 2026-03-23 | Yes | 2026-03-27 | T-13 | complete | complete |
| REP-2025 | 2025 record from 24 February, day for day | 2026-03-11 | 2026-03-23 | Yes |   |   |   |   |
| Replay in detail |   |   |   |   |   |   |   |   |
| See columns H to K: what would have been flown on each 2026 date with each past year's weather. |   |   |   |   |   |   |   |   |
| Weather history as supplied |   |   |   |   |   |   |   |   |
| Date | Blocks A and D, item C-2 | Block B, item C-1 | Reason when not flyable |   |   |   |   |   |
| 2023-02-15 | GO | GO |   |   |   |   |   |   |
| 2023-02-16 | GO | GO |   |   |   |   |   |   |
| 2023-02-17 | GO | NO-GO | Broken layers, no horizon |   |   |   |   |   |
| 2023-02-20 | GO | GO |   |   |   |   |   |   |
| 2023-02-21 | GO | GO |   |   |   |   |   |   |
| 2023-02-22 | NO-GO | NO-GO | Frontal passage, moderate turb to FL350 |   |   |   |   |   |
| 2023-02-23 | NO-GO | NO-GO | Fog, below takeoff minima |   |   |   |   |   |
| 2023-02-24 | NO-GO | NO-GO | Frontal passage, moderate turb to FL350 |   |   |   |   |   |
| 2023-02-27 | GO | GO |   |   |   |   |   |   |
| 2023-02-28 | NO-GO | NO-GO | Fog, below takeoff minima |   |   |   |   |   |
| 2023-03-01 | GO | GO |   |   |   |   |   |   |
| 2023-03-02 | GO | GO |   |   |   |   |   |   |
| 2023-03-03 | GO | NO-GO | Moderate turbulence below FL180, Fraser outflow |   |   |   |   |   |
| 2023-03-06 | GO | NO-GO | Layered cloud 4,000-FL170 |   |   |   |   |   |

… (82 more rows in the original file)

… (4 more sheets in the original file: TIA dates, T-05 predictions, Limits and sources, Crew observations)

## N783SM\_T-05\_Flight\_Cards.pdf

[Open the file](output/N783SM_T-05_Flight_Cards.pdf) · PDF, 62 KB

```
--- page 1 of 8 ---
Flight T-05: summary
Card 1 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
Objective
B-1, forward CG, wings-level idle stalls on SMYD software
OPS 2417-004.
Flaps 30: reference stall speed and stall warning.
Flaps 15: stall warning.
Crew
PIC K. Whitfield. SIC W. Ray. FTE E. Bishop.
Date
Mon 23 February 2026. Second date Thu 26 February.
Times, PST
(UTC)
Weather decision 09:00 (17:00). Takeoff 10:00 (18:00).
23 Feb: sunrise 07:08, land by 17:09.
26 Feb: sunrise 07:02, land by 17:14.
Duration
1.0 h on condition, 1.7 h in all
Ballast
Forward, load sheet 2417-LS-09. Zero fuel weight
104,500 lb.
Takeoff fuel
17,200 lb, wing tanks only: 8,600 left, 8,600 right
Takeoff weight
121,700 lb (maximum landing weight 129,200 lb)
CG
About 8.5 % MAC. Must be 8.0 to 9.0 % for every run.
Configuration
OPS 2417-004 in both SMYDs. Trailing cone S/N 014,
streamed for every run. Gear DOWN for every run.
Sequence
Order
Runs
Flaps
Gear
Target
1
5-01, 5-02, 5-03
30
DOWN
Three runs in tolerance, two at
least
2
5-04, 5-05, 5-06
15
DOWN
Three runs in tolerance, two at
least
3
5-07 spare
30
DOWN
Only to replace a flaps 30 run
out of tolerance
4
5-08 spare
15
DOWN
Only to replace a flaps 15 run
out of tolerance
RELEASE. No flight before the flight evaluation report is signed on Friday
20 February.
Director, Flight Test ____________________ Date/time ______________

--- page 2 of 8 ---
Before release: go or no-go
Card 2 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
Airplane and paperwork
☐
1A check closed and airplane released. No external or software entry in
the configuration log after CL-074, except as agreed with Flight Test.
☐
Load sheet 2417-LS-09 matches the ballast fitted
☐
OPS 2417-004 confirmed in both SMYDs
☐
Both stick shakers work on ground test. One shaker inoperative: no
go.
☐
Cone, boom and recorder fitted, leak check satisfactory
Data system: recording and sensible
☐
Boom total pressure and cone static pressure
☐
Load factor, column, pitch, roll, boom angle of attack
☐
N1 both engines, flap, gear, shaker signal
☐
Fuel left and right, gross weight, CG
Fuel
☐
17,200 lb, left and right within 100 lb at engine start
☐
Crossfeed CLOSED
Weather at the 09:00 decision. All needed.
☐
Day VMC in the test block. ATC block 10,000 to 16,000 ft. Area and
frequency: ____________________
☐
Block clear from 10,000 to 16,000 ft, horizon visible. Check tops: T-04
lost its horizon when tops rose through 14,000 ft.
☐
No icing. Turbulence light or less.
If stalls are not possible, T-05 does not fly that day. Do not reduce
the block or change the order to fit the weather. If Monday is good only for
airspeed work, Flight Test issues the T-06 cards.

--- page 3 of 8 ---
Limits and tolerances
Card 3 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
Every run must meet these to count
Item
Tolerance
Trim speed
As on the run card. Hands off at least 5 s.
Entry rate, last 10 % of
speed
0.5 to 1.0 kt/s. Aim for 0.8.
Thrust
Both N1 35 % or less from trim until recovery
starts
Fuel imbalance
300 lb or less. The IMBAL alert is set at 1,000 lb
and will not warn you.
CG
8.0 to 9.0 % MAC
Entry altitude
14,500 to 15,500 ft
Recovery
Complete above 10,000 ft
Configuration
Gear DOWN, flaps as on the run card, cone
streamed
Airplane limits
Flaps
5
15
30
40
VFE, KIAS
250
200
175
162
Reading the airspeed indicator
All speeds on these cards are KIAS, at the weight of the run. The indicator
reads low against calibrated airspeed: about 2 kt at flaps 30, and 1 kt at trim
to 2 kt at the stall at flaps 15. The 5 % rule is tested in calibrated airspeed
after the flight, so do not judge a run from the indicator. Expected speeds
come from T-02 stall speeds and the T-03 shaker and airspeed errors.
Why runs were lost before
Flight
What happened
On this flight
T-02
Four entries faster than 1.0 kt/s
SIC calls the rate from trim speed
down
T-02
Run 2-12: N1 at 53 %, quick
turnaround
Full re-trim at idle before every run.
FTE confirms N1.
T-03
Imbalance grew to 910 lb after
crossfeed was opened
Crossfeed CLOSED in the block. FTE
reads both tanks before every run.

--- page 4 of 8 ---
Stall run procedure, every run
Card 4 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
Set up
1
PIC
Clearing turn. Block clear, horizon good, cone streamed.
2
PIC
Flaps as on the run card. Gear DOWN.
3
FTE
Read left and right fuel aloud. Difference 300 lb or less.
Crossfeed CLOSED. Weight and CG checked.
4
PIC
Thrust IDLE. Trim at the card speed with the wings level at
15,000 ft, +/- 500 ft. Hands off 5 s.
5
FTE
N1 both 35 % or less. Recorder on. Call "READY".
Entry
6
PIC
Slow at 0.5 to 1.0 kt/s. Wings level, ball centered. Do not
re-trim. Do not move the thrust levers. About 35 s from trim
to stall.
7
SIC
Call speed every 5 kt and "fast" or "slow" if the rate is
outside 0.5 to 1.0 kt/s (5 kt in 5 to 10 s).
8
SIC
Call "SHAKER" and the KIAS at the first shake. PIC keeps
slowing.
9
SIC
No shaker by the card speed: call "RECOVER".
Stall: the first of these
A
Nose-down pitch that you cannot readily stop
B
Column on the aft stop for 2 seconds. FTE counts.
Recovery
10
PIC
Column forward at once until the shaker stops. Level the
wings with normal aileron and rudder.
11
PIC
When the nose is down and the shaker has stopped, add
thrust smoothly. Flaps and gear stay as set.
12
SIC
Watch VFE. Call altitude at 12,000 and 11,000 ft.
13
FTE
Call the run "good" or "repeat": rate, N1, imbalance. Write
the record.
14
All
Climb back to 15,000 ft. Start again from step 1.

--- page 5 of 8 ---
Flaps 30 stalls
Card 5 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
FLAPS 30
GEAR DOWN
IDLE
15,000 ft
VFE 175
5-01
5-02
5-03
5-07
spare
Planned weight, lb
120,100
119,650
119,250
117,500
Trim, KIAS
128
127
127
126
Shaker expected, KIAS
106
106
106
105
No shaker: RECOVER
at, KIAS
103
102
102
101
Stall expected, KIAS
101
100
100
99
Trim is 1.25 VSR. Speeds hold within 0.5 kt for 1,000 lb either side. Expect left roll of
about 9 to 11 degrees and about 1,300 ft lost.
Record on each run
5-01
5-02
5-03
5-07
spare
UTC at trim
Fuel left, lb
Fuel right, lb
Difference, 300 max
Weight, lb
CG, % MAC (8.0 to 9.0)
N1 left / right (35 max)
Shaker, KIAS
Stall, KIAS
Lowest KIAS
Stall called by (A or B)
Largest roll, L or R
Lowest altitude, ft
Good or repeat
Move to flaps 15 when three runs are good. With two good runs and the
weather closing, go to flaps 15. Fly 5-07 after run 5-06.

--- page 6 of 8 ---
Flaps 15 stalls
Card 6 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
FLAPS 15
GEAR DOWN
IDLE
15,000 ft
VFE 200
5-04
5-05
5-06
5-08
spare
Planned weight, lb
118,800
118,350
117,900
117,050
Trim, KIAS
134
134
134
133
Shaker expected, KIAS
111
111
111
110
No shaker: RECOVER
at, KIAS
107
107
107
106
Stall expected, KIAS
105
105
105
104
Trim is 1.25 VSR. Speeds hold within 0.5 kt for 1,000 lb either side. Expect left roll of
about 7 to 9 degrees and 1,300 to 1,400 ft lost.
Record on each run
5-04
5-05
5-06
5-08
spare
UTC at trim
Fuel left, lb
Fuel right, lb
Difference, 300 max
Weight, lb
CG, % MAC (8.0 to 9.0)
N1 left / right (35 max)
Shaker, KIAS
Stall, KIAS
Lowest KIAS
Stall called by (A or B)
Largest roll, L or R
Lowest altitude, ft
Good or repeat
Retract from 30 to 15 in the climb, gear stays DOWN, then repeat the full
set-up on card 4.

--- page 7 of 8 ---
Stop conditions
Card 7 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
Stop the run. Recover now.
No shaker by the speed on the run card
Shaker on one side only
Roll past 20 degrees at any time before the stall
Nose pitches up, or aileron or rudder needs to be reversed
N1 above 35 % on either engine before the stall
Altitude 11,000 ft and recovery not under way
Any warning or caution, or anyone calls "RECOVER"
Stop the stalls. Leave the block.
Either shaker, or either SMYD, failed
Roll past 20 degrees after the stall with the fuel in balance
A recovery not complete above 10,000 ft
Horizon lost, or cloud inside 10,000 to 16,000 ft
Any icing, or turbulence more than light
Boom total, cone static, load factor, N1, fuel or shaker signal lost from the
recorder
Cone lost, damaged or not steady
Fuel difference cannot be brought to 300 lb or less
Total fuel 8,000 lb (planning value; last spare run starts near 12,500 lb)
Landing by 17:09 PST (26 Feb: 17:14) in doubt
If the fuel difference goes over 300 lb
1
Stop stalls. Level off with thrust on, flaps UP, gear UP, 15,000 ft or above.
2
Balance by the airplane procedure. Feed both engines from the heavy tank.
3
FTE reads both tanks after 2 minutes. Difference growing: close the
crossfeed and stop. On T-03 it grew from 220 to 910 lb.
4
Below 100 lb: pumps normal, crossfeed CLOSED. Read again, then go back to
card 4.
Uncontrolled roll, spiral or no recovery
Use the airplane upset recovery procedure. Leave the recorder on. Return to
base.

--- page 8 of 8 ---
After the last run and debrief
Card 8 of 8
N783SM  ST-2417  Flight T-05  Mon 23 February 2026
Not valid until released on card 1
Leaving the block
☐
FTE: final fuel left and right. Recorder on until the cone is in.
☐
Recover the cone by the cone system procedure, before the approach
☐
Gear and flaps on schedule. Crossfeed CLOSED.
☐
Landing flaps 30. VREF: basic quick reference value + 1 kt. If flaps
40 is used: basic value + 3 kt. The modified airplane stalls faster than
the book.
Before anyone leaves
☐
FTE copies the data file and checks all eight run records open
☐
PIC and SIC write their comments below, separately from the numbers
☐
Data released by close of the working day after the flight
☐
Margins to P. Haddad in time to amend the SMYD order by close of
Friday 27 February
What the data must show
Flaps 30
Flaps 15
Runs in tolerance
Two or more
Two or more
Shaker ahead of stall, KCAS
5.1 kt or more
5.4 kt or more
Shaker ahead of VSR, KCAS
3.1 kt or more
3.3 kt or more
VSR at 120,000 lb, KCAS
Over 103.8: new AFM
speeds
108.9 already
measured
Crew comments: buffet, column force, shaker, break, wing drop,
recovery
Off ________
On ________
PIC sign ______________
FTE sign ______________
```
