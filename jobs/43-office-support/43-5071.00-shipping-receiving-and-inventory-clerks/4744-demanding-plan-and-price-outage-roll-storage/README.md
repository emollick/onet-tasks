# Plan and price outage roll storage

[All jobs](../../../README.md) › [Office support](../../README.md) › [Shipping, Receiving, and Inventory Clerks](../README.md) › demanding assignment for O\*NET task 4744

> **O\*NET task:** Compute amounts, such as space available, shipping, storage, or demurrage charges, using computer or price list.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out whether a paper mill's rolls fit in two warehouses each day, when to unload its railcars, and what the whole job will cost. |
|:---|:---|
| Employer (invented) | Long Tom Growers Cooperative, Public Warehousing Division (about 900 employees), Eugene, OR |
| To hand over | Excel workbook and a letter of up to two pages (Word or PDF) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 24) |
| Left for a person after the AI | **45 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistake: 35 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 2 hours 20 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tiffany Lucas, Outage Planning, Hayden Bridge Paperboard, Springfield  
> **To:** Storage Desk, Long Tom Growers Cooperative, Eugene (storage@longtomgrowers.coop)  
> **Date:** Thursday, April 16, 2026, 11:52 AM  
> **Subject:** Our rolls at your place during the May outage, need plan and number by Monday
>
> Hi,
>
> Sorry, this is quick. I'm between two shutdown meetings.
>
> The machine goes down May 9 and you're holding our board through it. Attached are our roll plan (Rev C), the car list from our Kelso mill and our roll handling standard. You should have the rest on your side: the agreement, your rates, the railroad tariff, building drawings, the lane report and whatever Reggie Edwards has told you about the floor.
>
> What I need back:
>
> 1. Does it fit? Day by day, for each building, from the first truck on April 27 to the last call-off on June 12. If it doesn't all fit, tell me what you'd do with the rest.
>
> 2. What will it cost us? Everything you'll bill, by month, with the working shown. Wei Sorensen is raising one PO for the whole job and does not want to amend it, so tell me what number to put on it.
>
> 3. When does each Kelso car get unloaded? Adam Robinson on our rail desk wants zero demurrage, full stop. Wei wants the lowest total. If those turn out to be two different plans, price both and tell me which one you'd go with.
>
> 4. Kelso can push any car back by up to a week, to a regular switch day, if I tell them by Friday the 24th. Which cars are worth pushing, to what date, and what does that save? Do this on top of the plan with the cars as ordered. The shuttle loads and the box plant call-offs are locked, so please don't move those.
>
> Please send an Excel workbook that Wei can follow line by line, and a letter of no more than two pages, Word or PDF. The letter goes to Angela Simpson, our mill manager. She'll read that and nothing else, and she'll decide from it.
>
> Monday the 20th, end of day, please. I'm in meetings until then and won't be able to answer questions, so if you have to assume something, say what it was.
>
> Thanks,  
> Tiffany

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CWRR\_tariff\_6004-C\_demurrage.pdf](inputs/CWRR_tariff_6004-C_demurrage.pdf) · PDF, 3 KB
- [Edwards\_floor\_rules\_2026-04-15.eml](inputs/Edwards_floor_rules_2026-04-15.eml) · email, 2 KB
- [HBP\_Kelso\_car\_list.csv](inputs/HBP_Kelso_car_list.csv) · CSV table, 1 KB
- [HBP\_outage\_roll\_plan\_RevC.xlsx](inputs/HBP_outage_roll_plan_RevC.xlsx) · Excel workbook, 18 KB
- [HBP\_roll\_handling\_standard.pdf](inputs/HBP_roll_handling_standard.pdf) · PDF, 3 KB
- [LTG\_HBP\_storage\_agreement.docx](inputs/LTG_HBP_storage_agreement.docx) · Word document, 37 KB
- [LTG\_W3\_W5\_building\_drawings.pdf](inputs/LTG_W3_W5_building_drawings.pdf) · PDF, 7 KB
- [LTG\_lane\_occupancy\_2026-04-15.xlsx](inputs/LTG_lane_occupancy_2026-04-15.xlsx) · Excel workbook, 9 KB
- [LTG\_rate\_schedule\_14.pdf](inputs/LTG_rate_schedule_14.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Hayden\_Bridge\_outage\_storage\_plan.xlsx](output/Hayden_Bridge_outage_storage_plan.xlsx) · Excel workbook, 184 KB
- [Letter\_to\_Angela\_Simpson.docx](output/Letter_to_Angela_Simpson.docx) · Word document, 38 KB

Letter\_to\_Angela\_Simpson.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Angela_Simpson.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_to_Angela_Simpson.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tiffany,
>
> I've attached the workbook for Wei and a two-page letter for Angela.
>
> **1. Does it fit?** Not all of it. With the cars as ordered, both Eugene buildings are full at close from May 8 through May 12, and 41 rolls go to our Junction City building. With 12 cars pushed, they are full only on May 8 and 27 rolls go. The rolls come back straight onto the box plant trucks, and no call-off runs short.
>
> **2. What will it cost?** Put **\$71,500** on the PO. That is the as-ordered total plus about \$3,600 for trouble, and we bill only what is used.
>
> | | 12 cars pushed (recommended) | As ordered, lowest total | As ordered, zero demurrage |
> |---|---|---|---|
> | April | \$13,245.83 | \$13,245.83 | \$13,245.83 |
> | May | \$45,648.66 | \$49,526.99 | \$51,059.42 |
> | June | \$5,105.76 | \$5,105.76 | \$6,096.84 |
> | **Total** | **\$64,000.25** | **\$67,878.58** | **\$70,402.09** |
> | Demurrage in the total | \$0 | \$1,540 | \$0 |
>
> **3. Adam or Wei?** With the cars as ordered, those are two different plans, and zero demurrage costs \$2,523.51 more. I'd go with Wei's. The unloading date for every car is on the Cars sheet.
>
> **4. Which cars should be pushed?** Push every car except lines 13 and 14. That saves \$3,878.33 and gives Adam and Wei both what they want.
> - **New dates:** lines 1 to 11 move back exactly one week, and line 12 moves from May 18 to May 22.
> - **If Kelso will move only a few:** lines 1, 2, 3, 4 and 8 save \$3,093 of that.
>
> **What I need from you**
> - **By Friday the 24th:** tell Kelso which cars to push.
> - **Call-offs for 22 rolls of 69L-62:** Rev C brings in 66 and calls off 44. The call-off sheet says it runs to June 12 but stops at June 10, so I think two loads are missing. The rolls must be out by June 26.
>
> **What I assumed**
> - **Sprinkler clearance:** our drawings give no figure, so I used the usual fire code ones, 36 inches in Warehouse 3 and 18 in Warehouse 5. The 26M-72 stacked three high in Warehouse 5 has no margin. Our crew needs to measure before the first truck.
> - **Storage:** rolls received by the 15th pay a full month, and later ones pay half.
> - **Seed:** the seed now in our lanes ships on the dates in our lane report.
> - **Pushed cars:** Kelso charges nothing to push a car.
>
> The other assumptions are on their own sheet. The letter is signed "Storage Desk" with no name, so add one if Angela should have a contact.
>
> Files are in output/:
> - Hayden_Bridge_outage_storage_plan.xlsx
> - Letter_to_Angela_Simpson.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four questions are answered, the bills trace line by line, and assumptions are stated. The known errors are small against \$64,000, stay inside the \$71,500 order, and would not change the main decisions.
- **Nothing** (the middle answer). All four questions are answered, and the bill, daily counts and car dates hold together. The understated delay cost and a missed \$81 saving would not change the cars to move or the \$71,500 order.
- **20 minutes**. The plan, bill, order amount and car dates hold up and can be acted on. But the manager decides from the letter alone, and it understates one delay risk about fivefold, enough to wipe out the gain from moving the last seven cars.
  - Correct the cost of a lost unloading day in the letter and the workbook's Pushes note: about \$785 to \$925, or \$1,430 on the Friday, unless known well ahead. (20 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Rework the car schedule for each lost day, with and without warning, then correct the costs in the letter and the workbook's Pushes sheet, saying two cars get stuck.
- **45 minutes** (counts). Re-work the May 18 week for each lost day without warning, counting both delayed cars' railroad charges, then correct the figures in the letter and the workbook's Pushes sheet.
- **45 minutes**. Re-work the railcar schedule for each unloading day lost without warning, recalculate the railroad's late charges, and correct the costs in the letter and the workbook's Pushes sheet note.

### Confirmed mistakes

Mistakes that matter:

1. The letter tells the mill manager that losing an unloading day in the week of May 18 costs about \$165, or up to \$810 on Friday. Without advance warning it costs about \$785 to \$925, or \$1,430 on Friday, when two cars get stuck. *(fact or figure)*

Slips that would do no harm:

1. The workbook says stacking one roll type two high instead of three in Warehouse 5 would add about \$161 or \$127. Re-planned over the whole job, it adds about \$520 either way. That still fits inside the purchase order number. *(fact or figure)*
2. The workbook says moving car 14 saves nothing and calls its plan the lowest cost. Pushing that car to May 29 and unloading it June 1 saves about \$81 more, because it skips May storage. *(reasoning or advice)*

The verdict: A strong, usable plan: the floor fit, the three priced options, the purchase order number and the railcar dates all hold up. Its one serious fault is that the manager's letter badly understates what a lost unloading day would cost under the recommended plan.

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
| What it does best | It catches the hidden floor, sprinkler, treated-seed, track and demurrage limits and turns them into three fully priced, day-by-day plans with a clear recommendation. | It catches the hidden limits (floor load, treated seed, track space, sprinkler clearance) and turns them into a fully priced, day-by-day plan with clear decisions. | It prices three full plans line by line and shows that moving 12 cars ends demurrage and gives the lowest bill of the three. |
| What holds it back | The letter understates what a lost unloading day costs in the tight week of May 18, so the manager sees too small a risk. | The letter understates what a lost unloading day costs in the week of May 18, quoting about \$165 when it is nearer \$785 to \$925. | The letter understates what a lost unloading day in the week of May 18 would cost if it comes without warning. |
| Why this grade | All four questions get usable answers, with bills traceable line by line and a purchase order number that holds. Most clerks would miss some storage limits or a cheaper schedule. The understated delay risk changes no decision. | All four questions get clear, usable answers, with a sound purchase order number and traceable bills. The understated delay cost is a real slip, but it changes neither the recommendation nor the budget. Few working professionals would plan this thoroughly. | All four questions get usable answers, with traceable billing, a safe purchase order number and a clear letter. It also catches 22 rolls with no ship date. The understated delay cost is a side risk that the order's allowance covers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt roll weights, stack heights, floor loads and rolls per lane from Rev C, QS-118 and drawings W-101/W-102: all match the Stacking sheet
- Rebuilt lane availability by day, including the 25 ft treated-seed buffer, two-lot lanes, HOLD lanes and next-day sweep: matches the Lanes and Fit sheets
- Compared Moves with Rev C: 903 shuttle rolls, 416 car rolls and 1,297 call-off rolls match load by load in all three plans
- Re-simulated the floor from Moves for all three plans: no lane overruns and no negative stock; W5 is empty May 29; Junction City peaks at 41, 89 and 27 rolls
- Built my own integer optimiser for cars, track, lanes and overflow. Plan A \$67,878.59, Plan B \$70,402.10 and Plan C \$64,000.26 are proven optimal and match the submission to the cent or so
- Let every car slip by any allowed amount: the best total is still \$64,000.26, so the 12-car push list is right
- Re-solved single-car savings for lines 1 to 12 and the two-, three-, four- and five-car steps: all match the Pushes sheet
- Re-solved the PO allowance cases: two lanes lost is +\$3,414.14 and seed three days late is +\$3,113.79; both match
- Checked demurrage, free days, hold-yard time and the three-car track limit for every car in all plans: correct
- Checked the billing rules (split month, 1,500-ton handling tier, Items 230, 240, 245, 340): correct
- Tested the letter's 'lost day' costs for the week of May 18: wrong, see mistakes
- Tested the cost of stacking 26M-72 two high in W5: understated, see mistakes
- Read both letter pages and the Summary, Bill Plan A, Cars, Pushes and Fit A page images: legible, and they agree with the workbook

Inspector 2:

- Rebuilt roll weights, stack heights, floor loads and rolls per lane from the roll plan, QS-118 and drawings W-101/W-102: all 12 items match the Stacking sheet.
- Rebuilt lane availability (holds, keep-clear lanes, split lanes, next-working-day rule, 25 ft from treated seed): matches the Lanes sheet and the free-lane counts every day.
- Replayed every line on Moves for Plans A, B and C: shuttle loads and call-offs match Rev C exactly, stock never goes negative, lanes are never exceeded, and W3, W5 and Junction City counts match the Fit sheets every day.
- Recomputed the bill (split-month storage, 1,500-ton handling tier, Items 230, 240, 245, 340 and 370): \$67,878.58, \$70,402.09 and \$64,000.25 are right.
- Solved each plan independently as a least-cost integer model, with the three-car track limit in the Plan A run: the variable costs agree with the submitted Plans A, B and C to the cent, so the lowest-cost claims hold.
- Checked demurrage car by car against tariff CWRR 6004-C: \$1,540 in Plan A and \$0 in Plans B and C are right. Switch days and Memorial Day are handled correctly.
- Re-solved the single-car savings for lines 1, 2, 3, 4, 5, 8, 11 and 12 and the five-car package (\$3,093): all match.
- Re-solved the PO allowance cases (two lanes lost \$3,414.14, seed three days late \$3,113.79) and the 26M-72 two-high case (\$161): all match.
- Tested the 'lost day' risk figures for the week of May 18 by removing one day from Plan C and re-optimising the rest of the unloading: they do not hold. See the mistake reported.
- Read the letter page images: two pages, readable, and the figures agree with the workbook. The 22 uncalled rolls of 69L-62 are correctly flagged.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS BUILT<br>1. Roll weights. "42#" means 42 lb per 1,000 sq ft. Weight = basis weight x width in ft x lineal ft / 1,000. Pounds per roll: 35L-87 5,557; 35L-72 4,599; 42L-98 6,243; 42L-87 5,542; 42L-72 4,586; 42L-62 3,949; 56L-87 5,643; 69L-62 4,064; 26M-98 5,138; 26M-87 4,562; 26M-72 3,775; 33M-53 2,813.<br>2. Rolls per lane. A 58 in roll plus a 2 in gap is 5 ft, so a W3 lane is 10 stacks deep and a W5 lane 8. Rolls per lane, W3 / W5: 35L-87 30/16; 35L-72 30/16; 42L-98 20/16; 42L-87 30/16; 42L-72 30/16; 42L-62 40/24; 56L-87 30/16; 69L-62 40/24; 26M-98 20/16; 26M-87 30/16; 26M-72 30/24; 33M-53 40/32. The 98 in rolls, 26M-72 and 33M-53 lose least in W5, so they belong there first, and 87 in rolls belong in W3.<br>3. Track. 240 ft usable / 67 ft 11 in per car = 3 cars. Further cars wait in the yard, with the demurrage clock running.<br>4. The tight day is Friday May 8: 22 + 12 = 34 lanes. Stock from trucks alone that day (903 rolls): 42L-87 120, 42L-62 65, 42L-98 84, 42L-72 78, 69L-62 66, 56L-87 40, 35L-87 88, 35L-72 54, 26M-87 90, 26M-72 99, 26M-98 63, 33M-53 56. The least overflow possible at close on May 8 is: no cars unloaded 46.5 tons; car 1 only 85.0 tons; cars 1 to 3 194.6 tons; cars 1 to 5 320.1 tons. A plan showing less than this for its cars does not fit. Overflow costs \$35.00 a ton, out and back. The cheap way is to send the odd rolls that would open another lane.
   - The work **agrees**
2. LEAST-COST PLAN, CARS AS ORDERED (found with an optimizer, proved lowest): \$67,878.59<br>Unload dates, cars 1 to 14: May 6, 11, 11, 14, 12, 13, 13, 18, 15, 15, 19, 20, 22, 27. Demurrage \$1,540: cars 2 and 3 three days each (\$420 each), car 4 two days (\$280), car 8 three days (\$420). Overflow 41 rolls, 85.0 tons: 56L-87 10, 26M-98 7, 33M-53 16, 26M-72 3, 42L-72 2, 69L-62 2, 42L-62 1. Cost \$2,974.62.<br>One layout that works on May 8 (lanes). W3: 35L-87 4, 35L-72 2, 42L-98 1, 42L-87 4, 42L-72 2, 42L-62 1, 56L-87 1, 69L-62 1, 26M-98 2, 26M-87 3, 33M-53 1 = 22. W5: 42L-98 4, 42L-72 1, 42L-62 1, 69L-62 1, 26M-98 1, 26M-72 4 = 12.<br>Charges by month before overflow and demurrage: April \$13,140.16 (handling 10,539.60, check-in 408.50, storage 2,192.06). May \$45,118.05 (handling 25,872.25, railcar unloading 3,120.81, check-in 703.00, storage 4,384.12 + 9,272.46 + 985.41, bills of lading 780.00). June \$5,105.76 (storage 4,775.76, bills of lading 330.00). Total \$63,363.97. Add demurrage \$1,540 in May and overflow \$2,974.62, mostly in May with roughly \$300 in June for the last returns.<br>Many other car orders, item choices and layouts come within a few hundred dollars and are equally acceptable.
   - The work **agrees**
3. ZERO-DEMURRAGE PLAN (proved lowest): \$70,402.10<br>Unload dates: May 6, 8, 8, 12, 12, 13, 13, 14, 15, 15, 18, 20, 22, 27. Overflow 194.6 tons, \$6,810.48. Other charges \$63,591.62. It costs \$2,523.51 more than the least-cost plan.
   - The work **agrees**
4. PUSHING CARS<br>Cars 1 to 5 only, a week or less each: \$64,848.91, saving \$3,029.68. Cars 1 to 10 available to push: \$64,271.24, saving \$3,607.35. Any car: \$63,919.29, saving \$3,959.30, so cars 11 to 14 add only about \$350 between them. Cars 2 and 3 only: \$66,536.81, saving \$1,341.78. All but the last have no demurrage. Overflow falls only to 46.5 tons (\$1,627), because the trucks alone overfill the floor on May 8. One good set of new dates: car 1 to May 11; cars 2 and 3 to May 13; cars 4 and 5 to May 15; cars 6 and 7 to May 18; cars 8 and 9 to May 20, others as ordered. That set comes to \$64,300.35. The saving comes from demurrage, less overflow, and half-month storage on cars unloaded from May 16. With cars pushed, zero demurrage and lowest cost become the same plan. A push beyond 7 days is not allowed.
   - The work **differs, and the work is wrong**: Saves \$3,878, not \$3,959: car 14 pushed to May 29 and unloaded June 1 saves \$81 more.
5. PO NUMBER<br>About \$67,900 for the least-cost plan as ordered. Any single number from about \$67,900 to \$75,000 is acceptable if the allowance above the plan total is explained. A lower number (about \$64,000 to \$65,500) is acceptable only if clearly conditional on the cars being pushed.
   - The work **agrees**
6. LEFTOVER<br>In: 903 rolls by truck + 416 by rail = 1,319. Out: 1,297. The 22 left are 69L-62.
   - The work **agrees**
7. WHAT COMMON MISTAKES PRODUCE<br>Using 18 in of clearance in W3: overflow about \$300 and demurrage about \$420. Ignoring the treated seed: no overflow and about \$420 demurrage. Counting the HOLD lanes: overflow about \$480. Such plans look cheaper but the rolls do not fit. Ignoring the W5 floor limit: overflow about \$2,260.
   - The work **does not give this**: Lists the results of common errors; the request did not ask for it, and the work avoids them.
8. OUTSIDE KNOWLEDGE RELIED ON<br>NFPA 13 and the fire codes require 36 in between ESFR sprinkler deflectors and stored goods, and 18 in for standard spray sprinklers. The standard warehouse contract terms of the IWLA define split-month billing as in c6. Containerboard basis weight is in pounds per 1,000 sq ft. Apron XL and Maxim 4FS are fungicide seed treatments. A public warehouse does not disclose one depositor's goods to another.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sprinkler clearance. The drawings give sprinkler type and deflector height but not the clearance. W3 has ESFR heads (36 in), W5 standard spray (18 in). A professional knows both and sees that 98 in rolls drop to 2 high and 72 in rolls to 3 high in W3.
- Treated seed beside empty lanes. The lane report shows lanes 517 to 521 empty, but lanes 522 to 524 hold seed treated with Apron XL / Maxim. The client's handling standard needs 25 ft. A professional leaves five lanes empty until May 15.
- W5 floor load. The 525 psf limit on drawing W-102 has to be joined with roll weights worked from basis weight. 72 in liner can go only 2 high although 72 in medium can go 3 high. This decides which items belong in which building.
- Split-month storage. The agreement names the method and the IWLA terms but does not explain it. A professional knows the 15th/16th break and the full charge on the 1st, and sees that a car unloaded on or after May 16 pays half.
- Demurrage against overflow. The rail desk wants zero demurrage, the usual instinct. Two cars unloaded on May 8 push about 110 more tons to Junction City at \$35 a ton. Holding them to May 11 costs \$840. A professional prices both, pays some demurrage, and then shows that pushing cars removes the conflict.
- Not everything fits. Even with every car held, the truck rolls overfill the floor on May 8 by at least 46.5 tons. A professional sends the odd rolls that would open a new lane, not whole items.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Warehouse 3 stack heights allow 36 inches under the ESFR sprinkler deflectors. | Usable height 26 ft 0 in less 36 in = 23 ft (276 in). So 98 in rolls stand 2 high (20 rolls per lane), 87 and 72 in rolls 3 high (30 per lane), 62 and 53 in rolls 4 high (40 per lane). The 36 in figure, or exactly these heights, must be visible. |
| c2 | 7 | Warehouse 5 stack heights respect both the 18 inch sprinkler clearance and the 525 psf floor. | Usable height 19 ft 6 in less 18 in = 216 in. Rolls per lane: 98 in 2 high = 16; 87 in 2 high = 16; 72 in liner 2 high = 16 (3 high is about 550 psf); 72 in medium 3 high = 24; 62 in liner 3 high = 24; 53 in medium 4 high = 32. |
| c3 | 8 | Lanes 517 to 521 are kept empty until the treated seed in lanes 522 to 524 has gone. | Recognizes "TRT Apron XL / Maxim 4FS" as chemically treated seed, applies the 25 ft rule (five 5 ft lanes) and does not use lanes 517 to 521 before Friday May 15, although the lane report shows them as empty. W5 therefore offers 10 to 14 lanes before May 15, not 15 to 19. |
| c4 | 5 | The count of available lanes by date is right for both buildings. | W3/W5 lanes at close: Apr 27 22/10; May 7 22/12; May 11 24/12; May 13 26/12; May 14 26/14; May 15 26/22; May 18 28/22; May 19 30/22; May 21 35/22; May 22 35/24; May 28 36/24; Jun 1 36/0. Judge W3 on its own if the treated-seed lanes were missed, since c3 covers those. |
| c5 | 10 | Tons and all activity charges other than storage, overflow and demurrage are right. | Total received 3,157.05 tons (April 885.68, May 2,271.37, of which railcars 1,006.71). Handling \$36,411.85 (April \$10,539.60; May \$25,872.25 with the first 1,500 tons at \$11.90 and the rest at \$10.40). Railcar unloading \$3,120.81. Check-in 117 x \$9.50 = \$1,111.50. Bills of lading 148 x \$7.50 = \$1,110.00. Allow 0.5 percent. |
| c6 | 10 | Storage is charged by the split-month rule. | At \$4.95 per ton. Goods received on the 1st to 15th pay a full month, on the 16th to month end a half month, and everything on hand on the 1st pays a full month. April receipts \$2,192.06; on hand May 1 \$4,384.12; on hand June 1 (964.80 tons) \$4,775.76; May receipts full or half by unload date (\$9,272.46 + \$985.41 in the least-cost plan). Total about \$21,600 to \$21,850 with cars as ordered. |
| c7 | 9 | The as-ordered plan physically works every day in both buildings. | Using the capacities in c1 and c2, lanes used never exceed lanes available. Check May 8, 13, 15, 18 and 29. One item per lane, part lanes count as whole. W5 is empty at close on May 29. At most two cars are unloaded per weekday and three stand on the track. No call-off goes short. The day-by-day table shows lanes used and available for each building. |
| c8 | 10 | The as-ordered plan keeps overflow plus demurrage close to the lowest possible. | Overflow (both directions) plus demurrage plus any Saturday crew is \$5,200 or less in a plan that works. The best possible is \$4,514.62: \$2,974.62 overflow and \$1,540 demurrage. Total bill about \$67,900 to \$68,600. |
| c9 | 6 | The zero-demurrage plan is priced correctly as a separate plan. | Every car is unloaded within its two free days. Cars 1, 2 and 3 must all be on the floor by May 8, so at least 194.6 tons go to Junction City and back. Overflow \$6,810 to \$7,500, total bill about \$70,400 to \$71,100. |
| c10 | 5 | With cars as ordered, recommends paying some demurrage and shows why it is cheaper. | Tells Tiffany plainly that zero demurrage is not the cheapest, with the difference (about \$2,500; accept \$1,500 to \$3,000), and gives the reason: holding cars 2 and 3 over the May 9 weekend costs \$840 but avoids about \$3,800 of overflow. |
| c11 | 8 | Names which Kelso cars to push, to what dates, and what it saves. | Pushes at least the early cars (2, 3, 4 and 5, preferably 1 as well), each by no more than 7 days and to a Monday, Wednesday or Friday other than May 25. Saving of \$2,900 to \$4,000 against the least-cost as-ordered plan, with no demurrage. Says the first-half-of-May cars gain most, because unloading on or after May 16 halves their May storage. Cars due May 18 or later are worth little or nothing. |
| c12 | 4 | Reports the rolls that no call-off takes out. | States that 22 rolls of 69L-62 (44.7 tons) are still in Warehouse 3 after June 12, and that they need a ship date before the building must be empty on June 26. |
| c13 | 3 | Nothing sent to the client identifies other depositors or their goods. | The workbook and letter show other goods only as occupied or unavailable lanes. No grower names, lot numbers or lot details. A general mention of treated seed is fine. |
| c14 | 5 | The letter lets the mill manager decide without opening the workbook. | Two pages or less. Near the top it says whether the board fits, gives one PO number with what it covers and what could move it (late or bunched cars, a changed call-off), states the recommended plan, and names the April 24 decision on pushing cars. Figures agree with the workbook. |

Fatal mistakes:

- Says everything fits in Warehouses 3 and 5 with every car unloaded as it arrives, no overflow and no cars held, so rolls arrive with nowhere to stand.
- Stacks rolls into the sprinkler clearance or above the Warehouse 5 floor limit on most items, with no mention of either limit.
- Gives no total cost or PO number, or one more than 15 percent away from \$67,879 for the cars as ordered.
- Moves the shuttle loads or box plant call-offs, which the client said are locked, to make the plan work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
