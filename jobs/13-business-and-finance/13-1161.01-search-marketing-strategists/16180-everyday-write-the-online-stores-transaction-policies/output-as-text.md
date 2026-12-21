# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## policy\_rollout\_settings\_labels\_changes.xlsx

[Open the file](output/policy_rollout_settings_labels_changes.xlsx) · Excel workbook, 42 KB

**Sheet: Start here**

| New shipping, returns and payment policies: site and Google |   |
|---|---|
| Everything here is for orders placed from Sunday, November 1, 2026. The finished web pages are in the separate Word file. |   |
| Tab | What it is for |
| MC shipping | Merchant Center shipping: seven policies, one per shipping label. Every value to key in. |
| MC returns | Merchant Center returns: three policies, one per return policy label. Also what clears each Google warning. |
| Labels to load | The bulk load sheet for Roger. 116 products, three columns, keyed on id. Nothing else on the tab. |
| Label check | The same 116 labels with the reason for each, and what checkout should charge for one of that item. |
| Site changes | All 14 spots in Roger’s text pull, plus 3 spots that need a line added. |
| Google Ads changes | All 21 assets, with sitelink lines shown separately. Character counts update if you edit the new text. |
| When | What to do |
| Week of Oct 19, 2026 | Roger: load the labels into the two Shopify fields. They change nothing a customer sees. After the next daily feed, check in Merchant Center that all 116 products show both labels. The new policies match on them, so this has to come first.<br>Amber: build the new ad text, paused or set to start Nov … |
| Sun Nov 1, 2026 | Switch everything on the same day: checkout rates, site text, Merchant Center, ads. In Merchant Center, save the seven shipping policies first, then delete “Standard US”. If it stays, Google can keep showing its lower price.<br>Then test checkout with a Nebraska address: one 50 lb box of clay … |
| Fri Nov 13, after noon | Merchant Center: change handling on the LIQ and CLAY policies from 1-2 to 1-5 days. Freeze season starts Sunday the 15th, and orders after noon Friday already fall in it. |
| Mon Feb 1, 2027 | Take the Holiday returns section off the Returns page. Anything still inside its normal 30 days is covered by the regular rule. |
| Tue Mar 16, 2027 | Merchant Center: change handling on LIQ and CLAY back to 1-2 days. Freeze season ends March 15. |
| Before each holiday season | Update the closed days and the holiday return dates on the Shipping page, the Returns page and in Merchant Center. |
| Assumption | Detail |
| Dry glaze and kiln wash | GL-1150, GL-1163, GL-1170, GL-1180 and KF-1070 are labeled REGULAR (30-day returns). They are powders, but the catalog does not put them under Dry Materials and the rates sheet lists dry glaze separately from dry packs. To make them final sale, change those five labels to FINAL on “Labels to load”, … |
| Merchant Center screens | Field names follow the October 12 printout. The live screens may word or order them a little differently. The values do not change. |
| Text Roger may not have found | His search did not include the old street address, so check the rest of the site for “67th” and “68106” (contact page, images, email templates). Also search for “same day”, “3 pm”, “check”, “store credit”, “cancel”, “tax” and “clearance”. |
| New products | Every new product needs both labels when it is created. Without a shipping label it matches none of the seven policies, and Google shows no shipping cost for it. |

**Sheet: MC shipping**

| Merchant Center: shipping settings from November 1, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Replaces the one policy there now, “Standard US”. Add seven policies, one per shipping label. Read down a column to key in one policy. Yellow cells change for freeze season. |   |   |   |   |   |   |   |
| 1. Each policy |   |   |   |   |   |   |   |
| Setting | STD | LIQ | CLAY | DRY | LGP | FRT | FRTV |
| Policy name | STD - Small items | LIQ - Liquids | CLAY - Moist clay | DRY - Dry bags 25 lb+ | LGP - Large parcel | FRT - Freight from Omaha | FRTV - Maker kilns freight |
| Country and currency | United States, USD | United States, USD | United States, USD | United States, USD | United States, USD | United States, USD | United States, USD |
| Products | Filter by shipping label | Filter by shipping label | Filter by shipping label | Filter by shipping label | Filter by shipping label | Filter by shipping label | Filter by shipping label |
| Shipping label is | STD | LIQ | CLAY | DRY | LGP | FRT | FRTV |
| Products that should match | 55 | 23 | 14 | 8 | 6 | 4 | 6 |
| Delivery area | The 49 entries in Zones A, B and C, section 2. Not all states. | The 49 entries in Zones A, B and C, section 2. Not all states. | The 49 entries in Zones A, B and C, section 2. Not all states. | The 49 entries in Zones A, B and C, section 2. Not all states. | The 49 entries in Zones A, B and C, section 2. Not all states. | The 49 entries in Zones A, B and C, section 2. Not all states. | The 49 entries in Zones A, B and C, section 2. Not all states. |
| Order cutoff | 12:00 PM | 12:00 PM | 12:00 PM | 12:00 PM | 12:00 PM | 12:00 PM | 12:00 PM |
| Cutoff time zone | Central | Central | Central | Central | Central | Central | Central |
| Handling time, Nov 1 | 1 to 2 business days | 1 to 2 business days | 1 to 2 business days | 1 to 2 business days | 1 to 2 business days | 2 to 4 business days | 15 to 25 business days |
| Handling time, Nov 15 to Mar 15 | 1 to 2 business days, no change | 1 to 5 business days | 1 to 5 business days | 1 to 2 business days, no change | 1 to 2 business days, no change | 2 to 4 business days, no change | 15 to 25 business days, no change |
| Handling days | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri |
| Transit time, Zone A | 1 to 2 business days | 1 to 2 business days | 1 to 2 business days | 1 to 2 business days | 1 to 2 business days | 2 to 4 business days | 2 to 4 business days |
| Transit time, Zone B | 2 to 4 business days | 2 to 4 business days | 2 to 4 business days | 2 to 4 business days | 2 to 4 business days | 3 to 6 business days | 3 to 6 business days |
| Transit time, Zone C | 3 to 5 business days | 3 to 5 business days | 3 to 5 business days | 3 to 5 business days | 3 to 5 business days | 5 to 8 business days | 5 to 8 business days |
| Transit days | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri | Mon-Fri |
| Shipping cost is set by | Order value | Order value | Order weight and zone | Order weight and zone | Zone, flat | Order weight and zone | Order weight and zone |
| Holiday closures | Nov 26, 2026<br>Nov 27, 2026<br>Dec 24, 2026<br>Dec 25, 2026<br>Jan 1, 2027 | Nov 26, 2026<br>Nov 27, 2026<br>Dec 24, 2026<br>Dec 25, 2026<br>Jan 1, 2027 | Nov 26, 2026<br>Nov 27, 2026<br>Dec 24, 2026<br>Dec 25, 2026<br>Jan 1, 2027 | Nov 26, 2026<br>Nov 27, 2026<br>Dec 24, 2026<br>Dec 25, 2026<br>Jan 1, 2027 | Nov 26, 2026<br>Nov 27, 2026<br>Dec 24, 2026<br>Dec 25, 2026<br>Jan 1, 2027 | Nov 26, 2026<br>Nov 27, 2026<br>Dec 24, 2026<br>Dec 25, 2026<br>Jan 1, 2027 | Nov 26, 2026<br>Nov 27, 2026<br>Dec 24, 2026<br>Dec 25, 2026<br>Jan 1, 2027 |
| 2. Delivery area and zones |   |   |   |   |   |   |   |
| Zone A (6) | NE, IA, KS, MN, MO, SD |   |   |   |   |   |   |
| Zone B (15) | AR, CO, IL, IN, KY, MI, MT, ND, NM, OH, OK, TN, TX, WI, WY |   |   |   |   |   |   |
| Zone C (27 states and DC) | AL, AZ, CA, CT, DC, DE, FL, GA, ID, LA, MA, MD, ME, MS, NC, NH, NJ, NV, NY, OR, PA, RI, SC, UT, VA, VT, WA, WV |   |   |   |   |   |   |
| Leave out | AK, HI, PR (quote by email only), military addresses and all other countries |   |   |   |   |   |   |
| 3. Shipping cost tables (USD). \$0.00 means free. |   |   |   |   |   |   |   |
| Policy | Based on | From | Up to | Zone A | Zone B | Zone C | Note |
| STD | Order value | \$0.00 | \$98.99 | 8.95 | 8.95 | 8.95 |   |
| STD | Order value | \$99.00 | and up | 0 | 0 | 0 | Free |
| LIQ | Order value | \$0.00 | \$98.99 | 8.95 | 8.95 | 8.95 |   |
| LIQ | Order value | \$99.00 | and up | 0 | 0 | 0 | Free |
| CLAY | Order weight | 0 lb | 55 lb | 19.95 | 29.95 | 44.95 |   |
| CLAY | Order weight | over 55 lb | 110 lb | 34.95 | 54.95 | 84.95 |   |
| CLAY | Order weight | over 110 lb | 220 lb | 59.95 | 99.95 | 159.95 |   |
| CLAY | Order weight | over 220 lb | 550 lb | 119 | 189 | 289 |   |
| CLAY | Order weight | over 550 lb | and up | No shipping | No shipping | No shipping | Quote only |
| DRY | Order weight | 0 lb | 55 lb | 19.95 | 29.95 | 44.95 |   |
| DRY | Order weight | over 55 lb | 110 lb | 34.95 | 54.95 | 84.95 |   |
| DRY | Order weight | over 110 lb | 220 lb | 59.95 | 99.95 | 159.95 |   |
| DRY | Order weight | over 220 lb | 550 lb | 119 | 189 | 289 |   |
| DRY | Order weight | over 550 lb | and up | No shipping | No shipping | No shipping | Quote only |
| LGP | Flat, per order | any | any | 29 | 39 | 55 |   |
| FRT | Order weight | 0 lb | 1,000 lb | 165 | 245 | 345 |   |
| FRT | Order weight | over 1,000 lb | and up | No shipping | No shipping | No shipping | Quote only |
| FRTV | Order weight | 0 lb | 1,000 lb | 165 | 245 | 345 |   |
| FRTV | Order weight | over 1,000 lb | and up | No shipping | No shipping | No shipping | Quote only |
| Type the top weight of each band exactly as shown (55, 110, 220, 550). A 50 lb box weighs 52 lb packed, so it lands in the first band. |   |   |   |   |   |   |   |
| If the screen has no “No shipping” choice, leave those bands out. No single product is over 550 lb of clay or 1,000 lb of freight (the heaviest is the FL-24 at 690 lb), so no listing is affected. |   |   |   |   |   |   |   |
| Merchant Center cannot add charges across groups the way checkout does (clay plus glaze, for example). A listing shows the cost of that one product, which will match checkout. |   |   |   |   |   |   |   |
| If a policy will not take different transit times by zone, do not split it into 21 policies. Use one range for the whole policy: 1 to 5 days for STD, LIQ, CLAY, DRY and LGP; 2 to 8 days for FRT and FRTV. |   |   |   |   |   |   |   |
| 4. What to do with the settings there now |   |   |   |   |   |   |   |
| Setting | Now | Change |   |   |   |   |   |
| Business address | 8814 F Street, Omaha, NE 68127 | Fine as is. |   |   |   |   |   |
| Customer service | orders@papiocreekclay.com, 402-555-0148 | Fine as is. |   |   |   |   |   |
| Shipping policy “Standard US” | All products, all states, 3:00 PM cutoff, 0-1 handling, 2-5 transit, \$7.95 under \$75.00, free at \$75.00 | Delete it once the seven new policies are saved. Same day, not before and not later. |   |   |   |   |   |

**Sheet: MC returns**

| Merchant Center: return settings from November 1, 2026 |   |   |   |   |
|---|---|---|---|---|
| Three policies, one per return policy label. Edit the one there now into REGULAR, then add the other two. |   |   |   |   |
| Setting | Now (“Default”) | REGULAR | EQUIPMENT | FINAL |
| Policy name | Default | Regular 30-day | Equipment 15-day | Final sale |
| Country | United States | United States | United States | United States |
| Products | All products (no label filter) | Filter by return policy label | Filter by return policy label | Filter by return policy label |
| Return policy label is | (none) | REGULAR | EQUIPMENT | FINAL |
| Products that should match | 116 | 59 | 16 | 41 |
| Returns accepted | Yes | Yes | Yes | No |
| Exchanges accepted | Yes | No | No | No |
| Product condition | New | New (unused, unopened, original packaging) | New (never fired or used, original crate or carton) | Not asked when returns are off |
| Return window | 30 days | 30 days from delivery | 15 days from delivery | Not asked when returns are off |
| Return method | By mail | By mail, and in store (counter, 8814 F Street) | By mail, and in store (counter, 8814 F Street) | Not asked when returns are off |
| Return label | Customer’s responsibility | Customer’s responsibility | Customer’s responsibility | Not asked when returns are off |
| Return shipping cost | Customer pays | Customer pays (actual cost, not a fixed fee) | Customer pays (actual cost, not a fixed fee) | Not asked when returns are off |
| Restocking fee | None | None | 20% of the item price | Not asked when returns are off |
| Refund processing time | 14 days | 7 days | 7 days | Not asked when returns are off |
| Holiday return window | Not set | Orders placed Nov 1, 2026 to Dec 24, 2026: returns accepted through Jan 31, 2027 | Not set | Not asked when returns are off |
| Return policy URL | https://papiocreekclay.com/policies/refund-policy | https://papiocreekclay.com/policies/refund-policy | https://papiocreekclay.com/policies/refund-policy | https://papiocreekclay.com/policies/refund-policy |
| If Merchant Center will not put a label filter on the default policy, leave REGULAR as the default with no filter. EQUIPMENT and FINAL will still override it on their own products. |   |   |   |   |
| If the screen asks about defective items: we accept damaged, wrong or defective items on every product, FINAL included (5 days for damaged, wrong or short, 30 days for not working). Do not turn on “defective only” for REGULAR or EQUIPMENT. |   |   |   |   |
| The holiday field takes one end date. An order delivered after Jan 1 keeps its normal 30 days, which runs past Jan 31. The Returns page says so; the field cannot. |   |   |   |   |
| What clears each “Needs attention” warning |   |   |   |   |
| Google’s warning |   | What fixes it |   |   |
| 38 products show a lower shipping cost in Merchant Center than at checkout |   | The CLAY, DRY, LGP, FRT and FRTV policies. Those labels cover 14 + 8 + 6 + 4 + 6 = 38 products, the same count Google gives. |   |   |
| Return window on the website (14 days) does not match Merchant Center (30 days), all products |   | The new Returns page and the three policies give the same windows: 30 days, 15 days, or no returns. The old 14-day lines on the FAQ, clay pages and order email also go (see Site changes). |   |   |
| Restocking fee on the website is not in Merchant Center |   | 20% in the EQUIPMENT policy and on the Returns page. The old 15% (Returns page) and 25% (kiln pages) both go. |   |   |

**Sheet: Labels to load**

| id | shipping\_label | return\_policy\_label |
|---|---|---|
| CL-1013 | CLAY | FINAL |
| CL-1020 | CLAY | FINAL |
| CL-1030 | CLAY | FINAL |
| CL-1040 | CLAY | FINAL |
| CL-1050 | CLAY | FINAL |
| CL-1060 | CLAY | FINAL |
| CL-1070 | CLAY | FINAL |
| CL-1083 | CLAY | FINAL |
| CL-1090 | CLAY | FINAL |
| CL-1100 | CLAY | FINAL |
| CL-1110 | CLAY | FINAL |
| CL-1120 | CLAY | FINAL |
| CL-1130 | CLAY | FINAL |
| CL-1140 | CLAY | FINAL |
| DM-1013 | DRY | FINAL |
| DM-1020 | DRY | FINAL |
| DM-1030 | DRY | FINAL |
| DM-1040 | DRY | FINAL |
| DM-1050 | DRY | FINAL |
| DM-1060 | DRY | FINAL |
| DM-1070 | DRY | FINAL |
| DM-1083 | DRY | FINAL |
| DM-1090 | STD | FINAL |
| DM-1100 | STD | FINAL |
| DM-1110 | STD | FINAL |
| DM-1120 | STD | FINAL |
| DM-1130 | STD | FINAL |
| DM-1140 | STD | FINAL |
| DM-1153 | STD | FINAL |
| DM-1160 | STD | FINAL |
| DM-1170 | STD | FINAL |
| DM-1180 | STD | FINAL |
| GL-1010 | LIQ | REGULAR |
| GL-1020 | LIQ | REGULAR |
| GL-1030 | LIQ | REGULAR |
| GL-1043 | LIQ | REGULAR |
| GL-1050 | LIQ | REGULAR |
| GL-1060 | LIQ | REGULAR |
| GL-1070 | LIQ | REGULAR |
| GL-1080 | LIQ | REGULAR |
| GL-1090 | LIQ | REGULAR |
| GL-1100 | LIQ | REGULAR |
| GL-1113 | LIQ | REGULAR |
| GL-1120 | LIQ | REGULAR |
| GL-1130 | LIQ | FINAL |
| GL-1140 | LIQ | REGULAR |
| UG-1010 | LIQ | REGULAR |
| UG-1020 | LIQ | REGULAR |
| UG-1030 | LIQ | REGULAR |
| UG-1043 | LIQ | REGULAR |
| UG-1050 | LIQ | REGULAR |
| UG-1060 | LIQ | REGULAR |
| SL-1010 | LIQ | REGULAR |
| SL-1020 | LIQ | REGULAR |
| ST-1010 | LIQ | REGULAR |
| GL-1150 | STD | REGULAR |
| GL-1163 | STD | REGULAR |
| GL-1170 | STD | REGULAR |
| GL-1180 | STD | REGULAR |

… (57 more rows in the original file)

**Sheet: Label check**

| Why each product got its labels |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Charges are for one unit ordered alone at the current price (sale price if there is one). Use them to spot check Merchant Center against checkout. |   |   |   |   |   |   |   |   |   |   |   |   |
| id | Product | Catalog category | Packed lb | Ships from | Clearance | Shipping label | Why | Return label | Why | Zone A | Zone B | Zone C |
| CL-1013 | Prairie White Stoneware, Cone 6 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1020 | Loess Buff Stoneware, Cone 6 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1030 | Sandhills Speckle Stoneware, Cone 6 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1040 | Elkhorn Red Earthenware, Cone 04 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1050 | Low-Fire White, Cone 04 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1060 | Niobrara Porcelain, Cone 6 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1070 | Raku Sculpture Body w/ Grog, Cone 04-6 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1083 | Wood-Fire Stoneware, Cone 10 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1090 | Dark Chocolate Stoneware, Cone 6 - Moist Clay, 50 lb Box (2 x 25 lb) | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1100 | Niobrara Porcelain, Cone 10 - Moist Clay, 25 lb Bag | Clay &gt; Moist | 26.5 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1110 | Cone 6 Clay Sampler - Moist Clay, 5 x 5 lb | Clay &gt; Moist | 27 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1120 | Classroom Earthenware - Moist Clay, 50 lb Box | Clay &gt; Moist | 52 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1130 | Air-Dry Modeling Clay, White, 10 lb | Clay &gt; Moist | 11 | Omaha |   | CLAY | Moist clay, any size | FINAL | Clay | 19.95 | 29.95 | 44.95 |
| CL-1140 | Cone 10 Reclaim Blend (Discontinued) - Moist Clay, 50 lb Box | Clay &gt; Moist | 52 | Omaha | Yes | CLAY | Moist clay, any size | FINAL | Clearance, whatever it is | 19.95 | 29.95 | 44.95 |
| DM-1013 | EPK Kaolin - 50 lb Bag | Dry Materials &gt; Bulk | 51 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1020 | Silica 325 Mesh - 50 lb Bag | Dry Materials &gt; Bulk | 51 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1030 | Potash Feldspar - 50 lb Bag | Dry Materials &gt; Bulk | 51 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1040 | Ball Clay - 50 lb Bag | Dry Materials &gt; Bulk | 51 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1050 | Fireclay, 35 Mesh - 50 lb Bag | Dry Materials &gt; Bulk | 51 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1060 | Talc - 50 lb Bag | Dry Materials &gt; Bulk | 51 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1070 | Grog, Medium 20/48 - 25 lb Bag | Dry Materials &gt; Bulk | 26 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1083 | Bentonite - 25 lb Bag | Dry Materials &gt; Bulk | 26 | Omaha |   | DRY | Dry material in a bag of 25 lb or more | FINAL | Dry material, any size | 19.95 | 29.95 | 44.95 |
| DM-1090 | EPK Kaolin - 5 lb | Dry Materials &gt; Small Pack | 5.5 | Omaha |   | STD | Packed weight 5.5 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1100 | Silica 325 Mesh - 5 lb | Dry Materials &gt; Small Pack | 5.5 | Omaha |   | STD | Packed weight 5.5 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1110 | Gerstley Borate - 5 lb | Dry Materials &gt; Small Pack | 5.5 | Omaha |   | STD | Packed weight 5.5 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1120 | Whiting - 5 lb | Dry Materials &gt; Small Pack | 5.5 | Omaha |   | STD | Packed weight 5.5 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1130 | Red Iron Oxide - 1 lb | Dry Materials &gt; Small Pack | 1.3 | Omaha |   | STD | Packed weight 1.3 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1140 | Cobalt Carbonate - 1/4 lb | Dry Materials &gt; Small Pack | 0.5 | Omaha |   | STD | Packed weight 0.5 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1153 | Copper Carbonate - 1 lb | Dry Materials &gt; Small Pack | 1.3 | Omaha |   | STD | Packed weight 1.3 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1160 | Frit 3134 - 5 lb | Dry Materials &gt; Small Pack | 5.5 | Omaha |   | STD | Packed weight 5.5 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1170 | Tin Oxide - 1 lb | Dry Materials &gt; Small Pack | 1.3 | Omaha |   | STD | Packed weight 1.3 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| DM-1180 | Plaster, Pottery Grade - 10 lb | Dry Materials &gt; Small Pack | 10.8 | Omaha |   | STD | Packed weight 10.8 lb, under 40 | FINAL | Dry material, any size | 8.95 | 8.95 | 8.95 |
| GL-1010 | Bluestem Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1020 | Cottonwood Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1030 | Rust Belt Red Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1043 | Meadowlark Yellow Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1050 | Milk Glass Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1060 | Storm Front Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1070 | Switchgrass Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1080 | Iron Saddle Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1090 | Clear Gloss Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1100 | Satin White Brushing Glaze, Cone 6 - Pint | Glazes &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1113 | Clear Gloss Dipping Glaze, Cone 6 - Gallon | Glazes &gt; Liquid | 12.5 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1120 | Satin White Dipping Glaze, Cone 6 - Gallon | Glazes &gt; Liquid | 12.5 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1130 | Harvest Moon Brushing Glaze, Cone 6 (Old Label) - Pint | Glazes &gt; Liquid | 1.9 | Omaha | Yes | LIQ | Sold wet in a jar or jug | FINAL | Clearance, whatever it is | 8.95 | 8.95 | 8.95 |
| GL-1140 | Cone 6 Glaze Starter Set - 6 Pints | Glazes &gt; Liquid | 11.6 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 0 | 0 | 0 |
| UG-1010 | Black Underglaze - 2 oz | Underglazes &gt; Liquid | 0.3 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| UG-1020 | Cobalt Blue Underglaze - 2 oz | Underglazes &gt; Liquid | 0.3 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| UG-1030 | Leaf Green Underglaze - 2 oz | Underglazes &gt; Liquid | 0.3 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| UG-1043 | Brick Underglaze - 2 oz | Underglazes &gt; Liquid | 0.3 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| UG-1050 | White Underglaze - 2 oz | Underglazes &gt; Liquid | 0.3 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| UG-1060 | Underglaze Classroom Set - 12 x 2 oz | Underglazes &gt; Liquid | 3.4 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| SL-1010 | Porcelain Casting Slip, Cone 6 - Gallon | Slips &gt; Liquid | 14 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| SL-1020 | White Engobe - Pint | Slips &gt; Liquid | 1.9 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| ST-1010 | Wax Resist, Water-Based - Pint | Studio Supplies &gt; Liquid | 1.4 | Omaha |   | LIQ | Sold wet in a jar or jug | REGULAR | Not equipment, not final sale | 8.95 | 8.95 | 8.95 |
| GL-1150 | Clear Gloss Dry Glaze, Cone 6 - 10 lb | Glazes &gt; Dry | 10.8 | Omaha |   | STD | Packed weight 10.8 lb, under 40 | REGULAR | Judgment call: dry powder, but not in the Dry Materials category | 8.95 | 8.95 | 8.95 |
| GL-1163 | Tenmoku Dry Glaze, Cone 10 - 10 lb | Glazes &gt; Dry | 10.8 | Omaha |   | STD | Packed weight 10.8 lb, under 40 | REGULAR | Judgment call: dry powder, but not in the Dry Materials category | 8.95 | 8.95 | 8.95 |

… (73 more rows in the original file)

**Sheet: Site changes**

| Every place on the site: what it says now and the new wording |   |   |   |   |   |
|---|---|---|---|---|---|
| Change = replace the text. OK = leave it. Add = there is nothing there now and there should be. New wording is for customers; the last column is for Roger. |   |   |   |   |   |
| # | Where | Status | Says now | New wording | Notes for Roger |
| 1 | Announcement bar<br>Theme header, every page | Change | FREE SHIPPING on all orders over \$75! | FREE SHIPPING on \$99+ of tools, glazes and small items. Clay, dry bags, large items and freight not included. | Link the bar to the Shipping page. |
| 2 | Footer<br>Theme footer, every page | Change | 30-day money-back guarantee  ·  Same-day shipping  ·  Papio Creek Clay &amp; Kiln Supply, 4417 S 67th St, Omaha NE  ·  402-555-0148 | 30-day returns on regular items  ·  Shipping  ·  Returns &amp; Refunds  ·  Payment &amp; Order Security  ·  Papio Creek Clay &amp; Kiln Supply, 8814 F Street, Omaha, NE 68127  ·  orders@papiocreekclay.com  ·  returns@papiocreekclay.com  ·  402-555-0148, Mon-Fri 9 to 4:30 Central | Link the three page names to /policies/shipping-policy, /policies/refund-policy and /pages/payment-security. “Money-back guarantee” and “Same-day shipping” both go. Old address fixed. |
| 3 | Returns page<br>/policies/refund-policy | Change | Returns &amp; Exchanges<br>If you are not 100% satisfied, return your item within 14 days of purchase for a refund or exchange. Items must be in new condition.<br>Opened materials may be returned for store credit.<br>Kilns, wheels and large equipment are subject to a 15% restocking fee.<br>Ship … | Replace the whole page with “Returns &amp; Refunds” from the Word file. | Same address as now. Old street address, 14 days, 15% fee, store credit, exchanges and 2-3 week refunds all go with it. |
| 4 | Shipping page<br>/policies/shipping-policy | Change | We ship to all 50 states and Canada!<br>Flat rate shipping is \$7.95. Orders over \$75 ship free.<br>Orders received by 3 pm ship the same day. Most orders arrive in 2-5 days.<br>Heavy items may have an additional shipping charge. We will contact you.<br>We are not responsible for packages lost or … | Replace the whole page with “Shipping” from the Word file. | Same address as now. |
| 5 | FAQ: Alaska, Hawaii, Canada<br>/pages/faq | Change | Q: Do you ship to Alaska, Hawaii or Canada?<br>A: Yes! Same rates as everyone else. | Q: Do you ship to Alaska, Hawaii or Canada?<br>A: Alaska, Hawaii and Puerto Rico: by quote. Email orders@papiocreekclay.com with what you want and your address, and we will ship it if it makes sense. Canada: no. We do not ship outside the United States or to APO/FPO addresses. The lower 48 states … |   |
| 6 | FAQ: opened glaze<br>/pages/faq | Change | Q: I opened a glaze and don't like the color. Can I return it?<br>A: Sure, send it back within 14 days and we'll give you store credit. | Q: I opened a glaze and don’t like the color. Can I return it?<br>A: We cannot take back opened glaze. A color that fires differently from the photo is not a defect, because it depends on your clay, your kiln and how you apply and fire it. Please fire a test tile first. Unopened glaze can come back … |   |
| 7 | FAQ: payment<br>/pages/faq | Change | Q: How can I pay?<br>A: Credit card, PayPal, or mail us a check or money order. Orders paid by check ship when the check clears. | Q: How can I pay?<br>A: Visa, Mastercard, American Express, Discover, PayPal, Apple Pay, Google Pay or Shop Pay, in US dollars. Public schools, colleges and nonprofits can use a purchase order of \$100 or more, net 30. We do not take personal checks or money orders. See Payment &amp; Order Security … | Link “Payment &amp; Order Security” to /pages/payment-security. If check or money order is still a payment choice at checkout, turn it off too. |
| 8 | Kiln pages<br>Shows on all kiln pages | Change | Kilns ship in 7-10 business days. Freight is a flat \$125. 25% restocking fee on returned kilns. Please have someone available to help unload. | When it ships: Kilns built to order ship straight from the maker, Corvane, in 3 to 5 weeks (15 to 25 business days), plus 2 to 8 business days in transit. Two kilns ship from Omaha: the CV-6 in 1 to 2 business days and the CV-1018 floor model in 2 to 4 business days, plus transit.<br>What shipping … | One template runs on all 8 kiln pages, so the text covers the six maker kilns, the CV-6 and the floor model. When the floor model sells, take out the parts about it. Link “Shipping”. |
| 9 | Moist clay pages<br>Shows on all moist clay pages | Change | Clay ships flat rate, \$19 per box. Unopened boxes may be returned within 14 days. | Shipping goes by the total packed weight of the clay and dry bags in your order, and by your state. One 50 lb box is \$19.95, \$29.95 or \$44.95. Two boxes are \$34.95, \$54.95 or \$84.95. See Shipping for the full table. Clay does not count toward free shipping.<br>From November 15 to March 15, clay … | Link “Shipping”. |
| 10 | Glaze, underglaze and slip pages<br>Shows on all glaze, underglaze and slip pages | Change | Please note: we do not ship liquids December through February. | We ship liquids all year. From November 15 to March 15, they leave on Mondays and Tuesdays only, so nothing sits in a trailer over a weekend. If the forecast low on the route is under 20°F, we hold your order and email you. If a liquid arrives frozen, we treat it as damaged and cover it, unless you … | If this template also shows on the four dry glaze pages (GL-1150, GL-1163, GL-1170, GL-1180), the text is still true there. It only speaks about liquids and opened jars. |
| 11 | Cart page note<br>Theme cart | Change | Order by 3 pm for same-day shipping. Free shipping over \$75. | Order by 12 noon Central to count as today. Most orders ship in 1 to 2 business days. Clay and liquids can take up to 5 from November 15 to March 15. Freight from Omaha takes 2 to 4, and built-to-order kilns take 3 to 5 weeks. Free shipping when your tools, glazes and other small items total \$99 or … | Link “Free shipping” to the Shipping page. |
| 12 | Order confirmation email<br>Shopify &gt; Notifications | Change | Thanks for your order! It will ship today or tomorrow. Changed your mind? Exchanges are free for 14 days. | Thanks for your order! Here is when it ships:<br>- Most items: 1 to 2 business days<br>- Moist clay and liquids, November 15 to March 15: 1 to 5 business days<br>- Freight from Omaha: 2 to 4 business days<br>- Kilns built to order: 3 to 5 weeks (15 to 25 business days)<br>Transit time is extra. … | Link “Returns &amp; Refunds” to /policies/refund-policy. |
| 13 | Terms of Service, section 6<br>/policies/terms-of-service | Change | 6. Orders over \$1,000 with a shipping address different from the billing address are held for verification. We may ask you to email a photo of the front of your card and your ID before we release the order. | 6. We check some orders before they ship. If yours is one of them, we will call you from 402-555-0148. Most checks are cleared within 1 business day. If we cannot reach you within 3 business days, we will cancel the order and refund it in full. We will never ask for your full card number, your … | Section 6 only. The rest of the Terms is with the attorney. The dollar amounts are left out on purpose. |
| 14 | Schools page<br>/pages/schools | OK | We welcome school purchase orders. Net 30. \$100 minimum. Email your PO to orders@papiocreekclay.com. | No change | Net 30, \$100 minimum and the email address are all correct. Optional, to save Mary a reply: add “Include the ship-to address, a contact name and your tax ID.” |
| A | Wax resist page (ST-1010) | Add | (nothing there now) | We ship liquids all year. From November 15 to March 15, they leave on Mondays and Tuesdays only, so nothing sits in a trailer over a weekend. If the forecast low on the route is under 20°F, we hold your order and email you. If a liquid arrives frozen, we treat it as damaged and cover it, unless you … | It ships as a liquid, but it sits under Studio Supplies, so the glaze template does not reach it. |
| B | Dry materials, kiln electrical parts and clearance pages | Add | (nothing there now) | Final sale: this item cannot be returned. If it arrives damaged, wrong or not working, we will make it right. See Returns &amp; Refunds. | Today nothing on these pages tells the buyer before they pay. Covers 18 dry materials, 6 electrical parts and 4 clearance items. Moist clay already has it in #9. Link “Returns &amp; Refunds”. |
| C | Equipment pages other than kilns | Add | (nothing there now) | Equipment can be returned within 15 days of delivery if it has never been used and is in the original crate or carton. A 20% restocking fee applies and you pay the return shipping. Email returns@papiocreekclay.com for a return number first. | 9 products: wheels, stool, slab rollers, extruder, vent, ware cart. Today the fee shows only on the Returns page. |

**Sheet: Google Ads changes**

| Every Google Ads asset: what it says now and the new wording |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Limits: callout 25, sitelink text 25, sitelink description 35, headline 30, description 90, snippet value 25. Counts are live. |   |   |   |   |   |   |   |   |   |
| Asset | Type | Level or campaign | Status | Says now | New wording | Length | Limit | Fits? | Why |
| A201 | Callout | Account | Change | Free Shipping Over \$75 | Most Items Ship Free \$99+ | 25 | 25 | Yes | Free shipping starts at \$99 and leaves out clay, dry bags, large items and freight. Also move this from Account to the Brand and Glaze campaigns only, so it never shows beside a kiln or clay ad. |
| A202 | Callout | Account | Change | 30-Day Money Back | 30-Day Returns, See Terms | 25 | 25 | Yes | Equipment is 15 days with a fee, and clay is final sale. Also move this from Account to the Brand and Glaze campaigns only. |
| A203 | Callout | Account | Change | Same-Day Shipping | Shipping Damage Covered | 23 | 25 | Yes | No shipping speed is true for everything we sell, and this shows beside every ad. Damage cover is true for every product. |
| A204 | Callout | Account | OK | Family Owned in Omaha | No change | 21 | 25 | Yes | No policy claim. |
| A205 | Callout | Account | OK | School POs Welcome | No change | 18 | 25 | Yes | Still true. |
| A206 | Callout | Kilns - Search (paused) | Change | Free Kiln Shipping | Curbside Liftgate Freight | 25 | 25 | Yes | Kilns never ship free. It is paused, but fix it now so nobody switches the old text back on. |
| A207 | Sitelink text | Account | OK | Shipping &amp; Returns | No change | 18 | 25 | Yes | Page address is unchanged. |
| A207 | Sitelink description 1 | Account | Change | Free shipping on orders \$75+ | Tools &amp; glaze ship free at \$99+ | 31 | 35 | Yes | New threshold, and only small items and liquids count. |
| A207 | Sitelink description 2 | Account | Change | 14-day returns, free exchanges | 30-day returns, exclusions apply | 32 | 35 | Yes | 14 days is gone and there are no exchanges. |
| A208 | Sitelink text | Account | OK | Schools &amp; Studios | No change | 17 | 25 | Yes | No policy claim. |
| A208 | Sitelink description 1 | Account | OK | Net 30 on school POs | No change | 20 | 35 | Yes | Matches the new rules. |
| A208 | Sitelink description 2 | Account | OK | \$100 minimum order | No change | 18 | 35 | Yes | Matches the \$100 purchase order minimum. |
| A209 | Sitelink text | Account | OK | Clearance | No change | 9 | 25 | Yes | No policy claim. |
| A209 | Sitelink description 1 | Account | OK | Floor models and old labels | No change | 27 | 35 | Yes | No policy claim. |
| A209 | Sitelink description 2 | Account | Change | Easy 14-day returns | All clearance is final sale | 27 | 35 | Yes | Clearance cannot be returned. |
| A210 | Sitelink text | Kilns - Search | OK | Electric Kilns | No change | 14 | 25 | Yes | No policy claim. |
| A210 | Sitelink description 1 | Kilns - Search | OK | Cone 6 and cone 10 models | No change | 25 | 35 | Yes | No policy claim. |
| A210 | Sitelink description 2 | Kilns - Search | Change | Ships in 7-10 business days | Most ship in 3 to 5 weeks | 25 | 35 | Yes | Maker kilns take 15 to 25 business days. “Most” because the CV-6 and the floor model are in Omaha. |
| A211 | Sitelink text | Clay - Search | OK | Moist Clay by Cone | No change | 18 | 25 | Yes | No policy claim. |
| A211 | Sitelink description 1 | Clay - Search | OK | Stoneware, earthenware, porcelain | No change | 33 | 35 | Yes | No policy claim. |
| A211 | Sitelink description 2 | Clay - Search | Change | Flat \$19 shipping per box | Shipping from \$19.95 by weight | 30 | 35 | Yes | \$19.95 is the lowest clay rate: up to 55 lb, Zone A. |
| A212 | Sitelink text | Glaze - Search | OK | Brushing Glazes | No change | 15 | 25 | Yes | No policy claim. |
| A212 | Sitelink description 1 | Glaze - Search | OK | Pints and gallons, cone 6 | No change | 25 | 35 | Yes | No policy claim. |
| A212 | Sitelink description 2 | Glaze - Search | OK | See fired test tiles | No change | 20 | 35 | Yes | No policy claim. |
| A213 | Structured snippet | Account | OK | Types: Kilns, Wheels, Clay, Glazes, Tools | No change | 6 | 25 | Yes | No policy claim. Longest value is 6 characters. |
| A214 | RSA headline | Brand - Search | OK | Papio Creek Clay &amp; Kiln Supply | No change | 30 | 30 | Yes | Exactly 30. |
| A215 | RSA headline | Brand - Search | Change | Free Shipping on \$75+ | Tools &amp; Glaze Ship Free \$99+ | 28 | 30 | Yes | New threshold, and only small items and liquids count. |
| A216 | RSA headline | Kilns - Search | OK | Electric Kilns From Omaha | No change | 25 | 30 | Yes | Fine as the shop’s location. If you would rather not suggest the kilns leave from Omaha, use “Electric Kilns, Omaha Shop” (26). |
| A217 | RSA headline | Clay - Search | OK | 50 lb Boxes, Cone 04 to 10 | No change | 26 | 30 | Yes | No policy claim. |
| A218 | RSA description | Brand - Search | Change | Clay, glaze, kilns and wheels from a family shop in Omaha. Orders by 3 pm ship same day. | Clay, glaze, kilns and wheels from an Omaha family shop. Tools ship in 1-2 business days. | 89 | 90 | Yes | No same-day shipping, and the cutoff is now noon. Tools are 1-2 business days all year. |
| A219 | RSA description | Kilns - Search | Change | Cone 10 electric kilns with flat \$125 freight. Liftgate delivery. Talk to a real potter. | Cone 10 electric kilns ship in 3-5 weeks. Curbside liftgate freight from \$165. | 78 | 90 | Yes | Freight is \$165, \$245 or \$345. All six Cone 10 kilns are built to order, so 3-5 weeks is true for each. |
| A220 | RSA description | Clay - Search | Change | Moist clay for schools and studios. Unopened boxes can be returned within 14 days. | Moist clay for schools and studios. Ships from \$19.95 by weight. All clay is final sale. | 88 | 90 | Yes | Clay cannot be returned. |
| A221 | RSA description | Glaze - Search | OK | Brushing and dipping glazes for cone 6. Order a pint, run a tile, come back for a gallon. | No change | 89 | 90 | Yes | “Come back” means buy more, not return. |

## web\_pages\_shipping\_returns\_payment.docx

[Open the file](output/web_pages_shipping_returns_payment.docx) · Word document, 43 KB

#### Shipping

##### When will my kiln ship?

**Kilns built to order ship in 3 to 5 weeks, plus transit time.** Most of our kilns are built for you by the maker, Corvane, and ship straight from them. They leave Corvane 15 to 25 business days after you order. Transit then takes 2 to 8 business days, depending on your state.

Two kilns are here in Omaha and leave sooner: the CV-6 Tabletop Test Kiln (1 to 2 business days) and the CV-1018 floor model (2 to 4 business days).

##### How much is shipping?

Your cost depends on what you order and which zone we ship it to.

| **Zone** | **Ship-to states**                                                                                                                                                                                                                                                                                                              |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A        | Iowa, Kansas, Minnesota, Missouri, Nebraska, South Dakota                                                                                                                                                                                                                                                                       |
| B        | Arkansas, Colorado, Illinois, Indiana, Kentucky, Michigan, Montana, New Mexico, North Dakota, Ohio, Oklahoma, Tennessee, Texas, Wisconsin, Wyoming                                                                                                                                                                              |
| C        | Alabama, Arizona, California, Connecticut, Delaware, District of Columbia, Florida, Georgia, Idaho, Louisiana, Maine, Maryland, Massachusetts, Mississippi, Nevada, New Hampshire, New Jersey, New York, North Carolina, Oregon, Pennsylvania, Rhode Island, South Carolina, Utah, Vermont, Virginia, Washington, West Virginia |

Find what you are ordering, then read across to your zone.

| **What you order**                                              | **Zone A** | **Zone B** | **Zone C** |
|-----------------------------------------------------------------|------------|------------|------------|
| **Small items and liquids**, under \$99 total                   | \$8.95     | \$8.95     | \$8.95     |
| **Small items and liquids**, \$99 or more                       | Free       | Free       | Free       |
| **Clay and dry bags**, up to 55 lb (one 50 lb box)              | \$19.95    | \$29.95    | \$44.95    |
| **Clay and dry bags**, over 55 to 110 lb (two boxes)            | \$34.95    | \$54.95    | \$84.95    |
| **Clay and dry bags**, over 110 to 220 lb (three or four boxes) | \$59.95    | \$99.95    | \$159.95   |
| **Clay and dry bags**, over 220 to 550 lb (five to ten boxes)   | \$119      | \$189      | \$289      |
| **Large parcel items**, any number in one order                 | \$29       | \$39       | \$55       |
| **Freight**, up to 1,000 lb in one order                        | \$165      | \$245      | \$345      |
| **Clay and dry bags** over 550 lb, or **freight** over 1,000 lb | Ask us     | Ask us     | Ask us     |

For the “Ask us” sizes, checkout will not take the order. Email [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com) or call 402-555-0148 and we will quote it.

###### Which group is my item in?

We go by packed weight, which is the item plus its box.

- **Small items:** packed weight under 40 lb, if it is not in one of the groups below. Tools, books, dry glaze, dry materials in packs under 25 lb, most kiln furniture, kiln parts and small equipment.

- **Liquids:** anything sold wet in a jar or jug. Glaze, underglaze, slip, engobe and wax resist.

- **Clay and dry bags:** moist clay in any size, and dry materials in bags of 25 lb and up. We weigh all of it together as one charge. A 50 lb box of clay weighs 52 lb packed.

- **Large parcel items:** packed weight of 40 to 150 lb. The CV-6 kiln, tabletop wheel, tabletop slab roller, ware cart, full shelf sets and kiln furniture kits.

- **Freight:** packed weight over 150 lb, and every kiln that ships from the maker. Full-size wheels, the 30 in slab roller and full-size kilns.

###### Free shipping at \$99

Small items and liquids ship free when they total \$99 or more. Clay, dry bags, large parcel items and freight do not count toward the \$99 and do not ship free.

###### Mixed orders

If you order from more than one group, the charges add together. For example, shipped to Kansas (Zone A):

- One 50 lb box of clay and \$40 of glaze: \$19.95 + \$8.95 = \$28.90.

- One 50 lb box of clay and \$120 of glaze: \$19.95 + free = \$19.95.

- Two 50 lb boxes of clay: \$34.95.

- A pottery wheel from us and a built-to-order kiln from the maker: two trucks, so two freight charges. \$165 + \$165 = \$330.

##### How long it takes

Order by 12:00 noon Central and that business day counts as the day of your order. After noon, the next business day does. Business days are Monday to Friday, except the closed days below. Add the time to ship and the transit time together.

| **What you order**                   | **Time to ship**                                       | **Transit, Zone A** | **Transit, Zone B** | **Transit, Zone C** |
|--------------------------------------|--------------------------------------------------------|---------------------|---------------------|---------------------|
| Small items                          | 1 to 2 days                                            | 1 to 2 days         | 2 to 4 days         | 3 to 5 days         |
| Liquids                              | 1 to 2 days (1 to 5 days from November 15 to March 15) | 1 to 2 days         | 2 to 4 days         | 3 to 5 days         |
| Moist clay                           | 1 to 2 days (1 to 5 days from November 15 to March 15) | 1 to 2 days         | 2 to 4 days         | 3 to 5 days         |
| Dry bags, 25 lb and up               | 1 to 2 days                                            | 1 to 2 days         | 2 to 4 days         | 3 to 5 days         |
| Large parcel items                   | 1 to 2 days                                            | 1 to 2 days         | 2 to 4 days         | 3 to 5 days         |
| Freight from Omaha                   | 2 to 4 days                                            | 2 to 4 days         | 3 to 6 days         | 5 to 8 days         |
| Kilns built to order, from the maker | 15 to 25 days                                          | 2 to 4 days         | 3 to 6 days         | 5 to 8 days         |

All times are business days.

**Closed days.** Nothing ships and the counter is closed on November 26 and 27, 2026, December 24 and 25, 2026, and January 1, 2027.

##### Will the driver carry it in?

No. Freight is curbside delivery with a liftgate. The driver lowers the pallet to the curb. The driver does not bring it inside, take it up or down stairs, or unpack it, so please have help ready.

- The carrier calls you to set a delivery appointment. The liftgate and the call are included in the freight price.

- If you miss the appointment, we pass on the redelivery fee at whatever the carrier charges us.

- **Look the shipment over before you sign.** Write any damage on the delivery receipt, then email us photos within 5 days. See [*Returns & Refunds*](https://papiocreekclay.com/policies/refund-policy) for what happens next.

##### Will my glaze or clay freeze on the way?

We plan around it. From November 15 to March 15, moist clay and liquids leave on Mondays and Tuesdays only, so nothing sits in a trailer over a weekend.

- If the forecast low along the route is under 20°F, we hold your order and email you. A weather hold is on top of the times above.

- If it arrives frozen, we treat it as damaged and we cover it.

- If you ask us to ship during a hold anyway, freezing is at your own risk.

##### Do you ship to Alaska, Hawaii or Canada?

- **Lower 48 states and Washington, DC:** yes, at checkout.

- **Alaska, Hawaii and Puerto Rico:** by quote. Email [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com) with what you want and your address, and we will ship it if it makes sense.

- **Canada and other countries, and APO/FPO addresses:** no, we do not ship there.

- **PO boxes:** small items and liquids only.

##### Can I pick it up?

Yes, free, at our counter: 8814 F Street, Omaha, NE 68127, Monday to Friday, 9:00 to 4:30. Your order is ready the next business day, and we email you when it is. We hold it for 10 days, then cancel and refund it. Kilns that ship from the maker cannot be picked up.

##### If something goes wrong

- **We are running late.** If we cannot make the ship date we gave you, we email you before that date with a new one. You can wait, or cancel for a full refund. This includes kilns.

- **Your package is stuck.** If tracking has not moved in 7 days, email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com). We replace it or refund it, and we chase the carrier ourselves.

- **It arrived damaged, wrong or short.** Email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com) within 5 days of delivery with photos of the item and the box. We replace it or refund it, your choice, and we pay any shipping. Details are in [*Returns & Refunds*](https://papiocreekclay.com/policies/refund-policy).

- **The address was wrong.** If an order comes back to us because of a bad address, you pay to send it again.

##### Contact us

Orders, shipping and payment: [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com). Returns, damage and refunds: [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com). Or call 402-555-0148, Monday to Friday, 9:00 to 4:30 Central. Our counter is at 8814 F Street, Omaha, NE 68127.

##### When these terms start

This page applies to orders placed on or after November 1, 2026. Earlier orders stay on the terms in effect when they were placed. Email [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com) with any question about one.

#### Returns & Refunds

**Did it arrive damaged, wrong or short?** Email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com) within 5 days of delivery with photos of the item and the box. We will replace it or refund it, your choice. This covers everything we sell, including final sale items. More below.

##### What you can return

| **Type of item**                                                                                                                                   | **Time to return**    | **Condition**                                            | **What you get back**                                             |
|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|----------------------------------------------------------|-------------------------------------------------------------------|
| **Regular items:** tools, books, unopened glaze (liquid or dry), underglaze, slip and wax resist, kiln furniture, and kiln hinges, plugs and brick | 30 days from delivery | Unused, unopened, in the original packaging              | Full price you paid for the item. No restocking fee.              |
| **Equipment:** everything under Equipment in our catalog, big or small, including kilns, wheels, slab rollers, extruders, vents, stools and carts  | 15 days from delivery | Never fired, never used, in the original crate or carton | Price you paid for the item, less a 20% restocking fee.           |
| **Final sale:** clay, dry materials, kiln electrical parts and clearance. See the reasons below.                                                   | No returns            | Not returnable                                           | No refund, unless it arrives damaged, wrong, short or not working |

If you change your mind, the shipping you paid on the original order is not refunded.

##### Holiday returns

Regular items bought from November 1 through December 24, 2026 can come back through January 31, 2027, or for the normal 30 days from delivery if that is later. This does not apply to equipment or final sale items.

##### What is final sale, and why

- **Clay,** every kind and size. Once it leaves our building we cannot be sure it has stayed clean, and contaminated clay can ruin someone else’s work.

- **Dry materials,** any size, bag or small pack, such as kaolin, silica, feldspar, oxides, frit and plaster. The reason is the same: we cannot check a returned bag for contamination.

- **Kiln electrical parts:** elements, thermocouples, relays and controllers. Once a part may have been wired in, we cannot sell it to someone else as new.

- **Clearance,** whatever the item is, including floor models.

If one of these arrives damaged, wrong, short or not working, we still make it right.

##### I opened a glaze, or it did not fire like the photo

We cannot take back opened glaze. Glaze color depends on your clay, your kiln, how thick you apply it and how you fire it, so a color that comes out different from the photo is not a defect. Please fire a test tile before you glaze a piece you care about.

##### I bought the wrong cone clay. Can I swap it?

We do not do exchanges or store credit, and clay is final sale. If your order has not shipped yet, email [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com) right away. You can cancel any order for a full refund before it ships. For a regular item, return it and place a new order for the one you want.

##### How to return something

- **Email us first.** Write to [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com) with your order number. Every return needs a return authorization (RA) number before anything goes back.

- **Wait for our reply.** Within 1 business day we send your RA number and where to send the item. Please do not ship anything before then, because some kilns go back to the maker and not to us.

- **Send it, or bring it in.** You arrange and pay for return shipping, including freight on equipment. Or bring it to our counter at 8814 F Street, Omaha, Monday to Friday, 9:00 to 4:30, at no charge. The 20% restocking fee on equipment still applies.

##### How long do refunds take?

We refund you within 7 days of getting the item back. The money goes to the payment method you used. If you bought on a purchase order account, we credit the account in the same 7 days.

##### If you refuse a freight delivery

Refusing a freight shipment that has nothing wrong with it counts as a return. We take the 20% restocking fee and the freight cost both ways out of your refund.

##### Damaged, wrong, missing or not working

This covers everything we sell, including final sale items.

###### My box showed up broken, or the order is wrong or short

Email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com) within 5 days of delivery. Include your order number and photos of the item and the box. We replace it or refund it, your choice, and we pay any shipping.

###### My freight shipment is damaged

Look it over **before you sign**, and write the damage on the delivery receipt. Without that note, a freight claim is very hard to win. Then email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com) with photos within the same 5 days.

###### My clay or glaze arrived frozen

We treat it as damaged and we cover it. Email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com) with photos within 5 days. The one exception is an order we were holding for cold weather that you asked us to ship anyway.

###### It does not work

Tell us within 30 days of delivery and we will fix it, replace it or refund it. After 30 days the maker’s warranty applies, and we will help you file the claim.

###### It never arrived

If tracking has not moved in 7 days, email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com). We replace it or refund it, and we chase the carrier ourselves.

##### Contact us

Orders, shipping and payment: [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com). Returns, damage and refunds: [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com). Or call 402-555-0148, Monday to Friday, 9:00 to 4:30 Central. Our counter is at 8814 F Street, Omaha, NE 68127.

##### When these terms start

This page applies to orders placed on or after November 1, 2026. Earlier orders stay on the terms in effect when they were placed. Email [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com) with your order number and we will help you with one.

#### Payment & Order Security

##### Someone called me about my order. Is it a scam?

It is probably us. Before some orders ship, we call the customer to make sure the order is real. We do this to protect you and the card owner. **We call from 402-555-0148.**

We will **never** ask you for any of these, by phone, text or email:

- your full card number

- the security code on your card

- a photo of your card or your ID

If someone who says they are from Papio Creek asks for any of those, do not give it. Hang up and call us at 402-555-0148.

Most checks are cleared within 1 business day. If we cannot reach you within 3 business days, we cancel the order and refund you in full.

##### How you can pay

- Visa, Mastercard, American Express and Discover

- PayPal, Apple Pay, Google Pay and Shop Pay

- Purchase orders from public schools, colleges and nonprofits (see below)

All prices are in US dollars, and we take US dollars only. We do not accept personal checks or money orders.

##### When we charge you

We charge your payment method when you place the order. This includes kilns that are built to order. You can cancel for a full refund any time before your order ships. For a built-to-order kiln, that means any time before it leaves the maker, Corvane. To cancel, email [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com) or call 402-555-0148.

##### How your card number is protected

You type your card number into Shopify’s or PayPal’s checkout, and it goes to them. We never see or keep your full card number.

##### Purchase orders

Public schools, colleges and nonprofits can order on a purchase order. The minimum is \$100 and terms are net 30. Email your PO to [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com) with:

- the ship-to address

- a contact name

- your tax ID

##### How do we order tax exempt?

- **Before you order,** email your exemption certificate to [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com). We set up your account within 1 business day. Then place your order.

- **Already ordered?** Send us the certificate within 30 days of your order and we will refund the tax.

##### Sales tax

Sales tax is worked out at checkout from your ship-to address.

##### If a price is wrong or an item is out of stock

If we find a wrong price after you order, we email you. You can approve the correct price or take a full refund. If an item turns out to be out of stock, we email you about that too, and you can take a full refund.

##### Contact us

Orders, shipping and payment: [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com). Returns, damage and refunds: [*returns@papiocreekclay.com*](mailto:returns@papiocreekclay.com). Or call 402-555-0148, Monday to Friday, 9:00 to 4:30 Central. Our counter is at 8814 F Street, Omaha, NE 68127.

For shipping costs and times, see [*Shipping*](https://papiocreekclay.com/policies/shipping-policy). For returns, see [*Returns & Refunds*](https://papiocreekclay.com/policies/refund-policy).

##### When these terms start

This page applies to orders placed on or after November 1, 2026. Earlier orders stay on the terms in effect when they were placed. Email [*orders@papiocreekclay.com*](mailto:orders@papiocreekclay.com) with any question about one.
