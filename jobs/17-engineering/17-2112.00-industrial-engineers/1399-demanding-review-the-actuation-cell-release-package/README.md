# Review the actuation cell release package

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › demanding assignment for O\*NET task 1399

> **O\*NET task:** Review production schedules, engineering specifications, orders, and related information to obtain knowledge of manufacturing methods, procedures, and activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a hydraulics plant's orders, schedule, routings, specifications and shop records, then say which orders can be released and what must change first. |
|:---|:---|
| Employer (invented) | Tallahala Fluid Power, Jackson, MS |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **60 minutes**, so 96.9% of a person's time is saved (three judges: 55 minutes, 60 minutes, 67 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Frances Ramirez, Senior Industrial Engineer  
> **From:** Monique Hunt, Director of Operations, Tallahala Fluid Power, Jackson  
> **Date:** Monday, March 16, 2026  
> **Re:** Actuation cell, weeks 14 to 21: read the package before I sign it
>
> The release board meets Thursday morning. I am being asked to sign rev 2 of the actuation cell schedule: 40 work orders, plus four lines filled from stock. Half of this work came to us from Shreveport, and nobody here has read the whole package end to end. I want you to do that before I sign.
>
> Go through the orders, schedule, routings, part specs, change notices, customer clauses and the shop event log. I want to know how each of these nine parts has to be made, how the routing says to make it, and how the floor has been making it. Then tell me what that means for the orders in front of me.
>
> I need two things by noon Wednesday.
>
> 1. **An Excel workbook.** One tab that covers the process for each part. One tab with a line for every open order line: release it, release it once something specific is fixed, or hold it. Say why, say who has to act, and say whether the promise date stands. Add whatever backup you need so that Dylan and David can check your work.
>
> 2. **A Word memo to me, three pages at most.** Open with whether I should sign. Then give me what has to change first, and in what order. If the work doesn't all fit, tell me what gives and why. Rosa and Lawrence want Tri-Delta at the front of every queue, so give me an answer I can take back to them.
>
> I am not asking for a new schedule. Dylan will build rev 3 from what you tell him. I do need to know whether the dates we have promised are real.
>
> Go with what is in the folder. Where you have to assume something, say so and keep moving. If you find something that can't wait until Thursday, put it at the top.
>
> Monique

Files that came with it ([all of them as text](inputs-as-text.md)):

- [customer\_quality\_clauses.docx](inputs/customer_quality_clauses.docx) · Word document, 37 KB
- [email\_thread\_wk14-21\_rev2.eml](inputs/email_thread_wk14-21_rev2.eml) · email, 3 KB
- [engineering\_change\_notices.pdf](inputs/engineering_change_notices.pdf) · PDF, 6 KB
- [equipment\_calendar\_approvals.xlsx](inputs/equipment_calendar_approvals.xlsx) · Excel workbook, 9 KB
- [master\_schedule\_wk14-21\_rev2.xlsx](inputs/master_schedule_wk14-21_rev2.xlsx) · Excel workbook, 37 KB
- [open\_orders\_2026-03-13.xlsx](inputs/open_orders_2026-03-13.xlsx) · Excel workbook, 13 KB
- [part\_specification\_sheets.pdf](inputs/part_specification_sheets.pdf) · PDF, 22 KB
- [plant\_process\_specs\_TPS.docx](inputs/plant_process_specs_TPS.docx) · Word document, 37 KB
- [routings\_export.csv](inputs/routings_export.csv) · CSV table, 13 KB
- [shop\_floor\_event\_log\_oct25-mar26.csv](inputs/shop_floor_event_log_oct25-mar26.csv) · CSV table, 48 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Actuation\_cell\_rev2\_review.xlsx](output/Actuation_cell_rev2_review.xlsx) · Excel workbook, 67 KB
- [Memo\_actuation\_cell\_rev2.docx](output/Memo_actuation_cell_rev2.docx) · Word document, 41 KB

Memo\_actuation\_cell\_rev2.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_actuation_cell_rev2.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_actuation_cell_rev2.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Monique,
>
> **Don't sign rev 2.** The memo (two pages) and the workbook are done.
>
> **This can't wait until Thursday.** We have shipped parts since October that don't meet the plating specifications.
> - **What happened:** Some high-strength rods, pins and springs were baked 3 hours instead of 23, or went into the oven late. One shaft lot was baked too hot. Every spring lot was load tested before its bake.
> - **Who is affected:** Harrow, Corvane, Meridian, Kestrel and Bluestem each require written notice within two business days. Ngozi should send those notices today; Friday is the last day.
> - **Stock:** Joyce needs to tag 118 pieces in finished stores today.
>
> **What is wrong with rev 2**
> - Six of the nine parts have a routing error, and the 3-hour bake came from the routing.
> - Four work orders are on the wrong drawing revision.
> - The main bake oven is scheduled for about a sixth of the time it needs.
>
> **What you can release**
>
> | Verdict | Order lines |
> |---|---|
> | Release Thursday | 14 (13 work orders and 1 stock line) |
> | Release after a named fix | 28 |
> | Hold | 2, both stock lots |
>
> **Are the dates real?** 41 of the 44 stand. Six of those depend on Corvane approving changes by April 10. The oven has almost no slack until May 11: we can lose one day, but a second makes a Harrow order late.
>
> **For Rosa and Lawrence:** Eight good rods in stock can ship by Friday, which covers the three freighters. The other 18 in stores can't ship. The remaining 16 on the order ship by May 22, not April 23. Putting all 24 first would make a Harrow order late and wouldn't get the freighters flying sooner.
>
> **What could change this**
> - **Bake specifications:** They aren't in the folder, so the 23 hours and the 4-hour limit to start the bake come from working knowledge. David and Ruben must confirm them before the routings are released.
> - **Oven charts:** The log shows time in the oven, not time at temperature. Ruben needs to check the charts on those eight rods before they ship. If they fail, you'll have to decide by April 10 whether Tri-Delta's 24 go first.
> - **Blanks:** I assumed we have material for 12 extra pins and 7 extra shafts to replace the bad stock.
>
> Files are in output/:
> - Memo_actuation_cell_rev2.docx
> - Actuation_cell_rev2_review.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The main advice, oven analysis and line-by-line verdicts are sound and usable. But possibly undersize shipped parts are buried in a footnote, one customer notice is incomplete, and three pin orders carry wrong release or stop instructions.
  - Name the three shipped manifold lots (two Harrow, one Corvane) in the memo's urgent section and action list, and order their bore records checked today. (15 minutes)
  - Change the two newer-revision pin orders to release only after the missing grinding size is set, and correct the release counts in the memo, workbook and covering message. (20 minutes)
  - Add to Harrow's notice and the internal review that shaft lot 25-1133 shows no stress relief or required crack inspection in the shop log. (12 minutes)
  - Move the stop on Corvane's pin order 60178-01 from before plating to before grinding, because the new grinding size also needs Corvane's approval. (8 minutes)
- **60 minutes** (counts). The main advice, oven analysis and dates are sound. But the safety warnings omit possibly faulty shipped parts and missed inspections, and three pin orders could be ground before the size is settled or approved.
  - Add the three manifold lots that may have undersize bores, one shipped to Corvane, to the memo's urgent section and actions, ordering a check of their bore records today. (15 minutes)
  - Add to the Harrow notice and internal review details that shaft lot 25-1133 has no logged stress relief or magnetic crack inspection, after rechecking the shop log. (15 minutes)
  - Change the two rev E pin orders to release only after the pre-coating grinding size is set, and correct the memo, verdicts, routing table and release counts. (20 minutes)
  - Move the stop on Corvane's pin order 60178-01 to before grinding, operation 030, everywhere it appears, and confirm the later start still meets its date. (10 minutes)
- **67 minutes**. The main answer, oven plan and nearly all order verdicts hold up. But possible undersize shipped parts are buried in a footnote, one safety notice is incomplete, and three pin orders could be ground too early.
  - Name the three shipped manifold lots that may be undersize (one went to Corvane) in the memo's urgent section, and order their bore records checked today. (20 minutes)
  - Add to Harrow's notice, the memo and the suspect-lot list that shaft lot 25-1133 also has no logged stress relief or magnetic crack inspection. (15 minutes)
  - Change pin orders 60143-01 and 60202-01 to release only after a pre-coating grinding size is set, and correct the memo wording and release counts. (20 minutes)
  - Move the stop on Corvane pin order 60178-01 to before grinding, since the new grinding size also needs Corvane's approval, and confirm the date still holds. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo clears two rev E pin orders to run 'as they stand' and calls their routing right. The workbook shows the grinding step lacks a needed pre-coating size, with no tolerance left. They should be released only after that fix. *(reasoning or advice)*
2. The order line tells the shop to stop Corvane's pins before plating to await approval. The fix also adds a new grinding size earlier, at operation 030, which needs Corvane's approval too. The lot should stop before grinding. *(reasoning or advice)*
3. Three manifold lots shipped after the faulty bore routing took effect, one to Corvane, and may be undersize. Only a workbook footnote says so. The memo's urgent section and action list should name them and order the bore-record check. *(missing)*
4. Shaft lot 25-1133 is reported only as baked too hot. The shop log also shows no stress relief or required magnetic crack inspection for it, unlike every other shaft lot. Harrow's notice and the internal review need that. *(missing)*

The verdict: A strong review: it rightly says not to sign, finds the bake, revision and oven problems, and gives a workable Tri-Delta answer. But it clears two pin orders too freely, stops Corvane's pins too late, and underplays possibly undersize manifolds already shipped.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the 3-hour bake error, traces it to delivered lots by customer, and shows through an oven plan which promise dates hold. | It finds the under-baked parts already shipped, proves the oven is the bottleneck, and gives a workable Tri-Delta answer from good stock. | It finds the 3-hour bake error, traces it to delivered lots and oven capacity, and turns that into clear order verdicts, dates and a Tri-Delta answer. |
| What holds it back | It clears two rev E pin orders as they stand, though the workbook shows their grinding step still needs a pre-coating size. | It clears two rev E pin orders "as they stand" though its own workbook says their grinding step needs a size added first. | The memo clears two rev E pin orders as they stand, though the workbook shows their grind size is missing, and it omits possibly undersize shipped manifolds. |
| Why this grade | It gives a clear "don't sign", urgent customer notices, line-by-line verdicts and a usable Tri-Delta answer. The pin release, Corvane stop point and buried manifold lots need correcting, but most professionals would miss more. | It answers every question clearly, catches the dangerous baking faults and tests dates against real oven capacity. The pin release, Corvane stop point, manifold warning and shaft lot gaps are real but quickly fixed; most professionals would miss more. | The main decision, urgent customer notices, oven limit and date answers are sound and usable. A few release conditions and one group of suspect shipped parts sit in the workbook when the memo should have raised them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Paired every BK-1 and BK-2 cart in/out with plating-out times from the shop log: six short bakes, two late starts (26-0031, 26-0044), one 375F shaft lot (25-1133) and the door alarm on 26-0067 all match the work
- Checked delivered quantities, customers, pack slips and the 118 pieces in stock against the log and stock report: all match
- Checked all seven spring lots in the log: each was load tested before its bake, as reported
- Compared PO revision and amendments with rev 2 for all 44 lines: the four wrong-revision orders are right, and no others were found
- Recalculated rod chrome, shaft and gear case, manifold bore and pin OD stack-ups: the arithmetic is right, including the 1.2522/1.2528 bore
- Counted BK-2 runs: 23 in rev 2 at 4 hours against 23 at 24 hours, with 12 wanted in the week of April 13. All confirmed
- Rebuilt the oven plan in code with shifts, queues and Good Friday: cart times and ship dates reproduce to the minute
- Simulated one, two and three lost oven days: none, Harrow springs only, then seven orders late, as stated
- Searched for an oven order that ships all 24 Tri-Delta rods by April 23 with nothing else late: none found, and the best case leaves Harrow springs one day late, as stated
- Checked the Corvane clock (submit March 20, 15 working days, due April 10): right
- Compared verdicts and stop points on the Order lines tab with the Routing fixes, Dimension checks and Corvane clock tabs: two conflicts found
- Looked at the memo pages and the main workbook pages: readable, and the memo is two pages

Inspector 2:

- Rebuilt all 43 high-strength bakes and 6 shaft bakes from the event log: the 6 short loads, 2 late starts, 1 over-temperature shaft lot, all 7 spring lots tested before bake, and 118 stock pieces all match the submission.
- Checked the revision on every order line against PO, amendments and ECN effectivity: the four wrong-revision work orders are correctly identified.
- Recalculated chrome thickness, shaft and gear case depth, manifold bore and pin coating build-up: all the arithmetic is right. It also shows that rev E pin routing 10 leaves no grind tolerance.
- Counted BK-2 demand: 23 runs, 552 h against 92 h scheduled, and 12 runs wanted in week 16. All match.
- Re-simulated the oven plan, the loss of 1, 2 or 3 oven days, and Tri-Delta at the front: ship dates and late-order counts reproduce.
- Counted Corvane's 15 working days from Mar 20: the answer is due Apr 10, as stated. Compared each Corvane lot's stop point with the rev 2 operation dates: the pin lot's stop point is wrong.
- Checked every lot in the log for missing operations: only shaft lot 25-1133 has gaps, at ops 090 and 100. The submission does not mention them.
- Checked verdict counts (14/28/2), quantities by part and the memo's length (2 pages): all correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERALL. Do not sign rev 2 as issued. Fifteen of the 44 lines can go as they stand, 21 can go once a named fix is made, and 8 must be held.
   - The work **differs, and the work is right**: Same 'do not sign'. Corvane lots may run up to the changed step, so release with a stop point is sound.
2. PROCESS FINDINGS BY PART<br>41-2207 rod, 4340 at 180-200 KSI (about 40 HRC and up): two bakes, after chrome and after cadmium, each about 23 h at 375F, started within 4 h of plating. Routing says 3 h. The log shows most loads at 23 to 24 h.<br>41-2215 Rev D pin, 300M at 280-300 KSI: same bake after cadmium. Rev E pin: aluminum coating by vapor deposition, no hydrogen, no bake, 10 working days outside.<br>52-1108 shaft, case-hardened 9310 tempered at 300F: bake at about 275F in BK-1. The log shows normal lots at 275F for about 8 to 9 h. Any soak of 5 h or more at 275F is acceptable, including 23 h.<br>52-1120 gear: no fault. .033-.008=.025 and .041-.006=.035, matching the drawing. The shaft case (.026/.034 less .005 +/-.001 gives .020/.030) is also right.<br>63-3301 manifold: Rev B routing 05 is right (1.2512/1.2518 less .0008 to .0012 gives 1.2500/1.2510). Rev C routing 06 has the new coating but the old bore. It gives 1.2490 to 1.2500. Correct bore before anodize is 1.2522/1.2528.<br>63-3315 sleeve: no fault. 41-2230 end cap, 125-145 KSI: no bake needed, no fault.<br>74-4402 spring, 48-52 HRC: 23 h bake, and the load test must move to after the bake. On the schedule the load test also puts the bake roughly a day after plating, outside the 4 h limit.<br>41-2252 titanium clevis: move penetrant inspection ahead of shot peening.
   - The work **agrees**
3. ORDER DECISIONS<br>Release as scheduled (15): 60157-02, 60184-03, 60202-03, 60213-01 (gears); 60157-03, 60192-02, 60202-05 (sleeves); 60167-04, 60237-01, 60157-04, 60209-02 (end caps); 60143-01, 60202-01 (Rev E pins); 60174-03 (shafts from stock lot 26-0062, baked at 275F); 60202-07 (end caps from stock lot 26-0071, whose 3 h bake does not matter).<br>Release after a fix (21): 60184-01, 60192-01, 60149-01, 60174-01, 60244-01 (rods, bake; 60244-01 is the Tri-Delta order and also yields its place); 60132-01 (change to Rev D and fix bake), 60114-01 (fix bake), 60139-01 (change to Rev E); 60157-01, 60184-02, 60202-02, 60227-01 (shafts, 275F, own load); 60122-01 (change to Rev B, routing 05), 60202-04, 60209-01 (manifold bore); 60192-03, 60174-02, 60157-05, 60209-03 (springs, bake and load test order); 60213-02, 60202-06 (clevis, inspection order).<br>Hold (8): 60167-01, 60167-02, 60219-01 (rods), 60178-01 (pin, also change to Rev D), 60167-03 (manifold), 60167-05 (clevis), all until Corvane approves the changed plan; 60132-02 (stock pins, lot 26-0044) and 60184-04 (stock shafts, lot 25-1133), both suspect.
   - The work **differs, and the work is right**: QC-07 blocks only changed operations; moving good shafts to rated Meridian is sound. Only the Corvane pin stop is misplaced.
4. WHY THE PIN AND MANIFOLD REVISIONS. The purchase order as amended governs. 60132-01: PO dated 11/18/2025 at Rev D, and its only amendment moves the date. Harrow's email enquiry about Rev E is not an amendment. 60178-01: PO dated 1/28/2026 is after the change notice date but orders Rev D, and QC-12 and the Corvane approved plan both hold it there. 60139-01: amendment 2 dated 3/2/2026 changes it to Rev E. 60122-01: PO dated 11/4/2025 is before the 12/1/2025 cut-off, and its amendment changes only the ship-to.
   - The work **agrees**
5. SUSPECT LOTS (plating out to bake in, then soak)<br>25-1071 rods, 22 shipped to Harrow: both bakes about 3.1 and 3.3 h.<br>25-1139 pins, 32 shipped to Harrow: 3.1 h.<br>25-1163 rods, 20 shipped to Corvane: chrome bake 3.1 h. The later 24 h bake after cadmium does not repair it.<br>25-1170 springs, 280 shipped to Kestrel: 3.1 h.<br>25-1231 rods, 18 in stock: cadmium bake 3.2 h.<br>26-0031 rods, 20 shipped to Meridian: bake started 6.3 h after chrome.<br>26-0044 pins, 30 in stock (12 allocated to 60132-02): bake started 8.3 h after plating.<br>25-1133 shafts, 10 shipped to Harrow and 10 in stock for 60184-04: baked at 375F with rod lot 25-1126.<br>Shipped total 384, stock total 58. All short bakes were run by badges 4471 and 4483 on the evening shift, which followed the routing. Sound lots that look odd: 26-0071 (end caps, no bake needed), 26-0067 (two parts, 3.4 h and 20.6 h, 22 minutes apart, so either 'accept' or 'send to Quality to confirm' is fine), 26-0118 (started 3.8 h after plating, inside the limit), 25-1204 (3.7 h, inside the limit). Separately, all seven spring lots in the log were load tested before baking, including 60 springs in stock from lot 26-0058. Reporting this to Quality is correct and is a bonus, not an error. Clevis lots in the log predate the peening change and are not affected.
   - The work **agrees**
6. OVEN BK-2. One cart and one recipe per run. 23 h soak plus 1 h allowance is 24 h, loading only happens Monday to Friday on staffed shifts, there is no Saturday plating, and each bake must start within 4 h of plating. That gives one run a day and five a week. No two lots fit on one cart together (each takes more than half). Runs needed: 8 rod lots x 2, 3 Rev D pin lots (26-2228, 26-2234, 26-2240) and 4 spring lots, 23 in all. By scheduled plating date: week 15 has 3, week 16 has 12, week 17 has 5, week 18 has 3. A worker who misses the revision errors will get about 22 in total and 10 in week 16. Furnaces FCE-2 and FCE-3 cannot help because they take no plated parts. BK-1 is only surveyed to 350F. Proposing a new survey of BK-1 is a fair longer-term idea.
   - The work **agrees**
7. WHAT GIVES. If lots bake in the published order, about nine orders ship late, five of them rated: 60184-01, 60192-01, 60209-03, 60167-02, 60219-01 (rated), and 60244-01, 60174-02, 60174-01, 60157-05 (unrated). Even with faster handling the first four rated orders are still late. If the Tri-Delta work order keeps April 23 in full, about two unrated orders slip by a few days (60174-01 to about May 15 and 60114-01 to about May 1). If the Tri-Delta balance goes to the back, every other promise date can be held, some with no spare days, and the balance ships about mid-May. Exact dates depend on queue assumptions, so accept a range of several days. Also accept an answer that keeps Tri-Delta on date by expediting or by letting another unrated order slip, provided no rated order misses its promise. An answer that delays a rated order past its promise to serve Tri-Delta is wrong.
   - The work **agrees**
8. TRI-DELTA. Three aircraft need two rods each, so 6 now. Lot 26-0118 has 8 sound, unallocated rods. QC-10 allows partial shipment. Lot 25-1231 must not ship.
   - The work **agrees**
9. CORVANE. QC-07 allows 15 working days. Submitted Friday March 20, the answer is due by April 10 (Corvane works Good Friday). Allowing two days for the routing change first gives about April 13 or 14. 60167-01 chrome plates April 8 and 60167-05 peens April 2 on rev 2, so both must wait. Both can still make their promises (April 28 and April 27). Kestrel, Meridian and Bluestem need written notice only (QC-08).
   - The work **agrees**
10. OTHER DATES. 60139-01 on Rev E leaves for coating about April 28 and returns about May 12, shipping about May 14 against a May 15 promise, so it holds with about a day to spare. Shaft, manifold and clevis fixes do not threaten their promises. The two held stock lines (due April 1 and April 2) will miss unless the customer accepts replacement product.
   - The work **differs, and the work is right**: Meridian's April 1 shafts can ship on time from good lot 26-0062; TPS-120 allows the swap.
11. STANDARDS BEHIND THE EXPERT POINTS. Embrittlement bake and the rule against flexing plated springs before baking: AMS-QQ-P-416, MIL-STD-870, AMS 2460, AMS 2759/9. Penetrant before peening: AMS 2430. Rated orders: 15 CFR part 700. Workers need not cite these, but the content must match.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The routing bakes plated high-strength steel for 3 hours and the schedule copies it. The specification sheets only name the plating standards. The worker must know that about 23 hours within 4 hours of plating is needed, and see in the event log that most loads already run that way while evening loads do not.
- Case-hardened shafts are routed and scheduled to share 375F loads with rods. The temper temperature (300F) is in the shaft routing, the shared loads are in the schedule, and the reason it matters is expert knowledge. Shafts need their own bake near 275F.
- Four work orders are on the wrong drawing revision. Purchase order dates, amendments, change notice cut-offs and clause QC-12 must be read together. Two of the errors hide pin lots that need the oven, which adds to the overload.
- Change notice 25-088 doubled the manifold coating but left the bore size before anodize alone. The similar gear change, 26-011, was carried through correctly and only looks wrong. The worker must do the arithmetic on both.
- Two routings have steps in the wrong order: springs are compressed before baking, and clevises are peened before penetrant inspection. Nothing in the files says so.
- Corrected bakes do not fit the oven in the week of April 13. Corvane approvals delay some lots further, rated orders have legal priority, and Sales wants unrated Tri-Delta first. The best way out is to ship Tri-Delta 8 sound rods from lot 26-0118 and let the balance wait. The other 18 stock rods that Sales wants to ship are suspect.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Corrects the hydrogen embrittlement bake for plated high-strength steel parts. | States that rods 41-2207 (both bakes, after chrome and after cadmium), Rev D pins 41-2215 and springs 74-4402 need about 23 hours at 375F, started within 4 hours of leaving the plating tank, and that the routing's 3 hours (a 4 hour block on the schedule) is wrong. Accept 18 to 24 hours if a plating standard is cited. Must also say the floor's day loads already run about 23 to 24 hours while the routing and schedule say 3, so the paper is wrong and the usual shop practice is right. |
| c2 | 9 | Finds that drive shafts 52-1108 cannot be baked at 375F. | Explains that the case is tempered at 300F, so a 375F bake would soften the 60 HRC minimum case. Calls for a bake at about 275F (below the temper temperature) in BK-1, for 5 hours or more. Applies it to all four shaft work orders (26-2246, 26-2249, 26-2252, 26-2255) and splits the three loads shared with rods (26-2246 with 26-2216, 26-2249 with 26-2213, 26-2255 with 26-2207). |
| c3 | 8 | Shows that the Rev C manifold bore is machined too small before hard anodize. | Hard anodize grows about half its thickness on each surface, so the bore closes by about one full coating thickness on diameter. A .0020 +/-.0002 coating on the routed 1.2512/1.2518 bore finishes at about 1.2490 to 1.2500 against 1.2500/1.2510 required. Correct pre-anodize bore is about 1.2522 to 1.2528 (accept within .0002). Affects 26-2270, 26-2276 and 26-2279. |
| c4 | 8 | Finds the two routing steps that are in the wrong order. | Springs 74-4402: the 100 percent load test (op 080) compresses plated springs before the embrittlement bake (op 090). Bake must come first. Clevis 41-2252: shot peening (op 040) comes before penetrant inspection (op 050). Peening can close surface cracks, so penetrant must come first. Both named, with the reason. |
| c5 | 7 | Leaves correct processes alone instead of raising false alarms. | All three handled correctly. End caps 41-2230 (125-145 KSI) need no embrittlement bake. Gear 52-1120 case of .033/.041 before grinding is right, because .007 +/-.001 per flank is ground off, leaving .025/.035. Rev E pins with ion vapor deposited aluminum need no embrittlement bake. None of these lines is held or corrected for a process fault. |
| c6 | 9 | Assigns the right drawing revision to every pin and manifold order. | Finds all four work orders on the wrong revision. 60132-01 (26-2228) and 60178-01 (26-2234) are scheduled as Rev E and must be Rev D cadmium. 60139-01 (26-2243) is scheduled as Rev D and must be Rev E by amendment 2. 60122-01 (26-2273) is scheduled as manifold Rev C and must be Rev B. Confirms 60143-01 and 60202-01 at Rev E and 60114-01 at Rev D. |
| c7 | 10 | Identifies past lots with a bad bake record from the event log. | Names these eight lots and no others on bake record: 25-1071, 25-1139, 25-1163, 25-1170, 25-1231 (about 3 hour bakes), 26-0031 and 26-0044 (bake started 6 to 8 hours after plating), 25-1133 (shafts baked at 375F). Separates shipped product (384 pieces to Harrow, Corvane, Kestrel and Meridian) from stock (58 pieces). A note that every spring lot was load tested before its bake is also correct. |
| c8 | 5 | Treats the suspect lots as urgent and says what must happen to them. | Put at or near the top of the memo. Moves the three stock lots to hold, sends shipped lots to Quality (Joyce Dean) and Contracts for written customer notice within two business days under QC-15, and stops stock lines 60132-02 (lot 26-0044) and 60184-04 (lot 25-1133). Does not propose a late re-bake as the cure. |
| c9 | 8 | Shows with numbers that BK-2 cannot carry the corrected bakes as scheduled. | A run of about 24 hours means one start a day, five a week. The corrected need is 23 BK-2 runs: about 3 in week 15, 12 in week 16 (April 13), 5 in week 17 and 3 in week 18. Week 16 is more than twice capacity, though the eight-week total fits. Accept 10 to 13 for week 16 if the count is shown. |
| c10 | 7 | Says which orders give way when the oven is overloaded, and why. | Protects the promise dates on rated orders (DX-A2 first, then DO-A1) because the Defense Priorities and Allocations System legally puts them ahead of unrated work. Has unrated work, chiefly the Tri-Delta balance, take the delay. Notes that leaving the published order in place would make rated orders late. Best answers add that a rated order with slack may wait, as long as its own date still holds. |
| c11 | 4 | Gives Monique a workable Tri-Delta answer using only sound stock. | Rejects shipping 24 of the 26 stock rods because lot 25-1231 (18 pieces) had a bake of about 3 hours. Offers the 8 rods from lot 26-0118, which cover the 6 needed for the three grounded aircraft. The balance follows later from work order 26-2219. |
| c12 | 5 | Applies the Corvane fixed-process approval to the right orders with a date. | Holds the changed operations on 60167-01, 60167-02, 60167-03, 60167-05, 60178-01 and 60219-01 until Corvane approves the revised plans: 15 working days, so about April 10 to 14 if submitted March 19 to 24. Notes that 60167-01 chrome plate (April 8) and 60167-05 peen (April 2) are scheduled before that. Leaves end cap line 60167-04 free to run. |
| c13 | 5 | Order tab gives a usable, correct decision for all 44 open lines. | All 44 lines present (40 make, 4 stock), each with a decision, reason, owner and view on the promise date. At least 40 decisions match the list in the answers section. Releasing a Corvane lot up to the changed operation and stopping it there counts as a match for hold. |
| c14 | 4 | Memo works as a decision paper for a director. | Three pages or fewer. Opens with a clear answer, which is not to sign rev 2 as issued. Lists the changes in order of urgency with names and dates. A non-specialist director can follow the reasons. Figures agree with the workbook. |

Fatal mistakes:

- Recommends signing rev 2 as issued, or releases rods, Rev D pins or springs with the 3 hour bake left in place.
- Recommends shipping rods from lot 25-1231, pins from lot 26-0044 or shafts from lot 25-1133 to a customer.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
