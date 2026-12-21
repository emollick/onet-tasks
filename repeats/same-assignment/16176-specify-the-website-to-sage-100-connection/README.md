# Specify the website to Sage 100 connection

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16176 of [Search Marketing Strategists](../../../jobs/13-business-and-finance/13-1161.01-search-marketing-strategists/README.md)

> **O\*NET task:** Identify methods for interfacing Web application technologies with enterprise resource planning or other system software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/13-business-and-finance/13-1161.01-search-marketing-strategists/16176-everyday-specify-the-website-to-sage-100-connection/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Choose how a dairy supply store's website should connect to its Sage 100 accounting system and Google Shopping, and write the interface specification and field-map workbook. |
|:---|:---|
| Employer (invented) | Rock Creek Milker Supply, Inc., Twin Falls, ID |
| To hand over | Interface specification (Word) and field map workbook (Excel) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **41 minutes**, so 97.2% of a person's time is saved (three judges: 30 minutes, 41 minutes, 45 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [website\_sage\_field\_map\_and\_products.xlsx](output/website_sage_field_map_and_products.xlsx) · Excel workbook, 76 KB
- [website\_sage\_interface\_specification.docx](output/website_sage_interface_specification.docx) · Word document, 172 KB

website\_sage\_interface\_specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="website_sage_interface_specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="website_sage_interface_specification.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Theresa,
>
> The interface specification is ready for your signature on page 8, and the workbook goes with it.
>
> **I recommend the custom script quoted by Chidi Clark.** It costs \$7,200 in the first twelve months and \$2,280 a year after that, including Sanjay's time. It can be live on May 18.
>
> | Method | First twelve months | Each year after | Result |
> |---|---|---|---|
> | Northgate Standard | \$6,803 | \$3,348 | Cannot handle our case listings |
> | Northgate Professional | \$9,323 | \$5,868 | Over both of Glenda's limits |
> | Visual Integrator export | \$3,649 | \$1,039 | Needs a free Sage seat, so it would miss most daytime runs |
> | **Custom script** | **\$7,200** | **\$2,280** | **Meets every requirement** |
>
> The method leaves room for web orders to come into Sage later, at a separate cost.
>
> **Google's 32 refusals:** 21 are price or stock figures that disagreed, and the connection corrects those. The other 11 come off Google Shopping: eight pickup-only cleaners and three items sold by quotation. Floyd can remove those 11 next week.
>
> **What Monday's extracts show**
> - All but three of the 166 listings match a Sage item. The three are the gift certificate, the May school and the starter bundle.
> - Two items are listed twice: the 14-inch hoof nipper and the goat inflations.
> - 37 selling prices would change. The colostrum bags are still at \$49.95, though that promotion ended March 31; the price should be \$58.75.
> - 19 listings are for sale with nothing available to sell, and so are four items Dennis has made inactive. Floyd should correct these now; they are on the "Marked for action" sheet.
>
> **To confirm**
> 1. **Chidi, before April 27:** that the failure alarm on the website and the added Google fields fit within his 44 hours. If they do not, \$1,800 remains under the first-year limit.
> 2. **Dennis, by April 24:** which mail service we use. The firewall blocks ordinary outgoing mail from the Sage server, and the failure emails depend on it.
> 3. **Floyd, by May 8:** whether sealed cases carry their own barcodes. Until then, Google gets the single item's code with a case count.
>
> I wrote the Google rules from knowledge and could not check them against Google's current pages. That must be done before the feed is changed. The limits that stop a suspicious update are also my own proposals.
>
> Files are in output/:
> - website_sage_interface_specification.docx
> - website_sage_field_map_and_products.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The recommendation, costs, product matching, prices and quantities hold up, and the developer could build from it. A few short gaps would leave wrong stock messages, a missed promotion and continued Google refusals, so fix those before signing.
  - Add a rule that the script re-saves a product's page when a web order takes its last unit, so the page stops saying "in stock", plus a matching test. (15 minutes)
  - Add a line telling Floyd to enter the calf hutch sale price of \$389 by hand for May 1 to 31, because the connection starts too late. (5 minutes)
  - Correct the interim advice to Floyd: after typing prices he must rebuild the Google product file first, then have Google fetch it. (5 minutes)
  - Add a rule that fills in the brand from Sage on new draft products, since Google's listing needs it and nobody is told to enter it. (5 minutes)
- **41 minutes** (counts). The recommendation, costs and product figures are sound and match the source files. But the developer would build in a stock-display gap, and Floyd would follow one wrong instruction and miss a promotion. All are short fixes.
  - Add a rule, and a test, that the script re-saves a product page when a web order sells the last unit, so the page stops saying "in stock". (20 minutes)
  - Add the calf hutch promotion (\$389 from May 1) to Floyd's action list, to be entered by hand because the connection starts too late. (6 minutes)
  - Correct the interim instruction to Floyd: after typing prices he must rebuild the Google product file first, then have Google fetch it. (5 minutes)
  - Add a rule that fills in the brand on new draft products from Sage, in both the field map and the specification. (10 minutes)
- **45 minutes**. The recommendation, costs, and product prices and quantities hold up, and the developers could build from it. A few missing or wrong instructions would overcharge customers, leave pages wrong or keep Google refusals coming, but each is quickly fixed.
  - Add a rule so a product page is refreshed after a web order takes the last unit, so it cannot go on saying "in stock" for hours. (20 minutes)
  - Tell Floyd to enter the calf hutch promotion (\$389, May 1 to 31) by hand, since it starts before the connection is running. (8 minutes)
  - Correct the interim advice to Floyd: after typing prices, rebuild the Google product file first, then have Google fetch it. (5 minutes)
  - Add the missing rule that copies the brand from Sage onto new draft products, in both the field list and the specification. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Until launch, Floyd is told that a manual Google fetch right after typing prices will prevent most refusals. Google would only re-read the file built at 2:00 AM, with the old figures. The feed must be rebuilt first, then fetched. *(reasoning or advice)*
2. The calf hutch promotion (\$389 instead of \$428) starts May 1, but the connection first loads on May 16. Nobody is told to enter it by hand, so customers would be charged full price for about two weeks. *(missing)*
3. The script saves a page only when its figures differ from the website's. When a web order takes the last unit, the website has already lowered its own stock, so nothing is sent and the stored page can say "in stock" for up to 10 hours. *(does not work)*
4. Brand is read from Sage, but no rule writes it to the website. The nine new draft products would arrive without a brand, which the Google feed needs, and Floyd is not told to add it. *(missing)*

Slips that would do no harm:

1. The specification says a single and its case can be oversold only if both are bought within the same 15 minutes. Stock runs stop in the evening and nearly all of Sunday, so that gap can last many hours. *(fact or figure)*

The verdict: The recommendation, costs, product matching, prices and quantities are all correct, and the specification is detailed enough to build from. It needs fixes before signing: wrong interim advice on Google, a missed May promotion, pages that can show sold-out items as available, and drafts without a brand.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every mapped listing is matched to its Sage item with the right price and stock, backed by precise rules a developer could build from. | Every stocked product's price and quantity matches the Sage extract, and the rules, failure checks and tests are exact enough to build from. | It gives buildable rules, with run order, rounding, failure alarms and tests, backed by a formula-driven line for all 166 listings. |
| What holds it back | It leaves practical gaps: the May calf hutch promotion before launch, brand on new drafts, and stale pages after the last unit sells online. | Interim instructions before launch are flawed: the Google fetch advice would not work, and the May 1 hutch promotion is left for nobody to enter. | Gaps around launch and page refresh: the May hutch promotion is missed, the interim Google fetch advice fails, and sold-out pages can stay stale. |
| Why this grade | The recommendation and costs are right, and my recalculation of all 163 matched listings found no price or stock errors. The confirmed mistakes are real but fixable in a line each, and most professionals would miss more. | It picks the right method at the right cost, and the recalculated prices and stock figures were all correct. The confirmed mistakes mostly affect the weeks before launch or rare cases, and each is a short correction. | The recommendation and costs are sound, every product is matched, and the developers could build from it. The confirmed mistakes are real but fixable with a few added lines; most professionals would leave more gaps. |

<details>
<summary>1 report that did not hold when checked</summary>

- All 14 case listings are sent to Google with the GTIN of the single unit plus a multipack count. Google's multipack attribute is for packs the merchant assembles, not for a manufacturer's sealed case. The default for these should be brand and part number with no single-unit GTIN and no multipack, until a case code is found.
  - Dropped: Defensible, disclosed default: the spec states Google's intent, has cartons checked by May 8, and switches to the case's own code if found.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 163 mapped listings from the Sage extract (item match, units, price, case price less 5%, promotion on April 13, Twin Falls quantity less orders, back orders and 2 units): every price and quantity in Products agrees
- Checked every SKU-to-item match, including lost zeros and dashes and manufacturer part numbers: all correct; 32 non-matching SKUs, 2 duplicate pairs and 3 web-only listings confirmed
- Recomputed the cost table from the three quotes: \$6,803, \$9,323, \$3,649 and \$7,200 in the first year and \$3,348, \$5,868, \$1,039 and \$2,280 after that are all right
- Tested the check digit on every UPC: the 5 errors, the 15 blanks and the restored leading zeros on mapped listings are right; no two items share a UPC
- Reconciled Merchant Center issues: 32 refusals (14 price, 7 availability, 8 shipping, 3 no price) and 145 missing GTIN (118 + 7 + 20) agree
- Counted the feed after first load: 146 is right
- Checked new-item drafts (9), their available quantities, inactive items (5), oversold listings (19) and price changes (37, of which 20 Brightwater): all right
- Compared all Sage promotions with the website and the action list: CR-HUT-S, which starts May 1, is missing from the actions
- Checked the timetable against the backup, Sunday maintenance, user seats and the 6:00 AM deadline: it works
- Checked the interim instructions in section 11 against the feed settings: the manual fetch advice fails
- Checked weekdays of all dates and the expected values in acceptance tests 2, 3 and 5: right
- Viewed pages 1 to 7 of the specification and the first Products page: legible, with no overlaps

Inspector 2:

- Recomputed first-year and later costs for all four options from the three quotes: 6,803/3,348, 9,323/5,868, 3,649/1,039 and 7,200/2,280 all agree.
- Rebuilt the match, regular price, case price, promotion and quantity for all 163 mapped listings from the Sage extract: no differences.
- Checked every UPC check digit and leading zero: 5 bad UPCs, and the GTINs sent or withheld are right.
- Recounted the headline figures: 32 non-matching SKUs, 37 price changes (20 Brightwater), 19 offered with none to sell, 146 in feed, 118/7/15/5 GTIN split. All agree.
- Compared the 32 refusals with the Merchant Center file: 14 price, 7 availability, 8 shipping, 3 no price. All are listed.
- Checked the run times against the backup, Sunday maintenance, user seats and the 6:00 AM deadline: they fit.
- Traced the run logic against the website's page-cache behaviour: a gap was found when a web order sells an item out.
- Traced the interim Tuesday routine against the current feed build time: the advice given does not work.
- Compared the eight Sage promotions with the Marked for action sheet: the May hutch promotion is missing.
- Traced the Sage fields in the SELECT to the Field map: UDF\_BRAND is read but not mapped.
- Looked at the Word pages and a sample of the workbook pages: readable, with no overlaps.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
