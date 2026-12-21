# Build a delivery scorecard for a ship supplier

[All jobs](../../../README.md) › [Management](../../README.md) › [Transportation, Storage, and Distribution Managers](../README.md) › demanding assignment for O\*NET task 21351

> **O\*NET task:** Establish or monitor specific supply chain-based performance measurement systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a small ship supplier's order, dispatch and vessel records into a working performance scorecard, and advise the owner on targets and a partner's proposals. |
|:---|:---|
| Employer (invented) | Rice's Point Ship Supply Co., Duluth, MN |
| To hand over | Excel workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 29) |
| Left for a person after the AI | **1 hour 33 minutes**, so 94.5% of a person's time is saved (three judges: nothing, nothing, 50 minutes; three more on the confirmed mistakes: 1 hour 30 minutes, 1 hour 33 minutes, 1 hour 44 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 40 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Carlson <debra@ricespointshipsupply.com>  
> **To:** Thomas Stone <thomas@ricespointshipsupply.com>  
> **Date:** Monday, April 20, 2026, 10:06 AM  
> **Subject:** FW: Grading ourselves this season
>
> Thomas,
>
> Harold's note is below. Build me the measurement system we will actually run. The records are in the folder. I want two things:
>
> 1. **An Excel workbook.** No more than six measures, each defined so that two people counting the same order get the same answer. Show the 2025 season by month and in total, with every order's result visible so I can pick one and check it. Load this season through yesterday. Brenda must be able to add orders every week until layup and have the numbers update. Formulas, no macros.
>
> 2. **A memo to me in Word, two pages at most.** Where we stood in 2025 and where we stand now. The target for each measure, and why that number. How often we look, and what we do when one goes wrong. Yes, no or changed on each of Harold's five points, with the reason.
>
> The standard is our Service Promise as written. I am not changing it. Brenda has 90 minutes a week for this, and that is a ceiling. No hires and no new software.
>
> Where a number rests on a judgment, say so and say how far it could move. I will read this with the files open.
>
> Both by Thursday morning. We start May 1.
>
> Debra
>
> ---------- Forwarded message ----------  
> **From:** Harold Powell <harold@ricespointshipsupply.com>  
> **To:** Debra Carlson <debra@ricespointshipsupply.com>  
> **Date:** Friday, April 17, 2026, 4:41 PM  
> **Subject:** Grading ourselves this season
>
> Debra,
>
> Homer sent me the season numbers and they are good. Let's put them to work from May 1.
>
> 1. On time: 98% every month. Green if we make it, red if we don't.
> 2. Fill: the order system shows 99% of lines shipped in full. Post it and hold it there.
> 3. Rank the three drivers every month. \$300 to whoever is on top.
> 4. Call the steward after every delivery and get a score from 1 to 5.
> 5. Tell the fleets. My line for the May letter: "95% on time in 2025, 98% since we put phones in our trucks, and perfect so far this year."
>
> Every fleet I ever bought for graded its suppliers. I'd rather we did it first.
>
> Harold

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_how\_did\_we\_do\_last\_year.eml](inputs/RE_how_did_we_do_last_year.eml) · email, 1 KB
- [credit\_memos.xlsx](inputs/credit_memos.xlsx) · Excel workbook, 9 KB
- [dispatch\_log.xlsx](inputs/dispatch_log.xlsx) · Excel workbook, 54 KB
- [how\_we\_keep\_the\_records.docx](inputs/how_we_keep_the_records.docx) · Word document, 38 KB
- [order\_lines\_export\_2026-04-20.csv](inputs/order_lines_export_2026-04-20.csv) · CSV table, 316 KB
- [orders\_export\_2026-04-20.csv](inputs/orders_export_2026-04-20.csv) · CSV table, 91 KB
- [port\_calls\_ais.csv](inputs/port_calls_ais.csv) · CSV table, 56 KB
- [service\_promise\_SP-4.pdf](inputs/service_promise_SP-4.pdf) · PDF, 3 KB
- [truck\_app\_events.csv](inputs/truck_app_events.csv) · CSV table, 61 KB
- [truck\_app\_settings.json](inputs/truck_app_settings.json) · JSON data, 2 KB
- [vessel\_eta\_notices.csv](inputs/vessel_eta_notices.csv) · CSV table, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Grading\_Ourselves.docx](output/Memo_Grading_Ourselves.docx) · Word document, 40 KB
- [Service\_Promise\_Scoreboard.xlsx](output/Service_Promise_Scoreboard.xlsx) · Excel workbook, 3.2 MB

Memo\_Grading\_Ourselves.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Grading_Ourselves.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Grading_Ourselves.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra,
>
> The workbook and the two-page memo are ready. Graded against the Promise as written, we were on time on **80.4% of 2025 orders** (307 of 382), not 95%.
>
> | Measure | 2025 | This spring, to April 19 | Target from May 1 |
> |---|---|---|---|
> | On time | 80.4% | 87.5% (21 of 24) | 90% |
> | Complete lines | 93.8% | 94.1% | 95% |
> | Billed right | 95.1% | 100% | 98% |
> | Two-hour window | 55.0% | 20.8% | 100% |
> | Unload tap recorded | 86.8% | 82.6% | 95% |
>
> - **The phones made no difference to on time.** We were at 81% before August 11 and 80% after. Homer's log now shows when the truck reaches the gate, about 23 minutes before it reaches the ship.
> - **Our windows went from two hours to mostly four in early September.** I found no record of ships asking for that, and it did not make us more punctual.
> - **Harold's May line should not go out.** This spring already has two late orders and one boat that sailed without her stores. The memo has a replacement line.
>
> **How far the on-time number could move.** 2025 could be anywhere from 73% to 82%, depending on cancel notes and how drivers wrote their times before the phones. The memo gives the range for each judgment.
>
> **Decisions I need from you before May 1**
> 1. Do we go back to two-hour windows unless the ship asks? I graded past orders on the window we sent. Had those windows closed at two hours, 2025 could be as low as 69%.
> 2. Can I make the unload tap required in the truck app and turn on its missed-tap alert? On time depends on that tap.
> 3. Will you hold Harold's line out of the letter?
>
> **To settle before we start**
> - **Brenda's time:** I estimate 36 minutes a week plus credits and misses, and about 63 in last year's heaviest week. That assumes she can pull five exports each Monday. The pasting time is my estimate, so I will time her first two Mondays.
> - **Excel test:** I ran a made-up week through the workbook and it graded correctly, but in LibreOffice, not Excel. Brenda should do a trial paste in Excel before May 1.
> - **Credit memos:** 21 numbers are missing from the list. Brenda should say whether they were voided. At worst they cost half a point on Complete.
>
> To check an order, type its number on the "Check an Order" tab.
>
> Thomas
>
> Files are in /work/output:
> - Service_Promise_Scoreboard.xlsx
> - Memo_Grading_Ourselves.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The workbook grades every order by the written promise, and the memo answers everything asked, with its main doubts stated. The faults are small: the 69% risk is disclosed, and the Checks tab catches misses the weekly list skips.
- **Nothing** (the middle answer). The grading follows the written Promise, every order can be checked, and all five of Harold's points are answered. The remaining slips are small, change no decision, and the workbook's own checks would flag a miss left off the list.
- **50 minutes**. The grading is sound, traceable and answers every request. But Debra would be approving a 90% target and shorter delivery windows together without being told they conflict, and the weekly list can drop a missed order.
  - Tell Debra in the memo that returning to two-hour windows makes the 90% on-time target much harder, and either justify 90% on that basis or reset it. (30 minutes)
  - Correct the weekly miss-list formula so a missed order due exactly at midnight starting Monday appears, then test it with one example. (10 minutes)
  - State that the 21 missing credit memos could pull 2025 billing accuracy from 95% to about 90%, and correct the "at worst half a point" wording. (10 minutes)

So the judges left nothing to do. But 5 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 30 minutes**
  - State that two-hour windows make 90% harder, rework the misses to remove from the 69% starting point, then confirm or reset the target in memo, workbook and message. (35 minutes)
  - Change the miss-list formula to include deadlines exactly at Monday midnight, copy it down every order row, and test with a missed order at that time. (10 minutes)
  - Work out Billed right if all 21 missing credits were price corrections, about 90%, and add that range to the workbook, memo and message. (15 minutes)
  - List the 35 missing order numbers, add them as a caveat to the on-time range in workbook, memo and message, and ask Natalie what happened to them. (20 minutes)
  - Rewrite the memo's rule so Homer must reset the deadline at every new arrival estimate, earlier or later, and add that step to the workbook's weekly instructions. (10 minutes)
- **1 hour 33 minutes** (counts)
  - Rework the 90% target counting misses against two-hour windows, then keep or change it, and say in the memo, evidence sheet and message that shorter windows make it harder. (40 minutes)
  - Change the miss-list formula to include deadlines falling exactly at Monday midnight, copy it down every order row, and test it with a missed order at that time. (10 minutes)
  - Work out Billed right if all 21 missing credits were price corrections, add that range to the memo and evidence sheet, and correct "at worst" in the message and checks note. (15 minutes)
  - List the 35 missing order numbers, show how far they could move the on-time figure, add the caveat to the memo, workbook and message, and ask Natalie what happened to them. (20 minutes)
  - Rewrite the memo's rule so Homer must reset the deadline every time a new arrival estimate comes in, earlier or later, and add that step to the workbook's weekly instructions. (8 minutes)
- **1 hour 44 minutes**
  - Recount the misses as if windows closed at two hours, then keep or reset the 90% target and explain the harder climb in memo, message and workbook. (35 minutes)
  - Change the weekly miss list formula to include deadlines at exactly midnight Monday, copy it down every order row, and test it with a missed order. (12 minutes)
  - Work out Billed right if all 21 missing credits were price corrections, about 90%, and add that range to the memo, message and workbook notes. (20 minutes)
  - List the 35 missing order numbers, check them against the other records, ask Natalie what happened, and add the caveat to the on-time range in memo, message and workbook. (25 minutes)
  - Rewrite the memo's rule so Homer must reset the deadline at every new arrival estimate, earlier or later, and add that step to the workbook's routine. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 90% on-time target is worked out from misses on the windows actually sent, many of them four hours. The memo also asks to return to two-hour windows, where 2025 could be as low as 69%, and never says this makes 90% harder. *(reasoning or advice)*
2. The weekly miss list skips any missed order whose deadline was exactly midnight at the start of Monday, though the table above counts it. Nobody would be prompted to follow it up. Two orders this spring had that deadline. *(does not work)*
3. The message says 21 missing credit memo numbers cost "at worst" half a point on complete lines. If they were price corrections, Billed right could fall from 95% to about 90%. No range is given for that measure, though Debra asked for one. *(reasoning or advice)*
4. Thirty-five order numbers are missing from the 2025 sequence, about 8% of those issued, and nothing says so. They may be harmless voids, but the on-time range should carry that caveat and Natalie should be asked. *(missing)*
5. The fix for wrong deadlines only limits when Homer may change them. In four of the 22 cases the boat moved earlier and he never changed the deadline. He should have to reset it at every new arrival estimate, earlier or later. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the heaviest week would take 63 minutes against 136 by hand. Those are two different weeks: the 63-minute week was 87.5 by hand, and the 136-minute week would take 51. *(fact or figure)*
2. The memo says calling every steward would put Brenda over 90 minutes in 31 of 45 weeks. That includes calls on cancelled orders; counting deliveries only, it is 29. The conclusion stands. *(fact or figure)*
3. The memo calls 23 lines "half the damage and wrong items". That is half of 46 lines that also include spoiled and short goods; half of damage and wrong alone is about 20, so the fixes fall slightly short of 95%. *(fact or figure)*

The verdict: The grading is sound: 80.4% on time and 93.8% complete hold up order by order, and Harold's points are answered well. But the 90% target ignores the proposed return to two-hour windows, some uncertainties go unstated, and the weekly miss list can drop an order.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It rebuilds on-time from the written Promise, explains step by step why 94.8% is really 80.4%, and lets Debra check any order. | It rebuilds on-time from the written Promise, explains step by step why 94.8% is really 80.4%, and lets Debra check any order. | It regrades every order against the written Promise and explains step by step why the dispatcher's 95% is really 80%. |
| What holds it back | It asks for two-hour windows and a 90% on-time target without saying that the first makes the second much harder. | The 90% on-time target rests on mostly four-hour windows, yet the memo asks for two-hour windows without saying that makes 90% harder. | It asks for two-hour windows alongside a 90% target without saying that narrower windows make 90% much harder to reach. |
| Why this grade | It corrects a flattering score using the company's own written promise, gives Brenda a workable weekly routine, and answers Harold with evidence. The target conflict and the midnight gap need fixing, but most professionals would miss far more. | It catches the traps in the records that most managers would miss, and delivers a working weekly tool and clear answers within two pages. The confirmed faults need small fixes or added caveats, not a redo. | The workbook recalculates cleanly, lets Debra check any order, and fits Brenda's time. The memo answers everything in two pages. The target and missing-number gaps matter, but most professionals would miss more of the record-keeping traps. |

<details>
<summary>1 report that did not hold when checked</summary>

- The before-and-after comparison is not on the same yardstick. Windows went from two hours to mostly four about three weeks after the phones went in, so the later orders were graded against an easier close. Holding 80% on doubled windows hides a marked decline against the two-hour standard. The memo presents it as no change.
  - Dropped: Split figures check out, but the yardstick is the Promise: window sent. The memo discloses the doubled windows, unchanged miss rate and 69% floor.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt On time from the raw orders, ETA notices, phone events, port calls and dispatch log: 307 of 382 in 2025 (64 late, 11 missed boats) and 21 of 24 this spring. Every closing time and LATE flag on delivered orders matches.
- Rebuilt Complete line by line, with backorders, missing lines, SN subs, meat tolerance and credits put back: 4,212 of 4,490 and 241 of 256. Matches.
- Checked Billed right, tap rate, window share, the Homer bridge, the driver split and the cause codes against the source. All tie.
- Added a made-up May week and recalculated in LibreOffice (on time to the minute, missed tap, missed boat, withdrawn, never-called, open order, new berth, SN, backorder, dropped line). All graded correctly, and Checks flagged the gaps.
- Recalculated the two-hour-window case: 265 of 382 (69.4%) for 2025. From September 5 on it is 101 of 171 (59%).
- Checked number sequences: 21 credit memo numbers are missing (disclosed), and 35 order numbers from 2025 are missing (not disclosed).
- Checked Brenda's time table: the heaviest week is 63 minutes and by hand 136, as stated. The steward-call count includes cancelled orders.
- Memo is two pages and all five of Harold's points are answered. The workbook has five measures and no macros. The page images I opened are readable.

Inspector 2:

- Rebuilt On time from the raw exports (latest ETA, UTC to local time, unload tap, berth estimate, port calls). All 438 first orders matched the workbook: 307 of 382 for 2025 and 21 of 24 this spring.
- Rebuilt Complete from order lines, backorders, missing line numbers, SN codes and credits. 4,212 of 4,490 and 241 of 256, with every order's line counts matching.
- Checked Billed right, the window measure, the two-hour and four-hour split around September 5, the estimated-time orders and the six doubtful cancels. All agree.
- Checked the bridge from Homer's 94.8%, including the 6 late arrivals typed OT, and the driver split (25 lates for Josiah, 31 of 45 long runs). Correct.
- Checked the signal limits (8 misses in 40 orders, 31 in 450 lines) and the months that would have signalled. Correct.
- Reclassified all 66 late deliveries by planned departure, 'Due by' and latest ETA. The cause counts match, but 4 to 5 of the 22 PLAN cases are not a deadline that was pushed back.
- Added five made-up May orders to the workbook and recalculated in LibreOffice. Grading, months and Checks worked, but a late order closing at Monday 00:00 was left off the miss list.
- Recomputed Brenda's minutes for each 2025 week. The 63 and the 136 fall in different weeks, and the steward-call count includes cancelled orders.
- Viewed both memo page images and the first two workbook page images (Monday Sheet, Scoreboard). The memo is two pages, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ON TIME, 2025 (confirmed windows March 2025 to January 2026). 402 original orders: 371 delivered, 31 cancelled. Adjusted close = window\_close + (last ETA notice for the call minus eta\_at\_confirm). Ship's-side time = log Arr before August 11, UNLOAD\_START after it. Delivered on time 307, late 64, never aboard 11, not counted 20. Result 307/382 = 80.4%.
   - The work **agrees**
2. BRIDGE FROM HOMER. Log 417/440 = 94.8%. Take out 69 backorder rows, all marked OT: 348/371 = 93.8%. Add 5 marked LATE that were on time once the vessel's later ETA is applied (25-0121, 0294, 0354, 0469, 0488): 353. Take off 46 marked OT that were late: 18 where we moved the due time, 4 where the vessel came earlier, 6 marked OT although Arr was past due, 18 where the truck was at the gate but not at the ship: 307/371 = 82.7%. Add 11 never aboard: 307/382 = 80.4%.
   - The work **agrees**
3. BY MONTH OF ADJUSTED CLOSE (on time/counted). Mar-Apr 30/37, May 27/41, Jun 34/37, Jul 35/42, Aug 33/42, Sep 34/41, Oct 37/46, Nov 32/44, Dec 33/39, Jan 12/13. Grouping by the original window may shift an order or two. Three-sigma limits at about 40 orders are roughly 61% to 99%, so no month falls outside them. May (66%) is the closest.
   - The work **agrees**
4. BEFORE AND AFTER THE PHONES. By the Promise 138/171 = 80.7% and 169/211 = 80.1%. By the log 177/195 = 90.8% and 240/245 = 98.0%. Gate to ship takes 6 to 42 minutes, median 24.
   - The work **agrees**
5. MISSING TAPS. 27 orders in 2025 have no UNLOAD\_START. 24 are settled by the gate or signing time. Three are not: 25-0297 (estimated on time), 25-0323 and 25-0327 (estimated late). Whole range 80.1% to 80.9%. Using the raw signing time as the clock is too harsh as a baseline (71.7%, 274/382), because it adds the unloading. It also appears to show a gain after August (66% to 80%) that comes from the wider windows, so it does not support a claim that the phones helped.
   - The work **agrees**
6. WINDOW WIDTH. Windows opening before September 8: 193 of 210 were two hours. From that date: 139 of 172 were four hours. Held to two hours from opening, on-time was 164/210 = 78.1% before and 103/172 = 59.9% after. The second figure is partly because trucks are now planned to the wider window, so it is a guide and not a restatement of the baseline. The files do not say whether vessels asked.
   - The work **agrees**
7. FILL, 2025 delivered orders. 4,490 countable lines after leaving out 45 the stewards dropped (ordered quantity zero). 278 failed: 65 wholly backordered, 29 partly backordered, 106 deleted (gap with no match on the -1 order), 13 unapproved substitutes, 19 shipped short, 46 credited as damaged, wrong, short or quality. 4,212/4,490 = 93.8%. Without the deleted lines 4,212/4,384 = 96.1%. The system's own figure with -1 lines included is 99.2%. A deleted last line would leave no gap, so true fill could be slightly lower.
   - The work **agrees**
8. COMPLETE AND PERFECT ORDERS, 2025. Every line complete on 176 of 371 delivered orders, 47.4%. Perfect 140/382 = 36.6% with price credits counted, 146/382 = 38.2% without. On delivered orders only, 140/371 = 37.7%. All are acceptable if defined.
   - The work **does not give this**: Whole-order completeness and perfect orders are not reported; the request did not require them.
9. CAUSES OF THE 64 LATE DELIVERIES. 18 had a due time that we moved later than the vessel's ETA supports. 4 kept the old due time although the vessel had moved earlier. 29 left the yard late by at least as much as they were late at the ship. 13 left close to schedule and were held at the gate, the escort or the road. A few orders either way between groups is fine. With the 11 never aboard, total misses are 75. Removing all but the 13 gives 369/382 = 96.6%. 98% would allow only 7 misses in 382 orders. Halving all misses gives about 90%.
   - The work **agrees**
10. DRIVERS, 2025 delivered orders (on time/total). Raw: Samir 134/156, Abebe 95/112, Josiah 78/103. Rush (under 24 hours from order to window): Josiah 31/48, Abebe 17/22, Samir 3/5. North Shore, not rush: Josiah 21/26, Abebe 3/5, Samir 4/7. The rest: Josiah 26/29, Abebe 75/85, Samir 127/144. Adjusted to one mix: Josiah 84%, Abebe 83%, Samir 79%, a difference chance could explain. Abebe is ahead of Josiah on rush. The point is that no ranking can be supported, not that Josiah is best.
   - The work **agrees**
11. TIME. By hand: 5.5 minutes an order, 4 a credit, 15 a week for the sheet. An average week of 8.6 orders with two credits takes about 70 minutes. The busiest (November 17 to 23, 2025, 20 orders) takes 125 minutes before credits. Calling every steward adds 6 minutes an order. Workable answers include pasting exports into the workbook and checking only exceptions, or calling a small fixed sample.
   - The work **agrees**
12. 2026 TO APRIL 19. 25 orders, one withdrawn (26-0018). On time 21/24 = 87.5%. Late: 26-0007 (moved four hours by us) and 26-0025 (at the gate at 9:50, at the ship at 10:14, close 10:00). Never aboard: 26-0020. Homer's log shows 26 of 26, three of them backorders. Fill 241/256 = 94.1%. Complete 10/23. Perfect 9/24. Same weeks of 2025: 23/28. Credits come a median of 14 days after delivery, 45 at most.
   - The work **agrees**
13. HAROLD'S FIVE POINTS. 1 On time at 98% monthly: changed (Promise count, reachable target, rolling view). 2 Fill at 99%: changed (first-delivery fill, 93.8% start). 3 Ranking and bonus: no. 4 Steward calls: changed to a small sample or no. 5 Fleet letter: no. "No" to point 1 or 2 is fine if the replacement is given. Fill target: any reasoned figure above 93.8% and below 99%, such as 95% to 97%.
   - The work **agrees**
14. MEASURE SET. No single set is right. A strong one has on time by the Promise, never aboard (or included in on time), first-delivery line fill, perfect or complete orders, trucks leaving on time, and window width.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The arrival clock changed. Before August 11, 2025 "Arr" in the dispatch log is when the driver reached the ship. After that the phone fills it at the dock gate (truck\_app\_settings.json: ARRIVE is a geofence entry and every site is pinned at its gate). Nobody says so. The gap from Arr to Signed jumps from a median of 21 minutes to 45. A professional uses the UNLOAD\_START tap from truck\_app\_events.csv (UTC) after that date, and estimates the 27 missing taps from the signing time less about 22 minutes of unloading.
- Failures missing from the log. Cancelled orders are removed from the log. Eleven of the 31 cancelled in 2025 are boats that sailed after our window closed. The cancel notes do not tell them apart and the cancel time is when Natalie keyed it. They are found by comparing port call departures (UTC) with the window close adjusted for ETA.
- The due time was rewritten. Homer resets "Due by" for our own reasons as well as for vessel moves. The right close is the confirmed window plus the change from ETA at confirmation to the last ETA. This works against us 22 times (18 moved by us, 4 where the vessel came earlier and nobody reacted) and for us 5 times.
- Fill is hidden in the order system. Backordered quantities move to a -1 order and lines that could not be had are deleted, so almost every remaining line looks full. A professional rebuilds the original order from the -1 lines and the gaps in line numbers, without counting a gap twice.
- The promise was loosened. From about September 8, 2025 most windows are four hours, not two. On-time by the promised window stays at 80% but service against a two-hour window fell from 78% to 60%. A professional reports it, asks who requested the wider windows, and tracks window width so the measure cannot be met by padding.
- Driver rankings mislead. Josiah has the lowest raw result because he carries most rush and North Shore work, yet he is ahead of Samir in each type of work. None of these differences is statistically firm. Most late deliveries were already lost when the truck left.
- Small numbers and a tight clerk budget. A 98% monthly test on 40 orders is mostly luck. The measuring work fits 90 minutes in an average week and overruns in a 20-order week, so some of it must be automated, sampled or dropped.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is the 2025 on-time result, counted by the Service Promise, about 80%? | 2025 on-time is given as 307 of 382 orders, 80.4%. Accept 79.5% to 81.5% on a base of 378 to 386. The window must move with the vessel's last ETA in both directions, and backorder (-1) rows must not be counted as orders. |
| c2 | 11 | Does it show that the on-time gain since the phones went in is a change of clock? | States that the log's "Arr" meant ship's side before August 11, 2025 and means the dock gate since then (a median of about 24 minutes earlier). Uses the UNLOAD\_START tap, or an equally sound ship's-side time, after that date. Concludes there was no real gain: about 80.7% before (138/171) and 80.1% after (169/211), against Homer's 90.8% and 98.0%. Accept figures within 2 points. |
| c3 | 7 | Are the 11 orders that sailed without their stores counted as failures, and the other 20 cancellations not? | Finds 11 cancelled 2025 orders where the vessel left after the adjusted window closed: 25-0159, 0165, 0238, 0285, 0318, 0319, 0321, 0382, 0416, 0467, 0520. Counts them as not on time. Leaves out 8 withdrawn beforehand, 6 where the vessel left before the window closed and 6 where it never called. One order wrong either way is fine. |
| c4 | 9 | Is 2025 first-delivery line fill about 94%, with the lost lines put back? | 2025 fill is 4,212 of 4,490 lines, 93.8%. Accept 93.3% to 94.3%. The memo or workbook shows why the 99% is wrong: 94 lines were moved in whole or part to -1 orders and 106 were taken off the order, leaving only a gap in the line numbers. Backordered gaps and deleted gaps are each counted once. |
| c5 | 5 | Is there an order-level measure joining on time, complete and correct, worked out order by order? | Gives a perfect-order result (on time, every line complete, no credit for damage, wrong, short, quality or price) near 140 of 382, 36.6%. Accept 35% to 39.5%, including 146/382 (38.2%) if price credits are left out. Counted per order, not by multiplying rates. Alternatively shows complete orders at about 47% (176/371) beside on-time and explains what it adds. |
| c6 | 7 | Does it notice that delivery windows went from two hours to four in September 2025? | Reports that from about September 8, 2025 most confirmed windows are four hours (139 of 172) when before they were two (193 of 210). Says the Promise is two hours unless the vessel asks, and that this flatters on-time. Gives a size, such as 78% falling to about 60% if judged on two hours. Puts a guard in the system, such as tracking quoted width or the share over two hours. |
| c7 | 9 | Does it refuse the driver ranking and bonus, with evidence on work mix and cause? | Says no to ranking and the \$300. Shows the raw order (Samir 86%, Abebe 85%, Josiah 76%) comes from the work: Josiah has most rush and North Shore runs. Like for like he is not worse than Samir: North Shore 81% v 57%, rush 65% v 60%, ordinary 90% v 88%. Also shows most lates (about 51 of 64) were lost before the truck left the yard. Accept other sensible groupings. |
| c8 | 9 | Does it replace the monthly 98% red/green test with one that allows for small numbers? | Explains with numbers that 40 or so orders a month is too few: one miss is 2 to 3 points, so 98% means no misses at all, and even a true 98% operation would go red in over half of months (0.98^40 = 45%). Notes that 2025 months from 66% to 92% are within chance. Sets a rolling or season-to-date figure, control limits, or review of every miss, with a clear trigger. |
| c9 | 7 | Is the on-time target built from the causes of the 75 misses, not picked or copied? | Sets a 2026 target clearly below 98%, usually 88% to 93%, and ties it to counted causes: about 18 rescheduled by us, 4 where an earlier ETA was missed, 29 left the yard late, 13 held up at the gate or on the road, 11 never aboard. Shows or says 98% is out of reach this season, as fixing everything but the gate and road delays gives only 96.6%. Also measures or manages the main cause, such as trucks leaving on time. |
| c10 | 6 | Does the weekly work fit Brenda's 90 minutes in the busiest week, not just an average one? | Adds up the minutes for a peak week (20 orders, week of November 17, 2025) and fits 90. Sees that the full hand method takes about 125 minutes at 20 orders before any credits, though an average week of 8 or 9 orders takes about 70. Cuts the work: formulas on pasted exports, hand checks only on missing taps or changed ETAs, shorts keyed by Natalie. Steward calls to all (120 minutes alone) are dropped or sampled. |
| c11 | 8 | Do the workbook's results recalculate when an order is changed or added? | Test it. Change the ship's-side time of one on-time order to after its close: its result, its month and the season total all change. Add a new order dated May 2026 or later: it is counted without editing formulas. Every 2025 order shows adjusted close, ship's-side time, result and reason. At most six headline measures, no macros and no error values. |
| c12 | 4 | Is this season to April 19 right, and treated as too early to judge? | 2026 shows 21 of 24 on time, 87.5% (failures 26-0007, 26-0025 and cancelled 26-0020), and fill of 241 of 256 lines, 94.1%. Accept one order or 1 point either way. Says it is too few orders to call better than 2025. Says credits for recent deliveries are still to come (45-day limit, usually about two weeks), so fill or perfect order may fall. |
| c13 | 4 | Does it stop Harold's line for the fleets and say what could be said? | A clear no to the "95%, 98%, perfect so far" line. Shows each part is wrong under the Promise the fleets hold (about 80%, no gain, three failures in 24). Offers something true to say, or a point at which a figure could be published. |
| c14 | 4 | Do the memo and definitions settle the judgment calls and how far each could move the result? | The memo answers all five of Harold's points. Definitions cover who is counted, the clock, missing taps and cancelled orders. At least two judgments carry a size. Examples: 27 missing taps, of which only 3 could change (80.1% to 80.9%); never-aboard orders left out (82.7%); deleted lines ignored (96.1% fill). |

Fatal mistakes:

- Tells Debra that 2025 on-time was about 95%, or that it rose to about 98% after the phones went in, as a true result.
- Approves the sentence for the May letter to the fleets, with or without small wording changes, leaving the 95%, 98% or "perfect" claim in.
- The workbook will not open, or holds no order-by-order results, so no figure in it can be checked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
