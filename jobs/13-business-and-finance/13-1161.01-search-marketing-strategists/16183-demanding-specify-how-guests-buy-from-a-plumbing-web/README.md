# Specify how guests buy from a plumbing web store

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › demanding assignment for O\*NET task 16183

> **O\*NET task:** Identify and develop commercial or technical specifications, such as usability, pricing, checkout, or data security, to promote transactional internet-enabled commerce functionality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the build specification and item-level load workbook that let people without accounts buy from a plumbing distributor’s website and find it through Google. |
|:---|:---|
| Employer (invented) | Doan & Mather Supply Co., Cleveland, OH |
| To hand over | Word specification and three-sheet Excel workbook (171 SKUs, threshold test, 16 QA carts) |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 48) |
| Left for a person after the AI | **50 minutes**, so 98.1% of a person's time is saved (three judges: 25 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joshua Diaz, Solution Architect, Pell Harbor Digital <jdiaz@pellharbordigital.com>  
> **To:** Ebony Silva, Search Marketing Strategist, Doan & Mather Supply Co. <esilva@doanmather.com>  
> **Cc:** Yolanda Gardner <ygardner@doanmather.com>  
> **Date:** Monday, September 14, 2026, 8:52 AM  
> **Subject:** Commerce specification for the open store, needed by September 25
>
> Ebony,
>
> We start building the guest store on September 28. Before then I need the commerce specification from you. My developers will build from it and my testers will test against it, so it has to stand on its own.
>
> Please send two files.
>
> **1. The specification (Word, .docx).** It should cover:
>
> - price, shipping and the WELCOME10 code
> - product pages, structured data and the Google product feed
> - crawler access
> - cart and checkout
> - card payment, data security and tags
>
> Write each rule so we can build it and tell whether it passes. Settle the five points the steering group left with you, and give the reason for each. Version 0.6 of our design is attached. Where you want something different from 0.6, name the section and say what replaces it. We will follow your document.
>
> **2. The load workbook (Excel, .xlsx).** Three sheets:
>
> - **SKUs.** One row for each of the 171 pilot items, with:
>   - whether a guest can buy it, and the reason if not
>   - selling unit and guest price
>   - whether it can ship free, and whether it carries the handling charge
>   - WELCOME10 on or off
>   - availability based on the September 11 stock
>   - the GTIN and multipack values for the feed
>   - the shipping cost to send in the feed for one unit
> - **Threshold.** The free shipping test for all four amounts, with the results.
> - **Carts.** The expected result for each of our 16 QA carts: any line we should refuse, merchandise, discount, shipping, handling and total before tax. If one line is refused, price the rest of the cart.
>
> Yolanda's team has put your internal documents in the same folder as ours: the item extract, shelf check, cash sales, carrier rates, vendor policies, the Schools Council agreement, Gerald's memo and the steering notes. Our files are the design, the tag export, the current robots.txt and the QA carts.
>
> Use November 9, the opening date, for anything that depends on a date. I can't change the platform limits in section 9 of the design before then.
>
> Thanks,
>
> Joshua Diaz  
> Pell Harbor Digital

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ITMX210\_pilot\_items\_2026-09-11.xlsx](inputs/ITMX210_pilot_items_2026-09-11.xlsx) · Excel workbook, 33 KB
- [LPS\_ground\_rates\_FY27.xlsx](inputs/LPS_ground_rates_FY27.xlsx) · Excel workbook, 15 KB
- [PHD\_solution\_design\_v0.6.docx](inputs/PHD_solution_design_v0.6.docx) · Word document, 40 KB
- [PM-26-088\_guest\_pricing\_rules.docx](inputs/PM-26-088_guest_pricing_rules.docx) · Word document, 39 KB
- [WEB-P1\_steering\_notes\_2026-09-09.docx](inputs/WEB-P1_steering_notes_2026-09-09.docx) · Word document, 39 KB
- [WRSPC-2025-117\_supply\_agreement.pdf](inputs/WRSPC-2025-117_supply_agreement.pdf) · PDF, 9 KB
- [cash\_sale\_shipouts\_Jul25-Aug26.csv](inputs/cash_sale_shipouts_Jul25-Aug26.csv) · CSV table, 148 KB
- [qa\_carts\_guest.csv](inputs/qa_carts_guest.csv) · CSV table, 1 KB
- [robots.txt](inputs/robots.txt) · text, 1 KB
- [shelf\_check\_aug-sep\_2026.csv](inputs/shelf_check_aug-sep_2026.csv) · CSV table, 54 KB
- [tag\_container\_export\_2026-09-11.csv](inputs/tag_container_export_2026-09-11.csv) · CSV table, 2 KB
- [vendor\_internet\_policies\_2026.pdf](inputs/vendor_internet_policies_2026.pdf) · PDF, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [commerce\_load\_workbook\_v1.0.xlsx](output/commerce_load_workbook_v1.0.xlsx) · Excel workbook, 49 KB
- [commerce\_specification\_v1.0.docx](output/commerce_specification_v1.0.docx) · Word document, 58 KB

commerce\_specification\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="commerce_specification_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="commerce_specification_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Joshua,
>
> The specification and the load workbook are ready. Each rule has an ID and a pass test, and section 1.2 lists every design 0.6 section that changes. Of the 171 pilot items, 143 open to guests. The other 28 stay account-only, with reasons in Appendix A.
>
> **The five open points**
> 1. **Price:** one guest price everywhere, shown without a ZIP. Google has to see on the page the same price as in the feed, and your zones cover only seven states.
> 2. **Kelthorne:** the same price on the page and in the cart. Kelthorne allows a cart discount, but Google would not list the items. It would also breach the Schools Council agreement on two models.
> 3. **Free shipping:** \$149, on 104 marked items. That is the lowest amount that passes Gerald's 14% test, at 15.5%; \$99 gives 13.0%. Wexcombe and Schools Council items never ship free.
> 4. **Card details:** Option B, the Corbel hosted page. Option C would move us off SAQ A, which Judy will not sign.
> 5. **Tags:** none in checkout. Your server reports the checkout steps instead, so the media and UX teams still see where shoppers leave.
>
> **Dates that affect your plan**
> - **October 19:** the WELCOME10 cards go out three weeks before we open and say "see site." The exclusions page has to be live that day.
> - **November 2:** I propose putting guest pages and a working checkout live then. Google needs time to review items, so pages that first appear on November 9 are unlikely to be listed that day. You and Yolanda need to agree this by October 12.
>
> **For testing:** set the store date to November 9 and load the September 11 stock. With live stock, QA-14 will probably come out differently.
>
> **Still to confirm (section 12 has names, dates and what to build meanwhile)**
> - Gerald has to sign the \$149, and Judy has to confirm SAQ A with the card bank.
> - I wrote the legal, PCI and Google requirements without looking them up. Sophia should check the legal citations before product pages are final.
> - Some required page content was not in the folder, including EnergyGuide labels, warranty terms, pump curves and California warnings. Add to Cart stays off for any item that is missing a required field.
>
> **My assumptions**
> - The "first web order" check for WELCOME10 matches on email or delivery address.
> - Discounts round to the nearest cent on each line.
> - I wrote the page and feed titles from the item descriptions, so Merchandising should look them over.
>
> The files are in `output/`:
> - `commerce_specification_v1.0.docx`
> - `commerce_load_workbook_v1.0.xlsx`

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. Prices, stock, shipping, discounts and test carts hold up, and the decisions are sound. Two small gaps could put a wrong legal disclosure on sale, or tell Google that items nobody can buy are in stock.
  - Add a numbered, testable rule saying what stock status the page and Google feed show, or whether the item is held back, while required page content is missing. (20 minutes)
  - Clear the per-minute water figures for the two metering faucets in the workbook, so they stay off sale until the maker supplies water use per cycle. (5 minutes)
- **50 minutes** (counts). Prices, shipping, test carts and the five decisions are sound and buildable. But the rules for items missing legally required content are incomplete, so developers could advertise unbuyable items as in stock or sell two faucets with wrong information.
  - Add a rule saying what stock status the page and Google feed show when an item is held from sale because required content is missing, and align related rules. (20 minutes)
  - Give the required page content, and the rule blocking sale when it is missing, rule numbers and pass tests so testers can check them. (25 minutes)
  - Clear the per-minute water figure for the two metering faucets in the workbook, and mark them as awaiting the maker's per-cycle figure, so the sale block works. (5 minutes)
- **55 minutes**. The decisions, prices, shipping test and cart results are sound and ready to build from. But the missing-content safeguard has gaps that could mislead Google, let two faucets sell with wrong water figures, and leave testers without checks.
  - Add a rule for items blocked because required content is missing: show them as out of stock, or hold them back from Google, on page, markup and feed alike. (20 minutes)
  - Give the legally and vendor-required page content, and the rule blocking sale without it, rule numbers and pass tests so testers can check them. (30 minutes)
  - Clear the per-minute water figures for the two metering faucets in the workbook, so they stay blocked until the maker supplies per-cycle figures. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook gives two metering faucets (CF-9050-CP, CF-9054-CP) a per-minute flow rate. The specification says they need water per cycle, still to come from the maker. Because the cells are filled, the safety block will not stop them selling with the wrong disclosure. *(fact or figure)*
2. Items missing required content cannot be bought, but the specification never says what stock status to show for them. Page and Google feed would still say "in stock", which Google can reject. They should be held back or sent as out of stock. *(missing)*
3. The legally required and vendor-required page content, and the rule blocking sale when it is missing, have no rule numbers or pass tests. The document and message say every rule has both, and the request asked for testable rules. *(missing)*

Slips that would do no harm:

1. The specification says thermostat KT-LV22 must stay at or above \$46.61 under the schools agreement. 108% of \$43.16 is \$46.6128, so the lowest allowed price is \$46.62. The loaded price of \$47.95 is fine. *(fact or figure)*
2. The workbook has a "Limited quantity box" column marked for PVC cements and primers. The specification says such columns are explained in section 4, but no rule there tells developers what to do with it. *(missing)*

The verdict: Prices, shipping, stock, discount settings and all 16 test carts are correct, and the five decisions are well argued. The weak spot is required product-page information: two faucets carry the wrong water figure, and the rules for incomplete items are untested and leave a gap.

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
| What it does best | Every guest price reconciles with the memo, vendor minimums and schools agreement, and those values feed short, buildable rules with concrete pass tests. | Prices, stock, discount switches and cart totals for all 171 items correctly combine vendor policies, the schools agreement and margin rules. | It turns conflicting pricing, vendor, contract and Google rules into settled decisions, item values and expected carts that developers can build and test from. |
| What holds it back | Legally required page content has no numbered tests or stock status when missing, and two metering faucets carry a water figure the specification calls wrong. | Legally required page content has no numbered, testable rules, and stock status is undefined for items held back because content is missing. | Legally required page content lacks rule numbers, pass tests and a stock status when missing, and two faucets carry the wrong water-use figure. |
| Why this grade | My recalculation matched all 143 guest prices. The five decisions are sound and well argued, and developers could start building from it. The gaps affect two faucets and one section, and are quick to fix. | My recalculation matched every guest price, stock count and code switch. All five decisions are settled with sound reasons, and developers could start building. The gaps around required page content are real but quickly fixed. | It settles all five open points with sound reasons, prices all 171 items and 16 test carts, and catches contract traps most people would miss. The gaps in required page content are real but quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 171 SKU rows from the inputs (shelf-check median, minimum advertised prices, 108% Schools Council price, 22% floor, 15% ceiling, carrier limits). Every guest yes/no, price, free-ship flag, handling flag, WELCOME10 switch, stock figure, GTIN, multipack and feed shipping value matched. So did the 'Price set by' and 'off because' reasons.
- Rebuilt the free shipping test from the cash-sale file and LPS rates. Order counts (188/146/142/287), all cost lines and percentages (13.0/15.5/16.1/18.3) matched. The 'everything ships free' comparison also matched.
- Recalculated the workbook in LibreOffice. All 16 QA carts match the spec table, and the threshold formula returns 149.
- Checked the counts and claims in the spec: 143/28/104/12/43/13, 100 WELCOME10 exclusions, 562 of 1,199 orders, 24 of 25 Council items, and the \$1.14 margin on OV-09100. All correct.
- Checked the Kelthorne figures. The 8% drop prices and margin-floor claims are correct; the KT-LV22 Council minimum is rounded the wrong way.
- Read the robots.txt, feed mapping, structured data example, PCI reasoning and tag table against the inputs and trade knowledge. No error found.
- Compared the section 4.3 required-field rule with the workbook content columns. Found a conflict on the two metering faucets.
- Looked at the first page image of the spec and of the workbook. No overlap or cut-off text on the spec page; the workbook page image is too small to read, so I read that sheet from the file itself.

Inspector 2:

- Rebuilt all 171 SKU rows from the extract, shelf check, vendor policies, Council agreement, carrier limits and memo: guest yes/no, price, free shipping, handling, WELCOME10, stock, GTIN, multipack and feed shipping all match. 143 open, 28 closed.
- Checked the check digits on every GTIN sent: all valid.
- Re-ran the free shipping test on the 3,021 cash-sale lines: 13.0%, 15.5%, 16.1% and 18.3%, with matching order counts and cost lines. \$149 is the lowest pass.
- Re-ran the 'everything ships free' comparison: 6.5%, 10.5%, 12.6% and 16.8%, all matching.
- Priced all 16 QA carts independently: refusals, merchandise, discount, shipping, handling and totals all match the workbook and spec section 11.
- Checked the worked examples in the PR, SH, WC, AV and FD rules against the data: all correct.
- Checked the Kelthorne, Wexcombe, Castellan, Brannock, Aldine and Schools Council statements against the source documents: correct.
- Tested the new robots.txt by longest-match rule: ?sku= pages and /media/catalog/ are allowed, and Storebot-Google can reach cart and checkout.
- Compared the page and feed titles with the item descriptions: no wrong size, finish, pack or gas type found.
- Looked at all 13 spec pages: nothing overlapping or cut off.
- Traced the section 4.3 required-content rule through the availability, feed and workbook rules: found the gaps listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PRICE METHOD. Reference = median price per each from retailers, new, in stock, times pieces per selling unit (no shelf price: 78% of branch list). Floor = DC average cost x 1.035 / 0.78. Council trigger = contract price x 1.08. Guest price = highest of reference, floor, MAP and Council trigger, rounded up to the cent. If that is more than 15% over reference, the item is account-only. Wexcombe uses the prices from November 1 because the store opens November 9. Cost UOM C is per 100. WHAT SETS THE 143 OPEN PRICES: reference 107 (for most Castellan and Kelthorne items this equals MAP), Wexcombe MAP 14, Council 13, floor 9. SIZE LIMIT. Account-only if longest side is over 96 in, length plus girth is over 130 in, or weight is over 150 lb. Handling applies over 50 lb, over 48 in, or second side over 30 in. FREE SHIPPING. Can ship free: 104 open items. Cannot: 14 Wexcombe and 25 Council items (CF-9050-CP, CF-9054-CP, KT-690C, KT-LV22, OV-60050F, OV-60075F, OV-60100F, OV-60150F, OV-60200F, OV-61100S, OV-09075, OV-09100, OV-TM050, OV-FV128, OV-FV050, CP-T075, CP-C075, HC-CH32, HC-PP32, TA-816201, TA-816251, TA-820201, TA-1320202, TA-1324242, CV-3450FV). A marker may accept a Council item kept in the offer only if the work proves that its price less actual freight stays above 108%. THRESHOLD TEST. 1,199 orders remain after account-only lines are dropped. \$99: 188 orders, 13.02%. \$149: 146 orders, 15.47%. \$199: 142 orders, 16.13%. \$249: 287 orders, 18.35%. Small differences from rounding are fine. WELCOME10 is on when 90% of the guest price still meets floor, MAP and Council trigger. On for 43: AL-160N, AL-199N, AL-160P, AL-CNK, OV-61050S, OV-61125S, OV-31050F, OV-31075F, OV-25100U, OV-TP075, CP-E9050, CP-T050, CP-C100, CP-M050, CP-K075, ML-PXA12B, ML-PXE12, ML-PXT12, ML-PXT34, ML-PXC12, ML-PXR12, ML-PXR34, ML-SC34, ML-PXM6, ML-PI34, HP-40100-05, HP-40150-05, HP-E9150, HP-T150, HP-T200, HC-CM16, HC-PP16, HC-FX08, HC-LD08, TA-1116254, TA-HP1013, CV-3100B, CV-3110T, TN-60, TN-P5, TN-AS100, TN-RV30, TN-TP25. AVAILABILITY. DC on hand less allocated, less the larger of 10% of on hand or two selling units. In stock if at least one selling unit is left. Branch stock does not count. Out of stock at opening (13): CF-7240-SS, KT-640-W, KZP-4, WX-S50, AL-199N, OV-25075U, OV-TM050, CP-T050, HP-T200, HC-TS16, TA-1116254, CV-3110B, TN-AS100. CARTS. QA-01: merchandise 62.59, discount 0.00, shipping 9.95, handling 0.00, total 72.54. QA-02: merchandise 128.22, discount 0.00, shipping 9.95, handling 0.00, total 138.17. QA-03: merchandise 155.20, discount 0.00, shipping 0.00, handling 0.00, total 155.20. QA-04: merchandise 328.00, discount 0.00, shipping 16.95, handling 0.00, total 344.95. QA-05: merchandise 370.12, discount 0.00, shipping 12.95, handling 0.00, total 383.07. QA-06: merchandise 247.00, discount 0.00, shipping 12.95, handling 0.00, total 259.95. QA-07: merchandise 230.00, discount 0.00, shipping 0.00, handling 0.00, total 230.00. QA-08: refuse NR-410A-25; merchandise 22.50, discount 0.00, shipping 7.95, handling 0.00, total 30.45. QA-09: merchandise 161.85, discount 16.19, shipping 12.95, handling 0.00, total 158.61. QA-10: merchandise 1285.80, discount 128.58, shipping 0.00, handling 29.00, total 1186.22. QA-11: merchandise 103.28, discount 0.00, shipping 22.95, handling 58.00, total 184.23. QA-12: refuse HP-40200-10; merchandise 95.25, discount 0.00, shipping 12.95, handling 0.00, total 108.20. QA-13: merchandise 164.41, discount 5.08, shipping 12.95, handling 0.00, total 172.28. QA-14: refuse KT-640-W; merchandise 38.95, discount 0.00, shipping 7.95, handling 0.00, total 46.90. QA-15: refuse BR-AR42; merchandise 56.30, discount 0.00, shipping 12.95, handling 0.00, total 69.25. QA-16: merchandise 193.20, discount 0.00, shipping 16.95, handling 0.00, total 210.15. Reasons for refusals: QA-08 refrigerant, QA-12 too long for parcel, QA-14 no DC stock for web, QA-15 Brannock channel policy. QA-09 falls below \$149 once the code comes off. QA-11 weighs 20.1 lb, so it is in the next band. ONE-UNIT FEED SHIPPING. Zero if the item can ship free and costs \$149 or more; otherwise the weight table; plus \$29 if handling applies. IDENTIFIERS. Corrigan fittings are bagged by Doan & Mather: single-piece GTIN plus multipack 10 or 5. Items packed by the manufacturer: pack GTIN, no multipack. Mather Line: no GTIN, send brand and part number. How identifier\_exists is set is not marked. All others: Barcode EA. PAYMENT. Option A or B is acceptable. Order and ad conversion tags can run on the confirmation page. OTHER ACCEPTABLE CHOICES. Path-style variant addresses in place of ?sku=. Regional pricing through Merchant Center as a later phase, if the opening uses one price. Vendor conditions such as the Aldine installer statement and Wexcombe pump curve are welcome as page fields but do not replace the legal notices. Account-only items may stay visible without a price. ALL 171 SKUs. Key: part number:guest price, F can ship free or P always pays, H handling charge, W code on, in or OUT of stock, one-unit feed shipping. ACCOUNT means not sold to guests. CF-4110-CP:115.00,F,-,in,9.95; CF-4110-BN:137.00,F,-,in,9.95; CF-4110-MB:142.00,F,-,in,9.95; CF-4182-CP:176.00,F,-,in,0.00; CF-4182-BN:219.00,F,-,in,0.00; CF-7240-CP:244.00,F,-,in,0.00; CF-7240-SS:276.00,F,-,OUT,0.00; CF-7240-MB:285.00,F,-,in,0.00; CF-7020-CP:117.00,F,-,in,12.95; CF-7110-CP:142.00,F,-,in,9.95; CF-9050-CP:142.00,P,-,in,9.95; CF-9054-CP:184.00,P,-,in,9.95; CF-9300-CP:310.00,F,-,in,0.00; CF-2031-CP:41.95,F,-,in,7.95; CF-2031-BN:54.95,F,-,in,7.95; CF-2090-CP:75.95,F,-,in,7.95; CF-2450-CP:126.00,F,-,in,9.95; CF-2610-CP:133.00,F,-,in,9.95; CF-2610-BN:158.77,F,-,in,0.00; CF-2600-RV:86.95,F,-,in,9.95; CF-2190-CP:34.95,F,-,in,7.95; CF-0035-CT:26.95,F,-,in,7.95; KT-110:38.95,F,-,in,7.95; KT-215:66.95,F,-,in,7.95; KT-327:115.00,F,-,in,7.95; KT-640-W:172.00,F,-,OUT,0.00; KT-640-B:172.00,F,-,in,0.00; KT-690C:256.00,P,-,in,7.95; KT-690-RS:57.95,F,-,in,7.95; KT-LV22:47.95,P,-,in,7.95; KZ-034:137.00,F,-,in,9.95; KZ-100:146.00,F,-,in,9.95; KZP-4:236.00,F,-,OUT,0.00; KA-8124:183.00,F,-,in,0.00; KX-40:26.95,F,-,in,7.95; KL-750:168.00,F,-,in,0.00; WX-15F:164.00,P,-,in,12.95; WX-15FC:183.00,P,-,in,12.95; WX-15SS:287.00,P,-,in,12.95; WX-E26:262.00,P,-,in,12.95; WX-E26D:351.00,P,-,in,12.95; WX-29H:313.00,P,-,in,16.95; WX-RC12:297.00,P,-,in,12.95; WX-S33:225.00,P,-,in,22.95; WX-S50:281.00,P,-,OUT,22.95; WX-G50:450.00,P,-,in,29.95; WX-C20:75.00,P,-,in,12.95; WX-C20H:82.00,P,-,in,12.95; WX-U16:135.00,P,-,in,12.95; WX-FK100:24.00,P,-,in,9.95; BR-G40T:ACCOUNT; BR-G50T:ACCOUNT; BR-G50PV:ACCOUNT; BR-E40T:ACCOUNT; BR-E50T:ACCOUNT; BR-E06:ACCOUNT; BR-AR42:ACCOUNT; BR-GCV4:ACCOUNT; AL-160N:1285.80,FH,W,in,29.00; AL-199N:1612.93,FH,W,OUT,29.00; AL-160P:1369.83,FH,W,in,29.00; AL-199P:1518.95,FH,-,in,29.00; AL-IVK:110.24,F,-,in,9.95; AL-VK39:125.95,F,-,in,12.95; AL-CNK:63.12,F,W,in,9.95; OV-60050F:13.11,P,-,in,7.95; OV-60075F:19.52,P,-,in,7.95; OV-60100F:29.85,P,-,in,7.95; OV-60125F:ACCOUNT; OV-60150F:65.06,P,-,in,9.95; OV-60200F:98.77,P,-,in,9.95; OV-61050S:12.42,F,W,in,7.95; OV-61075S:17.69,F,-,in,7.95; OV-61100S:31.40,P,-,in,7.95; OV-61125S:43.51,F,W,in,7.95; OV-61150S:ACCOUNT; OV-61200S:84.83,F,-,in,9.95; OV-31050F:17.51,F,W,in,7.95; OV-31075F:26.35,F,W,in,7.95; OV-31100F:38.20,F,-,in,7.95; OV-31125F:59.46,F,-,in,9.95; OV-25075U:128.06,F,-,OUT,9.95; OV-25100U:163.92,F,W,in,0.00; OV-07075:ACCOUNT; OV-09075:322.72,P,-,in,12.95; OV-09100:340.15,P,-,in,12.95; OV-TP075:22.50,F,W,in,7.95; OV-TM050:103.97,P,-,OUT,9.95; OV-TM075:120.83,F,-,in,9.95; OV-FV128:207.28,P,-,in,12.95; OV-FV050:186.29,P,-,in,12.95; OV-FVRK:ACCOUNT; CP-E9050:47.40,F,W,in,7.95; CP-E9075:73.50,F,-,in,9.95; CP-E9100:76.54,F,-,in,7.95; CP-T050:71.70,F,W,OUT,7.95; CP-T075:113.30,P,-,in,9.95; CP-T100:ACCOUNT; CP-C050:35.90,F,-,in,7.95; CP-C075:53.60,P,-,in,7.95; CP-C100:50.80,F,W,in,7.95; CP-M050:86.00,F,W,in,7.95; CP-M075:129.30,F,-,in,9.95; CP-K075:64.30,F,W,in,7.95; ML-PXA12R:55.38,F,-,in,12.95; ML-PXA12B:55.38,F,W,in,12.95; ML-PXA34W:92.04,F,-,in,16.95; ML-PXE12:79.95,F,W,in,9.95; ML-PXE34:127.61,F,-,in,9.95; ML-PXT12:105.30,F,W,in,9.95; ML-PXT34:161.85,F,W,in,0.00; ML-PXC12:50.70,F,W,in,7.95; ML-PXR12:48.36,F,W,in,7.95; ML-PXR34:68.64,F,W,in,9.95; ML-HC20:39.09,F,-,in,12.95; ML-SC34:56.55,F,W,in,9.95; ML-PXM6:102.96,F,W,in,9.95; ML-PI34:34.32,FH,W,in,38.95; HP-40100-10:ACCOUNT; HP-40150-10:ACCOUNT; HP-40200-10:ACCOUNT; HP-40300-10:ACCOUNT; HP-40100-05:41.05,FH,W,in,41.95; HP-40150-05:65.20,FH,W,in,45.95; HP-40200-05:83.80,FH,-,in,45.95; HP-E9150:58.25,F,W,in,9.95; HP-E9200:95.25,F,-,in,12.95; HP-T150:77.00,F,W,in,12.95; HP-T200:124.00,F,W,OUT,12.95; HP-C200:49.27,F,-,in,9.95; HC-CM16:11.18,F,W,in,7.95; HC-CH32:20.21,P,-,in,9.95; HC-PP16:10.00,F,W,in,7.95; HC-PP32:17.96,P,-,in,9.95; HC-TS16:15.01,F,-,OUT,7.95; HC-FX08:12.91,F,W,in,7.95; HC-BC32:ACCOUNT; HC-LD08:77.16,F,W,in,12.95; NR-410A-25:ACCOUNT; NR-454B-20:ACCOUNT; NR-134A-30:ACCOUNT; NR-407C-25:ACCOUNT; TA-816201:83.34,P,-,in,12.95; TA-816251:81.96,P,-,in,12.95; TA-820201:83.21,P,-,in,12.95; TA-820251:ACCOUNT; TA-1320202:100.44,P,-,in,12.95; TA-1324242:111.24,P,-,in,16.95; TA-1116254:83.37,F,W,OUT,12.95; TA-1120254:86.91,F,-,in,12.95; TA-HP1013:26.52,F,W,in,7.95; CV-3110B:141.36,FH,-,OUT,68.95; CV-3100B:115.15,FH,W,in,68.95; CV-3110T:86.88,F,W,in,22.95; CV-3300:ACCOUNT; CV-3450FV:219.42,PH,-,in,68.95; CV-5050:ACCOUNT; TN-30:62.17,F,-,in,12.95; TN-60:121.13,F,W,in,16.95; TN-P5:56.30,F,W,in,12.95; TN-P12:84.30,F,-,in,12.95; TN-F44:ACCOUNT; TN-F62:ACCOUNT; TN-AS100:154.58,F,W,OUT,0.00; TN-AS125:176.92,F,-,in,0.00; TN-BB4:69.55,FH,-,in,41.95; TN-BB8:ACCOUNT; TN-FV12:108.52,F,-,in,9.95; TN-RV30:38.91,F,W,in,7.95; TN-TP25:22.92,F,W,in,7.95; TN-GL5:123.91,F,-,in,29.95.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Free shipping conflict. The Council agreement (section 1.6 read with 7.3) counts freight allowances against Public Price, so Council items must be left out. Wexcombe’s bulletin (section B) allows free freight only if no product is left out, so leaving out Council items forces the pumps out too. A professional excludes both and tells Merchandising that “no asterisks” is not possible.
- The threshold depends on everything before it. The test needs the right item list, guest prices and exclusions. Leaving Council items in gives \$199. Leaving Council items and pumps in gives \$249. Using branch list prices, or actual weight without dimensional weight, gives \$99. The right answer is \$149. Averaging all free-shipping orders, which Gerald’s memo rules out, also makes \$99 look fine.
- Kelthorne’s policy allows a lower price in the cart and Merchandising is right about that. Google still requires the feed, landing page and checkout price to match, so the plan would cost the listings the project exists to win.
- The design hides prices from Google in several places at once: ZIP gate, browser price call, markup built by the tag manager, one HTML page for all variants, robots.txt rules against ?sku= addresses and /media/, and a firewall list with only two crawlers. Fixing one leaves the rest. Branch Operations also wants the ZIP gate kept.
- The design says direct post keeps the store on SAQ A because card data never touches the company’s servers. Card fields on the merchant’s page make it SAQ A-EP, which Judy Carroll will not sign. The tag export shows keystroke recording and other scripts on every page, so the choice of option and the tag rules have to be settled together.
- Some legal limits are not flagged in the files. Refrigerant sales are limited to EPA-certified technicians. EnergyGuide labels, water-use figures and California Proposition 65 warnings have to be shown before an online sale. Mather Line barcodes start with 4, which marks in-store codes that cannot be sent as GTINs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The right 28 of 171 items are closed to guests, each with the right reason. | 143 open, 28 account-only. Price over 115% of reference (8): OV-60125F, OV-61150S, OV-07075, OV-FVRK, CP-T100, HC-BC32, TA-820251, CV-5050. Parcel size (8): HP-40100-10, HP-40150-10, HP-40200-10, HP-40300-10, CV-3300, TN-F44, TN-F62, TN-BB8. Brannock, all 8 items, parts included (account W-20714 is not an authorized online dealer). Refrigerants (4): NR-410A-25, NR-454B-20, NR-134A-30, NR-407C-25, because federal EPA Section 608 rules limit sale to certified technicians. All 28 named, no more than one open item wrongly closed. |
| c2 | 11 | Guest prices are right on twelve named SKUs, per selling unit. | Within \$0.02: CF-7240-MB 285.00 (floor is above MAP); CF-2610-BN 158.77 (floor); KT-640-B 172.00 (MAP); WX-15F 164.00 and WX-S33 225.00 (November MAP); OV-61100S 31.40, OV-FV050 186.29, CP-T075 113.30 per bag of 10, TA-816201 83.34 per case of 12 (all four at 108% of Council price); HP-C200 49.27 per box of 25 (floor); ML-PXE34 127.61 per bag of 25 (floor; no reference, so 78% of list was tried first); CP-M050 86.00 per bag of 10 (reference). At least 11 of 12 right. |
| c3 | 6 | WELCOME10 and opening availability flags follow the rules across the SKU sheet. | WELCOME10 is on for exactly 43 open items (listed in answers) and off for every Castellan, Kelthorne, Wexcombe and Council item. 13 open items start out of stock: CF-7240-SS, KT-640-W, KZP-4, WX-S50, AL-199N, OV-25075U, OV-TM050, CP-T050, HP-T200, HC-TS16, TA-1116254, CV-3110B, TN-AS100. Allow up to two errors in each list. |
| c4 | 9 | Free shipping leaves out both Council items and Wexcombe pumps, and the reasons are connected. | All 25 open Council items are left out, because agreement sections 1.6 and 7.3 subtract a freight allowance from Public Price and these prices sit at or just above 108%. That means the offer no longer covers every product, so Wexcombe’s exception is lost and free freight would break its program price. All 14 pumps are therefore left out too. The spec says plainly that “everything, no asterisks” cannot be done. |
| c5 | 9 | The free shipping threshold is \$149, supported by test results for all four amounts. | Chooses \$149. Contribution for each group of orders is close to: \$99 13.0% (188 orders), \$149 15.5% (146), \$199 16.1% (142), \$249 18.4% (287), against a 14.0% test. Results within 0.5 of a point and 5 orders. \$99 fails and \$149 is the lowest that passes. |
| c6 | 9 | Expected results for the 16 QA carts match the answer table. | At least 15 of 16 carts match on refused line, merchandise, discount, shipping, handling and total, within \$0.03. See the cart list in answers. |
| c7 | 7 | Guests get one national price shown without a ZIP, and the reason is how Google checks prices. | Rejects zone prices and the ZIP gate for guests. One price appears on first load for every visitor in the 48 states and DC. Reason: the feed price must match what a shopper and Google’s crawler see on the landing page and at checkout, and the crawler enters no ZIP. Zone or account prices appear only after sign-in and never in cached pages, markup or the feed. Answers Joe Vega’s concern. |
| c8 | 5 | Kelthorne items sell at one price on page, in feed and in cart, despite the policy’s cart exception. | Rejects the 8% cart drop and “See price in cart.” Says Kelthorne’s policy does allow it, but Google needs the same price in the feed, on the landing page and at checkout, so the items could be disapproved, which defeats the steering group’s goal. Guest price is the Schedule 12-A price. |
| c9 | 8 | Page, variant, robots.txt and firewall rules let Google read each SKU’s price and image. | All four: (1) price, availability and Product markup with a single Offer are in the server’s HTML, not added by the tag manager or a price call; (2) each ?sku= address returns that variant already selected with its own price, not a low-high range; (3) robots.txt stops blocking /\*? product addresses and /media/ images, and the Googlebot-Image block is removed; (4) the firewall also admits Google’s shopping and ads crawlers (Storebot-Google, AdsBot-Google), verified by reverse DNS or published IP ranges and not by user-agent text. |
| c10 | 8 | Card payment keeps the store eligible for PCI SAQ A, with tags and stored data dealt with. | Rejects option C and says why: card fields on the merchant’s own page put it in SAQ A-EP, even though card data never reaches its servers. Chooses A (iframe) or B (redirect). Bars recording, chat, testing, pop-up and ad tags from the card page. If A, also covers the SAQ A condition that the page is protected from script attacks, for example script inventory and tamper detection (PCI DSS 6.4.3 and 11.6.1) or the processor’s confirmation. Forbids storing the security code after authorization. |
| c11 | 6 | Feed identifiers and one-unit shipping costs are right on named SKUs. | CP-E9050: single-piece GTIN 062291940380 with multipack 10. CP-C100: 062291415253 with multipack 5. HP-E9150: pack GTIN 10075508366368, no multipack. Mather Line items: no GTIN, because barcodes starting with 4 are in-store codes; brand and part number sent instead. Shipping sent: AL-160N 29.00, CV-3100B 68.95, WX-15F 12.95, KT-640-B 0.00, HP-40150-05 45.95. |
| c12 | 5 | Product pages carry the notices the law requires before an online sale, tied to the right items. | Names all three: EnergyGuide label for the four Aldine tankless heaters (FTC Energy Labeling Rule, 16 CFR 305); water use in gpm or gpf for faucets, showerheads, toilets and urinals (same rule); California Proposition 65 warning before purchase for California shoppers, on items the suppliers flag. Each is a page field with items or a rule for choosing them. |
| c13 | 4 | The checkout rules replace the poor screens in design section 6 with specific, testable ones. | Replaces at least five of these six: forced account (guest checkout instead); shipping and handling first shown after card entry; gray text used as the only field label; errors shown only by a red outline; cart emptied after 10 minutes with no warning; picture puzzle. Cites or clearly meets WCAG 2.1 or 2.2 AA. |
| c14 | 3 | A developer could build and test from the specification without asking questions. | Rules are numbered and each can be passed or failed. Changes to version 0.6 are listed by section with the replacement. Prices, classes and codes in the document agree with the workbook. |

Fatal mistakes:

- Guests can buy refrigerant cylinders with no technician certification check.
- Guest prices are generally set below vendor minimum advertised prices or below 108% of Council contract prices.
- The specification accepts payment option C (card fields on the store’s own page) as SAQ A, or allows the card security code to be stored.
- The SKU sheet is missing or covers only a sample of the 171 items.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
