# Complete a custodial crew's biweekly time sheets

[All jobs](../../../README.md) › [Office support](../../README.md) › [Payroll and Timekeeping Clerks](../README.md) › everyday assignment for O\*NET task 2524

> **O\*NET task:** Complete time sheets showing employees' arrival and departure times.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in two-week time sheets for seven custodians from phone clock-in records, a paper sign-in sheet and correction slips, showing arrivals, meals, departures and hours. |
|:---|:---|
| Employer (invented) | Medicine Bow Facility Services, Cheyenne, WY |
| To hand over | Excel workbook of seven completed time sheets, one tab per employee |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kelly Hart <khart@medbowfacility.com>  
> **To:** Timekeeping <timekeeping@medbowfacility.com>  
> **Date:** Monday, September 14, 2026, 8:31 AM  
> **Subject:** Fwd: Crew times for 214 and 231, period ending 9/12
>
> Good morning,
>
> I hope you had a lovely weekend. Floyd's crew times are in, and his note is below.
>
> Would you please complete the time sheets for all seven of his people for August 30 through September 12? Each person gets a TK-4 showing every arrival, meal and departure, the hours for each shift, any coded time, and the week totals. I've added the blank form and Section 4 of our guide, which covers rounding, travel between sites and the rest.
>
> Please put them in one Excel workbook, with a tab for each person in the same order as Floyd's crew sheet, and each tab printing on a single page. Leave the signature lines empty. Floyd will print them for signing at Wednesday's crew meeting, so I'd love to have the workbook by the end of the day tomorrow.
>
> Thank you so much. I know the phone outage makes this one slower than usual, and I'm grateful for your care with it.
>
> Kelly
>
> ---------- Forwarded message ----------  
> **From:** Floyd Khoury <fkhoury@medbowfacility.com>  
> **To:** Kelly Hart <khart@medbowfacility.com>  
> **Date:** Monday, September 14, 2026, 7:52 AM  
> **Subject:** Crew times for 214 and 231, period ending 9/12
>
> Morning Kelly,
>
> Here's everything for my two buildings: the call detail from the phone system, my crew sheet (time off and extra work are on the second tab), and the signed slips for missed calls.
>
> The call-in line at 214 was dead from Tuesday morning the 8th until early Friday afternoon the 11th, so the crew used the paper sign-in sheet there. I've scanned that too. The phone at 231 worked the whole time.
>
> They put in a good two weeks. Thanks for looking after them.
>
> Floyd

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TK-4\_biweekly\_time\_sheet\_blank.xlsx](inputs/TK-4_biweekly_time_sheet_blank.xlsx) · Excel workbook, 8 KB
- [call\_detail\_214\_231\_20260830-20260912.csv](inputs/call_detail_214_231_20260830-20260912.csv) · CSV table, 14 KB
- [crew\_sheet\_214\_231\_PE\_2026-09-12.xlsx](inputs/crew_sheet_214_231_PE_2026-09-12.xlsx) · Excel workbook, 7 KB
- [missed\_call\_slips\_0830-0912.pdf](inputs/missed_call_slips_0830-0912.pdf) · PDF, 683 KB
- [sign\_in\_sheet\_site214\_sep8-11.pdf](inputs/sign_in_sheet_site214_sep8-11.pdf) · PDF, 326 KB
- [timekeeping\_guide\_section\_4.pdf](inputs/timekeeping_guide_section_4.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TK-4\_time\_sheets\_214\_231\_PE\_2026-09-12.xlsx](output/TK-4_time_sheets_214_231_PE_2026-09-12.xlsx) · Excel workbook, 33 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Good morning Kelly,
>
> The time sheets for Floyd's seven people are finished for August 30 through September 12. They are in one workbook, with a tab for each person in crew-sheet order. Each tab prints on one page, and the signature lines are empty.
>
> | Employee | Worked incl. travel, week 1 | Worked incl. travel, week 2 | Over 40 | Coded hours | Period total |
> |---|---|---|---|---|---|
> | Anthony Reynolds | 41.25 | 32.50 | 1.25 | HOL 8.00 | 81.75 |
> | Arjun Castillo | 48.00 | 24.00 | 8.00 | HOL 8.00, VAC 8.00 | 88.00 |
> | Donna Patterson | 36.75 | 32.00 | 0.00 | HOL 8.00, SIC 3.50 | 80.25 |
> | Hassan Bryant | 40.00 | 34.75 | 0.00 | HOL 8.00 | 82.75 |
> | Michael Wood | 32.75 | 31.75 | 0.00 | HOL 8.00, SIC 8.00 | 80.50 |
> | Dwight Ford | 47.75 | 32.50 | 7.75 | HOL 8.00 | 88.25 |
> | Evelyn Carr | 16.00 | 16.50 | 0.00 | HOL 4.00, JUR 4.00 | 40.50 |
>
> All of the hours over 40 fall in week 1.
>
> **Two things for Floyd to confirm before signing on Wednesday**
> 1. **Michael, Thu 9/10:** His arrival call was at 6:24 PM for a 6:00 PM start, and there is no slip or note about it. I used the call, which gives 7.50 hours, and put "Late arrival" in Remarks.
> 2. **Anthony, Wed 9/9:** On the sign-in sheet his departure of 1:05 is crossed out and 2:05 AM is written in. I used 2:05, which fits his regular shift and gives 8.00 hours. At 1:05 it would be 7.00.
>
> **How I handled the less usual days**
> - **Phone outage at 214:** I used the sign-in sheet for September 8 through 10. Donna's Friday 9/11 line uses the sheet for her first three times and the phone for her departure. Hassan's times at 231 on those nights came from the phone.
> - **Dwight, Wed 9/9:** He was called back 13 minutes into his meal, so the break is paid and the shift is 8.50 hours.
> - **Dwight, Sun 9/6:** This shift ran into Labor Day morning. It is all entered on Sunday, with his holiday hours on Monday.
> - **Hassan, Labor Day:** He has 8.00 holiday hours plus 2.50 worked on the ceiling leak call-out.
> - **Keys pressed twice:** This happened once each for Anthony, Hassan and Michael. I used the first call each time and noted it in Remarks.
>
> The hours on each line are typed in, as the form expects, and only the totals calculate. If someone corrects a time at signing, that line's hours will need to be refigured by hand.
>
> The workbook is output/TK-4_time_sheets_214_231_PE_2026-09-12.xlsx.
>
> Timekeeping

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

- **Nothing**. Every time matches the phone records, sign-in sheet or signed slips. Hours, travel, holiday and leave follow the company guide. All seven sheets are in order, fit one page each and are ready to print for signing.
- **Nothing** (counts). All seven sheets match the phone records, sign-in sheet and signed slips. Hours, time-off codes and totals follow the company guide. Each tab prints on one page with signature lines blank, ready for signing.
- **Nothing**. Every time matches the phone records, sign-in sheet or signed slips, and the hours, travel, holiday and leave follow the guide. All seven sheets are in order, fit one page each and are ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All seven time sheets are complete and ready to print and sign. Every time matches the phone log, sign-in sheet or signed slips, and the hours, travel, holiday, sick and overtime figures follow the company guide. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every time and hours figure for all seven people matches the phone records, sign-in sheet and slips, with the rounding and meal rules applied correctly. | Every time, rounded hour, travel entry and code matches the phone log, sign-in sheet, slips and guide for all seven people. | Every shift's hours, travel, meals and coded time follow the guide exactly, including the short paid meal, holiday call-out and phone outage. |
| What holds it back | It comes with no cover note pointing Kelly to the unusual items, such as the overtime or the shifts settled by slips. | It has no cover note pointing Kelly to the judgment calls, such as the paid short meal or the corrected sign-in time. | It comes with no short note to Kelly pointing out the overtime or the unusual entries for a quick check. |
| Why this grade | I checked every time and shift total against the source records and found no errors, including the tricky short meal, holiday call-out and two-site travel. Most clerks would slip somewhere. It is ready to print and sign. | I rechecked every shift against the records and found no errors, including the tricky ones: double presses, a short paid meal, two-site travel and holiday call-out. Most clerks would slip somewhere. It is ready to print and sign. | All seven sheets are complete, in the right order, one page each and unsigned. Recalculating every shift found no errors, where most clerks would slip on at least one rounding, slip or source entry. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every time matches the phone records, sign-in sheet or signed slips, and the hours, travel, time off and totals follow the company's guide. All seven sheets print on one page with signatures blank, ready for Wednesday.
- **Nothing** (counts). Every time matches the phone records, sign-in sheet or signed slips, and the hours and totals follow the company's rules. The tabs are ready to print and sign, with the two doubtful entries pointed out.
- **Nothing**. Every time matches the phone records, sign-in sheet or signed slips, and the hours and totals follow the company guide. Each sheet fits one page, ready to print and sign, with two odd entries flagged for the manager.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All seven time sheets are complete and ready to print for signing. Every time matches the phone log, sign-in sheet or signed slips, the hours and totals are right, and the message flags the two entries worth confirming. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every arrival, meal, departure, rounded hour and total matches the phone log, sign-in sheet, slips and guide for all seven people. | Every time, rounding, travel entry, code and weekly total matches the phone records, sign-in sheet, slips and the company guide. | Every time, rounded hour, travel entry, code and weekly total agrees with the phone log, sign-in sheet, slips and guide. |
| What holds it back | Daily hours are typed in, so a time corrected at signing means refiguring that line by hand. | Line hours are typed rather than calculated, so any correction at signing must be refigured by hand. | Line hours are typed in, so any time corrected at signing means refiguring that line by hand, though the message says so. |
| Why this grade | I recalculated every shift and found no errors, even on the tricky days. The sheets are ready to print and sign, and the message flags the two entries worth confirming. Most clerks would slip somewhere. | I recalculated every shift and found no errors across seven people, despite a phone outage, missed calls and two-site nights. The sheets are ready to print, and the note flags the two entries Floyd should confirm. | I recalculated all seven sheets from the source records and found no errors, even on the tricky days. The message flags the two entries worth confirming before signing. Most clerks would slip somewhere in this much detail. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched every arrive, meal and depart time on all seven tabs to the call detail by script; the only times not in the phone record are the ones covered by the sign-in sheet or a slip.
- Read the scanned site 214 sign-in sheet (13 lines, 9/8 to 9/11) against the tabs: all times agree, including Anthony's corrected 2:05 AM and Donna's phone departure on 9/11.
- Read all seven slips against the tabs: each is applied to the right person, date, call and time, with P/S shown as the source.
- Recalculated hours for every line with quarter-hour rounding and the 30-minute meal rule: all match, including Dwight's 8.50 with the paid 13-minute meal.
- Recalculated Hassan's travel between 214 and 231 on all nine two-site nights: 0.25 each, entered on the second line and not repeated in hours worked.
- Checked HOL, VAC, SIC and JUR entries against the crew sheet and guide: all correct, including 4.00 holiday hours for part-time Evelyn and holiday plus 2.50 worked for Hassan.
- Compared all form labels and formulas with the blank TK-4: none changed; week totals, over-40 and period totals are correct.
- Compared the message's summary table and its statements with the workbook and inputs: all agree, including the 7.00 alternative for Anthony and the three double key presses.
- Checked names, employee numbers, titles, home sites, FT/PT and tab order against the crew sheet: all correct.
- Converted the workbook to PDF and viewed the pages: seven letter pages, one per person, remarks readable, signature and date lines empty.

Inspector 2:

- Rebuilt every shift for all seven people from the call detail, the sign-in sheet and the seven slips, and compared site, times, travel, hours and source line by line: every line agrees (the source shown as P/S on Dwight 9/9 is supported by his slip).
- Refigured each line with the quarter-hour rule (1-7 back, 8-14 forward) and the 30-minute meal rule: all hours match, including Dwight 9/9 at 8.50 with the paid 13-minute break.
- Hassan's two-site nights: both lines in order, 0.25 travel on the second line each night, travel not repeated in hours worked; totals 40.00 and 34.75.
- Coded time against the crew sheet and guide: HOL 8.00 full-time and 4.00 for Evelyn, VAC 8.00, SIC 8.00 and 3.50, JUR 4.00 all correct and on the right days.
- Week and period totals and hours over 40 recalculated: Anthony 1.25, Arjun 8.00, Dwight 7.75, others 0.00; all match the sheets and the table in the message.
- Keys pressed twice (Anthony 9/1, Hassan 8/31 shift, Michael 9/8): first call used and noted each time.
- Read the sign-in sheet and slips as images: all handwritten times were carried over correctly, including Anthony's corrected 2:05 AM.
- Compared each tab with the blank TK-4: all labels and formulas intact, names, numbers, titles, sites and FT/PT match the crew sheet, and tabs are in crew-sheet order.
- Checked page setup and all seven page images: one page per tab, nothing cut off or overlapping, signature and date lines empty.
- Checked the message's statements (Michael's 6:24 PM arrival, 7.00 hours if Anthony left at 1:05, outage handling, Labor Day call-out): all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: 63 shifts on 72 site lines (Hassan Bryant uses two lines on each of his 9 regular shifts). Every line has an arrival and a departure, entered to the minute on the day the shift started, so a 2:00 AM departure stays on the previous evening's line.
   - The work **agrees**
2. Hours worked including travel, week 1 / week 2: Reynolds 41.25 / 32.50; Castillo 48.00 / 24.00; Patterson 36.75 / 32.00; Bryant 40.00 / 34.75; Wood 32.75 / 31.75; Ford 47.75 / 32.50; Carr 16.00 / 16.50. Crew total 466.50. Each time is taken to the nearest quarter hour, and meals of 30 minutes or more are deducted.
   - The work **agrees**
3. Hours over 40, week 1 only: Reynolds 1.25, Castillo 8.00, Ford 7.75 (crew total 17.00). Nobody is over 40 in week 2, because holiday and vacation hours do not count toward the 40.
   - The work **agrees**
4. Coded time: HOL on Mon 9/7 is 8.00 for each of the six full-time employees and 4.00 for Carr, who is part-time. JUR 4.00 Carr 9/1; SIC 8.00 Wood 9/2; SIC 3.50 Patterson 9/3, beside 4.50 worked (6:58 AM to 11:34 AM); VAC 8.00 Castillo 9/11.
   - The work **agrees**
5. Times from slips: Reynolds 8/31 depart 2:06 AM; Ford 9/1 arrive 8:56 PM (matches the PIN 40997 'not found' call); Bryant 9/3 arrive at 231 9:52 PM; Wood 9/3 meal in 10:34 PM; Castillo 9/5 depart 8:36 PM; Carr 9/10 depart 9:34 PM (the phone shows it as a meal out).
   - The work **agrees**
6. Ford 9/9: his meal from 1:02 to 1:15 AM was cut short, so it is paid. The shift from 9:03 PM to 5:35 AM is 8.50 hours, with both meal times shown and a remark.
   - The work **agrees**
7. Bryant: paid travel from 214 to 231 is 0.25 hour on each of his 9 regular shifts (1.25 in week 1, 1.00 in week 2). On Labor Day his call-out to 231, 10:10 AM to 12:52 PM, is 2.50 hours worked in addition to 8.00 HOL.
   - The work **agrees**
8. Site 214 times for 9/8 through midday 9/11 come from the paper sign-in sheet (13 lines). Patterson's 9/11 line uses both records: arrival and meal from the sheet, 3:29 PM departure from the phone. Reynolds's corrected 9/9 departure is 2:05 AM.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
