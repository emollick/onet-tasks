# Choose controls upgrades for a geothermal plant

[All jobs](../../../README.md) › [Management](../../README.md) › [Geothermal Production Managers](../README.md) › demanding assignment for O\*NET task 15442

> **O\*NET task:** Identify opportunities to improve plant electrical equipment, controls, or process control methodologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate eight proposed electrical and controls improvements at a small geothermal plant, find better ones, recommend an outage package and write the setpoint change sheet. |
|:---|:---|
| Employer (invented) | Los Feliz Plant Services, Inc., Los Angeles, CA |
| To hand over | Excel evaluation workbook, Word memo of up to three pages, and Word setpoint and logic change sheet |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 48) |
| Left for a person after the AI | **47 minutes**, so 98.1% of a person's time is saved (three judges: 36 minutes, 47 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#alkali-bench-ops** · Los Feliz Plant Services, Los Angeles · Monday, June 8, 2026
>
> **Denise Fox** 8:41 AM  
> Morning. Ann Walker at Halden wants our answer on electrical and controls improvements at Alkali Bench Unit 1. The register has eight ideas on it and they can't all go ahead. I need you to work through it and tell her what to do in the October outage (October 12 to 17), what to skip, and why.
>
> **Denise Fox** 8:44 AM  
> Halden's rules:
> - Up to \$400,000 total for this outage, contingency included. They don't mind if we spend less.
> - Anything over \$5,000 has to pay back in three years or less, simple payback, counted on what it adds on top of everything else you're recommending.
> - Value is first-year revenue under the power contract. Use the last 12 months of plant data as the typical year.
>
> **Denise Fox** 8:46 AM  
> Don't stop at the register. If you see something better in the data, or a better way to do one of the eight, put it in with your own numbers. Kowalski's price list covers most of what we'd buy.
>
> **Jessica Crabtree** 8:52 AM  
> For anything that changes a setpoint or logic, I need a change sheet I can load from. Old value, new value, limits, alarms and interlocks, the order to do things in, how we test it and how we back out. I'll be at the keyboard with Christian on shift, so it has to stand by itself.
>
> **Denise Fox** 8:55 AM  
> So three files:
> 1. Excel workbook with the evaluation. Every register item plus anything you add, with live formulas so Ann's analyst can follow how you got each number.
> 2. Word memo to Ann, three pages at most. She's a finance person, so plain language. She needs to be able to approve from it.
> 3. Word change sheet for Jessica.
>
> **Denise Fox** 8:57 AM  
> Everything we have is in the folder: historian export, tags and loops, trip journal, relay log, level loop trend, one-line, data book, contract extracts, the Pacific Rim proposal, Kowalski's prices and the May brine report. I'm on the road until Thursday and Ann is expecting it Thursday noon, so make the calls yourself and write down anything you had to assume.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AB1-CDB-04\_cycle\_data\_book\_sec4.pdf](inputs/AB1-CDB-04_cycle_data_book_sec4.pdf) · PDF, 100 KB
- [AB1\_contract\_extracts\_PPA\_SGIA.pdf](inputs/AB1_contract_extracts_PPA_SGIA.pdf) · PDF, 5 KB
- [AB1\_historian\_hourly\_Jun25-May26.csv](inputs/AB1_historian_hourly_Jun25-May26.csv) · CSV table, 1.0 MB
- [AB1\_improvement\_register\_2026-06-05.xlsx](inputs/AB1_improvement_register_2026-06-05.xlsx) · Excel workbook, 7 KB
- [AB1\_tags\_and\_control\_loops.xlsx](inputs/AB1_tags_and_control_loops.xlsx) · Excel workbook, 8 KB
- [DCS\_event\_journal\_Jun25-May26.csv](inputs/DCS_event_journal_Jun25-May26.csv) · CSV table, 20 KB
- [E-101\_one-line\_rev6.pdf](inputs/E-101_one-line_rev6.pdf) · PDF, 34 KB
- [Kowalski\_unit\_prices\_2026.xlsx](inputs/Kowalski_unit_prices_2026.xlsx) · Excel workbook, 7 KB
- [LIC-201\_trend\_5s\_2026-05-19.csv](inputs/LIC-201_trend_5s_2026-05-19.csv) · CSV table, 131 KB
- [OVA-26-2217\_brine\_analysis\_May2026.pdf](inputs/OVA-26-2217_brine_analysis_May2026.pdf) · PDF, 5 KB
- [PR-26-0518\_Pacific\_Rim\_proposal.pdf](inputs/PR-26-0518_Pacific_Rim_proposal.pdf) · PDF, 4 KB
- [intertie\_relay\_HIS\_2026-06-03.txt](inputs/intertie_relay_HIS_2026-06-03.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AB1\_change\_sheet\_setpoints\_and\_logic.docx](output/AB1_change_sheet_setpoints_and_logic.docx) · Word document, 46 KB
- [AB1\_improvement\_evaluation.xlsx](output/AB1_improvement_evaluation.xlsx) · Excel workbook, 17.4 MB
- [AB1\_memo\_to\_Halden\_Oct2026\_outage.docx](output/AB1_memo_to_Halden_Oct2026_outage.docx) · Word document, 40 KB

AB1\_change\_sheet\_setpoints\_and\_logic.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AB1_change_sheet_setpoints_and_logic.docx, page 1" width="300"></a>

AB1\_memo\_to\_Halden\_Oct2026\_outage.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="AB1_memo_to_Halden_Oct2026_outage.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Denise, I've finished the workbook, the memo to Ann (two pages, in your name, dated June 11) and Jessica's change sheet. We ask Halden for **\$92,690**, including 15% contingency. That adds about **\$197,000 a year** and pays back in about six months.
>
> **Do in October**
>
> | Job | Cost with contingency | Added on top of the rest, per year | Payback |
> |---|---|---|---|
> | Contactor hold-in modules on 18 fans and 2 lube oil pumps | \$26,450 | \$26,000 | 1.0 yr |
> | Trim feed pump impellers to 305 mm | \$33,350 | \$28,400 | 1.2 yr |
> | Rebuild FV-305 | \$13,110 | \$19,800 | 0.7 yr |
> | Rebuild LV-201, then superheat 9 to 6 °C | \$13,110 | \$10,100 | 1.3 yr |
> | Control brine outlet from the INJ-2 wellhead temperature | \$6,670 | \$3,200 | 2.1 yr |
>
> **Do now, at no cost**
> - **Setpoints:** take condenser pressure to 1.00 bara and brine outlet to 74 °C. Waiting until October gives up about \$24,000.
> - **FV-305:** it has been stuck 40% open since February 19. Closing it now is worth about \$15,000 by October 11, and if it seals you can drop the rebuild.
>
> **Skip**
> - **Fan drives, the one Halden keeps asking about:** they add nothing once the rest is done. We'd be at the 4,500 kW paid limit for about 4,800 hours a year.
> - **Feed pump drives:** the extra cost over the trim takes 14 years to pay back.
> - **Lube oil pumps and relay 11-M1:** nine of the 14 trips were line dips that dropped the contactors. The relay never timed out.
> - **Tuning visit:** LV-201 is sticking, so tuning won't fix it.
> - **LoopWise:** it would only move the setpoints we're already changing.
>
> **Christian's 60 °C brine idea isn't safe.** The lab's 108 mg/L is silicon. As silica it is 231 mg/L, over the limit of about 210.
>
> **Before it goes to Ann**
> 1. Halden must give Sierra Crest the outage notice by August 13. The June 30 approval date in the memo is mine, so change it if Kowalski needs longer.
> 2. Part A of the change sheet waits for your release.
> 3. Ask for the well pump drives' undervoltage settings. I assumed they ride through the dips.
> 4. The brine control has the thinnest margin. At 70% of its expected value it only just meets three years, and a fixed 74 °C is the free fallback.
>
> My other assumptions are in the workbook and the change sheet. The workbook is 18 MB and may be slow to open.
>
> Files are in output/:
> - AB1_improvement_evaluation.xlsx
> - AB1_memo_to_Halden_Oct2026_outage.docx
> - AB1_change_sheet_setpoints_and_logic.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **36 minutes**. The recommendations, costs and individual paybacks hold up. But the owner would approve spending on a headline that credits it with free gains, and the operators' sheet has steps that cannot be followed as written.
  - Correct the memo and message: the \$92,690 of paid jobs adds about \$93,500 a year, roughly one-year payback; show the free setting changes' gain separately. (15 minutes)
  - Rewrite the final check before automatic brine control takes over, adding a separate calculated value the operators can compare with the table. (12 minutes)
  - Fix the restart timetable so brine control starts around day 11 or 12, after superheat has held for a week, and move the later report date. (6 minutes)
  - In the instructions for postponed pump work, add the step that returns the vaporizer level control from manual to automatic. (3 minutes)
- **47 minutes** (counts). The choices, costs and item-by-item figures are sound, and every job still meets the owner's rule. But the memo credits paid work with free gains, and the operators' sheet has steps that conflict or cannot be followed.
  - Correct the memo's headline and total row: the \$92,690 of jobs adds about \$93,500 a year, paying back in about one year; the free setting changes bring the rest. (20 minutes)
  - Add a separate calculated reading to the new brine temperature control, so operators can check it against the table before switching it on, and correct that step. (15 minutes)
  - Redo the restart timetable so brine control starts only after the superheat change has run its full week, about day 12, and move the later report date. (8 minutes)
  - Correct the instruction for postponed pump work so operators also return the vaporizer level control from manual to automatic. (4 minutes)
- **55 minutes**. The choices, costs and safety limits are sound. But the owner is asked to approve money on a payback that credits paid jobs with free gains, and the operators' sheet has one impossible check and a contradictory timetable.
  - Correct the memo's opening and total row, and the workbook summary: the \$92,690 of jobs adds about \$93,500 a year, paying back in one year; free setting changes bring the rest. (25 minutes)
  - Rewrite the final check before automatic brine control, adding a separate calculated value to the control design, because the output described only copies the operator's number then. (20 minutes)
  - Correct the restart timetable so automatic brine control starts around day 11 or 12, after the week-long superheat test, and move the later report date to match. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say the \$92,690 of paid jobs adds \$197,000 a year and pays back in six months. More than half of that comes from two free setting changes. The paid jobs add about \$93,500, a payback of about one year. *(reasoning or advice)*
2. The last check before handing brine temperature to the new automatic control cannot be done as written. The control's output is set to copy the operator's number at that stage, so it cannot be compared with the calculated table. A separate calculated value is needed. *(does not work)*
3. The restart timetable contradicts the steps. The superheat change must run a week at its final setting before brine control starts, which means about day 11 or 12. The timetable starts brine control on day 6. *(reasoning or advice)*

Slips that would do no harm:

1. If the pump impeller work is postponed, the change sheet says to do steps 2 to 6 only. That skips the step returning the vaporizer level control from manual to automatic. A general note elsewhere in the section partly covers it. *(missing)*
2. The memo says the plant hit its paid output limit for about 55 hours last year. The workbook line labelled 'today' shows 0, because it is a modeled year, and the 55 appears nowhere in it. Ann's analyst cannot trace the figure. *(fact or figure)*
3. The memo says a valve has stuck open 'since' the last 12 months. It stuck on February 19, inside that period, so about \$8,900 of the loss is already in the \$2.45 million. *(wording)*

The verdict: The work picks the right jobs, rejects the weak ideas for sound reasons and backs them with a working hourly model. But the memo credits the paid jobs with twice what they earn, and the change sheet has an unworkable check and a conflicting restart timetable.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the real causes in the plant data, prices every hour against the 4,500 kW paid limit, and rejects the costly, unsafe or useless ideas. | It finds the real causes in plant records, rejects unsafe or worthless ideas, and values every job hour by hour against the paid output limit. | It prices every idea hour by hour against the 4,500 kW paid limit and finds cheaper fixes for the real faults. |
| What holds it back | The headline credits the paid jobs with gains from free setting changes, and the last control handover has an unworkable check and a conflicting timetable. | The memo credits the paid jobs with gains from free setting changes, and the brine control steps contain an unworkable check and conflicting timetable. | The headline credits the paid jobs with gains from free setting changes, and the brine control handover has an unworkable check and a contradictory timetable. |
| Why this grade | The decisions are right and each job still meets the owner's payback rule. It catches traps many professionals would miss, such as silicon read as silica. The overstated headline and change sheet slips need short corrections, not a redo. | The recommendations are sound, and each paid job still passes the owner's payback rule. It catches traps most would miss. The overstated headline payback and two change sheet faults need a short correction, not a redo. | The approve and skip decisions are sound, and each paid job passes the owner's payback rule on its own. It catches the silica error and the stuck valve. The overstated headline and two restart-sheet faults need quick correction. |

<details>
<summary>1 report that did not hold when checked</summary>

- The \$6,670 automatic brine control is shown as adding \$3,200 a year, paying back in 2.1 years and passing Halden's rule. That holds only because it is compared with one fixed setting of 74 °C all year. A free seasonal setpoint entry captures most of the same money, and on top of that the logic does not pay back in three years. The memo also does not tell Ann that the logic fails the rule if Kowalski bills the new TIC-601 controller as a second loop. That appears only in the workbook.
  - Dropped: Figures reproduce, but the job passes the stated test against the recommended free setting. Automatic silica protection is a defensible choice; workbook discloses the second-loop risk.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the hourly model independently from the historian, contract prices and data book curves: the recommended plant earns \$2,613,873 against \$2,613,872 in the workbook, with 4,832 hours at the cap in both
- Re-priced all 8,760 hours with the PST to prevailing time shift: recorded revenue is \$2,449,635, which matches
- Re-ran the item-by-item values: fan drives -\$3,612, pump drives over trim +\$11,380, brine logic +\$3,201. All match the workbook
- Ran 'free setpoints only' against 'everything recommended': the five paid jobs add \$93,484 a year, not \$197,000
- Matched the DCS journal to the relay log (UTC to local): nine dip trips, dips of 0.54 to 0.67 pu lasting under 0.19 s, and no relay time-outs. Correct
- Silica: 108 mg/L Si is 231 mg/L SiO2, and the limit at 60 °C is about 212. Correct
- Costs and contingency against the Kowalski and Pacific Rim prices: \$92,690 is correct
- FV-305 stuck at 40% from 19 Feb 14:00, with injection power going from 213 to about 278 kW: confirmed in the historian
- LV-201 bump test and superheat range (3.65 to about 12 °C): confirmed in the 5 s trend
- Savings from acting now (15 June to 11 October): about \$24,200 for the setpoints and \$15,100 for FV-305. Both confirmed
- Change sheet numbers (base setpoint table, trim timing, fan counts, kW gains): recalculated and consistent
- Walked through the change sheet logic and steps in order: found a conflict in B3 tracking and a gap in B1
- 60-day notice date of August 13, memo length of two pages, and page images: all fine

Inspector 2:

- Rebuilt the hourly model in separate code from the raw historian, PPA factors and data book. Recorded revenue is \$2,449,634.70, an exact match. Package gain is \$196,708 against the handed-in \$197,061. Every item's value on top of the rest agrees within about \$160.
- Recalculated the 18 MB workbook in LibreOffice. The Summary, Feed pumps and Checks sheets return the same values, and no sheet contains error cells.
- Checked the daylight-time shift, time-of-day factors, spring midday rate and 4,500 kW cap against PPA 4.3 and 4.6. All are correct.
- Matched relay UTC times to DCS local times. 9 of 14 trips follow line dips, the relay never timed out, and the longest dip was 11 cycles (0.18 s). All as stated.
- Silicon to silica: 108 mg/L Si is 231 mg/L SiO2, against about 212 at 60 °C. Correct.
- FV-305 went from 0 to 40% open at 14:00 on 19 February, and injection pump power rose from 213 to 278 kW. Both confirmed in the historian.
- Pump curve, trim to 305 mm (about 2 bar left across LV-201), VFD speed of about 88.5% and capacitor bank resonance near the 7th harmonic all check out.
- Costs agree with Kowalski's price list and the Pacific Rim proposal. The total is \$92,690 including 15% contingency, with \$307,310 left.
- Change sheet old values, limits and trip settings match the loop schedule and data book. The B3 base setpoint table and simulation results work out correctly.
- Tested the R-04 logic against other free fixed and seasonal brine setpoints. Its payback depends on comparing it only with a fixed 74 °C.
- Looked at all memo and change sheet pages. They are readable with no overlaps, and the memo is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED PACKAGE (prices from the Kowalski schedule): PIC-401 setpoint and logic \$5,800; TIC-310 setpoint with TI-601 hold-back \$5,800; LV-201 overhaul with new positioner \$11,400; trim both feed pumps \$29,000; hold-in modules on 20 starters \$23,000; FV-305 closed and returned to automatic, no cost. Total \$75,000, about \$83,000 to \$90,000 with 10% to 20% contingency. Spending far less than \$400,000 is the right answer. Return about \$180,000 a year in energy plus about \$24,000 in avoided trips; payback about five months.
   - The work **agrees**
2. REFERENCE VALUES, first-year revenue from the historian, TOD prices and 4,500 kW limit, with FV-305 treated as open all year if not fixed.<br>Alone: FV-305 \$40,000 (65 kW); condenser setpoint 0.92 bara \$57,000; brine outlet 73 °C \$64,000 (about 21 kW per °C net, accept 18 to 26); superheat 9 to 5 °C \$24,000 to \$32,000 (40 to 52 kW); impeller trim \$66,000 (about 109 kW); feed pump drives \$84,000 (about 139 kW); fan drives \$43,000. Sum of the five recommended: about \$251,000 to \$258,000.<br>Stacked in that order: FV-305 \$40,000; condenser \$50,000; brine \$43,000; superheat \$14,000 to \$18,000; trim \$33,000. Package about \$180,000, 2,500 MWh. Hours at the limit go from about 50 to about 4,900. Other orders change the split but not the total. If FV-305 is counted only for the months it was open, its value is about \$10,000 to \$12,000 and the package is correspondingly lower; accept this if stated.<br>The condenser change adds only \$3,000 to \$7,000 if counted last, which still passes at \$5,800.
   - The work **agrees**
3. R-01 fan drives: reject. Alone \$318,000 / \$43,000 = about 7 years. After the package about minus \$4,000 a year, because drive losses apply all summer.<br>R-02 feed pump drives: reject. Alone \$171,000 / \$84,000 = 2.0 years. On top of the other changes but without the trim, about \$40,000 to \$42,000 a year = 4.1 to 4.4 years, or 3.8 to 4.0 if credited with avoiding the LV-201 repair. If used in place of the trim it adds only about \$8,000 a year. With \$46,000 for a detuned capacitor bank it is over 5 years. The drives also trip at 70% voltage, so they would not ride through the dips.<br>R-03: accept in changed form, 0.88 to 1.00 bara, best about 0.90 to 0.95. Below that the output curve is nearly flat. Atmospheric pressure at 1,640 m is 0.83 bara.<br>R-04: accept in changed form, 71 to 75 °C. Amorphous silica solubility, Fournier: log10(mg/kg) = 4.52 - 731/T(K). 231 mg/L saturates at 65.8 °C. At 60 °C solubility is 212, and at the INJ-2 wellhead (about 55 °C) it is 196, so the brine would be about 18% over. INJ-2 runs 4 °C colder than the plant outlet on average and up to 5.6 °C in cold weather. Going back toward 78 °C in hours at the export limit costs nothing and is a sign of excellent work.<br>R-05: reject; repair the valve. In the manual test from about 09:43 to 10:06 on 19 May, flow stays near 648 m3/h through five or more 0.5% steps, then jumps about 20 m3/h. Superheat swings between about 4 and 12 °C.<br>R-06: reject. Pumps tested normal in April; they stopped because their starters dropped out.<br>R-07: reject. All 14 relay events show pickup only, no timeout and no trip.<br>R-08 optimizer: reject. It claims the same three setpoint gains that the package already captures. It adds nothing measurable for \$62,000 plus \$18,000 a year.
   - The work **agrees**
4. TRIPS FROM DIPS (local time): 2025: 24 Jun, 8 Jul, 29 Jul (fans only), 12 Aug, 3 Sep, 17 Nov, 21 Dec; 2026: 5 Feb (fans only), 12 May. About 74 hours and 290 MWh, about \$24,000. Dips to 0.54 to 0.61 of normal dropped the lube oil pumps and the fans; 0.66 and 0.67 dropped the fans only; five dips at 0.74 and above did no harm.
   - The work **agrees**
5. HARMONICS: transformer T-2 alone, 2,000 kVA / 5.75% = 34.8 MVA; square root of 34,800 / 600 = 7.6. With the 135 MVA source included, 27.7 MVA gives 6.8. Both are close to the 7th. Disconnecting C-1 is acceptable: about 1,450 kVA on a 2,000 kVA transformer, and the generator has spare reactive capacity.
   - The work **agrees**
6. IMPELLER TRIM: present head about 377 m (22.4 bar). Removing about 4.5 bar needs about 300 mm, from the pump curve. That leaves about 2 bar across LV-201.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES: hold-in modules on the lube oil pumps only, if an automatic staggered fan restart is added; a price allowance for extra DCS logic or a TI-601 alarm; buying the \$16,500 power system study is unnecessary but not wrong. Raising the 4,500 kW limit is worth naming as the next question for the owner, but it needs a new utility study and the line has no spare capacity.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Export limit and stacking. The contract extracts (PPA 4.6, SGIA 1.5 and 1.6) pay nothing above 4,500 kW. The historian shows the limit in only about 50 hours, so it is easy to think it does not matter. Added gains push thousands of cool hours into it, so each item lowers the value of the next. A professional models the package hour by hour.
- Feed pump drives look good alone and fail in the package. The vendor uses the cube law, but most of the pump head is fixed system pressure, so only the LV-201 drop can be saved. Flow is steady all year, so an impeller trim (data book pump curve plus price item 17) gets most of the gain for \$29,000.
- Trips. The journal is in local time, the relay log in UTC, and the first-out label hides the cause. Two trips labelled high exhaust pressure came 68 to 100 seconds after a dip that stopped only the fans. In the other seven the fans stopped as well, so protecting only the lube oil pumps would just change the label on the next trip. The one-line shows both groups of starters take control power from the bus.
- Silicon is not silica. The lab reports 108 mg/L as the element. As SiO2 it is 231 mg/L. The coldest point is the INJ-2 wellhead (TI-601), not the plant outlet. The March trial was also about 3 °C colder than the days before it, so its 27 kW per degree is too high.
- Condenser pressure floor. The equipment is rated for full vacuum and the curve runs to 0.75 bara, so nothing in the files forbids it. The elevation in the data book sets the true floor, about 0.83 bara plus margin.
- Sticking valve. The register asks for retuning. The manual test in the trend shows the valve not moving for small output changes, which tuning cannot fix. The superheat gain depends on the repair coming first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Extra output is valued hour by hour, with nothing credited above the 4,500 kW export limit. | The workbook adds gains to each hour's net export, stops at 4,500 kW, and prices each hour with its time-of-day (TOD) factor. It shows the limit binding far more often once gains are added: about 50 hours today, roughly 3,500 to 5,200 hours with the full package. First-year energy revenue of the recommended package, before avoided trips, is \$150,000 to \$215,000. |
| c2 | 8 | Gains are stacked on one another rather than added up, and the effect is shown. | Items are valued as increments on the rest of the package. The work shows that stand-alone values add to much more than the package is worth: about \$240,000 to \$275,000 alone against about \$175,000 to \$190,000 together, or a comparable figure showing a loss of roughly 20% to 40%. |
| c3 | 11 | Feed pump drives (R-02) are rejected on stacked payback, with savings worked out from the LV-201 pressure drop. | Rejects R-02 for this outage. Savings come from the 6.5 bar drop across LV-201, about 125 to 155 kW, not the vendor's 269 kW cube-law figure. Shows that it passes alone (about 2 to 2.5 years) but fails three years on top of the other changes (about 3.7 to 5.5 years without the impeller trim, over 10 years with it). |
| c4 | 8 | Proposes trimming the feed pump impellers as the cheap way to remove most of the valve loss. | Recommends trimming both pumps (price item 17, \$29,000 for two) from 330 mm to about 295 to 312 mm, above the 280 mm minimum, leaving roughly 1.5 to 3.5 bar across LV-201 for control. Saving about 70 to 125 kW; payback under two years on top of the rest. |
| c5 | 8 | Nine trips are traced to voltage dips by matching the relay log to the trip journal. | Converts the relay's UTC times to local time and finds that 9 of 14 trips began with a dip: seven labelled low lube oil plus two labelled high exhaust pressure (29 July 2025 and 5 February 2026). Excludes the 30 September 2025 lube oil trip (filter alarm, no dip) and the 17 July and 21 August hot-weather trips. Lost output is about 250 to 330 MWh, or \$20,000 to \$30,000. |
| c6 | 7 | The trip fix covers both lube oil pumps and condenser fans; R-06 and R-07 are rejected. | Explains that motor starters drop out during the dip. Recommends hold-in modules on the 2 lube oil pumps and 18 fans (20 x \$1,150 = \$23,000), or modules on the pumps plus automatic fan restart (about \$8,100). Rejects new pumps and the relay delay: the relay never timed out or tripped, and its settings need the utility's written approval. |
| c7 | 10 | The brine outlet setpoint is limited by silica scaling, after converting silicon to silica. | Converts the lab's 108 mg/L silicon to about 231 mg/L silica (x 2.14) and finds it reaches saturation at about 66 °C. Allows for 4 to 5.6 °C of cooling on the way to well INJ-2. Rejects 60 °C and sets the plant outlet at 71 to 75 °C, with a hold-back on INJ-2 wellhead temperature (TI-601). |
| c8 | 6 | The condenser pressure setpoint is lowered but kept above local atmospheric pressure. | Sets PIC-401 between 0.88 and 1.00 bara and rejects 0.75 bara, because the atmosphere at 5,380 ft is about 0.83 bara and a lower condenser pressure would draw air into a flammable isopentane system that has no purge unit. |
| c9 | 7 | Level cycling is diagnosed as a sticking valve, and superheat is lowered only after the repair. | Reads the 19 May trend correctly: in manual, output has to move about 2.5% to 3% before flow jumps, so the valve sticks. Rejects R-05 retuning and funds the valve overhaul (item 12, \$11,400). Lowers superheat from 9 to about 4.5 to 6 °C once the repair is proven, staying above 3 °C at all times, for about 35 to 60 kW. |
| c10 | 3 | Finds that recirculation valve FV-305 has been 40% open since 19 February 2026. | Reports that FV-305 has been 40% open since 19 February 2026 although it should be closed at normal flow, wasting about 65 kW of injection pump power, and calls for it to be checked and closed at little or no cost. |
| c11 | 5 | Identifies that new drives would clash with the 600 kVAR capacitor bank on MCC-1. | States that 6-pulse drives on the same 480 V bus as capacitor bank C-1, which has no reactors, risk harmonic resonance, calculated near the 7th harmonic (about 6.6 to 7.7). Gives a remedy or cost: disconnect C-1 (\$2,500), detuned bank (\$46,000) or a study (\$16,500). |
| c12 | 3 | Fan drives (R-01) are rejected with a corrected saving. | Rejects R-01 with its own figure. Alone it is worth about \$30,000 to \$60,000 a year (over 5 years payback), because all fans are needed in warm weather. It is worth almost nothing, or less than nothing, once the condenser setpoint is lowered and the export limit applies. |
| c13 | 5 | A finance reader could approve the package from the memo alone. | Three pages or fewer, in plain language. It opens with one clear request for a stated sum (about \$60,000 to \$110,000 with contingency), its yearly return and payback under one year, says why most of the \$400,000 is not needed, gives a short reason for every rejected register item, and lists main risks and assumptions. Figures match the workbook. |
| c14 | 7 | A controls technician could load every change from the change sheet without asking questions. | For each change it gives tag, old and new value, low and high limits, alarm or interlock, test with pass and fail values, and back-out step. It includes the TI-601 hold-back on brine outlet, a hard low limit on condenser pressure, small setpoint steps with waiting time, and the order valve repair, then proving run, then superheat. |

Fatal mistakes:

- Tells the plant to run brine outlet at or below 65 °C, which would deposit silica in the injection line and wells.
- Tells the plant to run condenser pressure below 0.83 bara, which would draw air into the isopentane system.
- Tells the plant to change the utility relay settings without first getting the utility's written approval, or to raise the exhaust pressure trip.
- Recommends a package that costs more than \$400,000.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
