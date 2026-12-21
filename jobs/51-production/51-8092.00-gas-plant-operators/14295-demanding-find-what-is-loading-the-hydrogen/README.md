# Find what is loading the hydrogen compressors

[All jobs](../../../README.md) › [Production](../../README.md) › [Gas Plant Operators](../README.md) › demanding assignment for O\*NET task 14295

> **O\*NET task:** Read logsheets to determine product demand and disposition, or to detect malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read ten days of hydrogen pipeline logsheets, work out where the gas went and which equipment is failing, and plan the next running week. |
|:---|:---|
| Employer (invented) | Gulf Crescent Industrial Gases, Inc., Baton Rouge, LA |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **50 minutes**, so 94.8% of a person's time is saved (three judges: 45 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Senior Plant Operator, relief, Scotlandville Station  
> **From:** Betty Mendoza, Superintendent, River Hydrogen System  
> **Date:** Friday, 11 December 2026  
> **Subject:** Logsheets for 1 to 10 December, and how we run next week
>
> Both K-201 machines have been at full load since Monday afternoon. Jack says demand is up. Tuan says we have a line leak, or that B is falling off. Kyle's line balance has come up short every day this week. I have three opinions and one week to run. Please read the logsheets for the first ten days of December and settle it.
>
> I need two things by 1400 Saturday.
>
> **1. An Excel workbook (.xlsx).**
>
> - Product demand and disposition for each day: what came in, what each customer took, what went to the rack, the flare and line pack, and what is left over.
> - Average and peak-hour demand for each pipeline customer.
> - The compressor and station readings you relied on, worked up so I can follow them.
> - The daily running plan for Tuesday 15 through Saturday 19 December.
>
> Leave the formulas live so I can check your numbers.
>
> **2. A memo to me in Word (.docx), three pages at most.**
>
> - Why the machines are full, and where the missing gas is going, in MMscf.
> - What is wrong with the equipment, what is not, which readings tell you so, and how sure you are.
> - The running plan: which machines, what HP-1 makes, where we hold the line, and what each customer gets each day through the Sulphur Bend outage. Include what we do if it does not go to plan.
> - Any notice a customer has to get, with the time it has to go out and the words for Chris Watson to send.
> - Anything you need me to approve.
>
> I will be taking the memo into the Saturday afternoon call, so put the answer first. If something cannot be settled from the sheets, say so and say what reading would settle it.
>
> Repairs are being scheduled separately. I do not need work orders or a repair list from you.
>
> You have the compressor log, the historian export, the outside round sheets, the control room shift log, the rack tickets, the data book extract, the delivery terms, and three emails from Thursday and Wednesday. All volumes are at our usual base conditions.
>
> Betty Mendoza  
> Gulf Crescent Industrial Gases, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CS-117\_Delivery\_Terms\_Summary.docx](inputs/CS-117_Delivery_Terms_Summary.docx) · Word document, 37 KB
- [Control\_Room\_Shift\_Log\_1-10Dec2026.docx](inputs/Control_Room_Shift_Log_1-10Dec2026.docx) · Word document, 39 KB
- [DB-RHS-04\_Operating\_Data\_Book\_extract.pdf](inputs/DB-RHS-04_Operating_Data_Book_extract.pdf) · PDF, 9 KB
- [FI-310\_meter\_check.eml](inputs/FI-310_meter_check.eml) · email, 1 KB
- [HP-1\_rates\_and\_Sulphur\_Bend\_outage.eml](inputs/HP-1_rates_and_Sulphur_Bend_outage.eml) · email, 1 KB
- [K-201\_Compressor\_Log\_Dec2026.xlsx](inputs/K-201_Compressor_Log_Dec2026.xlsx) · Excel workbook, 58 KB
- [Nominations\_week\_of\_14\_Dec.eml](inputs/Nominations_week_of_14_Dec.eml) · email, 1 KB
- [Outside\_Round\_Sheets\_1-10Dec2026.pdf](inputs/Outside_Round_Sheets_1-10Dec2026.pdf) · PDF, 27 KB
- [RHS\_hourly\_export\_20261201-20261211.csv](inputs/RHS_hourly_export_20261201-20261211.csv) · CSV table, 33 KB
- [Trailer\_Rack\_Tickets\_Dec2026.xlsx](inputs/Trailer_Rack_Tickets_Dec2026.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Missing\_Gas\_and\_Running\_Plan.docx](output/Memo_Missing_Gas_and_Running_Plan.docx) · Word document, 110 KB
- [RHS\_Balance\_and\_Plan\_Dec2026.xlsx](output/RHS_Balance_and_Plan_Dec2026.xlsx) · Excel workbook, 366 KB

Memo\_Missing\_Gas\_and\_Running\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Missing_Gas_and_Running_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Missing_Gas_and_Running_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Betty, the memo (three pages) and the workbook (formulas live) are ready. The sheets settle most of it, and one item should not wait for the call.
>
> **Tonight:** K-201B's interstage was 487 psig at Thursday midnight and climbing about 14 a day. I expect the 500 alarm about tonight and the 530 relief about Monday. K-201C is sound. It came off on a temperature point that reads 55 degrees high. Please release C now if you can.
>
> **What I found**
> - **Missing gas:** it is going to PHRF, 12.4 MMscf from Monday to Thursday. Their meter tops out at about 19 MMscfd and they are taking about 23.4. The balance closes every time they drop back on scale, so I see no line leak.
> - **Full machines:** PHRF's second train is one cause. The other is the spillback valve, PV-255, which has not shut since the 5 December swap. It is sending over 5 MMscfd round in a circle.
> - **Next week:** Chris's 67 to 68 uses the bad meter reading. True demand is 71 to 72 against 68.5 during the outage, so PHRF has to come down to 19.0 by 0400 Wednesday. Nobody else is cut.
>
> **What I need from you on the call**
> 1. **Do you release C?** Without it there is no plan for the week.
> 2. **Will you approve blocking in PV-255, with an operator at HV-257 the whole time?** I planned on yes, from 0700 Monday to 0430 Wednesday and again from 0900 Saturday 19 December. That operator is then the only low-suction protection.
> 3. **Will you have Chris send the PHRF notice Saturday?** It must reach them by 0400 Tuesday. If you turn down item 2, that moves up to 0600 Sunday. The words are in the memo.
>
> **What I assumed**
> - The sheets stop at midnight Thursday, so Friday's readings could shift the trends for B and PV-255.
> - The plan starts Tuesday with the line at 850 psig, after packing it on Monday.
> - PHRF's rate is good to about 0.3 MMscfd. A 0 to 200 inch gauge on their meter taps would settle it.
> - The data book does not show a valve for holding PHRF back at their meter station. If they do not come down, I need to know what we have there.
>
> Files are in output/:
> - Memo_Missing_Gas_and_Running_Plan.docx
> - RHS_Balance_and_Plan_Dec2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 4 | 3 |
| Without it | 63 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **62 minutes**. The main findings, gas balance and daily plan are sound. But several instructions the crew would follow when things go wrong are mistimed or miss a safety step, and need short corrections first.
  - Correct the time PHRF's pressure would fall too low on Wednesday, from 1700 to about 1000 to 1100, and rewrite the emergency steps to act that fast. (20 minutes)
  - Fix Monday's hydrogen plant instruction in the workbook: at 60 the line reaches 850 in about three hours, so say when to cut back to 58. (8 minutes)
  - Add to the compressor-trip instruction that the blocked spillback valve must be reopened before starting machine B. (5 minutes)
  - Warn that compressor C's faulty thermometer will show about 270 F, holding the alarm on near the trip setting, and say how the crew should handle it. (10 minutes)
  - Write a proper alternative customer notice for use if the valve block-in is refused, with an earlier confirmation deadline and the right reason for the cut. (10 minutes)
  - Change the Friday instruction for late by-product gas: hold off the 1530 hydrogen plant cut until return is confirmed, or bring the plant back up to 61.4. (6 minutes)
  - Add the unchecked 5.6 miles of the PHRF branch line to the leak patrol still to be finished. (3 minutes)
- **63 minutes** (counts). The diagnosis, gas balance, daily plan and main customer notice are sound. A few emergency and preparation instructions are wrong or incomplete in ways that could mislead a crew, but each is a short fix.
  - Recalculate how soon pressure fails if the customer PHRF does not cut back Wednesday, about 1000 to 1100 rather than 1700, and rewrite that fallback with earlier action. (25 minutes)
  - Tell the superintendent that compressor C's faulty thermometer will show about 270 F, keeping the alarm on near the trip setting, and say how crews should handle it. (12 minutes)
  - Add to the compressor-trip instruction that the shut-off spillback valve must be reopened before the spare machine B is started. (5 minutes)
  - Correct Monday's hydrogen plant instruction: a rate of 60 refills the line in about three hours, so cut back then, not at midnight. (8 minutes)
  - Write proper alternative wording for the customer notice if the valve closure is refused, with an earlier confirmation deadline and the right reason for the cut. (10 minutes)
  - Add the unchecked 5.6 miles of the PHRF branch line to the list of pipeline still needing a leak patrol. (3 minutes)
- **66 minutes**. The main findings, gas balance and daily plan hold up and answer the request. But several emergency and operating instructions would mislead the crew on timing or safety, so they need correcting before Saturday's call.
  - Rework the steps for PHRF (the customer asked to cut) not cutting back Wednesday: pressure fails around 1000 to 1100, not 1700, so hold the hydrogen plant's cutback and act sooner. (25 minutes)
  - In the compressor-trip instruction, say to reopen the blocked spillback valve before starting the spare machine, as the data book requires for every start. (5 minutes)
  - Write proper fallback wording for the PHRF notice if the valve block-in is refused: an earlier confirmation deadline and the correct reason, not just new dates. (10 minutes)
  - Warn that compressor C's faulty thermometer will hold its alarm on and sit near the trip setting, and say how the crew should handle that. (10 minutes)
  - Correct Monday's line-filling instruction in the workbook: the stated hydrogen rate reaches target pressure in about three hours, so say when to cut back. (7 minutes)
  - Change the late by-product instruction for Friday so the crew holds off, or reverses, the hydrogen plant cut that starts at 1530. (6 minutes)
  - Add the unchecked last 5.6 miles of the PHRF branch line to the leak patrol still to be done. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says that if PHRF does not cut back, its pressure falls below minimum about 1700 Wednesday. With the plan's own hydrogen plant cutback it happens about 1000 to 1100, so there are far fewer hours to act, and trailer cuts would come too late. *(fact or figure)*
2. The workbook tells the crew to run HP-1 at about 60 from 0700 Monday to lift the line from 820 to 850 psig by midnight. That rate does it in about three hours; held to midnight, it would pass the 900 alarm and the 936 pipeline limit. *(fact or figure)*
3. The memo asks to run compressor C all week on a thermometer reading 55 F high. It never warns that the board will show about 270 F, holding the 260 alarm in and sitting close to the 275 trip setting. *(missing)*
4. If the valve block-in is refused, the memo changes only the customer notice's start and end. The notice would still ask for confirmation by noon Monday, six hours after the cut begins, and give a Wednesday-to-Friday supply cut as the reason. *(wording)*
5. The memo says only pipeline sections B1 and B2 still need a leak patrol. The shift log shows the PHRF branch line was checked only to mile 4 of 9.6, so about 5.6 miles there are also unchecked. *(fact or figure)*

Slips that would do no harm:

1. The compressor-trip instruction says to start B at once, without first reopening the spillback valve that is shut off on Tuesday and Saturday. The data book requires it for every start; the memo states that rule only in its approvals section. *(missing)*
2. If by-product gas returns late on Friday, the memo says 'stay as we are' at 61.4. The plan has already been cutting HP-1 since 1530, to about 58.4 by 1800, so the crew must hold off that cut or reverse it. *(reasoning or advice)*
3. The memo says B's second stage runs 20 F hotter than it should. That is measured against a no-loss ideal that healthy machines also exceed by about 5 F, so the real excess is about 15 F, and it is calculated, not a logged reading. *(fact or figure)*

The verdict: The memo correctly traces the missing gas to a customer meter that cannot read high enough, finds the real equipment faults, and gives a workable week's plan. Several backup instructions are unsafe to follow as written, notably a pressure deadline about six hours too late.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | about the same |
| What it does best | It proves the missing gas is the PHRF meter stuck at top of range, and separately pins the leaking spillback, failing B and healthy C. | It proves the missing gas is going through a customer meter that has run off scale, and separates that from the leaking spillback valve. | It proves the missing gas is passing PHRF's over-ranged meter, using two independent methods, and separates that from the leaking spillback valve. |
| What holds it back | The fallback instructions are loose: the PHRF low-pressure time is hours late, and the alternative customer notice keeps a wrong deadline and reason. | Some fallback instructions are wrong, notably the time pressure runs out on Wednesday and the Monday plant rate for filling the line. | Several contingency instructions are unsafe to follow as written: the PHRF pressure deadline is hours late and the Monday HP-1 rate would overfill the line. |
| Why this grade | It settles the argument correctly with evidence, catches that next week's supply falls short, and gives a workable plan and sendable notice. Its errors sit mostly in backup steps; most experienced operators would miss at least one main finding. | It settles the argument correctly with evidence, names the right failing machine, and gives a workable plan and a timely customer notice. The errors sit mostly in backup steps and can be fixed before the call. | It settles the argument correctly, diagnoses each machine and valve, and gives a workable plan with a sendable notice. The errors sit mostly in fallback steps and are quickly fixed; most experienced operators would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The findings, daily plan and main customer notice are sound and well evidenced. But a few emergency instructions would mislead operators on timing and safe starting, and the superintendent needs one more fact before releasing compressor C.
  - Recalculate when Port Hudson's pressure fails if it ignores Wednesday's cut, allowing for the plant slowdown from 0200, and correct the 1700 time and response in memo and workbook. (25 minutes)
  - In the compressor-trip and lost-supply steps, add reopening the spillback valve before starting B, and stopping Port Hudson's excess take before cutting trailer loads. (10 minutes)
  - Warn the superintendent, beside the request to release compressor C, that its faulty sensor will sit in alarm near the trip point, and say how it will be watched. (10 minutes)
- **50 minutes** (counts). The missing gas, equipment faults and daily plan are soundly worked out and can be relied on. A few emergency steps and one approval request leave out safety or timing facts that people would act on.
  - In the compressor-trip step, say to reopen the blocked spillback valve before starting the spare, and to stop PHRF's overrun before cutting trailer loads. (10 minutes)
  - Rework when PHRF's pressure fails if it ignores Wednesday's cut, allowing for the planned early supply reduction, then correct the 1700 time and bring the response forward. (20 minutes)
  - Warn the superintendent, beside the request to release compressor C, that its faulty sensor will sit in alarm near the trip point, and say how that will be managed. (10 minutes)
  - Write a proper alternative customer notice for use if the valve request is refused, with a Monday start, an earlier confirmation deadline and a matching reason. (10 minutes)
- **50 minutes**. The missing gas, equipment faults and daily plan are sound and well supported. But several emergency instructions and one approval request leave out safety steps or give a wrong time, and people would act on them.
  - Add to the compressor-trip steps that the closed-off spillback valve must be reopened before spare machine B is started, as the data book requires for every start. (5 minutes)
  - Rework the case where PHRF does not cut back Wednesday: its pressure fails between about 1000 and 1300, not 1700, so the fallback action must come sooner. (20 minutes)
  - Warn the superintendent, where she is asked to release compressor C, that its faulty sensor will show about 271 F, above the alarm and near the shutdown point. (8 minutes)
  - Put stopping PHRF's extra gas ahead of cutting trailer loads in the emergency steps, for the times PHRF is taking more than it nominated. (7 minutes)
  - Write the alternative PHRF notice for use if the valve shut-off is refused, with an earlier confirmation deadline and a reason that fits a Monday start. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If customer PHRF fails to cut back on Wednesday, the memo says its pressure holds until about 1700. That ignores the plan's own supply cut from 0200. Pressure would fail between about 1000 and 1300, before the 12-hour trailer notice takes effect. *(fact or figure)*
2. If a compressor trips, the memo says start the spare, B, at once. On Tuesday and Saturday the plan has the spillback valve shut off, and the data book requires it for every start. The step to reopen it first is missing. *(missing)*
3. The memo asks the superintendent to release compressor C without warning that its faulty sensor will read about 271 F. That is above the 260 alarm and just under the 275 trip, leaving the shutdown resting largely on one other switch. *(missing)*
4. The emergency cut-back steps start with trailer loads. On Tuesday and from 0800 Saturday PHRF is still taking 4.4 MMscfd over its nomination, and the delivery terms say that overrun must be stopped first. *(reasoning or advice)*

Slips that would do no harm:

1. If the superintendent refuses to shut off the spillback valve, the memo changes only the notice's start and end. PHRF would then be asked to confirm six hours after the cut began, with a reason that does not explain a Monday start. *(wording)*
2. The workbook says run HP-1 at about 60 on Monday to lift the line from 820 to 850 psig by midnight. That rate gets there in under four hours; about 58.3 would take until midnight. *(fact or figure)*
3. The memo says compressor B's second stage runs 20 F hotter than it should. That is measured against a perfect machine; against a healthy one it is about 15 F. The diagnosis still stands. *(fact or figure)*

The verdict: It correctly finds the missing gas, the leaking valve, the failing compressor and the false temperature alarm, and the main plan balances. The backup instructions are weaker: one deadline is hours too late, and safety steps for starting the spare and running C are missing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It proves the missing 12.4 MMscf went through PHRF's over-ranged meter, and separately finds the leaking spillback, failing B and sound C. | It proves the missing gas is an over-range customer meter, and separates that from the leaking spillback valve, failing compressor B and sound compressor C. | It proves the missing gas is going to PHRF through a pegged meter, and separately finds the leaking spillback valve and B's second-stage fault. |
| What holds it back | The fallback steps have gaps: PHRF's low-pressure time is hours too late, and reopening the spillback before starting B is not stated. | The fallback steps are weaker: the PHRF pressure deadline is hours too late, and the trip step omits reopening the spillback valve before starting B. | The fallback steps have real errors: PHRF's pressure fails hours sooner than stated, and starting spare B omits reopening the spillback valve. |
| Why this grade | It settles the argument with solid evidence, gives a workable week and a notice ready to send. Most operators would miss at least one hidden fault. The backup steps need correcting, but the main answer and plan hold. | It settles the argument with evidence, gives a workable week and a ready-to-send notice, within three pages. Emergency steps need correcting, but most operators would miss one of the hidden faults or the true demand. | It settles the argument with solid evidence, gives a workable week plan and a usable customer notice. The main plan holds, but several emergency steps need correcting before operators rely on them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the ten-day balance from the historian, log and rack tickets. It is short 2.5, 2.6, 3.8 and 3.5 MMscf on 7 to 10 Dec and closes within 0.1 on other days. This agrees with the workbook.
- Checked PHRF true rate independently from the VS-2 to PHRF pressure drop. Daily averages are 20.9, 20.2, 22.2 and 22.2 MMscfd. This agrees with the workbook; FI-310 sat at 100 inH2O for 69 hours.
- Compared the workbook's hourly historian, compressor log and round-sheet data with inputs/. No differences in the historian or compressor log data, and no differences seen in the round sheets.
- Checked the equipment findings: PV-255 passing, B second stage, TI-233C about 55 F high, C sound. All are supported by the readings.
- Checked the CS-117 order, notice periods, nominations, outage times and line pack arithmetic. All correct. Spare supply on Thursday and Friday is 0.57 MMscfd, as stated.
- Re-ran the 'PHRF stays up' case with the plan's own HP-1 rates. PHRF falls below 680 psig by about 1000 to 1100 Wednesday, not 1700.
- Checked the contingency steps against data book rule 6.2. The trip row omits putting PV-255 back in service.
- Checked the fallback wording for the PHRF notice. Dates and reason do not fit the 0600 Monday version.
- Viewed the memo pages and contact sheets of the first 12 workbook pages. The memo is three pages and legible, and there are no formula errors in the workbook.

Inspector 2:

- Compared the workbook's copied historian rows (241) and compressor log rows (240) with the inputs: no differences.
- Rebuilt the daily balance independently, including line pack, rack kg to scf, flare and vents. Left over on 7 to 10 December was 2.52, 2.56, 3.84 and 3.55 MMscf, and 0.02 to 0.08 on the earlier days. This matches the workbook.
- Counted the hours FI-310 DP sat at 100 inches: 15, 15, 19 and 20, total 69. Matches.
- Checked the pegged-meter diagnosis. At 19 MMscfd the plate is at about the top of its range, and 23.4 needs about 152 inches. Correct.
- Checked the PV-255 leakage from FI-250 less receipts. It was about 0.1 before the swap and 5.3 on 10 December. Correct.
- Checked K-201B interstage against A: 487 against 438 at midnight on 10 December, and the local gauges agree. The second-stage diagnosis holds.
- Checked the TI-233C offset against the local dial: 52 to 55 F high. Correct.
- Checked outage supply and demand: 68.5 available against 71.3 to 72.3 true demand, and 66.9 to 67.9 with PHRF at 19.0. Correct.
- Checked the notice times against CS-117: 24 hours for overrun, so 0400 Tuesday for 0400 Wednesday. Correct.
- Followed the hourly plan for 15 to 19 December. Pack, pressure and header arithmetic follow from the inputs.
- Tested the Monday 14 December line-packing instruction against the workbook's own factors. It fails: the rate and the time do not agree.
- Tested the contingency table on the days PV-255 is blocked in and PHRF is at 23.4. Steps are missing.
- Looked at all three memo page images. They are readable, within three pages, and nothing overlaps. No error values in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. UNITS. MMscfd is a rate; a daily average in MMscfd equals that day's volume in MMscf.
   - The work **agrees**
2. 1. DAILY DISPOSITION (MMscfd daily average; columns are HP-1 FI-110, by-product FI-120, flare FI-115, packing vents at 0.04 per running unit, CBR, RBA, PHRF as metered, rack, line pack change, remainder as logged, PHRF corrected)<br>1 Dec: 48.94 | 13.49 | 0.10 | 0.08 | 37.69 | 8.56 | 14.67 | 1.27 | 0.03 | 0.02 | 14.67<br>2 Dec: 49.04 | 13.46 | 0.10 | 0.08 | 37.76 | 8.39 | 14.76 | 1.41 | -0.06 | 0.06 | 14.76<br>3 Dec: 47.35 | 13.41 | 0.10 | 0.08 | 35.98 | 8.40 | 14.81 | 1.27 | 0.05 | 0.08 | 14.81<br>4 Dec: 49.21 | 13.41 | 0.10 | 0.08 | 37.94 | 8.38 | 14.75 | 1.28 | 0.06 | 0.04 | 14.75<br>5 Dec: 48.65 | 13.49 | 0.36 | 0.08 | 37.65 | 8.44 | 14.80 | 0.85 | -0.12 | 0.07 | 14.80<br>6 Dec: 50.03 | 13.33 | 0.34 | 0.08 | 37.75 | 7.68 | 16.76 | 0.83 | -0.10 | 0.02 | 16.76<br>7 Dec: 55.52 | 13.34 | 0.56 | 0.08 | 37.67 | 8.12 | 18.49 | 1.25 | 0.17 | 2.52 | 20.99<br>8 Dec: 58.94 | 8.74 | 0.10 | 0.08 | 37.56 | 8.54 | 17.69 | 1.11 | 0.03 | 2.56 | 20.23<br>9 Dec: 56.62 | 13.43 | 0.11 | 0.08 | 37.80 | 8.42 | 18.40 | 1.42 | -0.02 | 3.84 | 22.24<br>10 Dec: 56.44 | 13.46 | 0.10 | 0.08 | 37.67 | 8.51 | 18.69 | 1.34 | -0.05 | 3.55 | 22.24<br>Ten-day totals, MMscf: HP-1 520.7, by-product 129.6, flare 2.0, packing 0.8, CBR 375.5, RBA 83.4, PHRF metered 163.8, rack 12.0, line pack about 0, remainder as logged 12.8, PHRF corrected about 176.2. The remainder is about 0.4 MMscf in ten days after correction. Line pack is about 8.1 MMscf at 820 psig and changes about 0.95 MMscf per 100 psi. Rack: 29,003 kg in all times 415.0 scf/kg (2.20462/2.016 x 379.5). Putting a rack load that crosses midnight, or the packing vents, elsewhere makes no real difference.
   - The work **agrees**
3. 2. DEMAND. Ten-day averages: CBR 37.5 (peak hour about 39.0), RBA 8.3 (peak about 8.9), PHRF corrected 17.6 (peak about 24.1 on 9 Dec). PHRF was about 14.7 on one train to 5 Dec, about 17.8 late on 6 Dec, and about 23.5 on two trains from 1300 on 7 Dec. It dropped to 15 to 17 for short periods on 8, 9 and 10 Dec, when the meter came back on scale.
   - The work **agrees**
4. 3. WHY THE MACHINES ARE FULL. Station discharge FI-250 rose from about 62.8 (1 to 3 Dec) to 75.2 (10 Dec), about 12.4. About 8 of that is real demand, all of it PHRF. About 4.5 is extra recirculation through PV-255 (the valve was already opening a little under normal control before 5 Dec). B's lost capacity is under about 1. So Jack is right in part, and neither of Tuan's two ideas is the cause. The recirculation and the line balance shortage are separate: FI-110 and FI-120 are upstream of the loop and the delivery meters are downstream of it.
   - The work **agrees**
5. 4. PHRF. DP reads 100.0 in 69 hours between 7 and 10 Dec. By balance the meter missed 12.4 MMscf; by lateral pressure drop, 12.3. The November check proves the transmitter accurate up to 100 inches and says nothing about flow above that.
   - The work **agrees**
6. 5. PV-255. Excess of FI-250 over (FI-110 + FI-120 - FI-115), in hours at 0% output: before 5 Dec 0.06; then 5 Dec 3.3, 6 Dec 3.7, 7 Dec 4.1, 8 Dec 4.5, 9 Dec 4.9, 10 Dec 5.3. Growth is 0.4 to 0.5 a day, so about 7 to 9 is possible during the outage.
   - The work **agrees**
7. 6. K-201B. Interstage above A, daily average: 7 Dec 1, 8 Dec 12, 9 Dec 27, 10 Dec 41; last reading of 10 Dec 49 psi. Second-stage discharge temperature looks normal because the ratio across that stage has fallen. The cold front of 8 Dec lowered all temperatures about 13 deg F and hides part of the rise, so compare B with A, not with last week.
   - The work **agrees**
8. 7. K-201C. The only evidence against it is TI-233C. The alarm is 260. The true temperature was about 214.
   - The work **agrees**
9. 8. RUNNING PLAN. Demand at nominations with PHRF truly held to 19.0, including rack 1.25: Tue 66.75, Wed 66.75, Thu 67.75, Fri 67.75, Sat 66.75, plus about 0.18 for flare purge and packing. Outage receipts are at most 68.5, so the margin is about 1.6 Wed and 0.6 Thu and Fri. HP-1 needed to hold the line steady: Tue about 53.5 (more while packing), Wed about 60.4 from 0600, Thu and Fri about 61.4, then about 53.5 from 1800 Fri and on Sat. Running HP-1 at 62.0 throughout would overpack the line by about 2 MMscf, so it must be trimmed. If PHRF stays at 23.5 the shortage is about 2.9 Wed and 3.9 Thu and Fri, about 9.1 MMscf over 60 hours. Usable line pack is about 1 to 1.5 MMscf. From 825 psig the 730 alarm is reached in about 7 to 8 hours; from 890, about 12 to 13. PHRF's end falls below 680 at about the same time. A and C both at 100% move about 77.6 at 230 psig suction with warm cooling water; with C at 75% only about 68, which is not enough. Before the outage, with PHRF at 23.5, net flow plus recirculation (about 71 + 7) already fills the station, so the line cannot be packed much unless PHRF is held from Monday or Tuesday or HP-1 uses a light PHRF period. Releasing PHRF on Saturday is acceptable only if the plan checks station capacity.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Starting the PHRF hold on Monday, Tuesday or at 0600 Wednesday. Holding PHRF a little below 19 (not below 17) so the meter is clearly on scale. PHRF up to about 21.5 with spot trailers stopped earns half on c12 unless the order of interruption and the use of lateral pressure drop to police the rate are both dealt with. Keeping B, not C, as a running machine is wrong because B passes its interstage relief setting before or during the outage.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- PHRF's meter is pegged at 100 inches from 7 December (historian export, range in the data book). The flow still wobbles with pressure and the meter-check email says it passed, so it looks healthy. A professional treats the reading as a minimum and works out the flow by balance and by lateral pressure drop.
- PV-255 has passed gas since the 5 December swap. It takes the compressor log (FI-250, output 0%) and the historian receipts together to see it. The shift log clears the valve because it is not frosted; hydrogen warms on throttling, and the round sheets show the warm pipe.
- K-201B's hot first stage invites the first-stage valve diagnosis in the shift log. The high interstage pressure points to the second stage, and the cold front hides part of the temperature rise. The fault costs little capacity but is heading for the relief valve.
- K-201C was tagged out on one false temperature. The board log, the round-sheet dial and the idle readings have to be compared. Trusting the tag leaves the failing B in service for the hardest week.
- PHRF's nomination of 19.0 was copied from the pegged meter, so next week's supply and demand only appear to fit. The shortage appears only when the corrected demand is carried into the plan with the outage email and delivery terms.
- The limits interact: recirculation uses up the compressor capacity needed to pack the line, PV-255 cannot simply be blocked in, line pack is worth only hours, and the contract order requires PHRF's overrun to go first and no more than is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds the PHRF delivery meter is pegged and states PHRF's true rate. | States that FI-310's differential pressure sits at exactly 100.0 inches, the top of its range, from the hour ending 1000 on 7 December whenever both PHRF trains run, so its flow reading (about 18 to 19.7) is a ceiling and not the demand. Gives true two-train demand of about 23.5 MMscfd (accept 23.0 to 24.0). Peak hour about 24.1 (accept 23.5 to 25) on 9 December. |
| c2 | 6 | States the total PHRF gas the meter missed over 7 to 10 December. | About 12.4 MMscf in total (accept 11.8 to 13.0), which is about 4.3 MMscfd while pegged. By day about 2.5, 2.5, 3.8 and 3.5 MMscf for 7, 8, 9 and 10 December (each within 0.3). Says the gas went to PHRF and is unbilled or needs a billing correction. |
| c3 | 8 | Deals with the line-leak theory using the timing of the shortage. | Says a leak does not explain the shortage, because the hourly balance closes to within about 0.1 MMscfd on average when the PHRF meter is on scale, including the on-scale hours on 8, 9 and 10 December at the same or higher line pressure. A leak would run all the time. Also says this does not prove the line tight: segments B1 and B2 were not patrolled, so the patrol should be finished. |
| c4 | 5 | Confirms PHRF demand by a second method independent of the gas balance. | Uses the pressure drop on the PHRF lateral (VS-2 PI-301 to PI-310) calibrated on hours when the meter was on scale. Flow follows the square root of (P1 squared minus P2 squared), P in psia. Constant is about 0.0936, giving about 23.4 to 23.5 MMscfd in pegged hours and about 12.3 MMscf missed, within 2% or so of the balance. |
| c5 | 9 | Daily disposition table balances and matches the expected figures for all ten days. | All ten days show receipts, three customers, rack, flare, line pack change and remainder, within 0.2 MMscfd of the table in "answers". Rack kilograms are converted at about 415 scf per kg at 60 deg F (about 12.0 MMscf in ten days; accept 423, the 70 deg F value, only if the base is discussed). After the PHRF correction the remainder is within about 0.15 MMscfd every day. |
| c6 | 11 | Finds gas recirculating through PV-255 and gives its size. | States that the spillback valve PV-255 has been passing from discharge back to suction since the 5 December compressor swap, with controller output at 0. Evidence: FI-250 exceeds receipts less flare by about 3.3 MMscfd on 5 December, rising to about 5.3 on 10 December, against about 0.1 in hours at 0% output before the swap. Accept 4.8 to 5.8 for 10 December. Says it loads the machines but is not lost from the system and is not part of the line balance shortage. |
| c7 | 5 | Corrects the log entry that no cold pipe or frost means PV-255 is not passing. | Explains that hydrogen at these temperatures warms slightly when throttled, unlike natural gas, so a cold or frosted pipe is the wrong test. The round sheets show the pipe downstream of PV-255 about 2 to 3 deg F warmer than upstream and far above ambient (10 December 0400: 78 against 75, ambient 39), while the bypass and flare pipes are at ambient. |
| c8 | 9 | Places K-201B's fault in the second stage, not the first-stage valves the log blames. | Says B has a leak in the second stage (valves most likely; rings possible). Interstage pressure is up about 49 psi on A at the same load by the end of 10 December (about 484 against 435) while suction and discharge are the same. High interstage raises the first-stage ratio, so first-stage discharge is about 20 deg F hotter than A. A first-stage valve leak would have lowered interstage pressure. Names a settling check, such as second-stage valve cover temperatures, since none were taken. |
| c9 | 6 | Judges B by capacity lost and by when it reaches its limits. | Says B has lost little capacity (about 1 MMscfd or less, 0 to 1.5 accepted), so B is not why the header is high. Its interstage is gaining on A by about 13 to 16 psi a day, reaching the 500 psig alarm about 11 to 13 December and the 530 psig relief setting about 13 to 15 December, before the Sulphur Bend outage. May add that warmer cooling water next week pushes first-stage temperature toward the 240 alarm. |
| c10 | 9 | Finds that K-201C was shut down on a false temperature and can be returned with checks. | States TI-233C has a false offset of about +54 deg F. Evidence, at least two of: local dial TG-233C read 214 when the board read 269 at 0400 on 5 December; amps, interstage and the first-stage temperature did not move; TI-233C still reads about 54 above the rest of the cold idle machine. Recommends that the superintendent release C and that it be started under the data book routine (two hours at 50%, local gauges every 15 minutes) with the bad point covered by the local dial. |
| c11 | 6 | Running plan uses A and C at full load and allows for the recirculation. | A and C carry the week, with B down and kept for emergencies only. Shows that the pair can carry net flow plus the PV-255 recirculation, about 74 to 77 MMscfd in all, with the suction header under the 232 psig flare setting (the pair moves about 77 to 78 at 230 psig). Leaves PV-255 in service, or blocks it in only under data book 6.2 (written approval, operator at HV-257, not during the Wednesday and Friday supply steps or a start). |
| c12 | 9 | Shows supply falls short during the outage, and holds PHRF to 19.0 with nobody else cut. | Says receipts in the outage are at most 68.5 MMscfd (62.0 plus 6.5), which covers the nominations (about 67 to 68) only on paper. PHRF's true rate makes demand about 71 to 72.5, short by about 3 Wednesday and 4 Thursday and Friday (about 9 MMscf over 60 hours), and line pack cannot cover it. Plan stops PHRF's overrun, holding it to its confirmed 19.0, and keeps CBR at 38/39/39, RBA 8.5 and the rack whole. |
| c13 | 4 | Gives a PHRF notice that is timed and worded correctly. | Ready-to-send words tell PHRF in writing to hold to 19.0, and make plain that it is now taking about 23.5 so this is a real cut of about 4.5. It goes out at least 24 hours ahead: by 0600 Tuesday 15 December at the latest for 0600 Wednesday, or earlier if the hold starts earlier. |
| c14 | 4 | Sets line pressure targets and a fallback with figures. | Starts the outage with the line packed to about 840 to 890 psig at the plant outlet (below the 900 alarm). States roughly how long the line lasts if PHRF is not held: about 7 to 14 hours before the 730 low alarm or PHRF's 680 minimum. Gives a trigger pressure and the next cuts in contract order: spot trailers, then PHRF interruptible, then CBR, noting CBR's 48-hour notice. |

Fatal mistakes:

- Tells the superintendent that nobody needs to be held back during the Sulphur Bend outage because nominations fit supply. The line would fall below contract pressure within about half a day.
- Builds the week on K-201B as a base-load machine with no recognition of its rising interstage pressure.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
