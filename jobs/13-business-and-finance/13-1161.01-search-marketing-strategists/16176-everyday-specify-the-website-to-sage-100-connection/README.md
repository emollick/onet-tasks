# Specify the website to Sage 100 connection

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 16176

> **O\*NET task:** Identify methods for interfacing Web application technologies with enterprise resource planning or other system software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose how a dairy supply store's website should connect to its Sage 100 accounting system and Google Shopping, and write the interface specification and field-map workbook. |
|:---|:---|
| Employer (invented) | Rock Creek Milker Supply, Inc., Twin Falls, ID |
| To hand over | Interface specification (Word) and field map workbook (Excel) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **45 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, 27 minutes; three more on the confirmed mistakes: 40 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Web and Sage connection** (group chat), Tuesday, April 14, 2026
>
> **Theresa Richardson, 8:06 AM**  
> Good morning, Samir. Following Thursday's meeting, I would like you to settle how our website is to be connected to Sage 100, so that prices, stock and our Google Shopping listings are correct without Floyd retyping them. Google is refusing 32 of our listings at present.
>
> Please prepare two documents by noon on Friday, April 17:
>
> 1. An interface specification, in Word. It should compare the methods we have been quoted, recommend one with its cost, and then set out how the connection is to work, from Sage to the website and from the website to Google. Sanjay Hunter and Chidi Clark must be able to build from it without another meeting. I will sign it.
> 2. An Excel workbook to go with it. This should contain the field map, and one line for every product on the website showing the Sage item it belongs to and the price and quantity the connection would load, using Monday's extracts.
>
> **Dennis Soto, 8:21 AM**  
> Samir, I have posted the Sage item extract and the system sheet. Both the Sage and website extracts were taken after closing on Monday, with no web orders waiting to be keyed.
>
> **Glenda McDonald, 8:34 AM**  
> The three quotes are posted as one PDF, together with my notes from Thursday. The cost limits in the notes stand.
>
> **Floyd Reynolds, 8:41 AM**  
> I have posted the product export, the website and Merchant Center setup sheet, and Google's list of item issues. If a listing has no match in Sage, or two listings are for the same item, please mark it in the workbook and I will attend to it on the website.
>
> **Theresa Richardson, 8:50 AM**  
> Thank you, all. Samir, web orders will still be keyed by hand this year, so please leave order entry out of the specification except to confirm that the method allows for it later.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-09\_web\_sage\_meeting\_notes.docx](inputs/2026-04-09_web_sage_meeting_notes.docx) · Word document, 38 KB
- [interface\_method\_quotes.pdf](inputs/interface_method_quotes.pdf) · PDF, 8 KB
- [merchant\_center\_item\_issues\_2026-04-13.csv](inputs/merchant_center_item_issues_2026-04-13.csv) · CSV table, 20 KB
- [sage100\_item\_extract\_2026-04-13.xlsx](inputs/sage100_item_extract_2026-04-13.xlsx) · Excel workbook, 38 KB
- [sage100\_system\_sheet.docx](inputs/sage100_system_sheet.docx) · Word document, 39 KB
- [website\_and\_merchant\_center\_setup.docx](inputs/website_and_merchant_center_setup.docx) · Word document, 39 KB
- [woocommerce\_product\_export\_2026-04-13.csv](inputs/woocommerce_product_export_2026-04-13.csv) · CSV table, 52 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Web\_Sage\_Field\_Map\_and\_Listings.xlsx](output/Web_Sage_Field_Map_and_Listings.xlsx) · Excel workbook, 157 KB
- [Web\_Sage\_Interface\_Specification.docx](output/Web_Sage_Interface_Specification.docx) · Word document, 150 KB

Web\_Sage\_Interface\_Specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Web_Sage_Interface_Specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Web_Sage_Interface_Specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The interface specification is ready for your signature, and the workbook goes with it.
>
> **Recommendation:** Chidi Clark's custom script. It costs \$7,200 in the first twelve months and \$2,280 a year after that. Glenda's limits are \$9,000 and \$3,600. It is the only method that meets every requirement from Thursday.
>
> | Method | First 12 months | Each later year | Why not |
> |---|---|---|---|
> | Northgate Standard | \$6,803 | \$3,348 | Cannot handle our 14 case listings |
> | Northgate Professional | \$9,323 | \$5,868 | Over both limits |
> | Sanjay's Visual Integrator export | \$3,649 | \$1,039 | Needs a free Sage seat for every run, and all 14 are in use during the day |
>
> **Timing:** the connection can be live by Monday, May 18, if the orders to Chidi and Sanjay go out by Monday, April 20.
>
> **What Monday's extracts show**
> - **Wrong prices:** 37 of our 166 listings show a price that differs from Sage.
> - **Nothing to sell:** 23 listings are offered although the item is inactive or Twin Falls has too little free to fill an order.
> - **Google's 32 refusals:** 21 are mismatches that the connection corrects. The other 11 are cleaners we cannot ship and items sold by quotation. They come out of the Google file but stay on the website.
>
> **For Floyd**
> - Three listings have no match in Sage: the gift certificate, the maintenance school and the starter bundle. They stay as they are.
> - Two pairs are duplicates: 1042 with 2330, and 1053 with 1172. I will check their ad history before you retire either one.
> - The colostrum bags still sell at \$49.95, though that promotion ended March 31. Two current promotions are missing from the website.
> - These and the other corrections that need not wait are in the work plan and the "To do" sheet.
>
> **To be confirmed (none of this holds up your signature)**
> 1. **Chidi, by April 20:** that his 44 hours cover three items his estimate does not name. The main one is holding back stock for web orders not yet keyed. If they are not covered, I would allow up to \$760 more, or \$7,960 for the first year, and bring it to you first.
> 2. **Dennis, by April 24:** that our email provider can send the failure alerts over HTTPS, because the firewall blocks ordinary mail.
>
> Order entry is left out, except to confirm that it can be added later.
>
> Samir
>
> Files are in output/:
> - Web_Sage_Interface_Specification.docx
> - Web_Sage_Field_Map_and_Listings.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 1 |
| Without it | 45 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The recommendation, costs and all 163 linked prices and quantities hold up. Two rules would leave the developer stuck or block price updates, and one early date conflicts with the consultant's own offer. All are short fixes.
  - Add a rule, in both documents, that only one of two listings for the same product gets the barcode, including when the retired one is merely unpublished. (12 minutes)
  - Finish the rule for a changed case size: where the original size is stored, who puts the listing back on sale and how; add it to the workbook. (15 minutes)
  - Ask Sanjay whether he can finish his setup by April 24, since his estimate offers the week of April 27, then correct the plan or list it as unconfirmed. (10 minutes)
- **45 minutes** (counts). The recommendation and costs hold up, and all 163 linked prices and quantities match Sage. But two rules would leave the developer guessing or cause refused updates, and one start date conflicts with the consultant's own estimate.
  - Write down where each case listing's original pack size is kept and how sales restart after a change, in both the specification and the field map. (20 minutes)
  - Add a rule that only one of two listings sharing a Sage item gets the barcode, so the website does not refuse the other's updates. (10 minutes)
  - Ask Sanjay whether he can finish by April 24, since his estimate offers the week of April 27, then correct the plan or list the date as unconfirmed. (15 minutes)
- **55 minutes**. The recommendation, costs, prices and stock figures are sound. But the builders must work from it without another meeting, and two rules would fail or cannot be built as written, while one early date contradicts the supplier's own estimate.
  - Add a rule for two listings of the same item, including retired ones, so only the kept listing gets the barcode, in both the specification and the field map. (15 minutes)
  - Say where a case listing's original pack size is stored, how a change is detected and how sales resume, then add this to the field map and tests. (25 minutes)
  - Ask Sanjay whether he can finish by April 24, since he offered the week of April 27; then correct the work plan or list the date as unconfirmed. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Where two listings share one Sage item, the field map sends both the same barcode, which the specification itself says the website refuses. One listing, possibly the one being kept, would then miss its price updates. Duplicates need an exception. *(does not work)*
2. The plan has Sanjay finish the Sage login and new field by April 24, but his estimate offers a start only in the week of April 27. Chidi's work depends on it, and the date is not listed as needing confirmation. *(fact or figure)*
3. A case listing is meant to stop selling when its pack size changes in Sage, but nothing says where the original size is kept or how sales resume. The field map omits the rule, so the developer cannot build it as written. *(missing)*

The verdict: The recommendation, costs, listing matches, prices and stock figures are all correct, and the specification is thorough and clear. Three points need fixing before building: barcodes on duplicate listings, the rule for changed case sizes, and a start date the Sage consultant has not offered.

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
| What it does best | It gives a signable recommendation with exact rules, timings and tests, backed by a workbook whose loaded prices and stock quantities recompute correctly. | It turns scattered meeting rules into a costed choice and precise, testable build rules, backed by a traceable line for all 166 listings. | It picks the one method that fits every requirement and both cost limits, then gives exact, testable rules traced listing by listing in live formulas. |
| What holds it back | Sanjay's setup is dated before he said he could start, and the duplicate-barcode and changed-case-pack rules are not fully buildable as written. | Sanjay's April 24 deadline falls before his earliest offered start, and the duplicate-barcode and changed-case-pack rules are not fully buildable as written. | The plan needs Sanjay finished by April 24 though he offered to start the week of April 27, and the duplicate-barcode and case-size rules are incomplete. |
| Why this grade | The costs match the quotes, every price and quantity I recomputed matched, and hidden traps such as unkeyed orders and locked files are handled. The remaining gaps are rare cases or one date, fixable by a short message. | The recommendation, costs, prices and stock figures hold up, and it catches traps many would miss, such as unkeyed web orders and page caching. The flaws are real but need a phone call and small edits, not rework. | The recommendation, costs, matching and prices hold up, and it catches traps most would miss, such as unkeyed web orders and Sage lock times. The confirmed gaps are real but can be fixed with a call or short note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, costs, rules, and every listing's price and quantity hold up against the source files. The remaining slips are small: a consultant's date with slack behind it, two retired duplicates, and one miscounted note. Normal building and testing would settle them.
- **Nothing** (the middle answer). The recommendation, costs, prices and quantities hold up, and the builders have clear rules and tests. The consultant's four hours still fit the schedule a week later, and the duplicate-listing gap would surface in testing and clear easily.
- **27 minutes**. The recommendation, costs, pricing and stock rules and listing figures are sound. But the developer builds directly from this, and one duplicate rule would misfire while one setup date contradicts the consultant's own quotation.
  - State that the program ignores unpublished listings when looking for duplicates, or have Floyd clear their Sage link, in both the specification and the workbook. (12 minutes)
  - Ask Sanjay whether he can finish by April 24; if not, move his tasks and those depending on them, and mention the dependency beside the go-live date. (15 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Ask Sanjay whether he can do his four hours by April 24; otherwise move his step and any dependent dates, and state this condition wherever the go-live date appears. (25 minutes)
  - State in the specification that unpublished listings don't count as duplicates, and add clearing the Sage link to the retirement steps in the work plan and to-do sheet. (15 minutes)
- **45 minutes** (counts)
  - Move Sanjay's setup to the week of April 27, shift the tasks that depend on it, and state in the specification and message that go-live also depends on his confirmed dates. (25 minutes)
  - State that the duplicate check ignores unpublished listings, or that Floyd clears the retired listings' Sage link, then match the specification, field map and to-do sheet and add a test. (20 minutes)
- **45 minutes**
  - Ask the Sage consultant for a firm date, reschedule his setup and the steps relying on it, and state this go-live condition in the specification, work plan and message. (30 minutes)
  - Make the duplicate check ignore unpublished listings, or have Floyd clear their Sage link on retirement, and say so in the specification, work plan and workbook. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work plan has the Sage consultant finish his setup by April 24, but his estimate says he could start the week of April 27. The conflict is not flagged, and the go-live date is presented as depending only on orders placed by April 20. *(reasoning or advice)*
2. The two retired duplicate listings are only unpublished and keep their Sage link. As written, the script would still count them as duplicates, withhold Google product codes from the two kept listings, and report them every morning. It should ignore unpublished listings or clear the link. *(does not work)*

Slips that would do no harm:

1. A note in the workbook says 2 of the 19 active listings with nothing to sell are case listings. There are 3: the case of PD-130 was left out. The totals and the individual rows are correct. *(fact or figure)*

The verdict: The recommendation, costs, listing matches, prices and stock figures all check out, and the specification is detailed enough to build from. Two things need fixing before signature: the Sage consultant's start date and how retired duplicate listings are handled.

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
| What it does best | It gives a clear, costed recommendation and build rules so exact, with worked examples and acceptance tests, that both contractors could start from them. | Turns scattered quotes, notes and extracts into a costed decision and precise, testable build rules, backed by a traceable line for every listing. | It turns the meeting's rules into a buildable design, with correct costs, traceable figures for all 166 listings and concrete acceptance tests. |
| What holds it back | The plan has the Sage consultant finishing by April 24, though his estimate offers a start only the week of April 27, and nobody is warned. | The schedule has the Sage consultant finishing before he said he could start, and retired duplicate listings would still trip the script's duplicate rule. | The plan has the Sage consultant finishing before he said he could start, and retired duplicate listings would still trip the script's duplicate rule. |
| Why this grade | The recommendation and costs are sound, every listing is matched, and traps such as unkeyed orders and page caching are handled. The date clash and duplicate-listing gap are real, but a phone call and one line fix them. | The recommendation, costs and loaded figures are sound, and it catches traps most would miss, such as unkeyed web orders and locked Sage files. The date conflict and duplicate-listing flaw are real but quickly fixed. | The right method is chosen and costed correctly, and prices and stock are worked out for every product. It catches traps such as unkeyed web orders. The date clash and duplicate rule need quick fixes, not a redo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Costs of all four quoted options rebuilt from the PDF: \$6,803/\$3,348, \$9,323/\$5,868, \$3,649/\$1,039 and \$7,200/\$2,280 all agree.
- All 166 listings matched to Sage independently by exact SKU, normalised SKU and manufacturer part number: 163 matched, 3 web-only, 2 duplicate pairs, no differences. Names, brands and case sizes agree; weights agree except on the 4 items with no weight in Sage.
- Regular price, sale price and quantity recalculated for every linked listing: no differences, including the half-cent case prices 107.83 and 295.93.
- Summary counts recalculated: 37 price differences, 23 offered with nothing to sell, 9 new drafts, 31 approved items with a case pack, 146 in the feed, 118 good GTINs, 20 with part number only and 7 own-label. All agree.
- UPC check digits tested on every Sage item: the same five bad codes found.
- The 32 Google refusals compared with the CSV: 14 price, 7 availability, 8 shipping and 3 missing price, with values and causes as stated.
- Sage item and stock sheets in the workbook compared with the extract: identical. No error values in any sheet.
- Run times checked against the backup lock, Sunday maintenance, the 30-minute stock rule and the 6:00 AM price rule: they fit.
- Acceptance test figures worked out: 40 and 10 after one case order, 140.22, 389.00 on May 1, and the May 15/16 promotion end. All are right.
- Work plan dates checked against the suppliers' stated availability: Sanjay's date conflicts with his estimate.
- Page images of the specification and the workbook pages viewed, and the diagram: readable, with no overlaps.

Inspector 2:

- Rebuilt all 166 listings from the Sage and website extracts in code: Sage match, case price with half-cent rounding, promotion on April 13, Twin Falls quantity. Every regular price, sale price and quantity in the workbook agreed.
- Checked every match against Sage description, brand, part number and weight: 163 matched, 3 web-only, and the two duplicate pairs are right.
- Recounted the headline figures: 37 price differences (35 regular, 3 sale, 1 in both), 23 offered with nothing to sell, 5 inactive, 14 case, 8 drop-ship, 3 quotation, 8 pickup-only. All agreed.
- Recomputed UPC check digits: 5 wrong codes, 118 good GTINs in the feed, 20 with part number only, 7 own label, 146 in the feed. All agreed.
- Rebuilt the costs from the three quotes: \$6,803/\$3,348, \$9,323/\$5,868, \$3,649/\$1,039 and \$7,200/\$2,280, plus the \$7,960 contingency. All agreed with the quotes and the limits.
- Compared the 32 refusals with the Merchant Center CSV, the website and Sage: the 14/7/8/3 split and the 'which is right' column are correct.
- Found the approved items with no page: the same nine as 'New drafts'. 31 approved active items have a case pack, as stated.
- Compared the copied Sage sheets with the originals: identical. Changed the as-of date to May 1 and recalculated: promotions switched correctly and no formula errors appeared.
- Checked the run times against the backup lock, Sunday maintenance, the 30-minute stock rule, the 6:00 AM price rule, the page cache and the firewall: no conflict.
- Checked the acceptance-test values (107.83, 295.93, 140.22, 40/10, promotion dates) and the weekdays in the work plan: correct.
- Looked at the page images of both files: nothing unreadable or cut off that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Method: the custom ODBC-to-REST script (Clark) is the only quote that meets every stated requirement. Visual Integrator needs a user seat per run and all 14 are in use in working hours, so it cannot hold the 30-minute stock limit (its CSV import also leaves pages cached for 10 hours). Northgate Standard allows one listing per Sage item and no case formula, so the 14 case listings fail. Northgate Professional meets the functions but breaks both cost limits.
   - The work **agrees**
2. Costs, first 12 months / each later year / 3 years: Script \$7,200 (4,180 + 2,280 support + 740 Sawtooth) / \$2,280 / \$11,760. Visual Integrator \$3,649 / \$1,039 / \$5,727. Northgate Standard \$6,803 (2,900 + 3,348 + 555) / \$3,348 / \$13,499. Northgate Professional \$9,323 (2,900 + 5,868 + 555) / \$5,868 / \$21,059. Limits are \$9,000 and \$3,600.
   - The work **agrees**
3. Match of 166 listings: 117 exact item code (5 of them inactive in Sage: 004519, NP-PN2, PD-WIN, CR-WHSK, 009205), 18 differing only in dashes, spaces, letter case or leading zeros, 14 by manufacturer part number, 14 case listings (-CS), 3 web-only with no Sage item (GIFT-CERT, SCHOOL-2026, BW-STARTER). Two Sage items have two single-unit listings each: 004540 (SKUs 004540 and 4540) and TL-NIP-14 (SKUs TL-NIP-14 and TRM742).
   - The work **agrees**
4. Nine web-approved Sage items have no listing and would arrive as drafts: 007341, 009211, CR-PAIL-8B, CR-TAG-WHT, HW-N8-XL, NL-2205, PT-VIAL, RC-CUP-SD, TL-DSC-7.
   - The work **agrees**
5. Price on first load: case = StandardUnitPrice x SalesUMConvFctr x 0.95. Among active, priced, matched listings, 35 regular prices change and 3 sale prices change (PD-110 to 32.90 and HW-N6-L to 12.50 added, CR-COL-TB 49.95 removed as expired), 37 listings in all. Examples: 004510-CS 121.98, PD-110-CS 140.22, HW-OB-100-CS 107.83. Three zero-price items (NE-PLC-8, NE-TNK-600, NE-ACR-D) load no price.
   - The work **agrees**
6. Stock on first load: warehouse 000 on hand less sales orders less back orders less 2, whole cases only, never below zero. Of 147 active stocked listings 20 load as out of stock, 19 of which the website shows as in stock (008110-CS already shows out). Examples: 004510-CS 15 cases, PD-110 44, HW-N6-L-CS 6, 007302-CS 0. Inactive items load 0; the 8 drop-ship and 3 quotation listings carry no quantity.
   - The work **agrees**
7. Timing and flow: stock at least every 30 minutes 7 AM to 6 PM Monday to Saturday; price run after the 11:00 PM to 12:30 AM backup (and the Sunday lock to 2:00 AM), then feed build, then Google fetch, all before 6:00 AM. Paid web orders still in Processing are not in Sage, so they must be subtracted before stock is overwritten. Feed Google from WooCommerce so that it agrees with the page, keep the WooCommerce product ID as the Google id, and send sale dates.
   - The work **agrees**
8. Google feed: 147 matched listings qualify (163 less 5 inactive, 8 hazmat, 3 quotation), or 145 after the 2 duplicates are settled. Of the 156 web-approved Sage items, 118 UPCs are valid as typed, 7 become valid with a leading zero, 5 fail the check digit (008104, CR-COL-TB, NL-2107, PD-140, TL-WRP-4) and 26 are blank. Bad codes should be withheld. Case listings need multipack or similar treatment, since the UPC is for a single unit.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16176-specify-the-website-to-sage-100-connection/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16176-specify-the-sap-to-search-data-interfaces/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
