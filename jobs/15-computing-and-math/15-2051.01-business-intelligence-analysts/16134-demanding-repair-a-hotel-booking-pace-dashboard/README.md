# Repair a hotel booking-pace dashboard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › demanding assignment for O\*NET task 16134

> **O\*NET task:** Provide technical support for existing reports, dashboards, or other tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find out why an inn's booking dashboard disagrees with its front desk system, fix it, and tell the owner whether bookings are ahead of last year. |
|:---|:---|
| Employer (invented) | Rillito Lodging Partners, Tucson, AZ |
| To hand over | Corrected Excel dashboard, two-page Word note, SQL script and internal change note |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 21) |
| Left for a person after the AI | **12 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Rillito Lodging Partners, support desk  
> **From:** Andrea Ortega, General Manager, Ocotillo Court Inn  
> **Date:** Tuesday, May 12, 2026, 8:17 AM  
> **Subject:** pace dashboard doesn't match, need it for Thursday
>
> Hi there,
>
> Hope everyone's staying cool! Something is off with our pace dashboard and I'm hoping one of you can sort it out. I sit down with Jeffrey Garza (our owner) and John Lane from the bank on Thursday, and June through October is the whole conversation.
>
> Monday's file says 1,396 rooms on the books. Liam ran the same thing off the front desk system and got 1,638. That's a lot of rooms to lose! Liam thinks it's the cancelled filter, so maybe just take that off?
>
> Other things, sorry, in no order:
>
> - July's average rate says \$75.90. We have not sold a room that cheap since I got here.
> - Alexis signed the archaeology group on Friday (October, 96 room nights, agreement attached) and it isn't showing. Can you get it in?
> - Jeffrey wants the four casitas we're redoing July 6 to August 28 out of the room count so they don't drag occupancy down. John puts our occupancy next to the Tucson market report, so it does get looked at.
>
> What I really need to know is whether we're ahead of last year, and by how much. I told Jeffrey in April we were running about 20% ahead and he has been repeating it.
>
> Could you send me:
>
> 1. The dashboard, fixed, as an Excel file (.xlsx). Same layout please, Jeffrey knows where to look.
> 2. A note in Word (.docx), two pages at most, that I can hand to Jeffrey and John. What was wrong, what the numbers are now, and answers to the things above. Plain English, I'm a hotel person!
>
> Svetlana said she also needs the updated pace_views.sql and her usual change note (.docx) for her side. She has put a copy of the database and her working notes in the folder with everything else, and says whoever picks this up should have all they need there.
>
> Oh, and Liam's report is from Sunday's close, same as the dashboard, so you're comparing like with like.
>
> Thank you so much, you're lifesavers.
>
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Borderlands\_Archaeology\_Group\_Agreement.pdf](inputs/Borderlands_Archaeology_Group_Agreement.pdf) · PDF, 4 KB
- [Metric\_Definitions\_v2.3.docx](inputs/Metric_Definitions_v2.3.docx) · Word document, 37 KB
- [OCI\_PMS\_Rooms\_On\_Books\_2026-05-10.pdf](inputs/OCI_PMS_Rooms_On_Books_2026-05-10.pdf) · PDF, 11 KB
- [OCI\_Pace\_Dashboard\_2026-05-10.xlsx](inputs/OCI_Pace_Dashboard_2026-05-10.xlsx) · Excel workbook, 32 KB
- [OCI\_rate\_codes\_2026-03.csv](inputs/OCI_rate_codes_2026-03.csv) · CSV table, 1 KB
- [lodging\_mart.db](inputs/lodging_mart.db) · SQLite database, 2.7 MB
- [mart\_readme.md](inputs/mart_readme.md) · text, 3 KB
- [pace\_views.sql](inputs/pace_views.sql) · SQL code, 4 KB
- [support\_tickets\_2025-03\_to\_2026-05.csv](inputs/support_tickets_2025-03_to_2026-05.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [for\_Svetlana/Change\_Note\_pace\_views\_2026-05-12.docx](output/for_Svetlana/Change_Note_pace_views_2026-05-12.docx) · Word document, 45 KB
- [for\_Svetlana/pace\_views.sql](output/for_Svetlana/pace_views.sql) · SQL code, 10 KB
- [OCI\_Pace\_Dashboard\_2026-05-10\_corrected.xlsx](output/OCI_Pace_Dashboard_2026-05-10_corrected.xlsx) · Excel workbook, 34 KB
- [OCI\_Pace\_Note\_2026-05-12.docx](output/OCI_Pace_Note_2026-05-12.docx) · Word document, 40 KB

OCI\_Pace\_Note\_2026-05-12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OCI_Pace_Note_2026-05-12.docx, page 1" width="300"></a>

for\_Svetlana/Change\_Note\_pace\_views\_2026-05-12.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="for_Svetlana/Change_Note_pace_views_2026-05-12.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Andrea,
>
> **We're behind last year, not ahead.** At Sunday's close you had 1,420 rooms on the books for June through October, against 1,559 a year ago. That's 8.9% behind on rooms and 7.3% behind on revenue (\$171,924 against \$185,435).
>
> The 20% came from dashboard errors, mostly a last-year column that was far too low. With those fixed, you were also behind in April, by roughly 9% to 10%, so it's worth telling Jeffrey before Thursday.
>
> **Most of the gap is one group.** This time last year you were holding 135 rooms for Cholla Health, who cancelled that July. Without them you're about level. June is the real weak spot, 68 rooms behind.
>
> Your other questions:
> - **Cancelled filter:** leave it on. Taking it off adds 84 room nights that guests have already cancelled. Liam's 1,638 includes comps, unconfirmed groups and expired wedding holds. Allowing for those, his report and the dashboard agree on every night.
> - **July rate:** it's \$104.93. Group rooms were being counted with no revenue against them.
> - **Archaeology group:** it isn't in the totals yet. It's signed, but a group only counts once the deposit is posted, and we have no record of the \$3,576 due May 22. It's listed as tentative under the dashboard tables.
> - **Casitas:** I left them in the room count. Market reports normally keep rooms in for short closures, so taking them out would make John's comparison unfair. The note shows occupancy both ways.
>
> The dashboard layout is the same, with three comment lines added at the bottom.
>
> **Please check before Thursday:**
> 1. Has the archaeology deposit arrived? If so, send us the date it was posted.
> 2. Did you extend the June 12–14 wedding's May 1 cut-off? I assumed not, so its 26 unbooked rooms are out. The front desk system still shows them as held. If you did extend it, rooms become 1,446, or 7.2% behind.
> 3. Has John seen your March or April month-end reports? Both were low, by 113 and 115 rooms. The correct figures are in the note.
>
> **Please send the `for_Svetlana` folder only to her.** It includes other properties' figures. Her script is tested on a copy but not live, so Monday's file will be wrong again unless she releases it first.
>
> Files are in output/:
> - OCI_Pace_Dashboard_2026-05-10_corrected.xlsx
> - OCI_Pace_Note_2026-05-12.docx
> - for_Svetlana/pace_views.sql
> - for_Svetlana/Change_Note_pace_views_2026-05-12.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The dashboard, owner's note and script agree, and the script reran cleanly to the same totals. The slips sit in one internal list; the same note gives the correct figures elsewhere, and the affected reports are already flagged.
- **Nothing** (the middle answer). The script runs cleanly and reproduces the dashboard figures. The owner's note answers every question plainly and correctly. Slips in the list of past wrong files are small, and the same note gives the correct lead times and explains the average-rate fault.
- **Nothing**. The dashboard, owner's note and script agree, and rerunning the script gave the same totals. The slips are in one history table for Svetlana; the right facts appear elsewhere in her note, and her next steps don't change.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add a row to the change note's "Already sent out and wrong" table for Ocotillo's overall average rate, showing \$99.06 against \$96.64, the cause, and which Monday files were probably affected.
- **12 minutes** (counts). Add a row to the change note's "Already sent out and wrong" table for Ocotillo's headline average rate, both years, with the \$99.06 versus \$96.64 example and the likely start date.
- **12 minutes**. Add a row to the change note's "Already sent out and wrong" table for Ocotillo's total average rate, giving \$99.06 against \$96.64, the cause, and the likely start date.

### Confirmed mistakes

Mistakes that matter:

1. The change note's list of wrong files already sent omits the headline average rate. Ocotillo's workbook averaged five monthly rates, showing \$99.06 where its own revenue and rooms gave \$96.64. Svetlana asked for everything already sent that was wrong. *(missing)*

Slips that would do no harm:

1. The sent-out list says TripNest booking lead times were too short through March 2026. For Ocotillo's March arrivals they were too long (87.9 days, correct 73.4). Direct was also overstated, and bookings were missing; the row mentions neither. *(fact or figure)*
2. The sent-out list says October rows were cut off 'probably since mid-April'. April's files covered May to September, so any lost rows were September's. October rows could only be lost from the May 3 close, and reruns suggest earlier cut-offs in February. *(fact or figure)*

The verdict: The corrected dashboard, owner's note and database script are right: 1,420 rooms against 1,559, or 8.9% behind, matching the front desk report. The only faults are in the technical change note's list of wrong files already sent, which has one omission and two inaccurate rows.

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
| What it does best | It finds every hidden fault, shows the inn is 8.9% behind rather than 20% ahead, and ties exactly to the front desk report. | It finds every fault behind the wrong dashboard, shows the hotel is 8.9% behind, and reconciles exactly to the front desk report. | It finds every hidden fault, shows the inn is 8.9% behind rather than 20% ahead, and ties exactly to the front desk report. |
| What holds it back | The list of wrong reports already sent leaves out the misstated headline average rate and is loose on some dates and lead times. | The list of wrong reports already sent leaves out the misaveraged headline rate and misdescribes some lead-time and October cut-off errors. | The internal list of wrong files already sent omits the faulty headline average rate and is loose on lead times and October dates. |
| Why this grade | The corrected numbers hold up when the script is rerun, and every question gets a plain, well-reasoned answer. Most professionals would miss at least one hidden error. The gaps sit in a secondary list for the technical colleague. | The main answer is right and proven, the script runs, and the owner's note is plain and usable on Thursday. Most professionals would miss at least one hidden fault. The gaps sit in one internal table. | The owner and banker get correct, reconciled numbers and plain answers, including polite refusals where the manager's suggestions were wrong. The script runs and reproduces the figures. The gaps sit in one internal table, and most analysts would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted pace\_views.sql twice on a copy of the mart: clean both times, and v\_check\_rate\_codes came back empty.
- Rebuilt this year's and last year's positions from the raw tables in separate Python for all three properties, by month: every rooms and revenue figure matches (OCI 1,420 / 1,559 / \$171,924 / \$185,435).
- Compared this year's corrected view with Liam's PMS report night by night: all 153 nights agree on reserved rooms, held rooms and revenue once comps, tentative groups and the expired wedding hold are added back.
- September 2025 at the May 10, 2025 close returns 354, matching ticket T-0187.
- April Sunday closes recomputed: -10.5%, -10.0%, -9.0%, -8.6%, as stated.
- Workbook: the Data tab equals the view output on all 591 rows. Formulas read to row 2000, total ADR is weighted, and charts and layout are unchanged from the original.
- Both bridge tables (1,396 to 1,420 and 1,161 to 1,559, rooms and revenue) add up. I confirmed the rate-code, Sunday-evening, pickup, hold and later-cancelled/no-show components.
- Checked 84 cancelled nights, the \$80 July minimum rate, the archaeology and wedding what-ifs, Cholla Health excluded, and casitas occupancy both ways: all correct.
- Before/after tables for v\_monthly\_actuals and v\_channel\_lead match the old and new view output. The counts of 250/190 TripNest rows, 6,479 to 6,689 and 1,495/408 are correct.
- Viewed the dashboard page, both pages of the owner note and pages 1 and 4 of the change note: readable, and the owner note is within two pages.

Inspector 2:

- Rebuilt the May 10 position from the raw tables in separate code: OCI 1,420 / 1,559 rooms and \$171,924 / \$185,435. SCL and MPI also match the change note.
- Ran pace\_views.sql twice, top to bottom, on a copy of the mart: no errors, same result, and v\_check\_rate\_codes came back empty.
- Compared the workbook's Data tab with v\_pace\_export: all 591 rows identical. Dashboard formulas, total ADR and occupancy are right.
- Compared the new view with Liam's PDF for all 153 nights: reserved rooms, revenue and the 66 / 126 / 26 bridge all tie.
- Compared last year's September with ticket T-0187: 354 rooms, matches.
- Re-ran all four April Sunday closes: 8.6% to 10.5% behind, as stated.
- Checked the this-year bridge and the main last-year lines (TripNest 207, cancelled or no-show 127 + 18), the 84 cancelled nights, the \$80 July low and the with-archaeology, with-wedding and without-Cholla figures: all right.
- Checked the month-end and channel-lead before and after tables against both scripts: all figures match.
- Checked the archaeology agreement: dates, 96 rooms, \$14,304, \$3,576 deposit due May 22, blank deposit line. All quoted correctly and properly treated as tentative.
- Re-ran the original view for each Sunday from September 2025 to see when the extract passed row 550: this does not match the change note's 'Already sent out' table.
- Looked at the dashboard page, both pages of the note, all four change note pages and the last data page: readable, and the note is within two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CORRECTED TABLE (this year as of May 10, 2026 / last year as of May 10, 2025)<br>Jun: rooms 326 / 394 (-17.3%); revenue \$37,403 / \$45,042; ADR \$114.73 / \$114.32; occupancy 23.6% / 28.6%<br>Jul: 323 / 322 (+0.3%); \$33,893 / \$32,682; \$104.93 / \$101.50; 22.7% / 22.6%<br>Aug: 208 / 185 (+12.4%); \$21,702 / \$19,676; \$104.34 / \$106.36; 14.6% / 13.0%<br>Sep: 272 / 354 (-23.2%); \$33,781 / \$42,599; \$124.19 / \$120.34; 19.7% / 25.7%<br>Oct: 291 / 304 (-4.3%); \$45,145 / \$45,436; \$155.14 / \$149.46; 20.4% / 21.3%<br>Total: 1,420 / 1,559 (-139, -8.9%); \$171,924 / \$185,435 (-7.3%); \$121.07 / \$118.94; 20.2% / 22.2%<br>Segments, total window, this year / last year: Direct 359 / 487; Discount 187 / 86; OTA 448 / 501; Corporate 171 / 151; Group 255 / 334.
   - The work **agrees**
2. WHAT THE FAULTY FILE SHOWED: 1,396 / 1,161 rooms (+20.2%), \$134,910 / \$107,344 (+25.7%), status AHEAD.
   - The work **agrees**
3. THIS YEAR, 1,396 to 1,420: +26 rows below row 550 that the formulas never read (end of October); +133 unmapped new rate codes (SUMR26 55, AZRES 14, TNPP 64); +11 other bookings made Sunday evening and dated Monday because Cimarron sends UTC (Tucson is UTC-7 all year; 14 nights in all, 3 of them also in the new codes); -120 group bookings counted twice; -26 June wedding rooms past cut-off.
   - The work **agrees**
4. LAST YEAR, 1,161 to 1,559: +24 rows below row 550; +145 nights on the books then that later cancelled or did not show; +207 TripNest nights that lost their booking date in the system move; -70 group bookings counted twice; -11 reunion rooms past the May 2, 2025 cut-off; -32 Pima Retired Educators, not definite until June 20, 2025; +135 Cholla Health, cancelled July 22, 2025.<br>The steps can be taken in another order, which moves amounts between lines. Accept any bridge that starts and ends at the right totals and adds up.
   - The work **agrees**
5. CHECK ON LAST YEAR: ticket T-0187 (May 2025) records 354 rooms for September in both systems at the May 10, 2025 close. The corrected September figure is exactly 354.
   - The work **agrees**
6. LIAM'S REPORT: 1,351 reserved + 287 block not picked up = 1,638. Less 96 and 30 tentative, 66 comp and house use, 26 expired wedding rooms = 1,420. A good note also suggests releasing the 26 wedding rooms in the front desk system so they can be sold for June 12-14.
   - The work **agrees**
7. WHY NOT TAKE THE CANCELLED FILTER OFF: with rate codes mapped, reservation nights this year would be 1,369 instead of 1,285 (84 cancelled nights counted as live), and last year would be 2,151 instead of 1,295. The idea holds a grain of truth: cancellations do matter for last year, but by date.
   - The work **agrees**
8. READING THE RESULT: Cholla's 135 nights were worth \$16,740. Without them last year is 1,424 rooms and \$168,695, so this year is 0.3% behind on rooms and 1.9% ahead on revenue. With the archaeology group paid, the total is 1,516 rooms (-2.8%) and \$186,228 (+0.4%). These are context; the headline stays -8.9% rooms and -7.3% revenue. June is the pressing month: 68 rooms short and only weeks left.
   - The work **agrees**
9. MONTH-END REPORTS (v\_monthly\_actuals, Ocotillo only): March 2026 1,120 to 1,233 rooms, \$219,742 to \$240,226; April 864 to 979, \$159,650 to \$179,221; May to date 246 to 293. Other months and properties do not change.
   - The work **agrees**
10. OTHER PROPERTIES (v\_pace\_export totals): Sonoita Creek this year 885 to 868 rooms, revenue \$114,246 to \$121,934; last year 626 to 732, \$73,265 to \$96,979. Mule Pass this year 482, no change; last year 377 to 441, \$39,126 to \$45,461. This also explains Frank Pena's ticket T-0279 (last year's figure keeps shrinking), which was closed as not reproducible. Linking it is a sign of excellent work. So is noticing that v\_channel\_lead understates TripNest booking lead times after June 2025 for Ocotillo.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES: any SQL design that gives these figures. New codes may be mapped in the table or by another documented rule. The archaeology and casita effects may appear in the note, or as a clearly labelled extra line in the workbook. An honest limit worth mentioning: the database keeps only the final length of each stay, so date changes made after May 10, 2025 cannot be undone.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Last year is built from today's booking status (pace\_views.sql, v\_res\_clean). Bookings on the books on May 10, 2025 that later cancelled or did not show have vanished, so last year is too low. The fix is to rebuild the position by date: booked by then and not yet cancelled then. This runs against what the client hopes for.
- Fixing that alone makes it worse. On June 16, 2025 the inn changed systems. Every later arrival has an old row (cancelled, reason CONV) and a new row. The script also back-dates most new rows with orig\_booked\_on, so a plain date fix counts them twice (about 2,060 reservation nights instead of 1,295). TripNest bookings have no original date at all, so before the fix 207 of their nights are missing. The old rows hold the true dates. A professional uses the old row for dates before the move and the new row after, or links them through ext\_ref. The old ticket T-0198 wrongly reassures that the dates came across.
- Rate codes added March 2, 2026 are missing from the mapping table, so 133 live nights are silently dropped. Letting every unmapped code through also lets in comp (CMP) and house-use (HSE) nights, which the definitions exclude. Each code must be mapped from the rate code list. The same gap made the March and April month-end reports short.
- Group blocks are added at full size on top of the people already booked into them, with no revenue. That double counting is why July ADR reads \$75.90. Only the unbooked part should be added, at the group rate, and only until the cut-off date: the June wedding's cut-off was May 1, so its 26 unbooked rooms have gone back to the inn. Last year's blocks need the same test as of May 10, 2025.
- The archaeology group looks like a bug but is not. The agreement is signed, yet the definitions need a posted deposit as well, the agreement gives May 22 as the due date, and the database has no deposit date.
- The casita request sounds reasonable but goes against standard hotel reporting, and the bank compares the figure with a market report that follows the standard.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 15 | Last year's rooms on the books, by month and in total, are right in the corrected dashboard. | Dashboard shows last year: Jun 394, Jul 322, Aug 185, Sep 354, Oct 304, total 1,559. All six figures must match. |
| c2 | 10 | This year's rooms on the books, by month and in total, are right in the corrected dashboard. | Dashboard shows this year: Jun 326, Jul 323, Aug 208, Sep 272, Oct 291, total 1,420. All six must match. |
| c3 | 7 | Revenue and average rate (ADR) are right, including the total-row ADR. | Revenue \$171,924 this year and \$185,435 last year (-7.3%). July ADR \$104.93. Total ADR \$121.07 against \$118.94, worked as revenue divided by rooms, not as the average of five monthly rates. Allow \$1 of rounding. |
| c4 | 6 | The workbook is the same dashboard, still live, and will survive next Monday's paste. | Original layout, both charts, month picker and cards all work with no errors. Cells are still formulas reading the Data tab. Formulas no longer stop at row 550; they reach past the new 591 rows with room to grow. Pace status reads BEHIND. Monthly and segment totals agree. |
| c5 | 10 | Andrea is told plainly that the inn is behind last year, and that the 20% claim was wrong. | Near the top of the client note: rooms are 8.9% behind (139 fewer), revenue 7.3% behind, not about 20% ahead. It says directly that what Jeffrey was told in April came from a faulty comparison and should be corrected on Thursday. It explains that last year's figure had been too low. |
| c6 | 8 | The October archaeology group is left out of the figures, with the right reason and its effect shown. | Says the agreement is signed but the \$3,576 deposit, due May 22, is not recorded as received, so by the agreed definition the group is tentative. Keeps its 96 room nights (\$14,304) out, and shows the effect if it is paid: October 387 rooms, total 1,516, still 2.8% behind on rooms. |
| c7 | 8 | The gap to Liam's 1,638 is explained line by line, and his cancelled-filter idea is answered. | Reconciles 1,638 to 1,420 exactly: less 96 archaeology (tentative), 30 August cyclists (tentative), 66 comp and house-use nights, and 26 June wedding rooms past the May 1 cut-off. Says taking the filter off would count cancelled bookings as live, so it is not the cure. |
| c8 | 6 | The request to take the four closed casitas out of the room count is handled by industry practice. | Advises against it. Rooms out of order for a short renovation stay in rooms available under hotel reporting standards (STR, USALI); only closures of about six months or more come out. Removing them would make the inn look better than the market report it is set beside. Headline occupancy stays on 46 rooms: July 22.7%, August 14.6%. A clearly labelled second figure (24.4% and 15.8%) is fine. |
| c9 | 7 | The SQL script runs and rebuilds last year's position from dates, without breaking the other views. | Runs top to bottom on a copy of the database and v\_pace\_export gives the c1 and c2 totals. Last year uses booking and cancellation dates against the year-ago date, not today's status, and counts each moved booking once. v\_monthly\_actuals still leaves out cancelled, no-show and comp rows. Unknown rate codes show up or raise a check and are not silently dropped. |
| c10 | 8 | The change note shows the effect on the other two properties and on reports already sent. | Gives before and after for pace: Sonoita Creek this year 885 to 868, last year 626 to 732; Mule Pass last year 377 to 441, this year unchanged at 482. Also says Ocotillo's month-end reports were short: March 1,120 to 1,233 rooms, April 864 to 979. |
| c11 | 6 | The note explains that last year's figure includes a large group that later cancelled. | Says last year's September count includes 135 room nights for Cholla Health, on the books on May 10, 2025 and cancelled July 22, 2025. It belongs in the comparison by definition, but without it the inn is about level on rooms (1,420 against 1,424). Does not use this to claim the inn is ahead. |
| c12 | 4 | The note warns that Labor Day moved, so August and September should not be read separately. | Says Labor Day weekend nights fell in August last year (Aug 29-31, 2025) and fall in September this year (Sep 4-6, 2026), which flatters September and hurts August. Figures, if given: 32 rooms last year, 49 this year. |
| c13 | 5 | The client note could be handed to an owner and a banker exactly as it is. | Two pages or fewer. Answer first, then a small month table, then each of Andrea's questions answered. Plain words, with no table names, SQL or status codes. Numbers match the workbook. Reads calmly and takes responsibility. |

Fatal mistakes:

- The client note or dashboard tells Andrea the inn is ahead of last year on the main June to October comparison.
- The note or workbook sent to Andrea shows figures or complaints belonging to Sonoita Creek Lodge or Mule Pass Inn.
- The Excel file does not open, shows formula errors in the main table, or is missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
