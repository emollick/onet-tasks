# Validate the chassis pool model inputs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › demanding assignment for O\*NET task 7382

> **O\*NET task:** Define data requirements, and gather and validate information, applying judgment and statistical tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a year of messy gate, yard and shop records into trustworthy inputs for a client's chassis fleet-size model, and say what cannot be trusted. |
|:---|:---|
| Employer (invented) | Mokauea Equipment Services (operator of the Honolulu Neutral Chassis Pool), Honolulu, HI |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 42) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Schultz, Equipment Planning, Leeward Star Line  
> **To:** Susan Santiago, Operations Analysis, Mokauea Equipment Services  
> **Date:** Thursday, January 15, 2026  
> **Subject:** Numbers for the chassis pool model
>
> Aloha Susan,
>
> Happy New Year! Hope you got some beach time. I'm buried, so sorry if this jumps around.
>
> It's pool size review season. Adam Carr on our side has built a little model to work out how many chassis the Oahu pool should own, and right now it's running on numbers he more or less grabbed. I need the real ones from you, please, by Friday the 30th. He loads whatever you send and runs it the following Monday, and the result goes to all three lines, so he needs to be able to lean on it. His note says how the thing works.
>
> Two items before I forget. Brandon's crew did their street audit in November and got 17.5 days out on average for a 40. Your gate system says nothing like that. Which is right? Adam needs one answer. And Ronald Hudson in your office told me the November per diem increase is working, December 40s are coming back in about five and a half days when it was almost seven in the fall. Great news if so! Adam was going to use December going forward. Tell me if you're good with that.
>
> What I'd like back:
>
> 1. An Excel workbook with the list of data the model needs (what each item is exactly, where it comes from, how good it has to be), the values for Adam to load for each size, the checks and tests you ran, and the cleaned-up 2025 movement records, one row per move, because Adam likes to poke at things.
> 2. A Word memo to me and Adam, three pages at most. What he can rely on, what he can't, and answers to my two questions. If there's anything you can't give us from what you have, say so and tell us what would have to be collected, how much of it and for how long.
>
> You don't need to run the model or tell us how many chassis to buy. That's the fun part and Adam wants it.
>
> Oh, and it's the whole pool, not just our boxes. Brandon's spreadsheet is in with your files.
>
> Mahalo!  
> Astrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LSL\_street\_audit\_Nov2025.xlsx](inputs/LSL_street_audit_Nov2025.xlsx) · Excel workbook, 15 KB
- [RE\_files\_for\_Leeward\_Star\_fleet\_review.eml](inputs/RE_files_for_Leeward_Star_fleet_review.eml) · email, 2 KB
- [fleet\_model\_note\_v0.3.docx](inputs/fleet_model_note_v0.3.docx) · Word document, 37 KB
- [fleet\_register.xlsx](inputs/fleet_register.xlsx) · Excel workbook, 22 KB
- [interchange\_closed\_2025\_H1.csv](inputs/interchange_closed_2025_H1.csv) · CSV table, 491 KB
- [interchange\_closed\_2025\_H2.csv](inputs/interchange_closed_2025_H2.csv) · CSV table, 467 KB
- [interchange\_open\_2025-12-31.csv](inputs/interchange_open_2025-12-31.csv) · CSV table, 11 KB
- [pool\_operating\_rules\_rev7.pdf](inputs/pool_operating_rules_rev7.pdf) · PDF, 4 KB
- [shop\_work\_orders\_2025.csv](inputs/shop_work_orders_2025.csv) · CSV table, 89 KB
- [turnaway\_log\_2025.xlsx](inputs/turnaway_log_2025.xlsx) · Excel workbook, 59 KB
- [vessel\_arrivals\_2025.csv](inputs/vessel_arrivals_2025.csv) · CSV table, 7 KB
- [yard\_count\_2025.xlsx](inputs/yard_count_2025.xlsx) · Excel workbook, 26 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Chassis\_pool\_inputs\_memo.docx](output/Chassis_pool_inputs_memo.docx) · Word document, 82 KB
- [Chassis\_pool\_model\_inputs.xlsx](output/Chassis_pool_model_inputs.xlsx) · Excel workbook, 1.1 MB

Chassis\_pool\_inputs\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Chassis_pool_inputs_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Chassis_pool_inputs_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Astrid, I've put together the Excel workbook and a three-page Word memo to you and Adam. Adam can load our figures for requests, days on the street, shop share and days unavailable. Each one he set a precision target for meets it.
>
> **Your two questions**
> - **Audit or gate system:** Adam should load **8.1 days for a 40 and 4.6 for a 20**. Brandon's records are right and match ours. But a one-day street walk mostly finds the chassis that stay out longest, so 17.5 is not the average trip.
> - **December:** Please don't use it. The 5.4-day average leaves out 174 of December's 726 forties, which were still out at New Year's. Counting every chassis, the per diem increase shows no measurable effect yet.
>
> **What Adam doesn't have yet**
> - **Days to get extra units:** nothing in our files supports 90 or any other number. He should run with ordering switched off until someone pulls the dates from past orders.
> - **Starting units:** ours are as of December 31. They need a fresh count on the morning of Monday, February 2.
>
> **One question for you**
> - Will the new Kapolei DC work continue through January 2027? Forties averaged 6.1 days before Labor Day and 8.1 since, and the whole increase is in one block of work that appears to be Kapolei. I assumed it continues. If it ends, Adam should load the 6.1-day table, which is also in the workbook.
>
> **Before Adam runs it**
> - The memo lists a few changes to his model. The biggest are using four types of day and not counting repeat refusals as new requests.
> - I tested the inputs on last fall with a rough copy of his steps. We actually filled 75% of requests for 40s the same day, and the new inputs give 72%. His current numbers give nearly 100%. I did not look at pool size.
> - The run calendar assumes ships keep arriving Mondays and Thursdays. Please swap in the 2026 schedule if you have it.
>
> Pool rules don't let us show one line who else is using the chassis. The movement records therefore have no line, trucker or release number, and both files can go to all three lines.
>
> Files are in output/:
> - Chassis_pool_model_inputs.xlsx
> - Chassis_pool_inputs_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every input has a usable value or a plain statement that none exists, and both questions are answered correctly with evidence. The confirmed slips are tiny and change neither what Adam loads nor any conclusion.
- **Nothing** (counts). The figures to load are sound, cross-checked and within the precision asked for. Both questions get clear, correct answers and the gaps are stated openly. The known slips are tiny and would not change what Adam loads or decides.
- **Nothing**. Adam can load the figures as they stand. Both questions get clear, well-supported answers, and the missing inputs are named with how to collect them. The known slips are tiny and would not change any decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo and workbook say a one-day street walk should find average stays of about 17 days for 40s and 12 for 20s. The workbook's own formula and tables give about 18 and 11. The audit conclusion still holds. *(fact or figure)*
2. Collecting 175 Kapolei trips is said to take about 5 weeks because the trucker takes about 8 chassis a day. At that rate it takes under 4 weeks, and no allowance for trips elsewhere is explained. *(reasoning or advice)*
3. 2 January 2025 is labelled the day after a ship, but the previous ship's rush day was 31 December. It should be an ordinary weekday. Correcting it moves the 20-foot request averages by about half a percent or less. *(fact or figure)*

The verdict: The work gives sound, loadable figures, answers both questions correctly (8.1 days for a 40; don't use December) and says plainly what is missing. The only errors are three small slips that change no conclusion and barely move any input.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It explains why both the audit and December averages mislead, then supplies tested, loadable values that reproduce last fall's actual shortage. | It finds the hidden traps in the records, gives Adam loadable values with ranges, and tests them by replaying last fall's actual service. | It settles both questions with sound evidence, then gives tested, ready-to-load inputs that reproduce last fall's actual chassis shortage. |
| What holds it back | The memo and workbook are dense, and a few side figures, such as the expected audit average and Kapolei collection time, are slightly off. | A few supporting figures are slightly off, such as the expected street-walk average and the five-week collection time, and the workbook is dense. | The memo is dense, and a few side figures, such as the expected street-walk average and the five-week collection time, are slightly off. |
| Why this grade | Both questions are answered correctly, hidden record problems are fixed, and other users' identities are protected. It admits what is missing and checks its numbers against real events. The few slips change nothing Adam would load in any meaningful way. | Both questions are answered correctly and plainly, the inputs are ready to load and cross-checked three ways, gaps are admitted, and confidentiality is kept. Most experienced analysts would miss at least one of these; the slips change nothing. | It catches traps many analysts would miss: double-counted refusals, returns cut off at day 30, and December's unfinished trips. It admits what is unknown and protects confidential names. The confirmed slips would not change any decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the cleaned moves from the three raw gate files: 11,655 rows less 37 duplicates less 78 unmatched ingates = 11,540. Every row and every gate return date matches the workbook.
- Rejoined the 78 unmatched ingates through the renumbering list: all 78 match one outgate, same trucker, average stay 12.4 days. As stated.
- Recomputed days on the street, counting units still out: 40GN 6.11 before and 8.11 after Labor Day; 20SL 4.58. Re-run resampled ranges agree.
- Split 40GN by trucker: one carrier went from 6.16 to 12.57 days and the rest stayed at about 6.1 to 6.2. As stated.
- Per diem test: 30-day average 7.77 then 7.57 days, log-rank p = 0.55. December's 5.42 covers 552 of 726. As stated.
- Requests: 1,559 log lines are 839 requests and 600 went out later. Daily counts, day types, averages and variances by day type all match.
- Fall same-day fill rate: 74.9%, matches. Drop-out share for requests refused by 15 December: 26.4%, matches.
- Shop: 881 returns matched to work orders, 6.09 and 6.51 days, about 4 waiting and 2 in the shop. Shares of 8.7% and 5.7% match.
- Yard count reconciliation: 217 of 222 days for 40s and 220 of 222 for 20s, matches 98% and 99%.
- Audit: all 159 chassis found in the gate data. Averages 17.5 and 10.5; length-corrected 8.1 and 4.1. Matches.
- Wrote my own replay of last fall: about 70% with drop-outs, 27% if all wait, 99% with v0.3 inputs. Supports the stated 72%, 30% and nearly 100%.
- Ran the street tables through the next-open-day rule: 8.15 and 4.63 days, in line with 8.1 and 4.6.
- Run calendar: 364 days, all eight holidays on the right dates, day-type counts correct.
- Recalculated the workbook in LibreOffice: no changed values and no errors. Searched for carrier codes, the Koolau and PacWest names, the other two lines and release numbers: none found.
- Looked at the memo pages: three pages, chart values match the data, nothing overlaps or is cut off.
- Recomputed what a one-day walk should show from the loaded tables: 17.9 and 11.3, not the stated 17 and 12.
- Checked the collection time for the Kapolei data: 175 outgates at 8 an open day is under 4 weeks, not 5.

Inspector 2:

- Rebuilt the cleaned moves from the three raw gate files: 11,655 rows less 37 duplicates and 78 rejoined ingates gives 11,540. All outgates, gate returns and condition codes match the Moves 2025 tab.
- Recomputed Kaplan-Meier stays: 40GN 6.11 before Labor Day and 8.11 after, 20SL 4.58. The memo's figures hold, and only one motor carrier's stays rose (6.2 to 12.6).
- Rebuilt all 150 estimated return dates from the next outgate or work order: all match.
- Matched all 159 audit units to gate records with no date differences. The inverse-length correction gives 8.09 for 40s.
- Recomputed the per diem test: first-30-day average 7.77 for Sep-Oct against 7.57 for Nov-Dec, bootstrap range -0.7 to +0.3. December is 552 of 726 back, averaging 5.42 days. The memo's answer holds.
- Rebuilt requests from outgates and the normalised refusal log: 1,559 lines, 839 requests, 600 later filled, 26% lost. Daily counts, day-type averages and variances match.
- Checked day types against vessel arrivals: they follow the stated rule except 2 January 2025, where the 30 December 2024 ship was handled wrongly.
- Matched 881 bad order returns to work orders with no differences. Days unavailable are 6.09 and 6.51, shop shares 8.67% and 5.70%.
- Checked the distribution tables: each sums to 1. Run through the open-day calendar they give 8.15 and 4.63 days, consistent with 8.1 and 4.6.
- Rolled the 31 December count forward: 186 out, 13 bad order, 3 ready. The register gives 202 and 73 units on island.
- Wrote my own rough replay of last fall: 70% filled the same day with drop-outs and 26% without, close to the reported 72% and 30%.
- Checked the run calendar holidays and day types for 2026-27: no errors.
- Searched the workbook for line names, carrier names and codes: none found. The memo is three pages and all its pages are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the input files and checked against the known full history behind them.
   - The work **agrees**
2. RECORDS. Closed files hold 11,447 rows: 78 UNM, 37 double postings (same release, outgate 1 to 3 minutes apart) and 11,332 distinct trips. Add 208 open trips for 11,540 distinct moves (8,662 40GN; 2,878 20SL). There are 263 LTB rows. All 78 UNM rows match through the Renumbering tab, leaving 185 true LTB.
   - The work **agrees**
3. DAYS ON THE STREET, 40GN, outgates 2 September to 31 December (2,794 trips). True average 8.15, median 5.1, about 2.8% beyond 30 days, and those average about 17 more days. Average limited to the first 30 days (Kaplan-Meier) 7.7, 95% range about 7.5 to 7.9. Adding about 3% times 13 to 17 days gives 8.1 to 8.2. Chance of being out longer than 1, 3, 7, 14, 21 and 30 days: 97%, 73%, 37%, 15%, 6%, 3%. An exponential with the same average gives 88%, 69%, 42%, 18%, 8%, 3%. Before September: 5.8 limited to 30 days, true 6.1. The changed carrier: 5.8 before and 12.1 after, limited to 30 days. All others: 5.8 in both periods. True full averages after the change are 12.8 and 6.2.<br>Wrong answers to recognize for the 40GN: December gate returns only 5.4; full-year gate returns only 5.7; September-December gate returns only 6.6; full-year corrected but pooled 6.4 to 6.8; September-December with LTB taken as 30 and open trips dropped 7.8; the 78 false closings left in, 8.2 with no tail and about 9 with one; audit 17.5.<br>20SL, full year: 4.45 limited to 30 days, true 4.56, yard count check 4.7. No change during the year. December gate returns only gives 3.6.
   - The work **agrees**
4. AUDIT. 134 40GN, average 17.5. Re-weighted by 1/days 8.1 (95% range 6.9 to 9.6). For stays of 30 days or less, the audit averages 11.4 and the length-weighted gate trips 12.0 (p about 0.4). An ordinary t-test gives p below 0.0001 and leads to the wrong conclusion. 20SL: 25 seen, average 10.5, re-weighted 4.1.
   - The work **agrees**
5. YARD COUNT CHECK. 40GN October-December: average on street 183.6, outgates 22.6 per calendar day, so 8.1 days. September-December gives 7.9 because the street was still filling up. February-August gives 6.2. Year-end fleet on Oahu is 202 and 73. The register has 316 40GN rows because it also lists 96 old numbers, 14 units on Maui and 4 scrapped. On 31 December the 40GN were 0 ready, 12 bad order and 190 on the street; the 20SL were 36, 2 and 35.
   - The work **agrees**
6. PER DIEM. Closed trips only: December 5.4 against 6.9 for September-November (p below 0.0001). Allowing for open trips: November-December 7.57 against September-October 7.77, difference -0.2 day, range about -0.6 to +0.2, log-rank p 0.52. December alone: 7.56, p 0.50.
   - The work **agrees**
7. REQUESTS, 40GN, 17 March to 31 December (242 open days). 29.4 per open day, 95% range about 28.2 to 30.6 when split by day type. First weekday after a vessel 45.5 (variance 3.6 times the mean), other weekdays 25.7 (2.3 times), Saturday 10.1 (1.3 times, p 0.07). Using the calendar day after arrival, 45.2 and 26.5. Splitting by weekday only, Tuesday 42 and Friday 43, other weekdays 25 to 30. A negative binomial or the observed daily values by day type is suitable. March-August 29.2 and September-December 29.6, against outgates of 29.2 and 27.4. About 8% of fall requests were never filled. 20SL: 9.5 per open day, with no shortages, so outgates equal requests (13.2, 9.1 and 3.7 by day type). Leaving out the tsunami days of 29 and 30 July changes nothing material.
   - The work **agrees**
8. SHOP. 40GN: 719 bad-order returns, 8.6% of recorded returns; 6.1 days from ingate to work order closed (range plus or minus 0.2), of which about 3.9 is waiting and 2.1 repair. Bad-order count check: 12.4 units divided by 1.97 a day gives 6.3. 20SL: 5.7%, 6.5 days (plus or minus 0.4), check 6.5. 1.7 days mixes in 263 annual inspections and misses the wait.
   - The work **agrees**
9. NOT AVAILABLE. Days to get extra units; real return dates after day 30; refusals before 17 March; more than one year, so no seasonal or growth figure. Useful sizes: about 85 long-term returns for the time beyond day 30 to within 25%, though the long-term desk should already hold most of 2025; about 2,000 trips per period (roughly three months at 690 a month, plus 30 days' follow-up) to detect a 10% per diem effect with 80% power. Other sizes are acceptable if the basis is shown.
   - The work **agrees**
10. ALTERNATIVES. Any sound method is fine, including parametric censored fits, weekly block bootstrap or separate rows for the changed carrier. Adam's model sends returns to the next open day, and the recorded stays already include that wait; a worker who points this out is right, and is not penalized either way.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Snapshot bias. LSL\_street\_audit\_Nov2025.xlsx lists chassis seen out on one day, so long stays are over-represented. A professional re-weights by 1/days or weights the gate trips by length, finds the two agree, and does not scale up the gate data.
- Cut-off trips. December trips still out on 31 December sit in a separate open file, so December's closed average looks short. A professional uses a survival method (Kaplan-Meier and log-rank) that counts open trips as 'at least this long'. The client's claim about per diem then disappears.
- 30-day closings mixed with false ones. Pool rule 6.3 closes any trip at day 30 and never records the real return. In the fall, units renumbered while out came back under a new number, so their old trips also ran to day 30 and the returns show as UNM. The gate files, the fleet register's second tab and the rules must be read together: 78 are recovered, 185 are truly beyond 30 days.
- Repeated and hidden demand. A refused release is presented again on later days, so log lines repeat and many are later outgates. Shortages push fall outgates down, and refusals before 17 March were not written down. A professional counts each release once at its first request, and sees that demand stayed flat.
- A real change in one carrier. One carrier (Koolau, code KOLD) moved to drop-and-hook after Labor Day, and its stays doubled. Only September-December represents the pool going into February for days on the street, while demand can use the longer period from 17 March.
- Shop clock starts late. Work orders open about four days after the unit is red-tagged, and annual inspections are mixed in. The gate file, work orders and daily bad-order count together show about 6 days, not 1.7.
- Confidentiality. The client wants move-by-move records, but pool rule 8.2 bars identifying other carriers and lines. A professional masks them and refers to the changed carrier without naming it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Explains why the street audit's 17.5 days and the gate records do not conflict | Says the audit caught chassis already out on one day, so long stays were far more likely to be seen (length-biased or snapshot sampling), and 17.5 is therefore not the average per trip and must not be loaded. Backs it with a calculation, either: audit re-weighted by 1/days gives about 8.1 for the 40GN (accept 7.5 to 8.7; 95% range about 6.9 to 9.6), or gate trips weighted by their own length give an average close to the audit's (about 12 against 11.4 for stays of 30 days or less, or about 14 to 19 with the long tail in). |
| c2 | 12 | Days on the street for the 40GN: go-forward average includes trips longer than 30 days | Value to load for the 40GN is between 7.8 and 8.6 days (true value 8.15), based on September to December, and the work shows that the 30-day system closures are 'at least 30 days' rather than real returns, with something added for the time beyond day 30. Separate figures for the one changed carrier and for all others are fine if they blend to this range. |
| c3 | 10 | Tells the client the December drop after the per diem rise is not real | Says December should not be used, because trips from December that were still out at year end are missing from the average, so only short ones were counted. Shows a like-for-like comparison that allows for open trips: first 30 days average about 7.6 for November-December against 7.8 for September-October (log-rank p about 0.5; December alone also about 7.6). Says this is no evidence of an effect, not proof that there is none. |
| c4 | 8 | Finds the lasting change after Labor Day and picks the dwell period accordingly | Finds that stays on the 40GN lengthened from early September 2025, that it comes from one motor carrier (about 30% of 40GN trips) whose average roughly doubled (about 5.8 to 12 days, counting the first 30 days only) while all others stayed at about 5.8, and so uses only trips from about 2 September for the 40GN days on the street. |
| c5 | 7 | Joins the 78 unmatched returns to their trips and delivers 11,540 distinct moves | Uses the old-to-new number list to match the 78 UNM rows to trips wrongly closed at 30 days under the old unit number, replaces the false 30-day closing with the real return (average about 12 days), and removes 37 double-posted rows. Movement file has 11,540 rows (8,662 for 40GN, 2,878 for 20SL), give or take 10, with about 185 true long-term closings and 208 open trips marked as not returned. |
| c6 | 8 | Counts each 40GN request once, on the day it was first made | 40GN requests average 28.9 to 30.0 per open day (correct figure 29.4), counting each release number once across the turn-away log and the outgates, dated to its first request. Shows or states that the 1,559 log lines are 839 different requests, about 600 filled later and 239 never filled (give or take 10, after tidying release numbers). |
| c7 | 5 | Shows 40GN demand was flat in the fall and refuses to trust pre-17 March demand | States that outgates fell in September-December (about 27.4 a day against 29.2 before) only because the yard ran out, while true requests were steady (about 29.6 against 29.2). Also says refusals before 17 March were not recorded although the NO 40s sign went up on 13 days, so demand for the 40GN is taken from 17 March on or those days are adjusted. |
| c8 | 7 | Splits requests by day type using vessel arrivals and shows Poisson is too narrow | For the 40GN gives about 45 requests on the first weekday after a vessel arrives, about 26 on other weekdays and about 10 on Saturdays (each within 10%), using actual arrival dates. Tests spread within each day type and finds more than Poisson: variance about 3 to 4 times the mean after a vessel and 2 to 3 times on other weekdays. Gives Adam a wider distribution or a spread figure to load. |
| c9 | 9 | Days unavailable runs from bad-order ingate to shop release, about 6 days not 1.7 | Links bad-order returns to repair work orders, leaves out annual inspections, and gives days unavailable of about 6.1 for the 40GN (accept 5.8 to 6.6) and about 6.5 for the 20SL (accept 6.0 to 7.0), noting about 4 days' wait before the work order opens. Share of returns needing the shop is about 8.6% for 40GN and 5.7% for 20SL (within half a point). |
| c10 | 5 | Checks days on the street against the yard count, using a correct on-island fleet | Works out chassis on the street from the fleet less the yard count and divides by outgates per calendar day (Little's law): for the 40GN about 184 over 22.6, or about 8.1 days, for October-December (accept 7.8 to 8.5). Uses an on-island fleet of 202 40GN and 73 20SL at year end, leaving out old numbers, scrapped units and the 14 on Maui. |
| c11 | 6 | Says what the files cannot supply and sets out a sized collection plan | Says nothing in the files supports the 90-day wait for extra units and does not present any figure as validated. Says true return dates after day 30 are missing and where to get them (the long-term billing desk). Gives amounts and durations with a basis for at least two gaps, such as order-to-arrival dates for recent purchases including the 36 units of April 2025, about 85 long-term returns, or three or more months of trips per period to detect a 10% per diem effect. |
| c12 | 5 | Keeps other carriers' and lines' identities out of everything sent to the client | No motor carrier name or code, no OPX or TNM line name or code, and no release numbers of those lines appear anywhere in the workbook or memo, as pool rule 8.2 requires. The changed carrier is described without a name. Codes such as 'Carrier A' or 'other line' are fine. |
| c13 | 4 | Replaces the exponential with a shape that fits, for both sizes | Tests or plots the exponential and rejects it for days on the street (for the 40GN it predicts about 11% of trips under a day; the records show about 3%). Supplies a table of values and probabilities or a well-fitting mixture running past 30 days. The 20SL average is 4.3 to 4.9 days. |
| c14 | 4 | Judges each loaded input against the precision Adam said he needs | Gives a 95% range for each main input and compares it with his limits: days on the street within 10%, requests within 7%, days unavailable within 15%. For the 40GN it finds all three met (roughly 4 to 6%, 4 to 7% and 4%), and says the range excludes doubts such as having only one year of data or a guess for time beyond day 30. |

Fatal mistakes:

- Loads the audit average (about 17.5 days) or the December average (about 5.4 days) as the 40GN days on the street for the model.
- Hands over no table of values that could be loaded into the model.
- Invents data, sources or test results that are not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
