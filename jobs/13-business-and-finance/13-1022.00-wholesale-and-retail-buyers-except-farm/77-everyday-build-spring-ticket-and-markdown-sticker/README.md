# Build spring ticket and markdown sticker batch

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Wholesale and Retail Buyers, Except Farm Products](../README.md) › everyday assignment for O\*NET task 77

> **O\*NET task:** Provide clerks with information to print on price tags, such as price, mark-ups or mark-downs, manufacturer number, season code, or style number.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn five purchase orders, their packing lists and a signed markdown authorization into print-ready price ticket and markdown sticker data for a two-store boot and workwear retailer. |
|:---|:---|
| Employer (invented) | Istrouma Boot & Work Wear, Baton Rouge, LA |
| To hand over | Excel workbook: one-page batch sheet, new ticket print tab, markdown sticker print tab |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Abigail Evans <aevans@istroumaboot.com>  
> **To:** Marcus Huang <mhuang@istroumaboot.com>  
> **Date:** Monday, January 12, 2026, 8:10 AM  
> **Subject:** Ticket batch TB26-03 and markdown MD26-01, due Tuesday 3:00 PM
>
> Marcus,
>
> Five spring POs hit the dock Wednesday morning, and MD26-01 goes live at both stores when we open Thursday. Kevin's crew needs the ticket information for both before they load a roll. I want it by 3:00 tomorrow.
>
> Send one Excel workbook, built on Kevin's template, named TB26-03_MD26-01.xlsx, with three tabs:
>
> 1. BATCH_SHEET, in front. One printed page for Kevin and for Randy at Denham Springs, laid out per Section 8 of the Ticketing Standards. You and I both sign it.
> 2. NEW_TICKETS. Everything on the packing lists that takes a house ticket. Batch TB26-03.
> 3. MARKDOWNS. Every sticker for both stores. Batch MD26-01.
>
> Attached are the POs, the vendors' packing lists, the SKU export, last night's on-hand, the authorization I signed Friday, the Standards and the template. Stephen cut the on-hand down to the vendors we are working with this week. The SKU export also has PO 20433, which is February. Leave it out.
>
> Mark-ups come from the Standards and percents come from the authorization. Neither is open for discussion this week.
>
> The counts have to tie: tickets to packing lists, stickers to on-hand, batch sheet to both tabs. In December we had forty pairs of boots on the floor with no box label because a row was missed. That does not happen again.
>
> Stephen will key the register prices from your two tabs Wednesday night. If a price is wrong on your sheet, it is wrong at the register.
>
> The descriptions on the new styles are yours to write. Keep them inside 24 characters and make them something a customer can read.
>
> Abigail

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Markdown\_Authorization\_MD26-01.pdf](inputs/Markdown_Authorization_MD26-01.pdf) · PDF, 3 KB
- [OnHand\_Export\_011126.csv](inputs/OnHand_Export_011126.csv) · CSV table, 24 KB
- [POs\_Receipts\_Jan14.pdf](inputs/POs_Receipts_Jan14.pdf) · PDF, 14 KB
- [Packing\_Lists\_Receipts\_Jan14.pdf](inputs/Packing_Lists_Receipts_Jan14.pdf) · PDF, 11 KB
- [SKU\_Export\_Open\_POs.csv](inputs/SKU_Export_Open_POs.csv) · CSV table, 15 KB
- [Ticket\_Batch\_Template.xlsx](inputs/Ticket_Batch_Template.xlsx) · Excel workbook, 39 KB
- [Ticketing\_Standards\_rev0825.docx](inputs/Ticketing_Standards_rev0825.docx) · Word document, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TB26-03\_MD26-01.xlsx](output/TB26-03_MD26-01.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Abigail,
>
> TB26-03_MD26-01.xlsx is ready for your signature and Marcus's. Nothing prints until both are on the batch sheet. The counts tie: tickets to packing lists, stickers to on-hand, and the batch sheet to both tabs.
>
> | | Units | Tickets / stickers | Rows |
> |---|---|---|---|
> | TB26-03 new tickets | 493 | 618 | 197 |
> | MD26-01, Store 01 | 243 | 317 | 111 |
> | MD26-01, Store 02 | 185 | 230 | 113 |
> | MD26-01, both stores | 428 | 547 | 224 |
>
> Markdown dollars are \$13,783.38: \$7,959.67 at Store 01 and \$5,823.71 at Store 02. I added row counts to the batch sheet so Kevin can catch a missed row before he prints.
>
> **One thing to decide before Stephen keys Wednesday night**
>
> Ten markdown SKUs are at zero in both stores. Under the Standards they get no row, so Stephen will not see them. If one turns up or comes back as a return, it rings at the old price. I suggest he key these too:
>
> | Style | Size | SKU | NOW |
> |---|---|---|---|
> | HP-790 | 7M | 361053 | 54.88 |
> | HP-790 | 9M | 361057 | 54.88 |
> | HP-834 | 8M | 402160 | 115.97 |
> | HP-851 | 9M | 402172 | 86.97 |
> | BL-1790 | XL | 361064 | 17.88 |
> | BL-2190 | XS | 344820 | 14.88 |
> | LR-5031 | 2XL | 402227 | 80.97 |
> | LR-5112 | XL | 402239 | 66.97 |
> | MH-110 | 634 | 402253 | 124.97 |
> | MH-110 | 712 | 402261 | 124.97 |
>
> HP-820 7.5M (SKU 402150) has the same problem: it is at -1 in Store 01 and zero in Store 02. Its price, 107.97, is on the batch sheet.
>
> **Also on the batch sheet**
> - **Shorts:** 31 units did not ship, including all 18 of the BL-2250 Coral. They get no tickets until they arrive.
> - **Gloves:** The 36 DG-60 gloves come pre-ticketed at 24.95, so they get no house ticket.
> - **Negative on-hand:** Four SKUs need a count. One of them, CR-6108 10D at Store 02, is not in the markdown.
>
> **Please check**
> - **Marfa hats:** These carry season S262 because the PO window opens February 2, even though they arrive Wednesday.
> - **New descriptions:** I wrote twelve.
>   - CR-6142 is "MNS 11IN WP ST PULLON", because adding BOOT runs past 24 characters.
>   - CR-2207 is "MNS BROAD SQ TOE BOOT" and MH-305 is "STRAW 4IN CATTLEMAN HAT", so neither matches an older style at a different price.
>   - TG-730 is marked BASIC but is not in the on-hand export, so I wrote "MNS FR CAT2 RLX JEAN". If it already has a house description, use that one.
> - **Date prepared:** I used January 12.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Ticket counts match the packing lists, sticker counts match the stock on hand, and every price follows the store's rules. The cover sheet agrees with both lists and fits one page, ready to sign.
- **Nothing** (counts). I reworked every ticket count, price, markdown and total from the source files and all of them matched. The layout follows the house template, and the cover sheet fits one page, ready for both signatures.
- **Nothing**. I recalculated every ticket and markdown price, code and count from the source files, and all matched. The one-page batch sheet agrees with both tabs and lists shorts, pre-ticketed gloves and negative stock. It only needs the planned signatures.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to sign and print. Every ticket count, price, season and cost code, markdown and sticker matches the source files, and the one-page batch sheet ties to both tabs. No mistakes were found.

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
| What it does best | Every ticket, sticker, price and markdown dollar I recomputed from the source files matched, and the one-page batch sheet ties to both tabs. | Every ticket count, price, cost code and markdown sticker ties exactly to the packing lists, on-hand report, rules and signed authorization. | Every ticket count, retail, season code, cost code and markdown price I recalculated matched the source files, and the batch sheet ties to both tabs. |
| What holds it back | A few new-style descriptions could say more, such as the western boot that never says "western" and snap shirts that omit "pearl". | A few new descriptions drop helpful words, such as "western" on the tan boot and "pearl" on the men's snap shirts. | A few new descriptions drop selling details, such as "western" on the CR-2207 boot and "pearl" on the men's snap shirts. |
| Why this grade | Hundreds of rows with easy traps (backorders, minimum prices, early-shipped hats, negative stock) are all handled correctly. The counts tie and the sheet prints on one page. Most experienced buyers would slip somewhere in a job this detailed. | I rebuilt all 224 markdown rows and checked every new-ticket price and count; none was wrong. The one-page cover sheet ties to both tabs and flags shorts and negative stock. Most buyers would slip somewhere. | All 197 ticket rows and 224 markdown rows follow the rules, including shorts, negative stock, early-shipped hats and price floors. Most experienced buyers would slip on at least one, and each slip becomes a wrong register price. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the markdown stickers from the source files, and every price, count and dollar total matched. New-ticket counts and prices also agree with the packing lists and pricing rules. It only needs the two planned signatures.
- **Nothing** (counts). I recalculated every price, count, code and markdown from the source files and all matched. The batch sheet fits one page and ties to both tabs. Only the planned signatures and the buyer's optional decisions remain.
- **Nothing**. I rebuilt every ticket and sticker row from the source files. Counts, prices, codes and totals all match, and the batch sheet fits one page. It only needs the two planned signatures.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Every ticket count, price, code and markdown sticker matches the orders, packing lists, stock count and house rules, and the one-page cover sheet ties to both tabs. It also flags sold-out items that could ring at old prices. No mistakes found.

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
| What it does best | Every ticket, sticker, price and cost code I recomputed matches the packing lists, on-hand and Standards, including the awkward rounding cases. | All 224 markdown rows, the ticket prices I reworked, and the batch sheet totals tie exactly to the source files and rules. | Every price, code and count ties to the purchase orders, packing lists, on-hand export and signed authorization, across more than 400 rows. |
| What holds it back | A few new descriptions lose useful words, such as "western" on the CR-2207 boot and "boot" on the CR-6142. | The batch sheet prints in small type, and the cover message is dense, with several minor points alongside the one real decision. | A few new descriptions lose useful words, such as "western" on the CR-2207 boot and "pearl" on the men's snap shirts. |
| Why this grade | All counts tie and no price is wrong across 421 rows, where most buyers would slip somewhere. It also warns that ten out-of-stock markdown items would still ring at the old price. | Prices and counts are right, including the easy-to-miss exceptions, so the store can print and key from it. It also warns that ten out-of-stock items would ring at old prices, which most buyers would miss. | I recalculated the prices and counts and found no errors. The one-page batch sheet is ready to sign, and the note flags zero-stock items that would otherwise ring at old prices, which most buyers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt MARKDOWNS from the authorization and on-hand export: all 224 store/SKU rows match, with none missing, extra or duplicated. Quantity, percent, code, WAS, NOW, description, class and season all agree.
- Recomputed markdown totals: Store 01 is 243 units, 317 stickers, \$7,959.67. Store 02 is 185 units, 230 stickers, \$5,823.71. The total is \$13,783.38. All match the batch sheet and the message.
- Checked exclusions: basics, FR, other Caddo Ridge styles and Spring 2025 carryover get no rows. CR-2144 (F243) correctly sits in group E at 35% M1, not group F.
- Checked NEW\_TICKETS quantities by size against the five packing lists: 493 units, 618 tickets, 197 rows. Every boot has both a BX and an LP row, and PO 20433 is left out.
- Worked retail by hand for every style and extended size from cost, IMU, next .95 and MAP. All agree, including MAP on CR-6108 and CR-3315, 50.95 on MH-305 and 62.95 on MH-318.
- Checked cost codes, including half-dollar rounding and the X repeat rule (BEK, RX, LX, AE, BS, LA): all correct.
- Checked season codes: S261 for January windows, S262 for the Marfa hats with a February window, BAS for basics. All correct.
- Checked descriptions: all are 24 characters or fewer, styles already in stock keep their on-hand wording, and the twelve new ones use only approved abbreviations.
- Compared SKU, PO, vendor, style, color, size and class with the SKU export: no differences. Sort order follows the Standards.
- Checked batch sheet shorts (31 units with backorder dates), DG-60 pre-tickets (36 at 24.95) and the four negative on-hands with their prices: all correct.
- Checked the ten zero-on-hand SKUs and NOW prices in the message against the export and authorization: prices are correct and no SKU is missing.
- Compared the template structure: tab names, column names, column order and number formats are kept, with values only and no blank, total or merged rows. The batch sheet prints on one readable letter page with both signature lines.

Inspector 2:

- Rebuilt NEW\_TICKETS from the packing lists, POs and SKU export: all 197 rows match on quantity, stock, SKU, color, size, class, season, cost code and retail. None missing, extra or duplicated; 618 tickets on 493 units.
- Reworked every retail from PO cost, IMU and the .95 ending: extended sizes are priced from their own cost, and the MAP floor is applied to CR-6108 (169.95) and CR-3315 (144.95). All agree.
- Season and cost codes: BASIC lines carry BAS, the Marfa hats S262 from the February window and the rest S261. Half-dollar rounding and the X for a repeated digit are right.
- Rebuilt MARKDOWNS from the authorization and on-hand: all 224 rows match on group, percent, M1/M2, WAS, NOW and sticker count. The exclusions (BAS, FR, other Caddo Ridge, Spring 2025) are correctly left out.
- Markdown totals: Store 01 is 243 units, 317 stickers, \$7,959.67; Store 02 is 185 units, 230 stickers, \$5,823.71. All tie to the batch sheet and the message.
- Batch sheet: PO and stock totals, row counts, 36 pre-ticketed gloves at 24.95, 31 units short with ship dates, and four negative on-hands with their prices all agree with the inputs.
- Message: the ten SKUs at zero in both stores and their NOW prices are correct and complete. The count of twelve new descriptions and the TG-730 note are also true.
- Descriptions: all are 24 characters or fewer, and styles already in stock keep their on-hand description.
- Template: tab names, column names, column order and cell formats match. Values only, with no merged cells, blank rows or total rows on the two data tabs, and the sort order is right.
- Printed the batch sheet: it fits one letter page, is readable, and has signature lines for the buyer and the GMM.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every count and price ties: 197 ticket rows to the packing lists, 224 sticker rows to the on-hand export, and all batch-sheet totals to both tabs. The Standards and signed authorization are followed; the note flags one pricing decision.
- **Muse Ember (Meta): nothing**. Counts, prices, seasons and markdowns tie to the POs, packing lists, on-hand and Standards; the one-page batch sheet is ready for signature. Zero and negative on-hand items are handled and flagged exactly as the Standards require, so no rework is needed.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New tickets total 618 on 197 rows: BX 125, HT 96, LP 346, AD 51. By PO: 20418 = 250 (125 pairs x 2), 20421 = 169, 20426 = 96, 20429 = 51, 20430 = 52. Units shipped are 125, 169, 96, 51 and 88 (529); the 36 pre-ticketed DG-60 gloves get no house ticket.
   - The work **agrees**
2. Boot and FR retails (cost / (1 - IMU), up to .95, MAP floor): CR-6108 169.95 (MAP), CR-6142 193.95, CR-2207 184.95, CR-3315 144.95 (MAP); TG-410 67.95 and 73.95 in 2XL/3XL; TG-425 52.95 and 57.95 in 2XL/3XL; TG-730 72.95 and 77.95 in 44X32.
   - The work **agrees**
3. Other retails: BL-1120 42.95 (2XL 47.95), BL-1134 46.95 (2XL 51.95), BL-2250 41.95, MH-305 50.95, MH-318 62.95, MH-340 46.95, DB-150 38.95, DB-175 52.95; DG-60 is vendor-ticketed at 24.95.
   - The work **agrees**
4. Season codes: BAS for CR-6108, TG-410, TG-730 and DB-150; S262 for all Marfa hats on PO 20429 (window opens in February although shipped early); S261 for every other new style.
   - The work **agrees**
5. Cost codes from BLACKHORSE, nearest dollar: CR-6108 RX, CR-6142 BEK, CR-2207 SL, CR-3315 OC, TG-410 AR/CB, TG-425 AE/AL, TG-730 CL/CK, BL-1120 LE/LX, BL-1134 LX/LC, BL-2250 BS, MH-305 LC, MH-318 AE, MH-340 LA, DB-150 BO, DB-175 LC.
   - The work **agrees**
6. Shorts listed, not ticketed: CR-6108 Brown 10.5EE short 2, CR-6142 Dk Brown 11EE short 3, TG-410 Khaki 2XL short 2, TG-730 36X34 short 6, BL-2250 Coral all 18. Total 31 of 560 ordered.
   - The work **agrees**
7. Markdowns: Store 01 243 units, 317 stickers, \$7,959.67 on 111 rows; Store 02 185 units, 230 stickers, \$5,823.71 on 113 rows. Total 428 units, 547 stickers, \$13,783.38, with boots at two stickers per pair. Units by group A 133, B 60, C 98, D 36, E 47, F 54.
   - The work **agrees**
8. Sample NOW prices off original retail: HP-834 115.97, CR-2144 111.97, CR-3290 118.97, LR-5024 79.97 (2XL 85.97), BL-1810 27.97, MH-110 124.97; final markdowns HP-790 54.88, LR-4922 41.88, MH-290 18.88. Negative on-hands to recount: HP-820 7.5M and LR-5024 XL at Store 01, BL-1810 Red L at Store 02 (also CR-6108 10D at Store 02, outside the round).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
