# Formulate an elevator spare-parts pool model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › demanding assignment for O\*NET task 7377

> **O\*NET task:** Formulate mathematical or simulation models of problems, relating constants and variables, restrictions, alternatives, conflicting objectives, and their numerical parameters.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and solve a mathematical model deciding which elevator spares to buy, and where to keep them, for a senior-housing owner with a fixed appropriation. |
|:---|:---|
| Employer (invented) | Peck Slip Elevator Company, New York, NY |
| To hand over | Word formulation document (up to 12 pages) and working Excel model, with any solver program used |
| Time a person needs from scratch | **76 hours** (three estimates: 72, 76, 90) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Dominguez <i.dominguez@lindencourthomes.org>  
> **To:** Planning and Analysis Group <planning@peckslipelevator.com>  
> **Cc:** Crystal Gibson <c.gibson@peckslipelevator.com>; Thuy Henry <t.henry@lindencourthomes.org>  
> **Date:** Monday, 11 May 2026, 9:14 a.m.  
> **Subject:** Rider C spares pool: request for mathematical model
>
> Dear Colleagues,
>
> Under Rider C to our maintenance agreement, Linden Court Homes will fund a pool of spare elevator parts beginning 1 July 2026. Our trustees have asked for a mathematical model of the pool before they vote on the purchase. I write to request that your group prepare it.
>
> The model should determine how many of each part to hold at the Maspeth Depot and at each of your four stockrooms, and how many of each we must therefore buy. It should cover all of our cars, including those that join on 1 July. The trustees' requirements are set out in Resolution 2026-14.
>
> Kindly provide:
>
> 1. **A written formulation (Word, .docx, no more than twelve pages).** It should define the quantities in the model, their values and sources, the decisions, the objective, the restrictions and the assumptions, and show how they are related. Trustee Thuy Henry, a retired professional engineer, will review it for the Board. She should be able to follow each relationship and reproduce a result by hand. Please explain how each paragraph of the Resolution is treated, and open with a short summary that the other trustees can read.
>
> 2. **The working model (Excel, .xlsx).** It should contain the input values, the calculations and the results: the quantity of every scheduled part at every location, the quantity to purchase and its cost, and the expected performance in each region. If you solve the model with a program, please send the program as well.
>
> The trustees will also ask what a further \$50,000 would achieve, and what would follow if the appropriation were reduced by the same amount. Please answer both questions from the model.
>
> I attach the Rider, the Resolution, our replacement schedule, and the records your firm supplied to us. I should be grateful to have the documents by Friday, 29 May, so that Ms. Henry may complete her review before the Board meets on 9 June.
>
> Yours sincerely,
>
> Ingrid Dominguez  
> Director of Asset Management  
> Linden Court Homes, Inc.  
> 233 Park Avenue South, New York, NY 10003

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Rider\_C\_Spares\_Pool.docx](inputs/01_Rider_C_Spares_Pool.docx) · Word document, 38 KB
- [02\_Car\_Register\_2026-04-30.xlsx](inputs/02_Car_Register_2026-04-30.xlsx) · Excel workbook, 16 KB
- [03\_Parts\_Schedule.xlsx](inputs/03_Parts_Schedule.xlsx) · Excel workbook, 8 KB
- [04\_Part\_Replacement\_Jobs\_2023-05\_to\_2026-04.csv](inputs/04_Part_Replacement_Jobs_2023-05_to_2026-04.csv) · CSV table, 56 KB
- [05\_Repair\_Orders\_2023-05\_to\_2026-04.csv](inputs/05_Repair_Orders_2023-05_to_2026-04.csv) · CSV table, 19 KB
- [06\_Stock\_Count\_2026-04-30.xlsx](inputs/06_Stock_Count_2026-04-30.xlsx) · Excel workbook, 7 KB
- [07\_Depot\_Operating\_Memo\_OM-26-07.docx](inputs/07_Depot_Operating_Memo_OM-26-07.docx) · Word document, 37 KB
- [08\_Elevator\_Replacement\_Schedule\_rev6.pdf](inputs/08_Elevator_Replacement_Schedule_rev6.pdf) · PDF, 4 KB
- [09\_Halvorsen\_ML-84\_End\_of\_Supply\_Notice.pdf](inputs/09_Halvorsen_ML-84_End_of_Supply_Notice.pdf) · PDF, 3 KB
- [10\_Trustee\_Resolution\_2026-14.pdf](inputs/10_Trustee_Resolution_2026-14.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [program/rider\_c\_model.py](output/program/rider_c_model.py) · Python code, 21 KB
- [program/rider\_c\_sensitivity.py](output/program/rider_c_sensitivity.py) · Python code, 4 KB
- [program/rider\_c\_simulation.py](output/program/rider_c_simulation.py) · Python code, 7 KB
- [Rider\_C\_Model\_Formulation.docx](output/Rider_C_Model_Formulation.docx) · Word document, 639 KB
- [Rider\_C\_Model\_Workbook.xlsx](output/Rider_C_Model_Workbook.xlsx) · Excel workbook, 275 KB

Rider\_C\_Model\_Formulation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Rider_C_Model_Formulation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Rider_C_Model_Formulation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **Subject:** Rider C spares pool: mathematical model for the Board meeting of 9 June 2026
>
> Dear Ms. Dominguez,
>
> I attach the written formulation (10 pages), the working model in Excel, and the programs that solve and check it.
>
> **Recommendation.** We recommend buying 66 parts for \$184,920. With the 39 units you already own, this gives the fewest expected Loss-of-Service Hours that \$185,000 can buy while meeting the 99.3 percent commitment in every Region.
>
> | Sum available | Expected Loss-of-Service Hours a year, all 64 Buildings | 99.3% met in every Region? |
> |---|---|---|
> | No purchase | about 30,000 | No |
> | \$135,000 | 2,867 | No |
> | **\$185,000** | **1,894** | **Yes** |
> | \$235,000 | 1,133 | Yes |
>
> These figures assume the purchased parts have arrived.
>
> - **A further \$50,000** would cut the hours by 40 percent.
> - **A reduction of \$50,000** would raise them by 51 percent, and no purchase of that size can meet the commitment. The least that can meet it is \$174,780.
>
> **What the trustees should know before voting**
>
> 1. **Paragraphs 3 and 4 of the Resolution conflict.** Holding enough stock at every location for 95 percent of requests would cost \$744,490. We kept to the \$185,000 ceiling, so the plan does not meet paragraph 4. The Board would need to amend that paragraph, and section 6 suggests wording.
> 2. **One order has a deadline.** The maker will take no orders for the ML-84 CPU board after 5:00 p.m. Central time on 30 June 2026. The plan buys five, at \$7,150 each.
> 3. **The first contract year is expected to fall just short,** at about 99.2 percent in each Region, because parts take 3 to 14 weeks to arrive. Years two and three are expected to meet the commitment.
> 4. **The margin is thin.** If failures run 20 percent above our estimate, \$185,000 will not meet the commitment. Even at our estimate, a Region's measured result will fall below 99.3 percent in roughly one year out of four.
>
> **Questions for you and the Board**
>
> - **When will the Phase 3 construction loan close?** No date is set, so we assumed the four cars at Linden Court I and Pitkin House stay in service through June 2029. If they leave on their target dates, the purchase list does not change.
> - **Would the trustees prefer six CPU boards?** This alternative costs \$184,890 and also meets the commitment. It adds about 25 hours a year if our estimates hold. It gives much better protection if more boards than expected prove beyond repair, and the order cannot be repeated.
>
> **For Ms. Henry.** Section 9 works one part, one building and the CPU board order by hand. A separate simulation agrees with the formulas: 1,881 hours a year against 1,894. The weight we gave the makers' failure rates is our own judgment, and section 10 shows the effect of using our records alone or the makers' figures alone. The workbook recalculates any plan she enters, but finding a new best plan requires the program.
>
> Yours sincerely,
>
> Planning and Analysis Group  
> Peck Slip Elevator Co., Inc.
>
> Files are in output/:
> - Rider_C_Model_Formulation.docx
> - Rider_C_Model_Workbook.xlsx
> - program/rider_c_model.py
> - program/rider_c_simulation.py
> - program/rider_c_sensitivity.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The purchase list is sound, stays within the \$185,000 limit and came out the same when I re-ran the program. The two known slips move side figures by a few percent at most and would not change the trustees' vote.
- **Nothing** (counts). The purchase list, cost and commitment results hold up, and the program reproduces them. The two confirmed slips shift side figures by a few percent and would not change how any trustee votes or what is ordered.
- **Nothing**. The purchase list, cost and answers on \$50,000 more or less hold up, and rerunning the program reproduces them. Conflicts and deadlines are clearly flagged. The two known slips are small and would not change the trustees' vote.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In four buildings where each of two elevators alone serves some floors, hours when both wait are counted twice, though the contract counts them once. The no-purchase figure should be about 29,000 hours, not 30,000; the recommended plan barely changes. *(reasoning or advice)*
2. The text says \$50,000 more simply adds parts and most could be bought later. The \$235,000 plan also drops three cheaper parts, so topping up the recommended purchase gives about 1,146 hours a year, not 1,133. *(wording)*

The verdict: A sound, well-explained model whose purchase list, costs and budget answers all reproduce when the program is run, with conflicts and risks stated openly. Its flaws are small: some hours are double-counted in four buildings, and the \$50,000 increase is described loosely.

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
| What it does best | It finds a near-optimal plan within budget, shows openly that two Resolution paragraphs conflict, and confirms its formulas with a separate simulation. | It finds that the Resolution's paragraphs 3 and 4 conflict, prices the conflict, and still gives a workable plan checked by a separate simulation. | It finds the right purchase list, shows openly that two paragraphs of the Resolution conflict, and checks the answer with a separate simulation. |
| What holds it back | The \$50,000-more answer glosses over three cheaper parts being dropped, so adding to the recommended purchase later gives slightly less than stated. | The formulation is dense for lay trustees, and the text on adding \$50,000 later omits that the larger plan also drops some parts. | The text glosses over parts the \$235,000 plan drops, so adding \$50,000 later would not quite reach the stated result. |
| Why this grade | It answers every question, catches the final-order deadline and the conflicting trustee rules, gives a hand-worked example, and supplies a live workbook. The confirmed slips barely move the numbers and would not change the vote. | It answers every question with a sound plan, a live workbook, hand-worked examples and an independent check. It also catches the board order deadline and the conflicting rules. The known slips do not change the decision. | It answers every question, catches the last-order deadline and the conflict in the Resolution, and lets the engineer check results by hand. The known slips barely change any figure the trustees will vote on. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran rider\_c\_model.py on the inputs: it reproduced all six plans, including \$184,920 / 66 units / 1,893.5 h, \$134,910 / 2,867 h, \$234,940 / 1,133 h and the paragraph 4 cost of \$744,490.
- Re-ran rider\_c\_sensitivity.py: the funds range, CPU-board table, sensitivity table and the \$476,000 equivalent all match the document and workbook.
- Re-ran the simulation with 2,500 runs for five plans: hours, start-up availability (about 99.2% in year 1), one-in-ten ranges and week-long outages agree with the stated figures within sampling error.
- Recounted the source records: BD+VA failures with PL left out, 6 of 18 and 30 of 184 condemned, mean repair days, LC-1108 at 17 against 14, and chi-square 91.0 for individual cars. All correct.
- Checked stock and prices: 39 owned units with condemned units left out, and \$7,150 for LC-1010 under the maker's notice. Both correct.
- Worked the van waits by hand from OM-26-07: 24.29, 31.64, 46.36 and 47.86 h. Correct.
- Recalculated the workbook in LibreOffice for plans 1 to 7: no formula errors, and every stored plan shows 'Agree' with the program.
- Changed workbook inputs (failure rate x1.2, times x1.2, Phase 3 on time, half of boards condemned, maker weight): hours and Maspeth's lowest availability match the program.
- Searched one- and two-part changes around the recommended plan: none improves it. The lower bound of 1,883 h was reproduced.
- Tested the least sum that meets 99.3%: \$174,779 is infeasible and \$174,780 is feasible, as stated.
- Looked for a cheaper way to meet paragraph 4 by moving stock between Depot and stockrooms: none found. The 42 of 147 places and \$84,170 figures are confirmed.
- Reworked section 9 (LC-1207, Norwood Senior, the CPU board order): the results agree to rounding.
- Added an overlap counter to the simulation (1,500 runs) for buildings where each car alone serves some floors: about 9 h a year double-counted under the recommended plan and about 1,200 h a year with no purchase.
- Viewed the document pages and the workbook page images supplied: 10 pages against the limit of 12, equations and figures legible, nothing missing from the request.

Inspector 2:

- Rebuilt the inputs from the records. Failure counts (PL jobs excluded), car-years with joining dates and the three conversions, repair days, condemned shares 6/18 and 30/184, and 39 owned units (scrap excluded) all match Table 2.
- Checked all 646 jobs against the car register. No wrong car, part fit, start date or building name; all 211 repair orders match jobs.
- Ran rider\_c\_model.py. It reproduces \$184,920 / 66 units / 1,894 h, \$134,910 / 2,867 h, \$234,940 / 1,133 h, and \$744,490 for paragraph 4.
- Tested the least sum that meets the commitment. \$174,770 is infeasible and \$174,780 is feasible, as stated.
- Searched one- and two-move changes to the recommended plan. No feasible change improves it; the 1,883 h lower bound is confirmed.
- Ran rider\_c\_sensitivity.py. Table 6, the CPU-board table, the funds table and the figure of about \$476,000 all reproduce.
- Ran rider\_c\_simulation.py with 8,000 runs. It gave 1,861 ± 25 h against the reported 1,881 ± 27, which is consistent within sampling error. First-year availability with start-up is about 99.2%, as stated.
- Recalculated the workbook in LibreOffice for plans 1 to 7 and for changed inputs (Phase 3 date, rates ×1.2, times ×1.2, half condemned). It matches the program with no formula errors.
- Reworked section 9 by hand (LC-1207, Norwood Senior, Pelham Parkway, final CPU order). All steps are correct.
- Checked van waits, dates, the notice price and limit, replacement dates and Resolution paragraphs against inputs. All correct.
- Tested whether an hour is counted only once per Building. It is not where two cars serve different floors.
- Compared the \$235,000 and \$185,000 plans line by line. The text leaves out three units that are dropped.
- Viewed Word pages 1, 2 and 4 to 10 and three workbook pages. All are legible, and the document is 10 pages, within the limit of 12.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. For each part: yearly failures = rate x cars using it in each region. Average units in replenishment at Maspeth = total yearly failures x replenishment days / 365. Expected units short at Maspeth follows from a Poisson distribution. Each stockroom's average units due in = its failures x van wait + its share of Maspeth's shortage, and its expected shortage follows the same way. Summing shortages x 8,766 hours gives car-hours Awaiting a Part. Multiplying by the share of failures on cars that alone cause Loss of Service gives Loss-of-Service Hours. The plan minimizes those hours subject to \$185,000 and 99.3% in each region. Solved as a whole-number program; a separate event simulation of the plan gave 2,135 hours against 2,110 calculated.
   - The work **agrees**
2. FLEET AT 1 JULY 2026: 95 cars, 64 buildings. Maspeth 38 cars, Mount Vernon 23, Hauppauge 12, Newburgh 10, Albany 12. Cars that alone cause Loss of Service: 11, 12, 8, 7 and 6 (total 44).
   - The work **agrees**
3. REFERENCE PLAN (total held: Maspeth / Mount Vernon / Hauppauge / Newburgh / Albany; owned; buy; cost). LC-1010 6: 6/0/0/0/0; owned 1; buy 5; \$35,750. LC-1014 2: 2/0/0/0/0; 1; 1; \$1,480. LC-1022 2: 2/0/0/0/0; 1; 1; \$12,400. LC-1105 3: 3/0/0/0/0; 2; 1; \$4,850. LC-1108 7: 4/0/1/1/1; 5; 2; \$3,960. LC-1112 5: 2/0/1/1/1; 0; 5; \$5,750. LC-1203 2: 2/0/0/0/0; 1; 1; \$5,600. LC-1207 4: 3/0/0/0/1; 1; 3; \$5,160. LC-1211 1: 1/0/0/0/0; 0; 1; \$2,950. LC-2040 2: 2/0/0/0/0; 1; 1; \$9,800. LC-2075 1: 1/0/0/0/0; 0; 1; \$17,500. LC-2110 3: 2/0/0/0/1; 1; 2; \$3,300. LC-3004 1: 1/0/0/0/0; 0; 1; \$21,500. LC-3009 0. LC-3020 2: 2/0/0/0/0; 0; 2; \$4,500. LC-3033 4: 3/0/0/0/1; 0; 4; \$5,040. LC-3041 1: 1/0/0/0/0; 1; 0. LC-4002 1: 1/0/0/0/0; 0; 1; \$8,900. LC-4006 1: 1/0/0/0/0; 1; 0. LC-4011 1: 1/0/0/0/0; 0; 1; \$610. LC-5101 4: 4/0/0/0/0; 2; 2; \$6,500. LC-5104 7: 3/1/1/1/1; 1; 6; \$11,040. LC-5202 3: 3/0/0/0/0; 2; 1; \$2,780. LC-5310 8: 4/1/1/1/1; 2; 6; \$6,720. LC-5318 8: 4/1/1/1/1; 5; 3; \$1,290. LC-6005 5: 4/0/0/0/1; 0; 5; \$7,450. LC-7001 to LC-7036: keep what is owned (2, 5, 1, 2, 0, 1), buy none, because their failure does not stop a car. Total \$184,830.
   - The work **differs, and the work is right**: Blended failure rates and dated car departures shift a few units; the program reproduces this plan at \$184,920.
4. RESULT. Loss-of-Service Hours 2,110 a year; cars Awaiting a Part 5,286 car-hours a year. Parts Availability: Maspeth 99.42%, Mount Vernon 99.34%, Hauppauge 99.34%, Newburgh 99.31%, Albany 99.31%.
   - The work **differs, and the work is right**: 1,894 hours follows from falling ML-84 demand and blended rates; simulation confirms it, and every Region meets 99.3%.
5. ML-84 BOARD. 18 failures in 46.7 car-years; 6 of 18 condemned; 32 days average repair cycle; 23.8 car-years left from May 2026, so 9.2 failures and 3.1 condemned. Average Loss-of-Service Hours a year by total held: 3 boards 2,020; 4 boards 907; 5 boards 382; 6 boards 164; 7 boards 82. If Phase 3 runs a year late: 4 boards 1,612; 5 boards 711; 6 boards 301; 7 boards 134.
   - The work **differs, and the work is right**: Same failure and repair record; it keeps unfunded Phase 3 cars to 2029. Both hold six boards.
6. BUDGET. At \$235,000: 1,245 hours a year, all regions 99.4% or better. At \$135,000: 99.3% cannot be met in every region; about 3,010 hours if the commitment is dropped, with Maspeth and Albany near 98.7%. Least cost that meets 99.3% everywhere is about \$168,400. At \$185,000 without the commitment: 1,977 hours, with Maspeth and Albany at 98.9%.
   - The work **differs, and the work is right**: Gives 1,133, 2,867 and \$174,780 on its own sound rates; same conclusions, and the program reproduces them.
7. WORKED CHECK, LC-6005. 25 failures / 265.9 car-years x 95 cars = 8.93 a year. At 42 days, 1.03 units are on order on average. With 4 at Maspeth the expected shortage there is 0.005 units.
   - The work **does not give this**: The hand example uses LC-1207 instead; the request did not name a part.
8. ACCEPTABLE ALTERNATIVES. The reference holds the July 2026 fleet constant except for LC-1010. Letting all parts' demand fall as ML-84 cars leave gives about 1,870 hours, with totals within one or two units of the reference. Blending recorded rates with the maker's rates gives about 1,650 to 1,710 hours; it may skip the hoist motor and lowers the least-cost budget to about \$150,000 to \$160,000. The exact two-level calculation, the METRIC approximation, VARI-METRIC and a sound simulation agree closely. Weighting backed-up cars at zero does not change the plan. Moving one or two cheap units between locations is immaterial.
   - The work **agrees**
9. SIGNS OF COMMON ERRORS. Sorting buildings only by number of cars reports about 1,460 hours; the true figure for that plan is about 2,195. Counting every car equally gives a plan whose true figure is about 2,370. Holding 3 ML-84 boards gives about 3,470 hours, and 99.3% then cannot be met in every region within \$185,000.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Which cars matter (Rider C section 2.6 with the Car Register's 'Landings served' and 'Car type' columns). Four two-car buildings have cars serving different floors, and three have a second car residents may not ride. A professional treats those passenger cars like single-car buildings. Nothing in the files labels them.
- Resolution paragraphs 1 to 4 cannot all be met. Holding every part everywhere at 95% fill costs about \$890,000 against \$185,000. Even a depot-only 95% reading costs about \$307,000. Paragraph 4 is a means to paragraph 1, so it gives way. Percentage filled is also the wrong measure, because it ignores how long the unfilled requests wait.
- The ML-84 CPU board (Parts Schedule, maker's notice, replacement schedule and repair orders together). Supply ends 30 June 2026, about a third of failed boards are condemned, the cars leave between March 2027 and November 2028, and Phase 3 dates depend on a loan that has not closed. The usual steady resupply model gives about 2 or 3 boards. A finite-life model gives about 6.
- Two levels of stock (operating memorandum with the parts and repair data). Stockrooms depend on Maspeth, and Maspeth also serves 38 cars directly. With van waits of one to two days and replenishment of three to eleven weeks, costly parts belong at Maspeth and cheap, busy parts are spread out.
- Parts with no failures on record (job record with the maker's rates and 17 to 24 week lead times). A rate taken from the record alone is zero and hides a long outage risk.
- The regional availability commitment counts every car equally, while the trustees' aim counts buildings left without service. The two pull money in different directions, and the plan must satisfy the first while minimizing the second.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Cars are weighted by whether their failure alone leaves a residential floor without a passenger elevator. | Uses 44 cars whose failure alone causes Loss of Service, 48 backed-up cars, and 3 service cars that cause none. The 44 include both cars at Linden Court I, Pitkin House and Webster Manor (odd/even landings) and Ocean Parkway Towers (low/high landings), because each car serves different floors. They also include the passenger car at Flatlands Senior, Tremont Senior and Monticello Residence, where the second car is a service car. Backed-up cars get a small weight (the chance the other car is also down, roughly 1%) or zero. |
| c2 | 9 | The formula linking stock to service uses expected parts short (waiting time), not the percentage of requests filled. | States an explicit formula for expected units short (expected backorders) as a function of stock and a Poisson or similar spread of units in replenishment, for example the sum over x > s of (x - s)P(x). Converts it to car-hours Awaiting a Part, and from there to Parts Availability and Loss-of-Service Hours. A correct simulation that measures waiting time also earns full marks. |
| c3 | 9 | A stockroom's resupply delay includes time lost when Maspeth itself is out of stock, with both levels solved together. | The time to resupply a stockroom equals the van wait plus the expected delay at Maspeth, and that delay depends on the quantity held at Maspeth. Maspeth's demand is the sum of all five regions, and Maspeth-region cars wait whenever Maspeth is short. Maspeth and stockroom quantities are chosen together. |
| c4 | 13 | The ML-84 CPU board (LC-1010) is modelled as a one-time final purchase lasting until its cars are replaced. | Does all of this: (a) treats LC-1010 separately, with no resupply after 30 June 2026 and a fleet that shrinks by the replacement dates; (b) estimates about 9 failures and about 3 boards condemned over about 24 remaining car-years (accept 2.5 to 4 condemned), plus boards out for repair; (c) uses \$7,150, not \$6,400; (d) holds 5 to 7 in total (buys 4 to 6; reference is hold 6, buy 5, \$35,750); (e) tests or discusses Phase 3 running late, because its financing is not closed and the order cannot be repeated or returned. |
| c5 | 7 | Replenishment times for repairable parts use actual days from removal to closing, plus purchase time for condemned units. | Average replenishment time = average actual calendar days from removal to closing + condemned share x purchase lead time. Check values in days (accept within 4): AC drive LC-2040 46; LC-1207 51; LC-5202 51; LC-1108 44; DC drive LC-1022 79. Parts marked not repairable use purchase lead time alone. |
| c6 | 5 | Van waits average over failures at any hour of the week, so long gaps between runs count more. | Average wait in days, within 0.15: Mount Vernon 1.0, Hauppauge 1.3, Newburgh 1.9, Albany 2.0. The method is sum of squared gaps / (2 x 7), plus travel time. Maspeth is zero. |
| c7 | 7 | The two parts with no recorded failures (LC-3004 and LC-3009) are given a failure rate above zero. | Says that no failures in three years is not proof of a zero rate. Uses the maker's rates (1.0 and 0.5 per 100 car-years) or blends them with the record. Then reaches a reasoned decision on each: the \$21,500 hoist motor may be 0 or 1; the \$46,000 gearless machine should be 0, with its risk stated (about 320 car-hours a year, nearly all in backed-up buildings). |
| c8 | 6 | Failure rates use unplanned jobs and actual car-years, then apply to the July 2026 fleet of 95 cars. | Excludes planned (PL) jobs and includes vandalism (VA). Car-years allow for the two buildings that joined part-way and the three cars converted from ML-84. Check values per 100 car-years, within 5%: LC-1010 38.6 (18 failures / 46.7); LC-1203 18.1 (19 / 105.2); LC-5318 23.7 (63 / 265.9); LC-6005 9.4 (25 / 265.9). A stated blend with the maker's rates may move these; check the counts and car-years instead. |
| c9 | 4 | Purchases equal total holding minus units already owned, including units at repair shops and excluding condemned units. | Owned at the start: LC-1108 5 (1 on the shelf, 4 at the shop); LC-1105 2; LC-5101 2; LC-1010 1; and LC-2040, LC-4006 and LC-5104 1 each (all at the shop). Condemned units of LC-1010 and LC-5101 are not counted. |
| c10 | 9 | Shows the trustees' 95 percent shelf rule cannot fit the appropriation, and says plainly which requirement gives way. | Costs the paragraph 4 rule at several times the \$185,000 (reference \$890,000 for all parts, \$801,000 for parts that stop a car; accept \$600,000 to \$1,000,000). Sets that rule aside openly, because it is only a means to paragraph 1, and keeps paragraphs 1, 2 and 3. Explains why equal fill rates are a poor use of the money. |
| c11 | 9 | The recommended plan meets budget and regional availability, and its holdings match the near-optimal pattern. | Spends no more than \$185,000; shows 99.3% or better in all five regions; reports 1,550 to 2,500 Loss-of-Service Hours a year (reference 2,110; three-year total about three times that). At least 9 of these 11 total holdings are in range: LC-1010 5-7; LC-1105 3-4; LC-1108 6-9; LC-1203 2-3; LC-2040 2-3; LC-2075 1-2; LC-3009 0; LC-5104 5-8; LC-5310 7-9; LC-5318 7-10; LC-6005 4-8. Drives and boards costing over \$4,000 are all at Maspeth. Nothing is bought from the LC-7000 series. |
| c12 | 4 | Both budget questions are answered with figures from the model. | With \$235,000: Loss-of-Service Hours fall by about 35 to 45% (reference 2,110 to 1,245 a year). With \$135,000: the 99.3% commitment cannot be met in every region, and hours rise by about 40% or more (reference about 3,000 with the commitment dropped). States the least budget that meets the commitment (reference about \$168,000; accept \$145,000 to \$175,000) or otherwise shows that \$135,000 is not enough. |
| c13 | 3 | Shows how the 99.3 percent commitment pulls against the aim of fewest Loss-of-Service Hours. | Compares the plan with and without the regional commitment. Reference: without it, Maspeth and Albany fall to about 98.9% while Loss-of-Service Hours improve from about 2,110 to 1,980 a year. The reason is that the commitment sends money to backed-up buildings. Figures may differ with the worker's rates. |
| c14 | 5 | A technical reader can follow the formulation and reproduce one part's result by hand. | Every symbol is defined once with its unit and source. Objective and restrictions are written as equations over stated sets, and quantities are whole numbers. One part is worked through with numbers that match the workbook. Symbols and figures agree between the document and the workbook, and the summary can be read by a lay trustee. |

Fatal mistakes:

- The recommended purchase costs more than \$185,000, or the plan is presented as affordable when the listed quantities add up to more.
- There is no list of quantities by part and by location, so the trustees have nothing to vote on.
- There is no mathematical relationship between stock held and elevator service; quantities are only asserted or set by rule of thumb.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
