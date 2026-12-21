# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Hedge\_Policy\_CM-04\_extract.docx

[Open the file](inputs/Hedge_Policy_CM-04_extract.docx) · Word document, 39 KB

#### Secondary Marketing Hedge Policy

Extract: Section 4.3, The hedged position, and Section 7, New hedging instruments

##### 4.3 The hedged position

**(a)** The Company hedges 30-year fixed-rate loans committed or to be sold on a mandatory basis. Loans locked for best-efforts delivery carry no price risk to the Company once the investor lock is taken and are not hedged.

**(b)** Locked loans are counted at loan amount times the pull-through factor for their stage and purpose. Closed loans not yet sold are counted in full.

**(c)** The pull-through-weighted amount in (b) is called hedged par in this policy.

##### 7.1 When this section applies

No instrument may be used to hedge the pipeline until the Hedge Committee has approved it under this section. Approval is sought by an evaluation paper from Capital Markets Analytics.

##### 7.2 Measurement

**(a)** Price changes are measured over five business days. Overlapping windows may be used. All settlement history since the instrument was launched is included.

**(b)** For a futures contract, each window uses the contract month with the nearest last trading day that is at least 21 calendar days after the first day of the window. Both prices in a window come from that one contract month.

**(c)** The hedge ratio is the slope of an ordinary least squares regression, with intercept, of the change in value of the hedged item on the change in price of the instrument. Residual risk is the standard deviation of the regression residuals, per 100 of hedged par.

**(d)** The instrument in present use is measured in the same way over the same windows.

**(e)** If the instrument has less than twelve months of settlement history, the paper also reports the same regression on its settlement index over the whole of the desk's price history, beside the instrument in present use. This is for information and is not a test.

##### 7.3 Tests

| **Test**             | **Measure**                                                                                                                                                                                                                                                                                                                                                                                                                                            | **Standard**                                                                                                               |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **A. Effectiveness** | R-squared of the regression in 7.2(c).                                                                                                                                                                                                                                                                                                                                                                                                                 | At least 0.80                                                                                                              |
| **B. Improvement**   | Reduction in residual risk against the instrument in present use, each at its own hedge ratio. If the new instrument is proposed for only part of the hedge, the test is also made on the combined hedge at the proposed size, with the present instrument refitted to what remains.                                                                                                                                                                   | At least 15%                                                                                                               |
| **C. Liquidity**     | Proposed position against (i) open interest and (ii) daily volume, each summed over all listed months and averaged over the latest 20 business days.                                                                                                                                                                                                                                                                                                   | \(i\) No more than 10% of open interest. (ii) Able to be closed in five business days at no more than 20% of daily volume. |
| **D. Cost**          | Cost of the hedge per 100 of hedged par, at the hedge ratio in 7.2(c), compared with the instrument in present use. Cost is the full bid-offer width for entry and exit together, half the calendar-spread or dollar-roll width for one roll, and all fees. Futures widths are the average closing width over the latest 20 business days in the contract month given by 7.2(b). Carry and drop are left out because they are already in lock pricing. | No more than 0.025 above the instrument in present use                                                                     |
| **E. Cash**          | Initial margin, plus the cash that would be called in the worst five-business-day adverse move observed under 7.2, on the proposed position.                                                                                                                                                                                                                                                                                                           | No more than \$1,000,000                                                                                                   |

##### 7.4 Decision

**(a)** Approve: all tests are met with the instrument as the whole hedge.

**(b)** Approve with limits: tests A, B and D are met, and tests C and E are met up to a stated maximum position. The approval states that maximum, the review date and what would allow it to be raised.

**(c)** Defer: the evidence is not sufficient. The paper states what is awaited.

**(d)** Decline.

##### 7.5 The evaluation paper

**(a)** The paper is a Word document of no more than four pages. It opens with the recommendation. It explains what the instrument is and how it would protect the pipeline, gives the result of each test, sets out the position and the trades that would follow at the current pipeline, and states the risks that remain and what must be in place before the first trade.

**(b)** The supporting workbook is filed with the paper. Figures in the paper must be traceable to it.

## JMR\_clearing\_terms\_and\_TBA\_costs.eml

[Open the file](inputs/JMR_clearing_terms_and_TBA_costs.eml) · email, 2 KB

```
From: Noah Peterson <noah.peterson@alvaradocanyonmtg.com>
To: Keith Jensen <keith.jensen@alvaradocanyonmtg.com>
Cc: Anita Webb <anita.webb@alvaradocanyonmtg.com>
Date: Thu, 06 Aug 2026 14:22:08 -0700
Subject: JMR: clearing terms from Harborline and our TBA costs

Keith,

Harborline Clearing came back this morning. Terms for JMR, all per contract:

  Commission              $1.10 per side
  LFX exchange/clearing   $0.75 per side
  NFA and other           $0.07 per side
  All in                  $1.92 per side

  Initial margin          $940
  Maintenance margin      $855

A calendar spread counts as two sides. They would treat us as a hedger and are not asking for anything over the exchange margin. Variation is called each morning and the wire has to be out by 8:30 a.m. PT, same day. Margin must be cash or T-bills.

The broker says the JMR calendar spread is usually two ticks wide (0.0050) in the first three months. Outrights are in the settlement file. He would not work more than 50 lots at a time in the screen market.

For comparison, what we pay on the TBA side:

  UMBS 5.5s outright      1/32 bid to offer in our size
  Dollar roll             1/4 of a 32nd bid to offer
  Fees                    none worth counting

On timing, we hold a jumbo hedge for about 38 days from lock to sale, so assume one roll in either instrument.

We have no futures account today. Harborline needs a board resolution, the customer agreement and the hedge exemption letter, and quotes three to four weeks from a complete package. The risk system vendor can load JMR with their September 12 release. Until then it would be on a spreadsheet.

Anita, copying you because of the same-day wire.

Noah

Noah Peterson
Senior Trader, Capital Markets
Alvarado Canyon Mortgage Company
San Diego, CA
```

## Jumbo\_pipeline\_2026-08-07.xlsx

[Open the file](inputs/Jumbo_pipeline_2026-08-07.xlsx) · Excel workbook, 13 KB

**Sheet: Pipeline**

| Alvarado Canyon Mortgage Company |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jumbo pipeline and warehouse, close of business 08/07/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: LOS lock report SM-14, run 08/07/2026 5:31 p.m. PT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loan no. | Product | Purpose | City | State | Loan amount (\$) | Note rate (%) | FICO | LTV (%) | Lock date | Lock term (days) | Lock expires | Stage | Funded | Delivery | Comment |
| 26051197 | J15F | Refinance | Scottsdale | AZ | 1322000 | 5.5 | 741 | 72.4 | 2026-06-15 | 45 | 2026-07-30 | Closed - unsold | 2026-07-22 | Best efforts |   |
| 26051230 | J30F | Purchase | Bellevue | WA | 1397500 | 6.125 | 743 | 60 | 2026-06-18 | 45 | 2026-08-03 | Closed - unsold | 2026-07-31 | Mandatory |   |
| 26051241 | J76A | Refinance | Scottsdale | AZ | 1082000 | 5.875 | 790 | 78.1 | 2026-06-22 | 45 | 2026-08-06 | Closed - unsold | 2026-08-04 | Best efforts |   |
| 26051249 | J30F | Purchase | Encinitas | CA | 1399000 | 6.125 | 716 | 80 | 2026-06-24 | 45 | 2026-08-10 | Closed - unsold | 2026-07-28 | Mandatory |   |
| 26051264 | J30F | Refinance | Phoenix | AZ | 993000 | 6.25 | 804 | 80 | 2026-06-25 | 45 | 2026-08-10 | Closed - unsold | 2026-08-07 | Mandatory |   |
| 26051296 | J30F | Purchase | Temecula | CA | 1148000 | 6 | 780 | 60 | 2026-06-25 | 45 | 2026-08-13 | Clear to close |   | Best efforts | Lock extended 4 days |
| 26051301 | J30F | Purchase | San Diego | CA | 1630500 | 6.125 | 723 | 80 | 2026-06-26 | 45 | 2026-08-10 | Closed - unsold | 2026-07-24 | Best efforts |   |
| 26051326 | J30F | Purchase | Phoenix | AZ | 1115000 | 6.125 | 763 | 72.4 | 2026-06-26 | 45 | 2026-08-10 | Closed - unsold | 2026-07-31 | Mandatory |   |
| 26051343 | J30F | Purchase | Irvine | CA | 2190500 | 5.875 | 723 | 78.1 | 2026-06-29 | 60 | 2026-08-28 | Closed - unsold | 2026-08-03 | Mandatory |   |
| 26051357 | J30F | Purchase | San Diego | CA | 1453500 | 5.875 | 780 | 75 | 2026-06-29 | 60 | 2026-08-28 | Closed - unsold | 2026-07-30 | Mandatory |   |
| 26051381 | J30F | Purchase | Phoenix | AZ | 2217000 | 6.125 | 773 | 70 | 2026-06-29 | 45 | 2026-08-13 | Closed - unsold | 2026-08-03 | Mandatory |   |
| 26051420 | J30F | Purchase | Scottsdale | AZ | 1478000 | 6 | 782 | 67.9 | 2026-06-30 | 45 | 2026-08-14 | Clear to close |   | Mandatory |   |
| 26051425 | J30F | Purchase | Carlsbad | CA | 1536000 | 6 | 749 | 70 | 2026-07-01 | 45 | 2026-08-17 | Clear to close |   | Mandatory |   |
| 26051450 | J30F | Refinance | Boulder | CO | 1196000 | 6.125 | 800 | 75 | 2026-07-01 | 60 | 2026-08-31 | Closed - unsold | 2026-07-29 | Mandatory |   |
| 26051473 | J30F | Purchase | Irvine | CA | 1604000 | 5.875 | 755 | 80 | 2026-07-02 | 60 | 2026-08-31 | Closed - unsold | 2026-08-06 | Mandatory |   |
| 26051488 | J30F | Purchase | Newport Beach | CA | 1739500 | 6 | 739 | 60 | 2026-07-02 | 45 | 2026-08-17 | Closed - unsold | 2026-08-06 | Mandatory |   |
| 26051500 | J30F | Purchase | Scottsdale | AZ | 1667500 | 6 | 755 | 80 | 2026-07-02 | 45 | 2026-08-17 | Clear to close |   | Mandatory |   |
| 26051519 | J30F | Refinance | Pasadena | CA | 2704000 | 6 | 716 | 78.1 | 2026-07-06 | 30 | 2026-08-19 | Clear to close |   | Mandatory | Lock extended 14 days |
| 26051529 | J30F | Purchase | San Diego | CA | 2105500 | 6 | 804 | 67.9 | 2026-07-07 | 45 | 2026-08-21 | Conditional approval |   | Best efforts |   |
| 26051569 | J30F | Purchase | San Diego | CA | 1873500 | 6 | 755 | 65 | 2026-07-07 | 30 | 2026-08-12 | Conditional approval |   | Mandatory | Lock extended 6 days |
| 26051573 | J30F | Purchase | Encinitas | CA | 1425000 | 5.875 | 744 | 55.3 | 2026-07-09 | 60 | 2026-09-07 | Clear to close |   | Mandatory |   |
| 26051595 | J15F | Refinance | Chula Vista | CA | 1915000 | 5.375 | 751 | 80 | 2026-07-09 | 45 | 2026-08-24 | Conditional approval |   | Best efforts |   |
| 26051603 | J76A | Refinance | Boulder | CO | 2609000 | 5.5 | 787 | 65 | 2026-07-09 | 45 | 2026-08-24 | Closed - unsold | 2026-08-05 | Best efforts |   |
| 26051643 | J15F | Purchase | Scottsdale | AZ | 1691000 | 5.375 | 806 | 70 | 2026-07-10 | 60 | 2026-09-08 | Conditional approval |   | Best efforts |   |
| 26051650 | J30F | Refinance | Pasadena | CA | 1555000 | 5.875 | 766 | 75 | 2026-07-14 | 45 | 2026-08-28 | Conditional approval |   | Mandatory |   |
| 26051662 | J15F | Purchase | Scottsdale | AZ | 914000 | 5.5 | 797 | 80 | 2026-07-14 | 45 | 2026-08-28 | Conditional approval |   | Best efforts |   |
| 26051672 | J30F | Refinance | Poway | CA | 1510000 | 6.125 | 742 | 55.3 | 2026-07-14 | 30 | 2026-08-13 | Clear to close |   | Mandatory |   |
| 26051684 | J30F | Purchase | Scottsdale | AZ | 1300500 | 6.25 | 730 | 55.3 | 2026-07-15 | 60 | 2026-09-14 | Clear to close |   | Mandatory |   |
| 26051692 | J30F | Refinance | Scottsdale | AZ | 1393000 | 6 | 733 | 70 | 2026-07-15 | 60 | 2026-09-14 | Processing |   | Mandatory |   |
| 26051695 | J30F | Purchase | Bellevue | WA | 1835500 | 6.25 | 803 | 60 | 2026-07-16 | 60 | 2026-09-14 | Clear to close |   | Best efforts |   |
| 26051730 | J30F | Refinance | Poway | CA | 1344000 | 6 | 765 | 80 | 2026-07-16 | 45 | 2026-08-31 | Clear to close |   | Best efforts |   |
| 26051769 | J30F | Refinance | Poway | CA | 1526000 | 6.125 | 751 | 55.3 | 2026-07-16 | 45 | 2026-08-31 | Clear to close |   | Mandatory |   |
| 26051779 | J30F | Purchase | San Diego | CA | 1924000 | 6.25 | 795 | 70 | 2026-07-16 | 45 | 2026-08-31 | Clear to close |   | Mandatory |   |
| 26051794 | J30F | Purchase | San Diego | CA | 1179000 | 6.25 | 786 | 55.3 | 2026-07-20 | 45 | 2026-09-03 | Conditional approval |   | Mandatory |   |
| 26051831 | J30F | Purchase | San Diego | CA | 2303500 | 6.5 | 744 | 70 | 2026-07-20 | 45 | 2026-09-03 | Processing |   | Mandatory |   |
| 26051865 | J30F | Refinance | San Diego | CA | 1338000 | 6.125 | 746 | 55.3 | 2026-07-21 | 60 | 2026-09-21 | Clear to close |   | Mandatory |   |
| 26051878 | J30F | Refinance | Phoenix | AZ | 1496000 | 6.25 | 731 | 60 | 2026-07-21 | 30 | 2026-08-20 | Processing |   | Mandatory |   |
| 26051918 | J30F | Purchase | San Diego | CA | 1510000 | 6.125 | 793 | 60 | 2026-07-21 | 45 | 2026-09-04 | Processing |   | Mandatory |   |
| 26051925 | J30F | Purchase | Scottsdale | AZ | 1114500 | 6.25 | 791 | 75 | 2026-07-21 | 60 | 2026-09-21 | Conditional approval |   | Mandatory |   |
| 26051955 | J30F | Purchase | San Diego | CA | 1575500 | 6.25 | 795 | 80 | 2026-07-21 | 30 | 2026-08-20 | Conditional approval |   | Best efforts |   |
| 26051990 | J30F | Refinance | San Diego | CA | 1711000 | 6.375 | 718 | 72.4 | 2026-07-23 | 60 | 2026-09-21 | Clear to close |   | Mandatory |   |
| 26052021 | J30F | Purchase | San Diego | CA | 1216500 | 6.125 | 762 | 72.4 | 2026-07-27 | 45 | 2026-09-10 | Conditional approval |   | Mandatory |   |
| 26052060 | J30F | Refinance | San Diego | CA | 1402000 | 6.375 | 753 | 80 | 2026-07-28 | 30 | 2026-08-27 | Processing |   | Mandatory |   |
| 26052099 | J30F | Purchase | Phoenix | AZ | 901000 | 6.25 | 725 | 65 | 2026-07-28 | 45 | 2026-09-11 | Processing |   | Mandatory |   |
| 26052130 | J76A | Purchase | San Diego | CA | 1222000 | 5.875 | 785 | 70 | 2026-07-29 | 45 | 2026-09-14 | Processing |   | Best efforts |   |
| 26052137 | J30F | Refinance | Encinitas | CA | 1448000 | 6.25 | 791 | 72.4 | 2026-07-29 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052150 | J15F | Refinance | Carlsbad | CA | 1445000 | 5.625 | 719 | 75 | 2026-07-30 | 30 | 2026-08-31 | Conditional approval |   | Best efforts |   |
| 26052163 | J30F | Refinance | San Diego | CA | 1409000 | 6.375 | 790 | 60 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052185 | J30F | Purchase | Pasadena | CA | 1675500 | 6.25 | 770 | 65 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052195 | J30F | Refinance | Pasadena | CA | 1924000 | 6.25 | 769 | 75 | 2026-07-31 | 30 | 2026-08-31 | Conditional approval |   | Mandatory |   |
| 26052230 | J76A | Purchase | Temecula | CA | 1578500 | 5.875 | 760 | 80 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Best efforts |   |
| 26052243 | J30F | Purchase | Pasadena | CA | 2650000 | 6.25 | 738 | 70 | 2026-07-31 | 45 | 2026-09-14 | Processing |   | Mandatory |   |
| 26052275 | J30F | Purchase | Pasadena | CA | 1645000 | 6.25 | 785 | 72.4 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |
| 26052283 | J30F | Purchase | Irvine | CA | 1567500 | 6.375 | 721 | 80 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |
| 26052289 | J30F | Purchase | Encinitas | CA | 1599000 | 6.25 | 715 | 67.9 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |
| 26052325 | J30F | Purchase | Chula Vista | CA | 1833000 | 6.375 | 717 | 60 | 2026-08-03 | 45 | 2026-09-17 | Processing |   | Mandatory |   |

… (11 more rows in the original file)

**Sheet: Pull-through**

| Pull-through factors, jumbo, effective 07/01/2026 |   |   |
|---|---|---|
| Stage | Purchase | Refinance |
| Processing | 0.82 | 0.66 |
| Conditional approval | 0.9 | 0.8 |
| Clear to close | 0.97 | 0.93 |
| Closed - unsold | 1 | 1 |
| Trailing twelve months of locks. Reviewed quarterly by Capital Markets Analytics. |   |   |

**Sheet: Hedge position**

| Open jumbo hedge positions, close of business 08/07/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Trade date | Side | Instrument | Settlement | Face (\$) | Trade price | Ticket |
| 2026-07-14 | Sell | UMBS 30 5.5 | Sep 2026 | 30000000 | 101.609 | TB-2207 |
| 2026-07-23 | Sell | UMBS 30 5.5 | Sep 2026 | 25000000 | 101.266 | TB-2231 |
| 2026-07-31 | Sell | UMBS 30 5.5 | Sep 2026 | 17000000 | 101.047 | TB-2249 |
| 2026-08-05 | Buy | UMBS 30 5.5 | Sep 2026 | 3000000 | 100.891 | TB-2256 |
| Net short |   |   |   | 69000000 |   |   |
| No jumbo hedges are held in any other instrument. |   |   |   |   |   |   |

## Jumbo\_price\_history.xlsx

[Open the file](inputs/Jumbo_price_history.xlsx) · Excel workbook, 22 KB

**Sheet: History**

| Date | 10-yr Treasury yield (%) | Conforming 30-yr lock rate (%) | LMJ30 jumbo index (%) | UMBS 30 5.5 TBA, 45-day (price) | Jumbo 30 takeout composite, 45-day (price) |
|---|---|---|---|---|---|
| 2025-01-02 | 4.57 | 6.546 | 6.662 | 99.2812 | 99.111 |
| 2025-01-03 | 4.55 | 6.553 | 6.672 | 99.2344 | 99.017 |
| 2025-01-06 | 4.556 | 6.556 | 6.665 | 99.25 | 99.184 |
| 2025-01-07 | 4.602 | 6.571 | 6.64 | 99.0781 | 99.382 |
| 2025-01-08 | 4.652 | 6.63 | 6.68 | 98.6562 | 98.95 |
| 2025-01-09 | 4.666 | 6.689 | 6.765 | 98.4375 | 98.455 |
| 2025-01-10 | 4.708 | 6.745 | 6.81 | 98.0625 | 98.102 |
| 2025-01-13 | 4.713 | 6.776 | 6.843 | 97.9531 | 97.953 |
| 2025-01-14 | 4.78 | 6.812 | 6.883 | 97.7031 | 97.936 |
| 2025-01-15 | 4.617 | 6.72 | 6.763 | 98.7188 | 99.16 |
| 2025-01-16 | 4.66 | 6.687 | 6.69 | 98.3906 | 98.794 |
| 2025-01-17 | 4.629 | 6.676 | 6.66 | 98.6875 | 99.374 |
| 2025-01-21 | 4.569 | 6.631 | 6.571 | 99.0312 | 99.663 |
| 2025-01-22 | 4.476 | 6.55 | 6.473 | 99.4688 | 100.463 |
| 2025-01-23 | 4.425 | 6.47 | 6.426 | 99.7812 | 100.389 |
| 2025-01-24 | 4.316 | 6.387 | 6.365 | 100.281 | 100.958 |
| 2025-01-27 | 4.323 | 6.357 | 6.333 | 100.203 | 100.997 |
| 2025-01-28 | 4.329 | 6.361 | 6.316 | 100.188 | 101.135 |
| 2025-01-29 | 4.275 | 6.349 | 6.286 | 100.328 | 101.145 |
| 2025-01-30 | 4.307 | 6.345 | 6.29 | 100.172 | 101.182 |
| 2025-01-31 | 4.324 | 6.367 | 6.298 | 100.172 | 100.932 |
| 2025-02-03 | 4.331 | 6.376 | 6.332 | 100.141 | 100.841 |
| 2025-02-04 | 4.184 | 6.28 | 6.249 | 100.891 | 101.793 |
| 2025-02-05 | 4.15 | 6.208 | 6.172 | 100.859 | 101.714 |
| 2025-02-06 | 4.215 | 6.239 | 6.206 | 100.656 | 101.332 |
| 2025-02-07 | 4.144 | 6.222 | 6.187 | 100.969 | 101.678 |
| 2025-02-10 | 4.202 | 6.231 | 6.238 | 100.75 | 101.245 |
| 2025-02-11 | 4.232 | 6.267 | 6.297 | 100.578 | 101.178 |
| 2025-02-12 | 4.247 | 6.286 | 6.334 | 100.609 | 100.715 |
| 2025-02-13 | 4.269 | 6.306 | 6.383 | 100.422 | 100.647 |
| 2025-02-14 | 4.198 | 6.278 | 6.377 | 100.656 | 100.763 |
| 2025-02-18 | 4.186 | 6.24 | 6.364 | 100.781 | 100.864 |
| 2025-02-19 | 4.234 | 6.267 | 6.389 | 100.531 | 100.528 |
| 2025-02-20 | 4.284 | 6.319 | 6.466 | 100.281 | 99.89 |
| 2025-02-21 | 4.263 | 6.328 | 6.482 | 100.375 | 100.253 |
| 2025-02-24 | 4.336 | 6.368 | 6.501 | 100.047 | 99.844 |
| 2025-02-25 | 4.292 | 6.378 | 6.487 | 100.234 | 100.219 |
| 2025-02-26 | 4.333 | 6.387 | 6.504 | 99.9219 | 99.95 |
| 2025-02-27 | 4.224 | 6.349 | 6.47 | 100.516 | 100.433 |
| 2025-02-28 | 4.116 | 6.209 | 6.335 | 101.156 | 101.059 |
| 2025-03-03 | 4.16 | 6.173 | 6.268 | 101.031 | 101.145 |
| 2025-03-04 | 4.298 | 6.273 | 6.364 | 100.453 | 100.461 |
| 2025-03-05 | 4.278 | 6.304 | 6.433 | 100.516 | 100.443 |
| 2025-03-06 | 4.302 | 6.309 | 6.432 | 100.406 | 100.292 |
| 2025-03-07 | 4.268 | 6.285 | 6.418 | 100.578 | 100.501 |
| 2025-03-10 | 4.36 | 6.334 | 6.449 | 100.141 | 100.222 |
| 2025-03-11 | 4.312 | 6.353 | 6.473 | 100.281 | 100.326 |
| 2025-03-12 | 4.274 | 6.31 | 6.445 | 100.547 | 100.274 |
| 2025-03-13 | 4.156 | 6.202 | 6.357 | 101.188 | 101.139 |
| 2025-03-14 | 4.111 | 6.122 | 6.247 | 101.344 | 101.67 |
| 2025-03-17 | 4.155 | 6.112 | 6.219 | 101.312 | 101.456 |
| 2025-03-18 | 4.131 | 6.106 | 6.217 | 101.359 | 101.572 |
| 2025-03-19 | 4.192 | 6.136 | 6.241 | 101.062 | 101.336 |
| 2025-03-20 | 4.07 | 6.084 | 6.221 | 101.75 | 101.803 |
| 2025-03-21 | 4.069 | 6.028 | 6.169 | 101.641 | 101.578 |
| 2025-03-24 | 4.121 | 6.061 | 6.217 | 101.453 | 101.525 |
| 2025-03-25 | 4.087 | 6.064 | 6.233 | 101.562 | 101.347 |
| 2025-03-26 | 3.937 | 5.955 | 6.14 | 102.219 | 102.164 |
| 2025-03-27 | 3.894 | 5.867 | 6.041 | 102.406 | 102.509 |

… (340 more rows in the original file)

**Sheet: Notes**

| Series | Definition |
|---|---|
| 10-yr Treasury yield | Constant maturity, 3:00 p.m. ET. |
| Conforming 30-yr lock rate | LockMetrics conforming 30-year fixed index, published 8:00 a.m. ET next business day, shown here against the date it describes. |
| LMJ30 jumbo index | LockMetrics Jumbo 30-Year Fixed Index. Same timing as above. This is the settlement index for the LFX JMR contract. |
| UMBS 30 5.5 TBA, 45-day | Desk mid price at 3:00 p.m. ET, in decimals (nearest 1/64). Interpolated between the two settlement months either side of 45 days forward, so the series has no break at the monthly roll. |
| Jumbo 30 takeout composite | Average of mandatory, servicing-released bids from our three jumbo takeout investors for a 30-year fixed jumbo at a 6.375% note rate, 760 FICO, 70% LTV, delivery in 45 days. Price per 100 of par. Marked at 3:00 p.m. ET. |
| Use of the composite | The desk marks all J30F loans off this composite plus loan-level adjustments. The adjustments do not move from day to day, so changes in the composite are taken as changes in the value of the pipeline per 100 of par. |
| Calendar | SIFMA full-close holidays omitted. LFX keeps the same calendar for JMR. |
| Maintained by | K. Jensen, Capital Markets Analytics. Last refreshed 08/07/2026 after the close. |

## LFX\_JMR\_daily\_settlements.csv

[Open the file](inputs/LFX_JMR_daily_settlements.csv) · CSV table, 49 KB

| TradeDate | Contract | LastTradeDate | Settle | ClosingBid | ClosingAsk | Volume | OpenInterest |
|---|---|---|---|---|---|---|---|
| 2026-01-12 | JMRG26 | 2026-02-18 | 93.6350 | 93.6300 | 93.6400 | 14 | 8 |
| 2026-01-12 | JMRH26 | 2026-03-18 | 93.6325 | 93.6275 | 93.6400 | 6 | 4 |
| 2026-01-12 | JMRJ26 | 2026-04-15 | 93.6175 | 93.6075 | 93.6275 | 2 | 1 |
| 2026-01-12 | JMRK26 | 2026-05-20 | 93.6150 | 93.6075 | 93.6225 | 2 | 1 |
| 2026-01-12 | JMRM26 | 2026-06-17 | 93.6050 | 93.5950 | 93.6150 | 0 | 0 |
| 2026-01-12 | JMRN26 | 2026-07-15 | 93.6075 | 93.5975 | 93.6150 | 0 | 0 |
| 2026-01-13 | JMRG26 | 2026-02-18 | 93.6225 | 93.6150 | 93.6325 | 13 | 16 |
| 2026-01-13 | JMRH26 | 2026-03-18 | 93.6100 | 93.6050 | 93.6175 | 7 | 8 |
| 2026-01-13 | JMRJ26 | 2026-04-15 | 93.5975 | 93.5900 | 93.6025 | 4 | 3 |
| 2026-01-13 | JMRK26 | 2026-05-20 | 93.6050 | 93.5975 | 93.6125 | 0 | 1 |
| 2026-01-13 | JMRM26 | 2026-06-17 | 93.5800 |   |   | 2 | 1 |
| 2026-01-13 | JMRN26 | 2026-07-15 | 93.5750 | 93.5650 | 93.5825 | 2 | 1 |
| 2026-01-14 | JMRG26 | 2026-02-18 | 93.8300 | 93.8225 | 93.8375 | 12 | 24 |
| 2026-01-14 | JMRH26 | 2026-03-18 | 93.8275 | 93.8225 | 93.8350 | 8 | 13 |
| 2026-01-14 | JMRJ26 | 2026-04-15 | 93.8125 | 93.8050 | 93.8200 | 2 | 4 |
| 2026-01-14 | JMRK26 | 2026-05-20 | 93.7950 |   |   | 2 | 2 |
| 2026-01-14 | JMRM26 | 2026-06-17 | 93.7975 | 93.7875 | 93.8075 | 0 | 1 |
| 2026-01-14 | JMRN26 | 2026-07-15 | 93.7825 | 93.7725 | 93.7900 | 0 | 1 |
| 2026-01-15 | JMRG26 | 2026-02-18 | 93.8350 | 93.8275 | 93.8450 | 12 | 31 |
| 2026-01-15 | JMRH26 | 2026-03-18 | 93.8275 | 93.8200 | 93.8350 | 9 | 18 |
| 2026-01-15 | JMRJ26 | 2026-04-15 | 93.8200 | 93.8125 | 93.8250 | 4 | 6 |
| 2026-01-15 | JMRK26 | 2026-05-20 | 93.8075 |   |   | 0 | 2 |
| 2026-01-15 | JMRM26 | 2026-06-17 | 93.7975 | 93.7875 | 93.8100 | 2 | 2 |
| 2026-01-15 | JMRN26 | 2026-07-15 | 93.7850 |   |   | 0 | 1 |
| 2026-01-16 | JMRG26 | 2026-02-18 | 93.8000 | 93.7925 | 93.8075 | 11 | 38 |
| 2026-01-16 | JMRH26 | 2026-03-18 | 93.7950 | 93.7875 | 93.8000 | 7 | 23 |
| 2026-01-16 | JMRJ26 | 2026-04-15 | 93.7900 | 93.7825 | 93.7950 | 2 | 7 |
| 2026-01-16 | JMRK26 | 2026-05-20 | 93.7825 | 93.7775 | 93.7900 | 2 | 3 |
| 2026-01-16 | JMRM26 | 2026-06-17 | 93.7750 |   |   | 0 | 2 |
| 2026-01-16 | JMRN26 | 2026-07-15 | 93.7700 | 93.7625 | 93.7800 | 0 | 1 |
| 2026-01-20 | JMRG26 | 2026-02-18 | 93.7700 | 93.7625 | 93.7775 | 7 | 41 |
| 2026-01-20 | JMRH26 | 2026-03-18 | 93.7575 | 93.7500 | 93.7650 | 15 | 32 |
| 2026-01-20 | JMRJ26 | 2026-04-15 | 93.7575 | 93.7475 | 93.7675 | 4 | 9 |
| 2026-01-20 | JMRK26 | 2026-05-20 | 93.7450 | 93.7375 | 93.7525 | 1 | 3 |
| 2026-01-20 | JMRM26 | 2026-06-17 | 93.7325 |   |   | 2 | 3 |
| 2026-01-20 | JMRN26 | 2026-07-15 | 93.7350 | 93.7225 | 93.7450 | 2 | 2 |
| 2026-01-21 | JMRG26 | 2026-02-18 | 93.8775 | 93.8700 | 93.8850 | 6 | 46 |
| 2026-01-21 | JMRH26 | 2026-03-18 | 93.8725 | 93.8650 | 93.8775 | 10 | 38 |
| 2026-01-21 | JMRJ26 | 2026-04-15 | 93.8625 |   |   | 4 | 11 |
| 2026-01-21 | JMRK26 | 2026-05-20 | 93.8400 |   |   | 2 | 4 |
| 2026-01-21 | JMRM26 | 2026-06-17 | 93.8325 |   |   | 0 | 3 |
| 2026-01-21 | JMRN26 | 2026-07-15 | 93.8350 |   |   | 0 | 2 |
| 2026-01-22 | JMRG26 | 2026-02-18 | 93.7950 | 93.7900 | 93.8000 | 10 | 52 |
| 2026-01-22 | JMRH26 | 2026-03-18 | 93.7925 | 93.7875 | 93.8000 | 11 | 44 |
| 2026-01-22 | JMRJ26 | 2026-04-15 | 93.7950 |   |   | 3 | 13 |
| 2026-01-22 | JMRK26 | 2026-05-20 | 93.7875 |   |   | 2 | 5 |
| 2026-01-22 | JMRM26 | 2026-06-17 | 93.7775 | 93.7675 | 93.7875 | 2 | 4 |
| 2026-01-22 | JMRN26 | 2026-07-15 | 93.7725 |   |   | 0 | 2 |
| 2026-01-23 | JMRG26 | 2026-02-18 | 93.7525 | 93.7450 | 93.7600 | 10 | 56 |
| 2026-01-23 | JMRH26 | 2026-03-18 | 93.7475 | 93.7400 | 93.7550 | 13 | 53 |
| 2026-01-23 | JMRJ26 | 2026-04-15 | 93.7375 |   |   | 3 | 15 |
| 2026-01-23 | JMRK26 | 2026-05-20 | 93.7250 |   |   | 0 | 5 |
| 2026-01-23 | JMRM26 | 2026-06-17 | 93.7200 |   |   | 0 | 4 |
| 2026-01-23 | JMRN26 | 2026-07-15 | 93.7125 | 93.7050 | 93.7225 | 2 | 3 |
| 2026-01-26 | JMRG26 | 2026-02-18 | 93.7025 | 93.6950 | 93.7100 | 9 | 56 |
| 2026-01-26 | JMRH26 | 2026-03-18 | 93.7000 | 93.6925 | 93.7075 | 15 | 62 |
| 2026-01-26 | JMRJ26 | 2026-04-15 | 93.6925 | 93.6825 | 93.7025 | 6 | 19 |
| 2026-01-26 | JMRK26 | 2026-05-20 | 93.6900 |   |   | 2 | 6 |
| 2026-01-26 | JMRM26 | 2026-06-17 | 93.6925 |   |   | 2 | 5 |

… (805 more rows in the original file)

## LFX\_JMR\_product\_guide.pdf

[Open the file](inputs/LFX_JMR_product_guide.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
Lakeshore Futures Exchange  |  JMR Product Guide  |  Edition 3, July 2026
Page 1
Jumbo Mortgage Rate Futures (JMR)
Product guide for mortgage originators, aggregators and investors
Why a jumbo contract
Lenders that lock jumbo loans have had to hedge them with agency TBA or Treasury futures. Those instruments
follow the general level of rates. They do not follow the spread between jumbo and conforming loans, which moves
with bank appetite, private-label demand and investor capacity. JMR settles in cash to an index of jumbo rates
actually locked by borrowers, so the spread is inside the contract.
JMR is quoted as 100.00 minus the rate. The price falls when jumbo mortgage rates rise.
Contract specifications
Contract value
$5,000 per 1.00 index point ($50.00 per basis point)
Price quotation
100.0000 minus the LMJ30 rate in percent. A rate of 6.2500% is quoted 93.7500.
Minimum increment
0.0025 index points ($12.50 per contract), outrights and calendar spreads
Contract months
Six consecutive calendar months. A new month is listed on the business day after an expiry.
Last trading day
Third Wednesday of the contract month, 2:00 p.m. CT
Final settlement
Cash. 100 minus the arithmetic mean of LMJ30 for the five business days ending on the last
trading day, rounded to 0.0001.
Daily settlement
Volume-weighted average of trades from 1:59:00 to 2:00:00 p.m. CT. With no trades, the mid of
the closing bid and offer. With no two-sided market, by exchange staff from the calendar spreads.
Trading hours
Sunday to Friday, 5:00 p.m. to 4:00 p.m. CT
Block minimum
50 contracts
Reportable level
100 contracts
Position limit
2,500 contracts, all months combined; 1,000 in the expiring month during its last five trading days
Exchange and
clearing fee
$0.75 per side, member and non-member
Contract months and expiries, 2026 to January 2027
Code
Month
Last trading day
Code
Month
Last trading day
JMRG26
Feb 2026
Wed Feb 18, 2026
JMRQ26
Aug 2026
Wed Aug 19, 2026
JMRH26
Mar 2026
Wed Mar 18, 2026
JMRU26
Sep 2026
Wed Sep 16, 2026
JMRJ26
Apr 2026
Wed Apr 15, 2026
JMRV26
Oct 2026
Wed Oct 21, 2026
JMRK26
May 2026
Wed May 20, 2026
JMRX26
Nov 2026
Wed Nov 18, 2026
JMRM26
Jun 2026
Wed Jun 17, 2026
JMRZ26
Dec 2026
Wed Dec 16, 2026
JMRN26
Jul 2026
Wed Jul 15, 2026
JMRF27
Jan 2027
Wed Jan 20, 2027
The settlement index
The LockMetrics Jumbo 30-Year Fixed Index (LMJ30) is the average note rate on 30-year fixed, fully documented,
first-lien loans above the conforming limit for the county in which the property stands. It is calculated by LockMetrics
Data, LLC from rate locks recorded in pricing engines used by about 410 lenders. Each lock is adjusted to a
common profile of 760 FICO, 70% LTV, owner-occupied, zero points.
Each day's value is a weighted average of locks taken on that day (60%) and on the previous business day (40%).
This steadies the index on days with few locks. It is published at 8:00 a.m. ET on the next business day. In the

--- page 2 of 2 ---
Lakeshore Futures Exchange  |  JMR Product Guide  |  Edition 3, July 2026
Page 2
second quarter of 2026 the median number of qualifying locks per day was 187 and the lowest was 64.
State
CA
NY
FL
TX
WA
MA
NJ
CO
AZ
All other
Share of locks, Q2
2026
31%
9%
8%
7%
6%
5%
5%
4%
3%
22%
Volume and open interest
2026
January
(from 12th)
February
March
April
May
June
Average daily volume
27
54
117
204
305
338
Open interest, month
end
211
498
1,117
1,917
2,396
2,830
From launch to June 30, 2026 the correlation between 10-day changes in the nearest eligible JMR contract and
10-day changes in LMJ30 (sign reversed) was 0.89.
Market maker program
Two firms are obliged to quote a two-sided market in the first three contract months for at least 80% of the day
session, no wider than 0.0150, in 25 contracts. In return they receive a fee rebate and a monthly stipend. The
program runs to December 31, 2026. LFX will decide on renewal in the fourth quarter.
Margin
Initial and maintenance margin are set by LFX Clearing and may be changed on one day's notice. Clearing members
may require more. Variation margin is paid in cash daily. Margin relief for JMR against other interest rate products is
not offered at present.
This guide is for information only and is not an offer or a recommendation to trade. Futures trading involves risk of loss. Where this guide and the
LFX Rulebook differ, the Rulebook governs. LMJ30 is used under licence from LockMetrics Data, LLC.
```
