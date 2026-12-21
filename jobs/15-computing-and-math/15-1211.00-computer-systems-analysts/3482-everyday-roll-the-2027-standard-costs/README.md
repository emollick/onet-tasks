# Roll the 2027 standard costs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3482

> **O\*NET task:** Use the computer in the analysis and solution of business problems, such as development of integrated production and inventory control and cost analysis systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a live Excel workbook that rolls next year's standard costs for a small sewn harvest gear maker, plus the import file for its ERP system. |
|:---|:---|
| Employer (invented) | Ahtanum Canvas & Harvest Gear, Inc., Yakima, WA |
| To hand over | Excel cost roll workbook and ERP load file (CSV) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **27 minutes**, so 97.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 22 minutes, 27 minutes, 27 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO: Ahtanum Canvas & Harvest Gear, Inc., Yakima**
>
> **To:** Kai Carroll, Systems  
> **From:** Doris Cunningham, Controller  
> **cc:** Vernon Duncan, Aisha Pruitt  
> **Date:** Friday, December 11, 2026  
> **Re:** 2027 standard cost roll
>
> Kai,
>
> Quick one between meetings. I need the 2027 standards rolled, and I need them by end of day Wednesday the 16th. Mary's dealer price list goes to the printer Friday.
>
> Abigail's old roll was an Access file that won't open anymore, so please build it fresh in Excel. FIN-012 has the rules and the MillTrack load layout. The item master, BOMs, routings and on-hand are yesterday's exports. My rates and Aisha's prices are in their own files.
>
> What I need back:
>
> 1. **The cost roll workbook (.xlsx).** It has to be live. L&I hasn't sent our 2027 rate notice, Aisha may still get a price or two, and I'll paste the 12/31 on-hand over yours. When I change a rate, a price or a quantity, everything should follow without you. I want to see:
>    - new standard for every item by cost element, next to the current one, with \$ and % change
>    - the movers list per FIN-012, with what drove each one
>    - inventory revaluation by item and by GL account, so I can book it
>    - margin on every active or new finished good at the dealer net price in the item master. Flag anything under 35% and show the price that gets it back to 35%, rounded up to the next quarter. Mary will go straight to this one.
>    - a tab that holds the load file records, so I can save it out again if a rate changes
>
> 2. **The load file, STDLOAD_2027.csv,** cost set STD2027, on today's numbers.
>
> Vernon says the BOMs are clean, including the polypro strap change and the new cherry cool pad cover, so take them as they are.
>
> I'll be opening this in front of Mary, so please put the inputs where I can find them.
>
> Thanks,  
> Doris

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2027\_cost\_rates.xlsx](inputs/2027_cost_rates.xlsx) · Excel workbook, 11 KB
- [2027\_vendor\_prices.xlsx](inputs/2027_vendor_prices.xlsx) · Excel workbook, 12 KB
- [FIN-012\_standard\_cost\_roll.docx](inputs/FIN-012_standard_cost_roll.docx) · Word document, 38 KB
- [bom.csv](inputs/bom.csv) · CSV table, 17 KB
- [item\_master.csv](inputs/item_master.csv) · CSV table, 8 KB
- [onhand\_121026.csv](inputs/onhand_121026.csv) · CSV table, 7 KB
- [routing.csv](inputs/routing.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2027\_Standard\_Cost\_Roll.xlsx](output/2027_Standard_Cost_Roll.xlsx) · Excel workbook, 207 KB
- [STDLOAD\_2027.csv](output/STDLOAD_2027.csv) · CSV table, 4 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Doris,
>
> The 2027 standards are rolled: a live workbook, plus the MillTrack load file on today's numbers. 85 items are rolled, and the 3 inactive ones keep their current standard.
>
> **Margin, for Mary.** Five of 23 finished goods fall under 35% at today's dealer net:
>
> | Item | Dealer net | Margin | Price for 35% |
> |---|---|---|---|
> | BK-320 Bucket galv, std harness | \$76.00 | 33.2% | \$78.25 |
> | BK-325 Bucket galv, padded | \$86.50 | 32.4% | \$90.00 |
> | CV-700 Bin cover, vented mesh | \$49.50 | 33.0% | \$51.00 |
> | PB-110 Picking bag, large | \$77.50 | 34.6% | \$78.00 |
> | RP-500 Repl drop chute | \$21.50 | 34.6% | \$21.75 |
>
> **Settle before Friday's printing:** some of these prices have almost no room, and your L&I rates are still the 2026 factor.
> - **CV-700:** \$51.00 leaves less than a penny. An L&I increase of about 3%, or 1% on shock cord (no 2027 quote yet), makes it \$51.25. I'd print \$51.25.
> - **PB-110:** goes to \$78.25 if L&I rises about 5%.
> - **BK-325:** goes to \$90.25 if L&I rises about 12%.
> - No other item drops under 35% unless L&I rises by more than half.
>
> **Movers.** 22 items moved 8% or more. The main causes are the galv bucket shell (+24.7%), #8 duck (+12.5%) and steel hardware. SA-210 fell 10.4% on the polypro strap change.
>
> **Revaluation on 12/10 balances.** Paste the 12/31 on-hand before you book it.
>
> | Account | Amount |
> |---|---|
> | 1310 Raw Materials | \$8,504.50 debit |
> | 1320 Subassemblies | \$1,549.06 debit |
> | 1330 Finished Goods | \$8,575.34 debit |
> | 5190 Inventory Revaluation | \$18,628.90 credit |
>
> **Using the workbook**
> - Inputs are the yellow cells on the yellow tabs, and Start Here links to each one. The Rates tab shows average wages by work center, in case you'd rather Mary not see it.
> - If a rate or price changes, save the load file again using the steps on the Load File tab. Don't use Excel's Save As CSV, because it adds quotes that the FIN-012 layout doesn't allow.
> - I checked the results against a separate calculation, including changed rates, prices and on-hand. I had no access to Excel or MillTrack here, so open the workbook once before the meeting and try the load in test if you can.
>
> **For follow-up**
> - **Last PO prices:** five items have no 2027 quote and use the last PO price: W-1132, H-1222, H-1270, K-1410 and K-1412.
> - **Cotton webbing (W-1112):** we hold 830 yd, about \$650, and no BOM uses it after 12/31. Aisha still has it on the 2027 blanket as a "last buy", so please check with her before more is ordered.
> - **BOMs:** taken as they are. BK-310's new label starts March 1, so its roughly \$0.02 isn't in the standard.
>
> Files are in output/:
> - 2027_Standard_Cost_Roll.xlsx
> - STDLOAD_2027.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 27 minutes | 2 | 2 |
| Without it | 15 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every cost, margin, inventory total and load record, and all matched. Changing rates, prices and quantities updated the results correctly. The faults are stale notes and an over-cautious reminder; they alter no figures.
- **Nothing** (the middle answer). I recalculated every cost, the load file and the inventory adjustment independently and all matched. Changed rates, prices and quantities flow through correctly. The remaining faults are outdated notes and an over-cautious reminder, which change no figures.
- **Nothing**. An independent recalculation matched every cost, price flag, inventory total and load file record. Changing rates, prices and quantities updates everything. The faults are out-of-date wording and one side note, which change no figure anyone will use.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Add an "Estimate / Final" choice beside the L&I rates, make the two front-page notes and the Rates heading and reminder follow it, then test both settings.
- **15 minutes** (counts). Add an "estimate or final" setting beside the L&I rates, make the two front-page notes and the Rates heading follow it, then test both settings.
- **15 minutes**. Store the 2026 L&I rates for comparison, then replace the fixed notes on the front page and Rates tab with formulas that drop "estimate" once 2027 rates are entered.

**Confirmed mistakes**

Mistakes that matter:

1. The front page and the Rates heading say the L&I (state workers' compensation) rate is the 2026 estimate in fixed text. After the Controller enters the 2027 rates, costs update but these notes still call them estimates. They should change with the rates. *(does not work)*

Slips that would do no harm:

1. The message that the delivered load file is current checks only the record count and total. If the cost set name or effective date changes, the file's first line is out of date, but the workbook still says it is current. *(does not work)*
2. The load file check compares against a typed-in total from the original file. Once any rate or price changes, it keeps saying to save the file again, even after that has been done. Nothing tells the user to update it. *(does not work)*
3. On the Drivers working tab, the cherry picking bag PB-200's whole \$0.95 material-change saving is credited to the fabric switch. About \$0.81 of it comes from the polypro strap switch. The bag is not on the movers list. *(fact or figure)*

The verdict: The new standards, movers, revaluation, margins and load file are all correct, and the figures update when inputs change. The main flaw is front-page wording that will still call the L&I rates 2026 estimates after the 2027 rates are entered.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every standard, revaluation total and margin flag matches an independent recalculation, and the workbook really does update when rates, prices or quantities change. | All 85 standards, the revaluation, movers and flagged prices matched an independent recalculation, and everything updates when a rate, price or quantity changes. | All 85 new standards and the load file match an independent recalculation, and changing a rate or price flows through every report correctly. |
| What holds it back | Fixed notes still call the workers' compensation rate a 2026 estimate, and the load-file status message goes stale, after the Controller updates her inputs. | Fixed notes still call the L&I rate an estimate, and the load file still shows as out of date, after the Controller has updated both. | Notes calling the workers' compensation rate an estimate, and the load file's "save again" warning, are fixed and go stale after updates. |
| Why this grade | All 85 costs, the load file, the booking entry and the five low-margin prices are right. Inputs are easy to find and changes flow through. The faults are outdated labels, not wrong numbers. | Every figure checked was right, the load file follows the required layout, and test changes flowed through correctly. Inputs are easy to find and problems are flagged. The faults are stale labels, not wrong costs. | Every cost, revaluation and margin figure checked out, and the workbook updates itself as asked. Inputs are easy to find, and built-in checks catch bad pastes. The faults are stale labels, not wrong numbers. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Costs, margins, prices and revaluation matched my independent recalculation, and the load file's costs did too. Changed rates, prices and quantities flowed through correctly. The remaining faults are stale reminder wording and a slightly loose sensitivity figure; neither changes any decision.
- **Nothing** (the middle answer). I recalculated the costs, prices and load file and they match; inventory totals agree within two cents. Changing the L&I rates updated the results correctly. The remaining faults are stale reminder wording and a slightly rounded warning.
- **Nothing**. I recalculated the costs, margins, inventory adjustment and load file independently, and all matched, including after changing rates and quantities. The remaining faults are outdated reminder wording and one slightly loose warning figure. Neither affects prices, bookings or loading.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - On the Load File tab, add a yellow cell for the last saved file's closing total line, compare against that, add a step to update it, and test. (12 minutes)
  - Store the 2026 L&I rates for comparison, make both front-page notes and the Rates column heading change as each center's rate is updated or confirmed, then test. (10 minutes)
- **27 minutes** (counts)
  - On the Load File tab, add an input cell for the last saved file's closing total line, compare against that, add a step to update it, and test. (15 minutes)
  - Store the five 2026 L&I rates for comparison, make the front-page notes and Rates heading show which centers still use them, and test with changed rates. (12 minutes)
- **27 minutes**
  - On the Load File tab, add an input cell for the last saved file's closing total line, compare against that, add a step to update it, and test. (15 minutes)
  - Store the 2026 L&I rates beside the inputs, make the front-page notes and Rates heading show which work centers still use them, and test with changed rates. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook's test of whether the load file is current compares only with the original file's total. After any rate or price change it keeps saying "save again before loading", even once a correct new file is saved. It needs a resettable comparison. *(does not work)*
2. The front page says the L&I (workers' compensation) rate is still the 2026 estimate at all five work centers. This is fixed text, so it stays after the real 2027 rates are entered. It should change with the rates. *(does not work)*

Slips that would do no harm:

1. The message says BK-325's price moves from \$90.00 to \$90.25 if L&I rises about 12%. It moves at about 10.4%, so an 11% rise already does it. *(fact or figure)*
2. The Drivers working tab blames PB-200's whole \$0.95 parts-list saving on the fabric change. About \$0.81 of it comes from the polypro strap change. PB-200 is not on today's movers list, so no report is affected yet. *(fact or figure)*

The verdict: The 2027 costs, load file, revaluation and margin prices are all correct, and the workbook recalculates when inputs change. Two front-page status messages do not update properly, so after the new L&I rates go in they will wrongly describe the rates and the load file.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every cost record in the load file matches my independent recalculation exactly, and the live workbook carries those figures through margin, movers and revaluation. | Every one of the 85 new standards and the load file recompute exactly, and changed rates or prices flow through to every report. | All 85 new standards and the load file are correct, and the workbook updates properly when rates, prices or quantities change. |
| What holds it back | After any rate change, the workbook keeps warning that the load file is out of date, even once a correct new one is saved. | After any change, the load-file status keeps saying "save again" and the front page still calls L&I an estimate, which could confuse Doris. | After a rate change, the front page keeps saying the load file is out of date and the L&I rate is still an estimate. |
| Why this grade | All requested reports are there, live and correct, and the message warns which dealer prices could shift before printing. The stale status messages may confuse later but change no numbers. Most professionals would deliver less. | The costs, margins, revaluation and load file are right, and the workbook updates itself as asked. It also warns which prices are fragile before printing. Two stale status messages are a nuisance but corrupt no figures. | My separate recalculation matched every cost, and changed inputs flowed through correctly. It also warns which prices are too tight to print. Two stale status messages would confuse the controller later but do not corrupt any numbers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate roll from inputs/ under FIN-012: all 85 items match the load file on every element and total, with 0 differences
- Load file: header, item order, 4 decimals, no quotes, 85 D records and trailer sum 1014.7669 all correct; the 3 inactive items are excluded
- Movers: the same 22 items at 8% or more. Driver columns tie to each change, and the 2026 rates with the 1/1/2026 BOMs reproduce the current labor and overhead
- Revaluation: 1310 \$8,504.50, 1320 \$1,549.06, 1330 \$8,575.34, total \$18,628.90, all matching, including CONS- and negative FLOOR balances
- Margin: the same 5 of 23 items are under 35%, and the prices to reach 35% match (\$78.25, \$90.00, \$51.00, \$78.00, \$21.75)
- Live test in LibreOffice: changed L&I, three vendor prices and all on-hand. Costs, margin flags, movers, GL totals and the load tab all matched my recalculation, and the 'trailers differ' warning fired
- L&I sensitivities in the message: CV-700 (2.7%), PB-110 (4.9%) and 'more than half' (first new item at about 60%) hold; BK-325 does not
- Units and dates: per-yard quotes not divided by roll size, ECN effectivity on 1/1/2027, and the BK-310 label from 3/1/2027 excluded, all correct
- Viewed page images for Start Here, Rates, On Hand, Margin and Movers: no overlaps or cut-off text found

Inspector 2:

- Rebuilt the full roll from inputs/ with exact fractions: all 85 items match the submission on all four elements and total. The load file matches my own line for line (header, order, 4 decimals, trailer T,85,1014.7669).
- Loaded and labor rates, overhead rates, unit conversions (including F-1024 and F-1032 quoted per YD), freight by FOB terms, BOM effectivity and scrap: all agree with FIN-012.
- Revaluation recomputed: 1310 \$8,504.50, 1320 \$1,549.06, 1330 \$8,575.34, total \$18,628.90. All match.
- Movers recomputed: the same 22 items and percentages. Labor drivers reproduce the current standards at 2026 rates, and the CV-700 and SA-210 BOM changes are correctly attributed.
- Margins recomputed for 23 finished goods: the same five are under 35%, with the same quarter-rounded prices.
- Message sensitivities re-run: CV-700 steps up at +3% L&I or +1% shock cord, PB-110 at +5%, BK-325 at +11%. No new item falls under 35% until about +60%. The claims hold.
- BOM, Routing, On Hand and Item Master tabs compared cell by cell with the CSV exports: no differences.
- Live test in LibreOffice (L&I +20%, shock cord +10%, on-hand replaced and reordered): costs match my independent roll in the two cost-change runs, and the revaluation and load records update.
- Status text after those changes: the L&I line and the load-file trailer message on Start Here do not behave correctly (see mistakes).
- Viewed Start Here, Margin, Movers, Load File and sample input pages: readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope and load file: 85 items load (83 active, 2 new: F-1046 and CV-710). CK-150, F-1014 and PB-150 are inactive and stay out. STDLOAD\_2027.csv starts H,STD2027,20270101 and ends T,85,1014.7669, with items in item number order and costs at 4 decimals.
   - The work **agrees**
2. Rates from the rates file: loaded labor CUT 29.02, SEW1 26.93, SEW2 28.49, HDW 27.96, ASM 25.87. Overhead per labor hour CUT 21.67, SEW1 14.43, SEW2 16.86, HDW 16.66, ASM 13.30.
   - The work **agrees**
3. Purchased standards: price converted to the stock unit plus freight on FOB quotes. F-1010 = 1021/100 x 1.045 = 10.6695. F-1024 = 4.35 x 1.045 = 4.5458 and F-1032 = 5.38 x 1.045 = 5.6221, both quoted per yard so not divided by 100. H-1262 = 15.20 x 1.075 = 16.3400.
   - The work **agrees**
4. Made standards (BOM lines in effect 1/1/2027, up to 4 levels above purchased): PB-100 39.0248 (material 21.4110, labor 10.5164, overhead 6.4174, outside 0.6800); SA-210 4.7377; HN-400 14.8219; BK-310 49.6628; BK-320 50.7859; BK-325 58.4473; CV-700 33.1423; CV-710 39.6272; CV-720 128.0141.
   - The work **agrees**
5. Movers of 8% or more: 22 items. Purchased (11): F-1010 +12.5%, F-1012 +10.6%, H-1210 +12.1%, H-1212 +12.0%, H-1214 +13.2%, H-1218 +10.7%, H-1220 +10.6%, H-1240 +8.9%, H-1250 +16.0%, H-1262 +24.7%, W-1112 +11.2%. Made (11): BK-320 +9.7%, BK-325 +10.5%, CK-100 +10.8%, CK-110 +10.9%, CK-120 +9.5%, CK-250 +10.9%, CK-254 +8.5%, CV-700 +8.3%, SA-210 -10.4%, SA-250 +8.1%, SA-260 +8.6%.
   - The work **agrees**
6. Causes: duck canvas price (CK kits, SA-250); galvanized shell price (BK-320, BK-325); rim hoop price (SA-260); cotton to polypro web under ECN-0331 (SA-210 down); mesh, vinyl and binding prices plus the ECN-0312 change from 8 #2 to 12 #4 grommets (CV-700).
   - The work **agrees**
7. Revaluation on the 12/10 on-hand, all locations, negatives included: 1310 +8,504.50, 1320 +1,549.06, 1330 +8,575.34, total +18,628.90. Debit the inventory accounts and credit 5190. Inventory at current standard is about 276,988.
   - The work **agrees**
8. Margin: 23 finished goods, 5 under 35% at dealer net, with the price that restores 35%: BK-320 33.2% (78.25), BK-325 32.4% (90.00), CV-700 33.0% (51.00), PB-110 34.6% (78.00), RP-500 34.6% (21.75). Closest passes are PB-120 35.5%, PC-630 35.6% and CV-710 36.1%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
