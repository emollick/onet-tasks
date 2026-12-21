# Price and term the May billing hold batch

[All jobs](../../../README.md) › [Office support](../../README.md) › [Billing and Posting Clerks](../README.md) › everyday assignment for O\*NET task 23258

> **O\*NET task:** Compute credit terms, discounts, shipment charges, or rates for goods or services to complete billing documents.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in discounts, freight, surcharges, sales tax and payment terms on 24 held shipments so an irrigation supply wholesaler can post its May invoices. |
|:---|:---|
| Employer (invented) | Basin & Range Irrigation Supply, Las Vegas, NV |
| To hand over | Excel workbook (completed pre-bill batch) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket #20614: Freight & terms hold, batch H0528**
>
> | | |
> |---|---|
> | Queue | Billing |
> | Opened by | Andrea Willis, Billing Supervisor |
> | Assigned to | William Jordan |
> | Opened | Fri 5/29/2026, 8:05 AM |
> | Due | Today, end of day |
>
> Hey William,
>
> Last hold batch of the month is yours. 24 shipments, May 20 through 28, all picked and shipped with quantities confirmed. They just need their numbers so they can post as May.
>
> In the batch workbook:
>
> - **Lines tab:** discount, net price and extension on every line. Put the chain in the discount column the way we write it (60/10/5), or NET or QUOTE if that's where the price came from.
> - **Shipments tab:** everything in the shaded columns: volume step, delivery or freight and the other charges, tax, invoice total, then terms, discount date, cash discount amount and net due date. Use the billing note when there's something the customer or Robert would ask about, like freight allowed or a discount held.
> - **Batch total row** at the bottom of Shipments. I tie to that when I post.
>
> Leave the math as formulas where you can so I can click through a few. Don't move or rename the columns, the upload is picky about that.
>
> Everything you need is attached: discount schedule, delivery schedule, AR-12 for terms and tax, the customer extract I pulled this morning, the three open job quotes, the carrier log, and Floyd's fuel posting from Tuesday.
>
> Just send the same workbook back on this ticket, saved as H0528_prebill_complete.xlsx. No write-up needed. I'll post it before I head out, and then we're done with May.
>
> Thanks!  
> Andrea
>
> Attachments (8): H0528_prebill_hold.xlsx, Trade_Discount_Schedule_2026-2.pdf, Delivery_Freight_Schedule_2026-05-01.pdf, AR-12_Credit_Terms_and_Tax.docx, customer_terms_extract_20260529.csv, Job_Quotes_open_May2026.pdf, carrier_freight_log_0520-0528.csv, fuel_index_posting_0526.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AR-12\_Credit\_Terms\_and\_Tax.docx](inputs/AR-12_Credit_Terms_and_Tax.docx) · Word document, 37 KB
- [Delivery\_Freight\_Schedule\_2026-05-01.pdf](inputs/Delivery_Freight_Schedule_2026-05-01.pdf) · PDF, 6 KB
- [H0528\_prebill\_hold.xlsx](inputs/H0528_prebill_hold.xlsx) · Excel workbook, 21 KB
- [Job\_Quotes\_open\_May2026.pdf](inputs/Job_Quotes_open_May2026.pdf) · PDF, 8 KB
- [Trade\_Discount\_Schedule\_2026-2.pdf](inputs/Trade_Discount_Schedule_2026-2.pdf) · PDF, 6 KB
- [carrier\_freight\_log\_0520-0528.csv](inputs/carrier_freight_log_0520-0528.csv) · CSV table, 1 KB
- [customer\_terms\_extract\_20260529.csv](inputs/customer_terms_extract_20260529.csv) · CSV table, 2 KB
- [fuel\_index\_posting\_0526.eml](inputs/fuel_index_posting_0526.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [H0528\_prebill\_complete.xlsx](output/H0528_prebill_complete.xlsx) · Excel workbook, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Andrea, the H0528 workbook is done: all 24 shipments and 124 lines are priced, and nothing is left open. I recalculated the batch separately from the workbook formulas, and the two agree to the cent.
>
> **Batch totals to tie to**
>
> | | |
> |---|---|
> | Line total | \$120,679.87 |
> | Volume discount | \$1,235.21 |
> | Net merchandise | \$119,444.66 |
> | Delivery / freight | \$3,485.91 |
> | Fuel | \$352.92 |
> | Accessorials | \$1,138.06 |
> | Handling | \$122.92 |
> | Pallets | \$912.00 |
> | Sales tax | \$6,773.92 |
> | **Invoice total** | **\$132,230.39** |
> | Cash discount offered | \$1,395.31 |
>
> **The ones you may get asked about**
> - **Fuel:** May 20–22 shipments are at 14% (index \$4.71). May 26–28 are at 16% (index \$4.78).
> - **268420 Silver Sage:** the cash discount is held because \$2,114.60 is over 60 days on this morning's extract. If they've paid since then, the terms need to change before you post.
> - **268426 Summit Ridge:** the job quote makes this Net 30 with delivery added, so there is no cash discount or freight allowance.
> - **268432 Falcon Wash:** there is no freight allowance to Mesquite for them, so delivery and fuel of \$1,099.08 are billed.
> - **P2 terms, shipped May 26 or later:** these still post as May, but the discount date is July 10 and the net due date is July 25, per AR-12.
>
> **About the file**
> - Prices from the net sheet and job quotes are typed in, as are the zones, tax rates and terms wording. The rest of the math is formulas.
> - Zone and rated weight are blank where our truck didn't deliver.
> - Columns are in the same order with the same names. I widened Billing note so it reads in full, and set Discount to text so Excel doesn't turn something like 40/5 into a date.
>
> The file is `output/H0528_prebill_complete.xlsx`.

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

- **Nothing**. I recalculated every price, charge, tax, due date and total from the source documents, and all 24 invoices and the \$132,230.39 batch total matched. Columns are unchanged, formulas work and the notes are clear, so it can be posted.
- **Nothing** (counts). Prices, discounts, freight, tax, terms and due dates all follow the company's schedules and quotes. Totals add up, the formulas are live, and the original columns are untouched. It can be posted as it stands.
- **Nothing**. I recalculated every price, charge, tax, discount and total from the company's own schedules and all matched. Payment terms and due dates also follow the rules, the columns are unchanged and formulas are live, so it can be posted.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 24 invoices and 124 lines are priced, charged, taxed and dated as the company's schedules, quotes and credit terms require, and the \$132,230.39 batch total holds. The math is in live formulas, the columns are unchanged, and it is ready to post.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every line price, freight charge, tax, terms date and cash discount follows the schedules, including the awkward exceptions, and the batch total ties. | All 124 lines and 24 invoices follow the pricing, freight, tax and terms rules correctly, including the easily missed exceptions, with live formulas. | All 24 invoices come out right, including weight-break billing, carton extras, held discounts, quote terms and month-end due dates. |
| What holds it back | Rates and carrier charges are typed into long formulas without a lookup, and one common-carrier invoice has no billing note explaining its freight. | Discount and freight rates are typed into individual formulas, and a few billing notes are terse, so checking means going back to the schedules. | Rates and freight charges are typed into each row's formulas, and a few billing notes leave out the lower-weight-break explanation. |
| Why this grade | I repriced all the lines and checked the shipment charges against the rules and found no errors. Most clerks would miss at least one trap in this batch. Andrea could post it as is. | The batch is full of small exceptions, and most clerks would miss one or two in a day. This gets them right, ties to a batch total, leaves the original columns untouched, and can be posted as is. | The supervisor can post this as it stands. Every price, freight charge, tax, due date and total I checked followed the company's rules, with live formulas and unchanged columns. Most clerks would miss at least one trap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 124 lines and 24 invoices from the price, delivery, tax and terms documents. Every amount and date matched, including the \$132,230.39 total. The workbook layout is unchanged, so it can be posted as is.
- **Nothing** (counts). Every line price matched my recalculation from the price schedules. Freight, tax, terms and due dates follow the company's rules. The totals add up, the original columns are untouched, and the batch can be posted today.
- **Nothing**. I checked all 124 line prices and every shipment's freight, tax, terms and dates against the schedules, and they are right. The totals add up, the formulas work and the columns are unchanged, so Andrea can post it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 24 invoices and 124 lines are priced correctly, with the right freight, tax, terms and due dates, and the batch total of \$132,230.39 holds up. The math is in working formulas, the columns are unchanged, and it is ready to post.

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
| What it does best | Every price, freight charge, tax, term and due date I checked across the 24 invoices follows the schedules, including the easily missed exceptions. | All 24 invoices follow the layered discount, freight, tax and terms rules correctly, with working formulas and a batch total that ties. | Every price, freight charge, tax and due date I checked follows the schedules, including the easily missed weight-break, carton, pipe and past-due rules. |
| What holds it back | Rates, zones and allowance thresholds are typed into individual formulas, so tracing a figure back to its schedule takes some effort. | Rates, zones and freight-allowed thresholds are typed into individual formulas, and a few billed-freight invoices have no note explaining why no allowance applied. | Rates, carrier charges and freight-allowance thresholds are typed inside individual formulas, so tracing them means going back to the schedules. |
| Why this grade | The batch can be posted as it stands. Discounts, freight allowances, fuel weeks and held discounts are right where most clerks would slip at least once, formulas are live, and the short message flags the likely questions. | The batch is full of easy-to-miss exceptions, and my checks found every one handled correctly. The supervisor can post it today; most experienced clerks would slip on at least one invoice. | All 24 invoices can be posted as they stand, with live formulas and totals to tie to. Most experienced clerks would miss at least one of the many buried pricing, freight or terms rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Priced all 124 lines independently from Schedule 2026-2, the net sheet and the three job quotes, including the carton extra on quantity shipped: every discount chain, net price and extension matches
- Recomputed all 24 shipments (volume step, zone, delivery with next-break test, fuel by week, allowances, accessorials, waiting time, handling, pallets): all charges match to the cent
- Checked rated weight: 268415 at 5,000 lb, 268426 and 268433 at 2,000 lb are right. 268411 shows actual 380 lb, and the zone minimum applies either way
- Checked sales tax by ship-to county, with RESALE and GOV exempt and handling and pallets in the base: all match
- Checked terms, discount dates, cash discount and net due dates, including prox dates from the 26th on, the SD override, the Net 30 quote, the past-due hold and no discount on Group 10 pipe: all match
- Batch total row ties to my own totals: lines \$120,679.87, invoices \$132,230.39, tax \$6,773.92, cash discount \$1,395.31
- Read the formulas and recalculated the workbook in LibreOffice: no errors and no changed values
- Compared the workbook with the original: no headers or supplied data changed, and columns are in the same order. The only differences beyond the filled cells are the wider Billing note column and text format on Discount, as the message says
- Checked the figures and account statements in the message against the workbook and inputs: the totals, fuel rates, \$2,114.60 past due, \$1,099.08 for Falcon Wash and the July dates are all correct

Inspector 2:

- Priced all 124 lines independently from the discount schedule, net sheet, quotes and carton-extra rule: every discount chain, net price and extension matches
- Recomputed volume step, volume discount and net merchandise for all 24 invoices: all match
- Recomputed zones, delivery minimums, next-break rates, freight allowances, fuel (14% and 16%), accessorials, waiting time, redelivery, handling and pallets: every billed amount matches
- Rated weight: the only difference is 268411 (380 lb or 500 lb). Both come to the \$48 minimum and the delivery is allowed, so it is not an error
- Checked tax rate by ship-to, the tax base and RESALE/GOV exemptions: all match
- Checked terms, quote and order overrides, the 26th prox cutoff, discount dates, net due dates and cash discount excluding Group 10 pipe: all match
- Checked the past-due discount hold on 268420: the printed terms and note follow AR-12
- Batch total row matches my own totals, including invoice total \$132,230.39 and cash discount \$1,395.31
- Recalculated the workbook in LibreOffice: every value equals the saved value, with no errors
- Compared with the original workbook: no supplied cell changed, columns not moved or renamed, only the Billing note column widened
- Checked the totals and account notes in the message against the workbook and source files: they are accurate

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch totals for 24 invoices and 124 lines: line total \$120,679.87, volume discount \$1,235.21, net merchandise \$119,444.66, delivery/freight \$3,485.91, fuel \$352.92, accessorials \$1,138.06, handling \$122.92, pallets \$912.00, sales tax \$6,773.92, invoice total \$132,230.39, cash discount offered \$1,395.31. Computed from shipped quantities, chain discounts with net prices to four decimals, extensions to the cent.
   - The work **agrees**
2. Volume step: 3% on 268414 and 268433; 2% on 268411, 268413, 268418, 268419, 268423 and 268431; none on the rest. Only table-priced lines count; net-sheet and quoted lines and class D are excluded.
   - The work **agrees**
3. Next-break rating: 268426 (1,855 lb, zone 1) bills as 2,000 lb x \$5.10/cwt = \$102.00, below \$133.56 at actual weight, plus 16% fuel \$16.32. No freight allowance because quote Q-26-0341 says so, and quote terms give Net 30 due 6/25/2026. Invoice total \$9,658.38.
   - The work **agrees**
4. 268414 Dixie Red Rock (class A, common carrier): carrier charge \$418.62 less 3% of net merchandise \$10,400.56 (\$312.02) = freight \$106.60; handling 10% of the full charge = \$41.86; resale, no tax; total \$10,629.02.
   - The work **agrees**
5. Freight allowed (delivery and fuel zero) on 268411, 268413, 268417, 268419, 268421, 268431 and 268433 under the schedule; 268415 is delivered pricing under quote Q-26-0318. Accessorials, waiting time and pallets still bill.
   - The work **agrees**
6. 268420 Silver Sage: no cash discount because \$2,114.60 is over 60 days; terms print 'Net 25th prox', due 6/25/2026; total \$3,795.58.
   - The work **agrees**
7. Prox cutoff: P2 invoices dated May 20-22 get discount date 6/10/2026 and due date 6/25/2026; P2 invoices dated May 26-28 (268425, 268428, 268429, 268431, 268433) get 7/10/2026 and 7/25/2026. 268413 early-buy is also 7/10 and 7/25 under code SD.
   - The work **agrees**
8. 268428 Red Mesa, Pahrump job: zone 3, 2,462 lb x \$11.90/cwt = \$292.98, fuel 16% \$46.88, forklift \$65 plus waiting 5 x \$25 = \$190, Nye County tax 7.6% \$488.21, total \$7,441.90; cash discount \$48.56 after leaving out pipe.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
