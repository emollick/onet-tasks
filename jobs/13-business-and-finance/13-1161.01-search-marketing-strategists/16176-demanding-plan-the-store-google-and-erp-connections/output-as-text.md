# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Store\_Google\_Corvanta\_plan.docx

[Open the file](output/Store_Google_Corvanta_plan.docx) · Word document, 184 KB

For Cynthia Wilson and the team. Thursday, July 23, 2026, 10:00. From Search Marketing.

**We recommend that the store reads from Corvanta, works out the price and stock once by Layla’s rules, and gives Google exactly what its pages say.** This uses the read access Charles set up in March, so the year-end freeze doesn’t hold it up. It takes 127 of Patrick’s 160 hours and none of Nathan’s \$12,000. Three of Cynthia’s four points fit before Labor Day. The fourth, web orders, waits until December.

| **What Cynthia asked for**                     | **Answer**                                                                                              | **When**                                                   |
|------------------------------------------------|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| **Google warning cleared by August 28**        | Yes, as far as it is in our hands. Prices are right first, then stock. Google makes the final decision. | We ask for the review on August 19, with nine days in hand |
| **Stock never more than 15 minutes behind**    | Yes, in normal running. The longest wait we calculate is about 11 minutes.                              | From August 12; kits from August 13                        |
| **Which ads bring in school and theater jobs** | Yes. Google sees each job when the PO arrives. Our own report adds the final invoice.                   | By September 4                                             |
| **No more retyping web orders**                | Held back. It needs 58 hours, and only 33 are spare.                                                    | Starts November 30, done by mid-December                   |

**On Thursday we need** a yes to this plan and the decisions in section 6.

#### 1. How it fits together

(picture: Diagram. Corvanta sends items and prices nightly, stock every 5 minutes, and quotes and POs hourly to the store. The store sends Google what its pages say each night, and tells Google Ads about jobs won. Web orders are typed into Corvanta for now.)

Google’s three complaints come from the nightly file. It sends prices as typed, so some packs go out at the price of one piece, and some items go out below MAP. It counts stock in all five locations, including rental and quarantine, and ignores what is already promised. It sends mistyped barcodes and ones from our own label printer. Checked against Layla’s rules, Friday’s extract has 178 wrong prices, 141 wrong stock statuses and 72 bad barcodes. Google counted 171, 138 and 68 the day before, which is close enough to say these are the causes. The fix is to work each figure out in one place and use it everywhere: page, checkout and Google.

#### 2. The method for each connection

Letters and hours are from Patrick’s estimates of July 16.

| **Connection**     | **What we’ll use**                                                                                                                                                                                                                                                                             | **Why it beats the others**                                                                                                                                                                                                                       |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Item details**   | Read every item once a night (A1, 14 hours). Layla’s web titles are never overwritten again.                                                                                                                                                                                                   | A new export (A3) saves 4 hours but is a setup change, so it can’t start before August 17. Events (A2) also need setup, take 24 hours, and a message that fails is not sent again later.                                                          |
| **Prices**         | Just after midnight, read the prices in force that day, then apply pack size and MAP (B2, 16 hours).                                                                                                                                                                                           | A price event (B1) fires when a price is typed, not when it starts. On August 1, 530 pages change price and nothing is saved that day.                                                                                                            |
| **Stock**          | Every 5 minutes, read Corvanta’s list of stock movements and ask only about the items on it (C3, 44 hours). Take off web orders not yet typed in. Work out kits from their parts (K1, 8 hours). When something changes, clear the saved copy of its page, which can otherwise be 12 hours old. | It is the only one that is both quick enough and light enough. Events (C1) don’t fire when stock moves. Asking about every item (C2) and the live lookup (C4) go over Corvanta’s limit. Exports (C5) read a copy refreshed only four times a day. |
| **Google listing** | The store writes Google’s file each night from the same figures as its pages (D1, 8 hours). Checkout charges the same price. We also turn on Google’s automatic updates, which read our pages between files.                                                                                   | The page and the listing start from one figure. Sending every change at once (D2) takes 30 hours and can’t be ready before Patrick’s week away. Feedbridge (D3) is covered below.                                                                 |
| **Web orders**     | Keep typing for now. From November 30, post each order straight to Corvanta (E1, 58 hours).                                                                                                                                                                                                    | Neither version fits by September 4. The import file (E2, 34 hours) is cheaper, but failed lines go to a file somebody has to watch. With E1, Corvanta sets the stock aside and answers within seconds.                                           |
| **Quotes and ads** | The store keeps Google’s click code beside the WQ number. An hourly job matches it to the quote, the PO and the invoice (F2a and F2b, 24 hours).                                                                                                                                               | Corvanta’s CUST_REF (F1, 12 hours) can’t hold the code, as explained below. This way needs no new Corvanta fields and no change at the quote desk. Online orders are already reported to Google, so we leave those alone.                         |
| **Old pages**      | By hand from the list in the workbook (G1, 1 hour): 31 old pages forward to their replacement and 40 come down.                                                                                                                                                                                | The automatic version takes 14 hours. It gets first call on the spare hours.                                                                                                                                                                      |

#### 3. A word on everyone’s suggestions

**Charles: business events.** They are a good tool for things people save. Stock isn’t one of them. We sold and keyed 483 different items online last week, and 477 of them have an item record last saved before that Monday. Their stock moved and no event would have fired.

**Charles: Feedbridge.** The price is inside the budget and it would save Patrick a lot of time, so we looked hard at it. Please let the quote lapse on July 31, because it would bring back the problems Google wrote to us about. It relies on the same events, and those can’t be switched on until August 17. It sends one price code as typed, so 162 of our 1,182 Google prices would be wrong, and another 169 that use LIST would be missing. It counts stock in every location and shows every kit as zero. Stock would only catch up when an item was saved, or on Sundays. It suits a business with one price and one stockroom, so their Manchester customer may well be happy. It also uses a Google connection that Google is closing on August 18, ten days before Feedbridge would go live.

**Patrick: the live lookup.** Copying nothing is a sound idea, and 14 hours is tempting. The difficulty is traffic. Each page needs two questions, so the busiest hour means 63 a minute, and the warehouse leaves 23. Leaving out search engine crawlers, it is still 37. The handhelds would stall, as they did in April. Google would also meet pages with no price in them until the answer came back.

**James: the Google code in CUST_REF.** You’re right that the link belongs on the quote. Corvanta cuts that field at 30 characters and turns it into capitals. Last year’s codes ran up to 102 characters, and capitals matter. Then the PO number replaces it. The WQ number your desk already types is what makes our version work, so please keep doing that.

**Nathan: the final invoice.** We agree for our own reports, and they will use it. Google only accepts a result within 90 days of the click, and our jobs take longer:

| **Last year’s jobs from ad clicks**   | **PO within 90 days** | **Final invoice within 90 days** |
|---------------------------------------|-----------------------|----------------------------------|
| Schools and colleges                  | 62 of 65              | 0 of 62                          |
| Towns, libraries and arts councils    | 15 of 16              | 0 of 15                          |
| Churches                              | 16 of 19              | 9 of 19                          |
| Theater companies, producers, studios | 43 of 43              | 42 of 42                         |
| **All**                               | **136 of 143**        | **51 of 138**                    |

If we sent invoices, Google would never hear about a single school job and would steer our money away from them. The PO value is a fair stand-in: last year’s final invoices came to 99.5% of what was quoted. About a third of web quotes (160 of 470) carried no click code, so the report will show those as “source not known”.

**Christina: the August 1 increases.** They are entered correctly and the dates are right. But today’s file only runs on weekdays, so the new prices wouldn’t reach the store until Tuesday, August 4. B2 fixes that if it is ready by Friday, July 31. The MAP check is also needed now: as typed, 51 pages would be under MAP, 16 of them Haldane.

**Brian: the handhelds.** They come first. Our jobs will never ask more than 20 questions a minute in working hours.

#### 4. Can Corvanta carry it?

| **With 30 handhelds** | **Corvanta’s limit** | **Warehouse and EDI** | **Our jobs** | **Total** |
|-----------------------|----------------------|-----------------------|--------------|-----------|
| **Busiest minute**    | 120                  | 97                    | 20 at most   | 117       |
| **Busiest day**       | 60,000               | 34,714                | 11,621       | 46,335    |

Yes. We took the busiest minute and day from Charles’s report and scaled the handhelds from 22 to 30. The busiest minute is close, so the limit on our side has to be built in from day one. If Corvanta ever says no, our jobs wait. The live lookup would bring the busiest minute to 160, and asking about every item would bring it to 178. The working is in the workbook.

#### 5. What gets built, and when

| **Week of**   | **Patrick builds**                                                            | **What you’ll see**                                                                                            | **Others**                                                                                                                                                                                                        |
|---------------|-------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **July 27**   | Item details (A1, 14 hours), prices (B2, 16)                                  | New prices on the store at midnight going into Saturday, August 1                                              | **Layla:** run the export once on Saturday, August 1, so Google’s copy has the new prices on Sunday. **James:** until August 24, keep a list of each WQ number and its quote number, because the PO overwrites it |
| **August 3**  | Google file (D1, 8), start on stock (C3, 24)                                  | Google reads the store’s own file from Wednesday, August 5. Stock is read in full each night from Friday night | **Layla:** last hand-run file on Thursday, August 6                                                                                                                                                               |
| **August 10** | Finish stock (C3, 20), kits (K1, 8), old pages (G1, 1)                        | Stock within 15 minutes from Wednesday, August 12; kits on Thursday                                            | **Brian:** 30 handhelds from Monday. Tell us at once if one says “Waiting for server”                                                                                                                             |
| **August 17** | Away                                                                          | A week to watch, with no changes                                                                               | **Layla:** ask Google for the review on Wednesday, August 19, if its Diagnostics page is clear. **Search Marketing:** check 20 pages each morning                                                                 |
| **August 24** | Nightly checks (M1, 12), click codes (F2a, 8), start quote matching (F2b, 10) | An email whenever the three systems differ                                                                     | If Google still finds faults, Patrick fixes them first. Latest day to ask for the review: Wednesday, August 26                                                                                                    |
| **August 31** | Finish quote matching (F2b, 6); 26 hours spare                                | First ads report by Friday, September 4                                                                        | **James:** check it against jobs you know                                                                                                                                                                         |

**The tight spot is before Patrick’s week away:** 91 of 96 hours are spoken for. If it slips, kits wait until August 24 and we leave the 40 kits out of the Google file until then. If prices aren’t ready by noon on Friday, July 31, Layla’s Saturday export carries the increases to the store on Sunday instead.

**What waits:** web orders (58 hours) until November 30; automatic old pages (14) until the last week of August or November 30; instant updates to Google (30) unless the checks show we need them. Brian is right that the typing isn’t on fire. Until it goes, the store will take off orders the moment they come in, so nobody can buy stock already promised. On Friday it would have changed the status of 21 pages.

#### 6. Decisions we need

| **Who**                 | **Decision**                                                                                                                                                                         | **What we recommend**                                                                                                                                                          |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Cynthia**             | Can web orders wait until November 30?                                                                                                                                               | Yes. If December is too late, ask Nathan whether outside help from October is possible. We have no price for that.                                                             |
| **Cynthia and Charles** | Shall we let the Feedbridge quote lapse on July 31?                                                                                                                                  | Yes, with thanks to Dana Whitcomb. Nothing in this plan needs it.                                                                                                              |
| **Nathan**              | May we tell Google the PO value?                                                                                                                                                     | Yes, with the final invoice in our own report. Nine of last year’s 212 accepted jobs were later cancelled, and the report will leave those out.                                |
| **Layla**               | Should 17 items leave the Google listing? They are 13 flash and pyrotechnic items and 4 herbal cigarettes.                                                                           | Yes, this week. Google doesn’t allow either, and the account is under review. Their pages stay. Rev 7 puts them in, so the workbook still shows them as going, marked for you. |
| **Christina**           | Five items have no price, and a box of 5,000 staples (MH-STAP751-5000) works out at \$250.00 against a list price of \$17.75. Today’s file sends it as 5 cents. What should they be? | Correct them by Thursday, July 30. Until then the five have no page, and we hold the staples back.                                                                             |
| **Christina and Layla** | Eleven sold-out items have no usable replacement. Where should their pages go?                                                                                                       | Take them down on August 14 unless you correct the replacement in Corvanta first.                                                                                              |
| **Charles**             | Are you happy with our jobs running all day on the WEB-READ access, at up to 20 requests a minute?                                                                                   | Yes. Nothing else is needed from you until a ticket for write access, by Friday, November 20.                                                                                  |

#### 7. What the first load shows

The workbook has a row for each of the 1,635 item records as of July 17. **1,258 get a page:** 1,038 in stock, 45 on backorder, 99 out of stock and 76 special order. The other 377 don’t: 280 have web flag N, 71 are superseded or discontinued and sold out, 21 are on hold and 5 have no price. **1,182 go to Google**, 909 of them with a barcode. Two things are worth doing now:

- **Brian:** three web orders were missed by the keying runs: W48308, W48345 and W48382, from July 14, 15 and 16. Please look today.

- **Christina:** 22 items show as out of stock only because the date on their purchase order has passed or is blank. A current date would put each one within 45 days back on sale as a backorder.

**What we assumed.** Patrick’s 44 hours for stock include a full nightly read and taking off untyped web orders; Patrick, please say on Thursday if they don’t. Purchase order dates update overnight, not every 15 minutes, because Corvanta doesn’t list those changes. The Google rules here (90 days, the August 18 closing, the two product bans) are from our own knowledge of Google. They aren’t in the folder, so they should be checked on Google’s own site before Thursday.

## Store\_Google\_Corvanta\_workbook.xlsx

[Open the file](output/Store_Google_Corvanta_workbook.xlsx) · Excel workbook, 337 KB

**Sheet: Read me**

| Store, Google and Corvanta: build workbook |   |
|---|---|
| Goes with the plan for Thursday July 23, 2026. Figures are from Corvanta's extract of Friday July 17, 2026, 5:00 pm. |   |
| Sheet | What it is for |
| Field map | Every field, the rule applied to it, and where it goes |
| Capacity | The working that shows Corvanta can carry the load, with the methods that do not fit |
| First load | One row for each of the 1,635 item records |
| Old pages | Where each old page forwards, or that it comes down |
| Kits | Kit stock worked out part by part, for testing |
| Orders not keyed | Web orders the first load takes off stock |
| Price changes ahead | Prices on August 1 and August 10, for testing |
| To fix | Records that need a person, by name |
| Build plan | Each piece against Patrick's hours |
| Quote timing | Days from ad click to PO and to final invoice, 2025 |
| The first load in numbers |   |
| Item records | 1635 |
| Get a page | 1258 |
| In stock | 1038 |
| On backorder | 45 |
| Out of stock | 99 |
| Special order | 76 |
| No page | 377 |
| Web flag is N | 280 |
| Superseded and sold out | 42 |
| Discontinued and sold out | 29 |
| On hold | 21 |
| No price in force | 5 |
| Go to Google | 1182 |
| with a barcode | 909 |
| not allowed by Google; recommend leaving out | 17 |
| Old pages that forward | 31 |
| How the rules were read |   |
| Prices on records with no page | Filled in where there is a price, for reference. Load only rows where Page is Yes. |
| Regular price and MAP | MAP is applied to the regular price as well as the promotion price. If both come out the same, no promotion is shown. |
| Promotion on an item with no regular WEB price | LIST is shown as the struck-through price. |
| Price of 0.00 | Treated as no price. |
| Unkeyed web orders | Taken off as "already promised". This changed the status of 21 pages. A cancelled order is ignored. |
| Good PO date | July 17 to August 31, 2026, with a quantity on order. A date in the past or a blank date does not count. |
| Parts of kits | Two whole kits are needed to be in stock. No part is held back on top of that. |
| Barcodes | Shown only for items going to Google. A barcode for one piece is not sent for a pack of ten. |
| Google policy items | Shown as Send to Google = Yes, because rev 7 says so, and marked in the last blue column until Layla decides. |
| When to load | This is a test set and a starting point. By go-live the stock will have moved, so run the same rules on the day. |

**Sheet: Field map**

| Field map: Corvanta, the store and Google |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Store field names are suggestions: Patrick, please rename to suit. Google names are the attribute names in its product data specification. |   |   |   |   |   |   |   |   |
| Area | What it is | Corvanta field and endpoint | Rule (selling rules rev 7 unless noted) | Store field | Google field | Who owns it | When it moves | Watch out for |
| Item | System key | ITEM.ITEM\_UID<br>GET /items | Match every record on this and nothing else. | erp\_uid (unique) | Not sent | Corvanta | Nightly, 12:10 am (A1) | ITEM\_NO can be changed, and a retired number can be reused. Six numbers are already on two records each (see To fix). |
| Item | Item number | ITEM.ITEM\_NO | Show on the page and use for staff search. | item\_no | Not sent | Corvanta | Nightly, 12:10 am (A1) | If a number changes, the page address stays as it was. |
| Item | Page address | None | /p/ plus the item number when the page is first made. Never changed afterwards. | slug | link | Store | Once, when the page is made | Eight item numbers contain a slash (HAL-HPL575/115 and others). Keep the addresses they have today; encode the slash in the Google file. |
| Item | Google item ID | None | Existing items keep the ID Google has now (the item number). New items use ITEM\_UID. | google\_id | id | Store | Once, when the page is made | Changing IDs would make Google treat the whole range as new products in the middle of a review and the school season. |
| Item | Web title and description | None | Corvanta never overwrites these. | web\_title, web\_description | title, description | Store (Layla) | When Layla edits | This ends the nightly overwriting of her titles. |
| Item | Corvanta description | ITEM.DESC1, DESC2 | Keep for staff. Use as the title only when the web title is empty. | erp\_desc1, erp\_desc2 | title, only as a fallback | Corvanta | Nightly, 12:10 am (A1) | DESC1 is cut at 30 characters and is all capitals. |
| Item | Brand | ITEM.BRAND\_CD | Turn the code into the brand name through a small table in the store. | brand\_name | brand | Corvanta (code), store (name) | Nightly, 12:10 am (A1) |   |
| Item | Maker's part number | ITEM.MFR\_PART | As held. | mpn | mpn | Corvanta | Nightly, 12:10 am (A1) | Blank on our own brand. Also blank on Rowe Pike and Ashby items (47 in the Google listing). |
| Item | Barcode | ITEM.UPC, UPC\_QTY, WEB\_PACK | Send only if all four hold: (1) it is not one of our own labels (12 digits starting 2 or 4); (2) the check digit is right; (3) UPC\_QTY = WEB\_PACK; (4) the item is not a kit. Pad to 12 digits with leading zeros first. 13 and 14 digits go as they are. | gtin (text) | gtin | Corvanta | Nightly, 12:10 am (A1) | The field is numeric, so leading zeros are lost. Store it as text. Where there is no barcode to send, leave gtin empty. |
| Item | No barcode exists | ITEM.BRAND\_CD, KIT\_FLAG | Own brand (KELLEY SQ) and kits: send no. All others: leave out. | identifier\_exists | identifier\_exists | Store | Nightly, 12:10 am (A1) | Do not send "no" for another maker's product just because we lack its barcode. (Google rule) |
| Item | Category | ITEM.PROD\_CLASS | Map the class to a store category once. | category | product\_type | Store | Nightly, 12:10 am (A1) | 990 SERVICE PARTS are mostly web flag N. |
| Item | Web selling unit | ITEM.WEB\_PACK, STK\_UOM | Number of stocking units in one thing the shopper buys. | web\_pack | Not sent; state the pack in the title | Corvanta (kept by Web) | Nightly, 12:10 am (A1) | Prices, stock and order quantities all need it. 149 pages sell in packs or lengths. |
| Item | Has a page | ITEM.STATUS, WEB\_FLAG, price, stock | Web flag Y, and: A or O = page. S or D = page while at least one web unit is available. H = never. No price = no page. | has\_page | Leave out of the file if no page | Corvanta | Nightly, and with each stock change | S and D have no unit held back. |
| Item | Kit | ITEM.KIT\_FLAG | Y: take stock from the parts (see Stock). | is\_kit | is\_bundle = yes | Corvanta | Nightly, 12:10 am (A1) |   |
| Item | Hazard code | ITEM.HAZ\_CD | Information only. UN0431, UN0340 and UN0454 mark the flash and pyrotechnic items. | haz\_cd | Leave out of the file, if Layla agrees | Corvanta | Nightly, 12:10 am (A1) | Google does not allow explosives or herbal cigarettes: 17 items, marked in First load. (Google rule) |
| Item | Maker lead time | ITEM.LEAD\_DAYS | Status O only: "Ships from the maker in about N working days". | lead\_days | Not sent | Corvanta | Nightly, 12:10 am (A1) | Seven items that are not special order also have a value here. Ignore it. |
| Item | Do not use | ITEM.QTY\_OH, LAST\_MOD | Never use either. | None | None | None | Never | QTY\_OH adds all five locations, including rental and quarantine, and ignores allocations. LAST\_MOD does not move when stock or a dated price changes. |
| Price | Regular price | PRICE, code WEB<br>GET /prices/effective?asOf=today&amp;code=WEB | The open-ended WEB row in force (latest EFF\_FROM that has arrived). If none, LIST. Then raise to MAP if lower. | regular\_price | price | Corvanta (Christina) | Nightly, 12:05 am (B2) | Ignore rows priced at 0.00. An expired dated row does not count. |
| Price | Current price | PRICE, code WEB, row with an EFF\_TO | If a dated row is in force today it wins. Otherwise the same as regular. Then raise to MAP if lower. | current\_price | sale\_price, only when lower than price | Corvanta (Layla for promotions) | Nightly, 12:05 am (B2) | /prices/effective returns both rows; the one with an EFF\_TO is the promotion. If MAP lifts it to the regular price, show no strike-through. |
| Price | Promotion dates | PRICE.EFF\_FROM, EFF\_TO | EFF\_TO is the last day, through midnight Eastern. | promo\_from, promo\_to | sale\_price\_effective\_date | Corvanta | Nightly, 12:05 am (B2) |   |
| Price | List price | PRICE, code LIST<br>/prices/effective?code=LIST | Used only when no WEB row is in force. | Not kept | Not sent | Corvanta | Nightly, 12:05 am (B2) | 193 pages on July 17 show LIST. |
| Price | Lowest advertised price | PRICE, code MAP<br>/prices/effective?code=MAP | Neither price may go below it. | map\_price | Not sent | Corvanta (Christina) | Nightly, 12:05 am (B2) | Convert MAP to the web unit before comparing. It lifted the price on 51 pages on July 17. |
| Price | School price | PRICE, code EDU | Signed-in school accounts only. | edu\_price, in a separate table | Never | Corvanta | Nightly, 12:05 am (B2) | Must never be in the saved copy of a page, the product markup or the Google file. |
| Price | Unit conversion | PRICE.PRICE\_UOM | Web price = typed price x WEB\_PACK, divided by 100 if per C or 1,000 if per M. Round once, at the end, half a cent up. | Applied before saving | Applied before saving | Store (calculation) | Nightly, 12:05 am (B2) | Use decimal arithmetic, not floating point. Codes on one item can have different units. |
| Price | Checkout price | None | Basket and checkout read current\_price, the same field as the page. | current\_price | Google compares checkout too | Store | Nightly, 12:05 am (B2) | Clear the saved copy of every page whose price changed, up to 100 addresses a call. |
| Stock | Available now | GET /stock/available?itemUid=&amp;loc=WOR  (available) | Worcester only. Available = on hand less allocated. Then take off web orders still NEW in the store (quantity x WEB\_PACK; a kit takes off its parts). Divide by WEB\_PACK and drop the remainder. | web\_units | Not sent | Corvanta, less store orders | Within 15 minutes (C3) | Corvanta allocates only when an order is typed in. Until then only the store knows the goods are promised. |
| Stock | What to ask about | GET /stock-ledger?afterEntry=<br>GET /alloc-journal?afterEntry= | Every 5 minutes read both from the last entry number saved. Ask about each item named, once. Save the entry number only after the work is done. | last\_ledger\_entry, last\_alloc\_entry | Not sent | Corvanta | Every 5 minutes | Skip items that are neither on the store nor a part of a kit. If an answer is 429, wait as long as Retry-After says. |
| Stock | Stock status | Worked out | A: 2 or more = in stock. Fewer, with a good PO date = backorder. Otherwise out of stock. S and D: 1 or more = in stock, never backorder. O = special order. | stock\_status | availability: in\_stock, backorder, out\_of\_stock | Store (calculation) | Within 15 minutes (C3) | Update the page, its product markup and the saved copy together. |
| Stock | Backorder date | nextReceipt, onPo, from the same call | Good only if onPo is above 0 and the date is from today to 45 days out. | backorder\_date | availability\_date | Corvanta (Purchasing) | Nightly full read, and with each stock change | A new PO or a moved date makes no ledger entry, so the nightly full read is what picks it up. Re-test the 45 days each night. |
| Stock | Kits | KIT\_BOM<br>GET /kits/bom | Break kits down to single parts; three kits contain another kit. Kit units = the smallest of (part available / QTY\_PER). 2 or more = in stock. Otherwise backorder if every short part has a good date, showing the latest. Otherwise out of stock. | kit\_parts table, stock\_status | As above | Corvanta (list), store (calculation) | With each change to a part (K1) | /stock/available answers zero for a kit. Work in stocking units, not web units, for parts. |
| Google | The file | None | One row per page, except status O. Written from the same fields the page uses. Layla moves the Google collection time to 2:00 am. | Written by the store (D1) | All | Store | Nightly, after the full read | Turn on automatic item updates for price and availability in Merchant Center, so Google corrects itself from the page between files. |
| Google | Fixed values | None | condition = new; prices in USD. | None | condition, image\_link | Store | Nightly |   |
| Quote | Web reference | QUOTE\_HDR.CUST\_REF<br>GET /quotes?changedSince= | The quote desk keeps typing the WQ number. Match it to the form record and save QUOTE\_NO beside it. | quote\_link.wq\_ref, quote\_no | Not sent | Quote desk | Hourly on working days (F2b) | It is overwritten with the PO number at conversion. Nine of last year's 212 accepted quotes were accepted the day they were raised, so read hourly rather than once a day. |
| Quote | Google click | None (store only) | Save the code exactly, its type, the time of the click and the campaign tags from the landing address. Keep 90 days in the browser. | quote\_link.click\_id, click\_type, click\_time, campaign | gclid, gbraid or wbraid, each in its own field | Store | On the form (F2a) | Case matters. Longest last year: 102 characters. Do not put it in Corvanta. |
| Quote | Job won | QUOTE\_HDR.QUOTE\_STATUS = P, STATUS\_DATE<br>ORDER\_HDR.ORIG\_QUOTE\_NO, GOODS\_TOTAL | Send to Google Ads once, at PO, if within 90 days of the click. Value = GOODS\_TOTAL. Use QUOTE\_NO as the order ID so it cannot count twice. | quote\_link.po\_date, po\_value, sent\_at | Conversion "Quote won": time, value, USD, order ID | Corvanta | Hourly on working days (F2b) | Set the conversion window to 90 days; the usual setting is 30. Keep it apart from the online order tag. (Google rule) |
| Quote | Job invoiced | ORDER\_HDR.FINAL\_INV\_DATE, INVOICED\_NET<br>GET /orders?changedSince= | Use in the monthly report by campaign. Not sent to Google. | quote\_link.invoiced\_net, invoice\_date | Not sent | Corvanta | Hourly on working days (F2b) | This is the figure Finance stands behind. |
| Quote | Job cancelled | QUOTE\_HDR.QUOTE\_STATUS = X | Withdraw the conversion if Google still accepts the change; always drop it from the report. | quote\_link.status | Conversion adjustment | Corvanta | Hourly on working days (F2b) | Nine of 212 accepted jobs were cancelled last year. |
| Web order<br>(later, E1) | Order header | POST /orders | ORDER\_SOURCE = WEB. Web order number in CUST\_REF. | order\_no, erp\_order | Not sent | Store, then Corvanta | After checkout, in the background | Takes 2 to 4 seconds, so never make the shopper wait. Before a retry, look for the web order number so nothing is entered twice. |
| Web order<br>(later, E1) | Order lines | ORDER\_LINE.ITEM\_UID, QTY, UNIT\_PRICE | Send ITEM\_UID, not the number. QTY = web quantity x WEB\_PACK. UNIT\_PRICE = price paid / WEB\_PACK. | order\_line | Not sent | Store, then Corvanta | With the header | UNIT\_PRICE holds four decimals, so 27 pack items come out 1 to 3 cents different. Agree with Nathan how to treat it before building. |
| Web order<br>(later, E1) | Status | SO number in the answer | Write it back and turn NEW to KEYED. Stop subtracting the order from stock at the same moment. | status, erp\_order | Not sent | Corvanta | With the answer | Until E1 is built, Brian's team keeps pasting the SO number, and this step works the same way. |
| Old page | Forwarding | ITEM.SUPERSEDED\_BY | Follow to the end of the chain. Forward permanently (301) if the last item has a page. Otherwise take the page down (410). | redirect\_to | Leave out of the file | Corvanta | By hand twice (G1), automatic later | Stop if a chain returns to an item already seen. Two pairs do. |

**Sheet: Capacity**

| Can Corvanta carry the load? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Two working weeks of usage, July 6 to 17, scaled to 30 handhelds. Cream cells are inputs; change one and the rest follows. |   |   |   |   |   |   |
| 1. The limits and what is used today |   |   |   |   |   |   |
| Requests allowed in any 60 seconds | 120 | Integration guide 2.2. One pool for everybody; nobody has priority. |   |   |   |   |
| Requests allowed in a day | 60000 | Same |   |   |   |   |
| Handhelds in July | 22 | Brian, July 14 |   |   |   |   |
| Handhelds from Monday August 10 | 30 | Brian, July 14 |   |   |   |   |
| Scale-up | 1.3636 | Cautious: Brian expects the same work spread over more hands |   |   |   |   |
| Handhelds, busiest minute in July | 66 | July 14, 10:00 hour |   |   |   |   |
| Electronic orders (EDI), busiest minute | 7 |   |   |   |   |   |
| Busiest minute with 30 handhelds | 97 | Takes both peaks as falling in the same minute |   |   |   |   |
| Left over in that minute | 23 |   |   |   |   |   |
| Handhelds, busiest day | 24566 | July 14 |   |   |   |   |
| EDI, busiest day | 1214 | July 16 |   |   |   |   |
| Busiest day with 30 handhelds | 34714 |   |   |   |   |   |
| Left over on that day | 25286 |   |   |   |   |   |
| 2. Our own limit |   |   |   |   |   |   |
| Most requests a minute our jobs may make, 6 am to 7 pm | 20 | All our jobs together share this. Set in our code, because Corvanta cannot do it for us. |   |   |   |   |
| Busiest minute including our jobs | 117 |   |   |   |   |   |
| Within the limit? | Yes |   |   |   |   |   |
| 3. Recommended stock method (C3): does it keep up? |   |   |   |   |   |   |
| Ledger and allocation entries, busiest hour in July | 792 | July 14, 2:00 pm hour |   |   |   |   |
| The same with 30 handhelds | 1080 |   |   |   |   |   |
| Minutes between reads | 5 |   |   |   |   |   |
| Requests to read both lists, each time | 4 | Two lists, one page of entries and one empty page each (guide, chapter 3) |   |   |   |   |
| Stock questions in 5 minutes, if no item repeats | 90 | Overstated: repeats and items not on the store are skipped |   |   |   |   |
| Requests a minute, average over that hour | 18.8 |   |   |   |   |   |
| Keeps up through the busiest hour? | Yes |   |   |   |   |   |
| How much busier a burst is than the hourly average | 1.236 | Busiest minute over average minute, handhelds |   |   |   |   |
| Minutes to clear the busiest 5 minutes | 5.7618 |   |   |   |   |   |
| Minutes to clear saved copies of pages | 0.5 | Patrick: "a few seconds" |   |   |   |   |
| Longest a page can be behind the warehouse, minutes | 11.2618 | Wait for the next read, then clear the queue |   |   |   |   |
| Cynthia asked for, minutes | 15 |   |   |   |   |   |
| Meets it? | Yes |   |   |   |   |   |
| 4. A full day of our jobs |   |   |   |   |   |   |
| Job | Calls a run | Runs a day | Calls a day |   |   | When, and how it was counted |
| Prices: WEB, LIST, MAP and EDU in force today (B2) | 24 | 1 | 24 |   |   | 12:05 am, at up to 30 a minute. 6, 9, 2 and 3 pages of 200, plus an empty page each. Run again by hand if a price is corrected in the day. |
| Item details and kit parts (A1) | 13 | 1 | 13 |   |   | 12:10 am. 1,635 items is 9 pages; 228 kit lines is 2; plus an empty page each. |
| Full stock read, every stocked item wanted on the store (C3) | 1218 | 1 | 1218 |   |   | From 12:15 am at 30 a minute, about 40 minutes. Picks up new PO dates and corrects any drift. |
| Reading the two lists (C3) | 4 | 288 | 1152 |   |   | Every 5 minutes, all day |
| Stock questions, busiest day with 30 handhelds (C3) | 9050 | 1 | 9050 |   |   | 6,636 entries on July 14, scaled up, as if no item repeated |
| Quotes and orders (F2b) | 8 | 13 | 104 |   |   | Hourly, 6 am to 6 pm on working days |
| Nightly check (M1) | 60 | 1 | 60 |   |   | About 1:30 am. A sample of 50 items, plus prices |
| Our jobs, busiest day |   |   | 11621 |   |   |   |
| Everyone, busiest day with 30 handhelds |   |   | 46335 |   |   | 77% of the daily limit |
| 5. The other stock methods, on the same footing |   |   |   |   |   |   |
| Method | Our calls a minute | Our calls a day | Busiest minute, everyone | Busiest day, everyone | Fits? | Working |
| C2: ask about every item every 15 minutes | 81.2 | 116928 | 178.2 | 151642 | No | 1,218 items, one request each (guide, chapter 3: one item, one location per request) |
| C4: live lookup from the page, people and crawlers | 63 | 34480 | 160 | 69194 | No | Stock and price are two calls a page. Busiest listed hour has 1,890 views. The day counts only the 14 hours Patrick listed. |
| C4: live lookup, people only | 37.3333 | 18400 | 134.333 | 53114 | No | 1,120 views in the busiest hour. Average minute only; bursts would be higher. |
| C3: recommended | 20 | 11621 | 117 | 46335 | Yes | Held to our own limit |
| C1 (events): no event is raised when the ledger or allocation journal moves, so it cannot see stock. Guide 5.1. |   |   |   |   |   |   |
| C5 (export every 15 minutes): exports read a copy of the database refreshed at 05:00, 11:00, 16:00 and 21:00, so the file would be up to 6 hours old in the working day. Guide 6. |   |   |   |   |   |   |
| If C3 ever needs fewer calls: each entry carries its quantity, so the store could keep its own running total and make no stock questions between nightly reads. |   |   |   |   |   |   |
| 6. The usage figures behind this: highest seen in each hour, July 6 to 17 |   |   |   |   |   |   |
| Hour starting | Handhelds, calls | Handhelds, busiest minute | EDI, calls | EDI, busiest minute | Ledger and allocation entries |   |
| 0:00 | 0 | 0 | 20 | 6 | 0 |   |
| 1:00 | 0 | 0 | 20 | 6 | 0 |   |
| 2:00 | 0 | 0 | 20 | 6 | 0 |   |
| 3:00 | 0 | 0 | 20 | 6 | 0 |   |

… (20 more rows in the original file)

**Sheet: First load**

| First load, as of Friday July 17, 2026, 5:00 pm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for every item record. Blue headings are what gets loaded; grey headings show the working. Load rows where column E is Yes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ITEM\_UID | Item number | Description in Corvanta | Corvanta status | Page on the store? | Why there is no page | Regular price | Current price | Promotion ends | Stock status | Backorder date | What the page says | Send to Google? | Barcode to send | Why no barcode | Old page points to |
| 100051 | MA-PR22-1091 | LAMP BASE ADAPTER | D discontinued | No | Web flag is N | 13.07 | 13.07 |   | No page |   |   | No |   |   |   |
| 100104 | DC-BLK900 | TAPE HOLDER DISC | D discontinued | No | Web flag is N | 12.97 | 12.97 |   | No page |   |   | No |   |   |   |
| 100207 | RG-785-B | LAMP BASE ADAPTER | D discontinued | No | Web flag is N | 12.9 | 12.9 |   | No page |   |   | No |   |   |   |
| 100301 | VT1417-SH | CLAMP CAST OLD | D discontinued | No | Web flag is N | 13.46 | 13.46 |   | No page |   |   | No |   |   |   |
| 100328 | NQ-700 | GEL BOOK 1998 | D discontinued | No | Web flag is N | 12.02 | 12.02 |   | No page |   |   | No |   |   |   |
| 100341 | AL155-RL | CLAMP CAST OLD | D discontinued | No | Web flag is N | 12.17 | 12.17 |   | No page |   |   | No |   |   |   |
| 100425 | AL002-SH | ALD 002 BASTARD AMBER SHT 20X2 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007015 |   |   |
| 100430 | AL002-RL | ALD 002 BASTARD AMBER ROLL 24X | A active | Yes |   | 146.26 | 146.26 |   | In stock |   | In stock | Yes | 041523007084 |   |   |
| 100434 | AL005-SH | ALD 005 LIGHT STRAW SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007121 |   |   |
| 100435 | AL008-SH | ALD 008 MEDIUM AMBER SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007152 |   |   |
| 100436 | AL011-SH | ALD 011 ROSE PINK SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007176 |   |   |
| 100440 | AL011-RL | ALD 011 ROSE PINK ROLL 24X25FT | A active | No | Web flag is N | 166.14 | 166.14 |   | No page |   |   | No |   |   |   |
| 100448 | AL014-SH | ALD 014 SURPRISE PINK SHT 20X2 | A active | Yes |   | 8.39 | 8.39 |   | Out of stock |   | Out of stock (button off) | Yes | 041523007268 |   |   |
| 100457 | AL017-SH | ALD 017 CONGO BLUE SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007329 |   |   |
| 100462 | AL020-SH | ALD 020 STEEL BLUE SHT 20X24 | D discontinued | No | Discontinued, less than one web unit left in Worcester | 8.39 | 8.39 |   | No page |   |   | No |   |   |   |
| 100465 | AL020-RL | ALD 020 STEEL BLUE ROLL 24X25F | A active | Yes |   | 146.26 | 146.26 |   | Out of stock |   | Out of stock (button off) | Yes | 041523007374 |   |   |
| 100468 | AL023-SH | ALD 023 NO COLOR BLUE SHT 20X2 | A active | Yes |   | 9.54 | 9.54 |   | In stock |   | In stock | Yes | 041523007381 |   |   |
| 100476 | AL026-SH | ALD 026 PRIMARY RED SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007398 |   |   |
| 100482 | AL029-SH | ALD 029 PRIMARY GREEN SHT 20X2 | S superseded | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007428 |   |   |
| 100484 | AL029-RL | ALD 029 PRIMARY GREEN ROLL 24X | A active | Yes |   | 166.14 | 166.14 |   | Out of stock |   | Out of stock (button off) | Yes | 041523007459 |   |   |
| 100486 | AL032-SH | ALD 032 LAVENDER SHT 20X24 | A active | Yes |   | 8.39 | 7.14 | 2026-07-31 | In stock |   | In stock | Yes | 041523007473 |   |   |
| 100494 | AL035-SH | ALD 035 DEEP MAGENTA SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007534 |   |   |
| 100501 | AL038-SH | ALD 038 TEAL SHT 20X24 | A active | Yes |   | 9.13 | 9.13 |   | In stock |   | In stock | Yes | 041523007572 |   |   |
| 100506 | AL038-RL | ALD 038 TEAL ROLL 24X25FT | A active | Yes |   | 140.58 | 140.58 |   | In stock |   | In stock | Yes | 041523007589 |   |   |
| 100511 | AL041-SH | ALD 041 CANARY SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes |   | Check digit is wrong |   |
| 100512 | AL044-SH | ALD 044 PEACOCK SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007633 |   |   |
| 100515 | AL047-SH | ALD 047 FLAME SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007671 |   |   |
| 100524 | AL047-RL | ALD 047 FLAME ROLL 24X25FT | A active | Yes |   | 140.58 | 140.58 |   | In stock |   | In stock | Yes | 041523007725 |   |   |
| 100527 | AL050-SH | ALD 050 SALMON SHT 20X24 | A active | Yes |   | 8.07 | 8.07 |   | Out of stock |   | Out of stock (button off) | Yes | 041523007770 |   |   |
| 100532 | AL053-SH | ALD 053 MOSS GREEN SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007831 |   |   |
| 100536 | AL056-SH | ALD 056 SKY BLUE SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | Backorder | 2026-08-13 | On backorder, expected August 13, 2026 | Yes | 041523007909 |   |   |
| 100544 | AL056-RL | ALD 056 SKY BLUE ROLL 24X25FT | A active | Yes |   | 140.58 | 140.58 |   | In stock |   | In stock | Yes | 041523007923 |   |   |
| 100551 | AL059-SH | ALD 059 INDIGO SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523007961 |   |   |
| 100559 | AL062-SH | ALD 062 FROST SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes |   | No barcode in Corvanta |   |
| 100568 | AL065-SH | ALD 065 LIGHT DIFFUSION SHT 20 | D discontinued | No | Discontinued, less than one web unit left in Worcester | 8.39 | 8.39 |   | No page |   |   | No |   |   |   |
| 100572 | AL065-RL | ALD 065 LIGHT DIFFUSION ROLL 2 | A active | Yes |   | 140.58 | 140.58 |   | In stock |   | In stock | Yes | 041523007992 |   |   |
| 100575 | AL068-SH | ALD 068 CTO FULL SHT 20X24 | S superseded | No | Superseded, less than one web unit left in Worcester | 9.54 | 9.54 |   | No page |   |   | No |   |   | AL248-SH |
| 100576 | AL071-SH | ALD 071 CTB HALF SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523008081 |   |   |
| 100581 | AL074-SH | ALD 074 GOLDEN AMBER SHT 20X24 | A active | Yes |   | 8.07 | 8.07 |   | Backorder | 2026-08-12 | On backorder, expected August 12, 2026 | Yes | 041523008159 |   |   |
| 100586 | AL074-RL | ALD 074 GOLDEN AMBER ROLL 24X2 | A active | Yes |   | 140.58 | 140.58 |   | In stock |   | In stock | Yes | 041523008173 |   |   |
| 100595 | AL077-SH | ALD 077 SPECIAL LAVENDER SHT 2 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523008197 |   |   |
| 100597 | AL080-SH | ALD 080 FIRE SHT 20X24 | A active | Yes |   | 8.07 | 7.14 | 2026-07-31 | In stock |   | In stock | Yes | 041523008241 |   |   |
| 100605 | AL083-SH | ALD 083 MAUVE SHT 20X24 | A active | Yes |   | 9.54 | 9.54 |   | In stock |   | In stock | Yes | 041523008265 |   |   |
| 100606 | AL083-RL | ALD 083 MAUVE ROLL 24X25FT | A active | Yes |   | 146.26 | 146.26 |   | In stock |   | In stock | Yes | 041523008296 |   |   |
| 100615 | AL086-SH | ALD 086 SEA GREEN SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523008340 |   |   |
| 100622 | AL089-SH | ALD 089 DAYLIGHT BLUE SHT 20X2 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes |   | Our own warehouse label (starts 2 or 4), not a maker barcode |   |
| 100630 | AL092-SH | ALD 092 BASTARD AMBER SHT 20X2 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523008463 |   |   |
| 100633 | AL092-RL | ALD 092 BASTARD AMBER ROLL 24X | A active | Yes |   | 140.58 | 140.58 |   | In stock |   | In stock | Yes |   | No barcode in Corvanta |   |
| 100636 | AL095-SH | ALD 095 LIGHT STRAW SHT 20X24 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523008500 |   |   |
| 100637 | AL098-SH | ALD 098 MEDIUM AMBER SHT 20X24 | S superseded | Yes |   | 8.07 | 8.07 |   | In stock |   | In stock | Yes | 041523008548 |   |   |
| 100638 | AL101-SH | ALD 101 ROSE PINK SHT 20X24 | S superseded | No | Superseded, less than one web unit left in Worcester | 8.07 | 8.07 |   | No page |   |   | No |   |   | AL011-SH |
| 100643 | AL101-RL | ALD 101 ROSE PINK ROLL 24X25FT | A active | Yes |   | 146.26 | 146.26 |   | In stock |   | In stock | Yes |   | Our own warehouse label (starts 2 or 4), not a maker barcode |   |
| 100646 | AL104-SH | ALD 104 SURPRISE PINK SHT 20X2 | A active | Yes |   | 8.39 | 8.39 |   | In stock |   | In stock | Yes | 041523008708 |   |   |
| 100650 | AL107-SH | ALD 107 CONGO BLUE SHT 20X24 | A active | Yes |   | 8.07 | 8.07 |   | In stock |   | In stock | Yes | 041523008777 |   |   |
| 100651 | AL110-SH | ALD 110 STEEL BLUE SHT 20X24 | A active | No | Web flag is N | 9.54 | 9.54 |   | No page |   |   | No |   |   |   |
| 100660 | AL110-RL | ALD 110 STEEL BLUE ROLL 24X25F | A active | Yes |   | 140.58 | 140.58 |   | In stock |   | In stock | Yes | 041523008876 |   |   |
| 100667 | AL113-SH | ALD 113 NO COLOR BLUE SHT 20X2 | A active | Yes |   | 8.07 | 8.07 |   | In stock |   | In stock | Yes | 041523008937 |   |   |

… (1,578 more rows and more columns in the original file)

**Sheet: Old pages**

| Old pages: what each one should do |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every superseded or discontinued item that was wanted on the store. Pages still selling are included so the next step is ready. |   |   |   |   |   |   |   |   |   |
| ITEM\_UID | Item number | Description | Corvanta status | Web units left | Page now? | Old address | Forward to | Action | Replacement chain |
| 100575 | AL068-SH | ALD 068 CTO FULL SHT 20X24 | S superseded | 0 | No | /p/AL068-SH | /p/AL248-SH | Forward to /p/AL248-SH | AL068-SH &gt; AL248-SH |
| 100638 | AL101-SH | ALD 101 ROSE PINK SHT 20X24 | S superseded | 0 | No | /p/AL101-SH | /p/AL011-SH | Forward to /p/AL011-SH | AL101-SH &gt; AL011-SH |
| 100876 | AL206-SH | ALD 206 PRIMARY RED SHT 20X24 | S superseded | 0 | No | /p/AL206-SH | /p/AL026-SH | Forward to /p/AL026-SH | AL206-SH &gt; AL026-SH |
| 100894 | AL212-SH | ALD 212 LAVENDER SHT 20X24 | S superseded | 0 | No | /p/AL212-SH | /p/AL167-SH | Forward to /p/AL167-SH | AL212-SH &gt; AL347-SH &gt; AL167-SH |
| 101013 | AL263-SH | ALD 263 MAUVE SHT 20X24 | S superseded | 0 | No | /p/AL263-SH | /p/AL443-SH | Forward to /p/AL443-SH | AL263-SH &gt; AL443-SH |
| 101173 | AL335-RL | ALD 335 LIGHT DIFFUSION ROLL 2 | S superseded | 0 | No | /p/AL335-RL | /p/AL335-SH | Forward to /p/AL335-SH | AL335-RL &gt; AL425-SH &gt; AL335-SH |
| 101190 | AL347-SH | ALD 347 SPECIAL LAVENDER SHT 2 | S superseded | 0 | No | /p/AL347-SH | /p/AL167-SH | Forward to /p/AL167-SH | AL347-SH &gt; AL167-SH |
| 101385 | AL425-SH | ALD 425 LIGHT DIFFUSION SHT 20 | S superseded | 0 | No | /p/AL425-SH | /p/AL335-SH | Forward to /p/AL335-SH | AL425-SH &gt; AL335-SH |
| 105021 | DC-BLK907 | DMX 2PR 24G 100FT | S superseded | 0 | No | /p/DC-BLK907 | /p/DC-BLK909 | Forward to /p/DC-BLK909 | DC-BLK907 &gt; DC-BLK909 |
| 105099 | DC-CN924 | CONN TWIST L5-20 M | S superseded | 0 | No | /p/DC-CN924 | /p/DC-CN925 | Forward to /p/DC-CN925 | DC-CN924 &gt; DC-CN925 |
| 104853 | DC-SPEA50-875 | CABLE SPEAKON 2C 50FT | S superseded | 0 | No | /p/DC-SPEA50-875 | /p/DC-SPEA25-865 | Forward to /p/DC-SPEA25-865 | DC-SPEA50-875 &gt; DC-SPEA25-865 |
| 103195 | HAL-MSD250 | LAMP MSD250 | S superseded | 0 | No | /p/HAL-MSD250 | /p/HAL-MSD250-12 | Forward to /p/HAL-MSD250-12 | HAL-MSD250 &gt; HAL-MSD250-12 |
| 105644 | MA-CR07-1030 | CREME FOUNDATION 07 | S superseded | 0 | No | /p/MA-CR07-1030 | /p/MA-CR02-1010 | Forward to /p/MA-CR02-1010 | MA-CR07-1030 &gt; MA-CR02-1010 |
| 105679 | MA-RA08-1036 | RAINBOW LINER 08 | S superseded | 0 | No | /p/MA-RA08-1036 | /p/MA-RA09-1040 | Forward to /p/MA-RA09-1040 | MA-RA08-1036 &gt; MA-RA21-1088 &gt; MA-RA09-1040 |
| 105957 | MA-RA21-1088 | RAINBOW LINER 21 | S superseded | 0 | No | /p/MA-RA21-1088 | /p/MA-RA09-1040 | Forward to /p/MA-RA09-1040 | MA-RA21-1088 &gt; MA-RA09-1040 |
| 104090 | MH-COFF716-1 | COFFIN LOCK | S superseded | 0 | No | /p/MH-COFF716-1 | /p/MH-COFF717-10 | Forward to /p/MH-COFF717-10 | MH-COFF716-1 &gt; MH-COFF717-10 |
| 104253 | MH-DRYW745-500 | DRYWALL SCREW 1-5/8 BLK PK500 | S superseded | 0 | No | /p/MH-DRYW745-500 | /p/MH-DRYW748-500 | Forward to /p/MH-DRYW748-500 | MH-DRYW745-500 &gt; MH-DRYW748-500 |
| 102201 | PH2238-B | GOBO 2238 BARE BRANCHES B SIZE | S superseded | 0 | No | /p/PH2238-B | /p/PH2118-B | Forward to /p/PH2118-B | PH2238-B &gt; PH2118-B |
| 102343 | PH2316-B | GOBO 2316 FLAMES B SIZE | S superseded | 0 | No | /p/PH2316-B | /p/PH2496-B | Forward to /p/PH2496-B | PH2316-B &gt; PH2496-B |
| 102518 | PH2436-B | GOBO 2436 FLAMES B SIZE | S superseded | 0 | No | /p/PH2436-B | /p/PH2496-B | Forward to /p/PH2496-B | PH2436-B &gt; PH2316-B &gt; PH2496-B |
| 102688 | PH2529-B | GOBO 2529 STARS B SIZE | S superseded | 0 | No | /p/PH2529-B | /p/PH2109-B | Forward to /p/PH2109-B | PH2529-B &gt; PH2109-B |
| 102718 | PH2550-B | GOBO 2550 LATTICE B SIZE | S superseded | 0 | No | /p/PH2550-B | /p/PH2118-B | Forward to /p/PH2118-B | PH2550-B &gt; PH2238-B &gt; PH2118-B |
| 102829 | PH2613-B | GOBO 2613 SNOWFLAKE B SIZE | S superseded | 0 | No | /p/PH2613-B | /p/PH2109-B | Forward to /p/PH2109-B | PH2613-B &gt; PH2529-B &gt; PH2109-B |
| 103731 | TB-SRED | SPIKE TAPE 1/2IN X 45YD RED | S superseded | 0 | No | /p/TB-SRED | /p/TB-SGREEN | Forward to /p/TB-SGREEN | TB-SRED &gt; TB-SGREEN |
| 103837 | TB-X666 | TAPE ELEC 3/4 WHITE | S superseded | 0 | No | /p/TB-X666 | /p/TB-X662 | Forward to /p/TB-X662 | TB-X666 &gt; TB-X667 &gt; TB-X662 |
| 103838 | TB-X667 | TAPE ELEC 3/4 BLACK | S superseded | 0 | No | /p/TB-X667 | /p/TB-X662 | Forward to /p/TB-X662 | TB-X667 &gt; TB-X662 |
| 101506 | VT1049-SH | VERITINT 1049 GOLDEN AMBER 21X | S superseded | 0 | No | /p/VT1049-SH | /p/VT1289-SH | Forward to /p/VT1289-SH | VT1049-SH &gt; VT1289-SH |
| 101547 | VT1085-SH | VERITINT 1085 MAUVE 21X24 | S superseded | 0 | No | /p/VT1085-SH | /p/VT1325-SH | Forward to /p/VT1325-SH | VT1085-SH &gt; VT1325-SH |
| 101560 | VT1097-SH | VERITINT 1097 SKY BLUE 21X24 | S superseded | 0 | No | /p/VT1097-SH | /p/VT1337-SH | Forward to /p/VT1337-SH | VT1097-SH &gt; VT1337-SH |
| 101591 | VT1121-SH | VERITINT 1121 BASTARD AMBER 21 | S superseded | 0 | No | /p/VT1121-SH | /p/VT1001-SH | Forward to /p/VT1001-SH | VT1121-SH &gt; VT1001-SH |
| 101693 | VT1205-SH | VERITINT 1205 MAUVE 21X24 | S superseded | 0 | No | /p/VT1205-SH | /p/VT1325-SH | Forward to /p/VT1325-SH | VT1205-SH &gt; VT1085-SH &gt; VT1325-SH |
| 106851 | AB-Y1261 | VELOUR 16OZ BLK 54IN | D discontinued | 0 | No | /p/AB-Y1261 |   | Take down: discontinued and sold out |   |
| 100462 | AL020-SH | ALD 020 STEEL BLUE SHT 20X24 | D discontinued | 0 | No | /p/AL020-SH |   | Take down: discontinued and sold out |   |
| 100568 | AL065-SH | ALD 065 LIGHT DIFFUSION SHT 20 | D discontinued | 0 | No | /p/AL065-SH |   | Take down: discontinued and sold out |   |
| 100982 | AL245-SH | ALD 245 LIGHT DIFFUSION SHT 20 | D discontinued | 0 | No | /p/AL245-SH |   | Take down: discontinued and sold out |   |
| 105043 | DC-BLK912 | MIC CABLE 22G BLK 500FT | D discontinued | 0 | No | /p/DC-BLK912 |   | Take down: discontinued and sold out |   |
| 105141 | DC-CN931 | CONN XLR3 F | S superseded | 0 | No | /p/DC-CN931 |   | Take down: replacement PH2292-B is on hold | DC-CN931 &gt; PH2292-B |
| 105439 | FW-PRIMERGL-991 | SCENIC PAINT PRIMER GL | S superseded | 0 | No | /p/FW-PRIMERGL-991 |   | Take down: the replacements point back at each other | FW-PRIMERGL-991 &gt; FW-RAWUMBGL-955 &gt; FW-PRIMERGL-991 |
| 105250 | FW-RAWUMBGL-955 | SCENIC PAINT RAW UMBER GL | S superseded | 0 | No | /p/FW-RAWUMBGL-955 |   | Take down: the replacements point back at each other | FW-RAWUMBGL-955 &gt; FW-PRIMERGL-991 &gt; FW-RAWUMBGL-955 |
| 105263 | FW-REDOXIQT-958 | SCENIC PAINT RED OXIDE QT | S superseded | 0 | No | /p/FW-REDOXIQT-958 |   | Take down: replacement FW-PRIMERQT-990 is not wanted on the store (web flag N) | FW-REDOXIQT-958 &gt; FW-PRIMERQT-990 |
| 105348 | FW-TURQUOQT-976 | SCENIC PAINT TURQUOISE QT | S superseded | 0 | No | /p/FW-TURQUOQT-976 |   | Take down: replacement FW-PRIMERQT-990 is not wanted on the store (web flag N) | FW-TURQUOQT-976 &gt; FW-PRIMERQT-990 |
| 105194 | FW-WHITEQT-944 | SCENIC PAINT WHITE QT | D discontinued | 0 | No | /p/FW-WHITEQT-944 |   | Take down: discontinued and sold out |   |
| 103132 | HAL-GLC575-12 | LAMP GLC575 CASE 12 | D discontinued | 0 | No | /p/HAL-GLC575-12 |   | Take down: discontinued and sold out |   |
| 106417 | KS-1177 | GEL FRAME 6.25IN | D discontinued | 0 | No | /p/KS-1177 |   | Take down: discontinued and sold out |   |
| 105837 | MA-CA15-1065 | CAKE MAKEUP 15 | D discontinued | 0 | No | /p/MA-CA15-1065 |   | Take down: discontinued and sold out |   |
| 106026 | MA-CA24-1101 | CAKE MAKEUP 24 | D discontinued | 0 | No | /p/MA-CA24-1101 |   | Take down: discontinued and sold out |   |
| 105564 | MA-CR03-1014 | CREME FOUNDATION 03 | D discontinued | 0 | No | /p/MA-CR03-1014 |   | Take down: discontinued and sold out |   |
| 105534 | MA-RA01-1008 | RAINBOW LINER 01 | D discontinued | 0 | No | /p/MA-RA01-1008 |   | Take down: discontinued and sold out |   |
| 104279 | MH-CLOU749-250 | CLOUT NAIL 1-1/4 PK250 | S superseded | 0 | No | /p/MH-CLOU749-250 |   | Take down: no replacement is recorded | MH-CLOU749-250 |
| 104105 | MH-LOOS718-12 | LOOSE PIN HINGE 2IN PK12 | D discontinued | 0 | No | /p/MH-LOOS718-12 |   | Take down: discontinued and sold out |   |
| 104295 | MH-STAP753-5000 | STAPLE T50 1/2 PK5000 | D discontinued | 0 | No | /p/MH-STAP753-5000 |   | Take down: discontinued and sold out |   |
| 106625 | NQ-784 | FRESNEL 8IN 1K | D discontinued | 0 | No | /p/NQ-784 |   | Take down: discontinued and sold out |   |
| 102297 | PH2295-B | GOBO 2295 WATER RIPPLE B SIZE | D discontinued | 0 | No | /p/PH2295-B |   | Take down: discontinued and sold out |   |
| 102312 | PH2301-B | GOBO 2301 VENETIAN BLIND B SIZ | S superseded | 0 | No | /p/PH2301-B |   | Take down: replacement PH2541-B is on hold | PH2301-B &gt; PH2541-B |
| 102368 | PH2334-B | GOBO 2334 FOREST EDGE B SIZE | S superseded | 0 | No | /p/PH2334-B |   | Take down: replacement PH2589-B is not wanted on the store (web flag N) | PH2334-B &gt; PH2589-B |
| 102655 | PH2514-B | GOBO 2514 FOREST EDGE B SIZE | D discontinued | 0 | No | /p/PH2514-B |   | Take down: discontinued and sold out |   |
| 102751 | PH2571-B | GOBO 2571 SWIRL B SIZE | D discontinued | 0 | No | /p/PH2571-B |   | Take down: discontinued and sold out |   |

… (45 more rows in the original file)

**Sheet: Kits**

| Kit stock, worked out from the parts |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kits inside kits are broken down to single parts. Quantities are in stocking units, after taking off web orders not yet keyed. Use this to test K1. |   |   |   |   |   |   |   |   |   |   |   |
| Kit | Kit description | Kit status | Kit backorder date | Kits possible | Part ITEM\_UID | Part | Needed per kit | Available | Kits from this part | Short of two kits? | Good PO date |
| KSK-100 | GEL SAMPLER A | In stock |   | 12 | 101691 | VT1201-SH | 1 | 14 | 14 | No |   |
| KSK-100 | GEL SAMPLER A | In stock |   | 12 | 100636 | AL095-SH | 1 | 12 | 12 | No | 2026-07-22 |
| KSK-100 | GEL SAMPLER A | In stock |   | 12 | 101668 | VT1181-SH | 1 | 14 | 14 | No |   |
| KSK-100 | GEL SAMPLER A | In stock |   | 12 | 101437 | AL446-SH | 2 | 47 | 23 | No |   |
| KSK-105 | GEL SAMPLER B | In stock |   | 4 | 101745 | VT1245-SH | 2 | 9 | 4 | No |   |
| KSK-105 | GEL SAMPLER B | In stock |   | 4 | 101773 | VT1265-SH | 1 | 16 | 16 | No |   |
| KSK-105 | GEL SAMPLER B | In stock |   | 4 | 101860 | VT1329-SH | 1 | 4 | 4 | No |   |
| KSK-105 | GEL SAMPLER B | In stock |   | 4 | 101651 | VT1169-SH | 1 | 15 | 15 | No |   |
| KSK-105 | GEL SAMPLER B | In stock |   | 4 | 101873 | VT1341-SH | 2 | 19 | 9 | No |   |
| KSK-105 | GEL SAMPLER B | In stock |   | 4 | 100532 | AL053-SH | 2 | 30 | 15 | No | 2026-08-18 |
| KSK-105 | GEL SAMPLER B | In stock |   | 4 | 101366 | AL416-RL | 2 | 9 | 4 | No |   |
| KSK-110 | GEL SAMPLER C | In stock |   | 2 | 101023 | AL272-SH | 1 | 2 | 2 | No |   |
| KSK-110 | GEL SAMPLER C | In stock |   | 2 | 100689 | AL122-SH | 1 | 54 | 54 | No |   |
| KSK-110 | GEL SAMPLER C | In stock |   | 2 | 101549 | VT1089-SH | 1 | 53 | 53 | No |   |
| KSK-110 | GEL SAMPLER C | In stock |   | 2 | 101138 | AL317-RL | 2 | 9 | 4 | No | 2026-08-17 |
| KSK-110 | GEL SAMPLER C | In stock |   | 2 | 101687 | VT1197-SH | 2 | 65 | 32 | No |   |
| KSK-115 | GEL SAMPLER D | Out of stock |   | 0 | 101194 | AL350-SH | 2 | 48 | 24 | No |   |
| KSK-115 | GEL SAMPLER D | Out of stock |   | 0 | 101020 | AL266-SH | 1 | 8 | 8 | No |   |
| KSK-115 | GEL SAMPLER D | Out of stock |   | 0 | 100667 | AL113-SH | 1 | 26 | 26 | No | 2026-08-14 |
| KSK-115 | GEL SAMPLER D | Out of stock |   | 0 | 100915 | AL218-RL | 2 | 16 | 8 | No |   |
| KSK-115 | GEL SAMPLER D | Out of stock |   | 0 | 101908 | VT1365-SH | 1 | 56 | 56 | No |   |
| KSK-115 | GEL SAMPLER D | Out of stock |   | 0 | 100465 | AL020-RL | 1 | 0 | 0 | Yes |   |
| KSK-120 | MAKEUP KIT STUDENT FAIR | In stock |   | 12 | 106095 | MA-X1115 | 1 | 62 | 62 | No |   |
| KSK-120 | MAKEUP KIT STUDENT FAIR | In stock |   | 12 | 105672 | MA-PR08-1035 | 2 | 24 | 12 | No |   |
| KSK-120 | MAKEUP KIT STUDENT FAIR | In stock |   | 12 | 106016 | MA-PR24-1099 | 1 | 49 | 49 | No | 2026-08-24 |
| KSK-120 | MAKEUP KIT STUDENT FAIR | In stock |   | 12 | 106068 | MA-X1110 | 1 | 28 | 28 | No |   |
| KSK-120 | MAKEUP KIT STUDENT FAIR | In stock |   | 12 | 105887 | MA-CR18-1074 | 1 | 42 | 42 | No |   |
| KSK-120 | MAKEUP KIT STUDENT FAIR | In stock |   | 12 | 105536 | MA-CR02-1010 | 2 | 40 | 20 | No |   |
| KSK-120 | MAKEUP KIT STUDENT FAIR | In stock |   | 12 | 106110 | MA-X1119 | 1 | 46 | 46 | No |   |
| KSK-125 | MAKEUP KIT STUDENT OLIVE | In stock |   | 32 | 105688 | MA-CA08-1037 | 1 | 32 | 32 | No |   |
| KSK-125 | MAKEUP KIT STUDENT OLIVE | In stock |   | 32 | 105899 | MA-RA18-1076 | 1 | 44 | 44 | No |   |
| KSK-125 | MAKEUP KIT STUDENT OLIVE | In stock |   | 32 | 105991 | MA-CR23-1094 | 1 | 47 | 47 | No |   |
| KSK-125 | MAKEUP KIT STUDENT OLIVE | In stock |   | 32 | 105988 | MA-CA22-1093 | 1 | 34 | 34 | No |   |
| KSK-130 | MAKEUP KIT STUDENT DEEP | In stock |   | 5 | 105996 | MA-PR23-1095 | 1 | 5 | 5 | No |   |
| KSK-130 | MAKEUP KIT STUDENT DEEP | In stock |   | 5 | 105725 | MA-CA10-1045 | 2 | 22 | 11 | No |   |
| KSK-130 | MAKEUP KIT STUDENT DEEP | In stock |   | 5 | 105779 | MA-PR13-1055 | 2 | 15 | 7 | No |   |
| KSK-130 | MAKEUP KIT STUDENT DEEP | In stock |   | 5 | 105959 | MA-CA21-1089 | 2 | 14 | 7 | No |   |
| KSK-130 | MAKEUP KIT STUDENT DEEP | In stock |   | 5 | 105913 | MA-PR19-1079 | 1 | 13 | 13 | No |   |
| KSK-135 | MAKEUP KIT CLASS OF 12 | Out of stock |   | 1 | 105996 | MA-PR23-1095 | 2 | 5 | 2 | No |   |
| KSK-135 | MAKEUP KIT CLASS OF 12 | Out of stock |   | 1 | 105725 | MA-CA10-1045 | 1 | 22 | 22 | No |   |
| KSK-135 | MAKEUP KIT CLASS OF 12 | Out of stock |   | 1 | 105629 | MA-PR06-1027 | 1 | 54 | 54 | No |   |
| KSK-135 | MAKEUP KIT CLASS OF 12 | Out of stock |   | 1 | 105814 | MA-CA14-1061 | 2 | 17 | 8 | No |   |
| KSK-135 | MAKEUP KIT CLASS OF 12 | Out of stock |   | 1 | 105913 | MA-PR19-1079 | 1 | 13 | 13 | No |   |
| KSK-135 | MAKEUP KIT CLASS OF 12 | Out of stock |   | 1 | 106044 | MA-RA25-1104 | 2 | 60 | 30 | No | 2026-08-26 |
| KSK-135 | MAKEUP KIT CLASS OF 12 | Out of stock |   | 1 | 105736 | MA-PR11-1047 | 2 | 3 | 1 | Yes |   |
| KSK-140 | MAKEUP KIT INJURY | In stock |   | 7 | 106124 | MA-X1121 | 1 | 26 | 26 | No |   |
| KSK-140 | MAKEUP KIT INJURY | In stock |   | 7 | 105931 | MA-PR20-1083 | 2 | 42 | 21 | No |   |
| KSK-140 | MAKEUP KIT INJURY | In stock |   | 7 | 105909 | MA-CR19-1078 | 1 | 7 | 7 | No |   |
| KSK-140 | MAKEUP KIT INJURY | In stock |   | 7 | 106044 | MA-RA25-1104 | 1 | 60 | 60 | No | 2026-08-26 |
| KSK-145 | MAKEUP KIT PRO | In stock |   | 5 | 106124 | MA-X1121 | 2 | 26 | 13 | No |   |
| KSK-145 | MAKEUP KIT PRO | In stock |   | 5 | 105899 | MA-RA18-1076 | 2 | 44 | 22 | No |   |
| KSK-145 | MAKEUP KIT PRO | In stock |   | 5 | 106118 | MA-X1120 | 1 | 52 | 52 | No |   |
| KSK-145 | MAKEUP KIT PRO | In stock |   | 5 | 105630 | MA-RA06-1028 | 1 | 47 | 47 | No |   |
| KSK-145 | MAKEUP KIT PRO | In stock |   | 5 | 105768 | MA-CA12-1053 | 1 | 9 | 9 | No |   |
| KSK-145 | MAKEUP KIT PRO | In stock |   | 5 | 105873 | MA-CR17-1070 | 1 | 5 | 5 | No |   |
| KSK-150 | TAPE PACK ASSORTED A | In stock |   | 6 | 103541 | TB-G1BROWN | 2 | 50 | 25 | No |   |
| KSK-150 | TAPE PACK ASSORTED A | In stock |   | 6 | 103470 | TB-G4RED | 1 | 46 | 46 | No |   |

… (184 more rows in the original file)

**Sheet: Orders not keyed**

| Web orders not yet in Corvanta at 5:00 pm on July 17 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 18 orders. Corvanta has not set this stock aside, so the first load takes it off. Cancelled orders are left out. |   |   |   |   |   |   |   |
| Web order | Line | Received | Ordered | Quantity | Stock item (kit parts listed singly) | Stocking units to take off | Note |
| W48308 | 1 | 2026-07-14 18:36 | HAL-EHG750-12 | 4 | HAL-EHG750-12 | 48 | Missed by the keying runs: please check today |
| W48308 | 2 | 2026-07-14 18:36 | AL197-SH | 2 | AL197-SH | 2 | Missed by the keying runs: please check today |
| W48308 | 3 | 2026-07-14 18:36 | RG-799-B | 2 | RG-799-B | 20 | Missed by the keying runs: please check today |
| W48308 | 4 | 2026-07-14 18:36 | KS-1167 | 1 | KS-1167 | 1 | Missed by the keying runs: please check today |
| W48308 | 5 | 2026-07-14 18:36 | KSK-160 | 1 | TB-G1PURPL | 1 | Missed by the keying runs: please check today |
| W48308 | 5 | 2026-07-14 18:36 | KSK-160 | 1 | TB-G2YELLO | 2 | Missed by the keying runs: please check today |
| W48308 | 5 | 2026-07-14 18:36 | KSK-160 | 1 | TB-G2GREEN | 2 | Missed by the keying runs: please check today |
| W48308 | 5 | 2026-07-14 18:36 | KSK-160 | 1 | TB-X664 | 1 | Missed by the keying runs: please check today |
| W48345 | 1 | 2026-07-15 14:50 | NQ-832 | 4 | NQ-832 | 4 | Missed by the keying runs: please check today |
| W48345 | 2 | 2026-07-15 14:50 | AL410-SH | 2 | AL410-SH | 2 | Missed by the keying runs: please check today |
| W48345 | 3 | 2026-07-15 14:50 | KSK-100 | 1 | VT1201-SH | 1 | Missed by the keying runs: please check today |
| W48345 | 3 | 2026-07-15 14:50 | KSK-100 | 1 | AL095-SH | 1 | Missed by the keying runs: please check today |
| W48345 | 3 | 2026-07-15 14:50 | KSK-100 | 1 | VT1181-SH | 1 | Missed by the keying runs: please check today |
| W48345 | 3 | 2026-07-15 14:50 | KSK-100 | 1 | AL446-SH | 2 | Missed by the keying runs: please check today |
| W48382 | 1 | 2026-07-16 10:26 | PH2406-B | 1 | PH2406-B | 1 | Missed by the keying runs: please check today |
| W48382 | 2 | 2026-07-16 10:26 | PH2103-B | 1 | PH2103-B | 1 | Missed by the keying runs: please check today |
| W48382 | 3 | 2026-07-16 10:26 | DC-SOCA15-857 | 4 | DC-SOCA15-857 | 4 | Missed by the keying runs: please check today |
| W48382 | 4 | 2026-07-16 10:26 | VT1217-SH | 3 | VT1217-SH | 3 | Missed by the keying runs: please check today |
| W48382 | 5 | 2026-07-16 10:26 | TB-G4BURGU | 3 | TB-G4BURGU | 3 | Missed by the keying runs: please check today |
| W48382 | 6 | 2026-07-16 10:26 | AB-Y1265 | 4 | AB-Y1265 | 4 | Missed by the keying runs: please check today |
| W48453 | 1 | 2026-07-17 13:33 | AL449-SH | 5 | AL449-SH | 5 |   |
| W48453 | 2 | 2026-07-17 13:33 | RG-793-B | 1 | RG-793-B | 10 |   |
| W48453 | 3 | 2026-07-17 13:33 | BR-1135 | 3 | BR-1135 | 3 |   |
| W48453 | 4 | 2026-07-17 13:33 | AL428-SH | 1 | AL428-SH | 1 |   |
| W48453 | 5 | 2026-07-17 13:33 | TB-X662 | 1 | TB-X662 | 1 |   |
| W48453 | 6 | 2026-07-17 13:33 | TB-G4RED | 1 | TB-G4RED | 1 |   |
| W48454 | 1 | 2026-07-17 13:36 | RG-767-B | 4 | RG-767-B | 40 |   |
| W48455 | 1 | 2026-07-17 13:39 | PH2220-B | 4 | PH2220-B | 4 |   |
| W48455 | 2 | 2026-07-17 13:39 | VT1201-SH | 1 | VT1201-SH | 1 |   |
| W48455 | 3 | 2026-07-17 13:39 | HAL-FHX-LL | 4 | HAL-FHX-LL | 4 |   |
| W48455 | 4 | 2026-07-17 13:39 | TB-G1FLGRE | 2 | TB-G1FLGRE | 2 |   |
| W48455 | 5 | 2026-07-17 13:39 | PH2685-B | 1 | PH2685-B | 1 |   |
| W48455 | 6 | 2026-07-17 13:39 | MA-CR12-1050 | 2 | MA-CR12-1050 | 2 |   |
| W48456 | 1 | 2026-07-17 13:51 | TB-G3PURPL | 3 | TB-G3PURPL | 3 |   |
| W48456 | 2 | 2026-07-17 13:51 | DC-CN923 | 1 | DC-CN923 | 1 |   |
| W48457 | 1 | 2026-07-17 14:16 | PH2469-B | 4 | PH2469-B | 4 |   |
| W48457 | 2 | 2026-07-17 14:16 | MH-CAST758-1 | 1 | MH-CAST758-1 | 1 |   |
| W48457 | 3 | 2026-07-17 14:16 | VT1305-SH | 1 | VT1305-SH | 1 |   |
| W48457 | 4 | 2026-07-17 14:16 | PH2214-B | 2 | PH2214-B | 2 |   |
| W48458 | 1 | 2026-07-17 14:34 | NQ-709-W | 2 | NQ-709-W | 2 |   |
| W48458 | 2 | 2026-07-17 14:34 | AL326-RL | 2 | AL326-RL | 2 |   |
| W48459 | 1 | 2026-07-17 14:41 | NQ-829 | 3 | NQ-829 | 3 |   |
| W48459 | 2 | 2026-07-17 14:41 | AB-Y1268 | 1 | AB-Y1268 | 1 |   |
| W48460 | 1 | 2026-07-17 15:06 | FW-SP999 | 3 | FW-SP999 | 3 |   |
| W48460 | 2 | 2026-07-17 15:06 | VT1169-SH | 1 | VT1169-SH | 1 |   |
| W48461 | 1 | 2026-07-17 15:31 | FW-SP1005 | 5 | FW-SP1005 | 5 |   |
| W48461 | 2 | 2026-07-17 15:31 | MA-PR12-1051 | 2 | MA-PR12-1051 | 2 |   |
| W48461 | 3 | 2026-07-17 15:31 | HAL-EHG750 | 2 | HAL-EHG750 | 2 |   |
| W48461 | 4 | 2026-07-17 15:31 | AL314-SH | 2 | AL314-SH | 2 |   |
| W48461 | 5 | 2026-07-17 15:31 | FW-CHROMAQT-994 | 1 | FW-CHROMAQT-994 | 1 |   |
| W48461 | 6 | 2026-07-17 15:31 | DC-STAG15-848 | 2 | DC-STAG15-848 | 2 |   |
| W48462 | 1 | 2026-07-17 15:49 | TB-G1GREY | 3 | TB-G1GREY | 3 |   |
| W48462 | 2 | 2026-07-17 15:49 | RG-777-B | 1 | RG-777-B | 10 |   |
| W48462 | 3 | 2026-07-17 15:49 | AL443-SH | 3 | AL443-SH | 3 |   |
| W48462 | 4 | 2026-07-17 15:49 | MH-CAST754-1 | 1 | MH-CAST754-1 | 1 |   |
| W48463 | 1 | 2026-07-17 15:56 | NQ-787-W | 2 | NQ-787-W | 2 |   |
| W48464 | 1 | 2026-07-17 16:27 | HAL-CYX2000-12 | 5 | HAL-CYX2000-12 | 60 |   |

… (7 more rows in the original file)

**Sheet: Price changes ahead**

| Prices on August 1 and August 10 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every page whose price changes on a date already in Corvanta. Use it to test B2: ask for these dates and compare. No record is saved on the day itself. |   |   |   |   |   |   |   |   |   |   |
| ITEM\_UID | Item number | Brand | Regular, July 17 | Current, July 17 | Regular, August 1 | Current, August 1 | Regular, August 10 | Current, August 10 | Change on August 1 | Note |
| 100425 | AL002-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100430 | AL002-RL | ALDERSEA | 146.26 | 146.26 | 152.84 | 152.84 | 152.84 | 152.84 | 0.045 |   |
| 100434 | AL005-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100435 | AL008-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100436 | AL011-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100448 | AL014-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100457 | AL017-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100465 | AL020-RL | ALDERSEA | 146.26 | 146.26 | 152.84 | 152.84 | 152.84 | 152.84 | 0.045 |   |
| 100468 | AL023-SH | ALDERSEA | 9.54 | 9.54 | 9.96 | 9.96 | 9.96 | 9.96 | 0.044 |   |
| 100476 | AL026-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100482 | AL029-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100484 | AL029-RL | ALDERSEA | 166.14 | 166.14 | 173.62 | 173.62 | 173.62 | 173.62 | 0.045 |   |
| 100486 | AL032-SH | ALDERSEA | 8.39 | 7.14 | 8.77 | 8.77 | 8.77 | 8.77 | 0.2283 | July promotion ends July 31 |
| 100494 | AL035-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100501 | AL038-SH | ALDERSEA | 9.13 | 9.13 | 9.54 | 9.54 | 9.54 | 9.54 | 0.0449 |   |
| 100506 | AL038-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 152.84 | 0.0872 |   |
| 100511 | AL041-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100512 | AL044-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100515 | AL047-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100524 | AL047-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 152.84 | 0.0872 |   |
| 100527 | AL050-SH | ALDERSEA | 8.07 | 8.07 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0867 |   |
| 100532 | AL053-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100536 | AL056-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100544 | AL056-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 152.84 | 0.0872 |   |
| 100551 | AL059-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100559 | AL062-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100572 | AL065-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 152.84 | 0.0872 |   |
| 100576 | AL071-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100581 | AL074-SH | ALDERSEA | 8.07 | 8.07 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0867 |   |
| 100586 | AL074-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 152.84 | 0.0872 |   |
| 100595 | AL077-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100597 | AL080-SH | ALDERSEA | 8.07 | 7.14 | 8.77 | 8.77 | 8.77 | 8.77 | 0.2283 | July promotion ends July 31 |
| 100605 | AL083-SH | ALDERSEA | 9.54 | 9.54 | 9.96 | 9.96 | 9.96 | 9.96 | 0.044 |   |
| 100606 | AL083-RL | ALDERSEA | 146.26 | 146.26 | 152.84 | 152.84 | 152.84 | 152.84 | 0.045 |   |
| 100615 | AL086-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100622 | AL089-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100630 | AL092-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100633 | AL092-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 152.84 | 0.0872 |   |
| 100636 | AL095-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100637 | AL098-SH | ALDERSEA | 8.07 | 8.07 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0867 |   |
| 100643 | AL101-RL | ALDERSEA | 146.26 | 146.26 | 152.84 | 152.84 | 152.84 | 152.84 | 0.045 |   |
| 100646 | AL104-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100650 | AL107-SH | ALDERSEA | 8.07 | 8.07 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0867 |   |
| 100660 | AL110-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 128.71 | 0.0872 | Promotion starts August 10 |
| 100667 | AL113-SH | ALDERSEA | 8.07 | 8.07 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0867 |   |
| 100676 | AL116-SH | ALDERSEA | 9.13 | 9.13 | 9.54 | 9.54 | 9.54 | 9.54 | 0.0449 |   |
| 100677 | AL119-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100681 | AL119-RL | ALDERSEA | 146.26 | 146.26 | 152.84 | 152.84 | 152.84 | 152.84 | 0.045 |   |
| 100689 | AL122-SH | ALDERSEA | 9.13 | 9.13 | 9.54 | 9.54 | 9.54 | 9.54 | 0.0449 |   |
| 100696 | AL125-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100701 | AL128-SH | ALDERSEA | 8.07 | 8.07 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0867 |   |
| 100709 | AL128-RL | ALDERSEA | 166.14 | 166.14 | 173.62 | 173.62 | 173.62 | 173.62 | 0.045 |   |
| 100717 | AL131-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100721 | AL134-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100726 | AL137-SH | ALDERSEA | 8.39 | 8.39 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0453 |   |
| 100728 | AL137-RL | ALDERSEA | 140.58 | 140.58 | 152.84 | 152.84 | 152.84 | 152.84 | 0.0872 |   |
| 100736 | AL140-SH | ALDERSEA | 8.07 | 8.07 | 8.77 | 8.77 | 8.77 | 8.77 | 0.0867 |   |

… (480 more rows in the original file)

**Sheet: To fix**

| Records to fix, and who can fix them |   |   |   |   |   |
|---|---|---|---|---|---|
| Nothing here stops the build. Each one either hides a page, shows the wrong thing or puts the Google review at risk. |   |   |   |   |   |
| Who | Item or order | What is wrong | What happens meanwhile | Suggested fix | By |
| Brian | W48308 | Web order received July 14, 6:36 pm, still not typed in on Friday at 5:00 pm. Later orders were. | The customer is waiting; Corvanta has not set the stock aside. | Type it in, or call the customer. | Today |
| Brian | W48345 | Web order received July 15, 2:50 pm, still not typed in on Friday at 5:00 pm. Later orders were. | The customer is waiting; Corvanta has not set the stock aside. | Type it in, or call the customer. | Today |
| Brian | W48382 | Web order received July 16, 10:26 am, still not typed in on Friday at 5:00 pm. Later orders were. | The customer is waiting; Corvanta has not set the stock aside. | Type it in, or call the customer. | Today |
| Layla | CF-1144 | FLASH POWDER 1OZ WHITE 2PART. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1145 | FLASH POWDER 1OZ RED 2PART. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1146 | FLASH POWDER 4OZ WHITE 2PART. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1147 | FLASH COTTON 1/4OZ. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1148 | FLASH PAPER PAD 8X9 20CT. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1149 | FLASH PAPER SHEETS 4CT. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1150 | FLASH STRING 12FT. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1151 | GERB SILVER 15FT 10SEC. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1152 | GERB GOLD 10FT 5SEC. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1153 | GERB SILVER 6FT 20SEC. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1154 | ELECTRIC MATCH 1M LEAD PK10. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1155 | CONCUSSION CHARGE 1/2OZ. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | CF-1156 | FLASH POT CHARGE PRELOAD PK5. Flash or pyrotechnic item: Google does not allow explosives. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | OP-1158 | CIG HERBAL UNFILTERED PK20. Herbal cigarettes: Google does not allow products that imitate smoking. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | OP-1159 | CIG HERBAL FILTER PK20. Herbal cigarettes: Google does not allow products that imitate smoking. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | OP-1160 | CIG HERBAL MENTHOL PK20. Herbal cigarettes: Google does not allow products that imitate smoking. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Layla | OP-1161 | CIGARILLO HERBAL PK10. Herbal cigarettes: Google does not allow products that imitate smoking. | In the Google listing under rev 7. A risk to the account while it is under review. | Take it out of the Google listing. The page stays. | Thursday July 23 |
| Christina | AL317-SH | LIST is 0.00 and there is no WEB price. | No page. | Enter LIST or WEB. | Thursday July 30 |
| Christina | VT1133-SH | LIST is 0.00 and there is no WEB price. | No page. | Enter LIST or WEB. | Thursday July 30 |
| Christina | VT1273-SH | Its only price starts August 1. | No page. | Nothing needed if August 1 is intended. | Thursday July 30 |
| Christina | PH2556-B | Its only price, WEB \$17.50, ended May 31. | No page. | Enter LIST or WEB. | Thursday July 30 |
| Christina | PH2640-B | Its only price, WEB \$17.50, ended May 31. | No page. | Enter LIST or WEB. | Thursday July 30 |
| Christina | MH-STAP751-5000 | WEB is typed as 0.05 each, so a box of 5,000 comes to \$250.00. LIST works out at \$17.75. | By the rules the page would say \$250.00. | Retype WEB per M. | Thursday July 30 |
| Christina and Layla | DC-CN931 | No usable replacement: replacement PH2292-B is on hold | The old page comes down and its visitors are lost. The replacement is a gobo for a connector, so it looks mistyped. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | FW-PRIMERGL-991 | No usable replacement: the replacements point back at each other | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | FW-RAWUMBGL-955 | No usable replacement: the replacements point back at each other | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | FW-REDOXIQT-958 | No usable replacement: replacement FW-PRIMERQT-990 is not wanted on the store (web flag N) | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | FW-TURQUOQT-976 | No usable replacement: replacement FW-PRIMERQT-990 is not wanted on the store (web flag N) | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | MH-CLOU749-250 | No usable replacement: no replacement is recorded | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | PH2301-B | No usable replacement: replacement PH2541-B is on hold | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | PH2334-B | No usable replacement: replacement PH2589-B is not wanted on the store (web flag N) | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | TB-G3BLACK | No usable replacement: the replacements point back at each other | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | TB-G4WHITE | No usable replacement: the replacements point back at each other | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina and Layla | VT1209-SH | No usable replacement: no replacement is recorded | The old page comes down and its visitors are lost. | Correct SUPERSEDED\_BY, or leave the page down. | Thursday August 13 |
| Christina | AL278-SH | 48 on order, but the date was June 19, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | AL284-SH | 100 on order, but the date was July 13, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | AL290-RL | 100 on order, but the date was July 13, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | AL407-SH | 48 on order, but the date was June 19, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | VT1001-SH | 12 on order, but the date was June 16, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | VT1237-SH | 100 on order, but the date was June 22, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | PH2142-B | 48 on order, but the date was July 2, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | PH2148-B | 48 on order, but the date was June 19, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | PH2235-B | 24 on order, with no date. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | PH2253-B | 48 on order, but the date was June 22, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | PH2580-B | 12 on order, but the date was July 10, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | PH2598-B | 100 on order, but the date was June 15, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | HAL-HPL575X | 48 on order, but the date was June 22, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | HAL-BTL500-LL | 10 on order, but the date was June 19, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | HAL-FHX-12 | 120 on order, but the date was July 10, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | TB-G1BLACK | 24 on order, but the date was June 8, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | DC-DMX15-853 | 12 on order, but the date was June 15, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | MA-RA04-1020 | 10 on order, but the date was June 15, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | MA-CA19-1081 | 10 on order, but the date was June 10, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |
| Christina | MA-X1112 | 24 on order, but the date was July 7, 2026. | Shows out of stock instead of backorder, so it cannot be bought. | Enter the date the maker now promises. | Friday August 7, then weekly |

… (25 more rows in the original file)

**Sheet: Build plan**

| Build plan against Patrick's hours |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Hours are Patrick's own estimates of July 16. Weeks are 32 hours; he is away the week of August 17. |   |   |   |   |   |   |   |   |   |   |
| Letter | What gets built | Jul 27 | Aug 3 | Aug 10 | Aug 17 | Aug 24 | Aug 31 | Total | Estimate | Finished when |
| A1 | Item details, nightly | 14 |   |   |   |   |   | 14 | 14 | All 1,635 records are read and the web titles are untouched. |
| B2 | Prices in force, nightly | 16 |   |   |   |   |   | 16 | 16 | Matches First load for July 17 and Price changes ahead for August 1 and 10. |
| D1 | Google file written by the store |   | 8 |   |   |   |   | 8 | 8 | Every row matches its page and the checkout. |
| C3 | Stock from the ledger and journal |   | 24 | 20 |   |   |   | 44 | 44 | A change in Worcester reaches the page within 15 minutes. Includes the nightly full read and taking off orders not keyed. |
| K1 | Kit stock from the parts |   |   | 8 |   |   |   | 8 | 8 | Matches the Kits sheet. |
| G1 | Old pages, by hand from the list |   |   | 1 |   |   |   | 1 | 1 | 31 forward and 40 come down. |
| M1 | Nightly checks with an email |   |   |   |   | 12 |   | 12 | 12 | A planted error in each system produces an email. |
| F2a | Keep the Google click for 90 days |   |   |   |   | 8 |   | 8 | 8 | A click today and a form tomorrow are joined. |
| F2b | Quotes and orders matched and sent |   |   |   |   | 10 | 6 | 16 | 16 | One accepted quote appears in Google Ads with the right value. |
|   | Hours planned | 30 | 32 | 29 | 0 | 30 | 6 | 127 | 127 |   |
|   | Hours Patrick has | 32 | 32 | 32 | 0 | 32 | 32 | 160 |   |   |
|   | Spare | 2 | 0 | 3 | 0 | 2 | 26 | 33 |   |   |
| Waiting |   |   |   |   |   |   |   |   | Estimate | Why |
| G1 | Old pages, automatic |   |   |   |   |   |   |   | 14 | First call on the spare hours in the week of August 31, if Google has cleared the account. Otherwise November 30. |
| E1 | Web orders posted to Corvanta |   |   |   |   |   |   |   | 58 | Does not fit by September 4. Starts Monday November 30. Needs a client with write scope: ticket to Charles by Friday November 20. |
| D2 | Each change sent to Google at once |   |   |   |   |   |   |   | 30 | Only if the checks show the nightly file plus automatic updates is not enough. Build on Google's Merchant API. |
| Switching over |   |   |   |   |   |   |   |   |   |   |
| Friday July 31: once B2 has been tested, the store's 6:00 am load takes only the quantity from the old file. If B2 is not ready by noon, leave the load as it is and rely on Layla's Saturday export. |   |   |   |   |   |   |   |   |   |   |
| Tuesday August 4: point Google at the store's own file and move the collection time to 2:00 am, so Wednesday's collection uses it. |   |   |   |   |   |   |   |   |   |   |
| Friday night, August 7: the first full nightly stock read replaces the quantity from the old file. The 6:00 am load stops. Layla's last hand-run file is Thursday August 6. |   |   |   |   |   |   |   |   |   |   |
| Wednesday August 12: the 5-minute stock job goes live. Watch the handhelds for two days before the week away. |   |   |   |   |   |   |   |   |   |   |
| Friday August 14: leave Charles and Layla a one-step way to stop the 5-minute job. The nightly full read then carries stock until August 24. |   |   |   |   |   |   |   |   |   |   |
| If kits are late: leave the 40 kits out of the Google file until K1 is live. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Quote timing**

| How long after the ad click does the money arrive? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Last year's web quotes that came from an ad click and reached a PO: 143 jobs. Google Ads accepts results up to 90 days after the click. |   |   |   |   |   |   |   |   |
| Customer | Class | Jobs with a PO | PO within 90 days | Share | Jobs invoiced | Final invoice within 90 days | Share | Invoiced, net |
| Schools (K12) | K12 | 50 | 47 | 0.94 | 48 | 0 | 0 | 1,097,463.85 |
| Colleges (HED) | HED | 15 | 15 | 1 | 14 | 0 | 0 | 291957 |
| Towns, libraries, arts (MUNI) | MUNI | 16 | 15 | 0.9375 | 15 | 0 | 0 | 220197 |
| Churches (CHURCH) | CHURCH | 19 | 16 | 0.8421 | 19 | 9 | 0.4737 | 193030 |
| Theaters, producers, studios (PRO) | PRO | 43 | 43 | 1 | 42 | 42 | 1 | 151326 |
| All |   | 143 | 136 | 0.951 | 138 | 51 | 0.3696 | 1,953,974.45 |
| Invoiced as a share of quoted, jobs invoiced |   | 0.9954 |   |   |   |   |   |   |
| Web reference | Class | Click | PO accepted | Final invoice | Days, click to PO | Days, click to final invoice | Quoted | Invoiced, net |
| WQ-013113 | HED | 2025-01-04 20:40 | 2025-03-05 | 2025-05-19 | 59.1 | 134.1 | 22363 | 22363 |
| WQ-013118 | K12 | 2025-01-06 05:27 | 2025-02-11 | 2025-06-13 | 35.8 | 157.8 | 21064.7 | 20607.2 |
| WQ-013123 | PRO | 2025-01-09 22:58 | 2025-01-15 | 2025-02-17 | 5 | 38 | 5130.34 | 5278.12 |
| WQ-013136 | HED | 2025-01-17 14:26 | 2025-03-21 | 2025-05-12 | 62.4 | 114.4 | 21033.1 | 20869.4 |
| WQ-013140 | PRO | 2025-01-21 16:20 | 2025-02-04 | 2025-02-24 | 13.3 | 33.3 | 2281.82 | 2281.82 |
| WQ-013142 | MUNI | 2025-01-22 14:38 | 2025-03-12 | 2025-05-19 | 48.4 | 116.4 | 12973.5 | 12973.5 |
| WQ-013144 | K12 | 2025-01-24 13:23 | 2025-04-11 | 2025-07-14 | 76.4 | 170.4 | 12189.5 | 12189.5 |
| WQ-013146 | CHURCH | 2025-01-25 16:35 | 2025-02-21 | 2025-05-15 | 26.3 | 109.3 | 11503.1 | 11503.1 |
| WQ-013150 | PRO | 2025-01-27 12:17 | 2025-02-06 | 2025-02-25 | 9.5 | 28.5 | 4068.99 | 4068.99 |
| WQ-013152 | CHURCH | 2025-01-28 05:28 | 2025-03-19 | 2025-05-15 | 49.8 | 106.8 | 8711.02 | 8711.02 |
| WQ-013161 | K12 | 2025-01-31 05:13 | 2025-03-07 | 2025-07-07 | 34.8 | 156.8 | 22332 | 22332 |
| WQ-013162 | K12 | 2025-02-01 09:49 | 2025-05-19 | 2025-07-25 | 106.6 | 173.6 | 14410.6 | 14410.6 |
| WQ-013176 | K12 | 2025-02-13 09:45 | 2025-03-28 | 2025-06-04 | 42.6 | 110.6 | 23954.5 | 23954.5 |
| WQ-013177 | CHURCH | 2025-02-15 14:03 | 2025-03-18 | 2025-04-14 | 30.4 | 57.4 | 14588.6 | 14588.6 |
| WQ-013179 | HED | 2025-02-15 22:19 | 2025-04-17 | 2025-06-30 | 60.1 | 134.1 | 18768.2 | 17443.2 |
| WQ-013181 | PRO | 2025-02-15 23:47 | 2025-03-04 | 2025-03-14 | 16 | 26 | 4491.18 | 4491.18 |
| WQ-013187 | K12 | 2025-02-19 08:31 | 2025-05-02 | 2025-07-07 | 71.6 | 137.6 | 10752 | 10752 |
| WQ-013192 | K12 | 2025-02-22 11:24 | 2025-04-18 | 2025-08-18 | 54.5 | 176.5 | 13968.3 | 13375.3 |
| WQ-013195 | PRO | 2025-02-24 09:16 | 2025-03-06 | 2025-03-27 | 9.6 | 30.6 | 4547.17 | 3809.79 |
| WQ-013197 | PRO | 2025-02-26 20:48 | 2025-03-21 | 2025-04-08 | 22.1 | 40.1 | 2981.13 | 2981.13 |
| WQ-013203 | K12 | 2025-02-21 23:04 | 2025-05-02 | 2025-07-07 | 69 | 135 | 14510.3 | 13565.2 |
| WQ-013206 | K12 | 2025-02-27 08:57 | 2025-04-18 | 2025-06-16 | 49.6 | 108.6 | 25249.7 | 24098.9 |
| WQ-013212 | HED | 2025-03-01 05:50 | 2025-04-16 | 2025-06-30 | 45.8 | 120.8 | 12647.7 | 12647.7 |
| WQ-013218 | K12 | 2025-03-15 07:57 | 2025-05-05 | 2025-08-04 | 50.7 | 141.7 | 27241.7 | 28854.3 |
| WQ-013221 | PRO | 2025-03-08 19:27 | 2025-03-18 | 2025-03-27 | 9.2 | 18.2 | 4420.06 | 4420.06 |
| WQ-013222 | K12 | 2025-03-16 06:15 | 2025-06-18 | 2025-09-05 | 93.7 | 172.7 | 18202.4 | 17547.7 |
| WQ-013241 | PRO | 2025-03-22 19:25 | 2025-03-28 | 2025-04-10 | 5.2 | 18.2 | 5322.87 | 5322.87 |
| WQ-013243 | PRO | 2025-03-23 09:01 | 2025-04-04 | 2025-04-24 | 11.6 | 31.6 | 5881.44 | 5881.44 |
| WQ-013252 | K12 | 2025-03-25 16:13 | 2025-06-13 | 2025-07-14 | 79.3 | 110.3 | 14669.5 | 14669.5 |
| WQ-013256 | PRO | 2025-03-17 01:04 | 2025-04-09 | 2025-04-21 | 23 | 35 | 2372.02 | 2372.02 |
| WQ-013263 | PRO | 2025-03-29 10:18 | 2025-04-18 | 2025-04-28 | 19.6 | 29.6 | 1422.21 | 1422.21 |
| WQ-013268 | PRO | 2025-04-02 08:35 | 2025-04-11 | 2025-05-06 | 8.6 | 33.6 | 2656.84 | 2656.84 |
| WQ-013269 | PRO | 2025-04-02 13:54 | 2025-04-07 | 2025-05-14 | 4.4 | 41.4 | 3623.29 | 3623.29 |
| WQ-013273 | CHURCH | 2025-04-05 12:28 | 2025-05-02 | 2025-07-07 | 26.5 | 92.5 | 7251.41 | 7251.41 |
| WQ-013276 | K12 | 2025-04-06 21:49 | 2025-06-12 | 2025-09-19 | 66.1 | 165.1 | 15989.3 | 15989.3 |
| WQ-013278 | PRO | 2025-04-07 19:28 | 2025-04-30 | 2025-05-07 | 22.2 | 29.2 | 1550.25 | 1489.93 |
| WQ-013282 | HED | 2025-04-08 23:40 | 2025-05-16 | 2025-09-22 | 37 | 166 | 39004.6 | 39004.6 |
| WQ-013290 | PRO | 2025-04-06 15:07 | 2025-04-16 | 2025-04-24 | 9.4 | 17.4 | 6820.54 | 6820.54 |
| WQ-013292 | K12 | 2025-04-04 01:22 | 2025-05-30 | 2025-08-06 | 55.9 | 123.9 | 12398.4 | 12398.4 |
| WQ-013293 | PRO | 2025-04-13 12:35 | 2025-04-25 | 2025-05-06 | 11.5 | 22.5 | 3840.8 | 3840.8 |

… (the rest is in the original file)
