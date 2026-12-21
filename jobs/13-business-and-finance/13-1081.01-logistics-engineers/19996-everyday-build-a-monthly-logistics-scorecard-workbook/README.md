# Build a monthly logistics scorecard workbook

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 19996

> **O\*NET task:** Develop logistic metrics, internal analysis tools, or key performance indicators for business units.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable Excel scorecard that measures delivery, fill, cold chain, freight and claims for three business units of an animal health distributor. |
|:---|:---|
| Employer (invented) | Lodgepole Animal Health Supply, Sidney, NE |
| To hand over | Excel workbook with scorecard, trend, miss list and definitions |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Operations meeting, Tuesday 15 September 2026, Sidney DC**  
> Notes: Denise Luna, VP Operations (d.luna@lodgepoleahs.com)  
> Present: Wanda Howell (DC), Gabriel Guerrero (transportation), Linh Brooks (finance), Margaret Reyes (Clinic), Samantha Payne (Feedlot & Dairy), Dakota Haddad (Retail), Opal Turner (operations coordinator)
>
> **Item 4. Logistics scorecard by business unit**
>
> Wanda's sheet reports "shipped same day" for the whole DC. The three unit managers can't use it. We agreed seven measures, with targets for each unit. Definitions follow OPS-014 and the Targets sheet, with no local variations.
>
> **Action: Logistics Engineering. One Excel workbook (.xlsx), to me by Thursday 24 September.** It goes to the unit managers at the 29 September review.
>
> It must contain:
>
> 1. **Scorecard.** Pick a month; see all seven measures, plus logger capture, for each unit and the company, with target and status. Prints on one landscape letter page. Deliver it set to August.
> 2. **Trend.** Every measure by unit and month, June to December. A month stays blank until finance has closed it.
> 3. **Miss list.** Every order in the picked month that missed OTIF: order, customer, unit, promised, shipped, delivered, and why. The reasons are late out of the DC, late in transit, and short. An order can be both late and short.
> 4. **Definitions.** One page. For each measure: what goes on top, what goes underneath, what is left out, which month it lands in, and the source file. A unit manager should be able to settle an argument with it.
> 5. **Loading steps** for Opal.
>
> Opal runs it from September on. Each month's exports are a full re-pull from 1 June in the same layout, so she pastes over the old data. She must not have to touch a formula. Size it to hold through December at current volume. Live formulas throughout, no macros. Everyone is on Microsoft 365.
>
> Files: order header, order line and shipment exports (anything shipped or due 1 June to 31 August, pulled 14 September), logger downloads, customer master, claims log, targets and finance figures, and OPS-014.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OPS-014\_outbound\_service\_policy.docx](inputs/OPS-014_outbound_service_policy.docx) · Word document, 40 KB
- [claims\_log\_2026.xlsx](inputs/claims_log_2026.xlsx) · Excel workbook, 13 KB
- [customer\_master.xlsx](inputs/customer_master.xlsx) · Excel workbook, 13 KB
- [kpi\_targets\_and\_finance.xlsx](inputs/kpi_targets_and_finance.xlsx) · Excel workbook, 8 KB
- [logger\_downloads.csv](inputs/logger_downloads.csv) · CSV table, 96 KB
- [order\_lines\_0601\_0831.csv](inputs/order_lines_0601_0831.csv) · CSV table, 731 KB
- [orders\_hdr\_0601\_0831.csv](inputs/orders_hdr_0601_0831.csv) · CSV table, 194 KB
- [shipments\_0601\_0831.csv](inputs/shipments_0601_0831.csv) · CSV table, 298 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Logistics\_Scorecard\_2026.xlsx](output/Logistics_Scorecard_2026.xlsx) · Excel workbook, 5.6 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise, the workbook is ready and set to August. It has the Scorecard, Trend, Miss list, Definitions and Loading steps you asked for. I added a Checks tab that flags a bad load.
>
> **What August shows (95.2% means percent of orders, lines or shipments unless noted)**
>
> | Measure | Clinic | Feedlot & Dairy | Retail |
> |---|---|---|---|
> | Shipped on schedule | 91.2 Red | 90.8 Red | 93.2 Yellow |
> | Delivered on time | 87.2 Red | 90.1 Yellow | 90.0 Yellow |
> | Line fill | 94.2 Yellow | 91.6 Red | 94.4 Yellow |
> | OTIF | 73.4 Red | 70.6 Red | 71.8 Yellow |
> | Cold chain pass | 94.8 Red | 97.5 Yellow | 93.4 Red |
> | Logger capture | 92.5 Yellow | 91.5 Yellow | 90.0 Yellow |
> | Freight, % of net sales | 6.03 Yellow | 2.31 Green | 5.26 Yellow |
> | Claims per 1,000 lines | 7.5 Red | 10.8 Red | 10.1 Red |
>
> - **August is the first month with any red.** It has 11 reds; June and July have none.
> - **Short lines are the main cause of OTIF misses.** Of 1,174 orders promised in August, 326 missed. Of those, 225 were short, 97 left the DC late and 35 were late in transit. 31 were both late and short.
>
> **To confirm before 29 September**
> 1. **Did orders 518844 (Feedlot & Dairy) and 520450 (Clinic) really never ship?** They are still open with no shipment on file, so they count as misses.
> 2. **Can the carrier give delivery dates for orders 519649 (Clinic) and 520466 (Retail)?** They shipped on time, but with no delivery date they count as late.
> 3. **Will any open August claims be denied?** Six of the 38 counted are still open. If both Clinic ones are denied, Clinic claims go from red to yellow.
> 4. **Should sample shipments count in cold chain and logger capture?** The Targets sheet says so only for freight. I included them because OPS-014 puts a logger on every refrigerated shipment. Leaving them out changes one status: Clinic's June cold chain goes from yellow to green.
>
> **Late orders:** if an order left late, I put the lateness on the DC, whatever the carrier did afterward.
>
> **For Opal**
> - She pastes nine sheets into the yellow tabs, picks the month and reads Checks. The other tabs are protected, without a password.
> - Earlier months can move a little with each load, as late claims and delivery dates come in.
> - It holds 12,000 orders and 40,000 lines. December needs about 9,300 and 31,600 at current volume.
>
> **Testing:** every Trend figure and all 326 August misses match a separate calculation from the raw files. A made-up full load through December also matched. I tested in LibreOffice, not Excel, so please open it once in Microsoft 365 and print the Scorecard before it goes out.
>
> The workbook is `output/Logistics_Scorecard_2026.xlsx`.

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

- **Nothing**. All five requested parts are there. I recalculated the order, shipment, freight and claims counts from the raw files and they matched, as did August's 326 missed orders. The monthly reload is clearly explained, with built-in checks.
- **Nothing** (counts). I recalculated the unit figures for June to August from the raw files and they matched. All five requested parts are there, the formulas are live, and Opal has clear steps and built-in error checks.
- **Nothing**. I recalculated the order, delivery, temperature and freight counts from the source files and they matched. All five requested parts are there, and the monthly reload is clearly explained, has room through December and checks itself.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook delivers all five requested parts, and its June to August figures and August list of missed orders match a fresh calculation from the source files. A trial September load filled in correctly without touching a formula. No mistakes were found.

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
| What it does best | Every measure for June to August matches an independent rebuild from the raw files, including the tricky holiday, refrigerated-hold and fleet-stop rules. | Every figure follows the written policy exactly, including awkward cases such as refrigerated parcel holds and claims logged with a prefixed order number. | It applies every policy rule correctly in live formulas, then backs each figure with counts, an order-level trail and 31 data checks. |
| What holds it back | The workbook is heavy, with large protected calculation tabs left visible and dense definitions text, so recalculation and browsing may feel slow. | It is a heavy workbook with many visible working tabs, so recalculation after each paste may be slow, and August's results get no commentary. | The Definitions page is dense, and the many visible calculation tabs may daunt a unit manager. |
| Why this grade | All five requested parts are there and the figures are right. The monthly paste routine is simple, and 31 built-in checks catch bad loads. Most professionals would slip on at least one policy rule. | My independent rebuild from the raw files matched its figures. All five requested parts are there, pasting new data touches no formulas, and 31 built-in checks catch loading errors. Most professionals would miss some policy details. | All five requested parts are there and work, and close testing found no mistake that matters. Opal can load data by pasting alone, and built-in checks catch bad loads. Most professionals would slip on some date, freight or claims rule. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the raw files supported the scorecard figures, the month picker works, and all five requested parts are there. The only confirmed fault is a garbled heading in the covering message, which misleads nobody and isn't in the workbook.
- **Nothing** (counts). I recalculated every unit's monthly figures from the raw files and all matched. Every requested sheet is there, with live formulas and clear loading steps. The garbled heading in the message misleads nobody and is not in the workbook.
- **Nothing**. I recalculated every unit's monthly figures and the August list of missed orders from the raw files, and all matched. All five requested parts are there. The garbled heading in the covering message misleads nobody.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The heading above the August table in the covering message says "95.2% means percent of orders, lines or shipments". No 95.2 appears in the table, so the note is garbled. It should just say figures are percentages unless noted. *(wording)*

The verdict: The workbook does everything asked: every monthly figure, status and all 326 August misses match the raw files, and a newly closed month fills in without touching formulas. The only fault found is one garbled heading in the covering message.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It turns tricky promise-date, cold-chain and freight rules into correct live formulas, with counts behind every figure and 31 load checks. | It applies the tricky policy rules correctly in live formulas, and a checks page catches bad data loads before anyone relies on them. | It applies the tangled promise-date, fill and freight rules correctly with live formulas, and adds 31 checks that catch a bad monthly load. |
| What holds it back | It was never opened in Excel itself, and the covering message has a garbled heading above the August table. | It was never opened in Excel itself, and the covering message has a garbled heading above the August table. | It was never opened in Excel itself, the formulas are heavy, and the message's table heading carries a garbled percentage note. |
| Why this grade | All five requested parts are there and no mistake that matters was found. The monthly operator gets clear steps and automatic checks, and the open questions are specific. Most professionals would miss a rule or skip the safeguards. | Everything requested is there, and close testing found no mistake that matters. Definitions and loading steps are clear, and it raises the right questions before the review. Most professionals would get at least one policy rule wrong. | All five requested parts are there and usable. My own recalculation of the order and line measures matched for all three months. Most professionals would slip on some rule or skip the load checks; the flaws here are small. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all seven measures plus logger capture from the raw files, by unit and company for June, July and August: every Trend and Scorecard figure matched to 4 decimals.
- Recomputed the must-ship and promised date for every service order (cutoffs, holidays, parcel hold, later requested dates): no differences from calc\_Orders.
- Rebuilt the August miss list: all 326 orders matched on customer, unit, dates, lines short and reason. The counts of 97 late from the DC, 35 late in transit, 225 short and 31 both also matched.
- Checked targets, limits and statuses: 11 reds in August and none in June or July, as the message says.
- Checked the message's side claims. These were the two unshipped orders, the two with no delivery date, six open August claims, the Clinic claims status if both are denied, the effect of leaving out samples, and the December volumes. All were correct.
- Loaded a simulated full re-pull with extra September to November data and added finance columns for September and October, then recalculated in LibreOffice. June to October matched my separate calculation, unclosed November stayed blank, and the stale claims log was flagged.
- Checked claims handling ('SO' prefixes, denied, open, non-logistics reasons, claims on non-service orders), duplicate logger downloads and ERR reads: all handled correctly.
- Checked the page setup and rendered pages: Scorecard is one landscape letter page, Definitions is one page and readable, and the Loading steps match the tabs and input files.
- Compared the Definitions text with OPS-014 and the Targets sheet: no contradictions found.

Inspector 2:

- Rebuilt all seven measures plus logger capture from the raw files in separate code, by unit, for June, July and August: every Trend and Scorecard figure and status matches.
- Promised date and must-ship date recomputed for every service order (cutoffs, holidays, later requested dates, refrigerated parcel hold): no differences.
- August Miss list: 326 orders, the same set as mine. Dates, short flags and reasons all agree (97 DC, 35 transit, 225 short, 31 both).
- Freight: carrier charges, stops by customer and run, and fleet share recomputed: they match. Claims with 'SO' prefixes, denied, open, will-call and drop-ship claims are handled correctly.
- Message claims checked and correct: 11 August reds and none earlier, orders 518844, 520450, 519649 and 520466, 6 of 38 claims open, effect of Clinic denials, effect of leaving out samples, December volumes.
- Recalculated in LibreOffice with June, with July filtered to Feedlot & Dairy, and with September not closed: all correct, and September stays blank.
- Added a September finance column without new exports: the month fills and three checks say LOOK, as they should.
- Cloned data for September to November (about 8,000 orders): promised and must-ship dates match separate code for all 3,581 cloned service orders, and all checks pass.
- Calc tab formulas run unbroken to 12,000 orders, 40,000 lines, 12,500 shipments and 6,500 downloads. No macros.
- Page images and print setup: the Scorecard fits one landscape letter page, Definitions is one readable page, and Loading steps and Checks are readable.
- Definitions and the Policy tab compared with OPS-014 and the Targets sheet: they agree.
- Not tested in Microsoft Excel itself. The message says the same.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. August 2026. Orders due (ST, not CX, promised date in August): Clinic 523, Feedlot & Dairy 282, Retail 369, Company 1,174. Shipped on schedule %: Clinic 91.20 (red), Feedlot & Dairy 90.78 (red), Retail 93.22 (yellow), Company 91.74 (no status). Delivered on time %: Clinic 87.19 (red), Feedlot & Dairy 90.07 (yellow), Retail 89.97 (yellow), Company 88.76 (no status). Promised date = cutoff, ship day, refrigerated parcel hold and transit from OPS-014, or a later requested date; must-ship = promised less lane transit.
   - The work **agrees**
2. August 2026. Order lines not cancelled: Clinic 1,728, Feedlot & Dairy 924, Retail 1,486, Company 4,138. Line fill %: Clinic 94.21 (yellow), Feedlot & Dairy 91.56 (red), Retail 94.41 (yellow), Company 93.69 (no status). OTIF %: Clinic 73.42 (red), Feedlot & Dairy 70.57 (red), Retail 71.82 (yellow), Company 72.23 (no status). Line is full when Qty\_Rel1 >= Qty\_Ord; OTIF needs delivered on time and every live line full.
   - The work **agrees**
3. August 2026. Refrigerated shipments by ship month: Clinic 371, Feedlot & Dairy 130, Retail 219, Company 720; readable: Clinic 343, Feedlot & Dairy 119, Retail 197, Company 659. Cold chain pass %: Clinic 94.75 (red), Feedlot & Dairy 97.48 (yellow), Retail 93.40 (red), Company 94.84 (no status). Logger capture %: Clinic 92.45 (yellow), Feedlot & Dairy 91.54 (yellow), Retail 89.95 (yellow), Company 91.53 (no status). ERR and missing downloads are unreadable; repeated downloads count once per Ship\_No. Retail capture prints as 90.0 but is 89.95.
   - The work **agrees**
4. August 2026. Fleet cost 38,818 shared over Clinic 257, Feedlot & Dairy 199, Retail 154, Company 610 stops (distinct run and customer); carrier charges Clinic 7,624, Feedlot & Dairy 5,626, Retail 23,196, Company 36,446; freight Clinic 23,978, Feedlot & Dairy 18,290, Retail 32,996, Company 75,264. Outbound freight % of net sales: Clinic 6.03 (yellow), Feedlot & Dairy 2.31 (green), Retail 5.26 (yellow), Company 4.14 (no status).
   - The work **agrees**
5. August 2026. Logistics claims (SHT, MIS, DMG, TMP, not denied, on ST orders due in the month; 'SO ' prefix stripped): Clinic 13, Feedlot & Dairy 10, Retail 15, Company 38. Logistics claims per 1,000 lines: Clinic 7.52 (red), Feedlot & Dairy 10.82 (red), Retail 10.09 (red), Company 9.18 (no status).
   - The work **agrees**
6. August miss list: 326 orders miss OTIF (Clinic 139, Feedlot & Dairy 83, Retail 104). Late out of the DC 97, late in transit 35, short 225; 31 are both late and short (97+35+225-31=326). Two had not shipped at the pull; two shipped with no delivery date.
   - The work **agrees**
7. Trend, June 2026. Shipped on schedule %: Clinic 95.28 (green), Feedlot & Dairy 94.53 (yellow), Retail 97.80 (green), Company 96.04 (no status). Delivered on time %: Clinic 93.47 (yellow), Feedlot & Dairy 93.03 (green), Retail 93.64 (green), Company 93.45 (no status). Line fill %: Clinic 94.68 (yellow), Feedlot & Dairy 95.77 (yellow), Retail 95.14 (green), Company 95.02 (no status). OTIF %: Clinic 78.77 (yellow), Feedlot & Dairy 82.09 (yellow), Retail 77.75 (yellow), Company 78.98 (no status). Cold chain pass %: Clinic 97.91 (yellow), Feedlot & Dairy 100.00 (green), Retail 96.64 (yellow), Company 97.76 (no status). Logger capture %: Clinic 93.19 (yellow), Feedlot & Dairy 97.89 (green), Retail 94.07 (yellow), Company 94.07 (no status). Outbound freight % of net sales: Clinic 5.84 (yellow), Feedlot & Dairy 2.13 (green), Retail 4.78 (green), Company 4.20 (no status). Logistics claims per 1,000 lines: Clinic 5.37 (yellow), Feedlot & Dairy 1.69 (green), Retail 6.60 (yellow), Company 5.34 (no status).
   - The work **agrees**
8. Trend, July 2026. Shipped on schedule %: Clinic 95.05 (green), Feedlot & Dairy 94.69 (yellow), Retail 96.03 (green), Company 95.29 (no status). Delivered on time %: Clinic 91.47 (yellow), Feedlot & Dairy 92.75 (green), Retail 93.20 (green), Company 92.23 (no status). Line fill %: Clinic 94.71 (yellow), Feedlot & Dairy 98.18 (green), Retail 97.00 (green), Company 96.07 (no status). OTIF %: Clinic 79.18 (yellow), Feedlot & Dairy 87.44 (green), Retail 83.57 (green), Company 82.02 (no status). Cold chain pass %: Clinic 96.66 (yellow), Feedlot & Dairy 96.55 (yellow), Retail 97.66 (yellow), Company 96.93 (no status). Logger capture %: Clinic 88.92 (yellow), Feedlot & Dairy 92.55 (yellow), Retail 92.93 (yellow), Company 90.59 (no status). Outbound freight % of net sales: Clinic 5.91 (yellow), Feedlot & Dairy 2.15 (green), Retail 5.35 (yellow), Company 4.34 (no status). Logistics claims per 1,000 lines: Clinic 3.60 (green), Feedlot & Dairy 7.59 (yellow), Retail 4.39 (green), Company 4.53 (no status). September to December are blank: finance has not closed them, though the exports already hold 44 orders promised in September.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
