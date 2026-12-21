# Account for a cold store's electricity increase

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Energy Engineers, Except Wind and Solar](../README.md) › demanding assignment for O\*NET task 18156

> **O\*NET task:** Monitor and analyze energy consumption.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Explain why a Phoenix cold storage warehouse used more electricity in 2025, settle a contractor's savings claim, and set expected monthly consumption for 2026. |
|:---|:---|
| Employer (invented) | Copper Gate Cold Storage, LLC, Phoenix, AZ |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 56) |
| Left for a person after the AI | **30 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mary Dean, General Manager, Copper Gate Cold Storage, LLC  
> **To:** Dmitri Williamson, Energy Engineer  
> **Date:** Monday, February 9, 2026, 8:10 AM  
> **Subject:** Electricity consumption, 2024 to January 2026
>
> Mr. Williamson,
>
> The owners meet on Tuesday, February 24. Our utility meter recorded 6,318,343 kWh in 2024 and 6,669,099 kWh in 2025. The increase came in the same year that we paid for a variable speed drive on compressor C-2, and I have been given several explanations for it. They cannot all be right. The correspondence is attached, together with the savings statement from Tres Rios Industrial Refrigeration and the performance terms of our agreement with them.
>
> Please analyze our consumption and provide the following:
>
> 1. An account of the change from 2024 to 2025, in kWh, divided among its causes and reconciled to the utility meter. Please show how certain you are of each figure.
> 2. The annual saving the drive is delivering under the terms of Exhibit C, and the amount of retainage we should release. I must answer Tres Rios by February 27.
> 3. Whether any part of our present consumption is not accounted for by weather, the business we handle or decisions we have made. If so, state where in the plant it lies, when it began, what it amounts to each month, and whether it continues.
> 4. The consumption we should expect in each month from February through December 2026 on the approved volume plan, with limits beyond which a month should be investigated. Mr. Willis will enter the actual weather, volumes and meter reading at each month end, and the workbook should then tell him whether the month is within limits.
>
> Please deliver two files: an Excel workbook containing the analysis and the monthly check, with working formulas where Mr. Willis will use it, and a memorandum in Word of no more than two pages. The memorandum should be addressed to me and written so that I may pass it to the owners, who are not engineers. Mr. Powell, Mr. Maldonado and Mr. Spencer will also read it, so please deal directly with the explanations they have offered.
>
> I am not asking for a list of energy-saving projects. I wish to know what happened, what is happening now and what to expect.
>
> I require both files by noon on Thursday, February 19.
>
> Respectfully,
>
> Mary Dean  
> General Manager  
> Copper Gate Cold Storage, LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Agreement\_24-1187\_Exhibit\_C.docx](inputs/Agreement_24-1187_Exhibit_C.docx) · Word document, 37 KB
- [Engine\_room\_log\_2024-2026.docx](inputs/Engine_room_log_2024-2026.docx) · Word document, 41 KB
- [RE\_2025\_electricity.eml](inputs/RE_2025_electricity.eml) · email, 2 KB
- [Refrigeration\_plant\_data\_sheet\_RPD-03.pdf](inputs/Refrigeration_plant_data_sheet_RPD-03.pdf) · PDF, 4 KB
- [Tres\_Rios\_savings\_statement\_SS-1.pdf](inputs/Tres_Rios_savings_statement_SS-1.pdf) · PDF, 5 KB
- [blast\_freeze\_lot\_log.csv](inputs/blast_freeze_lot_log.csv) · CSV table, 183 KB
- [historian\_hourly\_2024-01\_2026-01.csv](inputs/historian_hourly_2024-01_2026-01.csv) · CSV table, 1.7 MB
- [historian\_point\_list\_rev6.xlsx](inputs/historian_point_list_rev6.xlsx) · Excel workbook, 7 KB
- [roof\_weather\_station\_hourly.csv](inputs/roof_weather_station_hourly.csv) · CSV table, 589 KB
- [utility\_interval\_data\_E01-447193.csv](inputs/utility_interval_data_E01-447193.csv) · CSV table, 444 KB
- [warehouse\_throughput\_and\_2026\_plan.xlsx](inputs/warehouse_throughput_and_2026_plan.xlsx) · Excel workbook, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Copper\_Gate\_Electricity\_Analysis\_2024-2026.xlsx](output/Copper_Gate_Electricity_Analysis_2024-2026.xlsx) · Excel workbook, 679 KB
- [Copper\_Gate\_Electricity\_Memorandum.docx](output/Copper_Gate_Electricity_Memorandum.docx) · Word document, 91 KB

Copper\_Gate\_Electricity\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Copper_Gate_Electricity_Memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Copper_Gate_Electricity_Memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Dean,
>
> The two-page memorandum and the workbook are ready.
>
> **1. The change from 2024 to 2025 (+350,756 kWh).** The causes below reconcile to the utility meter, with about 6,000 kWh not explained. The range for each figure is in the memorandum.
>
> | Cause | kWh |
> |---|---|
> | Casa Dorada freezing | +148,000 |
> | Colder suction setting, from August 18 | +137,000 |
> | Electric dock trucks | +60,000 |
> | Condenser fault | +209,000 |
> | C-2 drive | -192,000 |
> | Weather, existing customers and the leap day, combined | about -6,000 |
>
> **2. The drive.** Under Exhibit C it saves 297,000 kWh a year, 66 percent of the guarantee. I recommend you release \$18,453.60 and keep \$9,506.40. The Tres Rios figure rests partly on our own C-2 meter, which has read one third low since April.
>
> **3. The unexplained part.** Air has collected in the condensers since purger AP-1 was shut off on June 11, 2025.
> - It cost about 18,000 kWh in January and it continues. It would cost about 70,000 kWh a month from June to September.
> - The repair part was still in our parts cage on January 14.
>
> **4. 2026.** Expect about 7.4 million kWh, 11 percent above 2025, if the fault is cleared by March 1. If it is never cleared, expect about 7.9 million. Monthly figures and limits are in both files.
>
> **Before you circulate the memorandum**
> - It states the cost of your August 15 suction decision. The owners will see that.
> - The air and C-2 meter findings come from records, not inspection. Mr. Spencer should confirm the first and an electrician the second.
> - If the air is still there in July, head pressure could go well above last summer's 215 psig peak. Mr. Spencer should check the cut-out and relief settings; they were not in the file.
>
> **My assumptions**
> - Normal weather is the average of our 2024 and 2025 station records.
> - The suction setting, the trucks and the approved volume plan stay as they are.
> - No electricity rate was supplied, so nothing is in dollars except the retainage.
>
> **For Mr. Willis:** he uses only the two red-tabbed sheets, Monthly Check and Weather Data. January is filled in as an example. He should leave the date at the top of Monthly Check empty until the air is confirmed gone.
>
> Files are in output/:
> - Copper_Gate_Electricity_Memorandum.docx
> - Copper_Gate_Electricity_Analysis_2024-2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 2 |
| Without it | 8 hours 15 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four questions are answered, the account matches the utility meter, the contractor payment is properly supported, and the monthly check worked when tried. The slips concern side remarks about one setting and change no decision.
- **Nothing** (the middle answer). All four questions are answered clearly, the totals match the utility meter, and the payment calculation and monthly check have working formulas. The disputed suction-setting figures are side remarks that change no payment, repair or forecast.
- **Nothing**. All four questions are answered, the causes add up to the meter, the contractor payment is supported, and the monthly check worked when tested. The misstated 45,000 is a side remark that changes no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **7 hours 10 minutes**
  - Change 45,000 to about 35,000 kWh (all of August's figure plus 21 of September's 30 days) in memo section 5 and the workbook's Basis and Notes sheet. (10 minutes)
  - Put the hour-by-hour model, its inputs and settings into the workbook, make the monthly cause and fault figures add up from it by formula, and check they still match the memo. (7 hours)
- **8 hours 15 minutes** (counts)
  - Add up the colder setting's extra use from August 18 to September 21, about 35,000 kWh, and replace 45,000 in the memo's section 5 and the workbook's notes sheet. (15 minutes)
  - Put the hour-by-hour model in the workbook, with its inputs, settings and on/off switch for each cause, then link the monthly cause and fault figures to it and check totals. (8 hours)
- **8 hours 15 minutes**
  - Add August's 14,199 kWh to the September 1–21 share of 29,827, then replace 45,000 with about 35,000 in the memo's suction paragraph and the workbook's Basis and Notes sheet. (15 minutes)
  - Put the hour-by-hour model into the workbook with its inputs, settings and formulas, link the monthly cause and condenser-fault figures to it, and check they still match the meter and memo. (8 hours)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says about 45,000 kWh of the 2025 cost of the colder suction setting came before Casa Dorada's first load on September 22. The workbook's own monthly figures give about 35,000; August plus all of September is only 44,026. *(fact or figure)*
2. The memo says its calculations are in the workbook, but the monthly kWh for each cause and for the condenser fault are typed-in numbers. The hourly model behind them is only described in words, so nobody can trace or re-run them. *(missing)*

Slips that would do no harm:

1. The memo puts the colder suction setting at about 34,000 kWh for January 2026. That figure appears nowhere in the workbook and seems to use a different counting basis from the 2025 table, which shows 27,924 for December. The memo does not say so. *(fact or figure)*

The verdict: The work reconciles the increase to the meter, finds the condenser fault, sets a sound retainage figure and supplies a working monthly check. Its weak points are one overstated suction figure and cause-by-cause numbers that cannot be traced in the workbook.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the misreading drive meter and the air trapped in the condensers, then turns both into a firm retainage figure and a repair instruction. | It finds the misreading C-2 meter and the trapped air in the condensers, then turns both into clear, defensible decisions on payment and repair. | It finds the misreading C-2 meter and the air trapped in the condensers, then turns both into a defensible retainage figure and a repair instruction. |
| What holds it back | The kWh for each cause are typed in from an hourly model that is not supplied, so Tres Rios or a reviewer cannot re-run them. | The monthly kWh for each cause are typed in from an hourly model that is not supplied, so nobody can re-run them. | The monthly figures for each cause are typed in from an hourly model that is only described, so nobody can re-run them. |
| Why this grade | It answers all four questions with figures tied to the meter, catches traps many engineers would miss, and gives a working monthly check. The wrong 45,000 kWh side figure and the untraceable model do not change any decision. | All four questions get firm, reconciled answers, and the monthly check works. It catches traps many engineers would miss. The one wrong side figure and the untraceable model do not change any decision the manager must make. | All four questions get usable, well-supported answers, and each manager's explanation is dealt with fairly. The misquoted 45,000 kWh is a side remark that changes no decision. Most engineers would miss the meter error or the hidden fault. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The answers hold: my own check of the drive saving matched, the causes add up to the meter, and the monthly check worked with trial entries. The known slips are side figures that change no payment, repair or forecast.
- **Nothing** (the middle answer). All four questions are answered, the causes add up to the utility meter, the contractor payment is well supported, and the monthly check worked when I tested it. The known slips are side figures that change no decision.
- **Nothing**. All four questions are answered, the causes add up to the utility meter, the retainage follows the contract, and the monthly check worked when I filled it with test data. The known slips are side details that change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Change 45,000 to about 35,000 in the memo and the workbook's notes sheet, then recalculate January's 34,000 on the same counting basis as the main table, or state the different basis.
- **30 minutes** (counts). Change 45,000 to about 35,000 in the memo and the workbook's notes sheet, then recalculate January's 34,000 on the monthly table's counting basis, probably nearer 27,000, and state that basis.
- **35 minutes**. Change 45,000 to about 35,000 in the memo and the workbook's notes sheet, then recalculate January's 34,000 on the monthly table's counting basis and correct it in the memo.

### Confirmed mistakes

Mistakes that matter:

1. The memo says about 45,000 kWh of the colder setting's 2025 cost came before the first Casa Dorada load. The workbook's own monthly table gives about 35,000. The 34,000 kWh quoted for January also appears to use the different, unexplained counting basis. *(fact or figure)*

Slips that would do no harm:

1. The memo gives 57 kW against 35 kW as the power of the condenser fans. Those readings also include the spray pumps, which run all the time. The 22 kW rise and the conclusion drawn from it still hold. *(wording)*
2. A workbook note says 153 freezing-log rows share a lot number with another row. The correct count is 160. Every row was kept, so no result changes. *(fact or figure)*

The verdict: Sound, clear work: it explains the increase, finds the faulty meter and the trapped air, sets a fair retainage and supplies a working monthly check. One figure is wrong: the colder setting's cost before the new customer arrived is overstated by over a quarter.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds the misreading C-2 meter and the air trapped in the condensers, and turns both into reconciled figures and a defensible retainage amount. | It traces the hidden condenser air fault and the faulty C-2 meter, then turns both into a reconciled account and an exact retainage figure. | It finds the hidden condenser air fault and the misreading C-2 meter, then turns both into a defensible retainage figure and a reconciled account. |
| What holds it back | The memo's side figures for the cost of the colder setting, 45,000 and 34,000 kWh, do not match the workbook's own monthly table. | The memo's side figures for the suction setting's cost (45,000 and 34,000 kWh) do not match the workbook's own monthly table. | The memo's side figure for the colder setting's cost before Casa Dorada arrived, 45,000 kWh, conflicts with the workbook's own monthly table, about 35,000. |
| Why this grade | All four questions get usable answers tied to the utility meter, and the hidden meter and condenser faults are caught. The confirmed errors touch side figures only, not the retainage, fault finding or forecast. Most professionals would miss something larger. | All four questions get clear, usable answers, backed by evidence many engineers would miss, plus a working monthly check. The confirmed errors are in side remarks and change neither the payment, the fault finding nor the forecast. | All four questions get clear, evidence-backed answers, and the monthly check works. Many engineers would miss the faulty meter or the trapped air. The confirmed errors touch side figures, not the payment, the fault or the forecast. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Summed all 762 days of utility intervals: 6,318,342.7 kWh in 2024, 6,669,098.5 in 2025 and 17,420.6 on February 29. All monthly totals match, and the cause table sums to +350,756.
- Reran the Exhibit C saving hour by hour from the historian with my own compressor curves: 297,600 kWh against their 297,000. The 66% share, \$18,453.60 release and \$9,506.40 kept are correct under clause 7.
- C-2 meter: the April 17 keypad-to-historian ratios average 1.50, so the two-thirds reading holds. My utility-meter-only check gave about 36 kW against their 38.8.
- Air in condensers: recomputed ammonia saturation against header pressure. It is zero through early June 2025, rises from mid-June and levels off near 31 psi. It is still 31 psi in January 2026, matching the work.
- Cost of the air fault: my independent plant model gives about 190,000 kWh in 2025 against their 209,000 +/- 20,000. January is 17,600-17,800 against 18,053.
- Dock trucks: the regression step is 780 kWh per weekday, about 56 per truck. This agrees.
- Suction setting: about 14-15% more compressor capacity, which agrees with their 15%. The kWh used before Casa Dorada's first load does not agree (see mistake 1).
- 2026 forecast: my independent hourly simulation is within 1.5% in every month from February to December.
- Monthly Check: filled February to December with 2024 and then 2025 weather, with and without a cleared date, and recalculated. Weather, expected figure, limits, verdict and running total all worked.
- Checked log dates, names, pounds handled (-5.8%), Casa Dorada's one-third share of pounds frozen, arrival temperatures, SS-1 figures and Exhibit C terms against inputs: correct.
- Viewed both memo pages and the workbook page images: the memo is two pages and the tables and charts are readable.

Inspector 2:

- Meter totals: 762 days of interval data sum to 6,318,342.7 kWh in 2024, 6,669,098.5 in 2025 and 579,515.9 in January 2026. All match, and the causes plus the unexplained part sum to +350,756.
- Exhibit C saving: I refitted the C-1 and C-2 power curves and ran 2024 load hour by hour through the new sequence. I got about 297,000 to 298,000 kWh, against 297,000 submitted. The release of \$18,453.60 and the \$9,506.40 kept follow from clause 7.
- C-2 meter: the April 17 keypad readings divided by the historian readings give about 1.50 at all four steps, so the two-thirds reading is confirmed.
- Utility-only check of the drive: my daily regression gives about 37 kW, consistent with the submitted 38.8 +/- 5.5 kW.
- Drive at present loads: my figure is about 209,000 kWh a year, against 210,000 submitted.
- Air in the condensers: I recomputed air pressure from head pressure and drain temperature. It is zero through May 2025, rises from mid-June, and holds at 30 to 31 psi from October through January. Monthly and weekly values match.
- Air fault in kWh: my separate plant model gives monthly figures that are somewhat lower in summer but within the stated yearly range. Compressor load also rises with head pressure, which supports the higher submitted figures.
- 2026 forecast: my own hourly model on the approved plan, averaging 2024 and 2025 weather, gives 6.85 million kWh for February to December against 6.80 million. Every month is within 1.5 percent.
- Monthly Check: I filled February to December with weather, plan volumes and meter readings and recalculated. It returned WITHIN LIMITS for a healthy plant and ABOVE LIMIT when the fault was left in after a clearing date. The running total also worked.
- Suction setting: I recalculated the use before September 22 and compared it with the workbook's monthly table. The memorandum's 45,000 kWh does not agree with that table.
- Facts quoted from the log, lot log, throughput report and emails (dates, 92 F and 38 F, one third of pounds frozen, 6 percent fewer pounds, 56 kWh per truck): all agree with the inputs.
- Duplicate lot numbers: I counted 160 rows that share a number, not 153.
- Page images: the memorandum is two pages and readable, and the charts match the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. UTILITY METER. 2024: 6,318,343 kWh (366 days). 2025: 6,669,099 kWh. Change +350,756 kWh (+5.6 percent). January 2026: 579,516 kWh.
   - The work **agrees**
2. BRIDGE, best estimates in kWh with accepted ranges. Leap day -17,000. Weather +57,000 (30,000 to 80,000). Throughput +137,000 (100,000 to 180,000). Suction lowered to -42 F on August 18 +130,000 (95,000 to 170,000). Air in system from June 11 +194,000 (160,000 to 235,000). Truck chargers from September 29 +60,000 (50,000 to 75,000). Drive, April 17 to December 31, -212,000 (accept -180,000 to -250,000). Remainder about +2,000. The causes interact, so figures shift with the order in which they are separated; that is why ranges are given. Any sound order is acceptable if the table ties.
   - The work **agrees**
3. UNMETERED LOAD (utility meter minus all submeters). 80 to 99 kW in every month of 2024. From April 17, 2025 it rises about 40 kW, growing to about 55 kW by September, with C-2 uncorrected, then about 30 kW more from September 29. Multiplying C2\_KW by 1.5 from 04/17/2025 08:00 removes the first step completely and leaves only the chargers.
   - The work **agrees**
4. TRES RIOS CLAIM. (185.34 - 101.93) x 8,760 = 730,700 kWh. Correct C-2 average is about 152.9 kW, which cuts the claim to about 284,000. C-1 rose by about 58 kW on average over the same dates, so the group as a whole used more than in 2024, because of load, suction and air. The raw group comparison is therefore not a saving either and has to be adjusted.
   - The work **agrees**
5. DRIVE SAVING ON EXHIBIT C TERMS. Method 1: fit low-temperature group kW on 2024 daily data against temperature, humidity, blast heat, working days and condensing temperature, then apply to April 18 to June 10, 2025. Corrected actual is 34 kW lower, or about 301,000 kWh a year. Method 2: take the slide valve power curve before the drive and the speed curve after it, apply both to 2024 hourly loading: about 299,000. Method 3: pooled regression on all data: about 343,000. Including reduced condenser fan energy gives about 307,000. Best estimate 300,000, or 67 percent of 450,000. Retainage 27,960 x 300,000 / 450,000 = \$18,640 released and \$9,320 kept. The air fault is plant condition under sections 5 and 9, so it may not be charged to Tres Rios.
   - The work **agrees**
6. AIR IN SYSTEM. Saturation temperature at discharge pressure minus COND\_DRN\_F, monthly average in F: about 1.3 in every month to May 2025, then Jun 2.1, Jul 5.0, Aug 7.4, Sep 10.5, Oct 13.3, Nov 14.2, Dec 14.6, Jan 14.8. Equivalent air pressure about 10 psi in July and 30 psi from October. Useful ammonia points: 130 psig is about 77 F; 180 psig is about 95 F. A marker may accept 'liquid backing up in the condensers' only as an alternative to be ruled out, since the purger record and slow growth point to air. Extra kWh by month, about: Jun 3,000, Jul 19,000, Aug 33,000, Sep 50,000, Oct 58,000, Nov 30,000, Dec 17,000, Jan 18,000. These monthly figures sum to about 209,000 for 2025 because they are measured last, with all other changes in place; 194,000 is the figure averaged over orders. Either is right. A check by rule of thumb, 1.2 to 1.5 percent of compressor power per F of condensing temperature plus the extra fan power, gives about 211,000.
   - The work **agrees**
7. 2026 EXPECTATION, healthy plant, average 2024 and 2025 weather, approved plan, thousand kWh: Feb 516, Mar 564, Apr 563, May 598, Jun 629, Jul 707, Aug 703, Sep 660, Oct 612, Nov 543, Dec 557. Total 6,654. With the air fault uncorrected: Feb 534, Mar 590, Apr 598, May 649, Jun 694, Jul 777, Aug 772, Sep 727, Oct 664, Nov 568, Dec 574. Total 7,147. A simpler model built from the 2024 daily regression plus fixed adjustments gives about 6,790, also acceptable. Other reasonable choices of normal weather are acceptable if stated. A good 2024 daily model has an error (CV(RMSE)) near 1.5 percent; monthly errors are about 1 percent or less, so limits of 2 to 4 percent are sound. January 2026 is a fair test: a healthy plant would have used about 562,000 to 574,000 kWh against 579,516 actual.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- C-2 power meter lost one of three phases when the feeder was re-pulled on April 16, 2025 (engine room log). It has read two thirds of true power since. Seen by comparing the drive commissioning table in the Tres Rios PDF with the historian for the same hours, or by the step in utility meter minus submeters. A professional multiplies by 1.5 and does not treat the gap as new building load.
- The drive work also changed sequencing. C-1 now carries the base load, so C-2 alone overstates any saving. Exhibit C section 3 requires the whole low-temperature group. The text of the Tres Rios statement mentions the sequence change but its calculation ignores the result.
- Air has collected in the ammonia system since purger AP-1 was valved out on June 11, 2025. The log never says it was returned to service; the kit arrived July 30, was not in the fall maintenance list, and was still on the shelf on January 14, 2026. Proof needs ammonia saturation tables, which are not supplied: compare DISCH\_PSIG with COND\_DRN\_F. Cleaning the condensers did not help, which counts against scale. Suction below atmospheric pressure is how air gets in, and the August 18 change made the vacuum deeper.
- In cool weather the head pressure control hides the fault by running the condenser fans harder, so the gauge reads a normal 130 psig. Mr. Spencer's email says the matter is resolved. The drain temperature and condenser power show that it is not.
- 2025 was cooler but more humid than 2024. A model using outdoor temperature alone gives weather the wrong sign. Wet bulb must be calculated from the roof station data.
- Total pounds fell 6 percent while blast freezing pounds rose 11 percent. Freezing a pound takes many times the cooling of storing one, so business volume raised consumption. Mr. Maldonado's argument from total pounds points the wrong way.
- The drive saving and the air fault nearly cancel on the utility meter. A single before-and-after model of the whole building shows about 170,000 kWh more use after the drive, which looks like no saving. The seven weeks from April 18 to June 10, 2025 are the only clean period, with the drive in and nothing else changed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that the C-2 power meter has under-read by one third since April 17, 2025, and corrects it. | States that point C2\_KW has read about two thirds of true power since 04/17/2025 (accept a ratio of 0.64 to 0.69), corrects by about 1.5, and proves it from at least one independent source: the drive commissioning readings (173, 213, 252, 279 kW against about 115, 141, 169, 185 kW in the historian), or the jump of about 40 kW in utility meter minus submeters on that date. About 313,000 kWh of 2025 use was hidden (accept 290,000 to 335,000 if quoted). |
| c2 | 6 | Weather effect on 2025 consumption uses humidity or wet bulb, not outdoor temperature alone, and is a small increase. | Weather added roughly 30,000 to 80,000 kWh (best estimate 57,000), and the work explains that 2025 was cooler than 2024 by thermometer (about 10 percent fewer cooling degree days) but more humid from July to October, which raises condensing pressure on evaporative condensers. |
| c3 | 6 | Shows warehouse volume raised consumption although total pounds fell 6 percent, because blast freezing rose. | Throughput added 100,000 to 180,000 kWh (best estimate 137,000), before any effect of the lower suction setting. Based on freezing heat (pounds times about 120 to 140 BTU per lb) or blast pounds, not total pounds. Blast pounds rose from 45.7 to 50.8 million. |
| c4 | 6 | Separates the August 18, 2025 suction setpoint change and gives its kWh effect. | Lowering low-temperature suction from -37 F to -42 F added 95,000 to 170,000 kWh in 2025 (best estimate 130,000, about 30,000 to 45,000 a month), and is tied to the Casa Dorada business. It is a decision the company made, so it is not a fault. |
| c5 | 5 | Isolates the electric dock truck charging load from the rest of the unmetered load. | Chargers added 50,000 to 75,000 kWh from September 29 to December 31 (best estimate 60,000), found from or checked against the unmetered load after the C-2 correction. |
| c6 | 7 | The causes add up to the utility meter change of +350,756 kWh, with the leftover shown openly. | A signed table totals +350,756 kWh (rounding is fine). It includes the leap day (2024 had 366 days, about -17,000 kWh) and the drive as a reduction, shows an unexplained remainder no larger than 40,000 kWh, and counts the C-2 meter fault as zero because it does not affect the utility meter. |
| c7 | 11 | Annual drive saving on Exhibit C terms is between 255,000 and 350,000 kWh. | Verified saving of 255,000 to 350,000 kWh a year (best estimate 300,000), for C-1, C-2 and C-4 together, at 2024 weather, volume, suction and healthy head pressure, using corrected C-2 power. Must explain that Tres Rios counted C-2 alone while load moved to C-1. |
| c8 | 5 | Recommends a pro rata retainage release that follows from its own verified saving. | Release = \$27,960 x verified saving / 450,000. At 300,000 kWh this is about \$18,640. Accept \$15,800 to \$21,750, with the arithmetic agreeing with the worker's own saving and a clear recommendation Ms. Dean can send. |
| c9 | 11 | Identifies air (non-condensable gas) in the ammonia system, with the purger out of service since June 11, 2025. | Names air or non-condensable gas on the condensing side as the abnormal load, dates it from June 11, 2025 when purger AP-1 was valved out, and proves it by comparing discharge pressure with condenser drain temperature using ammonia saturation properties. The gap grows from about 1 F to about 14 or 15 F (roughly 30 psi of air). Notes that the repair kit is still on the shelf, or that no log entry returns AP-1 to service. |
| c10 | 8 | States that the fault is still present in January 2026 even though head pressure is back at 130 psig. | Says the fault continues and explains why the gauge looks normal: in cool weather the condenser fans run more to hold 130 psig, so the cost moves to the fans. Evidence: January drain temperature about 62 to 64 F against 75 F in prior winters, or condenser power about 57 kW against 33 to 35 kW in prior Januaries. Says the cost will rise again in warm weather. |
| c11 | 6 | Gives monthly kWh for the abnormal consumption that peak in autumn and fall in winter. | June to December 2025 total of 160,000 to 235,000 kWh (best estimate 195,000), shown by month, peaking in September or October at 40,000 to 70,000 and running 9,000 to 25,000 in December and January. Expected about: Jun 3,000, Jul 19,000, Aug 33,000, Sep 50,000, Oct 58,000, Nov 30,000, Dec 17,000, Jan 18,000. |
| c12 | 8 | February to December 2026 expectation totals 6.4 to 6.9 million kWh and describes a healthy plant. | Eleven monthly values totaling 6,400,000 to 6,900,000 kWh (best estimate 6,650,000), based on the 2026 plan and including the drive, -42 F suction and truck charging, with the air problem left out. Summer months 620,000 to 750,000. Warns that actual use will run above this until the purger is working (about 490,000 kWh over the period). |
| c13 | 6 | The monthly check sheet works: entering weather, volumes and meter reading returns a within or outside limits result. | Test it by typing a month's values. Expected kWh recalculates from live formulas, the result flags correctly, and inputs are ones Mr. Willis can get (monthly averages or totals). Limits are about 2 to 4 percent and come from the model's own monthly error, so a 50,000 kWh excess would be flagged. |
| c14 | 6 | The memo lets non-engineer owners understand the answer and replies fairly to each explanation offered. | Two pages or fewer, main answers first, plain words, measured facts separated from estimates with a range or confidence for each. Answers Mr. Powell (hot summer), Mr. Maldonado (fewer pounds), Mr. Spencer (head pressure cured itself) and Tres Rios, saying what each had right and wrong. |

Fatal mistakes:

- Accepts the Tres Rios figure of 730,700 kWh or recommends releasing the full \$27,960 retainage.
- Concludes that the drive saves nothing because total consumption rose, and recommends releasing none of the retainage.
- Tells the owners that nothing in the plant is abnormal now, or that the head pressure problem is over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
