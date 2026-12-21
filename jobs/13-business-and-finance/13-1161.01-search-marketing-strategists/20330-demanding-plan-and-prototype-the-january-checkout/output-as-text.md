# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Checkout\_prototype\_R27-1.html

[Open the file](output/Checkout_prototype_R27-1.html) · web page, 101 KB

```
Cart and checkout, R27.1 prototype | Carondelet Kitchen Parts 

   Open this file in a browser.  This preview does not run the prototype. Save the file, then open it in Chrome, Edge, Firefox or Safari.
```

## Committee\_memo\_R27-1.docx

[Open the file](output/Committee_memo_R27-1.docx) · Word document, 40 KB

**To:** Release committee: Hector Guerrero, Samir Baker, Otis Montgomery **Cc:** Christine Hunter  
**From:** Search Marketing **Date:** November 23, 2026 **For decision:** Tuesday, November 24

**Approve seven items, set free ground shipping at \$149, and move Net 30 ordering to the April 20 release.** Contribution per cart goes from \$23.85 to \$30.69 against a target of \$28.50. That is about \$623,000 a year on 91,000 carts. The plan uses 21.0 of 21.5 front-end days, all 16.0 back-end days and all 10.0 QA days. It misses both supporting KPIs. Net 30 in April closes both.

| **KPI**                         | **Today** | **Target** | **This plan** | **Result**                                          | **With Net 30, April 20** |
|---------------------------------|-----------|------------|---------------|-----------------------------------------------------|---------------------------|
| Contribution per cart (primary) | \$23.85   | \$28.50    | **\$30.69**   | Beats target by \$2.19                              | \$31.61                   |
| Web completion rate             | 28.8%     | 40.0%      | **38.5%**     | Misses by 1.5 points, about 1,340 web orders a year | 43.3%                     |
| Assisted orders per 100 carts   | 10.7      | 7.0        | **10.7**      | Misses by 3.7, about 3,370 phone orders a year      | 6.4                       |

Assisted orders do not move because two of our fixes send more business to the phones. Freight quotes close by phone, and more Net 30 buyers will reach a payment page that still cannot take terms. Sampling error in the tests puts contribution between \$29.06 and \$32.32 (95% range). We reach the target if 68% of the expected gain shows up.

#### What we build

| **Item**                              | **What the evidence says**                                                                                    | **A year, in plan** | **FE / BE / QA** |
|---------------------------------------|---------------------------------------------------------------------------------------------------------------|---------------------|------------------|
| Address check back to "suggest" (new) | Since October 5 it has refused 778 carts, every one with a suite, unit or floor line                          | \$238,000           | 0.5 / 0 / 0.5    |
| B-03 Tax exemption                    | Exempt buyers finishing at review: 54% to 90% in the pilot                                                    | \$125,000           | 4 / 5 / 2        |
| B-01 Guest checkout                   | Orders from guests at the account wall up 6.4 points. Includes shorter forms and a card box that takes spaces | \$121,000           | 8 / 5 / 3        |
| B-05 Freight handoff                  | Freight carts that become orders: 43% to 54%. Parcel items check out now                                      | \$80,000            | 3 / 3 / 1.5      |
| B-06 Apple Pay, Google Pay            | Up 5.5 points at payment on phones, nothing on desktop                                                        | \$29,000            | 4 / 3 / 2        |
| B-09 Free ground at \$149             | Best contribution of the four levels tested                                                                   | \$29,000            | 0.5 / 0 / 0.5    |
| Cart and review clean-up (new)        | Maker's part numbers, bigger buttons, "Place order". No value counted                                         | Not counted         | 1 / 0 / 0.5      |

**Do not wait for January on the address check.** It costs about \$6,100 in contribution for every week it stays on. Samir, please put it live as soon as it is tested. The warehouse asked for it after 11 bad labels in 1,900 parcels. Going back means about 200 bad labels a year, or \$6,000 if each costs \$30 to reship (our assumption).

#### What we do not build, and why

**Free shipping at \$49 (Otis).** You are right that it won the spring test on orders and sales. It lost on contribution: \$13.38 a parcel cart against \$15.85 today, a loss of \$214,000 a year. It gave up \$8 of shipping an order, and the extra orders were small. Put \$49 into this plan and completion passes 40%, but contribution lands at \$26.80 and misses its target. At \$149 the test made \$16.23. That gain is inside the noise, so call \$149 our best estimate, not a proven win. It still gives you a lower number to sell.

**Net 30 online in January (Otis).** Those 979 carts did stop at payment, but 87% of them were then ordered by phone. The sale is not lost; it costs us \$11.70 more to handle. In your pilot, all orders, web and phone together, went from 91% to 95% of carts that reached payment. That makes it worth \$53,000 a year now, not \$1.41 million. It needs 12 of our 16 back-end days, so guest checkout cannot fit beside it.

The best January plan with Net 30 in it lands at \$29.55, about \$104,000 a year less. On paper that plan meets all three targets, but only if a phone redesign nobody has tested closes its whole gap. On tested items alone it lands at \$28.97 and 39.5%. Finance's rule is that the primary KPI decides. In April, Net 30 costs 9 back-end days because B-03 will have paid for the shared work, and it is worth \$84,000. Waiting costs about \$19,000. Until then the payment page tells these accounts which number to call and gives their cart number. **What to tell the company, if you approve this: Net 30 online is planned for April 20.**

**Card surcharge (Hector).** Card brands do not allow it on debit, which is 31% of our web card orders, and cap it at our 2.6% cost. That cuts \$131,000 to \$79,000 before we lose an order. Losing 7.6% of the orders it touches wipes out the rest. If buyers react as they did to shipping charges in the spring test, we lose 8.0%. Some states also ban or limit it. The card and state rules are from general knowledge; the processor and counsel should confirm them.

**Package protection (James).** The \$85,000 needs 80% of shoppers to leave a box ticked that they did not tick. That is charging people for something they did not ask for, and it invites chargebacks and a consumer-protection complaint. With the box empty, and one shopper in ten adding it (our assumption), it makes about \$11,000.

| **Also out**            | **A year, alone** | **Why**                                                                                                                               |
|-------------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| B-04 Live freight rates | \$84,000          | About the same value as B-05 for 8 more back-end days. 2,300 SKUs to class first                                                      |
| B-07 Arrival dates      | \$26,000          | Six back-end days would push out an item worth three times as much or more. Next in line for April                                    |
| B-08 Phone redesign     | Up to \$50,000    | No test. Wallets close about half the gap for 4 front-end days, not 10                                                                |
| B-10 One-page checkout  | Up to \$150,000   | Vendor's claim only. Equals guest checkout plus wallets, which it replaces. Puts card numbers on our server and ends our SAQ A filing |
| B-11 Exit offer         | -\$76,000         | Orders rose 3.6%, but the discounts cost more than they earned                                                                        |

#### Are phones the problem?

Ravi is right about one step, and wrong about the size. His gap, 17.4% against 24.4%, counts visits. Counted by cart, on the device where it was started, it is 26.5% against 30.8%. The dashboard also credits desktop with 365 orders that began on a phone. Guests on phones and desktops pass every step at nearly the same rate except payment, where it is 80% against 90%. Typing a card on a phone is the trouble: card-format errors stop 8% of phone guests at payment, against 4% on desktop. Wallets and the new card box go at that directly, so a new phone layout can wait for a test.

#### What could change this

**Days.** Back-end and QA have no slack. The clean-up estimate is ours, so Samir needs to confirm it. If something slips, drop the clean-up first, then wallets; without wallets we still land near \$30.30. **Evidence.** The tax pilot compared the same accounts before and after, and staff loaded the certificates for them. In January the buyer attaches one, so the result may be lower. **Not counted.** The old card box stopped 201 carts over format. Nobody has tested what fixing it recovers. If it recovers them all, completion lands just under 40%. The arithmetic and every assumption are in the workbook.

## Release\_plan\_R27-1.xlsx

[Open the file](output/Release_plan_R27-1.xlsx) · Excel workbook, 1.3 MB

**Sheet: Plan**

| January 26 cart and checkout release (R27.1): plan and scorecard |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Contribution by the FIN-KPI-27 definitions. Yellow cells are inputs: switch an item on or off, or change the threshold, and the sheet recalculates. |   |   |   |   |   |   |   |   |   |
| KPI | Role | Baseline | FY2027 target | Lands at, this plan | Better or worse than target | Met? | With Net 30 added April 20 | Net 30 first, instead (see notes 5, 6) |   |
| Contribution per cart | Primary | 23.8469 | 28.5 | 30.6887 | 2.1887 | Yes | 31.6089 | 29.5457 |   |
| Web completion rate | Supporting | 0.2879 | 0.4 | 0.3853 | -0.0147 | Misses | 0.4327 | 0.4061 |   |
| Assisted orders per 100 carts | Supporting (lower is better) | 10.7286 | 7 | 10.7011 | -3.7011 | Misses | 6.4021 | 6.2007 |   |
| Contribution a year, web store |   | 2,170,064.00 | 2593500 | 2,792,674.36 | 199174 |   | 2,876,407.14 | 2,688,655.99 |   |
| Change against baseline |   |   |   | 622610 |   |   | 706343 | 518592 |   |
| Free ground shipping starts at |   | 149 | Choose 199, 149, 99 or 49, the four arms of the spring test |   |   |   |   |   |   |
| Release list |   |   |   |   |   |   |   |   |   |
| ID | Item | In plan (1/0) | FE days | BE days | QA days | Worth a year, alone | Worth a year, in this plan | Decision | Why |
| NEW-1 | Address check back to "suggest" | 1 | 0.5 | 0 | 0.5 | 199221 | 238416 | Build, go live early | Not on the backlog. Since October 5 the strict setting has refused 778 carts, every one with a suite, unit or floor line. Cost per Samir's note 2: 0.5 FE, 0.5 QA. |
| B-01 | Guest checkout | 1 | 8 | 5 | 3 | 108123 | 121030 | Build | T-24: orders from guests at the account wall up 6.4 points. Field clean-up and the card box that accepts spaces ride with it. |
| B-03 | Tax exemption at checkout | 1 | 4 | 5 | 2 | 124584 | 124584 | Build | T-26: exempt buyers finishing at review went from 54% to 90%. Includes the 3 BE days of ERP customer sync that B-02 will reuse. |
| B-05 | Freight handoff | 1 | 3 | 3 | 1.5 | 80449.1 | 80449.1 | Build | T-27: freight carts that become orders up from 43% to 54%. Adds phone orders, so it works against the assisted KPI. |
| B-06 | Apple Pay and Google Pay | 1 | 4 | 3 | 2 | 29122.7 | 29122.7 | Build | T-29: up 5.5 points at payment on phones, nothing on desktop. Needs B-01. |
| B-09 | Free ground shipping threshold | 1 | 0.5 | 0 | 0.5 | 33168 | 29008.3 | Build at \$149, not \$49 | T-22: \$149 earns most per cart. \$49 costs \$2.47 a parcel cart against today. |
| NEW-2 | Cart and review page clean-up | 1 | 1 | 0 | 0.5 | not counted | not counted | Build | Not on the backlog. Maker's part number on each line, bigger quantity buttons, "Place order" on the last button, offers box empty. Days are OUR ESTIMATE; Samir to confirm. First to drop. No value counted. |
| B-02 | Net 30 / purchase order at payment | 0 | 5 | 12 | 3 | 52854.5 | 0 | R27.2, April 20 | 87% of these carts already order by phone. 12 BE days does not fit beside B-01. 9 BE days in April once B-03 has paid for the sync. |
| B-04 | Live freight rates | 0 | 4 | 11 | 3 | 83684.7 | 0 | Out | Worth about the same as B-05 for 8 more BE days. 2,300 SKUs to class first; 11 rates wrong by over \$60 in T-28. |
| B-07 | Arrival date by item | 0 | 4 | 6 | 2 | 25753.9 | 0 | R27.2 candidate | T-30: up 2.5 points at shipping, DC stock only. Six BE days would push out B-03 or B-05, each worth more. |
| B-08 | Phone checkout redesign | 0 | 10 | 1 | 4 | 49788.5 | 0 | Out | No test. Figure is a CEILING. Phones lag at payment only, and wallets close about half of that for 4 FE days. |
| B-10 | One-page checkout (Cartwell) | 0 | 14 | 8 | 5 | 150048 | 0 | Out | Figure is the VENDOR'S CLAIM, no test. Card numbers would post to our server, which ends SAQ A. Replaces B-01 and B-06. |
| B-11 | Exit offer | 0 | 1 | 0 | 0.5 | -75988.2 | 0 | Out | T-23: orders up 3.6%, but the discount costs more than they bring. Loads a vendor tag on the payment page. |
| B-12 | Card surcharge | 0 | 1 | 0 | 0.5 | -5134.73 | 0 | Out | Cannot be added to debit (31% of web card orders). What is left is cancelled out by lost orders. |
| B-13 | Package protection, pre-ticked | 0 | 1 | 0 | 0.5 | -20298.5 | 0 | Out | The \$85,000 depends on people not noticing a ticked box. See Left out. |
| Capacity |   |   |   |   |   |   |   |   |   |
|   |   |   | FE days | BE days | QA days |   |   |   |   |
| Team days, November 30 to January 15 |   |   | 24 | 20 | 11 |   |   |   |   |
| WEB-2302 carrier rate tables, committed |   |   | 0 | -4 | -0.5 |   |   |   |   |
| Support rota |   |   | -2.5 | 0 | -0.5 |   |   |   |   |
| Left for R27.1 |   |   | 21.5 | 16 | 10 |   |   |   |   |
| Used by this plan |   |   | 21 | 16 | 10 | If B-02 and B-03 are both on, the 3 shared BE days are counted once |   |   |   |
| Still free (must not be negative) |   |   | 0.5 | 0 | 0 | Fits in every column |   |   |   |
| How sure we are |   |   |   |   |   |   |   |   |   |
| Contribution per cart, 95% range from test sampling error |   |   |   | 29.0587 | 32.3188 | Sampling error in T-22, T-24, T-26, T-27 and T-29 only. It does not cover the weaker test designs. |   |   |   |
| Share of the expected gain needed to reach the contribution target |   |   |   | 0.6801 |   | The plan can fall this far short of the tests and still make the target. |   |   |   |
| Not counted: 201 carts stopped by the card box over format |   |   |   |   |   | Nobody has tested what accepting spaces recovers. Set the assumption to 100% and completion lands just under 40% and contribution at \$31.46. |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |
| 1. The baseline covers 3 weeks on the old address setting and 5 on the strict one. NEW-1 is worth more against today's run rate than against the baseline; the figure here is against the baseline, so it ties to the scorecard. |   |   |   |   |   |   |   |   |   |
| 2. Items overlap. "Alone" figures do not add up to the plan; "in this plan" figures do. |   |   |   |   |   |   |   |   |   |
| 3. A full year at the run rate once the release is live, on 91,000 carts, as the scorecard asks. Not reduced for the first weeks of January. |   |   |   |   |   |   |   |   |   |
| 4. B-08 and B-10 have never been tested here. They are shown at the most they could be worth so that leaving them out is judged at their best. |   |   |   |   |   |   |   |   |   |
| 5. Net 30 first is NEW-1, B-02, B-03, B-08 and the threshold. It fits the days and clears all three targets on paper, but only if the untested B-08 delivers its full ceiling. It is lower on the primary KPI, which decides between plans. |   |   |   |   |   |   |   |   |   |
| 6. Set B-08 to 0 on the Net 30 first sheet and it lands at \$28.97, 39.5% and 6.2 on tested items only: it then misses completion too. |   |   |   |   |   |   |   |   |   |
| 7. All 351 combinations that fit the days (four thresholds, B-01 to B-08, B-10, NEW-1, with the dependencies) were scored outside this file. This plan has the highest contribution per cart. |   |   |   |   |   |   |   |   |   |
| What the misses come to, and what waiting costs |   |   |   |   |   |   |   |   |   |
| Web orders a year short of the completion target |   |   |   | 1340.94 |   |   |   |   |   |
| Phone orders a year over the assisted target |   |   |   | 3367.97 |   |   |   |   |   |
| B-02 on top of this plan, a year |   |   |   | 83732.8 |   |   |   |   |   |
| Cost of having B-02 on April 20 and not January 26 (12 of 52 weeks) |   |   |   | 19322.9 |   |   |   |   |   |
| This plan over Net 30 first, a year at the run rate |   |   |   | 104018 |   |   |   |   |   |

**Sheet: Value lines**

| What each item is worth: the arithmetic |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Switches come from the Plan sheet. "Alone" adds one item to today's checkout. "In plan" adds it with everything else in the plan in place, so overlaps are counted once. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. What is switched on |   |   |   | Where it lands |   |   |   |   |   |   |   |   |   |   |   |
| Item | On (1/0) | Item | On (1/0) |   |   | Contribution per cart | Web completion | Assisted per 100 |   |   |   |   |   |   |   |
| NEW-1 | 1 | B-07 | 0 | Baseline |   | 23.8469 | 0.2879 | 10.7286 |   |   |   |   |   |   |   |
| B-01 | 1 | B-08 | 0 | Change |   | 6.8419 | 0.0973 | -0.0275 |   |   |   |   |   |   |   |
| B-02 | 0 | B-09 | 1 | Lands at |   | 30.6887 | 0.3853 | 10.7011 |   |   |   |   |   |   |   |
| B-03 | 1 | B-10 | 0 | Target |   | 28.5 | 0.4 | 7 |   |   |   |   |   |   |   |
| B-04 | 0 | B-11 | 0 | Better or worse than target |   | 2.1887 | -0.0147 | -3.7011 |   |   |   |   |   |   |   |
| B-05 | 1 | B-12 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-06 | 1 | B-13 | 0 | Days used: FE, BE, QA |   | 21 | 16 | 10 | Against 21.5, 16 and 10 |   |   |   |   |   |   |
| Threshold | 149 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. What happens to a cart after each step, today and with the items switched on |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Step | Carts reaching it | Pass rate today | Phone share of those who stop | Lift switched on | Pass rate with plan | Then order on web, today | Then order by phone, today | Then order on web, with plan | Then order by phone, with plan |   |   |   |   |   |
| Guest, phone | 1 | 4497 | 0.7 | 0.0111 | 0 | 0.7 | 0.3405 | 0.0365 | 0.5374 | 0.0208 |   |   |   |   |   |
| Guest, phone | 2 | 3148 | 0.6121 | 0.059 | 0.2279 | 0.84 | 0.5563 | 0.0223 | 0.6397 | 0.0136 |   |   |   |   |   |
| Guest, phone | 3 | 1927 | 0.8853 | 0.1267 | 0.0668 | 0.9521 | 0.6284 | 0.0088 | 0.6719 | 0.0079 |   |   |   |   |   |
| Guest, phone | 4 | 1706 | 0.8277 | 0.0272 | 0 | 0.8277 | 0.7592 | 0.005 | 0.8118 | 0.0039 |   |   |   |   |   |
| Guest, phone | 5 | 1412 | 0.796 | 0.0208 | 0.0551 | 0.8512 | 0.9537 | 0.0009 | 0.9537 | 0.0009 |   |   |   |   |   |
| Guest, phone | 6 | 1124 | 0.9537 | 0.0192 | 0 | 0.9537 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Guest, desktop | 1 | 3138 | 0.711 | 0.0209 | 0 | 0.711 | 0.3918 | 0.0394 | 0.5786 | 0.0243 |   |   |   |   |   |
| Guest, desktop | 2 | 2231 | 0.6271 | 0.0565 | 0.2279 | 0.855 | 0.6247 | 0.0293 | 0.6768 | 0.0188 |   |   |   |   |   |
| Guest, desktop | 3 | 1399 | 0.8856 | 0.1562 | 0.0728 | 0.9584 | 0.7054 | 0.0129 | 0.7061 | 0.0129 |   |   |   |   |   |
| Guest, desktop | 4 | 1239 | 0.8192 | 0.0402 | 0 | 0.8192 | 0.8611 | 0.0069 | 0.862 | 0.0068 |   |   |   |   |   |
| Guest, desktop | 5 | 1015 | 0.8966 | 0.0667 | 0.0009 | 0.8975 | 0.9604 | 0 | 0.9604 | 0 |   |   |   |   |   |
| Guest, desktop | 6 | 910 | 0.9604 | 0 | 0 | 0.9604 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Card account, phone | 1 | 411 | 0.7299 | 0.0631 | 0 | 0.7299 | 0.63 | 0.04 | 0.7509 | 0.0217 |   |   |   |   |   |
| Card account, phone | 2 | 300 | 1 | 0 | 0 | 1 | 0.63 | 0.04 | 0.7509 | 0.0217 |   |   |   |   |   |
| Card account, phone | 3 | 300 | 0.8433 | 0.1489 | 0.1025 | 0.9458 | 0.747 | 0.0198 | 0.7939 | 0.0144 |   |   |   |   |   |
| Card account, phone | 4 | 253 | 0.8735 | 0.0625 | 0 | 0.8735 | 0.8552 | 0.0136 | 0.9089 | 0.0075 |   |   |   |   |   |
| Card account, phone | 5 | 221 | 0.8778 | 0.1111 | 0.0551 | 0.9329 | 0.9742 | 0 | 0.9742 | 0 |   |   |   |   |   |
| Card account, phone | 6 | 194 | 0.9742 | 0 | 0 | 0.9742 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Card account, desktop | 1 | 1806 | 0.7807 | 0.0303 | 0 | 0.7807 | 0.6922 | 0.0206 | 0.7517 | 0.0127 |   |   |   |   |   |
| Card account, desktop | 2 | 1410 | 1 | 0 | 0 | 1 | 0.6922 | 0.0206 | 0.7517 | 0.0127 |   |   |   |   |   |
| Card account, desktop | 3 | 1410 | 0.8745 | 0.113 | 0.0743 | 0.9487 | 0.7916 | 0.0073 | 0.7924 | 0.0073 |   |   |   |   |   |
| Card account, desktop | 4 | 1233 | 0.8751 | 0.039 | 0 | 0.8751 | 0.9045 | 0.0028 | 0.9054 | 0.0028 |   |   |   |   |   |
| Card account, desktop | 5 | 1079 | 0.9407 | 0.0312 | 0.0009 | 0.9416 | 0.9616 | 0.001 | 0.9616 | 0.001 |   |   |   |   |   |
| Card account, desktop | 6 | 1015 | 0.9616 | 0.0256 | 0 | 0.9616 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Institution, no terms | 1 | 903 | 0.8416 | 0.0699 | 0 | 0.8416 | 0.3776 | 0.0947 | 0.7606 | 0.0254 |   |   |   |   |   |
| Institution, no terms | 2 | 760 | 1 | 0 | 0 | 1 | 0.3776 | 0.0947 | 0.7606 | 0.0254 |   |   |   |   |   |
| Institution, no terms | 3 | 760 | 0.7855 | 0.1166 | 0.1744 | 0.9599 | 0.4807 | 0.0888 | 0.7923 | 0.0216 |   |   |   |   |   |
| Institution, no terms | 4 | 597 | 0.9564 | 0.0385 | 0 | 0.9564 | 0.5026 | 0.0911 | 0.8284 | 0.0209 |   |   |   |   |   |
| Institution, no terms | 5 | 571 | 0.9089 | 0.0385 | 0 | 0.9089 | 0.553 | 0.0963 | 0.9114 | 0.0191 |   |   |   |   |   |
| Institution, no terms | 6 | 519 | 0.553 | 0.2155 | 0.3584 | 0.9114 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Institution, Net 30 | 1 | 715 | 0.8336 | 0.0504 | 0 | 0.8336 | 0.1846 | 0.4329 | 0.3622 | 0.4566 |   |   |   |   |   |
| Institution, Net 30 | 2 | 596 | 1 | 0 | 0 | 1 | 0.1846 | 0.4329 | 0.3622 | 0.4566 |   |   |   |   |   |
| Institution, Net 30 | 3 | 596 | 0.8121 | 0.0982 | 0.1547 | 0.9668 | 0.2273 | 0.5103 | 0.3746 | 0.4689 |   |   |   |   |   |
| Institution, Net 30 | 4 | 484 | 0.9463 | 0.0769 | 0 | 0.9463 | 0.2402 | 0.5349 | 0.3959 | 0.4912 |   |   |   |   |   |
| Institution, Net 30 | 5 | 458 | 0.4345 | 0.8494 | 0 | 0.4345 | 0.5528 | 0.1256 | 0.9112 | 0.025 |   |   |   |   |   |
| Institution, Net 30 | 6 | 199 | 0.5528 | 0.2809 | 0.3584 | 0.9112 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Trade, Net 30 | 1 | 1898 | 0.8256 | 0.0725 | 0 | 0.8256 | 0.3338 | 0.4205 | 0.3592 | 0.4455 |   |   |   |   |   |
| Trade, Net 30 | 2 | 1567 | 1 | 0 | 0 | 1 | 0.3338 | 0.4205 | 0.3592 | 0.4455 |   |   |   |   |   |
| Trade, Net 30 | 3 | 1567 | 0.8762 | 0.0928 | 0.0668 | 0.943 | 0.3809 | 0.4669 | 0.3809 | 0.4669 |   |   |   |   |   |
| Trade, Net 30 | 4 | 1373 | 0.9243 | 0.0962 | 0 | 0.9243 | 0.4121 | 0.4972 | 0.4121 | 0.4972 |   |   |   |   |   |
| Trade, Net 30 | 5 | 1269 | 0.4326 | 0.8708 | 0 | 0.4326 | 0.9526 | 0.0073 | 0.9526 | 0.0073 |   |   |   |   |   |
| Trade, Net 30 | 6 | 549 | 0.9526 | 0.1538 | 0 | 0.9526 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Freight carts at shipping |   | Carts | Phoned, today |   |   | Phoned, with plan |   |   |   |   |   |   |   |   |   |
| Freight only |   | 221 | 0.4208 |   |   | 0.5339 |   |   |   |   |   |   |   |   |   |
| Freight and parcel |   | 163 | 0.4294 |   |   | 0.5425 |   |   |   |   |   |   |   |   |   |
| 3. The arithmetic, one line per item and segment. Eight-week counts; last column of each block is a full year at planned volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (47 more rows and more columns in the original file)

**Sheet: Left out**

| Claims against evidence |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each sponsor's number, what is right in it, and what it comes to in contribution. |   |   |   |   |   |   |
| Item | Sponsor | Claim | The same claim, rebuilt | What the claim leaves out | Figure | In contribution, a year |
| B-02 Net 30 online | Otis Montgomery | 979 terms carts died at payment, average \$222: \$1.41M a year in lost sales | 1,413,059.05 | Share of those carts that were then ordered by phone. The sale is not lost; it costs \$11.70 more to handle. | 0.8652 | 52854.5 |
| B-09 at \$49 | Otis Montgomery | Most orders and most sales of the four arms | 287900 | Change in contribution per parcel cart against \$199. Extra orders are small and ship at our cost. | -2.4654 | -214223 |
| B-12 Card surcharge | Hector Guerrero | \$131,000 a year on \$4.38M of web card sales | 131381 | What is left before any lost order, once debit is taken out and the rate is capped at our 2.6% cost | 78566 | -5134.73 |
| B-13 Package protection | James Gonzalez | \$85,000 a year with 80% leaving it on | 84892.9 | What it earns with the box empty, if one shopper in ten adds it (assumed), before any lost order | 10611.6 | -20298.5 |
| B-08 Phone redesign | Ravi Sanders | 3,600 orders a year from closing the gap | 3635.16 | Orders a year if phones matched desktop at the one step where they lag, for card payers | 967.839 | 49788.5 |
| B-11 Exit offer | Ravi Sanders | Orders up 3.6% | 0.0358 | Change in contribution per cart after the discount | -0.8034 | -75988.2 |
| B-10 One-page checkout | Cartwell (vendor) | 12% more orders | 3144.18 | What guest checkout and wallets, which it replaces, are worth in this plan on our own tests | 150153 | 150048 |
| B-01 Guest checkout | Ravi Sanders | 8 in 10 get through the wall instead of 6 in 10 | 0.8438 | Orders per guest at the wall: lift. Most of the extra guests let through still do not buy. | 0.0638 | 108123 |
| B-06 Wallets | Samir Baker | Wallet shoppers convert at 2.3x the site average | not comparable | Lift at payment on phones in our own random split. People who use wallets were likelier to buy anyway. | 0.0551 | 29122.7 |
| Contribution figures are each item alone, from the Value lines sheet. B-08 and B-10 are ceilings, not forecasts. |   |   |   |   |   |   |
| B-12: how many orders would have to be lost for the surcharge to earn nothing |   |   |   |   |   |   |
| Surcharge per credit-card order |   |   | 4.6107 |   |   |   |
| Contribution per web order |   |   | 54.974 |   |   |   |
| Break-even: share of credit-card orders lost |   |   | 0.0755 |   |   |   |
| Expected loss, from how buyers reacted to shipping charges in T-22 |   |   | 0.0803 |   |   |   |
| Rules that stop B-12 and B-13, from general knowledge and not from the folder. Have the processor and counsel confirm before anyone relies on them. |   |   |   |   |   |   |
| 1. Visa and Mastercard do not allow a surcharge on debit or prepaid cards, cap it at what the merchant pays, and want 30 days' notice. For a January 26 start, notice is due by December 27. |   |   |   |   |   |   |
| 2. "All states" is not available. Connecticut and Massachusetts bar surcharges. Colorado caps them. New York requires the full card price to be shown. |   |   |   |   |   |   |
| 3. A charge the shopper did not choose is a consent problem under federal and state consumer law, and an easy chargeback. A pre-ticked \$4.95 line is that. |   |   |   |   |   |   |
| NEW-1: what the warehouse gives up |   |   |   |   |   |   |
| Bad labels in August, before the strict setting |   |   | 0.0058 | export\_notes.txt |   |   |
| Bad labels a year at planned web orders |   |   | 202.974 |   |   |   |
| Cost a year at the assumed reship cost |   |   | 6089.2 |   |   |   |
| Contribution lost for each week the strict setting stays on |   |   | 6129.87 | Value alone over eight weeks, divided by the 5 weeks (October 5 to November 8) in which it was lost |   |   |

**Sheet: Threshold**

| Free ground shipping threshold (test T-22, March 2 to April 12, 2026) |   |   |   |   |
|---|---|---|---|---|
| Random split, parcel carts, main site. Parcel freight restated at December 28, 2026 rates. Contribution by the Finance definition. |   |   |   |   |
|   | \$199 (today) | \$149 | \$99 | \$49 |
| Threshold | 199 | 149 | 99 | 49 |
| Parcel carts | 5140 | 5118 | 5163 | 5109 |
| Web orders | 1516 | 1561 | 1626 | 1717 |
| Merchandise sales | 277400 | 286900 | 283600 | 287900 |
| Product margin | 100420 | 104900 | 101810 | 102200 |
| Shipping collected | 14250 | 12330 | 7960 | 2390 |
| Parcel freight paid | 21980 | 22630 | 23410 | 24540 |
| Std dev of contribution per cart | 34.1 | 33.8 | 31.9 | 30.6 |
| Card fees | 8037.7 | 8248.28 | 8068.36 | 8062.64 |
| Web handling | 3183.6 | 3278.1 | 3414.6 | 3605.7 |
| Contribution | 81468.7 | 83073.6 | 74877 | 68381.7 |
| Contribution per parcel cart | 15.8499 | 16.2317 | 14.5026 | 13.3845 |
| Orders per 100 parcel carts | 0.2949 | 0.305 | 0.3149 | 0.3361 |
| Contribution per order | 53.7392 | 53.2182 | 46.0498 | 39.8262 |
| Change from \$199, per parcel cart | 0 | 0.3817 | -1.3473 | -2.4654 |
| Standard error of that change |   | 0.6704 | 0.6506 | 0.6399 |
| 95% range, low |   | -0.9323 | -2.6226 | -3.7196 |
| 95% range, high |   | 1.6957 | -0.0721 | -1.2111 |
| Parcel carts a year | 86892 | 86892 | 86892 | 86892 |
| Worth a year against \$199 | 0 | 33168 | -117071 | -214223 |
| Reading it |   |   |   |   |
| \$49 wins on orders and on sales dollars. It loses on contribution: it collects less shipping, pays more freight, and the extra orders are small (27% under \$60, against 14% today). |   |   |   |   |
| The loss at \$49 and at \$99 is outside the noise. The gain at \$149 is not: the range runs from a small loss to a larger gain. \$149 is our best estimate and the change is a table setting that can be put back. |   |   |   |   |
| Rule 1.1: when the free band starts at \$149.00, the \$14.95 band ends at \$148.99. Judged on parcel merchandise after discounts. Freight items do not count. No free shipping to Alaska or Hawaii. |   |   |   |   |
| How buyers react to a dollar added to the order |   |   |   |   |
| Shipping collected per order, \$199 less \$49 | 8.0078 |   |   |   |
| Orders gained by taking that away | 0.1395 |   |   |   |
| Orders lost for each \$1 added | 0.0174 | Used for B-12 and B-13, which have no test. ASSUMES a surcharge or a protection fee puts buyers off as much as a shipping charge does. |   |   |

**Sheet: Phones**

| Are phones the problem? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Partly. The session gap overstates it, and what is left sits at one step. |   |   |   |   |   |   |   |
| 1. From sessions to carts |   |   |   |   |   |   |   |
|   | Phone: count | Phone: ordered | Phone rate | Desktop: count | Desktop: ordered | Desktop rate | Gap |
| By visit, as in Ravi's dashboard | 7970 | 1389 | 0.1743 | 10808 | 2642 | 0.2444 | 0.0702 |
| By cart, on the device where the cart was started | 6618 | 1754 | 0.265 | 7382 | 2277 | 0.3085 | 0.0434 |
| Carts started on a phone and finished, or left, on a desktop | 1038 |   |   |   |   |   |   |
| Of those, ordered. The dashboard credits every one to desktop | 365 |   |   |   |   |   |   |
| Every one of the two-device carts went from phone to desktop. None went the other way. Counted from cart\_sessions.csv. |   |   |   |   |   |   |   |
| 2. Guests, step by step (guests do not carry a cart between devices) |   |   |   |   |   |   |   |
| Step | Phone: reached | Phone: went on | Phone rate | Desktop: reached | Desktop: went on | Desktop rate | Gap |
| 1 cart | 4497 | 3148 | 0.7 | 3138 | 2231 | 0.711 | 0.0109 |
| 2 account | 3148 | 1927 | 0.6121 | 2231 | 1399 | 0.6271 | 0.0149 |
| 3 address | 1927 | 1706 | 0.8853 | 1399 | 1239 | 0.8856 | 0.0003 |
| 4 shipping | 1706 | 1412 | 0.8277 | 1239 | 1015 | 0.8192 | -0.0085 |
| 5 payment | 1412 | 1124 | 0.796 | 1015 | 910 | 0.8966 | 0.1005 |
| 6 review | 1124 | 1072 | 0.9537 | 910 | 874 | 0.9604 | 0.0067 |
| 3. Signed-in card accounts, by device at the furthest step |   |   |   |   |   |   |   |
| Step | Phone: reached | Phone: went on | Phone rate | Desktop: reached | Desktop: went on | Desktop rate | Gap |
| 1 cart | 411 | 300 | 0.7299 | 1806 | 1410 | 0.7807 | 0.0508 |
| 2 account | 300 | 300 | 1 | 1410 | 1410 | 1 | 0 |
| 3 address | 300 | 253 | 0.8433 | 1410 | 1233 | 0.8745 | 0.0311 |
| 4 shipping | 253 | 221 | 0.8735 | 1233 | 1079 | 0.8751 | 0.0016 |
| 5 payment | 221 | 194 | 0.8778 | 1079 | 1015 | 0.9407 | 0.0629 |
| 6 review | 194 | 189 | 0.9742 | 1015 | 976 | 0.9616 | -0.0127 |
| Caution: a signed-in shopper who gives up on a phone and buys on a desktop is counted under desktop here, so small gaps at early steps are expected. Phone counts are small. |   |   |   |   |   |   |   |
| 4. What stops phones at payment |   |   |   |   |   |   |   |
| Guests at payment stopped by a card-format error, phone | 112 |   | 0.0793 |   |   |   |   |
| The same, desktop | 38 |   | 0.0374 |   |   |   |   |
| Wallet lift on phones at payment (T-29) |   |   | 0.0551 |   |   |   |   |
| Share of the guest payment gap the wallets close |   |   | 0.5484 |   |   |   |   |

**Sheet: Tests**

| What our own tests showed |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are from test\_and\_pilot\_log\_2026.xlsx. Lift is With minus Without, in percentage points. The range is the 95% confidence interval. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | What is measured | Without: carts | Without: went on | With: carts | With: went on | Rate without | Rate with | Lift | Standard error | Low | High | Used for | How far to trust it |
| T-24 | Guests past the account step | 2140 | 1318 | 2215 | 1869 | 0.6159 | 0.8438 | 0.2279 | 0.013 | 0.2023 | 0.2535 | B-01 | Random split. Outlet store, same checkout code. |
| T-24 | Guests at the account step who placed an order | 2140 | 760 | 2215 | 928 | 0.3551 | 0.419 | 0.0638 | 0.0147 | 0.035 | 0.0927 | B-01 | The one that counts. Of the extra guests let through, only about 28% went on to order. |
| T-25 | Net 30 carts past payment | 412 | 177 | 438 | 350 | 0.4296 | 0.7991 | 0.3695 | 0.031 | 0.3087 | 0.4302 | B-02 | Before and after, 62 accounts, no control group. |
| T-25 | Net 30 carts at payment that became any order, web or phone | 412 | 374 | 438 | 414 | 0.9078 | 0.9452 | 0.0374 | 0.0179 | 0.0023 | 0.0726 | B-02 | The real gain in business. Most of the web gain was phone orders moving over. |
| T-26 | Exempt buyers who reached review and ordered | 118 | 64 | 131 | 118 | 0.5424 | 0.9008 | 0.3584 | 0.0528 | 0.2549 | 0.4618 | B-03 | Before and after, 45 accounts. Other institutions held at 54% to 55%. Staff loaded the certificates; in January the buyer attaches one, so the result may be lower. |
| T-27 | Freight carts at shipping that became an order | 214 | 92 | 221 | 120 | 0.4299 | 0.543 | 0.1131 | 0.0476 | 0.0197 | 0.2064 | B-05 | Alternate days. All by phone. |
| T-28 | Freight carts at shipping that became an order, live rates | 214 | 92 | 188 | 107 | 0.4299 | 0.5691 | 0.1392 | 0.0495 | 0.0422 | 0.2362 | B-04 | Outlet store with rates, main site without: not the same shoppers. |
| T-29 | Phone carts past payment, wallets | 1204 | 951 | 1187 | 1003 | 0.7899 | 0.845 | 0.0551 | 0.0158 | 0.0242 | 0.086 | B-06 | Random split, guest checkout on. |
| T-29 | Desktop carts past payment, wallets | 1063 | 948 | 1091 | 974 | 0.8918 | 0.8928 | 0.0009 | 0.0134 | -0.0252 | 0.0271 | B-06 | Random split. No measurable change on desktop. |
| T-30 | Carts past shipping, arrival dates | 1512 | 1278 | 1498 | 1303 | 0.8452 | 0.8698 | 0.0246 | 0.0127 | -0.0004 | 0.0495 | B-07 | Random split, DC-stocked goods only. Range just includes zero. |
| T-23 | Carts that became a web order, exit offer | 3020 | 878 | 3055 | 920 | 0.2907 | 0.3011 | 0.0104 | 0.0117 | -0.0125 | 0.0334 | B-11 | Random split. Range includes zero. |
| Figures derived from the tests |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | B-01: finish rate of the extra guests, as a share of the rate for guests who get through today | 0.4856 | Order lift over pass lift (28%), divided by the finish rate of guests who passed the wall anyway (58%) |   |   |   |   |   |   |   |   |   |   |
|   | B-04: freight carts finishing online, share of carts at shipping | 0.4149 | 78 of the 107 orders in T-28 were online |   |   |   |   |   |   |   |   |   |   |
|   | B-04: carts quoted a rate wrong by more than \$60 | 0.0585 | 11 in T-28. ASSUMED one cart each |   |   |   |   |   |   |   |   |   |   |
|   | B-04: loss on each wrong rate | 60 | ASSUMED all under-quoted, at the \$60 floor |   |   |   |   |   |   |   |   |   |   |
|   | B-11: codes used | 231 | T-23 |   |   |   |   |   |   |   |   |   |   |
|   | B-11: average discount | 17.1 | T-23 |   |   |   |   |   |   |   |   |   |   |
|   | B-11: contribution per order before discount | 47 | T-23 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions |   |   |
|---|---|---|
| Yellow cells with blue figures are inputs. Change one and every sheet follows. |   |   |
| Input | Value | Where it comes from |
| Finance figures (FIN-KPI-27) |   |   |
| Planned carts, FY2027 | 91000 | Scorecard FIN-KPI-27 rev. 2 |
| Card fee, share of merchandise and shipping | 0.026 | Scorecard, unit costs |
| Card fee, per order | 0.3 | Scorecard, unit costs |
| Net 30 cost, share of merchandise | 0.009 | Scorecard, unit costs |
| Web order handling | 2.1 | Scorecard, unit costs |
| Phone order handling | 13.8 | Scorecard, unit costs |
| Target: contribution per cart | 28.5 | Scorecard, primary KPI |
| Target: web completion rate | 0.4 | Scorecard |
| Target: assisted orders per 100 carts | 7 | Scorecard |
| Judgments of ours. No source in the folder settles these |   |   |
| Share of each measured lift that shows up in production | 1 | ASSUMED 100%: each test result carries over to the main site in full. Lower it to stress the plan. |
| Parcel half of a mixed cart: completion, as a share of the rate for a parcel-only cart | 0.5 | ASSUMED. T-27 tested only the quote form, not buying the parcel items now. Half the normal rate until we see it live. |
| Card-format stops recovered (201 carts) | 0 | ASSUMED 0%. The card box will accept spaces, but nobody has tested what that recovers, so nothing is counted. Try 100% to see the most it could add. |
| Net 30 accounts that now pay by card online and would switch to terms | 1 | ASSUMED 100%, the most favorable figure for B-02. |
| B-08: share of the phone payment gap a new layout would close | 1 | ASSUMED 100%. No test exists, so B-08 is shown at the most it could be worth. |
| B-10: share of the vendor's 12% order lift counted | 1 | ASSUMED 100%. Vendor case studies only, no test of ours. B-10 is shown at the vendor's own number. |
| Web card orders on debit cards | 0.31 | OPS-114 rule 4.1 |
| B-12: highest surcharge the card brands allow us | 0.026 | ASSUMED equal to our card fee. Brand rules cap a surcharge at what the merchant pays to take the card. From general knowledge; have the processor confirm. |
| B-13 sold honestly (box empty): share who would add it | 0.1 | ASSUMED. No test. James's 80% is for a box already ticked. |
| Cost of a bad label (reship) | 30 | ASSUMED. Not in the scorecard definition of contribution, so shown beside NEW-1 and not deducted. |

**Sheet: With Net 30 (Apr)**

| The plan plus B-02 in R27.2 (live April 20) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same arithmetic, B-02 switched on. Costs 5 FE, 9 BE, 3 QA in R27.2; the 3 BE days of customer sync are done in January under B-03. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. What is switched on |   |   |   | Where it lands |   |   |   |   |   |   |   |   |   |   |   |
| Item | On (1/0) | Item | On (1/0) |   |   | Contribution per cart | Web completion | Assisted per 100 |   |   |   |   |   |   |   |
| NEW-1 | 1 | B-07 | 0 | Baseline |   | 23.8469 | 0.2879 | 10.7286 |   |   |   |   |   |   |   |
| B-01 | 1 | B-08 | 0 | Change |   | 7.762 | 0.1448 | -4.3265 |   |   |   |   |   |   |   |
| B-02 | 1 | B-09 | 1 | Lands at |   | 31.6089 | 0.4327 | 6.4021 |   |   |   |   |   |   |   |
| B-03 | 1 | B-10 | 0 | Target |   | 28.5 | 0.4 | 7 |   |   |   |   |   |   |   |
| B-04 | 0 | B-11 | 0 | Better or worse than target |   | 3.1089 | 0.0327 | 0.5979 |   |   |   |   |   |   |   |
| B-05 | 1 | B-12 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-06 | 1 | B-13 | 0 | Days used: FE, BE, QA |   | 25 | 25 | 12.5 | Against two releases, January and April |   |   |   |   |   |   |
| Threshold | 149 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. What happens to a cart after each step, today and with the items switched on |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Step | Carts reaching it | Pass rate today | Phone share of those who stop | Lift switched on | Pass rate with plan | Then order on web, today | Then order by phone, today | Then order on web, with plan | Then order by phone, with plan |   |   |   |   |   |
| Guest, phone | 1 | 4497 | 0.7 | 0.0111 | 0 | 0.7 | 0.3405 | 0.0365 | 0.5374 | 0.0208 |   |   |   |   |   |
| Guest, phone | 2 | 3148 | 0.6121 | 0.059 | 0.2279 | 0.84 | 0.5563 | 0.0223 | 0.6397 | 0.0136 |   |   |   |   |   |
| Guest, phone | 3 | 1927 | 0.8853 | 0.1267 | 0.0668 | 0.9521 | 0.6284 | 0.0088 | 0.6719 | 0.0079 |   |   |   |   |   |
| Guest, phone | 4 | 1706 | 0.8277 | 0.0272 | 0 | 0.8277 | 0.7592 | 0.005 | 0.8118 | 0.0039 |   |   |   |   |   |
| Guest, phone | 5 | 1412 | 0.796 | 0.0208 | 0.0551 | 0.8512 | 0.9537 | 0.0009 | 0.9537 | 0.0009 |   |   |   |   |   |
| Guest, phone | 6 | 1124 | 0.9537 | 0.0192 | 0 | 0.9537 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Guest, desktop | 1 | 3138 | 0.711 | 0.0209 | 0 | 0.711 | 0.3918 | 0.0394 | 0.5786 | 0.0243 |   |   |   |   |   |
| Guest, desktop | 2 | 2231 | 0.6271 | 0.0565 | 0.2279 | 0.855 | 0.6247 | 0.0293 | 0.6768 | 0.0188 |   |   |   |   |   |
| Guest, desktop | 3 | 1399 | 0.8856 | 0.1562 | 0.0728 | 0.9584 | 0.7054 | 0.0129 | 0.7061 | 0.0129 |   |   |   |   |   |
| Guest, desktop | 4 | 1239 | 0.8192 | 0.0402 | 0 | 0.8192 | 0.8611 | 0.0069 | 0.862 | 0.0068 |   |   |   |   |   |
| Guest, desktop | 5 | 1015 | 0.8966 | 0.0667 | 0.0009 | 0.8975 | 0.9604 | 0 | 0.9604 | 0 |   |   |   |   |   |
| Guest, desktop | 6 | 910 | 0.9604 | 0 | 0 | 0.9604 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Card account, phone | 1 | 411 | 0.7299 | 0.0631 | 0 | 0.7299 | 0.63 | 0.04 | 0.7509 | 0.0217 |   |   |   |   |   |
| Card account, phone | 2 | 300 | 1 | 0 | 0 | 1 | 0.63 | 0.04 | 0.7509 | 0.0217 |   |   |   |   |   |
| Card account, phone | 3 | 300 | 0.8433 | 0.1489 | 0.1025 | 0.9458 | 0.747 | 0.0198 | 0.7939 | 0.0144 |   |   |   |   |   |
| Card account, phone | 4 | 253 | 0.8735 | 0.0625 | 0 | 0.8735 | 0.8552 | 0.0136 | 0.9089 | 0.0075 |   |   |   |   |   |
| Card account, phone | 5 | 221 | 0.8778 | 0.1111 | 0.0551 | 0.9329 | 0.9742 | 0 | 0.9742 | 0 |   |   |   |   |   |
| Card account, phone | 6 | 194 | 0.9742 | 0 | 0 | 0.9742 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Card account, desktop | 1 | 1806 | 0.7807 | 0.0303 | 0 | 0.7807 | 0.6922 | 0.0206 | 0.7517 | 0.0127 |   |   |   |   |   |
| Card account, desktop | 2 | 1410 | 1 | 0 | 0 | 1 | 0.6922 | 0.0206 | 0.7517 | 0.0127 |   |   |   |   |   |
| Card account, desktop | 3 | 1410 | 0.8745 | 0.113 | 0.0743 | 0.9487 | 0.7916 | 0.0073 | 0.7924 | 0.0073 |   |   |   |   |   |
| Card account, desktop | 4 | 1233 | 0.8751 | 0.039 | 0 | 0.8751 | 0.9045 | 0.0028 | 0.9054 | 0.0028 |   |   |   |   |   |
| Card account, desktop | 5 | 1079 | 0.9407 | 0.0312 | 0.0009 | 0.9416 | 0.9616 | 0.001 | 0.9616 | 0.001 |   |   |   |   |   |
| Card account, desktop | 6 | 1015 | 0.9616 | 0.0256 | 0 | 0.9616 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Institution, no terms | 1 | 903 | 0.8416 | 0.0699 | 0 | 0.8416 | 0.3776 | 0.0947 | 0.7606 | 0.0254 |   |   |   |   |   |
| Institution, no terms | 2 | 760 | 1 | 0 | 0 | 1 | 0.3776 | 0.0947 | 0.7606 | 0.0254 |   |   |   |   |   |
| Institution, no terms | 3 | 760 | 0.7855 | 0.1166 | 0.1744 | 0.9599 | 0.4807 | 0.0888 | 0.7923 | 0.0216 |   |   |   |   |   |
| Institution, no terms | 4 | 597 | 0.9564 | 0.0385 | 0 | 0.9564 | 0.5026 | 0.0911 | 0.8284 | 0.0209 |   |   |   |   |   |
| Institution, no terms | 5 | 571 | 0.9089 | 0.0385 | 0 | 0.9089 | 0.553 | 0.0963 | 0.9114 | 0.0191 |   |   |   |   |   |
| Institution, no terms | 6 | 519 | 0.553 | 0.2155 | 0.3584 | 0.9114 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Institution, Net 30 | 1 | 715 | 0.8336 | 0.0504 | 0 | 0.8336 | 0.1846 | 0.4329 | 0.6702 | 0.1779 |   |   |   |   |   |
| Institution, Net 30 | 2 | 596 | 1 | 0 | 0 | 1 | 0.1846 | 0.4329 | 0.6702 | 0.1779 |   |   |   |   |   |
| Institution, Net 30 | 3 | 596 | 0.8121 | 0.0982 | 0.1547 | 0.9668 | 0.2273 | 0.5103 | 0.6932 | 0.1807 |   |   |   |   |   |
| Institution, Net 30 | 4 | 484 | 0.9463 | 0.0769 | 0 | 0.9463 | 0.2402 | 0.5349 | 0.7325 | 0.1866 |   |   |   |   |   |
| Institution, Net 30 | 5 | 458 | 0.4345 | 0.8494 | 0.3695 | 0.804 | 0.5528 | 0.1256 | 0.9112 | 0.025 |   |   |   |   |   |
| Institution, Net 30 | 6 | 199 | 0.5528 | 0.2809 | 0.3584 | 0.9112 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Trade, Net 30 | 1 | 1898 | 0.8256 | 0.0725 | 0 | 0.8256 | 0.3338 | 0.4205 | 0.666 | 0.1675 |   |   |   |   |   |
| Trade, Net 30 | 2 | 1567 | 1 | 0 | 0 | 1 | 0.3338 | 0.4205 | 0.666 | 0.1675 |   |   |   |   |   |
| Trade, Net 30 | 3 | 1567 | 0.8762 | 0.0928 | 0.0668 | 0.943 | 0.3809 | 0.4669 | 0.7062 | 0.172 |   |   |   |   |   |
| Trade, Net 30 | 4 | 1373 | 0.9243 | 0.0962 | 0 | 0.9243 | 0.4121 | 0.4972 | 0.7641 | 0.1782 |   |   |   |   |   |
| Trade, Net 30 | 5 | 1269 | 0.4326 | 0.8708 | 0.3695 | 0.8021 | 0.9526 | 0.0073 | 0.9526 | 0.0073 |   |   |   |   |   |
| Trade, Net 30 | 6 | 549 | 0.9526 | 0.1538 | 0 | 0.9526 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Freight carts at shipping |   | Carts | Phoned, today |   |   | Phoned, with plan |   |   |   |   |   |   |   |   |   |
| Freight only |   | 221 | 0.4208 |   |   | 0.5339 |   |   |   |   |   |   |   |   |   |
| Freight and parcel |   | 163 | 0.4294 |   |   | 0.5425 |   |   |   |   |   |   |   |   |   |
| 3. The arithmetic, one line per item and segment. Eight-week counts; last column of each block is a full year at planned volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (47 more rows and more columns in the original file)

**Sheet: Net 30 first**

| The alternative: Net 30 in January instead of guest checkout |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NEW-1, B-02, B-03, B-08 and B-09 at the plan threshold. The strongest plan on paper with Net 30 in it. 20.0 FE, 15.0 BE, 10.0 QA. It leans on B-08 at its untested ceiling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. What is switched on |   |   |   | Where it lands |   |   |   |   |   |   |   |   |   |   |   |
| Item | On (1/0) | Item | On (1/0) |   |   | Contribution per cart | Web completion | Assisted per 100 |   |   |   |   |   |   |   |
| NEW-1 | 1 | B-07 | 0 | Baseline |   | 23.8469 | 0.2879 | 10.7286 |   |   |   |   |   |   |   |
| B-01 | 0 | B-08 | 1 | Change |   | 5.6988 | 0.1182 | -4.5278 |   |   |   |   |   |   |   |
| B-02 | 1 | B-09 | 1 | Lands at |   | 29.5457 | 0.4061 | 6.2007 |   |   |   |   |   |   |   |
| B-03 | 1 | B-10 | 0 | Target |   | 28.5 | 0.4 | 7 |   |   |   |   |   |   |   |
| B-04 | 0 | B-11 | 0 | Better or worse than target |   | 1.0457 | 0.0061 | 0.7993 |   |   |   |   |   |   |   |
| B-05 | 0 | B-12 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-06 | 0 | B-13 | 0 | Days used: FE, BE, QA |   | 20 | 15 | 10 | NEW-2 is not in this plan |   |   |   |   |   |   |
| Threshold | 149 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. What happens to a cart after each step, today and with the items switched on |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Step | Carts reaching it | Pass rate today | Phone share of those who stop | Lift switched on | Pass rate with plan | Then order on web, today | Then order by phone, today | Then order on web, with plan | Then order by phone, with plan |   |   |   |   |   |
| Guest, phone | 1 | 4497 | 0.7 | 0.0111 | 0 | 0.7 | 0.3405 | 0.0365 | 0.4125 | 0.0307 |   |   |   |   |   |
| Guest, phone | 2 | 3148 | 0.6121 | 0.059 | 0 | 0.6121 | 0.5563 | 0.0223 | 0.6738 | 0.0129 |   |   |   |   |   |
| Guest, phone | 3 | 1927 | 0.8853 | 0.1267 | 0.0668 | 0.9521 | 0.6284 | 0.0088 | 0.7077 | 0.0071 |   |   |   |   |   |
| Guest, phone | 4 | 1706 | 0.8277 | 0.0272 | 0 | 0.8277 | 0.7592 | 0.005 | 0.8551 | 0.003 |   |   |   |   |   |
| Guest, phone | 5 | 1412 | 0.796 | 0.0208 | 0.1005 | 0.8966 | 0.9537 | 0.0009 | 0.9537 | 0.0009 |   |   |   |   |   |
| Guest, phone | 6 | 1124 | 0.9537 | 0.0192 | 0 | 0.9537 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Guest, desktop | 1 | 3138 | 0.711 | 0.0209 | 0 | 0.711 | 0.3918 | 0.0394 | 0.4239 | 0.0329 |   |   |   |   |   |
| Guest, desktop | 2 | 2231 | 0.6271 | 0.0565 | 0 | 0.6271 | 0.6247 | 0.0293 | 0.6761 | 0.0189 |   |   |   |   |   |
| Guest, desktop | 3 | 1399 | 0.8856 | 0.1562 | 0.0728 | 0.9584 | 0.7054 | 0.0129 | 0.7054 | 0.0129 |   |   |   |   |   |
| Guest, desktop | 4 | 1239 | 0.8192 | 0.0402 | 0 | 0.8192 | 0.8611 | 0.0069 | 0.8611 | 0.0069 |   |   |   |   |   |
| Guest, desktop | 5 | 1015 | 0.8966 | 0.0667 | 0 | 0.8966 | 0.9604 | 0 | 0.9604 | 0 |   |   |   |   |   |
| Guest, desktop | 6 | 910 | 0.9604 | 0 | 0 | 0.9604 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Card account, phone | 1 | 411 | 0.7299 | 0.0631 | 0 | 0.7299 | 0.63 | 0.04 | 0.7571 | 0.021 |   |   |   |   |   |
| Card account, phone | 2 | 300 | 1 | 0 | 0 | 1 | 0.63 | 0.04 | 0.7571 | 0.021 |   |   |   |   |   |
| Card account, phone | 3 | 300 | 0.8433 | 0.1489 | 0.1025 | 0.9458 | 0.747 | 0.0198 | 0.8005 | 0.0137 |   |   |   |   |   |
| Card account, phone | 4 | 253 | 0.8735 | 0.0625 | 0 | 0.8735 | 0.8552 | 0.0136 | 0.9164 | 0.0066 |   |   |   |   |   |
| Card account, phone | 5 | 221 | 0.8778 | 0.1111 | 0.0629 | 0.9407 | 0.9742 | 0 | 0.9742 | 0 |   |   |   |   |   |
| Card account, phone | 6 | 194 | 0.9742 | 0 | 0 | 0.9742 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Card account, desktop | 1 | 1806 | 0.7807 | 0.0303 | 0 | 0.7807 | 0.6922 | 0.0206 | 0.751 | 0.0127 |   |   |   |   |   |
| Card account, desktop | 2 | 1410 | 1 | 0 | 0 | 1 | 0.6922 | 0.0206 | 0.751 | 0.0127 |   |   |   |   |   |
| Card account, desktop | 3 | 1410 | 0.8745 | 0.113 | 0.0743 | 0.9487 | 0.7916 | 0.0073 | 0.7916 | 0.0073 |   |   |   |   |   |
| Card account, desktop | 4 | 1233 | 0.8751 | 0.039 | 0 | 0.8751 | 0.9045 | 0.0028 | 0.9045 | 0.0028 |   |   |   |   |   |
| Card account, desktop | 5 | 1079 | 0.9407 | 0.0312 | 0 | 0.9407 | 0.9616 | 0.001 | 0.9616 | 0.001 |   |   |   |   |   |
| Card account, desktop | 6 | 1015 | 0.9616 | 0.0256 | 0 | 0.9616 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Institution, no terms | 1 | 903 | 0.8416 | 0.0699 | 0 | 0.8416 | 0.3776 | 0.0947 | 0.7606 | 0.0254 |   |   |   |   |   |
| Institution, no terms | 2 | 760 | 1 | 0 | 0 | 1 | 0.3776 | 0.0947 | 0.7606 | 0.0254 |   |   |   |   |   |
| Institution, no terms | 3 | 760 | 0.7855 | 0.1166 | 0.1744 | 0.9599 | 0.4807 | 0.0888 | 0.7923 | 0.0216 |   |   |   |   |   |
| Institution, no terms | 4 | 597 | 0.9564 | 0.0385 | 0 | 0.9564 | 0.5026 | 0.0911 | 0.8284 | 0.0209 |   |   |   |   |   |
| Institution, no terms | 5 | 571 | 0.9089 | 0.0385 | 0 | 0.9089 | 0.553 | 0.0963 | 0.9114 | 0.0191 |   |   |   |   |   |
| Institution, no terms | 6 | 519 | 0.553 | 0.2155 | 0.3584 | 0.9114 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Institution, Net 30 | 1 | 715 | 0.8336 | 0.0504 | 0 | 0.8336 | 0.1846 | 0.4329 | 0.6702 | 0.1779 |   |   |   |   |   |
| Institution, Net 30 | 2 | 596 | 1 | 0 | 0 | 1 | 0.1846 | 0.4329 | 0.6702 | 0.1779 |   |   |   |   |   |
| Institution, Net 30 | 3 | 596 | 0.8121 | 0.0982 | 0.1547 | 0.9668 | 0.2273 | 0.5103 | 0.6932 | 0.1807 |   |   |   |   |   |
| Institution, Net 30 | 4 | 484 | 0.9463 | 0.0769 | 0 | 0.9463 | 0.2402 | 0.5349 | 0.7325 | 0.1866 |   |   |   |   |   |
| Institution, Net 30 | 5 | 458 | 0.4345 | 0.8494 | 0.3695 | 0.804 | 0.5528 | 0.1256 | 0.9112 | 0.025 |   |   |   |   |   |
| Institution, Net 30 | 6 | 199 | 0.5528 | 0.2809 | 0.3584 | 0.9112 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Trade, Net 30 | 1 | 1898 | 0.8256 | 0.0725 | 0 | 0.8256 | 0.3338 | 0.4205 | 0.666 | 0.1675 |   |   |   |   |   |
| Trade, Net 30 | 2 | 1567 | 1 | 0 | 0 | 1 | 0.3338 | 0.4205 | 0.666 | 0.1675 |   |   |   |   |   |
| Trade, Net 30 | 3 | 1567 | 0.8762 | 0.0928 | 0.0668 | 0.943 | 0.3809 | 0.4669 | 0.7062 | 0.172 |   |   |   |   |   |
| Trade, Net 30 | 4 | 1373 | 0.9243 | 0.0962 | 0 | 0.9243 | 0.4121 | 0.4972 | 0.7641 | 0.1782 |   |   |   |   |   |
| Trade, Net 30 | 5 | 1269 | 0.4326 | 0.8708 | 0.3695 | 0.8021 | 0.9526 | 0.0073 | 0.9526 | 0.0073 |   |   |   |   |   |
| Trade, Net 30 | 6 | 549 | 0.9526 | 0.1538 | 0 | 0.9526 | 1 | 0 | 1 | 0 |   |   |   |   |   |
| Freight carts at shipping |   | Carts | Phoned, today |   |   | Phoned, with plan |   |   |   |   |   |   |   |   |   |
| Freight only |   | 221 | 0.4208 |   |   | 0.4208 |   |   |   |   |   |   |   |   |   |
| Freight and parcel |   | 163 | 0.4294 |   |   | 0.4294 |   |   |   |   |   |   |   |   |   |
| 3. The arithmetic, one line per item and segment. Eight-week counts; last column of each block is a full year at planned volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (47 more rows and more columns in the original file)

**Sheet: Export counts**

| Export counts by segment and step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14,000 carts created September 14 to November 8, 2026, counted from the Carts sheet. Each cart sits once, at the furthest step it reached on any visit or device. "What it would have been worth" prices the carts that stopped there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Segment | Step stopped at | Carts | Of those, ordered by phone | Phone share | Merchandise | Product cost | Shipping | Parcel freight | Net 30 merchandise | Net 30 carts | Net 30 shipping | Web contribution each, by card | Web contribution each, on Net 30 | Phone contribution each |
| Guest, phone\|1 | Guest, phone | 1 cart | 1349 | 15 | 0.0111 | 167847 | 95012.4 | 15743.1 | 14602.2 | 0 | 0 | 0 | 48.8987 | 51.6173 | 37.1987 |
| Guest, phone\|2 | Guest, phone | 2 account | 1221 | 72 | 0.059 | 152307 | 86585.2 | 14263.6 | 13317.5 | 0 | 0 | 0 | 48.6538 | 51.3781 | 36.9538 |
| Guest, phone\|3 | Guest, phone | 3 address | 221 | 28 | 0.1267 | 28926.4 | 16710.1 | 2505.9 | 2402.8 | 0 | 0 | 0 | 49.646 | 52.4659 | 37.946 |
| Guest, phone\|4 | Guest, phone | 4 shipping | 294 | 8 | 0.0272 | 28999.5 | 16531.5 | 3865.95 | 3007.81 | 0 | 0 | 0 | 40.0204 | 42.3392 | 28.3204 |
| Guest, phone\|5 | Guest, phone | 5 payment | 288 | 6 | 0.0208 | 38575 | 21734.4 | 3338.15 | 3076.99 | 0 | 0 | 0 | 53.1973 | 56.0756 | 41.4973 |
| Guest, phone\|6 | Guest, phone | 6 review | 52 | 1 | 0.0192 | 6739.59 | 3721.38 | 567.9 | 578.64 | 0 | 0 | 0 | 51.7822 | 54.5695 | 40.0822 |
| Guest, phone\|7 | Guest, phone | 7 ordered | 1072 | 0 | 0 | 140233 | 79213 | 12216.1 | 11696.4 | 0 | 0 | 0 | 51.3094 | 54.1295 | 39.6094 |
| Guest, desktop\|1 | Guest, desktop | 1 cart | 907 | 19 | 0.0209 | 113754 | 65157.1 | 10835.9 | 9857.64 | 0 | 0 | 0 | 48.6864 | 51.4291 | 36.9864 |
| Guest, desktop\|2 | Guest, desktop | 2 account | 832 | 47 | 0.0565 | 110201 | 62472.1 | 9455.9 | 9066.9 | 0 | 0 | 0 | 51.6953 | 54.5425 | 39.9953 |
| Guest, desktop\|3 | Guest, desktop | 3 address | 160 | 25 | 0.1562 | 20865 | 12013.3 | 1908.05 | 1771.25 | 0 | 0 | 0 | 50.0778 | 52.9047 | 38.3778 |
| Guest, desktop\|4 | Guest, desktop | 4 shipping | 224 | 9 | 0.0402 | 21184.3 | 12227.3 | 3024.15 | 2267.8 | 0 | 0 | 0 | 38.1531 | 40.4119 | 26.4531 |
| Guest, desktop\|5 | Guest, desktop | 5 payment | 105 | 7 | 0.0667 | 13572.1 | 7724.02 | 1220.7 | 1129.82 | 0 | 0 | 0 | 50.4983 | 53.2979 | 38.7983 |
| Guest, desktop\|6 | Guest, desktop | 6 review | 36 | 0 | 0 | 4608.83 | 2723.84 | 363.65 | 391.89 | 0 | 0 | 0 | 45.5852 | 48.3242 | 33.8852 |
| Guest, desktop\|7 | Guest, desktop | 7 ordered | 874 | 0 | 0 | 111638 | 63348.3 | 9919.15 | 9354.49 | 0 | 0 | 0 | 49.8809 | 52.6474 | 38.1809 |
| Card account, phone\|1 | Card account, phone | 1 cart | 111 | 7 | 0.0631 | 17245.4 | 10704.9 | 1105.95 | 1259.71 | 0 | 0 | 0 | 50.8399 | 54.0402 | 39.1399 |
| Card account, phone\|2 | Card account, phone | 2 account | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Card account, phone\|3 | Card account, phone | 3 address | 47 | 7 | 0.1489 | 6074.86 | 3858.31 | 583 | 511.25 | 0 | 0 | 0 | 42.6042 | 45.424 | 30.9042 |
| Card account, phone\|4 | Card account, phone | 4 shipping | 32 | 2 | 0.0625 | 3672.62 | 2301 | 448.45 | 339 | 0 | 0 | 0 | 40.5351 | 43.1505 | 28.8351 |
| Card account, phone\|5 | Card account, phone | 5 payment | 27 | 3 | 0.1111 | 4042.8 | 2587.07 | 293.95 | 315.28 | 0 | 0 | 0 | 46.5498 | 49.6783 | 34.8498 |
| Card account, phone\|6 | Card account, phone | 6 review | 5 | 0 | 0 | 493.47 | 285.03 | 54.8 | 49.83 | 0 | 0 | 0 | 37.431 | 39.6938 | 25.731 |
| Card account, phone\|7 | Card account, phone | 7 ordered | 189 | 0 | 0 | 32040.8 | 20328.7 | 1898.3 | 2188.05 | 0 | 0 | 0 | 53.367 | 56.8101 | 41.667 |
| Card account, desktop\|1 | Card account, desktop | 1 cart | 396 | 12 | 0.0303 | 73533.3 | 45769.4 | 3926.2 | 4778.49 | 0 | 0 | 0 | 60.4727 | 64.1872 | 48.7727 |
| Card account, desktop\|2 | Card account, desktop | 2 account | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Card account, desktop\|3 | Card account, desktop | 3 address | 177 | 20 | 0.113 | 29715.5 | 18295 | 1793.55 | 2079.07 | 0 | 0 | 0 | 55.881 | 59.2985 | 44.181 |
| Card account, desktop\|4 | Card account, desktop | 4 shipping | 154 | 6 | 0.039 | 17646.8 | 10950.3 | 1992.9 | 1636.26 | 0 | 0 | 0 | 40.084 | 42.6685 | 28.384 |
| Card account, desktop\|5 | Card account, desktop | 5 payment | 64 | 2 | 0.0312 | 9982.71 | 6359.86 | 702.55 | 757.84 | 0 | 0 | 0 | 49.0022 | 52.2393 | 37.3022 |
| Card account, desktop\|6 | Card account, desktop | 6 review | 39 | 1 | 0.0256 | 6384.62 | 4111.37 | 403.55 | 480.93 | 0 | 0 | 0 | 49.3789 | 52.731 | 37.6789 |
| Card account, desktop\|7 | Card account, desktop | 7 ordered | 976 | 0 | 0 | 175007 | 109480 | 9606.3 | 11543.2 | 0 | 0 | 0 | 57.8364 | 61.4406 | 46.1364 |
| Institution, no terms\|1 | Institution, no terms | 1 cart | 143 | 10 | 0.0699 | 39796.1 | 25698.1 | 1126.1 | 2000.92 | 0 | 0 | 0 | 82.6292 | 87.8649 | 70.9292 |
| Institution, no terms\|2 | Institution, no terms | 2 account | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Institution, no terms\|3 | Institution, no terms | 3 address | 163 | 19 | 0.1166 | 48202.9 | 30298.5 | 1166 | 2356.11 | 0 | 0 | 0 | 92.2673 | 97.7806 | 80.5673 |
| Institution, no terms\|4 | Institution, no terms | 4 shipping | 26 | 1 | 0.0385 | 6107.2 | 3847.26 | 279.05 | 358.26 | 0 | 0 | 0 | 75.088 | 79.6602 | 63.388 |
| Institution, no terms\|5 | Institution, no terms | 5 payment | 52 | 2 | 0.0385 | 16683.9 | 10571.5 | 264.05 | 748.37 | 0 | 0 | 0 | 97.3599 | 103.246 | 85.6599 |
| Institution, no terms\|6 | Institution, no terms | 6 review | 232 | 50 | 0.2155 | 75809 | 47904.9 | 1420.1 | 3586.61 | 0 | 0 | 0 | 99.8827 | 105.897 | 88.1827 |
| Institution, no terms\|7 | Institution, no terms | 7 ordered | 287 | 0 | 0 | 79942.3 | 51512.1 | 1863.65 | 4118.07 | 0 | 0 | 0 | 81.3938 | 86.5979 | 69.6938 |
| Institution, Net 30\|1 | Institution, Net 30 | 1 cart | 119 | 6 | 0.0504 | 36585.5 | 23273.6 | 802.3 | 1719.67 | 36585.5 | 119 | 802.3 | 93.5865 | 99.2883 | 87.5883 |
| Institution, Net 30\|2 | Institution, Net 30 | 2 account | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Institution, Net 30\|3 | Institution, Net 30 | 3 address | 112 | 11 | 0.0982 | 35691.1 | 22576.3 | 687.65 | 1779.62 | 35691.1 | 112 | 687.65 | 96.5019 | 102.379 | 90.6789 |
| Institution, Net 30\|4 | Institution, Net 30 | 4 shipping | 26 | 2 | 0.0769 | 5215.07 | 3213.31 | 269.05 | 317.94 | 5215.07 | 26 | 269.05 | 67.2263 | 71.2052 | 59.5052 |
| Institution, Net 30\|5 | Institution, Net 30 | 5 payment | 259 | 220 | 0.8494 | 77707.6 | 50011.8 | 1609.5 | 3813.09 | 77707.6 | 259 | 1609.5 | 88.0632 | 93.6253 | 81.9253 |
| Institution, Net 30\|6 | Institution, Net 30 | 6 review | 89 | 25 | 0.2809 | 22577.5 | 14322.7 | 667.75 | 1188.96 | 22577.5 | 89 | 667.75 | 77.7035 | 82.5112 | 70.8112 |
| Institution, Net 30\|7 | Institution, Net 30 | 7 ordered | 110 | 0 | 0 | 32284.5 | 20860.9 | 792.3 | 1562.21 | 32284.5 | 110 | 792.3 | 86.634 | 92.1107 | 80.4107 |
| Trade, Net 30\|1 | Trade, Net 30 | 1 cart | 331 | 24 | 0.0725 | 69064.6 | 49521.6 | 3084.35 | 4094.02 | 69064.6 | 331 | 3084.35 | 47.9245 | 52.0139 | 40.3139 |
| Trade, Net 30\|2 | Trade, Net 30 | 2 account | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trade, Net 30\|3 | Trade, Net 30 | 3 address | 194 | 18 | 0.0928 | 37140 | 26355.7 | 1773.9 | 2414.75 | 37140 | 194 | 1773.9 | 44.6704 | 48.4626 | 36.7626 |
| Trade, Net 30\|4 | Trade, Net 30 | 4 shipping | 104 | 10 | 0.0962 | 15571.4 | 11140.4 | 1295.55 | 1154.51 | 15571.4 | 104 | 1295.55 | 37.3457 | 40.5149 | 28.8149 |
| Trade, Net 30\|5 | Trade, Net 30 | 5 payment | 720 | 627 | 0.8708 | 139686 | 99650.7 | 6711.8 | 8769.97 | 139686 | 720 | 6711.8 | 45.0596 | 48.9001 | 37.2001 |
| Trade, Net 30\|6 | Trade, Net 30 | 6 review | 26 | 4 | 0.1538 | 5489.94 | 3750 | 229.2 | 360.35 | 5489.94 | 26 | 229.2 | 53.7574 | 57.8762 | 46.1762 |
| Trade, Net 30\|7 | Trade, Net 30 | 7 ordered | 523 | 0 | 0 | 102604 | 73296.2 | 4793.35 | 6477.44 | 102604 | 523 | 4793.35 | 45.0786 | 48.952 | 37.252 |
| Freight only\|1 | Freight only | 1 cart | 77 | 2 | 0.026 | 103506 | 82712.5 | 0 | 0 | 42303.6 | 29 | 0 | 232.696 | 255.848 | 230.449 |
| Freight only\|2 | Freight only | 2 account | 29 | 2 | 0.069 | 36266.9 | 29148.2 | 0 | 0 | 0 | 0 | 0 | 210.559 | 232.119 | 198.859 |
| Freight only\|3 | Freight only | 3 address | 42 | 4 | 0.0952 | 57077.6 | 45834.3 | 0 | 0 | 17762.1 | 13 | 0 | 229.965 | 253.368 | 225.547 |
| Freight only\|4 | Freight only | 4 shipping | 221 | 93 | 0.4208 | 315104 | 251443 | 0 | 0 | 119531 | 83 | 0 | 248.586 | 273.125 | 246.194 |
| Freight only\|5 | Freight only | 5 payment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Freight only\|6 | Freight only | 6 review | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Freight only\|7 | Freight only | 7 ordered | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Freight and parcel\|1 | Freight and parcel | 1 cart | 48 | 2 | 0.0417 | 69615.5 | 53779.9 | 398.6 | 589.77 | 18993.6 | 13 | 99.65 | 285.601 | 310.772 | 280.763 |

… (33 more rows in the original file)

**Sheet: Carts**

| Cart-level data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ravi's three exports joined on cart number. One row per cart. Columns A to K are from carts.csv; L to R are derived from cart\_sessions.csv and phone\_orders.csv (cart references cleaned to seven digits). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cart | Created | Group | Net 30 | Class | Merchandise | Parcel merch. | Product cost | Shipping charged | Parcel freight | All DC stock (1/0) | Web order (1/0) | Phone order (1/0) | Step it stopped at (7 = ordered) | Started on | Device at furthest step |
| C-1046201 | 2026-09-14 00:12 | GUEST | N | LTL | 1103.06 | 0 | 823 | 0 | 0 | 0 | 0 | 0 | 4 | phone | phone |
| C-1046204 | 2026-09-14 00:45 | TRADE | Y | PARCEL | 67.06 | 67.06 | 44.92 | 14.95 | 7.72 | 0 | 0 | 1 | 1 | phone | desktop |
| C-1046207 | 2026-09-14 03:17 | GUEST | N | PARCEL | 43.64 | 43.64 | 22.58 | 9.95 | 8.65 | 0 | 0 | 0 | 1 | desktop | desktop |
| C-1046215 | 2026-09-14 03:52 | TRADE | Y | PARCEL | 196.68 | 196.68 | 151.52 | 14.95 | 17 | 1 | 0 | 1 | 5 | desktop | desktop |
| C-1046217 | 2026-09-14 04:00 | TRADE | Y | PARCEL | 112.75 | 112.75 | 91.66 | 14.95 | 15.44 | 1 | 0 | 1 | 5 | desktop | desktop |
| C-1046218 | 2026-09-14 04:07 | GUEST | N | LTL | 1537.22 | 0 | 1167.82 | 0 | 0 | 0 | 0 | 0 | 1 | phone | phone |
| C-1046222 | 2026-09-14 05:03 | TRADE | N | PARCEL | 249.13 | 249.13 | 166.26 | 0 | 16.34 | 0 | 1 | 0 | 7 | desktop | desktop |
| C-1046229 | 2026-09-14 05:10 | GUEST | N | PARCEL | 30.84 | 30.84 | 16.16 | 9.95 | 8.34 | 1 | 0 | 0 | 3 | phone | phone |
| C-1046232 | 2026-09-14 06:04 | CARD\_ACCT | N | PARCEL | 126.95 | 126.95 | 79.97 | 14.95 | 9.83 | 1 | 0 | 0 | 1 | phone | phone |
| C-1046234 | 2026-09-14 06:15 | GUEST | N | PARCEL | 215.79 | 215.79 | 110.66 | 0 | 18.03 | 1 | 1 | 0 | 7 | desktop | desktop |
| C-1046241 | 2026-09-14 06:32 | CARD\_ACCT | N | PARCEL | 142.23 | 142.23 | 95.12 | 14.95 | 9.77 | 0 | 1 | 0 | 7 | desktop | desktop |
| C-1046247 | 2026-09-14 06:42 | INSTITUTION | N | PARCEL | 352.43 | 352.43 | 266.06 | 0 | 27.86 | 0 | 0 | 0 | 3 | desktop | desktop |
| C-1046249 | 2026-09-14 07:05 | CARD\_ACCT | N | PARCEL | 102.71 | 102.71 | 63.89 | 14.95 | 9.52 | 0 | 0 | 1 | 4 | phone | desktop |
| C-1046252 | 2026-09-14 07:08 | GUEST | N | PARCEL | 25.08 | 25.08 | 13.26 | 9.95 | 7.35 | 1 | 0 | 0 | 2 | desktop | desktop |
| C-1046255 | 2026-09-14 07:15 | GUEST | N | PARCEL | 308.06 | 308.06 | 201.43 | 0 | 11.94 | 1 | 0 | 0 | 2 | phone | phone |
| C-1046260 | 2026-09-14 07:25 | INSTITUTION | Y | PARCEL | 131.38 | 131.38 | 92.93 | 14.95 | 9.58 | 1 | 0 | 0 | 5 | desktop | desktop |
| C-1046265 | 2026-09-14 07:26 | GUEST | N | PARCEL | 26.62 | 26.62 | 13.07 | 9.95 | 9.78 | 1 | 0 | 0 | 2 | phone | phone |
| C-1046266 | 2026-09-14 07:30 | GUEST | N | PARCEL | 302.95 | 302.95 | 152.44 | 0 | 16.7 | 1 | 0 | 0 | 2 | phone | phone |
| C-1046271 | 2026-09-14 07:41 | GUEST | N | PARCEL | 77.86 | 77.86 | 42.85 | 14.95 | 8.15 | 1 | 0 | 0 | 1 | phone | phone |
| C-1046277 | 2026-09-14 07:50 | CARD\_ACCT | N | PARCEL | 28.56 | 28.56 | 20.73 | 9.95 | 9.49 | 1 | 0 | 0 | 1 | desktop | desktop |
| C-1046284 | 2026-09-14 07:55 | INSTITUTION | Y | PARCEL | 364.81 | 364.81 | 239.92 | 0 | 17.7 | 1 | 0 | 1 | 5 | desktop | desktop |
| C-1046291 | 2026-09-14 07:59 | GUEST | N | PARCEL | 99.01 | 99.01 | 56.39 | 14.95 | 10.51 | 1 | 0 | 0 | 2 | desktop | desktop |
| C-1046292 | 2026-09-14 08:07 | CARD\_ACCT | N | PARCEL | 178.09 | 178.09 | 96.09 | 14.95 | 15.66 | 1 | 0 | 0 | 1 | phone | desktop |
| C-1046297 | 2026-09-14 08:07 | INSTITUTION | Y | PARCEL | 122.73 | 122.73 | 63.76 | 14.95 | 9.08 | 1 | 0 | 1 | 6 | desktop | desktop |
| C-1046302 | 2026-09-14 08:11 | GUEST | N | PARCEL | 75.16 | 75.16 | 48.91 | 14.95 | 8.09 | 1 | 0 | 0 | 1 | desktop | desktop |
| C-1046306 | 2026-09-14 08:14 | GUEST | N | PARCEL | 93.38 | 93.38 | 54.66 | 14.95 | 8.09 | 0 | 1 | 0 | 7 | phone | phone |
| C-1046314 | 2026-09-14 08:18 | CARD\_ACCT | N | PARCEL | 120.85 | 120.85 | 76.75 | 14.95 | 12.45 | 0 | 1 | 0 | 7 | desktop | desktop |
| C-1046322 | 2026-09-14 08:19 | GUEST | N | PARCEL | 53.02 | 53.02 | 29.01 | 14.95 | 7.91 | 1 | 0 | 0 | 1 | phone | phone |
| C-1046330 | 2026-09-14 08:19 | TRADE | Y | PARCEL | 68.38 | 68.38 | 48.94 | 14.95 | 7.47 | 1 | 0 | 0 | 3 | desktop | desktop |
| C-1046335 | 2026-09-14 08:21 | TRADE | Y | PARCEL | 21.96 | 21.96 | 13.19 | 9.95 | 7.35 | 1 | 1 | 0 | 7 | phone | phone |
| C-1046342 | 2026-09-14 08:23 | GUEST | N | PARCEL | 96.63 | 96.63 | 52.77 | 14.95 | 10.38 | 1 | 1 | 0 | 7 | desktop | desktop |
| C-1046346 | 2026-09-14 08:24 | TRADE | Y | PARCEL | 506.88 | 506.88 | 372.48 | 0 | 18.79 | 1 | 1 | 0 | 7 | desktop | desktop |
| C-1046352 | 2026-09-14 08:25 | GUEST | N | PARCEL | 69.52 | 69.52 | 38.12 | 14.95 | 10.08 | 1 | 0 | 0 | 5 | phone | phone |
| C-1046354 | 2026-09-14 08:30 | INSTITUTION | N | PARCEL | 188.14 | 188.14 | 135.56 | 14.95 | 15.16 | 0 | 0 | 1 | 1 | phone | desktop |
| C-1046356 | 2026-09-14 08:32 | GUEST | N | PARCEL | 455.5 | 455.5 | 263.24 | 0 | 25.04 | 1 | 0 | 0 | 2 | desktop | desktop |
| C-1046363 | 2026-09-14 08:36 | CARD\_ACCT | N | PARCEL | 65.93 | 65.93 | 35.1 | 14.95 | 9.49 | 1 | 1 | 0 | 7 | phone | phone |
| C-1046366 | 2026-09-14 08:41 | GUEST | N | PARCEL | 237.54 | 237.54 | 122.91 | 0 | 12.54 | 1 | 0 | 0 | 2 | phone | phone |
| C-1046367 | 2026-09-14 08:52 | INSTITUTION | N | PARCEL | 228.52 | 228.52 | 130.73 | 0 | 13.8 | 0 | 0 | 1 | 6 | desktop | desktop |
| C-1046368 | 2026-09-14 08:53 | GUEST | N | PARCEL | 55.85 | 55.85 | 28.88 | 14.95 | 9.64 | 1 | 1 | 0 | 7 | desktop | desktop |
| C-1046376 | 2026-09-14 08:54 | INSTITUTION | N | LTL | 935.86 | 0 | 733.23 | 0 | 0 | 0 | 0 | 0 | 4 | phone | phone |
| C-1046382 | 2026-09-14 08:58 | GUEST | N | PARCEL | 37.81 | 37.81 | 19.43 | 9.95 | 11.1 | 1 | 0 | 0 | 1 | desktop | desktop |
| C-1046386 | 2026-09-14 09:01 | GUEST | N | PARCEL | 59.74 | 59.74 | 30.82 | 14.95 | 9.78 | 1 | 0 | 1 | 2 | phone | phone |
| C-1046387 | 2026-09-14 09:01 | GUEST | N | PARCEL | 63.47 | 63.47 | 30.34 | 14.95 | 7.72 | 1 | 1 | 0 | 7 | desktop | desktop |
| C-1046395 | 2026-09-14 09:10 | TRADE | Y | PARCEL | 200.72 | 200.72 | 123.69 | 0 | 11.94 | 1 | 0 | 1 | 5 | desktop | desktop |
| C-1046397 | 2026-09-14 09:11 | GUEST | N | MIXED | 1423.35 | 47.24 | 1105.3 | 9.95 | 9.49 | 0 | 0 | 0 | 4 | phone | phone |
| C-1046403 | 2026-09-14 09:12 | CARD\_ACCT | N | PARCEL | 67.63 | 67.63 | 44.71 | 14.95 | 12.9 | 1 | 0 | 0 | 5 | desktop | desktop |
| C-1046411 | 2026-09-14 09:12 | TRADE | Y | PARCEL | 79.95 | 79.95 | 57.35 | 14.95 | 9.56 | 1 | 0 | 1 | 5 | desktop | desktop |
| C-1046419 | 2026-09-14 09:12 | CARD\_ACCT | N | PARCEL | 25.01 | 25.01 | 16.44 | 9.95 | 10.56 | 1 | 0 | 0 | 4 | phone | desktop |
| C-1046426 | 2026-09-14 09:14 | GUEST | N | PARCEL | 118.68 | 118.68 | 64.99 | 14.95 | 14.7 | 1 | 0 | 0 | 1 | phone | phone |
| C-1046427 | 2026-09-14 09:16 | TRADE | Y | PARCEL | 273.41 | 273.41 | 190.52 | 0 | 14.54 | 1 | 0 | 1 | 5 | phone | phone |
| C-1046430 | 2026-09-14 09:17 | GUEST | N | PARCEL | 329.48 | 329.48 | 191.12 | 0 | 15.22 | 1 | 0 | 0 | 3 | phone | phone |
| C-1046435 | 2026-09-14 09:20 | GUEST | N | PARCEL | 192.13 | 192.13 | 104.8 | 14.95 | 14.4 | 1 | 1 | 0 | 7 | desktop | desktop |
| C-1046442 | 2026-09-14 09:22 | TRADE | Y | PARCEL | 159.41 | 159.41 | 120.17 | 14.95 | 17.49 | 0 | 0 | 1 | 5 | desktop | desktop |
| C-1046450 | 2026-09-14 09:22 | CARD\_ACCT | N | PARCEL | 154.7 | 154.7 | 90.1 | 14.95 | 12.61 | 0 | 1 | 0 | 7 | phone | phone |
| C-1046454 | 2026-09-14 09:27 | GUEST | N | PARCEL | 83.64 | 83.64 | 45.82 | 14.95 | 10.01 | 1 | 0 | 0 | 1 | desktop | desktop |
| C-1046457 | 2026-09-14 09:27 | GUEST | N | PARCEL | 81.85 | 81.85 | 38.67 | 14.95 | 10.68 | 1 | 0 | 0 | 1 | phone | phone |
| C-1046459 | 2026-09-14 09:30 | GUEST | N | PARCEL | 288.73 | 288.73 | 166.31 | 0 | 14.1 | 1 | 0 | 0 | 1 | desktop | desktop |

… (13,943 more rows and more columns in the original file)
