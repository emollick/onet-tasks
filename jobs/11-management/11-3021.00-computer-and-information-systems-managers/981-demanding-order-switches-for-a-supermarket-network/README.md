# Order switches for a supermarket network refresh

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › demanding assignment for O\*NET task 981

> **O\*NET task:** Purchase necessary equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn closet surveys, a technical standard and three supplier quotes into a final switch order, with a purchase workbook and an award memo. |
|:---|:---|
| Employer (invented) | Rusk-Tillman Food Stores, Inc., Mobile, AL |
| To hand over | Excel purchase workbook and two-page Word award memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order:** WO-0061927  
> **Opened:** Monday 11 May 2026  
> **Requested by:** Theresa Dubois, VP, Infrastructure  
> **Assigned to:** Manager, Store Technology Infrastructure  
> **Organization:** Rusk-Tillman Food Stores, Inc., Mobile, AL  
> **Category:** Purchasing / network equipment  
> **Authorization:** AFE-26-0388  
> **Due:** Friday 22 May 2026
>
> **Subject: Buy the switches for Store LAN Phase 2**
>
> Phase 2 is funded and three quotes are in. Decide what we order, from whom, and for delivery when. Orders go out Monday 1 June.
>
> The quantities in RFQ 26-0417 were a planning estimate so the bidders had something to price. They are not the order. Set the order from the closet survey, the endpoint counts and STD-NET-014. I expect to be able to pick any closet and see what it gets and why.
>
> Give me two files.
>
> 1. **Purchase workbook (.xlsx)**
>    - One row per closet: chassis by model, power supplies, optics and stacking cables, with the port count, PoE load and fibre run that led to them.
>    - Order quantities by part and by wave.
>    - The three suppliers compared on the same order, including any split you considered.
>    - Purchase order lines: supplier, part, quantity, unit price, extended price, wave and dock date. Cheryl Watkins keys the orders straight from this sheet. Each supplier's lines must add up to its order total, with support and freight shown.
>
> 2. **Award memo to me (.docx), two pages at most**
>    - What we are buying, from whom, and the total against the authorization.
>    - Why this award and not the others.
>    - Every departure from the standard, the cutover calendar or the RFQ, with the reason.
>    - What has to happen, by what date and by whom, for Wave 1 to land on time.
>
> Marcus Evans has sent a recommendation on power supplies. Tell me whether we are taking it.
>
> I sign from the memo. I do not want options left open for me to choose between, and I do not want to learn in August that something was left off the order. If a figure rests on an assumption, say so beside the figure.
>
> All files are attached to this work order. The authorization amount is final.
>
> T. Dubois

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE-26-0388\_Authorization.docx](inputs/AFE-26-0388_Authorization.docx) · Word document, 37 KB
- [Kestrane\_KX4300\_Data\_Sheet.pdf](inputs/Kestrane_KX4300_Data_Sheet.pdf) · PDF, 7 KB
- [Phase2\_Closet\_Survey.xlsx](inputs/Phase2_Closet_Survey.xlsx) · Excel workbook, 15 KB
- [Phase2\_Cutover\_Calendar\_rev3.xlsx](inputs/Phase2_Cutover_Calendar_rev3.xlsx) · Excel workbook, 8 KB
- [Phase2\_Endpoints\_by\_Closet.csv](inputs/Phase2_Endpoints_by_Closet.csv) · CSV table, 61 KB
- [Pilot\_power\_readings\_M\_Evans.eml](inputs/Pilot_power_readings_M_Evans.eml) · email, 2 KB
- [Quote\_Calloway\_CDS-Q-118834.pdf](inputs/Quote_Calloway_CDS-Q-118834.pdf) · PDF, 6 KB
- [Quote\_GulfMeridian\_26-5093.pdf](inputs/Quote_GulfMeridian_26-5093.pdf) · PDF, 6 KB
- [Quote\_Norvale\_NSG-2026-77120.xlsx](inputs/Quote_Norvale_NSG-2026-77120.xlsx) · Excel workbook, 9 KB
- [RFQ\_26-0417\_Pricing\_Schedule.xlsx](inputs/RFQ_26-0417_Pricing_Schedule.xlsx) · Excel workbook, 6 KB
- [STD-NET-014\_Store\_LAN\_Standard.docx](inputs/STD-NET-014_Store_LAN_Standard.docx) · Word document, 38 KB
- [Store\_Development\_Calendar\_2026-05.docx](inputs/Store_Development_Calendar_2026-05.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Phase2\_Award\_Memo.docx](output/Phase2_Award_Memo.docx) · Word document, 40 KB
- [Phase2\_Purchase\_Workbook.xlsx](output/Phase2_Purchase_Workbook.xlsx) · Excel workbook, 164 KB

Phase2\_Award\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Phase2_Award_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Phase2_Award_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The purchase workbook and the award memo (two pages) are ready. The memo needs your signature by Friday 29 May so both orders can go out Monday 1 June.
>
> **The award is \$1,443,464.70 against \$1,445,000, which leaves \$1,535.30.** It covers 143 closets in 45 stores, plus 12 spares, and every wave meets its dock date.
>
> | Supplier | What it covers | Total |
> |---|---|---|
> | Gulf Meridian | All of Wave 1, and the Wave 2 chassis with high-power ports | \$577,885.00 |
> | Calloway | Everything else, including the spares | \$865,579.70 |
>
> - **Why two suppliers:** Calloway and Norvale are cheaper alone, but neither can make Wave 1 or Wave 2. Gulf Meridian alone is over the authorization.
> - **Marcus's recommendation:** We are not taking it. The switch sets aside each device's full rated power, not what it actually draws. With one small supply per chassis, 26 closets would refuse power to some devices on day one.
>
> **What your signature covers**
> - **Exception to the standard:** Fuel kiosks at stores 135, 236, 318 and 330 will run at 1 Gb/s. Their fibre is too long for 10 Gb/s.
> - **Fewer spares:** We are buying 12, not the standard's target of 25. The full pool would bring the total to \$1,521,449.
> - **Three stores withdrawn:** 126 is sold, 306 is closing, and 215 is moving to a building with its own network budget. Their cutover nights are cancelled.
>
> **The date that matters most:** Gulf Meridian must have its order by close of business Friday 5 June. After that its stock hold ends and Wave 1 misses its 26 June dock date.
>
> **Assumptions to know about**
> - The power figures use the IEEE standard wattage for each device class, because the data sheet doesn't list them.
> - Nine main closets need a rack power strip, because six power cords won't fit four outlets. I assumed these come from van stock, so they are not on these orders. Marcus has to confirm the four for Wave 1 by 26 June.
>
> The memo names store closures that haven't been announced, so please limit who sees it. The workbook lists those stores only as "withdrawn" and can go to Cheryl as is.
>
> Files are in output/:
> - Phase2_Purchase_Workbook.xlsx
> - Phase2_Award_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The quantities, prices, totals and delivery dates hold up against the survey, quotes and standard, and the memo decides everything asked. The two faults are wording in explanatory notes; they change no part, quantity or cost.
- **Nothing** (counts). I recalculated every closet from the survey; parts, quantities, prices, totals and delivery dates hold, and the total is inside the authorization. The two mistaken cable-distance remarks change nothing that is ordered or signed.
- **Nothing**. I recalculated every closet from the survey; parts, quantities, prices, delivery dates and the total hold up. The two wrong notes about cable limits change nothing ordered, so she can sign and the orders can be keyed.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The order sheet's note on short-range optical modules says only the newer OM3 fibre runs can use them. Two short OM2 runs, at stores 218 and 303, also qualify and are ordered that way. The quantity of 120 is right. *(fact or figure)*
2. The written reasons for closets 0218-IDF1 and 0303-IDF2 say their OM2 fibre is inside a 300 m limit. The limit for OM2 is 82 m, as the same rows show elsewhere. Both runs are under 82 m, so the parts are right. *(fact or figure)*

The verdict: The order is sound: every closet's equipment, both supplier totals and the delivery dates check out, and it fits the budget with a clear, signable memo. The only faults are explanatory notes about fibre distance limits that are wrong but change nothing ordered.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It sizes every closet from the survey, then finds the one two-supplier split that meets every delivery date within the authorized amount. | It finds the two-supplier split that meets every delivery date within the authorization, and backs it with a traceable reason for every closet. | It builds the order closet by closet and finds the split that meets every dock date inside the fixed authorization. |
| What holds it back | A few written notes on fibre limits are wrong, and the memo is dense, though no quantity or price is affected. | A few explanatory notes misstate fibre limits, and the memo is dense, leaving only \$1,535 of headroom without dwelling on that risk. | The memo is dense, and a few written fibre notes in the workbook misstate limits, though the parts ordered are right. |
| Why this grade | The order is right, fits the budget and arrives on time. It catches closing stores, hidden power limits and fibre limits that many professionals would miss, and the memo can be signed as written. The slips are only in notes. | The order is right, affordable and on time. It avoids traps most people would partly miss: closing stores, power limits, fibre distances and stock deadlines. The only errors are harmless wording in notes, so she can sign. | The order is correct, affordable and on time, and can be keyed as it stands. It caught traps many would miss: reserved power, closing stores, fibre limits and price levels. The only errors are harmless wording slips. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-sized all 152 closets from the survey, endpoint CSV and STD-NET-014 (fewest chassis, then lowest cost, with an exact per-chassis port, bt and PoE placement): chassis and supply choice match in all 143 ordered closets, at Calloway, Gulf Meridian and mixed Wave 2 prices
- Recomputed the optic for every fibre run from its length in metres and the IEEE limits: all match, including the four 1 Gb/s kiosks (135, 236, 318, 330). Optics total 392 across 98 runs
- Checked the Chassis Loading sheet: all 228 chassis are within port, bt and PoE limits, and the devices add up to the survey
- Recounted quantities by part and wave from the closet rows: they match Order by Wave and PO Lines
- Checked PO unit prices, Calloway's 140-199 level, freight and totals: \$577,885.00 + \$865,579.70 = \$1,443,464.70, which leaves \$1,535.30
- Checked supplier totals and splits: tax, trade-in, years 4-5 support and freight adjustments are right, and the award is the cheapest arrangement that meets every dock date
- Checked lead times against dock dates, the 5 June stock hold and the set-aside quantities for Wave 1: all correct
- Re-ran Marcus Evans's one-PS-715 rule: 26 refused, 28 short, 23 MDFs without redundancy, 66 fine; saving of about \$58,000. All match
- Checked the spares figures: target of 25, total of \$1,521,449 with all 25, and Gulf Meridian alone \$732 over with no spares. All correct
- Checked the withdrawn stores (126, 215, 306) against the development and cutover calendars, the saving of about \$90,000 and store 412's four chassis: correct
- Looked at both memo pages and workbook pages 1, 2, 6 and 10: memo is two pages, nothing overlaps or is cut off

Inspector 2:

- Sized all 143 ordered closets independently: 1.20 ports, bt ports, PoE per chassis, MDF with one supply lost, fewest chassis then lowest cost, at Calloway and at Gulf Meridian prices. Chassis and supplies match the Closets sheet in every row.
- Compared survey endpoint counts, fibre grades and lengths with the CSV and survey file: no differences. Optic choice matches IEEE 802.3 distances on all 98 runs, and the four 1 Gb/s kiosks are right.
- Chassis Loading: every device is placed once, and no chassis is over its ports, bt ports or PoE budget.
- Store and wave scope: excluding 126, 215 and 306 agrees with the Store Development calendar. 45 stores and 143 closets split correctly by wave.
- Checked PO lines against the quotes: unit prices, the Calloway 140-199 level (146 chassis), support and 1.5% freight. Totals of \$577,885.00 + \$865,579.70 = \$1,443,464.70 tie to the memo, Summary and Split Workings.
- Delivery test: lead times from 1 June against the dock dates, and Wave 1 against Gulf Meridian set-aside stock. All days-late figures and the 5 June and 15 June deadlines are right.
- Checked the supplier comparison: single-supplier totals, the RFQ-quantity normalisation, the splits, \$732 over with no spares, and 9 spares for Split D. All hold.
- Evans recommendation: recomputed 26 refused, 28 short, 23 MDF without redundancy and 66 fine, and about \$58,000 freed. All match the memo.
- Spares: 10% rounded up by model is 25, and buying the full pool gives \$1,521,449. Both match. The saving on the three withdrawn stores comes to about \$88,000 against the memo's 'about \$90,000'.
- Memo is two pages, readable, and covers the award, the reasons, the departures, Wave 1 actions with dates and names, and the Evans answer.
- Scanned the workbook for formula errors, hidden sheets and leaked closure reasons: none found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD PER CLOSET. Ports: devices x 1.20. Access points and PTZ cameras need 802.3bt ports, found only on U models (8 on KX4324U, 12 on KX4348U). Reserved PoE = sum of class source power x 1.20, checked against each chassis's own budget. MDF: at least two chassis, two supplies each, checked at the one-supply budget. IDF: checked at the budget of the supplies fitted. Fewest chassis, then lowest cost. The result is the same at all three suppliers' prices and at every volume level.
   - The work **agrees**
2. WORKED EXAMPLE, 104-MDF: 75 devices, so 90 ports needed; 7 bt devices. One KX4348P + one KX4348U (96 ports). Reserved power 781 W x 1.20 = 937 W. With 2 x PS-715 the one-supply budgets are 435 + 390 = 825 W, not enough; with 2 x PS-1100 they are 820 + 775 = 1,595 W. So 2 x PS-1100 each. Using draw at the device gives 759 W and wrongly passes 2 x PS-715.
   - The work **agrees**
3. INSTALLED TOTALS, 45 stores, 143 closets: KX4348P 84, KX4324U 79, KX4348U 61, KX4324P 4 (228). PS-715 196, PS-1100 131. CAB-STK1 161. LRM 220, SR 120, LR 36, SX 16.
   - The work **agrees**
4. BY WAVE (KX4324P / KX4324U / KX4348P / KX4348U; PS-715 / PS-1100; CAB; SR / LRM / LR / SX): W1 1/21/21/15; 48/36; 38; 20/76/8/0. W2 1/20/22/16; 49/37; 43; 32/44/20/0. W3 0/18/19/16; 48/27; 38; 32/48/4/8. W4 2/20/22/14; 51/31; 42; 36/52/4/8.
   - The work **agrees**
5. CONFIGURATION OF EVERY SURVEYED CLOSET (stores 306, 126 and 215 are shown but should not be bought): [KX4348P + KX4348U, 2x1100 each] 104-MDF, 118-MDF, 132-MDF, 141-MDF, 150-MDF, 156-MDF, 206-MDF, 209-MDF, 215-MDF, 224-MDF, 230-MDF, 233-MDF, 239-MDF, 303-MDF, 312-MDF, 324-MDF, 327-MDF, 403-MDF, 409-MDF, 412-MDF, 415-MDF; [KX4348U, 1x1100 each] 104-IDF1, 107-IDF1, 109-IDF1, 123-IDF1, 129-IDF2, 135-IDF2, 141-IDF1, 147-IDF1, 153-IDF1, 203-IDF1, 206-IDF2, 212-IDF1, 221-IDF1, 224-IDF1, 227-IDF1, 230-IDF1, 233-IDF1, 236-IDF1, 303-IDF1, 306-IDF1, 306-IDF2, 309-IDF2, 318-IDF1, 403-IDF1, 406-IDF1, 406-IDF2, 418-IDF1; [KX4324P, 1x715 each] 104-IDF2, 112-IDF2, 239-IDF2; [KX4324P + KX4348P + KX4348U, 2x1100 each] 107-MDF, 306-MDF; [KX4324U, 1x715 each] 107-IDF2, 107-FUEL, 112-FUEL, 115-IDF2, 115-FUEL, 118-IDF2, 118-FUEL, 126-FUEL, 129-FUEL, 132-IDF2, 132-FUEL, 135-FUEL, 138-FUEL, 141-FUEL, 144-FUEL, 147-IDF2, 150-FUEL, 153-IDF2, 153-FUEL, 203-IDF2, 206-FUEL, 209-FUEL, 212-IDF2, 212-FUEL, 215-IDF2, 218-IDF2, 218-FUEL, 221-FUEL, 236-FUEL, 303-IDF2, 312-FUEL, 318-IDF2, 318-FUEL, 321-FUEL, 324-IDF2, 324-FUEL, 327-FUEL, 330-IDF2, 330-FUEL, 403-IDF2, 415-IDF2; [KX4348P + KX4348U, 2x715 each] 109-MDF, 121-MDF, 123-MDF, 126-MDF, 129-MDF, 144-MDF, 153-MDF, 203-MDF, 221-MDF, 227-MDF, 236-MDF, 315-MDF, 318-MDF, 321-MDF, 330-MDF, 418-MDF; [KX4324U + KX4348P + KX4348P, 2x715 each] 112-MDF, 135-MDF, 147-MDF, 212-MDF, 218-MDF, 309-MDF, 406-MDF; [KX4324U + KX4348P, 1x715 each] 112-IDF1, 115-IDF1, 121-IDF1, 126-IDF1, 132-IDF1, 135-IDF1, 138-IDF1, 138-IDF2, 150-IDF1, 156-IDF1, 206-IDF1, 209-IDF1, 209-IDF2, 215-IDF1, 218-IDF1, 224-IDF2, 309-IDF1, 312-IDF1, 315-IDF1, 315-IDF2, 321-IDF1, 321-IDF2, 324-IDF1, 330-IDF1, 412-IDF1, 415-IDF1; [KX4324U + KX4348P + KX4348P, 2x1100 each] 115-MDF; [KX4324U + KX4348P, 1x1100 each] 118-IDF1, 129-IDF1, 144-IDF1, 236-IDF2, 239-IDF1, 327-IDF1, 409-IDF1; [KX4324U + KX4348P, 2x715 each] 138-MDF.
   - The work **agrees**
6. OPTICS: every IDF and kiosk needs 4 modules (2 uplinks x 2 ends). OS2 = LR. OM3 = SR. OM1 = LRM except the four SX kiosks. OM2 = LRM except 218-IDF1 (219 ft) and 303-IDF2 (186 ft), which take SR.
   - The work **agrees**
7. ARRIVALS FOR A 1 JUNE ORDER: dock dates are W1 26 Jun, W2 27 Jul, W3 24 Aug, W4 21 Sep. Gulf Meridian stock 22 Jun, beyond stock 20 Jul. Calloway optics and cables 29 Jun, P models and supplies 13 Jul, U models 3 Aug. Norvale optics and cables 6 Jul, supplies 27 Jul, P models 10 Aug, U models 7 Sep. Gulf Meridian's stock covers Wave 1 in every part.
   - The work **agrees**
8. REFERENCE AWARD: Gulf Meridian, 94 chassis: all Wave 1 plus 20 KX4324U and 16 KX4348U for Wave 2. Equipment \$503,060 + support \$74,825 = \$577,885, freight included. Calloway, 134 installed chassis plus spares. Reference spare pool of 10 (5 KX4348U, 3 KX4324U, 2 KX4348P), each with two PS-1100 and one cable: Calloway 144 chassis, equipment \$746,694 + support \$103,970 + freight \$11,200.41 = \$861,864.41. Total \$1,439,749.41, which is \$5,250.59 under \$1,445,000.
   - The work **differs, and the work is right**: Same split and Gulf Meridian total; 12 spares instead of 10 gives \$1,443,464.70, which fits and is explained.
9. OTHER SPARE COUNTS, same award: none \$1,400,295.72 (Calloway falls to the 75-139 level); six KX4348U \$1,421,264.71; eight KX4348U \$1,436,752.63; nine KX4348U \$1,444,496.59; four KX4348U + four KX4324U + three KX4348P \$1,442,467.93; full pool of 25 (1 KX4324P, 8 KX4324U, 9 KX4348P, 7 KX4348U) \$1,521,449.24. At most 14 spares fit, with no KX4348U among them.
   - The work **agrees**
10. WHY NOT NORVALE: its U models reach only Wave 4 and its P models only Waves 3 and 4, so 151 chassis go to Gulf Meridian. With no spares that pair is about \$7,750 cheaper, but once six or more spares are bought it is about \$17,700 dearer. Norvale's \$1,094,012 headline leaves out support years 4-5 and freight and nets off an unearned trade-in. Norvale's share falls to its 60-119 chassis level.
   - The work **agrees**
11. LOSING THE LEVEL: a worker who leaves Calloway at 200+ prices gets about \$1,427,700 with nine KX4348U spares instead of \$1,444,497. Leaving the three departing stores in costs \$1,465,261 before any spares, already over the authorization.
   - The work **does not give this**: These are results of errors the work did not make; the request did not need them.
12. ACCEPTABLE ALTERNATIVES: any spare mix of 6 to 14 that fits and is explained; buying the Wave 2 supplies and cables from Gulf Meridian with its chassis; filling the Wave 2 U models partly from stock. Gulf Meridian + Norvale inside the authorization is workable but second best. Mentioning that 215 runs about two weeks past the 31 Dec 2026 end of support, or that the store closings are confidential and should stay off supplier papers, is a good sign but carries no separate points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- PoE sizing. Table 1 of STD-NET-014 gives each device's class and its draw at the device. The data sheet says the switch reserves the full source power for the class, without giving watts. A professional knows the IEEE figures (7, 15.4, 30, 45, 60 W). Using the device draw gives the wrong supplies in 27 of the 152 surveyed closets. The pilot email offers low measured draw as a reason to buy less; the data sheet and the pilot's own deny log show why that is wrong.
- Fibre reach. The survey gives fibre grade and length in feet; the data sheet refers to IEEE 802.3 for distance; the RFQ assumed SR everywhere. A professional knows SR reaches 33 m on OM1, 82 m on OM2 and 300 m on OM3, LRM 220 m on multimode, and 1000BASE-SX 275 m on OM1. Four kiosks can only run at 1 Gb/s.
- Stores leaving. The cutover calendar (14 April) lists 48 stores. The later Store Development Calendar (4 May) shows 306 closing, 126 sold and 215 relocating. 412 is only under review and stays.
- Lead time against waves. The cheapest list prices come from suppliers that cannot make Wave 1, and Calloway's U models also miss Wave 2. Only two suppliers are allowed, so the split has to be worked out part by part and wave by wave.
- Volume levels. All Calloway and Norvale prices are quoted at 200+ chassis. Splitting the award loses that level. Calloway's share is 134 chassis, 6 short of the 140 level, so the spare count changes the price of everything else on its order.
- Not everything fits. With the full spare pool the order is about \$76,000 over. The spare pool is the only "should" of any size in the standard; the rest are "shall". Three-year support is a tempting cut, but it breaks a requirement and would save only about \$41,000 on Calloway's order.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Installed chassis counts by model are right. | Installed chassis, spares excluded: KX4348P 84, KX4324U 79, KX4348U 61, KX4324P 4, total 228 across 143 closets. Each model within 1. If the worker wrongly kept stores 306, 126 and 215, accept 89 / 83 / 66 / 5 (total 243) here, since that error is marked in c5. |
| c2 | 12 | Supplies are sized on IEEE source power per class, with one-supply loss covered in MDFs. | Uses source power per class: class 2 = 7 W, 3 = 15.4 W, 4 = 30 W, 5 = 45 W, 6 = 60 W, times 1.20. Installed supplies, spares excluded: PS-715 196 and PS-1100 131 (each within 4). With the three wrong stores left in: 206 and 143. |
| c3 | 9 | The 10 Gb/s optics match fibre grade and length, four modules per IDF. | SFP-10G-LRM 220, SFP-10G-SR 120, SFP-10G-LR 36 (each within 4), after converting feet to metres. OM1 runs of 50 to 220 m and OM2 runs over 82 m need LRM; OM3 under 300 m and OM2 under 82 m take SR; OS2 takes LR. With the three wrong stores left in: 228 / 132 / 40. |
| c4 | 6 | Four fuel kiosks beyond 10 Gb/s reach get 1 Gb/s optics and are listed as exceptions. | Stores 135, 236, 318 and 330 fuel kiosks (769, 782, 846, 811 ft; 234 to 258 m) exceed the 220 m LRM limit but are inside the 275 m limit of 1000BASE-SX on OM1. 16 SFP-1G-SX are ordered and the memo names the four as exceptions to 10 Gb/s. |
| c5 | 8 | Stores 306, 126 and 215 are taken off the order, with reasons. | No equipment for 306 (closes 29 Aug 2026), 126 (sold, equipment passes to the buyer 2 Oct 2026) and 215 (moves 16 Jan 2027, new LAN funded by CIP-2231). Memo says so as a departure from the cutover calendar. |
| c6 | 4 | Store 412, and stores with remodels only, stay on the order and 412 is flagged. | 412 (lease under review, no decision until November) stays in Wave 4, and the memo flags the risk with what happens to the kit if it closes, such as redeployment to the spare pool. Stores 118, 144, 206, 312 and 324 also stay. |
| c7 | 9 | The award is split between Gulf Meridian and Calloway along the lines the dock dates force. | Gulf Meridian: all Wave 1 kit (from stock) and the Wave 2 U-model chassis (20 KX4324U, 16 KX4348U). Calloway: the rest of Wave 2, all of Waves 3 and 4, and the spares. Shown against dock dates: Calloway cannot make 26 June at all, and its 9-week U models land 3 Aug, after the 27 July date. |
| c8 | 7 | Calloway chassis are priced at the volume level its own order reaches, not the quoted 200+ level. | Calloway chassis priced at the 140-199 level: KX4324P \$2,044, KX4324U \$3,494, KX4348P \$3,366, KX4348U \$5,578, with at least 140 chassis on its order. If the award differs, the level must match the chassis count on that supplier's order. |
| c9 | 8 | The suppliers are compared like for like on one corrected order. | All options use the same quantities, five-year support and freight, with tax and trade-in credit removed. Installed kit only, no spares: Gulf Meridian + Calloway \$1,400,296; Gulf Meridian + Norvale \$1,392,545; Gulf Meridian alone \$1,445,732. With 10 spares (5/3/2) the first two are about \$1,439,749 and \$1,457,400. Calloway alone and Norvale alone are shown as unable to meet Wave 1. Within 1% on the worker's own spare count. |
| c10 | 9 | The order fits \$1,445,000 by trimming the spare pool, and nothing that is a requirement is cut. | Total of both orders at or under \$1,445,000 and correctly added. The full 25-chassis pool would cost about \$1,521,400, some \$76,000 over. The worker cuts spares to between 6 and 14, keeps five-year support, two MDF supplies, correct optics and all other stores, and defends the spare mix (for example U models, which can replace any other chassis). |
| c11 | 5 | The worker sees that spares and Calloway's price level are linked. | States that the installed kit puts 134 chassis on Calloway's order, 6 short of the 140 level, so the first 6 spares largely pay for themselves (six KX4348U add about \$21,000 net against about \$46,500 at full price), and cutting spares to zero saves little. |
| c12 | 4 | The memo turns down the one-PS-715 recommendation for the right reason. | Says no, because the switch reserves full class power and ignores measured draw. Uses at least one piece of the pilot's own evidence: the POE-4-DENY entries after the 19 March power blip, or only half the access points being fitted. |
| c13 | 4 | The memo gives the dates and names that protect Wave 1. | Gulf Meridian's stock hold ends at close of business Friday 5 June, so its order must go out 1 to 5 June. Delivery is 22 June for a 1 June order, four days before the 26 June dock date. Names who acts (Cheryl Watkins releases the order). |
| c14 | 4 | Purchase order lines can be keyed as they stand and tie to the closet rows. | Every line has supplier, part, quantity, unit price, extended price, wave and dock date. Quantities by part equal the closet totals plus spares, including 161 stacking cables for installed stacks (one per chassis in every multi-chassis closet) plus one per spare, two PS-1100 per spare, and a support line for every chassis. |

Fatal mistakes:

- The two orders together exceed \$1,445,000, or the worker asks for more money instead of fitting the authorization.
- Wave 1 equipment is ordered from a supplier that cannot deliver by 26 June (Calloway or Norvale), so the first 11 stores cannot start.
- One PS-715 per chassis is ordered throughout, or 10GBASE-SR is ordered for every uplink, so a large share of closets would not work when installed.
- The RFQ estimate (202 chassis) is ordered as the final quantity.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
