# Check a tank-inspection app against budget and deadline

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › everyday assignment for O\*NET task 21662

> **O\*NET task:** Analyze user needs and software requirements to determine feasibility of design within time and cost constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether a client's 31-line software wish list fits a fixed budget and go-live date, pricing every line and setting out what fits now and later. |
|:---|:---|
| Employer (invented) | Ninth Street Software Works, New York, NY |
| To hand over | Excel estimate workbook and two-page Word letter |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 17) |
| Left for a person after the AI | **25 minutes**, so 97.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deepa Santiago <deepa@ninthstreetsoftware.example>  
> **To:** Juan Gray <juan@ninthstreetsoftware.example>  
> **Date:** Monday, August 17, 2026, 10:42 AM  
> **Subject:** Fwd: Field and office system: can it be done for this money by this date?
>
> Juan, this one is yours, and the letter goes out over your name. Use our hours, rates and calendar in NSSW_estimating_2026.xlsx. Her attachments are in the same folder.
>
> Deepa
>
> ---------- Forwarded message ----------  
> **From:** Jacqueline Hudson, Director of Operations, Borough Tank & Tower Service, Inc.  
> **Date:** Monday, August 17, 2026, 9:15 AM
>
> Ms. Santiago,
>
> Version 4 of our requirements is attached, 31 lines, with our forms, our table list, Samuel's description of how we work, and the LedgerLine guide.
>
> Our partners have approved \$108,500 before tax. That covers everything, including the first year of running costs. Crews go live Monday, November 30. The two weeks of parallel running start November 16, so your building and testing must be finished by Friday, November 13.
>
> I need two things by noon Friday, August 21.
>
> 1. An Excel workbook. Every line of my list, with whether it can be done as written, the hours and the price. One figure per line, no ranges, contingency shown separately. Show the weeks, so that I can see November 13 is real.
>
> 2. A letter to me in Word, two pages at most, which I will put in front of the partners on the 24th. Does the whole list fit the money and the date? If not, what does?
>
> If it does not all fit, keep every Must. Then go down my ranking in order. If a line will not fit, pass over it and try the next. Do not rearrange my ranking. What is left over becomes a second phase, and I want a price and a finish date for that too.
>
> Where I cannot have something as I wrote it, say so plainly, tell me why, and price the nearest thing that works. I would rather hear it now than in October.
>
> Jacqueline Hudson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BTT\_access\_tables.csv](inputs/BTT_access_tables.csv) · CSV table, 1 KB
- [BTT\_forms\_T-4\_T-7.pdf](inputs/BTT_forms_T-4_T-7.pdf) · PDF, 7 KB
- [BTT\_how\_we\_work\_now.docx](inputs/BTT_how_we_work_now.docx) · Word document, 38 KB
- [BTT\_requirements\_v4.xlsx](inputs/BTT_requirements_v4.xlsx) · Excel workbook, 10 KB
- [LedgerLine\_API\_v3\_guide.pdf](inputs/LedgerLine_API_v3_guide.pdf) · PDF, 5 KB
- [NSSW\_estimating\_2026.xlsx](inputs/NSSW_estimating_2026.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Borough\_Tank\_lines\_prices\_weeks.xlsx](output/Borough_Tank_lines_prices_weeks.xlsx) · Excel workbook, 59 KB
- [Letter\_to\_Jacqueline\_Hudson.docx](output/Letter_to_Jacqueline_Hudson.docx) · Word document, 39 KB

Letter\_to\_Jacqueline\_Hudson.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Jacqueline_Hudson.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_to_Jacqueline_Hudson.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've done the workbook and the two-page letter to Jacqueline Hudson, dated August 21 and ready for Juan's signature. The whole list doesn't fit the money or the date.
>
> | Before sales tax | Phase 1 | Phase 2 | Whole list |
> |---|---|---|---|
> | Lines | \$92,451 | \$24,957 | \$117,408 |
> | Contingency, 15% | \$13,868 | \$3,744 | \$17,612 |
> | Running costs, first year | \$1,690 | \$104 | \$1,794 |
> | **Total** | **\$108,009** | **\$28,805** | **\$136,814** |
> | Finished | Fri, Nov 13, 2026 | Fri, Jan 15, 2027 | |
>
> Phase 1 is all 17 Musts plus 10 of the 14 ranked lines, and it leaves \$491 of her \$108,500. These four lines go to phase 2:
> - **The iPhone app (rank 6):** it misses the date. It needs 186 mobile hours and we have 172.
> - **Old scans, editable report wording and owners' login (ranks 10, 11 and 12):** they go over the money.
>
> **Four lines can't be done as she wrote them.** Each is explained, with the nearest workable version priced:
> - **City filing (a Must):** the portal's terms forbid automated sign-in. We make a checked file and Doris uploads it.
> - **Parallel running (a Must):** we are closed November 26 and 27, so we are on hand eight of the ten days.
> - **Paid status:** it shows within about five minutes, not at once.
> - **Old scans:** 5,300 of the 31,400 have to be identified by a person.
>
> **Please check before it goes out:**
> 1. **Servers before go-live.** I counted the first year of running costs from November 30 and charged nothing for servers before that. At \$126 a month from mid-September, that is roughly \$315 we absorb. It would still fit inside the \$491.
> 2. **Thanksgiving cover.** The letter promises we take up anything from November 26 and 27 on Monday morning, November 30. Is that all right, or do you want to offer phone cover on the Friday?
> 3. **Rates are visible.** The "How it is priced" sheet shows our hourly rates, and the Weeks sheet shows our free hours by role. Staff names, other customers and past jobs are left out.
> 4. **Contingency.** Our last six jobs ran 14.9% over on average, so expect to use the 15%. The letter doesn't say what happens to any of it we don't use, and she may ask.
> 5. **Start date.** November 13 depends on a signature by September 11. By the hours, a one-week slip still fits, but two weeks doesn't, because mobile runs short. The letter doesn't mention this.
>
> The other assumptions, and what we need from her and by when, are on the workbook's last sheet.
>
> Files are in output/:
> - Borough_Tank_lines_prices_weeks.xlsx
> - Letter_to_Jacqueline_Hudson.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Prices, hours and dates follow the firm's own rules, and the letter answers the client's questions plainly. It already says her office must identify 5,300 scans; the missing hours estimate concerns optional later work and is in the workbook.
- **Nothing** (counts). Prices, hours and dates follow the firm's own rules, and the letter answers plainly. It says the client's office must identify 5,300 scans; the hours estimate is in the workbook, and that later phase needs no decision until November.
- **10 minutes**. The prices, ranking and dates hold together and answer the question plainly. But the partners would be approving the second phase without being told it needs about a month of their own staff's time.
  - Tell the partners in the letter that identifying 5,300 old scans will take their office about 177 hours, and that the January 15 finish depends on it. (10 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The letter says the client's office must identify 5,300 old scans but not that this is about 177 staff hours. That estimate sits only on a back sheet of the workbook, and the January 15 finish is not shown as depending on it. *(missing)*

The verdict: A sound, well-evidenced answer: prices, hours, ranking and weeks all check out, and it says plainly which four lines cannot be done as written. Its one small gap is that the letter leaves out the client's own staff time for sorting old scans.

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
| What it does best | Every price, hour and date follows the firm's own rules, and the ranking is applied exactly, so the client gets a trustworthy yes-or-no answer. | It answers money and date in the first lines, follows the client's ranking exactly, and backs every figure with live, traceable arithmetic. | Every price, hour and date follows the firm's own rules exactly, and the ranking is applied line by line with the reason for each pass-over. |
| What holds it back | The letter does not warn that identifying 5,300 old scans could take the client's office about 177 hours. | The letter never tells the client that identifying 5,300 old scans means roughly 177 hours of her own staff's time. | The letter does not say that identifying 5,300 old scans could take her office about 177 hours, or that January 15 may depend on it. |
| Why this grade | I recalculated the line prices, ranking and phase dates and they held. It catches all four lines that cannot be done as written, explains them plainly, and proves the dates week by week. Most professionals would slip somewhere. | It catches the four requests that cannot be met as written, prices workable substitutes, and proves the November date week by week. The partners could decide from the two-page letter. Its only gap is minor. | I recomputed all the line prices and they match. The letter answers the money and date question at once, names four things she cannot have and prices alternatives. Most professionals would slip somewhere in these rules. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Prices, phase split and dates follow the firm's own rates and calendar. The letter plainly says what cannot be done and who types the 5,300 numbers. Remaining faults are small and change neither the price nor the dates.
- **Nothing** (the middle answer). Prices, hours, ranking and both finish dates agree with the firm's own rates and calendar, and the letter answers plainly. The letter already says the client's office must identify 5,300 scans; the other faults change no decision.
- **Nothing**. Prices, ranking and dates follow the firm's rates and calendar and add up. The letter answers plainly and says the client's office must identify 5,300 scans. The remaining faults don't change the price, the phases or the November date.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. State in the letter that the typing takes about 177 office hours (estimated) and January 15 depends on it, with a return date, and add that to the workbook's client to-do list.
- **25 minutes** (counts). State in the letter that typing the numbers takes about 177 staff hours, an estimate, and that January 15 depends on it; add a due date there and in the workbook.
- **30 minutes**. State in the letter, and the workbook's scans line and client to-do list, that typing takes about 177 office hours (estimated), with a due date the January 15 finish depends on.

### Confirmed mistakes

Mistakes that matter:

1. The letter says the client's office will type in tank numbers for 5,300 old scans, but not that this is about 177 hours of staff time. Nor does it say the January 15 finish depends on it. The figure sits only in a back sheet of the workbook. *(missing)*

Slips that would do no harm:

1. The week-by-week plan finishes testing the report PDF, the no-signal day and the change log by early October, before most of the forms, photos and signature they rely on are built. Some testing should come later; there are spare hours for it. *(reasoning or advice)*
2. The covering message says a two-week late start fails because mobile hours run short. Mobile is only about 3 hours short; back end and web work is about 32 hours short, and design and testing about 4. *(reasoning or advice)*

The verdict: The prices, choice of lines and dates are sound, and the letter says plainly what cannot be done and why. Its main fault is not telling the client that the old scans need about 177 hours of her own staff's time.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Follows the client's ranking exactly, tests each line against both money and hours, and says plainly which four lines cannot be done as written. | It prices every line correctly, follows her ranking exactly, and shows with live formulas why each line fits or misses the money or date. | It applies the firm's pricing rules and the client's ranking correctly, giving a reliable yes-or-no answer with firm prices and dates for both phases. |
| What holds it back | The letter does not tell the partners that the old scans need about 177 hours of their own office's time. | The letter never says that identifying 5,300 old scans means about 177 hours of her staff's time, on which the January finish depends. | The letter does not tell the client that identifying 5,300 old scans means roughly 177 hours of her own staff's time. |
| Why this grade | Prices, hours and dates follow the firm's rules and hold together. The two-page letter answers the partners' question at once. The missing staff-time warning affects only an optional second-phase item and is easily added. | It answers both questions plainly, finds all four impossible requests, prices workable substitutes, and the sums hold. The buried staff-time burden affects only an optional second-phase item, and some test scheduling is too early. | The prices, dates and choice of lines hold up when checked, and every impossible request is explained with a priced alternative. The understated office work on old scans affects only an optional second phase. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-priced all 31 lines plus setup from Standard hours, rates, 20% testing and 10% project management: every line price matches, total \$117,408
- Re-ran the ranking against \$108,500 and the hours for each role to Nov 13: R-23 fails on mobile (186 against 172), R-27, R-28 and R-29 fail on money, the rest fit. Same result as submitted: \$108,009, leaving \$491
- Checked that step-up lines R-21, R-22 and R-28 are priced at the size difference and that setup is charged once: correct
- Rebuilt running costs: first year \$1,690 plus \$104, fifth year \$196.67 a month (\$205.37 with phase 2), Plus plan \$321.67. All correct
- Summed the Calendar sheet and checked planned hours week by week for phase 1, parallel running and phase 2: no week is over, and Nov 13 and Jan 15 both hold
- Checked photo upload times (17.7 and 33.8 minutes), the 10 MB attachment limit, the LedgerLine 5-minute and 2,000-call limits, and the 56,298 migrated rows: correct
- Checked the four 'cannot be done as written' answers (City portal, Nov 26-27 closure, instant paid status, 5,300 scans) against the inputs: all supported
- Traced the workbook formulas on every sheet and compared cached values with my own: consistent, and the plan check shows 0 mismatches
- Viewed the letter and workbook pages: the letter is two pages, and nothing is cut off or overlapping
- Tested the message's claim about a late start: a one-week slip fits and a two-week slip does not, but the reason given is incomplete

Inspector 2:

- Re-priced all 31 lines plus setup from the Standard hours, rates and rules: every line matches. Musts with setup come to \$61,243 and all lines to \$117,408.
- Re-ran the ranking against \$108,500 and the September 14 to November 13 hours: R-23 fails on mobile hours (186.3 against 172), R-27, R-28 and R-29 fail on money, the rest fit. Phase 1 is \$108,009 with \$491 left.
- Phase 2: \$24,957 + \$3,744 + \$104 = \$28,805. Back end needs 105.8 hours; 98 are free by January 8 and 122 by January 15, so January 15 is right.
- Parallel running checked against its own two weeks: it fits in all four roles.
- Running costs: the first year is \$1,690, the fifth year is \$196.67 a month, \$205.37 with phase 2, and \$321.67 with the Plus plan. All are right.
- Photo upload times, the 10 MB attachment limit, the five-minute polling rule, daily API calls and the 56,298 Access records all agree with the inputs.
- Form counts (46 and 18 items, eight 'If' items on the T-4), the closure dates and the portal terms agree with the inputs.
- Message claims checked: a one-week slip fits and a two-week slip fails on mobile (152 hours against 155.25), and about \$315 of servers before go-live. Both are right.
- The letter is two pages and its figures match the workbook. All workbook page images are readable.
- Plan detail sheet: hours by line match the priced hours. The order of building and testing was checked line by line.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The whole list does not fit, on money or time. It comes to about \$136,697 with 15% contingency and first-year running costs, against \$108,500. With contingency it needs about 190 mobile hours (172 free Sep 14-Nov 13), 428 back end/web hours (376 free) and 211 design and test hours (200 free).
   - The work **agrees**
2. All 17 Musts plus project setup fit: about \$72,107 including contingency and running costs, and about 106 mobile, 201 back end/web and 107 design and test hours in the build window.
   - The work **agrees**
3. Phase 1 is every Must plus R-18, R-19, R-20, R-21, R-22, R-24, R-25, R-26, R-30 and R-31, at about \$107,997 (lines \$92,451, contingency \$13,868, running costs about \$1,678), roughly \$500 under the cap. Hours with contingency by Nov 13: mobile 155 of 172, back end/web 322 of 376, design and test 168 of 200, project management 64 of 90.
   - The work **agrees**
4. R-23 (iPhone) is passed over because it takes mobile time to about 186 hours against 172 free. R-27, R-28 and R-29 are passed over on money: each would take the running total to about \$116,700, \$109,900 and \$113,000. Upgrades (R-21, R-22, R-28) are priced as the difference from the smaller size; a different but defensible size on one line may move the last small items.
   - The work **agrees**
5. Phase 2 is R-23, R-27, R-28 and R-29: about \$28,701 with contingency (plus \$99 a year for the Apple account). Starting Nov 30, back end/web needs about 106 hours, which the calendar reaches in the week of Jan 11, 2027, so with final testing it finishes in mid to late January 2027, about Jan 22.
   - The work **agrees**
6. R-11 cannot be done as written: the City portal needs a code sent to Doris's phone, bars automated sign-in and has no direct connection. Nearest: a checked CSV in the City's layout made each night, which Doris uploads (10 back end hours). R-24 cannot be instant: webhooks need LedgerLine Plus (\$125 a month more). Nearest on Standard: check every 5 minutes (14 back end hours).
   - The work **agrees**
7. R-27 cannot be fully automatic: 26,100 of 31,400 scans match by file name; about 5,300 (17%) need a person to open and match them. R-13 works, but photos in the report PDF must be reduced, since 12 photos at 4.5 MB are 54 MB against LedgerLine's 10 MB attachment limit; originals are still kept full size.
   - The work **agrees**
8. R-16 is met: 6,200 visits x 12 photos x 4.5 MB is about 335 GB a year and 1,674 GB after five years. At \$0.0355 per GB for two copies plus \$126 fixed and about \$6 of texts, the fifth-year bill is about \$191 a month, under \$250. R-04 is met: even 31 visits x 20 photos (2.8 GB) uploads in about 34 minutes at 11 Mbps, and crews are back by 4:15 pm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
