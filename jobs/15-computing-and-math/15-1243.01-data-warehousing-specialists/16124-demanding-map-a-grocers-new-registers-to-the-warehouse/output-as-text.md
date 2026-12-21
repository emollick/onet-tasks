# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## basketline\_mapping.xlsx

[Open the file](output/basketline_mapping.xlsx) · Excel workbook, 95 KB

**Sheet: Read me**

| Basketline 5.2 to LIGX warehouse: source-to-target mapping |   |   |   |
|---|---|---|---|
| Member | M07 Garza's Market (0701 Lincoln = GZLIN, 0702 National = GZNAT) |   |   |
| Source | Basketline export 5.2 (guide BL-EXP-520): tkt.csv, tkt\_line.csv, tkt\_adj.csv, tkt\_tender.csv, item.csv, plus the code tables |   |   |
| Owner | Amber Robinson |   |   |
| Used by | Terrence King (loader), Thuy Henderson (database) |   |   |
| Version | Date | By | Change |
| 1.0 | 2026-04-07 |   | First release for Basketline. Replaces TillPoint\_to\_LIGX\_mapping\_v3 for sales rung from 2026-03-01 (0701) and from the changeover on 2026-03-10 (0702) |
| How the tabs work |   |   |   |
| One tab per target table, one row per target column, in table order, as in the TillPoint mapping. |   |   |   |
| Row rules comes first: which tickets and lines are in and out, and the order in which discounts are worked out. The table tabs refer to its steps by number (R1 to R15). |   |   |   |
| The xw\_ tabs hold the crosswalks. xw\_category\_item lists every product whose Basketline class does not go to a single category. |   |   |   |
| Source use lists every column in the source and where it goes, or why it is not used. |   |   |   |
| Checks has the row counts and totals this test export gives. Worked example follows one ticket through the discount rules. |   |   |   |
| Open items lists the calls made where something was not settled, and who can settle it. |   |   |   |
| item\_check lists all 387 items with their GTIN-14, scope and category, for testing the product rules. |   |   |   |
| What is different from TillPoint |   |   |   |
| 1 | Net sales is before manufacturer coupons (codes MCP, DGM). They go to mfr\_coupon\_amt. TillPoint took them off net and could not show them. |   |   |
| 2 | TillPoint did the sharing of set and ticket discounts, the voids, the tax inside the price and the pounds on scale labels before export. Basketline does not, so the loader does. |   |   |
| 3 | Return tickets come as positive numbers and must be turned negative. Items returned inside a sale are already negative. |   |   |
| 4 | The sale date is the local date of closed\_utc. It is not biz\_dt: 60 loaded tickets in the test export have a biz\_dt that is not the date they were closed. |   |   |
| 5 | Converted National tickets (origin\_cd C) for 1 to 9 March are already in the warehouse from TillPoint. Do not load them again. Those for 10 March are loaded, because the TillPoint files for that day never came. |   |   |
| 6 | Cost is not in the export as of the sale date, so cost\_amt and gross margin are empty until Garza's can send Cost History. |   |   |
| 7 | Phone numbers now arrive as the shopper identifier. They are never stored, coded or not. |   |   |
| Conventions |   |   |   |
| Work in whole cents (columns ending \_c). Divide by 100 only when writing the target column. |   |   |   |
| Join every Basketline file on site\_id + tkt\_id. tkt\_id alone repeats between the two stores. |   |   |   |
| "Reject" means: do not load the ticket (all three fact tables), and write it to the loader's error log. |   |   |   |

**Sheet: Row rules**

| Step | Level | Rule, in this order | In the test export | Why |
|---|---|---|---|---|
| R1 | Ticket | Keep only tkt\_type S or R. Leave out P, T, A and N. | P 24, T 15, A 8, N 15 | Post-voids, training, house account payments and no-sales are not finished sales or returns. Training tickets look like real sales, so test the type, not the totals. |
| R2 | Ticket | Keep only tkt\_status C. Leave out V and H. | V 5, H 6 | Held tickets have no closed\_utc. If one is finished later it arrives as C in a later export. |
| R3 | Ticket | Leave out any ticket named in orig\_tkt\_id of a ticket with tkt\_type P at the same site\_id, whatever its own type and status say. If a P arrives for a ticket loaded by an earlier batch, delete that ticket from fact\_tender, fact\_sales\_line and fact\_ticket, and rebuild its week in both marts. | 24 sales out | The cancelled ticket stays at S / C in the export. The P ticket repeats it with the same signs, so loading both would double it, not cancel it. |
| R4 | Ticket | origin\_cd C: leave the ticket out if load\_log has a row with status LOADED for the same store\_nbr, sale\_date = biz\_dt and register (the R&lt;n&gt; in file\_nm = reg\_no). Otherwise load it. | 496 out (National, 1 to 9 March). 34 in (National, 10 March) | Counts per day in the converted tickets equal load\_log for register 3 on all nine days, so they are the same sales. The three files TP\_0702\_R1/R2/R3\_20260310 are NOT RECEIVED; the converted tickets are the only record of that morning. If those files turn up, load them with the TillPoint loader and … |
| R5 | Ticket | Sign: multiply quantities, weights and amounts by -1 when tkt\_type = R and origin\_cd = N. All other tickets: multiply by +1. | 34 return tickets | Basketline writes returns as positive numbers. Converted returns are already negative. SIGN below means this factor. |
| R6 | Line | Leave out a line with ln\_typ V and the line it names in void\_ln\_no on the same ticket. Neither is loaded. | 88 void lines and 88 cancelled lines, on loaded tickets | Together they come to zero. The cancelled line must also stay out of the discount steps. |
| R7 | Line | A line is NOT MERCHANDISE if class\_cd is 905, 910, 915, 920, 925 or 930, or item\_id is 1176 (GLASS BTL DEP) or 1179 (GLASS BTL DEP RTN). It is not loaded to fact\_sales\_line. Its amount goes to fact\_ticket.nonmerch\_amt. | 329 lines | The bottle deposits sit in class 410 with the milk, so class alone will not find them. Service desk: gift cards are money held for the shopper; on the rest the store acts as agent or collector. |
| R8 | Line | Every line that is left is merchandise and gives one row in fact\_sales\_line: ln\_typ I not cancelled, and ln\_typ R. Class 990 (open keys) is merchandise. | 7770 lines, of which 33 are ln\_typ R | ln\_typ R lines are negative already and take no part in R10 to R13. |
| R9 | Discount | Use xw\_adjustment to split tkt\_adj. Codes ECP, MKD, PRV, VSD, MCX, MMX, EMP, FIV, SNR are STORE DISCOUNT: they lower net sales. Codes MCP and DGM are MANUFACTURER COUPON: they do not. A code not in the crosswalk: reject the ticket. |   | A manufacturer pays the store back for its own coupons, so the sale is the full price. For everything else the shopper's price really was lower. Details in xw\_adjustment. |
| R10 | Discount | Scope L. D1 of a line = sum of amt\_c for store discount rows with that ln\_no. COUPON of a line = sum of amt\_c for manufacturer coupon rows with that ln\_no. No row: 0. |   | Do all the L rows on the ticket before any G row. |
| R11 | Discount | Scope G. For each G row, take the merchandise lines with ln\_typ I, not cancelled, and the same mm\_grp. Value of a line = ext\_c - D1. Share amt\_c over them with R13. The share is D2. | 161 sets | The amount is for the set. Do not repeat it on each line. |
| R12 | Discount | Scope T. Take the merchandise lines with ln\_typ I, not cancelled, and disc\_elig\_fl = Y. Value of a line = ext\_c - D1 - D2. Share amt\_c over them with R13. The share is D3. | 207 tickets | COUPON is not taken off the value: the engine leaves MCP and DGM out of its base. Checked: 10% and 15% of this base gives amt\_c to the cent on every SNR and EMP ticket in the file. |
| R13 | Discount | Sharing. Share of a line = amt\_c x value of the line / sum of the values, rounded DOWN to a whole cent. Add all the cents left over to the line with the largest value; if two are equal, the one with the lower ln\_no. If the sum of the values is 0, reject the ticket. |   | Same method as TillPoint (by line value after earlier discounts, odd cents to the largest line), so lines stay comparable. Rounding down is our reading of "odd cents". |
| R14 | Amount | INCL of a line = tax\_c if tax\_incl\_fl = Y, else 0.<br>GROSS = ext\_c - INCL.<br>DISC = D1 + D2 + D3.<br>NET = GROSS - DISC. |   | Growlers (655) and the coffee bar (340) have the tax in ext\_c. No such line has a discount in the test export, and disc\_elig\_fl is N on all of them. |
| R15 | Date | SALE\_TS: origin\_cd N: closed\_utc converted from UTC to dim\_store.tz\_name (America/Chicago) using the time zone database. origin\_cd C: closed\_utc as it stands, ignoring the Z. SALE\_DATE = date part of SALE\_TS. | 60 loaded tickets have SALE\_DATE after biz\_dt; 26 of them move from week 5 to week 6 and 4 from week 6 to week 7 | Clocks changed on 8 March 2026 (UTC-6 before, UTC-5 after), so a fixed offset is wrong for one of the two weeks. Tickets rung after midnight sit in the previous business date's file: build a week only after the file for the day after it has loaded. |

**Sheet: dim\_product**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| product\_key | integer | N | (none) | Look up gtin14 + id\_scope. Found: use that key. Not found: insert a row, next key. | Item with no upc (open keys 1622, 1623, 1624), or item\_id not in item.csv: -1 | Look up BOTH parts. Other members already have rows for many of the same store-assigned numbers (M03 has 00225001000006 as HAM OFF BONE SLCD). |
| gtin14 | char(14) | Y | item.upc, reached by tkt\_line.item\_id | Do not build it from scan\_cd: leading zeros are gone there. Use item.upc, text, by length:<br>a) 4 or 5 digits: PLU. Left pad to 14.<br>b) 8 digits, first digit 0 or 1: UPC-E. Expand to the 12-digit UPC-A as shown below, then left pad to 14. Padding the short form itself gives a wrong number.<br>c) … | -1 | Basketline codes already carry their check digit; TillPoint codes did not, so do not add one. Example: item 1507 upc 06032128 gives 00060200003218, the COLA CAN 12Z row we have. The 349 codes in item.csv longer than a PLU all pass their check digit, and all 230 items found in dim\_product have the … |
| id\_scope | char(3) | N | item.upc | 12 digits starting with 2 or 4: 'M07'. All others, PLUs included: 'G'.<br>origin\_cd C lines: scan\_cd of 11 characters starting with 2 or 4: 'M07'. All others: 'G'. | G with product\_key -1 | Basketline has no store item flag. Numbers starting 2 (scale labels) and 4 (store use) mean something only at the store. Test the first digit only on 12-digit codes: PLU 4011 starts with 4 and is common to everyone. |
| product\_desc | varchar(60) | N | item.item\_desc | Trim, upper case. First load only. | tkt\_line.ln\_desc |   |
| brand | varchar(40) | Y | item.brand | Trim. First load only. | NULL |   |
| size\_qty | numeric(8,2) | Y | item.size\_txt | Number part. First load only. | NULL | Always number, space, unit in this file, for example '5.3 OZ'. |
| size\_uom | varchar(6) | Y | item.size\_txt | Letter part, upper case. First load only. | NULL |   |
| sold\_by | char(2) | Y | item.sell\_uom | As is: EA or LB. First load only. | EA |   |
| category\_cd | char(4) | N | item.class\_cd, item.item\_id | Product already in the warehouse: leave it alone. New product: look up item\_id in xw\_category\_item first; if not there, class\_cd in xw\_category. | 9999 | Steward (Benjamin Mills) reviews new products on Fridays. A new item in a class marked (by product) that is not in xw\_category\_item goes to 9999 and his queue; do not guess from the class.<br>143 of Garza's products are new to the warehouse: 37 counter items with new label numbers, 1 store item and … |
| created\_dt | date | N | (none) | Load date on insert. |   |   |

**Sheet: fact\_ticket**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| ticket\_nk | varchar(30) | N | tkt.site\_id, tkt\_id, origin\_cd, biz\_dt, reg\_no, tkt\_no | origin\_cd N: STORE-BL-tkt\_id, for example 0701-BL-100001.<br>origin\_cd C: the TillPoint form, STORE-YYYYMMDD-REG(2)-tkt\_no(4) with biz\_dt, for example 0702-20260310-03-0001. | Reject | tkt\_no starts again at End of Day, which staff sometimes skip, so it is not safe in a key. tkt\_id is never reused at a site. On converted tickets tkt\_no is the TillPoint transaction number (1 upward each day), so the key matches the TillPoint one and the database will refuse a second copy of the … |
| store\_key | integer | N | tkt.site\_id, SALE\_DATE | xw\_site gives store\_nbr. dim\_store where store\_nbr matches and SALE\_DATE is between eff\_from and eff\_to. | Reject | 0702 changes version on 2026-03-12 (key 108 up to 11 March, 126 from 12 March), inside this export. Do not use is\_current. |
| sale\_date\_key | integer | N | tkt.closed\_utc | SALE\_DATE from R15 as YYYYMMDD. | Reject | Member Data Rules section 2: calendar date at the store when the ticket was closed. |
| sale\_ts\_local | timestamp | N | tkt.closed\_utc | SALE\_TS from R15. | Reject |   |
| register\_nbr | smallint | N | tkt.reg\_no | As is | Reject |   |
| ticket\_type\_cd | char(4) | N | tkt.tkt\_type | S: SALE. R: RTRN. | Not loaded (R1) | An exchange rung as a sale with a returned item on it stays SALE. |
| channel\_cd | char(4) | N | tkt.order\_src, origin\_cd | origin\_cd N: xw\_channel. origin\_cd C: UNKN. | UNKN | All 530 converted tickets say POS, against 12% web, phone or delivery on National's own Basketline tickets. The conversion filled it in, so it tells us nothing. |
| loyalty\_hash | char(64) | Y | tkt.loyalty\_ref | Only when loyalty\_ref is GM followed by 6 digits: SHA-256 of 'M07' + loyalty\_ref, hex, as before. Anything else: NULL. | NULL | The other values are 10-digit phone numbers. A phone number can be recovered from its SHA-256 by trying them all, so a hash does not meet section 4. Card numbers stay as they were, so card holders keep the same coded value as before the change (53 of the 56 cards seen on Basketline at National also … |
| line\_ct | smallint | N | tkt\_line | Count of lines loaded to fact\_sales\_line | 0 | Not tkt.ln\_ct, which counts voids and service desk lines. |
| merch\_net\_amt | numeric(10,2) | N | tkt\_line, tkt\_adj | SIGN x sum of NET over the lines loaded to fact\_sales\_line | 0 | Add up the rounded line values, so the two tables agree. |
| nonmerch\_amt | numeric(10,2) | N | tkt\_line.ext\_c | SIGN x sum of ext\_c over NOT MERCHANDISE lines (R7) | 0 | Deposits given back are negative in the file. Manufacturer coupons do not belong here. |
| tax\_amt | numeric(10,2) | N | tkt.tax\_tot\_c, tkt\_line.tax\_c | SIGN x (tax\_tot\_c + sum of INCL over the loaded lines) | 0 | tax\_tot\_c leaves out tax that is inside a shelf price. |
| tender\_total\_amt | numeric(10,2) | N | tkt\_tender.amt\_c, chg\_c | SIGN x sum of (amt\_c - chg\_c) | 0 | amt\_c is what was handed over, before change. Check per ticket: merch\_net\_amt + nonmerch\_amt + tax\_amt - sum of mfr\_coupon\_amt = tender\_total\_amt. It holds for all 1,355 loaded tickets (count a NULL coupon as 0). |
| source\_system\_cd | char(2) | N | tkt.origin\_cd | N: BL. C: TP. |   | Converted tickets hold TillPoint figures with TillPoint's meaning (net after every coupon). Marked TP, they follow the rest of the TillPoint history in any comparison. |
| load\_batch\_id | integer | N | (loader) | Batch that read the file |   |   |

**Sheet: fact\_sales\_line**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| ticket\_nk | varchar(30) | N | tkt | As fact\_ticket | Reject | Rows in: R8. NOT MERCHANDISE lines (R7) and voided pairs (R6) are not loaded here |
| line\_nbr | smallint | N | tkt\_line.ln\_no | As is | Reject | Gaps are normal where lines were left out. |
| store\_key | integer | N | tkt | As fact\_ticket | Reject |   |
| sale\_date\_key | integer | N | tkt.closed\_utc | As fact\_ticket | Reject |   |
| product\_key | integer | N | tkt\_line.item\_id, item.upc | As dim\_product | -1 |   |
| unit\_qty | numeric(9,2) | N | tkt\_line.qty | SIGN x qty | Reject | Basketline already writes 1 for anything weighed or sold by the pound. |
| weight\_lb | numeric(9,2) | Y | tkt\_line.net\_wt, ext\_c, unit\_pr\_c; item.sell\_uom | item.sell\_uom = EA: NULL.<br>sell\_uom = LB and net\_wt present: SIGN x net\_wt / 100.<br>sell\_uom = LB and net\_wt empty (scale label): SIGN x ext\_c / unit\_pr\_c, rounded half up to 2 decimals. | NULL | net\_wt is in hundredths of a pound and is filled only when the register did the weighing. On a counter label the pounds are the label price divided by the price per pound, right to within 0.01 lb at these prices. That is arithmetic on two figures the register sends, not an estimate. Converted lines … |
| gross\_sales\_amt | numeric(10,2) | N | tkt\_line.ext\_c, tax\_c, tax\_incl\_fl | SIGN x GROSS (R14)<br>origin\_cd C: ext\_c as is. | Reject | ext\_c is at unit\_pr\_c, the price in effect, so a shelf special is not a discount. Converted lines only have the amount after discounts and the column cannot be NULL, so gross = net there. That understates gross and discount for the 34 tickets of 10 March. See Open items 2. |
| retail\_disc\_amt | numeric(10,2) | N | tkt\_adj.amt\_c, adj\_cd, adj\_scope, ln\_no, mm\_grp | SIGN x DISC (R9 to R14)<br>origin\_cd C: 0. | 0 | Always equals gross\_sales\_amt - net\_sales\_amt. MCP and DGM are never in it. |
| net\_sales\_amt | numeric(10,2) | N | tkt\_line, tkt\_adj | SIGN x NET (R14)<br>origin\_cd C: ext\_c as is. | Reject | Before manufacturer coupons. This is the change from TillPoint. net\_sales\_amt less mfr\_coupon\_amt gives the old TillPoint figure. Converted lines are still on the old basis. |
| mfr\_coupon\_amt | numeric(10,2) | Y | tkt\_adj.amt\_c where adj\_cd = MCP or DGM | SIGN x COUPON (R10). No coupon on the line: 0.<br>origin\_cd C: NULL. | 0 | 0 means none; NULL means the feed cannot tell. MCX (coupon match) is the store's own money and is not face value, so it is not here. |
| tax\_amt | numeric(10,2) | Y | tkt\_line.tax\_c | SIGN x tax\_c, whatever tax\_incl\_fl says<br>origin\_cd C: NULL. | NULL | Converted tickets have tax on the ticket only. |
| cost\_amt | numeric(10,2) | Y | (none) | NULL | NULL | item.last\_case\_cost\_c is the latest invoice on the day of the export, not the cost on the sale date: 90 of the 373 items with a cost were last received after 14 March, the last business date in this export. Section 2 says leave it empty rather than put in something similar. Cost History (add-on … |
| promo\_fl | char(1) | N | tkt\_line.unit\_pr\_c, reg\_pr\_c; tkt\_adj | Y if unit\_pr\_c &lt; reg\_pr\_c, or DISC is not 0. Else N.<br>origin\_cd C: N. | N | A manufacturer coupon alone does not make it Y: the store still got its everyday price. Converted lines have both prices at zero. |
| source\_system\_cd | char(2) | N | tkt.origin\_cd | As fact\_ticket |   |   |
| load\_batch\_id | integer | N | (loader) | Batch that read the file |   |   |

**Sheet: fact\_tender**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| ticket\_nk | varchar(30) | N | tkt | As fact\_ticket | Reject | Only for tickets loaded to fact\_ticket. |
| tender\_seq | smallint | N | tkt\_tender.tnd\_no | As is | Reject |   |
| store\_key | integer | N | tkt | As fact\_ticket | Reject |   |
| sale\_date\_key | integer | N | tkt.closed\_utc | As fact\_ticket | Reject |   |
| tender\_cd | char(4) | N | tkt\_tender.tnd\_cd | xw\_tender | UNKN | Converted tickets have one row, code CV: UNKN. |
| tender\_amt | numeric(10,2) | N | tkt\_tender.amt\_c, chg\_c | SIGN x (amt\_c - chg\_c) | Reject | What the store kept. Negative on returns. |
| source\_system\_cd | char(2) | N | tkt.origin\_cd | As fact\_ticket |   |   |
| load\_batch\_id | integer | N | (loader) | Batch that read the file |   |   |

**Sheet: category\_week**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| fiscal\_year | smallint | N | dim\_date.fiscal\_year | By sale\_date\_key |   |   |
| fiscal\_week | smallint | N | dim\_date.fiscal\_week | By sale\_date\_key |   |   |
| store\_nbr | char(4) | N | dim\_store.store\_nbr | By store\_key |   | Group by store\_nbr, not store\_key: 0702 has two keys in week 6. |
| category\_cd | char(4) | N | dim\_product.category\_cd | By product\_key. One more row per store and week with 'ALL'. |   | ALL includes 9999. |
| net\_sales\_amt | numeric(12,2) | N | fact\_sales\_line.net\_sales\_amt | Sum |   | From the changeover this is before manufacturer coupons. See Open items 1. |
| gross\_sales\_amt | numeric(12,2) | N | fact\_sales\_line.gross\_sales\_amt | Sum |   |   |
| retail\_disc\_amt | numeric(12,2) | N | fact\_sales\_line.retail\_disc\_amt | Sum |   |   |
| mfr\_coupon\_amt | numeric(12,2) | Y | fact\_sales\_line.mfr\_coupon\_amt | Sum, skipping NULLs. NULL only if every line in the group is NULL. | NULL | National week 6 mixes TillPoint lines (NULL) with Basketline lines, so its figure covers sales from the afternoon of 10 March only. |
| unit\_qty | numeric(12,2) | N | fact\_sales\_line.unit\_qty | Sum |   |   |
| weight\_lb | numeric(12,2) | Y | fact\_sales\_line.weight\_lb | Sum, skipping NULLs. NULL only if every line in the group is NULL. | NULL |   |
| basket\_ct | integer | N | fact\_sales\_line.ticket\_nk, unit\_qty; fact\_ticket.ticket\_type\_cd | ticket\_type\_cd = SALE only. Add up unit\_qty per ticket within the category; count the tickets where the sum is above 0. ALL row: the same over all merchandise lines of the ticket, worked out from the lines. | 0 | A plain count of distinct tickets is wrong: it counts returns, and sales where the only unit was handed back. Do not add up the category rows to get ALL. |
| gross\_margin\_amt | numeric(12,2) | Y | fact\_sales\_line.net\_sales\_amt, cost\_amt | Sum of net less sum of cost. NULL if any line in the group has no cost. | NULL | NULL for every row with a Basketline line, so from week 5 at 0701 and week 6 at 0702, until Cost History is loaded. |

**Sheet: item\_week**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| fiscal\_year | smallint | N | dim\_date.fiscal\_year | By sale\_date\_key |   |   |
| fiscal\_week | smallint | N | dim\_date.fiscal\_week | By sale\_date\_key |   |   |
| member\_id | char(3) | N | dim\_store.member\_id | By store\_key |   |   |
| gtin14 | char(14) | N | dim\_product.gtin14 | id\_scope = 'G' only, and product\_key not -1 |   | Store items never go to brokers. Row -1 has id\_scope G but no number, so leave it out by key. |
| product\_desc | varchar(60) | N | dim\_product.product\_desc | As is |   |   |
| brand | varchar(40) | Y | dim\_product.brand | As is | NULL |   |
| category\_cd | char(4) | N | dim\_product.category\_cd | As is |   |   |
| net\_sales\_amt | numeric(12,2) | N | fact\_sales\_line.net\_sales\_amt | Sum |   | Same change of meaning as category\_week. Brokers receive this table, so they need the note too. |
| mfr\_coupon\_amt | numeric(12,2) | Y | fact\_sales\_line.mfr\_coupon\_amt | Sum, skipping NULLs. NULL only if every line in the group is NULL. | NULL |   |
| unit\_qty | numeric(12,2) | N | fact\_sales\_line.unit\_qty | Sum |   |   |
| avg\_unit\_price | numeric(9,4) | Y | fact\_sales\_line | Sum of net divided by sum of units | NULL if units are 0 | For products sold by the pound this is per weighing, as before. |
| store\_ct | smallint | N | fact\_sales\_line.store\_key | Count distinct store\_nbr with units above 0 |   | store\_nbr, not store\_key (0702 has two keys in week 6). Add up units per store\_nbr first. |

**Sheet: xw\_category**

| class\_cd | Basketline class | category\_cd | category\_nm | Products | Note |
|---|---|---|---|---|---|
| 110 | Fruta / Fruit | 1010 | Fresh Fruit | 10 |   |
| 120 | Verdura / Vegetables | 1020 | Fresh Vegetables &amp; Herbs | 11 |   |
| 130 | Organic Produce | (by product) | See xw\_category\_item | 9 | Organic fruit, vegetables and packaged salad share the class |
| 140 | Chiles y Hierbas | 1020 | Fresh Vegetables &amp; Herbs | 7 | Chiles and herbs here are all fresh |
| 150 | Cut Fruit &amp; Fresh Salsas | 1030 | Cut &amp; Packaged Produce | 4 |   |
| 210 | Carniceria Service Case | (by product) | See xw\_category\_item | 22 | Meat, marinated meat, cooked food and two cheeses share the counter |
| 220 | Packaged Meat | (by product) | See xw\_category\_item | 8 | Raw, cured and marinated |
| 230 | Chorizo y Embutidos | 2040 | Sausage, Bacon &amp; Lunch Meat | 3 |   |
| 240 | Brats, Franks &amp; Lunch Meat | 2040 | Sausage, Bacon &amp; Lunch Meat | 5 | Brats, wieners, lunch meat |
| 250 | Pescaderia | 2060 | Seafood | 4 |   |
| 310 | Cocina - Hot | 2510 | Deli Prepared | 7 | Hot food made in the store |
| 320 | Cocina - Cold | 2510 | Deli Prepared | 2 | Cold food made in the store |
| 330 | Quesos Counter | 3030 | Cheese | 3 | All cheese, including counter cheese |
| 340 | Cafe Bar | 2510 | Deli Prepared | 4 | Made in the store. Tax is in the price (R14) |
| 350 | Panaderia | 4030 | In-Store Bakery | 6 |   |
| 360 | Packaged Bread | 4020 | Packaged Bread &amp; Buns | 5 |   |
| 370 | Tortillas | 4010 | Tortillas &amp; Tostadas | 5 |   |
| 410 | Milk Cooler | (by product) | See xw\_category\_item | 9 | Cow's milk 3010, plant milks 3020. Bottle deposits 1176 and 1179 are not merchandise |
| 420 | Packaged Cheese | 3030 | Cheese | 6 |   |
| 430 | Crema &amp; Yogurt | (by product) | See xw\_category\_item | 8 | Plant-based yogurt goes to 3020 |
| 440 | Eggs &amp; Butter | 3050 | Eggs &amp; Butter | 4 |   |
| 450 | Cold Juice | 3060 | Refrigerated Juice &amp; Drinks | 4 |   |
| 510 | Abarrotes / Mexican Grocery | (by product) | See xw\_category\_item | 63 | Fourteen different categories |
| 520 | Natural Set | (by product) | See xw\_category\_item | 42 | Eighteen different categories |
| 530 | Canned Goods | (by product) | See xw\_category\_item | 10 | Vegetables, beans, soup, fish |
| 540 | Cereal &amp; Breakfast | 5010 | Cereal &amp; Breakfast | 5 |   |
| 550 | Baking &amp; Oil | 5070 | Baking &amp; Cooking Ingredients | 3 |   |
| 560 | Pasta | 5060 | Pasta &amp; Pasta Sauce | 3 |   |
| 570 | Snacks &amp; Cookies | (by product) | See xw\_category\_item | 7 | Cookies and crackers 5080, the rest 5090 |
| 580 | Candy Aisle | 5100 | Candy, Gum &amp; Chocolate | 2 |   |
| 590 | Condiments | 5040 | Salsa, Sauces &amp; Condiments | 3 |   |
| 595 | Rice &amp; Dry Beans | 5020 | Rice, Beans &amp; Grains | 2 |   |
| 610 | Soda | 6010 | Soft Drinks | 7 |   |
| 620 | Water &amp; Juice Aisle | (by product) | See xw\_category\_item | 6 | Water 6020, juice 6030 |
| 630 | Coffee &amp; Tea | 6040 | Coffee, Tea &amp; Cocoa | 3 |   |
| 640 | Cold Door Singles | (by product) | See xw\_category\_item | 10 | Soda, energy and sports, water, coffee |
| 650 | Beer Cave | (by product) | See xw\_category\_item | 7 | Alcohol-free lager (&lt;0.5%) and malta are 6010 |
| 655 | Growler Bar | 6060 | Beer, Cider &amp; Hard Seltzer | 2 | Filled in the store. Tax is in the price (R14) |
| 660 | Wine &amp; Liquor | 6070 | Wine &amp; Spirits | 2 |   |
| 710 | Frozen Food | (by product) | See xw\_category\_item | 6 | Meals 7010, plain vegetables and fruit 7020 |
| 720 | Ice Cream &amp; Paletas | 7030 | Ice Cream &amp; Novelties | 3 |   |
| 730 | Frozen Fish | 2060 | Seafood | 2 |   |
| 810 | Paper &amp; Wraps | 8010 | Paper, Foil &amp; Wraps | 3 |   |
| 820 | Cleaning | 8020 | Laundry &amp; Cleaning | 3 |   |
| 830 | Health &amp; Beauty | 8030 | Health &amp; Beauty | 2 |   |
| 840 | Baby | 8040 | Baby | 2 |   |
| 850 | Pet | 8050 | Pet | 2 |   |
| 860 | Candles &amp; Novelty | 8060 | General Merchandise | 2 |   |
| 870 | Cuaresma / Spring Display | (by product) | See xw\_category\_item | 16 | Seasonal display, placed by what each product is |
| 880 | Front End Racks | (by product) | See xw\_category\_item | 9 | Candy, energy shot, lip balm, batteries |
| 905 | Gift Cards | (none) | Not merchandise | 0 | To fact\_ticket.nonmerch\_amt |
| 910 | Envios | (none) | Not merchandise | 0 | To fact\_ticket.nonmerch\_amt |
| 915 | Recargas | (none) | Not merchandise | 0 | To fact\_ticket.nonmerch\_amt |
| 920 | Lottery | (none) | Not merchandise | 0 | To fact\_ticket.nonmerch\_amt |
| 925 | Transit | (none) | Not merchandise | 0 | To fact\_ticket.nonmerch\_amt |
| 930 | Round Up | (none) | Not merchandise | 0 | To fact\_ticket.nonmerch\_amt |
| 990 | Open Keys | 9999 | Unassigned | 3 | product\_key -1 |
| Total | Merchandise items in item.csv |   |   | 376 | 387 items less 9 service desk items and 2 bottle deposits |

**Sheet: xw\_category\_item**

| item\_id | Item | Brand | class\_cd | Basketline class | category\_cd | category\_nm | In dim\_product? | Note |
|---|---|---|---|---|---|---|---|---|
| 1053 | ORG BANANAS |   | 130 | Organic Produce | 1010 | Fresh Fruit | Yes, 11138 | Steward's category, unchanged |
| 1055 | ORG AVOCADO HASS SM |   | 130 | Organic Produce | 1010 | Fresh Fruit | Yes, 11156 | Steward's category, unchanged |
| 1058 | ORG APPLE GALA |   | 130 | Organic Produce | 1010 | Fresh Fruit | Yes, 10959 | Steward's category, unchanged |
| 1059 | ORG LEMON |   | 130 | Organic Produce | 1010 | Fresh Fruit | Yes, 10983 | Steward's category, unchanged |
| 1062 | ORG TOMATO ROMA |   | 130 | Organic Produce | 1020 | Fresh Vegetables &amp; Herbs | Yes, 10556 | Steward's category, unchanged |
| 1063 | ORG ONION YELLOW LG |   | 130 | Organic Produce | 1020 | Fresh Vegetables &amp; Herbs | Yes, 10075 | Steward's category, unchanged |
| 1065 | ORG CUCUMBER |   | 130 | Organic Produce | 1020 | Fresh Vegetables &amp; Herbs | Yes, 11326 | Steward's category, unchanged |
| 1068 | ORG SPRING MIX CLMSHL | Driftless Greens | 130 | Organic Produce | 1030 | Cut &amp; Packaged Produce | New | Packaged salad |
| 1069 | ORG BABY SPIN CLMSHL | Driftless Greens | 130 | Organic Produce | 1030 | Cut &amp; Packaged Produce | New | Packaged salad |
| 1080 | ARRACHERA SIN MARINAR |   | 210 | Carniceria Service Case | 2010 | Beef | New |   |
| 1082 | BISTEC DE RES DIEZMILLO |   | 210 | Carniceria Service Case | 2010 | Beef | New |   |
| 1085 | CARNE MOLIDA 80/20 |   | 210 | Carniceria Service Case | 2010 | Beef | New |   |
| 1086 | COSTILLA DE RES FLANKEN |   | 210 | Carniceria Service Case | 2010 | Beef | New |   |
| 1087 | LENGUA DE RES |   | 210 | Carniceria Service Case | 2010 | Beef | New |   |
| 1088 | CHAMBARETE C/HUESO |   | 210 | Carniceria Service Case | 2010 | Beef | New |   |
| 1089 | MACIZA DE PUERCO |   | 210 | Carniceria Service Case | 2020 | Pork | New |   |
| 1090 | CHULETA DE PUERCO |   | 210 | Carniceria Service Case | 2020 | Pork | New |   |
| 1092 | ESPINAZO DE PUERCO |   | 210 | Carniceria Service Case | 2020 | Pork | New |   |
| 1094 | PIERNA PUERCO S/HUESO |   | 210 | Carniceria Service Case | 2020 | Pork | New |   |
| 1095 | PANCITA DE PUERCO |   | 210 | Carniceria Service Case | 2020 | Pork | New | Raw pork belly |
| 1097 | PECHUGA DE POLLO S/H |   | 210 | Carniceria Service Case | 2030 | Poultry | New |   |
| 1098 | PIERNA Y MUSLO POLLO |   | 210 | Carniceria Service Case | 2030 | Poultry | New |   |
| 1099 | ALITAS DE POLLO |   | 210 | Carniceria Service Case | 2030 | Poultry | New |   |
| 1101 | ARRACHERA MARINADA CASA |   | 210 | Carniceria Service Case | 2050 | Marinated &amp; Value-Added Meat | New | Marinated |
| 1102 | PASTOR ADOBADO |   | 210 | Carniceria Service Case | 2050 | Marinated &amp; Value-Added Meat | New | Marinated |
| 1103 | POLLO ASADO MARINADO |   | 210 | Carniceria Service Case | 2050 | Marinated &amp; Value-Added Meat | New | Marinated |
| 1104 | FAJITA MIX RES/POLLO SEASONED |   | 210 | Carniceria Service Case | 2050 | Marinated &amp; Value-Added Meat | New | Seasoned mix of meats |
| 1105 | CHICHARRON C/CARNE READY TO EAT |   | 210 | Carniceria Service Case | 2510 | Deli Prepared | New | Cooked, sold ready to eat |
| 1108 | CARNITAS CALIENTES |   | 210 | Carniceria Service Case | 2510 | Deli Prepared | New | Cooked, sold ready to eat |
| 1109 | QUESO OAXACA CORTE |   | 210 | Carniceria Service Case | 3030 | Cheese | New | Cheese, though sold at the meat counter |
| 1110 | QUESO COTIJA CORTE |   | 210 | Carniceria Service Case | 3030 | Cheese | New | Cheese, though sold at the meat counter |
| 1218 | BACON HKRY 16Z | Stahlberg's | 220 | Packaged Meat | 2040 | Sausage, Bacon &amp; Lunch Meat | Yes, 11290 | Steward's category, unchanged |
| 1220 | GRND BEEF 90/10 1# BRK | Stahlberg's | 220 | Packaged Meat | 2010 | Beef | Yes, 10122 | Steward's category, unchanged |
| 1222 | BEEF PATTIES 4CT | Stahlberg's | 220 | Packaged Meat | 2010 | Beef | Yes, 10483 | Steward's category, unchanged |
| 1223 | PORK TENDERLN 1.25# | Stahlberg's | 220 | Packaged Meat | 2020 | Pork | Yes, 10944 | Steward's category, unchanged |
| 1224 | CHKN THIGH BNLS 1.5# | Kewaskum Hill Farms | 220 | Packaged Meat | 2030 | Poultry | Yes, 10523 | Steward's category, unchanged |
| 1227 | GRND TURKEY 1# | Kewaskum Hill Farms | 220 | Packaged Meat | 2030 | Poultry | Yes, 10005 | Steward's category, unchanged |
| 1229 | CHKN THIGH CHIPOTLE MARN 1.5# | Kewaskum Hill Farms | 220 | Packaged Meat | 2050 | Marinated &amp; Value-Added Meat | New | Marinated |
| 1230 | PORK TNDR TERIYAKI 1.25# | Stahlberg's | 220 | Packaged Meat | 2050 | Marinated &amp; Value-Added Meat | New | Marinated |
| 1168 | WHOLE MLK GAL | Cedar Fork Dairy | 410 | Milk Cooler | 3010 | Milk | Yes, 11330 | Steward's category, unchanged |
| 1169 | 2% MLK GAL | Cedar Fork Dairy | 410 | Milk Cooler | 3010 | Milk | Yes, 10827 | Steward's category, unchanged |
| 1170 | 1% MLK HG | Cedar Fork Dairy | 410 | Milk Cooler | 3010 | Milk | Yes, 10752 | Steward's category, unchanged |
| 1172 | CHOC MLK QT | Cedar Fork Dairy | 410 | Milk Cooler | 3010 | Milk | Yes, 11062 | Steward's category, unchanged |
| 1173 | WHL MLK GLASS 64Z | Two Creeks Farmstead | 410 | Milk Cooler | 3010 | Milk | New |   |
| 1175 | CHOC MLK GLASS 32Z | Two Creeks Farmstead | 410 | Milk Cooler | 3010 | Milk | New |   |
| 1181 | OATMLK ORIG 64Z | Prairie Oat Co | 410 | Milk Cooler | 3020 | Plant-Based Dairy | Yes, 10054 | Steward's category, unchanged |
| 1183 | OATMLK VAN 64Z | Prairie Oat Co | 410 | Milk Cooler | 3020 | Plant-Based Dairy | Yes, 10852 | Steward's category, unchanged |
| 1184 | ALMND UNSW 64Z | Orchard &amp; Vine | 410 | Milk Cooler | 3020 | Plant-Based Dairy | Yes, 10698 | Steward's category, unchanged |
| 1192 | CREMA MEXICANA 15Z | Rancho Las Palomas | 430 | Crema &amp; Yogurt | 3040 | Yogurt, Crema &amp; Cultured | Yes, 11045 | Steward's category, unchanged |
| 1193 | SOUR CRM 16Z | Cedar Fork Dairy | 430 | Crema &amp; Yogurt | 3040 | Yogurt, Crema &amp; Cultured | Yes, 10286 | Steward's category, unchanged |
| 1194 | YOG STRAW 5.3Z | Cedar Fork Dairy | 430 | Crema &amp; Yogurt | 3040 | Yogurt, Crema &amp; Cultured | Yes, 11276 | Steward's category, unchanged |
| 1196 | YOG PEACH 5.3Z | Cedar Fork Dairy | 430 | Crema &amp; Yogurt | 3040 | Yogurt, Crema &amp; Cultured | Yes, 10869 | Steward's category, unchanged |
| 1199 | YOG VAN 32Z | Cedar Fork Dairy | 430 | Crema &amp; Yogurt | 3040 | Yogurt, Crema &amp; Cultured | Yes, 10541 | Steward's category, unchanged |
| 1200 | YOG DRNK MANGO 7Z | Rancho Las Palomas | 430 | Crema &amp; Yogurt | 3040 | Yogurt, Crema &amp; Cultured | Yes, 11086 | Steward's category, unchanged |
| 1202 | COCO YOG VAN 5.3Z | Orchard &amp; Vine | 430 | Crema &amp; Yogurt | 3020 | Plant-Based Dairy | Yes, 10888 | Steward's category, unchanged |
| 1203 | ALMND YOG BLUB 5.3Z | Orchard &amp; Vine | 430 | Crema &amp; Yogurt | 3020 | Plant-Based Dairy | Yes, 11458 | Steward's category, unchanged |
| 1240 | CHIPOTLE ADOBO 7Z | Casa Morelos | 510 | Abarrotes / Mexican Grocery | 5030 | Canned Vegetables &amp; Tomatoes | Yes, 10299 | Steward's category, unchanged |
| 1243 | JALAP ENCURT 12Z | Casa Morelos | 510 | Abarrotes / Mexican Grocery | 5030 | Canned Vegetables &amp; Tomatoes | Yes, 10265 | Steward's category, unchanged |
| 1244 | HOMINY WHT 29Z | Casa Morelos | 510 | Abarrotes / Mexican Grocery | 5030 | Canned Vegetables &amp; Tomatoes | Yes, 10580 | Steward's category, unchanged |

… (173 more rows in the original file)

**Sheet: xw\_adjustment**

| adj\_cd | Basketline adjustment | Scope | Treat as | Goes to | Lowers net sales? | Step | Why | Rows on loaded tickets | Amount, \$ |
|---|---|---|---|---|---|---|---|---|---|
| ECP | E-coupon | L | Store discount | retail\_disc\_amt | Yes | R10 | Garza's own app offer (bill\_to STORE). An e-coupon, but not a manufacturer's. | 65 | 48 |
| MKD | Markdown sticker | L | Store discount | retail\_disc\_amt | Yes | R10 | Short-dated markdown, paid for by the store. | 57 | 170.31 |
| PRV | Price override | L | Store discount | retail\_disc\_amt | Yes | R10 | Taken off at the register. | 33 | 17.43 |
| VSD | Scan-down | L | Store discount | retail\_disc\_amt | Yes | R10 | The shopper pays the lower price and the supplier credits the store per unit. Under US GAAP a supplier's credit to one retailer for its own price cut lowers the cost of the goods; it is not sales. A manufacturer coupon is different: the shopper could use it at any store. The credit itself is not in … | 450 | 332.55 |
| MCX | Coupon match | L | Store discount | retail\_disc\_amt | Yes | R10 | bill\_to is blank in the code table. Svetlana (2 April): Garza's matches paper coupons up to \$1.50 on Wednesdays and Saturdays. Nobody repays it, so it is the store's discount. | 37 | 38.85 |
| MMX | Mix and match | G | Store discount | retail\_disc\_amt | Yes | R11 | Shared over the set. | 161 | 366.5 |
| EMP | Employee discount | T | Store discount | retail\_disc\_amt | Yes | R12 | Shared over eligible lines. | 63 | 301.66 |
| FIV | \$5 off \$50 | T | Store discount | retail\_disc\_amt | Yes | R12 | Shared over eligible lines. | 101 | 505 |
| SNR | Senior day | T | Store discount | retail\_disc\_amt | Yes | R12 | Shared over eligible lines. | 43 | 155.36 |
| MCP | Paper mfr coupon | L | Manufacturer coupon | mfr\_coupon\_amt | No | R10 | Repaid by the manufacturer (bill\_to CLEARINGHOUSE). | 197 | 256.85 |
| DGM | Digital mfr coupon | L | Manufacturer coupon | mfr\_coupon\_amt | No | R10 | Repaid by the manufacturer (bill\_to CLEARINGHOUSE). Digital, but not the store's. | 140 | 176.1 |

**Sheet: xw\_tender**

| tnd\_cd | Basketline tender | tender\_cd | Note |
|---|---|---|---|
| CA | Cash | CASH |   |
| CK | Check | CHCK |   |
| CR | Credit | CRED |   |
| DB | Debit | DEBT |   |
| QF | Quest - FoodShare | SNAP | SNAP benefits |
| QC | Quest - Cash | TANF | EBT cash |
| WI | WIC eCard | WIC |   |
| GC | Gift card | GIFT |   |
| HC | House charge | HOUS | Charge to a house account. The later payment is tkt\_type A and is not loaded |
| IC | Delivery partner | DLVP | Settled by the delivery partner |
| CV | Converted | UNKN | Converted tickets only. How the shopper paid was not carried over |

… (7 more sheets in the original file: xw\_channel, xw\_site, Source use, Checks, Worked example, Open items, item\_check)

## category\_week\_garza.csv

[Open the file](output/category_week_garza.csv) · CSV table, 8 KB

| fiscal\_year | fiscal\_week | store\_nbr | category\_cd | net\_sales\_amt | gross\_sales\_amt | retail\_disc\_amt | mfr\_coupon\_amt | unit\_qty | weight\_lb | basket\_ct | gross\_margin\_amt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026 | 5 | 0701 | 1010 | 340.25 | 347.66 | 7.41 | 0.00 | 95.00 | 165.31 | 86 |   |
| 2026 | 5 | 0701 | 1020 | 382.74 | 390.14 | 7.40 | 0.00 | 139.00 | 194.33 | 109 |   |
| 2026 | 5 | 0701 | 1030 | 274.97 | 282.97 | 8.00 | 0.00 | 53.00 |   | 41 |   |
| 2026 | 5 | 0701 | 2010 | 908.75 | 941.31 | 32.56 | 3.00 | 66.00 | 90.43 | 55 |   |
| 2026 | 5 | 0701 | 2020 | 197.75 | 212.20 | 14.45 | 0.00 | 29.00 | 44.75 | 27 |   |
| 2026 | 5 | 0701 | 2030 | 210.66 | 217.18 | 6.52 | 0.00 | 37.00 | 46.24 | 34 |   |
| 2026 | 5 | 0701 | 2040 | 802.81 | 858.73 | 55.92 | 36.40 | 115.00 | 56.06 | 94 |   |
| 2026 | 5 | 0701 | 2050 | 1094.39 | 1197.22 | 102.83 | 0.00 | 89.00 | 121.28 | 80 |   |
| 2026 | 5 | 0701 | 2060 | 863.35 | 888.69 | 25.34 | 0.00 | 67.00 | 37.77 | 53 |   |
| 2026 | 5 | 0701 | 2510 | 1287.05 | 1325.64 | 38.59 | 0.00 | 198.00 | 76.88 | 95 |   |
| 2026 | 5 | 0701 | 3010 | 298.68 | 305.77 | 7.09 | 23.95 | 83.00 |   | 59 |   |
| 2026 | 5 | 0701 | 3020 | 207.10 | 212.07 | 4.97 | 0.00 | 53.00 |   | 40 |   |
| 2026 | 5 | 0701 | 3030 | 853.22 | 877.35 | 24.13 | 15.00 | 122.00 | 68.50 | 96 |   |
| 2026 | 5 | 0701 | 3040 | 172.50 | 176.70 | 4.20 | 3.10 | 80.00 |   | 50 |   |
| 2026 | 5 | 0701 | 3050 | 211.95 | 224.52 | 12.57 | 3.00 | 48.00 |   | 44 |   |
| 2026 | 5 | 0701 | 3060 | 145.03 | 148.14 | 3.11 | 0.00 | 36.00 |   | 25 |   |
| 2026 | 5 | 0701 | 4010 | 343.83 | 363.30 | 19.47 | 0.00 | 110.00 |   | 89 |   |
| 2026 | 5 | 0701 | 4020 | 174.18 | 188.13 | 13.95 | 0.00 | 57.00 |   | 49 |   |
| 2026 | 5 | 0701 | 4030 | 418.73 | 435.25 | 16.52 | 0.00 | 298.00 |   | 79 |   |
| 2026 | 5 | 0701 | 5010 | 282.98 | 289.45 | 6.47 | 9.10 | 55.00 |   | 39 |   |
| 2026 | 5 | 0701 | 5020 | 428.32 | 445.10 | 16.78 | 0.00 | 130.00 |   | 96 |   |
| 2026 | 5 | 0701 | 5030 | 335.52 | 365.66 | 30.14 | 0.00 | 164.00 |   | 105 |   |
| 2026 | 5 | 0701 | 5035 | 130.00 | 134.97 | 4.97 | 0.00 | 53.00 |   | 39 |   |
| 2026 | 5 | 0701 | 5040 | 478.64 | 520.16 | 41.52 | 4.90 | 154.00 |   | 111 |   |
| 2026 | 5 | 0701 | 5050 | 257.60 | 264.54 | 6.94 | 0.00 | 76.00 |   | 54 |   |
| 2026 | 5 | 0701 | 5060 | 155.64 | 156.82 | 1.18 | 0.00 | 48.00 |   | 39 |   |
| 2026 | 5 | 0701 | 5070 | 591.55 | 603.99 | 12.44 | 0.00 | 151.00 |   | 97 |   |
| 2026 | 5 | 0701 | 5080 | 108.83 | 110.64 | 1.81 | 0.00 | 46.00 |   | 33 |   |
| 2026 | 5 | 0701 | 5090 | 348.48 | 399.06 | 50.58 | 3.25 | 104.00 |   | 78 |   |
| 2026 | 5 | 0701 | 5100 | 443.50 | 454.44 | 10.94 | 0.00 | 160.00 |   | 102 |   |
| 2026 | 5 | 0701 | 5110 | 158.63 | 165.83 | 7.20 | 0.00 | 47.00 |   | 36 |   |
| 2026 | 5 | 0701 | 5120 | 71.98 | 74.39 | 2.41 | 0.00 | 11.00 |   | 10 |   |
| 2026 | 5 | 0701 | 6010 | 376.74 | 405.78 | 29.04 | 0.00 | 132.00 |   | 88 |   |
| 2026 | 5 | 0701 | 6020 | 191.93 | 195.40 | 3.47 | 0.00 | 60.00 |   | 49 |   |
| 2026 | 5 | 0701 | 6030 | 204.74 | 214.63 | 9.89 | 0.00 | 67.00 |   | 53 |   |
| 2026 | 5 | 0701 | 6040 | 450.67 | 460.36 | 9.69 | 0.00 | 74.00 |   | 57 |   |
| 2026 | 5 | 0701 | 6050 | 126.05 | 132.44 | 6.39 | 15.45 | 46.00 |   | 37 |   |
| 2026 | 5 | 0701 | 6060 | 1140.60 | 1140.60 | 0.00 | 0.00 | 75.00 |   | 50 |   |
| 2026 | 5 | 0701 | 6070 | 177.90 | 177.90 | 0.00 | 0.00 | 10.00 |   | 7 |   |
| 2026 | 5 | 0701 | 7010 | 108.06 | 111.34 | 3.28 | 3.50 | 16.00 |   | 13 |   |
| 2026 | 5 | 0701 | 7020 | 85.15 | 87.83 | 2.68 | 0.00 | 17.00 |   | 16 |   |
| 2026 | 5 | 0701 | 7030 | 141.99 | 143.23 | 1.24 | 3.75 | 27.00 |   | 20 |   |
| 2026 | 5 | 0701 | 8010 | 192.84 | 197.26 | 4.42 | 9.50 | 24.00 |   | 19 |   |
| 2026 | 5 | 0701 | 8020 | 201.44 | 205.61 | 4.17 | 9.90 | 39.00 |   | 32 |   |
| 2026 | 5 | 0701 | 8030 | 75.94 | 76.83 | 0.89 | 7.40 | 17.00 |   | 16 |   |
| 2026 | 5 | 0701 | 8040 | 145.46 | 149.23 | 3.77 | 3.70 | 27.00 |   | 20 |   |
| 2026 | 5 | 0701 | 8050 | 38.81 | 38.95 | 0.14 | 0.45 | 5.00 |   | 6 |   |
| 2026 | 5 | 0701 | 8060 | 256.28 | 263.21 | 6.93 | 0.00 | 69.00 |   | 48 |   |
| 2026 | 5 | 0701 | 8070 | 121.26 | 122.94 | 1.68 | 1.75 | 6.00 |   | 6 |   |
| 2026 | 5 | 0701 | 9999 | 348.56 | 350.74 | 2.18 | 0.00 | 32.00 |   | 32 |   |
| 2026 | 5 | 0701 | ALL | 17364.03 | 18052.30 | 688.27 | 157.10 | 3717.00 | 901.55 | 490 |   |
| 2026 | 6 | 0701 | 1010 | 382.33 | 390.49 | 8.16 | 0.00 | 112.00 | 202.44 | 96 |   |
| 2026 | 6 | 0701 | 1020 | 410.84 | 422.46 | 11.62 | 0.00 | 140.00 | 211.36 | 122 |   |
| 2026 | 6 | 0701 | 1030 | 311.16 | 320.92 | 9.76 | 0.00 | 58.00 |   | 40 |   |
| 2026 | 6 | 0701 | 2010 | 1052.05 | 1095.47 | 43.42 | 4.50 | 81.00 | 110.80 | 75 |   |
| 2026 | 6 | 0701 | 2020 | 318.66 | 326.95 | 8.29 | 5.00 | 42.00 | 66.80 | 42 |   |
| 2026 | 6 | 0701 | 2030 | 233.56 | 241.76 | 8.20 | 0.00 | 42.00 | 46.52 | 42 |   |
| 2026 | 6 | 0701 | 2040 | 996.83 | 1067.63 | 70.80 | 40.20 | 141.00 | 66.51 | 116 |   |
| 2026 | 6 | 0701 | 2050 | 1383.16 | 1510.84 | 127.68 | 1.00 | 100.00 | 139.17 | 90 |   |

… (94 more rows in the original file)

## note\_to\_diana.docx

[Open the file](output/note_to_diana.docx) · Word document, 39 KB

**To:** Diana Dean, member reports **Date:** April 7, 2026 **For:** Amber Robinson, on leave from April 8

#### The short answer

**Yes, Gary can have March against last March by category, with sales worked out the old way in both years. It has to be a separate sheet, not his regular report.** In the regular report the sales figure changes from the day each store moved to Basketline, and it would show a jump that is not real.

The old system took every coupon off sales because it could not tell them apart. Our member rules say a manufacturer's coupon does not lower sales, because the manufacturer pays Garza's back. Basketline can tell them apart, so his figures now follow the rule. We should not make an exception for Gary: the other members see his numbers in the group comparison.

In the two-week test the new way adds about 1% to total sales. Some categories move far more: about 14% in Sports & Energy Drinks, and about 6% in Milk, Health & Beauty, Laundry & Cleaning and Baby. The test covers one register per store, so treat these as a guide.

#### What you can tell Gary

> *“You can have March this year against March last year, by category, with sales after all coupons in both years. It will come as its own sheet, marked that way. Please use that sheet for the bank, and do not set your regular report next to last year’s: from March 1 at Lincoln and March 10 at National it counts manufacturer coupons as sales, because you are paid back for them. Store coupons, coupon matching, senior day and scan-downs still come off sales, as they always have. We cannot show margin for this March yet. The sheet depends on Svetlana sending the full files by April 17.”*

**How the sheet is made.** This year: net sales minus manufacturer coupons (both are in the category table behind your report; count an empty coupon figure as zero). Last year: net sales as it stands. Four things to know before it goes to a bank:

- **“March” means our weeks 5 to 9:** March 1 to April 4 this year, March 2 to April 5 last year. Your report is weekly, so it cannot give the calendar month. I had no 2025 calendar in the folder, so please check last year’s dates.

- **Easter moved.** It was April 20 last year and April 5 this year, so the week before Easter falls inside this March and not last March. Some of the increase will be that.

- **National got bigger.** Our records show 7,600 square feet until March 11 and 9,100 from March 12.

- **Only a test is in hand.** It has register 3 at each store, to March 14. Do not give Gary or the bank any figure from it.

#### What will be different or missing in his reports

| **In the report**                | **From**                                      | **What he will see**                                                                                                                                                                              |
|----------------------------------|-----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Net sales                        | Lincoln March 1; National March 10, afternoon | Higher, because manufacturer coupons are no longer taken off. Earlier weeks stay as they were; we do not rewrite history.                                                                         |
| Manufacturer coupons             | Same                                          | Filled in for the first time. For National’s week of March 8 it covers only the days on Basketline.                                                                                               |
| Gross margin                     | Lincoln week 5; National week 6               | **Empty.** The files show what an item costs today, not on the day it was sold. It can be filled in later if Garza’s sends its cost history.                                                      |
| Household counts, where used     | Same as net sales                             | **Too low to use.** Three in four shoppers who identify themselves now give a phone number (587 of 764 in the test), and our rules do not let us keep one. Card holders still count.              |
| Categories                       | Same as net sales                             | 143 of his products are new to us, including the whole meat and cheese counter, which got new label numbers. Each has a category, but Benjamin Mills still has to review them, so a few may move. |
| National, morning of March 10    | That day only                                 | Sales are included, but with no discount or coupon detail. The old system’s files for that day never reached us.                                                                                  |
| Group comparison and broker file | Weeks 5 and 6 on                              | Garza’s sales rise for the same reason. Other members and brokers need to be told.                                                                                                                |

#### What is needed, and from whom

| **Who**  | **Decide or send**                                                                                                                                     | **By**                             | **Until then**                                                                                  |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|-------------------------------------------------------------------------------------------------|
| Diana    | Approve the report note below, and send it to everyone who gets Garza’s figures: Gary, the other members and the brokers. The member rules require it. | Before his first new week goes out | Hold Garza’s new weeks back                                                                     |
| Gary     | Say whether weeks 5 to 9, after all coupons and without margin, will do for the bank.                                                                  | April 17                           | We prepare it that way                                                                          |
| Svetlana | Full Basketline files: every register, both stores, from March 1 to now, then nightly.                                                                 | April 17                           | No March figures. Terrence starts the loader April 13, so later than this puts April 30 at risk |
| Svetlana | The old TillPoint files for National for March 10, all three registers, if they still exist.                                                           | April 17                           | We use the copy inside Basketline for that morning only                                         |
| Svetlana | Cost history from March 1 (an add-on export from Basketline).                                                                                          | When she can                       | Margin stays empty                                                                              |
| Svetlana | The GM card number, or a random member number, in place of phone numbers. Please also keep phone numbers out of the order notes.                       | Before nightly files start         | We drop the phone numbers; household counts stay low                                            |

One more point for Svetlana: Basketline’s installer told Amber the March files could be loaded as they are. They cannot. National’s March 1 to 9 is already in our reports from the old system and would be counted twice. We leave those days out; she need not do anything.

**Suggested report note:** “Garza’s Market: for sales rung on the new registers (Lincoln from March 1, 2026; National from March 10, 2026), net sales are before manufacturer coupons, as the Member Data Rules require. Earlier sales are after all coupons, so the two do not compare directly. Gross margin is not available for the new registers.”
