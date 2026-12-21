# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## air\_filter\_pricing\_working\_file.xlsx

[Open the file](output/air_filter_pricing_working_file.xlsx) · Excel workbook, 337 KB

**Sheet: Start**

| Air filter prices: working file |   |
|---|---|
| Prices for October 5, 2026, with the step proposed for November 2. Blue numbers are inputs. Everything else is a live formula, apart from a few saved results that are labelled. |   |
| Where to look |   |
| Item card | Pick a SKU and see landed cost, delivery cost, contribution before and after, the competitor listing and what set the price, for the site and Amazon. |
| Summary | The forecast, Harold's four conditions, results by line, week by week, and what happens if the demand estimate is off. |
| Give-ups | Giving up each condition in turn: what it costs and what it gets. |
| Site, Amazon | Every row, every step. Blue cells in yellow are the prices; change one and the rules, volumes and totals update. |
| Tests | The three tests on contribution for the whole page. |
| Grey tabs | Inputs: rates, season, base volume, 30-day prices, competitor listings, vendor costs, parcel rates. |
| How the prices were set |   |
| Objective | Highest contribution over the thirteen weeks, subject to the company price rules, MAP, the Utah cap and Harold's conditions. An optimizer chose the prices; the formulas here check them. |
| October 5 | These are the prices in the upload file. |
| November 2 | Proposed, not in the upload file. They need Harold's approval and the Utah emergency to have ended on October 31. |
| Reason codes | COST: raised to recover the October 1 cost, and stopped by the 12% limit, the \$49.00 shipping threshold or best contribution. LEGAL: stopped by the Utah cap. KVI, MAP, LADDER, CHANNEL: stopped by that rule. LADDER covers pack, tier and Aerlund gaps. |
| Things to know when checking |   |
| Contribution | Per box, one box to an order, blended for 18% autoship at 10% off where autoship is offered. October 1 costs throughout, including for "today". |
| Aerlund dates | The ten Aerlund rows carry an effective date of September 28 because the new MAP starts Thursday, October 1. All other rows are October 5. |
| Off Amazon | Twelve 12-packs. Fees and cost need a price well above our own site price. Inactive rows show today's price in the upload so that no cell in the price column is empty. |

**Sheet: Item card**

| Item card |   |   |   |   |
|---|---|---|---|---|
| Pick any SKU in the yellow cell. The card shows its cost, delivery, contribution, competitor match and what set the price. |   |   |   |   |
| SKU | CW-P11-16X25X1-06 |   |   | 41 |
|   | Cottonwood Plus pleated filter, MERV 11, 16 x 25 x 1, 6-pack |   |   | 14 |
| Site, per box | Today | October 5 | November 2 (proposed) |   |
| Price | 46.49 | 47.99 | 47.99 |   |
| Change from today |   | 0.0323 | 0.0323 |   |
| Net sales (after autoship, plus shipping collected) | 52.6032 | 54.0762 | 54.0762 |   |
| Landed cost | -15.42 | -15.42 | -15.42 |   |
| Delivery cost | -14.0262 | -14.0262 | -14.0262 |   |
| Pick and pack | -1.85 | -1.85 | -1.85 |   |
| Payment | -1.8255 | -1.8682 | -1.8682 |   |
| Returns and damage | -0.6848 | -0.7069 | -0.7069 |   |
| Paid media | -4.1088 | -4.2414 | -4.2414 |   |
| Contribution | 14.6879 | 15.9635 | 15.9635 |   |
| Contribution, % of net sales | 0.2792 | 0.2952 | 0.2952 |   |
| Boxes, 13 weeks at that price | 12876 | 12685.3 | 12966.5 |   |
| What set October 5 | KVI: Up 3.2%. Limit: KVI index 103, which is \$48.14 plus \$6.95 shipping against \$53.49 delivered. |   |   |   |
| What sets November 2 | Up 3.2%. Limit: KVI index 103, which is \$48.14 plus \$6.95 shipping against \$53.49 delivered. |   |   |   |
| How the costs are built |   |   |   |   |
| Vendor cost from October 1 (Aerlund is per box) | 2.36 |   |   |   |
| Filters per box | 6 |   |   |   |
| Inbound freight per filter | 0.085 |   |   |   |
| Carton per box | 0.75 |   |   |   |
| Billed weight (lb) | 20 |   |   |   |
| Ground rate for our zone mix | 9.5898 |   |   |   |
| Fuel, residential and peak | 4.4364 |   |   |   |
| Competitor match | Today | October 5 | November 2 (proposed) |   |
| Listing matched | Tolliver Home Centers, THC427438: HomeGuard 16 in. x 25 in. x 1 in. Allergen Pleated Air Filter FPR 7 (6-Pack) |   |   |   |
| Its delivered price | 53.49 |   |   |   |
| Our delivered price | 53.44 | 54.94 | 54.94 |   |
| Index | 99.9065 | 102.711 | 102.711 |   |
| Key value item? | Yes, limit 103 |   |   |   |
| Utah cap through October 31 |   | 49.8612 |   |   |
| MAP |   | none |   |   |
| Amazon, per unit | Today | October 5 | November 2 (proposed) |   |
| Price | 57.49 | 53.49 | 53.99 |   |
| Landed cost | -15.42 | -15.42 | -15.42 |   |
| Delivery: FBA, placement, freight, storage | -16.2 | -16.2 | -16.2 |   |
| Referral fee | -8.6235 | -8.0235 | -8.0985 |   |
| Paid media | -2.2996 | -2.1396 | -2.1596 |   |
| Contribution | 14.9469 | 11.7069 | 12.1119 |   |
| Contribution, % of net sales | 0.26 | 0.2189 | 0.2243 |   |
| Site delivered price | 53.44 | 54.94 | 54.94 |   |
| Units, 13 weeks at that price | 1284.33 | 3061.38 | 3102.19 |   |
| What set October 5 | CHANNEL: Down 7.0% to win back the Featured Offer. Limit: \$53.56, which keeps Defense 12% above it. |   |   |   |
| What sets November 2 | Down 6.1% to win back the Featured Offer. Limit: \$54.01, which keeps Defense 12% above it. |   |   |   |

**Sheet: Summary**

| Summary and thirteen-week forecast |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| October 5, 2026 to January 3, 2027, site and Amazon together, all at October 1 costs. |   |   |   |   |   |   |   |   |   |   |   |
| Site and Amazon, 13 weeks | Leave prices alone | October 5 prices held to January 3 | October 5, then November 2 |   |   |   |   |   |   |   |   |
| Boxes | 468492 | 462324 | 456474 |   |   |   |   |   |   |   |   |
| Filters | 3,141,480.22 | 3,087,673.07 | 3,044,459.99 |   |   |   |   |   |   |   |   |
| Net sales | 27,459,813.45 | 28,265,830.70 | 28,529,643.69 |   |   |   |   |   |   |   |   |
| Contribution | 6,580,260.27 | 7,520,172.93 | 8,004,018.96 |   |   |   |   |   |   |   |   |
| Contribution, % of net sales | 0.2396 | 0.2661 | 0.2806 |   |   |   |   |   |   |   |   |
| Filters against leaving alone |   | -0.0171 | -0.0309 |   |   |   |   |   |   |   |   |
| Net sales against leaving alone |   | 806017 | 1,069,830.24 |   |   |   |   |   |   |   |   |
| Contribution against leaving alone |   | 939913 | 1,423,758.69 |   |   |   |   |   |   |   |   |
| Short of 28% (contribution dollars) | 1,108,487.49 | 394260 | 0 |   |   |   |   |   |   |   |   |
| Harold's four conditions | Leave prices alone | October 5 prices held to January 3 | October 5, then November 2 |   |   |   |   |   |   |   |   |
| 28% of net sales or better | Missed | Missed | Met |   |   |   |   |   |   |   |   |
| Filters down no more than 4% | n/a | Met | Met |   |   |   |   |   |   |   |   |
| Key value items over 103, of 16 | 5 | 5 | 5 |   |   |   |   |   |   |   |   |
| Highest KVI index | 119.515 | 127.647 | 133.339 |   |   |   |   |   |   |   |   |
| Largest increase on an active item |   | 0.1154 | 0.1197 |   |   |   |   |   |   |   |   |
| Rows failing a price rule, MAP or the Utah cap |   | 0 | 0 |   |   |   |   |   |   |   |   |
| Lowest own-brand site contribution | 0.1246 | 0.1735 | 0.1987 |   |   |   |   |   |   |   |   |
| By line | Boxes, today | Boxes, plan | Change | Net sales, today | Net sales, plan | Contribution, today | Contribution, plan | Contribution %, today | Contribution %, plan | Average price change, Oct 5 | Average price change, Nov 2 |
| Basics, site | 150325 | 141545 | -0.0584 | 7,484,412.93 | 7,592,932.45 | 1,972,802.16 | 2,323,864.47 | 0.2636 | 0.3061 | 0.0604 | 0.0962 |
| Plus, site | 138592 | 133125 | -0.0394 | 8,165,142.01 | 8,384,321.91 | 2,190,902.27 | 2,571,991.15 | 0.2683 | 0.3068 | 0.0577 | 0.0805 |
| Defense, site | 115491 | 110803 | -0.0406 | 8,277,221.88 | 8,512,807.96 | 1,882,906.46 | 2,309,152.34 | 0.2275 | 0.2713 | 0.0312 | 0.0965 |
| Aerlund, site | 19137.8 | 18857.1 | -0.0147 | 1,255,504.61 | 1,328,439.27 | 70794 | 148084 | 0.0564 | 0.1115 | 0.0534 | 0.0534 |
| Amazon | 44945.8 | 52144.2 | 0.1602 | 2,277,532.03 | 2,711,142.11 | 462855 | 650927 | 0.2032 | 0.2401 | 0.0205 | 0.0586 |
| Total | 468492 | 456474 | -0.0257 | 27,459,813.45 | 28,529,643.69 | 6,580,260.27 | 8,004,018.96 | 0.2396 | 0.2806 |   |   |
| Week starting | Price step | Filters, leave alone | Filters, plan | Net sales, leave alone | Net sales, plan | Contribution, leave alone | Contribution, plan | Filters, plan so far against today |   |   |   |
| 2026-10-05 | October 5 | 230149 | 226207 | 2,011,742.16 | 2,070,792.04 | 482079 | 550938 | -0.0171 |   |   |   |
| 2026-10-12 | October 5 | 233269 | 229274 | 2,039,013.68 | 2,098,864.06 | 488614 | 558406 | -0.0171 |   |   |   |
| 2026-10-19 | October 5 | 235876 | 231836 | 2,061,802.22 | 2,122,321.50 | 494075 | 564647 | -0.0171 |   |   |   |
| 2026-10-26 | October 5 | 238284 | 234202 | 2,082,847.37 | 2,143,984.38 | 499118 | 570411 | -0.0171 |   |   |   |
| 2026-11-02 | November 2 | 239644 | 230841 | 2,094,739.75 | 2,184,911.87 | 501967 | 626279 | -0.0211 |   |   |   |
| 2026-11-09 | November 2 | 240136 | 231314 | 2,099,035.95 | 2,189,393.01 | 502997 | 627564 | -0.0238 |   |   |   |
| 2026-11-16 | November 2 | 241425 | 232556 | 2,110,305.69 | 2,201,147.88 | 505698 | 630933 | -0.0257 |   |   |   |
| 2026-11-23 | November 2 | 244203 | 235232 | 2,134,588.56 | 2,226,476.05 | 511517 | 638193 | -0.0271 |   |   |   |
| 2026-11-30 | November 2 | 246981 | 237908 | 2,158,871.43 | 2,251,804.22 | 517335 | 645453 | -0.0282 |   |   |   |
| 2026-12-07 | November 2 | 249325 | 240165 | 2,179,356.20 | 2,273,170.80 | 522244 | 651578 | -0.0291 |   |   |   |
| 2026-12-14 | November 2 | 244467 | 235486 | 2,136,892.32 | 2,228,878.98 | 512069 | 638882 | -0.0298 |   |   |   |
| 2026-12-21 | November 2 | 249438 | 240275 | 2,180,352.42 | 2,274,209.91 | 522483 | 651875 | -0.0304 |   |   |   |
| 2026-12-28 | November 2 | 248285 | 239164 | 2,170,265.69 | 2,263,688.98 | 520066 | 648860 | -0.0309 |   |   |   |
| Total |   | 3,141,480.22 | 3,044,459.99 | 27,459,813.45 | 28,529,643.69 | 6,580,260.27 | 8,004,018.96 |   |   |   |   |
| If the demand estimate is off | Contribution %, plan | Contribution, plan | Against leaving alone | Filters against today |   |   |   |   |   |   |   |
| As forecast | 0.2806 | 8004019 | 1423759 | -0.0309 |   |   |   |   |   |   |   |
| No Amazon listing wins back the Featured Offer | 0.2812 | 7887311 | 1307050 | -0.0461 |   |   |   |   |   |   |   |
| All of the Featured Offer gain arrives | 0.2799 | 8120727 | 1540467 | -0.0156 |   |   |   |   |   |   |   |
| Total boxes 1 standard error more sensitive to price | 0.2804 | 7844115 | 1263854 | -0.0494 |   |   |   |   |   |   |   |
| Total boxes 1 standard error less sensitive to price | 0.2807 | 8167632 | 1587371 | -0.012 |   |   |   |   |   |   |   |
| More sensitive and no Featured Offer gain | 0.2811 | 7728507 | 1148247 | -0.0645 |   |   |   |   |   |   |   |
| These six rows are saved results. To repeat one, change the Demand inputs on the Assumptions sheet and read column D above. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Give-ups**

| What giving up each condition gets |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contribution, volume and prices under each choice. Company price rules, MAP and the Utah cap hold in all of them. |   |   |   |   |   |   |   |   |   |   |   |   |
| What we give up | October 5 file alone, % | October 5 file alone, contribution | October 5 file alone, filters | With November 2 step, % | With November 2 step, contribution | With November 2 step, filters | KVIs over 103 | Highest KVI index | Largest increase | Rows up more than 12% | Reaches 28%? | What it means |
| KVI limit, on the five items already over 103 (recommended) | 0.2661 | 7,520,172.93 | -0.0171 | 0.2806 | 8,004,018.96 | -0.0309 | 5 | 133.339 | 0.1197 | 0 | Yes | The other eleven key value items stay at 103 or lower. These five go further over. |
| The 28% | 0.2567 | 7,219,143.08 | -0.0017 | 0.2671 | 7,562,176.64 | -0.011 | 0 | 102.789 | 0.1197 | 0 | No | All sixteen KVIs at 103. Basics 20x25x1 12-pack would sell at \$62.99 and earn 11.7%, under the company's 15% floor, so this needs a waiver too. |
| The 4% volume limit | 0.2567 | 7,219,143.08 | -0.0017 | 0.2671 | 7,562,176.64 | -0.011 | 0 | 102.789 | 0.1197 | 0 | No | Same prices as the row above. Once 103, 12% and the pack rules are kept there is no higher price to charge, so volume never reaches its limit. |
| The 12% limit | 0.2567 | 7,219,826.18 | -0.0017 | 0.2807 | 7,994,759.23 | -0.0271 | 0 | 102.711 | 0.2598 | 79 | Yes | All sixteen KVIs at 103, so every other price carries the load. Same waiver on the Basics 12-pack. |
| The Utah cap is in force until October 31, so no single give-up reaches 28% with the October 5 file alone. |   |   |   |   |   |   |   |   |   |   |   |   |
| KVI counts, indexes and increases are at November 2 prices. |   |   |   |   |   |   |   |   |   |   |   |   |
| Giving up the 28% but leaving the Basics 20x25x1 12-pack over 103 earns 27.0% with the November 2 step, or 25.9% without (saved result). |   |   |   |   |   |   |   |   |   |   |   |   |
| Own-brand autoship stays at 10%. Halving the discount would add about 0.4 points, but it lifts subscribers' prices by more than the Utah cap allows and we have no estimate of how many would leave. |   |   |   |   |   |   |   |   |   |   |   |   |
| In reserve: the Defense 16x25x1 6-pack at its tested \$64.99 from November 2 would be a sixth KVI over 103 and would lift the thirteen weeks from 28.1% to 28.2% (saved result). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Site**

| Site: 100 items |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per item. Today, October 5 and proposed November 2, per box, then volume and dollars for the thirteen weeks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   |   |   |   | Prices |   |   |   |   | What decided it |   |   | Landed cost, October 1 |
| SKU | Description | Brand | Size | MERV | Filters per box | KVI | Today | October 5 | Change | November 2 (proposed) | Change from today | Reason code | What set the October 5 price | What sets the November 2 price | Vendor item |
| CW-B08-14X20X1-04 | Cottonwood Basics pleated filter, MERV 8, 14 x 20 x 1, 4-pack | Cottonwood | 14x20x1 | 8 | 4 |   | 27.49 | 28.99 | 0.0546 | 30.49 | 0.1091 | LEGAL | Up 5.5%. Limit: Utah cap of \$29.48, which is 110% of our 30-day average. | Up 10.9%. Limit: \$30.79, which is 12% over today. | TV-M8-14201 |
| CW-B08-14X20X1-06 | Cottonwood Basics pleated filter, MERV 8, 14 x 20 x 1, 6-pack | Cottonwood | 14x20x1 | 8 | 6 | Y | 35.99 | 38.49 | 0.0695 | 39.49 | 0.0972 | LEGAL | Up 6.9%. Limit: Utah cap of \$38.60, which is 110% of our 30-day average. | Up 9.7%. Limit: KVI index 103, which is \$39.90 plus \$6.95 shipping against \$45.49 delivered. | TV-M8-14201 |
| CW-B08-14X20X1-12 | Cottonwood Basics pleated filter, MERV 8, 14 x 20 x 1, 12-pack | Cottonwood | 14x20x1 | 8 | 12 |   | 61.49 | 65.49 | 0.0651 | 68.49 | 0.1138 | LEGAL | Up 6.5%. Limit: Utah cap of \$65.95, which is 110% of our 30-day average. | Up 11.4%. Limit: \$68.87, which is 12% over today. | TV-M8-14201 |
| CW-P11-14X20X1-04 | Cottonwood Plus pleated filter, MERV 11, 14 x 20 x 1, 4-pack | Cottonwood | 14x20x1 | 11 | 4 |   | 32.99 | 34.99 | 0.0606 | 36.49 | 0.1061 | LEGAL | Up 6.1%. Limit: Utah cap of \$35.38, which is 110% of our 30-day average. | Up 10.6%. Limit: \$36.95, which is 12% over today. | TV-M11-14201 |
| CW-P11-14X20X1-06 | Cottonwood Plus pleated filter, MERV 11, 14 x 20 x 1, 6-pack | Cottonwood | 14x20x1 | 11 | 6 |   | 42.99 | 45.99 | 0.0698 | 47.99 | 0.1163 | LEGAL | Up 7.0%. Limit: Utah cap of \$46.11, which is 110% of our 30-day average. | Up 11.6%. Limit: \$48.15, which is 12% over today. | TV-M11-14201 |
| CW-P11-14X20X1-12 | Cottonwood Plus pleated filter, MERV 11, 14 x 20 x 1, 12-pack | Cottonwood | 14x20x1 | 11 | 12 |   | 75.49 | 80.49 | 0.0662 | 84.49 | 0.1192 | LEGAL | Up 6.6%. Limit: Utah cap of \$80.96, which is 110% of our 30-day average. | Up 11.9%. Limit: \$84.55, which is 12% over today. | TV-M11-14201 |
| CW-D13-14X20X1-04 | Cottonwood Defense pleated filter, MERV 13, 14 x 20 x 1, 4-pack | Cottonwood | 14x20x1 | 13 | 4 |   | 41.99 | 44.99 | 0.0714 | 46.99 | 0.1191 | LEGAL | Up 7.1%. Limit: Utah cap of \$45.03, which is 110% of our 30-day average. | Up 11.9%. Limit: \$47.03, which is 12% over today. | TV-M13-14201 |
| CW-D13-14X20X1-06 | Cottonwood Defense pleated filter, MERV 13, 14 x 20 x 1, 6-pack | Cottonwood | 14x20x1 | 13 | 6 |   | 54.49 | 55.49 | 0.0184 | 60.99 | 0.1193 | LEGAL | Up 1.8%. Limit: Utah cap of \$55.64, which is 110% of our 30-day average. | Up 11.9%. Limit: \$61.03, which is 12% over today. | TV-M13-14201 |
| CW-D13-14X20X1-12 | Cottonwood Defense pleated filter, MERV 13, 14 x 20 x 1, 12-pack | Cottonwood | 14x20x1 | 13 | 12 |   | 94.99 | 96.99 | 0.0211 | 105.99 | 0.1158 | LEGAL | Up 2.1%. Limit: Utah cap of \$97.00, which is 110% of our 30-day average. | Up 11.6%. Limit: \$106.39, which is 12% over today. | TV-M13-14201 |
| CW-B08-14X25X1-04 | Cottonwood Basics pleated filter, MERV 8, 14 x 25 x 1, 4-pack | Cottonwood | 14x25x1 | 8 | 4 |   | 29.49 | 31.49 | 0.0678 | 32.99 | 0.1187 | LEGAL | Up 6.8%. Limit: Utah cap of \$31.63, which is 110% of our 30-day average. | Up 11.9%. Limit: \$33.03, which is 12% over today. | TV-M8-14251 |
| CW-B08-14X25X1-06 | Cottonwood Basics pleated filter, MERV 8, 14 x 25 x 1, 6-pack | Cottonwood | 14x25x1 | 8 | 6 |   | 38.49 | 40.99 | 0.065 | 42.99 | 0.1169 | LEGAL | Up 6.5%. Limit: Utah cap of \$41.28, which is 110% of our 30-day average. | Up 11.7%. Limit: \$43.11, which is 12% over today. | TV-M8-14251 |
| CW-B08-14X25X1-12 | Cottonwood Basics pleated filter, MERV 8, 14 x 25 x 1, 12-pack | Cottonwood | 14x25x1 | 8 | 12 |   | 66.49 | 70.99 | 0.0677 | 73.99 | 0.1128 | LEGAL | Up 6.8%. Limit: Utah cap of \$71.31, which is 110% of our 30-day average. | Up 11.3%. Limit: \$74.47, which is 12% over today. | TV-M8-14251 |
| CW-P11-14X25X1-04 | Cottonwood Plus pleated filter, MERV 11, 14 x 25 x 1, 4-pack | Cottonwood | 14x25x1 | 11 | 4 |   | 35.49 | 37.99 | 0.0704 | 39.49 | 0.1127 | LEGAL | Up 7.0%. Limit: Utah cap of \$38.06, which is 110% of our 30-day average. | Up 11.3%. Limit: \$39.75, which is 12% over today. | TV-M11-14251 |
| CW-P11-14X25X1-06 | Cottonwood Plus pleated filter, MERV 11, 14 x 25 x 1, 6-pack | Cottonwood | 14x25x1 | 11 | 6 |   | 45.99 | 48.99 | 0.0652 | 48.99 | 0.0652 | COST | Up 6.5%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | Up 6.5%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | TV-M11-14251 |
| CW-P11-14X25X1-12 | Cottonwood Plus pleated filter, MERV 11, 14 x 25 x 1, 12-pack | Cottonwood | 14x25x1 | 11 | 12 |   | 80.99 | 86.49 | 0.0679 | 89.99 | 0.1111 | LEGAL | Up 6.8%. Limit: Utah cap of \$86.86, which is 110% of our 30-day average. | Up 11.1%. Limit: \$90.14, which keeps it 8% a filter below the 6-pack. | TV-M11-14251 |
| CW-D13-14X25X1-04 | Cottonwood Defense pleated filter, MERV 13, 14 x 25 x 1, 4-pack | Cottonwood | 14x25x1 | 13 | 4 |   | 44.99 | 47.99 | 0.0667 | 48.99 | 0.0889 | LEGAL | Up 6.7%. Limit: Utah cap of \$48.25, which is 110% of our 30-day average. | Up 8.9%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | TV-M13-14251 |
| CW-D13-14X25X1-06 | Cottonwood Defense pleated filter, MERV 13, 14 x 25 x 1, 6-pack | Cottonwood | 14x25x1 | 13 | 6 |   | 58.49 | 59.49 | 0.0171 | 65.49 | 0.1197 | LEGAL | Up 1.7%. Limit: Utah cap of \$59.73, which is 110% of our 30-day average. | Up 12.0%. Limit: \$65.51, which is 12% over today. | TV-M13-14251 |
| CW-D13-14X25X1-12 | Cottonwood Defense pleated filter, MERV 13, 14 x 25 x 1, 12-pack | Cottonwood | 14x25x1 | 13 | 12 |   | 101.99 | 103.99 | 0.0196 | 113.99 | 0.1177 | LEGAL | Up 2.0%. Limit: Utah cap of \$104.15, which is 110% of our 30-day average. | Up 11.8%. Limit: \$114.23, which is 12% over today. | TV-M13-14251 |
| CW-B08-16X20X1-04 | Cottonwood Basics pleated filter, MERV 8, 16 x 20 x 1, 4-pack | Cottonwood | 16x20x1 | 8 | 4 |   | 28.49 | 30.49 | 0.0702 | 31.49 | 0.1053 | LEGAL | Up 7.0%. Limit: Utah cap of \$30.56, which is 110% of our 30-day average. | Up 10.5%. Limit: \$31.91, which is 12% over today. | TV-M8-16201 |
| CW-B08-16X20X1-06 | Cottonwood Basics pleated filter, MERV 8, 16 x 20 x 1, 6-pack | Cottonwood | 16x20x1 | 8 | 6 | Y | 36.99 | 38.99 | 0.0541 | 38.99 | 0.0541 | KVI | Up 5.4%. Limit: KVI index 103, which is \$39.38 plus \$6.95 shipping against \$44.98 delivered. | Up 5.4%. Limit: KVI index 103, which is \$39.38 plus \$6.95 shipping against \$44.98 delivered. | TV-M8-16201 |
| CW-B08-16X20X1-12 | Cottonwood Basics pleated filter, MERV 8, 16 x 20 x 1, 12-pack | Cottonwood | 16x20x1 | 8 | 12 |   | 63.49 | 67.99 | 0.0709 | 70.99 | 0.1181 | LEGAL | Up 7.1%. Limit: Utah cap of \$68.09, which is 110% of our 30-day average. | Up 11.8%. Limit: \$71.11, which is 12% over today. | TV-M8-16201 |
| CW-P11-16X20X1-04 | Cottonwood Plus pleated filter, MERV 11, 16 x 20 x 1, 4-pack | Cottonwood | 16x20x1 | 11 | 4 |   | 33.99 | 35.99 | 0.0588 | 37.99 | 0.1177 | LEGAL | Up 5.9%. Limit: Utah cap of \$36.45, which is 110% of our 30-day average. | Up 11.8%. Limit: \$38.07, which is 12% over today. | TV-M11-16201 |
| CW-P11-16X20X1-06 | Cottonwood Plus pleated filter, MERV 11, 16 x 20 x 1, 6-pack | Cottonwood | 16x20x1 | 11 | 6 | Y | 43.99 | 46.49 | 0.0568 | 46.49 | 0.0568 | KVI | Up 5.7%. Limit: KVI index 103, which is \$46.60 plus \$6.95 shipping against \$51.99 delivered. | Up 5.7%. Limit: KVI index 103, which is \$46.60 plus \$6.95 shipping against \$51.99 delivered. | TV-M11-16201 |
| CW-P11-16X20X1-12 | Cottonwood Plus pleated filter, MERV 11, 16 x 20 x 1, 12-pack | Cottonwood | 16x20x1 | 11 | 12 |   | 77.99 | 83.49 | 0.0705 | 85.49 | 0.0962 | LEGAL | Up 7.1%. Limit: Utah cap of \$83.64, which is 110% of our 30-day average. | Up 9.6%. Limit: \$85.54, which keeps it 8% a filter below the 6-pack. | TV-M11-16201 |
| CW-D13-16X20X1-04 | Cottonwood Defense pleated filter, MERV 13, 16 x 20 x 1, 4-pack | Cottonwood | 16x20x1 | 13 | 4 |   | 42.99 | 45.99 | 0.0698 | 47.99 | 0.1163 | LEGAL | Up 7.0%. Limit: Utah cap of \$46.11, which is 110% of our 30-day average. | Up 11.6%. Limit: \$48.15, which is 12% over today. | TV-M13-16201 |
| CW-D13-16X20X1-06 | Cottonwood Defense pleated filter, MERV 13, 16 x 20 x 1, 6-pack | Cottonwood | 16x20x1 | 13 | 6 |   | 55.99 | 56.99 | 0.0179 | 62.49 | 0.1161 | LEGAL | Up 1.8%. Limit: Utah cap of \$57.17, which is 110% of our 30-day average. | Up 11.6%. Limit: \$62.71, which is 12% over today. | TV-M13-16201 |
| CW-D13-16X20X1-12 | Cottonwood Defense pleated filter, MERV 13, 16 x 20 x 1, 12-pack | Cottonwood | 16x20x1 | 13 | 12 |   | 97.99 | 99.99 | 0.0204 | 109.49 | 0.1174 | LEGAL | Up 2.0%. Limit: Utah cap of \$100.06, which is 110% of our 30-day average. | Up 11.7%. Limit: \$109.75, which is 12% over today. | TV-M13-16201 |
| CW-B08-16X24X1-04 | Cottonwood Basics pleated filter, MERV 8, 16 x 24 x 1, 4-pack | Cottonwood | 16x24x1 | 8 | 4 |   | 29.99 | 31.99 | 0.0667 | 33.49 | 0.1167 | LEGAL | Up 6.7%. Limit: Utah cap of \$32.16, which is 110% of our 30-day average. | Up 11.7%. Limit: \$33.59, which is 12% over today. | TV-M8-16241 |
| CW-B08-16X24X1-06 | Cottonwood Basics pleated filter, MERV 8, 16 x 24 x 1, 6-pack | Cottonwood | 16x24x1 | 8 | 6 |   | 38.99 | 41.49 | 0.0641 | 43.49 | 0.1154 | LEGAL | Up 6.4%. Limit: Utah cap of \$41.82, which is 110% of our 30-day average. | Up 11.5%. Limit: \$43.67, which is 12% over today. | TV-M8-16241 |
| CW-B08-16X24X1-12 | Cottonwood Basics pleated filter, MERV 8, 16 x 24 x 1, 12-pack | Cottonwood | 16x24x1 | 8 | 12 |   | 66.99 | 71.49 | 0.0672 | 74.99 | 0.1194 | LEGAL | Up 6.7%. Limit: Utah cap of \$71.85, which is 110% of our 30-day average. | Up 11.9%. Limit: \$75.03, which is 12% over today. | TV-M8-16241 |
| CW-P11-16X24X1-04 | Cottonwood Plus pleated filter, MERV 11, 16 x 24 x 1, 4-pack | Cottonwood | 16x24x1 | 11 | 4 |   | 35.99 | 38.49 | 0.0695 | 39.99 | 0.1111 | LEGAL | Up 6.9%. Limit: Utah cap of \$38.60, which is 110% of our 30-day average. | Up 11.1%. Limit: \$40.31, which is 12% over today. | TV-M11-16241 |
| CW-P11-16X24X1-06 | Cottonwood Plus pleated filter, MERV 11, 16 x 24 x 1, 6-pack | Cottonwood | 16x24x1 | 11 | 6 |   | 46.49 | 48.99 | 0.0538 | 48.99 | 0.0538 | COST | Up 5.4%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | Up 5.4%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | TV-M11-16241 |
| CW-P11-16X24X1-12 | Cottonwood Plus pleated filter, MERV 11, 16 x 24 x 1, 12-pack | Cottonwood | 16x24x1 | 11 | 12 |   | 81.99 | 87.49 | 0.0671 | 89.99 | 0.0976 | LEGAL | Up 6.7%. Limit: Utah cap of \$87.93, which is 110% of our 30-day average. | Up 9.8%. Limit: \$90.14, which keeps it 8% a filter below the 6-pack. | TV-M11-16241 |
| CW-D13-16X24X1-04 | Cottonwood Defense pleated filter, MERV 13, 16 x 24 x 1, 4-pack | Cottonwood | 16x24x1 | 13 | 4 |   | 45.49 | 48.49 | 0.0659 | 48.99 | 0.0769 | LEGAL | Up 6.6%. Limit: Utah cap of \$48.79, which is 110% of our 30-day average. | Up 7.7%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | TV-M13-16241 |
| CW-D13-16X24X1-06 | Cottonwood Defense pleated filter, MERV 13, 16 x 24 x 1, 6-pack | Cottonwood | 16x24x1 | 13 | 6 |   | 58.99 | 59.99 | 0.017 | 65.99 | 0.1187 | LEGAL | Up 1.7%. Limit: Utah cap of \$60.24, which is 110% of our 30-day average. | Up 11.9%. Limit: \$66.07, which is 12% over today. | TV-M13-16241 |
| CW-D13-16X24X1-12 | Cottonwood Defense pleated filter, MERV 13, 16 x 24 x 1, 12-pack | Cottonwood | 16x24x1 | 13 | 12 |   | 102.99 | 104.99 | 0.0194 | 114.99 | 0.1165 | LEGAL | Up 1.9%. Limit: Utah cap of \$105.17, which is 110% of our 30-day average. | Up 11.7%. Limit: \$115.35, which is 12% over today. | TV-M13-16241 |
| CW-B08-16X25X1-04 | Cottonwood Basics pleated filter, MERV 8, 16 x 25 x 1, 4-pack | Cottonwood | 16x25x1 | 8 | 4 |   | 29.99 | 31.99 | 0.0667 | 33.49 | 0.1167 | LEGAL | Up 6.7%. Limit: Utah cap of \$32.16, which is 110% of our 30-day average. | Up 11.7%. Limit: \$33.59, which is 12% over today. | TV-M8-16251 |
| CW-B08-16X25X1-06 | Cottonwood Basics pleated filter, MERV 8, 16 x 25 x 1, 6-pack | Cottonwood | 16x25x1 | 8 | 6 | Y | 38.99 | 41.49 | 0.0641 | 43.49 | 0.1154 | LEGAL | Up 6.4%. Limit: Utah cap of \$41.82, which is 110% of our 30-day average. One of five KVIs left above 103 (index 112.7). | Up 11.5%. Limit: \$43.67, which is 12% over today. One of five KVIs left above 103 (index 117.4). | TV-M8-16251 |
| CW-B08-16X25X1-12 | Cottonwood Basics pleated filter, MERV 8, 16 x 25 x 1, 12-pack | Cottonwood | 16x25x1 | 8 | 12 | Y | 66.99 | 67.99 | 0.0149 | 67.99 | 0.0149 | KVI | Up 1.5%. Limit: KVI index 103, which is \$68.48 against \$66.49 delivered. | Up 1.5%. Limit: KVI index 103, which is \$68.48 against \$66.49 delivered. | TV-M8-16251 |
| CW-P11-16X25X1-04 | Cottonwood Plus pleated filter, MERV 11, 16 x 25 x 1, 4-pack | Cottonwood | 16x25x1 | 11 | 4 |   | 35.99 | 38.49 | 0.0695 | 39.99 | 0.1111 | LEGAL | Up 6.9%. Limit: Utah cap of \$38.60, which is 110% of our 30-day average. | Up 11.1%. Limit: \$40.31, which is 12% over today. | TV-M11-16251 |
| CW-P11-16X25X1-06 | Cottonwood Plus pleated filter, MERV 11, 16 x 25 x 1, 6-pack | Cottonwood | 16x25x1 | 11 | 6 | Y | 46.49 | 47.99 | 0.0323 | 47.99 | 0.0323 | KVI | Up 3.2%. Limit: KVI index 103, which is \$48.14 plus \$6.95 shipping against \$53.49 delivered. | Up 3.2%. Limit: KVI index 103, which is \$48.14 plus \$6.95 shipping against \$53.49 delivered. | TV-M11-16251 |
| CW-P11-16X25X1-12 | Cottonwood Plus pleated filter, MERV 11, 16 x 25 x 1, 12-pack | Cottonwood | 16x25x1 | 11 | 12 | Y | 81.99 | 84.99 | 0.0366 | 84.99 | 0.0366 | KVI | Up 3.7%. Limit: KVI index 103, which is \$85.48 against \$82.99 delivered. | Up 3.7%. Limit: KVI index 103, which is \$85.48 against \$82.99 delivered. | TV-M11-16251 |
| CW-D13-16X25X1-04 | Cottonwood Defense pleated filter, MERV 13, 16 x 25 x 1, 4-pack | Cottonwood | 16x25x1 | 13 | 4 |   | 45.49 | 48.49 | 0.0659 | 48.99 | 0.0769 | LEGAL | Up 6.6%. Limit: Utah cap of \$48.79, which is 110% of our 30-day average. | Up 7.7%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | TV-M13-16251 |
| CW-D13-16X25X1-06 | Cottonwood Defense pleated filter, MERV 13, 16 x 25 x 1, 6-pack | Cottonwood | 16x25x1 | 13 | 6 | Y | 58.99 | 59.99 | 0.017 | 60.49 | 0.0254 | LEGAL | Up 1.7%. Limit: Utah cap of \$60.24, which is 110% of our 30-day average. | Up 2.5%. Limit: KVI index 103, which is \$60.76 against \$58.99 delivered. | TV-M13-16251 |
| CW-D13-16X25X1-12 | Cottonwood Defense pleated filter, MERV 13, 16 x 25 x 1, 12-pack | Cottonwood | 16x25x1 | 13 | 12 |   | 102.99 | 104.99 | 0.0194 | 110.99 | 0.0777 | LEGAL | Up 1.9%. Limit: Utah cap of \$105.17, which is 110% of our 30-day average. | Up 7.8%. Limit: \$111.30, which keeps it 8% a filter below the 6-pack. | TV-M13-16251 |
| CW-B08-18X20X1-04 | Cottonwood Basics pleated filter, MERV 8, 18 x 20 x 1, 4-pack | Cottonwood | 18x20x1 | 8 | 4 |   | 30.49 | 32.49 | 0.0656 | 33.99 | 0.1148 | LEGAL | Up 6.6%. Limit: Utah cap of \$32.70, which is 110% of our 30-day average. | Up 11.5%. Limit: \$34.15, which is 12% over today. | TV-M8-18201 |
| CW-B08-18X20X1-06 | Cottonwood Basics pleated filter, MERV 8, 18 x 20 x 1, 6-pack | Cottonwood | 18x20x1 | 8 | 6 |   | 39.49 | 41.99 | 0.0633 | 43.99 | 0.114 | LEGAL | Up 6.3%. Limit: Utah cap of \$42.35, which is 110% of our 30-day average. | Up 11.4%. Limit: \$44.23, which is 12% over today. | TV-M8-18201 |
| CW-B08-18X20X1-12 | Cottonwood Basics pleated filter, MERV 8, 18 x 20 x 1, 12-pack | Cottonwood | 18x20x1 | 8 | 12 |   | 67.49 | 71.99 | 0.0667 | 75.49 | 0.1185 | LEGAL | Up 6.7%. Limit: Utah cap of \$72.38, which is 110% of our 30-day average. | Up 11.9%. Limit: \$75.59, which is 12% over today. | TV-M8-18201 |
| CW-P11-18X20X1-04 | Cottonwood Plus pleated filter, MERV 11, 18 x 20 x 1, 4-pack | Cottonwood | 18x20x1 | 11 | 4 |   | 36.49 | 38.99 | 0.0685 | 40.49 | 0.1096 | LEGAL | Up 6.9%. Limit: Utah cap of \$39.14, which is 110% of our 30-day average. | Up 11.0%. Limit: \$40.87, which is 12% over today. | TV-M11-18201 |
| CW-P11-18X20X1-06 | Cottonwood Plus pleated filter, MERV 11, 18 x 20 x 1, 6-pack | Cottonwood | 18x20x1 | 11 | 6 |   | 46.99 | 48.99 | 0.0426 | 48.99 | 0.0426 | COST | Up 4.3%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | Up 4.3%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | TV-M11-18201 |
| CW-P11-18X20X1-12 | Cottonwood Plus pleated filter, MERV 11, 18 x 20 x 1, 12-pack | Cottonwood | 18x20x1 | 11 | 12 |   | 82.99 | 88.99 | 0.0723 | 89.99 | 0.0843 | LEGAL | Up 7.2%. Limit: Utah cap of \$89.01, which is 110% of our 30-day average. | Up 8.4%. Limit: \$90.14, which keeps it 8% a filter below the 6-pack. | TV-M11-18201 |
| CW-D13-18X20X1-04 | Cottonwood Defense pleated filter, MERV 13, 18 x 20 x 1, 4-pack | Cottonwood | 18x20x1 | 13 | 4 |   | 45.99 | 48.99 | 0.0652 | 48.99 | 0.0652 | COST | Up 6.5%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | Up 6.5%. Limit: \$48.99, because at \$49.00 we lose the \$6.95 shipping charge. | TV-M13-18201 |
| CW-D13-18X20X1-06 | Cottonwood Defense pleated filter, MERV 13, 18 x 20 x 1, 6-pack | Cottonwood | 18x20x1 | 13 | 6 |   | 59.49 | 60.49 | 0.0168 | 66.49 | 0.1177 | LEGAL | Up 1.7%. Limit: Utah cap of \$60.75, which is 110% of our 30-day average. | Up 11.8%. Limit: \$66.63, which is 12% over today. | TV-M13-18201 |
| CW-D13-18X20X1-12 | Cottonwood Defense pleated filter, MERV 13, 18 x 20 x 1, 12-pack | Cottonwood | 18x20x1 | 13 | 12 |   | 103.99 | 105.99 | 0.0192 | 115.99 | 0.1154 | LEGAL | Up 1.9%. Limit: Utah cap of \$106.19, which is 110% of our 30-day average. | Up 11.5%. Limit: \$116.47, which is 12% over today. | TV-M13-18201 |
| CW-B08-20X20X1-04 | Cottonwood Basics pleated filter, MERV 8, 20 x 20 x 1, 4-pack | Cottonwood | 20x20x1 | 8 | 4 |   | 30.99 | 32.99 | 0.0645 | 34.49 | 0.1129 | LEGAL | Up 6.5%. Limit: Utah cap of \$33.24, which is 110% of our 30-day average. | Up 11.3%. Limit: \$34.71, which is 12% over today. | TV-M8-20201 |
| CW-B08-20X20X1-06 | Cottonwood Basics pleated filter, MERV 8, 20 x 20 x 1, 6-pack | Cottonwood | 20x20x1 | 8 | 6 | Y | 39.99 | 41.49 | 0.0375 | 41.49 | 0.0375 | KVI | Up 3.8%. Limit: KVI index 103, which is \$41.96 plus \$6.95 shipping against \$47.49 delivered. | Up 3.8%. Limit: KVI index 103, which is \$41.96 plus \$6.95 shipping against \$47.49 delivered. | TV-M8-20201 |

… (44 more rows and more columns in the original file)

**Sheet: Amazon**

| Amazon: 36 listings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per listing. The twelve 12-packs come off; the other 24 are priced at or below the site delivered price. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   |   |   | Prices |   |   |   |   |   | What decided it |   |   | Costs per unit |
| SKU | Description | ASIN | Size | MERV | Filters per box | Status from October 5 | Today | October 5 | Change | November 2 (proposed) | Change from today | Reason code | What set the October 5 price | What sets the November 2 price | Landed cost |
| CW-B08-16X20X1-04 | Cottonwood Basics pleated filter, MERV 8, 16 x 20 x 1, 4-pack | B0QVQ3H19L | 16x20x1 | 8 | 4 | active | 34.99 | 36.99 | 0.0572 | 37.99 | 0.0857 | CHANNEL | Up 5.7%. Limit: site delivered price of \$37.44; above it Amazon withholds the Featured Offer. | Up 8.6%. Limit: site delivered price of \$38.44; above it Amazon withholds the Featured Offer. | 6.952 |
| CW-B08-16X20X1-06 | Cottonwood Basics pleated filter, MERV 8, 16 x 20 x 1, 6-pack | B02057BNR4 | 16x20x1 | 8 | 6 | active | 43.49 | 45.49 | 0.046 | 45.49 | 0.046 | CHANNEL | Up 4.6%. Limit: site delivered price of \$45.94; above it Amazon withholds the Featured Offer. | Up 4.6%. Limit: site delivered price of \$45.94; above it Amazon withholds the Featured Offer. | 10.128 |
| CW-B08-16X20X1-12 | Cottonwood Basics pleated filter, MERV 8, 16 x 20 x 1, 12-pack | B0KSN907J3 | 16x20x1 | 8 | 12 | inactive | 69.99 | 69.99 | 0 | 69.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$44.14 plus \$19.63 landed need \$78.72 to break even; the site sells it for \$67.99. Stays live on the site. | Stays off Amazon. | 19.626 |
| CW-P11-16X20X1-04 | Cottonwood Plus pleated filter, MERV 11, 16 x 20 x 1, 4-pack | B060NNK3TZ | 16x20x1 | 11 | 4 | active | 40.49 | 42.49 | 0.0494 | 44.49 | 0.0988 | CHANNEL | Up 4.9%. Limit: site delivered price of \$42.94; above it Amazon withholds the Featured Offer. | Up 9.9%. Limit: site delivered price of \$44.94; above it Amazon withholds the Featured Offer. | 9.212 |
| CW-P11-16X20X1-06 | Cottonwood Plus pleated filter, MERV 11, 16 x 20 x 1, 6-pack | B0CGPKRVCJ | 16x20x1 | 11 | 6 | active | 55.49 | 50.49 | -0.0901 | 52.99 | -0.0451 | CHANNEL | Down 9.0% to win back the Featured Offer. Limit: \$50.88, which keeps Defense 12% above it. | Down 4.5% to win back the Featured Offer. Limit: site delivered price of \$53.44; above it Amazon withholds the Featured Offer. | 13.518 |
| CW-P11-16X20X1-12 | Cottonwood Plus pleated filter, MERV 11, 16 x 20 x 1, 12-pack | B06SFPBHMP | 16x20x1 | 11 | 12 | inactive | 85.99 | 85.99 | 0 | 85.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$44.14 plus \$26.41 landed need \$87.09 to break even; the site sells it for \$83.49. Stays live on the site. | Stays off Amazon. | 26.406 |
| CW-D13-16X20X1-04 | Cottonwood Defense pleated filter, MERV 13, 16 x 20 x 1, 4-pack | B0R50HS72S | 16x20x1 | 13 | 4 | active | 49.49 | 52.49 | 0.0606 | 54.49 | 0.101 | CHANNEL | Up 6.1%. Limit: site delivered price of \$52.94; above it Amazon withholds the Featured Offer. | Up 10.1%. Limit: site delivered price of \$54.94; above it Amazon withholds the Featured Offer. | 13.808 |
| CW-D13-16X20X1-06 | Cottonwood Defense pleated filter, MERV 13, 16 x 20 x 1, 6-pack | B0WM4Z30YB | 16x20x1 | 13 | 6 | active | 55.99 | 56.99 | 0.0179 | 62.49 | 0.1161 | CHANNEL | Up 1.8%. Limit: site delivered price of \$56.99; above it Amazon withholds the Featured Offer. | Up 11.6%. Limit: site delivered price of \$62.49; above it Amazon withholds the Featured Offer. | 20.412 |
| CW-D13-16X20X1-12 | Cottonwood Defense pleated filter, MERV 13, 16 x 20 x 1, 12-pack | B05L4WR5QQ | 16x20x1 | 13 | 12 | inactive | 108.99 | 108.99 | 0 | 108.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$44.14 plus \$40.19 landed need \$104.12 to break even; the site sells it for \$99.99. Stays live on the site. | Stays off Amazon. At the site price it would clear about 4%, too little to relist. | 40.194 |
| CW-B08-16X25X1-04 | Cottonwood Basics pleated filter, MERV 8, 16 x 25 x 1, 4-pack | B0GZRX4KX2 | 16x25x1 | 8 | 4 | active | 39.49 | 38.49 | -0.0253 | 39.99 | 0.0127 | CHANNEL | Down 2.5% to win back the Featured Offer. Limit: site delivered price of \$38.94; above it Amazon withholds the Featured Offer. | Up 1.3%. Limit: site delivered price of \$40.44; above it Amazon withholds the Featured Offer. | 7.88 |
| CW-B08-16X25X1-06 | Cottonwood Basics pleated filter, MERV 8, 16 x 25 x 1, 6-pack | B0WSKB1P1B | 16x25x1 | 8 | 6 | active | 45.49 | 47.99 | 0.055 | 49.99 | 0.0989 | CHANNEL | Up 5.5%. Limit: site delivered price of \$48.44; above it Amazon withholds the Featured Offer. | Up 9.9%. Limit: \$49.99, which keeps Plus 8% above it. | 11.52 |
| CW-B08-16X25X1-12 | Cottonwood Basics pleated filter, MERV 8, 16 x 25 x 1, 12-pack | B0C2S12B6P | 16x25x1 | 8 | 12 | inactive | 74.49 | 74.49 | 0 | 74.49 | 0 | CHANNEL | Off Amazon. FBA fees of \$48.50 plus \$22.41 landed need \$87.54 to break even; the site sells it for \$67.99. Stays live on the site. | Stays off Amazon. | 22.41 |
| CW-P11-16X25X1-04 | Cottonwood Plus pleated filter, MERV 11, 16 x 25 x 1, 4-pack | B0VKP1RTX6 | 16x25x1 | 11 | 4 | active | 46.49 | 44.99 | -0.0323 | 46.49 | 0 | CHANNEL | Down 3.2% to win back the Featured Offer. Limit: site delivered price of \$45.44; above it Amazon withholds the Featured Offer. | Unchanged 0.0%. Limit: site delivered price of \$46.94; above it Amazon withholds the Featured Offer. | 10.48 |
| CW-P11-16X25X1-06 | Cottonwood Plus pleated filter, MERV 11, 16 x 25 x 1, 6-pack | B0NKWL936L | 16x25x1 | 11 | 6 | active | 57.49 | 53.49 | -0.0696 | 53.99 | -0.0609 | CHANNEL | Down 7.0% to win back the Featured Offer. Limit: \$53.56, which keeps Defense 12% above it. | Down 6.1% to win back the Featured Offer. Limit: \$54.01, which keeps Defense 12% above it. | 15.42 |
| CW-P11-16X25X1-12 | Cottonwood Plus pleated filter, MERV 11, 16 x 25 x 1, 12-pack | B08PCGXC78 | 16x25x1 | 11 | 12 | inactive | 90.99 | 90.99 | 0 | 90.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$48.50 plus \$30.21 landed need \$97.17 to break even; the site sells it for \$84.99. Stays live on the site. | Stays off Amazon. | 30.21 |
| CW-D13-16X25X1-04 | Cottonwood Defense pleated filter, MERV 13, 16 x 25 x 1, 4-pack | B0NKPLJ57F | 16x25x1 | 13 | 4 | active | 55.99 | 54.99 | -0.0179 | 55.49 | -0.0089 | CHANNEL | Down 1.8% to win back the Featured Offer. Limit: site delivered price of \$55.44; above it Amazon withholds the Featured Offer. | Down 0.9% to win back the Featured Offer. Limit: site delivered price of \$55.94; above it Amazon withholds the Featured Offer. | 15.76 |
| CW-D13-16X25X1-06 | Cottonwood Defense pleated filter, MERV 13, 16 x 25 x 1, 6-pack | B0KKTXD6DK | 16x25x1 | 13 | 6 | active | 62.49 | 59.99 | -0.04 | 60.49 | -0.032 | CHANNEL | Down 4.0% to win back the Featured Offer. Limit: site delivered price of \$59.99; above it Amazon withholds the Featured Offer. | Down 3.2% to win back the Featured Offer. Limit: site delivered price of \$60.49; above it Amazon withholds the Featured Offer. | 23.34 |
| CW-D13-16X25X1-12 | Cottonwood Defense pleated filter, MERV 13, 16 x 25 x 1, 12-pack | B0Q04RXQ5G | 16x25x1 | 13 | 12 | inactive | 113.99 | 113.99 | 0 | 113.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$48.50 plus \$46.05 landed need \$116.73 to break even; the site sells it for \$104.99. Stays live on the site. | Stays off Amazon. | 46.05 |
| CW-B08-20X20X1-04 | Cottonwood Basics pleated filter, MERV 8, 20 x 20 x 1, 4-pack | B0XNW28T93 | 20x20x1 | 8 | 4 | active | 40.49 | 39.49 | -0.0247 | 40.99 | 0.0123 | CHANNEL | Down 2.5% to win back the Featured Offer. Limit: site delivered price of \$39.94; above it Amazon withholds the Featured Offer. | Up 1.2%. Limit: site delivered price of \$41.44; above it Amazon withholds the Featured Offer. | 7.88 |
| CW-B08-20X20X1-06 | Cottonwood Basics pleated filter, MERV 8, 20 x 20 x 1, 6-pack | B0PJ8W3MPD | 20x20x1 | 8 | 6 | active | 46.49 | 47.99 | 0.0323 | 47.99 | 0.0323 | CHANNEL | Up 3.2%. Limit: site delivered price of \$48.44; above it Amazon withholds the Featured Offer. | Up 3.2%. Limit: site delivered price of \$48.44; above it Amazon withholds the Featured Offer. | 11.52 |
| CW-B08-20X20X1-12 | Cottonwood Basics pleated filter, MERV 8, 20 x 20 x 1, 12-pack | B09HLDB5M4 | 20x20x1 | 8 | 12 | inactive | 75.99 | 75.99 | 0 | 75.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$48.50 plus \$22.41 landed need \$87.54 to break even; the site sells it for \$73.99. Stays live on the site. | Stays off Amazon. | 22.41 |
| CW-P11-20X20X1-04 | Cottonwood Plus pleated filter, MERV 11, 20 x 20 x 1, 4-pack | B0RTHZ4F3J | 20x20x1 | 11 | 4 | active | 43.49 | 45.99 | 0.0575 | 47.49 | 0.092 | CHANNEL | Up 5.7%. Limit: site delivered price of \$46.44; above it Amazon withholds the Featured Offer. | Up 9.2%. Limit: site delivered price of \$47.94; above it Amazon withholds the Featured Offer. | 10.48 |
| CW-P11-20X20X1-06 | Cottonwood Plus pleated filter, MERV 11, 20 x 20 x 1, 6-pack | B07DLQZYR1 | 20x20x1 | 11 | 6 | active | 54.49 | 54.99 | 0.0092 | 55.49 | 0.0184 | LADDER | Up 0.9%. Limit: \$55.35, which keeps Defense 12% above it. | Up 1.8%. Limit: site delivered price of \$55.94; above it Amazon withholds the Featured Offer. | 15.42 |
| CW-P11-20X20X1-12 | Cottonwood Plus pleated filter, MERV 11, 20 x 20 x 1, 12-pack | B0LKKDJM7F | 20x20x1 | 11 | 12 | inactive | 94.49 | 94.49 | 0 | 94.49 | 0 | CHANNEL | Off Amazon. FBA fees of \$48.50 plus \$30.21 landed need \$97.17 to break even; the site sells it for \$89.99. Stays live on the site. | Stays off Amazon. | 30.21 |
| CW-D13-20X20X1-04 | Cottonwood Defense pleated filter, MERV 13, 20 x 20 x 1, 4-pack | B07P2VCHQJ | 20x20x1 | 13 | 4 | active | 53.49 | 55.49 | 0.0374 | 55.49 | 0.0374 | CHANNEL | Up 3.7%. Limit: site delivered price of \$55.94; above it Amazon withholds the Featured Offer. | Up 3.7%. Limit: site delivered price of \$55.94; above it Amazon withholds the Featured Offer. | 15.76 |
| CW-D13-20X20X1-06 | Cottonwood Defense pleated filter, MERV 13, 20 x 20 x 1, 6-pack | B040J8RQXD | 20x20x1 | 13 | 6 | active | 65.99 | 61.99 | -0.0606 | 63.49 | -0.0379 | CHANNEL | Down 6.1% to win back the Featured Offer. Limit: site delivered price of \$61.99; above it Amazon withholds the Featured Offer. | Down 3.8% to win back the Featured Offer. Limit: site delivered price of \$63.49; above it Amazon withholds the Featured Offer. | 23.34 |
| CW-D13-20X20X1-12 | Cottonwood Defense pleated filter, MERV 13, 20 x 20 x 1, 12-pack | B0SNFBP785 | 20x20x1 | 13 | 12 | inactive | 117.99 | 117.99 | 0 | 117.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$48.50 plus \$46.05 landed need \$116.73 to break even; the site sells it for \$107.99. Stays live on the site. | Stays off Amazon. | 46.05 |
| CW-B08-20X25X1-04 | Cottonwood Basics pleated filter, MERV 8, 20 x 25 x 1, 4-pack | B0PP4PRPZ7 | 20x25x1 | 8 | 4 | active | 42.99 | 41.49 | -0.0349 | 42.99 | 0 | CHANNEL | Down 3.5% to win back the Featured Offer. Limit: site delivered price of \$41.94; above it Amazon withholds the Featured Offer. | Unchanged 0.0%. Limit: site delivered price of \$43.44; above it Amazon withholds the Featured Offer. | 9.044 |
| CW-B08-20X25X1-06 | Cottonwood Basics pleated filter, MERV 8, 20 x 25 x 1, 6-pack | B073FX37GN | 20x25x1 | 8 | 6 | active | 49.49 | 49.99 | 0.0101 | 52.49 | 0.0606 | LADDER | Up 1.0%. Limit: \$50.45, which keeps Plus 8% above it. | Up 6.1%. Limit: \$52.77, which keeps Plus 8% above it. | 13.266 |
| CW-B08-20X25X1-12 | Cottonwood Basics pleated filter, MERV 8, 20 x 25 x 1, 12-pack | B0MWNPWG6C | 20x25x1 | 8 | 12 | inactive | 81.49 | 81.49 | 0 | 81.49 | 0 | CHANNEL | Off Amazon. FBA fees of \$53.96 plus \$25.90 landed need \$98.60 to break even; the site sells it for \$78.49. Stays live on the site. | Stays off Amazon. | 25.902 |
| CW-P11-20X25X1-04 | Cottonwood Plus pleated filter, MERV 11, 20 x 25 x 1, 4-pack | B078VZJH5B | 20x25x1 | 11 | 4 | active | 49.49 | 47.49 | -0.0404 | 49.49 | 0 | CHANNEL | Down 4.0% to win back the Featured Offer. Limit: \$47.76, which keeps Defense 12% above it. | Unchanged 0.0%. Limit: \$49.54, which keeps Defense 12% above it. | 12.068 |
| CW-P11-20X25X1-06 | Cottonwood Plus pleated filter, MERV 11, 20 x 25 x 1, 6-pack | B0S5GKZLDT | 20x25x1 | 11 | 6 | active | 50.99 | 54.49 | 0.0686 | 56.99 | 0.1177 | CHANNEL | Up 6.9%. Limit: site delivered price of \$54.49; above it Amazon withholds the Featured Offer. | Up 11.8%. Limit: site delivered price of \$56.99; above it Amazon withholds the Featured Offer. | 17.802 |
| CW-P11-20X25X1-12 | Cottonwood Plus pleated filter, MERV 11, 20 x 25 x 1, 12-pack | B06F3LL558 | 20x25x1 | 11 | 12 | inactive | 99.99 | 99.99 | 0 | 99.99 | 0 | CHANNEL | Off Amazon. FBA fees of \$53.96 plus \$34.97 landed need \$109.80 to break even; the site sells it for \$96.49. Stays live on the site. | Stays off Amazon. | 34.974 |
| CW-D13-20X25X1-04 | Cottonwood Defense pleated filter, MERV 13, 20 x 25 x 1, 4-pack | B0Z1T3HLN7 | 20x25x1 | 13 | 4 | active | 49.99 | 53.49 | 0.07 | 55.49 | 0.11 | CHANNEL | Up 7.0%. Limit: site delivered price of \$53.49; above it Amazon withholds the Featured Offer. | Up 11.0%. Limit: site delivered price of \$55.49; above it Amazon withholds the Featured Offer. | 18.204 |
| CW-D13-20X25X1-06 | Cottonwood Defense pleated filter, MERV 13, 20 x 25 x 1, 6-pack | B0JZTNQ5BB | 20x25x1 | 13 | 6 | active | 64.99 | 65.99 | 0.0154 | 72.49 | 0.1154 | CHANNEL | Up 1.5%. Limit: site delivered price of \$65.99; above it Amazon withholds the Featured Offer. | Up 11.5%. Limit: site delivered price of \$72.49; above it Amazon withholds the Featured Offer. | 27.006 |
| CW-D13-20X25X1-12 | Cottonwood Defense pleated filter, MERV 13, 20 x 25 x 1, 12-pack | B0YLWZY85N | 20x25x1 | 13 | 12 | inactive | 126.49 | 126.49 | 0 | 126.49 | 0 | CHANNEL | Off Amazon. FBA fees of \$53.96 plus \$53.38 landed need \$132.52 to break even; the site sells it for \$115.49. Stays live on the site. | Stays off Amazon. | 53.382 |

… (more columns in the original file)

**Sheet: Tests**

| The three price tests, re-read at October 1 costs |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All nine boxes on the 16x25x1 pages, by traffic source. Lars counted only the items whose price changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit values at October 1 costs |   | Basics 4 | Basics 6 | Basics 12 | Plus 4 | Plus 6 | Plus 12 | Defense 4 | Defense 6 | Defense 12 |   |   |   |
| Landed + delivery + pick and pack |   | 22.2354 | 27.3962 | 40.8929 | 24.8354 | 31.2962 | 48.6929 | 30.1154 | 39.2162 | 64.5329 |   |   |   |
| A: price today |   | 29.99 | 38.99 | 66.99 | 35.99 | 46.49 | 81.99 | 45.49 | 58.99 | 102.99 |   |   |   |
| T-231 B: price |   | 29.99 | 38.99 | 66.99 | 35.99 | 46.49 | 81.99 | 45.49 | 64.99 | 112.99 |   |   |   |
| T-236 B: price |   | 29.99 | 38.99 | 66.99 | 35.99 | 46.49 | 88.49 | 45.49 | 58.99 | 102.99 |   |   |   |
| T-240 B: price |   | 26.49 | 34.49 | 58.99 | 35.99 | 46.49 | 81.99 | 45.49 | 58.99 | 102.99 |   |   |   |
| A: contribution per box |   | 9.7169 | 12.2098 | 15.7762 | 12.2193 | 14.6879 | 20.7323 | 15.0183 | 10.6496 | 22.751 |   |   |   |
| T-231 B: contribution per box |   | 9.7169 | 12.2098 | 15.7762 | 12.2193 | 14.6879 | 20.7323 | 15.0183 | 15.7521 | 31.2551 |   |   |   |
| T-236 B: contribution per box |   | 9.7169 | 12.2098 | 15.7762 | 12.2193 | 14.6879 | 26.26 | 15.0183 | 10.6496 | 22.751 |   |   |   |
| T-240 B: contribution per box |   | 6.7404 | 8.3829 | 8.9729 | 12.2193 | 14.6879 | 20.7323 | 15.0183 | 10.6496 | 22.751 |   |   |   |
| Test and traffic source | Cell | Basics 4 | Basics 6 | Basics 12 | Plus 4 | Plus 6 | Plus 12 | Defense 4 | Defense 6 | Defense 12 | Visitors | Contribution per visitor | Boxes per visitor |
| T-231, organic | A | 333 | 494 | 381 | 261 | 484 | 288 | 196 | 443 | 302 | 25201 | 1.8285 | 0.1263 |
| T-231, organic | B | 322 | 524 | 344 | 239 | 505 | 295 | 198 | 318 | 265 | 24817 | 1.921 | 0.1213 |
| T-231, direct and email | A | 368 | 667 | 387 | 322 | 597 | 380 | 227 | 476 | 322 | 20512 | 2.6429 | 0.1826 |
| T-231, direct and email | B | 373 | 698 | 408 | 315 | 614 | 397 | 232 | 414 | 287 | 20604 | 2.8469 | 0.1814 |
| T-231, paid search | A | 162 | 302 | 185 | 143 | 292 | 161 | 100 | 213 | 155 | 12015 | 2.0683 | 0.1426 |
| T-231, paid search | B | 164 | 257 | 144 | 153 | 302 | 176 | 107 | 183 | 138 | 12058 | 2.1364 | 0.1347 |
| T-231, paid shopping | A | 464 | 825 | 487 | 397 | 720 | 491 | 266 | 600 | 417 | 35324 | 1.9177 | 0.1321 |
| T-231, paid shopping | B | 507 | 876 | 553 | 397 | 794 | 476 | 295 | 558 | 384 | 35633 | 2.1315 | 0.1358 |
| T-236, organic | A | 300 | 524 | 338 | 249 | 493 | 325 | 188 | 424 | 287 | 25331 | 1.7976 | 0.1235 |
| T-236, organic | B | 320 | 561 | 388 | 256 | 478 | 268 | 191 | 401 | 283 | 25552 | 1.8333 | 0.1231 |
| T-236, direct and email | A | 342 | 653 | 409 | 299 | 642 | 382 | 214 | 505 | 334 | 20771 | 2.6451 | 0.182 |
| T-236, direct and email | B | 354 | 672 | 418 | 327 | 636 | 315 | 228 | 494 | 364 | 20512 | 2.7698 | 0.1856 |
| T-236, paid search | A | 168 | 300 | 164 | 127 | 270 | 182 | 102 | 208 | 157 | 12210 | 2.0059 | 0.1374 |
| T-236, paid search | B | 176 | 298 | 207 | 133 | 276 | 147 | 110 | 211 | 138 | 12326 | 2.0438 | 0.1376 |
| T-236, paid shopping | A | 484 | 768 | 552 | 370 | 742 | 509 | 357 | 630 | 434 | 35951 | 1.9667 | 0.1348 |
| T-236, paid shopping | B | 498 | 800 | 586 | 386 | 751 | 433 | 284 | 616 | 443 | 35774 | 2.0091 | 0.1341 |
| T-240, organic | A | 296 | 553 | 335 | 270 | 529 | 298 | 194 | 406 | 248 | 25053 | 1.7978 | 0.1249 |
| T-240, organic | B | 358 | 618 | 360 | 216 | 493 | 313 | 168 | 394 | 282 | 24815 | 1.6252 | 0.129 |
| T-240, direct and email | A | 350 | 611 | 424 | 300 | 616 | 397 | 212 | 497 | 281 | 20079 | 2.6577 | 0.1837 |
| T-240, direct and email | B | 421 | 802 | 451 | 296 | 561 | 344 | 205 | 432 | 315 | 20087 | 2.3618 | 0.1905 |
| T-240, paid search | A | 187 | 280 | 198 | 124 | 264 | 168 | 103 | 197 | 156 | 11848 | 2.0619 | 0.1415 |
| T-240, paid search | B | 181 | 319 | 245 | 145 | 270 | 144 | 94 | 222 | 163 | 12017 | 1.8557 | 0.1484 |
| T-240, paid shopping | A | 473 | 774 | 511 | 365 | 747 | 471 | 247 | 628 | 425 | 34803 | 1.9358 | 0.1334 |
| T-240, paid shopping | B | 1528 | 2548 | 1471 | 407 | 808 | 492 | 283 | 622 | 430 | 46155 | 2.0053 | 0.1861 |
| Result, B against A | Traffic used | Tested boxes per visitor | All boxes per visitor | Net sales per visitor | Contribution per visitor | Standard error | Visitors, A | Visitors, B | What we do |   |   |   |   |
| T-231 | All sources | -0.1307 | -0.0079 | 0.008 | 0.0779 | 0.0134 | 93052 | 93112 | Adopt. Defense rises as far as the Utah cap and KVI limit allow. |   |   |   |   |
| T-236 | All sources | -0.1672 | 0.0022 | 0.0035 | 0.0269 | 0.0129 | 94263 | 94164 | Adopt up to the KVI limit: \$84.99, not \$88.49. |   |   |   |   |
| T-240 | All sources | 0.6593 | 0.1797 | 0.0764 | -0.0514 | 0.0119 | 91783 | 103074 | Not a fair comparison: see below. |   |   |   |   |
| T-240 | Without Google Shopping | 0.1623 | 0.0386 | -0.0059 | -0.1029 | 0.0152 | 56980 | 56919 | Do not roll out. |   |   |   |   |
| T-240: B prices also went to the Google Shopping feed. Cell B drew 46,155 Shopping visitors and cell A 34,803, where an even split gives two equal groups. The other three sources split 56,980 to 56,919. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The extra Shopping visitors came for the lower price, so they cannot be compared with cell A. On the other three sources Basics boxes rose 16%, partly taken from Plus and Defense, and contribution per visitor fell 10%. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Whether a lower advertised price brings in enough new Shopping visitors to pay for itself is still open. A test that alternates prices by week, not by visitor, would answer it; the platform cannot price by region. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cutting all 30 site Basics by 12% for the thirteen weeks would lower contribution by about \$727,000 against leaving prices alone: \$615,000 on the site, the rest because Amazon would withhold the Featured Offer on Basics. Five Basics items would fall under the 15% floor (saved result). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Standard error is for contribution per visitor, from the box counts, as a share of cell A. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions and rates |   |   |
|---|---|---|
| Blue numbers are inputs. Change one and every sheet follows. |   |   |
| Item | Value | Source or reason |
| Zone and delivery |   |   |
| Fuel surcharge on ground rate | 0.155 | Parcel terms |
| Residential delivery, per box | 2.4 | Parcel terms |
| Peak demand surcharge, per box | 0.55 | Parcel terms; runs through January 16, 2027 |
| Additional handling, per box | 17.5 | Parcel terms; length + girth over 105 in or a side over 48 in. No air filter box triggers it. |
| Dimensional divisor | 139 | Parcel terms; sides rounded up to the next inch |
| Pick and pack, per box | 1.85 | Distribution update, September 11 |
| Site rates |   |   |
| Payment, % of net sales | 0.029 | Pricing standards 4.2, section 1 |
| Payment, per order | 0.3 | Pricing standards 4.2, section 1 |
| Returns and damage, % of item price | 0.015 | Pricing standards 4.2, section 1 |
| Paid media, site, % of item price | 0.09 | Pricing standards 4.2, section 1 |
| Shipping collected on a box | 6.95 | Pricing standards 4.2; item price under the threshold |
| Free shipping threshold | 49 | Pricing standards 4.2; tested on the one-time price for autoship orders too |
| Share of site boxes on autoship | 0.18 | Pricing standards 4.2 |
| Amazon rates |   |   |
| Paid media, Amazon, % of price | 0.04 | Pricing standards 4.2 |
| Limits |   |   |
| Contribution target | 0.28 | Harold, September 15 |
| Largest allowed drop in filters | 0.04 | Harold, September 15 |
| KVI index limit | 103 | Harold, September 15 |
| Largest increase on any item | 0.12 | Harold, September 15 |
| Utah cap over 30-day average | 0.1 | Utah Code 13-41, price controls during emergencies; from memory, counsel to confirm. Emergency runs through October 31. |
| Site contribution floor, own brand | 0.15 | Pricing standards 4.2, section 2 |
| Pack step, per filter | 0.08 | Pricing standards 4.2, section 2 |
| Plus over Basics | 0.08 | Pricing standards 4.2, section 2; applied on Amazon too |
| Defense over Plus | 0.12 | Pricing standards 4.2, section 2; applied on Amazon too |
| Own brand below Aerlund | 0.1 | Pricing standards 4.2, section 2 |
| Demand |   |   |
| Switching between boxes of a size | 1.73 | Fitted to T-231, T-236 and T-240 (T-240 without Google Shopping). Standard error 0.18. A 1% higher price on one box moves about 1.7% of it to the other boxes of that size, less its own share. |
| Fall in a size's total boxes per 1% average increase | 0.62 | Same fit. Standard error 0.28. Also used for Amazon and other sizes, which were not tested. |
| Amazon boxes with the Featured Offer, against without | 3.2 | Amazon boxes as a share of site boxes: about 0.31 on the 14 listings at or under the site delivered price, 0.097 on 4- and 6-packs above it |
| Share of that gain counted | 0.5 | Judgment. Half, because no listing has yet switched from one side to the other in our data. |
| Choices that are not a number |   |   |
| No Cyber Week or other promotion is planned. Last year's Cyber Week is replaced by the average of the weeks beside it. |   |   |
| Smoke demand is not carried into the forecast. The base weeks end August 9, the day before volume jumped. |   |   |
| Demand follows the item price, not the delivered price. In March three items crossed \$49.00 and lost the shipping charge, so delivered prices fell about 9%; their share of boxes did not change. |   |   |
| MPR and FPR ratings are matched to MERV on the Competitors sheet. MPR 300, fiberglass, washable and 5-inch filters are not equivalents. |   |   |
| Two 4-inch Basics and Defense items were cut on September 1. Their base weeks are at the old price and were not adjusted. |   |   |

**Sheet: Season**

| Season and growth |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Turns clean spring and summer weeks into thirteen fall weeks, using the same weeks a year ago. |   |   |   |   |   |   |
| Clean week, 2026 | Same week, 2025 | Site boxes, 2026 | Amazon boxes, 2026 | Site boxes, 2025 | Amazon boxes, 2025 |   |
| 2026-03-09 | 2025-03-10 | 31159 | 3187 | 29493 | 2981 |   |
| 2026-03-16 | 2025-03-17 | 31045 | 3247 | 29265 | 2986 |   |
| 2026-03-23 | 2025-03-24 | 30856 | 3087 | 28906 | 2873 |   |
| 2026-03-30 | 2025-03-31 | 30385 | 3312 | 28841 | 2972 |   |
| 2026-04-06 | 2025-04-07 | 30154 | 3261 | 28610 | 3005 |   |
| 2026-04-13 | 2025-04-14 | 29811 | 3202 | 28251 | 3078 |   |
| 2026-04-20 | 2025-04-21 | 29845 | 3143 | 28500 | 2861 |   |
| 2026-04-27 | 2025-04-28 | 29767 | 3192 | 27760 | 2876 |   |
| 2026-06-29 | 2025-06-30 | 28627 | 2938 | 26493 | 2755 |   |
| 2026-08-03 | 2025-08-04 | 28939 | 3102 | 27125 | 2876 |   |
| Average |   | 30058.8 | 3167.1 | 28324.4 | 2926.3 |   |
| Forecast week | Same week, 2025 | Site boxes, 2025 | Amazon boxes, 2025 | Both, Cyber Week smoothed | Share of 13 weeks | Price step |
| 2026-10-05 | 2025-10-06 | 29293 | 3017 | 32310 | 0.0733 | October 5 |
| 2026-10-12 | 2025-10-13 | 29715 | 3033 | 32748 | 0.0743 | October 5 |
| 2026-10-19 | 2025-10-20 | 29995 | 3119 | 33114 | 0.0751 | October 5 |
| 2026-10-26 | 2025-10-27 | 30370 | 3082 | 33452 | 0.0759 | October 5 |
| 2026-11-02 | 2025-11-03 | 30397 | 3246 | 33643 | 0.0763 | November 2 |
| 2026-11-09 | 2025-11-10 | 30579 | 3133 | 33712 | 0.0764 | November 2 |
| 2026-11-16 | 2025-11-17 | 30584 | 3309 | 33893 | 0.0769 | November 2 |
| 2026-11-23 | 2025-11-24 | 34073 | 3267 | 34283 | 0.0777 | November 2 |
| 2026-11-30 | 2025-12-01 | 31432 | 3241 | 34673 | 0.0786 | November 2 |
| 2026-12-07 | 2025-12-08 | 31706 | 3296 | 35002 | 0.0794 | November 2 |
| 2026-12-14 | 2025-12-15 | 30993 | 3327 | 34320 | 0.0778 | November 2 |
| 2026-12-21 | 2025-12-22 | 31815 | 3203 | 35018 | 0.0794 | November 2 |
| 2026-12-28 | 2025-12-29 | 31528 | 3328 | 34856 | 0.079 | November 2 |
| Site: fall week over clean week, without Cyber Week |   |   |   | 1.0839 |   |   |
| Amazon: same |   |   |   | 1.0917 |   |   |
| Share of the season before November 2 |   |   |   | 0.2985 |   |   |
| Because the clean weeks and the fall weeks of 2025 sit the same distance apart as those of 2026, the ratio carries both season and growth. |   |   |   |   |   |   |

**Sheet: Volume**

| Base boxes by item |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ten clean weeks of 2026: no promotion, price test, price spike or smoke. Boxes per week from weekly\_sales.csv. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Channel | Mar 9 | Mar 16 | Mar 23 | Mar 30 | Apr 6 | Apr 13 | Apr 20 | Apr 27 | Jun 29 | Aug 3 | Average week | 13-week base boxes | Key |
| CW-B08-14X20X1-04 | site | 250 | 243 | 265 | 255 | 239 | 265 | 240 | 248 | 257 | 277 | 253.9 | 3577.6 | CW-B08-14X20X1-04\|site |
| CW-B08-14X20X1-06 | site | 448 | 431 | 431 | 463 | 439 | 462 | 441 | 436 | 404 | 442 | 439.7 | 6195.63 | CW-B08-14X20X1-06\|site |
| CW-B08-14X20X1-12 | site | 302 | 283 | 293 | 323 | 284 | 265 | 266 | 271 | 260 | 282 | 282.9 | 3986.23 | CW-B08-14X20X1-12\|site |
| CW-P11-14X20X1-04 | site | 205 | 198 | 220 | 191 | 227 | 177 | 219 | 208 | 194 | 192 | 203.1 | 2861.8 | CW-P11-14X20X1-04\|site |
| CW-P11-14X20X1-06 | site | 465 | 464 | 431 | 424 | 428 | 415 | 424 | 411 | 382 | 399 | 424.3 | 5978.64 | CW-P11-14X20X1-06\|site |
| CW-P11-14X20X1-12 | site | 243 | 271 | 230 | 250 | 248 | 244 | 252 | 246 | 271 | 226 | 248.1 | 3495.88 | CW-P11-14X20X1-12\|site |
| CW-D13-14X20X1-04 | site | 175 | 170 | 163 | 144 | 145 | 147 | 139 | 159 | 165 | 151 | 155.8 | 2195.31 | CW-D13-14X20X1-04\|site |
| CW-D13-14X20X1-06 | site | 316 | 369 | 326 | 328 | 348 | 345 | 349 | 332 | 291 | 331 | 333.5 | 4699.21 | CW-D13-14X20X1-06\|site |
| CW-D13-14X20X1-12 | site | 254 | 232 | 235 | 275 | 219 | 267 | 234 | 269 | 210 | 211 | 240.6 | 3390.2 | CW-D13-14X20X1-12\|site |
| CW-B08-14X25X1-04 | site | 158 | 144 | 145 | 158 | 153 | 156 | 141 | 139 | 137 | 129 | 146 | 2057.23 | CW-B08-14X25X1-04\|site |
| CW-B08-14X25X1-06 | site | 249 | 259 | 260 | 267 | 246 | 251 | 231 | 254 | 194 | 266 | 247.7 | 3490.24 | CW-B08-14X25X1-06\|site |
| CW-B08-14X25X1-12 | site | 156 | 194 | 157 | 165 | 166 | 165 | 139 | 144 | 141 | 145 | 157.2 | 2215.04 | CW-B08-14X25X1-12\|site |
| CW-P11-14X25X1-04 | site | 119 | 111 | 106 | 114 | 115 | 113 | 127 | 111 | 116 | 119 | 115.1 | 1621.83 | CW-P11-14X25X1-04\|site |
| CW-P11-14X25X1-06 | site | 222 | 248 | 230 | 245 | 206 | 205 | 228 | 221 | 209 | 245 | 225.9 | 3183.06 | CW-P11-14X25X1-06\|site |
| CW-P11-14X25X1-12 | site | 163 | 139 | 105 | 143 | 143 | 147 | 172 | 123 | 126 | 151 | 141.2 | 1989.59 | CW-P11-14X25X1-12\|site |
| CW-D13-14X25X1-04 | site | 90 | 73 | 88 | 90 | 82 | 88 | 80 | 84 | 97 | 75 | 84.7 | 1193.47 | CW-D13-14X25X1-04\|site |
| CW-D13-14X25X1-06 | site | 205 | 201 | 206 | 197 | 196 | 204 | 174 | 194 | 179 | 159 | 191.5 | 2698.35 | CW-D13-14X25X1-06\|site |
| CW-D13-14X25X1-12 | site | 136 | 137 | 116 | 124 | 139 | 130 | 121 | 125 | 103 | 128 | 125.9 | 1774.01 | CW-D13-14X25X1-12\|site |
| CW-B08-16X20X1-04 | site | 415 | 438 | 466 | 409 | 436 | 439 | 442 | 436 | 440 | 385 | 430.6 | 6067.41 | CW-B08-16X20X1-04\|site |
| CW-B08-16X20X1-06 | site | 710 | 733 | 761 | 692 | 740 | 792 | 748 | 757 | 683 | 670 | 728.6 | 10266.4 | CW-B08-16X20X1-06\|site |
| CW-B08-16X20X1-12 | site | 442 | 547 | 481 | 456 | 460 | 461 | 444 | 464 | 384 | 461 | 460 | 6481.67 | CW-B08-16X20X1-12\|site |
| CW-P11-16X20X1-04 | site | 341 | 340 | 400 | 367 | 313 | 331 | 352 | 350 | 322 | 342 | 345.8 | 4872.53 | CW-P11-16X20X1-04\|site |
| CW-P11-16X20X1-06 | site | 749 | 690 | 696 | 714 | 735 | 737 | 723 | 624 | 624 | 658 | 695 | 9792.96 | CW-P11-16X20X1-06\|site |
| CW-P11-16X20X1-12 | site | 468 | 453 | 422 | 406 | 424 | 439 | 426 | 419 | 394 | 376 | 422.7 | 5956.09 | CW-P11-16X20X1-12\|site |
| CW-D13-16X20X1-04 | site | 282 | 252 | 307 | 247 | 234 | 253 | 262 | 247 | 219 | 237 | 254 | 3579.01 | CW-D13-16X20X1-04\|site |
| CW-D13-16X20X1-06 | site | 534 | 613 | 577 | 553 | 558 | 545 | 566 | 569 | 568 | 579 | 566.2 | 7978.09 | CW-D13-16X20X1-06\|site |
| CW-D13-16X20X1-12 | site | 398 | 408 | 405 | 383 | 399 | 364 | 425 | 369 | 366 | 389 | 390.6 | 5503.79 | CW-D13-16X20X1-12\|site |
| CW-B08-16X24X1-04 | site | 103 | 102 | 111 | 93 | 108 | 101 | 103 | 97 | 81 | 109 | 100.8 | 1420.33 | CW-B08-16X24X1-04\|site |
| CW-B08-16X24X1-06 | site | 184 | 193 | 161 | 173 | 182 | 171 | 163 | 167 | 147 | 168 | 170.9 | 2408.08 | CW-B08-16X24X1-06\|site |
| CW-B08-16X24X1-12 | site | 122 | 88 | 109 | 116 | 102 | 115 | 85 | 107 | 115 | 96 | 105.5 | 1486.56 | CW-B08-16X24X1-12\|site |
| CW-P11-16X24X1-04 | site | 80 | 95 | 77 | 70 | 76 | 100 | 66 | 80 | 87 | 70 | 80.1 | 1128.66 | CW-P11-16X24X1-04\|site |
| CW-P11-16X24X1-06 | site | 149 | 196 | 173 | 153 | 176 | 191 | 157 | 154 | 163 | 172 | 168.4 | 2372.86 | CW-P11-16X24X1-06\|site |
| CW-P11-16X24X1-12 | site | 92 | 87 | 95 | 95 | 100 | 99 | 117 | 101 | 96 | 104 | 98.6 | 1389.33 | CW-P11-16X24X1-12\|site |
| CW-D13-16X24X1-04 | site | 67 | 61 | 69 | 62 | 64 | 69 | 58 | 52 | 49 | 48 | 59.9 | 844.027 | CW-D13-16X24X1-04\|site |
| CW-D13-16X24X1-06 | site | 135 | 136 | 113 | 144 | 147 | 134 | 132 | 140 | 149 | 109 | 133.9 | 1886.73 | CW-D13-16X24X1-06\|site |
| CW-D13-16X24X1-12 | site | 96 | 84 | 87 | 95 | 90 | 89 | 69 | 86 | 80 | 93 | 86.9 | 1224.47 | CW-D13-16X24X1-12\|site |
| CW-B08-16X25X1-04 | site | 598 | 552 | 591 | 591 | 588 | 576 | 549 | 615 | 534 | 549 | 574.3 | 8092.23 | CW-B08-16X25X1-04\|site |
| CW-B08-16X25X1-06 | site | 1087 | 1033 | 1010 | 982 | 1014 | 861 | 969 | 1057 | 895 | 975 | 988.3 | 13925.7 | CW-B08-16X25X1-06\|site |
| CW-B08-16X25X1-12 | site | 671 | 673 | 635 | 681 | 576 | 584 | 571 | 613 | 621 | 662 | 628.7 | 8858.76 | CW-B08-16X25X1-12\|site |
| CW-P11-16X25X1-04 | site | 473 | 468 | 463 | 451 | 500 | 479 | 397 | 467 | 477 | 431 | 460.6 | 6490.13 | CW-P11-16X25X1-04\|site |
| CW-P11-16X25X1-06 | site | 1003 | 954 | 947 | 935 | 827 | 901 | 947 | 840 | 969 | 815 | 913.8 | 12876 | CW-P11-16X25X1-06\|site |
| CW-P11-16X25X1-12 | site | 585 | 611 | 587 | 538 | 570 | 574 | 536 | 619 | 545 | 586 | 575.1 | 8103.5 | CW-P11-16X25X1-12\|site |
| CW-D13-16X25X1-04 | site | 364 | 322 | 367 | 351 | 311 | 366 | 346 | 327 | 373 | 319 | 344.6 | 4855.62 | CW-D13-16X25X1-04\|site |
| CW-D13-16X25X1-06 | site | 819 | 785 | 772 | 766 | 762 | 732 | 749 | 704 | 647 | 726 | 746.2 | 10514.4 | CW-D13-16X25X1-06\|site |
| CW-D13-16X25X1-12 | site | 527 | 516 | 554 | 490 | 490 | 528 | 532 | 572 | 513 | 495 | 521.7 | 7351.06 | CW-D13-16X25X1-12\|site |
| CW-B08-18X20X1-04 | site | 96 | 98 | 119 | 98 | 102 | 92 | 87 | 104 | 94 | 91 | 98.1 | 1382.29 | CW-B08-18X20X1-04\|site |
| CW-B08-18X20X1-06 | site | 170 | 199 | 190 | 176 | 180 | 191 | 177 | 165 | 130 | 182 | 176 | 2479.94 | CW-B08-18X20X1-06\|site |
| CW-B08-18X20X1-12 | site | 110 | 100 | 121 | 112 | 118 | 98 | 121 | 105 | 109 | 104 | 109.8 | 1547.15 | CW-B08-18X20X1-12\|site |
| CW-P11-18X20X1-04 | site | 99 | 80 | 80 | 75 | 76 | 84 | 82 | 71 | 88 | 76 | 81.1 | 1142.75 | CW-P11-18X20X1-04\|site |
| CW-P11-18X20X1-06 | site | 161 | 173 | 151 | 182 | 158 | 149 | 202 | 159 | 166 | 163 | 166.4 | 2344.67 | CW-P11-18X20X1-06\|site |
| CW-P11-18X20X1-12 | site | 117 | 100 | 101 | 110 | 124 | 85 | 116 | 91 | 100 | 95 | 103.9 | 1464.01 | CW-P11-18X20X1-12\|site |
| CW-D13-18X20X1-04 | site | 67 | 59 | 48 | 54 | 53 | 59 | 58 | 59 | 64 | 64 | 58.5 | 824.3 | CW-D13-18X20X1-04\|site |
| CW-D13-18X20X1-06 | site | 131 | 118 | 144 | 128 | 148 | 104 | 137 | 114 | 126 | 130 | 128 | 1803.6 | CW-D13-18X20X1-06\|site |
| CW-D13-18X20X1-12 | site | 105 | 83 | 95 | 86 | 80 | 90 | 92 | 85 | 91 | 79 | 88.6 | 1248.43 | CW-D13-18X20X1-12\|site |
| CW-B08-20X20X1-04 | site | 532 | 597 | 493 | 513 | 481 | 477 | 486 | 528 | 479 | 475 | 506.1 | 7131.25 | CW-B08-20X20X1-04\|site |
| CW-B08-20X20X1-06 | site | 899 | 866 | 856 | 868 | 856 | 861 | 801 | 815 | 843 | 823 | 848.8 | 11960.1 | CW-B08-20X20X1-06\|site |
| CW-B08-20X20X1-12 | site | 578 | 538 | 561 | 557 | 590 | 521 | 496 | 487 | 495 | 565 | 538.8 | 7592.01 | CW-B08-20X20X1-12\|site |

… (79 more rows in the original file)

**Sheet: 30-day price**

| Average price in the 30 days before September 8 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| August 9 to September 7, 2026, each day counted once, from price\_history.csv. Base for the Utah cap. |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Channel | Type | Campaign | Start | End | Price | Days in window | Days counted | Key | Window start | 2026-08-09 |
| AE-M11-16X20X1-06 | site | regular |   | 2025-10-01 |   | 54.99 | 30 | 30 | AE-M11-16X20X1-06\|site | Window end | 2026-09-07 |
| AE-M11-16X25X1-06 | site | regular |   | 2025-10-01 |   | 57.99 | 30 | 30 | AE-M11-16X25X1-06\|site | Emergency declared | 2026-09-08 |
| AE-M11-16X25X4-02 | site | regular |   | 2025-10-01 |   | 56.99 | 30 | 30 | AE-M11-16X25X4-02\|site |   |   |
| AE-M11-20X20X1-06 | site | regular |   | 2025-10-01 |   | 59.49 | 30 | 30 | AE-M11-20X20X1-06\|site | If averaged by boxes sold instead |   |
| AE-M11-20X25X1-06 | site | regular |   | 2025-10-01 |   | 63.99 | 30 | 30 | AE-M11-20X25X1-06\|site | 41 site rows would come down by \$0.50 to \$1.00 for October, |   |
| AE-M13-16X20X1-06 | site | regular |   | 2025-10-01 |   | 68.49 | 30 | 30 | AE-M13-16X20X1-06\|site | costing about \$49,000 and leaving the thirteen weeks at 27.9%. |   |
| AE-M13-16X25X1-06 | site | regular |   | 2025-10-01 |   | 71.99 | 30 | 30 | AE-M13-16X25X1-06\|site | Saved result; boxes sold by day are estimated from weekly sales. |   |
| AE-M13-16X25X4-02 | site | regular |   | 2025-10-01 |   | 69.99 | 30 | 30 | AE-M13-16X25X4-02\|site |   |   |
| AE-M13-20X20X1-06 | site | regular |   | 2025-10-01 |   | 73.99 | 30 | 30 | AE-M13-20X20X1-06\|site |   |   |
| AE-M13-20X25X1-06 | site | regular |   | 2025-10-01 |   | 78.99 | 30 | 30 | AE-M13-20X25X1-06\|site |   |   |
| CW-B08-14X20X1-04 | site | regular |   | 2026-03-02 |   | 27.49 | 30 | 25 | CW-B08-14X20X1-04\|site |   |   |
| CW-B08-14X20X1-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 23.37 | 5 | 5 | CW-B08-14X20X1-04\|site |   |   |
| CW-B08-14X20X1-06 | site | regular |   | 2026-03-02 |   | 35.99 | 30 | 25 | CW-B08-14X20X1-06\|site |   |   |
| CW-B08-14X20X1-06 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 30.59 | 5 | 5 | CW-B08-14X20X1-06\|site |   |   |
| CW-B08-14X20X1-12 | site | regular |   | 2026-03-02 |   | 61.49 | 30 | 25 | CW-B08-14X20X1-12\|site |   |   |
| CW-B08-14X20X1-12 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 52.27 | 5 | 5 | CW-B08-14X20X1-12\|site |   |   |
| CW-B08-14X25X1-04 | site | regular |   | 2026-03-02 |   | 29.49 | 30 | 25 | CW-B08-14X25X1-04\|site |   |   |
| CW-B08-14X25X1-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 25.07 | 5 | 5 | CW-B08-14X25X1-04\|site |   |   |
| CW-B08-14X25X1-06 | site | regular |   | 2026-07-29 |   | 38.49 | 30 | 25 | CW-B08-14X25X1-06\|site |   |   |
| CW-B08-14X25X1-06 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 32.72 | 5 | 5 | CW-B08-14X25X1-06\|site |   |   |
| CW-B08-14X25X1-12 | site | regular |   | 2026-03-02 |   | 66.49 | 30 | 25 | CW-B08-14X25X1-12\|site |   |   |
| CW-B08-14X25X1-12 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 56.52 | 5 | 5 | CW-B08-14X25X1-12\|site |   |   |
| CW-B08-16X20X1-04 | site | regular |   | 2026-03-02 |   | 28.49 | 30 | 25 | CW-B08-16X20X1-04\|site |   |   |
| CW-B08-16X20X1-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 24.22 | 5 | 5 | CW-B08-16X20X1-04\|site |   |   |
| CW-B08-16X20X1-06 | site | regular |   | 2026-03-02 |   | 36.99 | 30 | 25 | CW-B08-16X20X1-06\|site |   |   |
| CW-B08-16X20X1-06 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 31.44 | 5 | 5 | CW-B08-16X20X1-06\|site |   |   |
| CW-B08-16X20X1-12 | site | regular |   | 2026-03-02 |   | 63.49 | 30 | 25 | CW-B08-16X20X1-12\|site |   |   |
| CW-B08-16X20X1-12 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 53.97 | 5 | 5 | CW-B08-16X20X1-12\|site |   |   |
| CW-B08-16X24X1-04 | site | regular |   | 2026-03-02 |   | 29.99 | 30 | 25 | CW-B08-16X24X1-04\|site |   |   |
| CW-B08-16X24X1-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 25.49 | 5 | 5 | CW-B08-16X24X1-04\|site |   |   |
| CW-B08-16X24X1-06 | site | regular |   | 2026-03-02 |   | 38.99 | 30 | 25 | CW-B08-16X24X1-06\|site |   |   |
| CW-B08-16X24X1-06 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 33.14 | 5 | 5 | CW-B08-16X24X1-06\|site |   |   |
| CW-B08-16X24X1-12 | site | regular |   | 2026-03-02 |   | 66.99 | 30 | 25 | CW-B08-16X24X1-12\|site |   |   |
| CW-B08-16X24X1-12 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 56.94 | 5 | 5 | CW-B08-16X24X1-12\|site |   |   |
| CW-B08-16X25X1-04 | site | regular |   | 2026-03-02 |   | 29.99 | 30 | 25 | CW-B08-16X25X1-04\|site |   |   |
| CW-B08-16X25X1-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 25.49 | 5 | 5 | CW-B08-16X25X1-04\|site |   |   |
| CW-B08-16X25X1-06 | site | regular |   | 2026-03-02 |   | 38.99 | 30 | 25 | CW-B08-16X25X1-06\|site |   |   |
| CW-B08-16X25X1-06 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 33.14 | 5 | 5 | CW-B08-16X25X1-06\|site |   |   |
| CW-B08-16X25X1-12 | site | regular |   | 2026-03-02 |   | 66.99 | 30 | 25 | CW-B08-16X25X1-12\|site |   |   |
| CW-B08-16X25X1-12 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 56.94 | 5 | 5 | CW-B08-16X25X1-12\|site |   |   |
| CW-B08-16X25X4-02 | site | regular |   | 2026-03-02 |   | 37.99 | 30 | 25 | CW-B08-16X25X4-02\|site |   |   |
| CW-B08-16X25X4-02 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 32.29 | 5 | 5 | CW-B08-16X25X4-02\|site |   |   |
| CW-B08-16X25X4-04 | site | regular |   | 2026-03-02 |   | 67.99 | 30 | 25 | CW-B08-16X25X4-04\|site |   |   |
| CW-B08-16X25X4-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 57.79 | 5 | 5 | CW-B08-16X25X4-04\|site |   |   |
| CW-B08-18X20X1-04 | site | regular |   | 2026-03-02 |   | 30.49 | 30 | 25 | CW-B08-18X20X1-04\|site |   |   |
| CW-B08-18X20X1-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 25.92 | 5 | 5 | CW-B08-18X20X1-04\|site |   |   |
| CW-B08-18X20X1-06 | site | regular |   | 2026-03-02 |   | 39.49 | 30 | 25 | CW-B08-18X20X1-06\|site |   |   |
| CW-B08-18X20X1-06 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 33.57 | 5 | 5 | CW-B08-18X20X1-06\|site |   |   |
| CW-B08-18X20X1-12 | site | regular |   | 2026-03-02 |   | 67.49 | 30 | 25 | CW-B08-18X20X1-12\|site |   |   |
| CW-B08-18X20X1-12 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 57.37 | 5 | 5 | CW-B08-18X20X1-12\|site |   |   |
| CW-B08-20X20X1-04 | site | regular |   | 2026-03-02 |   | 30.99 | 30 | 25 | CW-B08-20X20X1-04\|site |   |   |
| CW-B08-20X20X1-04 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 26.34 | 5 | 5 | CW-B08-20X20X1-04\|site |   |   |
| CW-B08-20X20X1-06 | site | regular |   | 2026-03-02 |   | 39.99 | 30 | 25 | CW-B08-20X20X1-06\|site |   |   |
| CW-B08-20X20X1-06 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 33.99 | 5 | 5 | CW-B08-20X20X1-06\|site |   |   |
| CW-B08-20X20X1-12 | site | regular |   | 2026-03-02 |   | 68.99 | 30 | 25 | CW-B08-20X20X1-12\|site |   |   |
| CW-B08-20X20X1-12 | site | promo | LABOR DAY 15 | 2026-09-03 | 2026-09-07 | 58.64 | 5 | 5 | CW-B08-20X20X1-12\|site |   |   |
| CW-B08-20X20X4-02 | site | regular |   | 2026-03-02 | 2026-08-31 | 44.99 | 23 | 23 | CW-B08-20X20X4-02\|site |   |   |

… (187 more rows in the original file)

**Sheet: Competitors**

| Competitor listings, September 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 255 listings captured. Excluded ones say why. The lowest usable match is the benchmark. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Listing ID | Retailer | Sold by | Title | Size read from title | Rating | MERV | Filters | Price | Shipping | Delivered price | In stock | Note | Why not used | Match key | Rating |
| NAS285309 | Northgate Air Supply | Northgate Air Supply | ForeverFrame Washable Electrostatic Filter 14x20x1, 1 ct | 14x20x1 | Washable | 0 | 1 | 34.99 | 7.49 | 42.48 | in stock |   | Not MERV 8, 11 or 13 |   | MERV 8 |
| THC537948 | Tolliver Home Centers | Tolliver Home Centers | HomeGuard 14 in. x 20 in. x 1 in. Fiberglass Air Filter (12-Pack) | 14x20x1 | Fiberglass | 0 | 12 | 17.97 | 5.99 | 23.96 | in stock |   | Not MERV 8, 11 or 13 |   | MERV 11 |
| NAS713370 | Northgate Air Supply | Northgate Air Supply | ClearPleat Basic Dust Filter 14x20x1, MPR 300, 4 ct | 14x20x1 | MPR 300 | 5 | 4 | 18.49 | 7.49 | 25.98 | in stock |   | Not MERV 8, 11 or 13 |   | MERV 13 |
| NAS433890 | Northgate Air Supply | Northgate Air Supply | ClearPleat Basic Dust Filter 14x20x1, MPR 300, 6 ct | 14x20x1 | MPR 300 | 5 | 6 | 24.99 | 7.49 | 32.48 | in stock |   | Not MERV 8, 11 or 13 |   | FPR 5 |
| NAS899694 | Northgate Air Supply | Northgate Air Supply | ClearPleat Basic Dust Filter 14x20x1, MPR 300, 12 ct | 14x20x1 | MPR 300 | 5 | 12 | 38.49 | 7.49 | 45.98 | in stock |   | Not MERV 8, 11 or 13 |   | FPR 7 |
| FH953429 | FilterHarbor | FilterHarbor | 14x20x1 MERV 8 Pleated AC Furnace Air Filter, 4 Pack | 14x20x1 | MERV 8 | 8 | 4 | 36.99 | 0 | 36.99 | in stock |   |   | 14x20x1\|8\|4 | FPR 10 |
| FH221768 | FilterHarbor | FilterHarbor | 14x20x1 MERV 8 Pleated AC Furnace Air Filter, 5 Pack | 14x20x1 | MERV 8 | 8 | 5 | 44.49 | 0 | 44.49 | in stock |   |   | 14x20x1\|8\|5 | MPR 300 |
| THC911940 | Tolliver Home Centers | Northstar Home Goods | HomeGuard 14 in. x 20 in. x 1 in. Everyday Pleated Air Filter FPR 5 (6-Pack) | 14x20x1 | FPR 5 | 8 | 6 | 32.97 | 5.99 | 38.96 | in stock | marketplace seller | Marketplace seller |   | MPR 700 |
| THC569340 | Tolliver Home Centers | Tolliver Home Centers | HomeGuard 14 in. x 20 in. x 1 in. Everyday Pleated Air Filter FPR 5 (6-Pack) | 14x20x1 | FPR 5 | 8 | 6 | 45.49 | 0 | 45.49 | in stock |   |   | 14x20x1\|8\|6 | MPR 800 |
| NAS745330 | Northgate Air Supply | Northgate Air Supply | ClearPleat Dust &amp; Pollen Filter 14x20x1, MPR 700, 6 ct | 14x20x1 | MPR 700 | 8 | 6 | 40.49 | 7.49 | 47.98 | in stock |   |   | 14x20x1\|8\|6 | MPR 1000 |
| FH741642 | FilterHarbor | FilterHarbor | 14x20x1 MERV 8 Pleated AC Furnace Air Filter, 6 Pack | 14x20x1 | MERV 8 | 8 | 6 | 47.99 | 0 | 47.99 | in stock |   |   | 14x20x1\|8\|6 | MPR 1200 |
| NAS284424 | Northgate Air Supply | Northgate Air Supply | ClearPleat Dust &amp; Pollen Filter 14x20x1, MPR 700, 12 ct | 14x20x1 | MPR 700 | 8 | 12 | 68.49 | 0 | 68.49 | in stock |   |   | 14x20x1\|8\|12 | MPR 1900 |
| NAS595180 | Northgate Air Supply | Northgate Air Supply | ClearPleat Micro Allergen Filter 14x20x1, MPR 1000, 4 ct | 14x20x1 | MPR 1000 | 11 | 4 | 31.99 | 7.49 | 39.48 | in stock |   |   | 14x20x1\|11\|4 | MPR 2200 |
| THC761810 | Tolliver Home Centers | Tolliver Home Centers | HomeGuard 14 in. x 20 in. x 1 in. Allergen Pleated Air Filter FPR 7 (4-Pack) | 14x20x1 | FPR 7 | 11 | 4 | 33.97 | 5.99 | 39.96 | in stock |   |   | 14x20x1\|11\|4 | Fiberglass |
| FH563807 | FilterHarbor | FilterHarbor | 14x20x1 MERV 11 Pleated AC Furnace Air Filter, 4 Pack | 14x20x1 | MERV 11 | 11 | 4 | 43.49 | 0 | 43.49 | in stock |   |   | 14x20x1\|11\|4 | Washable |
| NAS697905 | Northgate Air Supply | Northgate Air Supply | ClearPleat Micro Allergen Filter 14x20x1, MPR 1000, 6 ct | 14x20x1 | MPR 1000 | 11 | 6 | 51.99 | 0 | 51.99 | in stock |   |   | 14x20x1\|11\|6 |   |
| NAS376713 | Northgate Air Supply | Northgate Air Supply | ClearPleat Micro Allergen Filter 13.7 x 19.7 x 0.8 in actual, MPR 1000, 12 ct | 14x20x1 | MPR 1000 | 11 | 12 | 77.49 | 0 | 77.49 | in stock |   |   | 14x20x1\|11\|12 |   |
| FH626259 | FilterHarbor | FilterHarbor | 14x20x1 MERV 11 Pleated AC Furnace Air Filter, 12 Pack | 14x20x1 | MERV 11 | 11 | 12 | 82.99 | 0 | 82.99 | in stock |   |   | 14x20x1\|11\|12 |   |

… (the rest is in the original file)

## memo\_air\_filter\_prices.docx

[Open the file](output/memo_air_filter_prices.docx) · Word document, 40 KB

**Memo**

**To:** Harold Schmidt, Chief Operating Officer

**From:** Malia Scott, VP Merchandising

**Date:** September 18, 2026

**Subject:** Air filter prices for October 5

**All four can’t be had. I would give up the 103 limit on five key value items, and take prices up in two steps, October 5 and November 2.** Together the steps earn 28.1% of net sales over the thirteen weeks, against 24.0% if we leave prices alone.

The October 5 file can’t reach 28% by itself. Held to January 3 it earns 26.6%. Utah is under a smoke emergency through October 31, and state law then limits a price to 10% over its average for the 30 days before the September 8 declaration. The August Defense sale and Labor Day pulled those averages down, so most items can rise about 7% and Defense 6- and 12-packs about 2%. We have one U.S. price list, so the limit applies everywhere.

**I need two decisions from you:** (1) let the five items go over 103, and (2) approve the November 2 prices, which load only if the emergency has ended. They are in the working file, not in the October 5 upload.

##### Forecast, October 5 to January 3

| **Site and Amazon, October 1 costs** | **Leave prices alone** | **October 5 file, held to January 3** | **October 5, then November 2** |
|--------------------------------------|------------------------|---------------------------------------|--------------------------------|
| Filters shipped                      | 3,141,480              | 3,087,673 (−1.7%)                     | 3,044,460 (−3.1%)              |
| Net sales                            | \$27.46M               | \$28.27M                              | \$28.53M                       |
| Contribution                         | \$6.58M                | \$7.52M (+\$0.94M)                    | \$8.00M (+\$1.42M)             |
| **Contribution, % of net sales**     | **24.0%**              | **26.6%**                             | **28.1%**                      |

##### What moves and why

|         | **Average price change, October 5** | **Average price change, November 2\*** | **Contribution, today** | **Contribution, two steps** | **Why**                                                                     |
|---------|-------------------------------------|----------------------------------------|-------------------------|-----------------------------|-----------------------------------------------------------------------------|
| Basics  | +6.0%                               | +9.6%                                  | 26.4%                   | 30.6%                       | Filter cost up 11%                                                          |
| Plus    | +5.8%                               | +8.1%                                  | 26.8%                   | 30.7%                       | Filter cost up 10%                                                          |
| Defense | +3.1%                               | +9.7%                                  | 22.7%                   | 27.1%                       | Filter cost up 10%; held down in October by the Utah limit                  |
| Aerlund | +5.3%                               | +5.3%                                  | 5.6%                    | 11.1%                       | Raised to the new MAP; not on Amazon                                        |
| Amazon  | +2.0%                               | +5.9%                                  | 20.3%                   | 24.0%                       | 12-packs come off; the rest sit at or just under the site’s delivered price |

\*Total change from today’s price. No item goes up more than 12%.

**Amazon.** Twelve 12-packs come off. Amazon’s fees run \$44 to \$54 a box, so they lose money at our own site’s October prices. Ten other listings drop 2% to 9%. Amazon has withheld the Featured Offer from every listing priced above our site’s delivered price, and those sell about a third as much.

**Aerlund.** The new MAP starts Thursday, October 1, so these ten rows need to load on Monday, September 28. Autoship comes off them, because a 10% discount shown on the page would advertise below MAP. One violation stops shipments on the item for 30 days.

##### What each condition is worth

| **If we give up**                 | **October 5 file alone** | **With November 2** | **Contribution, with November 2** | **Filters** | **What it takes**                                                       |
|-----------------------------------|--------------------------|---------------------|-----------------------------------|-------------|-------------------------------------------------------------------------|
| **103 on five items (my choice)** | **26.6%**                | **28.1%**           | **\$8.00M**                       | **−3.1%**   | **Five items end at 116 to 133; the other eleven stay at 103 or lower** |
| 28% contribution                  | 25.7%                    | 26.7%               | \$7.56M                           | −1.1%       | Nothing more, and we miss by 1.3 points                                 |
| 4% volume limit                   | 25.7%                    | 26.7%               | \$7.56M                           | −1.1%       | Buys nothing: the other limits stop prices first                        |
| 12% limit                         | 25.7%                    | 28.1%               | \$7.99M                           | −2.7%       | 79 prices up more than 12%, the largest 26%                             |

The five are the Basics 16x25x1 6-pack and, in 20x25x1, the Basics 6- and 12-packs, the Plus 6-pack and the Defense 6-pack. They are the same five that are over 103 today, at 104 to 120. They make up 11% of boxes, and I expect to sell about 7% fewer of them. The widest gap is the Basics 20x25x1 12-pack: \$81.99 with us by November, \$61.49 at Tolliver. Holding all sixteen items to 103 would cost \$442,000. It would also put the Basics 20x25x1 12-pack at \$62.99, earning 11.7%, below our own 15% floor. The last three rows all need that exception.

##### Lars’s three tests

Lars counted only the items whose price changed. I counted every box on the page, because buyers switch between boxes, and used October 1 costs.

- **T-231, Defense up 10%: use it.** Contribution per visitor rose 7.8%. Defense goes up in every size, about 2% in October for 6- and 12-packs and more in November. The 16x25x1 6-pack stops at \$60.49, not the tested \$64.99, to stay under 103.

- **T-236, Plus 12-pack to \$88.49: use part of it.** Contribution per visitor rose 2.7%. \$88.49 would index at 106.6, so it goes to \$84.99.

- **T-240, Basics down 12%: do not roll it out.** The lower prices also ran in our Google Shopping ads, which brought the low-price group 33% more Shopping visitors, drawn by that price. On all other traffic, Basics boxes rose 16%, not 66%, and contribution per visitor fell 10%. Across all Basics it would cost about \$730,000 over the thirteen weeks. Whether cheaper Shopping ads pay is still open; I’d have Lars test that by alternating weeks.

##### Was-prices

Most have to come off. The struck-through figures are list prices. In two years of records we have not charged one of them on the site, and showing them as a former price invites a deceptive-pricing claim. Two are real: the Basics 20x20x4 2-pack at \$44.99 and the Defense 20x20x4 4-pack at \$119.99 both sold at those prices from March through August. Those stay until November 2.

##### Risks and assumptions

- **28% has almost no slack,** about \$16,000. If buyers are somewhat more price-sensitive than the tests showed, filters fall 4.9%, over your limit, though contribution still beats leaving prices alone by \$1.26M. If filters run more than 3% down in October (the plan is 1.7%), we should revisit November 2. The reserve is the Defense 16x25x1 6-pack at its tested \$64.99: about 0.15 points more, and a sixth item over 103.

- **Demand:** the tests covered 16x25x1 on the site only; I applied the same response to every size and to Amazon.

- **Amazon:** I counted half the sales gain that comes with the Featured Offer. With none of it, filters fall 4.6%.

- **Utah:** counsel should confirm the limit before October 5. It may allow more where supplier costs rise; I did not rely on that. I averaged by calendar day; averaging by boxes sold would trim 41 prices by up to \$1.00 in October and leave us at 27.9%.

- **Not in the forecast:** smoke demand, and any Cyber Week promotion.

- **Competitor match:** MPR 700 and FPR 5 count as MERV 8, MPR 1000 and FPR 7 as MERV 11, MPR 1900 and FPR 10 as MERV 13.

## price\_upload\_2026-10-05.xlsx

[Open the file](output/price_upload_2026-10-05.xlsx) · Excel workbook, 11 KB

**Sheet: price\_upload**

| sku | channel | currency | price | compare\_at\_price | autoship\_pct | status | effective\_date | reason\_code |
|---|---|---|---|---|---|---|---|---|
| CW-B08-14X20X1-04 | site | USD | 28.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-14X20X1-06 | site | USD | 38.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-14X20X1-12 | site | USD | 65.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-14X20X1-04 | site | USD | 34.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-14X20X1-06 | site | USD | 45.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-14X20X1-12 | site | USD | 80.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-14X20X1-04 | site | USD | 44.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-14X20X1-06 | site | USD | 55.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-14X20X1-12 | site | USD | 96.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-14X25X1-04 | site | USD | 31.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-14X25X1-06 | site | USD | 40.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-14X25X1-12 | site | USD | 70.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-14X25X1-04 | site | USD | 37.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-14X25X1-06 | site | USD | 48.99 |   | 10 | active | 2026-10-05 | COST |
| CW-P11-14X25X1-12 | site | USD | 86.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-14X25X1-04 | site | USD | 47.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-14X25X1-06 | site | USD | 59.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-14X25X1-12 | site | USD | 103.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X20X1-04 | site | USD | 30.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X20X1-06 | site | USD | 38.99 |   | 10 | active | 2026-10-05 | KVI |
| CW-B08-16X20X1-12 | site | USD | 67.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-16X20X1-04 | site | USD | 35.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-16X20X1-06 | site | USD | 46.49 |   | 10 | active | 2026-10-05 | KVI |
| CW-P11-16X20X1-12 | site | USD | 83.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X20X1-04 | site | USD | 45.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X20X1-06 | site | USD | 56.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X20X1-12 | site | USD | 99.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X24X1-04 | site | USD | 31.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X24X1-06 | site | USD | 41.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X24X1-12 | site | USD | 71.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-16X24X1-04 | site | USD | 38.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-16X24X1-06 | site | USD | 48.99 |   | 10 | active | 2026-10-05 | COST |
| CW-P11-16X24X1-12 | site | USD | 87.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X24X1-04 | site | USD | 48.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X24X1-06 | site | USD | 59.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X24X1-12 | site | USD | 104.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X25X1-04 | site | USD | 31.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X25X1-06 | site | USD | 41.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-16X25X1-12 | site | USD | 67.99 |   | 10 | active | 2026-10-05 | KVI |
| CW-P11-16X25X1-04 | site | USD | 38.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-16X25X1-06 | site | USD | 47.99 |   | 10 | active | 2026-10-05 | KVI |
| CW-P11-16X25X1-12 | site | USD | 84.99 |   | 10 | active | 2026-10-05 | KVI |
| CW-D13-16X25X1-04 | site | USD | 48.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X25X1-06 | site | USD | 59.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-16X25X1-12 | site | USD | 104.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-18X20X1-04 | site | USD | 32.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-18X20X1-06 | site | USD | 41.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-18X20X1-12 | site | USD | 71.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-18X20X1-04 | site | USD | 38.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-18X20X1-06 | site | USD | 48.99 |   | 10 | active | 2026-10-05 | COST |
| CW-P11-18X20X1-12 | site | USD | 88.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-18X20X1-04 | site | USD | 48.99 |   | 10 | active | 2026-10-05 | COST |
| CW-D13-18X20X1-06 | site | USD | 60.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-D13-18X20X1-12 | site | USD | 105.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-20X20X1-04 | site | USD | 32.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-B08-20X20X1-06 | site | USD | 41.49 |   | 10 | active | 2026-10-05 | KVI |
| CW-B08-20X20X1-12 | site | USD | 73.99 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-20X20X1-04 | site | USD | 39.49 |   | 10 | active | 2026-10-05 | LEGAL |
| CW-P11-20X20X1-06 | site | USD | 48.99 |   | 10 | active | 2026-10-05 | COST |

… (77 more rows in the original file)

**Sheet: codes**

| field | allowed values |
|---|---|
| price | Number, two decimals. Required on active rows. |
| compare\_at\_price | Number, two decimals, higher than price. Blank means no strike-through is shown. Site rows only. |
| autoship\_pct | 0, 5 or 10. The discount shows on the product page next to the one-time price. Site rows only. |
| status | active, inactive |
| effective\_date | YYYY-MM-DD |
| reason\_code | COST, KVI, MAP, LADDER, FLOOR, CHANNEL, LEGAL, HOLD, OTHER |
