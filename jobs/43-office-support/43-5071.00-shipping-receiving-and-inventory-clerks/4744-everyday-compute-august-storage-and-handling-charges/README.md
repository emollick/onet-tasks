# Compute August storage and handling charges

[All jobs](../../../README.md) › [Office support](../../README.md) › [Shipping, Receiving, and Inventory Clerks](../README.md) › everyday assignment for O\*NET task 4744

> **O\*NET task:** Compute amounts, such as space available, shipping, storage, or demurrage charges, using computer or price list.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out a month of storage, handling, yard and labor charges for fifteen client accounts of a small trade show exhibit house, with supporting detail. |
|:---|:---|
| Employer (invented) | Almaden Exhibit Works, San Jose, CA |
| To hand over | Excel workbook with account summary and charge detail |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Hamilton <maxine@almadenexhibitworks.com>  
> **To:** Timothy Okafor <timothy@almadenexhibitworks.com>  
> **Cc:** Soo-ah Esposito <sooah@almadenexhibitworks.com>  
> **Date:** Wednesday, September 2, 2026, 8:12 AM  
> **Subject:** August storage and handling charges
>
> Timothy,
>
> Please work up the August storage and handling charges for all the storage accounts. Andrew did July. It is yours from August on.
>
> Everything is attached:
>
> - rate_schedule_2026.pdf, our price list
> - account_terms.docx, who has special terms
> - storage_inventory_2026-07-31.xlsx, what every client had with us at the end of July
> - dock_log_2026-08.xlsx, Carlos's August log, with the yard sheet and work orders on their own tabs
> - charges_summary_2026-07.xlsx, Andrew's July summary
>
> I need one Excel workbook. Put a summary sheet in front, one line per account, with the same columns Andrew used and a grand total. Behind it, put the detail: storage piece by piece, handling shipment by shipment with the log number, parcels, yard, and labor and supplies. Show the cubic feet, weights, days or hours and the rate on each line, so that if a client calls we can see how we got there. The detail has to add up to the summary.
>
> Soo-ah types the invoices from the summary and sends each client their own detail lines as backup, so make it easy to pull one account at a time. Leave sales tax off. She adds it.
>
> If something in the log won't be billed, or waits for September, list it with the reason so nobody asks me about it later.
>
> I'd like it by noon Friday so the invoices go out before Labor Day.
>
> Thanks,  
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [account\_terms.docx](inputs/account_terms.docx) · Word document, 37 KB
- [charges\_summary\_2026-07.xlsx](inputs/charges_summary_2026-07.xlsx) · Excel workbook, 8 KB
- [dock\_log\_2026-08.xlsx](inputs/dock_log_2026-08.xlsx) · Excel workbook, 24 KB
- [rate\_schedule\_2026.pdf](inputs/rate_schedule_2026.pdf) · PDF, 6 KB
- [storage\_inventory\_2026-07-31.xlsx](inputs/storage_inventory_2026-07-31.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [charges\_summary\_2026-08.xlsx](output/charges_summary_2026-08.xlsx) · Excel workbook, 134 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Maxine,
>
> The August charges are ready in one workbook. The grand total is **\$27,636.69** before sales tax across 15 accounts, and the detail adds up to the summary for every account.
>
> | Storage | Handling in | Handling out | Parcels | Yard | Labor and supplies |
> |---|---|---|---|---|---|
> | 6,150.39 | 7,873.60 | 10,261.20 | 130.00 | 780.00 | 2,441.50 |
>
> **For Soo-ah**
> - **Client backup:** each account has its own one-page sheet. Click the account number on the summary, then print it or save it as a PDF. Please don't email the Excel sheet itself, because its figures link to the rest of the workbook.
> - **Sales tax:** a small table under the summary splits labor from supplies. I kept Marisol's \$20.00 weight ticket in its own column because I wasn't sure it is taxable.
> - **Parsec:** this bill goes to Fennimore Field Marketing and has to show PO FFM-26-0317.
>
> **Please check before the invoices go out**
> 1. **Corvane, trailer 53184, \$225.00:** it was dropped 7/29 and pulled 8/5, so all of its yard time bills in August. Andrew's July summary also shows \$45.00 of yard for Corvane. I don't have the July yard sheet. If that \$45.00 was for this trailer, take it off August.
> 2. **Palisade, container OOLU 772915-0, \$180.00:** we emptied it 8/12, but the drayman was late and didn't pull it until 8/17. I charged the four days per the schedule. This is their first bill, so they may call about it.
>
> **Calls I made**
> - **Kestrel:** the 68 lb UPS box is over 50 lb, so I billed it as freight at the 200 lb minimum, \$28.00. It shows under Handling in.
> - **Brightwater:** the header that came in late on 8/19 is its own shipment, at \$70.00 handling plus a half month of storage.
>
> **Not billed, or waiting** (reasons are on the "Not billed" sheet)
> - **Waiting for a later month:**
>   - Lumenfold's trailer 4471 was still here 8/31. Yard charges run \$45.00 a day from 9/1 and bill in the month it is pulled.
>   - Orchard Nine's new booth was free through August.
>   - Palisade's new booth is free through September.
> - **Not billed:**
>   - Voided log number S-2595
>   - The refused tile
>   - The Vireo lid repair you waived, which would have been \$117.00
>   - Two units pulled within free time
>   - Our own scrap bin
>
> As a check, I ran the same storage method on July. It matched Andrew's figure for 13 of his 14 accounts. The Science Fair matches only if two of its pieces came back in the second half of July, and I can't confirm that from the files.
>
> Timothy
>
> Files are in /work/output:
> - charges_summary_2026-08.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The charges follow the price list and each client's special terms, and the detail adds up to the summary. Each account has its own sheet to send, and unbilled or September items are listed with reasons.
- **Nothing** (counts). I reworked the charges from the price list, client terms and dock log, and they match. The detail adds up to the summary, each client has its own sheet, and unbilled items are listed with reasons.
- **Nothing**. The charges follow the price list and each client's special terms, the detail adds up to the summary, each client has a separate sheet, and unbilled items are listed with reasons. Invoices can be typed from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook bills all 15 accounts correctly, \$27,636.69 before tax, and every line traces back to the logs, price list and special terms. Each client has its own sheet, and unbilled items are listed with reasons. No mistakes were found.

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
| What it does best | Every tricky charge is right, and each client has a printable backup sheet that ties to the summary through live check totals. | Every charge checks out against the price list and special terms, and each client has a print-ready sheet that ties to the summary. | Every tricky charge is right, and each account has its own printable backup sheet that ties to the summary. |
| What holds it back | With 24 tabs and the same detail shown both by category and by account, the workbook is bulkier than it needs to be. | The workbook is large, with 24 tabs that repeat the same detail, so it takes a moment to learn your way around. | The workbook is large, with 23 sheets and wide storage pages that print small. |
| Why this grade | The surcharges, free days, discounts and half-month rules I recalculated were all correct. The invoice clerk gets a ready sheet per client, and unbilled items are listed with reasons. Most clerks would slip on at least one rule. | I recalculated storage, handling, yard and labor, and all matched. The tricky rules were applied correctly, unbilled items are listed with reasons, and invoices can go out directly from it. Most clerks would miss at least one rule. | The charges follow the price list and special terms without a billing error, where most clerks would slip on one or two. Invoices can be typed straight from it, with client backup ready and unbilled items explained. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the August charges from the dock log, inventory and price list, and they match. Detail adds up to the summary. The one slip, a note about September's trailer rate, changes no August invoice.
- **Nothing** (counts). Every August charge agrees with the price list, client terms and dock log, and the detail adds up to the summary. The incomplete September trailer rate changes no August bill, and the workbook's yard sheet gives both rates.
- **Nothing**. Every August charge I recalculated matches the price list, client terms and dock log, and the detail adds up. The trailer note omits a later, higher daily rate, but that affects no August bill.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Not billed" sheet and the message say Lumenfold's trailer 4471 runs \$45.00 a day from 9/1 until pulled. That rate lasts only five days; from 9/6 it is \$75.00. August is unaffected, and the trailer is due to load 9/1. *(fact or figure)*

The verdict: The August charges are right for all 15 accounts, the detail adds up to the \$27,636.69 total, and each client has a sheet ready to send. The only slip is a note on one waiting trailer that leaves out a later, higher daily rate.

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
| What it does best | Every charge follows the price list and each client's special terms, and the detail ties to the summary with live formulas and checks. | Every charge follows the price list and special terms, and the detail ties to the summary, with a ready-to-send backup sheet for each client. | Every charge follows the price list and special terms, ties to the summary, and has a ready-to-send sheet for each client. |
| What holds it back | It says Lumenfold's waiting trailer costs \$45 a day until pulled, omitting the rise to \$75 after five days. | The note on Lumenfold's waiting trailer gives \$45 a day without saying it rises to \$75 after five days. | The note on Lumenfold's waiting trailer gives \$45 a day without saying it rises to \$75 after five days. |
| Why this grade | The billing is right across 15 accounts despite many tricky rules. Each client has a ready backup sheet, unbilled items carry reasons, and a possible double charge is flagged. The one slip doesn't touch August's bills. | No billing error was found across 15 accounts with many tricky rules. Unbilled items are listed with reasons, and a possible double charge is flagged. The only slip concerns a future rate and changes nothing in August. | The bills are right across many easy-to-miss rules, and each client has its own backup page. It also flags a possible double charge from July. The only slip is a September rate note that changes no August figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Storage recomputed for every piece from the inventory and dock log (rounding, 96 in. floor rule, half months, free new builds, Vireo held space, 10% volume, 15% nonprofit, \$85 minimum): \$6,150.39, and all 15 accounts match
- Handling recomputed for all 22 billed shipments (100 lb rounding, 200 lb minimum, early/late, Saturday and uncrated surcharges, Corvane \$12 rate, nonprofit discount): \$7,873.60 in and \$10,261.20 out, all match
- Parcels: 20 at \$6.50 = \$130.00, matches. The 68 lb Kestrel box is correctly billed as freight at \$28.00
- Yard days counted for all six client units with business-day free time: Corvane \$225, Kestrel \$375, Palisade \$180, others \$0, total \$780.00, matches
- Labor, forklift and supplies recomputed for all ten work orders: \$2,441.50, matches. Vireo repair is correctly left out, and its \$117.00 value is right
- Grand total \$27,636.69 ties across the summary, detail sheets and 15 account sheets. The formulas sampled are live and correct, with no errors after recalculation
- Log lines sheet compared with the dock log: 142 lines in each, total weight 118,833 lb in each
- PO numbers, bill-to, client names and summary columns checked against the terms and the July file: correct
- Message claims checked: July storage method reproduces Andrew's figures, and the Science Fair figure works only with two pieces at a half month, as stated
- Not billed sheet checked against the log, yard sheet and work orders: complete, with correct reasons
- Workbook rendered to PDF: each account sheet fits one page, and the eight account pages viewed are readable

Inspector 2:

- Storage: independently recalculated every piece for 15 accounts (rounding, 96 in. floor height, half months, shop-build free months, Vireo held space, Parsec \$0.40 rack rate, volume discount, \$85 minimum, nonprofit 15%). All accounts match, total 6,150.39
- Handling: rebuilt every shipment from the dock log (weights, 200 lb minimum, early, late, Saturday and uncrated surcharges, Corvane \$12 rate, nonprofit discount, 68 lb parcel as freight). In 7,873.60 and out 10,261.20 both match
- Parcels: 20 parcels at \$6.50 = 130.00, matches
- Yard: free time and charged days worked out for all 7 units. Kestrel 375, Corvane 225, Palisade 180, the rest zero or waiting. Matches 780.00
- Labor and supplies: all 10 work orders recalculated, including quarter-hour rounding, 1 man-hour minimum, Saturday time and a half and forklift. Matches 2,441.50
- Grand total 27,636.69: full recalculation in LibreOffice gave no differences from the saved values. Summary, detail sheets and account sheets all agree
- Formulas: sampled storage, handling, yard, labor, parcel and account-sheet formulas. They read from the rates sheet and log lines correctly
- Not billed sheet: void S-2595, refused tile, W-417 (\$117.00), two units inside free time, scrap bin, trailer 4471 and both shop builds are all listed with correct reasons
- Message claim on July: spot-checked Quillon, Lumenfold, Brightwater and Science Fair against Andrew's storage figures. The claim holds, including the two half-month Science Fair pieces
- Layout: account links point to the right sheets, each account sheet is set to fit one page, and the pages viewed were readable with nothing cut off
- Terms: PO numbers, Parsec bill-to and special rates match account\_terms.docx

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Grand total before sales tax is \$27,636.69: storage 6,150.39, handling in 7,873.60, handling out 10,261.20, parcels 130.00, yard 780.00, labor and supplies 2,441.50.
   - The work **agrees**
2. Account totals: 1012 1,815.82; 1019 5,443.74; 1023 85.00; 1031 1,004.88; 1036 786.14; 1040 3,203.66; 1044 3,341.06; 1047 538.32; 1052 2,665.36; 1055 1,076.61; 1058 1,732.98; 1061 1,085.12; 1063 1,312.92; 1066 805.58; 1067 2,739.50. A cent or two of difference from rounding discounts line by line is fine.
   - The work **agrees**
3. Storage with special treatment: Kestrel 2,571 cu ft and Corvane 2,806 cu ft both pass 2,500, so 10% off gives 1,008.74 and 1,119.06; Ohlone computes to 47.38 and is raised to the 85.00 minimum; Parsec rack at \$0.40 gives 353.66; Science Fair less 15% is 164.61; Vireo space is held so all 8 pieces are charged, 396.42.
   - The work **agrees**
4. Storage timing and class: Brightwater 247.38, with 1031-06 (back 8/19) at half a month; Lumenfold 493.64, with two pieces received 8/18 at half; Quillon 804.06, with pieces back 8/13 at a full month; class F pieces use 96 in. height; shop-built pieces for Orchard Nine (7) and Palisade (4) are free in August.
   - The work **agrees**
5. Handling surcharges: Parsec out 8/3 (6:40 am) 1,520.00 and in 8/7 (5:25 pm) 1,330.00 at +25%; Quillon container 8/6 with uncrated bench 1,073.80 at +30%; Bay Trellis out Saturday 8/22 uncrated 230.40 at +80% and in 8/24 after 4 pm uncrated 173.60 at +55%; Science Fair out Saturday 8/15 346.80 after +50% and 15% off.
   - The work **agrees**
6. Other handling: Corvane out 8/4 is 13,445 lb, 135 x \$12.00 = 1,620.00; Kestrel out 8/17 is 25,190 lb, 252 x \$16.00 = 4,032.00; the 68 lb UPS parcel for Kestrel is freight at the 200 lb minimum, 28.00.
   - The work **agrees**
7. Yard: Corvane trailer 5 days 225.00; Kestrel trailer 7 days (5 x 45 + 2 x 75) 375.00; Palisade container 4 days 180.00; Quillon and Halberd units left within free time, no charge.
   - The work **agrees**
8. Not billed or held over: Lumenfold trailer 4471 waits for September (still in yard 8/31); R-2655 refused freight; S-2595 void, reissued as S-2597; W-417 no charge, our damage; R-2657 no handling-in from our shop; the scrap bin is the company's own.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
