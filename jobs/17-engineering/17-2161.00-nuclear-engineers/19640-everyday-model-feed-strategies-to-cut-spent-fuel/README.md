# Model feed strategies to cut spent fuel

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › everyday assignment for O\*NET task 19640

> **O\*NET task:** Design fuel cycle models or processes to reduce the quantity of radioactive waste generated from nuclear activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel fuel cycle model comparing three reload strategies for a nuclear unit on spent fuel discharged, storage canisters needed and cost. |
|:---|:---|
| Employer (invented) | Trinity Bend Nuclear Services, Dallas, TX |
| To hand over | Excel workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **18 minutes**, so 99.2% of a person's time is saved (three judges: 15 minutes, 18 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Steven Myers, Nuclear Fuel Manager, Pecan Fork Nuclear Operating Company <smyers@pecanforknuclear.com>  
> **To:** Grace Duncan, Trinity Bend Nuclear Services, Dallas <gduncan@trinitybendnuclear.com>  
> **Cc:** Yolanda Diaz, Mary Marshall  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Fuel cycle model for spent fuel reduction, Pecan Fork Unit 1
>
> Grace,
>
> We discharge 92 assemblies every refueling, and I want to know how far we can bring that down. Please build us a fuel cycle model in Excel that runs Cycles 25 through 35 for three cases:
>
> - A: 92 feed assemblies every reload, as now
> - B: the smallest feed our current license allows, starting with Cycle 26
> - C: the same as B until LEU+ is available in Cycle 28, then the smallest feed the LEU+ limits allow
>
> For each case I need the spent fuel discharged, the canisters we have to load and when, and the fuel and canister cost. The attached scoping basis gives the method, limits and loading rules, and lists the results to report. Please stay with it so our reload group can check your numbers.
>
> Put a one-page summary sheet at the front with the three cases side by side. I will show that page to our fuel committee on March 24. It should also state the Cycle 26 feed quantity and enrichment for Case B, because my quantity notice to the fabricator is due April 30.
>
> Keep the formulas live. Yolanda will want to change the cycle energy, feed sizes and prices and see the results move. Include the benchmark against Cycles 20 to 24 on its own sheet.
>
> One .xlsx file is all I need, by Thursday, March 19.
>
> Attached:
> - PF-NF-SB-041_Rev1_scoping_basis.docx
> - PF1_fuel_data_package_Rev3.xlsx
> - PF1_spent_fuel_inventory_2026-02-28.csv
> - MS-37P_canister_data_sheet_RevF.pdf
>
> Thanks,
>
> Steven Myers  
> Nuclear Fuel Manager  
> Pecan Fork Nuclear Operating Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MS-37P\_canister\_data\_sheet\_RevF.pdf](inputs/MS-37P_canister_data_sheet_RevF.pdf) · PDF, 4 KB
- [PF-NF-SB-041\_Rev1\_scoping\_basis.docx](inputs/PF-NF-SB-041_Rev1_scoping_basis.docx) · Word document, 39 KB
- [PF1\_fuel\_data\_package\_Rev3.xlsx](inputs/PF1_fuel_data_package_Rev3.xlsx) · Excel workbook, 13 KB
- [PF1\_spent\_fuel\_inventory\_2026-02-28.csv](inputs/PF1_spent_fuel_inventory_2026-02-28.csv) · CSV table, 98 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PF1\_fuel\_cycle\_model\_C25-C35.xlsx](output/PF1_fuel_cycle_model_C25-C35.xlsx) · Excel workbook, 861 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Steven,
>
> The fuel cycle model is ready as one Excel workbook, with your one-page summary at the front. The current license gets the feed down to 84 assemblies, and LEU+ gets it to 72. For the April 30 quantity notice, **Case B needs 88 assemblies at 4.75 w/o for Cycle 26**.
>
> | 1R24 to 1R34 | A: 92 every reload | B: current license | C: LEU+ from Cycle 28 |
> |---|---|---|---|
> | Feed | 92 | 88, then 84 from Cycle 27 | 88, 84, then 72 from Cycle 28 |
> | Assemblies discharged | 1,012 | 936 (−76) | 840 (−172) |
> | Canisters to load | 27 | 25 | 22 |
> | Fuel and canister cost | \$1,855.7M | \$1,850.9M (−\$4.8M) | \$1,944.0M (+\$88.3M) |
>
> All three cases meet every limit in the scoping basis. The benchmark predicts Cycles 20 to 24 within 0.5 percent. The canister schedule by campaign is on the summary page.
>
> **Before you send the notice**
> - **LEU+ does not affect it.** Cases B and C load the same Cycle 26 region.
> - **84 is too low for Cycle 26.** It would need 5.00 w/o, and the limit is 4.95.
> - **88 does not commit you to 84 later.** Holding 88 in every later cycle also meets the limits.
>
> **For the committee**
> - **Case B saves fuel assemblies, not much money.** Its fuel cost is the same as today's, and the \$4.8M is essentially two fewer canisters.
> - **Case C's extra cost is all LEU+ pricing.** At current enrichment and fabrication prices, it would cost the same as Case A.
> - **The 84-assembly reloads are tight.** If every cycle needed about 6 EFPD more than planned, Case B would stay at 88 or more for most of the study. Cycle 26 at 88 has about 19 EFPD to spare.
> - **LEU+ fuel has no licensed canister yet.** Case C puts 383 assemblies above 5.00 w/o in the pool by 1R34. This does not change the canister counts, because every canister in the study is filled from fuel already in the pool.
>
> **Please have your group confirm**
> 1. **Core Design:** Cases B and C hold up to 25 and 49 third-cycle assemblies, but the benchmark cycles had only 5 to 9. Both cases, including the Cycle 26 region, need full core calculations. This model does not check power peaking.
> 2. **Mary:** I treated reconstituted assembly PF14-011 and PF15-023, which has a control rod cluster stored in it, as loadable. They go out before 1R25 and 1R26.
> 3. **Mary:** All three cases need two canisters loaded by about July 2026, before 1R24.
>
> **For Yolanda:** the blue cells on the Inputs sheet drive everything. If she changes cycle energy, the workbook shows the new lowest feed schedule beside the one in use. She then types it in, Case B first. My other assumptions are on the Notes sheet.
>
> The workbook is `output/PF1_fuel_cycle_model_C25-C35.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 18 minutes | 2 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent rebuild gave the same fuel quantities, canisters and costs, and the workbook responds correctly to changed inputs. The only confirmed slip is a rounded benchmark remark (0.5 versus 0.52 percent), which changes no decision.
- **Nothing** (counts). An independent rebuild gave the same feeds, enrichments, discharges, canister counts and costs for all three cases. The model updates when inputs change, and the summary fits one page. The benchmark wording slip is a rounding matter that changes no decision.
- **Nothing**. An independent rebuild gave the same feed schedules, discharges, canisters and costs, and the results moved correctly when inputs changed. The benchmark note's 0.5 versus 0.52 percent is rounding and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The benchmark note says all five past cycles are predicted within 0.5 percent, but Cycle 23 is off by 0.52 percent, as the table above it shows. It should say within 0.6 percent; the 2 percent acceptance test is still met easily. *(wording)*

The verdict: The workbook is sound and ready to use: feed schedules, the Cycle 26 notice, canister counts and costs all hold up when recalculated, and the formulas respond to changed inputs. The only fault is a slightly over-rounded accuracy statement on the benchmark sheet.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It finds the true lowest feed schedules, proves one step lower fails, and keeps everything live from inputs through to the summary page. | It finds the true lowest feed schedules, proves it with a live search, and states the Cycle 26 order clearly on page one. | It finds the true lowest feed schedules, keeps every formula live, and re-searches for the lowest feed when inputs change. |
| What holds it back | After a change in cycle energy, the user must copy the new lowest feed schedule across by hand, and the summary page is dense. | After an input change the user must retype the new lowest feed schedule by hand, and the large trial sheets are dense to audit. | The summary page is dense for a committee, and the benchmark note says 0.5 percent when one cycle is off by 0.52. |
| Why this grade | My independent rerun gave the same lowest feeds and enrichments, including the 88 assemblies at 4.75 percent needed for the April notice. The formulas respond to changes, the risks are stated plainly, and the only slip is trivial. | An independent rerun matched its feed schedules, enrichments and burnups. The formulas respond to changes, the summary is ready for the committee, and it warns plainly about thin margins and uncertified canisters. The only slip is trivial. | My independent recalculation gave the same lowest schedules, 936 and 840 assemblies, and the same Cycle 26 order. Everything requested is there, with live checks and honest warnings. The only slip found is harmless rounding in a note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The fuel quantities, canister counts and benchmark are sound, and my own rerun gave the same lowest feed schedules. But the committee page overstates the Cycle 26 safety cushion and omits that Case C is the tightest, so two lines need correcting.
  - Correct the summary line saying Cycle 26 fuel has 19 days to spare: that holds only at 4.95 percent enrichment, and at the 4.75 percent ordered there is almost none. (8 minutes)
  - Add to the summary page that Case C is tighter than Case B, with only 3.4 days of spare energy in Cycle 28, so the committee is not misled. (7 minutes)
- **18 minutes** (counts). The model follows the agreed method, its checks pass, and the order quantity and case totals hold up. But the page going to the committee overstates the safety margin on the fuel order and omits that Case C is tightest.
  - Correct the summary note on Cycle 26: the 19 spare days exist only at 4.95 percent enrichment; at the 4.75 percent shown for the order there is almost none. (8 minutes)
  - Add to the summary page that Case C is tighter than Case B, with only 3.4 spare days in Cycle 28, so its 72-assembly plan fails first if cycles lengthen. (10 minutes)
- **20 minutes**. The quantities, enrichments and feed schedules hold up when recalculated, and the order figure is sound. But the committee page overstates the spare energy in that order and warns about the wrong case, so two sentences need correcting.
  - Correct the Cycle 26 note on the summary page: the 19 spare days exist only at 4.95 percent enrichment, while the 4.75 percent order has almost none. (10 minutes)
  - Add to the summary page that Case C is tighter than Case B, with only 3.4 spare days in Cycle 28, so its 72-assembly plan fails first. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The summary and message say the Cycle 26 fuel has about 19 days of full-power energy to spare. That is true only if it is bought at the 4.95 percent enrichment limit. At the 4.75 percent stated for the order, the spare is almost nothing. *(reasoning or advice)*
2. The committee is warned only that Case B is tight, with 5.5 days of spare energy. Case C is tighter, at 3.4 days in Cycle 28, and its 72-assembly schedule fails first if cycles run longer. Neither the summary nor the message says so. *(reasoning or advice)*

Slips that would do no harm:

1. The summary note 'Case B at its lowest feed is tight' is fixed text beside live numbers. If feed or cycle energy is changed, it can still say 'lowest' and 'tight' when neither is true. The wording should follow the results. *(does not work)*

The verdict: The model is sound: feed schedules, the 88-assembly Cycle 26 order, canister counts and costs all hold up, and the formulas are live. Its notes on safety margin mislead, overstating the spare energy in the Cycle 26 order and not saying Case C is the tightest.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the true lowest feed schedules, follows the scoping basis, and keeps everything live, including a search that flags when the schedule should change. | It finds the correct lowest feed schedules, 88 assemblies at 4.75 percent for Cycle 26, in a live model that re-tests them when inputs change. | It finds the true lowest feed schedules, with a live search that shows new ones when inputs change, and states the Cycle 26 order clearly. |
| What holds it back | It says the Cycle 26 order has 19 days of spare energy, true only at 4.95 percent enrichment, and omits that Case C is tightest. | It overstates Cycle 26's spare energy at the ordered enrichment and never warns the committee that Case C is tighter than Case B. | It says Cycle 26 has 19 days to spare, which is untrue at the ordered enrichment, and never warns that Case C is tighter than Case B. |
| Why this grade | An independent rerun gave the same feed schedules, enrichments and Cycle 26 order. The model responds properly to changed inputs. The spare-energy wording needs correcting before the committee meeting, but no requested result is wrong. | My independent rebuild matched its feed schedules, enrichments and fuel burnup exactly. The order quantity is right and the summary page is usable. The two misleading margin statements need correcting but change no reported result. | My independent search gave the same feed schedules and enrichments. The order quantity, canister counts and benchmark are usable. Two margin statements mislead and need correcting before committee, but they change no reported result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the lot-level reactivity model in Python for all three cases: feed, enrichment, lot burnups and lead rod burnup match the workbook in every cycle
- Brute-forced every non-increasing feed schedule: 51 pass for B and 168 for C; the lowest are 88/84... (936 total) and 88/84/72... (840 total), as submitted
- Recomputed natural uranium, SWU, tails and all cost lines: match (\$1,855.7M / \$1,850.9M / \$1,944.0M)
- Recomputed pool balance and canisters by campaign: 27 / 25 / 22, with matching schedule, pad counts and pool inventory
- Checked cooling time for every loaded assembly against the MS-37P table: no failures, least margin about 4.6 years; the five damaged assemblies are excluded
- Reran the Cycles 20 to 24 benchmark: differences of +0.23, -0.15, -0.29, -0.52 and +0.40 percent, matching the Benchmark sheet
- Compared the live feed search with a full search for -30 to +32 EFPD on every cycle: same lowest totals, as claimed
- Recalculated the workbook in LibreOffice with changed energy, feeds, prices, LEU+ date and pool rule: results move, checks trip correctly, no formula errors
- Tested the message claims (84 in Cycle 26 needs 5.00 w/o, holding 88 passes, 383 assemblies above 5.00 w/o, LEU+ price effect of \$88.3M): all hold
- Compared the spare-energy row (row 41) on the case sheets with the margin statements on the Summary and in the message: two problems found
- Viewed the Summary page image: fits one page and is readable

Inspector 2:

- Rebuilt the lot-level reactivity model in Python from the scoping basis: feed, enrichment, lot burnup and lead rod burnup match in every cycle for Cases A, B and C.
- Ran every never-rising feed schedule: lowest for B is 88 then 84 (844 assemblies, 51 schedules pass); lowest for C is 88, 84, then 72 (748, 168 pass). Both are unique and match the workbook.
- Cycle 26 notice: 88 assemblies need 4.749, so 4.75 w/o. 84 would need 5.00 w/o, over the 4.95 limit. Spare energy at 88 is 19.1 EFPD. All correct.
- Recalculated natural uranium, SWU, tails, uranium, conversion, enrichment, fabrication and canister cost: all three totals match (\$1,855.7M, \$1,850.9M, \$1,944.0M).
- Pool and canister count: the 1,121 ceiling, 27/25/22 canisters, pad counts and end-of-study pool inventories balance.
- Compared all 1,090 rows on the Cooling sheet with the inventory CSV: no differences. The five damaged assemblies are excluded, and PF14-011 and PF15-023 fall in the 1R25 and 1R26 campaigns as stated.
- Benchmark inputs match the data package. Predictions are within 0.52 percent for all five cycles and B1 is not adjusted.
- Recalculated in LibreOffice with changed EFPD, feeds, prices and LEU+ start cycle: results move, limit checks trip correctly, no formula errors.
- Emulated the workbook's limited feed search against the full search for -30 to +32 EFPD on Cycles 26 to 35: same lowest totals every time, as claimed.
- Checked the message claims (6 EFPD sensitivity, 383 assemblies above 5.00 w/o, LEU+ premium of \$88.3M, holding 88 throughout): all hold.
- Viewed the Summary, Results, Inputs, Case\_A, Case\_B and Feed\_Test page images: the summary fits one page and is readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Feed schedules, Cycles 25 to 35. A: 92 every cycle. B: 92, 88, then 84 for Cycles 27-35. C: 92, 88, 84, then 72 for Cycles 28-35. These are the unique fewest-assembly schedules: 84 in C26 needs about 5.00 w/o, 80 in C27 about 5.13 w/o (limit 4.95); 68 in C28 needs about 6.37 w/o and 68 from C29 about 6.00 w/o (limit 5.95).
   - The work **agrees**
2. Cycle 26 notice for Case B: 88 assemblies at 4.75 w/o (4.749 before rounding up). It is the same under Case C, so the notice does not commit the plant to B or C.
   - The work **agrees**
3. Case B enrichments for C27-C35: 4.85, 4.89, 4.88, then alternating 4.89/4.88. Case C for C28-C35: 5.90, 5.57, 5.55, 5.89, 5.58, 5.64, 5.81, 5.58 (within about 0.02 for other interpolation). Case A alternates 4.53/4.45. Peak lead rod burnup: A 57.8, B 60.3, C 65.1 GWd/MTU, all within limits (62; 68 for LEU+).
   - The work **agrees**
4. Discharged at outages 1R24 to 1R34: A 1,012 assemblies (464.0 MTU), B 936 (429.2 MTU, down 76 or 7.5 percent), C 840 (385.1 MTU, down 172 or 17 percent). With 160.8 TWh net in Cycles 25-35 that is 2.885, 2.668 and 2.395 MTU/TWh. The discharge at each outage equals the next cycle's feed.
   - The work **agrees**
5. Canisters loaded for 1R24 to 1R34: A 27 (2,3,2,3,2,3,2,3,2,3,2), B 25 (2,3,2,2,2,3,2,2,2,3,2), C 22 (2,3,2,2,2,2,2,2,1,2,2); 50, 48 and 45 on the pad at the end. Start is 1,090 in the pool and 23 canisters; at most 1,121 assemblies may be in the pool after a refueling (1,314 usable cells less 193). Pool after 1R34: 1,103, 1,101 and 1,116.
   - The work **agrees**
6. Cooling time is met in every campaign by about 6 years or more with oldest-first loading. No fuel above 5.00 w/o reaches a canister before 1R34, but that fuel is outside the current canister certificate, so Case C depends later on the planned amendment.
   - The work **differs, and the work is right**: All campaigns pass, but recomputed least margin is 4.6 years (4.67 for PF14-025 before 1R25), not about 6.
7. Regions loaded in C26-C35: natural uranium about 3,880 / 3,876 / 3,895 tU, SWU about 2.89 / 2.96 / 3.07 million, depleted tails about 3,458 / 3,489 / 3,552 tU for A / B / C. Smaller feed does not reduce tails.
   - The work **agrees**
8. Cost, constant 2026 dollars: fuel about \$1,794M / \$1,793M / \$1,893M; canisters \$62.1M / \$57.5M / \$50.6M; total about \$1,856M / \$1,851M / \$1,944M. B saves about \$5M against A; C costs about \$88M more than A. Benchmark cycle length errors for C20-C24: +0.2, -0.1, -0.3, -0.5, +0.4 percent, inside the 2 percent criterion.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
