# Map a grocer's new registers to the warehouse

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16124

> **O\*NET task:** Map data between source systems, data warehouses, and data marts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the mapping from a grocer's new register system to a shared warehouse and its marts, run a test export through it, and advise the reports manager. |
|:---|:---|
| Employer (invented) | Lakeshore Independent Grocers Exchange, Milwaukee, WI |
| To hand over | Excel mapping workbook, CSV of weekly category rows, and a Word note of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever picks up the Garza's mapping  
> **From:** Amber Robinson, Lakeshore Independent Grocers Exchange  
> **Date:** Tuesday, April 7, 2026
>
> Hello, and thank you so much for taking this on. My leave starts tomorrow and this is the one job I hate to leave half done.
>
> Garza's Market, one of our member grocers, has swapped its old TillPoint registers for a system called Basketline. We need a new mapping from Basketline into our warehouse, and on into the two marts, before their sales can appear in member reports again. Everything is in the folder: a two-week test export (register 3 at each store), Basketline's guide and code tables, our table definitions, our reference tables, the member rules, my TillPoint mapping and the email thread.
>
> Three things, please:
>
> 1. **basketline_mapping.xlsx**, for Terrence King, who will build the loader from it starting Monday. Keep the layout of my TillPoint mapping: one tab per target table (the four `dw` tables that registers feed and the two marts), one row for every target column, the code crosswalks, and a tab showing where each source column goes or why we don't use it. Every product in Garza's item file that counts as merchandise needs one of our categories. Where a Basketline class doesn't go to a single category, list the products one by one.
>
> 2. **category_week_garza.csv**, the `mart.category_week` rows this export should contribute for fiscal weeks 5 and 6, worked out with your mapping. Same columns as the table, including the ALL rows. Terrence will check his loader against it, so it has to come from the rules as you wrote them.
>
> 3. **note_to_diana.docx**, two pages at most, for Diana Dean, who runs member reports. She isn't a database person. Tell her what she can say to Gary Garza about his request in the thread, what will be different or missing in his reports from now on, and anything you need her, Gary or Svetlana to decide or send.
>
> Nobody will be able to answer questions before Monday, so where something is open, make the call, write down why, and carry on.
>
> You'll be great at this. I owe you a kringle when I'm back!
>
> Warmly,  
> Amber

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Basketline\_Export\_Guide\_5.2.pdf](inputs/Basketline_Export_Guide_5.2.pdf) · PDF, 14 KB
- [LIGX\_Member\_Data\_Rules.docx](inputs/LIGX_Member_Data_Rules.docx) · Word document, 40 KB
- [TillPoint\_to\_LIGX\_mapping\_v3.xlsx](inputs/TillPoint_to_LIGX_mapping_v3.xlsx) · Excel workbook, 20 KB
- [basketline\_code\_tables.xlsx](inputs/basketline_code_tables.xlsx) · Excel workbook, 10 KB
- [garza\_changeover\_thread.txt](inputs/garza_changeover_thread.txt) · text, 4 KB
- [item.csv](inputs/item.csv) · CSV table, 34 KB
- [ligx\_reference\_tables.xlsx](inputs/ligx_reference_tables.xlsx) · Excel workbook, 70 KB
- [ligx\_warehouse.sql](inputs/ligx_warehouse.sql) · SQL code, 7 KB
- [tkt.csv](inputs/tkt.csv) · CSV table, 208 KB
- [tkt\_adj.csv](inputs/tkt_adj.csv) · CSV table, 39 KB
- [tkt\_line.csv](inputs/tkt_line.csv) · CSV table, 872 KB
- [tkt\_tender.csv](inputs/tkt_tender.csv) · CSV table, 59 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [basketline\_mapping.xlsx](output/basketline_mapping.xlsx) · Excel workbook, 95 KB
- [category\_week\_garza.csv](output/category_week_garza.csv) · CSV table, 8 KB
- [note\_to\_diana.docx](output/note_to_diana.docx) · Word document, 39 KB

note\_to\_diana.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_diana.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="note_to_diana.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Amber, the mapping, the test rows and the note to Diana are done. I worked the category rows out twice, with two separate calculations from the mapping's rules, and they agree to the cent. Every loaded ticket also balances to its tender.
>
> **The files**
> - **`basketline_mapping.xlsx`** keeps your TillPoint layout. I added these tabs:
>   - **Row rules:** which tickets and lines are in or out, and the discount order.
>   - **Checks:** totals for Terrence to match.
>   - **Worked example:** one ticket taken through the discount rules.
>   - **Open items:** each call I made, why, and who can settle it.
>   - **item_check:** every item with its number and category.
>   - All 376 merchandise items have a category; 143 are new to the warehouse and go to Benjamin for review.
> - **`category_week_garza.csv`** has 153 rows: Lincoln weeks 5 and 6, and National week 6. The ALL rows show net sales of \$17,364.03, \$19,360.13 and \$8,825.97.
> - **`note_to_diana.docx`** is two pages.
>
> **Calls I made**
> - **Net sales is before manufacturer coupons.** The member rules require this, so it differs from TillPoint. Gary can still have his March comparison on the old basis, as a separate sheet. The test shows a difference of about 1%, with some categories much higher.
> - **National March 1–9 is not loaded, despite Homer's advice.** Those days are already in the warehouse from TillPoint. The March 10 TillPoint files never arrived, so I load that morning from Basketline's copy, with no discount or coupon detail.
> - **Scan-downs and coupon matching lower net sales.** Manufacturer coupons, paper or digital, do not.
> - **Cost and margin stay empty.** The export has only each item's latest cost, not the cost on the sale date.
> - **Phone numbers are not kept, even coded.** Most shopper IDs are now phone numbers, so Garza's household counts will be too low to use. GM card numbers are coded as before.
>
> **Needed from people**
> - **Svetlana, by April 17:** the full export for all registers, and the March 10 TillPoint files if they still exist. Later than that puts Gary's April 30 bank date at risk.
> - **Svetlana, when she can:** cost history, and a member number in place of phone numbers.
> - **Diana:** approve the report note before any new Garza's weeks go out. She should also check last year's week dates, because the folder had no 2025 calendar.
> - **Terrence:** delete the test `tkt.csv` and `tkt_tender.csv` once the loader is checked. They hold shopper phone numbers and partial card numbers.
>
> I left the "By" box in the version table blank for you. Enjoy your leave.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the category rows from the written rules and they matched the test file. Every product has a category, and the note answers Gary clearly. The wrong card count is only a side remark and changes nothing.
- **Nothing** (counts). I recalculated all 153 test rows from the written rules and they match. Every product has a sensible category, and the note answers Gary properly. The one wrong count is a side remark that changes no rule or figure.
- **Nothing**. Following its written rules, I recalculated the sales, discounts, coupons and basket counts in the test rows, and they matched. The categories and the note to Diana are sound. The one wrong card count is a side remark that changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A side note in the mapping says 53 of 56 loyalty cards seen at the National store also appear in its old-system history. Those 56 cards are Lincoln's; National had 18, of which 16 match. The rule for coding cards is still right. *(fact or figure)*

The verdict: The mapping is exact enough to build from, its rules reproduce every one of the 153 test rows, and the note answers Gary's request plainly and correctly. The only error found is a miscounted loyalty-card figure in a side note, which changes nothing.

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
| What it does best | It writes exact, ordered loading rules that catch the hidden traps, and backs them with test totals, a worked example and reasons for each decision. | Ordered, numbered rules catch nearly every trap in the data, and the test rows reconcile to them and to the tender. | Exact, ordered rules catch nearly every trap in the export, and the test rows and check totals follow from them to the cent. |
| What holds it back | The note to Diana is dense for a non-technical reader, and one side note gives loyalty card counts for the wrong store. | The note to Diana is dense for a non-technical reader, and one side count in the mapping is credited to the wrong store. | The notes are dense, and one side note gives a loyalty-card count for the wrong store. |
| Why this grade | The programmer can build from it and check his results. It avoids double counting, treats coupons properly, protects phone numbers and gives Gary a workable answer for his bank. Most professionals would miss several of these points. | The loader can be built from it as written, and the check figures hold. It avoids double-counting sales, protects shoppers' phone numbers and gives Gary an honest answer. Most professionals would miss several of these points. | The loader can be built directly from it. It avoids double-counting sales, treats coupons correctly, protects shopper phone numbers and gives Gary a workable answer. Most professionals would miss at least one of these; its only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt category\_week from inputs/ in separate code (local close date, post-voids, return signs, set and ticket discount sharing, tax in price, label weights): all 153 rows and every figure match
- Loaded tickets: 1,355, made up of 1,072 Lincoln, 249 National and 34 converted from March 10; every one balances to tender
- Counts in Row rules and Checks (voids, 329 non-merchandise lines, 7,770 lines, 60 date shifts, promo lines, tenders, item\_week totals): all match
- GTIN-14, scope and product key for all 387 items, including UPC-E, EAN-8 and scale labels: correct; 230 already in the warehouse with the same description, 143 new merchandise
- Categories: none differ from the steward's for existing products; new products agree with section 3 of the rules; no by-product item is missing
- SNR and EMP ticket discounts recalculated at 10% and 15% of the stated base: all 106 agree
- Converted tickets against load\_log: register 3 counts match for March 1 to 9, and the March 10 files are NOT RECEIVED, so the load decision holds
- Worked example, ticket 101313: shares, left-over cents and net of 3035 all correct
- Note to Diana: two pages, readable; coupon effect by category, week dates, Easter dates and store size figures hold
- Card overlap claim in fact\_ticket: does not hold as worded

Inspector 2:

- Recalculated all 153 category\_week rows from the raw CSVs using the mapping's rules R1-R15. Net, gross, discount, coupon, units, pounds and baskets all match to the cent.
- Recounted tickets in and out: 24 post-voids, 15 training, 8 account payments, 15 no-sales, 5 voided, 6 held, 24 cancelled sales and 496 already loaded. 1,355 are loaded, as the Checks tab says.
- Balanced every loaded ticket (net + non-merchandise + tax - coupons = tender). None are out of balance.
- Compared National's converted tickets with load\_log. Counts match for March 1-9, and the March 10 files are marked NOT RECEIVED, so leaving out 1-9 and loading 10 is right.
- Rebuilt the GTIN-14 and scope for all 387 items, including UPC-E, EAN-8 and scale labels. No differences; 230 are found in dim\_product and 143 are new.
- Checked categories for all 376 merchandise items against section 3 and dim\_product. No conflicts with the steward, and the renumbered counter items keep their old category.
- Checked time zone, clock change and date shifts. 60 tickets change date, 26 move from week 5 to 6, and 4 move from week 6 to 7, as stated.
- Checked the Checks tab totals, item\_week totals, adjustment counts and amounts, promo and loyalty counts, and the worked example. All agree.
- Checked that each target table and source column is covered by the mapping tabs and the Source use tab. None are missing.
- Checked the note to Diana: about 1% overall, 14% and 6% by category, 587 of 764, Easter dates, store sizes, weeks 5-9, and the two-page limit. All correct.
- Checked the supporting claims in the notes columns. One is wrong: the count of loyalty cards at National.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES ARE REACHED. Load tickets with status C and type S or R. Drop type P tickets and also the sale each names in orig\_tkt\_id. Drop T, A, N, V and H. For origin C, keep March 10 only. Use local time for the date; weeks 5 and 6 are March 1-7 and 8-14. Drop line voids and the lines they cancel. Drop service-desk classes 905-930 and the two bottle deposit items. Multiply native type R tickets by -1; converted returns are already negative. Gross = ext\_c, less tax\_c where tax\_incl\_fl = Y. Discount = line adjustments other than MCP and DGM, plus the mix-and-match amount shared over its set, plus ticket discounts shared over disc\_elig\_fl = Y lines by value after the earlier discounts, odd cents to the largest line. Net = gross less discount. Converted lines: gross = net = ext\_c, discount 0, coupon NULL. STORE TOTALS (ALL rows) in the order 0701 week 5 / 0701 week 6 / 0702 week 6. Net 17,364.03 / 19,360.13 / 8,825.97. Gross 18,052.30 / 20,199.68 / 9,216.99. Retail discount 688.27 / 839.55 / 391.02. Manufacturer coupons 157.10 / 196.40 / 76.00. Units 3,717 / 4,055 / 1,917. Pounds 901.55 / 997.74 / 446.33. Baskets 490 / 550 / 274. The 0702 week 6 figure covers March 10-14 only; March 8-9 are already in the warehouse from TillPoint. Grand total net 45,550.13. WHAT COMMON MISTAKES DO TO NET (same order). UTC date: -520.28 / -169.20 / -520.46. biz\_dt: +734.72 / -588.88 / 0. Fixed five-hour offset: -135.74 / +135.74 / 0. All converted tickets loaded: 0702 week 6 +3,220.97, plus a false 0702 week 5 of 9,421.40. No converted tickets: 0702 week 6 -732.87. Post-voids and their sales both kept: +1,004.82 / +592.14 / +328.84. Training kept: 0702 +655.76. Returns left positive: +227.92 / +130.46 / +95.96. Bottle deposits kept: -37.50 / -20.00 / -52.50. Commission sales (transfers, top-ups, lottery, bus passes) kept: +3,146.00 / +3,153.00 / +968.00. Tax left in price: +34.39 / +32.66 / +7.96. Coupon match treated as manufacturer money: +16.25 / +14.00 / +8.60. Scan-downs treated as coupons: +126.10 / +145.50 / +60.95. Manufacturer coupons taken off: -157.10 / -196.40 / -76.00. Set and ticket discounts ignored: +440.81 / +607.51 / +263.38. Matching products on gtin14 alone pushes scale items into other members' categories, for example 2050 falls to about 580 and 3030 rises to about 3,655. WHY. Under US GAAP a manufacturer's coupon is payment from a third party, so the retailer's sale is not lowered; a discount the store funds lowers it; a supplier's scan-down credit lowers cost of goods, so the lower price the shopper paid is still the sale. Goods sold on commission, gift cards, refundable deposits and donations are not the store's merchandise sales. GS1 reserves number systems 2 and 4 for use inside one company, so those numbers mean different products at different members. CODE EXAMPLE. 4672233 is UPC-E 04672233, which expands to UPC-A 046700000223, gtin14 00046700000223. NET SALES BY CATEGORY, 0701 week 5 / 0701 week 6 / 0702 week 6 = total. 1010: 340.17 / 382.21 / 170.04 = 892.42; 1020: 382.63 / 410.67 / 176.73 = 970.03; 1030: 274.99 / 311.09 / 84.40 = 670.48; 2010: 909.04 / 1052.65 / 472.08 = 2433.77; 2020: 197.73 / 318.71 / 89.29 = 605.73; 2030: 210.60 / 233.52 / 169.27 = 613.39; 2040: 803.51 / 997.68 / 448.59 = 2249.78; 2050: 1094.82 / 1383.83 / 520.87 = 2999.52; 2060: 863.68 / 915.75 / 258.80 = 2038.23; 2510: 1287.57 / 1655.63 / 745.01 = 3688.21; 3010: 298.69 / 271.55 / 177.03 = 747.27; 3020: 207.07 / 246.99 / 103.70 = 557.76; 3030: 853.27 / 697.73 / 410.06 = 1961.06; 3040: 172.48 / 158.47 / 115.23 = 446.18; 3050: 211.88 / 357.93 / 131.99 = 701.80; 3060: 144.99 / 111.45 / 52.53 = 308.97; 4010: 343.56 / 420.54 / 246.65 = 1010.75; 4020: 173.97 / 182.93 / 80.89 = 437.79; 4030: 418.63 / 427.51 / 197.18 = 1043.32; 5010: 282.89 / 260.83 / 112.66 = 656.38; 5020: 428.27 / 557.99 / 263.41 = 1249.67; 5030: 335.37 / 362.04 / 139.60 = 837.01; 5035: 129.95 / 155.63 / 93.66 = 379.24; 5040: 478.22 / 571.65 / 257.19 = 1307.06; 5050: 257.56 / 264.65 / 103.85 = 626.06; 5060: 155.61 / 143.86 / 81.02 = 380.49; 5070: 591.51 / 714.40 / 248.15 = 1554.06; 5080: 108.78 / 153.98 / 79.41 = 342.17; 5090: 348.40 / 353.45 / 180.39 = 882.24; 5100: 443.39 / 409.68 / 171.47 = 1024.54; 5110: 158.56 / 237.87 / 138.76 = 535.19; 5120: 71.97 / 85.52 / 30.95 = 188.44; 6010: 376.61 / 414.63 / 179.42 = 970.66; 6020: 191.89 / 213.15 / 110.75 = 515.79; 6030: 204.68 / 161.68 / 85.76 = 452.12; 6040: 450.73 / 349.27 / 212.62 = 1012.62; 6050: 126.02 / 128.75 / 58.80 = 313.57; 6060: 1140.60 / 1136.59 / 438.65 = 2715.84; 6070: 177.90 / 201.90 / 75.96 = 455.76; 7010: 108.05 / 256.40 / 153.83 = 518.28; 7020: 85.12 / 117.71 / 61.89 = 264.72; 7030: 141.98 / 157.19 / 87.49 = 386.66; 8010: 192.93 / 231.51 / 99.42 = 523.86; 8020: 201.42 / 211.10 / 151.60 = 564.12; 8030: 75.92 / 143.26 / 104.54 = 323.72; 8040: 145.40 / 76.91 / 70.19 = 292.50; 8050: 38.80 / 46.44 / 37.03 = 122.27; 8060: 256.30 / 150.60 / 77.42 = 484.32; 8070: 121.31 / 220.50 / 100.24 = 442.05; 9999: 348.61 / 334.15 / 169.50 = 852.26; ALL: 17364.03 / 19360.13 / 8825.97 = 45550.13. CLASSES THAT GO TO ONE CATEGORY: 110-1010, 120-1020, 140-1020, 150-1030, 230-2040, 240-2040, 250-2060, 310-2510, 320-2510, 330-3030, 340-2510, 350-4030, 360-4020, 370-4010, 420-3030, 440-3050, 450-3060, 540-5010, 550-5070, 560-5060, 580-5100, 590-5040, 595-5020, 610-6010, 630-6040, 655-6060, 660-6070, 720-7030, 730-2060, 810-8010, 820-8020, 830-8030, 840-8040, 850-8050, 860-8060, 990-9999. CLASSES THAT NEED A PRODUCT LIST: 130, 210, 220, 410, 430, 510, 520, 530, 570, 620, 640, 650, 710, 870, 880. ACCEPTABLE ALTERNATIVES. Any key that is unique across stores and against TillPoint keys. Converted tickets labelled source BL or TP. Post-voids handled by dropping both tickets or by loading the post-void with signs reversed, provided baskets are not counted. A different but stated way to share discounts; store totals do not change and category totals move by cents. loyalty\_hash left NULL until a secret exists. The 0702 week 6 coupon total may be shown as 76.00 with a warning that March 10 morning coupons are unknown, or as NULL with that reason.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Converted history overlaps the warehouse. The export holds National tickets for March 1-10 converted from TillPoint, and Basketline's installer says to load them all. The load log in the reference tables shows March 1-9 already loaded and March 10 not received. A professional loads only March 10 from the converted set.
- Who pays for each discount. The adjustment list mixes manufacturer coupons, the store's own match of those coupons, and supplier scan-downs. The member rules point to US GAAP without spelling it out. A professional knows only true manufacturer coupons leave net sales alone.
- Numbers that mean different things at different members. Garza's new scale labels (25001 and up) and in-store labels share numbers with other members' products in dim\_product, and the flag that told them apart is gone. A professional knows codes starting with 2 and 4 are private to a company and scopes them to M07.
- Old rules that look reusable but break. TillPoint's check-digit rule, ticket key and shopper hash each fail on Basketline data: codes already carry check digits and have lost leading zeros, receipt numbers restart at End of Day, and shopper identifiers are now phone numbers. A professional tests each old rule on the new data before carrying it over.
- The member's request conflicts with the group's definition. Gary wants coupons taken off as before; the rules and the group comparison need one definition. A professional keeps the definition, offers a labelled like-for-like figure and sizes the difference.
- Money that is not merchandise, some of it hidden. Service-desk classes are easy to see, but bottle deposits are rung in the Milk Cooler class. A professional reads the items as well as the class list.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Store-total (ALL) net sales in the CSV match the key for all three store-weeks. | All three ALL rows within \$1: store 0701 week 5 = 17,364.03; 0701 week 6 = 19,360.13; 0702 week 6 = 8,825.97. There is no 0702 week 5 row. Week 7 (four tickets closed after midnight on March 14, \$145.84) is left out or kept apart and labelled partial. |
| c2 | 10 | Net sales by category match the key for most categories. | Add each category's net sales over the three store-weeks. At least 45 of the 50 categories are within 2% or \$5 of the totals listed in 'answers'. |
| c3 | 9 | Only true manufacturer coupons stay out of the discount; coupon match and scan-down lower net sales. | The adjustment crosswalk or the net sales rule treats codes MCP and DGM as manufacturer coupons (to mfr\_coupon\_amt, net sales not lowered), and all nine others (ECP, EMP, FIV, MCX, MKD, MMX, PRV, SNR, VSD) as retail discount. CSV coupon totals on the ALL rows: 157.10, 196.40, 76.00. |
| c4 | 8 | The gtin14 rule handles full codes, short 6-7 digit codes, scale labels and converted tickets correctly. | All four are in the dim\_product rule. (1) Basketline codes already end in a check digit: left pad with zeros, do not add another. (2) Codes of 6 or 7 digits are UPC-E with the leading zero lost: pad to 8, expand to 12-digit UPC-A, then pad. (3) 12-digit codes starting with 2: set the five price digits to zero and work out a new check digit. (4) Converted tickets keep the TillPoint number, so the TillPoint rule (add a check digit) applies to them. Example: scanned 4672233 becomes 00046700000223. |
| c5 | 9 | Store-assigned numbers are scoped to M07, and product lookup uses gtin14 and id\_scope together. | With TillPoint's ITEM\_SRC flag gone, the rule works from the number: 12-digit codes starting with 2 (scale labels) or 4 (in-store labels) get id\_scope 'M07'; package codes and PLUs get 'G'. The lookup uses both columns, so Garza's 25001-series labels do not match members M03 or M09. CSV check: category 2050 totals about 2,999.52 and 3030 about 1,961.06. |
| c6 | 10 | Converted National tickets are loaded for March 10 only, and the load log is given as the reason. | Rule for origin\_cd = C: leave out March 1 to 9, because the load log shows those TillPoint files already loaded; load March 10 (34 tickets, \$732.87 net), because that day's TillPoint file is NOT RECEIVED. The mapping or note says so, setting aside Homer Garcia's advice to load everything. |
| c7 | 5 | Sale date comes from closed\_utc in Milwaukee time, with converted tickets left unshifted. | sale\_date\_key and sale\_ts\_local convert closed\_utc to America/Chicago with daylight saving (clocks changed March 8), not a fixed offset and not biz\_dt. Converted tickets already hold local time and are not shifted. |
| c8 | 6 | ticket\_nk is built from store and tkt\_id, not from the printed receipt number. | The key uses store (or site) plus tkt\_id, and the work says why the TillPoint pattern of store, date, register and receipt number fails: tkt\_no restarts at End of Day, not midnight, so numbers repeat within a calendar date (March 7, 8, 13 and 14), and tkt\_id repeats across the two stores. |
| c9 | 7 | Service-desk sales and bottle deposits go to nonmerch\_amt and stay out of net sales. | Classes 905, 910, 915, 920, 925 and 930 (gift cards, money transfers, phone top-ups, lottery, bus passes, donations) are all non-merchandise, and so are the two bottle deposit items (GLASS BTL DEP and GLASS BTL DEP RTN), which sit inside the Milk Cooler class 410. None of them gets a product category. |
| c10 | 6 | Phone numbers in loyalty\_ref are noticed and TillPoint's plain hash is replaced. | The work says most native loyalty\_ref values are shoppers' 10-digit phone numbers (620 of 798), so the TillPoint rule (plain SHA-256 with a known 'M07' prefix) could be reversed by trying every number. It asks for a keyed hash with a secret kept apart from the data, or leaves the column NULL until one exists. It also says shopper history will not join up where a card was replaced by a phone number. |
| c11 | 9 | The note answers Gary: keep the net sales rule, and give him a like-for-like figure. | Says no to changing net sales for one member, because the member rules define it for all and the group comparison depends on it. Offers a separate, labelled comparison: 2026 net sales less manufacturer coupons against 2025 as reported, since TillPoint figures had coupons taken off and cannot be split now. Gives the size in the test export: about \$429.50 on \$45,550.13, or 0.9%. |
| c12 | 4 | cost\_amt and gross margin are left empty, and cost history is requested. | cost\_amt is NULL, so gross\_margin\_amt is NULL. The work says why last\_case\_cost\_c cannot be used (latest case received, not cost on the sale date), tells Diana margin will be blank, and asks for Basketline's Cost History export. |
| c13 | 3 | Pounds and baskets on the ALL rows match the key. | Pounds within 1%: 901.55, 997.74, 446.33. Baskets within 2: 490, 550, 274. This needs scale-label weight worked out as label price divided by price per pound. |
| c14 | 4 | A programmer could build fact\_sales\_line from its tab alone, without asking anything. | The tab states all four: (1) which tickets and lines are dropped, including post-voids together with the sale each cancels, training, voided, held and line voids; (2) the sign is flipped on native returns but not converted ones; (3) tax is taken out of tax-in-price lines; (4) set discounts and then ticket discounts are shared over named lines, on a stated base, with a rule for odd cents. |

Fatal mistakes:

- The mapping loads all the converted National tickets with no warning, so March 1 to 9 is counted twice in the warehouse.
- Money transfers, lottery, gift cards and other service-desk money are counted in net sales.
- There is no usable mapping workbook, or the CSV is missing or plainly does not come from the mapping's own rules.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
