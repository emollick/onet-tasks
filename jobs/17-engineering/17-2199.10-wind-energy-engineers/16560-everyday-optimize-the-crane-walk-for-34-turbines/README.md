# Optimize the crane walk for 34 turbines

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Wind Energy Engineers](../README.md) › everyday assignment for O\*NET task 16560

> **O\*NET task:** Create models to optimize the layout of wind farm access roads, crane pads, crane paths, collection systems, substations, switchyards, or transmission lines.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a cost model that finds the cheapest route for one large crane to reach all 34 turbines on a wind farm, with a field map. |
|:---|:---|
| Employer (invented) | Cedar Springs Wind Erectors, LLC, Dallas, TX |
| To hand over | Excel crane walk model and one-page walk map (PDF) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 28) |
| Left for a person after the AI | **1 hour 40 minutes**, so 93.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 1 hour 30 minutes, 1 hour 40 minutes, 2 hours) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 32 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Castillo  
> **To:** Patrick Delgado  
> **Cc:** Jose Reynolds  
> **Date:** Thursday, January 15, 2026  
> **Subject:** Stonecut Ridge crane walk, need by Thursday the 22nd
>
> Patrick,
>
> Please build the crane walk model for Stonecut Ridge (Job 2604) and find the cheapest way to get Unit 702 to all 34 turbines. We have one main crane on this job. Start it on whatever pad works best and finish it on whatever pad works best.
>
> I need two things:
>
> 1. An Excel workbook with the model. It should show:
>    - which Rev C segments we build and which we leave out
>    - the walk in order, move by move, with distance, crossings, breakdowns, shifts, cost and running dates
>    - the total crane move cost next to what the bid carried, line by line
>    - the other plans you priced, with their totals, so I can see how close they came and why they lost
>
>    Keep the rates as inputs, with the costs and dates calculated from them. I expect the breakdown and draw crossing prices to change, and I want to see what that does to the plan you pick and to the others. If you search for the best route outside Excel, put a short note in the workbook on how you did it.
>
> 2. A one-page walk map, 11x17 PDF, for Jose to take to the field. Number the turbines in erection order and show the direction of travel, the crossings and where the crane breaks down and goes back together.
>
> The turbine sequence and segment list go to Latoya Coleman at Llano Bend on January 30, and she will pour foundations from them. Her restrictions are in her email.
>
> Attached are the Rev C data workbook and drawing (PDF and DXF), our move rates with the bid carry and calendar, the Unit 702 data sheet and Latoya's email.
>
> Thanks,  
> Margaret

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-13\_Coleman\_CranePathRestrictions.eml](inputs/2026-01-13_Coleman_CranePathRestrictions.eml) · email, 2 KB
- [CD-702\_CraneDataSheet\_Rev4.pdf](inputs/CD-702_CraneDataSheet_Rev4.pdf) · PDF, 3 KB
- [Job2604\_CraneMoveRates.xlsx](inputs/Job2604_CraneMoveRates.xlsx) · Excel workbook, 11 KB
- [SRW-C-150\_CranePathSegments\_RevC.dxf](inputs/SRW-C-150_CranePathSegments_RevC.dxf) · CAD drawing (DXF), 110 KB
- [SRW-C-150\_CranePathSegments\_RevC.pdf](inputs/SRW-C-150_CranePathSegments_RevC.pdf) · PDF, 143 KB
- [StonecutRidge\_CranePathData\_RevC.xlsx](inputs/StonecutRidge_CranePathData_RevC.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Job2604\_CraneWalkMap.pdf](output/Job2604_CraneWalkMap.pdf) · PDF, 208 KB
- [Job2604\_CraneWalkModel.xlsx](output/Job2604_CraneWalkModel.xlsx) · Excel workbook, 228 KB

Job2604\_CraneWalkMap.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Job2604_CraneWalkMap.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Margaret,
>
> The crane walk workbook and Jose's 11x17 map are done. The cheapest plan that meets every restriction costs **\$2,192,329, against \$2,297,275 in the bid, so \$104,946 under**. That saving depends on the Section 41 foundations being ready when the crane gets there, and right now the dates don't fit.
>
> **The plan**
>
> | Stage | Dates | Route |
> |---|---|---|
> | South, 14 turbines | Apr 13 to May 13 | Start at T16, along Row C, over CR 214 on L14, along Row D to T23 |
> | Breakdown 1 | May 13 to 18 | T23 to T05 |
> | North, 15 turbines | May 18 to Jun 22 | T05 to T08 and back, west to T01, down L01 and L02, along Row B to T15 |
> | Breakdown 2 | Jun 22 to 26 | T15 to T31 |
> | Section 41, 5 turbines | Jun 26 to Jul 8 | T31, T30, T32, T33, T34 |
>
> - **Schedule:** the last turbine is done July 8, which leaves 8.6 shifts of float to July 17.
> - **Segments:** we build 36 and leave out 16. We don't use the draw crossing, so Latoya can drop it from the permit.
>
> **Settle with Latoya before January 30**
> 1. **Section 41 foundations:** nobody can touch those pads before June 15, and the crane is ready to lift at T31 on June 26. That is 10 working days to dig, pour and cure.
>    - Each shift we wait costs \$41,500, so about 2.5 shifts of waiting uses up the saving.
>    - The first lift there can be no later than July 8 to finish by July 17. My rule of thumb of four weeks per footing gives July 13.
>    - Re-ordering the turbines doesn't fix it, because Section 41 is already last. I would ask whether Hollis would take crop damage money for early access to those five pads.
> 2. **North foundations:** the first lift at T05 is May 18, 12 working days after those roads open to heavy haul. She needs to confirm she can pour ahead of us there.
>
> **If your prices change**
> - **The pick holds:** it stays the cheapest at any breakdown trucking price or draw price, even \$0. The dates force two breakdowns, and once the crane is apart we can reassemble it in Section 41 without the draw.
> - **The bid margin does not:** every \$10,000 on breakdown trucking adds \$20,000. We pass the bid at about \$184,000 a move, against \$132,000 now.
> - **Late foundations:** if the first Section 41 pad slips past about July 1, a different plan can come out up to about \$12,000 cheaper. The workbook will show it.
>
> **How close the other plans came**
> - **Next best:** the closest different route crosses CR 214 on the west side and costs \$80,139 more.
> - **One breakdown plus the draw, as the bid carried:** this finishes August 5, with about \$1.08 million of standing time.
> - **Ignoring the 460 ft boom laydown rule:** this would save \$41,106, but it uses four pads that are too short.
>
> Each area can be walked in either direction for the same cost, so Jose can flip one if he prefers, but only before January 30. The "For Llano Bend" sheet has the sequence and segment list with no prices. Copy that sheet out rather than sending her the workbook.
>
> Patrick
>
> Files are in output/:
> - Job2604_CraneWalkModel.xlsx
> - Job2604_CraneWalkMap.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 40 minutes | 2 | 3 |
| Without it | 43 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. An independent re-run found the same cheapest route and costs. Restrictions are respected, price changes flow through, and the Section 41 foundation risk is flagged. The faults are awkward messages in what-if cases and one missing label.
- **Nothing** (the middle answer). The route, costs, dates, turbine order and segment list are right and follow every restriction. Changing breakdown or draw prices works properly. The faults are awkward wording under unusual inputs and one missing map label on an unused path.
- **Nothing**. The chosen route is the cheapest allowed; I re-ran the search and matched its cost. Costs, dates, bid comparison and map hold together. The known faults appear only under changed inputs, or are a missing label on an unused path.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **38 minutes**
  - Make the Summary's description, cost and margins look up whichever plan is cheapest, and show a clear warning when the detailed walk and sheets below still describe plan 1. (30 minutes)
  - Reword the red note's formula so that, when plan 1 costs more than the bid, it states the overrun instead of a negative number of waiting shifts, then test both cases. (8 minutes)
- **43 minutes** (counts)
  - Make the Summary's description, cost, bid difference, margin and segment figures look up the named plan, and show a warning wherever sheets still detail plan 1; test with July 6. (35 minutes)
  - Reword the red note's formula so that when plan 1 costs more than the bid it states the overrun and that no saving exists; test with \$400,000 trucking. (8 minutes)
- **45 minutes**
  - Make the Summary's description, cost, bid difference and margin look up the cheapest plan, and show a clear warning that the detail sheets still cover plan 1 whenever another plan wins. (35 minutes)
  - Reword the red note's formula so that, when plan 1 is over the bid, it states the overrun and says there is no saving to use up; test both cases. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. When an input change moves the cheapest plan, the Summary names the new plan but still describes and costs plan 1. Entering a July 6 Section 41 pad date names plan 5 beside plan 1's description and a -\$12,120 margin. It should follow the pick or warn. *(does not work)*
2. The red Summary note on waiting time breaks once plan 1 costs more than the bid. With trucking at \$400,000 a move, it says -10.4 shifts of waiting uses up the saving, when there is no saving and the plan is \$431,054 over. *(does not work)*

Slips that would do no harm:

1. Both 'cheapest plan' rows on the Prices sheet show #N/A when no plan meets the July 17 deadline. This happens with a July 13 pad date, the workbook's own four-week footing estimate. They should say 'none', as the Plans sheet does. *(does not work)*
2. After a later Section 41 pad date is entered, the waiting table shows negative waits and costs, such as -12.43 shifts and -\$515,817 for June 15. Waiting should not go below zero. The totals and finish dates beside them stay right. *(does not work)*
3. On the field map, the 'REASSEMBLE 1' box covers the spot where segment L03's name should be, so this too-steep, unbuilt path has no label. The legend says unbuilt segments carry a grey name. *(layout or craft)*

The verdict: The route, \$2,192,329 cost, dates, bid comparison and field map are right, and the Section 41 foundation risk is clearly flagged. The weak point is the Summary page, which gives contradictory or nonsensical statements when later pad dates or higher breakdown prices are entered.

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
| What it does best | It finds a cheapest walk that obeys every boom-room, power-line and date limit, and prices nine alternatives move by move with live formulas. | It finds a cheap route that obeys every site and crane limit, proves it against nine live-priced alternatives, and flags the Section 41 foundation clash. | It finds a cheapest walk that respects every restriction, prices nine alternatives live, and warns that Section 41 foundations may not be ready. |
| What holds it back | The Summary keeps describing and costing plan 1 when a late Section 41 pad date makes another plan cheapest. | The Summary page stays tied to plan 1, so it misleads when changed inputs move the pick or push the cost over the bid. | The Summary stays tied to plan 1, so some input changes leave its description, margin or waiting note wrong. |
| Why this grade | The route, costs and dates hold up, and it warns that Section 41 foundations may not be ready in time. Breakdown and draw price changes work as asked. The Summary faults appear only under unusual inputs. | The route, costs, dates and field map are sound and usable now. It catches limits many would miss, such as boom room and late foundations. The faults appear only on the Summary after certain input changes. | The route, costs, dates and field map are sound and usable now, and it catches the foundation timing risk most would miss. The Summary faults appear only after certain input changes; the plan tables stay right. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The route, costs, dates, segment list and field map are sound, and the choice holds when breakdown or draw prices change. The faults are in summary wording and unlikely scenarios, and they don't change what anyone would do.
- **Nothing** (the middle answer). The route, costs, dates, turbine list and field map hold up and meet every restriction. Price changes carry through correctly. The faults are awkward Summary wording in unusual cases and unlisted minor variants, none changing the choice.
- **Nothing**. The cheapest route, cost, dates, segment list and field map are sound and meet every restriction. Price changes run through correctly. The faults are clumsy Summary wording in changed scenarios and unlisted near-identical variants; neither changes the decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 30 minutes**
  - Price the three one-segment swaps (A06, D08, E07) in a live table on the Plans sheet, then correct the closest-plan figure and wording in the Summary and message. (50 minutes)
  - Make the Summary's description, cost, bid difference and gap follow whichever plan is cheapest, add a check that warns when it isn't plan 1, and test with later dates. (40 minutes)
- **1 hour 40 minutes** (counts)
  - Price the three single-segment swaps (A06, D08, E07) as live alternatives with reasons they lost, then correct the closest-plan figure in the plan and price tables, Summary and message. (60 minutes)
  - Make the Summary's description, cost, bid difference and next-plan gap follow the winning plan, and add a check warning when the detailed sheets still show plan 1; test with later dates. (40 minutes)
- **2 hours**
  - Price the three one-segment shortcuts (A06, D08, E07) as plans, add them to the ranking and price tables, then correct the \$80,139 'closest' claim in the Summary and message. (75 minutes)
  - Make the Summary's description, cost, bid difference and gap follow the winning plan, add a check that warns when detail sheets still show plan 1, and test with later dates. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message and Summary say the closest different route costs \$80,139 more. Swapping a single path segment gives valid routes only about \$9,300 to \$14,400 dearer. None is priced, though the request asked how close the other plans came. *(fact or figure)*
2. When a later Section 41 foundation date changes the cheapest plan, the Summary shows the new plan number beside the old plan's description and cost. The gap to the next plan turns negative, yet every check still reads 'ok'. *(does not work)*

Slips that would do no harm:

1. Once the plan costs more than the bid, the Summary's warning gives nonsense. With breakdown trucking at \$200,000 it says '-0.7 shifts of waiting uses up the saving'. It should say no saving is left. *(does not work)*
2. If no plan can meet the deadline, for example with Section 41 ready July 13, the 'cheapest plan' rows on the Prices sheet show #N/A errors. They should say 'none', as the Plans sheet does. *(does not work)*
3. On the field map, the 'REASSEMBLE 1' box hides the name of segment L03, the slope too steep for the crane. The legend promises a grey name on every unbuilt segment. The line is still drawn as not to walk. *(layout or craft)*

The verdict: The route, \$2,192,329 cost, dates and bid comparison are right, and the Section 41 foundation risk is clearly flagged. But it overstates how far behind the nearest alternative is, and the Summary page misdescribes the winner when a later foundation date changes it.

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
| What it does best | It finds a route that meets every restriction, prices it live against the bid, and warns that Section 41 foundation dates do not yet fit. | It finds a cheapest plan that respects every restriction, prices it live move by move, and flags that the Section 41 foundation dates don't fit. | It finds a cheapest walk that meets every restriction, prices it live, and warns that Section 41 foundation dates could erase the saving. |
| What holds it back | It overstates the gap to the next-best route, and the Summary mixes two plans when a later foundation date changes the cheapest one. | It overstates the gap to the next plan, missing single-segment swaps about \$9,000 to \$14,000 dearer, and the Summary misreads when the pick changes. | It overstates how far behind the nearest alternative is, and the Summary mislabels the plan if a late foundation date changes the pick. |
| Why this grade | The route, costs, dates and field map are usable as delivered, and it flags the foundation clash most would miss. Its faults affect near-tie comparisons and some what-if displays, not the recommended plan. | The route, costs, dates and field map are usable as delivered, and the warning about late foundations is what an owner needs. The understated near-ties and some summary faults under changed inputs don't alter the recommended plan. | The route, cost, dates, bid comparison and field map are all usable now, and it catches a schedule risk many would miss. The flaws affect near-tie comparisons and a what-if case, not the recommended plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent least-cost search (Rev C segments, build once, pay per pass, 460 ft pads only, L03 and L08 out). South \$682,882, north \$779,201, Section 41 \$134,246, plus 2 x \$298,000 = \$2,192,329. This matches the pick.
- Repeated the search with trucking at \$0 (\$166,000 all in). The pick is still cheapest, so that claim holds.
- Re-ran the plan 2, 3, 4 and 10 routes with segments or the boom rule removed. The south, north and no-boom-rule costs match the submission (\$80,139, \$106,292, \$117,707 and -\$41,106 against the pick).
- Forced single-segment swaps (A06, D08, E07). Three valid routes come out only \$9,338 to \$14,410 over the pick, and none is listed in the workbook.
- Checked lengths and crossings in the Rev C workbook against the DXF geometry. Lengths agree within 10 ft and there are no unregistered crossings, as claimed.
- Checked the bid comparison, the bid total of \$2,297,275, the \$184,000 trucking break-even, the 2.5 shifts of waiting, the 10 and 12 working days and the July 8 latest first lift. All correct.
- Recalculated the workbook in LibreOffice with changed breakdown, draw, path and date inputs. Totals, dates and ranking follow. Some Summary text and the Prices 'Cheapest plan' rows do not hold up.
- Checked the map at 220 dpi: order numbers, arrows, crossings, breakdown pads, dates and scale agree with the workbook. The L03 label is missing from view.

Inspector 2:

- Built my own integer-program route search from the Rev C workbook, with L03 (11.5% grade) and L08 (345 kV) removed and the 460 ft pad rule applied. The two-breakdown minimum is \$2,192,328.78, with the same segments and end pads as plan 1. The pick is right.
- Checked one, three and four breakdowns, trucking at \$0 and draw at \$0. Plan 1 is still the cheapest plan that fits the dates.
- Recomputed the plan 2, 3, 4, 5 and 10 totals, and plan 8 without standby. All match the workbook.
- Compared segment lengths, grades and path types, and pad boom room, against inputs/. No differences.
- Checked rates, the bid carry of \$2,297,275 and the calendar (May 25 and July 4 off, 81 shifts to July 17). All correct.
- Checked walk continuity, 34 turbines once each, and the dates on the Walk plan, map and Llano Bend sheet. All consistent.
- Recalculated the workbook in LibreOffice with changed trucking, draw, breakdown shifts, boom limit, a lost day and late Section 41 pad dates. Costs, dates and ranking follow with no errors, but some Summary text does not.
- Checked the late Section 41 claim that another plan comes out up to about \$12,000 cheaper. Confirmed at \$12,120.
- Priced the cheapest route for each unbuilt segment. Several different routes fall well inside the stated \$80,139 gap.
- Checked the map for 11x17 size, scale, erection order, arrows, crossings and breakdown pads. All correct except that the L03 label is missing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Least-cost plan: \$2,192,329 for crane moves, with two breakdowns and three legs. Path build \$879,270 (85,080 ft: 69,300 road, 15,780 cross-country), walking \$462,384 (97,120 ft, 11.14 shifts), crossings \$254,675, breakdowns \$596,000 (2 x (\$132,000 + 4 x \$41,500)). Found by exact integer program over all Rev C segments, and confirmed by a move-by-move recalculation.
   - The work **agrees**
2. Legs (each may be walked in reverse at equal cost): South T16 east along Row C to T22, J9, T29, then west along Row D with the T26 spur out and back, ending T23. North T05 to T08 and back, J2 and the T04 spur out and back, T03, T02, T01, J1, T09 to T15. East T31 to T30 and back, T32, J11, T33 out and back, T34. All starts and ends are pads with at least 460 ft of boom laydown.
   - The work **agrees**
3. 36 of 52 segments are built. The 16 left out are A06, D08, E01, E07, L03, L04, L05, L06, L07, L08, L09, L10, L11, L12, L15, L16. L03 is not walkable (11.5% against the 8% limit) and L08 is not walkable (345 kV line). Seven segments are walked twice: A04, A07, A08, A09, D04, E02, E05.
   - The work **agrees**
4. Leg order is South, North, East. North roads open May 4 and Section 41 opens June 15. South ends at about shift 26.7 (May 13), North starts about May 18 and ends about June 22, East starts about June 26, so there is no standby. Starting with North costs 18 shifts of standby (\$747,000).
   - The work **agrees**
5. Main erection finishes at 72.4 shifts, Wednesday July 8, 2026 (51.0 erection, 11.1 walking, 2.25 crossing, 8 breakdown), ahead of July 17. A day either way is fine, depending on rounding.
   - The work **agrees**
6. Against the bid carry of \$2,297,275 the plan is \$104,946 lower. Path 879,270 vs 968,000; walking 462,384 vs 518,750; pipelines 206,250 (6) vs 171,875 (5); county road with distribution line 48,425 (1) vs 145,275 (3); draw 0 vs 195,375; breakdowns 596,000 (2) vs 298,000 (1).
   - The work **agrees**
7. Best one-breakdown plan, walking L15 across Cottonwood Draw, is \$2,282,156 before standby, \$89,827 more. It also cannot meet the access dates without standby: North first waits 18 shifts for May 4, about \$3.03 million, and finishes about July 27, after the July 17 date. Before standby, it ties if the draw install falls to about \$95,200 or the breakdown trucking price rises to about \$221,800. Standby keeps it behind even then.
   - The work **agrees**
8. Other alternates: using A06 in place of A05 is \$2,201,667 (+\$9,338); using D08 in place of D03 is \$2,202,152 (+\$9,823); using E07 in place of E06 is \$2,206,739 (+\$14,410); using bench L05 down the east side is \$2,298,621 (+\$106,292); three breakdowns is \$2,339,864 (+\$147,535).
   - The work **differs, and the work is wrong**: Bench and three-breakdown totals match, but the A06, D08 and E07 alternates are unpriced and \$80,139 is called closest.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
