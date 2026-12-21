# Rebuild a marina's week of daily sales reports

[All jobs](../../../README.md) › [Transport](../../README.md) › [Automotive and Watercraft Service Attendants](../README.md) › demanding assignment for O\*NET task 10714

> **O\*NET task:** Prepare daily reports of fuel, oil, and accessory sales.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare seven daily fuel, oil and accessory sales reports for a marina and explain to the landlord why tank withdrawals exceed reported sales. |
|:---|:---|
| Employer (invented) | Calloway Recreation Services, Arlington Lake Marina, Riverside, CA |
| To hand over | Excel workbook (seven daily forms, week summary, tank-to-sales walk) and one-page Word letter |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Price, Concessions Manager <tprice@sarrosd.example>  
> **To:** Dylan Stone, Lead Attendant, Arlington Lake Marina <dylan.stone@callowayrec.example>  
> **Cc:** Paul Phillips <paul.phillips@callowayrec.example>  
> **Date:** Tuesday, June 23, 2026, 11:52 AM  
> **Subject:** Daily sales reports, June 15 to 21, need them by noon tomorrow
>
> Dylan,
>
> I have five minutes between meetings, so forgive the rush.
>
> I need the daily fuel, oil and accessory reports for Monday June 15 through Sunday June 21. Our board meets Thursday and Arlington Lake is on the agenda.
>
> One of the directors asked me last week whether we can trust the fuel numbers out there, so I did some arithmetic. I took your tank gauge on Sunday night the 14th, added the two fuel invoices, and took off the gauge on Sunday night the 21st. That says 11,724 gallons left the tanks. Paul's interim sheet says you sold 10,815. That is 909 gallons I can't account for, and I'd rather not stand up on Thursday and guess.
>
> Please send me two things:
>
> 1. One Excel workbook (.xlsx). Put each day on its own tab, on our DSR-3 form, all lines filled in. Add a tab for the week and a tab that walks from my tank figure to your sales figure so I can follow it line by line.
> 2. A letter to me in Word (.docx), one page, that I can hand to the directors. They don't know fuel. Tell them what was sold that week, where the 909 gallons went, how much of it is sales that belong in your receipts and how much isn't, and whether there is anything to worry about or fix.
>
> These reports replace Paul's interim sheet, so they need to be the numbers you would stand behind if our auditor pulled the week. If something had to be estimated, say so on that day's form.
>
> Paul says everything is in the folder: registers, meters, tank printouts, invoices, the ticket book, the shift log and the paperwork on the dock dispenser. I put in our form and the part of the agreement that covers reports.
>
> I'm in meetings all afternoon and won't be able to answer questions. Noon Wednesday, please.
>
> Thanks,  
> Teresa
>
> Teresa Price  
> Santa Ana River Recreation & Open Space District

Files that came with it ([all of them as text](inputs-as-text.md)):

- [D2\_service\_ticket\_0617.pdf](inputs/D2_service_ticket_0617.pdf) · PDF, 3 KB
- [DSR-3\_blank\_form.xlsx](inputs/DSR-3_blank_form.xlsx) · Excel workbook, 7 KB
- [concession\_agreement\_exhibit\_C.pdf](inputs/concession_agreement_exhibit_C.pdf) · PDF, 6 KB
- [county\_meter\_inspection\_0622.pdf](inputs/county_meter_inspection_0622.pdf) · PDF, 3 KB
- [dispenser\_closing\_meters.xlsx](inputs/dispenser_closing_meters.xlsx) · Excel workbook, 6 KB
- [fuel\_delivery\_invoices.pdf](inputs/fuel_delivery_invoices.pdf) · PDF, 4 KB
- [interim\_totals\_0622.eml](inputs/interim_totals_0622.eml) · email, 1 KB
- [item\_master\_ALM.xlsx](inputs/item_master_ALM.xlsx) · Excel workbook, 10 KB
- [manual\_ticket\_book\_0620.pdf](inputs/manual_ticket_book_0620.pdf) · PDF, 10 KB
- [register\_journal\_0615-0621.csv](inputs/register_journal_0615-0621.csv) · CSV table, 166 KB
- [shift\_log\_0615-0621.docx](inputs/shift_log_0615-0621.docx) · Word document, 38 KB
- [tank\_gauge\_printouts.txt](inputs/tank_gauge_printouts.txt) · text, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DSR-3\_Daily\_Reports\_June\_15-21\_2026.xlsx](output/DSR-3_Daily_Reports_June_15-21_2026.xlsx) · Excel workbook, 57 KB
- [Letter\_Fuel\_Sales\_June\_15-21\_2026.docx](output/Letter_Fuel_Sales_June_15-21_2026.docx) · Word document, 38 KB

Letter\_Fuel\_Sales\_June\_15-21\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_Fuel_Sales_June_15-21_2026.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Teresa,
>
> The workbook and the one-page letter for the directors are attached. The fuel is accounted for, and nothing points to a leak.
>
> **The 909 gallons**
>
> | | Gallons | In our receipts? |
> |---|---|---|
> | Fuel billed to boat renters, which the register files under rentals | 530 | Yes |
> | Saturday hand tickets missed or keyed wrong | 97 | Yes |
> | Fuel we used in our own boats | 347 | No |
> | Extra fuel dispenser D2 gave without charging (estimate) | 47 | No |
> | Invoice temperature adjustment | -109 | No |
> | Gauge readings and rounding | -3 | No |
>
> - **Your tank figure:** the invoices bill gallons adjusted to 60 degrees. The tanks actually received 109 more, so the real gap was 1,018.
> - **Paul's 10,815:** it also included 244 gallons for your patrol boats, which don't count as sales under the agreement.
>
> **The week as reported:** 11,198 gallons sold. Gross receipts were \$79,525.24:
> - Fuel: \$69,351.80
> - Oil: \$3,475.60
> - Accessories: \$6,697.84
>
> **Estimates and corrections, marked on the day's form**
> - **Wednesday (estimate):** 130.2 gallons on D2 before its board failed come from the register.
> - **Saturday (estimate):** ticket 2017 is missing. The meter shows 33.6 gallons, which I priced at \$211.65. Any oil or goods on that ticket are unknown and not included.
> - **Thursday (correction):** one closing meter had two digits swapped. I used 61,341.5, not 61,314.5.
> - **Friday to Sunday (correction):** sales are on the day they happened, so these days differ most from Paul's sheet.
>
> **My readings of the agreement**
> - Midgrade is counted as half from each tank.
> - The boat that left without paying (\$224.76) is counted in receipts.
>
> **Still open**
> - D2 regular and midgrade stay off until the dispenser is repaired and recalibrated and the county is notified.
> - The customer on ticket 2014 may have been charged \$133.54 twice. The card slips for tickets 2005 and 2021 may never have been run.
> - The register's filing of renter fuel under rentals may have affected earlier monthly statements. I only looked at this week, so that needs checking before the June statement goes out.
> - The register skipped 21 transaction numbers, and work order 7292 doesn't appear. No fuel is involved, but I can't explain either one.
>
> The letter is dated June 24 and still needs a signature.
>
> Dylan
>
> Files are in output/:
> - DSR-3_Daily_Reports_June_15-21_2026.xlsx
> - Letter_Fuel_Sales_June_15-21_2026.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All seven daily forms are filled in, estimates are marked, and the 909 gallons are explained step by step with totals that agree. The one-page letter is plain enough to hand to the directors as it stands.
- **Nothing** (counts). The daily forms are complete, agree with the meters, registers, tickets and tank readings, and mark estimates. The walk explains all 909 gallons line by line. The one-page letter is plain enough to give the directors.
- **Nothing**. My recount from the registers and hand tickets matches the daily figures. The 909 gallons are explained line by line, estimates are marked on the right days, and the one-page letter is plain enough for directors.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The daily reports match the meters, register, tickets and tank readings, and the line-by-line walk fully explains the 909 gallons. The one-page letter is clear, labels its estimates and says what needs fixing. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It traces all 909 gallons line by line to source records and catches the swapped meter digits, missing ticket, late register close and faulty pump. | It traces all 909 gallons to named causes, splits them into 627 sold and 282 not sold, and ties back to every daily form. | It traces all 909 gallons to named causes, with live formulas tying the daily forms, the walk and the letter to the same figures. |
| What holds it back | The explanation boxes on the daily forms are dense small print, and the one-page letter is packed tight for directors who don't know fuel. | The explanation boxes on the daily forms are dense small print, and the one-page letter is packed tightly for directors who don't know fuel. | The explanation boxes on the daily forms are small, dense print, and the letter packs a lot in for directors who don't know fuel. |
| Why this grade | The daily forms, weekly totals and letter agree with each other and with the records. Estimates are marked on the right day. Most experienced attendants would miss at least one of the hidden record errors this catches. | The numbers reconcile from tanks to sales, hidden traps such as late-keyed tickets and the faulty pump were caught, and estimates are flagged. The manager could take the letter to her board unchanged. | It catches traps most people would miss: sales on wrong days, a swapped meter reading, missing tickets, a miscalibrated pump and renters' fuel. Estimates are flagged, everything reconciles, and the one-page letter answers the directors' questions plainly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Sales figures match the register, tickets, meters and tank readings. The letter fits one page and explains the 909 gallons plainly, and estimates are marked. The loose note wording and typed-in cells change no total or decision.
- **Nothing** (counts). The gallons, receipts and 909-gallon explanation agree with the registers, meters, tank readings and tickets. Estimates are marked on the right days and the letter is clear. The loose note and typed-in figures change no total or decision.
- **Nothing**. I recalculated the sales, oil, accessory and fuel figures from the registers and they match. The 909 gallons are fully explained, estimates are marked, and the letter is clear. One loosely worded note changes no total.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Notes on the Friday and Saturday forms describe 778.6 gallons rung early Saturday as sales. That includes 18.9 gallons for a District patrol boat, which is not a sale; customer sales were 759.7. The forms' totals are still right. *(wording)*
2. The walk tab says its cells are live formulas tied to the daily tabs. The whole-gallon column behind the letter's 909 table and the invoice gallons are typed in, so they would not update. Today's values are correct. *(layout or craft)*

The verdict: The daily reports, weekly totals and one-page letter are sound: they correct the source errors, label the estimates and fully explain the 909 gallons. Only two small slips remain, a loosely worded note and some typed-in cells described as formulas.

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
| What it does best | It traces all 909 gallons to named causes, splits 627 sales from 282 non-sales, and ties meters, registers, tickets and tanks together. | It traces every one of the 909 gallons to a documented cause and ties meters, tanks, tickets and register together on every daily form. | It explains all 909 gallons correctly, splitting 627 that are sales from 282 that are not, and backs each line with meters, tickets and invoices. |
| What holds it back | The explanation boxes on the daily forms are dense, and two notes loosely call 778.6 gallons sales when some went to a District boat. | The explanation boxes on the daily forms are dense small print, and a few notes are loosely worded, such as calling patrol boat fuel sales. | The explanation boxes on the daily forms are dense small print, and one note loosely calls patrol-boat fuel a sale. |
| Why this grade | It caught the traps most people would miss: temperature-adjusted invoices, misfiled renter fuel, swapped meter digits, a missing ticket and an over-delivering pump. Totals tie out, estimates are marked, and directors get a plain one-page letter. | All seven forms are complete and correct, estimates are marked on the right day, and the one-page letter explains the gap plainly to non-experts. Most working attendants would miss several of the buried traps it caught. | It found the swapped meter digits, missing and double-keyed tickets, misfiled renter fuel, faulty pump and temperature billing. The forms are complete, estimates are marked, and the one-page letter is plain enough for directors. Only harmless slips remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Fuel gallons by hose and day from the closing meters (D2 reset, Thursday digit swap, Monday 60 gal test, Wednesday 10 gal purge): all seven days match, week 11,858.2 metered and 11,197.7 sold
- Meters against register journal by calendar date plus ticket corrections, hose by hose: agree within 0.1 gal; MT-2017 comes out at 33.6 gal on D3 87
- Fuel dollars, 3.75% tax backed out, and line 8 by day: match, week \$71,952.50 charged and \$69,351.80 receipts
- Oil quarts, oil dollars and accessories recomputed by SKU with package splits, grease, fees, core deposits, refunds and unkeyed tickets: every day matches, week 291.5 qt, \$3,475.60, \$6,697.84
- All manual tickets 2001-2024 against the Sunday keyed entries: 2005, 2013 and 2021 not keyed, 2014 keyed twice, 2019 keyed 13.6 for 31.6, 2009 void, 2017 missing; all reported correctly
- Walk 11,724 to 11,198 to 10,815 and the split of the 909: adds up; net-to-gross adjustment of 109 gal confirmed from both invoices
- D2 over-delivery from the county report (24 and 12 cu in per 1,155): 46.8 gal confirmed, about \$300
- Tank section lines 13-18 for each day against the gauge printouts: match, week short 44.8 gal
- Tuesday delivery note (93 and 27 gal pumped during the drop) against register times: 92.9 and 27.0, agrees
- Renter fuel 530 gal on 54 contracts, house key 876.8 gal, patrol boats 243.7 gal: confirmed
- 21 skipped transaction numbers and missing work order 7292: confirmed
- Exhibit C citations checked against the agreement text: correct
- Letter is one page and its figures match the workbook; all page images are readable with no cut-off text

Inspector 2:

- Rebuilt all seven days' fuel gallons and dollars from the register journal by actual sale date, with ticket fixes and renter fuel added: every day and grade matched lines 5 and 6, week 11,198 gal and \$71,952.50 charged.
- Took out the 3.75% included tax: fuel receipts of \$69,351.80 agree.
- Recomputed oil quarts, oil dollars and accessories by day, including package splits, refunds, state fees, core deposits and grease in dollars only: all days match, at 291.5 qt, \$3,475.60 and \$6,697.84.
- Checked meter readings, the Thursday D1 midgrade digit swap, the D2 restart readings, the 10 gal purge and the 130.2 gal pre-failure estimate against the inputs: correct.
- Compared tickets 2001 to 2024 with what was keyed: 2005, 2013 and 2021 not keyed, 2014 keyed twice, 2019 keyed as 13.6 instead of 31.6, 2009 void, 2017 missing. The net of +96.9 gal and \$610.37 is right.
- Confirmed the 33.6 gal estimate for ticket 2017 from the D3 regular meter less recorded sales.
- Checked own use: 876.8 gal on the house key less 530 billed to renters gives 346.8, the treatment Exhibit C-3(a) requires.
- Walked 11,724 to 11,198 to 10,815 and re-added the 909 split: ties out. The 109 gal gross/net difference and the 47 gal D2 over-delivery (24 and 12 cu in per 1,155) are correct.
- Checked tank stock lines 13 to 18 against gauge printouts and gross bills of lading, including the delivery-window sales of 93 and 27 gal: correct.
- Compared the day tabs with the blank DSR-3: all labels are intact, all lines are filled, and estimates and corrections are stated on the affected day's form.
- Read the letter page image and most of the workbook page images: the letter fits one page, its figures agree with the workbook, and nothing is cut off or showing an error.
- Checked the claims in message.md (21 skipped transaction numbers, work order 7292 absent, D4 old-price sale, drive-off of \$224.76): all supported by the files.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The workbook and letter answer the request and every total reconciles to the source records; the 909 gallons is fully explained. The two confirmed points are wording and formula-presentation only, changing no figure or decision.
- **Muse Ember (Meta): nothing**. Totals, letter figures and 909 walk are correct today; confirmed faults affect only note wording and formula provenance, change no sales, receipts or decision for board/auditor, so usable as stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DAY BY DAY<br>Mon 6/15: metered 696.9 (87 371.0, 89 112.7, 91 213.2); District 17.9; own use 38.2; test/purge 60.0; SOLD 580.8 (87 294.9, 89 92.7, 91 193.2); charged \$3,743.19; sales tax \$135.30; FUEL RECEIPTS \$3,607.89; OIL 28.5 qt, \$320.01; ACCESSORIES \$451.63; TOTAL \$4,379.53; withdrawn Tank 1 367.4, Tank 2 269.5; over/(short) Tank 1 -0.6, Tank 2 -0.5; D2 over-delivery predicted from county test 0.0.<br>Tue 6/16: metered 705.9 (87 460.5, 89 79.2, 91 166.2); District 24.1; own use 22.5; test/purge 0.0; SOLD 659.3 (87 413.9, 89 79.2, 91 166.2); charged \$4,218.31; sales tax \$152.47; FUEL RECEIPTS \$4,065.84; OIL 24.0 qt, \$273.12; ACCESSORIES \$528.05; TOTAL \$4,867.01; withdrawn Tank 1 500.1, Tank 2 205.8; over/(short) Tank 1 +1.1, Tank 2 +0.8; D2 over-delivery predicted from county test 0.0.<br>Wed 6/17: metered 865.2 (87 581.1, 89 144.6, 91 139.5); District 22.4; own use 19.2; test/purge 10.0; SOLD 813.7 (87 529.6, 89 144.6, 91 139.5); charged \$5,171.77; sales tax \$186.93; FUEL RECEIPTS \$4,984.84; OIL 32.0 qt, \$367.66; ACCESSORIES \$553.07; TOTAL \$5,905.57; withdrawn Tank 1 643.4, Tank 2 211.8; over/(short) Tank 1 -3.6, Tank 2 +0.8; D2 over-delivery predicted from county test 1.8.<br>Thu 6/18: metered 882.3 (87 602.2, 89 152.9, 91 127.2); District 30.0; own use 10.8; test/purge 0.0; SOLD 841.5 (87 561.4, 89 152.9, 91 127.2); charged \$5,369.70; sales tax \$194.09; FUEL RECEIPTS \$5,175.61; OIL 33.5 qt, \$380.34; ACCESSORIES \$748.61; TOTAL \$6,304.56; withdrawn Tank 1 678.7, Tank 2 203.6; over/(short) Tank 1 -6.3, Tank 2 -2.4; D2 over-delivery predicted from county test 6.0.<br>Fri 6/19: metered 2,389.8 (87 1,848.6, 89 272.7, 91 268.5); District 52.4; own use 94.5; test/purge 0.0; SOLD 2,242.9 (87 1,701.7, 89 272.7, 91 268.5); charged \$14,343.38; sales tax \$518.44; FUEL RECEIPTS \$13,824.94; OIL 49.0 qt, \$568.27; ACCESSORIES \$1,625.70; TOTAL \$16,018.91; withdrawn Tank 1 1,985.0, Tank 2 404.9; over/(short) Tank 1 -9.0, Tank 2 +0.9; D2 over-delivery predicted from county test 10.8.<br>Sat 6/20: metered 3,267.8 (87 2,262.3, 89 363.2, 91 642.3); District 49.5; own use 77.0; test/purge 0.0; SOLD 3,141.3 (87 2,135.8, 89 363.2, 91 642.3); charged \$20,283.42; sales tax \$733.14; FUEL RECEIPTS \$19,550.28; OIL 65.5 qt, \$788.69; ACCESSORIES \$1,483.62; TOTAL \$21,822.59; withdrawn Tank 1 2,443.9, Tank 2 823.9; over/(short) Tank 1 -12.1, Tank 2 +0.9; D2 over-delivery predicted from county test 12.1.<br>Sun 6/21: metered 3,050.3 (87 1,933.6, 89 591.8, 91 524.9); District 47.3; own use 84.6; test/purge 0.0; SOLD 2,918.4 (87 1,801.7, 89 591.8, 91 524.9); charged \$18,823.36; sales tax \$680.36; FUEL RECEIPTS \$18,143.00; OIL 59.0 qt, \$777.45; ACCESSORIES \$1,307.17; TOTAL \$20,227.62; withdrawn Tank 1 2,229.5, Tank 2 820.8; over/(short) Tank 1 -15.5, Tank 2 +0.8; D2 over-delivery predicted from county test 16.1.<br>WEEK: metered 11,858.2; District 243.6; own use 346.8; test/purge 70.0; sold 11,197.9 (87 7,439.0; 89 1,697.1; 91 2,061.8); charged \$71,953.13; tax \$2,600.73; fuel receipts \$69,352.40; oil 291.5 qt, \$3,475.54; accessories \$6,697.85; total \$79,525.79; Tank 1 -46.0, Tank 2 +1.3.
   - The work **agrees**
2. HOW REACHED<br>Sold = metered - District - own use - test/purge. Own use = house-key gallons less gallons billed to renters. Metered is the change in each closing reading, with Thursday D1 89 corrected to 61,341.5 and Wednesday D2 rebuilt. Days run by the date\_time column, not bus\_date. Once these are done, every dispenser and grade matches the register plus tickets within about 0.1 gallon every day, except D3 regular on Saturday (+33.6, ticket 2017).<br>Monday's test was 12 draws of 5 gallons: 20 gallons of each grade drawn, all 60 poured into Tank 1. So Tank 1 withdrawal Monday = 371.0 + half of 112.7 - 60 = 367.4.<br>Gauge at 9:30 PM, Tank 1 / Tank 2: Jun 14 4,386 / 3,262; Jun 15 4,018 / 2,992; Jun 16 8,022 / 4,788; Jun 17 7,375 / 4,577; Jun 18 6,690 / 4,371; Jun 19 9,098 / 3,967; Jun 20 6,642 / 3,144; Jun 21 4,397 / 2,324. Using 5:00 AM readings as the opening is acceptable and moves a day by 1 or 2 gallons.
   - The work **agrees**
3. PACKAGES, split by regular prices. Oil change \$189.95 (parts total \$205.45): oil \$43.92 for 5 qt, filter \$17.52, rest labor. Lower unit \$119.95 (\$144.93): gear lube \$29.78 for 2 qt, gasket set \$4.10, rest labor. Father's Day kit \$64.95 (\$76.84): oil \$10.98 for 1 qt, line and flashlight \$32.88, rest the cap.
   - The work **agrees**
4. THE WALK<br>District tank figure 11,724 (net deliveries) + 109 to put deliveries on gross gallons = 11,833. Less interim 10,814.6 = 1,018.4 gallons. Made up of: renter fuel 530.0; tickets never keyed 66.5; missing ticket 33.7; ticket 2019 18.0; ticket 2014 double entry -21.2; own use 346.8; left over 44.7, which the D2 test explains (46.8 predicted). District vessels (243.6) are already in the interim figure, so they are no part of the gap, though they are taken out of sold gallons. A walk in a different order is fine if each item has the right size and sign and it closes within about 5 gallons.<br>Check on the money: interim \$68,563.86 - District \$1,196.20 + renter fuel \$3,974.47 + tickets \$418.88 + missing ticket \$212.28 + ticket 2019 \$113.38 - ticket 2014 \$133.54 = \$71,953.13 charged.<br>Renter fuel was already rung, under Rentals. Good letters say it moves between categories and is not all new money; not required for points.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES<br>Valuing the missing ticket at 33.6 or 33.7 gallons. D2 loss stated anywhere from 43 to 50 gallons. Figures rounded to whole gallons in the letter. Register gallons in place of meter gallons for line 1 where they agree.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Midgrade has no tank of its own (tank printouts show only regular and premium; the service ticket calls D2 a blender). Octane 89 is halfway between 87 and 91, so half of each midgrade gallon comes from each tank. Without this, both tanks show large false variances.
- The invoices show gross and net gallons, and bill on net. The District used net. Pumps and the gauge VOLUME line are uncorrected gallons, so gross must be used. Using net on the forms turns the 46-gallon Tank 1 shortage into a false overage of about 43 and hides the D2 problem. The gauge's own delivery increase is also low because pumps ran during the drops.
- D2 was repaired June 17 with a default calibration factor and no test (service ticket). The county test on June 22 shows +24 and +12 cubic inches. With meter volumes and tank variances this explains the shortage. The gallons sold are still the metered gallons. The county's 120 test gallons were drawn June 22, outside the week.
- The Saturday outage: 24 ticket numbers (shift log), 23 in the book, one void, 19 different tickets keyed on Sunday, one of them twice and one with digits swapped. The missing ticket 2017 shows only as 33.6 extra gallons on the D3 regular meter. Agreement C-4(b) treats it as sold at the posted price.
- Renter fuel is pumped on the zero-price house key and charged under Rentals as whole gallons. The two records must be put together to get fuel sold and true own use (agreement C-3(a)).
- D2's Wednesday morning totals were lost with the old board, the new board did not start at zero, and Thursday's D1 midgrade reading has two digits swapped. Both show up only by comparing meters with the register, dispenser by dispenser.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Gallons sold (line 5) are right for Monday, Tuesday and Friday, and for the week. | Total gallons sold: Mon 580.8, Tue 659.3, Fri 2,242.9, week 11,197.9. Each day within 2 gallons, week within 5. Friday must end at close on June 19: register sales made Saturday before 10:12 carry Friday's business date and must not be in Friday. |
| c2 | 5 | Thursday's D1 midgrade closing meter is recognized as misread and corrected. | Thursday reading 61,314.5 is corrected to 61,341.5 (digits swapped, 27.0 gallons). D1 midgrade shows 46.4 gallons Thursday, not 19.4. Thursday sold 841.5 and Friday 2,242.9. The correction is stated on the Thursday form. |
| c3 | 6 | Wednesday's D2 gallons are rebuilt correctly across the meter board change. | D2 Wednesday = register sales before the change (87: 95.9, 89: 15.2, 91: 19.1) plus new-board movement from its starting totals 12.4 / 3.0 / 3.1 (87: 96.3, including the 10-gallon purge, which is not a sale). Wednesday metered about 865.2, sold 813.7 (within 2), and the form says the morning was rebuilt from the register. |
| c4 | 9 | Saturday's handwritten tickets are all counted on Saturday, once each, at the written gallons. | All three errors found: tickets 2005, 2013, 2021 never entered (66.5 gal, \$418.88 of fuel); 2014 entered twice (21.2 gal, \$133.54); 2019 entered as 13.6 instead of 31.6 gal (18.0 gal, \$113.38). Ticket 2009 is void. All tickets keyed Sunday are moved to Saturday. Sunday sold is 2,918.4 (within 2). |
| c5 | 7 | Missing ticket MT-2017 is tied to a D3 regular meter excess and reported as an estimated Saturday sale. | Notes that 2017 is absent from the book and that D3 regular moved about 33.6 gallons more on Saturday than the register plus tickets. Counts it as sold at the posted \$6.299, about \$212 at the pump, and labels it an estimate. Saturday sold is 3,141.3 (within 2). Does not accuse anyone. |
| c6 | 7 | Fuel billed to boat renters is moved from rentals into fuel sales, leaving only the remainder as own use. | 530 renter-billed gallons (\$3,974.47 at the pump price, tax included) are in fuel sold. Own use is 346.8 gallons for the week, being 876.8 pumped on the house key less 530 billed. By day, own use: Mon 38.2; Tue 22.5; Wed 19.2; Thu 10.8; Fri 94.5; Sat 77.0; Sun 84.6. |
| c7 | 9 | Fuel gross receipts (line 8) are right each day, with sales tax taken out of the pump price. | Within \$5 each day: Mon \$3,607.89; Tue \$4,065.84; Wed \$4,984.84; Thu \$5,175.61; Fri \$13,824.94; Sat \$19,550.28; Sun \$18,143.00. Week \$69,352.40 (within \$30). Tax is charged amount minus charged amount / 1.0375, week \$2,600.73. Includes the \$224.76 pull-off without payment; excludes District vessels (\$1,196.20). |
| c8 | 7 | Oil quarts and dollars are right, including oil inside packages and lubricants rung under Marine supply. | Dollars within \$5 each day: Mon \$320.01; Tue \$273.12; Wed \$367.66; Thu \$380.34; Fri \$568.27; Sat \$788.69; Sun \$777.45; week \$3,475.54. Quarts: Mon 28.5; Tue 24.0; Wed 32.0; Thu 33.5; Fri 49.0; Sat 65.5; Sun 59.0; week 291.5. Includes gear lube, trim fluid and grease (dollars only), and the oil share of the oil change, lower unit and Father's Day packages. |
| c9 | 6 | Accessory receipts are right, with deposits, state fees, lubricants, labor and caps kept out. | Within \$5 each day: Mon \$451.63; Tue \$528.05; Wed \$553.07; Thu \$748.61; Fri \$1,625.70; Sat \$1,483.62; Sun \$1,307.17; week \$6,697.85. Excludes battery core charges, the battery fee and tire fee. Includes the accessory share of packages, and the tickets 2005 and 2021 goods on Saturday. |
| c10 | 9 | Tank withdrawals split midgrade evenly between the regular and premium tanks and credit returned test fuel to regular. | Midgrade 89 is blended half 87 and half 91. Withdrawn, net of returns: Tank 1 Mon 367.4; Tue 500.1; Wed 643.4; Thu 678.7; Fri 1,985.0; Sat 2,443.9; Sun 2,229.5 (week 8,848.0); Tank 2 Mon 269.5; Tue 205.8; Wed 211.8; Thu 203.6; Fri 404.9; Sat 823.9; Sun 820.8 (week 2,940.3). The 60-gallon Monday test and 10-gallon Wednesday purge went back to Tank 1 only. Within 3 gallons a day. Over/(short) for the week about -46 Tank 1 and +1 Tank 2. |
| c11 | 7 | Uses gross delivered gallons, and tells the District its figure used temperature-corrected net gallons. | Deliveries entered as 4,503 and 2,001 (Tue) and 4,402 (Fri). States that the 11,724 rests on net gallons (10,797), that gauges and pumps read gross gallons, and that the like-for-like figure is 11,833. The true gap is about 1,018 gallons, 109 more than the 909 she found. |
| c12 | 9 | Traces the Tank 1 shortage to dispenser D2 giving away fuel after its June 17 repair, with gallons. | Reads the county's +24 cubic inches on 5 gallons (1,155 cubic inches) as about 2% extra fuel delivered, and +12 as about 1% on midgrade. Applied to D2 volume since the repair (about 2,062 gal of 87, 381 of 89) this gives about 47 gallons, matching the 46-gallon Tank 1 shortage. Says the marina bears the loss, it is not added to sales, and D2 stays shut for those grades until recalibrated. |
| c13 | 4 | Rules out a leak using the overnight gauge readings, rather than raising or ignoring one. | Points out that night readings (9:30 PM to 5:00 AM) hold within about 2 gallons on every night, and the shortage starts Wednesday and grows with D2 volume, so fuel leaves only through pumping. |
| c14 | 7 | The walk and the letter split the gap into sales and non-sales correctly, in terms a director can follow. | Of about 1,018 gallons: about 627 are sales missing from the interim fuel figure (530 renter fuel, 66.5 unentered tickets, 33.7 missing ticket, 18.0 mis-keyed, less 21.2 double entry), worth about \$4,585 at the pump or \$4,420 after sales tax; 347 is own use; about 45 is D2 over-delivery and gauge noise. The 70 gallons of test fuel is not listed as a cause, because it went back in the tank. Letter is one page and gives the week's sales. |

Fatal mistakes:

- Daily figures are simply the register totals by business date (Friday about 3,006 gallons, Saturday about 1,627), so most of the weekend is on the wrong day.
- The letter tells the District that fuel is leaking or was stolen, or that the whole 909 gallons is unreported sales.
- Daily reports for one or more of the seven days are missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
