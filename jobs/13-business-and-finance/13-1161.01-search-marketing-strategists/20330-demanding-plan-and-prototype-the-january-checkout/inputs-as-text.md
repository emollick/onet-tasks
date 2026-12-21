# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FY2027\_web\_KPI\_scorecard.docx

[Open the file](inputs/FY2027_web_KPI_scorecard.docx) · Word document, 37 KB

**Web Store KPI Scorecard, FY2027**

Carondelet Kitchen Parts & Equipment Co., St. Louis. Issued by Finance, 13 November 2026. Document FIN-KPI-27, rev. 2. Fiscal year is the calendar year.

**Targets**

| **KPI**                       | **Role**   | **Baseline (14 Sep to 8 Nov 2026)** | **FY2027 target** |
|-------------------------------|------------|-------------------------------------|-------------------|
| Contribution per cart         | Primary    | \$23.85                             | \$28.50 or more   |
| Web completion rate           | Supporting | 28.8%                               | 40.0% or more     |
| Assisted orders per 100 carts | Supporting | 10.7                                | 7.0 or fewer      |

The primary KPI decides between plans. Supporting KPIs are reported beside it, and the sponsor explains any miss. Targets are for the run rate once the January release is live. Planned volume for FY2027 is 91,000 carts.

**Definitions**

- A cart is one cart number, however many visits or devices it takes.

- Web completion rate is carts with a web order number, divided by all carts.

- Assisted orders are phone orders that carry a cart reference. Phone orders with no cart reference never had a cart and are outside this scorecard.

- Contribution per cart is the contribution from web orders plus assisted orders, divided by all carts.

- Contribution on an order is merchandise, less product cost, plus the shipping we charge, less the parcel freight we pay, less the payment cost, less the handling cost. Sales tax is never part of it. LTL freight is billed at cost, so it nets to zero.

**Unit costs to use**

| **Cost**                | **Amount**                                                             | **Applies to**                                                                                  |
|-------------------------|------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Card payment            | 2.6% of merchandise and shipping, plus \$0.30                          | Every web order today; phone orders from accounts without terms                                 |
| Terms payment           | 0.9% of merchandise (carrying cost and bad debt)                       | Phone orders from accounts with Net 30 terms; web orders charged to Net 30, if we ever offer it |
| Web order handling      | \$2.10 an order                                                        | Web orders                                                                                      |
| Assisted order handling | \$13.80 an order                                                       | Phone orders, including quotes closed by phone                                                  |
| Parcel freight          | As shown per cart in the export, already at the 28 December 2026 rates | Parcel goods                                                                                    |

Handling costs are variable and were reviewed in September. Development time is already budgeted and is not charged against contribution. Anyone quoting sales dollars to me instead of contribution will be asked to do it again.

Hector Guerrero, Chief Financial Officer

## OPS-114\_shipping\_tax\_terms\_rules.docx

[Open the file](inputs/OPS-114_shipping_tax_terms_rules.docx) · Word document, 37 KB

**Web Store Shipping, Tax and Terms Rules**

Operations and Credit. Rule book OPS-114, rev. 9, effective 28 December 2026. Owners: Frances Dunn (shipping), Hector Guerrero (tax and credit).

**1. Parcel shipping**

| **Parcel merchandise in the cart** | **Ground charge** |
|------------------------------------|-------------------|
| Under \$50.00                      | \$9.95            |
| \$50.00 to \$198.99                | \$14.95           |
| \$199.00 and up                    | Free (48 states)  |

1.1 The free ground threshold is judged on parcel merchandise after discounts. Freight items never count toward it. If the threshold moves, the \$14.95 band ends where the free band starts.

1.2 Alaska and Hawaii: ground charge plus \$18.00. No free shipping.

1.3 Next Day Air is \$44.95 up to 10 lb, then \$1.60 for each extra pound. It is offered only when every parcel line is in stock at the St. Louis DC. There is no free Next Day Air.

1.4 Next Day Air orders placed by 3:00 pm Central leave the same business day. The carrier delivers Monday to Friday. We do not buy Saturday delivery.

1.5 Ground from St. Louis: Missouri and Illinois 1 to 2 business days; Kansas, Iowa, Arkansas, Tennessee, Kentucky and Indiana 2; other mainland states 3 to 5.

1.6 Drop-ship lines come from the maker. Show the maker's lead time. They cannot be expedited. Split shipments carry one ground charge.

**2. Freight (LTL)**

2.1 Anything over 150 lb, or marked FRT in the catalog, ships LTL. There is no online rate today. The customer calls.

2.2 Inside sales answers quote requests within 2 business hours, 7:00 am to 5:00 pm Central, Monday to Friday. A quote holds for 7 days.

2.3 Freight goods are paid for when the quote is accepted, not before.

**3. Sales tax and exemption**

3.1 Tax is set by the ship-to address. The tax service returns one combined rate for it. Our set-up taxes merchandise only.

3.2 A certificate covers the state that issued it. It does not cover goods shipped to another state, whoever the buyer is.

3.3 Credit may take tax off an order before the certificate is checked, provided a certificate for the ship-to state is attached. The order goes on tax hold. Credit clears most holds the same business day. Nothing ships on hold.

3.4 If the certificate fails, Credit calls the buyer before adding tax. Today exempt buyers pay the tax and claim it back, or order by phone.

**4. Payment**

4.1 The web store takes Visa, Mastercard, American Express and Discover. About 31% of web card orders are on debit cards.

4.2 Net 30 accounts order on terms through inside sales: (314) 555-0142, Monday to Friday, 7:00 am to 5:00 pm Central. They may also pay by card online.

4.3 Cards are authorized when the order is placed and charged when goods ship. Split shipments are charged as they go.

4.4 Returns: 30 days, unused, original box. Electrical parts are exchange only once opened.

## cart\_sessions.csv

[Open the file](inputs/cart_sessions.csv) · CSV table, 1.3 MB

| session\_id | cart\_id | started\_at | device | channel | signed\_in | furthest\_step | error\_code | web\_order\_no |
|---|---|---|---|---|---|---|---|---|
| S70310001 | C-1046201 | 2026-09-14 00:12:32 | mobile | referral | N | 4-shipping | FRT-CALL |   |
| S70310014 | C-1046204 | 2026-09-14 00:45:50 | mobile | organic | Y | 1-cart |   |   |
| S70310026 | C-1046204 | 2026-09-14 03:16:23 | desktop | direct | Y | 1-cart |   |   |
| S70310033 | C-1046207 | 2026-09-14 03:17:50 | desktop | paid search | N | 1-cart |   |   |
| S70310049 | C-1046215 | 2026-09-14 03:52:54 | desktop | direct | Y | 5-payment |   |   |
| S70310051 | C-1046217 | 2026-09-14 04:00:22 | desktop | direct | Y | 5-payment |   |   |
| S70310062 | C-1046218 | 2026-09-14 04:07:05 | mobile | direct | N | 1-cart |   |   |
| S70310067 | C-1046222 | 2026-09-14 05:03:57 | desktop | direct | Y | 7-confirmed |   | W504102 |
| S70310077 | C-1046229 | 2026-09-14 05:10:25 | mobile | direct | N | 3-address |   |   |
| S70310090 | C-1046232 | 2026-09-14 06:04:40 | mobile | organic | Y | 1-cart |   |   |
| S70310095 | C-1046232 | 2026-09-14 06:12:04 | mobile | direct | Y | 1-cart |   |   |
| S70310100 | C-1046234 | 2026-09-14 06:15:22 | desktop | direct | N | 5-payment |   |   |
| S70310123 | C-1046241 | 2026-09-14 06:32:07 | desktop | shopping ads | Y | 7-confirmed |   | W504104 |
| S70310129 | C-1046247 | 2026-09-14 06:42:05 | desktop | organic | Y | 3-address |   |   |
| S70310139 | C-1046249 | 2026-09-14 07:05:53 | mobile | shopping ads | Y | 2-account |   |   |
| S70310158 | C-1046252 | 2026-09-14 07:08:03 | desktop | email | N | 2-account |   |   |
| S70310172 | C-1046255 | 2026-09-14 07:15:00 | mobile | organic | N | 2-account |   |   |
| S70310185 | C-1046260 | 2026-09-14 07:25:52 | desktop | direct | Y | 5-payment |   |   |
| S70310196 | C-1046265 | 2026-09-14 07:26:36 | mobile | shopping ads | N | 2-account |   |   |
| S70310210 | C-1046266 | 2026-09-14 07:30:54 | mobile | paid search | N | 2-account |   |   |
| S70310218 | C-1046271 | 2026-09-14 07:41:06 | mobile | shopping ads | N | 1-cart |   |   |
| S70310231 | C-1046277 | 2026-09-14 07:50:08 | desktop | organic | Y | 1-cart |   |   |
| S70310242 | C-1046284 | 2026-09-14 07:55:46 | desktop | direct | Y | 5-payment |   |   |
| S70310275 | C-1046291 | 2026-09-14 07:59:11 | desktop | email | N | 2-account |   |   |
| S70310276 | C-1046292 | 2026-09-14 08:07:09 | mobile | organic | Y | 1-cart |   |   |
| S70310255 | C-1046284 | 2026-09-14 08:07:27 | desktop | direct | Y | 1-cart |   |   |
| S70310302 | C-1046297 | 2026-09-14 08:07:43 | desktop | organic | Y | 3-address |   |   |
| S70310311 | C-1046302 | 2026-09-14 08:11:27 | desktop | direct | N | 1-cart |   |   |
| S70310313 | C-1046306 | 2026-09-14 08:14:15 | mobile | shopping ads | N | 7-confirmed |   | W504107 |
| S70310319 | C-1046314 | 2026-09-14 08:18:29 | desktop | shopping ads | Y | 7-confirmed |   | W504108 |
| S70310330 | C-1046322 | 2026-09-14 08:19:30 | mobile | direct | N | 1-cart |   |   |
| S70310335 | C-1046330 | 2026-09-14 08:19:33 | desktop | direct | Y | 3-address |   |   |
| S70310338 | C-1046335 | 2026-09-14 08:21:52 | mobile | direct | Y | 7-confirmed |   | W504109 |
| S70310345 | C-1046342 | 2026-09-14 08:23:20 | desktop | direct | N | 7-confirmed |   | W504111 |
| S70310357 | C-1046346 | 2026-09-14 08:24:26 | desktop | shopping ads | Y | 7-confirmed |   | W504112 |
| S70310366 | C-1046352 | 2026-09-14 08:25:00 | mobile | paid search | N | 5-payment |   |   |
| S70310371 | C-1046354 | 2026-09-14 08:30:33 | mobile | organic | Y | 1-cart |   |   |
| S70310389 | C-1046356 | 2026-09-14 08:32:11 | desktop | referral | N | 2-account |   |   |
| S70310391 | C-1046363 | 2026-09-14 08:36:22 | mobile | organic | Y | 7-confirmed |   | W504114 |
| S70310397 | C-1046366 | 2026-09-14 08:41:04 | mobile | email | N | 2-account |   |   |
| S70310261 | C-1046284 | 2026-09-14 08:42:20 | desktop | direct | Y | 5-payment |   |   |
| S70310405 | C-1046367 | 2026-09-14 08:52:28 | desktop | direct | Y | 4-shipping |   |   |
| S70310417 | C-1046368 | 2026-09-14 08:53:19 | desktop | shopping ads | N | 5-payment |   |   |
| S70310444 | C-1046376 | 2026-09-14 08:54:40 | mobile | paid search | Y | 4-shipping | FRT-CALL |   |
| S70310450 | C-1046382 | 2026-09-14 08:58:11 | desktop | direct | N | 1-cart |   |   |
| S70310457 | C-1046386 | 2026-09-14 09:01:41 | mobile | organic | N | 2-account |   |   |
| S70310472 | C-1046387 | 2026-09-14 09:01:42 | desktop | referral | N | 7-confirmed |   | W504119 |
| S70310482 | C-1046395 | 2026-09-14 09:10:40 | desktop | direct | Y | 5-payment |   |   |
| S70310492 | C-1046397 | 2026-09-14 09:11:14 | mobile | direct | N | 4-shipping | FRT-CALL |   |
| S70310500 | C-1046403 | 2026-09-14 09:12:04 | desktop | organic | Y | 5-payment | PAY-DEC |   |
| S70310504 | C-1046411 | 2026-09-14 09:12:10 | desktop | direct | Y | 5-payment |   |   |
| S70310514 | C-1046419 | 2026-09-14 09:12:40 | mobile | organic | Y | 1-cart |   |   |
| S70310530 | C-1046426 | 2026-09-14 09:14:56 | mobile | organic | N | 1-cart |   |   |
| S70310539 | C-1046427 | 2026-09-14 09:16:12 | mobile | organic | Y | 5-payment |   |   |
| S70310549 | C-1046430 | 2026-09-14 09:17:11 | mobile | shopping ads | N | 3-address |   |   |
| S70310553 | C-1046435 | 2026-09-14 09:20:55 | desktop | shopping ads | N | 1-cart |   |   |
| S70310573 | C-1046442 | 2026-09-14 09:22:11 | desktop | direct | Y | 5-payment |   |   |
| S70310585 | C-1046450 | 2026-09-14 09:22:34 | mobile | direct | Y | 7-confirmed |   | W504124 |
| S70310413 | C-1046367 | 2026-09-14 09:25:43 | desktop | direct | Y | 6-review |   |   |

… (18,719 more rows in the original file)

## carts.csv

[Open the file](inputs/carts.csv) · CSV table, 1.3 MB

| cart\_id | created\_at | cust\_group | terms\_acct | ship\_class | merch\_subtotal | parcel\_subtotal | ltl\_subtotal | product\_cost | fulfil | ship\_weight\_lb | ship\_state | addr\_line2 | ship\_charge | parcel\_freight\_cost | tax\_quoted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-1046201 | 2026-09-14 00:12:32 | GUEST | N | LTL | 1103.06 | 0.0 | 1103.06 | 823.0 | DROP | 208.0 | IA | Y | 0.0 | 0.0 |   |
| C-1046204 | 2026-09-14 00:45:50 | TRADE | Y | PARCEL | 67.06 | 67.06 | 0.0 | 44.92 | DROP | 1.0 | IL |   | 14.95 | 7.72 |   |
| C-1046207 | 2026-09-14 03:17:50 | GUEST | N | PARCEL | 43.64 | 43.64 | 0.0 | 22.58 | MIX | 2.5 | IL |   | 9.95 | 8.65 |   |
| C-1046215 | 2026-09-14 03:52:54 | TRADE | Y | PARCEL | 196.68 | 196.68 | 0.0 | 151.52 | STL | 11.4 | OK | N | 14.95 | 17.0 |   |
| C-1046217 | 2026-09-14 04:00:22 | TRADE | Y | PARCEL | 112.75 | 112.75 | 0.0 | 91.66 | STL | 9.3 | IN | N | 14.95 | 15.44 |   |
| C-1046218 | 2026-09-14 04:07:05 | GUEST | N | LTL | 1537.22 | 0.0 | 1537.22 | 1167.82 | MIX | 258.0 | IN |   | 0.0 | 0.0 |   |
| C-1046222 | 2026-09-14 05:03:57 | TRADE | N | PARCEL | 249.13 | 249.13 | 0.0 | 166.26 | DROP | 14.9 | IL | N | 0.0 | 16.34 | 20.55 |
| C-1046229 | 2026-09-14 05:10:25 | GUEST | N | PARCEL | 30.84 | 30.84 | 0.0 | 16.16 | STL | 2.0 | IL | N | 9.95 | 8.34 |   |
| C-1046232 | 2026-09-14 06:04:40 | CARD\_ACCT | N | PARCEL | 126.95 | 126.95 | 0.0 | 79.97 | STL | 4.4 | MO |   | 14.95 | 9.83 |   |
| C-1046234 | 2026-09-14 06:15:22 | GUEST | N | PARCEL | 215.79 | 215.79 | 0.0 | 110.66 | STL | 8.6 | NY | Y | 0.0 | 18.03 | 15.11 |
| C-1046241 | 2026-09-14 06:32:07 | CARD\_ACCT | N | PARCEL | 142.23 | 142.23 | 0.0 | 95.12 | DROP | 4.3 | IL | N | 14.95 | 9.77 | 11.73 |
| C-1046247 | 2026-09-14 06:42:05 | INSTITUTION | N | PARCEL | 352.43 | 352.43 | 0.0 | 266.06 | DROP | 26.0 | NE | N | 0.0 | 27.86 |   |
| C-1046249 | 2026-09-14 07:05:53 | CARD\_ACCT | N | PARCEL | 102.71 | 102.71 | 0.0 | 63.89 | MIX | 3.9 | MO | Y | 14.95 | 9.52 |   |
| C-1046252 | 2026-09-14 07:08:03 | GUEST | N | PARCEL | 25.08 | 25.08 | 0.0 | 13.26 | STL | 0.4 | MO |   | 9.95 | 7.35 |   |
| C-1046255 | 2026-09-14 07:15:00 | GUEST | N | PARCEL | 308.06 | 308.06 | 0.0 | 201.43 | STL | 7.8 | IL |   | 0.0 | 11.94 |   |
| C-1046260 | 2026-09-14 07:25:52 | INSTITUTION | Y | PARCEL | 131.38 | 131.38 | 0.0 | 92.93 | STL | 4.0 | MO | N | 14.95 | 9.58 |   |
| C-1046265 | 2026-09-14 07:26:36 | GUEST | N | PARCEL | 26.62 | 26.62 | 0.0 | 13.07 | STL | 1.7 | AR |   | 9.95 | 9.78 |   |
| C-1046266 | 2026-09-14 07:30:54 | GUEST | N | PARCEL | 302.95 | 302.95 | 0.0 | 152.44 | STL | 11.0 | TN |   | 0.0 | 16.7 |   |
| C-1046271 | 2026-09-14 07:41:06 | GUEST | N | PARCEL | 77.86 | 77.86 | 0.0 | 42.85 | STL | 1.7 | MO |   | 14.95 | 8.15 |   |
| C-1046277 | 2026-09-14 07:50:08 | CARD\_ACCT | N | PARCEL | 28.56 | 28.56 | 0.0 | 20.73 | STL | 1.3 | IN |   | 9.95 | 9.49 |   |
| C-1046284 | 2026-09-14 07:55:46 | INSTITUTION | Y | PARCEL | 364.81 | 364.81 | 0.0 | 239.92 | STL | 17.1 | MO | N | 0.0 | 17.7 |   |
| C-1046291 | 2026-09-14 07:59:11 | GUEST | N | PARCEL | 99.01 | 99.01 | 0.0 | 56.39 | STL | 5.5 | MO |   | 14.95 | 10.51 |   |
| C-1046292 | 2026-09-14 08:07:09 | CARD\_ACCT | N | PARCEL | 178.09 | 178.09 | 0.0 | 96.09 | STL | 13.8 | IL |   | 14.95 | 15.66 |   |
| C-1046297 | 2026-09-14 08:07:43 | INSTITUTION | Y | PARCEL | 122.73 | 122.73 | 0.0 | 63.76 | STL | 3.2 | MO | N | 14.95 | 9.08 | 10.65 |
| C-1046302 | 2026-09-14 08:11:27 | GUEST | N | PARCEL | 75.16 | 75.16 | 0.0 | 48.91 | STL | 1.6 | MO |   | 14.95 | 8.09 |   |
| C-1046306 | 2026-09-14 08:14:15 | GUEST | N | PARCEL | 93.38 | 93.38 | 0.0 | 54.66 | DROP | 1.6 | IL | N | 14.95 | 8.09 | 7.7 |
| C-1046314 | 2026-09-14 08:18:29 | CARD\_ACCT | N | PARCEL | 120.85 | 120.85 | 0.0 | 76.75 | DROP | 2.4 | PA | N | 14.95 | 12.45 | 8.46 |
| C-1046322 | 2026-09-14 08:19:30 | GUEST | N | PARCEL | 53.02 | 53.02 | 0.0 | 29.01 | STL | 1.3 | MO |   | 14.95 | 7.91 |   |
| C-1046330 | 2026-09-14 08:19:33 | TRADE | Y | PARCEL | 68.38 | 68.38 | 0.0 | 48.94 | STL | 0.6 | MO | N | 14.95 | 7.47 |   |
| C-1046335 | 2026-09-14 08:21:52 | TRADE | Y | PARCEL | 21.96 | 21.96 | 0.0 | 13.19 | STL | 0.4 | MO | N | 9.95 | 7.35 | 1.91 |
| C-1046342 | 2026-09-14 08:23:20 | GUEST | N | PARCEL | 96.63 | 96.63 | 0.0 | 52.77 | STL | 2.5 | TN | N | 14.95 | 10.38 | 9.42 |
| C-1046346 | 2026-09-14 08:24:26 | TRADE | Y | PARCEL | 506.88 | 506.88 | 0.0 | 372.48 | STL | 13.8 | TN | Y | 0.0 | 18.79 | 49.42 |
| C-1046352 | 2026-09-14 08:25:00 | GUEST | N | PARCEL | 69.52 | 69.52 | 0.0 | 38.12 | STL | 2.1 | IN | N | 14.95 | 10.08 |   |
| C-1046354 | 2026-09-14 08:30:33 | INSTITUTION | N | PARCEL | 188.14 | 188.14 | 0.0 | 135.56 | MIX | 13.0 | IL |   | 14.95 | 15.16 |   |
| C-1046356 | 2026-09-14 08:32:11 | GUEST | N | PARCEL | 455.5 | 455.5 | 0.0 | 263.24 | STL | 22.2 | KY |   | 0.0 | 25.04 |   |
| C-1046363 | 2026-09-14 08:36:22 | CARD\_ACCT | N | PARCEL | 65.93 | 65.93 | 0.0 | 35.1 | STL | 1.3 | OH | N | 14.95 | 9.49 | 4.62 |
| C-1046366 | 2026-09-14 08:41:04 | GUEST | N | PARCEL | 237.54 | 237.54 | 0.0 | 122.91 | STL | 5.4 | KS |   | 0.0 | 12.54 |   |
| C-1046367 | 2026-09-14 08:52:28 | INSTITUTION | N | PARCEL | 228.52 | 228.52 | 0.0 | 130.73 | DROP | 7.1 | OH | N | 0.0 | 13.8 | 16.0 |
| C-1046368 | 2026-09-14 08:53:19 | GUEST | N | PARCEL | 55.85 | 55.85 | 0.0 | 28.88 | STL | 1.5 | IN | N | 14.95 | 9.64 | 3.91 |
| C-1046376 | 2026-09-14 08:54:40 | INSTITUTION | N | LTL | 935.86 | 0.0 | 935.86 | 733.23 | MIX | 206.0 | NE | N | 0.0 | 0.0 |   |
| C-1046382 | 2026-09-14 08:58:11 | GUEST | N | PARCEL | 37.81 | 37.81 | 0.0 | 19.43 | STL | 0.9 | CA |   | 9.95 | 11.1 |   |
| C-1046386 | 2026-09-14 09:01:41 | GUEST | N | PARCEL | 59.74 | 59.74 | 0.0 | 30.82 | STL | 1.7 | CO |   | 14.95 | 9.78 |   |
| C-1046387 | 2026-09-14 09:01:42 | GUEST | N | PARCEL | 63.47 | 63.47 | 0.0 | 30.34 | STL | 1.0 | IL | N | 14.95 | 7.72 | 5.24 |
| C-1046395 | 2026-09-14 09:10:40 | TRADE | Y | PARCEL | 200.72 | 200.72 | 0.0 | 123.69 | STL | 4.6 | KS | N | 0.0 | 11.94 |   |
| C-1046397 | 2026-09-14 09:11:14 | GUEST | N | MIXED | 1423.35 | 47.24 | 1376.11 | 1105.3 | MIX | 307.3 | TN | Y | 9.95 | 9.49 |   |
| C-1046403 | 2026-09-14 09:12:04 | CARD\_ACCT | N | PARCEL | 67.63 | 67.63 | 0.0 | 44.71 | STL | 2.9 | PA | N | 14.95 | 12.9 |   |
| C-1046411 | 2026-09-14 09:12:10 | TRADE | Y | PARCEL | 79.95 | 79.95 | 0.0 | 57.35 | STL | 1.4 | TX | N | 14.95 | 9.56 |   |
| C-1046419 | 2026-09-14 09:12:40 | CARD\_ACCT | N | PARCEL | 25.01 | 25.01 | 0.0 | 16.44 | STL | 0.3 | FL | Y | 9.95 | 10.56 |   |
| C-1046426 | 2026-09-14 09:14:56 | GUEST | N | PARCEL | 118.68 | 118.68 | 0.0 | 64.99 | STL | 4.9 | CA |   | 14.95 | 14.7 |   |
| C-1046427 | 2026-09-14 09:16:12 | TRADE | Y | PARCEL | 273.41 | 273.41 | 0.0 | 190.52 | STL | 12.0 | IL | N | 0.0 | 14.54 |   |
| C-1046430 | 2026-09-14 09:17:11 | GUEST | N | PARCEL | 329.48 | 329.48 | 0.0 | 191.12 | STL | 13.1 | MO | N | 0.0 | 15.22 |   |
| C-1046435 | 2026-09-14 09:20:55 | GUEST | N | PARCEL | 192.13 | 192.13 | 0.0 | 104.8 | STL | 7.9 | KS | N | 14.95 | 14.4 | 16.62 |
| C-1046442 | 2026-09-14 09:22:11 | TRADE | Y | PARCEL | 159.41 | 159.41 | 0.0 | 120.17 | DROP | 8.0 | PA | N | 14.95 | 17.49 |   |
| C-1046450 | 2026-09-14 09:22:34 | CARD\_ACCT | N | PARCEL | 154.7 | 154.7 | 0.0 | 90.1 | DROP | 5.5 | TX | N | 14.95 | 12.61 | 12.76 |
| C-1046454 | 2026-09-14 09:27:15 | GUEST | N | PARCEL | 83.64 | 83.64 | 0.0 | 45.82 | STL | 2.0 | NC |   | 14.95 | 10.01 |   |
| C-1046457 | 2026-09-14 09:27:45 | GUEST | N | PARCEL | 81.85 | 81.85 | 0.0 | 38.67 | STL | 2.9 | IA |   | 14.95 | 10.68 |   |
| C-1046459 | 2026-09-14 09:30:00 | GUEST | N | PARCEL | 288.73 | 288.73 | 0.0 | 166.31 | STL | 7.5 | GA |   | 0.0 | 14.1 |   |
| C-1046461 | 2026-09-14 09:31:15 | GUEST | N | PARCEL | 110.16 | 110.16 | 0.0 | 62.03 | MIX | 6.3 | KS | N | 14.95 | 13.21 | 9.53 |
| C-1046463 | 2026-09-14 09:35:59 | GUEST | N | PARCEL | 60.83 | 60.83 | 0.0 | 33.51 | STL | 1.7 | IN | N | 14.95 | 9.78 | 4.26 |

… (13,941 more rows and more columns in the original file)

## checkout\_fields\_as\_built.xlsx

[Open the file](inputs/checkout_fields_as_built.xlsx) · Excel workbook, 7 KB

**Sheet: Fields**

| Checkout fields as built, main site (R26.10) |   |   |   |   |
|---|---|---|---|---|
| Step | Label on page | Required | Control | Who uses it downstream |
| Account | Username | Y | text | Login only |
| Account | Password | Y | password | Login only |
| Account | Confirm password | Y | password | Nothing |
| Account | Security question | Y | select | Nothing since 2023 |
| Account | Security answer | Y | text | Nothing since 2023 |
| Account | Job title | Y | select | Marketing list, not used since 2024 |
| Account | How did you hear about us? | Y | select | Marketing list |
| Address | Email | Y | text | Order confirmation, shipping notice, account key |
| Address | Confirm email | Y | text | Nothing |
| Address | First name | Y | text | ERP ship-to name |
| Address | Last name | Y | text | ERP ship-to name |
| Address | Company | Y | text | ERP. If blank, the order loads as LAST, FIRST |
| Address | Phone | Y | text | Carrier contact on Next Day Air and freight. Parcel label prints it if present |
| Address | Fax | N | text | Nothing |
| Address | Address line 1 | Y | text | Ship-to |
| Address | Address line 2 (suite, unit, floor) | N | text | Ship-to. Sent to the address service in its own field |
| Address | City | Y | text | Ship-to; address service can fill it from ZIP |
| Address | State | Y | select | Ship-to and tax |
| Address | ZIP code | Y | text | Ship-to, tax and shipping charge |
| Address | County | Y | select | Nothing. Tax service works from the address |
| Address | Country | Y | select | Always US. We do not ship abroad |
| Address | Residential or commercial | Y | radio | Nothing. The carrier decides |
| Address | Delivery instructions | N | text | Prints on the label, 35 characters |
| Shipping | Method | Y | radio | Warehouse |
| Payment | Billing address (9 fields) | Y | text | Card check uses street number and ZIP. Starts empty, no copy from ship-to |
| Payment | Card type | Y | select | Nothing. Processor reads it from the number |
| Payment | Name on card | Y | hosted | Processor |
| Payment | Card number | Y | hosted | Processor. Frame rejects spaces (our setting) |
| Payment | Expiry month / expiry year | Y | hosted | Processor |
| Payment | Security code | Y | hosted | Processor |
| Payment | Your PO or job number | N | text | Reference only; prints on the invoice. Accounts look for it |
| Payment | Coupon code | N | text | About 3% of orders use one |
| Review | Email me offers | N | checkbox | Marketing list. Ticked when the page opens |
| Review | I agree to the terms of sale | Y | checkbox | Legal |
| Labels sit inside the boxes and disappear on typing. All controls are type="text" unless shown. No autocomplete values are set. Errors print in a list at the top of the page and the page reloads. |   |   |   |   |

## current\_checkout\_screens.pdf

[Open the file](inputs/current_checkout_screens.pdf) · PDF, 145 KB

```
--- page 1 of 8 ---
1. Cart
https://shop.carondeletkitchenparts.example/cart
CARONDELET Kitchen Parts
Parts   Equipment   Brands   Fit-finder   Help   Account   Cart (3)
Shopping Cart
Item
Stock no.
Price
Qty
Total
THERMOSTAT FRYER 200-400
In stock
CK-40871
$118.35
[-] 1 [+]  remove
$118.35
SWITCH HI LIMIT
In stock
CK-40902
$32.15
[-] 1 [+]  remove
$32.15
CLIP BULB TSTAT
In stock
CK-11530
$6.60
[-] 2 [+]  remove
$13.20
Coupon code
Apply
Free ground shipping on orders over $199
Subtotal $163.70
Shipping and tax shown in checkout
Continue
Customers also bought
Fryer brush set
$21.40
Boil-out cleaner, 4 pk
$38.95
Filter paper, 100 ct
$44.10
Carondelet Kitchen Parts & Equipment Co. Main site, captured 9 Nov 2026, build R26.10
Page 1 of 8

--- page 2 of 8 ---
2. Account step, not signed in
https://shop.carondeletkitchenparts.example/checkout/account
CARONDELET Kitchen Parts
Parts   Equipment   Brands   Fit-finder   Help   Account   Cart (3)
1. Account
2. Address
3. Shipping
4. Payment
5. Review
Sign in
Username
Password
Continue
Forgot username? Forgot password?
Create an account to check out
Username *
Password * (8 to 12 characters, one symbol)
Confirm password *
Security question *
Security answer *
Job title *
How did you hear about us? *
Create account
Carondelet Kitchen Parts & Equipment Co. Main site, captured 9 Nov 2026, build R26.10
Page 2 of 8

--- page 3 of 8 ---
3. Address step, with the address error
https://shop.carondeletkitchenparts.example/checkout/address
CARONDELET Kitchen Parts
Parts   Equipment   Brands   Fit-finder   Help   Account   Cart (3)
1. Account
2. Address
3. Shipping
4. Payment
5. Review
Please correct the following: We could not verify this address. (ADR-422)
Ship to
ap@eastsidesubs.example
ap@eastsidesubs.example
Tran
Nguyen
Eastside Subs
314-555-0136
Fax
St. Louis County
11420 Olive Blvd
Suite 6
Creve Coeur
Missouri
63141
United States
( ) Residential   (x) Commercial
Delivery instructions
Continue
Carondelet Kitchen Parts & Equipment Co. Main site, captured 9 Nov 2026, build R26.10
Page 3 of 8

--- page 4 of 8 ---
4. Shipping step: parcel cart, and the freight page
https://shop.carondeletkitchenparts.example/checkout/shipping
CARONDELET
Kitchen Parts
Parts   Equipment   Brands   Fit-finder   Help  
Account   Cart (3)
1. Account
2. Address
3. Shipping
4. Payment
5. Review
Shipping method
(x) Ground, 1 to 5 business days $14.95
( ) Next Day Air $44.95
Order by 3:00 pm Central
Continue
Order total so far $178.65
https://shop.carondeletkitchenparts.example/checkout/shipping
CARONDELET
Kitchen Parts
Parts   Equipment   Brands   Fit-finder   Help  
Account   Cart (3)
1. Account
2. Address
3. Shipping
4. Payment
5. Review
Your cart contains an item that requires freight. (FRT-CALL)
Call for a freight quote
One or more items in your cart cannot be ordered online. Please call
inside sales at (314) 555-0142, Monday to Friday, 7:00 am to 5:00 pm
Central, and have your cart number ready.
Cart number: C-1103862
Back to cart
Carondelet Kitchen Parts & Equipment Co. Main site, captured 9 Nov 2026, build R26.10
Page 4 of 8

--- page 5 of 8 ---
5. Payment step
https://shop.carondeletkitchenparts.example/checkout/payment
CARONDELET Kitchen Parts
Parts   Equipment   Brands   Fit-finder   Help   Account   Cart (3)
1. Account
2. Address
3. Shipping
4. Payment
5. Review
Please correct the following: Card number invalid. Please re-enter payment details. (PAY-FMT)
Card
Processor frame
Card type *
Name on card *
Card number *
Month *
Year *
CVV *
Your PO or job number
Coupon code
Billing address
First name *
Last name *
Company *
Address line 1 *
Address line 2
City *
State *
ZIP *
Phone *
Continue
Carondelet Kitchen Parts & Equipment Co. Main site, captured 9 Nov 2026, build R26.10
Page 5 of 8

--- page 6 of 8 ---
6. Review step, tax exempt buyer
https://shop.carondeletkitchenparts.example/checkout/review
CARONDELET Kitchen Parts
Parts   Equipment   Brands   Fit-finder   Help   Account   Cart (3)
1. Account
2. Address
3. Shipping
4. Payment
5. Review
Review
3 x FILTER WATER ICE MACH
$260.85
Ground
$0.00
Sales tax (8.680%)
$22.64
Total
$283.49
Tax exempt? Email your certificate to tax@carondeletkitchenparts.example and we will credit the tax after your order ships.
[x] Email me offers
[ ] I agree to the terms of sale *
Continue
Visa   Mastercard   American Express   Discover
Carondelet Kitchen Parts & Equipment Co. Main site, captured 9 Nov 2026, build R26.10
Page 6 of 8

--- page 7 of 8 ---
7. On a phone: cart, address, payment
CARONDELET
Menu
Shopping Cart
THERMOSTAT FRYER 200-400
CK-40871
[-][1][+] $118.35
SWITCH HI LIMIT
CK-40902
[-][1][+] $32.15
CLIP BULB TSTAT
CK-11530
[-][2][+] $13.20
Coupon code
Subtotal $163.70
Shipping and tax shown in checkout
Customers also bought
Fryer brush set
Boil-out cleaner
Filter paper
Continue
CARONDELET
Menu
Ship to
Email *
Confirm email *
First name *
Last name *
Company *
Phone *
Fax
County *
Address line 1 *
Address line 2
City *
State *
ZIP *
Country *
Delivery instructions
Continue
CARONDELET
Menu
Payment
Please correct the following: Card number
invalid. Please re-enter payment details.
(PAY-FMT)
Card type *
Name on card *
Card number *
Month *
Year *
CVV *
Your PO or job number
Coupon code
Billing first name *
Billing last name *
Billing company *
Billing address line 1 *
Carondelet Kitchen Parts & Equipment Co. Main site, captured 9 Nov 2026, build R26.10
Page 7 of 8

--- page 8 of 8 ---
8. Web style sheet, v4 (marketing, March 2024)
Colors
Navy
#1F2F46
Header, headings
Orange
#F07D1A
Primary buttons, current
step
Text
#333333
Body text
Grey
#9B9B9B
Hints, secondary text
Error
#E2574C
Error text and borders
Line
#CCCCCC
Box borders
Type
Page heading, Open Sans Bold 24
Body text, Open Sans Regular 14. If Open Sans will not load: Arial.
Hints, Open Sans Regular 11, grey
Buttons
Primary button
   White text on orange, 3 px corners. One primary button on a page.
Wordmark
CARONDELET in Open Sans ExtraBold, "Kitchen Parts" in Regular, on navy. No image file is needed.
Voice
Plain and short. We talk to people with a broken fryer and a lunch rush coming. No exclamation marks. Say what happens next.
Carondelet Kitchen Parts & Equipment Co. Style sheet v4
Page 8 of 8
```

## export\_notes.txt

[Open the file](inputs/export_notes.txt) · text, 3 KB

```
EXPORT NOTES: CARTS, SESSIONS, PHONE ORDERS
Ravi Sanders, analytics. Pulled Fri 13 Nov 2026, 07:40.
Window: carts created 14 Sep 2026 00:00 to 8 Nov 2026 23:59, Central time.
Visits and phone orders on those carts are followed through 12 Nov.

FILES
carts.csv           one row per cart
cart_sessions.csv   one row per visit in which the cart was opened
phone_orders.csv    every order booked by inside sales in the window

carts.csv
  cart_id             cart number. Follows a signed-in customer across devices.
  created_at          first item added
  cust_group          GUEST       not signed in when the cart was made
                      CARD_ACCT   signed in, pays by card
                      TRADE       signed in, service company or dealer
                      INSTITUTION signed in, school, hospital, church,
                                  government. All are tax exempt somewhere.
  terms_acct          Y = Net 30 approved by Credit
  ship_class          PARCEL / LTL / MIXED (has both)
  merch_subtotal      parcel_subtotal + ltl_subtotal
  product_cost        our cost for everything in the cart
  fulfil              STL = all from the DC, DROP = all drop-ship, MIX
  ship_state          ship-to, or best guess from the visitor's location
  addr_line2          Y / N once an address was typed, blank if it never was
  ship_charge         ground charge at today's table (parcel goods)
  parcel_freight_cost what the carrier charges us (28 Dec 2026 rates)
  tax_quoted          tax shown at review, blank if review was not reached
  web_order_no        blank = no web order

cart_sessions.csv
  furthest_step       1-cart, 2-account, 3-address, 4-shipping, 5-payment,
                      6-review, 7-confirmed. Last page reached in that visit.
                      Signed-in customers pass 2-account automatically.
  error_code          last error on that page, if any
                        ADR-422   address service refused the address
                        FRT-CALL  freight item, "call for a quote" page
                        PAY-FMT   card box refused what was typed
                        PAY-DEC   card declined
  web_order_no        on the visit that placed the order

phone_orders.csv
  cart_ref            the reps ask every caller for a cart number. Blank means
                      the caller had no cart. They type it however they like.
  reason              rep's pick from a list. Take it as a rough guide.

WHAT I SEE IN THE DASHBOARD (by session)
  18,778 cart sessions, 4,031 web orders, 21.5% conversion
  Phone 17.4%, desktop 24.4%
  Sessions by last step: cart 29%, account 16%, address 10%, shipping 10%,
  payment 10%, review 3%, confirmed 21%
  Payment looks like the one to go after. People who got that far meant to buy.

SITE RELEASES IN THE WINDOW
  R26.8   15 Sep   search synonyms, footer links
  R26.9    5 Oct   06:00. New category photos. Address service moved from
                   "suggest" to "strict" (WEB-2291, asked for by the warehouse
                   after a run of bad labels in August: 11 of 1,900 parcels).
                   Cart page copy.
  R26.10  26 Oct   Fit-finder on fryer pages
No sales, site outages or price changes in the window.
```

## phone\_orders.csv

[Open the file](inputs/phone_orders.csv) · CSV table, 213 KB

| phone\_order\_no | booked\_at | rep | cart\_ref | cust\_group | merch\_subtotal | product\_cost | payment | reason |
|---|---|---|---|---|---|---|---|---|
| T88212 | 2026-09-14 07:10 | D. Reyes |   | TRADE | 132.11 | 97.95 | TERMS | PARTS ID |
| T88213 | 2026-09-14 07:20 | K. Lindqvist |   | TRADE | 185.98 | 117.79 | TERMS | PARTS ID |
| T88214 | 2026-09-14 08:07 | J. Pruitt |   | INSTITUTION | 133.12 | 95.68 | TERMS | REORDER |
| T88216 | 2026-09-14 08:29 | S. Haddad |   | GUEST | 145.95 | 104.87 | CARD | REORDER |
| T88217 | 2026-09-14 09:22 | S. Haddad |   | TRADE | 329.21 | 233.74 | TERMS | REORDER |
| T88218 | 2026-09-14 09:37 | D. Reyes |   | CARD\_ACCT | 119.99 | 74.21 | CARD | PARTS ID |
| T88219 | 2026-09-14 09:57 | M. Okafor | C-1046411 | TRADE | 79.95 | 57.35 | TERMS | PO |
| T88220 | 2026-09-14 10:28 | J. Pruitt |   | TRADE | 75.13 | 50.76 | TERMS | REORDER |
| T88222 | 2026-09-14 10:31 | T. Albers |   | TRADE | 60.16 | 39.46 | TERMS | QUESTION |
| T88224 | 2026-09-14 10:37 | K. Lindqvist |   | INSTITUTION | 470.79 | 316.81 | TERMS | PARTS ID |
| T88226 | 2026-09-14 10:52 | D. Reyes |   | INSTITUTION | 225.84 | 174.89 | TERMS | REORDER |
| T88228 | 2026-09-14 10:53 | K. Lindqvist | c 1046367 | INSTITUTION | 228.52 | 130.73 | CARD | TAX |
| T88230 | 2026-09-14 10:57 | M. Okafor | 1046217 | TRADE | 112.75 | 91.66 | TERMS | PO |
| T88232 | 2026-09-14 11:23 | S. Haddad | 1046563 | INSTITUTION | 916.0 | 695.64 | TERMS | FREIGHT |
| T88234 | 2026-09-14 11:26 | M. Okafor |   | CARD\_ACCT | 89.73 | 60.61 | CARD | QUESTION |
| T88236 | 2026-09-14 11:33 | T. Albers |   | CARD\_ACCT | 405.3 | 298.81 | CARD | REORDER |
| T88237 | 2026-09-14 11:52 | M. Okafor |   | INSTITUTION | 342.08 | 229.26 | TERMS | PARTS ID |
| T88238 | 2026-09-14 12:13 | J. Pruitt |   | INSTITUTION | 73.12 | 55.5 | TERMS | OTHER |
| T88240 | 2026-09-14 12:29 | T. Albers | C-1046284 | INSTITUTION | 364.81 | 239.92 | TERMS | OTHER |
| T88241 | 2026-09-14 12:34 | T. Albers |   | TRADE | 103.29 | 70.24 | TERMS | REORDER |
| T88243 | 2026-09-14 12:52 | D. Reyes |   | TRADE | 152.77 | 110.61 | TERMS | PARTS ID |
| T88244 | 2026-09-14 13:32 | T. Albers | 1046766 | INSTITUTION | 67.29 | 40.61 | TERMS | QUESTION |
| T88245 | 2026-09-14 13:47 | S. Haddad | c 1046386 | GUEST | 59.74 | 30.82 | CARD | SITE |
| T88246 | 2026-09-14 14:29 | K. Lindqvist | C-1046215 | TRADE | 196.68 | 151.52 | TERMS | PO |
| T88248 | 2026-09-14 14:30 | D. Reyes |   | TRADE | 365.06 | 232.13 | CARD | PARTS ID |
| T88250 | 2026-09-14 14:32 | S. Haddad | C-1046442 | TRADE | 159.41 | 120.17 | TERMS | PO |
| T88251 | 2026-09-14 14:56 | T. Albers |   | TRADE | 280.52 | 194.72 | CARD | OTHER |
| T88253 | 2026-09-14 14:58 | J. Pruitt | c 1046204 | TRADE | 67.06 | 44.92 | TERMS | QUESTION |
| T88255 | 2026-09-14 15:09 | D. Reyes |   | INSTITUTION | 163.81 | 111.91 | TERMS | REORDER |
| T88256 | 2026-09-14 15:22 | S. Haddad | C-1046997 | TRADE | 96.52 | 68.57 | TERMS | PO |
| T88258 | 2026-09-14 15:28 | D. Reyes |   | TRADE | 185.28 | 142.11 | TERMS | PARTS ID |
| T88259 | 2026-09-14 15:46 | S. Haddad |   | TRADE | 67.61 | 51.96 | TERMS | REORDER |
| T88260 | 2026-09-14 16:01 | T. Albers |   | INSTITUTION | 562.88 | 404.19 | TERMS | OTHER |
| T88261 | 2026-09-14 16:30 | M. Okafor | C-1046658 | INSTITUTION | 419.11 | 320.48 | TERMS | PO |
| T88263 | 2026-09-14 16:42 | K. Lindqvist |   | TRADE | 282.3 | 218.57 | TERMS | PARTS ID |
| T88264 | 2026-09-14 16:44 | J. Pruitt | C-1047169 | TRADE | 630.47 | 478.35 | TERMS | PO |
| T88265 | 2026-09-14 16:46 | J. Pruitt |   | TRADE | 189.39 | 123.01 | CARD | PARTS ID |
| T88267 | 2026-09-14 16:46 | D. Reyes |   | TRADE | 147.02 | 87.69 | TERMS | REORDER |
| T88269 | 2026-09-14 17:37 | S. Haddad | C-1046478 | CARD\_ACCT | 160.25 | 106.21 | CARD | SITE |
| T88271 | 2026-09-15 07:13 | M. Okafor | 1046619 | TRADE | 261.87 | 170.29 | TERMS | PO |
| T88273 | 2026-09-15 07:46 | T. Albers | C-1046828 | INSTITUTION | 395.44 | 231.26 | TERMS | OTHER |
| T88274 | 2026-09-15 07:55 | K. Lindqvist |   | TRADE | 157.13 | 98.95 | CARD | OTHER |
| T88275 | 2026-09-15 08:11 | M. Okafor |   | CARD\_ACCT | 314.57 | 213.34 | CARD | PARTS ID |
| T88277 | 2026-09-15 08:13 | J. Pruitt | C-1047146 | INSTITUTION | 379.44 | 256.93 | TERMS | PO |
| T88278 | 2026-09-15 08:42 | S. Haddad | C-1047376 | TRADE | 127.79 | 91.03 | TERMS | QUESTION |
| T88280 | 2026-09-15 09:02 | S. Haddad |   | INSTITUTION | 87.4 | 56.11 | TERMS | REORDER |
| T88281 | 2026-09-15 09:04 | M. Okafor | C-1046427 | TRADE | 273.41 | 190.52 | TERMS | OTHER |
| T88282 | 2026-09-15 09:10 | D. Reyes |   | CARD\_ACCT | 403.46 | 242.93 | CARD | REORDER |
| T88284 | 2026-09-15 09:13 | D. Reyes |   | INSTITUTION | 382.79 | 263.3 | TERMS | REORDER |
| T88285 | 2026-09-15 09:37 | J. Pruitt | C-1046787 | TRADE | 52.07 | 38.95 | TERMS | PO |
| T88287 | 2026-09-15 09:46 | D. Reyes | C-1046602 | TRADE | 2330.8 | 1899.42 | TERMS | FREIGHT |
| T88288 | 2026-09-15 10:02 | M. Okafor |   | CARD\_ACCT | 207.18 | 145.47 | CARD | REORDER |
| T88289 | 2026-09-15 10:03 | K. Lindqvist |   | INSTITUTION | 207.42 | 138.48 | TERMS | REORDER |
| T88291 | 2026-09-15 10:06 | D. Reyes |   | TRADE | 632.43 | 486.38 | CARD | REORDER |
| T88292 | 2026-09-15 11:00 | K. Lindqvist | C-1046965 | INSTITUTION | 193.38 | 114.67 | TERMS | PO |
| T88294 | 2026-09-15 11:01 | S. Haddad |   | TRADE | 324.76 | 224.92 | TERMS | REORDER |
| T88295 | 2026-09-15 11:32 | T. Albers |   | INSTITUTION | 111.08 | 70.52 | CARD | REORDER |
| T88296 | 2026-09-15 11:43 | D. Reyes |   | TRADE | 295.66 | 196.28 | CARD | QUESTION |
| T88298 | 2026-09-15 11:49 | M. Okafor | C-1047219 | GUEST | 121.75 | 70.65 | CARD | SITE |

… (2,923 more rows in the original file)

## release\_backlog\_R27-1.xlsx

[Open the file](inputs/release_backlog_R27-1.xlsx) · Excel workbook, 9 KB

**Sheet: Backlog**

| Cart and checkout backlog, January release candidates (rev. 16 Nov 2026) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ID | Item | What it is | Sponsor | FE days | BE days | QA days | Dependencies / cost | Sponsor's case |
| B-01 | Guest checkout | Remove the account wall. Email only to start; offer the account after the order is placed. Includes re-laying the address and payment forms, so field changes ride with this item. | Ravi Sanders | 8 | 5 | 3 |   | Lets 8 in 10 through the wall instead of 6 in 10. About 5,500 guests hit it in the eight-week export. |
| B-02 | Net 30 / purchase order at payment | Terms accounts pick "Charge my Net 30 account", enter a PO number, credit limit checked live. | Otis Montgomery | 5 | 12 | 3 | Shares 3 BE days of ERP customer sync (WEB-2230) with B-03. If both go, count them once. | 979 terms carts died at payment in eight weeks, average \$222. That is \$1.41M a year in sales we are turning away. |
| B-03 | Tax exemption at checkout | Signed-in account attaches or picks a certificate at review; tax comes off; order sits on tax hold until Credit clears it. | Agnieszka Martin | 4 | 5 | 2 | See B-02. | My team re-keys these all day. No dollar figure. |
| B-04 | Live freight rates | LTL carrier API in cart and shipping step. Class, NMFC and cube needed on about 2,300 SKUs. | Frances Dunn | 4 | 11 | 3 | Replaces B-05. | Every freight cart could finish online. |
| B-05 | Freight handoff | Parcel items check out now. Freight items go to a quote request form; the cart number goes with it and inside sales closes it by phone. | Frances Dunn | 3 | 3 | 1.5 | Replaced by B-04. | Stops the dead end. Orders are still booked by phone. |
| B-06 | Apple Pay and Google Pay | Express buttons in cart and at payment through our processor. | Samir Baker | 4 | 3 | 2 | Needs B-01: a wallet order arrives with no account. | Processor's deck: shoppers who pay with a wallet convert at 2.3x the site average. |
| B-07 | Arrival date by item | "Arrives Tue 2 Feb" on each line for goods in the St. Louis DC. | Betty Walsh | 4 | 6 | 2 | Only DC stock. Drop-ship lines cannot be dated. | Five of eight people in my October sessions asked when it would come. |
| B-08 | Phone checkout redesign | New phone layout for cart and all checkout steps, separate template. | Ravi Sanders | 10 | 1 | 4 |   | Phone sessions convert at 17.4% against 24.4% on desktop. Closing the gap is about 3,600 orders a year. |
| B-09 | Free ground shipping at \$49 | Change the threshold from \$199. | Otis Montgomery | 0.5 | 0 | 0.5 | Shipping table setting. Any other figure is the same work. | Won the spring test: most orders and most sales of the four arms. Our two nearest competitors are at \$49 and \$75. |
| B-10 | One-page checkout | Cartwell OnePage. Their form replaces ours, card number included, and posts to our server. | Cartwell (vendor) | 14 | 8 | 5 | Replaces B-01 and B-06 forms. \$1,900 a month. | Average client sees 12% more orders (case studies, 2025). |
| B-11 | Exit offer | 10% code when the pointer leaves the page. Vendor tag loads on every page including payment. | Ravi Sanders | 1 | 0 | 0.5 | \$240 a month. | Orders up 3.6% when we ran it in February. |
| B-12 | Card surcharge | Add 3% at review to every order paid by card, all states. | Hector Guerrero | 1 | 0 | 0.5 | Processor setting plus a line on the review page. | About \$131,000 a year on \$4.38M of web card sales. |
| B-13 | Package protection | \$4.95 line, already ticked in the cart. Shopper can untick it. | James Gonzalez | 1 | 0 | 0.5 | Underwriter keeps \$0.90. | At 80% leaving it on, about \$85,000 a year. |

**Sheet: Capacity**

| R27.1 capacity. Code freeze Fri 15 Jan 2027, live Tue 26 Jan 2027 |   |   |   |   |
|---|---|---|---|---|
| Line | Detail | FE days | BE days | QA days |
| Team days, 30 Nov to 15 Jan | After holidays and leave | 24 | 20 | 11 |
| WEB-2302 carrier rate tables | Must be live before the 28 Dec rate change. Committed. | 0 | -4 | -0.5 |
| Support rota | Bug duty, one front-end developer in rotation | -2.5 | 0 | -0.5 |
| Left for R27.1 |   | 21.5 | 16 | 10 |
| Notes (S. Baker, 16 Nov) |   |   |   |   |
| 1. Estimates already carry 15% contingency. I will not take a plan that is over in any one column. FE and BE people do not swap. |   |   |   |   |
| 2. Anything that is only a setting in the address, tax or shipping services costs 0.5 FE and 0.5 QA, no BE. It still has to be on the release list. |   |   |   |   |
| 3. Card entry is our processor's hosted frame on /checkout/payment. We file PCI SAQ A every March. |   |   |   |   |
| 4. B-06 wallets run inside the same processor contract. No new agreement needed. |   |   |   |   |
| 5. Next release after this is R27.2, live 20 Apr 2027. Roughly the same capacity. |   |   |   |   |

## test\_and\_pilot\_log\_2026.xlsx

[Open the file](inputs/test_and_pilot_log_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Log**

| Checkout test and pilot log, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ref | What was tried | Where and when | How | Without | With | Other readings | Entered by |
| T-23 | Exit offer, 10% code | Main site, 2 to 22 Feb | Random split by visitor | 3,020 carts, 878 web orders | 3,055 carts, 920 web orders | Code used on 231 of the 920 orders, average discount \$17.10. Average contribution before discount \$47 an order in both groups. | R. Sanders |
| T-24 | Guest checkout | Outlet store, 1 Jun to 12 Jul. Same checkout code as main site. | Random split by visitor | 2,140 guests reached the account step; 1,318 went past it; 760 placed an order | 2,215 guests reached the account step; 1,869 went past it; 928 placed an order | 41% of guest buyers opened an account afterwards. | R. Sanders |
| T-25 | Net 30 / PO at payment | 62 trade accounts, trial form keyed by hand by Credit. Before: 4 May to 14 Jun. After: 15 Jun to 26 Jul. | Same accounts, before and after | 412 carts reached payment; 177 went on; 171 placed web orders. Phone orders with a cart reference from the same carts: 203 | 438 carts reached payment; 350 went on; 339 placed web orders. Phone orders with a cart reference from the same carts: 75 | Accounts liked it. Otis wants the other 900. | O. Montgomery |
| T-26 | Certificates loaded ahead of time | 45 schools and hospitals, inside sales loaded the certificates by hand. Before: 1 May to 30 Jun. After: 1 Jul to 31 Aug. | Same accounts, before and after. Other institutions did not move (54% and 55%). | 118 carts reached review; 64 placed an order | 131 carts reached review; 118 placed an order |   | A. Martin |
| T-27 | Freight quote request form | Main site, 3 to 30 Aug, on and off by day | Alternate days | 214 freight carts reached shipping; 92 became an order, all by phone | 221 freight carts reached shipping; 120 became an order, all by phone | Median quote back in 1 h 50 min. | F. Dunn |
| T-28 | Live freight rates | Outlet store, 3 to 30 Aug, 140 classed SKUs | Carrier sandbox, off / on by day | Use the T-27 off days | 188 freight carts reached shipping; 107 became an order, 78 of them online | Eleven rates were wrong by more than \$60. | F. Dunn |
| T-29 | Apple Pay and Google Pay | Outlet store, guest checkout on, 14 Sep to 25 Oct | Random split by visitor | Phone: 1,204 reached payment, 951 went on. Desktop: 1,063 reached, 948 went on | Phone: 1,187 reached payment, 1,003 went on. Desktop: 1,091 reached, 974 went on | Review step the same in both groups. | S. Baker |
| T-30 | Arrival date by item | Main site, 400 DC-stocked SKUs, 6 Jul to 9 Aug | Random split by visitor | 1,512 carts reached shipping, 1,278 went on | 1,498 carts reached shipping, 1,303 went on |   | B. Walsh |

**Sheet: T-22 threshold**

| T-22 Free ground shipping threshold, main site, 2 Mar to 12 Apr 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Arm | Parcel carts | Web orders | Merchandise sales \$ | Product margin \$ | Shipping collected \$ | Parcel freight paid \$ (restated at 28 Dec 2026 rates) | Std dev of contribution per cart \$ |
| \$199 (current) | 5140 | 1516 | 277400 | 100420 | 14250 | 21980 | 34.1 |
| \$149 | 5118 | 1561 | 286900 | 104900 | 12330 | 22630 | 33.8 |
| \$99 | 5163 | 1626 | 283600 | 101810 | 7960 | 23410 | 31.9 |
| \$49 | 5109 | 1717 | 287900 | 102200 | 2390 | 24540 | 30.6 |
| Random split by visitor. Parcel carts only. Phone orders were level across the arms, so they are left out. |   |   |   |   |   |   |   |
| Lower arms brought more small orders. Share of orders under \$60: 14%, 14%, 19%, 27%. |   |   |   |   |   |   |   |

## usability\_notes\_oct2026.docx

[Open the file](inputs/usability_notes_oct2026.docx) · Word document, 38 KB

**Checkout sessions, October 2026: notes**

Betty Walsh, customer research. Eight people, one hour each, 13 to 22 October 2026, on the live site with real shopping tasks. Five on their own phones, three on desktop. All had bought kitchen parts somewhere in the last year.

| **No.** | **Who**                                  | **Device** | **Finished?**       | **Minutes in checkout** |
|---------|------------------------------------------|------------|---------------------|-------------------------|
| 1       | Owner, 40-seat diner, first visit        | Phone      | Yes, after help     | 11:20                   |
| 2       | Kitchen manager, brewpub                 | Phone      | No                  | 7:45                    |
| 3       | Owner, sandwich shop in a strip mall     | Phone      | No                  | 9:10                    |
| 4       | Cafe owner, has bought from us once      | Phone      | Yes, third card try | 12:05                   |
| 5       | Service tech, refrigeration firm, Net 30 | Phone      | No, phoned it in    | 4:30                    |
| 6       | Caterer                                  | Desktop    | Yes                 | 13:40                   |
| 7       | Buyer, parish school office              | Desktop    | No                  | 8:15                    |
| 8       | Facilities lead, nursing home            | Desktop    | No, phoned it in    | 6:20                    |

**What happened**

1\. Opened a second tab to check that the thermostat was the right one. The cart shows our stock number and a short name, not the maker's part number. "If I order the wrong one I lose another day of fryer." Asked what the phone number was for and typed a false one.

2\. Stopped at the account page. "I need a gasket, not a relationship." ZIP and card boxes brought up the letter keyboard.

3\. Typed the shop address with "Suite 6" in the second line. The page came back with "We could not verify this address" at the top, off the screen. Tried "Ste 6" and "#6". "It's painted on my door." Left.

4\. Typed the card number with spaces, as it is on the card. Rejected. The page reloaded and emptied every card box. Did it twice more. Tapped the minus button when reaching for plus; the two are about 20 pixels wide and touch each other.

5\. Got to payment, looked for a place to put a PO number, found the job reference box, was not sure it meant the same thing. "I'll just call Kris." Took two minutes on the phone.

6\. Saw the coupon box and went to search for a code. Was away six minutes, came back without one and asked if she was overpaying. At the last page the button said "Continue". She pressed it without knowing it placed the order.

7\. Sailed through until the review page showed sales tax. "We don't pay this. I can't submit it." The page says to email a certificate to tax@. Gave up.

8\. Had gloves, a fryer basket and a prep table in the cart. The table needs freight. The site would not let her buy the basket and gloves without it.

**What people said they wanted**

At the end I asked each person for the one thing they would change. Arrival date (5 of 8), shorter checkout (4), free shipping (3), pay by PO (1), phone app (1). Some named two.

**My recommendations**

Put arrival dates on every line and move to a single page. Those came up most. I would also fix the small things above whenever the forms are opened. People forgave a plain page. They did not forgive typing things twice.

## walkthrough\_carts.json

[Open the file](inputs/walkthrough_carts.json) · JSON data, 5 KB

```
{
  "note": "Three real-life carts for the January walkthrough. Prices are January list. Tax rates are what the tax service returns for the ship-to.",
  "prepared_by": "Samir Baker",
  "carts": [
    {
      "cart_id": "C-1190417",
      "clock": "2027-01-22T14:20:00-06:00",
      "device": "phone",
      "customer": {
        "signed_in": false,
        "group": "GUEST",
        "name": "Dana Whitlock",
        "company": "Whitlock's Fish & Chicken",
        "email": "dana@whitlocksfish.example",
        "phone": "314-555-0187"
      },
      "ship_to": {
        "line1": "4218 Osceola Ave",
        "line2": "Suite 2B",
        "city": "St. Louis",
        "state": "MO",
        "zip": "63116"
      },
      "tax_rate": 0.09679,
      "wants": "Fryer is down. Needs the parts as soon as they can be had.",
      "lines": [
        {
          "sku": "CK-40871",
          "oem_part": "NF-8060114",
          "name": "Fryer thermostat, 200 to 400 F",
          "fits": "Norcrest FX-35, FX-40",
          "qty": 1,
          "price": 118.35,
          "weight_lb": 1.1,
          "class": "PARCEL",
          "source": "STL"
        },
        {
          "sku": "CK-40902",
          "oem_part": "NF-8060231",
          "name": "High-limit switch",
          "fits": "Norcrest FX-35, FX-40",
          "qty": 1,
          "price": 32.15,
          "weight_lb": 0.4,
          "class": "PARCEL",
          "source": "STL"
        },
        {
          "sku": "CK-11530",
          "oem_part": "NF-2100087",
          "name": "Thermostat bulb clip",
          "fits": "Norcrest FX series",
          "qty": 2,
          "price": 6.6,
          "weight_lb": 0.1,
          "class": "PARCEL",
          "source": "STL"
        }
      ]
    },
    {
      "cart_id": "C-1190533",
      "clock": "2027-01-26T10:05:00-06:00",
      "device": "desktop",
      "customer": {
        "signed_in": true,
        "group": "INSTITUTION",
        "name": "Marlene Voss",
        "company": "Bi-State Community Clinics",
        "email": "mvoss@bistateclinics.example",
        "phone": "314-555-0119",
        "terms": false,
        "pays_with": "purchasing card",
        "certificates_on_file": [
          {
            "state": "MO",
            "number": "on file",
            "expires": null
          }
        ]
      },
      "ship_to": {
        "line1": "1907 W Main St",
        "line2": "Floor 1, Kitchen",
        "city": "Belleville",
        "state": "IL",
        "zip": "62226"
      },
      "tax_rate": 0.0835,
      "wants": "To order without paying sales tax. The clinics are exempt in both states.",
      "lines": [
        {
          "sku": "CK-22016",
          "oem_part": "BW-9320-51",
          "name": "Water filter cartridge, ice machine",
          "fits": "Brightwater IM-300 to IM-700",
          "qty": 3,
          "price": 86.95,
          "weight_lb": 2.6,
          "class": "PARCEL",
          "source": "STL"
        },
        {
          "sku": "CK-31877",
          "oem_part": "HT-00-915",
          "name": "Door gasket, reach-in refrigerator",
          "fits": "Holt TR-49",
          "qty": 2,
          "price": 76.0,
          "weight_lb": 2.2,
          "class": "PARCEL",
          "source": "STL"
        }
      ]
    },
    {
      "cart_id": "C-1190688",
      "clock": "2027-01-27T16:45:00-06:00",
      "device": "phone",
      "customer": {
        "signed_in": true,
        "group": "TRADE",
        "name": "Luis Ferrante",
        "company": "Ferrante Kitchen Service LLC",
        "email": "luis@ferrantekitchen.example",
        "phone": "913-555-0164",
        "terms": true
      },
      "ship_to": {
        "line1": "8840 Marty St",
        "line2": "Unit 14",
        "city": "Overland Park",
        "state": "KS",
        "zip": "66212"
      },
      "tax_rate": 0.091,
      "wants": "The parts this week if possible, and a delivered price on the oven. Would rather charge it to the Net 30 account.",
      "lines": [
        {
          "sku": "CK-70025",
          "oem_part": "VK-GC5-NG",
          "name": "Convection oven, single deck, natural gas",
          "fits": null,
          "qty": 1,
          "price": 2895.0,
          "weight_lb": 465,
          "class": "LTL",
          "source": "DROP",
          "lead_time": "Ships in 5 to 7 business days"
        },
        {
          "sku": "CK-41266",
          "oem_part": "VK-411506",
          "name": "Door switch kit",
          "fits": "Vickery GC5, GC6",
          "qty": 1,
          "price": 85.2,
          "weight_lb": 0.8,
          "class": "PARCEL",
          "source": "STL"
        },
        {
          "sku": "CK-41310",
          "oem_part": "VK-415701",
          "name": "Spark igniter",
          "fits": "Vickery GC5",
          "qty": 1,
          "price": 46.2,
          "weight_lb": 0.3,
          "class": "PARCEL",
          "source": "DROP",
          "lead_time": "Backordered. Maker ships in 12 to 15 business days"
        }
      ]
    }
  ]
}
```
