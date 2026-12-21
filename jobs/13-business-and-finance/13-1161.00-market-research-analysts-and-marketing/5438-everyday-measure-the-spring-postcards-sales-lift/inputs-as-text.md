# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BRK26\_data\_notes.txt

[Open the file](inputs/BRK26_data_notes.txt) · text, 3 KB

```
BRK26 DATA NOTES
From: Nicholas Ramos, Retail Data
Pulled: Mon 4/13/2026, 7:40 am, from POS history (TLOG). Request DR-3381

--------------------------------------------------------------
1) BRK26_mail_file.csv      36,750 rows, one per rewards member
--------------------------------------------------------------
This is the list as it came back from the printer, holdout included.

MEMBER_ID   8 characters, leading zeros
SEG         ACT  = last purchase 0-6 months before the 2/9 list pull
            COOL = 7-12 months
            LAPS = 13-24 months
CELL        D15 = $15 off $75    P10 = 10% off    HOLD = not mailed
HYG         OK = good address
            S1 = moved, no forwarding (330)
            S2 = undeliverable as addressed (201)
            S3 = employee / house account (60)
            S1-S3 were suppressed before print, in all three cells.
HOME_STR    home store on the rewards account
ZIP5        mailing ZIP
SALES_24M   whole dollars, 24 months ending 2/9/2026

--------------------------------------------------------------
2) BRK26_pos_extract.csv    15,301 rows, one per ticket
--------------------------------------------------------------
All rewards tickets for anyone in the mail file (any HYG),
business dates 3/1/2026 to 4/11/2026, all 14 stores plus
will-call. No DIY Pro/contractor accounts; those weren't on the list.

TXN_NO      store-ticket
BUS_DATE    business date
STORE       where the ticket rang
MEMBER_ID   POS keeps this as a number, so no leading zeros here
TYPE        S = sale   R = return   V = voided at the register (zero $)
MERCH_AMT   merchandise before coupons. No sales tax, freight or
            barge charges. Negative on returns.
DISC_AMT    coupon dollars taken off the ticket. Negative on returns
            (we take back the matching share of the coupon).
            What the customer paid = MERCH_AMT - DISC_AMT.
PROMO_CD    BRK15 = spring postcard $15 off $75
            BRK10 = spring postcard 10% off
            SEN10 = senior day, first Wednesday
            PNT05 = $5 paint coupon    RWD05 = $5 rewards cert
            One code per ticket.
ORIG_TXN    on returns, the ticket being returned. If it was bought
            before 3/1 that ticket won't be in this file.

Control totals
  S    14,376 rows   MERCH   1,543,225.45   DISC   31,947.37
  R       876 rows   MERCH     -66,380.12   DISC   -1,009.89
  V        49 rows   MERCH           0.00   DISC        0.00

Stores: 01 Midtown  02 Dimond  03 Muldoon  04 Eagle River  05 Wasilla
06 Palmer  07 Soldotna  08 Homer  09 Fairbanks  10 Fairbanks West
11 North Pole  12 Kodiak  13 Juneau  14 Ketchikan

The coupon barcodes are unique but a handful of cards got handed around,
so you'll see a few BRK codes on members we didn't mail. That's real,
not a bad join.

Nick   nramos@turnagainhome.example   x4417
```

## BRK26\_mail\_file.csv

[Open the file](inputs/BRK26_mail_file.csv) · CSV table, 1.2 MB

| MEMBER\_ID | SEG | CELL | HYG | HOME\_STR | ZIP5 | SALES\_24M |
|---|---|---|---|---|---|---|
| 00010310 | ACT | P10 | OK | 05 | 99623 | 350 |
| 00010312 | COOL | D15 | OK | 03 | 99508 | 243 |
| 00010323 | LAPS | P10 | OK | 01 | 99501 | 42 |
| 00010328 | COOL | P10 | OK | 08 | 99603 | 113 |
| 00010330 | LAPS | D15 | OK | 01 | 99508 | 63 |
| 00010367 | COOL | D15 | OK | 10 | 99709 | 150 |
| 00010375 | ACT | P10 | OK | 07 | 99669 | 179 |
| 00010409 | ACT | D15 | OK | 06 | 99674 | 142 |
| 00010417 | LAPS | P10 | OK | 11 | 99705 | 204 |
| 00010430 | LAPS | HOLD | OK | 03 | 99508 | 62 |
| 00010440 | COOL | P10 | OK | 08 | 99603 | 51 |
| 00010452 | COOL | D15 | OK | 09 | 99712 | 81 |
| 00010467 | ACT | HOLD | OK | 06 | 99674 | 1128 |
| 00010474 | COOL | P10 | OK | 07 | 99611 | 508 |
| 00010490 | LAPS | D15 | OK | 08 | 99603 | 332 |
| 00010496 | COOL | D15 | OK | 02 | 99516 | 86 |
| 00010517 | LAPS | D15 | OK | 13 | 99801 | 224 |
| 00010530 | COOL | HOLD | OK | 05 | 99654 | 503 |
| 00010535 | COOL | P10 | OK | 01 | 99508 | 207 |
| 00010559 | COOL | D15 | OK | 05 | 99694 | 143 |
| 00010575 | ACT | P10 | OK | 05 | 99623 | 216 |
| 00010595 | ACT | D15 | OK | 02 | 99515 | 185 |
| 00010638 | ACT | D15 | OK | 13 | 99801 | 1742 |
| 00010684 | COOL | D15 | OK | 05 | 99654 | 161 |
| 00010688 | LAPS | HOLD | OK | 02 | 99502 | 120 |
| 00010713 | LAPS | D15 | OK | 01 | 99501 | 251 |
| 00010760 | ACT | HOLD | OK | 10 | 99709 | 1244 |
| 00010763 | ACT | P10 | OK | 03 | 99508 | 985 |
| 00010782 | ACT | P10 | OK | 01 | 99501 | 236 |
| 00010783 | LAPS | P10 | OK | 07 | 99669 | 106 |
| 00010806 | ACT | D15 | OK | 01 | 99508 | 624 |
| 00010811 | ACT | P10 | OK | 02 | 99507 | 580 |
| 00010814 | ACT | P10 | OK | 05 | 99623 | 138 |
| 00010850 | COOL | P10 | OK | 07 | 99669 | 62 |
| 00010856 | COOL | D15 | OK | 03 | 99508 | 211 |
| 00010894 | COOL | D15 | OK | 07 | 99669 | 181 |
| 00010915 | ACT | D15 | OK | 03 | 99504 | 160 |
| 00010988 | COOL | HOLD | OK | 07 | 99611 | 91 |
| 00011003 | ACT | P10 | OK | 05 | 99694 | 682 |
| 00011006 | COOL | D15 | OK | 01 | 99501 | 189 |
| 00011079 | ACT | P10 | OK | 03 | 99504 | 869 |
| 00011101 | ACT | D15 | OK | 05 | 99654 | 258 |
| 00011176 | LAPS | P10 | OK | 11 | 99705 | 35 |
| 00011177 | COOL | P10 | OK | 02 | 99516 | 58 |
| 00011206 | LAPS | P10 | OK | 10 | 99709 | 106 |
| 00011288 | COOL | P10 | OK | 05 | 99623 | 210 |
| 00011336 | COOL | D15 | OK | 10 | 99709 | 333 |
| 00011368 | LAPS | HOLD | OK | 01 | 99501 | 103 |
| 00011370 | LAPS | HOLD | OK | 05 | 99623 | 61 |
| 00011379 | COOL | P10 | OK | 05 | 99694 | 738 |
| 00011410 | ACT | P10 | OK | 03 | 99504 | 611 |
| 00011427 | LAPS | D15 | OK | 05 | 99654 | 138 |
| 00011499 | LAPS | D15 | OK | 03 | 99504 | 151 |
| 00011501 | ACT | HOLD | OK | 08 | 99603 | 81 |
| 00011512 | ACT | P10 | OK | 06 | 99674 | 473 |
| 00011536 | COOL | P10 | OK | 05 | 99623 | 273 |
| 00011538 | ACT | D15 | OK | 09 | 99712 | 192 |
| 00011544 | ACT | D15 | OK | 02 | 99516 | 508 |
| 00011557 | LAPS | HOLD | OK | 14 | 99901 | 38 |

… (36,691 more rows in the original file)

## BRK26\_measurement\_plan.docx

[Open the file](inputs/BRK26_measurement_plan.docx) · Word document, 38 KB

Turnagain Home & Lumber Co., Marketing. Version 2, January 29, 2026  
Owner: Melissa Perkins, Loyalty and Direct Marketing. Reviewed: Patrick Hunt (Marketing), Carol Soto (Finance), Nicholas Ramos (Retail Data)

##### What we want to know

The fall postcard (FFX25) lifted purchases overall, but it did not pay for itself, and the 5% holdout was too small to say which members it worked on. This time we split the list by how recently people shopped, test two offers, and hold out enough members to read each segment by itself. The results decide who gets the June postcard, and with which offer.

##### Offers and dates

| **Version** | **Offer**                                   | **POS code** | **Terms**                      |
|-------------|---------------------------------------------|--------------|--------------------------------|
| **D15**     | \$15 off a purchase of \$75 or more         | BRK15        | One use, in store or will-call |
| **P10**     | 10% off one purchase, \$50 maximum discount | BRK10        | One use, in store or will-call |

| **Date**                   | **Event**                                               |
|----------------------------|---------------------------------------------------------|
| **Mon Feb 9**              | List pulled and cells assigned at random within segment |
| **Mon Mar 2**              | Both versions enter the mail together                   |
| **Thu Mar 5 to Sat Apr 4** | Offer valid. This is also the response window           |
| **Sat Apr 11**             | Last day for returns to count                           |
| **Week of Apr 13**         | Readout                                                 |

##### List and cells

| **Segment (last purchase)**     | **D15** | **P10** | **Holdout** | **Total** |
|---------------------------------|---------|---------|-------------|-----------|
| **ACT, active (0-6 months)**    | 5,700   | 5,700   | 2,850       | 14,250    |
| **COOL, cooling (7-12 months)** | 4,100   | 4,100   | 3,050       | 11,250    |
| **LAPS, lapsed (13-24 months)** | 4,100   | 4,100   | 3,050       | 11,250    |
| **Total**                       | 13,900  | 13,900  | 8,950       | 36,750    |

Counts are before address hygiene. The whole file, holdout included, goes through hygiene at the printer, and suppressed records come out of all three cells. DIY rewards members only. Pro accounts are not on the list.

##### How we count

1.  Members are read in the cell they were assigned to, whether or not they used the coupon and whichever coupon they used.

2.  A buyer is a member with net merchandise above zero in the response window, at any store, coupon or not. Buyer rate is buyers divided by members in the cell.

3.  Returns posted through April 11 come off the original ticket if that ticket was in the window. Returns of anything bought outside the window are ignored.

4.  Net merchandise is capped at \$1,000 per member for the window, after returns, so one deck package does not decide a cell. Coupon dollars are not capped.

5.  Margin is 34% of net merchandise before coupons (Finance planning rate for 2026), less all coupon dollars on those tickets. Coupon dollars come off margin. They are not a campaign cost.

6.  Each mailed cell is compared with the holdout in its own segment. Incremental margin per piece is margin per member mailed minus margin per member held out.

7.  Totals are built up from the segments, weighted by pieces mailed. Do not compare all mailed with all held out, because the holdout is a bigger share of some segments than others.

8.  Buyer-rate lift is tested with a two-sided, two-proportion z-test at 90% confidence. Show a 90% range around incremental margin per piece as well.

9.  Campaign cost is outside spend: design, print, list work, mailing and postage, spread evenly over every piece mailed. Staff time is left out. Return on spend is (incremental margin minus cost) divided by cost.

##### What earns a place in the June drop

An offer goes to a segment in June if its buyer-rate lift clears 90% and its incremental margin per piece is more than its cost per piece. If both offers pass in the same segment, take the one with the higher net margin per piece. A segment with no passing offer sits out June. We give no credit for purchases after the window, so call out anything that looks worth a retest later in the year.

June uses the same list build, and any segment we mail keeps a holdout of the same size as this one.

## BRK26\_pos\_extract.csv

[Open the file](inputs/BRK26_pos_extract.csv) · CSV table, 714 KB

| TXN\_NO | BUS\_DATE | STORE | MEMBER\_ID | TYPE | MERCH\_AMT | DISC\_AMT | PROMO\_CD | ORIG\_TXN |
|---|---|---|---|---|---|---|---|---|
| 07-087654 | 2026-03-01 | 07 | 976605 | S | 52.78 | 0.00 |   |   |
| 04-030565 | 2026-03-01 | 04 | 709292 | S | 27.99 | 0.00 |   |   |
| 05-055846 | 2026-03-01 | 05 | 711795 | S | 354.73 | 0.00 |   |   |
| 11-064369 | 2026-03-01 | 11 | 987184 | S | 38.18 | 0.00 |   |   |
| 05-055866 | 2026-03-01 | 05 | 739995 | S | 38.18 | 0.00 |   |   |
| 09-073940 | 2026-03-01 | 09 | 832212 | S | 162.27 | 0.00 |   |   |
| 01-025178 | 2026-03-01 | 01 | 770736 | S | 61.74 | 0.00 |   |   |
| 13-023000 | 2026-03-01 | 13 | 51606 | S | 27.87 | 0.00 |   |   |
| 02-032519 | 2026-03-01 | 02 | 209636 | S | 46.19 | 0.00 |   |   |
| 01-025183 | 2026-03-01 | 01 | 826368 | S | 79.66 | 0.00 |   |   |
| 14-045136 | 2026-03-01 | 14 | 505164 | S | 236.81 | 0.00 |   |   |
| 04-030589 | 2026-03-01 | 04 | 993087 | S | 104.02 | 0.00 |   |   |
| 02-032527 | 2026-03-01 | 02 | 82737 | S | 24.49 | 0.00 |   |   |
| 11-064393 | 2026-03-01 | 11 | 980089 | S | 87.11 | 0.00 |   |   |
| 08-030115 | 2026-03-01 | 08 | 171383 | S | 52.38 | 0.00 |   |   |
| 02-032554 | 2026-03-01 | 02 | 878729 | S | 29.93 | 0.00 |   |   |
| 01-025203 | 2026-03-01 | 01 | 393105 | S | 45.17 | 0.00 |   |   |
| 02-032560 | 2026-03-01 | 02 | 280539 | S | 39.04 | 0.00 |   |   |
| 05-055873 | 2026-03-01 | 05 | 737319 | S | 447.37 | 0.00 |   |   |
| 02-032566 | 2026-03-01 | 02 | 388873 | S | 27.08 | 0.00 |   |   |
| 01-025237 | 2026-03-01 | 01 | 100694 | S | 29.84 | 0.00 |   |   |
| 10-080139 | 2026-03-01 | 10 | 401748 | S | 78.70 | 0.00 |   |   |
| 07-087683 | 2026-03-01 | 07 | 582348 | S | 119.89 | 0.00 |   |   |
| 05-055892 | 2026-03-01 | 05 | 361567 | S | 13.44 | 0.00 |   |   |
| 05-055899 | 2026-03-01 | 05 | 633970 | S | 72.24 | 0.00 |   |   |
| 02-032581 | 2026-03-01 | 02 | 344290 | S | 36.72 | 0.00 |   |   |
| 03-032641 | 2026-03-01 | 03 | 121002 | S | 26.18 | 0.00 |   |   |
| 05-055917 | 2026-03-01 | 05 | 851867 | S | 29.60 | 0.00 |   |   |
| 10-080176 | 2026-03-01 | 10 | 549966 | S | 158.28 | 0.00 |   |   |
| 14-045169 | 2026-03-01 | 14 | 528138 | S | 31.61 | 0.00 |   |   |
| 05-055920 | 2026-03-01 | 05 | 642356 | S | 77.76 | 0.00 |   |   |
| 07-087714 | 2026-03-01 | 07 | 62339 | S | 23.22 | 0.00 |   |   |
| 06-032483 | 2026-03-01 | 06 | 137647 | S | 214.49 | 0.00 |   |   |
| 02-032602 | 2026-03-01 | 02 | 374668 | S | 91.49 | 0.00 |   |   |
| 14-045200 | 2026-03-01 | 14 | 966941 | S | 115.35 | 0.00 |   |   |
| 01-025248 | 2026-03-01 | 01 | 32805 | S | 52.90 | 0.00 |   |   |
| 04-030594 | 2026-03-01 | 04 | 430510 | S | 68.87 | 0.00 |   |   |
| 06-032504 | 2026-03-01 | 06 | 674126 | S | 119.72 | 0.00 |   |   |
| 03-032675 | 2026-03-01 | 03 | 831701 | S | 72.56 | 0.00 |   |   |
| 02-032606 | 2026-03-01 | 02 | 590993 | S | 144.69 | 0.00 |   |   |
| 02-032633 | 2026-03-01 | 02 | 667118 | S | 42.93 | 0.00 |   |   |
| 02-032658 | 2026-03-01 | 02 | 297576 | S | 63.64 | 0.00 |   |   |
| 03-032687 | 2026-03-01 | 03 | 128008 | S | 29.40 | 0.00 |   |   |
| 09-073955 | 2026-03-01 | 09 | 795241 | S | 133.07 | 0.00 |   |   |
| 09-073988 | 2026-03-01 | 09 | 273363 | S | 20.87 | 0.00 |   |   |
| 03-032710 | 2026-03-01 | 03 | 705592 | S | 39.31 | 0.00 |   |   |
| 04-030613 | 2026-03-01 | 04 | 848328 | S | 113.30 | 0.00 |   |   |
| 01-025277 | 2026-03-01 | 01 | 505148 | S | 279.93 | 0.00 |   |   |
| 09-073992 | 2026-03-01 | 09 | 145435 | S | 110.89 | 0.00 |   |   |
| 02-032697 | 2026-03-01 | 02 | 984485 | S | 81.41 | 0.00 |   |   |
| 11-064426 | 2026-03-01 | 11 | 619270 | S | 111.95 | 0.00 |   |   |
| 11-064455 | 2026-03-01 | 11 | 955864 | S | 80.73 | 0.00 |   |   |
| 05-055958 | 2026-03-01 | 05 | 872025 | S | 183.49 | 0.00 |   |   |
| 01-025280 | 2026-03-01 | 01 | 450577 | S | 34.40 | 0.00 |   |   |
| 03-032720 | 2026-03-01 | 03 | 188329 | S | 190.79 | 0.00 |   |   |
| 07-087725 | 2026-03-01 | 07 | 167528 | S | 500.87 | 0.00 |   |   |
| 08-030129 | 2026-03-01 | 08 | 537429 | S | 254.14 | 0.00 |   |   |
| 05-055962 | 2026-03-01 | 05 | 412694 | S | 64.01 | 0.00 |   |   |
| 02-032732 | 2026-03-01 | 02 | 932695 | S | 42.25 | 0.00 |   |   |

… (15,242 more rows in the original file)

## FFX25\_mailer\_readout.xlsx

[Open the file](inputs/FFX25_mailer_readout.xlsx) · Excel workbook, 14 KB

**Sheet: Readout**

| FFX25 Fall Fix-Up Postcard: Readout |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prepared by Evelyn Kim for Patrick Hunt. October 24, 2025 |   |   |   |   |   |   |
| The fall postcard brought in about 470 extra buyers but did not pay for itself. |   |   |   |   |   |   |
| Members we mailed were 1.9 points more likely to buy than members we held out. That lift clears our 90% test. The extra margin came to \$0.37 a piece against a cost of \$0.82, so we finished about \$10,800 behind. |   |   |   |   |   |   |
| Segment | Pieces mailed | Buyer rate, mailed | Buyer rate, holdout | Lift (pts) | Incremental margin per piece | Return on spend |
| ACT, active (0-6 months) | 10420 | 0.412 | 0.3978 | 1.4186 | -0.04 | -1.049 |
| COOL, cooling (7-12 months) | 6915 | 0.179 | 0.1456 | 3.3427 | 0.9714 | 0.1907 |
| LAPS, lapsed (13-24 months) | 6975 | 0.081 | 0.0681 | 1.2884 | 0.3874 | -0.5252 |
| Total | 24310 | 0.2508 | 0.2315 | 1.9285 | 0.3703 | -0.5461 |
| Total buyer rates are weighted by pieces mailed. No single segment clears 90% by itself. |   |   |   |   |   |   |
| What we recommend |   |   |   |   |   |   |
| 1. Do not repeat this mailing to the whole list. At this cost and offer it loses money. |   |   |   |   |   |   |
| 2. Before the next one, hold out enough members in each segment to see who responds. The cooling group looks best here, but 364 held-out members is too few to be sure. |   |   |   |   |   |   |
| 3. Test a second offer. Active members used the most coupons and bought about as much as they would have anyway. |   |   |   |   |   |   |

**Sheet: Results**

| FFX25 Fall Fix-Up Postcard: results by segment |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Offer valid Thu 9/11/2025 to Sat 10/11/2025. Returns through 10/18/2025. Blue = from the matchback, black = calculated. |   |   |   |   |   |   |   |   |   |   |
| Segment | Cell | Members (after hygiene) | Buyers | Coupon users | Net merch \$ (capped) | Coupon \$ | Buyer rate | Coupon use rate | Net merch per member | Margin per member |
| ACT, active (0-6 months) | Mailed | 10420 | 4293 | 1066 | 667230 | 17714 | 0.412 | 0.1023 | 64.0336 | 20.0714 |
| ACT, active (0-6 months) | Holdout | 548 | 218 | 0 | 32606 | 65 | 0.3978 | n/a | 59.5 | 20.1114 |
| COOL, cooling (7-12 months) | Mailed | 6915 | 1238 | 497 | 160428 | 6592.4 | 0.179 | 0.0719 | 23.2 | 6.9347 |
| COOL, cooling (7-12 months) | Holdout | 364 | 53 | 0 | 6443 | 20 | 0.1456 | n/a | 17.7005 | 5.9632 |
| LAPS, lapsed (13-24 months) | Mailed | 6975 | 565 | 249 | 74632 | 3180 | 0.081 | 0.0357 | 10.6999 | 3.1821 |
| LAPS, lapsed (13-24 months) | Holdout | 367 | 25 | 0 | 3046 | 10 | 0.0681 | n/a | 8.2997 | 2.7947 |
| Lift against holdout |   |   |   |   |   |   |   |   |   |   |
| Segment | Pieces mailed | Buyer-rate lift (pts) | z | Clears 90%? | Extra buyers | Incremental margin per piece | Cost per piece | Net per piece | Net \$ | Return on spend |
| ACT, active (0-6 months) | 10420 | 1.4186 | 0.6578 | No | 147.817 | -0.04 | 0.8159 | -0.8558 | -8917.71 | -1.049 |
| COOL, cooling (7-12 months) | 6915 | 3.3427 | 1.6273 | No | 231.146 | 0.9714 | 0.8159 | 0.1556 | 1075.63 | 0.1907 |
| LAPS, lapsed (13-24 months) | 6975 | 1.2884 | 0.8849 | No | 89.8638 | 0.3874 | 0.8159 | -0.4285 | -2988.49 | -0.5252 |
| Total (segments weighted by pieces) | 24310 | 1.9285 | 1.6975 | Yes | 468.827 | 0.3703 | 0.8159 | -0.4455 | -10830.6 | -0.5461 |

**Sheet: Cost**

| FFX25 campaign cost and planning inputs |   |   |
|---|---|---|
| Item | Amount | Source |
| Design | 2860 | Little Campbell inv. 0574 |
| List work and hygiene | 395 | Ship Creek inv. 23960 |
| Prepress, one version | 145 | Ship Creek inv. 23960 |
| Print | 4473.04 | Ship Creek inv. 23960 |
| Variable data, presort and delivery | 2042.04 | Ship Creek inv. 23960 |
| Postage | 9918.48 | Ship Creek inv. 23960 |
| Total outside cost | 19833.6 |   |
| Pieces mailed | 24310 |   |
| Cost per piece | 0.8159 |   |
| Planning margin rate | 0.34 | Finance, C. Soto |

**Sheet: Notes**

| Notes |   |
|---|---|
| 1. | One offer, \$10 off \$50, all segments. Mailed Mon 9/8/2025. |
| 2. | Holdout was 5% of the list, drawn at random within segment. |
| 3. | Buyer = member with net merchandise above zero in the window, any store, coupon or not. |
| 4. | Returns through 10/18 taken off the original ticket. Net merchandise capped at \$1,000 per member. |
| 5. | Margin = net merchandise before coupons x planning rate, less coupon dollars. |
| 6. | Total is built from segments, each against its own holdout, weighted by pieces. |
| 7. | PFD deposits landed inside the window. Mailed and held-out members both got them, so the lift still reads, but buyer rates run high for the time of year. |
| 8. | Suppressed addresses and house accounts removed from mailed and holdout. |
| 9. | No range shown on margin. With holdouts this small the segment ranges are too wide to use. |

## INV\_0612\_LittleCampbell\_BRK26.pdf

[Open the file](inputs/INV_0612_LittleCampbell_BRK26.pdf) · PDF, 3 KB

```
Little Campbell Design
3400 Spenard Road, Suite 5, Anchorage, AK 99503
(907) 555-0173   studio@littlecampbell.example
INVOICE
Bill to
Turnagain Home & Lumber Co.
Attn: Charles Mejia, Marketing Production
6200 Old Seward Hwy
Anchorage, AK 99518
Invoice: 0612
Date: February 17, 2026
Project: BRK26 spring postcard
Customer PO: MK-26-0109
Terms: Net 30
Contact: Hector Payne
Description
Qty
Unit
Amount
Concept and layout, 6 x 9 postcard, hours
18
110.00
1,980.00
Second offer version and coupon panel, hours
5
110.00
550.00
Photo retouching (roof, gutter and deck shots), hours
6
95.00
570.00
Copy edit and final mechanicals, hours
4
110.00
440.00
Subtotal
3,540.00
Sales tax (none, Municipality of Anchorage)
0.00
Total due
$3,540.00
One round of revisions included. Files released to Ship Creek Print & Mail on February 13, 2026.
```

## INV\_24871\_ShipCreek\_BRK26.pdf

[Open the file](inputs/INV_24871_ShipCreek_BRK26.pdf) · PDF, 3 KB

```
Ship Creek Print & Mail
1120 E. Whitney Road, Anchorage, AK 99501
(907) 555-0148   billing@shipcreekprint.example
INVOICE
Bill to
Turnagain Home & Lumber Co.
Attn: Charles Mejia, Marketing Production
6200 Old Seward Hwy
Anchorage, AK 99518
Invoice: 24871
Date: March 6, 2026
Job: 26-0233 / BRK26 postcards
Customer PO: MK-26-0117
Terms: Net 30
Account rep: Vernon Montgomery
Description
Qty
Unit
Amount
List intake, CASS certification and NCOALink, 36,750 records (mail + holdout)
1
395.00
395.00
Digital prepress and proofs, two versions
2
145.00
290.00
6 x 9 postcard, 4/4, 100# gloss cover, UV one side. Version D15
13,671
0.1840
2,515.46
6 x 9 postcard, 4/4, 100# gloss cover, UV one side. Version P10
13,688
0.1840
2,518.59
Variable data: address, IMb and unique coupon barcode
27,359
0.0480
1,313.23
Presort, tray, tag and deliver to Anchorage P&DC
27,359
0.0360
984.92
Postage, USPS Marketing Mail automation letters, average per piece as entered (PS
Form 3602 attached to job ticket)
27,359
0.4080
11,162.47
Subtotal
19,179.67
Sales tax (none, Municipality of Anchorage)
0.00
Total due
$19,179.67
Entered at the BMEU Monday, March 2, 2026: 27,359 pieces (13,671 D15 and 13,688 P10).
Records failing hygiene were dropped from both versions and from the holdout file before print. See HYG field on the returned
list.
Postage is passed through at cost.
```
