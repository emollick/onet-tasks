# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FI-114\_ladder\_trading\_standards.docx

[Open the file](inputs/FI-114_ladder_trading_standards.docx) · Word document, 38 KB

#### California Municipal Ladder Program: Trading Standards

Calloway Pacific Securities, LLC, Fixed Income Trading, Los Angeles  
Desk procedure FI-114, revision 7, effective March 2, 2026  
Owner: Margaret Cooper, Head of Municipal Trading. Compliance review: Graciela Alvarado

##### 1. What the program buys

- Bonds of California issuers, exempt from federal and California income tax. No bonds subject to AMT. No territories.

- Rated A2/A or better by both Moody's and S&P. Where the two differ, use the lower. For insured bonds use the underlying rating.

- Pre-refunded bonds escrowed in SLGS or Treasuries are carried as AAA whatever the agencies show.

- Coupon of 4% or higher, priced at par or better. No zeros or capital appreciation bonds.

- No optional call inside 24 months of settlement.

- Nothing more than 5 bp through the AAA scale. Compare the yield to worst with the scale for the year the bond is priced to.

##### 2. Rungs and targets

- A rung is a calendar year of stated maturity. A pre-refunded bond sits in the year of its redemption date.

- The gap in a rung is the account's target par less par already held there. Fill to target in 5M pieces and do not go over.

- Gaps under 20M wait for the next round.

##### 3. Limits by account

- Any one issuer: no more than 12% of account par in a 10-year ladder, 24% in a 5-year ladder. The State of California counts like any other issuer. Each obligor behind a conduit is its own issuer.

- Bonds rated below Aa3/AA- by either agency: no more than 30% of account par.

- Measure both on par after the day's purchases. Pre-refunded bonds count toward neither.

- Client restrictions on the account sheet apply on top of these.

- Leave at least \$2,500 cash in every account after net money. If cash will not cover every gap, the shortest open rung is the one left short.

##### 4. Choosing and allocating

- Work the longest rung first and come down the ladder. Within a rung, take accounts in the day's rotation order.

- Each account gets the best yield to worst still on offer that it is allowed to hold. Offerings within 2 bp of each other are a trader's call; take the cleaner fill.

- Keep a rung to one CUSIP where possible. Split when the better block is too small or a limit stops you. No piece under 20M, and no more than two CUSIPs in a rung (three when the gap is 100M or more).

- Dealer minimums apply to our total purchase of that offering, not to each account. Take an AON block only if all of it can be placed the same day.

- If the same CUSIP is offered in more than one place, buy the cheaper offering first.

##### 5. Pricing

- Regular way, T+1. Accrued interest on a 30/360 basis to settlement date.

- Yield quotes convert to a dollar price at the lower of the price to call and the price to maturity, truncated to three decimals.

- The program is fee-based. No markup is added: accounts are allocated at the dealer's price. BondHarbor prices are all-in.

##### 6. The buy workbook

One Excel workbook per trade date with two tabs. The trading assistant releases the buys to the dealers from the first and Operations books the accounts from the second.

| Tab        | Contents                                                                                                                                                                                                                                                                                         |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Buy list   | One line per offering bought, grouped by dealer with dealer totals: dealer, CUSIP, issuer, coupon, maturity, call, ratings, par, price, yield to worst and the date it is priced to, spread to AAA, principal, accrued, net money.                                                               |
| Allocation | One line per account and CUSIP: account, rung, CUSIP, issuer, par, price, principal, accrued, net money. For each account, cash before, net money spent, cash after, percent in the largest issuer and percent below Aa3/AA-. Note any gap of 20M or more left unfilled or part-filled, and why. |

"M" means \$1,000 of par throughout.

## aaa\_muni\_scale\_0812\_close.csv

[Open the file](inputs/aaa_muni_scale_0812_close.csv) · CSV table, 1 KB

| Pacific Municipal Data AAA GO scale | Close 08/12/2026 | 5% coupon, yield % |
|---|---|---|
| Year | Yield | Change\_bp |
| 2027 | 2.32 | 0 |
| 2028 | 2.30 | 0 |
| 2029 | 2.31 | -1 |
| 2030 | 2.36 | -1 |
| 2031 | 2.43 | 0 |
| 2032 | 2.52 | 0 |
| 2033 | 2.62 | 1 |
| 2034 | 2.74 | 1 |
| 2035 | 2.87 | 1 |
| 2036 | 3.01 | 2 |

## bondharbor\_ats\_export\_20260813.csv

[Open the file](inputs/bondharbor_ats_export_20260813.csv) · CSV table, 4 KB

| OfferID | CUSIP | State | Issuer | Coupon | Maturity | NextCallDate | NextCallPrice | Moodys | SP | Insurer | UndMoodys | UndSP | FedTax | AMT | BQ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BH2260486 | 04273KJN8 | CA | ARROYO VERDE USD GO | 5.000 | 08/01/2036 |   |   | Aa2 | AA |   |   |   | Exempt | N | N |
| BH2260509 | 12705CKX3 | CA | CABRILLO SHORES USD GO | 5.000 | 08/01/2028 |   |   | Aa3 | AA- |   |   |   | Exempt | N | N |
| BH2260572 | 13063DJW9 | CA | CALIFORNIA ST GO | 5.000 | 11/01/2034 |   |   | Aa2 | AA- |   |   |   | Exempt | N | N |
| BH2260644 | 13063DR42 | CA | CALIFORNIA ST GO | 4.000 | 09/01/2033 | 09/01/2029 | 100.000 | Aa2 | AA- |   |   |   | Exempt | N | N |
| BH2260678 | 13063DR83 | CA | CALIFORNIA ST GO | 1.750 | 11/01/2031 |   |   | Aa2 | AA- |   |   |   | Taxable | N | N |
| BH2260708 | 13063DTH1 | CA | CALIFORNIA ST GO | 5.000 | 09/01/2036 |   |   | Aa2 | AA- |   |   |   | Exempt | N | N |
| BH2260734 | 21976RFB7 | CA | CORONA FLATS RDA SUCCESSOR TABS | 5.000 | 08/01/2030 |   |   | A2 | A |   |   |   | Exempt | N | N |
| BH2260746 | 22149BSF9 | CA | COSTA BRISA SAN DIST | 5.000 | 07/01/2027 |   |   | Aa1 | AA+ |   |   |   | Exempt | N | N |
| BH2260828 | 22304XZP2 | CA | COVINA HEIGHTS USD GO | 2.250 | 08/01/2035 | 08/01/2030 | 100.000 | Aa2 | AA- |   |   |   | Exempt | N | N |
| BH2260847 | 24539CMU4 | CA | DEL CARMEL CCD GO CAP APPREC | 0.000 | 08/01/2032 |   |   | Aa1 | AA |   |   |   | Exempt | N | N |
| BH2260850 | 27304FC83 | CA | EAST FOOTHILL MWD | 5.000 | 07/01/2034 |   |   | Aa1 | AAA |   |   |   | Exempt | N | N |
| BH2260880 | 38122GAZ0 | CA | GOLDEN ST HOSP FIN AUTH-SANTA ROSALIA HLTH | 5.000 | 11/15/2032 |   |   | A1 | A+ |   |   |   | Exempt | N | N |
| BH2260904 | 38122SC41 | CA | GOLDEN ST HOSP FIN AUTH-MERCY VALE | 5.000 | 12/01/2028 |   |   | Baa1 | BBB+ |   |   |   | Exempt | N | N |
| BH2260932 | 38217URU8 | CA | GOLDEN WEST UNIV SYS REV | 5.000 | 11/01/2029 |   |   | Aa3 | AA- |   |   |   | Exempt | N | N |
| BH2261021 | 38217UYW6 | CA | GOLDEN WEST UNIV SYS REV | 5.000 | 11/01/2035 |   |   | Aa3 | AA- |   |   |   | Exempt | N | N |
| BH2261049 | 40065GJZ6 | GU | GUAM PWR SYS REV | 5.000 | 10/01/2033 |   |   | Baa2 | BBB |   |   |   | Exempt | N | N |
| BH2261054 | 45765YV85 | CA | INYO VALLEY IRRIG DIST COP | 4.000 | 09/01/2029 |   |   | A2 | A |   |   |   | Exempt | N | N |
| BH2261078 | 61237LKY5 | CA | MONTE CLARO ELEC REV | 5.000 | 07/01/2036 | 07/01/2034 | 100.000 | Aa3 | AA- |   |   |   | Exempt | N | N |
| BH2261089 | 66733NCC6 | CA | NORTHVALE WTR AGY REV | 5.000 | 06/01/2030 |   |   | Aa2 | AA |   |   |   | Exempt | N | N |
| BH2261169 | 66733NHY3 | CA | NORTHVALE WTR AGY REV | 5.000 | 06/01/2034 |   |   | Aa2 | AA |   |   |   | Exempt | N | N |
| BH2261248 | 67142HB58 | CA | OAK HOLLOW USD GO | 5.000 | 08/01/2033 | 08/01/2031 | 100.000 | NR | AA | BAM | A1 | A+ | Exempt | N | N |
| BH2261290 | 72812ECE4 | CA | PLAYA SERENA ESD GO | 5.000 | 08/01/2035 |   |   | Aa1 | AA |   |   |   | Exempt | N | Y |
| BH2261332 | 74529TE33 | CA | PUENTE ALTA UHSD GO | 5.000 | 08/01/2031 |   |   | Aa3 | AA- |   |   |   | Exempt | N | N |
| BH2261375 | 74529TX73 | CA | PUENTE ALTA UHSD GO | 5.000 | 08/01/2027 |   |   | Aa3 | AA- |   |   |   | Exempt | N | Y |
| BH2261438 | 79682BY24 | CA | SAN BENICIO HARBOR DIST REV | 5.000 | 08/01/2031 |   |   | A2 | A+ |   |   |   | Exempt | N | N |
| BH2261473 | 79885RL93 | CA | SAN TOMAS USD GO | 3.000 | 08/01/2036 | 08/01/2034 | 100.000 | Aaa | AA+ |   |   |   | Exempt | N | N |
| BH2261521 | 80168WEM7 | CA | SANTA ELVIRA WTR DIST | 4.000 | 07/01/2032 |   |   | Aa2 | AA+ |   |   |   | Exempt | N | N |
| BH2261594 | 92278VHS5 | CA | VENTANA HILLS CFD #4 SPL TAX | 4.000 | 09/01/2030 |   |   | NR | NR |   |   |   | Exempt | N | N |

… (more columns in the original file)

## cordell\_pryor\_offerings\_0813.pdf

[Open the file](inputs/cordell_pryor_offerings_0813.pdf) · PDF, 4 KB

```
CORDELL PRYOR CAPITAL MARKETS
California tax-exempt offerings, Thursday, August 13, 2026, 7:15 AM PT. Regular way, settle 8/14/2026. Firm until 1:30 PM PT.
Stephanie Anderson, Municipal Sales, Los Angeles, (213) 555-0148. All quotes are yield to worst, net. Par in $000.
Par
Issuer
CUSIP
Coupon
Maturity
Optional call
Moody's / S&P
Yield
To
Min
Comment
150
CALIFORNIA ST GO
13063DRK6
5.000
10/1/29
Non-call
Aa2/AA-
2.40
Mat
25
100
COSTA BRISA SAN DIST
22149BZQ7
5.000
7/1/33
Non-call
Aa1/AA+
2.68
Mat
25
85
COVINA HEIGHTS USD GO
22304XY81
5.000
8/1/32
Non-call
Aa2/AA-
2.61
Mat
25
50
DEL CARMEL CCD GO
24539CUZ4
5.000
8/1/28
Non-call
Aa1/AA
2.36
Mat
25
50
INYO VALLEY IRRIG DIST COP
45765YUX1
5.000
9/1/34
9/1/32 @ 100
A2/A
3.01
Call
25
65
LOMAS ALTAS CCD GO
54162LNH3
4.000
8/1/34
8/1/27 @ 100
Aa2/AA+
3.05
Call
25
50
LOS ROBLES PFA LEASE REV
54548QXX1
5.000
6/1/31
Non-call
A1/A+
2.69
Mat
50
AON
125
LOS ROBLES PFA LEASE REV
54548QG93
5.000
6/1/36
6/1/34 @ 100
A1/A+
3.29
Call
25
75
MESA LINDA CCD GO
59062PJ30
5.000
8/1/36
8/1/34 @ 100
Aa1/AA+
3.06
Call
25
100
MONTE CLARO ELEC REV
61237LJF8
5.000
7/1/30
Non-call
Aa3/AA-
2.48
Mat
25
50
OAK HOLLOW USD GO
67142HX88
4.000
8/1/27
Non-call
A1/A+
2.52
Mat
25
BAM insured AA, und. shown
100
PUENTE ALTA UHSD GO
74529TNA7
5.000
8/1/33
8/1/30 @ 100
Aa3/AA-
2.77
Call
25
100
RANCHO CORDERO USD GO
75212MBY2
5.000
8/1/31
Non-call
Aa2/AA-
2.56
Mat
25
100
SIERRA DEL ORO ARPT REV
82634DDF7
5.000
5/1/35
Non-call
A1/A+
3.36
Mat
25
AMT
100
TRES PINOS JUHSD GO
89471JG62
5.000
8/1/35
8/1/33 @ 100
Aa3/A+
3.08
Call
25
AGM insured AA, und. shown
60
VALLE DORADO USD GO
91913VCJ3
5.000
8/1/36
8/1/34 @ 100
A1/A+
3.22
Call
25
BAM insured AA, und. shown
150
VENTANA HILLS CFD #4 SPL TAX
92278VFP3
5.000
9/1/36
9/1/33 @ 100
NR/NR
3.88
Call
25
Subject to prior sale and change in price. Trades above the minimum in 5M increments. AON: all or none. Dealer may own or have an interest in the securities listed.
```

## halvorsen\_brandt\_offerings\_0813.xlsx

[Open the file](inputs/halvorsen_brandt_offerings_0813.xlsx) · Excel workbook, 7 KB

**Sheet: CA TE 0813**

| HALVORSEN BRANDT &amp; CO.  \|  Municipal Trading, San Francisco |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| California offerings  8/13/2026  7:05 AM PT.  Settle 8/14/2026.  Firm to 1:30 PM PT.  Sizes in \$000.  Prices net. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Offered (M) | CUSIP | Issuer | Cpn | Maturity | Call date | Call px | Moody's | S&amp;P | Price | YTW | YTM | Min (M) | Remarks |
| 60 | 54162LA79 | LOMAS ALTAS CCD GO | 5 | 2027-08-01 |   |   | Aa2 | AA+ | 102.481 | 2.38 | 2.38 | 25 |   |
| 100 | 13063DPC6 | CALIFORNIA ST GO | 5 | 2027-09-01 |   |   | Aa2 | AA- | 102.713 | 2.361 | 2.361 | 25 |   |
| 100 | 80168WG37 | SANTA ELVIRA WTR DIST | 5 | 2028-07-01 |   |   | Aa2 | AA+ | 104.844 | 2.35 | 2.35 | 25 |   |
| 100 | 27304FKK7 | EAST FOOTHILL MWD | 5 | 2029-07-01 |   |   | Aa1 | AAA | 107.51 | 2.29 | 2.29 | 50 |   |
| 80 | 72812EUU8 | PLAYA SERENA ESD GO | 5 | 2029-08-01 |   |   | Aa1 | AA | 107.483 | 2.37 | 2.37 | 25 |   |
| 75 | 13063DRK6 | CALIFORNIA ST GO | 5 | 2029-10-01 |   |   | Aa2 | AA- | 107.699 | 2.43 | 2.43 | 25 |   |
| 65 | 22304XEH3 | COVINA HEIGHTS USD GO | 5 | 2030-08-01 |   |   | Aa2 | AA- | 109.536 | 2.46 | 2.46 | 25 |   |
| 110 | 22149BU25 | COSTA BRISA SAN DIST | 5 | 2031-07-01 |   |   | Aa1 | AA+ | 111.367 | 2.51 | 2.51 | 25 |   |
| 100 | 73538ADS1 | PORT OF ALAMAR BAY REV | 5 | 2031-08-01 |   |   | Aa2 | AA | 109.788 | 2.87 | 2.87 | 25 | AMT |
| 40 | 38217UBY7 | GOLDEN WEST UNIV SYS REV | 5 | 2032-11-01 |   |   | Aa3 | AA- | 113.5 | 2.63 | 2.63 | 25 |   |
| 25 | 21976RP91 | CORONA FLATS RDA SUCCESSOR TABS | 5 | 2033-08-01 |   |   | A2 | A | 113.087 | 2.91 | 2.91 | 25 |   |
| 60 | 79885RN26 | SAN TOMAS USD GO | 5 | 2033-08-01 |   |   | Aaa | AA+ | 114.784 | 2.66 | 2.66 | 25 |   |
| 70 | 75212MC88 | RANCHO CORDERO USD GO | 5 | 2034-08-01 |   |   | Aa2 | AA- | 114.913 | 2.89 | 2.89 | 25 |   |
| 125 | 38122SM57 | GOLDEN ST HOSP FIN AUTH-MERCY VALE | 5 | 2034-12-01 | 2031-12-01 | 100 | Baa1 | BBB+ | 107.34 | 3.47 | 3.953 | 25 |   |
| 85 | 61237LGG9 | MONTE CLARO ELEC REV | 5 | 2035-07-01 |   |   | Aa3 | AA- | 115.318 | 3.02 | 3.02 | 25 |   |
| 300 | 05682NRD7 | BAHIA GRANDE TRANSIT DIST SALES TAX | 5 | 2036-07-01 |   |   | Aa1 | AA+ | 116.709 | 3.03 | 3.03 | 300 | AON |
| 150 | 12705CTY2 | CABRILLO SHORES USD GO | 5 | 2036-08-01 | 2035-08-01 | 100 | Aa3 | AA- | 114.348 | 3.15 | 3.299 | 25 |   |
| 100 | 13063DE20 | CALIFORNIA ST GO | 4 | 2036-10-01 | 2033-10-01 | 100 | Aa2 | AA- | 104.736 | 3.25 | 3.442 | 25 |   |
| 100 | 38122GGH4 | GOLDEN ST HOSP FIN AUTH-SANTA ROSALIA HLTH | 5 | 2036-11-15 | 2033-11-15 | 100 | A1 | A+ | 110.202 | 3.4 | 3.789 | 25 |   |
| Subject to prior sale. Increments of 5M above the minimum. AON = all or none. |   |   |   |   |   |   |   |   |   |   |   |   |   |

## ladder\_accounts\_0813.xlsx

[Open the file](inputs/ladder_accounts_0813.xlsx) · Excel workbook, 13 KB

**Sheet: Open accounts**

| California Municipal Ladder Program: accounts with cash to invest |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Trade date Thursday 8/13/2026. Cash and positions as of close 8/12/2026. 8/1 maturities and July/August calls are already out of positions and in cash. |   |   |   |   |   |   |   |   |   |   |   |
| Rotation today | Account | Registration | Advisor | Ladder | Target par per rung | Maturities paid 8/1 | Calls paid Jul-Aug | Coupons and deposits | Cash available 8/13 | Client restrictions | Remarks |
| 1 | 4471-2083 | Rev living trust | Lawrence Clark | 10 yr (2027-2036) | 50000 | 50000 | 50000 | 17482.8 | 117483 | None |   |
| 2 | 4471-3316 | Family trust | Leticia Jones | 10 yr (2027-2036) | 100000 | 100000 | 50000 | 26861.3 | 176861 | None | Holds Monte Claro 7/1/32, refunded to 7/1/28 |
| 3 | 4480-0927 | JTWROS | Angela Allen | 5 yr (2027-2031) | 60000 | 60000 | 0 | 11839.7 | 71839.7 | No Rancho Cordero USD (client sits on the board) |   |
| 4 | 4493-7150 | Individual TOD | Katherine Coleman | 10 yr (2027-2036) | 25000 | 0 | 0 | 280000 | 280000 | None | New account, funded 8/6, no positions |
| 5 | 4452-6604 | Survivors trust | Lawrence Clark | 10 yr (2027-2036) | 75000 | 75000 | 25000 | 18103.8 | 118104 | Aa3/AA- or better only |   |
| 6 | 4466-1871 | Rev living trust | Leticia Jones | 10 yr (2027-2036) | 40000 | 40000 | 25000 | 26381.3 | 91381.4 | Non-callable bonds only |   |
| 7 | 4493-7284 | Family trust | Angela Allen | 5 yr (2027-2031) | 50000 | 0 | 0 | 280000 | 280000 | None | New account, funded 8/10, no positions |
| 8 | 4438-5529 | Community property | Katherine Coleman | 10 yr (2027-2036) | 50000 | 50000 | 50000 | 17647 | 117647 | No healthcare |   |
| 9 | 4471-9042 | Rev living trust | Lawrence Clark | 10 yr (2027-2036) | 150000 | 150000 | 100000 | 32751.3 | 282751 | None | Largest account in the program |
| 10 | 4459-3398 | Individual TOD | Angela Allen | 10 yr (2027-2036) | 30000 | 30000 | 30000 | 2418.75 | 62418.8 | None |   |
| 11 | 4480-4415 | Rev living trust | Katherine Coleman | 5 yr (2027-2031) | 30000 | 30000 | 30000 | 11766.6 | 71766.6 | None |   |
| 12 | 4466-8237 | Family trust | Leticia Jones | 10 yr (2027-2036) | 35000 | 35000 | 35000 | 13179.4 | 83179.4 | None |   |
|   | Total |   |   |   |   | 620000 | 395000 | 738432 | 1,753,432.13 |   |   |

**Sheet: Positions**

| Account | CUSIP | Description | Coupon | Maturity | First call (@ 100) | Moody's | S&amp;P | Par | Price 8/12 | Market value | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4471-2083 | 21976RDS2 | CORONA FLATS RDA SUCCESSOR TABS | 5 | 2027-08-01 |   | A2 | A | 50000 | 102.105 | 51052.5 |   |
| 4471-2083 | 79885RKX1 | SAN TOMAS USD GO | 5 | 2028-08-01 |   | Aaa | AA+ | 50000 | 104.918 | 52459 |   |
| 4471-2083 | 04273KRT6 | ARROYO VERDE USD GO | 4 | 2030-08-01 |   | Aa2 | AA | 50000 | 105.704 | 52852 |   |
| 4471-2083 | 74529TE33 | PUENTE ALTA UHSD GO | 5 | 2031-08-01 |   | Aa3 | AA- | 50000 | 111.354 | 55677 |   |
| 4471-2083 | 38122GGV3 | GOLDEN ST HOSP FIN AUTH-SANTA ROSALIA HLTH | 4 | 2032-11-15 |   | A1 | A+ | 50000 | 105.834 | 52917 |   |
| 4471-2083 | 61237LJL5 | MONTE CLARO ELEC REV | 5 | 2033-07-01 | 2030-07-01 | Aa3 | AA- | 50000 | 109.265 | 54632.5 |   |
| 4471-2083 | 27304FCN0 | EAST FOOTHILL MWD | 5 | 2034-06-01 |   | Aa1 | AAA | 50000 | 114.857 | 57428.5 |   |
| 4471-2083 | 13063DLE6 | CALIFORNIA ST GO | 4 | 2035-10-01 | 2033-10-01 | Aa2 | AA- | 50000 | 108.108 | 54054 |   |
| 4471-3316 | 75212MJR9 | RANCHO CORDERO USD GO | 5 | 2027-08-01 |   | Aa2 | AA- | 100000 | 102.423 | 102423 |   |
| 4471-3316 | 05682NZT3 | BAHIA GRANDE TRANSIT DIST SALES TAX | 5 | 2029-07-01 |   | Aa1 | AA+ | 100000 | 107.105 | 107105 |   |
| 4471-3316 | 74529TST1 | PUENTE ALTA UHSD GO | 5 | 2030-08-01 |   | Aa3 | AA- | 100000 | 109.456 | 109456 |   |
| 4471-3316 | 54548QXX1 | LOS ROBLES PFA LEASE REV | 5 | 2031-06-01 |   | A1 | A+ | 100000 | 109.431 | 109431 |   |
| 4471-3316 | 61237LZY9 | MONTE CLARO ELEC REV | 5 | 2032-07-01 |   | #Aaa | NR | 100000 | 104.712 | 104712 | Pre-refunded to 7/1/2028 @ 100, escrowed in SLGS |
| 4471-3316 | 13063DJS8 | CALIFORNIA ST GO | 5 | 2032-09-01 | 2029-09-01 | Aa2 | AA- | 100000 | 107.503 | 107503 |   |
| 4471-3316 | 79682BZM9 | SAN BENICIO HARBOR DIST REV | 5 | 2033-08-01 |   | A2 | A+ | 100000 | 112.016 | 112016 |   |
| 4471-3316 | 27304FCN0 | EAST FOOTHILL MWD | 5 | 2034-06-01 |   | Aa1 | AAA | 100000 | 114.857 | 114857 |   |
| 4471-3316 | 80168WCK3 | SANTA ELVIRA WTR DIST | 5 | 2035-06-01 | 2033-06-01 | Aa2 | AA+ | 50000 | 113.925 | 56962.5 |   |
| 4480-0927 | 38122GX85 | GOLDEN ST HOSP FIN AUTH-SANTA ROSALIA HLTH | 4 | 2027-11-15 |   | A1 | A+ | 60000 | 101.5 | 60900 |   |
| 4480-0927 | 22304XEA8 | COVINA HEIGHTS USD GO | 5 | 2028-08-01 |   | Aa2 | AA- | 60000 | 104.918 | 62950.8 |   |
| 4480-0927 | 22149BM57 | COSTA BRISA SAN DIST | 5 | 2029-07-01 |   | Aa1 | AA+ | 60000 | 107.105 | 64263 |   |
| 4480-0927 | 80168WG52 | SANTA ELVIRA WTR DIST | 5 | 2030-07-01 |   | Aa2 | AA+ | 60000 | 109.265 | 65559 |   |
| 4452-6604 | 59062PS30 | MESA LINDA CCD GO | 5 | 2027-08-01 |   | Aa1 | AA+ | 75000 | 102.423 | 76817.2 |   |
| 4452-6604 | 04273KZ91 | ARROYO VERDE USD GO | 4 | 2028-08-01 |   | Aa2 | AA | 75000 | 103.011 | 77258.2 |   |
| 4452-6604 | 22149BM57 | COSTA BRISA SAN DIST | 5 | 2029-07-01 |   | Aa1 | AA+ | 75000 | 107.105 | 80328.8 |   |
| 4452-6604 | 79885RA53 | SAN TOMAS USD GO | 5 | 2030-08-01 |   | Aaa | AA+ | 75000 | 109.456 | 82092 |   |
| 4452-6604 | 13063DWA2 | CALIFORNIA ST GO | 5 | 2031-09-01 |   | Aa2 | AA- | 75000 | 111.532 | 83649 |   |
| 4452-6604 | 24539CJC8 | DEL CARMEL CCD GO | 5 | 2032-08-01 | 2030-08-01 | Aa1 | AA | 50000 | 109.456 | 54728 |   |
| 4452-6604 | 22304XWP5 | COVINA HEIGHTS USD GO | 5 | 2033-08-01 |   | Aa2 | AA- | 75000 | 114.238 | 85678.5 |   |
| 4452-6604 | 12705CBS4 | CABRILLO SHORES USD GO | 5 | 2034-08-01 | 2032-08-01 | Aa3 | AA- | 75000 | 112.942 | 84706.5 |   |
| 4452-6604 | 27304FCM2 | EAST FOOTHILL MWD | 4 | 2035-07-01 | 2032-07-01 | Aa1 | AAA | 75000 | 107.36 | 80520 |   |
| 4466-1871 | 74529TX73 | PUENTE ALTA UHSD GO | 5 | 2027-08-01 |   | Aa3 | AA- | 40000 | 102.423 | 40969.2 |   |
| 4466-1871 | 67142HCR9 | OAK HOLLOW USD GO | 5 | 2028-08-01 |   | A1 | A+ | 40000 | 104.271 | 41708.4 |   |
| 4466-1871 | 22149BQ20 | COSTA BRISA SAN DIST | 4 | 2029-07-01 |   | Aa1 | AA+ | 40000 | 104.34 | 41736 |   |
| 4466-1871 | 91913VBW5 | VALLE DORADO USD GO | 4 | 2030-08-01 |   | A1 | A+ | 30000 | 104.433 | 31329.9 |   |
| 4466-1871 | 61237LZB9 | MONTE CLARO ELEC REV | 5 | 2031-07-01 |   | Aa3 | AA- | 40000 | 111.173 | 44469.2 |   |
| 4466-1871 | 72812ERT5 | PLAYA SERENA ESD GO | 4 | 2032-08-01 |   | Aa1 | AA | 40000 | 107.458 | 42983.2 |   |
| 4466-1871 | 59062PT62 | MESA LINDA CCD GO | 5 | 2033-08-01 |   | Aa1 | AA+ | 15000 | 114.238 | 17135.7 |   |
| 4466-1871 | 04273KP27 | ARROYO VERDE USD GO | 5 | 2034-08-01 |   | Aa2 | AA | 40000 | 115.143 | 46057.2 |   |
| 4466-1871 | 12705CD45 | CABRILLO SHORES USD GO | 5 | 2035-08-01 |   | Aa3 | AA- | 40000 | 115.701 | 46280.4 |   |
| 4438-5529 | 67142HNA4 | OAK HOLLOW USD GO | 4 | 2027-08-01 |   | A1 | A+ | 50000 | 101.161 | 50580.5 |   |
| 4438-5529 | 22149BBJ9 | COSTA BRISA SAN DIST | 4 | 2028-07-01 |   | Aa1 | AA+ | 50000 | 102.885 | 51442.5 |   |
| 4438-5529 | 38217URU8 | GOLDEN WEST UNIV SYS REV | 5 | 2029-11-01 |   | Aa3 | AA- | 50000 | 107.895 | 53947.5 |   |
| 4438-5529 | 66733NVJ0 | NORTHVALE WTR AGY REV | 5 | 2031-06-01 |   | Aa2 | AA | 50000 | 110.993 | 55496.5 |   |
| 4438-5529 | 04273KWD5 | ARROYO VERDE USD GO | 5 | 2032-08-01 |   | Aa2 | AA | 50000 | 112.942 | 56471 |   |
| 4438-5529 | 91913VT71 | VALLE DORADO USD GO | 5 | 2033-08-01 |   | A1 | A+ | 50000 | 112.016 | 56008 |   |
| 4438-5529 | 61237LC40 | MONTE CLARO ELEC REV | 5 | 2034-07-01 |   | Aa3 | AA- | 50000 | 115 | 57500 |   |
| 4438-5529 | 75212MTS6 | RANCHO CORDERO USD GO | 5 | 2035-08-01 |   | Aa2 | AA- | 50000 | 115.701 | 57850.5 |   |
| 4471-9042 | 61237LS68 | MONTE CLARO ELEC REV | 5 | 2027-07-01 |   | Aa3 | AA- | 150000 | 102.214 | 153321 |   |
| 4471-9042 | 80168WFY0 | SANTA ELVIRA WTR DIST | 5 | 2028-06-01 |   | Aa2 | AA+ | 150000 | 104.507 | 156760 |   |
| 4471-9042 | 21976RGN0 | CORONA FLATS RDA SUCCESSOR TABS | 4 | 2029-08-01 |   | A2 | A | 150000 | 103.504 | 155256 |   |
| 4471-9042 | 38122GLY1 | GOLDEN ST HOSP FIN AUTH-SANTA ROSALIA HLTH | 4 | 2030-11-15 |   | A1 | A+ | 150000 | 104.735 | 157102 |   |
| 4471-9042 | 75212MBY2 | RANCHO CORDERO USD GO | 5 | 2031-08-01 |   | Aa2 | AA- | 150000 | 111.354 | 167031 |   |
| 4471-9042 | 54162LHE7 | LOMAS ALTAS CCD GO | 5 | 2032-08-01 |   | Aa2 | AA+ | 150000 | 112.942 | 169413 |   |
| 4471-9042 | 22149BZQ7 | COSTA BRISA SAN DIST | 5 | 2033-07-01 |   | Aa1 | AA+ | 100000 | 114.081 | 114081 |   |
| 4471-9042 | 72812ERV0 | PLAYA SERENA ESD GO | 5 | 2034-08-01 | 2032-08-01 | Aa1 | AA | 100000 | 112.942 | 112942 |   |
| 4471-9042 | 27304FUS9 | EAST FOOTHILL MWD | 5 | 2035-07-01 |   | Aa1 | AAA | 150000 | 115.571 | 173356 |   |
| 4459-3398 | 27304FZE5 | EAST FOOTHILL MWD | 5 | 2027-07-01 |   | Aa1 | AAA | 30000 | 102.214 | 30664.2 |   |
| 4459-3398 | 45765YN84 | INYO VALLEY IRRIG DIST COP | 5 | 2028-07-01 |   | A2 | A | 30000 | 104.093 | 31227.9 |   |
| 4459-3398 | 89471JGM7 | TRES PINOS JUHSD GO | 5 | 2029-08-01 |   | Aa3 | A+ | 30000 | 106.331 | 31899.3 | Split-rated |

… (16 more rows in the original file)

## tamarack\_hill\_run\_0813.txt

[Open the file](inputs/tamarack_hill_run_0813.txt) · text, 1 KB

```
TAMARACK HILL SECURITIES   CA MUNI RUN   THU 8/13/26   07:22 PT
From: Jeanette Wallace   To: Calloway Pacific muni desk

Morning all. Here is what we own in CA. All YTW, net, settle 8/14, good til 1:30 our time.

 150M  Arroyo Verde USD              04273KJN8  5s 8/1/36   nc              Aa2/AA    3.12
 200M  Port of Alamar Bay Rev        73538AGS8  5s 8/1/36   nc              Aa2/AA    3.52  AMT
  60M  San Benicio Harbor Dist Rev   79682BV68  5s 8/1/35   c8/1/32@100     A2/A+     3.14
  50M  Cabrillo Shores USD           12705CW93  5s 8/1/34   nc              Aa3/AA-   2.86
 100M  Mesa Linda CCD                59062PS71  5s 8/1/32   nc              Aa1/AA+   2.54
  75M  Lomas Altas CCD               54162LH72  5s 8/1/31   nc              Aa2/AA+   2.49
  60M  Arroyo Verde USD              04273KAB3  5s 8/1/31   p/r 8/1/28@100  #Aaa/NR   2.41  to 8/1/28. SLGS escrow
 100M  San Tomas USD                 79885RA53  5s 8/1/30   nc              Aaa/AA+   2.39

Mins 25M, except the Mesa Lindas (50M). 5M ups after that.
Can show more size in the Arroyo Verdes and the San Tomas if you need it.

JW
```
