# Design a high-FFA grease esterification unit

[All jobs](../../../README.md) › [Management](../../README.md) › [Biofuels/Biodiesel Technology and Product Development Managers](../README.md) › everyday assignment for O\*NET task 15575

> **O\*NET task:** Design chemical conversion processes, such as etherification, esterification, interesterification, transesterification, distillation, hydrogenation, oxidation or reduction of fats and oils, and vegetable oil refining.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Produce the process flow diagram and the live heat and material balance workbook for a two-stage acid esterification unit that prepares high-acid grease for biodiesel production. |
|:---|:---|
| Employer (invented) | Soto Street By-Products Company (renderer and used cooking oil recycler with a biodiesel plant), Los Angeles, CA |
| To hand over | Process flow diagram (one 11x17 PDF sheet) and Excel workbook with stream balance, charges, equipment list and batch cycle |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Tanaka <ktanaka@sotostreetbyproducts.com>  
> **To:** Kyle Huang <khuang@sotostreetbyproducts.com>  
> **Cc:** Glenda Le, Folake Gordon  
> **Date:** Tuesday, April 14, 2026, 7:52 AM  
> **Subject:** Area 110 (the high-FFA grease unit), PFD and balance please
>
> Morning Kyle,
>
> OK so the esterification unit is real. Sean has grease piling up and the owners said yes to pricing it. What I need from you is the process design so Glenda can get numbers on it and Linda can book the HAZOP (she's holding April 28).
>
> Two things:
>
> 1. The PFD, one 11x17 sheet, PDF. Number it PFD-2-110 Rev A and make it look like its sibling, Glenda's 2-301 is attached. Numbered streams, tags, operating conditions, tie-ins to the existing plant.
>
> 2. An Excel workbook behind it. Heat and material balance by stream, per batch and per day, matching the stream numbers on the drawing. The charge quantities for each stage. Equipment list showing what we reuse from Glenda's idle list, what we have to buy and roughly what size. And the batch cycle laid out by the hour, because Folake keeps asking me if two a day really fits and I keep saying "I think so". Keep the formulas live, I will absolutely change the batch size on you at some point.
>
> Also, please check that the methanol column can swallow what we send it. I'd hate to find that out in October. A line or two in the workbook is plenty.
>
> The basis is Rev B, with the stage 2 methanol going back around to stage 1. If you still have Rev A, bin it. Bruce's bench workbook has the runs and the layer splits (7C is the one). Folake's step times are in her email.
>
> No write-up needed, the drawing and the workbook are it. Friday would be lovely. I'm in Fresno Thursday but I'll have my phone.
>
> Thanks!  
> Kathryn
>
> Attached: design basis Rev B, Bruce's bench runs, Glenda's idle equipment and tie-ins, PFD-2-301, Folake's email

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HFFA\_Bench\_Runs\_BYoshida.xlsx](inputs/HFFA_Bench_Runs_BYoshida.xlsx) · Excel workbook, 10 KB
- [PDB-26-04\_RevB\_HFFA\_Esterification\_Design\_Basis.docx](inputs/PDB-26-04_RevB_HFFA_Esterification_Design_Basis.docx) · Word document, 40 KB
- [PFD-2-301\_Rev4\_Base\_Line.pdf](inputs/PFD-2-301_Rev4_Base_Line.pdf) · PDF, 8 KB
- [Plant2\_Idle\_Equipment\_and\_Tie-ins.xlsx](inputs/Plant2_Idle_Equipment_and_Tie-ins.xlsx) · Excel workbook, 11 KB
- [RE\_Area\_110\_step\_times.eml](inputs/RE_Area_110_step_times.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Area\_110\_Heat\_and\_Material\_Balance\_RevA.xlsx](output/Area_110_Heat_and_Material_Balance_RevA.xlsx) · Excel workbook, 108 KB
- [PFD-2-110\_RevA\_HFFA\_Esterification.pdf](output/PFD-2-110_RevA_HFFA_Esterification.pdf) · PDF, 12 KB

PFD-2-110\_RevA\_HFFA\_Esterification.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PFD-2-110_RevA_HFFA_Esterification.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> PFD-2-110 Rev A and the workbook behind it are done. The balance is on Rev B with the recycle at steady state, and all four layers match Bruce's 7C weights to within half a gram on his 500 g runs.
>
> **Do two a day fit?** Yes. A batch ties up R-110 for 10.1 h out of 12, and V-112 for 9.0 h. Start to finish is 12.7 h, so the next batch starts while the last one is still clearing V-112, which Folake said is fine. Two things for her:
> - The recycled layer is ready only 6 minutes before the next batch needs it. TK-118 holds two layers, so keep one ahead and the wait goes away.
> - Samples go to the lab around the clock. With a 6:00 start (my assumption) that is about 9:20, 15:05, 21:20 and 3:05.
>
> **Can the methanol column swallow it?** Yes, at 1,512 lb/h against a rating of 1,700, with the base line full. It is slow to catch up, though: every hour it is down takes about 8 hours to work off.
>
> **Treated oil:** 0.44% FFA against a 0.50% limit, and 0.06% water against 0.10%, so no dryer. The FFA margin is thin.
>
> **If you change the batch size:** R-110 is full at about 19,700 lb. The workbook follows your change, but the stream table on the drawing does not and would need reissuing.
>
> **For Glenda:**
> - All the vessels come off her idle list. We buy four pumps: acid, caustic, neutralized methanol, and treated oil to R-301.
> - The treated oil pump is not in the basis, but nothing in stock covers it. Please confirm we should price it.
> - MCC-2B has two spare buckets and I count about eight motors.
>
> **For Linda's HAZOP:**
> - Caustic into the hot stage 1 layer would take it past methanol's boiling point. The design cools N-117 to 110 °F first, then adds the caustic over an hour.
> - The 190 °F jacket water can also boil the batch, so R-110 needs its own high-temperature shutoff.
> - The rest of my list is on the Summary sheet.
>
> **Please confirm:**
> - What are R-301 and R-302 made of? The treated oil still carries a little acid and methanol.
> - Who checks the drawing? I left that box blank and dated it Friday the 17th. The new pump tags are proposals.
>
> Files are in output/:
> - PFD-2-110_RevA_HFFA_Esterification.pdf
> - Area_110_Heat_and_Material_Balance_RevA.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The numbers follow the design basis, match the bench results and recalculate correctly when the batch size changes. The stale remarks and loosely drawn utility connections are small; the correct figures and the tie-in list sit beside them.
- **Nothing** (counts). The quantities match the bench data, the methanol column and two-a-day questions are answered, and the figures recalculate when batch size changes. The stale remarks and unattached chilled water flag would not mislead pricing or the safety review.
- **Nothing**. The drawing and workbook agree, follow the current design basis, and recalculate correctly at other batch sizes. The loose label and few fixed remarks mislead nobody, since the right figures and utility notes sit beside them.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Some workbook remarks are typed text that does not follow the inputs. At a 12,000 lb batch the cycle sheet still says batches overlap when the figure beside it is zero; batch count and start time also stay fixed. They should update. *(does not work)*
2. On the drawing, the chilled water tie-in flag (TI-10) floats in white space, attached to nothing, and the hot water supply to the treated oil tank's coil is not drawn. Each should be shown connected to its equipment. *(layout or craft)*

The verdict: The drawing and workbook are sound: the balance closes, matches the bench run, and shows that two batches a day and the methanol column both fit. The only flaws are a few fixed remarks that ignore input changes and two utility connections not properly drawn.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The recycle balance closes exactly, matches the bench layer weights, and drives live charges, equipment checks and an hour-by-hour two-batch schedule. | The recycle is solved live, closes to zero, matches the bench layer weights, and feeds every capacity, column and schedule check. | The recycle balance closes, matches the bench layer weights, and drives live checks of every vessel, utility and column limit when batch size changes. |
| What holds it back | A few drawing connections are missing or floating, and some typed workbook remarks go stale when the batch size changes. | The drawing leaves the chilled water tie-in unattached and the treated oil tank's hot water supply undrawn, and some workbook remarks do not update. | A few typed remarks do not follow a changed batch size, and the drawing leaves the chilled water tie-in and one tank's hot water supply unconnected. |
| Why this grade | Everything requested is there and correct: matching drawing, live balance, sized purchases, proof two batches fit, and a clear yes on the methanol column. It also flags real safety hazards. Remaining slips are cosmetic. | It answers every question asked: two batches a day fit, the methanol column copes, and equipment is sorted into reuse or buy. The numbers match the lab data, and it flags real safety hazards. Only small drawing and wording slips remain. | Everything requested is there and the numbers hold up. It clearly answers whether two batches fit and whether the column copes, and flags real safety hazards. The remaining faults are small drafting and wording slips. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawing and workbook agree, match the lab results and answer both big questions: two batches fit, and the column copes. The slips are small wording matters, and the correct motor list and first-batch acid figure are already there.
- **Nothing** (counts). The drawing and workbook agree, match the lab results and answer both questions: two batches a day fit, and the methanol column copes. The motor count and acid remark are small slips that the same workbook makes clear.
- **Nothing**. The drawing and workbook agree, follow the current basis, match the lab results and answer the batch-timing and methanol column questions. The motor count, acid pot remark and fixed wording are small slips that would not mislead pricing or the safety review.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The buy list sizes for 8 motor starters and the message says about eight motors, but the same row names ten once the two small metering pumps are counted. It should say ten, or eight plus two small pump feeds. *(fact or figure)*
2. The acid pump entry says batch quantities are under 10 gallons. The first batch, with no recycled layer to draw on, needs about 12.9 gallons, so a measuring pot sized from that remark would be too small at start-up. *(fact or figure)*
3. The headline on the methanol column sheet has 'two HFFA batches a day' typed in as fixed text. If the batches-per-day input is changed, the load updates but the sentence still says two. *(does not work)*

The verdict: The drawing and live workbook are sound: the balance matches the bench runs, two batches a day fit, and the methanol column has room. Only small slips remain, in the motor count, a first-batch acid remark and one fixed phrase.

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
| What it does best | The live balance closes with the methanol recycle, matches the bench layer weights, and flags every equipment limit when the batch size changes. | The recycle balance closes, matches the bench weights within half a gram, and drives live checks of every vessel, pump, utility and column limit. | The balance closes with the methanol recycle solved, matches the bench layer weights, and updates every limit check when batch size changes. |
| What holds it back | Small buy-list slips, such as eight motor starters where ten motors are named and an acid quantity remark that misses the larger first batch. | Small buy-list slips, such as eight motor starters where ten motors are named, need correcting before pricing. | Small equipment-list slips, such as eight motor starters when ten are named, would need correcting before pricing. |
| Why this grade | The drawing and workbook agree, the numbers check against the lab data, and both worries, two batches a day and the methanol column, get clear answers. It also raises real safety hazards. Remaining slips are trivial. | The drawing matches its sibling, the numbers are right and stay live, and both worries, two batches a day and column capacity, get clear answers. It also flags real safety hazards. The remaining slips are minor. | Drawing and workbook agree, the numbers hold up, and both worries, two batches a day and the methanol column, get clear answers. It also flags real boiling hazards. The remaining slips are minor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the two-stage balance with steady recycle from Rev B and the Run 7C AVG splits. Every stream total and component agrees, and the recycle closes to zero.
- Compared the four layer weights on a 500 g basis with Run 7C cycles 4 to 6. They differ by 0.03, 0.35, 0.06 and 0.21 g, so the 'within half a gram' claim is true.
- Checked acid, caustic, Na2SO4 and extra methylate (80.1 lb/batch), treated oil FFA (0.44%) and water (0.059%). All correct.
- Checked R-110 heat-up (mix temperature, interpolated jacket area, log formula): 42.6 and 20.0 min, correct.
- Checked the cycle against Folake's rates and step order: R-110 603 min, V-112 540 min, start to finish 762 min, 6 min recycle margin. All correct. The Gantt and Hourly sheets agree with it.
- Checked the C-401 load: 930 lb/h already includes the HFFA base-line slots, plus 582 gives 1,512 against 1,700. About 8 h catch-up per hour down is right, and steam and bottoms are fine.
- Recalculated the workbook at 10,000, 19,000, 19,500 and 20,500 lb batches and at 1 and 3 batches a day. No errors, the recycle still closes, and the limits trip correctly (R-110 OVER above about 19,700 lb).
- Compared the equipment picks with the idle list, coupon data, fill limits and pump ratings. The selections and rejections are consistent with them.
- Compared the PFD stream table, tags, conditions and tie-ins with the workbook and with PFD-2-301. It is 11x17, the numbers match, and it is legible with nothing overlapping.
- Checked message claims, dates and sample times against the files. They hold, apart from the motor count.

Inspector 2:

- Independent check of the two-stage steady-state balance (methanol, acid, water, oil, recycle) against Rev B and the Run 7C AVG splits: all 15 streams agree and the recycle closes to zero
- Scaled the four layers to 500 g and compared with the cycle 4 to 6 averages: largest gap is 0.35 g, so the 'within half a gram' claim holds
- Treated oil: 0.44% FFA and 0.059% water, both under the limits. Extra methylate of 80.1 lb is correct for the remaining acid and FFA
- R-110 heat-up times of 42.6 and 20.0 min confirmed from U, the interpolated jacket area and 190 °F water
- Cycle: 603 min in R-110, 540 min in V-112, 762 min start to finish, recycled layer ready 6 min ahead. Two a day fits, using Folake's times and order
- C-401: 930 + 582 = 1,512 lb/h against 1,700. The 930 already includes the HFFA batches and is not double counted. The 8 h catch-up figure is right
- Recalculated the workbook at 16,000, 19,700 and 21,000 lb, at 1 and 3 batches a day, and with changed FFA, hold time and start time: no formula errors, and the checks flip correctly
- The 19,700 lb limit for R-110 is confirmed (3,995 of 4,000 gal)
- Equipment choices checked against the idle list, coupon rates, max fills and pump ratings: all are suitable, and the rejected items are rejected for valid reasons
- PFD is one 11x17 sheet. Stream numbers, tags, tie-ins and flow directions match the workbook, the table figures I compared agree, the text is legible and the style matches PFD-2-301
- Hourly and Gantt sheets match the Cycle sheet, and the sample times in the message are right
- Counted the motors named on the Equipment sheet against the starter quantity: they do not agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Charges per 18,200 lb batch: stage 1 methanol totals 7,431 lb (3,276 lb FFA / 282.5 x 20 x 32.04), of which about 1,700 lb returns in the stage 2 upper layer and about 5,730 lb is dry make-up. Stage 2 dry methanol is 1,729 lb. 93% acid is about 132 lb in stage 1 (182 lb total less about 59 lb recycled, 100% basis) and 58.7 lb in stage 2, about 381 lb/day in all.
   - The work **agrees**
2. Steady-state layers per batch: stage 1 upper about 6,710 lb (5,967 methanol, 297 water, 169 H2SO4, 276 oil); stage 1 lower about 19,300 lb; recycled stage 2 upper about 1,950 lb (1,699 methanol, 45 water, 59 H2SO4, 145 oil); treated oil about 19,140 lb. Follows from the Run 7C 60-min end points (2.1% and 0.44% FFA) and average splits with the recycle converged. Allow about 1% for how the FFA basis is handled.
   - The work **agrees**
3. Treated oil meets the R-301 limits without a dryer: FFA 0.44% vs 0.50% max, water about 0.06% (11 lb) vs 0.10% max. It also carries about 1,130 lb methanol and 8 lb H2SO4 per batch.
   - The work **agrees**
4. Extra 30% sodium methylate at R-301 is about 80 lb per batch (160 lb/day): (79 lb FFA / 282.5 + 2 x 8.1 lb H2SO4 / 98.08) x 54.02 / 0.30. Counting FFA alone gives only about 50 lb.
   - The work **agrees**
5. Neutralization needs about 276 lb of 50% caustic per batch (2 mol NaOH per mol H2SO4) and makes about 245 lb Na2SO4. Neutral wet methanol is about 6,985 lb per batch at about 3.5 wt% solids, under the 5% limit at TK-405.
   - The work **agrees**
6. C-401 fits: Area 110 adds about 582 lb/h (13,970 lb/day) to the 930 lb/h with six R-301/R-302 slots full, total about 1,512 lb/h against 1,700 rated (89%, about 190 lb/h spare). Added steam is about 553 lb/h. Recovered methanol is about 5,877 lb per batch, so net purchased methanol is about 1,584 lb per batch, of which about 1,133 lb goes forward in the treated oil.
   - The work **agrees**
7. Two batches a day fit only by overlapping. One batch start to finish is about 12.7 h (over 12), but R-110 is tied up for only about 10 h, and V-112 clears about 2.65 h after the last transfer, before the next stage 1 batch needs it about 3.7 h after its start. At 12 h spacing the recycled layer from the batch ahead is only just available, so charge dry methanol first or keep one layer in hand in TK-118 (two layers, about 600 gal, fit). Stage 1 heat-up is about 43 min (about 508,000 Btu) and stage 2 about 20 min (about 169,000 Btu) with U = 40, 190 F water and the jacket area table; peak is about 0.93 MMBtu/h vs 1.2 spare.
   - The work **agrees**
8. Equipment: reuse R-110 (about 3,700 gal, 74% full vs 80% max), V-112 (67% vs 85%), N-117 (about 1,025 of 2,000 gal), TK-118 (about 300 of 750 gal), TK-119 (about 2,640 of 6,000 gal), E-111 as vent condenser, and stainless or Alloy 20 pumps P-110, P-113, P-114, P-118. Keep carbon steel R-106 and V-114 out of acidic methanol. Buy at least a methanol charge pump (50 gpm), an acid metering pump and a caustic metering pump.
   - The work **differs, and the work is right**: Reuses idle 50 gpm P-118 for methanol charging; buys neutralized-methanol and treated-oil pumps instead. Vessels and metering pumps match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
