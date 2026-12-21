# Compile a pallet shop's biweekly payroll batch

[All jobs](../../../README.md) › [Office support](../../README.md) › [Payroll and Timekeeping Clerks](../README.md) › everyday assignment for O\*NET task 2517

> **O\*NET task:** Compile employee time, production, and payroll data from time sheets and other records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of clock punches, handwritten tally sheets and time slips into a payroll batch of hours and piece counts for eight shop workers. |
|:---|:---|
| Employer (invented) | Bellerive Pallet & Crate Co., St. Louis, MO |
| To hand over | Excel workbook (batch sheet, daily hours, daily pieces) |
| Time a person needs from scratch | **5 hours** (three estimates: 4, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Olson <rolson@bellerivepallet.com>  
> **To:** Payroll <payroll@bellerivepallet.com>  
> **Date:** Monday, December 7, 2026, 8:14 AM  
> **Subject:** Shop batch for PP25
>
> Good morning!
>
> I hope you had a good weekend and stayed warm. Keith dropped off the last of the shop paperwork, so you have everything for PP25 (Monday 11/23 through Sunday 12/6, pay date Friday 12/11). Could you put together the shop batch for me, please?
>
> Attached:
>
> - the time clock export
> - Keith's daily tally sheets, 11 of them
> - the time slips and the off-site sheet from 12/1
> - the shop roster and our time and piecework rules
> - the PP24 batch, so you have the layout
>
> I'd like one Excel workbook, PP25_Shop_Batch.xlsx, with three tabs:
>
> 1. **Batch**: same layout as PP24, one line per person per week, with batch totals at the bottom. This is the tab the payroll service keys from.
> 2. **Daily Hours**: each person, each day, with hours worked split into piece and hourly, plus holiday and PTO.
> 3. **Daily Pieces**: each person, each day, good pieces by code after rejects and crew splits.
>
> The two daily tabs are for me. When somebody stops by on Friday with their stub and asks about a certain day, I want to be able to find it while they're standing there. They should add up to the Batch tab.
>
> Hours and pieces only, no dollars. The service has everyone's rates and does the figuring on their end.
>
> I'll send it over first thing tomorrow, so the end of today is perfect. Thank you so much for taking this on right after the holiday. I know it's a lot of little numbers, and I really do appreciate how careful you are with them.
>
> Warmly,  
> Rebecca
>
> Rebecca Olson  
> Office Manager, Bellerive Pallet & Crate Co.  
> St. Louis, MO

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Daily\_Tally\_Sheets\_PP25.pdf](inputs/Daily_Tally_Sheets_PP25.pdf) · PDF, 89 KB
- [Offsite\_Time\_Sheet\_2026-12-01.pdf](inputs/Offsite_Time_Sheet_2026-12-01.pdf) · PDF, 48 KB
- [PP24\_Shop\_Batch.xlsx](inputs/PP24_Shop_Batch.xlsx) · Excel workbook, 8 KB
- [Shop\_Roster.xlsx](inputs/Shop_Roster.xlsx) · Excel workbook, 6 KB
- [Shop\_Time\_and\_Piecework\_Rules.docx](inputs/Shop_Time_and_Piecework_Rules.docx) · Word document, 37 KB
- [TimeClock\_Export\_PP25.csv](inputs/TimeClock_Export_PP25.csv) · CSV table, 14 KB
- [Time\_Slips\_PP25.pdf](inputs/Time_Slips_PP25.pdf) · PDF, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PP25\_Shop\_Batch.xlsx](output/PP25_Shop_Batch.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Good morning Rebecca,
>
> The PP25 shop batch is done: 8 people, 16 lines, in the same layout as PP24. Both daily tabs add up to the Batch tab on every line, and I checked every tally number twice. Nothing is holding it up from going to the service.
>
> **Batch totals**
>
> | PCW | HRW | Total worked | OTP | HOL | PTO |
> |---|---|---|---|---|---|
> | 455.25 | 203.25 | 658.50 | 41.75 | 64.00 | 12.00 |
>
> | R1 | R2 | R3 | R4 | T1 | T2 |
> |---|---|---|---|---|---|
> | 2,935 | 6,217 | 346 | 122 | 5,342 | 361 |
>
> OTP is well above PP24's 16.00, mostly from the two ten-hour days and the Saturdays. Holiday and PTO hours don't count toward it.
>
> **Where the paperwork needed a decision**
> - **Jamal, 11/30, and Folake, 12/3:** their missed punches are filled from the signed slips.
> - **Jamal and Lisa, 12/1:** 9.00 hours each, all hourly, from the off-site sheet.
> - **Lisa on piece:** she has 2.00 piece hours and 49 R2 on 11/25 for Joshua's bench. On 12/2 she has 8.00 piece hours and half the saw count with Mason.
> - **Mason, 11/24:** the clock shows him punching in twice at 5:58, so I counted it once.
> - **Folake, 12/3:** I used Keith's corrected R2 count of 58, not 68.
>
> **Two you may get asked about**
> - **Angela, 11/24:** she left at 4:04 and Mason stayed until 4:31. I split the saw count evenly, as the rules say.
> - **Folake, 12/4:** she punched out at 1:50 with no slip or remark. I paid her as punched with no PTO, which puts her week at 39.75. If she meant to use PTO, you'd need a signed slip.
>
> **For Friday:** on either daily tab, use the filter arrow on Name. Daily Hours shows the punches, the hours and the reason for any switch between piece and hourly. Daily Pieces shows the counts before rejects and crew splits in the notes.
>
> The Batch hours and pieces are typed in, as in PP24, so you can delete the daily tabs before sending if you like. If you change a daily number, change the Batch line too. The week's total row will show CHECK in red until they agree.
>
> The file is output/PP25_Shop_Batch.xlsx.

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

- **Nothing**. Hours and piece counts match the clock records, signed slips, off-site sheet and tally sheets. The daily tabs add up to the batch, the layout matches last period's, and unusual days are explained in notes.
- **Nothing** (counts). Hours and piece counts agree with the clock records, slips and tally sheets. The daily tabs add up to the batch, the layout follows last period's, and odd days are explained. It can be sent as it is.
- **Nothing**. I recalculated every day's hours and piece counts from the clock export, tally sheets and slips, and all matched. Daily tabs add up to the Batch tab, which follows last period's layout and can be sent.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The batch is ready to send. Hours, overtime, holiday, time off and piece counts all match the clock records, slips and tally sheets. The layout follows last period's, and the daily tabs add up to the batch and make any day easy to find.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every day's hours and pieces agree with the clock, tallies and slips, and short notes explain each odd day. | Hours and pieces are right through every trap, and each day carries a short note explaining how its figure was reached. | Every hour and piece count checked traces to the clock, slips and tallies, and the daily notes explain each exception in plain words. |
| What holds it back | Finding one person's day means filtering or scrolling a long list, with hours and pieces on separate tabs. | Batch figures are typed in rather than linked to the daily tabs, though built-in checks flag any mismatch. | Batch figures are typed in rather than linked to the daily tabs, and no short summary lists the judgment calls for Rebecca. |
| Why this grade | I recomputed the daily hours and pieces and found no errors, including the crossed-out count, missed punches and crew splits. The Batch tab is ready to key, and the daily notes answer employees' questions on the spot. | My recheck of clock hours and a sample of piece counts found no errors. The batch can be keyed as is, and the daily tabs show punches and reasons, so stub questions can be answered on the spot. | The batch can be keyed as is. It handles missed punches, the off-site day, the corrected count and fill-in work correctly, and Rebecca can answer any employee's question about a day from its notes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated hours and piece counts from the clock export, tally sheets, slips and off-site sheet, and all agreed. The layout matches last period's, the daily tabs add up to the batch, and judgement calls are explained.
- **Nothing** (counts). I rechecked the hours against the clock and slips, and every piece count against the tally sheets; all agree. Layout matches last period, the daily tabs add up to the batch, and unclear paperwork is explained.
- **Nothing**. Every day's hours and piece counts agree with the clock, slips and tally sheets. The totals tie across all three tabs, the layout matches last period, and the unusual days are handled by the rules and explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The payroll batch is correct and ready to send: every day's hours and piece counts match the clock, slips and tally sheets, and the daily tabs add up to the batch. The message clearly flags the two days staff may ask about.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every hour and piece count agrees with the clock, slips and tally sheets, and each unusual day carries a short explanation. | Every hour and piece count checked traces to the clock, tallies and slips, and both daily tabs reconcile to the Batch line by line. | Every hour and piece count ties from punches and tally sheets to the Batch tab, with each exception handled by the shop's rules. |
| What holds it back | Batch figures are typed in rather than linked to the daily tabs, so a later correction has to be made in two places. | Batch figures are typed in rather than linked, so any later correction must be made in two places. | Batch figures are typed rather than linked to the daily tabs, so any later correction must be made in two places. |
| Why this grade | I rechecked the hours and pieces against the source records and found no errors. Missed punches, crew splits, bench cover and a corrected count were all handled properly. Daily notes let Rebecca answer employee questions on the spot. | Hundreds of small numbers are right, including missed punches, a corrected count, crew splits and fill-in work. Daily notes let the office manager answer employee questions on the spot. Most clerks would slip somewhere or explain less. | The hours and counts are right, including missed punches, off-site day, crew splits and a corrected count. Daily tabs show punches and reasons, so stub questions are quickly answered. Most clerks would slip somewhere or explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every daily piece count from the 11 tally sheets by cell position (rejects off, saw counts halved, 12/3 R2 corrected to 58): 0 differences from Daily Pieces
- Checked the parsed tallies against the page images, including the struck-out 68 and the hand-added Reed line on 11/25: they agree
- Recomputed daily hours from the clock export with quarter-hour rounding, the duplicate punch dropped, slips filled in and the off-site sheet at 9.00: 0 differences from Daily Hours
- Compared each H and P entry in the tally logs with the piece/hourly split, person by person: all match
- Checked holiday (8.00 for each of 8 people) and PTO (Lindqvist 4, Ward 8) against the rules and signed slips: correct
- Checked OTP by workweek, excluding holiday and PTO: all 16 lines correct, total 41.75; PP24's 16.00 also confirmed
- Compared the Batch tab with PP24 for header, columns, number formats, line order and total formulas: same layout, with period, pay date and batch number updated
- Traced the week totals, shop totals and cross-check formulas, the CHECK formatting and the filters: they work as described, and Batch does not depend on the daily tabs
- Checked the statements in the message (totals, 12/1 off-site, Lisa, Mason, Angela, Folake's 39.75) against the inputs: all supported
- Viewed page images from all three tabs: readable, nothing cut off or overlapping

Inspector 2:

- Recomputed all 96 person-days of hours from the clock export, slips and off-site sheet with quarter-hour rounding and the H/P log: every piece and hourly figure matches Daily Hours.
- Recomputed all 96 person-days of pieces from the 11 tally sheets, less rejects, with saw counts split evenly: every count matches Daily Pieces.
- Summed my own figures by person and week: PCW, HRW and all six piece codes match all 16 Batch lines. OTP, HOL and PTO agree with the rules and slips.
- Checked batch totals against the message: 455.25 / 203.25 / 658.50 / 41.75 / 64 / 12 and the piece totals all agree. PP24 OTP of 16.00 is right.
- Checked exceptions: Jamal's missed OUT on 11/30, Folake's lunch on 12/3 and her 58-not-68 count, Mason's double IN, Lisa's piece time on 11/25 and 12/2, Joshua's and Angela's PTO, and the 12/1 off-site hours. All handled per the paperwork.
- Compared punches shown in Daily Hours with the clock export and slips: all match, and slip or off-site times are in italics as stated.
- Checked the reject and crew-count notes in Daily Pieces: all arithmetic agrees, and the 129 rejects on the sheets equal the 129 in the notes.
- Compared the Batch layout, columns, formats and formulas with PP24: same layout. Batch has no links to the daily tabs, so they can be deleted as the message says.
- Checked the match/CHECK formulas, the red conditional format, the filters and the page views: no faults found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch hour totals: PCW 455.25, HRW 203.25, total worked 658.50, OTP 41.75, HOL 64.00 (8 people x 8.00), PTO 12.00 (Lindqvist 4.00 on 11/25, Ward 8.00 on 12/2). From punches rounded to the quarter hour, two missed-punch slips, the off-site sheet, and the H/P log on the tallies.
   - The work **agrees**
2. Batch piece totals after rejects: R1 2,935; R2 6,217; R3 346; R4 122; T1 5,342.0; T2 361.0. Bryant's R2 count 2 on 12/3 is the corrected 58, not 68.
   - The work **agrees**
3. Total hours worked, week ending 11/29 then 12/6: Spencer 44.50 / 48.75; Fowler 41.75 / 41.00; Robertson 35.50 / 46.75; Ward 41.50 / 33.50; Bryant 41.50 / 39.75; Adams 42.00 / 41.00; Lindqvist 32.00 / 45.75; Reed 36.00 / 47.25.
   - The work **agrees**
4. OTP is total worked over 40 by single workweek, with holiday and PTO left out. Week 1: Spencer 4.50, Fowler 1.75, Ward 1.50, Bryant 1.50, Adams 2.00. Week 2: Spencer 8.75, Fowler 1.00, Robertson 6.75, Adams 1.00, Lindqvist 5.75, Reed 7.25. All others 0.
   - The work **agrees**
5. Piece / hourly split (PCW / HRW), week 1 then week 2: Fowler 38.75/3.00, 40.50/0.50; Robertson 33.00/2.50, 37.25/9.50; Ward 38.00/3.50, 30.00/3.50; Bryant 40.50/1.00, 38.00/1.75; Adams 38.50/3.50, 38.00/3.00; Lindqvist 29.50/2.50, 43.25/2.50; Reed 2.00/34.00, 8.00/39.25; Spencer all hourly.
   - The work **agrees**
6. Off-site day 12/1: Robertson and Reed get 9.00 hourly hours each (5:45 to 3:15 less a half-hour lunch), no pieces.
   - The work **agrees**
7. Saw crew splits: week 1 Ward and Adams each T1 1,400.5, T2 62.5. Week 2 Ward T1 989.0, T2 100.5; Adams T1 1,270.5, T2 118.0; Reed T1 281.5, T2 17.5 for filling in on 12/2.
   - The work **agrees**
8. Repair pieces by person, R1/R2/R3/R4, week 1 then week 2: Fowler 335/905/80/13, 429/903/39/20; Robertson 383/587/24/20, 361/800/26/0; Bryant 446/797/54/13, 415/736/26/37; Lindqvist 257/621/12/0, 309/819/85/19; Reed 0/49/0/0 in week 1 for Bench 3 on 11/25.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
