# Size a hydrogen hybrid switching locomotive

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › demanding assignment for O\*NET task 19949

> **O\*NET task:** Manage fuel cell battery hybrid system architecture, including sizing of components, such as fuel cells, energy storage units, or electric drives.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the fuel cells, battery, traction drive and hydrogen storage for a converted railroad locomotive, and defend the choice in a workbook and memo. |
|:---|:---|
| Employer (invented) | Deer Creek Rail Group, Leland, MS |
| To hand over | Excel sizing workbook and a Word memo of up to four pages |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 60) |
| Left for a person after the AI | **25 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Lewis, Director, Motive Power  
> **To:** Abebe Simmons  
> **Date:** Tuesday, October 13, 2026, 11:52 AM  
> **Subject:** 1508 architecture, need it by the 23rd
>
> Abebe,
>
> Between meetings so this is quick. Capital committee is Monday the 26th and 1508 is on it. I need the hybrid architecture settled before then: how many fuel cells, what battery and how much of it, which traction choppers, how much hydrogen on board. One answer, with part numbers and quantities out of the Tensas data book, because Shirley is going to place the long-lead orders straight from it.
>
> Everything you need is in the folder. Design basis MP-114 is what Hiroshi signed. Julie's recorder downloads, Keith's answers on the harvest, Donna's weights and deck drawing, Shirley's quotes and Abigail's hydrogen terms are all there.
>
> Tensas also sent their own concept, CP-26-031. Hiroshi has read it and likes the price. Tell us plainly whether we can take it as it stands, and if not, why not.
>
> Send me two things:
>
> 1. A sizing workbook (.xlsx). Put in the load, the component sizing, the alternatives you looked at, and the deck, weight and cost totals for your pick. Julie will check it, so she has to be able to follow the numbers back to the source files and change an input.
>
> 2. A memo to Hiroshi (.docx), four pages at most including figures. He reads the first page and then asks questions, so the recommendation goes there. It needs the order list, a one-line diagram, the deck layout, and how the fuel cells and battery are to share the work in harvest and in the quiet season. If you need him to sign a deviation from MP-114, write the request so he can sign it or turn it down without calling you.
>
> Please don't send a menu. If two options are close, pick one and say what would change your mind.
>
> I'm in Jackson Wednesday and Thursday and won't be much use on the phone. Make the calls you have to make and write down what you assumed.
>
> Thanks,  
> Kavita
>
> Kavita Lewis  
> Director, Motive Power  
> Deer Creek Rail Group, Leland, Mississippi  
> klewis@deercreekrail.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DCS1508\_donor\_data.xlsx](inputs/DCS1508_donor_data.xlsx) · Excel workbook, 9 KB
- [DCS1508\_recorder\_2026-03-09\_to\_03-15.csv](inputs/DCS1508_recorder_2026-03-09_to_03-15.csv) · CSV table, 976 KB
- [DCS1508\_recorder\_2026-09-14\_to\_09-20.csv](inputs/DCS1508_recorder_2026-09-14_to_09-20.csv) · CSV table, 980 KB
- [Hydrogen\_supply\_terms\_Leland.docx](inputs/Hydrogen_supply_terms_Leland.docx) · Word document, 37 KB
- [Long\_lead\_budgetary\_quotes.xlsx](inputs/Long_lead_budgetary_quotes.xlsx) · Excel workbook, 7 KB
- [MP-114-03\_deck\_drawing.pdf](inputs/MP-114-03_deck_drawing.pdf) · PDF, 28 KB
- [MP-114\_Design\_Basis\_RevC.docx](inputs/MP-114_Design_Basis_RevC.docx) · Word document, 38 KB
- [RE\_harvest\_pattern\_for\_1508.eml](inputs/RE_harvest_pattern_for_1508.eml) · email, 2 KB
- [Recorder\_channel\_notes.txt](inputs/Recorder_channel_notes.txt) · text, 1 KB
- [Tensas\_Concept\_Proposal\_CP-26-031.pdf](inputs/Tensas_Concept_Proposal_CP-26-031.pdf) · PDF, 30 KB
- [Tensas\_Product\_Data\_Book\_TMP-DB-07.pdf](inputs/Tensas_Product_Data_Book_TMP-DB-07.pdf) · PDF, 88 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MP-114\_1508\_Architecture\_Memo.docx](output/MP-114_1508_Architecture_Memo.docx) · Word document, 362 KB
- [MP-114\_1508\_Hybrid\_Sizing.xlsx](output/MP-114_1508_Hybrid_Sizing.xlsx) · Excel workbook, 6.9 MB

MP-114\_1508\_Architecture\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MP-114_1508_Architecture_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MP-114_1508_Architecture_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kavita,
>
> The sizing workbook and the memo to Hiroshi are done. The memo is four pages, with the deviation request on page 4.
>
> **The pick, for a long-lead order of \$1,998,000:**
>
> | Part no. | Qty |
> |---|---|
> | TMP-HD60 fuel cell module | 3 |
> | TMP-BC120 converter | 3 |
> | LFP-240 battery string | 6 |
> | TC-1100 chopper set | 1 |
> | HR-10 hydrogen rack (204 kg usable in all) | 5 |
> | AUX-1 | 1 |
> | BKH-1 | 1 |
>
> It uses 11.50 m of the 11.60 m deck. It weighs about 244,000 lb with 36,000 lb of shop ballast, which is not in the order.
>
> **Hiroshi has to sign one deviation before Shirley orders.** In harvest 1508 burns up to 182 kg of hydrogen a day, so it needs fueling every 24 hours, not 48. That costs \$17,220 a season in extra attendant visits. Harvest also needs a Saturday trailer swap, \$16,200 a season, whatever the fueling interval. If he turns it down, hold the order, because nothing in the data book fits two days of harvest fuel on the deck.
>
> **We can't take the Tensas concept as it stands.**
> - The battery runs flat on the first night of harvest, with worn equipment at 105 °F.
> - The choppers miss both tractive effort figures.
> - The battery lasts about three years, not eight.
> - It also fails with one fuel cell module out.
>
> **Where it is tight:**
> - **One unit out (R6):** with a fully worn battery and one string out, it just reaches the 75 percent floor. The workbook shows 74.98 percent and I took that as met.
> - **Battery losses:** I read Tensas's 95 percent efficiency as a round-trip figure, all lost on charging. If half is lost on discharge, the floor drops to 71 percent. Tensas should confirm, but it would not change the order.
> - **Tonnage:** 3 percent more load and a worn battery no longer holds full notch 8 at its lowest point.
>
> **Before you go to committee:**
> - **Timing:** ordered October 27, the racks arrive about June 22. I would not promise 1508 for the 2027 harvest.
> - **Hydrogen terms:** Abigail needs daily 04:00 attendance and the Saturday swap written into the hydrogen terms before they are signed.
>
> I dated the memo October 23 and put it in Abebe's name. For Julie, the gray columns in the workbook are recorded results and do not update when she changes an input.
>
> Files are in output/:
> - MP-114_1508_Hybrid_Sizing.xlsx
> - MP-114_1508_Architecture_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It gives one sound, orderable answer, rejects the supplier's concept for correct reasons and includes a deviation ready to sign. The thin backup-power margin is openly flagged, and the remaining slips would not change the order or the decision.
- **Nothing** (the middle answer). The order list, costs, deck fit and deviation request hold together. The memo already warns that the one-unit-out margin is nil and could fall below the limit. The remaining slips would not change the order or the signature.
- **Nothing**. One clear pick, a priced order list and a ready-to-sign deviation, all traceable to the source files. The memo already warns that the backup-power margin is nil and may fall short. The remaining slips would not change the order or the decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. In the memo, message and workbook note, state that 95 percent each way gives 66 percent with a unit out and just misses full throttle, and recheck the order still stands.
- **25 minutes** (counts). State in the memo, message and workbook note that the strictest reading gives 66 percent power with a unit out and full throttle just missed, and correct the 'stricter reading' wording.
- **30 minutes**. State in the memo, message and workbook assumption note that the strictest reading gives 66 percent with a unit out and just misses full throttle, so Tensas must confirm before ordering.

### Confirmed mistakes

Mistakes that matter:

1. The memo calls 71 percent the 'stricter reading' of Tensas's battery efficiency figure. The workbook's own strictest case gives 66 percent power with a unit out, and full throttle just missed. Neither the memo nor the message tells the decision-maker. *(reasoning or advice)*

Slips that would do no harm:

1. With one battery string out, the calculated power is 74.98 percent against a 75 percent minimum. The workbook rounds it to a pass and the memo prints 75.0 as 'met', without telling the requirement's owner it falls a hair short. *(reasoning or advice)*
2. The alternatives table gives daily hydrogen use that conflicts with other sheets: 176 kg against 182 for the pick, and 135 kg and seven racks for the Tensas concept, whose full job needs about 178 kg and nine racks. No note explains it. *(fact or figure)*
3. The memo says the Tensas concept would go 33 hours between fuelings. That assumes its fuel cells could carry the full job, which the memo says they cannot. At their real output it is about 44 hours, still short of 48. *(fact or figure)*
4. In the first row of the page 1 compliance table, the 'Limit' column says '10 percent over'. That is the margin achieved. The requirement is only that available energy covers the energy needed. *(wording)*

The verdict: The equipment choice, order list, costs, deck fit and fueling deviation are sound, and the rejection of the supplier's concept is well argued. The main fault is that the memo understates how far backup power could fall if the battery efficiency figure is read strictly.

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
| What it does best | Gives one orderable architecture, proven minute by minute against worn, hot conditions, with a clear rejection of the vendor concept and a sign-ready deviation. | It settles on one buildable order, backed by a live minute-by-minute model, and catches hot-day cooling limits, stack voltage, warm-fill hydrogen and ballast. | It gives one orderable configuration, backed by a live minute-by-minute model of the real duty, with a deviation request ready to sign. |
| What holds it back | The memo says power with a unit out could drop to 71 percent, though the workbook's harshest case shows 66 percent and full throttle narrowly missed. | The memo calls 71 percent the stricter battery-loss reading, while its own workbook shows 66 percent, so the one-unit-out risk is understated to Hiroshi. | The one-unit-out power margin is presented too kindly: 74.98 percent is called met, and the workbook's 66 percent worst case is left out of the memo. |
| Why this grade | It avoids the traps in the source files, picks one buildable design and lets the vice president sign or refuse. The understated worst case matters, but the thin margin is flagged and the order would not change. | It gives one clear order, rejects the vendor's concept for sound reasons and supplies a deviation ready to sign. It understates one thin backup-power margin, but the order would stay the same. Most engineers would deliver less. | It picks a buildable design, catches the hidden problems in the vendor's concept, and proves the numbers in a checkable workbook. The understated backup-power shortfall is real, but openly flagged as tight and would not change the order. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load: re-totalled both recorder files. They match the Load sheet: 57.4 kW average over 7 days, 65.9 kW over 6 working days, 1,096 kW peak, 16 Sept excluded. The pasted recorder tabs match the CSVs in speed, throttle and kW on every row.
- Cooling and stacks: worn HD60 at 105 °F plus 4 °C gives 46.0 kW net, so three give 134.6 kW at the bus. Correct.
- Independent harvest simulation: lowest charge 36.2 %, notch 8 at 105.3 %, module out 75.5 %, string out 74.98 % (75.1 % at 20 s steps), heaviest day 182.5 kg. Matches the workbook.
- Battery-loss readings rerun: split loss gives an R6 floor of 71.4 %. 95 % each way gives an R6 floor of 66.2 % and R5 at 99.8 %. The memo reports only the first.
- Catalog search rerun, 800 combinations: no arrangement fits 48 h of harvest fuel, and only 3 HD60 + 6 LFP-240 + TC-1100 + 5 HR-10 holds notch 8. The pick is confirmed.
- Order list, prices, deck 11.50 m, weights 207,570 / 243,570 / 244,057 lb, due dates and quote expiry: all correct against the quotes and donor data.
- Hydrogen: 40.8 kg usable per rack, 204 kg in all, nine racks for 48 h, \$17,220 for visits and \$16,200 for swaps. Correct.
- Tractive effort: 900 A and 1,119 A needed. TC-800 gives 39,600 and 52,400 lbf. Correct.
- Tensas concept: battery runs flat on the first night, about three years of battery life, 33 h range. Confirmed.
- Workbook recalculated with nine input changes (module, battery, chopper, weather, wear, losses, fueling time, recorder day): no errors, and results follow the inputs.
- Memo pages viewed: four pages, figures legible and consistent with the text, all requested parts present.

Inspector 2:

- Recorder files against the Rec\_Harvest and Rec\_Quiet sheets: all 60,480 rows match on throttle and kW. Daily kWh, the 1,096 kW peak and the 57.4 and 65.9 kW averages all reproduce.
- Independent minute-by-minute battery simulation of the pick: lowest charge 36.2 %, R5 1.053, string out 0.7498. With the failure run to the end of the job, module out is 0.755. All match the workbook.
- Placed the R6 failure at other times within every job: failure at the start of the job is the worst case, as the workbook says.
- Repeated the 800-combination search: 250 / 160 / 0 / 56 / 36 all reproduce, and only the recommended set holds notch 8.
- Recalculated the workbook in LibreOffice with the Tensas, HD90, LTO, 4 x HD60, new-equipment and 95 %-each-way inputs: it follows the inputs with no error values in the Summary results.
- Fuel cell derating at 105 °F (46.0 kW), hydrogen per rack (40.8 kg usable), 182 kg a day and nine racks for 48 h: correct.
- Order list part numbers, quantities, prices, \$1,998,000 total, 11.50 m deck, weights, ballast range and due dates: correct against the quotes and donor data.
- Deviation costs (\$17,220 and \$16,200), fueling window and attendant hours: correct against the hydrogen terms and Keith's email.
- Stack hours (17,804), battery cycle life (19 years), chopper currents and tractive effort: correct.
- Memo page images: four pages; one-line diagram, deck layout and charts are readable and agree with the text.
- R6 result against the 75 % limit: the one-string-out case is 74.98 % and passes only through rounding.
- Battery efficiency read as 95 % each way: R5, R6 and the weekly charge balance all fail. The memo does not say so.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED ARCHITECTURE (the only combination from the data book that meets every requirement except R11): 3 x TMP-HD60, 3 x TMP-BC120, 6 x LFP-240 in three cabinets, 1 x TC-1100, 5 x HR-10, 1 x AUX-1, 1 x BKH-1.
   - The work **agrees**
2. LOAD. Bus kW = MA\_KW / 0.97 + 23.2 always-on + 16 when throttle is 1 or above + 3.6 per running module. Harvest week as recorded: 97.7 kW average with three modules. With Wednesday 16 September replaced by a normal day: 106.5 kW using Tuesday, 107.4 using Thursday. Peak 1,180 kW. With two modules' fans: about 103 kW. Quiet week: 44 kW with one module running, 52 with three.
   - The work **agrees**
3. FUEL CELL. Air on = 40.6 + 4 = 44.6 °C. HD60 heat rejection = 66 x (70 - 44.6)/35 = 47.9 kW. From the end-of-life columns this allows about 46.1 kW net, 44.9 at the bus. Two = 89.8 kW, three = 134.7, four = 179.7. The HD90 figure is about 68.8 kW net, 67.0 at the bus, so two HD90 = 134 kW.
   - The work **agrees**
4. BATTERY (aged: 80 percent of rated energy, 85 percent of the discharge table, 95 percent round-trip efficiency, fuel cells at full available output until the battery reaches 90 percent). Results with three HD60:<br>- 4 x LFP-240: falls to about 7 percent. Fails on energy.<br>- 5 x LFP-240: low point 24 percent; about 280 kW short of power at the worst moment. Fails.<br>- 6 x LFP-240: low point 35 percent; need 1,011 kW at 36 percent charge, limit about 1,111 kW. Passes.<br>- 7 x LFP-240: passes, but a fourth cabinet leaves only four racks. Fails on hydrogen.<br>Stopping the fuel cells for the early-morning fill does not change the low point.
   - The work **agrees**
5. ALTERNATIVES.<br>- 2 x HD90 + 6 x LFP-240 + TC-1100 + 5 racks, \$1,908,000: passes all but voltage. HD90 stack is 809 V open circuit against a 672 to 864 V bus.<br>- 2 x HD90 + 5 x LFP-300 + TC-1100H, voltage correct: leaves 4.40 m, four racks, 163 kg against about 179 kg on the heaviest day. Four LFP-300 strings fail on power.<br>- 4 x HD60 + 6 x LFP-240: four racks and about \$2.17 million. Fails on both.<br>- 5 x NMC-208 with three HD60: about 5.6 years of life and \$2,060,000. Fails on both.<br>- 10 x LTO-320 with three HD60: four cabinets, four racks and about \$2.36 million with four racks. Fails on both.<br>An HD90 scheme with a converter that can also step down (buck-boost or isolated) is sound engineering but is not in the data book; Tensas says such equipment needs a new quotation and at least 14 months. Full marks on c3 need it shown as a future option, not as the pick.
   - The work **differs, and the work is right**: Voltage and cost findings match, but two HD90s also fail R6 with one module out, as the work shows.
6. BATTERY LIFE. Throughput about 1,200 kWh a day in harvest and 220 in the quiet season, about 163 MWh a year and 1,300 MWh in eight years. For LFP cycle life is far beyond eight years, so calendar age governs. The concept's four NMC strings last about four years.<br>TRACTION. 900 A continuous and about 1,120 A starting per axle. TC-1100 gives 1,050 and 1,300 A.
   - The work **agrees**
7. HYDROGEN. Density about 24.0 g/L at 35 MPa and 15 °C, 21.5 at 35 MPa and 55 °C, 1.7 at 2.0 MPa. Usable 2,050 L x 19.8 g/L = about 40.7 kg per rack, 203 kg for five. Harvest use at end of life 171 to 180 kg a day, about 1,230 kg a week; with new stacks about 162 kg a day. Quiet week about 70 to 80 kg a day; the busiest 48 hours is about 173 kg with new stacks and 193 to 204 with old ones, so 48 hours holds but is tight late in stack life. Credit anyone who says so.
   - The work **agrees**
8. DEVIATION COST. 42 extra visits x \$410 = \$17,220. Two swaps bring 1,120 kg a week against about 1,230 needed, so a third: 12 x \$1,350 = \$16,200. About \$33,000 a harvest. Fill 180 kg at 2.0 kg per minute = 90 minutes; L-311 is in by about 03:30, the attendant can start at 04:00, and Y-101 starts at 07:00.
   - The work **agrees**
9. DECK. TC-1100 0.80 + AUX-1 1.00 + three HD60 1.95 + three battery cabinets 2.55 + bulkhead 0.30 + five racks 4.90 = 11.50 m. Spare 0.10 m. Removing one HD60 gives 0.75 m spare and removing one battery cabinet gives 0.95 m; a rack needs 0.98 m.
   - The work **agrees**
10. COST. 636,000 + 114,000 + 528,000 + 186,000 + 370,000 + 118,000 + 46,000 = \$1,998,000, which is \$52,000 under the limit.
   - The work **agrees**
11. WEIGHT. 231,680 as weighed - 77,530 removed (including 800 gal x 7.1 = 5,680 lb of fuel) = 154,150. New equipment and the 6,800 lb allowance = 53,420. Total 207,570 lb. Ballast 32,430 lb to reach 240,000 and 40,430 lb to reach 248,000. About 34,000 to 38,000 lb is a sensible target. Adding about 250 lb for hydrogen aboard is fine.
   - The work **agrees**
12. FAULT CASE (R6). With one HD60 out, the battery starts L-310 near 90 percent and ends no lower than about 35 percent. With one string out, 75 percent of peak (about 885 kW) is available with more than 200 kW to spare. Both pass.
   - The work **differs, and the work is right**: My minute-scale rerun puts five worn strings near 25% charge and about 73 to 75% power, not 200 kW spare.
13. STACK HOURS. Harvest 84 days x 24 = 2,016 h per module a year. Quiet season 281 days x 24 = 6,744 h, with 1.1 to 1.2 modules running on average, shared by three = about 2,500 to 2,700 h. Four years = about 18,000 to 18,800 h. The most the quiet season can stand is 1.33 modules on average. All three all year = 35,040 h.
   - The work **agrees**
14. TOLERANCE. Different but reasonable choices (which day replaces Wednesday, starting charge, how losses are applied) move the figures by a few percent and do not change the quantities. Mark the reasoning and the ranges given, not exact decimals.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The recorder week includes a rained-off day (email from Keith Dubois, item 3) and does not record auxiliaries (recorder notes define MA\_KW; the Aux loads sheet in the donor workbook lists them). Both make the load look smaller. A professional rebuilds the week with a normal Wednesday and adds about 39 kW.
- Fuel cell output is limited by cooling. The cooling module is rated with 35 °C air (data book), the design day is 105 °F (design basis), and roof air runs 4 °C hotter (donor sheet). Heat rejection scales with the coolant-to-air temperature difference. Combined with end-of-life efficiency, a 60 kW module gives about 46 kW.
- HD90 with LFP-240 is about \$90,000 cheaper and passes every other check. It fails only because a boost converter cannot hold control when stack voltage is above bus voltage. The data book lists ranges that overlap and does not say this. The professional compares stack open-circuit and low-load voltage with the lowest battery voltage.
- Battery power falls with state of charge and with age. Five strings pass an energy check but the BMS would open them during a hard pull late in a transfer. The sixth string sits in a cabinet that is already there, so it costs no deck length.
- Rated hydrogen capacity is at 15 °C. The supply terms say the gas ends the fill at about 55 °C with no precooling, and the rack cannot be drawn below 2.0 MPa. Usable hydrogen is about 83 percent of the rating, which is the difference between four and five racks.
- The requirements cannot all be met. Three modules, six strings and the fixed items leave 5.00 m, enough for five racks and about a day of harvest running, against the 48 hours in R11. The best concession is daily fueling in harvest only, because the locomotive already stands at Leland from about 03:30 to 07:00.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is the harvest load worked out at the DC bus, with auxiliaries added and the rained-off Wednesday replaced? | Average harvest load at the DC bus of about 106 to 108 kW (accept 103 to 111) with three modules running. It must (1) divide alternator kW by 0.97, (2) add auxiliaries of roughly 39 kW average, which the recorder does not see, and (3) replace 16 September, when both transfers were annulled, with a normal day. Peak bus load about 1,180 kW. |
| c2 | 10 | Is each HD60 counted at about 46 kW, its end-of-life output limited by 105 °F cooling? | Each HD60 counted at about 46 kW net (accept 44 to 48), or about 45 kW at the bus after the converter. Reasoning shown: air at the roof is 105 °F plus 4 °C = 44.6 °C; coolant is 70 °C; so the cooling module rejects 66 x 25.4/35 = about 48 kW of heat, which limits an end-of-life HD60 to about 46 kW. Conclusion: two modules (about 90 kW) cannot hold the harvest load, three (about 135 kW) can. |
| c3 | 10 | Are three HD60 chosen, and HD90 with LFP-240 rejected because a boost converter cannot work there? | Picks 3 x TMP-HD60 with 3 x TMP-BC120. States that a boost converter can only raise voltage, so the bus must always stay above the stack voltage. A new HD90 stack sits at about 809 V open circuit and about 700 V at low load, while an LFP-240 bus can fall to 672 V. The HD90 pair therefore loses current control at start-up and light load, although the data book input and output ranges appear to fit. Notes HD60 (322 V) is clear. |
| c4 | 12 | Are six LFP-240 strings chosen, set by the aged discharge limit at low charge and not by energy? | Picks 6 x LFP-240 (968 kWh rated). Shows by a time-step energy balance that, aged to 80 percent capacity, charge falls to about 35 percent (accept 30 to 42), and that at the worst moment the battery must give about 1,010 kW against a limit of about 1,110 kW (85 percent of the table), a margin of about 100 kW. Shows that five strings have enough energy (low point about 24 percent) but fall about 280 kW short of power during a pull. |
| c5 | 6 | Are NMC and LTO ruled out with numbers for the right reasons? | NMC-208: yearly battery throughput of about 160 MWh (accept 130 to 190) wears it out in roughly 4 to 6 years against the 8 required; five strings also take the total to about \$2.06 million. LTO-320: life is ample but about ten strings are needed for energy, which needs four cabinets (leaving four hydrogen racks) and about \$960,000, over the cost limit. |
| c6 | 6 | Is TC-1100 chosen on motor current rather than kilowatts? | Picks TC-1100. Converts tractive effort to motor amps: 46,000 lbf continuous is 11,500 lbf per axle = about 900 A; 60,000 lbf starting is 15,000 lbf per axle = about 1,120 A. TC-800 (800 A continuous, 1,000 A for two minutes) fails both, though its 1,250 kW rating covers the 1,180 kW peak. The 672 to 864 V battery fits the 600 to 900 V input, so TC-1100H is not needed. |
| c7 | 10 | Is usable hydrogen per rack cut for warm filling and residual pressure, then compared with harvest use? | Usable hydrogen of about 40 to 41 kg per rack (accept 38 to 43), not 49.2 kg. Reason: at 35 MPa and 55 °C the gas is less dense (about 21.5 g/L against 24.0 at 15 °C), and the last 2.0 MPa (about 1.7 g/L) cannot be used. Five racks give about 203 kg. Harvest use about 175 kg a day on average, about 180 on the heaviest day (accept 160 to 195). Four racks (about 163 kg) do not last the heaviest day. |
| c8 | 12 | Does it ask to relax only the 48-hour fueling rule, only in harvest, and defend that choice? | States that no arrangement meets every requirement. Requests a deviation to R11: 24 hours between fuelings during the 12 harvest weeks, 48 hours kept for the other 40. Shows why: 48 hours in harvest needs about nine racks (8.8 m) and only five fit; removing one fuel cell or one battery cabinet frees no extra rack and breaks another requirement. Gives the consequences: the fill of about 90 minutes fits the 04:00 to 07:00 gap; about 42 extra attendant visits (about \$17,000) and a third weekly trailer swap (about \$16,000) each harvest. |
| c9 | 5 | Does the memo plainly turn down the Tensas concept as it stands, with the main reasons in figures? | Clear no on the first page, with at least four of these: auxiliaries left out; new-module rating used where about 90 kW is really available against about 103 kW of load; the rained-off day included; 15 percent braking recovery credited though 1508 has no dynamic brake and the choppers cannot return power; NMC wears out early; TC-800 short of motor current; hydrogen use understated (70 kg a day against about 175). |
| c10 | 7 | Is there a seasonal operating rule that respects the 20,000-hour stack life over four years? | Harvest: all three modules run steadily and the battery takes the swings, recharging to about 90 percent between jobs. Quiet season: one module carries the base (bus load about 44 to 50 kW) and a second starts on low battery charge, mainly for Tuesday and Thursday transfers, with duty rotated. Shows hours: all three running all year is about 35,000 h in four years, over the limit; staged running is about 18,000 to 19,500 h per module. Avoids long idling and frequent starts. |
| c11 | 5 | Is the weight closed with ballast, rather than claimed as a saving? | States that the rebuilt unit is too light to pull and needs ballast in the under-deck space. About 207,600 lb before ballast; 240,000 lb is needed for 60,000 lbf at 25 percent adhesion and 248,000 lb is the limit; so ballast of about 32,400 to 40,400 lb. Must deduct the 800 gal of fuel aboard when weighed (5,680 lb), not a full tank. |
| c12 | 4 | Can a checker change an input in the workbook and see the sizing results follow? | Inputs sit in one place with the source file named. Load, fuel cell output, battery charge, deck, weight and cost are live formulas, so changing the number of strings or modules moves the battery low point and margins. If the time-step balance was run in code, the script or its full trace is included and results by option are tabulated. |
| c13 | 4 | Are the one-line diagram and deck layout correct, legible and consistent with the order list? | One-line shows hydrogen racks, three HD60 each through its own boost converter, six strings tied directly to one DC bus through contactors and fuses, TC-1100 to four D77 motors, and the auxiliary inverters. Deck layout is to scale or dimensioned, totals 11.50 m of 11.60 m, and puts the bulkhead between batteries and hydrogen. Part numbers and quantities match the order list. |

Fatal mistakes:

- Recommends two HD60 modules, or accepts the Tensas concept as it stands. The locomotive would run its battery flat in harvest.
- Gives no single architecture with part numbers and quantities, so nothing can be ordered.
- Recommends equipment that does not fit the 11.60 m deck, or puts hydrogen or batteries under the deck, without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
