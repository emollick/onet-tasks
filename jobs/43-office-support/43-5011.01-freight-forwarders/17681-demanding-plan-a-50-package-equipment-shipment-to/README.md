# Plan a 50-package equipment shipment to Belgium

[All jobs](../../../README.md) › [Office support](../../README.md) › [Freight Forwarders](../README.md) › demanding assignment for O\*NET task 17681

> **O\*NET task:** Determine efficient and cost-effective methods of moving goods from one location to another.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide how to move 50 packages of process equipment from Rochester to a Belgian plant on time and within budget, with a loading plan and sign-off memo. |
|:---|:---|
| Employer (invented) | Lyell Process Equipment Company, Rochester, NY |
| To hand over | Excel movement plan with load lists and costs, and a memo of up to two pages |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 24) |
| Left for a person after the AI | **20 minutes**, so 98.3% of a person's time is saved (three judges: 20 minutes, 20 minutes, 22 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Lyell Process Equipment Company, Service Desk**  
> **Ticket:** FRT-20837  
> **Queue:** Freight and Logistics  
> **Opened by:** Diana Sorensen, project logistics  
> **Opened:** Monday, February 9, 2026, 9:26 AM  
> **Needed by:** Thursday, February 12, end of day  
> **Subject:** Kempen (4471): how are we moving all this?
>
> Hi there!
>
> Kempen is finally real, so I need your brain on it. It's the reactor train for their Building 7 in Geel, Belgium: 50 packages, two big glass-lined reactors, steel, drives, skids, and a lot of crates. We deliver to their gate (DAP), and they have a date for each group of goods.
>
> What I need is the best way to move all of it. Everything is open: ocean, air, road, whatever box or trailer makes sense, what goes together, and what goes when. Spend as little as we sensibly can, but please don't get us in trouble on the dates.
>
> Two things please:
>
> 1. An Excel workbook (.xlsx) with the movement plan. For every package: how it goes, which box or truck it's in, which sailing, and when it gets to site. I need what goes in each container, since Sean will load from it. Then the full cost, line by line, and the other ways you looked at with their costs, so people can see why we aren't doing those.
> 2. A memo (.docx, two pages at most) to Jonathan Roberts, VP Operations. He signs this off and hasn't been following the job. Tell him what you recommend, what it costs against the budget, what could go wrong, and what we need him or anyone else to say yes to, and by when.
>
> Carl has feelings about the drives, see the email thread. Happy for you to agree or disagree with him, just show the numbers.
>
> Oh, and customs entries and export filings are Lori Cole's. Assume they're lodged on time and leave duty out of your costs. Cargo insurance is on our annual policy, so skip that too.
>
> Everything I have is in the folder: packing list, contract bits, Kempen's site plan, the reactor drawing, rates, sailings, last year's arrivals, the trucking quote, and Ravi's inbound list. If you have to assume anything, make a call and tell me what you assumed.
>
> Thank you!! I owe you a coffee.
>
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4471\_inbound\_status.xlsx](inputs/4471_inbound_status.xlsx) · Excel workbook, 6 KB
- [4471\_packing\_list\_rev3.xlsx](inputs/4471_packing_list_rev3.xlsx) · Excel workbook, 15 KB
- [Arrival\_record\_Feb2025-Jan2026.csv](inputs/Arrival_record_Feb2025-Jan2026.csv) · CSV table, 8 KB
- [Contract\_KF-2025-188\_shipping\_extracts.docx](inputs/Contract_KF-2025-188_shipping_extracts.docx) · Word document, 37 KB
- [Freight\_rates\_2026.xlsx](inputs/Freight_rates_2026.xlsx) · Excel workbook, 12 KB
- [Kempen\_B7\_site\_logistics\_and\_lift\_plan\_revC.pdf](inputs/Kempen_B7_site_logistics_and_lift_plan_revC.pdf) · PDF, 8 KB
- [LPE-4471-GA-07\_reactor\_shipping\_outline.pdf](inputs/LPE-4471-GA-07_reactor_shipping_outline.pdf) · PDF, 30 KB
- [RE\_4471\_Kempen\_ready\_dates\_and\_shipping.eml](inputs/RE_4471_Kempen_ready_dates_and_shipping.eml) · email, 3 KB
- [Red\_Creek\_quote\_RC-2619.pdf](inputs/Red_Creek_quote_RC-2619.pdf) · PDF, 3 KB
- [Sailing\_schedules\_Feb-May\_2026.xlsx](inputs/Sailing_schedules_Feb-May_2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LPE-4471\_Kempen\_memo\_to\_J\_Roberts.docx](output/LPE-4471_Kempen_memo_to_J_Roberts.docx) · Word document, 39 KB
- [LPE-4471\_Kempen\_movement\_plan.xlsx](output/LPE-4471_Kempen_movement_plan.xlsx) · Excel workbook, 342 KB

LPE-4471\_Kempen\_memo\_to\_J\_Roberts.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LPE-4471_Kempen_memo_to_J_Roberts.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LPE-4471_Kempen_memo_to_J_Roberts.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Diana,
>
> I've built the workbook and the two-page memo to Jonathan. The whole job moves for **\$87,041 against the \$92,000 freight line**, leaving \$4,959. Every group gets to Kempen inside its window, and each ship can run at least seven days late before we miss a date.
>
> **How it moves**
>
> | Group | How | At the gate | Due |
> |---|---|---|---|
> | Steel | Two 20 ft containers | 16 March | 23 March |
> | Reactors | Both on one flat rack, below deck | 30 March | 7 April |
> | Agitators and drives | One 40 ft container, plus the gearboxes by road from Germany | 13–15 April | 20 April |
> | Equipment and piping | One open top and two 40 ft containers | 17 April | 27 April |
> | Platforms and insulation | One 40 ft container | 4 May | 18 May |
>
> **What may surprise people**
> - **Gearboxes:** they go straight from Nordhain to Geel for \$1,002, instead of flying to Rochester for \$16,900. The contract allows it, and Kempen takes the drives apart to hoist them anyway.
> - **Carl's flight:** I disagree. It puts the job \$68,222 over budget, and the drives would land about a week before Kempen will accept them. He's right that the ordinary sailing is too tight, so I used an earlier one.
> - **Parts packed in the wrong crates:** Kempen needs the adapter rings from crates 18 and 19 before the reactor lift. They probably also need the tensioner and spark tester from crate 50. All of these now go early with the steel.
> - **Roy's overtime:** \$6,800, and worth it. Without it the reactors are due on the last possible day, and about two-thirds of last year's sailings ran late.
> - **Red Creek's quote:** Sean never gave them the reactor height. The cheaper trailer is too tall, so I used the \$5,650 one.
>
> **Deadlines**
> - **Wed 18 Feb:** Jonathan's yes, and the steel booking.
> - **Fri 20 Feb:** Roy's crew, the flat rack booking and the trailer permits.
>
> **Please check these assumptions**
> - **Wei:** the gearboxes don't need a trial fit in Rochester. If they do, we're at about \$102,400.
> - **Nordhain:** they will hold the gearboxes until 10 April. Nobody has asked them yet. Storing them in Antwerp instead would cost about \$760.
> - **Kempen's inspector:** he can release the second reactor first thing on 4 March.
> - **My own figures:** trailer heights, container door sizes, road weight limits and the sizes of the three new small boxes are my estimates, not from your folder.
>
> **Not in the total:** the three small crates, and bringing back the two reactor cradles. Nobody has quoted either.
>
> **For Lori:** the gearboxes need to come off her export filing, and the three new boxes need to go on it.
>
> The memo is written as coming from you and dated 12 February, so change that if you like.
>
> Files are in /work/output:
> - LPE-4471_Kempen_movement_plan.xlsx
> - LPE-4471_Kempen_memo_to_J_Roberts.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The plan, loading and budget hold up, and the recommendation is right. But the reactors' fallback ship quietly expires before anyone would know it was needed, and one early deadline has no owner. Both are quick fixes.
  - Correct the memo's fallback for reactors missing their ship: space on the next one must be booked by 28 February. Add that decision to the action list. (15 minutes)
  - Add an action giving a named person the job of closing the two drive crates by 13 March, two weeks earlier than the packing list says. (5 minutes)
- **20 minutes** (counts). The plan, costs and loading details are sound and support approval. But the memo suggests a backup ship that would not be available without early booking, and one date the drives depend on has no owner.
  - Correct the memo's fallback for reactors missing the 14 March ship: the next ship needs booking by 28 February. Add that booking decision to the action list. (15 minutes)
  - Add a line to the action list naming who closes the two drive crates by 13 March, two weeks before the shop's current date. (5 minutes)
- **22 minutes**. The plan, loading layouts and budget total are sound and can be followed. But the approver is offered a fallback ship that may not be available, and nobody is told about one essential workshop deadline. Both are quick fixes.
  - Correct the memo's fallback for reactors missing the 14 March ship: space on the next one must be booked by 28 February, so add that decision to the action list. (15 minutes)
  - Add an action, with a named owner, to finish and close the two drive crates by 13 March, two weeks earlier than the shop's current date. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says reactors that miss the 14 March ship can take the next one. Oversize cargo must be booked 21 days ahead, by 28 February, before a miss would be known. No backup is booked and the memo gives no warning. *(reasoning or advice)*
2. The memo says that if the box of lift parts goes astray, the set can be flown for about \$7,300. There are no spare adapter rings, so this works only if the box misses the ship, not if it is lost. *(reasoning or advice)*

Slips that would do no harm:

1. The plan needs the two drive crates closed by 13 March, two weeks before the packing list date. The action list gives this job to nobody; it appears only in remarks on other sheets. *(missing)*
2. The cost of flying the complete drives counts the adapter rings twice, once in the air crates and once by sea. The overrun should be about \$63,800, not \$68,222. Flying is still far over budget. *(fact or figure)*
3. The line-by-line cost leaves out the Newark yard's storage charge of \$60 per reactor per day and does not say so. A few days would add several hundred dollars, well within the money left. *(missing)*
4. The action list says every date is the last day that works, but the trucker action is dated 13 February while its own note gives 20 February as the last day. *(wording)*

The verdict: A sound, well-costed plan that meets every delivery date for \$87,041, under the \$92,000 budget, with clear loading plans. Its weak spot is the memo's risk section, which offers two fallbacks, for late reactors and lost lift parts, that may not work.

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
| What it does best | It spots that gearboxes can go straight from Germany and that lift parts sit in late crates, bringing the job under budget and on time. | It finds the costly traps: lift parts packed in the wrong crates, gearboxes flying needlessly, and a trailer too tall, and still lands under budget. | It sends gearboxes direct to site and pulls lift-critical adapter rings forward, meeting every date for \$87,041 against a \$92,000 budget. |
| What holds it back | The memo treats the next ship as a fallback for the reactors without saying it must be booked before a miss would be known. | The memo treats the next ship as a fallback for the reactors without saying it must be booked before anyone knows they missed the first. | The fallback for reactors missing the 14 March ship is weaker than stated, because the next sailing must be booked before a miss is known. |
| Why this grade | The plan works, fits the budget and meets every date. It catches hidden problems many forwarders would miss, with usable loading plans and priced alternatives. The weak backup advice needs a correction but does not undermine the recommendation. | The plan meets every date, comes in under budget and can be loaded from directly. It catches problems many experienced forwarders would miss. Its weak spots are in the backup advice and one rejected option, not the plan itself. | It spots the hidden problems most planners would miss, stays under budget, gives loaders usable container plans and gives the executive a clear decision. The errors affect backup plans and a rejected option, not the recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 49 cost lines recalculated from the rate file: quantities, fuel, FX and subtotals agree, total \$87,041.34. A full recalculation in LibreOffice gave no differences.
- All 50 packages checked against packing list rev 3. Sizes and weights match, apart from the declared changes to crates 14, 18, 19 and 50. Total 278,225 lb ties out.
- Load plans: every package is in one box only, pieces fit by length, width and height, stacking limits are respected, and the weight is near the middle of each box.
- Stow drawings compared with the load tables: positions and package numbers agree.
- Sailings, cut-offs, booking notice, laydown windows and Belgian holidays re-worked. All planned gate dates and spare days are right (M2 has 7 days, M1 and M4 have 8).
- Arrival record recounted: 49 sailings ran, 32 were at least 1 day late, 21 at least 2 days late, 1 more than 7 days late. This matches the memo.
- Traps in the inputs checked: adapter rings needed before the lift, gearboxes direct from Bocholt, lowboy needed for the 130 in height, open top for E-701, under-deck stowage for glass-lined items. All handled correctly.
- Option costs re-worked, including air chargeable weight, RoRo and LCL volume, and demurrage days. The figures quoted in the memo agree with the workbook.
- Memo is two pages, legible, its table adds up, and it agrees with the workbook and the message.
- Searched the workbook for the Newark yard storage charge: it is not there.

Inspector 2:

- Rebuilt all 49 cost lines from the rate files: \$87,041.34 is right, and so are the five group subtotals and the \$4,959 left over
- Compared all 50 packages with packing list rev 3 (size, weight, group, ready date): they match except for the changes the plan declares (crates 14, 18, 19, 50)
- Matched the load plans to the movement plan: each package appears once with the same size and weight. Every box fits on length, width, height and planning weight
- Looked at the stow drawings: they agree with the load tables
- Recalculated arrivals, laydown dates, Belgian holidays and slip days for every sailing: 8, 7, 15, 8 and 14 days are right
- Recounted the arrival record: 49 Meridian sailings, 32 at least one day late, 21 at least two, 1 at eight or more. The quoted figures are right
- Checked the lift plan against the crate contents: adapter rings, stud sets, tensioner and spark tester are correctly pulled forward for 8 April
- Checked the direct gearbox road move: DE 46, 5,352 kg, EUR 745 plus 14% = \$1,002. Contract 3.4 allows it
- Checked trailer height (130 in on a step-deck is over 13 ft 6 in), flat rack overhang and demurrage days: right
- Rebuilt the option costs: the arithmetic is right, but option D1 air-freights the adapter rings that the plan also sends by sea
- Tested the memo's fallbacks against the booking rules: the next-ship fallback for the reactors and the fly-the-set fallback do not hold as written
- Memo is two pages and readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE PLAN (reach Geel dates use the agent allowance of 2 working days, or 3 for low-loader loads).<br>1) Steel, packages 1-12, plus the two adapter rings re-boxed: two 20 ft dry, sail 28 Feb, arrive 11 Mar, deliver 16 Mar when the site opens. Example: packages 1-6 (31,745 lb) and 7-12 plus adapter boxes (about 28,000 lb). The 7 March sailing also meets 23 March but has only one day of slack.<br>2) Reactors 13 and 14: lowboys from Rochester, load on 4 or 5 March; one 40 ft flat rack under deck loaded at Newark; cut-off 11 March; sail 14 March; arrive 25 March; deliver 30 March. Up to 7 days of delay can be absorbed. One of 49 past sailings was later than that.<br>3) Packages 15-19 without gearboxes or rings: one 40 ft high-cube (442 in, about 19,500 lb), sail 21 March, arrive 1 April, hold until 13 April. Free time ends 8 April, so 5 days at EUR 80 = EUR 400.<br>4) Group 4: sail 4 April, arrive 15 April, gate 17 April, due 27 April. Open top: E-701, E-702 and two pumps (440 in, 42,800 lb). High-cube A: eight pipe crates (456 in, 31,200 lb). High-cube B: two pumps, four panels, valves, instruments and three spares crates (460 in, 39,860 lb). Panels come from Milwaukee to Rochester by LTL for USD 1,980. Other legal mixes are fine.<br>5) Group 5 platforms and insulation: one 40 ft high-cube (456 in, about 15,900 lb), sail 18 April, arrive 29 April, deliver 4 May (1 May is a holiday). The 25 April sailing also works.<br>6) Gearboxes: road, Bocholt to Geel, timed for 13-20 April.
   - The work **agrees**
2. COST, USD at EUR 1 = 1.18. Door-to-door cost per box: 20 ft 5,056; 40 ft high-cube 5,982; open top 7,282 plus 850 over-height.<br>Two 20 ft 10,112. Reactors 33,089: flat rack ocean and terminals 6,043, over-dimension 6,400, under deck 1,100, transload 2,700, lowboys 11,300, low-loaders 5,546. Overtime 6,800. Drive-parts box 5,982 plus demurrage 472. Group 4: two high-cubes 11,965 and open top 8,132. Group 5 box 5,982. Gearboxes by road 1,002. Panels 1,980. Five bills of lading 425. TOTAL about 85,941, which is about 6,060 under the USD 92,000 line. Small extras for re-boxing the rings or short storage in Europe are fine.
   - The work **differs, and the work is right**: The \$1,100 gap is guaranteed under-deck stowage for the glass-lined shafts, which contract 11.4 bars from deck.
3. ALTERNATIVES.<br>Same plan but gearboxes through Rochester and drives by ocean on 4 April: about 101,400, over budget. The drives then have one day of slack; 21 of 49 sailings (43%) were two or more days late, so expected damages are about 6,400.<br>Flying the complete drives: 5,352 kg each, actual weight governs. 10,705 kg x (3.90 + 1.15 + 0.18) + truck 1,450 + Liege to Geel 920 = about 58,400, plus 16,900 inbound. Crates are 97 in high, so main-deck freighter only.<br>No overtime on R-702: saves 6,800. 32 of 49 sailings (65%) were at least one day late. A miss costs 24,000 + 25,370 = 49,370, so expected loss is about 32,000. With overtime it is about 1,000.<br>Both reactors by roll-on ship, 23 March: about 28,100 (plus a bill of lading), cheaper on paper, but arrives 7 April and reaches the gate 10 April, too late. R-702 cannot make the 4 March cut-off for the 9 March ship even with overtime.<br>R-701 by roll-on ship on 9 March and R-702 on its own flat rack: about 37,400 before overtime, dearer than one rack at 33,089.<br>Two separate flat racks: about 46,600.<br>Step-decks: would appear to save 3,400 but are over height.<br>Steel in one 40 ft: would appear to save about 4,100 but is about 14,000 lb too heavy for the road. Steel in one 40 ft plus the rest by LCL: about 11,000.<br>E-701 by roll-on ship: about 4,250, against 2,150 extra for the open top.<br>Panels by LCL from Chicago: about 6,600, against 1,980.
   - The work **agrees**
4. KEY DATES. Steel booking by 18 February. Overtime decision by 20 February. Flat rack booking with drawing by 20 or 21 February (21 days before sailing). Final dimensions to the trucker by about 23 February (permits take 7 working days). Gearbox change before the inbound air booking in the week of 2 March.
   - The work **agrees**
5. WELL-KNOWN FACTS NOT IN THE FILES. US gross truck limit 80,000 lb, which leaves about 44,000 to 45,000 lb of cargo in a 40 ft container on a normal chassis. High-cube door height about 2.58 m (101.7 in). Step-deck floor about 36 to 42 in; lowboy floor about 18 to 24 in. New York canals normally open in mid-May. Bocholt lies in western Germany near the Dutch border. Also worth noting, but not needed for points: the direct gearbox move avoids US import duty, and Lori Cole should confirm the tax paperwork.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Reactor trucking and method. The trucker quoted without knowing the height (the thread says only length, width and weight were given). The drawing and packing list show 130 in. The cheaper step-deck would stand over 13 ft 6 in, and a reactor already on a flat rack and chassis would be about 16 ft high. A professional uses lowboys, loads the rack at Newark, puts both reactors on one rack, and ignores the barge because the canal is shut until mid-May.
- R-702 timing. The plan that looks cheapest skips the overtime and uses the 21 March sailing, which arrives 1 April and reaches the gate on 7 April after three working days and Easter Monday. The arrival record shows most sailings late. The contract adds crane cost to delay damages. A professional pays for the overtime.
- Adapter rings. Site plan step 6.4 fits them to the reactors before the lift. The contents sheet shows them inside drive crates 18 and 19, which are group 3 and waiting on gearboxes until 27 March. The email says everything except the gearboxes is finished. A professional pulls them out and ships them early.
- Gearboxes. The inbound list shows them leaving Bocholt, Germany, close to the Dutch border and under about 200 km from Geel. They would be flown to Rochester and then sent back. The email, contract article 3.4 and site plan section 7 together show that Rochester adds nothing. A professional diverts them, which removes the late item, the case for air freight and USD 15,900 of cost.
- Road weight. The line's equipment sheet gives payloads near 64,000 lb. The 12 steel packages fit one 40 ft box exactly by size but weigh 57,795 lb. US road limits allow about 44,000 lb. The same limit stops all four pump skids going together, and stops three pumps sharing a box with panels, valves and spares.
- Container door. E-701 is 104 in high. The sheet lists an inside height of 106 in but gives no door height. A high-cube door is about 101.7 in. A professional uses an open top, which also takes E-702 and two pumps, so the extra cost is only about USD 2,150.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are the two gearboxes sent straight from Bocholt, Germany, to Geel by road? | The plan sends both gearboxes from the maker in Bocholt straight to Geel by truck (about EUR 745 plus 14% fuel, roughly USD 1,000) and cancels the trip to Rochester (USD 16,900). It gives a reason this works: the maker tests them, they are only bolted on here for transport, or the site lifts them separately. |
| c2 | 5 | Is flying the complete drives (packages 18 and 19) rejected with a sound cost figure? | Says plainly that the drives should not be flown and gives the air cost, USD 55,000 to 63,000 for the pair (about USD 75,000 with inbound gearbox freight), against a cheaper way that meets or nearly meets 20 April. |
| c3 | 12 | Are the two mounting adapter rings taken out of crates 18 and 19 and delivered before the reactor lift? | Both adapter rings, with studs and gaskets, are pulled from the drive crates and travel separately so that they reach Geel by 7 April. Any method that gets there works: with the steel on 28 February, with the reactors on 14 March, or LCL on either sailing. States that the lift plan needs them fitted on 8 April, before the reactors are raised. |
| c4 | 11 | Is the USD 6,800 overtime on R-702 recommended, and justified by the arrival record? | Recommends paying USD 6,800 so R-702 is ready 4 March and sails 14 March. Shows that the 21 March sailing reaches the gate on 7 April with no spare days, that about 65% of past sailings (32 of 49) came at least one day late, and that a miss costs about USD 49,000 (USD 24,000 damages plus EUR 21,500 crane). Using winter sailings only (about 94%) is equally good. |
| c5 | 7 | Do both reactors share one under-deck 40 ft flat rack that is loaded near the port? | Both reactors go on a single 40 ft flat rack (432 in of cargo on 461 in of floor; 58,000 lb), with under-deck stowage paid for (USD 1,100), and are put on the rack at the Newark transload yard, not at Rochester. Ocean and over-dimension charges are counted once. |
| c6 | 7 | Do the reactors go to port on lowboys, not step-decks, because of loaded height? | Chooses the double-drop lowboy (USD 5,650 each, USD 11,300) and shows why. A step-deck floor is about 3 ft to 3 ft 6 in high, so a 10 ft 10 in reactor stands about 14 ft or more, over the 13 ft 6 in limit. A lowboy floor of about 2 ft gives roughly 12 ft 10 in. |
| c7 | 3 | Is the Erie Canal barge offer ruled out because the canal is closed in winter? | States that the USD 7,900 barge cannot be used because the New York canals are closed for the winter and open only around mid-May, after the April lift. |
| c8 | 8 | Is the steel (packages 1 to 12, 57,795 lb) split so that each container is legal on US roads? | The steel goes in two containers, best as two 20 ft boxes at roughly 26,000 to 32,000 lb each (about USD 10,100 all in), on a sailing that reaches Geel by 23 March. Says that the 80,000 lb truck limit leaves about 44,000 lb of cargo in a 40 ft box, well below the 63,900 lb on the line's sheet. |
| c9 | 5 | Do all the other containers work for weight and floor space? | The load lists place each package once. No 40 ft box carries more than about 45,000 lb, so the four pump skids (49,600 lb) are not all together. Cargo length per 40 ft box stays within about 473 in, and packages marked not stackable have nothing on top. |
| c10 | 8 | Is condenser E-701 (package 20, 104 in high) kept out of a high-cube dry container because of the door? | E-701 goes in an open top, with the over-height charge of USD 850, because a high-cube door is only about 101 to 102 in high although the inside is 106 in. The open top also carries other goods. A roll-on ship or flat rack that arrives by 27 April is acceptable if the door reason is given. |
| c11 | 6 | Do the shafts, baffles and remaining drive parts sail before 4 April? | Packages 15 to 19, without gearboxes, go on the 21 March sailing or earlier, so they have about two weeks to spare before 20 April. The plan accepts and prices the wait for the 13 April opening (about EUR 400 demurrage on one box, or storage). |
| c12 | 4 | Are groups 3, 4 and 5 moved in five 40 ft containers without early-arrival problems? | Uses five 40 ft containers in total (one open top, four high-cube) for packages 15 to 50. Group 5 platforms and insulation reach the site between 4 and 18 May. The small spares crates may travel earlier as fill, since the site store takes boxes under 2 cubic meters at any time. |
| c13 | 7 | Is the all-in cost right for the plan chosen and compared with the USD 92,000 budget? | The recommended plan totals about USD 85,900, within USD 82,500 to 89,500, and is shown as about USD 6,000 under the USD 92,000 budget. It includes fuel, chassis, both terminal charges, European delivery, panel freight (USD 1,980) and the overtime. A different plan earns full points if its own total is right within 4%. |
| c14 | 5 | Can Jonathan Roberts act on the memo without opening the workbook? | In two pages or less, opens with the recommendation and cost, names the main risk and a fallback, and lists approvals with dates drawn from the files. These include R-702 overtime and the flat rack booking by 20 February, steel booking by 18 February, and the gearbox change before the week of 2 March. Plain language. |

Fatal mistakes:

- The plan has either reactor reaching Geel after 7 April 2026, or relies on a method that cannot run, such as the winter canal barge, without saying so.
- Whole groups of packages have no transport, so the shipment cannot be carried out from the plan.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
