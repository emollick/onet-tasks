# Enter the week's mail orders for shipment

[All jobs](../../../README.md) › [Office support](../../README.md) › [Correspondence Clerks](../README.md) › everyday assignment for O\*NET task 11289

> **O\*NET task:** Process orders for goods requested in correspondence.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn fifteen customer letters, emails and purchase orders into a priced, stock-checked order batch for a church goods supplier, with problem orders placed on hold. |
|:---|:---|
| Employer (invented) | Bauer & Lindahl Church Goods Company, Minneapolis, MN |
| To hand over | Excel order batch workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **4 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 3 minutes, 4 minutes, 4 minutes) |
| Judges from other companies say | GPT-6.1 Terra: nothing; DeepSeek V4.1 Flash: 2 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Dixon <sdixon@bauerlindahl.com>  
> **To:** Order Desk, Mail  
> **Date:** Friday, December 11, 2026, 8:12 AM  
> **Subject:** FW: Mail orders for Monday's wave
>
> Walter's note is below. The mail orders are yours: all fifteen pieces, log 1208-01 through 1210-05, entered today.
>
> I want one file back, the batch workbook. Use the blank template, complete every tab, and save it as MailBatch_2026-12-11.xlsx. Order numbers start at 61842 and run in log order.
>
> - Follow the desk guide exactly. If it says hold, hold. Do not hold a whole order when only one line is in question.
> - Prices and stock come from this morning's file.
> - Read every letter to the end. Walter's people see the order note and not the letter, so delivery instructions and dates go in the note, in words they can act on.
> - On the Holds tab, write each reason so that Sean or I can decide without pulling the letter. Give the figures.
> - The totals must tie to the penny. The last batch was off by \$4.10 and I spent an evening finding it.
>
> Do not write to any customers. Confirmations go out after the batch posts.
>
> Sandra Dixon  
> Order Desk Supervisor, Bauer & Lindahl Church Goods Company
>
> Attached: mail scans (PDF), customer file, price and stock file, order history, desk guide, batch template
>
> ---------- Forwarded message ----------  
> **From:** Walter Carr <wcarr@bauerlindahl.com>  
> **To:** Sandra Dixon  
> **Date:** Friday, December 11, 2026, 7:26 AM  
> **Subject:** Mail orders for Monday's wave
>
> Sandra,
>
> I print Monday's tickets off the mail batch at 3:00 today. Stock in the price file is as of 7:00 this morning, net of everything already open.
>
> Anything that isn't going Monday needs its own row with its own date, or my pickers will go looking for it. No more paper-protector candles until the 28th, so what's on the shelf is all there is.
>
> Walter Carr  
> Distribution Center

Files that came with it ([all of them as text](inputs-as-text.md)):

- [customer\_file\_2026-12-11.xlsx](inputs/customer_file_2026-12-11.xlsx) · Excel workbook, 11 KB
- [mail\_batch\_template.xlsx](inputs/mail_batch_template.xlsx) · Excel workbook, 15 KB
- [mail\_orders\_1208-01\_to\_1210-05.pdf](inputs/mail_orders_1208-01_to_1210-05.pdf) · PDF, 1.8 MB
- [order\_desk\_guide\_rev14.docx](inputs/order_desk_guide_rev14.docx) · Word document, 39 KB
- [order\_history\_mail\_accounts.csv](inputs/order_history_mail_accounts.csv) · CSV table, 42 KB
- [price\_stock\_file\_2026-12-11.xlsx](inputs/price_stock_file_2026-12-11.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MailBatch\_2026-12-11.xlsx](output/MailBatch_2026-12-11.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Sandra,
>
> The batch is ready for Walter's 3:00 print. All fifteen letters are entered as orders 61842 to 61856, and every tab is filled in except "Entered by" on Batch Totals, which I left for you. The totals tie to the penny across Orders, Lines and Batch Totals.
>
> | | Released | Held | Batch |
> |---|---|---|---|
> | Orders | 12 | 3 | 15 |
> | Merchandise | 5,061.10 | 1,236.00 | 6,297.10 |
> | Freight | 516.09 | 51.75 | 567.84 |
> | Tax | 165.54 | 0.00 | 165.54 |
> | **Order total** | **5,742.73** | **1,287.75** | **7,030.48** |
>
> **For Sean**
> - **61851 Chippewa Valley, \$652.02:** This order puts them \$164.42 over their \$1,500.00 limit. Their PO cancels anything not shipped by December 18, so he needs to release it by Thursday, December 17.
> - **61850 Our Lady of the Lakes, \$196.15:** The account is on credit hold as past due. They are nearly out of altar candles. To ship on the last Christmas ground day, he needs to release it by Tuesday, December 15.
>
> **For you**
> - **61856 St. Wendelin, \$439.58:** The letter shows the ciborium at \$215.00 and our list is \$248.00, a \$33.00 difference. The guide holds the whole order over \$15.00, so I held all of it, though only the ciborium is in question. Without it, the other three lines come to \$202.13 with freight.
> - **61843 Bethany Lutheran, line 4 only:** They want all-linen purificators, which are discontinued. The only replacement is a linen/cotton blend, and they didn't allow a substitute. The rest of the order is released.
>
> **Short stock**
> - **Paper-protector candles:** All six boxes are used. Trinity gets four. Nokomis gets two, plus three boxes of the plastic-cup kind, which their email allows.
> - **Charcoal, 33 mm:** All six boxes are assigned, including three set aside for the two credit holds. Chippewa's other two boxes are cancelled.
>
> **My readings to check**
> - **Needed By on Orders:** St. Brendan shows January 1 because they want the chalk before the first weekend of January. St. Wendelin shows January 15 for "the middle of January." Visitation Priory shows March 1, which applies only to the Paschal candle.
> - **Needed By on Holds:** This is the last day to release the order and still meet the customer's date.
> - **Bethany's held line:** It shows \$0.00 because the guide gives held lines no price.
>
> No customers have been contacted.
>
> The file is output/MailBatch_2026-12-11.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All fifteen orders are entered by the desk guide. Prices, stock, freight, tax and holds check out, and the totals tie to the penny. The blank "Entered by" line changes nothing anyone does with the batch.
- **Nothing** (counts). All fifteen orders match the letters, prices, stock and desk rules. The totals tie to the penny, and the holds and delivery notes are clear. The blank "Entered by" line changes nothing for the warehouse or the supervisor.
- **Nothing**. I checked all fifteen orders against the letters, prices, stock and desk rules. Quantities, holds, dates, delivery notes and totals are right and agree to the penny. The blank "Entered by" line changes nothing anyone does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Entered by" line at the foot of the Batch Totals tab is blank, though the request was to complete every tab. It should name who entered the batch or be marked as waiting for a signature. No order or figure is affected. *(missing)*

The verdict: All fifteen orders are entered correctly: prices, stock, freight, tax, holds and ship dates follow the desk guide, and the totals tie to the penny. Delivery notes and hold reasons are clear enough to act on. The only slip is a blank \"Entered by\" line.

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
| What it does best | All fifteen orders are priced, allocated, held or split exactly by the desk guide, and the totals tie to the penny. | All fifteen orders are priced, stocked, dated and held by the desk guide, and the totals tie to the penny. | All fifteen orders follow the desk guide correctly on price, stock, freight and holds, and the totals tie to the penny. |
| What holds it back | The "Entered by" line on the totals tab is blank, and a few order notes are long for a warehouse ticket. | The "Entered by" line on the Batch Totals tab is blank, and some order notes are long for a picking ticket. | The "Entered by" line on the Batch Totals tab was left blank, though every tab was to be completed. |
| Why this grade | Most clerks would miss at least one of the many traps in these letters. This batch catches them all, balances exactly, and gives managers the figures to decide each hold. Only a blank name line is missing. | It avoids the traps in the letters: shared scarce stock, split shipments, odd freight and holds. Hold reasons give figures a manager can decide on. Most experienced clerks would slip somewhere; this has only a blank name line. | It catches the traps in the letters, gives the warehouse notes it can act on, and lets the supervisors decide holds from the figures. Most clerks would slip somewhere; here only a name is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All fifteen orders, prices, stock, holds and delivery notes check out, and totals tie to the penny. One hold shows a late date, but the cell beside it and the message both give December 15.
- **Nothing** (the middle answer). Orders, prices, stock, freight, tax and holds match the letters and desk guide, and the totals tie. One hold shows a late date in its date column, but the text beside it and the message both give December 15.
- **Nothing**. Prices, freight, tax, stock and holds follow the guide, and totals tie. The mission's Needed By date is late, but the cell beside it and the cover message both give December 15, so Sean would still act in time.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. On the Holds tab, change the Needed By date for order 61850 to December 15, 2026, and reword the note beside it so December 29 no longer reads as the deadline.
- **4 minutes** (counts). On the Holds tab, change the mission's Needed By date from December 29 to December 15, and reword the note beside it so December 15 is clearly the deadline.
- **4 minutes**. Change the Holds tab date for order 61850 to December 15, and reword the neighbouring decision note so December 15 is the deadline, not December 29.

### Confirmed mistakes

Mistakes that matter:

1. On the Holds tab, the Needed By date for Our Lady of the Lakes (61850) is December 29, when its hosts run low. The mission said candles are more urgent, so it should be December 15, the date the message gives. *(reasoning or advice)*

The verdict: All fifteen orders are priced, held, dated and totalled correctly, and the delivery notes are clear enough to act on. One release date on the hold sheet is two weeks too late for a mission that is nearly out of altar candles before Christmas.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every price, freight charge, tax figure and stock allocation follows the desk guide, and the totals tie to the penny across all tabs. | Every price, freight charge, tax and stock split follows the desk guide, and the totals tie to the penny across all tabs. | All fifteen orders are priced, allocated, held or released by the desk guide, and the totals tie to the penny with delivery notes pickers can follow. |
| What holds it back | The Holds tab dates the mission's order December 29, although its candles are urgent and December 15 is the date that matters. | The Needed By date for the mission's hold reads December 29, though its candles are nearly gone and December 15 is the useful deadline. | The Holds tab dates the Lakes mission's release December 29, though its candles are nearly gone and the message says December 15. |
| Why this grade | All fifteen orders are priced, held and scheduled correctly, with clear warehouse notes and hold reasons a manager can decide from. The one wrong date is offset by the right date beside it and in the message. | All fifteen orders are priced, split, held and totaled correctly, with delivery notes the warehouse can act on. One hold deadline is too late, but the right date sits beside it and in the message. | Prices, freight, tax, stock sharing and holds check out against the source files, where most clerks would slip somewhere. The one wrong date is softened because December 15 appears beside it and in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 16 scanned pages as images and text. Refs, letter dates, received dates, accounts, ship-to codes and delivery instructions on all 15 orders match the letters.
- Re-priced all 67 rows from the price file, covering case and loose prices, 10% and 40% class discounts, and half-cent rounding. All are right.
- Re-figured freight on all 15 orders, including the 7% tier, palm exclusion, truck crate, out-of-area plus second day air, collect, will call and add-on. All are right.
- Re-figured tax: 61846 is 18.48 and 61853 is 147.06, both right. Exempt, resale and out-of-state orders are correctly at 0.
- Gave out stock in log order for CS-2250, IC-3333, LN-2010 and LN-2030. The splits, back orders, substitute and cancelled quantity are right.
- Tested the hold rules: credit on 61850 and 61851, price on 61856, substitute on 61843 line 4. All four are right. The PO ceiling, new-account limit and short-check orders are correctly released.
- Checked the 'same as last time' items against history: St. Odilia's palms and ashes (order 44337) and the Priory's Paschal candle PC-3316 (order 44749) are right. Order 61288 matches the letter and was not re-entered.
- Checked ship dates, weekdays and transit times, including palms 3/8, Paschal 2/15, and Glasgow by air Wednesday 12/16. All are right.
- Recomputed the batch totals: merchandise 6,297.10, freight 567.84, tax 165.54, total 7,030.48. They tie across Orders, Lines, Batch Totals and the message, and the ship-date table ties to 5,061.10.
- Checked the figures on the Holds tab and in the message. All are right; one Needed By date conflicts with the message.

Inspector 2:

- Re-priced all 67 line rows from the price file (class discount, case and list price, half-cent rounding): all agree
- Recalculated freight on all 15 orders, including palm and truck exclusions, the Montana surcharge, second day air, collect and will call: all agree
- Recalculated tax for 61846 (9.025%) and 61853 (9.875%): 18.48 and 147.06 agree
- Allocated short stock in log order (CS-2250, IC-3333, LN-2010, LN-2030): the splits, back orders, cancellation and substitution are right
- Checked holds against the guide (CR, PR, SB), and the new-account limit, PO ceiling, short check and credit limits on the released orders: all correct
- Checked order history for St. Odilia palms and ashes (44337), the Visitation Paschal candle (44749) and Mount Carmel's first order (61288): all match
- Compared the order notes, refs, letter dates, ship-tos and Addresses tab with the scans: delivery instructions are carried over correctly
- Checked ship dates, weekdays and transit days: correct
- Traced the Batch Totals formulas and the message figures: 5,061.10 / 1,236.00 / 6,297.10 and 7,030.48 tie
- Compared the workbook with the template: headers, tabs and dropdowns are intact
- Checked the Holds tab release dates against the letters: the Needed By for 61850 follows the less urgent need

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The batch is usable as it stands. The blank Entered by field is a minor omission and does not affect the orders or totals.
- **DeepSeek V4.1 Flash (DeepSeek): 2 minutes**. The batch itself is sound: orders, prices, stock, freight, tax, ship dates, holds and totals all check out and tie to the penny. Only the batch control signature line was left blank, against the instruction to complete every tab.
  - Fill in the blank "Entered by" cell on the Batch Totals tab with the clerk's name, or mark it as awaiting signature. (2 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch control totals, 15 orders (61842 to 61856): merchandise 6,297.10, freight 567.84, tax 165.54, total 7,030.48, on 67 line rows. Released: 12 orders, 52 rows, 5,061.10 + 516.09 + 165.54 = 5,742.73. Held: 3 orders, 15 rows, 1,236.00 + 51.75 + 0.00 = 1,287.75.
   - The work **agrees**
2. Order totals: 61842 981.56; 61843 141.00; 61844 236.35; 61845 356.35 (under the 375.00 PO ceiling); 61846 223.23; 61847 427.50; 61848 115.40; 61849 258.55 (under the 300.00 new-account limit); 61850 196.15; 61851 652.02; 61852 892.92; 61853 1,636.27 (freight 56.21 + 145.00 crate, tax 147.06); 61854 207.10; 61855 266.50; 61856 439.58.
   - The work **agrees**
3. Three whole-order holds and one line hold. 61850 Our Lady of the Lakes: CR, account status H. 61851 Chippewa Valley: CR, 1,012.40 open + 652.02 = 1,664.42 against a 1,500.00 limit, with a 12/18 cancel date. 61856 St. Wendelin: PR, ciborium written at 215.00 against 248.00 list, 33.00 over the 15.00 tolerance. 61843 Bethany: only the LN-2008 purificator line is held, SB, because LN-2010 is a SIMILAR item and the letter wants all linen; the rest releases.
   - The work **agrees**
4. Scarce stock goes out in log order. CS-2250 has 6 boxes: 61844 takes 4 (900 people, full case at 39.50) and 61854 takes the last 2 at 44.95, plus 3 boxes of CS-2290 at 27.50 as the allowed substitute for the other 250 candles. IC-3333 has 6 boxes: 2 to 61842, 1 to 61847, 1 to 61850 (held, keeps its stock), 2 to 61851, whose other 2 are cancelled because the 12/21 receipt is past its cancel date.
   - The work **agrees**
5. Same-as-last-time orders come from the history. 61847 St. Odilia: last year 8 bags PM-0100, 2 PM-0200, 3 AS-0500, plus 2 bags, so 10 bags entered as 6 at 24.50 and 4 at 27.50, with palms dated 3/8/2027. 61852 Visitation Priory: PC-3316 Lamb of God 2-1/2 x 36 at 280.80, dated 2/15/2027.
   - The work **agrees**
6. 61848 Mount Carmel: the phone order 61288 is not entered again. Only 1 box VT-1515 and 6 LN-2030 (4 ship, 2 back ordered to 1/8/2027) are entered, to ship with 61288, no freight.
   - The work **agrees**
7. 61846 Ronald Long: check 2281 for 221.54 against 223.23, because he left tax off the freight. Short 1.69, within the 5.00 tolerance, so released with the balance noted. 61855 Glasgow, MT goes second day: ground from 12/14 arrives 12/18, after the 12/17 need date; freight 25.50 + 6.00 + 28.00 = 59.50.
   - The work **agrees**
8. Released merchandise by ship date: 12/14/2026 3,972.80; 1/4/2027 213.00; 1/8/2027 76.50; 2/15/2027 280.80; 3/8/2027 305.00; 4/5/2027 213.00; sum 5,061.10.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
