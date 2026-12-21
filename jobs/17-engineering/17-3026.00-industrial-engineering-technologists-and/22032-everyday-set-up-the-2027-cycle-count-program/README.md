# Set up the 2027 cycle count program

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22032

> **O\*NET task:** Develop production, inventory, or quality assurance programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel cycle count program for a stockroom: rules page, ABC classes, a dated full-year count schedule and an accuracy tracker. |
|:---|:---|
| Employer (invented) | Sinnissippi Beverage Equipment Co., Rockford, IL |
| To hand over | Excel workbook (rules sheet, classified parts list, 2027 count schedule, count log with accuracy by class and month) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **2 hours 5 minutes**, so 90.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 1 hour 55 minutes, 2 hours 5 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Victoria Petrov  
> **To:** Igor Espinoza  
> **Date:** Friday, December 11, 2026, 10:14 AM  
> **Subject:** Fwd: cycle count program for 2027
>
> Hey Igor,
>
> This one's yours if you're good with it. Monique's note is below and it covers most of it. Please build the whole program in one Excel workbook, ready to run on Monday, January 4:
>
> - A one-page rules sheet up front. Stephen is handing that page to the auditors, so keep it clean.
> - The parts list, with each part's class, why it's in that class, counts per year and allowed difference.
> - The full 2027 count schedule, every count on an actual date. Raymond's crew will print from it each morning.
> - A place to key in book and count quantities that works out hit or miss, plus accuracy by class and month against the goals.
>
> I'd like it by end of day Wednesday the 16th. Stephen sees the auditors Thursday. Send it to me and I'll pass it around.
>
> Thanks!  
> Victoria
>
> ---------- Forwarded message ----------  
> **From:** Monique Nunez, Materials Manager  
> **To:** Victoria Petrov  
> **Date:** Thursday, December 10, 2026, 3:52 PM  
> **Subject:** cycle count program for 2027
>
> Hi Victoria,
>
> Good news, no more shutting down for two days in December to count everything. The catch is we need a real cycle count program instead. Could Igor set it up?
>
> Stephen's memo has the rules he worked out with the auditors. Raymond wrote up the stockroom zones, how long counts take and what he can spare. I pulled the item master and stock by location on the 4th, plus usage for December through November. Parts with no usage don't show up on the usage report. Anita's plant calendar is in there too.
>
> Ignore the ABC codes in the item master. They're from 2019 and nobody has touched them.
>
> Thanks a bunch,  
> Monique
>
> **Attachments:**  
> pruitt_memo_cycle_counting_2027.docx  
> stockroom_zones_and_count_times.xlsx  
> item_master_2026-12-04.xlsx  
> stock_by_location_2026-12-04.csv  
> usage_dec25_to_nov26.csv  
> plant_calendar_2027.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [item\_master\_2026-12-04.xlsx](inputs/item_master_2026-12-04.xlsx) · Excel workbook, 78 KB
- [plant\_calendar\_2027.pdf](inputs/plant_calendar_2027.pdf) · PDF, 8 KB
- [pruitt\_memo\_cycle\_counting\_2027.docx](inputs/pruitt_memo_cycle_counting_2027.docx) · Word document, 38 KB
- [stock\_by\_location\_2026-12-04.csv](inputs/stock_by_location_2026-12-04.csv) · CSV table, 37 KB
- [stockroom\_zones\_and\_count\_times.xlsx](inputs/stockroom_zones_and_count_times.xlsx) · Excel workbook, 6 KB
- [usage\_dec25\_to\_nov26.csv](inputs/usage_dec25_to_nov26.csv) · CSV table, 61 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cycle\_Count\_Program\_2027.xlsx](output/Cycle_Count_Program_2027.xlsx) · Excel workbook, 1.5 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Victoria,
>
> The 2027 cycle count workbook is ready to run Monday, January 4. The schedule fits inside Raymond's 60 minutes a day and follows every rule in Stephen's memo.
>
> | Class | Parts | Counts each | Counts in 2027 |
> |---|---|---|---|
> | A | 260 | 4 | 1,040 |
> | B | 290 | 2 | 580 |
> | C | 577 | 1 | 577 |
> | **Total** | **1,127** | | **2,197** |
>
> Another 103 items are left out under the memo. They are listed with reasons on the Left Out tab.
>
> **What's in the workbook**
> - **Rules:** the one-page sheet for the auditors. Print only that tab.
> - **Parts List:** class, why it's in that class, counts per year and allowed difference.
> - **Schedule and Count Sheet:** every count has a date. Raymond's crew types the date on the Count Sheet and prints that day, with no book quantity shown.
> - **Count Log and Accuracy:** key book and count quantities to get hit or miss, the recount, who approves, and accuracy by class and month against the goals.
> - **How To:** a one-page guide for the crew.
>
> **How the schedule came out**
> - Days run 42 to 54 minutes, with no pallet rack on Mondays.
> - Every part gets its first count by November 19, ahead of the November 30 deadline.
> - The shortest gap between two counts of the same part is 80 days.
> - I left nine days open for make-ups, at the end of March, June, September and December.
>
> **Please pass along**
> - **Stephen, before Thursday:** the percentages leave no room on small quantities. At December 4 stock levels, 606 parts, 113 of them A, miss if they are off by a single unit. That makes the 98% goal for A tight.
> - **Monique, before January 4:** the data is from December 4. Any part set up or moved since then needs to go in. There are spare rows for new parts, and How To explains both.
> - **Monique and Stephen, July:** the 22 new NT-20 parts are B for now. I put their second counts after the July review.
>
> I tested the log with about 1,800 made-up counts, and the results and accuracy figures came out right. I then cleared them. That testing was in LibreOffice, not Excel, so please open it once in Excel before you send it around. The working tabs are locked against accidental edits, with no password.
>
> The file is `output/Cycle_Count_Program_2027.xlsx`.
>
> Igor

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 5 minutes | 3 | 1 |
| Without it | 70 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Part classes, limits and all 2,197 dated counts follow the rules when rechecked, and the daily sheets and scoring work. The known faults appear only in uncommon cases later in the year and don't stop a January start.
- **Nothing** (the middle answer). Every class, count date, time limit and allowed difference I rechecked matches the memo and calendar, and the rules page is clean. The known faults affect only occasional late counts or relocated parts, which staff can handle when they arise.
- **Nothing**. The rules page, part classes, allowed differences and all 2,197 dated counts match the memo, stockroom limits and calendar. Hit-or-miss scoring and accuracy work. The known faults affect only occasional late counts or moved parts.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - In the Count Log, make the date warning go blank once a count is keyed, copy that down every row, then test a late miss through to Done and the totals. (15 minutes)
  - On the Schedule, replace the typed order numbers with a formula that ranks each line by its location, spare rows included, then test the count and recount sheets. (35 minutes)
  - Make the Count Log's allowed difference follow the location, zero in the cage and the normal percentage elsewhere, on every row, and correct the How To steps on moves. (20 minutes)
- **70 minutes** (counts)
  - In the Count Log, change the Next step formula to show date warnings only until the count is keyed, copy it down every row, and test a late miss through to the totals. (15 minutes)
  - On the Schedule, replace the typed-in order numbers with a formula that ranks each line by its location, separates ties, and covers spare rows; then test a moved and an added part. (35 minutes)
  - Make the Count Log's allowed difference become zero when the location is in the cage, add the step to the How To instructions (including moves out), and test one move. (20 minutes)
- **75 minutes**
  - In the Count Log, change the Next step formula so the re-date warning shows only until the count is keyed, copy it down every row, and test a late count. (15 minutes)
  - In the Schedule, replace the typed-in order numbers with a formula that works out walking order from the location, including spare rows and ties, then test both printed sheets. (40 minutes)
  - Make each Count Log row's allowance follow its location, with zero for the cage, correct the How To instructions for moved and added parts, and test a move. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. A missed count made after its quarter or half ends stays stuck on a 're-date' message, even once recounted, explained and approved. It never shows as done, and its adjustment is left out of the totals. The warning should clear once the count is keyed. *(does not work)*
2. When a part moves or is added as the instructions describe, the daily count sheet is no longer in walking order. Moved parts keep their old place and new parts print last. The order should follow the location. *(does not work)*
3. If a part moves into the locked cage, following the instructions leaves its old percentage allowance in place, so a real miss scores as a hit. Cage parts are allowed no difference, and the instructions never say to change it. *(does not work)*

The verdict: The parts list, classes, allowances and dated 2027 schedule are correct and meet every rule, and the auditors' page is clean. The weak spot is handling change during the year: late counts, moved parts and added parts are not processed properly.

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
| What it does best | All 1,127 parts are classed correctly and every count has a workable date within the 60-minute, pallet-rack, closed-day and 45-day limits. | Every part is correctly classed and every count falls on a workable date that meets all the memo, stockroom and calendar limits. | All 1,127 parts are classed correctly and all 2,197 counts sit on valid dates within every limit in the memo and stockroom notes. |
| What holds it back | Later changes are handled imperfectly: late make-up counts never close out, moved parts print out of walking order, and parts moved into the cage keep old allowances. | Exceptions are handled poorly: late counts never close, moved parts print out of walking order, and parts moved into the cage keep the wrong allowance. | Exceptions are handled poorly: late counts never close out, moved parts print out of walking order, and parts moved into the cage keep an allowance. |
| Why this grade | My own recalculation matched every part's class, and the schedule kept the limits I checked. The auditor page is clean and the daily sheet prints well. The faults affect only late counts and relocated parts, and are fixable. | My recheck found the classes, allowances and 2,197 scheduled counts right, with a clean auditor page and printable daily sheets. The faults affect only late counts and moved or added parts, and can be fixed after launch. | I rebuilt the classes and checked the schedule against the rules and found no errors. The rules page is clean and the daily sheet works. The faults affect only late counts and moved parts, and can be fixed after launch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every part is scheduled the right number of times within the daily limit and closed days, and the rules page and hit-or-miss log work. The faults affect only later additions or location changes, which staff can handle.
- **Nothing** (the middle answer). Classes, allowed differences and all 2,197 dated counts match the memo, stockroom limits and calendar when recalculated. The faults only touch parts added or moved later, and the crew can handle those as they arise.
- **Nothing**. I rechecked classes, dates, daily minutes, gaps and locations against the source files, and all hold. Daily sheets and hit-or-miss scoring work. The faults only touch parts or locations added later, which staff can handle by following the rules page.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 55 minutes**
  - Rewrite the Count Log's date checks to find each part's other counts by part number and test planned dates too, then point the 45-day check at them and test it. (40 minutes)
  - Add spare Parts List rows for new parts, extend every total and check to include them, test first counts by part, and update the How To steps. (50 minutes)
  - Replace the fixed order number on every Schedule line, spares included, with a formula ranking the location code by zone, aisle, bay and level, then test both printed sheets. (25 minutes)
- **2 hours 5 minutes** (counts)
  - Make the log find each part's nearest other count itself, warn on any bad planned or moved date, include added rows in the 45-day check, then test it. (45 minutes)
  - Add spare parts-list rows for new parts, extend the auditors' totals, progress figures and November 30 check to cover them, update the instructions, and test with a sample part. (50 minutes)
  - Replace the fixed line number with one worked out from the location code within each day, for count and recount sheets, then test a moved and an added part. (30 minutes)
- **2 hours 45 minutes**
  - Make every log row, spares included, find the part's other counts itself, test planned as well as moved dates, and feed the 45-day check on the instructions page. (55 minutes)
  - Add spare rows to the parts list, extend the auditors' totals, progress figures and schedule checks to cover them, remove the November 30 check's cutoff, and update the instructions. (70 minutes)
  - Replace the fixed order number on every schedule line with a formula ranking zone, then location code, without ties, and test the daily and recount sheets with moved and added parts. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Counts added on the spare rows are never tested against the 45-day rule, and a bad planned date gets no warning on its row. The instructions page still reports the 45-day gap as OK, even with counts one day apart. *(does not work)*
2. New parts added as instructed are left out of the November 30 first-count check, which still says OK for a part first counted December 15. They are also missing from the parts list, the auditors' page totals and the progress figures. *(does not work)*
3. The daily count sheet loses walk order once a location is changed or a part is added. The line order is a fixed number, so changed lines keep their old place and new parts print last. It should follow the location code. *(does not work)*

Slips that would do no harm:

1. The instructions do not cover an existing part that gains a second location. The log's location count is locked at the old number, so it shows a miss after only the first location is keyed. It should wait for both. *(missing)*

The verdict: The classes, count limits and full 2027 schedule are correct and follow every rule, and the workbook is ready for January 4. Its weak spot is later changes: added parts and counts escape key checks and totals, and changed locations break the walk order.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All 1,127 parts are classed correctly, and all 2,197 counts sit on valid dates within every memo, calendar and stockroom limit. | Every part is classed correctly, and all 2,197 counts sit on real dates that meet the memo, calendar, time limit and Monday rack rule. | All 1,127 parts are classed correctly and all 2,197 counts sit on valid dates within every memo, time and calendar limit. |
| What holds it back | Parts added during the year escape the 45-day and November 30 checks, which still say OK, and they print out of walk order. | Parts added during the year escape the spacing and November 30 checks, which still say OK, and changed lines lose walk order. | Parts added during the year escape the 45-day and November 30 checks, which still say OK, and print out of walk order. |
| Why this grade | I rebuilt the classes and tested the schedule against every rule, and found no errors. It can start January 4 with clean daily sheets and a working log. The faults appear only when parts are added or moved later. | The rules page, parts list, schedule and log are right and ready for January 4. I rechecked the classes and dates and found no errors. The faults only appear when parts are added or moved later. | I rebuilt the classes and tested the schedule against the rules and found no errors. It is ready for January 4. The faults affect only parts added or moved later, which many professionals would not have handled at all. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt classes from item master and usage: 1,127 parts, A 260 / B 290 / C 577, 103 left out. Every class, count, allowed difference, cost, usage value, running total and location matches.
- Schedule: 2,197 counts and 2,434 location lines. Every part has the right number of counts in the right quarter or half. All locations of a part are counted the same day.
- Days: 42 to 54 minutes, no closed, safety or month-end days used, no PR on Mondays. Shortest gap is 80 days, last first count is Nov 19, nine days are open. The message's figures are right.
- 606 parts (113 A) with a limit under one unit, and the NT-20 second counts Aug 30 to Sep 23, both confirmed.
- Keyed test counts in LibreOffice: limit edges, zero book, recount inside and outside, same recounter, \$250 and \$1,500 approvals, monthly accuracy. All came out right.
- Rules sheet checked against the memo: no wrong rule found, and it fits one page. Count Sheet shows no book quantity, and the day with the longest description prints on one page.
- Followed How To for a relocated part, a new part, a part that gains a second location, and the extra fourth-quarter count. Problems are listed below.

Inspector 2:

- Re-derived the scope from the item master: 1,127 counted and 103 left out (66 vendor-owned, 24 expensed, 13 obsolete with none on hand). Matches.
- Re-ranked usage x standard cost and applied the memo overrides: A 260, B 290, C 577. Class, counts per year, allowed difference, cost, on hand, usage and locations all match for all 1,127 parts.
- Checked all 2,197 counts and 2,434 location lines. Quarter and half-year windows, the Nov 30 deadline (last first count is Nov 19), and the minimum gap (80 days) all hold. All locations of a part fall on the same day.
- Checked the schedule against the plant calendar: no counts on holidays, shutdown, safety day or month-end close. No PR on Mondays. Days run 42 to 54 minutes. The nine open days are as stated.
- Walk order is correct every day as delivered, and zones are grouped sensibly.
- Keyed about 2,190 made-up counts in LibreOffice. Hit/miss, approver and the monthly accuracy by class all matched my own calculation.
- Tested Moved to on planned rows: the Schedule and Count Sheet follow, and a closed day is flagged.
- Confirmed that 606 parts, 113 of them A, have under one unit of allowance at Dec 4 quantities.
- Added new parts in the spare rows and overtyped a location as How To instructs. The date warnings, schedule checks, walk order and program totals did not hold up (see mistakes).
- Compared the Rules page with the memo: the rules, goals, approval limits and names agree, and it prints on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Parts in the program: 1,127 of 1,230 in the item master. Left out: 66 vendor-owned (type V), 24 expensed (type X), 13 obsolete with zero on hand. 35 obsolete parts with stock and 22 active parts at zero on hand stay in.
   - The work **agrees**
2. Final classes: A 260, B 290, C 577. Ranking alone on \$12,031,585 annual usage value gives A 251, B 273, C 603 (80% and 95% running-total cutoffs, parts with no usage at \$0).
   - The work **agrees**
3. Class changes after ranking: 5 parts at \$400 or more move to A (55-0136, 55-0141, 55-0144, 55-0193 from B; 55-0186 from C); 4 of 5 refrigerants move to A (1 from B, 3 from C); all 22 parts set up on or after July 1, 2026 move from C to B. All 35 obsolete parts already rank C.
   - The work **agrees**
4. Counts in 2027: 2,197 part counts (A 260 x 4 = 1,040; B 290 x 2 = 580; C 577 x 1), which is 2,434 location counts because 92 parts sit in two or three locations.
   - The work **agrees**
5. Count days: 231. The plant calendar has 244 working days, less 12 month-end close days and the October 15 stockroom closure. First day is Monday January 4, last is December 22.
   - The work **agrees**
6. Workload: 10,514.5 minutes (175.2 hours) at the zone times, averaging 45.5 minutes per count day, so it fits under the 60-minute daily limit with one counter. A trial schedule met every rule.
   - The work **agrees**
7. Schedule checks: no day over 60 minutes; no part with any PR location (239 parts) on a Monday; A once per quarter, B once per half, every part counted at least once by November 29 (November 30 is a close day); at least 45 days between counts of a part; all locations of a part on one day.
   - The work **agrees**
8. Allowed difference: 32 cage parts zero; 109 parts in LB, FT or CF 3%; the rest 183 A at 1%, 253 B at 2%, 550 C at 5%. Zero book needs zero count. Monthly goals are A 98%, B 95%, C 90%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
