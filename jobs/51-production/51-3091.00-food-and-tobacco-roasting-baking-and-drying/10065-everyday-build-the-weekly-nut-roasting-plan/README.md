# Build the weekly nut roasting plan

[All jobs](../../../README.md) › [Production](../../README.md) › [Food and Tobacco Roasting, Baking, and Drying Machine Operators and Tenders](../README.md) › everyday assignment for O\*NET task 10065

> **O\*NET task:** Read work orders to determine quantities and types of products to be baked, dried, or roasted.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 14 work orders for roasted nuts and seeds into a week's run plan for two roasters, plus a daily pull sheet of raw ingredients. |
|:---|:---|
| Employer (invented) | Kelleher Food Markets, Own Brands Manufacturing, Philadelphia, PA |
| To hand over | Excel workbook with run plan and raw pull sheet |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 10 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket:** RST-20931  
> **Opened:** Fri 11/13/2026, 8:40 AM  
> **From:** Gloria Peterson, Production Planning, Erie Avenue  
> **Assigned to:** Logan Jensen, Roast Room  
> **Cc:** Wayne Morris (Warehouse), Bonnie Castro (Third-Shift Sanitation)  
> **Subject:** Roast plan for week 47 (Mon 11/16 to Fri 11/20)  
> **Needed by:** Today, 3:00 PM
>
> Good morning Logan,
>
> The work orders for next week are released, all 14 of them, and it's a full one with Thanksgiving coming. Could you please turn them into the roast plan for R3 and R4?
>
> I'd like one Excel workbook with two things in it:
>
> 1. **The run plan**, by day and by roaster, in running order. For each run, show the work orders it covers, the product, profile and set point, number of batches, charge weight, start and finish times, and roasted pounds expected. Please put the changeovers and the wet clean nights on it too, since Bonnie staffs from it.
> 2. **The raw pull sheet**, by day, with item, lot, number of containers and pounds. Wayne stages Monday's raw this afternoon, so he'll be watching for it.
>
> Edward will have the plan posted at R3 and Malia at R4, so please set it up to print cleanly and read easily from a few feet away.
>
> One thing to work around: the burner service tech is here for R3 on Wednesday at noon and will have it for the rest of the shift. R3 needs to be empty by 12:00 that day. R4 isn't affected.
>
> Attached:
>
> - WO_Release_Wk47.pdf
> - RR-02_Roast_Profile_Card.pdf
> - RR-06_Roast_Room_Planning_Rules.docx
> - INV0220_Raw_On_Hand_1113.xlsx
>
> Thank you so much, Logan. I know this is a lot of nuts for one week, and I really appreciate the care you put into these.
>
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [INV0220\_Raw\_On\_Hand\_1113.xlsx](inputs/INV0220_Raw_On_Hand_1113.xlsx) · Excel workbook, 7 KB
- [RR-02\_Roast\_Profile\_Card.pdf](inputs/RR-02_Roast_Profile_Card.pdf) · PDF, 4 KB
- [RR-06\_Roast\_Room\_Planning\_Rules.docx](inputs/RR-06_Roast_Room_Planning_Rules.docx) · Word document, 38 KB
- [WO\_Release\_Wk47.pdf](inputs/WO_Release_Wk47.pdf) · PDF, 31 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Roast\_Plan\_Wk47\_RST-20931.xlsx](output/Roast_Plan_Wk47_RST-20931.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Good morning Gloria,
>
> The week 47 roast plan is ready. All 14 work orders fit in first shift, each roasted inside its 1-to-4-day window before packing. The one thing that could upset it is the new cashew lot, covered below.
>
> **For Wayne, this afternoon:** Monday's raw is at the top of the Raw Pull tab. Almond lot AL26-1005 is on QA hold, so please leave it where it is.
>
> **For Bonnie:**
>
> | Night | R3 | R4 |
> |---|---|---|
> | Tue 11/17 | None | Wet clean, oil dump and refill |
> | Wed 11/18 | Dry clean, after the burner service | None |
> | Thu 11/19 | Wet clean | Dry clean |
> | Weekend crew | Wet clean | Wet clean, oil dump and refill |
>
> **Burner service:** R3's last batch is out at 11:13 Wednesday.
>
> **What could move the plan**
> - **Cashews:** Lot CS26-1110 is still waiting on lab results, due Tuesday by noon. We need 74 cartons of it staged that afternoon.
>   - Without it, R4 can run only 15 of Wednesday's 34 cashew batches. If it clears a day late, Friday runs about 3 hours past the end of the shift.
>   - Could you check with QA on Monday that it is on track?
> - **R3 on Thursday:** Dry peanuts run 06:45 to 13:28 for two Friday packs, 4471203 and 4471204. If the burner work runs over, those two are at risk.
> - **Trail mix (4471204):** Its sunflower is roasted Monday, so Friday is the last day it can be packed. Line 3 needs to leave 442 lb of that sunflower for it on Tuesday.
>
> **Choices I made**
> - The 380 lb tote of sunflower roasted today goes to 4471189. Tuesday is its last good day, and using it saves a batch.
> - Two work orders, 4471189 and 4471204, still print the retired RP- profile numbers. I matched them to the current card; RP-11 is sunflower.
> - Cashews are two runs, Wednesday for the Friday packs and Thursday for the Monday packs. Wednesday is too early for a Monday pack.
>
> **Printing:** R3 and R4 each have their own tab, two letter-size landscape pages in large type. I also added a one-page changeover and cleaning tab for Bonnie, and a Quantities tab with the math, which is not for posting.
>
> The workbook is `output/Roast_Plan_Wk47_RST-20931.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 14 orders are covered, and the quantities, times, cleaning nights and raw lots agree with the plant's rules. The roaster is empty before Wednesday's service, held stock is flagged, and the pages print clearly for posting.
- **Nothing** (counts). All 14 orders are covered, and quantities, times, cleaning nights and raw lots follow the plant's rules. Roaster 3 is empty before Wednesday noon, the unreleased cashew lot is clearly flagged, and the sheets print readably.
- **Nothing**. All 14 orders are covered in the right quantities, order and times. The burner visit, cleaning nights, held almonds and pending cashews are handled correctly. The sheets print clearly and can be posted today.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The plan covers all 14 orders with correct quantities, times, cleaning nights and raw pulls, and clears Roaster 3 before the Wednesday burner service. It keeps held almonds out, flags the cashews awaiting release, and prints in large, clear type. No mistakes found.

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
| What it does best | Every batch, charge, time, clean and raw lot follows the plant's rules, including the burner service, the held almond lot and the spare roasted sunflower. | Every run, clean and raw lot fits the plant's rules, including the Wednesday burner service, allergen order, held lot and roast-to-pack limits. | Every run fits the shift, roast-to-pack, cleaning and burner-service limits, with correct batch, charge and lot figures throughout. |
| What holds it back | The R4 run plan does not warn that Wednesday's cashews depend on a lot QA has not released, and no fallback is offered. | It gives no fallback if the pending cashew lot is not released Tuesday, though Wednesday and Thursday's R4 runs depend on it. | It gives no fallback if QA does not release the pending cashew lot that Wednesday's and Thursday's runs depend on. |
| Why this grade | The schedule works, the pounds and lots check out, and the traps in the files were caught. Large, clean pages suit posting at the roasters, and the cleaning crew and warehouse each get a usable sheet. | The schedule, batch weights and pull quantities check out against the source files, and the easily missed traps are handled. The sheets are large, clear and ready to post, with a separate cleaning page for sanitation. | The schedule works as written, avoids the traps in the files (held almonds, retired profile numbers, leftover sunflower, peanut-free mix), and prints large and clear. Operators, warehouse and sanitation could each use it straight away. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, batch times, cleaning nights, lot choices and the Wednesday service gap all follow the plant's rules, and the sheets print clearly. The overstated overtime figure concerns only a what-if in the message and changes no one's action.
- **Nothing** (counts). Quantities, batches, timings, cleaning nights and stock lots all agree with the orders and plant rules. The posted sheets print clearly. The one slip, a rough overrun figure for a "what if" case, changes nobody's action.
- **Nothing**. Quantities, batches, times, cleaning nights and raw lots follow the plant's rules, and the sheets print clearly. The one slip overstates a what-if overrun by about half an hour and changes nobody's actions.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says that if the cashew lot clears a day late, Friday runs about 3 hours past the end of the shift. Roasting would finish at 16:55, about 2 hours 25 minutes past the 14:30 shift end. *(fact or figure)*

The verdict: The roast plan and raw pull sheet are correct and ready to post: quantities, times, cleaning nights and lots all check out. The only slip is in the message, which overstates a possible Friday overrun by about half an hour.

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
| What it does best | It fits all 14 work orders into shift hours while respecting cleaning, freshness, lot-hold and burner-service limits, with correct batch and raw quantities. | It fits all 14 orders into a workable sequence that respects every roasting, cleaning, freshness and burner-service limit, with correct pull quantities by lot. | Every run, changeover and raw lot fits the plant's rules, including the burner service, the held almonds and the cashews awaiting lab release. |
| What holds it back | The message overstates how late Friday would run if the cashew lot clears a day late: about 2 hours 25 minutes, not 3. | The message overstates Friday's overrun if cashews clear late, and the posted roaster sheets do not show the cashew release risk. | The message overstates how late Friday would run if the cashew lot clears a day late. |
| Why this grade | The schedule works as written, the raw pull is right, and the sheets print large and clear. It catches the held almonds, pending cashews and old profile numbers, which many experienced operators would partly miss. | The schedule and raw quantities hold up against the plant's rules, and it avoids the traps: held almonds, pending cashews, old profile numbers and leftover sunflower. The sheets are easy to post, and the only slip is harmless. | All 14 orders are scheduled correctly, within shift and freshness limits, on clear wall-ready sheets. The warehouse and cleaning crew can act at once, and the main risk is flagged early. The only slip is a rough overtime estimate. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated roasted lb, raw lb, batches and charge for all 14 runs from the 14 work orders, RR-02 and RR-06: all match
- Checked the 380 lb sunflower WIP: 11/13 roast to 11/17 pack is 4 days, so it is usable, and it cuts sunflower from 7 batches to 6: correct
- Rebuilt every start and finish time from cycle minutes and changeovers: all match, with first charge 06:45 and no discharge after 14:00
- Checked the roast-to-pack window for every component, including the split almond run and trail mix sunflower: all within 1 to 4 days
- Checked sequence, dry and wet cleans, the one-wet-clean-a-night limit, and in-shell peanuts last on R3: all comply with RR-06
- Checked minimum and maximum charges: all within limits, including hazelnut at 265 lb against a 237.5 lb minimum
- Checked the burner service: R3 is empty at 11:13 Wednesday, before noon
- Rebuilt the raw pull by day with part-container carryover, oldest lot first, HOLD lot skipped and PENDING lot flagged: all counts, lots, locations and pounds match
- Matched old RP- numbers to the current profiles: RP-03, RP-08 and RP-11 are all correct
- Looked at all 9 page images: nothing clipped or overlapping, and page counts match the message
- Worked through the message's late-cashew scenario: 15 batches on Wednesday is right, but the Friday overrun is overstated

Inspector 2:

- Rebuilt the roasted lb for all 14 work orders (22 component lines) from cases, net lb, component % and pack yield. All match, including the RP-03, RP-08 and RP-11 cross-references.
- Recomputed raw lb, batches, charge rounded up to 5 lb, max and half-max charge limits, and expected roasted lb for all 14 runs. All match RR-02 and RR-06.
- Recomputed every start and finish time from cycle minutes and changeovers. All match. No charge starts before 06:45 and no discharge is after 14:00. R3 is empty at 11:13 Wednesday.
- Checked the roast-to-pack window for every work order, with almond output accumulated by day. All fall within 1 to 4 days. Using the Friday sunflower WIP for Tuesday is valid and saves one batch.
- Checked changeover types and minutes, wet clean nights (one roaster a night), in-shell peanuts last before a wet clean, and no peanut before the Deluxe mix parts. All follow RR-06.
- Recomputed the raw pull by item, lot and day with carryover. Containers, pounds, oldest-first order, the held lot, the pending lot and the day totals are all correct.
- Compared the changeover tab and the message's cleaning table with the two run plans. They agree.
- Viewed all 9 page images. They are legible with no clipping or overlap, and the R3 and R4 plans are two landscape pages each, as claimed.
- Worked the fallback for a one-day-late cashew lot. Friday R4 would finish at about 16:55, which is 2 h 25 min past the end of shift, not about 3 hours.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The workbook plan is correct and usable as posted; the cover message only rounds the 2h25 Friday overrun (to 16:55) to 'about 3 hours,' which changes no staging, staffing or QA action.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. The workbook itself is sound: batches, charges, yields, roast-to-pack windows, sequence, cleans, burner window and raw pulls all tie out against the rules and inventory. Only the message's day-late overrun figure is overstated.
  - Correct the cover message's estimate for a day-late cashew release: Friday would finish at 16:55, about 2 hours 25 minutes past the 14:30 shift end, not about 3 hours. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. R3 (dry) batches and charges: pepitas 8 x 360 lb; sunflower 6 x 445 lb; almonds 22 x 495 lb; pecans 6 x 315 lb; blanched peanuts 13 x 475 lb; hazelnuts 2 x 265 lb; in-shell peanuts 9 x 245 lb. Each is cases x lb/case x component % / pack yield / roast yield, divided by max charge, rounded up to whole batches, with the even charge rounded up to 5 lb.
   - The work **agrees**
2. R4 (oil) batches and charges: smokehouse almonds 15 x 190 lb; Virginia peanuts for WO 4471197 37 x 200 lb; cashews for the 11/20 packs 34 x 200 lb and for the 11/23 mixes 15 x 195 lb (49 x 200 lb if treated as one run); almonds for the mixes 12 x 195 lb; pecans 8 x 150 lb; peanuts for the party mix 21 x 195 lb.
   - The work **agrees**
3. The 380 lb of sunflower WIP roasted 11/13 is used on the 11/17 pack (exactly 4 days). Sunflower need is 2,474 + 442 - 380 = 2,536 lb roasted, or 2,656 lb raw. Without the credit it would be 7 batches, not 6.
   - The work **agrees**
4. Old profile numbers on the sunflower and trail mix work orders map to RP-03 = D-AL1, RP-08 = D-PN1, RP-11 = D-SF1. The trail mix almonds, peanuts and sunflower therefore join the runs for the single-item work orders.
   - The work **agrees**
5. Weeknight wet cleans: R4 on Tuesday night (after Virginia peanuts, before cashews and mix nuts) and R3 on Thursday night (after dry roast peanuts, before Friday hazelnuts). Both roasters are wet cleaned on the weekend. Only one roaster is cleaned per night.
   - The work **agrees**
6. A feasible R3 week: Mon pepitas, sunflower, 3 almond batches, done 13:53; Tue 15 almond batches, done 13:45; Wed 4 almond batches then pecans, done 11:13 and empty before 12:00; Thu blanched peanuts, done 13:28; Fri hazelnuts then in-shell peanuts, done 13:39. At least 2 almond batches must run Monday; small shifts of almonds or swapping the seed order are also valid.
   - The work **agrees**
7. A feasible R4 week: Mon smokehouse almonds then 13 peanut batches, done 13:47; Tue 24 peanut batches, done 12:21; Wed 34 cashew batches, done 13:33; Thu 15 cashew batches then 12 almond batches, done 13:03; Fri pecans then 21 peanut batches, done 13:37. Nuts for the 11/23 mixes can only be roasted Thursday or Friday.
   - The work **agrees**
8. Raw pull for that plan, full containers, oldest released lot first: almonds 322 ctn (73 of AL26-0928, then 249 of AL26-1019, none from held lot AL26-1005); cashews 195 ctn (62 of CS26-1006, then 133 of CS26-1110, pulled no earlier than Tuesday afternoon); pecans 103 ctn; blanched peanuts 9 totes (3 + 6); in-shell 45 bags; hazelnuts 22 ctn; pepitas 53 bags (18 + 35); sunflower 54 bags. Cashews are 196 ctn if every charge is 200 lb.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
