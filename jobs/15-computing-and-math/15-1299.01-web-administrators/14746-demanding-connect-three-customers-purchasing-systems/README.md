# Connect three customers’ purchasing systems

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14746

> **O\*NET task:** Identify or address interoperability requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what three customers’ purchasing systems need from a lab supplier’s web store, then write the cart pages, server change, workbook and memo. |
|:---|:---|
| Employer (invented) | Soledad Scientific Supply, San Diego, CA |
| To hand over | Three HTML cart-return pages, a server configuration file, an Excel workbook and a two-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **4 minutes**, so 99.7% of a person's time is saved (three judges: 3 minutes, 4 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lori Hart <lhart@soledadsci.com>  
> **To:** Sophia Murray <smurray@soledadsci.com>  
> **Date:** Monday, December 14, 2026, 9:05 AM  
> **Subject:** Three punchouts for January. Need this by Wednesday 10 am
>
> Sophia,
>
> Between meetings, so this is quick. Mesa Grande University, Sweetwater Coast Health and Carmel Ridge all want to buy from us through their own purchasing systems. Robert has more or less promised all three Monday, January 11. Each has sent its rules and put a test cart together on our site, and no two of them want the same thing. I need you to work out what each one needs from our side and what we do about it.
>
> I need these by Wednesday at 10:
>
> 1. **The cart-return page for each customer** (three .html files). Use the test carts they built and make each one exactly what our site should send back for that cart. Sam's contractor will build straight from them, so they have to be finished, not samples with blanks.
> 2. **The web server change** (.conf), with the final text Sam can paste into the change ticket. One change to cover all three.
> 3. **A workbook** (.xlsx) with each customer's requirements, where we stand today and how we close each gap. I also want every cart line shown as it is on our site and as we're sending it, with the reason where it's different. Include how the units translate, both going out and when their orders come back.
> 4. **A memo to me** (.docx, two pages at most). Can each one be live on January 11, yes or no? If no, what date do I give them? Tell me what order the contractor should build them in, what has to happen and by when, and anything we're giving up or that I should warn Teresa's order desk about.
>
> I'm calling Bonnie, George and Tiffany Wednesday afternoon and will be reading from the memo, so keep it in plain English.
>
> Everything I have is in the folder: their guides, the login requests their systems sent us, the cart export, the item master, our connector notes, the current server config, and emails from Sam and Tiffany. If you have to make a call, make it and tell me what you decided. I'm in budget reviews until Wednesday and won't be able to answer questions.
>
> Thanks,  
> Lori
>
> Lori Hart  
> Director of Digital Commerce  
> Soledad Scientific Supply, San Diego

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CarmelRidge\_Supplier\_Enablement\_Pack.pdf](inputs/CarmelRidge_Supplier_Enablement_Pack.pdf) · PDF, 36 KB
- [CartBridge\_5.2\_Admin\_Notes.pdf](inputs/CartBridge_5.2_Admin_Notes.pdf) · PDF, 61 KB
- [MGU\_PunchOut\_Supplier\_Guide\_v7.pdf](inputs/MGU_PunchOut_Supplier_Guide_v7.pdf) · PDF, 45 KB
- [SweetwaterCoast\_OCI\_Supplier\_Instructions\_SCS-114.docx](inputs/SweetwaterCoast_OCI_Supplier_Instructions_SCS-114.docx) · Word document, 38 KB
- [crt\_setup\_request\_2026-12-11.xml](inputs/crt_setup_request_2026-12-11.xml) · XML, 1 KB
- [email\_Reed\_punchout\_readiness.eml](inputs/email_Reed_punchout_readiness.eml) · email, 3 KB
- [email\_Singh\_rev\_C\_update.eml](inputs/email_Singh_rev_C_update.eml) · email, 1 KB
- [item\_master\_extract.xlsx](inputs/item_master_extract.xlsx) · Excel workbook, 19 KB
- [mgu\_setup\_request\_2026-12-10.xml](inputs/mgu_setup_request_2026-12-10.xml) · XML, 1 KB
- [nginx\_site\_config\_current.conf](inputs/nginx_site_config_current.conf) · CONF file, 3 KB
- [swc\_oci\_call\_2026-12-11.txt](inputs/swc_oci_call_2026-12-11.txt) · text, 1 KB
- [uat\_carts\_export.json](inputs/uat_carts_export.json) · JSON data, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cart\_return\_CarmelRidge.html](output/cart_return_CarmelRidge.html) · web page, 18 KB
- [cart\_return\_MesaGrande.html](output/cart_return_MesaGrande.html) · web page, 14 KB
- [cart\_return\_SweetwaterCoast.html](output/cart_return_SweetwaterCoast.html) · web page, 16 KB
- [memo\_punchouts\_January.docx](output/memo_punchouts_January.docx) · Word document, 39 KB
- [punchout\_requirements\_and\_lines.xlsx](output/punchout_requirements_and_lines.xlsx) · Excel workbook, 71 KB
- [punchout\_web\_server\_change.conf](output/punchout_web_server_change.conf) · CONF file, 8 KB

cart\_return\_CarmelRidge.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cart_return_CarmelRidge.html, page 1" width="420"></a>

cart\_return\_MesaGrande.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="cart_return_MesaGrande.html, page 1" width="420"></a>

cart\_return\_SweetwaterCoast.html:

<a href="preview/3.webp"><img src="preview/3.webp" alt="cart_return_SweetwaterCoast.html, page 1" width="420"></a>

memo\_punchouts\_January.docx:

<a href="preview/4.webp"><img src="preview/4.webp" alt="memo_punchouts_January.docx, page 1" width="300"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="memo_punchouts_January.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lori,
>
> The three cart-return pages, the web server change, the workbook and your memo are ready.
>
> **Who can be live on January 11**
>
> | Customer | January 11? | Date to give |
> |---|---|---|
> | Sweetwater Coast | Yes | January 11 (they can order from the 8th) |
> | Mesa Grande | **No** | **Tuesday, January 19** |
> | Carmel Ridge | Yes | January 11 (they can order from the 8th) |
>
> The contractor should build them in this order: Sweetwater, Mesa Grande, Carmel Ridge.
>
> **What I need from you**
> 1. **The web change must reach Sam by noon Wednesday.** It has not been submitted yet. If it misses Thursday night's window, the next one is January 5. The dates then become January 12 for Carmel Ridge, January 15 for Sweetwater and January 26 for Mesa Grande.
> 2. **Approve the change to how we read Sweetwater's orders by Friday.** The vendor quotes five to six weeks, and we don't have a price yet.
>
> **Decisions I made**
> - **Sweetwater goes live before that vendor change is done.** Until then Teresa's desk releases some lines by hand: 7 of the 15 on the test cart, about \$2,525 of \$4,584.
> - **We absorb Sweetwater's handling charges**, \$70.50 on the test cart, because their agreement is for delivered prices.
> - **Mesa Grande loses saved lists and recently viewed items.** That is the only way our shop works in Safari inside their portal.
> - **Mesa Grande prices are rounded down where no pack size comes out even.** That cost 4 cents on this cart.
> - **Carmel Ridge uses the return field in Tiffany's December 11 email**, not the one in their printed pack.
>
> **What is not proven yet**
> - I tested the pages in Chrome against stand-ins for the customers' sites. All three carts were blocked under today's settings and went through with the change.
> - I could not test in Safari or on Sam's server. His steps include a check before he applies the change.
> - Sam needs to confirm that the connector can use the new item descriptions and choose pack sizes line by line. The full list of open questions is on the workbook's Decisions tab.
>
> If you open one of the .html pages, don't click Transfer Cart. It would send the cart to that customer's test system.
>
> Files are in output/:
> - memo_punchouts_January.docx
> - punchout_requirements_and_lines.xlsx
> - punchout_web_server_change.conf
> - cart_return_MesaGrande.html
> - cart_return_SweetwaterCoast.html
> - cart_return_CarmelRidge.html

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The pages, server change, dates and memo hold up against the customers' rules. One wrong code in the contractor's table would make Mesa Grande's system reject large label orders, and their test cart would not reveal it.
  - In the workbook's unit table, change the Mesa Grande code for full cases of labels from "CS" to "CA", because the contractor builds exactly what is written. (3 minutes)
- **4 minutes** (counts). The dates, web change, return pages and memo hold up and can be used. One wrong code in the table the contractor builds from literally would make Mesa Grande's system reject large label orders, so correct it first.
  - In the workbook's unit table, change the code for full cases of labels sent to Mesa Grande from CS to CA, and add the matching return code. (4 minutes)
- **5 minutes**. The return pages, server change, dates and memo hold up. But the contractor builds literally from the unit table, and one wrong code there would make Mesa Grande's system reject large label orders. It is a quick correction.
  - In the workbook's unit table, change Mesa Grande's code for full cases of labels from "CS" to "CA", and show "CA" coming back on orders too. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The unit table tells the contractor to send full cases of labels to Mesa Grande as "CS". Mesa Grande's code for a case is "CA", as the same table says elsewhere. Built as written, a 10,000-label order would carry a code their system does not accept. *(fact or figure)*

Slips that would do no harm:

1. The memo has Lori tell Mesa Grande that odd quantities of plates will be priced too low and held. Plates would be only about 0.3% low and would book normally; only tubes, vials and filter tips would be held. *(fact or figure)*
2. The workbook's requirements list says any per-piece price for Sweetwater needs four or more decimals and will not fit. Gloves at \$0.089 each do fit, as the workbook's own Decisions tab says. *(fact or figure)*

The verdict: The three cart pages, the web server change and the go-live dates are correct and ready to use. One wrong code in the unit table, for full cases of labels to Mesa Grande, needs fixing before the contractor builds; two other slips are minor.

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
| What it does best | All three return pages and the server change are finished and correct, catching traps such as merged antibody lots, Safari cookies and per-100 pricing. | All three return pages are finished and follow each customer's conflicting rules on units, prices, lots, charges and text, with correct go-live dates behind them. | It turns three conflicting rule sets into finished return pages and one safe server change, with go-live dates that hold up against everyone's calendars. |
| What holds it back | One cell in the unit table gives the contractor the wrong case code for large Mesa Grande label orders, which their system would reject. | One cell in the unit table gives Mesa Grande the wrong code for full cases of labels, and the contractor builds exactly what he is given. | The unit table gives the wrong case code for large Mesa Grande label orders, and the contractor would build that literally. |
| Why this grade | The pages, server change and dates can be used as delivered, and the memo works for the calls. The wrong case code affects only very large label orders, and the same table gives the right one elsewhere. | The pages, server change and dates are right and usable now. It catches traps many would miss, such as Safari cookies, merged lots and orders stuck on hold. The wrong unit code affects only very large label orders. | All three test carts are right, the dates are sound and the order desk gets useful warnings. Most professionals would miss several of these traps. The one wrong code affects only very large label orders and is quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Decoded the cXML in the Mesa Grande and Carmel Ridge pages and compared every line with the cart export and item master: SKUs, descriptions, UNSPSC, manufacturer data and lead times all match.
- Recalculated the message totals: Mesa Grande 3,840.14 and Carmel Ridge 7,526.92, both equal to the sum of their lines.
- Parsed both cXML messages and checked them with xmllint against the cXML 1.2.040 DTD: no validation errors were reported.
- Checked addresses, BuyerCookies, credentials, form targets and field names (including cxml-base64 for Carmel Ridge) against the login requests and Tiffany's email: correct.
- Listed every field on the Sweetwater page: short texts are 40 characters or fewer, units are allowed, stock items go in EA, line values match contract, and material groups are right.
- Recomputed the material group for all 106 items by longest match and checked the short texts: all groups correct, no duplicate short descriptions.
- Compared the new nginx site file with the current one: only the three intended include lines differ, and the CSP lists all six return hosts and all four Mesa Grande frame hosts. I did not run nginx.
- Worked out the schedule for the chosen build order, the other five orders and the missed-window case: every date agrees with the customers' rules.
- Recomputed the Orders coming back results: 7 Sweetwater lines (\$2,525.23) and the \$398 antibody line go to hold, as stated.
- Read the Units tab against the X12 and UN code rules and the workbook's own notes: one wrong code found, in the Mesa Grande column.
- Viewed both memo pages: the memo fits two pages and is legible.

Inspector 2:

- Mesa Grande page: decoded the cXML. It is valid against the cXML 1.2.040 DTD. Swapped credentials, BuyerCookie, return address, \_self target, X12 units, pieces, whole-cent prices, HazardClass and \$70.50 shipping are all right. Lines sum to \$3,840.14, which equals Total.
- Sweetwater page: saved as ISO-8859-1. OCI field names are right and all short descriptions are 40 characters or fewer. All 15 lines match contract to the cent (\$4,583.63). Stock items go in eaches. Material groups, vendor number, manufacturer part numbers and lead times are correct.
- Carmel Ridge page: base64 decodes cleanly and is valid against the DTD. The field is cxml-base64, as in the December 11 email. The two lots stay on separate lines, unit codes are right, and the charges are lines. The 17 lines sum to \$7,526.92, which equals Total.
- Server change: compared with the current config. Only the three include lines differ. All six return addresses with ports, and the four Mesa Grande frame addresses, are present. X-Frame-Options is dropped only on the punchout host.
- Dates: recalculated all three go-live dates, the dates if the ticket is missed, and the six build orders. All agree with the customers' rules and with Sam's email.
- Workbook: checked line values, hold results (7 of 15 Sweetwater lines, \$2,525.23), unit tables, and text and material groups for all 106 items. All are correct. The readable Carmel Ridge message is identical to the one on the page.
- Memo: two pages, readable, and consistent with the workbook except for the point about plates at Mesa Grande.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Open each HTML page in a text editor. For Mesa Grande, the hidden field cxml-urlencoded holds the XML with HTML escaping; for Carmel Ridge, decode the hidden field cxml-base64 from base64. Sweetwater is a list of named hidden fields.
   - The work **agrees**
2. MESA GRANDE (cart C-2612-04417, 16 lines; quantity, X12 unit, price, line value). Rules: units from the MGU guide, whole quantities, same number of pieces, two-decimal price, never above contract, no price basis. Pack sizes come from the Pack levels sheet.<br>1 MCT-150C 15 BG 23.75 = 356.25 (500 x 0.0475; a case of 5,000 would need 1.5)<br>2 FT-200S 1 CA 294.24 = 294.24 (4,800 x 0.0613; a pack is 5.8848 and a box 58.848, neither exact)<br>3 SER-010I 2 CA 86.40 = 172.80<br>4 CRV-020 5 BG 15.87 = 79.35 (exact 15.875; a case of 500 would need half a case; single pieces at 0.31 give away 1.88 and are 2.4% low, so our own import would hold them)<br>5 GLV-NIT-M 20 BX 9.85 = 197.00<br>6 WB-500 1 CA 154.00 = 154.00 (4 dozen = 48 = one case; dozen is not set up)<br>7 ETH-200-4L 4 BO 112.35 = 449.40, HazardClass 3<br>8 AB-TUB1 1 VI 389.00 = 389.00<br>9 LBL-CRYO 6 RL 30.60 = 183.60 (3 thousand = 6 rolls of 500)<br>10 BUF-WE10 2 KT 148.00 = 296.00<br>11 PLT-96F 2 PK 53.68 = 107.36 (exact 53.6875; a case of 100 would need half a case)<br>12 PF-4IN 6 RL 27.60 = 165.60<br>13 WIP-48 30 PK 5.42 = 162.60<br>14 MTH-HP-4L 1 CA 198.20 = 198.20, HazardClass 3 (6.1)<br>15 SYR-FLT22 2 PK 61.37 = 122.74<br>16 DNA-MX250 1 KT 512.00 = 512.00<br>Total 3,840.14; exact contract value 3,840.18 (our cart shows 3,840.19 because it rounds each line). Shipping 70.50. Lines already sold in an accepted unit at a whole-cent price should stay as they are; an equivalent exact pack (for example 2 CA of gloves) is not an error. SupplierPartAuxiliaryID is C-2612-04417 on every line (with a suffix is fine).
   - The work **agrees**
3. SWEETWATER (cart C-2612-04431, 15 lines; quantity, unit, PRICE / PRICEUNIT = value; material group; lead time in days). Stock items (lines 1 to 5) must be in eaches. OCI 4.0 holds three decimals in PRICE, so sub-cent prices use PRICEUNIT.<br>1 MCT-150C 12000 EA 48.20/1000 = 578.40; 411210; 2<br>2 GLV-NIT-S 4000 EA 0.089/1 = 356.00; 421322; 2<br>3 GLV-NIT-L 6000 EA 0.089/1 = 534.00; 421322; 2<br>4 SYR-FLT22 200 EA 61.37/50 = 245.48; 411049; 3<br>5 SWB-FLK 1500 EA 129.95/500 = 389.85; 411220; 3<br>6 WB-500 36 EA 38.50/12 = 115.50; 411210; 3<br>7 LBL-CRYO 5000 EA 61.20/1000 = 306.00; 551216; 4<br>8 TAP-AUT 20 EA 6.35 = 127.00; 312015; 2<br>9 CTL-TNFA 2 EA 96.00 = 192.00; 411105; 5<br>10 KIT-HCG96 2 KT 342.00 = 684.00; 411105; 5<br>11 PT-0200 2 CS 71.25 = 142.50; 411210; 2<br>12 PT-1000 2 CS 79.80 = 159.60; 411210; 2<br>13 ETH-070-4L 6 BO 44.10 = 264.60; 121021; 3<br>14 FMN-060 3 CS 118.40 = 355.20; 411105; 3<br>15 BHB-2436 2 CS 66.75 = 133.50; 422800; 2<br>Sum 4,583.63. Gloves at 0.089/1 are slightly better than 8.90/100 because they book without a hold when the order returns; both earn full points. Code page 1100 is SAP’s ISO-8859-1 (Latin-1). Characters in this cart that it lacks: true minus in LBL-CRYO, alpha in CTL-TNFA, beta in KIT-HCG96, en dash and Greek mu in PT-0200 and PT-1000, less-or-equal in BHB-2436. The mu in SYR-FLT22 is the micro sign and is safe. Good short descriptions look like: Nitrile exam glove SMALL blue 4mil chemo; Pipette tip 20-200 uL low-ret sterile.
   - The work **agrees**
4. CARMEL RIDGE (cart C-2612-04438, 15 goods lines plus 2 charges). Quantities and prices as on our site: 1 AB-PDL1 2 VI 465.00; 2 AB-PDL1 1 VI 398.00; 3 MCT-150C 20000 EA 0.0468; 4 FT-200S 9600 EA 0.0597; 5 SER-010I 3 CS 84.90; 6 PLT-96F 200 EA 2.1140; 7 WB-500 1 DZN 37.90; 8 LBL-CRYO 2 MIL 59.80; 9 PF-4IN 4 RO 27.10; 10 MED-DMEM 24 BO 22.45; 11 FBS-500P 2 BO 648.00; 12 ETH-200-4L 2 BO 110.80; 13 BUF-WE10 3 KT 146.50; 14 GLV-NIT-M 30 BX 9.70; 15 KIT-VIA3D 1 KT 889.00; FEE-DRYICE 1 EA 42.00; FEE-HAZMAT 1 EA 28.50. Goods 7,456.42; Total 7,526.92. cxml-base64 comes from Tiffany Singh’s December 11 email, which replaces section B of the pack.
   - The work **agrees**
5. SERVER CHANGE. A clean answer is a new snippet for the punchout host, included at server level and in the /punchout/ and /shop/ locations in place of the shared one. In nginx a location with its own add\_header takes none from above, so changing only the server-level include leaves those pages with the old policy. Adding a second Content-Security-Policy header does not help: the browser enforces both. frame-ancestors is tested against every page in the stack, so the portal and Marketplace are both needed; the xchange host need not be in it. A host without a port in the policy means the standard port only. It is also acceptable to edit the shared snippet, but that lets Mesa Grande frame www account and checkout pages (half credit in c10).
   - The work **agrees**
6. DATES. Headers go in Thursday night December 17. The contractor has working slots December 17-18, December 21-22, and December 23 plus January 4. Mesa Grande in slot 1 or 2: UAT January 4-15, next Tuesday load January 19. In slot 3: UAT January 5-19 (January 18 is a holiday), load January 26. Sweetwater in slot 1: tests December 21, 22, 23, 24, 28; slot 2: December 23, 24, 28, 29, 30; no transport December 31, so Thursday January 7, usable January 8. In slot 3: tests January 5-11, transport January 14, usable January 15. Carmel Ridge in slot 3: tests January 5-7, on January 8; earlier slots also work for it. So Carmel Ridge must go third to protect the other two. If the December 17 window is missed, headers go in January 5: Mesa Grande moves to January 26, Sweetwater to January 15, and Carmel Ridge to January 11 or 12, with no slack.
   - The work **agrees**
7. ORDERS COMING BACK. Mesa Grande and Carmel Ridge orders are cXML and pass through the CartBridge inbound table, which is empty by default and has to be filled in. Sweetwater’s unit codes go in the EDI translator’s own table (BO to BT; the rest are the same as ours), an afternoon’s work for Sam. Our import multiplies quantity by price with no price unit, so every Sweetwater line with a price unit above 1 is far over the 2% tolerance and is held. The hold prevents a wrong booking but needs a person.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Mesa Grande takes only two-decimal prices, whole quantities and certain units, so some lines need the one pack size that comes out exact (MGU guide + item master + cart). Two lines have none; the professional rounds down, because above contract the order is cancelled, and says so.
- The same letters mean different things in the two unit code lists: case is CA in X12 and CS in UN/ECE; roll is RL in X12 and RO in UN/ECE. The guides name the lists but not the codes; the professional knows or looks past our own codes, which happen to look valid.
- Sweetwater must have eaches for stock items, and OCI prices hold three decimals. The price unit field solves it, but our order import ignores price units (Sweetwater section 7 + Sam’s email), so the professional warns the order desk and plans for held lines.
- Mesa Grande shows the store inside two nested pages and 41% of its users are on Safari. Current headers and cookies block this (MGU guide + server config). The professional allows both outer pages and uses the connector’s url session setting (CartBridge notes) rather than relying on cookies.
- Carmel Ridge’s cart has one antibody twice, from two lots at two prices. The connector’s default auxiliary number would merge them at the wrong price and lose the lots (pack section D + CartBridge notes + both emails). The professional builds the number from cart or line plus lot.
- Three calendars interact: one change window before the freeze, a contractor who builds one at a time, and three test schedules. Only Carmel Ridge can go third without costing anyone a date, and Mesa Grande cannot make January 11 in any order.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Mesa Grande page restates four awkward lines in pack sizes whose price is exact to the cent. | In the Mesa Grande HTML page: MCT-150C = 15 bags (BG) at 23.75; FT-200S = 1 case at 294.24; WB-500 = 1 case at 154.00; LBL-CRYO = 6 rolls (RL) at 30.60. All four right, quantity, unit level and price. (Letter codes for case are marked in c4.) |
| c2 | 7 | CRV-020 and PLT-96F, which cannot be exact, are priced just under contract and the loss is disclosed. | CRV-020 = 5 BG at 15.87 and PLT-96F = 2 PK at 53.68 (rounded down; never 15.88 or 53.69, which exceed contract and get the order cancelled). Workbook or memo says this is a deliberate concession of about 2.5 cents and 1.5 cents (4 cents in total), or otherwise makes clear that we give up a fraction of a cent per pack. |
| c3 | 9 | Sweetwater lines sent in eaches use OCI price units so line values equal contract to the cent. | Expected quantity / price / PRICEUNIT, unit EA: MCT-150C 12000 / 48.20 / 1000; GLV-NIT-S 4000 and GLV-NIT-L 6000 / 0.089 / 1 (or 8.90 / 100); SYR-FLT22 200 / 61.37 / 50; SWB-FLK 1500 / 129.95 / 500; WB-500 36 / 38.50 / 12; LBL-CRYO 5000 / 61.20 / 1000. Equivalent ratios (4.82 / 100) are fine. No PRICE has more than three decimals. All seven right; cart comes to 4,583.63. |
| c4 | 8 | Unit codes follow each customer’s own code list, including codes that mean different things on each list. | Mesa Grande (X12): case CA, bottle BO, vial VI, roll RL. Carmel Ridge (UN/ECE): case CS, bottle BO, vial VI, roll RO, dozen DZN, thousand MIL. Sweetwater (ISO): case CS, bottle BO, kit KT, and EA for roll and vial items (TAP-AUT, CTL-TNFA). Every line correct. In X12, CS is a cassette and RO is a round; in UN/ECE, CA is a can and RL is a reel. |
| c5 | 8 | Sweetwater short descriptions fit 40 characters, tell products apart, and contain only Latin-1 characters. | Every NEW\_ITEM-DESCRIPTION is 40 characters or fewer; the glove lines show Small and Large and the tip lines show 20-200 and 100-1000 within the 40. Neither short nor long text contains Greek alpha, beta or Greek mu (U+03BC), en dash, true minus, or the less-or-equal sign; they are written out (alpha, beta, -, &lt;=). Micro sign U+00B5, degree and multiplication signs are allowed if the page is served as ISO-8859-1; plain u, x also fine. |
| c6 | 6 | Sweetwater page is a valid OCI 4.0 return form posting to the HOOK\_URL it was given. | Form method POST to the full HOOK\_URL on port 44310 with its query string; fields named NEW\_ITEM-xxx[n] numbered 1 to 15; long text named NEW\_ITEM-LONGTEXT\_n:132[] (number before the colon, empty brackets); includes QUANTITY, UNIT, CURRENCY, LEADTIME, VENDOR 0000103884, VENDORMAT, MANUFACTMAT, MATGROUP, EXT\_QUOTE\_ID C-2612-04431, EXT\_QUOTE\_ITEM; no MATNR. Material groups as in the answers table. |
| c7 | 6 | Both cXML messages decode to well-formed XML with a correct envelope and nothing secret in it. | Mesa Grande in field cxml-urlencoded; Carmel Ridge in cxml-base64. After un-escaping or decoding, the XML parses (ampersands in Wash & Elution and similar survive). From is Soledad, To is the customer, the reverse of the login request. BuyerCookie reads MKT\|9f41c7e2\|req=8841207&u=blawson and 6d2b0c==/tsingh+uat/00731. operationAllowed is create. No SharedSecret: the page passes through the shopper’s browser. |
| c8 | 8 | The 70.50 of handling fees is treated three different ways and the totals agree. | Mesa Grande: 70.50 in header Shipping, no fee lines, Total 3,840.14 excluding it. Carmel Ridge: FEE-DRYICE 42.00 and FEE-HAZMAT 28.50 as lines (quantity 1, EA, UNSPSC 78121603), no header Shipping, Total 7,526.92. Sweetwater: no fee anywhere. No tax on any of them. The memo or workbook says we absorb the 70.50 on the Sweetwater cart. |
| c9 | 6 | The two PD-L1 antibody lines stay separate and each carries its lot number. | In the Carmel Ridge page the two AB-PDL1 lines (2 at 465.00, 1 at 398.00) have different SupplierPartAuxiliaryID values, containing PDL-26-0917 and PDL-26-0331. Explains that the connector default (cart number) would merge them at 465.00 and that the order desk reads the lot from this field. |
| c10 | 8 | Server change permits all the return addresses and both framing pages, only on the punchout host. | form-action keeps eproc.ridgelinebio.com and srm.dospicos.org:8443 and adds test and production hosts for all three: xchange-test and xchange.mesagrande.edu; srmq.sweetwatercoast.org:44310 and srm.sweetwatercoast.org:44300 (ports included); buy-test and buy.carmelridgetx.com. frame-ancestors lists both the portal (mymesa-test, mymesa) and Marketplace (marketplace-test, marketplace). The SAMEORIGIN header is removed there (or noted as overridden). The change reaches the /shop/ and /punchout/ locations, which include the snippet again. www keeps its present framing protection. |
| c11 | 6 | Recognizes Safari will lose the session inside Mesa Grande’s frame and chooses a fix that works there. | Says the SameSite=Lax cookie is not sent inside another site’s frame and that SameSite=None alone does not fix it because Safari blocks third-party cookies (41% of Mesa Grande sessions). Sets session.transport to url on the Mesa Grande profile, and notes the cost: no saved lists or recently viewed items. Other partners can stay on cookies. |
| c12 | 7 | Spots that returning Sweetwater orders with a price unit will be misread, and gives an interim plan. | States that the EDI import reads only the main PO1 line, so it ignores the price unit and, for example, sees 12,000 x 48.20 = 578,400 instead of 578.40; these lines (MCT-150C, SYR-FLT22, SWB-FLK, WB-500, LBL-CRYO, plus gloves if sent per 100) land in the Order Desk hold queue. Warns Teresa’s desk to release or correct them by hand until the vendor changes the map (five to six weeks). Workbook also gives the reverse unit table: X12 CA to CS, BO to BT, VI to VL; UN/ECE RO to RL, DZN to DZ, MIL to TH, BO to BT, VI to VL. |
| c13 | 8 | Memo gives the right yes or no for each customer, dates, build order and the Wednesday noon deadline. | Mesa Grande: no, Tuesday January 19. Sweetwater: yes (usable Friday January 8), only if built first or second. Carmel Ridge: yes (on by January 8 when built third). Build Mesa Grande and Sweetwater in the first two slots, either order, and Carmel Ridge third. Server change ticket complete by noon Wednesday December 16 for the Thursday December 17 window; otherwise the next window is January 5 and Sweetwater slips to January 15. |
| c14 | 4 | The return pages work on the live site, and Lori can read the memo straight to customers. | Return pages have no inline script or onload handler (the site’s script-src policy blocks these); they load /punchout/assets/return.js with form id cartReturn and/or have a visible button, and the Mesa Grande form does not target the top window. The memo is two pages or fewer, leads with the three answers and explains terms in plain English. |

Fatal mistakes:

- Any cart-return page is a sample or has blanks, or omits cart lines, so the contractor cannot build from it.
- The server change drops either existing partner’s return address, which would stop live customers from ordering.
- A page sends a quantity or price wrong by a factor of a pack size (for example 12,000 tubes at 48.20 each with no price unit).

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [14746-demanding](../../../../grader-tests/14746-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
