# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_order\_form\_CA-26-1183.docx

[Open the file](inputs/Corvane_order_form_CA-26-1183.docx) · Word document, 37 KB

#### Corvane Analytics order form

Order form CA-26-1183 \| Prepared November 12, 2026 by Adam Dixon \| Pricing valid through December 4, 2026

Client: Elm Fork Municipal Securities, LLC, Dallas, Texas. Contact: Pedro Crawford

##### 1. Packages (select one)

|                     | Corvane Live                | Corvane Snapshot                                                      |
|---------------------|-----------------------------|-----------------------------------------------------------------------|
| Monthly fee         | \$12,500                    | \$3,250                                                               |
| Prices              | Streaming, all Texas CUSIPs | On request, by CUSIP, size and side                                   |
| Look-ups included   | Unlimited                   | 800 per calendar month                                                |
| Additional look-ups | n/a                         | \$3.00 each                                                           |
| Access              | Screen and API              | Screen, list upload and API                                           |
| Users               | 5                           | 2                                                                     |
| End-of-day file     | Included                    | Not included. Look-ups after the close count toward the monthly total |

##### 2. Term

2.1 Standard term: 24 months from the start date at the monthly fee above, billed quarterly in advance. Either party may end the agreement only for uncured material breach.

2.2 Month-to-month option: monthly fee at 115% of the amount above, look-up charges unchanged. Client may cancel on 30 days' written notice.

2.3 A standard term renews for successive 12-month periods unless either party gives notice at least 90 days before it ends. The fee on renewal may rise by up to 8%.

##### 3. Use of prices

3.1 Client may use prices for its own bids, offers, research and internal valuation, including in combination with other data. Client may not redistribute prices or any file from which prices can be recovered.

3.2 Prices are the output of a statistical model. Corvane does not represent that a price is a fair value, a prevailing market price or an executable level. Client alone is responsible for its compliance with applicable rules.

3.3 Corvane may use Client's look-up requests, in aggregated form, to maintain and improve the service, including services provided to third parties.

##### 4. Selection and signature

Package: \[ \] Live \[ \] Snapshot Term: \[ \] 24 months \[ \] Month-to-month Start date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

For Client: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_  
  
For Corvane Analytics: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Corvane\_release\_notes.pdf

[Open the file](inputs/Corvane_release_notes.pdf) · PDF, 3 KB

```
Corvane Analytics  |  Release notes
Page 1
Corvane Municipal release notes
Current version 3.5. Newest first.
Version 3.5   October 26, 2026
Upload limit for CUSIP lists raised from 250 to 1,000. Fixed a display error in the day-count for zero coupon
bonds (no effect on price). New dark theme.
Version 3.4.2   September 21, 2026
Holiday calendar updated through 2028. CSV export now includes the request time stamp.
Version 3.4   July 20, 2026
Harborline integration. The Corvane price for the item, at the item's par amount, is now shown on the
Harborline bid-wanted ticket next to the bid field. It is on for all 412 participating dealers and no Corvane
license is needed to see it. It is the same price an API client would receive at that moment. Display only: it
cannot be exported from the ticket. API clients see no change in values.
Version 3.3.1   June 22, 2026
Minor fixes. Improved handling of CUSIP changes after partial refundings.
Version 3.3   May 26, 2026
Alerts can be set on confidence score. Two new user roles for compliance read-only access. No change to
the model.
Version 3.2.1   April 27, 2026
Faster response on list requests (median 0.4 seconds for 100 CUSIPs).
Version 3.2   February 17, 2026
Model retrained on trades through December 2025. Side and size are now required fields on every request.
Version 3.1   November 10, 2025
Added enhancement provider as an input. Better coverage of Texas special districts, now 98% of
outstanding CUSIPs.
```

## Corvane\_validation\_report\_TX.pdf

[Open the file](inputs/Corvane_validation_report_TX.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
Corvane Analytics  |  Texas validation report  |  Elm Fork Municipal Securities
Page 1
Corvane Municipal
Texas validation report, prepared for Elm Fork Municipal Securities, LLC  |  May 2026  |  Model 3.2
Summary
Corvane Municipal is a machine-learning price for every outstanding municipal bond, refreshed through the
trading day. You give it a CUSIP, a size and a side. It gives you a price and a confidence score.
We scored the model on 17,090 trades in Texas issuers reported between March 2 and April 30, 2026. The
mean absolute error was 0.33 points, against 0.88 for the end-of-day evaluation you use now.
Corvane was within half a point of the trade 80% of the time. The legacy evaluation was within half a point
36% of the time.
Trade type
Trades
Corvane
Legacy
Corvane
within 0.50
Legacy
within 0.50
All Texas trades
17,090
0.33
0.88
80%
36%
Customer sale to dealer (P)
3,003
0.60
1.41
55%
16%
Inter-dealer (D)
7,100
0.37
0.93
77%
30%
Dealer sale to customer (S)
6,987
0.17
0.61
94%
51%
Mean absolute error in points per 100 of par.
Accuracy by trade size
Accuracy holds up in the small sizes where evaluated pricing is weakest.

--- page 2 of 2 ---
Corvane Analytics  |  Texas validation report  |  Elm Fork Municipal Securities
Page 2
Accuracy by sector
Sector
Trades
Corvane
Legacy
Corvane
within 0.50
Legacy
within 0.50
School GO
5,480
0.29
0.79
82%
40%
City GO
3,077
0.31
0.82
81%
39%
Utility revenue
2,323
0.32
0.86
81%
37%
Special district GO
6,210
0.38
1.01
77%
32%
How the model works
The model is a gradient-boosted ensemble trained on 41 million MSRB-reported trades from January 2022
onward. It uses about 180 inputs: coupon, maturity, call terms, rating, enhancement, issuer history, trade
size and side, benchmark yields, and recent trades in the CUSIP and in comparable CUSIPs. When a trade
is reported in a CUSIP, its price is re-estimated within seconds.
How trades are scored
Each trade is compared with the Corvane price in force when the trade report was disseminated through
RTRS, for the same size and side. The legacy evaluation is the prior close. Cancelled and corrected reports,
when-issued trades and trades flagged as away from market are removed. No other filters are applied.
Confidence score
Every price carries a score from 1 to 5. The score reflects how much recent trading there is in the CUSIP and
in its closest comparables. Clients often set a minimum score for automated use.
Where clients use it
Bidding. Price a full bid-wanted list in seconds and bid with confidence. Valuation. Mark positions to a price
that reflects your actual size. Compliance. Use the Corvane price as the prevailing market price for mark-up
disclosure under MSRB Rule G-30, with a time-stamped record for every trade.
Corvane prices are model estimates. They are not bids or offers and do not represent a price at which any bond can be bought or
sold. Past accuracy may not be repeated.
```

## Halden\_renewal\_notice\_2027.pdf

[Open the file](inputs/Halden_renewal_notice_2027.pdf) · PDF, 3 KB

```
HPS-20774  |  Renewal notice
Page 1
Halden Pricing Service
Client Services, Hartford, Connecticut
October 19, 2026
Pedro Crawford
Elm Fork Municipal Securities, LLC
Dallas, Texas
Renewal of subscription HPS-20774
Your subscription to the Halden Municipal Evaluation file renews on January 1, 2027 for twelve months.
The terms are below.
Service
Monthly
Annual
Municipal evaluations, end of day, Texas file (one delivery, 5:30 pm Central)
$1,600.00
$19,200.00
Evaluation challenge desk
included
included
The 2027 price is unchanged from 2026. If you do not wish to renew, please tell us in writing by
December 1, 2026. Without notice the subscription renews for the full twelve months and the annual
amount is payable in four quarterly installments.
Evaluations may be used for your internal valuation, trading and reporting. Evaluators are available on the
challenge desk from 8:00 am to 5:00 pm Eastern on business days.
Thank you for your business since 2017.
Tiffany Hussain
Client Services Manager
thussain@haldenpricing.com
```

## README\_data.txt

[Open the file](inputs/README_data.txt) · text, 2 KB

```
Corvane trial - what's in the folder
Samir Lynch, 11/13/2026

bidwanted_log_2026-05-04_to_10-30.csv
  Every Texas bid-wanted we looked at on Harborline during the trial, 250 bonds
  and under. Items that did not trade are already taken out.
    bw_id                  Harborline item number
    bid_date, due_time     day and time the bid was due (Central)
    par_m                  par in $000 (25 = 25 bonds)
    days_since_last_trade  calendar days since the last print in that CUSIP
    halden_eval            Halden evaluation from the prior close, the one Zach
                           has on screen when he bids
    corvane_px             Corvane price for that CUSIP at our par amount
    corvane_time           when my script pulled it, always before the bid went in
    corvane_conf           Corvane's confidence score, 5 = highest
    our_bid                what Zach bid. Blank where he passed
    best_other_bid         the best bid that wasn't ours. Where we bought it's the
                           cover; otherwise it's the price the bonds traded at
    result                 BOUGHT / AWAY / PASSED
    trade_out_px           first dealer sale in that CUSIP after the bid date in
                           about the same size, off the tape. Where we bought,
                           it's our own sale. Pulled 11/13; blank means nothing
                           had printed by then
    trade_out_date         date of that sale

corvane_validation_trades_MarApr2026.csv
  The trade file behind Corvane's validation report. Adam sent it over when I
  asked. Texas issuers, 3/2 to 4/30.
    side                   MSRB convention: P = dealer bought from customer,
                           S = dealer sold to customer, D = inter-dealer
    exec_time              time of execution (Central)
    corvane_px             the Corvane price the trade was scored against
    corvane_px_time        time stamp on that Corvane price
    legacy_eval            Halden prior-close evaluation (we gave them these)

security_master_TX.xlsx
  Descriptive data for every CUSIP in both files. initial_offering_price is off
  the cover of the official statement. All calls are at par.

inventory_2026-10-30.xlsx
  Joyce's October month-end.

All prices are dollar prices, per 100.
```

## bidwanted\_log\_2026-05-04\_to\_10-30.csv

[Open the file](inputs/bidwanted_log_2026-05-04_to_10-30.csv) · CSV table, 586 KB

| bw\_id | bid\_date | due\_time | cusip | par\_m | days\_since\_last\_trade | halden\_eval | corvane\_px | corvane\_time | corvane\_conf | our\_bid | best\_other\_bid | result | trade\_out\_px | trade\_out\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HB26-40117 | 2026-05-04 | 10:00 | 25847XAK7 | 20 | 131 | 80.335 | 80.240 | 09:50:22 | 3 | 78.010 | 79.053 | AWAY | 79.422 | 2026-05-14 |
| HB26-40122 | 2026-05-04 | 10:00 | 83193JD57 | 50 | 78 | 96.561 | 96.168 | 09:53:20 | 2 | 94.410 | 94.319 | BOUGHT | 95.105 | 2026-05-08 |
| HB26-40123 | 2026-05-04 | 10:00 | 43289PD52 | 25 | 28 | 96.512 | 97.754 | 09:52:44 | 4 | 94.580 | 97.350 | AWAY | 98.362 | 2026-05-15 |
| HB26-40126 | 2026-05-04 | 10:00 | 44735ZBD3 | 5 | 26 | 98.391 | 100.259 | 09:49:44 | 4 | 96.580 | 98.780 | AWAY | 100.145 | 2026-05-08 |
| HB26-40129 | 2026-05-04 | 10:00 | 42167KBA3 | 35 | 6 | 98.325 | 98.297 | 09:56:31 | 4 |   | 96.446 | PASSED | 97.001 | 2026-05-05 |
| HB26-40132 | 2026-05-04 | 10:00 | 49627QBD3 | 25 | 31 | 107.126 | 106.148 | 09:50:28 | 3 | 104.780 | 106.274 | AWAY | 106.183 | 2026-05-05 |
| HB26-40135 | 2026-05-04 | 10:15 | 91007GE28 | 15 | 96 | 100.326 | 97.969 | 10:11:54 | 3 | 98.440 | 98.399 | BOUGHT | 98.756 | 2026-05-05 |
| HB26-40140 | 2026-05-04 | 10:15 | 23675VBG1 | 30 | 3 | 100.552 | 99.504 | 10:05:40 | 5 | 98.630 | 98.896 | AWAY |   |   |
| HB26-40142 | 2026-05-04 | 10:15 | 30902UAN9 | 25 | 193 | 87.972 | 89.325 | 10:11:00 | 3 | 86.110 | 86.229 | AWAY | 87.592 | 2026-05-20 |
| HB26-40145 | 2026-05-04 | 10:15 | 52237FAG7 | 10 | 0 | 113.580 | 112.583 | 10:09:08 | 5 | 111.650 | 111.969 | AWAY | 113.086 | 2026-05-11 |
| HB26-40148 | 2026-05-04 | 10:30 | 26825LAA9 | 100 | 28 | 99.906 | 100.785 | 10:19:48 | 4 | 98.410 | 100.119 | AWAY | 99.900 | 2026-05-21 |
| HB26-40151 | 2026-05-04 | 10:45 | 51387SBA1 | 25 | 18 | 102.351 | 101.832 | 10:36:20 | 4 | 100.360 | 101.507 | AWAY | 102.424 | 2026-05-06 |
| HB26-40153 | 2026-05-04 | 10:45 | 92146FDU9 | 5 | 9 | 100.421 | 98.531 | 10:41:20 | 4 | 98.050 | 98.325 | AWAY | 98.990 | 2026-05-07 |
| HB26-40156 | 2026-05-04 | 11:00 | 89311MDU9 | 50 | 87 | 99.521 | 99.722 | 10:50:31 | 3 | 97.380 | 98.886 | AWAY | 99.995 | 2026-05-06 |
| HB26-40159 | 2026-05-04 | 11:15 | 43465WE52 | 25 | 29 | 99.660 | 98.888 | 11:12:53 | 4 | 97.560 | 99.094 | AWAY | 99.301 | 2026-05-05 |
| HB26-40164 | 2026-05-04 | 11:15 | 43465WBA4 | 10 | 152 | 99.007 | 98.997 | 11:12:53 | 3 | 97.060 | 97.003 | BOUGHT | 98.520 | 2026-05-12 |
| HB26-40167 | 2026-05-04 | 11:30 | 20535DEX7 | 100 | 23 | 99.767 | 99.536 | 11:27:13 | 4 | 98.240 | 99.657 | AWAY | 100.303 | 2026-05-15 |
| HB26-40168 | 2026-05-04 | 11:45 | 78454CEX4 | 25 | 120 | 109.151 | 108.134 | 11:40:00 | 3 | 107.250 | 107.638 | AWAY | 107.869 | 2026-05-18 |
| HB26-40172 | 2026-05-04 | 11:45 | 68252BAD9 | 10 | 15 | 108.801 | 106.820 | 11:36:04 | 4 | 106.700 | 107.115 | AWAY | 107.243 | 2026-05-22 |
| HB26-40175 | 2026-05-04 | 11:45 | 25847XBA8 | 35 | 43 | 99.764 | 98.940 | 11:42:25 | 2 | 97.740 | 98.626 | AWAY | 98.603 | 2026-05-22 |
| HB26-40179 | 2026-05-04 | 12:00 | 14373KAK1 | 40 | 16 | 106.208 | 106.228 | 11:55:29 | 4 | 104.170 | 105.609 | AWAY | 106.907 | 2026-05-13 |
| HB26-40182 | 2026-05-04 | 12:00 | 34059FAA3 | 250 | 18 | 101.058 | 102.492 | 11:52:13 | 3 | 99.600 | 101.968 | AWAY | 102.102 | 2026-05-08 |
| HB26-40185 | 2026-05-04 | 12:45 | 96493KBK2 | 40 | 18 | 104.292 | 103.958 | 12:40:49 | 4 | 102.360 | 104.399 | AWAY | 104.462 | 2026-05-05 |
| HB26-40188 | 2026-05-04 | 12:45 | 80215RBA0 | 25 | 197 | 104.564 | 101.089 | 12:40:05 | 3 | 102.530 | 102.061 | BOUGHT | 102.215 | 2026-05-14 |
| HB26-40190 | 2026-05-04 | 12:45 | 89311MD21 | 5 | 24 | 93.390 | 93.365 | 12:41:49 | 3 | 91.370 | 91.632 | AWAY | 91.301 | 2026-05-05 |
| HB26-40192 | 2026-05-04 | 12:45 | 20397KAN4 | 50 | 2 | 81.124 | 80.894 | 12:39:12 | 5 | 78.970 | 79.742 | AWAY | 79.529 | 2026-05-05 |
| HB26-40197 | 2026-05-04 | 13:00 | 49652KBA0 | 35 | 11 | 110.832 | 110.074 | 12:50:35 | 3 | 108.750 | 109.089 | AWAY |   |   |
| HB26-40199 | 2026-05-04 | 13:00 | 28187WEX9 | 50 | 2 | 99.356 | 99.976 | 12:52:47 | 4 |   | 99.006 | PASSED | 100.475 | 2026-05-19 |
| HB26-40202 | 2026-05-04 | 13:00 | 26825LD57 | 250 | 174 | 97.119 | 96.904 | 12:54:17 | 3 | 95.440 | 96.549 | AWAY | 97.283 | 2026-05-05 |
| HB26-40206 | 2026-05-04 | 13:15 | 44703AEX9 | 10 | 10 | 99.360 | 99.672 | 13:11:08 | 3 |   | 97.937 | PASSED | 99.090 | 2026-05-15 |
| HB26-40209 | 2026-05-04 | 13:15 | 61063VAN7 | 20 | 177 | 79.947 | 80.446 | 13:06:37 | 3 | 77.900 | 78.429 | AWAY | 78.619 | 2026-05-18 |
| HB26-40212 | 2026-05-04 | 13:15 | 24115TAN8 | 100 | 156 | 83.588 | 84.707 | 13:09:56 | 3 | 82.140 | 83.290 | AWAY | 84.488 | 2026-05-07 |
| HB26-40214 | 2026-05-04 | 13:45 | 89311ME53 | 15 | 148 | 101.995 | 98.687 | 13:39:47 | 2 | 99.980 | 99.575 | BOUGHT | 99.890 | 2026-05-08 |
| HB26-40217 | 2026-05-04 | 14:00 | 78160DBD4 | 50 | 13 | 100.750 | 99.453 | 13:57:04 | 4 | 98.940 | 99.575 | AWAY | 99.505 | 2026-05-22 |
| HB26-40219 | 2026-05-04 | 14:00 | 96410FE20 | 5 | 121 | 106.959 | 105.976 | 13:57:43 | 3 | 105.070 | 104.856 | BOUGHT | 105.112 | 2026-05-12 |
| HB26-40224 | 2026-05-04 | 14:15 | 24582RBN5 | 50 | 7 | 103.615 | 101.684 | 14:04:40 | 4 | 101.400 | 101.712 | AWAY | 102.455 | 2026-05-06 |
| HB26-40226 | 2026-05-04 | 14:15 | 72818LDR2 | 35 | 9 | 102.183 | 101.922 | 14:10:15 | 4 | 100.460 | 101.791 | AWAY | 102.105 | 2026-05-20 |
| HB26-40228 | 2026-05-04 | 14:15 | 83478NER5 | 60 | 234 | 100.041 | 100.897 | 14:09:08 | 3 | 97.700 | 99.601 | AWAY | 100.193 | 2026-05-22 |
| HB26-40231 | 2026-05-04 | 14:30 | 67729ABK1 | 5 | 130 | 99.224 | 99.434 | 14:22:09 | 3 | 97.290 | 98.488 | AWAY | 98.385 | 2026-05-21 |
| HB26-40235 | 2026-05-04 | 14:30 | 46854BER2 | 25 | 95 | 103.558 | 103.964 | 14:21:06 | 2 | 101.590 | 103.054 | AWAY | 103.354 | 2026-05-18 |
| HB26-40238 | 2026-05-04 | 14:45 | 80165EDX7 | 20 | 192 | 98.974 | 98.655 | 14:40:41 | 3 | 97.050 | 98.372 | AWAY | 98.247 | 2026-05-05 |
| HB26-40242 | 2026-05-04 | 15:00 | 92180GE25 | 15 | 154 | 90.539 | 91.236 | 14:50:14 | 2 | 88.260 | 88.827 | AWAY | 89.643 | 2026-05-14 |
| HB26-40243 | 2026-05-04 | 15:00 | 33528DE50 | 50 | 28 | 106.367 | 106.266 | 14:55:02 | 4 | 104.360 | 106.298 | AWAY | 106.103 | 2026-05-07 |
| HB26-40246 | 2026-05-05 | 09:45 | 90943UDX9 | 50 | 80 | 82.955 | 83.534 | 09:36:23 | 3 | 80.860 | 81.949 | AWAY | 82.875 | 2026-05-06 |
| HB26-40251 | 2026-05-05 | 09:45 | 70514JDR8 | 10 | 20 | 95.712 | 94.821 | 09:37:24 | 4 | 93.750 | 92.852 | BOUGHT | 94.138 | 2026-05-26 |
| HB26-40254 | 2026-05-05 | 10:00 | 91007GBA3 | 25 | 55 | 101.700 | 101.682 | 09:52:47 | 3 | 99.700 | 101.456 | AWAY | 102.249 | 2026-05-06 |
| HB26-40256 | 2026-05-05 | 10:00 | 66996HBK4 | 75 | 27 | 73.045 | 74.054 | 09:49:45 | 4 | 71.120 | 72.388 | AWAY | 73.766 | 2026-05-13 |
| HB26-40259 | 2026-05-05 | 10:15 | 36523PAA4 | 15 | 9 | 100.002 | 99.561 | 10:06:56 | 3 | 98.000 | 99.166 | AWAY | 99.651 | 2026-05-07 |
| HB26-40261 | 2026-05-05 | 10:15 | 61863WAD9 | 75 | 10 | 100.793 | 99.480 | 10:10:11 | 4 | 98.620 | 99.596 | AWAY | 100.598 | 2026-05-15 |
| HB26-40265 | 2026-05-05 | 10:15 | 74847SAD2 | 25 | 199 | 101.834 | 99.600 | 10:04:09 | 3 | 99.960 | 100.003 | AWAY | 99.737 | 2026-05-18 |
| HB26-40267 | 2026-05-05 | 10:15 | 21028RBD5 | 10 | 26 | 108.851 | 108.838 | 10:07:17 | 4 | 106.810 | 108.153 | AWAY | 108.541 | 2026-05-12 |
| HB26-40270 | 2026-05-05 | 10:30 | 78160DBA0 | 10 | 231 | 99.664 | 98.056 | 10:22:35 | 3 | 97.640 | 97.788 | AWAY | 98.149 | 2026-05-12 |
| HB26-40275 | 2026-05-05 | 10:45 | 53195WAK9 | 25 | 28 | 78.480 | 78.118 | 10:41:38 | 4 | 76.520 | 76.296 | BOUGHT | 77.076 | 2026-05-15 |
| HB26-40277 | 2026-05-05 | 10:45 | 42554ME25 | 15 | 4 | 101.828 | 100.159 | 10:34:54 | 5 | 99.790 | 100.720 | AWAY | 100.273 | 2026-05-06 |
| HB26-40280 | 2026-05-05 | 10:45 | 74033LAD1 | 125 | 211 | 104.207 | 102.835 | 10:36:55 | 3 | 102.560 | 103.335 | AWAY | 104.158 | 2026-05-15 |
| HB26-40283 | 2026-05-05 | 10:45 | 81853PD25 | 40 | 17 | 91.840 | 92.730 | 10:41:15 | 4 | 89.970 | 89.981 | AWAY | 91.807 | 2026-05-13 |
| HB26-40286 | 2026-05-05 | 10:45 | 26441TE53 | 40 | 20 | 103.006 | 102.014 | 10:39:38 | 4 | 100.940 | 102.142 | AWAY | 103.346 | 2026-05-07 |
| HB26-40288 | 2026-05-05 | 10:45 | 33528DEX9 | 25 | 0 | 106.032 | 105.316 | 10:36:09 | 5 | 104.100 | 105.246 | AWAY | 106.353 | 2026-05-07 |
| HB26-40291 | 2026-05-05 | 11:00 | 75537RBN3 | 20 | 0 | 81.476 | 80.675 | 10:54:11 | 5 | 79.480 | 79.144 | BOUGHT | 79.497 | 2026-05-12 |

… (5,525 more rows in the original file)

## corvane\_validation\_trades\_MarApr2026.csv

[Open the file](inputs/corvane_validation_trades_MarApr2026.csv) · CSV table, 1.3 MB

| trade\_ref | trade\_date | exec\_time | cusip | side | par\_usd | price | corvane\_px | corvane\_px\_time | legacy\_eval |
|---|---|---|---|---|---|---|---|---|---|
| T0302000000 | 2026-03-02 | 08:20:47 | 57103SAG9 | P | 25000 | 98.451 | 98.682 | 08:08:13 | 100.378 |
| T0302000001 | 2026-03-02 | 08:20:48 | 76038GD56 | D | 50000 | 91.364 | 93.785 | 08:06:26 | 92.663 |
| T0302000002 | 2026-03-02 | 08:22:15 | 57103SAG9 | D | 25000 | 99.183 | 99.173 | 08:24:19 | 100.378 |
| T0302000003 | 2026-03-02 | 08:23:15 | 74680GEU6 | D | 5000 | 105.420 | 104.903 | 08:18:37 | 107.247 |
| T0302000004 | 2026-03-02 | 08:24:40 | 42167KAK2 | P | 500000 | 77.127 | 78.305 | 08:24:11 | 77.311 |
| T0302000005 | 2026-03-02 | 08:25:32 | 33528DAD7 | D | 25000 | 99.143 | 99.854 | 08:13:10 | 99.765 |
| T0302000006 | 2026-03-02 | 08:27:35 | 15722TDU2 | S | 5000 | 101.669 | 101.118 | 08:17:33 | 102.631 |
| T0302000007 | 2026-03-02 | 08:29:41 | 42167KAK2 | D | 500000 | 77.452 | 77.331 | 08:27:13 | 77.311 |
| T0302000008 | 2026-03-02 | 08:35:05 | 74680GEU6 | D | 5000 | 105.637 | 105.503 | 08:33:29 | 107.247 |
| T0302000009 | 2026-03-02 | 08:36:08 | 16269HBD5 | D | 750000 | 111.479 | 110.573 | 08:33:09 | 112.426 |
| T0302000010 | 2026-03-02 | 08:36:46 | 33528DAD7 | D | 25000 | 99.262 | 99.342 | 08:45:33 | 99.765 |
| T0302000011 | 2026-03-02 | 08:39:52 | 37525SDU7 | D | 75000 | 99.379 | 100.135 | 08:29:36 | 100.607 |
| T0302000012 | 2026-03-02 | 08:41:54 | 42167KAK2 | S | 500000 | 77.566 | 77.527 | 08:43:56 | 77.311 |
| T0302000013 | 2026-03-02 | 08:43:17 | 12080XE27 | S | 25000 | 71.699 | 71.754 | 08:46:06 | 71.393 |
| T0302000014 | 2026-03-02 | 08:43:18 | 80165EDR0 | D | 500000 | 112.309 | 112.105 | 08:35:03 | 112.993 |
| T0302000015 | 2026-03-02 | 08:44:19 | 41020XDR5 | P | 10000 | 107.710 | 107.593 | 08:30:03 | 109.199 |
| T0302000016 | 2026-03-02 | 08:44:27 | 96493KD20 | D | 40000 | 105.953 | 106.742 | 08:39:23 | 107.937 |
| T0302000017 | 2026-03-02 | 08:46:04 | 37525SDU7 | S | 75000 | 100.457 | 100.549 | 08:42:48 | 100.607 |
| T0302000018 | 2026-03-02 | 08:46:05 | 33528DAD7 | S | 25000 | 100.380 | 100.467 | 08:43:56 | 99.765 |
| T0302000019 | 2026-03-02 | 08:48:05 | 15615VBD7 | P | 25000 | 85.574 | 87.613 | 08:40:41 | 86.388 |
| T0302000020 | 2026-03-02 | 08:48:21 | 96868AEX0 | D | 25000 | 94.947 | 96.604 | 08:36:04 | 95.069 |
| T0302000021 | 2026-03-02 | 08:48:32 | 48630PAA9 | S | 5000 | 105.982 | 107.900 | 08:41:04 | 105.686 |
| T0302000022 | 2026-03-02 | 08:49:01 | 36523PBG0 | D | 40000 | 95.435 | 96.799 | 08:35:25 | 94.486 |
| T0302000023 | 2026-03-02 | 08:51:30 | 96493KD20 | D | 40000 | 105.960 | 105.805 | 08:48:47 | 107.937 |
| T0302000024 | 2026-03-02 | 08:51:38 | 89903LBA1 | D | 25000 | 107.745 | 107.075 | 08:44:54 | 108.679 |
| T0302000025 | 2026-03-02 | 08:54:02 | 21645EDX1 | P | 10000 | 98.570 | 97.877 | 08:53:26 | 101.129 |
| T0302000026 | 2026-03-02 | 08:54:19 | 72818LAG9 | P | 15000 | 108.158 | 107.986 | 08:49:21 | 110.264 |
| T0302000027 | 2026-03-02 | 08:54:29 | 96868AEX0 | D | 25000 | 95.157 | 95.147 | 08:52:42 | 95.069 |
| T0302000028 | 2026-03-02 | 08:56:50 | 79432FER5 | S | 15000 | 103.802 | 103.502 | 08:51:39 | 103.141 |
| T0302000029 | 2026-03-02 | 08:58:15 | 97213XDR4 | D | 5000 | 95.558 | 97.809 | 08:52:28 | 97.201 |
| T0302000030 | 2026-03-02 | 08:58:30 | 37525SDU7 | S | 75000 | 100.418 | 100.536 | 08:58:02 | 100.607 |
| T0302000031 | 2026-03-02 | 09:00:26 | 36523PBG0 | S | 40000 | 96.172 | 96.404 | 08:57:36 | 94.486 |
| T0302000032 | 2026-03-02 | 09:01:53 | 98793XBN1 | D | 20000 | 100.102 | 98.735 | 08:58:26 | 100.618 |
| T0302000033 | 2026-03-02 | 09:03:25 | 96868AEX0 | S | 25000 | 96.167 | 96.173 | 09:02:15 | 95.069 |
| T0302000034 | 2026-03-02 | 09:03:27 | 89903LBA1 | S | 25000 | 108.789 | 108.673 | 09:01:29 | 108.679 |
| T0302000035 | 2026-03-02 | 09:03:31 | 16269HBD5 | D | 750000 | 111.681 | 111.428 | 09:02:00 | 112.426 |
| T0302000036 | 2026-03-02 | 09:03:32 | 41674VBG4 | D | 15000 | 81.516 | 81.967 | 08:56:14 | 82.899 |
| T0302000037 | 2026-03-02 | 09:05:15 | 80850VAK0 | D | 10000 | 102.818 | 102.352 | 08:51:27 | 104.858 |
| T0302000038 | 2026-03-02 | 09:05:48 | 96493KD20 | S | 40000 | 106.821 | 106.659 | 09:04:34 | 107.937 |
| T0302000039 | 2026-03-02 | 09:07:23 | 30902UE54 | P | 5000 | 98.904 | 98.037 | 08:55:06 | 98.433 |
| T0302000040 | 2026-03-02 | 09:11:08 | 16269HBD5 | S | 750000 | 111.753 | 111.822 | 09:09:35 | 112.426 |
| T0302000041 | 2026-03-02 | 09:12:37 | 83757JAD1 | D | 25000 | 84.401 | 85.957 | 08:58:42 | 85.974 |
| T0302000042 | 2026-03-02 | 09:14:41 | 67729ABG0 | P | 250000 | 99.967 | 99.938 | 09:07:21 | 98.681 |
| T0302000043 | 2026-03-02 | 09:18:16 | 83757JAD1 | S | 25000 | 85.244 | 85.124 | 09:17:40 | 85.974 |
| T0302000044 | 2026-03-02 | 09:20:42 | 80165EDR0 | S | 500000 | 112.504 | 112.689 | 09:17:55 | 112.993 |
| T0302000045 | 2026-03-02 | 09:22:01 | 87364QD55 | P | 50000 | 91.563 | 91.590 | 09:24:58 | 93.926 |
| T0302000046 | 2026-03-02 | 09:23:15 | 67729ABG0 | S | 250000 | 100.441 | 100.246 | 09:20:40 | 98.681 |
| T0302000047 | 2026-03-02 | 09:23:39 | 74680GE51 | D | 30000 | 105.225 | 105.165 | 09:32:17 | 106.287 |
| T0302000048 | 2026-03-02 | 09:26:09 | 89903LBA1 | S | 25000 | 108.774 | 108.727 | 09:23:16 | 108.679 |
| T0302000049 | 2026-03-02 | 09:26:27 | 23667MEX1 | D | 15000 | 108.495 | 109.876 | 09:20:54 | 111.018 |
| T0302000050 | 2026-03-02 | 09:29:16 | 23667MEX1 | S | 15000 | 109.340 | 109.343 | 09:28:22 | 111.018 |
| T0302000051 | 2026-03-02 | 09:35:02 | 80165EDR0 | S | 500000 | 112.521 | 112.550 | 09:31:51 | 112.993 |
| T0302000052 | 2026-03-02 | 09:36:57 | 61406MAG8 | D | 20000 | 106.396 | 106.904 | 09:32:04 | 108.670 |
| T0302000053 | 2026-03-02 | 09:38:04 | 41020XDR5 | D | 10000 | 108.372 | 108.497 | 09:35:45 | 109.199 |
| T0302000054 | 2026-03-02 | 09:39:07 | 80850VD27 | D | 30000 | 111.659 | 111.752 | 09:34:18 | 111.578 |
| T0302000055 | 2026-03-02 | 09:43:37 | 36523PBG0 | P | 100000 | 94.435 | 95.462 | 09:30:57 | 94.486 |
| T0302000056 | 2026-03-02 | 09:47:10 | 77549FAN2 | D | 1500000 | 97.741 | 97.291 | 09:45:41 | 97.838 |
| T0302000057 | 2026-03-02 | 09:48:22 | 66950HD26 | D | 1500000 | 97.894 | 97.651 | 09:34:32 | 98.511 |
| T0302000058 | 2026-03-02 | 09:50:34 | 61406MAG8 | S | 20000 | 107.404 | 107.421 | 09:49:24 | 108.670 |

… (17,031 more rows in the original file)

## email\_Dixon\_proposal.eml

[Open the file](inputs/email_Dixon_proposal.eml) · email, 1 KB

```
From: Adam Dixon <adixon@corvaneanalytics.com>
To: Pedro Crawford <pcrawford@elmforkmuni.com>
Date: Thu, 12 Nov 2026 11:05:31 -0600
Subject: Corvane - wrapping up the trial

Hi Pedro,

Six months flew by! Order form attached with both packages. A few things from
our call:

- For a desk like yours I'd go with Live. You get streaming prices on every
  Texas CUSIP and no look-up counter to watch. Most shops your size are on it.
- Snapshot is the same model and the same price at the moment you ask, you just
  type in (or upload) the CUSIPs you want.
- The numbers speak for themselves: average miss of 0.33 against 0.88 for what
  you use today. On a thousand items a month that's real money.
- A lot of clients fund it by dropping their evaluated pricing service. I know
  Halden is up at year-end for you, so the timing works.
- The 24-month term locks the price. I can't hold it past December 4.

Happy to jump on with Zach any time.

Adam Dixon
Regional Sales, Corvane Analytics
```

## email\_Jones\_marks\_and\_confirms.eml

[Open the file](inputs/email_Jones_marks_and_confirms.eml) · email, 1 KB

```
From: Joyce Jones <jjones@elmforkmuni.com>
To: Pedro Crawford <pcrawford@elmforkmuni.com>
Date: Tue, 10 Nov 2026 09:18:44 -0600
Subject: Two questions on Corvane before you sign anything

Pedro,

If we are looking at Corvane anyway I have two questions of my own.

1. Month-end marks. Inventory is marked to Halden. Could I mark to Corvane
instead? October is attached with both prices side by side so you can see they
are not close. The auditors will be in after year-end and I would like to know
which one I can stand behind, or whether the answer is something else.

2. Confirms. We have a handful of retail accounts, and when Zach buys bonds and
sells them to one of those accounts the same day I have to print the mark-up on
the confirm. Corvane's report says their price can be used as the prevailing
market price. It would save me a lot of digging. Can I do that?

I need an answer on each that I can put in the file, with the reason.

Joyce Jones
FinOp / CCO
Elm Fork Municipal Securities, LLC
```

## email\_Munoz\_how\_we\_bid.eml

[Open the file](inputs/email_Munoz_how_we_bid.eml) · email, 1 KB

```
From: Zachary Munoz <zmunoz@elmforkmuni.com>
To: Samir Lynch <slynch@elmforkmuni.com>
Date: Thu, 12 Nov 2026 15:42:10 -0600
Subject: RE: need your numbers for the Corvane thing

Samir,

How I do it now: take Halden, go back two points on anything under 100 bonds,
a point and a half on 100 and up. If it's an ugly name I'll take off another
quarter. That's it. Same for a school bond or a MUD. I've bid that way for
years and I'm happy to change it if somebody shows me something better, but it
has to be something I can do in my head or off a card. I get 40-odd items a day
and most of them are due inside an hour.

Costs: Harborline charges us $1 a bond on what we buy. Nothing on the sale.
Clearing is $15 a ticket, one in, one out. Carry about washes against the
coupon, don't bother with it.

Size: 250 bonds is my top on any one item. And the clearing firm gets on the
phone when we're long more than $2 million par in total, so treat that as the
ceiling. We haven't been near it.

I never used Corvane to bid during the trial. I looked at it, it's a nice
screen, but every bid in the log is me off Halden.

Zach

> On Nov 12, 2026, at 2:15 PM, Samir Lynch <slynch@elmforkmuni.com> wrote:
> Zach, can you write down how you get to a bid, what we pay per trade and
> any limits? Pedro wants it in the folder with the Corvane stuff.
```

## inventory\_2026-10-30.xlsx

[Open the file](inputs/inventory_2026-10-30.xlsx) · Excel workbook, 10 KB

**Sheet: Inv 10-30-26**

| Elm Fork Municipal Securities, LLC - dealer inventory at close 10/30/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Marks: Halden end-of-day. Corvane column added from the trial screen, same close. Par in \$000. |   |   |   |   |   |   |   |   |   |
| cusip | issuer | coupon | maturity | par\_m | trade\_date | cost\_px | halden\_mark | corvane\_px | market\_value\_halden |
| 46854BD51 | Cottonwood Draw MUD No. 7 | 5 | 2047-09-01 | 20 | 2026-10-14 | 97.31 | 100.016 | 96.359 | 20003.2 |
| 92146FEX2 | Big Sandy North ISD | 4 | 2036-02-15 | 15 | 2026-10-20 | 102.23 | 103.806 | 102.14 | 15570.9 |
| 36523PDR4 | Onion Fork MUD No. 2 | 4.5 | 2030-03-01 | 30 | 2026-10-20 | 100.45 | 101.438 | 100.502 | 30431.4 |
| 81345XEX5 | Brushy Fork MUD No. 7 | 5 | 2041-09-01 | 25 | 2026-10-21 | 100.87 | 102.724 | 100.747 | 25681 |
| 58047QDX0 | Cottonwood Draw MUD No. 3 | 2.5 | 2038-09-01 | 15 | 2026-10-21 | 82.55 | 84.651 | 84.369 | 12697.6 |
| 35607GAK3 | Cibolo Flats MUD No. 1 | 4.75 | 2045-09-01 | 5 | 2026-10-22 | 98.93 | 101.218 | 97.949 | 5060.9 |
| 61863WAN7 | Onion Fork MUD No. 3 | 4 | 2043-09-01 | 10 | 2026-10-22 | 87.86 | 90.54 | 88.396 | 9054 |
| 45029XEU9 | Pecan Hollow MUD No. 3 | 2.5 | 2031-09-01 | 10 | 2026-10-23 | 94.02 | 96.49 | 95.432 | 9649 |
| 85578SE56 | Blackland WCID No. 4 | 5 | 2049-09-01 | 75 | 2026-10-23 | 92.51 | 95.295 | 94.69 | 71471.2 |
| 36523PE28 | Onion Fork MUD No. 2 | 4.75 | 2037-03-01 | 20 | 2026-10-26 | 100.19 | 102.132 | 98.612 | 20426.4 |
| 66996HBN8 | Bluestem MUD No. 1 | 4.5 | 2046-09-01 | 25 | 2026-10-26 | 96.13 | 98.571 | 95.383 | 24642.8 |
| 38487PBG0 | Eagle Ford South ISD | 4 | 2040-02-15 | 5 | 2026-10-26 | 99.58 | 101.701 | 97.967 | 5085.05 |
| 44735ZE57 | Twin Mott WCID No. 2 | 4.75 | 2043-09-01 | 100 | 2026-10-28 | 99.6 | 100.565 | 98.505 | 100565 |
| 97213XBG0 | Denton Prairie MUD No. 1 | 5 | 2037-03-01 | 10 | 2026-10-28 | 98.93 | 100.966 | 98.131 | 10096.6 |
| 39297ZBN1 | Grapevine Prairie MUD No. 3 | 5 | 2039-03-01 | 15 | 2026-10-29 | 100.01 | 102.228 | 98.407 | 15334.2 |
| 61863WD20 | Onion Fork MUD No. 3 | 4.75 | 2035-09-01 | 20 | 2026-10-29 | 99.1 | 100.76 | 97.822 | 20152 |
| 79432FBD9 | City of Onion Fork Water &amp; Sewer System | 4 | 2035-09-01 | 10 | 2026-10-29 | 100.76 | 102.802 | 100.239 | 10280.2 |
| 20155ZAD5 | Hickory Bottom MUD No. 6 | 4 | 2032-08-01 | 15 | 2026-10-30 | 100.17 | 102.248 | 98.886 | 15337.2 |
| 18904BER1 | Mustang Draw MUD No. 5 | 5 | 2034-09-01 | 50 | 2026-10-30 | 100.62 | 102.654 | 100.244 | 51327 |
| 86083JAG2 | Coyote Run Fresh Water Supply District No. 7 | 4.5 | 2039-09-01 | 100 | 2026-10-30 | 104.05 | 105.664 | 102.964 | 105664 |
| 28331LBA1 | Wolf Hollow MUD No. 7 | 2.25 | 2030-09-01 | 15 | 2026-10-30 | 95.31 | 97.422 | 95.916 | 14613.3 |
| Total |   |   |   | 590 |   |   |   |   | 593143 |

## security\_master\_TX.xlsx

[Open the file](inputs/security_master_TX.xlsx) · Excel workbook, 136 KB

**Sheet: Securities**

| cusip | issuer | county | sector | series | dated\_date | maturity | coupon | initial\_offering\_price | call\_date | call\_price | enhancement | rating | maturity\_amount | bank\_qualified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12080XAA3 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-05-15 | 2032-09-01 | 3 | 100 | 2028-09-01 | 100 | BAM | NR/AA | 250000 | Y |
| 12080XAG0 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-05-15 | 2038-09-01 | 4.75 | 95.161 | 2028-09-01 | 100 | BAM | NR/AA | 205000 | Y |
| 12080XAK1 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-05-15 | 2041-09-01 | 4.25 | 100 | 2028-09-01 | 100 | BAM | NR/AA | 290000 | Y |
| 12080XAN5 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-05-15 | 2045-09-01 | 2.5 | 99.447 | 2028-09-01 | 100 | AG | NR/AA | 150000 | Y |
| 12080XBD6 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-05-15 | 2037-09-01 | 2.25 | 100 | 2028-09-01 | 100 | AG | NR/AA | 330000 | Y |
| 12080XDR3 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-03-01 | 2036-09-01 | 2.25 | 100 | 2028-09-01 | 100 |   | Baa1/NR | 520000 | N |
| 12080XDX0 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-03-01 | 2042-09-01 | 3 | 100 | 2028-09-01 | 100 |   | Baa2/NR | 660000 | Y |
| 12080XE27 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-03-01 | 2044-09-01 | 3 | 93.094 | 2028-09-01 | 100 |   | NR/NR | 580000 | Y |
| 12080XE50 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-03-01 | 2045-09-01 | 4 | 100 | 2028-09-01 | 100 |   | Baa1/NR | 815000 | Y |
| 12080XEU5 | Mustang Draw MUD No. 6 | Brazoria | Special district GO | Series 2020 | 2020-03-01 | 2039-09-01 | 4.5 | 99.529 | 2028-09-01 | 100 |   | NR/NR | 680000 | Y |
| 14244QAA7 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-12-15 | 2028-02-15 | 2 | 95.839 |   |   | PSF | Aaa/AAA | 1685000 | Y |
| 14244QAD1 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-12-15 | 2032-02-15 | 5 | 117.495 | 2031-02-15 | 100 | PSF | Aaa/AAA | 1355000 | Y |
| 14244QBG3 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-12-15 | 2035-02-15 | 5 | 110.672 | 2031-02-15 | 100 | PSF | Aaa/AAA | 1375000 | N |
| 14244QBK4 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-12-15 | 2036-02-15 | 3 | 99.464 | 2031-02-15 | 100 | PSF | Aaa/AAA | 1845000 | N |
| 14244QBN8 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-12-15 | 2050-02-15 | 5 | 114.924 | 2031-02-15 | 100 | PSF | Aaa/AAA | 1635000 | N |
| 14244QD55 | Blackland ISD | Liberty | School GO | Series 2021A | 2021-06-15 | 2049-02-15 | 4 | 104.911 | 2031-02-15 | 100 | PSF | Aaa/AAA | 2420000 | N |
| 14244QDR7 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-06-15 | 2031-02-15 | 2 | 100 |   |   | PSF | Aaa/AAA | 1505000 | Y |
| 14244QDU0 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-06-15 | 2036-02-15 | 4 | 106.399 | 2031-02-15 | 100 | PSF | Aaa/AAA | 1720000 | N |
| 14244QE21 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-06-15 | 2046-02-15 | 2 | 100 | 2031-02-15 | 100 | PSF | Aaa/AAA | 2330000 | N |
| 14244QEX3 | Blackland ISD | Liberty | School GO | Series 2021 | 2021-06-15 | 2044-02-15 | 5 | 117.187 | 2031-02-15 | 100 | PSF | Aaa/AAA | 970000 | Y |
| 14373KAD7 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2020 | 2020-11-01 | 2032-04-01 | 5 | 114.719 | 2030-04-01 | 100 |   | A1/A+ | 1965000 | Y |
| 14373KAK1 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2020 | 2020-11-01 | 2046-04-01 | 5 | 105.941 | 2030-04-01 | 100 |   | Aa2/AA | 2315000 | N |
| 14373KAN5 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2020 | 2020-11-01 | 2048-04-01 | 5 | 106.828 | 2030-04-01 | 100 |   | A1/A+ | 2345000 | N |
| 14373KBA2 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2020 | 2020-11-01 | 2031-04-01 | 5 | 109.292 | 2030-04-01 | 100 |   | Aa3/AA- | 2670000 | N |
| 14373KBG9 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2020 | 2020-11-01 | 2040-04-01 | 3 | 100 | 2030-04-01 | 100 |   | Aa3/AA- | 3135000 | N |
| 14373KDR3 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2021 | 2021-09-01 | 2028-08-01 | 5 | 109.32 |   |   |   | A1/A+ | 805000 | Y |
| 14373KDU6 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2021 | 2021-09-01 | 2031-08-01 | 4 | 103.103 |   |   |   | A1/A+ | 1070000 | N |
| 14373KDX0 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2021 | 2021-09-01 | 2032-08-01 | 4 | 109.125 | 2031-08-01 | 100 |   | A1/A+ | 1090000 | N |
| 14373KE27 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2021 | 2021-09-01 | 2047-08-01 | 4 | 106.547 | 2031-08-01 | 100 |   | A1/A+ | 1100000 | N |
| 14373KE50 | City of Cottonwood Draw Water &amp; Sewer System | Liberty | Utility revenue | Series 2021A | 2021-09-01 | 2050-08-01 | 4 | 107.493 | 2031-08-01 | 100 |   | Aa2/AA | 1365000 | N |
| 15615VAG1 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2020 | 2020-03-15 | 2036-04-01 | 4 | 98.295 | 2028-04-01 | 100 | BAM | NR/AA | 100000 | Y |
| 15615VAN6 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2020 | 2020-03-15 | 2039-04-01 | 4.5 | 100 | 2028-04-01 | 100 | BAM | NR/AA | 200000 | Y |
| 15615VBA3 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2020 | 2020-03-15 | 2028-04-01 | 2.5 | 95.022 |   |   | BAM | NR/AA | 220000 | Y |
| 15615VBD7 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2020 | 2020-03-15 | 2035-04-01 | 2.25 | 91.212 | 2028-04-01 | 100 | BAM | NR/AA | 105000 | Y |
| 15615VBK1 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2020 | 2020-03-15 | 2037-04-01 | 4 | 100 | 2028-04-01 | 100 | AG | NR/AA | 250000 | Y |
| 15615VD29 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2022A | 2022-02-15 | 2041-09-01 | 4.75 | 99.761 | 2028-09-01 | 100 |   | Baa3/NR | 500000 | Y |
| 15615VD52 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2022 | 2022-02-15 | 2044-09-01 | 4 | 100 | 2028-09-01 | 100 |   | Baa3/NR | 240000 | Y |
| 15615VDR4 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2022A | 2022-02-15 | 2031-09-01 | 5 | 100 | 2028-09-01 | 100 |   | Baa1/NR | 270000 | Y |
| 15615VDU7 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2022 | 2022-02-15 | 2034-09-01 | 4.25 | 100 | 2028-09-01 | 100 |   | Baa3/NR | 220000 | N |
| 15615VEX0 | Frio Crossing MUD No. 7 | Comal | Special district GO | Series 2022 | 2022-02-15 | 2037-09-01 | 5 | 92.674 | 2028-09-01 | 100 |   | Baa2/NR | 295000 | Y |
| 15722TAK7 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2025 | 2025-12-01 | 2038-09-01 | 4.75 | 100 | 2031-09-01 | 100 | BAM | NR/AA | 315000 | Y |
| 15722TAN1 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2025 | 2025-12-01 | 2047-09-01 | 5 | 90.763 | 2031-09-01 | 100 | BAM | NR/AA | 380000 | Y |
| 15722TBA8 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2025 | 2025-12-01 | 2030-09-01 | 4.5 | 100 |   |   | BAM | NR/AA | 405000 | Y |
| 15722TBD2 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2025 | 2025-12-01 | 2034-09-01 | 4.75 | 100 | 2031-09-01 | 100 | BAM | NR/AA | 275000 | Y |
| 15722TBG5 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2025 | 2025-12-01 | 2036-09-01 | 4.25 | 95.795 | 2031-09-01 | 100 | BAM | NR/AA | 180000 | N |
| 15722TDU2 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2021 | 2021-06-01 | 2036-09-01 | 5 | 98.442 | 2027-09-01 | 100 | BAM | NR/AA | 285000 | Y |
| 15722TDX6 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2021 | 2021-06-01 | 2037-09-01 | 4.25 | 95.688 | 2027-09-01 | 100 | BAM | NR/AA | 410000 | Y |
| 15722TE23 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2021 | 2021-06-01 | 2042-09-01 | 2.25 | 98.424 | 2027-09-01 | 100 | AG | NR/AA | 330000 | Y |
| 15722TE56 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2021 | 2021-06-01 | 2044-09-01 | 2.5 | 89.97 | 2027-09-01 | 100 | BAM | NR/AA | 550000 | Y |
| 15722TER8 | Deer Haven MUD No. 8 | Waller | Special district GO | Series 2021 | 2021-06-01 | 2031-09-01 | 2.5 | 98.811 | 2027-09-01 | 100 | BAM | NR/AA | 415000 | Y |
| 16171XAA4 | Rattan Creek ISD | Denton | School GO | Series 2024 | 2024-10-15 | 2028-02-15 | 4 | 105.792 |   |   | PSF | Aaa/AAA | 745000 | Y |
| 16171XAD8 | Rattan Creek ISD | Denton | School GO | Series 2024 | 2024-10-15 | 2030-02-15 | 5 | 114.547 |   |   | PSF | Aaa/AAA | 785000 | N |
| 16171XAK2 | Rattan Creek ISD | Denton | School GO | Series 2024 | 2024-10-15 | 2048-02-15 | 5 | 116.316 | 2034-02-15 | 100 | PSF | Aaa/AAA | 1130000 | N |
| 16171XBG0 | Rattan Creek ISD | Denton | School GO | Series 2024 | 2024-10-15 | 2038-02-15 | 5 | 105.139 | 2034-02-15 | 100 | PSF | Aaa/AAA | 1150000 | N |
| 16171XBN5 | Rattan Creek ISD | Denton | School GO | Series 2024 | 2024-10-15 | 2053-02-15 | 4 | 104.27 | 2034-02-15 | 100 | PSF | Aaa/AAA | 1140000 | N |
| 16171XDR4 | Rattan Creek ISD | Denton | School GO | Series 2017 | 2017-07-15 | 2036-02-15 | 4 | 107.175 | 2027-02-15 | 100 | PSF | Aaa/AAA | 2305000 | N |
| 16171XE28 | Rattan Creek ISD | Denton | School GO | Series 2017 | 2017-07-15 | 2044-02-15 | 5 | 108.2 | 2027-02-15 | 100 | PSF | Aaa/AAA | 5365000 | N |
| 16171XE51 | Rattan Creek ISD | Denton | School GO | Series 2017A | 2017-07-15 | 2045-02-15 | 5 | 112.351 | 2027-02-15 | 100 | PSF | Aaa/AAA | 3090000 | Y |
| 16171XEU6 | Rattan Creek ISD | Denton | School GO | Series 2017A | 2017-07-15 | 2039-02-15 | 5 | 105.471 | 2027-02-15 | 100 | PSF | Aaa/AAA | 3025000 | N |

… (1,681 more rows in the original file)
