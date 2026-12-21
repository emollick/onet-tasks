# Evaluate conveyor and picking technology options

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › demanding assignment for O\*NET task 19995

> **O\*NET task:** Evaluate the use of inventory tracking technology, Web-based warehousing software, or intelligent conveyor systems to maximize plant or distribution center efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assess two conveyor systems and a web-based picking module for a distribution center, then recommend what to buy, in what order and when. |
|:---|:---|
| Employer (invented) | Kolar & Gannon Church Goods Co., Cleveland, OH |
| To hand over | Word report (six pages at most) and Excel workbook with live formulas |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 46) |
| Left for a person after the AI | **34 minutes**, so 98.7% of a person's time is saved (three judges: 30 minutes, 34 minutes, 45 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Handover: pack-and-pick technology decision**
>
> Tuesday, February 17, 2026
>
> I start on the ERP project tomorrow, so this one is yours. My material is in `inputs/`.
>
> We miss the UPS trailer with a lot of cartons every Lent, and we spend more than we would like on picking. Three things are on the table:
>
> - **Option A**, a zone-routing pick conveyor, from Tinkers Creek
> - **Option S**, an in-line weigh, label and sort system at pack-out, also from Tinkers Creek
> - **Option W**, a mobile cluster-picking module for our web-based WMS, from Tallyroom. We ran a two-week trial in November.
>
> There is \$650,000 in the 2026 capital plan for this. Melissa Burke (VP Operations) takes a recommendation to the Capital Committee on Tuesday, March 3. Yolanda Gilbert, the Controller, will check the numbers.
>
> I need you to evaluate the options and tell Melissa what we should do, in what order and by when. She has to be able to answer these:
>
> 1. What is making us miss the trailer, and what would each option do about it?
> 2. What does each option really cost and save in our building, against the limit in FIN-07?
> 3. Will what you recommend hold up next Lent, and for about five years?
> 4. What has to be settled with a vendor before we sign anything?
>
> Please hand over:
>
> - **A report to Melissa, Word (.docx), six pages at most**, including any charts. She will read the first page closely and may forward it alone.
> - **An Excel workbook (.xlsx)** with the analysis behind it. Yolanda will want to change the growth rate, the labor rates and the prices and see the paybacks move, so keep those as live formulas. You don't need to paste the raw logs into it.
>
> Both go to Melissa by Thursday, February 26.
>
> Some notes on the files. The carton log covers February 2 to 13, one row per carton, with a second row if a label was reprinted. Picker and station numbers are the same across all the files. TCC's layout is sheet 2 of the drawing, and the PDF and DXF are the same drawing. I didn't get as far as any analysis, so there is nothing of mine to build on except the time study.
>
> Igor Bryant  
> Logistics Engineering, Kolar & Gannon Church Goods Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_carton\_event\_log\_2026-02-02\_to\_2026-02-13.csv](inputs/01_carton_event_log_2026-02-02_to_2026-02-13.csv) · CSV table, 2.5 MB
- [02\_daily\_volume\_2024\_to\_2026-02-13.xlsx](inputs/02_daily_volume_2024_to_2026-02-13.xlsx) · Excel workbook, 28 KB
- [03\_pick\_activity\_export\_2025-10-06\_to\_2025-11-14.csv](inputs/03_pick_activity_export_2025-10-06_to_2025-11-14.csv) · CSV table, 172 KB
- [04\_DC\_labor\_standards\_and\_rates.xlsx](inputs/04_DC_labor_standards_and_rates.xlsx) · Excel workbook, 14 KB
- [05\_carton\_master\_rev7.xlsx](inputs/05_carton_master_rev7.xlsx) · Excel workbook, 7 KB
- [06\_TCC-26-0114\_rev1\_conveyor\_proposal.pdf](inputs/06_TCC-26-0114_rev1_conveyor_proposal.pdf) · PDF, 9 KB
- [07\_Tallyroom\_quote\_Q-20871.pdf](inputs/07_Tallyroom_quote_Q-20871.pdf) · PDF, 4 KB
- [08\_PO-101\_packout\_layout.pdf](inputs/08_PO-101_packout_layout.pdf) · PDF, 6 KB
- [09\_PO-101\_packout\_layout.dxf](inputs/09_PO-101_packout_layout.dxf) · CAD drawing (DXF), 55 KB
- [10\_email\_late\_orders\_and\_floor.eml](inputs/10_email_late_orders_and_floor.eml) · email, 2 KB
- [11\_email\_site\_and\_IT\_items.eml](inputs/11_email_site_and_IT_items.eml) · email, 2 KB
- [12\_FIN-07\_capital\_requests.docx](inputs/12_FIN-07_capital_requests.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pack\_and\_pick\_analysis.xlsx](output/Pack_and_pick_analysis.xlsx) · Excel workbook, 77 KB
- [Report\_pack\_and\_pick\_decision.docx](output/Report_pack_and_pick_decision.docx) · Word document, 373 KB

Report\_pack\_and\_pick\_decision.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Report_pack_and_pick_decision.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Report_pack_and_pick_decision.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished the report to Melissa (Word, five pages) and the analysis workbook (Excel). Both are ready to go on February 26.
>
> **Recommendation:** buy a third shipping bench now for \$8,040, decline both conveyors, and re-test cluster picking before buying it. The bench is under the FIN-07 \$10,000 line, so Melissa can approve it herself.
>
> **Cause:** the two manifest benches, not picking. All 1,765 late cartons in your log were packed by 15:25, then waited about three hours or more for a label. Two benches clear about 1,120 cartons a day, and the busiest day so far was 1,482.
>
> | Option | One-time cost | Net saving a year | Payback (limit 36 months) |
> |---|---|---|---|
> | Third bench, plus a new PC for M1 | \$8,040 | \$71,400 | 1.4 months |
> | W, if carts work in all five zones | \$49,300 | \$20,300 | 29 months |
> | S, once the bench is in | \$343,000 | \$52,400 | 79 months |
> | A | \$723,400 | \$132,000 | 66 months |
>
> - **Option S on its own passes, at 33 months.** Most of that saving is the upgrade charges, which the bench ends far more cheaply. The report says this on page 1 in case it comes up.
> - **The 39% growth is nearly all calendar.** Ash Wednesday fell two weeks earlier this year. Measured against Lent, cartons are up 1.0%, and I used the full-year figure of 2.5%.
> - **The Option S drawing can't be built as drawn.** It crosses the Exit 4 aisle and crowds electrical panel LP-2. Diane should confirm the panel clearance.
>
> **Please check before it goes out:**
> - **February 16 volume:** the data stops at February 13, and last year's busiest day was two days before Ash Wednesday. Compare that Monday with 1,482.
> - **Third clerk:** I costed an agency clerk for days over 1,000 cartons, which was 32 days in 2025.
> - **Dates and owners:** I proposed the April trial, the June 2 decision and the names against each action. Nobody has agreed to them yet.
> - **Conveyor carton limits:** Tinkers Creek hasn't stated a minimum carton, so the small-carton tests are mine.
>
> In the workbook, Yolanda can change growth, labor rates and prices on the Inputs sheet and the paybacks follow. The FIN-07 payback stays at 2025 volume, as the policy requires, and the effect of growth is shown separately. The carton-by-carton replay results are fixed values and are labeled that way.
>
> Files are in output/:
> - Report_pack_and_pick_decision.docx
> - Pack_and_pick_analysis.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The cause, the costs and the advice to buy a cheap third bench are sound and well supported. A few dates and conditions Melissa would act on or repeat to the committee are wrong or missing, and quickly fixed.
  - Add a March step with a named owner to the action table: get Tallyroom to extend its price past March 31 and confirm equipment for the April trial. (8 minutes)
  - Extend the 2027 third-clerk cover beyond February 19, tying it to any day forecast above 1,000 cartons, so late cartons do not return the following Monday. (7 minutes)
  - Say on page 1 that Option S's 33 months leaves out guards, permits, floor repair and re-routing, and that about \$32,000 more would fail the limit. (8 minutes)
  - State in the five-year answer that packers must work past 16:00 on the busiest days from 2028, or three benches will not be enough. (7 minutes)
- **34 minutes** (counts). The diagnosis, figures and recommendation are sound and answer all four questions. A few statements in the report, mostly on the page likely to be forwarded, would mislead the committee or cause a missed date, and are quickly corrected.
  - Correct the claims that conveyor costs are complete and Option S alone "would pass"; say unpriced guards, permits and re-routing above about \$32,000 would fail it. (12 minutes)
  - Extend the 2027 third-clerk cover past February 19, until forecast days fall below 1,000 cartons, so the following Monday does not miss the trailer. (8 minutes)
  - Add a March action with a named owner: get Tallyroom's price extended before March 31 and trial equipment agreed before April 13. (6 minutes)
  - State in the five-year answer that packers must also work past 16:00 on the busiest days from 2028, as the workbook already assumes. (8 minutes)
- **45 minutes**. The main advice is sound and well supported: buy the cheap bench, decline the conveyors, retest the carts. But page 1 may travel alone, and it has a staffing gap, a missed quote deadline and an overconfident cost claim.
  - Extend the third clerk's 2027 cover on page 1 beyond February 19, until forecast days fall below 1,000 cartons, because the following Monday would overload two benches. (10 minutes)
  - Add a March step with a named owner to the action table: get Tallyroom's price extended before March 31 and trial carts and scanners secured before April 13. (8 minutes)
  - Correct the claims that conveyor costs are complete and Option S alone would pass: say guards, permits, floor repair and re-routing are unpriced, and about \$32,000 extra breaks the limit. (12 minutes)
  - State in the five-year section that packers must work past 16:00 on the busiest days from 2028, and that 1,770 is a packing limit; correct the fourth-bench year to 2030. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The action plan ends third-clerk cover on February 19, 2027. The next Monday is forecast at about 1,180 to 1,200 cartons, but two benches clear about 1,117, so some would miss the trailer. Cover should follow the report's own over-1,000-carton rule. *(reasoning or advice)*
2. The report says three label benches, later with break cover, will cope through 2031. It never says packers must also work past their 16:00 finish on the busiest days from 2028. That condition appears only in the workbook. *(missing)*
3. The report says costs include what company policy asks for and that Option S alone "would pass" at 33 months. Guards, gates, permits, floor repair and re-routing are left out, and about \$32,000 of extra cost would push it over the limit. *(reasoning or advice)*
4. The cluster-picking quote expires March 31 and the second trial starts April 13. The price extension and trial equipment are listed only as "before the June decision", with no March step or owner in the action table. *(missing)*

Slips that would do no harm:

1. The report says 5% growth would require a fourth label bench in 2029. Its own workbook says 2030; only a tenth packing bench is needed in 2029. The chart also labels the 1,770 packing limit as labeling capacity, which is about 1,872. *(fact or figure)*
2. Option A's \$132,000 saving assumes every carton rides the conveyor, though the workbook shows long candle cartons and heavy crates exceed its limits. The true saving is lower and the payback longer than 66 months, so declining it still stands. *(reasoning or advice)*

The verdict: The report correctly finds that labeling, not picking, causes the missed trailer, and its advice to buy a cheap third bench and decline both conveyors is sound. The follow-through has gaps: clerk cover ends too early, and packing overtime and March vendor deadlines are not flagged.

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
| What it does best | It proves labeling, not picking, causes the missed trailer, and finds an \$8,040 bench that beats every vendor proposal. | Proves labeling, not picking, causes the missed trailer, and recommends an \$8,040 bench in place of conveyors costing hundreds of thousands. | It proves from the carton log that labeling, not picking, causes the misses, and finds an \$8,040 fix none of the vendors offered. |
| What holds it back | The action plan stops third-clerk cover too early in 2027 and gives no March step for extending the expiring cluster-picking quote. | Follow-through has gaps: third-clerk cover ends too early in 2027, and the packer overtime needed from 2028 appears only in the workbook. | Some conditions are missing or mistimed: third-clerk cover ends too early, packer overtime appears only in the workbook, and the quote extension has no March action. |
| Why this grade | It finds the real cause, corrects the vendors' savings claims and gives a cheap, sound answer with a live workbook. The staffing-date and quote-expiry gaps are easily fixed and do not change the decision. | It finds the real bottleneck, corrects inflated vendor savings and gives a cheap, well-supported answer with a usable live workbook. The staffing-date, overtime and cost-disclosure gaps are fixable and leave the decision unchanged. | It finds the real cause, corrects both vendors' savings claims, and gives a cheap fix with a usable first page and live workbook. The errors affect staffing dates and caveats, not the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the carton log: 12,649 cartons after removing 86 reprints, 1,765 late on first label, all from the 12:10 wave, last late pack 15:25. Matches the report.
- Recomputed station cycle from the log (about 55 s including gap) and two-bench capacity of about 1,117 a day. Matches. Lowest volume with a miss since 2024 is 1,123.
- Rebuilt a simple bench replay: two benches miss heavily, three benches miss 0 on all ten days and 0 at 1,557 and 1,636 cartons. Supports the main recommendation.
- Rechecked growth: 39% for first ten February days, +1.0% and +5.7% Lent-aligned, +2.5% full year. All correct.
- Recomputed costs, savings and paybacks for the bench, A, S, A+S and W against the quotes, emails and FIN-07. The arithmetic agrees.
- Recomputed the November trial like for like: 79.2 s against 69.8 s a line, a 12% gain. Correct.
- Rechecked cart-fit share (77% of lines) and conveyable shares (47% at 4 in. rollers, 77% at 2 in.). Correct.
- Changed growth, wage rates, prices and roller spacing in the workbook and recalculated: paybacks move and there are no formula errors.
- Checked the DXF: aisle crossing, 1 ft 10 in. at LP-2, and third-bench fit in the open floor. All as reported.
- Projected 2024, 2025 and 2026 daily volumes onto the 2027 Lent calendar to test the third-clerk dates. The window ends too early.
- Compared the five-year table with roster hours and the workbook simulation. Packing overtime is missing from the report.
- Viewed all five report pages. They are legible and within the six-page limit.

Inspector 2:

- Carton log re-run: 12,649 cartons after removing 86 reprints, 1,765 late. All late cartons came from the 12:10 wave, were packed by 15:25 and waited at least 178 minutes. Matches.
- Bench capacity: 54.8 s per carton over 8.5 h gives 1,117 for two benches and 1,675 for three. No misses on any day at or below 1,120 cartons since 2024. Matches.
- My own simple manifest replay gave 1,614 misses with two benches, 561 with breaks covered and 0 with three benches. This supports the submitted pattern.
- Growth basis: the 39%, +1.0%, +5.7% and +2.5% figures all reproduce from the daily volume file.
- November trial: 79.2 s per line on paper against 69.8 s on carts with the build included, a gain of 11.9%. Matches.
- Cluster picking: 77.1% eligible lines, 2.9 zones per order, 15% multi-carton orders, 7.6% pass mark and 64% threshold all reproduce.
- Costs, discounts, freight, adders, power, air and interface were checked against the quotes and emails. All match.
- Workbook recalculated with growth at 3%, 5% and 20%, new labor rates and 4 in. rollers. Paybacks move and there are no formula errors.
- Conveyor fit (47% on 4 in. rollers, about 24% exceptions on 2 in.) and the vestment box in the curve were recalculated. Both match.
- Drawing file coordinates: the conveyor crosses the 4 ft aisle, there is 1 ft 10 in. in front of LP-2, and the third bench fits the open floor. All confirmed.
- Third-clerk dates tested by projecting the 2024 and 2025 volumes onto the 2027 Lent calendar. The end date is too early.
- Packing capacity tested on the rostered shift without overtime. It is passed in Lent 2028.
- Report page images and workbook page images viewed. Nothing unreadable or overlapping in a way that misleads.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDATION. (1) Now: have Melissa approve a third manifest bench as an operating expense (\$7,150, below the \$10,000 line in FIN-07), staffed by an agency clerk in peak weeks. Until it is in use, have someone relieve the clerks so M1 and M2 do not stop for breaks. (2) March 3: ask the committee to approve Option W (\$49,300), to go live after Easter (April 5, 2026) and before the last week of September. (3) Do not buy Option S now. (4) Do not buy Option A. Most of the \$650,000 is not spent. Two extra benches instead of one is also acceptable.
   - The work **differs, and the work is right**: Only W differs: re-test first. The trial covered two easy zones with top pickers, so waiting is sound.
2. CAUSE. Remove the rows flagged REPRINT: 12,735 rows become 12,649 cartons. Missed means manifest\_end after 17:15 on the ship-by date: 1,765 cartons, 14.0% (12.0% without February 10, when the shipping software was down for 40 minutes). All of them were packed by about 15:30. Last pick is about 14:30-14:50 and last pack about 14:30-15:25 each day. The average manifest time is 51 seconds, so a bench does about 66-71 cartons an hour while running. At 15:00 there are about 240-620 cartons waiting. Replaying the log with first-come-first-served benches gives: two benches 13.9%; two benches with cartons arriving an hour sooner 13.9%; two benches with breaks covered 4.6%; three benches 0%.
   - The work **agrees**
3. GROWTH. First ten working days of February: +39% in cartons. Aligned to Easter, Feb 2-13, 2026 against Feb 17-28, 2025: +1%. From Jan 12, 2026 against the aligned 2025 dates: -1%. Against the aligned 2024 dates: +3% from Jan 12 and +7% for the ten days, over two years. Full year 2025 over 2024: +2.5% in cartons and orders. Use about 3%. In 2025 the misses fell 62 to 38 days before Easter. For 2027 that is about January 25 to February 18.
   - The work **agrees**
4. CAPACITY AHEAD (same replay, cartons scaled up). +3% (Lent 2027): two benches 19%, three benches 0%. +16% (2031 at 3% a year): two benches 45%, three benches under 1%, four benches 0%. +30%: three benches about 3%. At a false 20% a year the volume would be 2.5 times by 2031 and manual benches would look hopeless, which is how the growth error leads to buying Option S. Packing with nine benches peaks at about 205 cartons an hour and three manifest benches at about 197-210, so they are nearly matched. Different replay assumptions shift these by a few points. Accept any sound method that reaches the same conclusion.
   - The work **agrees**
5. CONVEYABLE SHARE (2025 cartons, total 192,758). Vendor's test of maximum size and weight: 96%. As quoted, also removing PM1 mailers, B08, B10 and V36: 47%. With 3 in. rollers (B08 still off): 65%. With 2 in. rollers: 79%. In the February log: 47%, 64% and 77%. The curve check for the 36 x 20 in. box: square root of (52.5 squared + 18 squared) minus 32.5 = 23.0 in., more than the 22 in. between frames. If V36 is left in, the shares rise by 2 points, which is acceptable. Hand work left at peak: 9.5 hours a day as quoted (worst day 11.0), 6.6 with 3 in. rollers, 4.4 with 2 in. rollers. With one exceptions bench as quoted, about 24% of the cartons sent to it would still miss the trailer, or about 13% of all cartons, no better than today.
   - The work **agrees**
6. OPTION S. \$278,900 + freight \$11,156 + electrical \$18,600 + air \$7,900 + interface \$16,500 = \$333,056. Add 118 ft x \$84 = \$9,912 for 2 in. rollers: \$342,968. Against doing nothing: \$78,019 upgrades + one clerk \$54,636 - service \$8,900 = \$123,755 a year, 33 months. Against a third bench: the extra cost is \$335,818 and the extra saving is one clerk \$54,636 + seasonal clerk about \$7,840 + software seat \$1,140 - service \$8,900 = \$54,716 a year, 74 months. Even if both clerks were wrongly counted, it is about 37 months.
   - The work **agrees**
7. THIRD BENCH. \$7,150 one-time, \$1,140 a year for the software seat, about 40 peak days x 8 hours x \$24.50 = \$7,840. It saves about \$78,019 a year in upgrades. Net about \$69,000, payback in weeks. It would still pay back in about 4 months with a full-time third clerk. The open floor next to M2 (14 x 10 ft, with data drops and power) fits an 8 ft bench with 5 ft behind it.
   - The work **agrees**
8. OPTION A. \$588,400 + \$23,536 + \$41,200 + \$16,500 = \$669,636; with 640 ft x \$84 = \$53,760 of 2 in. rollers, \$723,396. The conveyor can remove only the 24.6 seconds per line (of 94.9) spent between zones, and only for cartons that can ride. The most it can save with 2 in. rollers is about 20% of 19,382 direct hours x \$25.40, less \$17,800 service = about \$83,000 a year, about 105 months (about 71 months on paid hours). As quoted, about 190 months. Less again once W has cut the same walking. Any payback well over 36 months is right. The vendor counted all walking, all paid hours and no extras.
   - The work **agrees**
9. OPTION W. Direct picking hours in 2025 at standard: A 5,015, B 4,419, C 4,366, D 3,306, E 2,276; total 19,382. A-C is 13,800 hours. At a net gain of 13.4% hours fall by 11.8%: 1,634 hours x \$25.40 = \$41,500; less \$10,200 = \$31,300; payback 18.9 months. A and B only: about 33 months. On paid hours: about 12 months. Agency hours only at \$24.50: about 32 months. All pass 36. Leaving out cartons too big for the 19 x 13 x 12 in. cart position (B18, B24, C20, V36) cuts the saving by about 13% and still passes.
   - The work **differs, and the work is right**: FIN-07 bars counting part-hours of pickers who stay; the work counts only agency hours, giving 29 months.
10. TIMING from a March 4 order. W: 9 weeks, early May. S: 23 weeks, mid-August. A: 35 weeks, about November 4, inside the freeze (last week of September to first week of December). Starting installation on December 7 would end about February 8, 2027, in the middle of the peak before the March 28 Easter. So A could not start up until after Easter 2027.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Easter moved from April 20, 2025 to April 5, 2026, so the same February dates sit at different points in the season. The email from Otis and the conveyor proposal treat the 39% rise as growth. The volume history plus the church calendar shows about 1-3%. A professional compares by days before Easter and checks full years.
- Everyone on site blames picking. The timestamps in the carton log show that cartons are packed by about 15:30 and then wait about two and a half hours at two manifest benches. A professional measures waits and rates by step before choosing technology.
- The pilot figure of 60% compares three of the best pickers in the two easiest zones with the whole floor. Cart-build time sits under a separate indirect code (IND-12), which is explained only in the email and the activity code sheet. A professional compares each picker and zone with itself and adds the build time back.
- The proposal checks only maximum size and weight and leaves the minimum carton 'to be confirmed'. With 4 in. rollers the three-roller rule excludes the 8 in. and 10 in. cartons, and mailers cannot ride rollers. This needs the specification, the carton master and trade knowledge. It then decides how much hand work is left on the one remaining bench and how many clerks can be saved.
- Option S passes the 36-month limit if compared with doing nothing, because it claims the \$78,019 of upgrade charges. A third manual bench, priced in passing in the IT email and with space and data drops shown on drawing sheet 1, wins the same money for \$7,150. A professional judges S on what it adds beyond the bench.
- Drawing sheet 2 runs the conveyor across the exit aisle and puts a cabinet 1 ft 10 in. from a 480 V panel. Lead times, the freeze dates in Otis's email and the early Easter of March 28, 2027 also rule out Option A before spring 2027. A professional reads the drawing against egress and electrical clearance rules and builds the calendar backward from the season.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Shows the two manifest benches, not picking, cause missed trailers, and that faster picking will not reduce them | Says the shipping (manifest) benches M1/M2 are the constraint, with evidence from the carton log such as: 1,765 of 12,649 cartons missed 17:15 (14.0%); every one of those was already packed by about 15:30; median wait from packed to manifest is about 147 minutes against about 21 minutes from picked to packed; each bench does roughly 65-71 cartons an hour. AND says plainly that Option A or Option W on its own leaves the missed-carton count about where it is (a replay with cartons arriving 30-60 minutes sooner still gives about 14%). |
| c2 | 9 | Rejects the 39% and 20% growth figures because Easter moved, and uses about 3% a year | Explains that Easter was April 20 in 2025 and April 5 in 2026, so the first ten working days of February fall about two weeks later in the season this year. Compares at equal distance from Easter (Feb 2-13, 2026 against Feb 17-28, 2025 gives about +1%) and/or full years (2025 over 2024 is +2.5%). Plans on roughly 1% to 4% a year. |
| c3 | 9 | Corrects the 60% pilot gain for picker, zone and cart-build time | Compares the same three pickers (P04, P07, P11) in the same zones (A and B) before and during the pilot, and adds the cart build and strip minutes booked to code IND-12. Net gain in lines per hour about 13% (accept 10% to 17%; second week only gives about 15%). For reference: raw 60%; same zones only about 37%; same pickers and zones without cart-build time about 25%. |
| c4 | 9 | Finds the true share of cartons that can ride the quoted conveyor, well below the claimed 96% | Applies the standard rule that at least three rollers must be under a carton at all times: 4 in. rollers need cartons 12 in. or longer, so the 8 in. and 10 in. cartons (B08, B10) cannot ride. Also removes padded mailers (PM1) along with the over-length and over-weight items. Result about 47% of cartons as quoted (accept 45-51%), and about 79% of 2025 cartons (77% in the February log) with 2 in. rollers. It is not required, but good work also notes that the 36 x 20 in. vestment box will not pass the 22 in. wide curve. |
| c5 | 7 | Shows what cartons that cannot ride mean for Option S: overloaded single bench and at most one clerk saved | Works out the hand-manifest work left at peak. As quoted, about 9.5 hours a day on average (11 on the worst day) for the one exceptions bench, which has about 8 to 8.5 working hours. So Option S as quoted would still miss the trailer, or must keep two benches. With closer rollers the work falls to about 4.5 hours (2 in.) or 6.6 hours (3 in.) and one bench copes. Concludes that no more than one of the two clerk positions can be counted as saved. |
| c6 | 12 | Puts forward a third manual manifest bench and judges Option S on what it adds beyond that | Recommends adding one (or two) manual manifest benches with a seasonal clerk: \$7,150 plus \$95 a month plus roughly \$6,000-\$12,000 a year of agency labor. Shows by replay or capacity arithmetic that three benches bring misses to about zero. Shows that Option S must be measured against this and not against doing nothing: about 33 months against doing nothing, but about 74 months (accept 55 or more) against the bench. Therefore does not buy Option S now. Full points also need the point that the bench is under \$10,000, so the vice president can approve it without the committee. |
| c7 | 5 | All-in one-time cost of Options A and S is right | Option S: \$333,056 as quoted, \$337,894 with 3 in. rollers, or \$342,968 with 2 in. rollers. Option A: \$669,636 as quoted, or \$723,396 with 2 in. rollers. Both include 4% freight, electrical, the \$16,500 software interface and, for S, \$7,900 for air. Within 2%. A alone is over the \$650,000 plan figure. Counting the interface once if both options are costed together is right. |
| c8 | 6 | Option W saving is limited to suitable zones, net of subscription, and still passes 36 months | Applies the corrected gain only to zones where cartons fit the cart (A-C, or A-B), converts it properly (a 13% gain is about 12% fewer hours), and subtracts the \$10,200 subscription. Gross saving roughly \$28,000-\$60,000 a year; payback on \$49,300 between about 12 and 33 months. Central case: 1,630 hours, \$41,500 gross, \$31,300 net, about 19 months. Says where the hours come out, such as agency hours at peak or an unfilled position. |
| c9 | 6 | Timetable respects both seasons, including the early Easter of March 28, 2027 | States that Easter 2027 is March 28, so the risky weeks come about a week earlier than in 2026 (roughly late January to mid-February 2027) and the fix must be in place before January. Puts Option W live after Easter 2026 and before the last week of September 2026. Shows that Option A (35 weeks from early March) would finish in early November, inside the Advent freeze, so it cannot safely start up until after Easter 2027. |
| c10 | 5 | Spots the two safety conflicts on Tinkers Creek's layout, drawing sheet 2 | Finds both: (1) the conveyor, 30 in. high, crosses the painted exit aisle just in front of EXIT 4, blocking a required exit route; (2) the print-and-apply cabinet stands 1 ft 10 in. from electrical panel LP-2, where the electrical code and OSHA require at least 3 ft (3 ft 6 in. in some conditions) clear. |
| c11 | 6 | Tests the recommended fix for next Lent and about five years out, and names the next limit | Shows numerically that three benches hold in Lent 2027 (about zero misses, against about 19% if nothing is done) and to about 2031 at 3% growth (about 16% more cartons, misses about 1% or less). Says what becomes the limit after that: packing at nine benches (about 200-210 cartons an hour) and the three manifest benches are then nearly matched. Gives a trigger or a next step such as a fourth bench. |
| c12 | 5 | Vendor conditions are specific enough to write into a purchase order | For Option W: at least three real conditions with a number or clear pass/fail, such as a productivity test on ordinary pickers that includes cart-build time, a trial in zone C before all carts are bought, a paper fallback for internet outages, a cap on the 7% yearly increase, or a go-live date outside the freezes. For the conveyor, if ever reopened: acceptance by a timed test with K&G's own carton mix, replacing 'first production use', and a stated roller spacing. |
| c13 | 5 | Workbook recalculates paybacks when growth, labor rates and prices are changed | Change the picker rate, one price and the growth rate in the input cells: the paybacks and the growth or capacity results move correctly. Inputs are in one place, and there are no typed-over results or error cells in the chain. |
| c14 | 4 | Page one alone lets Melissa answer the committee | The first page states what to do about A, S, W and the bench, with cost, payback and date for each, and why the trailer is missed, in plain words. A reader who sees only that page could answer all four of her questions in brief. |

Fatal mistakes:

- Recommends buying Option A (the zone-routing pick conveyor), alone or in a package, for 2026.
- Recommends only faster picking (Option W or A) as the cure for missed trailers, with nothing done at the manifest benches.
- Bases the recommendation on 20% or 39% yearly growth as if it were real.
- Hands over only one of the two files, or a report with no clear recommendation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
