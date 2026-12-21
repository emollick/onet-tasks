# Specify the SAP-to-search data interfaces

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16176 of [Search Marketing Strategists](../../../jobs/13-business-and-finance/13-1161.01-search-marketing-strategists/README.md)

> **O\*NET task:** Identify methods for interfacing Web application technologies with enterprise resource planning or other system software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/13-business-and-finance/13-1161.01-search-marketing-strategists/16176-everyday-specify-the-website-to-sage-100-connection/README.md).

| What was asked | Choose and specify how item, price, stock and closed-quote data should move from SAP to the website and Google, with a field map and tested sample output. |
|:---|:---|
| Employer (invented) | Tule Springs Restaurant Supply, Las Vegas, NV |
| To hand over | Word interface specification and Excel field map with sample output |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 30) |
| Left for a person after the AI | **50 minutes**, so 97.2% of a person's time is saved (three judges: 45 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **SAP interface for Search: notes from Thursday 12 November 2026**
>
> Present: Carolyn Reid, Stephen Padilla, Priya Banks, Angela Medina, Tammy Dubois (Pricing), you
>
> 1. Angela uploads the Merchant Center file by hand each Monday. Prices are wrong by Wednesday. This stops.
> 2. Four data flows are in scope: item data, price and promo, stock by store and online, and closed equipment quotes back to Google Ads.
> 3. Stephen will not take new ABAP. The next release is April, and all four flows must be live by 26 February 2027.
> 4. Price on the site still runs through PI, so price goes first.
> 5. Stephen builds from what we give him. He wants one method per flow, not a list of options.
>
> **Action item: you, due noon Wednesday 18 November**
>
> Write the interface specification for the four flows. I take it to the Architecture Review Board on Friday the 20th. Hand over two files:
>
> - **Specification, Word, eight pages at most.** Cover what section 8 of IT-STD-117 asks for, for each flow. Show the load arithmetic. Give the build order with dates.
> - **Field map, Excel.** One row for every attribute in Angela's requirements, for all four destinations: source system, source field, interface, conversion rule, and what happens when the source is blank. On a second tab, run Stephen's 167 sample items through your map as of 10 November and show the primary product data that results. List the items left out on a third tab, with the reason. Stephen will test his build against these tabs, so the values must be exact.
>
> Use the names and numbers in the attached files. If you assume something, say so where you assume it.
>
> Attached:
> - ERP interface register (Stephen)
> - IT-STD-117, System Integration Standard
> - Search channel data requirements, v3 (Angela)
> - SAP sample extract and SAP plant list, 10 November
> - Adobe Commerce catalog export, 10 November, and Priya's email on the web side
>
> Carolyn Reid  
> Director, Digital Marketing  
> Tule Springs Restaurant Supply

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Banks\_Adobe\_Commerce\_side\_2026-11-11.eml](inputs/Banks_Adobe_Commerce_side_2026-11-11.eml) · email, 3 KB
- [ERP\_interface\_register\_2026-11.xlsx](inputs/ERP_interface_register_2026-11.xlsx) · Excel workbook, 11 KB
- [IT-STD-117\_System\_Integration\_Standard\_v4.2.pdf](inputs/IT-STD-117_System_Integration_Standard_v4.2.pdf) · PDF, 5 KB
- [SAP\_plant\_list\_2026-11-10.csv](inputs/SAP_plant_list_2026-11-10.csv) · CSV table, 14 KB
- [SAP\_sample\_extract\_2026-11-10.xlsx](inputs/SAP_sample_extract_2026-11-10.xlsx) · Excel workbook, 49 KB
- [Search\_channel\_data\_requirements\_v3.xlsx](inputs/Search_channel_data_requirements_v3.xlsx) · Excel workbook, 11 KB
- [adobe\_commerce\_catalog\_export\_2026-11-10.csv](inputs/adobe_commerce_catalog_export_2026-11-10.csv) · CSV table, 65 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Search\_SAP\_Field\_Map.xlsx](output/Search_SAP_Field_Map.xlsx) · Excel workbook, 64 KB
- [Search\_SAP\_Interface\_Specification.docx](output/Search_SAP_Interface_Specification.docx) · Word document, 308 KB

Search\_SAP\_Interface\_Specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Search_SAP_Interface_Specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Search_SAP_Interface_Specification.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Carolyn,
>
> I've written the specification (Word, eight pages) and the field map (Excel). All four flows use production interfaces already in Stephen's register, run through Boomi, and need no new ABAP.
>
> | Flow | Method | Live |
> |---|---|---|
> | Price and promo | INT-033 | Page Tue 12 Jan, Google Tue 19 Jan |
> | Item data | INT-014 | Tue 19 Jan |
> | Stock | INT-042, reset daily from INT-043 | Tue 9 Feb |
> | Closed quotes | INT-052 | Tue 16 Feb |
>
> Angela's last hand upload is Monday 18 January. The tightest daily limit is Google's product write quota, at 67 percent on a peak day.
>
> **Decisions for the Board, besides the four methods**
> 1. **An exception to section 6.3 for the quote file.** It holds one day of orders, so its row count will often fall more than 10 percent and good files would be held.
> 2. **Late stock overnight.** SAP holds stock events from 23:30 to 02:30, so postings in that window miss Angela's targets. The worst case reaches the page at 02:57.
>
> **Sample run**
> - **Result:** Of Stephen's 167 items, 152 go to Google and 15 are left out, each with a reason. I recalculated the prices, stock, GTINs and weights a second way and they matched.
> - **Price differences:** On 10 November, 8 sample pages did not match SAP. Six regular prices were too low, and two promos running since 1 November were missing. The sample tab shows the SAP prices. Tammy and Priya may want to fix these eight now; the Working tab lists them.
>
> **To settle by 4 December**
> - **Priya:** Can the Adobe catalog export run every night? The item flow depends on it.
> - **Priya:** What feeds stock to Adobe today? The register shows nothing, and it must stop when ours starts.
>
> The Boomi database must also be proven at 1.7 million stock balances by 18 December. The other open points are on page 8.
>
> **Worth knowing**
> - **Closed quotes:** At October's rate, 40 percent of invoiced web quotes will not reach Google Ads. Most have no Google click ID.
> - **Owners:** I proposed Stephen as owner of all four interfaces. Please check that with him before Friday.
> - **Phase-out items:** I read "nothing left" as nothing left after the reserve. That removes three sample items.
>
> I added two tabs after the three you asked for: Working and Lookups, so Stephen can trace any mismatch.
>
> Files are in /work/output:
> - Search_SAP_Interface_Specification.docx
> - Search_SAP_Field_Map.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The design is sound, and I rebuilt all 152 sample rows without finding a difference. But the plan leaves Google's stock status without a source for three weeks, and one daily check falls short of the company standard.
  - Say where Google's required in-stock status comes from between 19 January and 9 February, for example a daily warehouse stock load, and correct the build dates to match. (25 minutes)
  - Change the daily stock check so it compares SAP with what the website and Google actually hold, as the company standard requires, not only with the middleware's own records. (15 minutes)
  - Add a load of promotions already running to the 12 January go-live step, and correct the sentence saying the regular price load fixes all eight differences. (5 minutes)
- **50 minutes** (counts). The methods, load sums and sample results are sound and follow the request. But the launch plan leaves Google without a stock source for three weeks, and one check breaks the standard the Board applies. Both are short fixes.
  - Say where the in-stock status comes from between 19 January and 9 February, for example by loading daily stock earlier, and correct the dated plan to match. (30 minutes)
  - Change the daily stock check so it compares SAP's figures with what the website and Google actually hold, as the company standard requires. (15 minutes)
  - Add a load of currently running promotions to the 12 January step, so the claim that all eight price differences get corrected is true. (5 minutes)
- **50 minutes**. The methods, load sums and field map are sound, and all 152 sample products matched my own recalculation. But the launch plan leaves Google's required stock status without a source for three weeks, and one check breaks company rules.
  - Give the new Google product feed a stock source from 19 January, for example by starting the daily stock file earlier, and update the build dates and flow descriptions. (30 minutes)
  - Change the daily stock check so it compares SAP with what the website and Google actually hold, as the company standard requires. (15 minutes)
  - Add a load of all running promotions to the 12 January go-live step, so the claim that all eight price errors get corrected is true. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new Google product feed replaces the old one on 19 January, but stock data is not loaded until 7 February or live until 9 February. For about three weeks the required in-stock status has no source, and the plan does not say so. *(reasoning or advice)*
2. The daily stock check compares SAP's file only with the middleware's own records, not with the website or Google. The company standard requires source against target, so a stock update lost on the website would go unnoticed. *(reasoning or advice)*

Slips that would do no harm:

1. The specification says the 12 January load corrects all eight price differences found. That load covers regular prices only, and two of the eight are missing promotions. A load of running promotions should be listed too. *(reasoning or advice)*
2. The 7 p.m. item check compares live SAP data with copies taken before dawn. About 410 items change on a normal day, above the 243-item incident limit, so ordinary edits could raise false incidents. *(reasoning or advice)*
3. The closed-quotes file is sized at 312 orders a month, about 10 rows a day. That figure counts web quotes only; the file holds orders from all quotations, so it is larger. The load is still tiny. *(fact or figure)*

The verdict: A strong, buildable specification: one justified method per flow, sound load arithmetic, and sample output that matches the source data exactly. Its main faults are a three-week gap with no stock source for the new Google feed and a daily stock check that never looks at the website or Google.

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
| What it does best | It picks one workable method per flow, shows the load sums, and backs them with a sample output exact enough to test a build against. | It picks one workable existing interface per flow, proves it against every limit, and backs it with exact, testable sample values. | The sample output is exact: 152 items sent and 15 left out, with prices, codes and stock status all matching the source files when recalculated. |
| What holds it back | The build order leaves Google's required in-stock status without a source for about three weeks, and the plan does not say so. | The new Google feed starts three weeks before its stock data exists, and the plan never says where in-stock status comes from meanwhile. | The build plan switches Google to the new product feed three weeks before stock data arrives, and never says where availability comes from meanwhile. |
| Why this grade | Both files do what was asked, within eight pages, and handle traps such as case pricing, barcodes and store codes. The stock gap and weak stock check need fixing, but each is a small edit to a sound design. | It answers everything asked within eight pages, with sound choices, shown sums and exact test data. The three-week stock gap and weak stock check need fixing, but both are short edits, and most professionals would miss more. | It picks one workable method per flow, shows the load sums, stays within eight pages and gives exact test data. The three-week stock gap and weak stock check are real, but small edits would fix both. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 167 sample items in code from the SAP extract, plant list and Adobe export as of 10 Nov: 152 sent and 15 left out. All 19 columns of the Sample output tab match with 0 differences.
- Left out tab: all 15 items and their reasons, including second reasons, match my own run.
- Working tab: units per DC, KPEIN/KMEIN conversion, promo state and the 8 page-versus-SAP price differences all confirmed (6 regular prices, 2 promos).
- Field map tab: 43 attribute rows cover every attribute in Angela's four requirement tabs (19 + 5 + 13 + 6).
- Lookups tab: store codes, 135 eligible stores, 11 CSS- codes, 1,513,843 rows, and 138 open stores with 1,549,373 rows all confirmed against the plant list.
- Load arithmetic: calls, minutes, quota totals (66,642; 61,300; 99/min), one-off loads and freshness times recalculated and correct.
- Calendar: weekdays, freeze, PI switch-off, first-Tuesday cost updates, and the ABAP and quiet-window rules checked; no date conflicts with IT-STD-117 section 7.
- Build order checked against field map dependencies: availability has no live source between 19 Jan and 9 Feb.
- Daily checks compared with IT-STD-117 section 6.4: flow 3 does not check its targets.
- Specification is 8 pages, within the limit; all its page images and the first six field map page images viewed, diagram readable.

Inspector 2:

- Rebuilt the primary product data for all 167 sample items from the SAP extract, plant list and Adobe export, before comparing: all 152 rows on Sample output match in all 19 columns (IDs, GTINs, unit prices, promo windows with offsets, backorder dates, weights).
- Left out tab: my 15 items and reasons match.
- Working tab: prices, GTINs, DC units and PLIFZ match. The 8 page/SAP price differences (6 regular, 2 promo) are confirmed.
- Field map: all 43 attributes across the four destinations are present, with source, interface, rule and blank handling.
- Store counts: 135 verified open stores = 1,513,843 rows, 138 open stores = 1,549,373 rows, 11 CSS- codes. All confirmed.
- Load arithmetic: SAP calls, Adobe minutes, Google quotas, one-off loads, and 109 + 16 = 40 percent of quotes not reported. All recompute.
- Calendar: weekdays, freeze, PI switch-off, first-Tuesday cost updates and the 26 February deadline are all consistent.
- Build sequence checked against what each flow needs: product data goes live three weeks before any stock is loaded.
- Daily checks compared with IT-STD-117 section 6.4: flow 3 does not reconcile against its targets.
- Word file is 8 pages; the pages I viewed (1, 2, 3, 5, 7, 8) are legible with no overlaps, and the page references I checked are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Item data: INT-014 (API\_PRODUCT\_SRV) through Boomi, daily delta after 02:30 so data is everywhere by 06:00. Peak 2,900 changes = 6 pages of 500; full load 48,612 items = 98 pages, about 13 min at 8 s each; Adobe write at 240/min = about 12 min at peak. INT-022 and INT-021 lack GTIN, part number and (INT-021) status, and changing them needs ABAP (next release 17 April 2027, too late for 26 February). Content fields stay owned by Adobe.
   - The work **agrees**
2. Price and promo: INT-033 polled by Boomi (about every 15 min outside 23:30-02:30). Next-day prices, released by 18:00, are pulled before 23:30, held in Boomi and sent at 00:00, since SAP is closed then and Adobe base prices go live on arrival. Adobe first, then Merchant API into an API data source. Peak 14,500: 15 pages (1 min); Adobe 14.5 min + cache 5 min + Google 9.7 min = about 29 min, inside 60. INT-031 gives raw conditions, INT-034 is development only, INT-009 dies with PI.
   - The work **agrees**
3. Stock: INT-042 events for the day plus INT-043 snapshot (ready 04:55) for the daily full refresh. INT-041 would need 48,612 calls at 60/min = 810 min (13.5 h) per pass, so it fails the 15 and 60 minute targets. Adobe takes all events (peak hour 88,000 = 1,467/min against 12,000/min).
   - The work **agrees**
4. Google local inventory: send by API only when the availability value changes (average 38,400, peak 61,300 a day against a 250,000 quota); sending all 612,000 to 905,000 events would break the quota. The full refresh goes as a scheduled file: 135 eligible stores (type ST, open, profile Verified; 144 ST rows less 4 closed, 3 pending, 2 not yet open) and 1,513,843 store-item rows, over 6 days of API quota. store\_code must come from GBP\_STORE\_CODE, because 11 stores use CSS- codes.
   - The work **agrees**
5. Closed quotes: INT-052 daily file at 05:30, joined in Boomi on BSTNK = quote\_no to the GCLID from Adobe webquotes, then a CSV to Google Ads Data Manager over SFTP before 10:00. Drop customer number, name and email. Value NETWR\_SO, Order ID VBELN\_SO, 90-day click limit. October: 312 won, 203 with click ID, 187 importable (60 percent of won). INT-051 has no invoice data.
   - The work **agrees**
6. Build order: production changes are possible only from 5 January 2027. Price must be live before PI is switched off on 31 January 2027; all four flows by 26 February 2027.
   - The work **agrees**
7. Sample run: 152 of 167 items go in the file, 15 are left out: 3 no page, 4 no image (423545, 438097, 438598, 440434), 4 blocked (404514, 411965, 427914, 437552; the last three also disabled), 1 disabled only (417298), 3 phase-out with no web DC stock (404614, 416042, 427175). Availability: 129 in\_stock, 13 backorder, 10 out\_of\_stock, counting only plants 9010, 9020 and 9030.
   - The work **agrees**
8. Sample identifiers and prices: 125 items carry a GTIN (3 UPCs padded back to 12 digits), 25 go with brand and MPN only (19 of them cases with only an each code), 2 get identifier\_exists no (438948, 439812). 18 items carry sale\_price (10 running, 8 starting 20 November); 5 finished promos drop out. Prices per 100 or 1000 eaches convert by UMREZ / KPEIN, e.g. 421815: 71.20 per 1000 EA x 1000 = 71.20 USD. SAP price differs from the site today on 6 items (402829, 405737, 421815, 427608, 428678, 436212); the SAP price is used.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
