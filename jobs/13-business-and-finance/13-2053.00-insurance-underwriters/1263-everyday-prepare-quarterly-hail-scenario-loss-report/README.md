# Prepare quarterly hail scenario loss report

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Insurance Underwriters](../README.md) › everyday assignment for O\*NET task 1263

> **O\*NET task:** Evaluate possibility of losses due to catastrophe or excessive insurance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate what three modeled hailstorms would cost a small car-dealer insurance program, report it to the carrier, and decide which six pending accounts to write. |
|:---|:---|
| Employer (invented) | Blue River Dealer Underwriters, LLC, Kansas City, MO |
| To hand over | Excel workbook |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 13) |
| Left for a person after the AI | **15 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order UW-2026-0187**  
> **Opened:** Mon 07/13/2026, 9:05 AM  
> **From:** Carmen Gilbert (carmen.gilbert@blueriverdealeruw.com)  
> **Queue:** Underwriting  
> **Due:** Wed 07/15/2026, noon  
> **Subject:** Q2 hail scenario report + calls on six pendings
>
> Need the second quarter hail scenario report for Calloway, as of July 1, 2026. It goes to Sven Hunt on Wednesday.
>
> Run it to Calloway's 2026 spec. Use Q1 as the pattern for the summary, top tens and exceptions. Delia pulled the register and the inventory reports this morning. June reports that aren't in yet won't be in by Wednesday, so go with what we have.
>
> Then run the six pendings Raymond has quotes out on. They go on their own tab, which I'll pull before the file goes to Sven. For each one I want:
>
> - scenario loss under each option quoted
> - your call: bind on A, bind on B, or hold, with the reason in a line or two
> - if we can't write it as quoted, what would have to change
>
> They won't all fit under the KC South tolerance. Pick the set that puts the most annual premium on the books and stays inside Calloway's rules. One option per account. Show me where all three scenarios land with that set bound.
>
> Hand over one Excel workbook (.xlsx). Live formulas, so we can change a deductible or a value and see it move. Summary has to print on one page.
>
> Attached:
> - Calloway_hail_scenario_spec_2026.pdf
> - Q1_2026_hail_scenario_report.pdf
> - inforce_export_2026-07-01.xlsx
> - monthend_inventory_2025-07_2026-06.csv
> - pending_2026-07-13.xlsx
>
> CG

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Calloway\_hail\_scenario\_spec\_2026.pdf](inputs/Calloway_hail_scenario_spec_2026.pdf) · PDF, 7 KB
- [Q1\_2026\_hail\_scenario\_report.pdf](inputs/Q1_2026_hail_scenario_report.pdf) · PDF, 7 KB
- [inforce\_export\_2026-07-01.xlsx](inputs/inforce_export_2026-07-01.xlsx) · Excel workbook, 15 KB
- [monthend\_inventory\_2025-07\_2026-06.csv](inputs/monthend_inventory_2025-07_2026-06.csv) · CSV table, 23 KB
- [pending\_2026-07-13.xlsx](inputs/pending_2026-07-13.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q2\_2026\_hail\_scenario\_report.xlsx](output/Q2_2026_hail_scenario_report.xlsx) · Excel workbook, 134 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carmen,
>
> The Q2 workbook is done. All three scenarios are within tolerance as of July 1. The best set of pendings adds \$338,600 of premium, but it takes KC South to 98.4% of tolerance, which is Watch. As a check, the same method run on the March values matches all three of Q1's scenario results to the dollar.
>
> | Scenario | Net loss July 1 | % of tolerance | Change from Q1 | With set bound | % of tolerance |
> |---|---|---|---|---|---|
> | S1 KC South | \$2,840,134 | 76.8% | +\$14,409 | \$3,639,838 | **98.4%, Watch** |
> | S2 KC North | \$2,336,577 | 63.2% | -\$700,221 | \$3,033,531 | 82.0% |
> | S3 Wichita | \$972,075 | 38.9% | +\$43,598 | \$972,075 | 38.9% |
>
> **Calls on the six**
>
> | Account | Call | Reason |
> |---|---|---|
> | Cedar Hollow | Bind B, \$118,500 | A nets \$1,214,861, over the \$725,000 policy maximum. |
> | Sterling Heights | Bind A, \$108,900 | It fits, and it carries more premium than B. |
> | Perche Creek | Bind A, \$52,300 | It is outside all three scenarios. |
> | Three Trails | Bind B, \$58,900 | A puts S1 over tolerance. |
> | Longview Road | Hold | Neither option fits S1 with the others bound. \$2,500 per unit with no cap would fit, at a new premium. |
> | Cowskin Creek | Hold | The limit is 152% of peak value. It has to come down to between \$6,152,600 and \$7,690,750. |
>
> **Needs action**
> - **Perche Creek wants July 15.** Coverage starts at 12:01 a.m., so it has to be bound Tuesday, before this report is due.
> - **S1 will be nearly full.** There is \$60,162 of room left. A rise of just over 1% in average unit values on those lots would use it up.
> - **Cowskin's fall stock.** At the 3% deductible, it passes the policy maximum once the lot tops about \$6.29 million. Consider a hail sublimit when you requote.
>
> **What Sven may ask about**
> - **Vantrease** is still over the policy maximum, at \$767,647, and renews December 1. Mattingly came back under with its July 1 renewal.
> - **Five lots are outside the limit range.** Ridgeway-Bell lot 2, at 141%, was not on the Q1 list. Either Q1 missed it, or an earlier peak has dropped out of the 12 months. My inventory file starts in July 2025, so I can't tell which.
> - **Four lots are on May values:** Noland Road (two), Crossroads and Pony Express. None is in S1.
> - **Kessinger lot 1** uses the corrected June report received July 9.
>
> **Before it goes out**
> - Fill in the "Prepared by" line on Summary.
> - Delete the Pendings tab. I tested the file without it and nothing else breaks.
>
> Deductibles are changed on Policies and values on Month-End Values. The quotes are changed on Pendings. Summary prints on one page.
>
> The file is `output/Q2_2026_hail_scenario_report.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 2 |
| Without it | 35 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the storm losses, exceptions, quote losses and best set of accounts from the source files, and all matched. The two known faults sit in side notes on an internal tab and change no decision.
- **Nothing** (the middle answer). I recalculated the storm losses, exceptions and quoted options, and they match. The recommended set is right and inside the rules. The few typed figures and the slightly strict note on a rejected option change no decision.
- **Nothing**. The quarterly figures matched my independent recalculation, and the calls on the six quotes follow the insurer's rules. The two wording faults on the internal tab do not change any decision on the current quotes.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**
  - Link the typed cap and deductibles to their input cells, calculate Longview's lowest workable deductible by formula, make the verdict wording follow the pass/fail tests, then try changed inputs. (25 minutes)
  - Work out the lowest uncapped deductible at which Cedar Hollow passes alongside the other chosen accounts, about \$2,281 per vehicle, and rewrite the option A requirement to say that. (10 minutes)
- **35 minutes** (counts)
  - Link the typed \$50,000, \$2,500 and \$2,150 to the deductible cells or a live calculation, make the "fits" wording follow the test result, then change inputs to check. (25 minutes)
  - Work out the lowest uncapped deductible that keeps Cedar Hollow within both loss limits, about \$2,281 per vehicle, and replace the "same as B, \$2,500" wording with it. (10 minutes)
- **45 minutes**
  - Replace the typed dollar amounts in the Cedar Hollow and Longview notes with figures calculated from the tables, make the wording follow the pass/fail result, and test by changing inputs. (30 minutes)
  - Work out the lowest uncapped deductible that lets option A pass every rule with the other chosen accounts, about \$2,281 per vehicle, and restate Cedar Hollow's required change. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The pendings tab says dollar figures in the reasons update automatically, but several are typed: Cedar Hollow's \$50,000 cap and Longview's \$2,500 and \$2,150 deductibles. After an input change, the text can contradict the tables and call failing terms acceptable. *(does not work)*
2. For Cedar Hollow, the work says option A would need the same \$2,500 uncapped deductible as option B. About \$2,281 per vehicle with no cap already passes every rule alongside the other chosen accounts, so the stated requirement is too strict. *(reasoning or advice)*

The verdict: The report's loss figures, exceptions and choice of accounts to bind are correct, and its tables recalculate properly. On the pendings tab, some explanatory dollar figures are typed despite being called live, and the deductible needed for Cedar Hollow's option A is overstated.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every scenario total checks out, and it proves the best set of quotes by testing all 324 combinations with live formulas. | It tests the six quotes together against storm tolerances, so the bind and hold calls work as a set, not just one by one. | It finds the highest-premium set of accounts that stays inside every Calloway rule, and proves it by testing all 324 combinations with live formulas. |
| What holds it back | A few dollar figures in the pendings reasons are typed, and the fix stated for Cedar Hollow option A is stricter than needed. | Some deductible figures in the pendings reasons are typed, not live, and the stated fix for Cedar Hollow option A is stricter than necessary. | Some deductible and cap figures in the pendings reasons are typed, so that text can go stale, and Cedar Hollow's stated fix is stricter than necessary. |
| Why this grade | My independent recalculation matched all three scenario losses. The right accounts are bound or held for sound reasons, and the summary fits one page. The confirmed mistakes affect side notes, not any call or total. | The carrier report follows the spec and handles the data traps, such as corrected, missing and expired records. All six calls are sound and usable by the deadline. The confirmed errors sit in side notes and change no decision. | The hail report follows Calloway's spec, the six calls are sound, and the summary fits one page. The confirmed errors touch side comments, not the losses, the calls or the chosen set. Most professionals would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the quote losses and the best set, and they match. The report follows the insurer's rules and Summary prints on one page. The known faults change no July 1 figure or call; signing and removing the tab were expected.
- **Nothing** (the middle answer). The July 1 results follow the insurer's rules, the recommended accounts are the best set allowed, and the summary fits one page. The flaws are side notes and a date setting nobody needs for this report; no decision changes.
- **Nothing**. I recalculated the storm losses, exceptions and best set of quotes from the source files, and all matched. The faults are side notes and an unused date setting; none changes a decision or the report going to Calloway.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Work out the lowest uncapped deductible that fits, about \$2,281 per unit, then rewrite the Cedar Hollow note to offer a newly priced quote between A and B.
- **15 minutes** (counts). Work out the lowest workable Cedar Hollow deductible, then rewrite the Pendings note to say about \$2,281 per vehicle, uncapped, fits, at a premium still to be set.
- **15 minutes**. Work out the lowest workable uncapped deductible, about \$2,281 per vehicle, and reword the Cedar Hollow note to offer it at a new premium, warning it uses nearly all remaining room.

### Confirmed mistakes

Mistakes that matter:

1. The Cedar Hollow note says option A would need a \$2,500 per-unit deductible with no cap. About \$2,281 with no cap already meets every rule alongside the other recommended accounts, so a quote between A and B was possible and goes unmentioned. *(reasoning or advice)*

Slips that would do no harm:

1. The pendings tab says dollar figures in its reasons update automatically, but several are typed in, including the \$50,000 cap and the \$2,500 and \$2,150 deductibles. Change a deductible and the notes can contradict the correct tables beside them. *(does not work)*
2. The report date is offered as a changeable input, but the inventory values do not follow it. Set to April 1, the heading says March values while the losses still use the latest month. The July 1 results are unaffected. *(does not work)*

The verdict: The July 1 losses, exceptions and six calls are correct, and the recommended set stays inside the insurer's rules. One note overstates the deductible Cedar Hollow's option A would need, and a few typed notes and the report date do not update properly.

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
| What it does best | It finds the highest-premium set that stays inside every Calloway rule, and backs it with a live workbook that reproduces the first-quarter results. | It gets all three scenario losses right and proves the highest-premium set by testing every combination, in a live workbook that reproduces Q1's results. | Gets all three scenario losses and the best set of pendings right, and proves the set by testing every combination with live formulas. |
| What holds it back | The Cedar Hollow note overstates the deductible needed, missing a possible middle quote, and some figures in the reasons are typed rather than live. | It says Cedar Hollow's option A needs a full \$2,500 deductible, missing that about \$2,281 uncapped would also fit. | Says Cedar Hollow's option A needs a \$2,500 deductible, missing that about \$2,281 would pass and could be quoted. |
| Why this grade | The loss figures, exceptions and six decisions hold up, and the workbook recalculates. It also flags the July 15 binding deadline and the thin remaining room. The mistakes are side notes that change no decision. | The report figures, exceptions and six calls are sound and usable as delivered, with useful warnings about timing and thin remaining room. The missed middle quote and some typed-in note figures change none of the decisions. | The report figures, exceptions and six decisions are right, and the method reproduces last quarter's results. It also flags an urgent bind date and thin remaining room. The errors are small and change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the July 1 report in separate code from the register, lot schedule, inventory CSV and spec. Net losses S1 \$2,840,134, S2 \$2,336,577 and S3 \$972,075 all match, as do losses before deductible, policy and lot counts, values and book totals.
- Ran the same method on April 1 with March values. It gives the Q1 report's three net losses to the dollar, so the message's back-test claim holds.
- Compared all 566 month-end values and unit counts in the workbook with the CSV, using the later-received report for Kessinger lot 1. There were no differences.
- Recomputed the 6.2 exception (Vantrease \$767,647), the five 7.1 lots with their ranges, and the four lots on May values. All match.
- Checked the top-ten rankings, bands, shares and sublimit flags against the rebuild. All match.
- Recomputed all ten quoted options and every combination. The best set that passes is Cedar Hollow B, Sterling Heights A, Perche Creek A and Three Trails B at \$338,600, with S1 at 98.4%. This matches.
- Checked the Longview requote (\$22,670 added; \$2,150 lowest that fits), the Cowskin limit range and \$6.29M trigger, and the 'just over 1%' S1 sensitivity. All hold on current data.
- Tested Cedar Hollow A at deductibles between \$2,100 and \$2,500 with no cap. The workbook's statement that it needs \$2,500 is wrong.
- Deleted the Pendings tab and recalculated in LibreOffice. There were no errors and the Summary was unchanged.
- Changed deductibles, a sublimit, a month-end value, a quote limit and the report date, then recalculated. The numbers move correctly, except that some dollar figures in the Pendings text stay fixed and a report date change does not pick a different values month.
- Viewed page images of the Summary, Top Tens, Lot Detail, Policies, Spec and Pendings. The Summary fits one page and its figures are readable.

Inspector 2:

- Rebuilt the whole model independently from the register, lots, inventory CSV and spec. S1 \$2,840,134, S2 \$2,336,577, S3 \$972,075, policy and lot counts, values, loss before deductible and book totals (38 policies, 50 lots, 6,700 units, \$228,786,200) all match.
- Ran the same method as of April 1: it reproduces all three Q1 results. The workbook also does so when its Spec dates are changed, so the claim in the message is true.
- Top tens, sublimit asterisks, the one 6.2 exception, the five 7.1 exceptions with ranges, the four estimated lots and the corrected Kessinger June report all match my figures.
- Checked in-force logic for renewals, the Mattingly July 1 renewal, the Barry Road cancellation, the Goshen Road pending cancellation, the closed South Broadway lot 2 and the hail-excluded policy. All are handled correctly.
- Recomputed every quoted option. Losses, policy maximum tests and limit-to-value tests all match.
- Enumerated all combinations of the pendings. The best set is Cedar Hollow B, Sterling Heights A, Perche Creek A and Three Trails B at \$338,600, with S1 \$3,639,838, S2 \$3,033,531 and S3 \$972,075. This matches.
- Checked the side claims: Longview \$2,150 minimum, \$266,700 alternative set, Cowskin \$6.29 million threshold, and S1 room used up by a rise of just over 1%. All hold.
- Checked the Cedar Hollow option A requote advice: the stated need for B's exact deductible is wrong.
- Recalculated in LibreOffice with changed deductibles, values, limits and calls. Results flow through with no errors.
- Deleted the Pendings tab and recalculated. No errors and the Summary is unchanged.
- Looked at the main page images. Summary prints on one page and is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Book at July 1, 2026: 38 policies, 50 open lots, 6,700 units, \$228,786,200 total value, 1 hail-excluded policy. Expired prior terms, the cancelled Barry Road policy, the non-renewed Hickman Mills policy and South Broadway lot 2 (closed 5/31) are out; Goshen Road (cancellation effective 7/20) is still in.
   - The work **agrees**
2. In-force scenario net loss: S1 KC South \$2,840,134 (76.8% of \$3,700,000), S2 KC North \$2,336,577 (63.2% of \$3,700,000), S3 Wichita \$972,075 (38.9% of \$2,500,000); all within tolerance and below the 85% Watch level. Loss before deductible: S1 \$5,430,427, S2 \$3,854,265, S3 \$1,990,709. Change in net loss from Q1: S1 +\$14,410, S2 -\$700,221, S3 +\$43,598.
   - The work **agrees**
3. Policy maximum (\$725,000) exception: Vantrease Automotive Group, BRD-1023-25, \$767,647 in S1. Mattingly, over in Q1, is now \$430,257 in S2 after renewing 7/1 on a \$2,500 per-unit uncapped deductible.
   - The work **agrees**
4. Limit-to-value exceptions, five lots. Over 125%: Brannock lot 1 (147%, complies at \$8,356,700 to \$10,445,875), Ridgeway-Bell lot 2 (141%, \$9,672,800 to \$12,091,000), Oak Ballard lot 2 (133%, \$4,883,300 to \$6,104,125). Under 100%: Santa Fe Trail lot 1 (94%, \$10,133,200 to \$12,666,500), Plattsmoor lot 1 (90%, \$7,684,600 to \$9,605,750).
   - The work **agrees**
5. Four lots on estimated (May 31) values because June is not in: Noland Road lots 1 and 2, Crossroads Truck lot 1, Pony Express lot 1. Kessinger lot 1 uses the corrected June report received 7/9: 305 units, \$13,049,700.
   - The work **agrees**
6. Pending scenario net loss by option. Cedar Hollow S1: A \$1,214,861 (over the policy maximum), B \$629,251. Longview S1: A \$280,015, B \$264,707. Sterling Heights: A S2 \$696,954 and S1 \$1,293, B S2 \$389,564. Cowskin Creek S3: A \$645,187. Perche Creek: none. Three Trails S1: A \$278,204, B \$169,160.
   - The work **agrees**
7. Best set is \$465,000 annual premium: Cedar Hollow B, Sterling Heights A, Cowskin Creek A, Perche Creek A, Three Trails B; hold Longview (only about \$60,162 of S1 room is left and its lower option needs \$264,707). Cowskin cannot bind at the \$9,350,000 limit requested (152% of peak); the limit must come down to \$7,690,750 or less.
   - The work **differs, and the work is right**: Spec 7.2 bars binding Cowskin until its limit is corrected; Hold with the fix stated gives \$338,600.
8. With that set bound: S1 \$3,639,838 (98.4%, Watch), S2 \$3,033,531 (82.0%), S3 \$1,617,262 (64.7%). Three Trails on A instead of B would put S1 at about \$3,748,883, over tolerance.
   - The work **differs, and the work is right**: S1 and S2 match. S3 stays 38.9% because Cowskin is held; 64.7% is shown if corrected.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
