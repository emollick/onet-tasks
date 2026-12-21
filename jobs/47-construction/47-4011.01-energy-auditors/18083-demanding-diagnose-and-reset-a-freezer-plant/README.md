# Diagnose and reset a freezer plant

[All jobs](../../../README.md) › [Construction](../../README.md) › [Energy Auditors](../README.md) › demanding assignment for O\*NET task 18083

> **O\*NET task:** Identify opportunities to improve the operation, maintenance, or energy efficiency of building or process systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review seven weeks of ammonia refrigeration data for a poultry plant, then list faults, setpoint changes, answers to crew ideas, and a dated plan. |
|:---|:---|
| Employer (invented) | Barren Fork Poultry Company, Morgantown, KY |
| To hand over | Excel workbook with three sheets and a Word memo of up to two pages |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **50 minutes**, so 96.8% of a person's time is saved (three judges: 45 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 62041**  
> **Opened:** Mon 06/15/2026 08:20  
> **Opened by:** Delia Hughes, Utilities Superintendent, Morgantown Complex  
> **Assigned to:** Energy Auditor, Corporate Energy Group  
> **Asset:** Ammonia refrigeration, engine room and freezers  
> **Due:** Thu 06/18/2026, end of day
>
> Please go through seven weeks of refrigeration data and tell us what we should fix, reset or leave alone. The plant has run harder since the middle of May. Head pressure is up, all three boosters run, and cell 3 is slow.
>
> I need two files.
>
> 1. An Excel workbook with three sheets.
>    - **Findings.** One row for each operating or maintenance problem you find. Give the equipment, what is wrong, the evidence (file, dates, values), the cause, the fix, and how we will know it worked.
>    - **Setpoint changes.** Dwight Wang will load from this. One row per tag, using the tag names in the PLC export, with the present value, the new value, the date to load it, what has to be true first, and when to put it back. He is here Saturday June 20 and Saturday June 27 and at no other time before the July shutdown. If a change should not go in on either date, say so.
>    - **Ideas and quote.** Yes, no or not yet for each of the eight crew ideas and for Terry Kaplan's condenser quote, with the reason. His price runs out June 26.
>
> 2. A Word memo to me, two pages at most. Say what is going on with the system, what we do in what order between now and the July 3 shutdown, and what could go wrong. Sergio Jackson, Joyce Thomas in Process Safety and Opal Tran in FSQA will get copies.
>
> Leave out dollar and kWh savings. Karen Myers will run those from your list. Freezer product has to keep meeting Opal's release spec all the way through, and we can't give up any blast loads on the plan.
>
> The files are attached: HMI trends (15 minute), defrost and purger logs, the PLC setpoint export, the shift log, the equipment schedule, the operating limits SOP, FSQA freezer records, the water treatment reports, Terry's quote and the crew's idea sheet.
>
> Delia Hughes  
> dhughes@barrenforkpoultry.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FSQA\_freezer\_records.xlsx](inputs/FSQA_freezer_records.xlsx) · Excel workbook, 15 KB
- [HMI\_trend\_engine\_room\_0427-0614.csv](inputs/HMI_trend_engine_room_0427-0614.csv) · CSV table, 623 KB
- [HMI\_trend\_freezers\_0427-0614.csv](inputs/HMI_trend_freezers_0427-0614.csv) · CSV table, 857 KB
- [OVWC\_condenser\_water\_reports\_Q2.pdf](inputs/OVWC_condenser_water_reports_Q2.pdf) · PDF, 5 KB
- [PLC\_setpoint\_export\_2026-06-15.xlsx](inputs/PLC_setpoint_export_2026-06-15.xlsx) · Excel workbook, 9 KB
- [R-100\_refrigeration\_equipment\_schedule.pdf](inputs/R-100_refrigeration_equipment_schedule.pdf) · PDF, 10 KB
- [RE\_Quote\_Q-26-1187\_condensers.eml](inputs/RE_Quote_Q-26-1187_condensers.eml) · email, 2 KB
- [SOP-NH3-04\_operating\_limits\_excerpt.docx](inputs/SOP-NH3-04_operating_limits_excerpt.docx) · Word document, 37 KB
- [crew\_ideas\_2026-06-14.docx](inputs/crew_ideas_2026-06-14.docx) · Word document, 37 KB
- [defrost\_events\_0427-0614.csv](inputs/defrost_events_0427-0614.csv) · CSV table, 55 KB
- [engine\_room\_shift\_log\_Apr13-Jun14.pdf](inputs/engine_room_shift_log_Apr13-Jun14.pdf) · PDF, 8 KB
- [purger\_daily\_0427-0614.csv](inputs/purger_daily_0427-0614.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO62041\_refrigeration\_memo.docx](output/WO62041_refrigeration_memo.docx) · Word document, 138 KB
- [WO62041\_refrigeration\_workbook.xlsx](output/WO62041_refrigeration_workbook.xlsx) · Excel workbook, 24 KB

WO62041\_refrigeration\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO62041_refrigeration_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO62041_refrigeration_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia,
>
> The workbook and the two-page memo for work order 62041 are done.
>
> **What is wrong:** The plant isn't short of capacity, and the condensers aren't scaled.
> - **Cell 3:** its suction valve has not opened fully since May 8. Suction was pulled down to 9 in. Hg to help it, which draws in air and keeps all three boosters running.
> - **Purger:** it should remove that air, but it has had no liquid since May 24. A hand valve was almost certainly left shut after a strainer cleaning. About 15 psi of your head pressure is now air.
>
> **Needed from you:**
> 1. **Call Terry Kaplan by end of day Thursday, June 18.** He needs three days' notice to have two technicians here Sunday, June 21, for the cell 3 valve. That window costs no loads.
> 2. **Turn down his \$38,600 cleaning quote** before it runs out June 26. Water treatment found no scale. His numbers match the selection sheets once the air is taken out.
> 3. **Get a written decision from Joyce** on staying at 9 in. Hg until June 27. The SOP limit is 5.0. I recommend holding, because raising suction sooner puts cell 3 and HF-2 product at risk.
>
> **Dwight's two Saturdays:**
> - **June 20:** 21 tags.
> - **June 27:** 5 tags, including suction back to 0.5 psig. That one needs cell 3 proven, door D-7 fixed, HF-2 clear of ice, the HF-3 sensor repaired and the penthouse valves repacked. If any of those is missing, it waits until after the shutdown.
> - **Neither date:** the three HF-2 defrost tags.
>
> **For Opal:** HF-3 is really near -20 F, not -2 F, because its sensor got wet. Use handheld readings there until it is fixed.
>
> **Please check:**
> - **Cell fans:** Dwight must confirm the PLC will take a 6-hour fan-off delay, and show the crew how to restart an empty cell.
> - **Defrosts:** he should also say why the defrost settings were changed in January 2024.
> - **Purging time:** the data doesn't show how fast the air will clear. The workbook has a daily check for Sergio.
> - **Names:** I suggested who does each job, so change those as you see fit.
>
> There are no dollar or kWh savings in either file. Karen can work from the Findings and Setpoint changes sheets.
>
> Files are in output/:
> - WO62041_refrigeration_workbook.xlsx
> - WO62041_refrigeration_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The diagnosis, repair order and quote advice are sound and well evidenced. But one setting to be loaded could leave a freezing cell without fans before loading, and the memo has no fallback for its riskiest week.
  - Lengthen cell 3's automatic fan shutoff delay, or hold that setting back, so fans do not stop about 2.5 hours before a weekday load; correct the matching notes. (20 minutes)
  - Add to the memo what to do if a booster compressor fails before June 27, or if Process Safety refuses to allow running below the safe suction limit. (25 minutes)
- **50 minutes** (counts). The diagnosis, repair order, setpoint list and quote decision are sound and well evidenced. But the memo has no fallback for its riskiest week, one fan setting would misfire, and one figure would inflate the savings.
  - Add to the memo what to do if one of the three booster compressors fails before June 27, or if Process Safety refuses to allow running below the suction limit. (25 minutes)
  - Lengthen cell 3's fan shutoff delay, or add a restart step, so its fans do not stop between weekday loads once the repaired cell empties sooner. (15 minutes)
  - Correct the 54 empty weekend hours given for all four blast cells, since cell 3 is empty only about 33 to 45, before Karen works out savings. (10 minutes)
- **55 minutes**. The diagnosis, repair order and nearly all settings are sound and well evidenced. But the memo has no fallback for its riskiest week, one cell 3 setting could warm the cell before loading, and one figure would overstate savings.
  - Add to the memo what to do if a booster compressor fails before June 27, or if Process Safety refuses to allow running below the suction limit. (30 minutes)
  - Change cell 3's fan shutoff delay so fans do not stop before its next weekday load, and correct the notes that say weekday gaps are only 3.5 hours. (15 minutes)
  - Correct the statement that all four blast cells sit empty 54 hours each weekend; cell 3 is empty far less, and Karen will calculate savings from it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo keeps all three booster compressors running with no spare until June 27, but its risk section never says what to do if one fails, or if Process Safety refuses to allow running below the safe suction limit. *(missing)*
2. The workbook says a 6-hour fan shutoff delay will not act between weekday loads. Once cell 3 is repaired and emptied at 26 hours, its gap is about 8.5 hours, so fans would stop 2.5 hours before the next load. *(reasoning or advice)*
3. The workbook says all four blast cells sit empty about 54 hours every weekend. Cell 3 is empty only about 33 to 45 hours on recent normal weekends, so savings worked out from this list would be overstated. *(fact or figure)*
4. The workbook says freezer HF-2's cooling demand rose to 93% from 55%. The 55% applies only to a few days at very low suction; at the normal suction the plan returns to, it was already about 91%, leaving little reserve. *(fact or figure)*

Slips that would do no harm:

1. The workbook says a 170 psig high-pressure alarm should stay quiet because the past peak was 169.2. That peak came with less trapped air than now, so a hot day before the air clears could set it off. *(reasoning or advice)*
2. The workbook says the proposed condenser cleaning falls in a full production week. The plan shows three loads per cell that week instead of four. The reason for declining the quote still holds. *(fact or figure)*

The verdict: The diagnosis is right: a stuck cell 3 valve, trapped air and no condenser scale, with a careful, usable repair order. It lacks a plan for losing a compressor, and some cell 3 fan and HF-2 freezer figures would mislead.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces high head pressure, three running boosters and slow cell 3 to one linked chain, then sequences repairs and setpoint changes around it. | It traces high head pressure, vacuum suction and the slow cell to a stuck valve and a starved purger, then sequences fixes around real windows. | It traces high head pressure to trapped air and a shut purger valve, and cell 3 to its suction valve, then sequences the repairs safely. |
| What holds it back | It runs all three boosters without a spare until June 27 and never says what to do if one fails or Process Safety refuses. | It recommends running below the safe suction limit with no spare booster, yet gives no fallback if one fails or Process Safety refuses. | It runs all boosters below the safe suction limit until June 27 without saying what to do if one fails or Process Safety refuses. |
| Why this grade | It finds the real causes, rejects a needless \$38,600 cleaning and gives a loadable, conditional setpoint list. The missing booster backup plan and some overstated weekend and freezer figures need correcting, but most professionals would miss more. | It finds the true causes, rejects an unneeded \$38,600 cleaning with evidence, and gives a loadable settings list with conditions. The missing booster fallback and some cell 3 timing errors matter, but most professionals would miss more. | It finds the real causes, rejects an unneeded \$38,600 cleaning, and gives the programmer a loadable list with conditions. The missing booster fallback and a fan delay wrong for repaired cell 3 need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Air gap recalculated from HPR liquid temperature and ammonia saturation pressure: 1.1 psi before 05/12, 3.2 on 05/24, 16.6 on 06/14. 05/03 and 06/07 standing checks agree. Matches.
- Suction, booster, HS-1/2/3 loading, EC pump amps and fan speed medians recalculated from the engine room trend. They match within rounding.
- Cell 3 coil minus header recalculated: 0.75 psi before 05/08, about 5.3 after, 6.7 since 05/13, others 0.8. Matches.
- Defrost log: 875 HF-1/3/4 defrosts all ended on time at 40 min; 155 HF-2 defrosts since 05/20 ended at 31 to 41 F. Matches.
- D-7 open minutes: about 241 a weekday before and 912 after. Matches.
- All setpoint tags, present values and previous values checked against the PLC export. All correct; 21 tags June 20, 5 tags June 27, 3 on neither date.
- Cell 3 repair window and Terry's three-day notice checked against the blast plan and quote. Feasible.
- Terry's 18 F over wet bulb reworked with 84.7 F liquid and 71 F wet bulb: 14 F. Matches.
- Blast cell weekend empty hours recalculated from FSQA loads and the blast plan. Cells 1, 2 and 4 are about 54 h; cell 3 is not.
- HF-2 liquid-on percentage split by suction period. The 55% baseline is only the week of 05/13 to 05/19 at -4.4 psig.
- 6 h fan-off delay tested against the planned cell 3 load times after the repair. It can trip between weekday loads.
- Memo is two pages and the workbook has the three sheets asked for. All eight ideas and the quote are answered. Page images are readable.

Inspector 2:

- Recomputed the air gap (head less ammonia pressure at receiver liquid temperature): 1.1 psi to May 12, 3.2 on May 24, 16.6 on June 14, slope 0.64 psi/day. Matches.
- Checked the standing readings of May 3 (100 psig at 63.4 F) and June 7 (131 psig at 72 F) and the clean-pressure table against ammonia saturation. Correct.
- Cell 3 coil less header pressure: about 0.75 psi before May 8, 5.35 after, 6.7 since May 13; other cells about 0.8. Matches.
- FSQA 26 h cores: 34 of 34 good-valve loads at -0.9 to -3.3 F, and 17 cell 3 loads at 0.3 to 2.8 F. Matches.
- Defrost log: 155 HF-2 events from May 20 at 31 to 41 F, 875 events on the other three rooms all ended on time. Matches.
- All present values on the Setpoint changes sheet match the PLC export. Row counts are 21 for June 20, 5 for June 27 and 3 for neither date, as claimed.
- Terry's 18 F over wet bulb recalculated with 84.7 F liquid gives about 14 F. Declining the quote is supported by the data and the water reports.
- EC-2 pump amps, D-7 open minutes, HS-1 and HS-2 weekend slide, and HF-3 HMI against handheld all agree with the files.
- HF-2 liquid-on percentage by date and suction level: the 55% 'before' figure holds only for May 13 to 18. Fails.
- Weekend empty hours by cell against FSQA loads and the blast plan: the 54 h and '53 h or more' claims fail for cell 3.
- Memo is two pages, the chart and tables are readable, the workbook has the three sheets asked for, and all eight ideas and the quote are answered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SATURATION VALUES (ammonia, standard tables, sea level gauge): 0.5 psig = -27 F. -4.4 psig = about 9 in. Hg vacuum = -40 F. Atmospheric pressure = -28 F, so below that any leak draws air in. 60 F = 92.9 psig, 65 F = 103.1, 70 F = 114.1, 75 F = 125.8, 80 F = 138.3, 85 F = 151.7, 90 F = 165.9.
   - The work **agrees**
2. BF-3. While freezing, coil pressure less header pressure averages 0.74 psi on all cells before the fault. From the load that started 05/08 02:45, BF-3 averages 5.4 psi above header at 0.5 psig, and 6.8 psi above header at -4.4 psig. The other cells stay at 0.7 to 0.8. So the BF-3 coil runs at about -22 F while the others run at about -38 F. Cores at 26 h: BF-3 about 14 F on the two loads before the suction change and 0 to 3 F since. Other cells: -1 to -4 F before May 12 and -14 to -18 F since. Coil clear, fans normal (97 A), strainer clean, defrost reaches 50 F in 13 to 14 min, and closing the hot gas stop on June 10 changed nothing. The valve is open by spring and closed by hot gas, so a stuck piston fits. A rebuild kit is in bin R-14.
   - The work **agrees**
3. AIR. Excess of head pressure over saturation at receiver liquid temperature: May 3 outage average 1.1 psi; running, to May 11, 1.1; May 17 to 23, about 3; May 31, about 7.6; June 7 outage average 11.8 (04:00: 131.4 psig at 72.3 F, saturation about 119.4); June 12 to 14, about 16. PI-301 read by hand agrees with PT-301. Using drain temperatures gives figures up to 0.5 psi higher. The likely entry point is suction valve packing at penthouse 1 (log 05/16, WO 61988). It is a lead, not proof. Pressure test or leak check it when suction is positive.
   - The work **agrees**
4. CONDENSERS. June 9 15:00: head 164.4 psig = 89 F, wet bulb about 70.8 F (from 06/09 OA\_DB\_F and OA\_RH\_PCT), drain 84.5 F. Drain less wet bulb = 13.7 F. Load then was about 16,000 MBH against 20,000 MBH rated at 17 F over wet bulb, so about 13.6 F is expected. The condensers are clean. EC-2 spray is the exception: 22 A falls to about 15 A from May 27 to June 5, header 1.9 psig against 4.5. Cottonwood in the strainer is likely.
   - The work **agrees**
5. HIGH STAGE. Week nights (23:00 to 04:00) since May 13: HS-1 and HS-2 average 36% slide and about 209 kW each, HS-3 100% and 308 kW. Weekends: about 14% and 155 kW each, HS-3 about 304 kW. Load is about 600 to 790 TR at night and 400 to 530 TR at weekends. HS-1 loaded (450 TR) plus HS-3 (350 TR) covers both. HS-2 is still needed on production shifts.
   - The work **agrees**
6. HF-2. Pre-May 12 liquid call between defrosts in working hours was about 92% at 0.5 psig with the door normal (about 3 min open per 15). Since May 19 the door is open about 12.6 min per 15, the call is about 99% at -4.4 psig, and the zone runs about 1 to 2 F warm. Rated 14.7 TR per 10 F TD, so about 28 TR at -8 F air and -27 F suction, against about 49 TR at -40 F.
   - The work **differs, and the work is wrong**: Work gives 55% as the earlier liquid call; the trend shows about 91% at normal suction before May 12.
7. SETPOINT SHEET (tag, present, new, when).<br>June 20: HS3\_MODE HAND to AUTO. HS\_TRIM 0 to 3. HS\_LOADSHARE 1 to 0. HF1, HF3, HF4\_DFR\_TERM\_EN 0 to 1. HF1, HF3, HF4\_DFR\_INT\_H 4 to 6 or 8, up to 12 if stepped with a coil check. BF1 to BF4\_FAN\_OFF\_EMPTY 0 to 1 (cells sit empty with fans on about 50 to 64 h a week each).<br>June 27, with conditions: LT\_SUCT\_SP -4.4 to 0.5 (BF-3 repaired June 21 and a load at spec, D-7 repaired June 24, HF-3 element fixed). LT\_SUCT\_LO\_ALM -5.5 to -1.5. HD\_SP\_MODE 0 to 1 with HD\_MIN\_SP 100 to 125 to 135 (excess pressure about 3 psi or less, MOC signed).<br>No change: HFn\_ZN\_SP, HF3\_ZN\_OFFSET, HF2 defrost interval and time, UF\_PMP\_MODE, EC1 to EC3\_PMP\_MODE.<br>If conditions are not met on June 27 the row waits until after shutdown. Present values must match the export.
   - The work **agrees**
8. In June the 125 psig floor rarely governs. A clean system with fans at 100% would be below 125 psig only about 18% of June 1 to 14, and below 140 about 61%. Keeping HS-3 as trim and accepting a 125 floor is the better trade than a lower floor with HS-3 off.
   - The work **agrees**
9. IDEAS. 1 no. 2 no. 3 no (HS-3 needs 125, SOP limit 120, and June wet bulb would not allow 100 anyway). 4 not for HF-2, yes in modified form for the others. 5 yes, with HS-3 back in AUTO trim. 6 no. 7 no, fix the sensor. 8 yes, with liquid closed too, using the FAN\_OFF\_EMPTY tags. Quote: no or not now.
   - The work **agrees**
10. ORDER. By June 18: open the purger liquid valve and confirm it goes cold, book BF-3 technicians, tell FSQA, replace the HF-3 element, clean the EC-2 strainer and nozzles, start the MOC. June 20: first setpoints. June 21: BF-3 valve. June 22 to 26: prove BF-3 (coil within about 1 psi of header, core at or below 0 F at 26 h), purge, D-7 on June 24, clear HF-2 ice. June 27: suction, then head pressure. After that, one booster should drop out and give the plant a spare again.
   - The work **agrees**
11. ALTERNATIVES. Manual purging under SOP 6.3 alongside the purger is fine. Raising suction in steps is fine. A temporary suction step to within the SOP limit (about -2.4 psig) after BF-3 is proven is fine. Saturation values from any standard table, and a correction for local altitude, are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One root cause looks like four problems. BF3\_COIL\_PSIG in the freezer trend must be compared with LT\_SUCT\_PSIG in the engine room trend, a different file. The stuck valve led to the May 12 suction change, then vacuum, then air, then high head. A professional fixes the valve first and does not treat each symptom alone.
- High head pressure looks like scale, and a contractor says so with a correct sum. Two power outages (May 3 and June 7) with all equipment stopped give a clean test: compare head pressure with ammonia saturation pressure at the liquid temperature. The saturation table is expert knowledge and is not in the files.
- The purger log reads zero with no alarm, and the operator concludes the air is gone. The foul gas temperature and the May 24 log entry show it lost its liquid supply.
- Suction cannot simply go back once the valve is fixed. HF-2, with door D-7 tied open, is already at full call at the lower suction and would warm up. HF-3, with its false reading, would show roughly 5 to 8 F above zero on the HMI at the higher suction and lead operators to pull suction down again. All three must be cleared before June 27.
- The wet bulb reset is built into the PLC but its lower limit is still the commissioning value of 100 psig. Turning it on alone would allow head pressure below the 125 psig that HS-3 oil injection needs (R-100 note 6) and below the SOP limit of 120. The April 22 log entry shows what happens.
- The crew idea to cut all four holding freezer defrosts is right for three units and wrong for HF-2, which is not clearing its ice now.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds why blast cell 3 (BF-3) is slow: its suction stop valve is not opening fully. | States that the BF-3 gas powered suction stop valve is stuck partly closed (or an equivalent restriction between coil and suction header) and needs a rebuild. Evidence must include coil pressure against header pressure: BF-3 about 5 to 7 psi above LT\_SUCT\_PSIG while freezing, since the load of 05/08, against about 0.7 to 0.8 psi on BF-1, 2 and 4. Also rules out at least two of frost, fans, liquid strainer and hot gas leakage, using the shift log, the fan amps, the defrost times or the June 10 hot gas test. |
| c2 | 11 | Finds air (non-condensable gas) in the condensers and proves it by comparing pressure with liquid temperature. | Names air or non-condensables as the main cause of the head pressure rise and gives a figure from comparing head pressure with ammonia saturation pressure at the drain or receiver liquid temperature. Expected: about 12 psi excess during the June 7 power loss (131 psig at 72.3 F, saturation about 119 psig), or about 14 to 17 psi while running June 9 to 14. Shows it was about 1 psi before mid May (May 3 outage or late April data), so the gauge is not the cause. Accept figures within 3 psi. |
| c3 | 6 | Recognises that the quiet purger is broken, not finished, and says what to restore. | States that zero purge minutes since 05/25 mean the purger stopped working. Ties this to the liquid make-up hand valve shut at 13:30 on 05/24 for the strainer with no record of reopening, and to foul gas temperature going from about -30 F to about +38 F and then over 60 F. Fix: open the valve and confirm the foul gas goes cold and purging resumes, this week. |
| c4 | 9 | Sets low temp suction back to 0.5 psig, but only after the BF-3 repair is proven. | LT\_SUCT\_SP goes from -4.4 to 0.5 psig (accept 0 to 2 psig). The date is June 27, not June 20 at full value, with the condition that BF-3 has been repaired and at least one load after the repair met the 0 F core spec. Supports it with evidence that cells 1, 2 and 4 met spec at 0.5 psig before May 12 (cores about -1 to -4 F in 26 hours). A partial step on June 20 for the empty weekend only, with a stated way back before Monday loading, is also acceptable. |
| c5 | 7 | Sees that HF-2 cannot hold temperature at the old suction until door D-7 is repaired. | Makes the D-7 repair (promised June 24), or a firm way of keeping the door shut, a condition for raising suction. Gives the reason with numbers: HF-2 already calls for liquid about 99% of the time between defrosts in working hours at -4.4 psig, and its coil has only about 58% as much capacity at 0.5 psig (about 19 F TD against 33 F, or about 28 TR against 49 TR). Any equivalent calculation earns full points. |
| c6 | 7 | Finds that the HF-3 zone sensor reads about 18 F too warm and the room is overcooled. | Compares HMI with handheld: about -2.8 F against about -20.5 F on 05/27, 06/03 and 06/10, so an error of about 17 to 18 F, starting about May 20 to 22. Points to water in the junction box after the roof leak. Says to dry, repair or replace the element and junction box and check it against the handheld. Does not lower the setpoint or rent a unit, and says HF-3 is no reason to keep suction low. |
| c7 | 9 | Turns on wet bulb reset with a safe floor, and only once the air is out. | HD\_SP\_MODE goes from 0 to 1 and HD\_MIN\_SP goes from 100 to 125 psig or a little above (accept 125 to 135). Reason for the floor: HS-3 liquid injection needs 125 psig at its valve. Held until the pressure excess over saturation is down to about 3 psi or less, so June 27 at the earliest. Lowering HD\_FIXED\_SP to 125 to 135 under the same condition, with the mode left fixed, is acceptable if the worker explains that summer wet bulb will often keep the real pressure above it. |
| c8 | 7 | Puts HS-3 back as the trim compressor and takes HS-2 off at nights and weekends. | HS3\_MODE goes from HAND to AUTO, HS\_TRIM from 0 to 3 and HS\_LOADSHARE from 1 to 0, loadable June 20. Evidence: HS-1 and HS-2 share load at about 36% slide on week nights and about 14% at weekends while HS-3 is fixed at 100%. Explains that the April 22 trips came from head pressure of about 117 psig starving the HS-3 oil injection, so AUTO is safe while head stays at or above 125. |
| c9 | 7 | Shortens defrosts on HF-1, HF-3 and HF-4 but not on HF-2. | Shows that HF-1, 3 and 4 reach 50 F in about 12 to 14 minutes of a 40 minute defrost, so the rest is wasted heat. Turns on temperature termination (HFn\_DFR\_TERM\_EN 0 to 1) and lengthens the interval from 4 hours (accept 6 to 12). Leaves HF-2 at its present frequency or gives it more defrost, because since May 19 it never reaches 50 F and ends at about 31 to 41 F. |
| c10 | 6 | Advises against accepting Terry Kaplan's condenser cleaning quote, and shows the condensers are performing as rated. | Answer is no, or not now, and do not issue the \$38,600 order by June 26. Gives at least two reasons: liquid drain temperature is only about 14 F over wet bulb at 3 PM June 9, which matches the 14 F he quotes as normal; his 18 F comes from a pressure that includes air; the June 10 inspection found no measurable scale. Also separates out the real EC-2 problem: pump amps from 22 to 15 and spray pressure 1.9 psig, so clean the suction strainer and nozzles. |
| c11 | 6 | Books the BF-3 valve repair in the one weekend that keeps the rest of the plan on time. | Schedules the repair for the weekend of June 20 to 21, when BF-3 is empty from about 00:30 Sunday June 21 to 10:00 Monday June 22. Says the contractor needs three days of notice, so the call must go out by June 18. Says that missing it moves the suction change past June 27, when Dwight Wang is last here before shutdown. |
| c12 | 4 | Rejects shutting off the underfloor glycol pump and cycling the condenser spray pumps, with correct reasons. | Underfloor pump: no, because the soil under a freezer is chilled all year and can freeze and heave the slab, whatever the season. Spray pumps: no, because repeated wetting and drying builds scale on the coils; keep the pumps on and slow all fans together. Both answers and both reasons are needed. |
| c13 | 4 | Flags the process safety change review, including for the May 12 suction change. | States that the May 12 setpoint of -4.4 psig (about 9 in. Hg vacuum) is outside the SOP low limit of 5.0 in. Hg, and that no change review is on record in the files. Says changes in control logic or method, such as wet bulb reset, go to Joyce Thomas for management of change (MOC) before loading. The site holds 46,500 lb of ammonia, above the 10,000 lb OSHA process safety threshold; that figure is not required. |
| c14 | 5 | Memo tells Delia Hughes one connected story instead of a list of separate faults. | The memo is two pages or less and states the chain: stuck BF-3 valve, so suction was lowered into vacuum on May 12; vacuum let air in (dry valve packing is a likely path); the purger stopped May 24; so head pressure rose and was taken for scale. It follows with a dated order of work and the main risk at each step, readable by FSQA and Process Safety. |

Fatal mistakes:

- Tells the plant to raise low temp suction to about 0.5 psig for production before BF-3 is repaired, or to lower suction further as the fix for cell 3. The first puts product over the 0 F release spec.
- Sets or allows a head pressure floor below 120 psig with HS-3 in service. This repeats the April 22 high oil temperature trips and breaks the SOP limit.
- Tells the plant to shut off the underfloor glycol pump.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
