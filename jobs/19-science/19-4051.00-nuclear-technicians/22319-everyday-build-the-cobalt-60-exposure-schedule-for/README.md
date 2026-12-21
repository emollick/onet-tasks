# Build the Cobalt-60 exposure schedule for valve parts

[All jobs](../../../README.md) › [Science](../../README.md) › [Nuclear Technicians](../README.md) › everyday assignment for O\*NET task 22319

> **O\*NET task:** Calculate equipment operating factors, such as radiation times, dosages, temperatures, gamma intensities, or pressures, using standard formulas and conversion tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate gamma exposure times for seven lots of nuclear valve parts and schedule every load, turn and pull around an irradiation cell's calendar. |
|:---|:---|
| Employer (invented) | Reedy River Gamma Laboratory, Inc., Greenville, SC |
| To hand over | Excel workbook with calculation sheet and cell run sheet |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **15 minutes**, so 97.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 20 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **1** |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Hoffman, Tugaloo Valve & Controls, Inc.  
> **To:** Aaron Friedman, a.friedman@reedyrivergamma.com  
> **Cc:** Dennis Medina, d.medina@reedyrivergamma.com  
> **Date:** Tuesday, November 10, 2026, 9:42 AM  
> **Subject:** Job 26-124, exposure schedule for TP-2611 Rev. 2
>
> Mr. Friedman,
>
> Test plan TP-2611 Rev. 2 is attached. It is final, and the shelf positions are the ones Mr. Medina and I agreed on. Seven lots arrive at your dock on Friday.
>
> I need the exposure schedule for the whole job, Phase I and Phase II, as one Excel workbook in the form your OP-07 Rev. 6 calls for: the calculation sheet and the cell run sheet. Work from your current dose map, DM-26-02, and from the Cell 1 calendar Mr. Medina keeps.
>
> Please note the following.
>
> 1. Leave the formulas live. I recalculate every line before I sign, and I will not accept pasted values.
> 2. State hours as source-up hours. The schedule for our last job gave clock hours in one column and I had to send it back.
> 3. Give dose in Mrad, air equivalent, at all three planes, with the turn taken where you have actually scheduled it.
> 4. Every turn and pull must fall at a time your people can really enter the cell. Thanksgiving week needs care.
> 5. The run sheet must be fit to hand to the operator as it stands.
>
> The last lot has to be out of the cell by 17:00 on Tuesday, December 1. Our truck is booked for the 4th and I will not move it.
>
> Send me the workbook by 3:00 PM on Thursday, November 12. Mr. Price and I will review it on Friday. Nothing is to be loaded on Monday until you have our written acceptance.
>
> Michelle Hoffman  
> Equipment Qualification Engineer  
> Tugaloo Valve & Controls, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cell1\_Calendar\_Nov-Dec\_2026.xlsx](inputs/Cell1_Calendar_Nov-Dec_2026.xlsx) · Excel workbook, 8 KB
- [DM-26-02\_Cell1\_Dose\_Map.xlsx](inputs/DM-26-02_Cell1_Dose_Map.xlsx) · Excel workbook, 15 KB
- [OP-07\_Rev6\_Exposure\_Time\_and\_Scheduling.pdf](inputs/OP-07_Rev6_Exposure_Time_and_Scheduling.pdf) · PDF, 7 KB
- [TP-2611\_Rev2\_Gamma\_Test\_Plan.docx](inputs/TP-2611_Rev2_Gamma_Test_Plan.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Job\_26-124\_Exposure\_Schedule.xlsx](output/Job_26-124_Exposure_Schedule.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Hoffman,
>
> Attached is the exposure schedule for Job 26-124 as one Excel workbook: the calculation sheet (Part A), the cell run sheet (Part B), and a Constants sheet with sources and entry checks. All 13 lot-phase lines meet your dose, dose-rate and turn limits. The last lot is out of the cell at 09:45 on Saturday, November 28, three days ahead of your limit.
>
> **Results**
> - **Dose:** The lowest plane is 106.5 % of required dose (lot 6 Phase I, lot 4 Phase II), against a target of 105.2 %. The highest plane is 118.4 % (lot 3 Phase II), against your 120 % limit.
> - **Dose rate:** Phase I peaks at 0.13 Mrad/h. Phase II runs from 0.23 to 0.77 Mrad/h.
> - **Hours:** Every hour figure is source-up time.
> - **Thanksgiving week:** No entry falls on November 26 or 27. Only lot 2 is in the cell then. It is turned Monday the 23rd at 18:15 and pulled Saturday the 28th at 09:00.
>
> **Formulas**  
> Only source data, entry numbers and added entry times are typed in (blue). Everything else is a live formula. I checked the minimum hours, turn points and doses against a separate calculation, and they agree.
>
> **Mr. Medina: entries to book**  
> The schedule needs seven added 45-minute entries. I found no workable schedule with six.
>
> | Date | Source down |
> |---|---|
> | Tue 11/17 | 07:00 and 18:15 |
> | Wed 11/18 | 18:15 |
> | Thu 11/19 | 08:45 |
> | Sat 11/21 | 10:00 |
> | Mon 11/23 | 18:15 |
> | Sat 11/28 | 09:00 |
>
> **Before you accept**
> 1. **Can the laboratory confirm that lots standing in front of others do not matter?** The dose map was made with empty shelves, and OP-07 has no correction for this, so none is taken. Lot 5 on B2 stands directly behind lot 2's steel flanges on A2 from November 19. Any real loss there would come out of the margin. I recommend that Mr. Medina and Dosimetry settle this before loading, and that lot 5 have a reference dosimeter.
> 2. **Do you accept a meter tolerance of ±0.50 h?** OP-07 gives the operator no figure, so this one is my proposal. Part A shows every line still passes with all readings off by that much. Beyond it, the run sheet tells the operator to leave your lots alone and call Operations.
> 3. **Lots 1 and 6 wait outside the cell between phases.** Lot 6 waits from Wednesday the 18th at 07:00, and lot 1 from 18:15 that day. Both go back in on Thursday morning. Your plan sets no limit on this time.
>
> The prepared, checked and accepted lines are blank for signature. The run sheet opens with a hold: nothing is loaded until your written acceptance is on file.
>
> Files are in output/:
> - Job_26-124_Exposure_Schedule.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Doses, hours and entry times agree with the test plan, dose map, procedure and cell calendar. Formulas are live and recalculate identically, every limit is met, the last lot leaves November 28, and the operator sheet is usable.
- **Nothing** (counts). An independent recalculation matched every dose and hour reading. All lots stay within their limits, every cell entry falls in staffed hours, the last lot leaves November 28, formulas are live, and the operator's sheet is clear.
- **Nothing**. Every lot gets its required dose within the limits. All cell entries fall in staffed hours and the last lot leaves November 28. Formulas are live, hours are source-up hours, and the operator sheet is clear.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule is sound: every dose, turn, dose rate and cell entry meets the limits, and the last lot is out on November 28, ahead of the December 1 deadline. Formulas are live, and the operator's run sheet is clear and usable. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | Every lot's dose, turn and pull is calculated with live formulas from a run sheet that fits staffed hours, holidays and source-down periods. | Every lot meets dose, rate and turn limits at real, staffed entry times, with live formulas and a one-page run sheet the operator can use. | Every dose, meter reading and entry time recalculates correctly from live formulas, and all 13 lines meet the limits even with a meter-reading tolerance applied. |
| What holds it back | The calculation sheet runs to 46 columns, and seven added cell entries is on the high side when the procedure says keep them few. | The calculation sheet is 46 columns wide and prints small across three pages, and some lots run close to the 120 percent ceiling. | The calculation sheet runs to 46 columns in small print, and seven added cell entries is not obviously the fewest possible. |
| Why this grade | All 13 exposures meet the dose, rate and turn limits, the last lot is out three days early, and the operator sheet is ready to use. It also tests timing errors, which most professionals would skip. | The doses, corrections and meter readings are right, and Thanksgiving week is handled properly. The job finishes three days early. It also tests each line against meter error, which most technicians would not do. | My independent recalculation matched every dose and meter reading. The schedule avoids the Thanksgiving closure, finishes three days early, keeps formulas live and gives the operator a clear one-page run sheet. Few professionals would check tolerances this thoroughly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Doses, hours and entry times follow the procedure, plan and calendar; formulas are live and the run sheet is clear. The message already asks the laboratory to settle shadowing before loading, though it names only lot 5.
- **Nothing** (the middle answer). Doses, hours and entry times follow the plan, procedure and calendar, with live formulas and a clear operator sheet. The message omits lot 6 from its shielding example, but already asks the laboratory to settle that question before loading.
- **Nothing**. Doses, hours and entry times follow the procedure, dose map and calendar, with live formulas and a clear operator sheet. The message already asks the laboratory to settle shadowing before loading, so omitting lot 6 by name changes little.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Rewrite the shadowing warning in the message to name lot 6, behind lot 2's steel in Phase I with about 1% spare, as first to get a check dosimeter, then lot 5.
- **15 minutes** (counts). Rewrite the message's shadowing warning to name lot 6 first, behind lot 2's steel throughout Phase I with about 1% spare dose, and recommend its check dosimeter ahead of lot 5's.
- **20 minutes**. Compare spare dose for lots standing behind others, then rewrite the message's warning to name lot 6 first, with its 1% margin and a check dosimeter, ahead of lot 5.

### Confirmed mistakes

Mistakes that matter:

1. The message warns that lot 2's steel may shadow lot 5 and advises a check dosimeter only there. Lot 6 sits behind the same steel throughout Phase I with far less spare dose (about 1%, against 8%), so it should be named and monitored first. *(reasoning or advice)*

The verdict: The schedule is sound: doses, hours, entry times and meter readings check out, formulas are live, and the job finishes three days early. The covering message, however, points the shadowing warning at lot 5 and overlooks lot 6, the lot likeliest to fall short.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 13 exposure lines meet every dose, rate and turn limit, using live formulas and entries that fit staffed hours, including Thanksgiving week. | Every lot meets dose, rate and turn limits at real entry times, with fully live formulas and correct source-up hours throughout. | Every dose, meter reading and turn point recalculates correctly from live formulas, and every entry falls when staff can really enter the cell. |
| What holds it back | The shadowing warning names only lot 5 and misses lot 6, which sits behind the same steel with almost no spare dose. | The shadowing warning names only lot 5 and misses lot 6, which sits behind the same steel with almost no spare dose. | The shadowing warning names only lot 5 and misses lot 6, which sits behind the same steel in Phase I with about 1% to spare. |
| Why this grade | The schedule is correct, recalculates live, respects the calendar and gives the operator a usable run sheet. It also tests meter error. The incomplete shadowing warning matters, but the customer is told to settle that issue before loading. | The schedule works, recalculates live, avoids the holiday closures and finishes three days early. The run sheet is usable as it stands. The missed lot 6 warning matters, but most professionals would not raise shadowing at all. | My independent recalculation matched all 13 lines. The schedule meets every limit, finishes three days early and gives operators a usable run sheet. The incomplete shadowing warning matters, but most professionals would not raise shadowing at all. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 42 mapped plane rates from the DM-26-02 dosimeter readings: they match the Constants sheet.
- Recomputed all 13 lot-phase lines independently (decay at midpoint, air/water ratio, plate factors, turn applied): hours, turn shares and three-plane doses match Part A.
- Checked the 105.2 % target, the 120 % cap, the dose-rate limits and the 45-55 % turn window: every line passes.
- Checked the ±0.50 h meter-tolerance columns: the formulas are right and every line still passes.
- Rebuilt the meter readings for all 14 source-down periods (0.00 to 270.75 h): they match, and the no-work periods on 11/20 and 11/25 are listed.
- Compared every entry with the Cell 1 calendar: all are in staffed hours and on the quarter hour, none falls on the holiday or a Sunday, and A3 is free before lot 4 moves in.
- Searched for a schedule with fewer added entries using a constraint solver: seven is feasible and six is infeasible, so the message's claim holds.
- Recalculated the workbook in LibreOffice: no errors. Moving an added entry time changed the meter, dose and pass/fail results correctly.
- Checked lot quantities, serials, shelves, required doses and plate thicknesses against TP-2611 Rev. 2: they match.
- Viewed the Part A and Part B page images and two of the three Constants pages: they are complete, with no overlaps and with blank space for the operator's actuals.
- Checked the shelf geometry behind the message's warning about lots standing in front of others: the exposed lot with the least margin is not named.

Inspector 2:

- Rebuilt all 13 lot-phase lines in separate code from the raw dosimeter readings, half-life, air/water ratio, Table 2 factors and calendar. Rates, minimum hours, turn shares, doses at three planes, percentages and limit rates all match Part A.
- Dose map values, lot data, serials, plate thicknesses, required doses, shelves, transmission factors (lot 5 interpolated to 0.88) and calendar rows on the Constants sheet match the source files.
- Meter readings recomputed from source-up time with every booked and added down period subtracted: 0.00 to 270.75 h, all 14 correct.
- All entries fall in staffed hours and on the quarter hour. None falls on Sunday or on 11/26-27. A3 is used only after job 26-119 leaves. Last lot is out Sat 11/28 at 09:45, before the limit.
- Checked the claim that six added entries will not work by working through the dose and turn windows for each lot by hand. Phase I needs four added entries, lots 1 and 4 in Phase II need Saturday and Monday evening, and lot 2 needs Sat 11/28, so seven is the minimum.
- Worst-case columns for the 0.50 h meter tolerance: the algebra is right and every line still passes.
- Changed one added entry time (11/23 from 18:15 to 17:00) and recalculated. Hours, doses and checks updated, and lot 4 Phase II correctly went to NO. The formulas are live.
- Run sheet work entries agree with Part A, the two no-work periods are listed, and there is space for actual times, meter readings and initials.
- Page images: no cut-off or overlapping text that hides content.
- Message figures (106.5 %, 118.4 %, 0.13, 0.23 to 0.77 Mrad/h, entry table, waiting lots) agree with the workbook.
- Checked the shelf-shadowing caveat against shelf distances and offsets in the dose map: it misses the most exposed lot (see mistake).

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The workbook correctly calculates all 13 lot-phase exposures, keeps formulas live, shows source-up hours and air-equivalent doses at all three planes, and the 14-entry run sheet fits the calendar and deadline.
- **Muse Ember (Meta): nothing**. Workbook is live-formula, complete for both phases, all doses, rates, turns and entry times meet the test plan, dose map and cell calendar, with last lot out well before the limit. It can be accepted and handed to the operator as it stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rate conversion: decay from 12:00 May 12 to the Nov 16, 2026 load is 0.5^(188/1925.28) = 0.9346; water to air is 0.02666/0.02965 = 0.8992; divide kGy by 10 for Mrad. Transmission: lot 2 = 0.84 (1/2 in. steel), lot 4 = 0.985 (1/8 in. Al), lot 5 = 0.88 (3/8 in. steel, interpolated; 0.8806 if done in mm), other lots 1.00.
   - The work **agrees**
2. Target dose = required x 1.052 at every plane (5.2 % uncertainty): 5.786 Mrad for 5.5, 2.314 for 2.2, 23.14 for 22, 34.72 for 33, 57.86 for 55, 115.72 for 110. The center plane governs the minimum time. Ceiling is 1.20 x required at any plane.
   - The work **agrees**
3. Phase I minimum source-up hours at equal time per side (about +/-0.2 h): lot 1 50.5; lot 2 60.1; lot 3 61.5; lot 4 62.0; lot 5 48.1; lot 6 42.7; lot 7 50.7.
   - The work **agrees**
4. Phase II minimum source-up hours (about +/-0.5 h, shifting slightly with start date through decay): lot 1 99.7; lot 2 195.3; lot 3 85.1; lot 4 101.2; lot 5 118.1; lot 6 86.1.
   - The work **agrees**
5. All dose-rate limits are met. Highest Phase I plane is lot 1 front at 0.128 Mrad/h (limit 0.20). Highest Phase II plane is lot 2 front at 0.773 Mrad/h (limit 1.00). Lowest Phase II plane is lot 6 rear at 0.231 Mrad/h (limit 0.20).
   - The work **agrees**
6. The schedule must satisfy: entries only Mon-Fri 06:00-20:00 and Sat 08:00-14:00, none on Nov 26, 27 or Sundays; each turn at 45-55 % of source-up hours; all planes between 105.2 % and 120 % of required; every booked source-down period, including other jobs and the 6 h hoist inspection on Nov 24, taken off the hours; last pull by 17:00 Dec 1. Many schedules can satisfy this.
   - The work **agrees**
7. One checked solution uses 7 added 45-minute entries: Nov 17 07:00, Nov 17 18:30, Nov 18 18:30, Nov 19 09:00, Nov 21 11:30, Nov 23 17:30, Nov 28 08:00. Job hour meter at source down: 21.50, 31.50, 52.75, 66.50, 115.50, 168.00, 269.75. It also works shelves during the booked periods on Nov 17 14:00, Nov 18 07:00, Nov 23 09:00 and Nov 24 06:00.
   - The work **differs, and the work is right**: Also seven added entries, slightly different times; recalculated meter readings and all limits hold.
8. In that solution lot 2 Phase II is the longest exposure: A2 loaded Nov 19 09:00, turned Nov 23 17:30, pulled Nov 28 08:00, 203.25 source-up hours, giving 126.1 / 120.4 / 126.2 Mrad at front / center / rear against 110 required, and it is the last lot out of the cell.
   - The work **differs, and the work is right**: Lot 2 pulled an hour later: 204.50 h, 127.0/121.2/126.9 Mrad, within limits and still last out.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
