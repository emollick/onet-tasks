# Design controls for a continuous neutralizer

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Chemical Engineers](../README.md) › everyday assignment for O\*NET task 3559

> **O\*NET task:** Design measurement and control systems for chemical plants based on data collected in laboratory experiments and in pilot plant operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn lab and pilot plant results into a P&ID and a control design workbook so a panel shop can build and program a small chemical plant's neutralizer controls. |
|:---|:---|
| Employer (invented) | Pond River Chemical Co., Calhoun, KY |
| To hand over | P&ID (11x17 PDF) and Excel control design workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **40 minutes**, so 98.3% of a person's time is saved (three judges: 40 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nathan Myers <nmyers@pondriverchem.com>  
> **To:** Lauren Rojas <lrojas@pondriverchem.com>  
> **Date:** Tuesday, July 14, 2026, 7:52 AM  
> **Subject:** FW: LCP-200 panel, what we need from you
>
> Lauren,
>
> Gabriel can't start on the panel until he has the control design for the new neutralizer. Please put it together from Hannah's lab results and Zachary's pilot runs. Two files:
>
> 1. A P&ID for Unit 200, one 11x17 sheet, PDF. Build it from PFD-201, which has the equipment and lines but no instruments or valves.
> 2. An Excel workbook with everything on Gabriel's list below.
>
> Pick the valves from Amanda's quote. The equipment in DB-201 is bought or on order, so design around it. Send both to me by Monday the 20th. I'll read them and pass them on to Gabriel.
>
> Nathan
>
> ---------- Forwarded message ----------  
> **From:** Gabriel Nguyen, Audubon Panel & Controls  
> **To:** Nathan Myers  
> **Date:** Monday, July 13, 2026, 4:18 PM  
> **Subject:** LCP-200 panel, what we need from you
>
> Nathan,
>
> To wire and program the panel on AQ-2641 I need the P&ID and these:
>
> - Instruments: tag, service, type, range, units, signal, and enough of a spec that you can buy it.
> - I/O list. If you go over what I quoted, say so and I'll add a card.
> - Control valves: flows, pressure drop, Cv, trim number, percent open at minimum, normal and maximum rate, and fail position.
> - Each control loop: what it measures, what it moves, setpoint, direct or reverse, and how it ties to the other loops. Include any math I have to program, such as ratios and density to percent.
> - Gain and reset for the pH, strength and temperature loops, worked from the pilot step tests. Flow and level can start on my default numbers.
> - Alarms and trips: the setting for each and what each trip shuts off.
>
> Gabriel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AQ-2641\_panel\_quote.pdf](inputs/AQ-2641_panel_quote.pdf) · PDF, 4 KB
- [DB-201\_revB\_design\_basis.pdf](inputs/DB-201_revB_design_basis.pdf) · PDF, 6 KB
- [LR-26-014\_lab\_results.xlsx](inputs/LR-26-014_lab_results.xlsx) · Excel workbook, 10 KB
- [OVF\_valve\_quote\_Q60718.pdf](inputs/OVF_valve_quote_Q60718.pdf) · PDF, 5 KB
- [PFD-201\_revB.dxf](inputs/PFD-201_revB.dxf) · CAD drawing (DXF), 50 KB
- [PFD-201\_revB.pdf](inputs/PFD-201_revB.pdf) · PDF, 133 KB
- [PR-26-03\_pilot\_run\_summary.docx](inputs/PR-26-03_pilot_run_summary.docx) · Word document, 39 KB
- [Pilot\_step\_tests\_June2026.xlsx](inputs/Pilot_step_tests_June2026.xlsx) · Excel workbook, 45 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PID-201\_RevA\_Unit200.pdf](output/PID-201_RevA_Unit200.pdf) · PDF, 19 KB
- [Unit200\_control\_design\_RevA.xlsx](output/Unit200_control_design_RevA.xlsx) · Excel workbook, 158 KB

PID-201\_RevA\_Unit200.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PID-201_RevA_Unit200.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Nathan,
>
> The P&ID and the control design workbook are done. You have two things to decide before they go to Gabriel.
>
> **What Gabriel and Amanda need to know**
> - **Panel:** we go over the quote on discrete inputs, needing 19 against the 16 quoted. One more card is \$310, which brings AQ-2641 to \$32,160. All other I/O fits.
> - **Valves:** all nine come from Amanda's quote for \$9,700. Her quote is good for 60 days from July 9.
>
> | Service | Trim | Open at min / normal / max | Fails |
> |---|---|---|---|
> | Acid | GV-20 | 53 / 72 / 75% | Closed |
> | Main KOH | GV-30 | 57 / 76 / 79% | Closed |
> | City water | LF-030 | 53 / 71 / 73% | Closed |
> | Product | GV-75 | 52 / 72 / 75% | Closed |
> | Cooling water | GV-300, carbon steel body | 41 / 72 / 80% | Open |
>
> - **Gain and reset from the June step tests:** pH is 1.5 and 34 min, strength is 6.0 and 28 min, and temperature is 5.5 and 7.2 min.
>
> **The main risk is KOH strength**
> - The pH 10 to 11 window is only about 0.16% of the KOH flow. Our last eight loads ran from 44.7 to 45.6%, and the pilot used a single drum lot, so it never saw that swing.
> - In my simulation, a 0.5% ratio error puts pH out of the window for about half an hour. The trim pump can correct it, but not quickly.
> - The lab needs to test T-102 after every delivery, and the operator needs to enter the result before running.
> - Changing rate also upsets pH unless the panel makes up KOH that lags the acid. That math is in the workbook.
> - These results are from simulation, not plant data, so check them at startup.
>
> **Questions for you**
> 1. Should the unit trip when pH stays outside 10.0 to 11.0 for 3 minutes? I assumed yes, because T-210 is the only place the product can go. If T-210 can absorb short excursions, make it an alarm only.
> 2. Can you confirm three equipment details that DB-201 doesn't give?
>    - **P-203 suction and eductor heights:** I assumed both are covered at the 20 in. low-level trip.
>    - **P-204 relief valve:** I assumed it has none built in and drew one.
>
> I added some items that are not on PFD-201: a small pH sample loop, the P-204 relief valve, a backflow preventer, a strainer, and check and block valves. Piping still has to add the remaining manual valves and drains. PID-201 is my suggested drawing number, and the drawn, checked and approved boxes are blank.
>
> Files are in output/:
> - PID-201_RevA_Unit200.pdf
> - Unit200_control_design_RevA.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 3 | 1 |
| Without it | 50 minutes | 5 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. Valve choices, instruments, wiring list, tuning and drawing are sound. But the panel builder programs straight from this workbook, and a few written instructions would misdose alkali, block starts or sound constant alarms. Each is a short correction.
  - Correct the formula that makes up missed KOH (the alkali feed): it mixes pounds and gallons per minute, so the correction would be about 12 times too strong. (10 minutes)
  - Rewrite the shutdown step so the product valve is shut soon after the feeds stop; otherwise the tank drains below the level needed to restart next day. (15 minutes)
  - State when the feed pump and valve failure trip is active, only for equipment told to run or open; as written it blocks every start and the pH correction procedure. (10 minutes)
  - Lower the low recirculation flow alarm from 65 to about 55 gallons per minute, because the meter normally reads about 65 and the alarm would keep sounding. (5 minutes)
  - Restate the pH trim pump alarm limits as 25% and 75% of controller output, not 1% and 3%, so it does not stay on permanently. (5 minutes)
- **50 minutes** (counts). The valve choices, wiring list, controller settings and drawing are sound and complete. But the panel builder programs directly from this, and a few written settings would upset the chemistry, block starts or sound constant alarms.
  - Correct the formula that makes up missed KOH, which adds pounds per minute to a gallons-per-minute setpoint and so overcorrects about twelve times. (10 minutes)
  - Rewrite the stop step so the product valve is shut at normal level, because otherwise the tank drains too low to restart next morning. (15 minutes)
  - State that trip 6 applies only to pumps and valves that have been commanded on, so it does not block starting or running the trim pump alone. (15 minutes)
  - Lower the low recirculation alarm from 65 gpm to about 55, and correct the stated normal flow, since the meter reads about 65 in ordinary running. (5 minutes)
  - Change the pH trim alarm limits to 25% and 75% of controller output, so the alarm is not on all the time. (5 minutes)
- **65 minutes**. The valves, instruments, signal list, tuning and drawing are sound and complete. But a few instructions the panel builder would program literally are wrong, and would block starts, upset the KOH feed or sound constant alarms.
  - Correct the formula that makes up missed KOH: convert pounds per minute to gallons per minute, or the correction comes out about 12 times too strong. (15 minutes)
  - State that trip 6 applies only to pumps and valves that have been told to run or open, with a short start delay, so it does not block every start. (15 minutes)
  - Rewrite the stop sequence so the product valve is forced shut early enough to leave at least 40 inches in the tank for the next morning's start. (20 minutes)
  - Lower the low recirculation alarm below the roughly 65 gallons per minute the meter reads in normal running, and correct the stated normal reading. (10 minutes)
  - Restate the pH trim alarm limits as 25% and 75% of controller output, so the alarm is not on all the time. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The formula that makes up missed KOH adds pounds per minute straight onto a setpoint in gallons per minute. Programmed as written, the correction is about 12 times too strong. It needs dividing by 8.34 times the KOH specific gravity. *(fact or figure)*
2. The stop sequence says the level valve closes by itself and leaves the tank ready for the next start. With the given settings it closes too slowly, leaving about 38 in. after a normal-rate stop, below the 40 in. needed to restart. *(reasoning or advice)*
3. Trip 6 acts on any stopped feed pump or unopened shutoff valve, with no statement of when it is active. As written it blocks every start and the procedure that runs the trim pump alone. It should apply only to equipment commanded on. *(reasoning or advice)*
4. The low recirculation alarm is set at 65 gpm, with normal given as 75. The meter sits after the product takeoff, so it reads about 65 gpm in normal running and the alarm will sound constantly. It should be set lower. *(fact or figure)*
5. The pH trim alarm is set at 1% and 3% of controller output, but that output runs 0 to 100% and normally sits at 50%. The alarm would always be on; the limits should be 25% and 75%. *(fact or figure)*

Slips that would do no harm:

1. The drawing does not mark the position switches on the four shutoff valves as starting trip 6, although the workbook says they do. The drawing's own note says only trip 9 is left unmarked. *(layout or craft)*

The verdict: Valve sizing, feed ratios, instrument choices and controller tuning are sound and match the lab and pilot data. Several programming details are wrong, including a KOH correction formula, two alarm settings, one trip and the stop sequence, and need fixing before the panel is programmed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Valve sizing, lot-corrected KOH ratio, pH temperature correction and pilot-based tuning are complete, traceable and ready for the panel builder to use. | It covers every item on the panel builder's list, with correct valve picks, tuning worked from the pilot data, and KOH ratio corrected for each lot. | It answers every item on the panel builder's list, with sound valve sizing, worked tuning and KOH ratio correction for each lot's strength. |
| What holds it back | Several control details fail if programmed literally: the KOH payback units, trip 6 arming, two constantly sounding alarms and the stop sequence level. | Several control details fail as written: a KOH payback formula with mixed units, a trip that blocks startup, and alarms that would sound constantly. | Several programming details are wrong as written: a unit error in the KOH payback, trip 6 blocking starts, and alarms that would sound constantly. |
| Why this grade | It answers every item the panel builder listed and avoids the main traps in the lab and pilot data. A handful of programming and alarm errors need correcting, but they are quick fixes at review or checkout. | The drawing, valve sizing, signal count and controller settings are sound and more thorough than usual. A handful of logic and alarm settings need correcting before programming, but they are quick fixes in a review issue. | The panel builder gets everything he asked for, and the main choices are right. A handful of logic and alarm settings need correcting before startup, but these are short fixes of the kind review and checkout normally catch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The drawing, valve choices, signal list and controller settings are complete and sound. But the panel builder will program what is written, and one formula, one shutdown rule and one alarm setting would misbehave in operation.
  - Correct the formula that makes up lagging KOH after a rate change; it mixes pounds with gallons, so the panel would over-correct about twelve times. (10 minutes)
  - Rewrite trip 6 so it is bypassed or not armed during the low-pH fix; otherwise it stops the small KOH pump the operator needs. (15 minutes)
  - Reset the recirculation meter's normal reading and low alarm to allow for flow drawn off before it, so the alarm does not sound in normal running. (15 minutes)
- **40 minutes** (counts). The valve choices, wiring list, tuning and drawing are sound and complete. But the panel builder would program three instructions exactly as written, and they would upset the product, block a recovery step and cause false alarms.
  - Correct the formula that makes up lagging KOH after a rate change: convert pounds per minute to gallons per minute, or the correction is about 12 times too strong. (10 minutes)
  - Rewrite trip 6 so it is active only during normal feeding, or is bypassed during low-pH correction; otherwise it stops the small KOH pump the operator needs. (20 minutes)
  - Correct the recirculation meter's normal reading to about 65 gpm and lower its alarm and matching start check, so the alarm does not sound in normal running. (10 minutes)
- **45 minutes**. The drawing, valve choices, wiring list and controller settings are complete and sound. But the panel builder programs directly from this, and three written instructions would misbehave in the plant. Each is a short, local correction.
  - Correct the formula that makes up lagging KOH after a rate change; it mixes pounds and gallons, so the programmed correction would be about 12 times too strong. (10 minutes)
  - Change the feed-failure trip so it does not stop the small KOH pump when the operator runs it alone to fix low pH, and state when it is active. (20 minutes)
  - Correct the recirculation meter's normal reading and lower its low-flow alarm, checking the matching start-up condition, so it does not sound during normal running. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The formula that makes up lagging KOH after a rate change mixes units: it adds pounds per minute to a setpoint in gallons per minute. Programmed as written, the correction is about 12 times too strong. It must be divided by 8.34 x specific gravity. *(does not work)*
2. The low-pH fix tells the operator to run the small KOH pump alone but bypasses only trip 8. Trip 6, as written, acts whenever the other feed pumps are stopped or valves shut, so it would stop that pump. Trip 6 needs an arming condition or bypass. *(does not work)*
3. The recirculation meter is said to read 75 gpm normally, with a low alarm at 65. It sits after the product and pH sample take-offs, so it reads about 65 or less at normal and full rate. The alarm would sound in normal running. *(fact or figure)*

Slips that would do no harm:

1. On the drawing, the limit switches on the four shutoff valves lack the number 6 showing they start trip 6, although the drawing says only trip 9 is left unmarked. The workbook does state the link. *(layout or craft)*

The verdict: A thorough, well-sourced control design: valve sizes, feed ratios, tuning and instrument choices all check out. Three items need fixing before programming: a KOH make-up formula with mismatched units, a trip that blocks the low-pH fix, and a recirculation alarm set at normal flow.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives the panel builder every item on his list, with sound valve picks, tuning worked from the pilot data, and reasons for each choice. | It answers every item on the panel builder's list with traceable numbers, and spots that varying KOH strength is the real threat to pH. | It answers every item on the panel builder's list, with valve sizing and controller tuning properly worked from the quote, lab and pilot data. |
| What holds it back | Some control details would misbehave as written: a unit mix-up in the KOH catch-up formula, a trip blocking the low-pH fix, and a nuisance flow alarm. | The KOH payback formula mixes pounds and gallons, so a programmer following it literally would make the correction about twelve times too strong. | The KOH catch-up formula mixes pounds per minute with gallons per minute, so programmed as written it corrects about twelve times too hard. |
| Why this grade | The drawing and workbook cover everything requested and avoid the traps in the source data. Three control details need correcting, but each is a quick fix, and most engineers would hand in less with similar slips. | Valves, controller settings, wiring counts and trips are complete and well reasoned, beyond what most would deliver. One formula, one trip bypass and one alarm setting need correcting before programming, but each is a quick fix. | The drawing, valves, wiring list, tuning and trips are complete and mostly right, and it avoids the traps in the source files. One formula, one trip bypass and one alarm setting need correcting before programming. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Mass balance at 3,000 / 6,000 / 6,600 lb/h redone from DB-201 and LR-26-014: acid, KOH, trim and water flows match, and match pilot run P-04 x 30
- Step tests refitted independently: dead times, time constants and gains agree (pH about 2.9/34 min, strength 3.5/28.7, temperature 1.12/7.2). Lambda gains 1.58 / 6.4 / 5.6 confirmed
- Step data sheet compared with the pilot logger file: all 351 + 351 + 781 rows identical
- Valve dP, Cv and percent open checked for all cases, including the TV-207 installed slope: correct
- Trim table compared with Q60718 for 11 of 13 trims, including every trim chosen: matches
- Valve order total \$9,700 and panel total \$32,160: correct
- I/O count 13 AI, 6 AO, 19 DI, 10 DO and the one extra DI card: correct
- pH temperature correction and density-to-percent formulas checked against lab sheets 2 and 3: correct
- pH upset simulation rebuilt with the lab titration curve: the 0.2%, 0.5% and 1% ratio-error ranges and times out of window reproduce
- Level and temperature trip timings recalculated: correct
- Units of each Math step traced: step 6 does not convert to the units of the setpoint it is added to
- Heel correction walked through against the trip table: the pH-low case conflicts with trip 6
- P&ID read at high zoom against PFD-201 and the trip table: lines, tags and fail positions agree; the trip 6 mark is missing on the XV limit switches

Inspector 2:

- Recalculated all valve cases (flow, dP, Cv, percent open) from DB-201 and Q60718: all five trims, the percent-open figures, the choking check and the \$9,700 total agree.
- Refitted ST-1, ST-2 and ST-3 independently: gain, dead time and time constant agree. The lambda tuning (1.5/34, 6.0/28, 5.5/7.2) is right for the AQ-2641 PID form, and controller actions are correct.
- Compared every copied step-test data point with the pilot file: no differences.
- Simulated the pH loop on the lab titration curve: the 0.2%, 0.5% and 1% ratio-error results are close to the Tuning sheet.
- Checked acid, KOH, trim and water ratios against run P-04 x 30, plus the pH-temperature and density-to-percent formulas against LR-26-014: all good.
- Checked the units of each formula in Math section C: step 6 (shortfall payback) does not convert to the setpoint's units.
- Counted I/O: 13 AI, 6 AO, 19 DI, 10 DO. One DI card at \$310 gives \$32,160, which is correct.
- Checked level and temperature alarm timings by volume and heat balance: correct.
- Checked the FT-209 normal value and alarm against the flow balance around P-203: they do not fit.
- Traced the P&ID against PFD-201 and the workbook: lines, equipment and valve tags match. Trip 6 marks are missing at the shutoff valve limit switches.
- Read the start, stop and heel-correction steps against the trip table: they conflict with trip 6 as written.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KOH ratio: titration reaches pH 10.5 (77 F) at 2.0639 lb of 45.1% KOH per lb acid, so 2.0639 x 45.1/assay = about 2.068 at 45.0%. Main KOH runs in ratio to acid at 98% of that (about 2.027 lb/lb). pH loop moves only the trim pump P-204, about 0 to 4% of the total, normal 2% (about 6.3 gph at 6,000 lb/h; 4% is 12.6 gph, or 13.8 gph at 6,600, inside the 15 gph pump). Trim demand should scale with acid flow.
   - The work **agrees**
2. Flows at 6,000 lb/h product: acid about 1,841 lb/h (3.54 gpm), main KOH about 3,732 lb/h (5.14 gpm), water about 350 lb/h (0.70 gpm; about 160 to 440 lb/h over the rate range and KOH assays 44.7 to 45.6%), product 9.5 gpm, cooling water 45.7 gpm. Max is 1.1x (cooling water 55.3 gpm), min is half (cooling water 15.9, or 9.3 in winter).
   - The work **agrees**
3. Inline pH setpoint is about 10.16 at 130 F, equal to 10.5 at 77 F (shift about -0.34). The release window 10.0 to 11.0 at 77 F is about 9.67 to 10.66 inline, so alarms should fall inside that.
   - The work **agrees**
4. Density to strength from the lab table: roughly wt% = -173.3 + 172.1 x SG + 0.0517 x T(F), or an equivalent fit; target 50.0 wt% is SG about 1.258 at 130 F. Any correct fit should return the table near 50% within about 0.15 wt%.
   - The work **agrees**
5. Required Cv at min/normal/max rate (valve dP = supply - end - static - loss x flow squared): acid 0.32/0.67/0.75; main KOH 0.55/1.19/1.34; water 0.05/0.095/0.105 (up to about 0.12 for strong KOH); product 1.15/2.5/2.85; cooling water 3.0/10.0/13.5 (winter 1.7). Sensible trims: acid GV-20 (53/72/75% open), or GV-12 (66/85/88%); KOH GV-30 (57/76/79%); water LF-030 (53/71/73%) or LF-020; product GV-75 (52/72/75%) or GV-50; cooling water GV-300 (41/72/80%, winter 27%). Feeds fail closed, cooling water fails open.
   - The work **agrees**
6. Step-test models, about +/-20% by fitting method: pH gain 6.2 to 6.4 pH per 1% trim, dead time about 2.9 min, time constant about 33 min; strength gain about -0.247 wt% per lb/h water on the pilot (-0.0082 per lb/h on the plant), dead time about 3.6 min, time constant about 28 min; temperature gain about -10.3 F/gpm on the pilot (-0.34 F/gpm on the plant), dead time about 1.1 min, time constant about 7.2 min. Flow-based gains must be divided by 30.
   - The work **agrees**
7. Lambda tuning with lambda = 3 x dead time, Kc = tau/(K x 4 x dead time), reset = tau: pH Kc about 0.46% trim per pH, which is about 1.6 %/% for 0-14 pH and 0-4% trim (0.8 for a 7-14 span), reset about 33 min; strength about 235 lb/h water per wt%, which is about 7.8 %/% for 40-60 wt% and 0-600 lb/h (3.9 for 45-55 wt%), reset about 28 min; temperature about 4.7 gpm per F, reset about 7 min, with %/% depending on span and valve or cascade output (about 7 to 8 for a 0-200 F span straight to GV-300). Gains must be converted with the spans actually chosen.
   - The work **agrees**
8. Design choices the pilot points to: Coriolis (not magmeter) on acid; tank temperature measured in the N-201 thermowell so it still reads with P-203 stopped; non-contact or density-independent level; double-junction high-pH probe. Loss of recirculation must stop acid, main KOH, trim and water, since the tank heats about 4.5 F/min (13 F in 3 min in P-07). High-high temperature trip must sit well under 170 F, high-high level under the 66 in. overflow, low-low level at or above 12 in. Loss of acid or KOH flow stops the other feed. Analog points should fit the 16 AI and 8 AO quoted; discrete inputs may exceed 16 if every limit switch is wired, which means one added card at \$310.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
