# Find the cause of falling sensor yield

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16505

> **O\*NET task:** Conduct analyses addressing issues such as failure, reliability, or yield improvement.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze pressure sensor wafer test data to find why yield dropped, rank the losses in dollars, and recommend how to run the next lot. |
|:---|:---|
| Employer (invented) | Kearney Pressure Systems, Inc., Fresno, CA |
| To hand over | PowerPoint slides (6 to 8) and supporting Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **45 minutes**, so 95.3% of a person's time is saved (three judges: nothing, nothing, 25 minutes; three more on the confirmed mistake: 45 minutes, 45 minutes, 60 minutes) |
| Judges from other companies say | Kimi K3.1 Pro: 75 minutes; DeepSeek V4.1 Flash: 1 hour 40 minutes; GPT-6.1 Terra: 1 hour 40 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#kpa100-yield** · Friday, December 11, 2026
>
> **Abigail Hunt** 8:47 AM  
> morning! ok so KP-A100 sort yield. we were running about 88% through mid October and the last four lots are all around 81-82. yield review is Tuesday 10am w/ Lorraine, George and ops and I'd love for you to own this one 🙏
>
> **Abigail Hunt** 8:49 AM  
> dropped it all in the folder: die-level sort data for the last 8 lots, lot history, thickness data, equipment log, sort spec
>
> **George Jordan** 8:55 AM  
> my money's on the new Asteria wafers fwiw. timing lines up
>
> **Abigail Hunt** 8:58 AM  
> could be! please check that properly either way, purchasing is about to place the Q1 order with them
>
> **Abigail Hunt** 9:04 AM  
> so what I need:
> - slides for Tuesday (pptx, 6 to 8, we only get 20 min). what dropped, what's causing it, what we do about it. wafer maps please, Lorraine likes to see it
> - the Excel workbook behind it, by wafer, so Rosa can check the numbers and keep adding lots
>
> **Abigail Hunt** 9:05 AM  
> oh and not just the drop. if there's something that's been eating yield all along, I want that in there too, ranked by what it's worth
>
> **Abigail Hunt** 9:09 AM  
> for dollars use \$4.60 per good die. Q1 plan is 5 lots a month, 12 wafers each, figure split evenly between the two KOH tanks and the two bonders
>
> **Abigail Hunt** 9:12 AM  
> last thing sorry!! P26-079 gets to KOH on Wednesday. I need a straight answer on how we run it, both tanks like normal or something else. put that in the slides
>
> **Abigail Hunt** 9:13 AM  
> end of day Monday is perfect. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Equipment\_log\_Aug-Dec\_2026.xlsx](inputs/Equipment_log_Aug-Dec_2026.xlsx) · Excel workbook, 6 KB
- [KPA100\_diaphragm\_thickness\_um.csv](inputs/KPA100_diaphragm_thickness_um.csv) · CSV table, 8 KB
- [KPA100\_lot\_history.xlsx](inputs/KPA100_lot_history.xlsx) · Excel workbook, 13 KB
- [KPA100\_sort\_P26-058\_to\_076.csv](inputs/KPA100_sort_P26-058_to_076.csv) · CSV table, 2.3 MB
- [TS-0412\_RevF\_KPA100\_wafer\_sort\_spec.pdf](inputs/TS-0412_RevF_KPA100_wafer_sort_spec.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KP-A100\_yield\_review\_2026-12-15.pptx](output/KP-A100_yield_review_2026-12-15.pptx) · PowerPoint slides, 434 KB
- [KP-A100\_yield\_workbook.xlsx](output/KP-A100_yield_workbook.xlsx) · Excel workbook, 2.5 MB

KP-A100\_yield\_review\_2026-12-15.pptx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KP-A100_yield_review_2026-12-15.pptx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KP-A100_yield_review_2026-12-15.pptx, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="KP-A100_yield_review_2026-12-15.pptx, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="KP-A100_yield_review_2026-12-15.pptx, page 4" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="KP-A100_yield_review_2026-12-15.pptx, page 5" width="420"></a>

Covering note. The graders had it too.

> Abigail, I've put together 8 slides for Tuesday, with talking points in the notes, and the by-wafer workbook for Rosa.
>
> **What dropped:** Yield went from 87.9% to 81.5%, and all of it is on wafers etched in KOH-2. Those wafers fell 11 points, while KOH-1 wafers moved only one.
>
> **Cause:** KOH-2 now leaves the wafer edge 1.7 µm thinner than the middle, so a ring of edge die fails for high sensitivity. It starts with the first lot after the October 12 pump swap. The new pump is rated 22 L/min and the old one was 14. The tank is certain. The pump is the likely cause, but nobody has tested it yet, and slide 8 has that test.
>
> **P26-079:** Run all 12 wafers in KOH-1, one load Wednesday and one Thursday, and none in KOH-2. Running both tanks as normal would cost about 510 good die, or \$2,400. P26-065 ran this way in October and was the best of the eight lots at 88.8%. If KOH-1 goes down, hold the wafers.
>
> **Asteria:** It isn't their wafers. The first bad lot, P26-068, is Norvane, and Asteria runs 87.6% in KOH-1 against 88.3% for Norvane. I see no yield reason to hold the Q1 order, though that rests on only two Asteria substrate lots.
>
> **Ranked by Q1 value:**
>
> | Loss | Q1 value | Fix |
> |---|---|---|
> | KOH-2 edge ring | \$35,500 | Bring the flow back to 14 L/min, then check edge thickness before release |
> | AB-2 bond spot, in every lot you sent | \$9,000 | New cathode plate, \$3,850, 5-week lead |
>
> Scattered fails add up to more, about \$59,000, but no tool or pattern stands behind them, so I left them unranked.
>
> **Before Tuesday:**
> - **KOH-1 capacity:** Can it take two KP-A100 loads this week, and 10 a month in Q1 if KOH-2 stays out? I can't see what other products need it.
> - **Other products:** Did anything else go through KOH-2 since October 12? It could have the same thin edges, and the current thickness release passed all 24 bad wafers.
> - **Owners on slide 8:** I proposed D. Brown, M. Arnold, S. Wright and ops, and none of them have agreed yet.
> - **AB-2 plate:** Someone should check that the pits line up with the bad spot. The log doesn't say where they are.
>
> For Rosa, the steps for adding a lot are on the workbook's first sheet. I tested them with a dummy lot and the totals updated correctly.
>
> Files are in output/:
> - KP-A100_yield_review_2026-12-15.pptx
> - KP-A100_yield_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The cause of the drop, the plan for the next lot and the supplier answer are sound and well evidenced. But one slide denies a long-running loss bigger than its second-ranked item, and long-running losses were specifically requested.
  - Correct slide 6, which says scattered failures have no pattern: they rise toward the wafer edge on every tool, worth about \$12,400 a quarter, cause unknown. (15 minutes)
- **15 minutes** (counts). The cause of the drop, the plan for the next lot and the supplier answer are sound. But the requested ranking of long-running losses leaves out one bigger than its second item, which the workbook itself reports.
  - On slide 6, replace the claim that scattered failures have no pattern: they rise toward the wafer edge, worth about \$12,400 a quarter, cause unknown. (15 minutes)
- **15 minutes**. The cause of the drop, the supplier answer and Wednesday's plan are sound and well supported. But the requested ranking of long-running losses denies a pattern that its own workbook values above the second-ranked item.
  - Correct slide 6, which says scattered failures have no pattern: show that they rise toward the wafer edge, worth about \$12,400 a quarter, cause unknown, and place that in the ranking. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Slide 6 says the scattered failures have no pattern. They roughly double from wafer center to edge on every tool. The workbook values this at about \$12,400 a quarter, more than the second-ranked loss, but the slide leaves it out. *(reasoning or advice)*

Slips that would do no harm:

1. A workbook note says failure types 2 to 6 show no significant difference between lots. That holds only when they are added together. Taken singly, leakage and offset failures clearly differ by lot, and leakage also differs by wafer shipment. *(fact or figure)*
2. Slide 5 says Asteria wafers yield 0.7 points lower with the etch tank held equal. The calculation mixes both tanks' earlier wafers. Holding the tank equal gives about 1.0 point lower, still not a proven difference. *(fact or figure)*
3. Slide 5 says the Asteria finding rests on "two Asteria lots". Elsewhere "lot" means a production lot, and three of those used Asteria wafers. It should say two wafer shipments, or substrate lots. *(wording)*

The verdict: The work correctly traces the yield drop to one etch tank, clears the new wafer supplier and gives a sound plan for the next lot. Its main fault is a slide denying any pattern in scattered failures, hiding an edge loss worth about \$12,400 a quarter.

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
| What it does best | It traces the whole drop to one etch tank, clears the suspected supplier with a fair comparison, and gives a clear run plan for P26-079. | It proves the yield drop comes from one etch tank, clears the new wafer vendor, and gives a clear run plan for the next lot. | It pins the whole drop on one etch tank using same-lot wafer maps and thickness data, then gives a clear run plan for P26-079. |
| What holds it back | Slide 6 says scattered failures have no pattern, though they rise toward the wafer edge, worth about \$12,400 a quarter by its own workbook. | Slide 6 says scattered failures have no pattern, hiding a center-to-edge rise its own workbook values at about \$12,400 a quarter. | Slide 6 says scattered failures have no pattern, though they rise toward the wafer edge, worth about \$12,400 a quarter by its own workbook. |
| Why this grade | The cause, dollar ranking, supplier answer and next-lot instruction are sound and ready to present, with a live workbook behind them. One long-running edge loss is left off the slides, but no decision changes because of it. | Every main question gets a correct, evidenced answer: cause, vendor, dollars and Wednesday's lot. The workbook is live and extendable. The omitted edge pattern is a real gap in the ranking but changes no decision due Tuesday. | It finds the true cause, clears the suspected supplier, prices the losses and says exactly how to run the next lot. The workbook is live and checkable. One secondary loss is missing from the slides, but no decision changes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The cause, the supplier answer, the dollar figures and the plan for Wednesday's lot are sound. The slide understates a mild edge pattern in scattered failures, but the talking points and workbook mention it, and no decision changes.
- **Nothing** (the middle answer). The cause, supplier answer, next-lot plan and main dollar figures hold up against the data. The slide understates a mild edge pattern in scattered failures, but the speaker notes mention it, and no decision changes.
- **25 minutes**. The cause of the drop, the supplier answer and the plan for Wednesday's lot are sound and match the data. But the requested ranking of long-running losses omits one bigger than its second item and wrongly says no pattern exists.
  - On the ranking slide and in the message, replace "no pattern" with the steady rise in failures toward the wafer edge, ranked second at about \$12,400 a quarter, cause unknown. (25 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Recheck the rise in failures toward the wafer edge, rank it second at about \$12,400, cause unknown, and correct the remainder, slides, notes, workbook ranking and message.
- **45 minutes** (counts). Recheck the edge-loss figure by lot, rank it second at about \$12,400, cause unknown, and correct the remaining scattered total and wording in slides, notes, workbook and message.
- **60 minutes**. Recheck the rise toward the wafer edge lot by lot, then rank its \$12,400 loss second, cause unknown, in the workbook, slides, speaker notes and message, with a follow-up action.

### Confirmed mistakes

Mistakes that matter:

1. The ranking slide and message say the scattered failures have no pattern and leave them unranked. They rise steadily toward the wafer edge in every lot, worth about \$12,400 a quarter, more than the second-ranked \$9,000 loss. That figure appears only in a workbook note. *(reasoning or advice)*

Slips that would do no harm:

1. A workbook note says the five scattered failure types show no significant difference between lots. That holds only when they are added together. Taken separately, electrical leakage and offset failures differ clearly from lot to lot. *(fact or figure)*

The verdict: The work correctly traces the yield drop to one etch tank, clears the new wafer supplier and gives a sound plan for the next lot. Its ranking of long-standing losses wrongly calls the scattered failures patternless, leaving out an edge loss worth about \$12,400 a quarter.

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
| What it does best | It separates tank, bonder and wafer vendor cleanly, pins the drop on KOH-2, and gives a direct, costed instruction for running P26-079. | It pins the whole drop on one etch tank, clears the new wafer supplier with a like-for-like comparison, and gives a clear run plan. | It traces the whole yield drop to one etch tank, clears the suspected wafer supplier with fair comparisons, and says exactly how to run the next lot. |
| What holds it back | The ranking slide says scattered failures have no pattern, though they rise toward the wafer edge and are worth about \$12,400 a quarter. | The ranking slide says scattered failures have no pattern, though they rise toward the wafer edge, worth about \$12,400 a quarter. | The ranking slide says scattered failures have no pattern, though they rise toward the wafer edge and are worth about \$12,400 a quarter. |
| Why this grade | Every decision Abigail needs is answered correctly, with clear wafer maps, honest limits and a live workbook. The understated edge pattern weakens the ranking, but it is disclosed in the notes and changes no urgent action. | The main yield figures match the source data, and every question gets a direct, usable answer backed by a live workbook. The understated edge pattern weakens the ranking but changes none of Tuesday's decisions. | The cause, supplier answer, next-lot plan and dollar figures are well supported and ready to use, with a live workbook. One long-running loss is wrongly called patternless on the slides, but the main decisions still stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt sort yield from the raw die data using the highest pass only. Lot, tank, bonder and vendor averages all match (87.9% to 81.5%; KOH-2 86.9% to 75.6%; KOH-1 88.5% to 87.5%).
- Recalculated the KOH-2 ring: 85.7 extra bin 7 die per wafer, \$35,480 in Q1, and 6.47 of the 6.48-point drop. Matches.
- Recalculated the AB-2 spot: 21.8 extra bin 8 die per wafer, \$9,031 in Q1. It is on all 43 AB-2 wafers at about +27/-21 mm and on no AB-1 wafer. Matches.
- Recalculated thickness from the nine sites. Edge is 1.68 um thin on 24 of 24 post-swap KOH-2 wafers and 0.03 to 0.32 um on the other 70. All 94 pass the current mean limit. Matches.
- Re-ran the Asteria comparison with KOH condition and bonder held equal: -0.66 points, range about -2.2 to +0.9. Matches.
- Checked the P26-079 figures, plate payback, January 19 fit date, bath ages and log dates against the inputs. All correct.
- Checked the fallback in the slide 8 notes (40 s shorter etch): 85% of tested die in limits now, about 98% after. Matches.
- Compared the workbook SortData sheet with the source CSV: 63,544 rows, identical.
- Added a dummy 12-wafer lot following the Start here steps and recalculated. Lots, Summary and chart feed updated and all 7 checks read OK.
- Viewed all 8 slide images. Wafer maps are the right way up, text is readable and nothing overlaps.
- Tested scattered fails by radius: there is a clear rise toward the edge in every lot and on both bonders, which the slide does not say.

Inspector 2:

- Recomputed all wafer yields and bin counts from the raw sort CSV, using the highest pass: 93 wafers, 87.9% before and 81.5% after, every lot and tank average matches
- Ring loss: bin 7 is 89.25 against 3.55 die per wafer, 85.7 x 90 x \$4.60 = \$35,480, matches
- AB-2 spot: bin 8 is 31.8 against 10.0 die per wafer, centroid (+27, -21) mm, present on all 43 AB-2 wafers and no AB-1 wafer, \$9,031, matches
- Thickness: edge minus inner is 0.03 to 0.32 um on 70 normal wafers and 1.38 to 1.86 um on 24 ring wafers, and all pass the current release limit, matches
- Asteria: 88.3% against 87.6% in KOH-1, regression -0.66 points with robust 95% range -2.2 to +0.9, P26-068 is Norvane SL-2219, all correct
- P26-079 comparison, bath ages, plate payback, January 19 fit date and \$11,800 a month all recalculated correctly
- Speaker-note claims (40 second shorter etch gives about 98% in limits, 0.3% fast edge, W04 is over half of the KOH-1 point) all reproduce
- Added a dummy 12-wafer lot P26-079 to the workbook and recalculated: all 7 checks read OK, and the lot, summary and chart feed updated
- Viewed all 8 slides: wafer maps match the data and orientation, with no unreadable or overlapping parts
- Re-ran the Kruskal-Wallis tests on bins 2 to 6: p = 0.16 holds only for the five bins summed, not for leakage or offset by lot

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Kimi K3.1 Pro (Moonshot AI): 75 minutes**. The main tool decisions stand, but the chronic-loss ranking and vendor/group comparisons contain material errors. Correcting the linked slides, workbook notes and speaker notes is necessary before the review.
  - Show the recurring center-to-edge loss as rank 2 (about \$12,400 per quarter) on slide 6 and Losses Q1, demote AB-2, remove “no pattern” claims and assign investigation. (25 minutes)
  - Rerun the bins 2–6 comparisons individually and rewrite the Losses Q1 note to report the leakage and offset lot effects and leakage substrate-shipment effect, not aggregate-only nonsignificance. (20 minutes)
  - Refit the vendor comparison by actual KOH condition and update slide 5 and Asteria check: Asteria about 1.0 point lower, 95% range about 2.6 lower to 0.5 higher. (25 minutes)
  - Change slide 5 and its speaker notes from “two Asteria lots” to two wafer shipments/substrate lots, spanning three production lots. (5 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 1 hour 40 minutes**. Not yet: the loss ranking omits a real edge-of-wafer pattern worth about \$12,400 a quarter, a statistical note overstates its test, and the Asteria gap is 1.0 point, not 0.7. Targeted fixes; the rest is sound.
  - Rework slide 6, its notes and the Losses Q1 sheet: rank the centre-to-edge failure trend second at about \$12,400 a quarter, correct 'no pattern', and adjust the title and ranks. (45 minutes)
  - Correct the Losses Q1 note: the combined failure-type 2-6 test hides real lot-to-lot differences in leakage and offset; leakage also varies by wafer shipment. (20 minutes)
  - Recompute the Asteria comparison holding the etch tank equal; on slide 5 and the Asteria sheet change 0.7 points to about 1.0 point lower and update the range. (30 minutes)
  - On slide 5 and its speaker notes, call the two Asteria groups wafer shipments or substrate lots, not lots, because three production lots used Asteria wafers. (5 minutes)
- **GPT-6.1 Terra (OpenAI): 1 hour 40 minutes**. The main tank diagnosis and run recommendation are well supported, but the review misses a material ongoing loss and contains misleading analysis used for purchasing and engineering decisions.
  - Add the center-to-edge failure trend and its approximately \$12,400 quarterly opportunity to the loss ranking, distinguishing potential recovery from proven savings. (30 minutes)
  - Correct the workbook’s failure-bin analysis to show the separate lot differences in leakage and offset, and the shipment difference in leakage. (30 minutes)
  - Recalculate the tank-controlled Asteria comparison and its uncertainty in the slides and workbook, and clarify that the two lots are substrate shipments. (35 minutes)
  - Correct the claim that the December 7 bath change failed; the supplied wafer data predate it, so its effect is unverified. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Size of the drop: sort yield (bin 1 / 676 gross, last pass only) averages 87.9% for the first four lots (46 wafers; 88.1, 87.2, 87.6, 88.8%) and 81.5% for the last four (47 wafers; 82.1, 81.6, 81.2, 80.9%), down about 6.5 points. P26-060 W09 must use pass 2 (591 good, 87.4%), not pass 1 (518).
   - The work **agrees**
2. Failing bin: bin 7 (sensitivity high) rises from 0.5% to 7.1% of gross die and accounts for essentially all of the drop; every other bin is flat within about 0.2 points. About 98% of the bin 7 die on the affected wafers lie at 36 mm radius or more, a full edge ring.
   - The work **agrees**
3. Cause: KOH-2 after it was released on 10/12/2026 with a substitute recirculation pump (22 vs 14 L/min). Wafers etched since: KOH-2 75.6% (24 wafers, bin 7 13.2%) vs KOH-1 87.5% (23 wafers, bin 7 0.6%). Before the pump change KOH-2 was normal at 86.9%. The higher flow is the likely mechanism, still to be proven with an etch test (for example, flow throttled back to 14 L/min and edge sites measured).
   - The work **agrees**
4. Thickness confirms it: center minus edge is about 1.8 um on KOH-2 wafers after the change (edge mean 20.2 um, range of wafers 1.4 to 2.0) vs about 0.2 um on all others. Sensitivity goes as 1/t^2, so 150 x (22/t)^2 exceeds 175 below about 20.4 um. The wafers still passed release because the limit is on the nine-site mean (20.9 to 21.4 um, limit 20.5 to 23.5) and the tank release check is center only; an edge or center-to-edge limit is needed.
   - The work **agrees**
5. Not the Asteria wafers: on KOH-1, Asteria lots SL-2231 and SL-2240 yield about 87.6% (88.8 and 85.5%) vs 88.3% for Norvane. P26-068 was Norvane substrate and already showed the loss on KOH-2 (76.9% vs 87.3% on KOH-1). TTV is also the same, 0.5 to 0.6 um. No yield reason to hold the Q1 order.
   - The work **agrees**
6. Chronic loss: bonder AB-2, bin 8 (no response) 4.7% vs 1.5% on AB-1, the same before and after October. The excess is a cluster at lower right, centered near x = +27 mm, y = -21 mm, consistent with the cathode plate pitting in the log. About 22 die per AB-2 wafer, or 3.1 to 3.3 yield points.
   - The work **agrees**
7. Value at 60 wafers a month, 30 per tank and bonder, \$4.60 per die: KOH-2 about 80 to 85 die per wafer, 2,400 to 2,550 die, \$11,100 to \$11,700 a month; AB-2 about 22 die per wafer, 620 to 655 die, about \$2,900 to \$3,000 a month. The \$3,850 AB-2 plate pays back in about 1.3 months after its 5-week lead time.
   - The work **agrees**
8. P26-079: do not use KOH-2. Run all 12 wafers in KOH-1 as two 6-wafer loads, as was done for P26-065 (88.8%). Keep KOH-2 off product until an edge-measured etch check passes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
