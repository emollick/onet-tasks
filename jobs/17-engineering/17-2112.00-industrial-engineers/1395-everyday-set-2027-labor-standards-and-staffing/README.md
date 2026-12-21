# Set 2027 labor standards and staffing

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › everyday assignment for O\*NET task 1395

> **O\*NET task:** Apply statistical methods and perform mathematical calculations to determine manufacturing processes, staff requirements, and production standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn time studies, work sampling and a returns forecast into labor standards, monthly headcount and test rack needs for a device refurbishing center. |
|:---|:---|
| Employer (invented) | Brantwell Supply Chain Services (over 5,000 employees), Jackson Device Renewal Center, Jackson, MS |
| To hand over | Excel workbook with one-page schedules and supporting calculations |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Bergstrom, Crescent Pines Broadband  
> **To:** William Robinson, Brantwell Supply Chain Services  
> **Cc:** Arthur Morales, Chidi Fernandez  
> **Date:** Friday, December 11, 2026  
> **Subject:** Exhibit C submission for 2027: labor standards, headcount and racks, Jackson
>
> William,
>
> We need Brantwell's annual Exhibit C submission for the Jackson Device Renewal Center: the 2027 labor standards from the November joint study, the headcount by month for January through June, and the number of test racks by month.
>
> Please send one Excel workbook (.xlsx). Put Schedules C-1, C-2 and C-3 together on the first sheet, set to print on one page, because I will hand that page round at our approval meeting on Friday the 18th. Put the supporting calculations on the sheets behind it, with live formulas, so Chidi can trace any figure back to the readings.
>
> On C-2 and C-3, show the difference from what is in place now. Today you have 20 processing associates, 2 test technicians and 5 repair technicians on the roster, and 7 of our racks on the floor. I have to approve any added heads before you recruit, and racks come out of my capital budget, so I need to see which months are short.
>
> If a standard is going in as provisional, say so on the first page, with the cycles still to be taken.
>
> Attached:
>
> - SOW_CPB-2024-117_Exhibit_C.pdf: the exhibit, with the 2026 standards in the table at the end
> - Time_Study_Sheets_Nov2026.xlsx: the seven studies Thuy and Chidi took
> - Work_Sampling_Nov2026.csv: the 80 tours from the same two weeks
> - Route_History_2026.xlsx: Arthur's unit counts, January through November
> - Receipts_Forecast_1H2027.xlsx: our forecast, Issue 3, with your working days
>
> I need it by noon on Thursday, December 17.
>
> Thank you,
>
> Denise Bergstrom  
> Director of Device Operations  
> Crescent Pines Broadband

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Receipts\_Forecast\_1H2027.xlsx](inputs/Receipts_Forecast_1H2027.xlsx) · Excel workbook, 8 KB
- [Route\_History\_2026.xlsx](inputs/Route_History_2026.xlsx) · Excel workbook, 7 KB
- [SOW\_CPB-2024-117\_Exhibit\_C.pdf](inputs/SOW_CPB-2024-117_Exhibit_C.pdf) · PDF, 7 KB
- [Time\_Study\_Sheets\_Nov2026.xlsx](inputs/Time_Study_Sheets_Nov2026.xlsx) · Excel workbook, 22 KB
- [Work\_Sampling\_Nov2026.csv](inputs/Work_Sampling_Nov2026.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Exhibit\_C\_2027\_Submission\_Jackson.xlsx](output/Exhibit_C_2027_Submission_Jackson.xlsx) · Excel workbook, 84 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The Exhibit C workbook for 2027 is attached. January and May are short. Each needs 4 more processing associates, 1 more repair technician and 1 more test rack. The current roster and racks cover the other four months.
>
> | | Now | Jan | Feb | Mar | Apr | May | Jun |
> |---|---|---|---|---|---|---|---|
> | Processing associates | 20 | **24** | 20 | 18 | 18 | **24** | 20 |
> | Test technicians | 2 | 2 | 2 | 1 | 1 | 2 | 2 |
> | Repair technicians | 5 | **6** | 5 | 5 | 5 | **6** | 5 |
> | Test racks | 7 | **8** | 7 | 6 | 6 | **8** | 7 |
>
> **For your approval**
> - **Added heads:** 4 processing associates and 1 repair technician, for January and May.
> - **Added rack:** 1 rack, which covers both months.
>
> **Timing:** Approval on the 18th leaves little time to recruit before January 4. With today's roster and no overtime, January's unfinished work would clear during March. May's would still be open at the end of June. The hours are on the Range sheet.
>
> **Two standards are provisional**
>
> | Standard | 2027 minutes per unit | Precision reached (±5% required) | Total cycles required | Cycles still to take |
> |---|---|---|---|---|
> | Op 30, set-top box | 2.113 | ±7.3% | 39 | 21 |
> | Op 40, bench repair | 9.863 | ±9.6% | 103 | 75 |
>
> - **Effect on repair heads:** The added repair technician is needed even at the low end of the Op 40 range. At the high end, January and May would need 7, and February and June would need 6.
> - **Effect on processing associates:** At the low end of the Op 30 range, January would need 23 instead of 24. May stays at 24.
>
> The other five standards are final.
>
> **Please confirm**
> 1. **When do the 60 days for the restudies start?** The exhibit does not say. I counted from January 4, which gives March 5. Counting from approval on the 18th would give February 16.
> 2. **Chidi and Arthur: was the operator on the Op 30 set-top box study a test technician?** The same person was studied on Op 20 and had six weeks on Op 30. Exhibit C does not exchange test technicians with other pools. I used the study as taken and suggest an experienced processing associate for the restudy.
>
> **For Chidi:** Each study tab repeats the study sheet cell for cell, with the calculation below it. I left out operator names and employee numbers because the workbook may be passed around. The delay allowance came to 5.8%. Route percentages use June through November.
>
> The first sheet prints on one letter page and has an approval line at the foot.
>
> Files are in output/:
> - Exhibit_C_2027_Submission_Jackson.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the standards, headcount and rack numbers from the original readings and they all match. The first page prints on one sheet, shows the short months and flags both provisional standards with cycles still to take.
- **Nothing** (counts). I recalculated every standard, headcount and rack figure from the original readings and all matched. The first page fits one sheet and shows the short months, differences and provisional standards, with live calculations behind it.
- **Nothing**. I recalculated the labor standards, delay allowance and route percentages from the source files and they match. The first page fits one sheet and shows short months, added heads and racks, and provisional standards with cycles still to take.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be relied on: standards, headcount and rack figures all match a fresh recalculation from the source files. The one-page front sheet clearly shows the January and May shortages and the two provisional standards, and live formulas trace back to the readings.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | One printable page gives the correct standards, shortages by month and provisional items, and every figure traces by live formula to the original stopwatch readings. | One printable page shows exactly which months are short of people and racks, and every figure traces by live formula to the raw readings. | Every standard, headcount and rack figure follows the contract's rules and traces by live formula from the first page back to raw readings. |
| What holds it back | The useful finding on what happens if nobody is added sits on a back sheet, and the front page's small print is dense. | The set-top box cleaning study used an operator with only six weeks on that job, and this is noted only on a back sheet. | The first page is dense in small type, and useful points such as the backlog if nobody is added stay on back sheets. |
| Why this grade | The director can hand round page one as it stands. The numbers follow the contract's rules, short months stand out, provisional standards show cycles remaining, and added checks test how firm the headcount is. | It follows the contract's calculation rules closely, with no significant errors found. It answers the director's approval questions on one page, flags both provisional standards with cycles remaining, and adds a useful check on how headcount could move. | The numbers are right and the one-page summary shows January and May short. Both provisional standards are flagged with cycles still to take. Few professionals would also add working checks and a test of how uncertain the repair headcount is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the labor standards, headcounts and rack counts from the source files, and they all match. The first page prints on one sheet, shows the short months and flags both provisional standards. The supporting formulas are live.
- **Nothing** (counts). I recalculated the labor standards from the raw readings and they matched. The staffing and rack figures follow the contract rules. The first page prints on one sheet and clearly shows short months and provisional standards.
- **Nothing**. I reworked the standards, headcounts and rack counts from the original readings and they match. The first page fits one sheet, shows the short months and the provisional standards with cycles remaining, and the calculations behind it trace.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is correct and ready to use. Its standards, headcount and rack figures all hold up against the source files, the one-page summary shows January and May short and flags both provisional standards, and every figure traces back through live formulas.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The one-page schedules show correct standards, short months and provisional cycles at a glance, and every figure traces by live formula to the readings. | Every standard, headcount and rack figure recomputes correctly from the raw readings, and the one-page summary shows exactly which months are short. | Every standard recalculates correctly from the raw readings, and one clean page shows exactly which months are short of people and racks. |
| What holds it back | The first page does not say that January hires can hardly be in place in time; that warning sits only in the message. | It raises the unsuitable set-top box study operator and the restudy start date in the message and back sheets, not on the page being circulated. | The doubt about the set-top box study's operator and the backlog consequences sit in the message and back sheets, not on the approval page. |
| Why this grade | I recalculated the delay allowance, route percentages, headcount and racks, and all matched. The approval page is ready to hand round, and the work flags the weak studies, an unsuitable study operator and the backlog without hiring. | I recalculated the results from the source files and they matched throughout. The approval page is clear and prints on one sheet, the formulas trace back to the readings, and it adds useful warnings about uncertainty and recruiting time. | My recalculation of the standards and delay allowance from the raw data matched. The one-page summary is ready for the meeting, formulas trace back to readings, and it adds useful warnings about provisional figures and recruiting time. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked D from the 80 tours, leaving out the voided tour 46: 107 / 1,843 = 5.8%. Matches.
- Rebuilt all seven standards from the raw readings (marked readings out, ratings, prorated irregular elements, 1.148 multiplier): 1.018, 0.292, 2.942, 2.113, 9.863, 2.564, 2.330. All match.
- Worked precision with Student's t on the usable cycles. Only Op 30 set-top box (±7.3%, 39 total, 21 to take) and Op 40 (±9.6%, 103 total, 75 to take) miss ±5%. Matches.
- Pooled route percentages for June to November: gateway 4.2/16.7/78.3/93.6, set-top box 8.7/11.6/63.9/95.0. Every history row balances. Matches.
- Checked the 2027 working days against the calendar and site holidays: 20, 20, 23, 22, 20, 21. Correct.
- Recalculated standard hours and heads. Processing 24/20/18/18/24/20, test 2/2/1/1/2/2, repair 6/5/5/5/6/5. All match, and so do the shortfalls against the 20/2/5 roster.
- Recalculated racks with run time plus the Op 20 load time, retests included: 8/7/6/6/8/7, so one short in January and May. Matches.
- Checked the 2026 standards, percent changes and units per hour against Table C-A. Correct.
- Compared the copied study readings, sampling rows, route counts and forecast with the inputs cell by cell. The only differences are the operator names and numbers, which the message says were left out, and reworded titles and notes.
- Recalculated the workbook in LibreOffice: no errors and no changed values. Formulas are live from the readings through to the first sheet.
- Checked the message's claims on the low and high ends of the ranges, when unfinished work clears, and the March 5 and February 16 dates. All hold.
- Rendered the workbook. The first sheet fits one letter page, is readable, and shows C-1, C-2, C-3, the differences, and the provisional flags with cycles still to take.

Inspector 2:

- Recomputed all seven standards from the raw study readings (marked readings out, irregular elements prorated, 1.148 multiplier): 1.018, 0.292, 2.942, 2.113, 9.863, 2.564 and 2.330 all match Schedule C-1
- Recomputed delay allowance D from the sampling CSV with tour 46 voided: 107 / 1843 = 5.8%, matches
- Recomputed precision and cycles required with Student's t: Op 30 set-top box ±7.3%, 39 required, 21 to take; Op 40 ±9.6%, 103 required, 75 to take; the other five are within ±5%. All match
- Recomputed pooled June to November route percentages: gateway 4.2/16.7/78.3/93.6, set-top box 8.7/11.6/63.9/95.0, match
- Recomputed standard hours and headcount by pool and month: processing 24/20/18/18/24/20, test 2/2/1/1/2/2, repair 6/5/5/5/6/5, match C-2 and the message
- Recomputed rack hours and racks: 8/7/6/6/8/7, match C-3 and the message
- Checked 2027 working days against the calendar and the stated holidays: 20/20/23/22/20/21 are right
- Compared the study, route, forecast and sampling tabs with inputs: every reading and count is identical; only operator names and numbers, titles and some notes were changed or dropped, and the message discloses the operator omission
- Checked the message's claims on range effects, backlog clearing and restudy dates (March 5 and February 16) against the Range sheet and by date arithmetic: they hold
- Recalculated the workbook in LibreOffice: no changed values and no errors; formulas are live back to the readings
- Rendered the print: the first sheet fits one letter page, is legible, and shows C-1, C-2, C-3, the differences, the short months, and provisional status with cycles still to take

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Unavoidable delay allowance D = 5.8%: 107 D1-D4 observations / 1,843 working observations, with voided tour 46 left out. Total allowance P + F + D = 5.0 + 4.0 + 5.8 = 14.8%.
   - The work **agrees**
2. Proposed standards, minutes per unit (mean of unmarked readings x rating, plus prorated irregular elements, x 1.148): Op 10 1.018; Op 20 0.292 (4.671 per 16-unit load); Op 30 gateway 2.942; Op 30 set-top 2.113; Op 40 9.863; Op 50 gateway 2.564; Op 50 set-top 2.330.
   - The work **agrees**
3. Change from 2026 standards: Op 10 +0.3%; Op 20 -6.4%; Op 30 gateway -6.3%; Op 30 set-top +2.6%; Op 40 -3.8%; Op 50 gateway -0.8%; Op 50 set-top -6.0%.
   - The work **agrees**
4. Precision at 95% (complete unmarked cycles, Student's t): Op 10 3.4%, Op 20 2.9%, Op 30 gateway 4.1%, Op 30 set-top 7.3%, Op 40 9.6%, Op 50 gateway 2.9%, Op 50 set-top 3.4%. Two are PROVISIONAL: Op 30 set-top needs 39 cycles in total (18 usable, 21 more) and Op 40 needs 103 in total (28 usable, 75 more), using t at the cycles observed.
   - The work **agrees**
5. Route percentages pooled June-November 2026: gateway triage scrap 4.2%, first-test failure 16.7%, repaired 78.3%, retest pass 93.6%; set-top box 8.7%, 11.6%, 63.9%, 95.0%.
   - The work **agrees**
6. Headcount January to June 2027 (standard hours / (working days x 7.5 x 0.93 x 0.95), rounded up by pool): processing 24, 20, 18, 18, 24, 20; test 2, 2, 1, 1, 2, 2; repair 6, 5, 5, 5, 6, 5. Against the roster of 20 / 2 / 5, January and May are each short 4 processing associates and 1 repair technician; no other month is short.
   - The work **agrees**
7. Standard hours January to June: processing about 3,074, 2,536, 2,626, 2,511, 3,101, 2,666; test about 167, 138, 143, 136, 168, 144; repair about 754, 623, 645, 617, 766, 657.
   - The work **agrees**
8. Test racks January to June: 8, 7, 6, 6, 8, 7 (7.37, 6.09, 5.48, 5.48, 7.49, 6.12 before rounding). Loads, including retests, x (26.0 or 18.0 run minutes + 4.67 load time) / (days x 450 min x 0.90). Against 7 in place, January and May are each short one rack.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
