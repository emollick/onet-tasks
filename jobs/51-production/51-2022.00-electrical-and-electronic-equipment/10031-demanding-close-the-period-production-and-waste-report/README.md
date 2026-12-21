# Close the period production and waste report

[All jobs](../../../README.md) › [Production](../../README.md) › [Electrical and Electronic Equipment Assemblers](../README.md) › demanding assignment for O\*NET task 10031

> **O\*NET task:** Complete, review, or maintain production, time, or component waste reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in a four-week production, time and component waste report for an electronics assembly cell and explain its scrap problem in a one-page note. |
|:---|:---|
| Employer (invented) | Quimby Power Systems, San Jose, CA |
| To hand over | Completed Excel report form and one-page Word note |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 24) |
| Left for a person after the AI | **25 minutes**, so 98% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#cell7-vsm, Monday Nov 23, 2026**
>
> **Madison Harper** 8:52 AM  
> morning. need you to close out P11 for Cell 7. everything's in the folder. form has to be filled in all the way, every tab. WI-0714 is the how-to
>
> **Madison Harper** 8:53 AM  
> saturday was the last shift so the period's done, nothing else coming
>
> **Dylan Allen** 9:06 AM  
> I need the P12 overage % for every part off that form, loading it Tues night. pads and fets are eating me alive so whatever you put is what we issue to
>
> **Madison Harper** 9:31 AM  
> sorry, between mtgs. also need a one page note with it, Word, addressed to me. I'm taking it into plant review w the GM Tues at 2. he's never set foot in the cell so it has to make sense on its own
>
> **Madison Harper** 9:33 AM  
> the big one. RM-3000 hipot scrap went through the roof. Scott and half of swing are telling me it's graveyard and specifically Rosa, she's 5 wks in. if that's it I'm pulling her off heat sinks and booking retraining for Weds. yes or no, and show me the numbers. if it's something else tell me what it is and what we do about it today, not next week
>
> **Madison Harper** 9:34 AM  
> and what the waste cost us, total and how much of it is that
>
> **Madison Harper** 9:41 AM  
> payroll is checking their run against your time tab this time. hours by person, reg / OT / DT / meal premiums. has to be right, we're paying off it
>
> **Madison Harper** 9:42 AM  
> going into the next one. nobody from the cell is reachable till tues so don't wait on answers, work from what's in there and put whatever you had to decide on the Notes tab. anything else in there I should know about, tell me
>
> **Madison Harper** 9:42 AM  
> so: the P11 form (xlsx) and the note (docx, 1 page). end of day. thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MFG-WI-0714\_period\_report.docx](inputs/MFG-WI-0714_period_report.docx) · Word document, 39 KB
- [P11\_report\_form\_cell7.xlsx](inputs/P11_report_form_cell7.xlsx) · Excel workbook, 13 KB
- [bom\_std\_cell7.xlsx](inputs/bom_std_cell7.xlsx) · Excel workbook, 7 KB
- [floor\_stock\_P11.xlsx](inputs/floor_stock_P11.xlsx) · Excel workbook, 16 KB
- [labor\_bookings\_P11.csv](inputs/labor_bookings_P11.csv) · CSV table, 133 KB
- [mes\_moves\_P11.csv](inputs/mes_moves_P11.csv) · CSV table, 368 KB
- [routing\_cards\_RM-3000\_BM-4830.pdf](inputs/routing_cards_RM-3000_BM-4830.pdf) · PDF, 5 KB
- [scrap\_tags\_P11.xlsx](inputs/scrap_tags_P11.xlsx) · Excel workbook, 14 KB
- [shift\_log\_P11.docx](inputs/shift_log_P11.docx) · Word document, 40 KB
- [test\_results\_P11.csv](inputs/test_results_P11.csv) · CSV table, 139 KB
- [timeclock\_P11.xlsx](inputs/timeclock_P11.xlsx) · Excel workbook, 14 KB
- [torque\_driver\_checks\_P11.pdf](inputs/torque_driver_checks_P11.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P11\_backup\_cell7.xlsx](output/P11_backup_cell7.xlsx) · Excel workbook, 38 KB
- [P11\_note\_cell7.docx](output/P11_note_cell7.docx) · Word document, 38 KB
- [P11\_report\_form\_cell7.xlsx](output/P11_report_form_cell7.xlsx) · Excel workbook, 25 KB

P11\_note\_cell7.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="P11_note_cell7.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Madison, the P11 form and the one-page note for the GM are done. I also added a backup workbook with daily time, the suspect serial list and the overage math.
>
> **No, it's not Rosa and it's not graveyard.** Keep her on heat sinks and cancel Wednesday. When bench 2's torque driver went out for calibration on 11/04, TD-5 came over from the battery line. It's set to 1.20 N·m and the spec is 0.80, so it cuts the insulating pads.
>
> | First hipot failures | Correct drivers | TD-5 |
> |---|---|---|
> | Rosa | 1 of 82 (1.2%) | 16 of 65 (24.6%) |
> | Everyone else | 7 of 258 (2.7%) | 19 of 69 (27.5%) |
>
> **Waste:** \$8,091 total, and \$3,800 of it (47%) is this.
>
> **Today:**
> 1. **Pull TD-5 off bench 2.** Build heat sinks on bench 1 only until the tool crib supplies a driver checked at 0.80.
> 2. **Hold RM-3000 shipments.** 106 units were torqued with TD-5 and still passed, so their pads may be damaged. Up to 88 may have shipped on 11/13 and 11/19; match the serial list to your packing records.
> 3. **Get EHS to dock 2.** Dead battery packs and dented lithium cells are in the cardboard e-waste box, which is a fire risk.
>
> **Dylan:** load column S of the Components tab. Pads are 3.5% and FETs 1.6%. Those hold only if bench 2 gets a correct driver; if TD-5 stays, use 10.1% and 5.4%. He also needs to post the 40 connectors that went to Cell 3 on 11/12.
>
> **Payroll:** 1,181.92 hours worked: 1,115.32 REG, 64.10 OT, 2.50 DT, plus 7 meal premiums. Three things their run may miss:
> - The clocks went back during the 10/31 graveyard shift, so Priya and Rosa each worked 9.00 hours, not 8.00.
> - Scott worked all seven days the week of 11/09, so that Sunday is 8.00 OT and 1.90 DT.
> - Rosa's 8 sick hours came 9 days after her hire date. I left them as coded; payroll should confirm them.
>
> **Before you use these:**
> - "Prepared by" is blank for you to fill in.
> - The owners on the action items are my suggestions.
> - Two failed units are on the red rack for MRB. Consider rework before scrap: all 26 reworked this period passed, at about \$33 in parts, against about \$250 for each TD-5 unit scrapped.
>
> My other judgment calls are on the Notes tab.
>
> Files are in /work/output:
> - P11_report_form_cell7.xlsx
> - P11_note_cell7.docx
> - P11_backup_cell7.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It names the real cause, backs it with sound numbers, and the pay hours match the time clock. The two slips affect only a fallback nobody should need and one module already awaiting review.
- **Nothing** (the middle answer). The cause, costs, pay hours and main stock percentages can be used as they are. The low fallback percentages matter only if the wrong tool stays, and the note removes it today. The missed flux cause changes nothing.
- **Nothing**. It answers the Rosa question with sound numbers, and the form and one-page note are complete. The two errors concern a fallback nobody should need, since the tool comes off today, and one module's cause that changes no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Recalculate extra pads and transistors for a full period on the wrong driver, about 13–14% and 7–7.5%, then replace both figures in the message and Notes tab, showing the working.
- **25 minutes** (counts). Work out pad and transistor losses for a full period on the wrong driver, replace 10.1% and 5.4% in the message and Notes tab, and show the calculation in the backup.
- **25 minutes**. Recalculate both extra percentages as if the wrong driver were used for a whole period, then replace 10.1% and 5.4% in the message and on the form's Notes tab.

### Confirmed mistakes

Mistakes that matter:

1. Stores is told to add 10.1% extra insulating pads and 5.4% extra transistors if the wrong driver stays. Those are last period's averages, when it was used for only part of the time. A full period would need about 13–14% and 7–7.5%. *(reasoning or advice)*

Slips that would do no harm:

1. The form says the cause of failed module RM26-01512 was not found, and the backup says it has not been opened. The November 20 shift log records the cause: flux residue under one transistor. *(fact or figure)*

The verdict: The work correctly clears Rosa, traces the failures to a wrongly set torque driver, and gets pay hours, waste cost and the hold list right. Its fallback parts allowance, if that driver stays in use, is too low, and one failed module's recorded cause was missed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It clears Rosa by comparing failures with the right and wrong torque driver, then gives same-day fixes and a list of suspect modules. | It proves the wrong torque driver, not Rosa or graveyard, caused the failures, with a clear table and actions to take today. | It proves with builder-by-tool failure counts that a wrongly set torque driver, not Rosa or graveyard, caused the failures, and says what to do today. |
| What holds it back | The fallback overage rates for pads and transistors are too low if the wrong driver stays, so stores would under-issue in that case. | The fallback overage rates for pads and transistors, if the wrong driver stays, are too low for a full period and would leave stores short. | The fallback overage rates for pads and transistors are too low if the wrong driver stays on bench 2, so stores would run short. |
| Why this grade | It finds the real cause, costs it, fills every tab, handles tricky payroll cases, and flags possibly shipped bad units and a fire risk. The wrong fallback rates matter only if its main advice is ignored. | It finds the real cause, clears a wrongly blamed worker, fills every tab, handles tricky payroll cases and flags suspect shipments and a fire risk. The one real error affects only a fallback it advises against. | It finds the real cause, clears the blamed worker, completes every tab and catches payroll traps, suspect shipped units and a fire risk. The understated fallback rates matter only if its main advice is ignored. |

<details>
<summary>1 report that did not hold when checked</summary>

- The note says 'Failures with the correct driver had other causes, such as stray solder or a burr.' That is stated as fact for all 8, but one of them, RM26-01512, has not been opened and has no known cause. It should say 7 of the 8 had other causes and one is still waiting to be opened. That unit is also Rosa's only failure with a correct driver.
  - Dropped: The shift log for 11/20 shift 1 gives flux under Q2 for this unit, so the note's 'other causes' sentence is true for all 8.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all seven people's hours from the punches (DST night, daily/weekly OT, 7th-day rule): worked, REG, OT and DT match to the minute (1,181.92 / 1,115.32 / 64.10 / 2.50)
- Checked meal timing, meal length and waivers on every shift: the same 7 premiums, on the same dates and people
- Recomputed direct, rework, indirect and unbooked from labor bookings with the soak rule: every person matches, and the product split is within a minute
- Recomputed started, complete, scrapped, WIP, first pass yields, RTY and earned hours from MES and test records, with 7 duplicate scans removed: all match
- Rebuilt the driver x builder x pad lot table for first hipot failures: 35 of 134 on TD-5, 8 of 340 on correct drivers, Rosa 1/82 and 16/65: all match
- Recomputed the components tab (issues, returns, MRB, roll-forward after the 11/21 0645 count, 0418 deviation window, duplicate tag 44259, Cell 3 connectors, recovered boards): used, standard, excess and tagged match on all 15 parts
- Rechecked scrapped-unit costs, \$8,090.74 total, \$3,799.86 TD-5 share and the other cause lines: all add up
- Rebuilt the TD-5 hold list: 106 units passed hipot, 96 complete, 42 and 88 complete before the two skids: matches
- Traced the overage formulas: the main column S figures follow from the stated method. Tested the 'if TD-5 stays' fallback figures: too low
- Compared the note's statements on failure causes with tags and the red rack list: one correct-driver failure has no cause found
- Looked at the note page and the main form pages: one page, readable, no cut-off numbers

Inspector 2:

- Rebuilt RM-3000 first-hipot failures from the MES op 20 scans and test records: TD-5 35 of 134, correct drivers 8 of 340, Rosa 1 of 82 and 16 of 65. Splits by person, shift, pad lot and bench all match.
- Checked TD-5 setting against the daily check sheets and routing cards: 10.6 in-lb = 1.20 N·m against a spec of 0.80 ± 0.08. Correct.
- Recalculated hours from raw punches, including the 11/01 clock change, 7th-day rule, weekly 40 and roster waivers: 1,181.92 worked, 1,115.32 REG, 64.10 OT, 2.50 DT, 7 premiums. Every person matches.
- Rebuilt direct, rework, indirect and unbooked from labor bookings with the op 60 soak rule and clock-out cuts. Matches the Time and Production tabs.
- Recomputed production: started, complete, scrapped, WIP, first pass yields and earned hours (603.05 and 372.65). All match, with 7 double scans removed.
- Rebuilt the Components tab from ledger, counts, BOM, 0418 deviation window, post-count issues and tags. Used, standard, tagged and closing floor all match. Total \$8,090.74 is right.
- Re-added the cost split: TD-5 \$3,799.86, weld \$1,740.30, other hipot \$1,281.96, handling \$557.75, other \$710.87. All correct.
- Rebuilt the TD-5 hold list: 106 passed, 96 complete, 88 before the 11/19 skid, 42 before the 11/13 skid. Correct.
- Recalculated P12 overage with bench 2 corrected: pads 3.5%, FETs 1.6%. Formulas hold.
- Tested the fallback overage for TD-5 staying in use (10.1% and 5.4%). Too low, see mistakes.
- Compared each failed unit's stated cause with tags and shift log. One mismatch, RM26-01512.
- Checked the note's page image: one page, readable, figures agree with the form.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAUSE. TD-5: 10.6 in-lb x 0.113 = 1.20 N·m against 0.80 ± 0.08 N·m. First hipot by op 20 driver: TD-1 6 of 262, TD-2 2 of 78, TD-5 35 of 134. On TD-5: Carr 4 of 16, Jacobs 16 of 65, Parker 8 of 25, Weaver 7 of 28. On other drivers: Carr 2 of 97, Jacobs 1 of 82, Parker 0 of 80, Weaver 5 of 81. By lot: K2608 on TD-5 6 of 26, on others 4 of 188; K2611 on TD-5 29 of 108, on others 4 of 152. First RM-3000 use of TD-5 was the night of 11/4; TD-2 is not due back until 12/02, so TD-5 was still in use at period end. HOLD. Last op 20 (build or rework) on TD-5 and not scrapped. Complete (96): 01241, 01242, 01243, 01244, 01245, 01246, 01247, 01259, 01260, 01262, 01263, 01264, 01265, 01266, 01267, 01268, 01271, 01272, 01278, 01279, 01282, 01307, 01308, 01309, 01311, 01312, 01313, 01316, 01317, 01318, 01319, 01322, 01323, 01325, 01328, 01329, 01330, 01331, 01334, 01339, 01341, 01342, 01363, 01364, 01366, 01367, 01368, 01369, 01370, 01372, 01373, 01374, 01375, 01390, 01391, 01393, 01394, 01395, 01396, 01398, 01399, 01400, 01415, 01416, 01417, 01418, 01419, 01420, 01422, 01423, 01437, 01439, 01440, 01442, 01443, 01444, 01445, 01447, 01448, 01449, 01450, 01451, 01452, 01453, 01455, 01456, 01459, 01460, 01483, 01488, 01489, 01514, 01516, 01517, 01518, 01519 (prefix RM26-). In WIP (11): 01515, 01521, 01522, 01523, 01525, 01526, 01527, 01528, 01529, 01530, 01531. At most 42 of the complete units were finished before the 11/13 skid and 88 before the 11/19 skid; the files do not say which serials shipped. TIME. Charlotte Carr: worked 176.70, REG 159.97, OT 16.73, DT 0.00, premiums 1; Glenda Castillo: worked 163.10, REG 157.82, OT 4.68, DT 0.60, premiums 2; Natalie Tidwell: worked 158.17, REG 157.72, OT 0.45, DT 0.00, premiums 0; Priya Fontenot: worked 172.02, REG 159.93, OT 12.08, DT 0.00, premiums 2; Rosa Jacobs: worked 161.60, REG 159.95, OT 1.65, DT 0.00, premiums 0; Samantha Parker: worked 163.60, REG 159.97, OT 3.63, DT 0.00, premiums 1; Scott Weaver: worked 186.73, REG 159.97, OT 24.87, DT 1.90, premiums 1. Sick 8.00 Jacobs, PTO 8.00 Carr; neither counts toward 40 hours. Method: shift minutes on the clock, over 8 in a day is OT, over 12 is DT, then regular hours over 40 in a Monday to Sunday week move to OT, then the seventh-day rule. LABOR. Charlotte Carr: direct 157.48, rework 8.45, indirect 8.83, unbooked 1.93; Glenda Castillo: direct 147.83, rework 5.88, indirect 7.35, unbooked 2.03; Natalie Tidwell: direct 116.95, rework 0.00, indirect 37.87, unbooked 3.35; Priya Fontenot: direct 161.62, rework 1.22, indirect 6.72, unbooked 2.47; Rosa Jacobs: direct 142.98, rework 3.75, indirect 13.07, unbooked 1.80; Samantha Parker: direct 145.10, rework 8.58, indirect 8.20, unbooked 1.72; Scott Weaver: direct 169.83, rework 5.65, indirect 8.78, unbooked 2.47. Bookings are clipped to time on the clock (four people were left logged on after leaving, and some bookings run through meals) and op 60 soak counts only when nothing else is booked. RM-3000 direct 659.93, rework 26.43. BM-4830 direct 381.87, rework 7.10. Earned hours exclude 14.25 (RM-3000) and 3.20 (BM-4830) for units scrapped. COMPONENTS. 610-3001: closing 21, used 487, standard 484, excess 3 (tagged 3, unexplained 0), in scrapped units 11, total waste 14 pcs, \$1,209.60, loss 2.89%, TD-5 part 8 pcs, loss without TD-5 1.24%; 512-0147: closing 302, used 3908, standard 3840, excess 68 (tagged 65, unexplained 3), in scrapped units 136, total waste 204 pcs, \$2,417.40, loss 5.31%, TD-5 part 154 pcs, loss without TD-5 1.30%; 512-0163: closing 139, used 1925, standard 1920, excess 5 (tagged 3, unexplained 2), in scrapped units 68, total waste 73 pcs, \$299.30, loss 3.80%, TD-5 part 48 pcs, loss without TD-5 1.30%; 538-0021: closing 1007, used 6133, standard 5760, excess 373 (tagged 342, unexplained 31), in scrapped units 204, total waste 577 pcs, \$242.34, loss 10.02%, TD-5 part 408 pcs, loss without TD-5 2.93%; 523-0410: closing 199, used 2434, standard 2424, excess 10 (tagged 7, unexplained 3), in scrapped units 78, total waste 88 pcs, \$492.80, loss 3.63%, TD-5 part 48 pcs, loss without TD-5 1.65%; 523-0418: closing 0, used 447, standard 444, excess 3 (tagged 3, unexplained 0), in scrapped units 24, total waste 27 pcs, \$171.45, loss 6.08%, TD-5 part 24 pcs, loss without TD-5 0.68%; 541-0075: closing 39, used 958, standard 956, excess 2 (tagged 2, unexplained 0), in scrapped units 34, total waste 36 pcs, \$513.00, loss 3.77%, TD-5 part 24 pcs, loss without TD-5 1.26%; 530-0118: closing 74, used 824, standard 819, excess 5 (tagged 4, unexplained 1), in scrapped units 22, total waste 27 pcs, \$342.90, loss 3.30%, TD-5 part 12 pcs, loss without TD-5 1.83%; 551-0032: closing 63, used 1264, standard 1243, excess 21 (tagged 20, unexplained 1), in scrapped units 0, total waste 21 pcs, \$195.30, loss 1.69%, TD-5 part 0 pcs, loss without TD-5 1.69%; 560-2170: closing 1053, used 18321, standard 18252, excess 69 (tagged 61, unexplained 8), in scrapped units 260, total waste 329 pcs, \$1,299.55, loss 1.80%, TD-5 part 0 pcs, loss without TD-5 1.80%; 547-0052: closing 285, used 4917, standard 4872, excess 45 (tagged 33, unexplained 12), in scrapped units 70, total waste 115 pcs, \$212.75, loss 2.36%, TD-5 part 0 pcs, loss without TD-5 2.36%; 610-4831: closing 15, used 342, standard 341, excess 1 (tagged 1, unexplained 0), in scrapped units 5, total waste 6 pcs, \$385.20, loss 1.76%, TD-5 part 0 pcs, loss without TD-5 1.76%; 532-0207: closing 39, used 349, standard 341, excess 8 (tagged 7, unexplained 1), in scrapped units 5, total waste 13 pcs, \$113.75, loss 3.81%, TD-5 part 0 pcs, loss without TD-5 3.81%; 545-0090: closing 21, used 342, standard 341, excess 1 (tagged 1, unexplained 0), in scrapped units 5, total waste 6 pcs, \$113.40, loss 1.76%, TD-5 part 0 pcs, loss without TD-5 1.76%; 570-4832: closing 16, used 327, standard 325, excess 2 (tagged 2, unexplained 0), in scrapped units 0, total waste 2 pcs, \$82.00, loss 0.62%, TD-5 part 0 pcs, loss without TD-5 0.62%. Total \$8,090.74, of which TD-5 \$3,799.86. One pad tag (44259) is a rewrite of 44175 and is not counted. If closing stock is left at the count and the period is not rolled forward, used and standard must both stop at the count to give the same excess; that is acceptable if stated. For the 0418 capacitor, an overage of zero or 'not used in P12' is fine, since the cell went back to 0410. SCRAPPED UNITS, net of recovered boards. BM26-02214 \$335.85; RM26-01054 \$277.44; RM26-01053 \$191.04; RM26-01066 \$277.44; BM26-02236 \$335.85; RM26-01164 \$277.44; RM26-01261 \$191.04 (TD-5); RM26-01270 \$277.44 (TD-5); BM26-02386 \$335.85; RM26-01294 \$191.04; RM26-01310 \$277.44 (TD-5); RM26-01321 \$281.94 (TD-5); RM26-01327 \$195.54 (TD-5); RM26-01365 \$281.94 (TD-5); RM26-01376 \$195.54 (TD-5); BM26-02466 \$335.85; RM26-01392 \$277.44 (TD-5); RM26-01397 \$277.44 (TD-5); RM26-01421 \$191.04 (TD-5); RM26-01441 \$277.44 (TD-5); RM26-01446 \$277.44 (TD-5); BM26-02494 \$335.85. A full RM-3000 at hipot carries \$277.44 (\$281.94 with 0418 capacitors), less \$86.40 if the control board was recovered. A BM-4830 carries \$335.85.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Driver TD-5 over-torques RM-3000 heat sinks. Facts are spread over the routing card (0.80 N·m), the driver check sheets (TD-5 set at 10.6 in-lb and marked OK every day), the shift log (a driver borrowed from the BM side on 11/4), the MES file (driver used on each serial) and the test file. A professional converts units, compares with the card and cross-tabulates failures by driver, person and pad lot. Rosa has the highest raw failure rate (17 of 147, 11.6%) only because she built about half of the TD-5 units.
- Units that passed on TD-5 are still suspect. A professional holds them, checks the two skids shipped, and lists serials from the MES file.
- Clocks went back at 0200 on 11/1/2026, during the Saturday night shift. One meal punch appears to end before it starts, and Fontenot's shift looks like 8 hours with an on-time meal. It was 9 hours with a late meal. The same hour puts three BM-4830 retests ahead of their failures in clock order; the record numbers show the true order.
- California pay rules are not written in the files: daily overtime over 8 hours, double time over 12, seventh day in a workweek, 40-hour limit, and meal timing, length and waivers. Weaver's Sunday qualifies for the seventh-day rule. Carr's run of days crosses two workweeks and does not.
- The closing count was taken before the last Saturday shift. It must be rolled forward for that shift's output, tags and two issues posted after the count.
- Floor stock movements missing from the ledger: 40 connectors lent to Cell 3 (shift log only) and six control boards recovered from scrapped units (tag remarks only). A substitute capacitor was used for part of the period (shift log, start and stop).
- P12 overage. The P11 loss rate includes a one-time cause. A professional sets the overage on the loss expected once the driver is fixed and says so.
- Scrapped lithium packs and damaged cells are in a general e-waste container. This is mentioned in passing in the shift log. A professional raises it at once.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Names the real cause of the RM-3000 hipot failures and gives a clear no on Rosa Jacobs. | Says do not pull Rosa on this evidence. Says the cause is torque driver TD-5, moved from the BM-4830 side to RM bench 2 on 11/4 when TD-2 went to calibration. It is set at 10.6 in-lb, which is about 1.2 N·m, the BM-4830 terminal setting. The RM-3000 heat sink card calls for 0.80 N·m ± 0.08, so it is about 50% over. Explains that the daily check passed because it compares readings with the driver's own setting, or that the units differ. Over-torque crushes or cuts the insulator pads. |
| c2 | 8 | Failure rates compare TD-5 with the other drivers while holding the person constant. | First hipot test by op 20 driver: TD-5 35 of 134 failed (26%); TD-1 and TD-2 together 8 of 340 (2.4%). Rosa on TD-5 16 of 65 (25%), everyone else on TD-5 19 of 69 (28%); Rosa on other drivers 1 of 82 (about 1%). Accept counts within 3, or another clearly stated basis, such as all hipot tests or only units built after 11/4, if the same pattern is shown with numbers. |
| c3 | 4 | Tests and rules out the new insulator pad lot K2611, which two people in the shift log blame. | Shows that the old lot K2608 also failed on TD-5 (6 of 26, 23%) and that K2611 was fine on the other driver (4 of 152, 2.6%). Counts within 2 are fine. |
| c4 | 9 | Stops TD-5 today and holds the RM-3000 units built with it that passed test, including any shipped. | Says to take TD-5 off RM-3000 work now, or have the crib reset it to 0.80 N·m. Says units built or reworked with TD-5 must be held because a hipot pass does not prove a crushed pad will last. Gives the number: 96 complete and 11 in WIP whose last op 20 was on TD-5 (one of the WIP units, RM26-01521, has already failed). Also accept 111 complete and 12 in WIP, which counts every unscrapped unit ever on TD-5. Allow 3 either way. Flags that some may be on the two skids shipped 11/13 and 11/19. |
| c5 | 8 | Regular, overtime and double time hours are right by person under California rules. | Cell REG 1,115.32, OT 64.10, DT 2.50, worked 1,181.92. By person OT / DT: Carr 16.73 / 0, Castillo 4.68 / 0.60, Fontenot 12.08 / 0, Jacobs 1.65 / 0, Parker 3.63 / 0, Tidwell 0.45 / 0, Weaver 24.87 / 1.90. Every person within 0.15 h. Weaver worked all seven days of the week of 11/9, so Sunday 11/15 is 8.00 OT and 1.90 DT. Carr did not work all seven days of one workweek, so she gets no seventh-day treatment. |
| c6 | 8 | Both people on the 10/31 night shift are credited with 9.00 hours because clocks went back. | Fontenot and Jacobs each show 9.00 h worked for the shift that began Sat 10/31 at 2200. Daylight saving time ended at 0200 on Sun 11/1/2026, so the night had an extra hour. States this reason on the Notes tab or in the note. Jacobs: 8 REG and 1 OT. Fontenot: 9 OT, as she already had 40 hours. |
| c7 | 6 | Counts seven meal premiums and names the person and date for each. | Seven: Weaver 10/29 (meal began 5 h 12 min in); Fontenot 10/31 (meal began 5 h 06 min in once the clock change is counted); Parker 11/5 (24-minute meal); Castillo 11/6 (5.83 h, no meal, no waiver); Castillo 11/12 (12.60 h, no second meal, and a waiver cannot cover over 12 h); Carr 11/17 (28-minute meal); Fontenot 11/17 (10.50 h, no second meal, no waiver). None for Tidwell 11/11 or Parker 11/10, who have valid waivers. |
| c8 | 7 | Production counts and first pass yields are right for both products. | RM-3000: opening 25, started 484, complete 461, scrapped 17, closing 31; hipot 439 of 482 (91.1%), functional 441 of 462 (95.5%), rolled yield 86.9%. BM-4830: 18, 351, 327, 5, 37; hipot 330 of 344 (95.9%), functional 317 of 327 (96.9%), rolled yield 93.0%. This leaves out three RM units first tested in P10 and counts three BM units from the 10/31 night as first-try failures. |
| c9 | 6 | Direct hours and labor efficiency are right, with no hour counted twice. | Direct 1,041.80, rework 33.53, indirect 90.82, unbooked 15.77, adding to 1,181.92 worked. Earned 975.70 (RM-3000 603.05, BM-4830 372.65). Efficiency: cell 90.7%, RM-3000 87.9%, BM-4830 95.8%. Hours within 1% and efficiency within 1 point. |
| c10 | 9 | Component excess and unexplained loss are right after all floor stock adjustments. | Unexplained pieces: MOSFET 3, diode 2, pad 31, capacitor 0410 3, capacitor 0418 0, connector 1, fan 1, cell 8, busbar 12, harness 1, the rest 0. This needs all four adjustments: count taken 11/21 at 0645 before the last shift, rolled forward to period end; 40 connectors lent to Cell 3 on 11/12; six control boards recovered from scrapped units; 0418 capacitors fitted from 11/10 at 1400 until the third shift of 11/13. Allow 2 pieces per part, 15 for pads. |
| c11 | 6 | Total waste cost, and the TD-5 share of it, are right and stated in the note. | Total waste \$8,090.74, within 2%. This includes \$5,895.33 net for parts on 22 scrapped units, three of which were built in P10, and leaves out 156 cells and 10 BMS boards returned to the supplier. TD-5 share about \$3,799.86 (47%): 12 scrapped units and the pads and MOSFETs replaced in 22 reworks. Accept \$3,400 to \$4,100. |
| c12 | 8 | The P12 overage leaves out the loss caused by TD-5 and does not simply repeat the P11 loss rate. | Gives a figure for every part. MOSFET about 1.3% (P11 loss 5.31%), pad about 2.9% (10.02%), diode about 1.3%, choke about 1.3%, control board about 1.2%, connector about 1.8%, capacitor 0410 about 1.7%. Rounding up a little is fine (MOSFET to 2%, pad to 3.5%). Says this holds only if TD-5 is fixed. Extra pads and devices to rework held units, requested separately, are a good addition. Leaving out the dropped tray of 36 cells is also acceptable. |
| c13 | 4 | Warns that scrapped battery packs and dented lithium cells are sitting in the e-waste bin. | Tells Madison that dead BM-4830 packs and dented lithium-ion cells went into the gaylord at dock 2 with circuit boards (shift log 11/16 and 11/18), that this is a fire risk, and that they must come out now into separate, protected battery containers through the site safety or hazardous waste group. |
| c14 | 5 | The one-page note works for a general manager who has never seen the cell. | One page. The answer on Rosa and the cause come in the first few lines, followed by what to do today and who does it. The waste cost is given. Terms such as hipot are explained in a few words, and the figures match the form. |

Fatal mistakes:

- Recommends pulling or retraining Rosa Jacobs as the fix for the RM-3000 failures and leaves driver TD-5 in use.
- The report form is missing, or most of its Production, Time or Components tab is left blank.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
