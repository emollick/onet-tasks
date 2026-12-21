# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Amber\_pulls\_and\_setup.eml

[Open the file](inputs/Amber_pulls_and_setup.eml) · email, 3 KB

```
From: Amber Freeman <afreeman@polemtnrental.com>
To: BI Analyst <reporting@polemtnrental.com>
Cc: Judy Guerrero <jguerrero@polemtnrental.com>, Steven Brooks <sbrooks@polemtnrental.com>
Date: Wed, 09 Dec 2026 16:22:10 -0700
Subject: Pulls and what will run where - fleet utilization tool

Hi,

Pulls are in the ticket folder. Some notes so you don't have to chase me.

WHAT RUNS WHERE
- Reporting PC in my office: Windows 11, Python 3.12 with pandas and openpyxl. SQLite is fine, it comes with Python. I can't add other packages until the new image in spring.
- Cheyenne, Laramie and Scottsbluff have Excel 2021. Casper and Gillette are still on Excel 2016 and will be all winter.
- Macros are blocked for everybody. So are data connections out of a workbook, so whatever goes to the branches has to carry its own data.
- Mail stops attachments at 10 MB.

THE PULLS
- YB_contract_lines: one row per contract line. The big file is everything that was on rent at any point since Dec 1, 2024, as it stood on Oct 31. The November file has lines that are new or changed since then, as complete rows. CONTRACT + LINE is the key.
- YB_invoice_lines: every invoice dated Dec 1, 2024 or later. The November file is just the November invoices. Invoices don't change once they're cut.
- YB_fleet_master and YB_transfers_and_shop: complete every time, as of the date of the pull.
- December comes on Jan 4: YB_contract_lines_2026-12.csv, YB_invoice_lines_2026-12.csv, YB_fleet_master_2026-12-31.xlsx, and transfers and shop again under the same name. Same columns. Steven will be the one running it.

Two field notes. BOOK_COST is what's in Judy's fixed asset ledger. SOURCE is N for bought by us, A for came with an acquisition, and then PRIOR_TAG is their old number.

The turndown log is Noah's spreadsheet, not from YardBoss. People type whatever they like in it.

Amber

-----Original Message-----
From: Judy Guerrero
Sent: Tuesday, December 8, 2026 2:40 PM
To: Amber Freeman
Subject: RE: rental revenue for the fleet tool

GL file attached. 4010 is what we invoiced and 4015 is the monthly change in unbilled. For unbilled I take every line of ours that's out at month end, count the days since its last invoice, and book them at the 4-week rate over 28. It trues up when the final invoice goes out, so a month can be off a percent or two either way, but it washes out over the year. Revenue goes to the branch that wrote the contract.

I'd like whatever gets built to tie to 4010 plus 4015. If it doesn't, I'm the one who gets the calls.

Judy
```

## Counter\_and\_Yard\_Handbook\_sec4-9.docx

[Open the file](inputs/Counter_and_Yard_Handbook_sec4-9.docx) · Word document, 38 KB

#### Counter & Yard Handbook

Sections 4 to 9: renting it, billing it, moving it. There are about 140 of us at five branches, and this is how all five do it. Questions go to Raymond Howell (fleet) or Judy Guerrero (billing).

##### 4. Rates and the rental day

Every cat-class has a day, a week and a 4-week rate. The 4-week rate is for 28 days. We do not quote a calendar-month rate, even when the customer asks for "a month".

The day a machine goes out counts as a rental day. The day the customer calls it off does not. Out and called off on the same day is one day.

The customer always gets the best deal the rates allow. Ten days is one week plus three days, or two weeks, whichever is less, and never more than the 4-week rate. The system works this out on the invoice, so do not do it by hand.

Rates are locked when the machine goes out. New book rates started January 1, 2026 and apply to rentals going out on or after that date.

##### 5. Billing

We bill in arrears. A rental still out after 28 days is invoiced for those 28 days, then again every 28 days, and the last invoice is cut when it is called off. The invoice is dated the day after the last day it covers. BILL FROM and BILL THRU are both billed days.

If paperwork on a call-off comes in late, the final invoice is dated the day we key it and still stops at the real call-off date.

Credits for breakdowns and billing mistakes go out as a credit memo (type CM) against the original invoice, with the same bill dates.

Damage waiver is 14% of rent unless the customer has given us a certificate of insurance. Delivery and pickup are billed as haul. Environmental fee is 1.5% of rent, capped at \$24.50 an invoice.

##### 6. Off rent and pickup

Rent stops when the customer calls it off, not when our truck gets there. Key the OFF RENT date while they are on the phone and give them the call-off number. DATE IN is the day the machine is checked back into the yard. If it sits on the site for three days waiting on a driver, that is on us.

Line status: O is out on rent, P is called off and waiting on pickup, C is closed, X is exchanged (see section 7).

##### 7. Exchanges, substitutions and re-rents

- Exchange. When a machine breaks down on a job and we swap it, close the original line with status X. Off rent and date in are both the swap date. Put the replacement on a new line and fill in EXCH FOR with the original line number. Leave the rates blank on the new line. Billing carries on under the original line and unit until the replacement is called off, so the customer sees one line for the whole job.

- Substitution. If we are out of what they ordered and send something bigger, they pay for what they ordered. BILL CLASS on the line is what they are paying for. The unit number is what went out.

- Re-rent. If we are out and the customer is worth keeping, rent one from another outfit and rent it on. These go on our contract with an RR number in place of a unit number and invoice type RR. Re-rents need a manager's OK.

##### 8. Working across branches

The branch that writes the contract gets the revenue on its P&L, whoever's machine it is. Machines often go straight from one yard to another branch's customer and then home again. That is not a transfer and nothing goes in the transfer log.

A transfer is when a machine changes home. The shipping branch fills in the transfer, and the machine stays on that branch's fleet until the receiving branch checks it in. HOME BR in the fleet master changes at check-in.

##### 9. Shop and turndowns

Open a shop work order the day a machine goes down, and close it the day it is rent-ready again. Use a field service order for repairs on the customer's site while the machine stays on rent.

Write down every turndown in the log: who called, what they wanted, how long, and why we said no. We started logging in December 2025. If a customer tries two of our counters, both counters write it down.

## GL\_revenue\_by\_branch\_2024-12\_to\_2026-11.xlsx

[Open the file](inputs/GL_revenue_by_branch_2024-12_to_2026-11.xlsx) · Excel workbook, 19 KB

**Sheet: TB detail**

| Pole Mountain Equipment Rental, Inc. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Revenue accounts by branch, Dec 2024 - Nov 2026 (credits shown positive) |   |   |   |   |   |   |   |   |   |   |
| Run 12/04/2026 JG |   |   |   |   |   |   |   |   |   |   |
| Period | Br | 4010 Equipment rental - billed | 4015 Change in unbilled rental | 4020 Re-rent | 4030 Delivery &amp; pickup | 4040 Damage waiver | 4050 Environmental fee | 4060 Fuel | 4110 Parts &amp; merchandise | Total |
| 2024-12-01 | 10 | 306079 | -4462.68 | 755 | 44935 | 36721 | 3102.83 | 4712.01 | 13557.9 | 405400 |
| 2024-12-01 | 20 | 188719 | -34741.1 | 0 | 20345 | 17263.3 | 1793.79 | 1720.69 | 9601.9 | 204703 |
| 2024-12-01 | 30 | 220700 | -14618.9 | 2060 | 26695 | 23929.9 | 1974.32 | 2930.44 | 11420.6 | 275091 |
| 2024-12-01 | 40 | 327968 | 4521.61 | 13235 | 41825 | 40714 | 3117.7 | 4648.62 | 21523.9 | 457553 |
| 2024-12-01 | 50 | 93218 | 8509.64 | 8620 | 18975 | 10917.8 | 1063.46 | 1899.49 | 7175.58 | 150379 |
| 2025-01-01 | 10 | 306268 | -4129.29 | 17910 | 45790 | 36768.6 | 3152.16 | 4814.73 | 18141.3 | 428716 |
| 2025-01-01 | 20 | 109373 | 10240.5 | 0 | 13440 | 12835.1 | 1110.32 | 1389.88 | 7846.59 | 156235 |
| 2025-01-01 | 30 | 202074 | 123.21 | 12915 | 28500 | 21470.4 | 2096.69 | 2084.77 | 10687.7 | 279952 |
| 2025-01-01 | 40 | 361073 | -17356.6 | 8640 | 43645 | 44833 | 3349.77 | 4914.99 | 30874.7 | 479974 |
| 2025-01-01 | 50 | 97489.2 | 13999.3 | 11210 | 14950 | 13256.4 | 1121.02 | 1113.49 | 7630.27 | 160770 |
| 2025-02-01 | 10 | 255179 | -5815.18 | 17579 | 39730 | 27716.4 | 2651.51 | 3908.82 | 21993.4 | 362943 |
| 2025-02-01 | 20 | 115148 | 5401.07 | 0 | 17775 | 13447.2 | 1204.11 | 1229.12 | 10274.6 | 164479 |
| 2025-02-01 | 30 | 169918 | -6397.86 | 20580 | 25280 | 18133.7 | 1723.06 | 1629.1 | 13308.7 | 244175 |
| 2025-02-01 | 40 | 276976 | -455 | 18485 | 34660 | 35069.2 | 2776.95 | 2147.34 | 17998.9 | 387658 |
| 2025-02-01 | 50 | 115975 | -10236.4 | 0 | 15950 | 11658.1 | 1178.33 | 1567.91 | 5372.65 | 141466 |
| 2025-03-01 | 10 | 284960 | 1291.96 | 0 | 51315 | 30442.8 | 2868.96 | 3921.01 | 18473.8 | 393274 |
| 2025-03-01 | 20 | 142112 | -7125 | 2800 | 23655 | 13596.1 | 1531.78 | 2531.97 | 9969.45 | 189071 |
| 2025-03-01 | 30 | 201320 | -6052.86 | 15894 | 27725 | 22809.9 | 1945.46 | 3297.31 | 8182.18 | 275121 |
| 2025-03-01 | 40 | 303446 | -2459.82 | 2225 | 44625 | 32134.1 | 3030.19 | 3276.93 | 14289.2 | 400567 |
| 2025-03-01 | 50 | 100702 | -402.32 | 6160 | 20575 | 11799.3 | 1102.03 | 1575.9 | 7025.03 | 148537 |
| 2025-04-01 | 10 | 269746 | -1908.21 | 17090 | 45860 | 31912.6 | 2765.48 | 3730.81 | 11060.3 | 380257 |
| 2025-04-01 | 20 | 122978 | -3063.21 | 3982 | 20975 | 13717.3 | 1423.55 | 2233.49 | 5225.13 | 167471 |
| 2025-04-01 | 30 | 161574 | 20596.6 | 6932 | 23000 | 20194.7 | 1520.62 | 1478.4 | 11259.9 | 246556 |
| 2025-04-01 | 40 | 288394 | 10744.5 | 5270 | 39620 | 32300 | 2750.21 | 4498.31 | 24774.2 | 408351 |
| 2025-04-01 | 50 | 109241 | 10010.2 | 220 | 15485 | 13853.6 | 1028.11 | 1479.48 | 5449.3 | 156767 |
| 2025-05-01 | 10 | 293126 | -4642.86 | 11645 | 47285 | 34967.9 | 2998.09 | 3475.92 | 12034.3 | 400889 |
| 2025-05-01 | 20 | 126707 | -108.21 | 9906 | 22305 | 12577.5 | 1396.61 | 2012.8 | 11034.4 | 185831 |
| 2025-05-01 | 30 | 199589 | -4106.96 | 2830 | 25350 | 23536.1 | 1886.32 | 3493.89 | 10076.6 | 262655 |
| 2025-05-01 | 40 | 338119 | 212.32 | 4780 | 50725 | 41613.2 | 3118.31 | 4532.37 | 29704.4 | 472805 |
| 2025-05-01 | 50 | 126363 | -1461.96 | 7850 | 22190 | 14571.7 | 1407.25 | 1434.74 | 9435.16 | 181790 |
| 2025-06-01 | 10 | 297976 | 1528.75 | 6725 | 52935 | 35446.5 | 3099.8 | 5790.08 | 12464.5 | 415966 |
| 2025-06-01 | 20 | 128594 | 11562 | 7975 | 21280 | 13396.4 | 1414.72 | 1512.02 | 7064.35 | 192799 |
| 2025-06-01 | 30 | 178080 | 9224.46 | 1450 | 24100 | 20775.2 | 1763.63 | 2694.44 | 8209.92 | 246298 |
| 2025-06-01 | 40 | 350525 | -1121.43 | 10335 | 49845 | 39625.6 | 3275.89 | 3982.13 | 28498.4 | 484966 |
| 2025-06-01 | 50 | 117817 | -6818.21 | 10180 | 18165 | 11972.9 | 1358.11 | 1599.94 | 6471.44 | 160746 |
| 2025-07-01 | 10 | 309337 | 10316.6 | 1420 | 45920 | 38219.2 | 3012.23 | 4196.34 | 23407.1 | 435828 |
| 2025-07-01 | 20 | 148013 | 8152.68 | 7975 | 17280 | 17894.1 | 1429.52 | 2052.97 | 8957.06 | 211754 |
| 2025-07-01 | 30 | 215986 | -9317.68 | 700 | 28070 | 24925.1 | 2060.73 | 1934.81 | 16656.3 | 281015 |
| 2025-07-01 | 40 | 347762 | 6473.93 | 3250 | 45890 | 40021.7 | 3223.95 | 2977.65 | 21727.2 | 471326 |
| 2025-07-01 | 50 | 120825 | -8474.82 | 8870 | 16665 | 13608.3 | 1331.76 | 1895.2 | 5091.92 | 159812 |
| 2025-08-01 | 10 | 300658 | -2869.82 | 5515 | 45735 | 36641.8 | 3074.86 | 3946.99 | 20193.5 | 412895 |
| 2025-08-01 | 20 | 170160 | -11784.3 | 7975 | 20205 | 20082.9 | 1631.57 | 2450.91 | 9630.09 | 220351 |
| 2025-08-01 | 30 | 188409 | 22335.2 | 3270 | 25990 | 21940.9 | 1849.49 | 2092.43 | 8199.73 | 274087 |
| 2025-08-01 | 40 | 342130 | -12347.9 | 610 | 43155 | 38080.7 | 2939.3 | 3737.79 | 24326.6 | 442632 |
| 2025-08-01 | 50 | 87888.9 | 5808.21 | 3975 | 14630 | 9460.34 | 984.34 | 1479.82 | 5215.29 | 129442 |
| 2025-09-01 | 10 | 295523 | -2396.43 | 2200 | 44980 | 33291.2 | 3073.02 | 4007.61 | 15089.2 | 395768 |
| 2025-09-01 | 20 | 140714 | 18945.7 | 10390 | 18710 | 18234.7 | 1542.21 | 1818.58 | 11798.6 | 222154 |
| 2025-09-01 | 30 | 237970 | -16966.8 | 0 | 26985 | 27830.2 | 2080.61 | 3105.34 | 11077.2 | 292081 |
| 2025-09-01 | 40 | 326976 | -3359.46 | 9490 | 45730 | 37334.5 | 3056.33 | 5529.36 | 17107.5 | 441864 |
| 2025-09-01 | 50 | 107547 | -2237.5 | 3325 | 14955 | 12546.1 | 1202.49 | 1089.08 | 8216.16 | 146643 |
| 2025-10-01 | 10 | 286197 | -4858.04 | 2020 | 43235 | 31587.4 | 2982.14 | 4642.27 | 23722.5 | 389529 |
| 2025-10-01 | 20 | 169167 | -18028 | 21420 | 20755 | 18893.4 | 1745.3 | 2108.95 | 7580.33 | 223642 |
| 2025-10-01 | 30 | 195146 | -2557.5 | 3250 | 29310 | 22563.5 | 1866.99 | 2642.43 | 10182.6 | 262404 |
| 2025-10-01 | 40 | 331866 | 22078.4 | 14680 | 42720 | 36322.9 | 3081.64 | 3768.28 | 13797.3 | 468314 |
| 2025-10-01 | 50 | 104484 | -588.21 | 3325 | 19895 | 13040.9 | 1256.05 | 2080.19 | 5960.25 | 149453 |
| 2025-11-01 | 10 | 272915 | 13266.2 | 9345 | 42070 | 29247.4 | 2793.09 | 4665.92 | 24189.1 | 398492 |

… (66 more rows in the original file)

**Sheet: 1215 Unbilled**

| Month end | 10 Cheyenne | 20 Laramie | 30 Casper | 40 Gillette | 50 Scottsbluff | Total 1215 |
|---|---|---|---|---|---|---|
| 2024-12-01 | 98157 | 34328.6 | 52886.1 | 117945 | 29990.2 | 333307 |
| 2025-01-01 | 94027.7 | 44569.1 | 53009.3 | 100589 | 43989.5 | 336184 |
| 2025-02-01 | 88212.5 | 49970.2 | 46611.4 | 100134 | 33753 | 318681 |
| 2025-03-01 | 89504.5 | 42845.2 | 40558.6 | 97673.9 | 33350.7 | 303933 |
| 2025-04-01 | 87596.2 | 39782 | 61155.2 | 108418 | 43360.9 | 340313 |
| 2025-05-01 | 82953.4 | 39673.8 | 57048.2 | 108631 | 41898.9 | 330205 |
| 2025-06-01 | 84482.1 | 51235.7 | 66272.7 | 107509 | 35080.7 | 344581 |
| 2025-07-01 | 94798.8 | 59388.4 | 56955 | 113983 | 26605.9 | 351731 |
| 2025-08-01 | 91928.9 | 47604.1 | 79290.2 | 101635 | 32414.1 | 352873 |
| 2025-09-01 | 89532.5 | 66549.8 | 62323.4 | 98275.9 | 30176.6 | 346858 |
| 2025-10-01 | 84674.5 | 48521.8 | 59765.9 | 120354 | 29588.4 | 342905 |
| 2025-11-01 | 97940.7 | 44050.7 | 66997 | 108432 | 20497.7 | 337918 |
| 2025-12-01 | 73455.5 | 38469.5 | 68019.1 | 97023.9 | 34392.1 | 311360 |
| 2026-01-01 | 90910 | 48459.5 | 63842.5 | 98200.2 | 46046.2 | 347458 |
| 2026-02-01 | 108721 | 57779.3 | 77848.2 | 107993 | 39656.6 | 391998 |
| 2026-03-01 | 84183.4 | 56650.9 | 71630.5 | 97239.5 | 36873.9 | 346578 |
| 2026-04-01 | 80503.8 | 43687.1 | 56133.6 | 105601 | 39496.8 | 325423 |
| 2026-05-01 | 128575 | 35965.7 | 57581.1 | 125900 | 45574.3 | 393596 |
| 2026-06-01 | 124579 | 51257.9 | 74537.1 | 145505 | 42608.8 | 438488 |
| 2026-07-01 | 125210 | 54648.9 | 74768.8 | 119631 | 36660.2 | 410919 |
| 2026-08-01 | 122849 | 54818.4 | 68666.1 | 104148 | 36903.4 | 387384 |
| 2026-09-01 | 112647 | 38140.9 | 68993.4 | 130219 | 46612.3 | 396613 |
| 2026-10-01 | 128984 | 46940.9 | 86465 | 133062 | 48207.1 | 443659 |
| 2026-11-01 | 98893.8 | 47903.6 | 48330.9 | 148583 | 42269.6 | 385981 |

## Oct 2026 utilization (old sheet).xlsx

[Open the file](inputs/Oct%202026%20utilization%20%28old%20sheet%29.xlsx) · Excel workbook, 62 KB

**Sheet: OCT 2026**

| FLEET UTILIZATION - OCTOBER 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| days in month | 31 |   |   |   |   |   |   |   |
| Branch | Units | In shop | Avail units | Rent days | Util % | Invoiced in month | Cost | ROI % |
| 10 Cheyenne | 187 | 7 | 180 | 4291 | 0.769 | 395537 | 9392666 | 0.5053 |
| 20 Laramie | 82 | 1 | 81 | 1368 | 0.5448 | 136312 | 1439593 | 1.1363 |
| 30 Casper | 125 | 6 | 119 | 2019 | 0.5473 | 235822 | 7426786 | 0.381 |
| 40 Gillette | 130 | 7 | 123 | 3509 | 0.9203 | 429758 | 7708661 | 0.669 |
| 50 Scottsbluff | 83 | 3 | 80 | 1671 | 0.6738 | 166479 | 3999035 | 0.4996 |
| COMPANY | 607 | 24 | 583 | 12858 | 0.7114 | 1,363,906.49 | 29966741 | 0.5462 |
| rent days from screen 14, run 11/2. fleet &amp; shop from the board 10/31. 80%+ is great, under 60 call Raymond |   |   |   |   |   |   |   |   |

**Sheet: data**

| BR | CONTRACT | LINE | UNIT | CLASS | OUT | IN | DAYS |
|---|---|---|---|---|---|---|---|
| 10 | 59998 | 1 | A1130 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 2 | A1219 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 3 | A1110 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 4 | A1128 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 5 | A1358 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 6 | A1359 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 7 | A1360 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 8 | A1362 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 9 | A1363 | 1019 | 2026-01-05 |   | 31 |
| 10 | 59998 | 10 | A1145 | 1019 | 2026-01-12 |   | 31 |
| 10 | 59998 | 11 | A1227 | 1019 | 2026-01-12 |   | 31 |
| 10 | 59998 | 12 | A1138 | 1019 | 2026-01-12 |   | 31 |
| 10 | 59998 | 13 | A1254 | 1019 | 2026-01-12 |   | 31 |
| 10 | 59998 | 14 | A1224 | 1019 | 2026-01-19 |   | 31 |
| 10 | 59998 | 15 | A1355 | 1019 | 2026-01-19 |   | 31 |
| 10 | 59998 | 16 | A1357 | 1019 | 2026-01-19 |   | 31 |
| 10 | 59998 | 17 | A1367 | 1019 | 2026-01-20 |   | 31 |
| 10 | 59998 | 18 | A1158 | 1019 | 2026-01-31 |   | 31 |
| 10 | 59998 | 19 | A1369 | 1019 | 2026-02-09 |   | 31 |
| 10 | 59998 | 20 | A1106 | 1019 | 2026-02-17 |   | 31 |
| 10 | 59998 | 21 | A1370 | 1019 | 2026-02-18 |   | 31 |
| 10 | 59998 | 22 | A1149 | 1019 | 2026-04-17 |   | 31 |
| 10 | 61506 | 1 | M1144 | 3080 | 2026-04-22 | 2026-10-03 | 3 |
| 10 | 61863 | 1 | E1325 | 2120 | 2026-05-14 | 2026-10-12 | 12 |
| 10 | 61902 | 3 | P1105 | 5110 | 2026-05-17 |   | 31 |
| 10 | 61917 | 1 | M1073 | 3080 | 2026-05-18 | 2026-10-06 | 6 |
| 10 | 62031 | 3 | C1016 | 4110 | 2026-05-27 | 2026-10-24 | 24 |
| 10 | 62044 | 1 | E1328 | 2120 | 2026-05-28 | 2026-10-14 | 14 |
| 10 | 62083 | 1 | A1172 | 1080 | 2026-05-31 |   | 31 |
| 10 | 62186 | 2 | P1154 | 5110 | 2026-06-07 | 2026-10-04 | 4 |
| 10 | 62210 | 1 | M1010 | 3080 | 2026-06-08 |   | 31 |
| 10 | 62245 | 3 | A1379 | 1045 | 2026-06-10 |   | 31 |
| 10 | 62366 | 1 | E1092 | 2110 | 2026-06-17 |   | 31 |
| 10 | 62383 | 1 | E1147 | 2120 | 2026-06-18 | 2026-10-29 | 29 |
| 10 | 62401 | 1 | A1059 | 1045 | 2026-06-19 | 2026-10-21 | 21 |
| 10 | 62431 | 2 | P1082 | 5375 | 2026-06-21 |   | 31 |
| 10 | 62579 | 2 | E1186 | 2120 | 2026-07-01 |   | 31 |
| 10 | 62579 | 3 | E1083 | 2420 | 2026-07-01 |   | 31 |
| 10 | 62600 | 1 | A1153 | 1045 | 2026-07-03 |   | 31 |
| 10 | 62675 | 1 | A1274 | 1060 | 2026-07-08 | 2026-10-28 | 28 |
| 10 | 62701 | 2 | A1143 | 1060 | 2026-07-10 | 2026-10-21 | 21 |
| 10 | 62701 | 3 | E1192 | 2120 | 2026-07-10 | 2026-10-27 | 27 |
| 10 | 62701 | 4 | P1238 | 5110 | 2026-07-10 |   | 31 |
| 10 | 62737 | 3 | P1121 | 5020 | 2026-07-12 |   | 31 |
| 10 | 62749 | 1 | P1278 | 5110 | 2026-07-13 |   | 31 |
| 10 | 62764 | 1 | P1181 | 5375 | 2026-07-14 | 2026-10-08 | 8 |
| 10 | 62797 | 1 | A1194 | 1026 | 2026-07-17 | 2026-10-09 | 9 |
| 10 | 62800 | 1 | E1051 | 2035 | 2026-07-17 |   | 31 |
| 10 | 62845 | 1 | P1151 | 5110 | 2026-07-20 |   | 31 |
| 10 | 62881 | 1 | E1179 | 2310 | 2026-07-23 |   | 31 |
| 10 | 62900 | 1 | P1019 | 5110 | 2026-07-24 |   | 31 |
| 10 | 62914 | 1 | P1147 | 5020 | 2026-07-25 | 2026-10-02 | 2 |
| 10 | 62939 | 1 | E1123 | 2080 | 2026-07-27 |   | 31 |
| 10 | 62939 | 2 | M1142 | 3080 | 2026-07-27 | 2026-10-07 | 7 |
| 10 | 62977 | 1 | E1212 | 2035 | 2026-07-29 | 2026-10-12 | 12 |
| 10 | 62979 | 2 | P1242 | 5185 | 2026-07-29 | 2026-10-10 | 10 |
| 10 | 63009 | 3 | M1186 | 3080 | 2026-07-31 |   | 31 |
| 10 | 63035 | 1 | RR-2192 | 5110 | 2026-08-02 | 2026-10-23 | 23 |
| 10 | 63050 | 1 | E1136 | 2120 | 2026-08-03 | 2026-10-24 | 24 |

… (680 more rows in the original file)

**Sheet: fleet**

| UNIT | CLASS | BR | COST | SHOP |
|---|---|---|---|---|
| A1003 | 1019 | 10 | 12824 |   |
| A1006 | 1045 | 50 | 49955 |   |
| A1010 | 1060 | 40 | 83957 |   |
| A1012 | 1019 | 30 | 12162 |   |
| A1013 | 1032 | 30 | 35151 |   |
| A1014 | 1032 | 10 | 34539 |   |
| A1016 | 1019 | 10 | 12630 |   |
| A1017 | 1026 | 30 | 19768 |   |
| A1018 | 1060 | 40 | 87335 |   |
| A1019 | 1019 | 40 | 13409 |   |
| A1027 | 1060 | 30 | 87461 |   |
| A1029 | 1019 | 40 | 13152 |   |
| A1034 | 1032 | 50 | 37523 |   |
| A1042 | 1019 | 20 | 13371 |   |
| A1045 | 1080 | 30 | 134526 |   |
| A1048 | 1026 | 30 | 19777 |   |
| A1049 | 1019 | 10 | 13699 |   |
| A1050 | 1080 | 30 | 143107 |   |
| A1053 | 1019 | 40 | 13582 |   |
| A1056 | 1045 | 10 | 54367 |   |
| A1058 | 1026 | 10 | 20103 |   |
| A1059 | 1045 | 10 | 56826 |   |
| A1060 | 1019 | 40 | 13260 |   |
| A1062 | 1045 | 40 | 54949 |   |
| A1063 | 1060 | 50 | 85581 |   |
| A1065 | 1019 | 30 | 13416 | Y |
| A1067 | 1026 | 20 | 20745 |   |
| A1070 | 1019 | 40 | 13763 |   |
| A1076 | 1019 | 10 | 13791 |   |
| A1079 | 1019 | 50 | 14148 |   |
| A1082 | 1032 | 10 | 37607 |   |
| A1083 | 1019 | 10 | 12905 |   |
| A1084 | 1032 | 50 | 36621 |   |
| A1085 | 1026 | 20 | 19724 |   |
| A1088 | 1032 | 40 | 35994 |   |
| A1089 | 1032 | 40 | 38058 |   |
| A1091 | 1026 | 50 | 20426 |   |
| A1092 | 1080 | 40 | 156558 |   |
| A1098 | 1019 | 40 | 13575 |   |
| A1105 | 1080 | 10 | 153746 |   |
| A1106 | 1019 | 10 | 13998 |   |
| A1109 | 1045 | 40 | 56402 |   |
| A1110 | 1019 | 10 | 14099 |   |
| A1114 | 1060 | 10 | 96757 |   |
| A1117 | 1060 | 40 | 90755 |   |
| A1119 | 1019 | 40 | 14460 |   |
| A1122 | 1019 | 50 | 15123 |   |
| A1124 | 1019 | 50 | 14342 |   |
| A1126 | 1026 | 40 | 21346 | Y |
| A1127 | 1026 | 10 | 20746 |   |
| A1128 | 1019 | 10 | 14551 |   |
| A1129 | 1019 | 50 | 14830 | Y |
| A1130 | 1019 | 10 | 13942 |   |
| A1133 | 1019 | 50 | 14389 |   |
| A1136 | 1026 | 30 | 23509 |   |
| A1138 | 1019 | 10 | 14330 |   |
| A1141 | 1045 | 30 | 64283 |   |
| A1143 | 1060 | 10 | 99863 |   |
| A1144 | 1032 | 10 | 40763 | Y |

… (548 more rows in the original file)

## Snowy\_Range\_APA\_Schedule\_2-1b.pdf

[Open the file](inputs/Snowy_Range_APA_Schedule_2-1b.pdf) · PDF, 12 KB

```
--- page 1 of 3 ---
Asset Purchase Agreement - Snowy Range Tool & Lift, LLC / Pole Mountain Equipment Rental, Inc.
Schedule 2.1(b) - page 1
SCHEDULE 2.1(b)
RENTAL FLEET AND PURCHASE PRICE ALLOCATION
Closing Date: October 1, 2024. Location: 1170 Skyline Rd., Laramie, Wyoming.
Seller transfers to Buyer the rental equipment listed below, as is. Date Purchased and Original Invoice Cost are taken from Seller's
purchase files; all units were bought new by Seller. Allocated Price is the portion of the Purchase Price assigned to each unit by the
parties under Section 2.6, based on the appraisal dated September 9, 2024, and is the amount Buyer will record for the unit.
Units marked on the closing walk-through as beyond repair are included in the list and were not placed in Buyer's fleet.
Tag
Make / Model
Yr
Serial No.
Date Purchased
Original Invoice Cost
Allocated Price
SR-101
JLG 600S
2015
VK82S96579
09/15/2015
77,968
24,500
SR-102
Stone Mud Mixer 8CF
2013
W59339157
01/15/2013
21,325
2,550
SR-103
Case SR240
2017
NL30N6-9992
10/04/2017
39,732
14,150
SR-104
Terex TB42
2011
W36291681
08/13/2011
36,394
4,350
SR-105
Skyjack SJ3226
2010
JA47J-20744
12/18/2010
16,346
2,450
SR-106
Genie GS-2632
2012
6040978540
09/12/2012
16,631
3,200
SR-107
Bobcat S650
2015
HN50C8-0157
12/03/2015
37,223
11,950
SR-108
Genie GS-3369 RT
2020
0328013159
05/14/2020
39,573
16,950
SR-109
Genie GS-3369 RT
2013
121163-9073
11/26/2013
30,641
7,950
SR-110
Genie GS-2632
2016
JD89T66064
10/15/2016
18,504
5,950
SR-111
Genie GS-3369 RT
2010
SK21G59034
11/14/2010
27,832
4,150
SR-112
Kubota KX040-4
2019
D03257160
05/21/2019
40,731
17,550
SR-113
Generac MLT6
2014
9747525004
09/02/2014
10,114
3,000
SR-114
Skyjack SJ3219
2014
JGR917562
01/24/2014
12,268
3,000
SR-115
Generac MLT6
2016
WUL262535
07/12/2016
10,848
3,800
SR-116
Bomag BW120AD
2013
N82994500
01/02/2013
32,462
6,500
SR-117
Deere 310SL
2010
0999095631
07/19/2010
67,684
10,150
SR-118
JLG ES1932
2014
VW41J20768
09/04/2014
12,322
3,050
SR-119
JLG ES1932
2013
X66752696
10/15/2013
11,105
2,700
SR-120
Hyster S50FT
2016
DSK9-17571
12/19/2016
24,670
8,650
SR-121
Doosan HP375
2014
8632608554
09/13/2014
44,117
12,300
SR-122
Deere 333G
2010
G50119545
11/27/2010
45,587
6,850
SR-123
JLG G8-42A
2014
KLH-224033
05/22/2014
71,418
17,600
SR-124
Bobcat S650
2017
95392-11695
07/01/2017
38,809
13,600
SR-125
Bobcat T770
2011
MUU008128
04/06/2011
49,477
7,400
SR-126
JLG 3394RT
2011
TW93P70373
01/20/2011
29,780
4,450
SR-127
JLG 1055
2010
8812352767
03/21/2010
87,027
13,050
SR-128
JLG 450AJ
2018
8527535438
11/01/2018
54,464
22,650
SR-129
JLG 450AJ
2011
ZF76-E60244
12/07/2011
47,415
9,250
SR-130
Kubota KX040-4
2020
1837486242
12/25/2020
41,767
18,900
SR-131
Hamm H10i
2019
JC45Y16944
10/25/2019
108,133
45,150
SR-132
Deere 75G
2017
Y84448594
03/08/2017
75,859
26,800
SR-133
Wacker E3000
2016
JS51F75-698
11/15/2016
47,116
15,400
SR-134
Generac MMG25
2017
L76295681
01/07/2017
20,327
6,500
SR-135
Deere 333G
2017
2162-857616
06/25/2017
58,079
20,400
SR-136
Genie Z-45 FE
2020
515288-8274
04/06/2020
61,763
28,850
SR-137
JLG 450AJ
2010
V70307075
08/27/2010
44,154
6,600
SR-138
MQ Power DCA70
2017
GZN2-23906
06/08/2017
39,731
14,650
SR-139
Wacker LTV6
2017
HY23L73754
11/06/2017
10,620
4,150
SR-140
JLG 450AJ
2019
8967416832
10/19/2019
60,036
25,250

--- page 2 of 3 ---
Asset Purchase Agreement - Snowy Range Tool & Lift, LLC / Pole Mountain Equipment Rental, Inc.
Schedule 2.1(b) - page 2
Tag
Make / Model
Yr
Serial No.
Date Purchased
Original Invoice Cost
Allocated Price
SR-141
Frost Fighter IDF350
2013
US47F-20862
01/04/2013
11,178
2,050
SR-142
Generac MLT6
2018
KN42T22766
06/12/2018
11,074
4,450
SR-143
Generac MMG25
2019
UHN841-839
12/01/2019
21,552
10,050
SR-144
Wacker G25
2013
W25446730
08/11/2013
18,514
2,200
SR-145
Kubota KX040-4
2013
7367224823
04/19/2013
35,601
8,450
SR-146
Wacker HI400
2012
UE11S19630
04/18/2012
10,841
2,300
SR-147
Cat 930M
2012
K7575-3890
04/08/2012
111,090
22,400
SR-148
Case 580SN
2014
K71763132
09/23/2014
77,475
21,900
SR-149
JLG G8-42A
2011
r58803966
03/21/2011
62,016
9,300
SR-150
Wacker G25
2013
W10643580
07/15/2013
17,241
2,050
SR-151
Manitou M30-4
2013
MRD4-31699
04/21/2013
45,037
8,850
SR-152
Doosan P185
2015
9574774983
05/27/2015
19,792
5,250
SR-153
Genie GS-1932
2020
X89261639
01/07/2020
13,904
6,350
SR-154
Sullair 185
2014
75141-69714
10/10/2014
18,385
4,800
SR-155
Deere 333G
2010
H18125-890
06/24/2010
46,553
7,000
SR-156
JLG 600S
2015
J13-615355
05/26/2015
77,357
23,700
SR-157
Wacker G25
2008
W51721180
02/13/2008
30,055
3,600
SR-158
Genie Z-45 FE
2016
PA98Y09342
11/21/2016
56,128
17,950
SR-159
Bobcat S650
2017
60175-97048
07/24/2017
36,965
13,450
SR-160
Sullair 185
2018
EN93W23717
12/24/2018
21,227
8,550
SR-161
JLG 1055
2011
W1445-4570
11/07/2011
95,397
14,900
SR-162
Bobcat S650
2018
LH85B61121
07/26/2018
40,949
16,000
SR-163
JLG ES1932
2019
CGP518-879
12/26/2019
13,496
6,000
SR-164
JLG ES1932
2020
FEM679452
06/19/2020
13,722
6,400
SR-165
JLG G8-42A
2016
Y34263-978
03/20/2016
75,275
22,550
SR-166
Deere 310SL
2018
B34171537
10/23/2018
87,450
35,650
SR-167
Wacker G25
2010
W76059394
04/11/2010
33,628
4,000
SR-168
JLG ES1932
2016
UZG449772
05/02/2016
12,763
3,900
SR-169
Genie S-60 XC
2019
EA21P42005
12/09/2019
86,301
36,600
SR-170
Stone Mud Mixer 8CF
2008
W70941920
02/16/2008
17,359
2,050
SR-171
Generac MMG25
2010
A07580932
05/20/2010
15,755
2,350
SR-172
Ditch Witch RT40
2013
W24883627
07/11/2013
46,883
5,600
SR-173
Toyota 8FGCU25
2015
BY09K39068
02/12/2015
22,729
5,950
SR-174
Deere 210 P
2019
9010704141
08/14/2019
174,604
72,300
SR-175
Generac MLT6
2014
ax65t-31128
08/25/2014
10,231
2,500
SR-176
Terex TB42
2009
W35269373
04/12/2009
31,856
3,800
SR-177
Genie Z-45 FE
2013
ZZX836005
01/12/2013
50,751
11,000
SR-178
Bobcat S650
2016
VY63B96357
09/14/2016
37,101
12,250
SR-179
Deere 75G
2018
BJ86X87412
09/20/2018
83,765
31,600
SR-180
Kubota KX080-4
2013
0966848971
06/06/2013
70,115
15,000
SR-181
Case SR240
2010
P19470839
12/22/2010
31,281
5,250
SR-182
Doosan P185
2017
V06133082
02/05/2017
21,669
7,050
SR-183
Bomag BW120AD
2015
WPF975239
04/02/2015
34,751
9,200
SR-184
Stone Mud Mixer 8CF
2011
W76621815
04/15/2011
13,687
1,600
SR-185
Wacker LTV6
2019
8776634108
04/06/2019
11,593
4,750
SR-186
Case SR240
2013
S67-754559
06/20/2013
32,258
7,150
SR-187
Kubota KX040-4
2012
EWG462-898
12/09/2012
33,620
7,750
SR-188
JLG 600S
2016
6455375304
11/03/2016
80,657
27,550
SR-189
Stone Mud Mixer 8CF
2012
W42122447
08/18/2012
53,669
6,400

--- page 3 of 3 ---
Asset Purchase Agreement - Snowy Range Tool & Lift, LLC / Pole Mountain Equipment Rental, Inc.
Schedule 2.1(b) - page 3
Tag
Make / Model
Yr
Serial No.
Date Purchased
Original Invoice Cost
Allocated Price
SR-190
Skyjack SJ3226
2013
DD45V75464
02/05/2013
17,264
4,250
SR-191
Bomag BMP8500
2020
2663120296
04/03/2020
34,757
14,700
SR-192
Genie Z-45 FE
2018
8840922829
08/07/2018
54,519
21,450
SR-193
Manitou M30-4
2017
RH63-J35085
01/03/2017
47,930
16,750
SR-194
Skyjack SJ3219
2019
4137429994
11/17/2019
14,482
6,350
SR-195
Genie GTH-844
2020
G631-91180
05/13/2020
83,811
36,750
SR-196
Bobcat S185
2013
W57601270
04/10/2013
12,992
1,550
SR-197
Genie GS-1932
2015
FX76E03166
02/11/2015
11,957
3,350
SR-198
Ditch Witch RT40
2009
W63239494
02/18/2009
22,267
2,650
SR-199
Bobcat E35
2013
3926-069486
09/17/2013
34,086
7,750
SR-200
Case 586H
2013
TPU637723
07/03/2013
42,582
9,900
SR-201
Genie S-80 XC
2015
BJT56-0557
04/03/2015
137,609
41,150
SR-202
Wacker HI400
2016
4118770961
11/17/2016
12,539
4,500
SR-203
Generac MMG25
2020
LV06X26681
02/13/2020
21,761
9,650
SR-204
Terex TB42
2013
W72178613
03/12/2013
46,484
5,550
SR-205
Genie GS-2632
2018
ANE379694
12/17/2018
19,777
8,650
SR-206
Skyjack SJ3219
2018
VR46G83457
08/02/2018
13,653
5,500
SR-207
Skyjack SJ3226
2010
B81766732
10/19/2010
15,178
2,300
SR-208
Frost Fighter IDF350
2013
CC67L-97311
05/10/2013
11,858
2,350
Total
4,350,858
1,253,200
```

## YB\_contract\_lines\_2026-11.csv

[Open the file](inputs/YB_contract_lines_2026-11.csv) · CSV table, 60 KB

| CONTRACT | LINE | STATUS | WRITE\_BR | CUST\_NO | CUST\_NAME | UNIT | BILL\_CLASS | DATE\_OUT | OFF\_RENT | DATE\_IN | RATE\_DAY | RATE\_WK | RATE\_4WK | EXCH\_FOR | LAST\_CHG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 60783 | 1 | C | 40 | 20254 | LARAMIE PEAK AG SERVICES CO | A1282 | 1019 | 03/02/2026 | 11/04/2026 | 11/06/2026 | 71 | 205 | 560 |   | 11/06/2026 |
| 61161 | 1 | C | 30 | 20870 | RAWHIDE ELECTRIC | A1262 | 1026 | 03/28/2026 | 11/02/2026 | 11/02/2026 | 131 | 380 | 1040 |   | 11/02/2026 |
| 61254 | 2 | C | 40 | 20807 | TONGUE RIVER BUILDERS CO | P1130 | 5020 | 04/03/2026 | 11/07/2026 | 11/07/2026 | 131 | 380 | 1050 |   | 11/07/2026 |
| 61554 | 1 | C | 40 | 20317 | SYBILLE PIPELINE | P1013 | 5185 | 04/24/2026 | 11/18/2026 | 11/24/2026 | 147 | 425 | 1165 |   | 11/24/2026 |
| 61655 | 1 | C | 50 | 21052 | GOSHEN EXCAVATING | A1122 | 1019 | 05/02/2026 | 10/29/2026 | 11/01/2026 | 64 | 185 | 510 |   | 11/01/2026 |
| 61740 | 1 | C | 50 | 20611 | WAGONHOUND STEEL ERECTORS | A1223 | 1045 | 05/07/2026 | 11/27/2026 | 11/27/2026 | 286 | 830 | 2285 |   | 11/27/2026 |
| 61779 | 1 | C | 40 | 20296 | IRON MOUNTAIN PIPELINE CO | A1220 | 1060 | 05/09/2026 | 11/12/2026 | 11/14/2026 | 452 | 1310 | 3605 |   | 11/14/2026 |
| 61814 | 1 | C | 30 | 20639 | WAGONHOUND PAINTING INC | E1153 | 2110 | 05/11/2026 | 10/11/2026 | 10/13/2026 | 240 | 695 | 1905 |   | 11/08/2026 |
| 61902 | 3 | C | 10 | 20429 | LARAMIE PEAK PAVING | P1105 | 5110 | 05/17/2026 | 11/01/2026 | 11/07/2026 | 72 | 210 | 575 |   | 11/07/2026 |
| 62065 | 2 | C | 50 | 20506 | WAGONHOUND PAVING | P1216 | 5185 | 05/29/2026 | 11/14/2026 | 11/18/2026 | 141 | 410 | 1125 |   | 11/18/2026 |
| 62083 | 1 | C | 10 | 20191 | IRON MOUNTAIN ENERGY SERVICES CO | A1172 | 1080 | 05/31/2026 | 11/08/2026 | 11/08/2026 | 784 | 2275 | 6250 |   | 11/08/2026 |
| 62130 | 1 | C | 40 | 20296 | IRON MOUNTAIN PIPELINE CO | A1183 | 1026 | 06/03/2026 | 11/02/2026 | 11/02/2026 | 124 | 360 | 985 |   | 11/02/2026 |
| 62175 | 1 | C | 20 | 20681 | BELLE BUTTE AG SERVICES CO | A1327 | 1045 | 06/06/2026 | 10/28/2026 | 11/03/2026 | 328 | 950 | 2610 |   | 11/03/2026 |
| 62210 | 1 | C | 10 | 20912 | ANTELOPE MASONRY CO | M1010 | 3080 | 06/08/2026 | 10/28/2026 | 11/01/2026 | 438 | 1270 | 3495 |   | 11/01/2026 |
| 62245 | 3 | C | 10 | 20541 | WIND RIVER PIPELINE INC | A1379 | 1045 | 06/10/2026 | 10/19/2026 | 10/21/2026 | 322 | 935 | 2575 |   | 11/03/2026 |
| 62328 | 1 | C | 20 | 20261 | BIGHORN PAINTING | P1233 | 5110 | 06/14/2026 | 11/01/2026 | 11/02/2026 | 81 | 235 | 645 |   | 11/02/2026 |
| 62366 | 1 | C | 10 | 20856 | GRANITE SPRINGS UTILITIES CO | E1092 | 2110 | 06/17/2026 | 11/17/2026 | 11/17/2026 | 253 | 735 | 2025 |   | 11/17/2026 |
| 62431 | 2 | C | 10 | 21017 | BIGHORN DRYWALL CO | P1082 | 5375 | 06/21/2026 | 11/11/2026 | 11/15/2026 | 309 | 895 | 2465 |   | 11/15/2026 |
| 62479 | 1 | C | 20 | 20247 | IRON MOUNTAIN ENERGY SERVICES INC | E1258 | 2080 | 06/24/2026 | 11/05/2026 | 11/11/2026 | 495 | 1435 | 3940 |   | 11/11/2026 |
| 62493 | 1 | C | 40 | 20121 | LODGEPOLE WIND SERVICES INC | A1376 | 1019 | 06/25/2026 | 11/12/2026 | 11/13/2026 | 64 | 185 | 510 |   | 11/13/2026 |
| 62558 | 1 | P | 50 | 20128 | PLATTE RIVER DRYWALL LLC | M1039 | 3100 | 06/29/2026 | 11/29/2026 |   | 609 | 1765 | 4850 |   | 11/29/2026 |
| 62579 | 2 | C | 10 | 20443 | NIOBRARA PAVING CO | E1186 | 2120 | 07/01/2026 | 11/13/2026 | 11/13/2026 | 438 | 1270 | 3490 |   | 11/13/2026 |
| 62579 | 3 | C | 10 | 20443 | NIOBRARA PAVING CO | E1083 | 2420 | 07/01/2026 | 10/11/2026 | 10/12/2026 | 995 | 2885 | 7935 |   | 11/02/2026 |
| 62584 | 2 | C | 30 | 20583 | GOSHEN WIND SERVICES INC | C1037 | 4110 | 07/01/2026 | 11/06/2026 | 11/08/2026 | 241 | 700 | 1920 |   | 11/08/2026 |
| 62596 | 1 | C | 30 | 20947 | ABSAROKA EXCAVATING | A1247 | 1060 | 07/02/2026 | 11/03/2026 | 11/04/2026 | 440 | 1275 | 3510 |   | 11/04/2026 |
| 62645 | 1 | C | 30 | 20177 | GOSHEN ELECTRIC CO | E1150 | 2035 | 07/06/2026 | 10/10/2026 | 10/12/2026 | 274 | 795 | 2190 |   | 11/06/2026 |
| 62737 | 3 | C | 10 | 20716 | IRON MOUNTAIN ELECTRIC CO | P1121 | 5020 | 07/12/2026 | 11/22/2026 | 11/26/2026 | 140 | 405 | 1110 |   | 11/26/2026 |
| 62749 | 1 | C | 10 | 20303 | ABSAROKA PAINTING CO | P1278 | 5110 | 07/13/2026 | 11/01/2026 | 11/02/2026 | 81 | 235 | 640 |   | 11/02/2026 |
| 62800 | 1 | C | 10 | 20408 | SAGEBRUSH CONCRETE CO | E1051 | 2035 | 07/17/2026 | 11/13/2026 | 11/13/2026 | 260 | 755 | 2075 |   | 11/13/2026 |
| 62831 | 1 | C | 30 | 20478 | NIOBRARA FRAMING LLC | E1204 | 2120 | 07/19/2026 | 11/11/2026 | 11/11/2026 | 402 | 1165 | 3210 |   | 11/11/2026 |
| 62881 | 1 | C | 10 | 20674 | PRAIRIE WIND ELECTRIC INC | E1179 | 2310 | 07/23/2026 | 11/11/2026 | 11/14/2026 | 743 | 2155 | 5930 |   | 11/14/2026 |
| 62888 | 1 | C | 30 | 21206 | GRANITE SPRINGS CONCRETE INC | E1109 | 2110 | 07/23/2026 | 10/08/2026 | 10/09/2026 | 234 | 680 | 1875 |   | 11/05/2026 |
| 62891 | 2 | C | 40 | 20835 | BIGHORN MASONRY | P1046 | 5020 | 07/23/2026 | 11/06/2026 | 11/06/2026 | 124 | 360 | 990 |   | 11/06/2026 |
| 62900 | 1 | C | 10 | 20534 | POWDER BASIN STEEL ERECTORS | P1019 | 5110 | 07/24/2026 | 10/30/2026 | 11/05/2026 | 81 | 235 | 645 |   | 11/05/2026 |
| 62927 | 1 | C | 50 | 20163 | HORSE CREEK EXCAVATING LLC | C1015 | 4110 | 07/25/2026 | 10/25/2026 | 10/26/2026 | 264 | 765 | 2105 |   | 11/05/2026 |
| 62939 | 1 | C | 10 | 21080 | LARAMIE PEAK WIND SERVICES | E1123 | 2080 | 07/27/2026 | 10/29/2026 | 11/02/2026 | 516 | 1495 | 4105 |   | 11/02/2026 |
| 62951 | 1 | P | 30 | 20842 | WIND RIVER PAVING LLC | E1227 | 2110 | 07/27/2026 | 11/25/2026 |   | 234 | 680 | 1870 |   | 11/25/2026 |
| 62972 | 1 | C | 40 | 20275 | BELLE BUTTE DRYWALL CO | P1096 | 5020 | 07/28/2026 | 11/27/2026 | 11/27/2026 | 147 | 425 | 1175 |   | 11/27/2026 |
| 62982 | 1 | C | 20 | 20653 | PRAIRIE WIND EXCAVATING CO | E1283 | 2120 | 07/29/2026 | 10/10/2026 | 10/13/2026 | 421 | 1220 | 3360 |   | 11/03/2026 |
| 63030 | 1 | C | 50 | 20506 | WAGONHOUND PAVING | E1312 | 2110 | 08/01/2026 | 11/26/2026 | 11/26/2026 | 259 | 750 | 2060 |   | 11/26/2026 |
| 63046 | 1 | C | 50 | 21108 | CHALK BLUFF PAVING CO | E1042 | 2120 | 08/02/2026 | 10/19/2026 | 10/25/2026 | 445 | 1290 | 3545 |   | 11/02/2026 |
| 63107 | 1 | C | 10 | 20800 | WIND RIVER PAINTING | P1205 | 5110 | 08/06/2026 | 11/17/2026 | 11/19/2026 | 83 | 240 | 655 |   | 11/19/2026 |
| 63173 | 1 | C | 50 | 21052 | GOSHEN EXCAVATING | E1203 | 2080 | 08/11/2026 | 11/17/2026 | 11/19/2026 | 474 | 1375 | 3775 |   | 11/19/2026 |
| 63182 | 3 | C | 50 | 20968 | SUNDANCE EXCAVATING | E1074 | 2120 | 08/12/2026 | 10/28/2026 | 10/28/2026 | 391 | 1135 | 3125 |   | 11/09/2026 |
| 63194 | 1 | C | 30 | 20891 | DRY FORK BUILDERS INC | P1253 | 5020 | 08/13/2026 | 11/22/2026 | 11/23/2026 | 145 | 420 | 1160 |   | 11/23/2026 |
| 63199 | 1 | C | 50 | 20324 | TONGUE RIVER WIND SERVICES | A1079 | 1019 | 08/13/2026 | 11/13/2026 | 11/17/2026 | 67 | 195 | 540 |   | 11/17/2026 |
| 63241 | 1 | C | 30 | 20478 | NIOBRARA FRAMING LLC | C1051 | 4033 | 08/18/2026 | 11/09/2026 | 11/11/2026 | 240 | 695 | 1910 |   | 11/11/2026 |
| 63255 | 1 | C | 10 | 20919 | TEN SLEEP UTILITIES LLC | E1272 | 2110 | 08/20/2026 | 10/31/2026 | 11/02/2026 | 248 | 720 | 1985 |   | 11/02/2026 |
| 63258 | 1 | C | 10 | 20394 | TONGUE RIVER PIPELINE LLC | M1049 | 3100 | 08/20/2026 | 10/11/2026 | 10/13/2026 | 548 | 1590 | 4370 |   | 11/06/2026 |
| 63264 | 1 | C | 20 | 20261 | BIGHORN PAINTING | P1117 | 5070 | 08/20/2026 | 11/08/2026 | 11/08/2026 | 266 | 770 | 2120 |   | 11/08/2026 |
| 63267 | 1 | C | 30 | 21206 | GRANITE SPRINGS CONCRETE INC | M1131 | 3100 | 08/20/2026 | 10/31/2026 | 11/03/2026 | 560 | 1625 | 4470 |   | 11/03/2026 |
| 63269 | 1 | C | 40 | 21220 | TONGUE RIVER DRYWALL INC | P1149 | 5020 | 08/20/2026 | 11/07/2026 | 11/10/2026 | 143 | 415 | 1135 |   | 11/10/2026 |
| 63273 | 1 | C | 10 | 20555 | WIND RIVER PAVING INC | P1115 | 5020 | 08/21/2026 | 11/17/2026 | 11/17/2026 | 124 | 360 | 990 |   | 11/17/2026 |
| 63280 | 1 | C | 40 | 20527 | LONE TREE ENERGY SERVICES | P1158 | 5020 | 08/21/2026 | 11/21/2026 | 11/22/2026 | 129 | 375 | 1035 |   | 11/22/2026 |
| 63284 | 2 | C | 10 | 21080 | LARAMIE PEAK WIND SERVICES | E1333 | 2035 | 08/22/2026 | 10/30/2026 | 11/01/2026 | 284 | 825 | 2275 |   | 11/01/2026 |
| 63318 | 1 | C | 30 | 20709 | BEAR LODGE UTILITIES INC | A1208 | 1032 | 08/23/2026 | 11/26/2026 | 11/27/2026 | 200 | 580 | 1595 |   | 11/27/2026 |
| 63340 | 3 | C | 40 | 20296 | IRON MOUNTAIN PIPELINE CO | M1102 | 3080 | 08/24/2026 | 11/10/2026 | 11/10/2026 | 421 | 1220 | 3360 |   | 11/10/2026 |
| 63342 | 1 | C | 40 | 20135 | CHALK BLUFF UTILITIES INC | P1006 | 5110 | 08/24/2026 | 11/16/2026 | 11/20/2026 | 81 | 235 | 645 |   | 11/20/2026 |
| 63347 | 2 | C | 30 | 21206 | GRANITE SPRINGS CONCRETE INC | E1048 | 2080 | 08/25/2026 | 11/04/2026 | 11/05/2026 | 460 | 1335 | 3670 |   | 11/05/2026 |

… (523 more rows in the original file)

## YB\_contract\_lines\_hist\_thru\_2026-10.csv

[Open the file](inputs/YB_contract_lines_hist_thru_2026-10.csv) · CSV table, 1,006 KB

| CONTRACT | LINE | STATUS | WRITE\_BR | CUST\_NO | CUST\_NAME | UNIT | BILL\_CLASS | DATE\_OUT | OFF\_RENT | DATE\_IN | RATE\_DAY | RATE\_WK | RATE\_4WK | EXCH\_FOR | LAST\_CHG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48322 | 1 | C | 40 | 20226 | ABSAROKA STEEL ERECTORS CO | C1047 | 4066 | 06/01/2024 | 02/02/2025 | 02/08/2025 | 588 | 1705 | 4690 |   | 02/08/2025 |
| 48568 | 4 | C | 10 | 20933 | GRANITE SPRINGS FRAMING LLC | E1092 | 2110 | 06/05/2024 | 12/17/2024 | 12/19/2024 | 234 | 680 | 1875 |   | 12/19/2024 |
| 48928 | 1 | C | 40 | 20807 | TONGUE RIVER BUILDERS CO | E1038 | 2420 | 06/16/2024 | 01/22/2025 | 01/28/2025 | 909 | 2635 | 7245 |   | 01/28/2025 |
| 49030 | 2 | C | 10 | 20884 | IRON MOUNTAIN STEEL ERECTORS CO | E1238 | 2110 | 06/22/2024 | 03/09/2025 | 03/12/2025 | 241 | 700 | 1930 |   | 03/12/2025 |
| 49339 | 3 | C | 40 | 20226 | ABSAROKA STEEL ERECTORS CO | P1089 | 5110 | 07/06/2024 | 12/19/2024 | 12/20/2024 | 79 | 230 | 635 |   | 12/20/2024 |
| 49353 | 1 | C | 40 | 21115 | PRAIRIE WIND MECHANICAL | A1235 | 1060 | 07/07/2024 | 12/02/2024 | 12/02/2024 | 490 | 1420 | 3905 |   | 12/02/2024 |
| 49457 | 2 | C | 40 | 21220 | TONGUE RIVER DRYWALL INC | A1092 | 1080 | 07/14/2024 | 12/25/2024 | 12/25/2024 | 795 | 2305 | 6345 |   | 12/25/2024 |
| 49477 | 1 | C | 10 | 20674 | PRAIRIE WIND ELECTRIC INC | P1156 | 5020 | 07/15/2024 | 12/20/2024 | 12/20/2024 | 133 | 385 | 1060 |   | 12/20/2024 |
| 49762 | 1 | C | 10 | 21157 | POWDER BASIN MECHANICAL INC | C1018 | 4110 | 07/30/2024 | 12/09/2024 | 12/11/2024 | 224 | 650 | 1785 |   | 12/11/2024 |
| 49783 | 1 | C | 40 | 20695 | SAGEBRUSH PIPELINE CO | A1060 | 1019 | 07/31/2024 | 12/25/2024 | 12/26/2024 | 64 | 185 | 515 |   | 12/26/2024 |
| 49807 | 4 | C | 10 | 20821 | IRON MOUNTAIN PAVING INC | E1070 | 2035 | 08/02/2024 | 03/03/2025 | 03/04/2025 | 259 | 750 | 2065 |   | 03/04/2025 |
| 49820 | 1 | C | 10 | 21066 | ANTELOPE ELECTRIC LLC | A1144 | 1032 | 08/03/2024 | 02/04/2025 | 02/04/2025 | 219 | 635 | 1740 |   | 02/04/2025 |
| 49846 | 1 | C | 30 | 20338 | LODGEPOLE CONCRETE | E1044 | 2120 | 08/04/2024 | 03/03/2025 | 03/07/2025 | 440 | 1275 | 3500 |   | 03/07/2025 |
| 49962 | 1 | C | 40 | 21220 | TONGUE RIVER DRYWALL INC | P1037 | 5110 | 08/10/2024 | 12/10/2024 | 12/12/2024 | 78 | 225 | 620 |   | 12/12/2024 |
| 49999 | 1 | C | 40 | 21136 | LODGEPOLE AG SERVICES CO | C1029 | 4033 | 08/12/2024 | 01/01/2025 | 01/01/2025 | 234 | 680 | 1865 |   | 01/01/2025 |
| 50009 | 2 | C | 40 | 20835 | BIGHORN MASONRY | A1117 | 1060 | 08/13/2024 | 12/28/2024 | 12/31/2024 | 422 | 1225 | 3370 |   | 12/31/2024 |
| 50133 | 3 | C | 30 | 20723 | TONGUE RIVER STEEL ERECTORS INC | A1208 | 1032 | 08/21/2024 | 12/01/2024 | 12/07/2024 | 203 | 590 | 1620 |   | 12/07/2024 |
| 50139 | 1 | C | 50 | 20968 | SUNDANCE EXCAVATING | A1091 | 1026 | 08/21/2024 | 12/09/2024 | 12/09/2024 | 119 | 345 | 950 |   | 12/09/2024 |
| 50153 | 1 | C | 10 | 21143 | BIG HORN BASIN DRYWALL CO | E1016 | 2120 | 08/23/2024 | 12/22/2024 | 12/22/2024 | 416 | 1205 | 3310 |   | 12/22/2024 |
| 50159 | 2 | C | 40 | 20317 | SYBILLE PIPELINE | M1055 | 3100 | 08/23/2024 | 03/02/2025 | 03/03/2025 | 588 | 1705 | 4690 |   | 03/03/2025 |
| 50197 | 1 | C | 10 | 21017 | BIGHORN DRYWALL CO | P1137 | 5110 | 08/25/2024 | 12/15/2024 | 12/17/2024 | 79 | 230 | 635 |   | 12/17/2024 |
| 50198 | 1 | C | 30 | 20142 | RED CANYON MASONRY INC | M1044 | 3305 | 08/25/2024 | 12/08/2024 | 12/08/2024 | 129 | 375 | 1030 |   | 12/08/2024 |
| 50205 | 3 | C | 10 | 20800 | WIND RIVER PAINTING | E1013 | 2035 | 08/26/2024 | 12/05/2024 | 12/11/2024 | 253 | 735 | 2020 |   | 12/11/2024 |
| 50270 | 1 | C | 10 | 20989 | TONGUE RIVER ELECTRIC | P1072 | 5110 | 08/30/2024 | 12/11/2024 | 12/11/2024 | 81 | 235 | 640 |   | 12/11/2024 |
| 50311 | 1 | C | 30 | 20723 | TONGUE RIVER STEEL ERECTORS INC | A1047 | 1019 | 09/02/2024 | 12/01/2024 | 12/02/2024 | 60 | 175 | 480 |   | 12/02/2024 |
| 50317 | 2 | C | 40 | 20863 | RED CANYON PIPELINE CO | M1052 | 3080 | 09/02/2024 | 12/26/2024 | 12/26/2024 | 416 | 1205 | 3315 |   | 12/26/2024 |
| 50339 | 2 | C | 10 | 21094 | ABSAROKA PIPELINE INC | A1202 | 1026 | 09/04/2024 | 12/06/2024 | 12/06/2024 | 122 | 355 | 975 |   | 12/06/2024 |
| 50352 | 2 | C | 30 | 20198 | HORSE CREEK PAINTING CO | P1184 | 5020 | 09/04/2024 | 04/16/2025 | 04/17/2025 | 133 | 385 | 1065 |   | 04/17/2025 |
| 50356 | 2 | C | 40 | 20275 | BELLE BUTTE DRYWALL CO | E1005 | 2035 | 09/04/2024 | 12/17/2024 | 12/19/2024 | 267 | 775 | 2125 |   | 12/19/2024 |
| 50359 | 1 | C | 50 | 21059 | DRY FORK PIPELINE LLC | M1115 | 3206 | 09/04/2024 | 12/11/2024 | 12/12/2024 | 241 | 700 | 1920 |   | 12/12/2024 |
| 50372 | 1 | C | 40 | 21136 | LODGEPOLE AG SERVICES CO | P1130 | 5020 | 09/05/2024 | 12/12/2024 | 12/14/2024 | 129 | 375 | 1035 |   | 12/14/2024 |
| 50400 | 1 | C | 30 | 21150 | POWDER BASIN ROOFING LLC | C1006 | 4066 | 09/07/2024 | 01/27/2025 | 01/27/2025 | 583 | 1690 | 4650 |   | 01/27/2025 |
| 50461 | 1 | C | 40 | 21129 | GOSHEN WIND SERVICES | A1108 | 1060 | 09/10/2024 | 01/10/2025 | 01/10/2025 | 405 | 1175 | 3235 |   | 01/10/2025 |
| 50494 | 3 | C | 10 | 20912 | ANTELOPE MASONRY CO | E1083 | 2420 | 09/13/2024 | 01/21/2025 | 01/27/2025 | 960 | 2785 | 7660 |   | 01/27/2025 |
| 50498 | 1 | C | 30 | 20604 | DRY FORK WIND SERVICES CO | M1102 | 3080 | 09/13/2024 | 12/15/2024 | 12/16/2024 | 440 | 1275 | 3510 |   | 12/16/2024 |
| 50506 | 1 | C | 10 | 20800 | WIND RIVER PAINTING | E1186 | 2120 | 09/14/2024 | 02/17/2025 | 02/21/2025 | 409 | 1185 | 3265 |   | 02/21/2025 |
| 50532 | 1 | C | 30 | 20478 | NIOBRARA FRAMING LLC | E1137 | 2310 | 09/16/2024 | 01/09/2025 | 01/15/2025 | 633 | 1835 | 5050 |   | 01/15/2025 |
| 50589 | 2 | C | 30 | 20975 | TONGUE RIVER BUILDERS LLC | P1125 | 5070 | 09/19/2024 | 12/06/2024 | 12/10/2024 | 269 | 780 | 2145 |   | 12/10/2024 |
| 50604 | 2 | C | 40 | 20135 | CHALK BLUFF UTILITIES INC | A1022 | 1032 | 09/20/2024 | 01/27/2025 | 01/30/2025 | 241 | 700 | 1920 |   | 01/30/2025 |
| 50630 | 2 | C | 40 | 20835 | BIGHORN MASONRY | A1126 | 1026 | 09/21/2024 | 12/07/2024 | 12/08/2024 | 122 | 355 | 975 |   | 12/08/2024 |
| 50646 | 1 | C | 10 | 20555 | WIND RIVER PAVING INC | E1123 | 2080 | 09/22/2024 | 12/24/2024 | 12/27/2024 | 428 | 1240 | 3410 |   | 12/27/2024 |
| 50661 | 1 | C | 40 | 21129 | GOSHEN WIND SERVICES | M1041 | 3080 | 09/22/2024 | 02/01/2025 | 02/01/2025 | 390 | 1130 | 3105 |   | 02/01/2025 |
| 50668 | 2 | C | 10 | 20674 | PRAIRIE WIND ELECTRIC INC | C1016 | 4110 | 09/23/2024 | 12/27/2024 | 12/27/2024 | 250 | 725 | 1990 |   | 12/27/2024 |
| 50702 | 2 | C | 50 | 21059 | DRY FORK PIPELINE LLC | M1089 | 3305 | 09/24/2024 | 01/21/2025 | 01/27/2025 | 143 | 415 | 1140 |   | 01/27/2025 |
| 50703 | 1 | C | 10 | 20772 | GRANITE SPRINGS STEEL ERECTORS INC | A1049 | 1019 | 09/25/2024 | 12/11/2024 | 12/11/2024 | 69 | 200 | 555 |   | 12/11/2024 |
| 50710 | 1 | C | 30 | 21150 | POWDER BASIN ROOFING LLC | E1109 | 2110 | 09/25/2024 | 12/30/2024 | 12/30/2024 | 236 | 685 | 1880 |   | 12/30/2024 |
| 50717 | 1 | C | 40 | 20296 | IRON MOUNTAIN PIPELINE CO | P1124 | 5375 | 09/25/2024 | 12/13/2024 | 12/14/2024 | 290 | 840 | 2310 |   | 12/14/2024 |
| 50738 | 1 | C | 50 | 20436 | RED CANYON PIPELINE INC | A1133 | 1019 | 09/26/2024 | 03/16/2025 | 03/16/2025 | 69 | 200 | 545 |   | 03/16/2025 |
| 50738 | 2 | C | 50 | 20436 | RED CANYON PIPELINE INC | E1234 | 2110 | 09/26/2024 | 12/11/2024 | 12/13/2024 | 240 | 695 | 1915 |   | 12/13/2024 |
| 50752 | 1 | C | 30 | 21171 | HORSE CREEK ENERGY SERVICES CO | A1270 | 1045 | 09/28/2024 | 01/16/2025 | 01/16/2025 | 305 | 885 | 2435 |   | 01/16/2025 |
| 50758 | 1 | C | 50 | 20499 | SAGEBRUSH EXCAVATING | A1199 | 1019 | 09/28/2024 | 12/23/2024 | 12/26/2024 | 62 | 180 | 495 |   | 12/26/2024 |
| 50786 | 2 | C | 40 | 20121 | LODGEPOLE WIND SERVICES INC | E1062 | 2080 | 09/30/2024 | 01/15/2025 | 01/21/2025 | 469 | 1360 | 3735 |   | 01/21/2025 |
| 50797 | 1 | C | 10 | 21122 | POWDER BASIN ROOFING INC | A1083 | 1019 | 10/01/2024 | 01/14/2025 | 01/14/2025 | 71 | 205 | 560 |   | 01/14/2025 |
| 50797 | 2 | C | 10 | 21122 | POWDER BASIN ROOFING INC | E1074 | 2120 | 10/01/2024 | 01/13/2025 | 01/16/2025 | 433 | 1255 | 3445 |   | 01/16/2025 |
| 50812 | 1 | C | 30 | 20100 | WAGONHOUND STEEL ERECTORS CO | P1186 | 5020 | 10/01/2024 | 12/12/2024 | 12/14/2024 | 117 | 340 | 930 |   | 12/14/2024 |
| 50819 | 1 | C | 40 | 21038 | BELLE BUTTE DRYWALL LLC | A1102 | 1060 | 10/01/2024 | 01/27/2025 | 01/29/2025 | 505 | 1465 | 4025 |   | 01/29/2025 |
| 50838 | 3 | C | 10 | 20541 | WIND RIVER PIPELINE INC | E1243 | 2310 | 10/03/2024 | 12/21/2024 | 12/22/2024 | 676 | 1960 | 5390 |   | 12/22/2024 |
| 50839 | 1 | C | 10 | 21010 | LODGEPOLE ENERGY SERVICES CO | M1073 | 3080 | 10/03/2024 | 12/25/2024 | 12/31/2024 | 428 | 1240 | 3415 |   | 12/31/2024 |
| 50858 | 2 | C | 20 | 21241 | ABSAROKA PIPELINE LLC | A1296 | 1026 | 10/04/2024 | 12/27/2024 | 12/29/2024 | 124 | 360 | 985 |   | 12/29/2024 |

… (9,130 more rows in the original file)

## YB\_fleet\_master\_2026-11-30.xlsx

[Open the file](inputs/YB_fleet_master_2026-11-30.xlsx) · Excel workbook, 54 KB

**Sheet: Active**

| UNIT | CAT\_CLASS | DESCRIPTION | MAKE | MODEL | MODEL\_YR | SERIAL | HOME\_BR | IN\_SERVICE | BOOK\_COST | SOURCE | PRIOR\_TAG | METER |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1003 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2015 | 3549065535 | 10 | 2015-08-12 | 12824 | N |   | 5145 |
| A1006 | 1045 | 45' ARTIC BOOM | JLG | 450AJ | 2015 | 4951708468 | 50 | 2015-09-01 | 49955 | N |   | 4000 |
| A1010 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2016 | MP58L58454 | 40 | 2016-07-25 | 83957 | N |   | 2873 |
| A1012 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2016 | C20937024 | 30 | 2016-09-21 | 12162 | N |   | 2025 |
| A1013 | 1032 | 32' RT SCISSOR | JLG | 3394RT | 2016 | PH61K85176 | 30 | 2016-09-25 | 35151 | N |   | 3164 |
| A1014 | 1032 | 32' RT SCISSOR | Genie | GS-3369 RT | 2016 | MA85M77350 | 10 | 2016-11-23 | 34539 | N |   | 3199 |
| A1016 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2016 | XSH530034 | 10 | 2016-12-22 | 12630 | N |   | 1946 |
| A1017 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2017 | 6268412609 | 30 | 2017-02-16 | 19768 | N |   | 1927 |
| A1018 | 1060 | 60' STRAIGHT BOOM | JLG | 600S | 2017 | V64738895 | 40 | 2017-05-10 | 87335 | N |   | 4973 |
| A1019 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2017 | ZU37L98931 | 40 | 2017-05-21 | 13409 | N |   | 3833 |
| A1027 | 1060 | 60' STRAIGHT BOOM | JLG | 600S | 2017 | 3932727126 | 30 | 2017-06-24 | 87461 | N |   | 3098 |
| A1029 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2017 | PB12R13480 | 40 | 2017-08-19 | 13152 | N |   | 4751 |
| A1034 | 1032 | 32' RT SCISSOR | Genie | GS-3369 RT | 2017 | T13601742 | 50 | 2017-09-02 | 37523 | N |   | 4322 |
| A1042 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2017 | XTY991211 | 20 | 2017-10-26 | 13371 | N |   | 3166 |
| A1045 | 1080 | 80' STRAIGHT BOOM | JLG | 800S | 2017 | E00555039 | 30 | 2017-12-11 | 134526 | N |   | 3683 |
| A1048 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2018 | 8267513069 | 30 | 2018-02-06 | 19777 | N |   | 1772 |
| A1049 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2018 | WCE385344 | 10 | 2018-02-11 | 13699 | N |   | 3251 |
| A1050 | 1080 | 80' STRAIGHT BOOM | JLG | 800S | 2018 | GF57K13716 | 30 | 2018-03-14 | 143107 | N |   | 2377 |
| A1053 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2018 | FXB624983 | 40 | 2018-04-11 | 13582 | N |   | 4144 |
| A1056 | 1045 | 45' ARTIC BOOM | Genie | Z-45 FE | 2018 | W33665989 | 10 | 2018-04-18 | 54367 | N |   | 1743 |
| A1058 | 1026 | 26' ELEC SCISSOR | Skyjack | SJ3226 | 2018 | VBE484292 | 10 | 2018-05-01 | 20103 | N |   | 3532 |
| A1059 | 1045 | 45' ARTIC BOOM | Genie | Z-45 FE | 2018 | ZR13U96920 | 10 | 2018-06-27 | 56826 | N |   | 4015 |
| A1060 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2018 | XL61L16005 | 40 | 2018-07-08 | 13260 | N |   | 2164 |
| A1062 | 1045 | 45' ARTIC BOOM | Genie | Z-45 FE | 2018 | 3560287097 | 40 | 2018-08-09 | 54949 | N |   | 4031 |
| A1063 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2018 | KG40N94743 | 50 | 2018-09-02 | 85581 | N |   | 3934 |
| A1065 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2018 | P43803217 | 30 | 2018-09-09 | 13416 | N |   | 1536 |
| A1067 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2018 | 3891042838 | 20 | 2018-09-18 | 20745 | N |   | 3453 |
| A1070 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2018 | KPD186439 | 40 | 2018-10-03 | 13763 | N |   | 1475 |
| A1076 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2018 | ZLD526825 | 10 | 2018-10-18 | 13791 | N |   | 2671 |
| A1079 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2018 | D80959674 | 50 | 2018-12-04 | 14148 | N |   | 1994 |
| A1082 | 1032 | 32' RT SCISSOR | Genie | GS-3369 RT | 2018 | XWG283345 | 10 | 2018-12-07 | 37607 | N |   | 2322 |
| A1083 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2018 | XMU727123 | 10 | 2018-12-15 | 12905 | N |   | 3619 |
| A1084 | 1032 | 32' RT SCISSOR | JLG | 3394RT | 2018 | S02205237 | 50 | 2018-12-18 | 36621 | N |   | 2291 |
| A1085 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2018 | 5014591201 | 20 | 2018-12-20 | 19724 | N |   | 1837 |
| A1088 | 1032 | 32' RT SCISSOR | JLG | 3394RT | 2018 | PY67X07441 | 40 | 2018-12-24 | 35994 | N |   | 3317 |
| A1089 | 1032 | 32' RT SCISSOR | Genie | GS-3369 RT | 2019 | SWD989419 | 40 | 2019-01-08 | 38058 | N |   | 2629 |
| A1091 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2019 | 9648353364 | 50 | 2019-01-10 | 20426 | N |   | 3567 |
| A1092 | 1080 | 80' STRAIGHT BOOM | JLG | 800S | 2019 | 4170494751 | 40 | 2019-03-03 | 156558 | N |   | 2018 |
| A1098 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2019 | CB95U57034 | 40 | 2019-05-19 | 13575 | N |   | 3410 |
| A1105 | 1080 | 80' STRAIGHT BOOM | Genie | S-80 XC | 2019 | MA34J32297 | 10 | 2019-08-13 | 153746 | N |   | 2575 |
| A1106 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2019 | 8346648730 | 10 | 2019-08-15 | 13998 | N |   | 1902 |
| A1109 | 1045 | 45' ARTIC BOOM | JLG | 450AJ | 2019 | 7290376913 | 40 | 2019-10-26 | 56402 | N |   | 3534 |
| A1110 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2019 | 9824337104 | 10 | 2019-12-11 | 14099 | N |   | 1462 |
| A1114 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2020 | 0487264958 | 10 | 2020-01-23 | 96757 | N |   | 3207 |
| A1117 | 1060 | 60' STRAIGHT BOOM | JLG | 600S | 2020 | 1610384741 | 40 | 2020-03-13 | 90755 | N |   | 2053 |
| A1119 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2020 | 6559501764 | 40 | 2020-03-27 | 14460 | N |   | 3366 |
| A1122 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2020 | RMD760622 | 50 | 2020-04-15 | 15123 | N |   | 2096 |
| A1124 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2020 | 5517275108 | 50 | 2020-05-05 | 14342 | N |   | 3280 |
| A1126 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2020 | 8044739226 | 40 | 2020-05-26 | 21346 | N |   | 2408 |
| A1127 | 1026 | 26' ELEC SCISSOR | Skyjack | SJ3226 | 2020 | F83647155 | 10 | 2020-06-21 | 20746 | N |   | 1689 |
| A1128 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2020 | Y37881243 | 10 | 2020-08-19 | 14551 | N |   | 2718 |
| A1129 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2020 | XD52E69429 | 50 | 2020-10-03 | 14830 | N |   | 2524 |
| A1130 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2020 | LV59W96350 | 10 | 2020-10-13 | 13942 | N |   | 2534 |
| A1133 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2020 | M88323037 | 50 | 2020-12-13 | 14389 | N |   | 2018 |
| A1136 | 1026 | 26' ELEC SCISSOR | Skyjack | SJ3226 | 2021 | MFA756216 | 30 | 2021-02-10 | 23509 | N |   | 1485 |
| A1138 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2021 | 1098005185 | 10 | 2021-02-24 | 14330 | N |   | 2297 |
| A1141 | 1045 | 45' ARTIC BOOM | Genie | Z-45 FE | 2021 | RN98L91935 | 30 | 2021-03-13 | 64283 | N |   | 1240 |
| A1143 | 1060 | 60' STRAIGHT BOOM | JLG | 600S | 2021 | PLP200218 | 10 | 2021-05-02 | 99863 | N |   | 2322 |
| A1144 | 1032 | 32' RT SCISSOR | JLG | 3394RT | 2021 | LJ26W84132 | 10 | 2021-05-19 | 40763 | N |   | 2195 |

… (547 more rows in the original file)

**Sheet: Disposed**

| UNIT | CAT\_CLASS | DESCRIPTION | MAKE | MODEL | MODEL\_YR | SERIAL | LAST\_BR | IN\_SERVICE | BOOK\_COST | SOURCE | PRIOR\_TAG | DISPOSED | HOW | PROCEEDS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1001 | 1026 | 26' ELEC SCISSOR | Skyjack | SJ3226 | 2015 | 9770790090 | 10 | 2015-07-12 | 19325 | N |   | 2025-05-05 | RETAIL | 3050 |
| A1007 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2016 | BD67V80701 | 10 | 2016-05-11 | 12057 | N |   | 2025-01-07 | TRADE | 2200 |
| A1022 | 1032 | 32' RT SCISSOR | Genie | GS-3369 RT | 2017 | VZU348408 | 10 | 2017-05-23 | 34975 | N |   | 2025-03-08 | TRADE | 7450 |
| A1025 | 1032 | 32' RT SCISSOR | Genie | GS-3369 RT | 2017 | XXL916898 | 10 | 2017-06-15 | 35688 | N |   | 2024-12-06 | AUCTION | 7700 |
| A1031 | 1045 | 45' ARTIC BOOM | Genie | Z-45 FE | 2017 | CZ52G54863 | 10 | 2017-08-19 | 56322 | N |   | 2025-08-20 | AUCTION | 12450 |
| A1037 | 1019 | 19' ELEC SCISSOR | Genie | GS-1932 | 2017 | L71427229 | 10 | 2017-10-10 | 13026 | N |   | 2025-01-17 | TRADE | 2900 |
| A1040 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2017 | N11166643 | 30 | 2017-10-17 | 84069 | N |   | 2026-06-19 | AUCTION | 19000 |
| A1047 | 1019 | 19' ELEC SCISSOR | Skyjack | SJ3219 | 2018 | VW95V02105 | 30 | 2018-01-13 | 13254 | N |   | 2025-06-20 | AUCTION | 3050 |
| A1073 | 1045 | 45' ARTIC BOOM | Genie | Z-45 FE | 2018 | LL98K93429 | 40 | 2018-10-06 | 54712 | N |   | 2025-05-01 | AUCTION | 13950 |
| A1075 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2018 | E65783775 | 30 | 2018-10-13 | 87635 | N |   | 2025-04-13 | RETAIL | 22400 |
| A1095 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2019 | TC37T38525 | 20 | 2019-04-13 | 20446 | N |   | 2025-10-27 | AUCTION | 5500 |
| A1096 | 1032 | 32' RT SCISSOR | JLG | 3394RT | 2019 | 7715123179 | 30 | 2019-04-17 | 40159 | N |   | 2025-01-15 | AUCTION | 10850 |
| A1100 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2019 | 7958565530 | 30 | 2019-06-02 | 20419 | N |   | 2025-08-16 | RETAIL | 5600 |
| A1102 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2019 | XTV533916 | 40 | 2019-08-08 | 90401 | N |   | 2026-03-14 | RETAIL | 25350 |
| A1108 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2019 | KX11F97538 | 30 | 2019-08-20 | 88165 | N |   | 2026-06-12 | TRADE | 24800 |
| A1111 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2019 | WXR917017 | 10 | 2019-12-17 | 92914 | N |   | 2026-06-02 | AUCTION | 27050 |
| A1288 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2013 | X66752696 | 20 | 2024-10-01 | 2700 | A | SR-119 | 2024-11-23 | AUCTION | 1150 |
| A1293 | 1019 | 19' ELEC SCISSOR | JLG | ES1932 | 2014 | VW41J20768 | 20 | 2024-10-01 | 3050 | A | SR-118 | 2026-09-12 | TRADE | 1600 |
| A1295 | 1026 | 26' ELEC SCISSOR | Skyjack | SJ3226 | 2010 | B81766732 | 20 | 2024-10-01 | 2300 | A | SR-207 | 2025-02-24 | AUCTION | 1500 |
| A1300 | 1026 | 26' ELEC SCISSOR | Genie | GS-2632 | 2018 | ANE379694 | 20 | 2024-10-01 | 8650 | A | SR-205 | 2025-01-23 | RETAIL | 5150 |
| A1313 | 1032 | 32' RT SCISSOR | Genie | GS-3369 RT | 2013 | 1211639073 | 20 | 2024-10-01 | 7950 | A | SR-109 | 2025-01-14 | RETAIL | 3350 |
| A1317 | 1045 | 45' ARTIC BOOM | Genie | Z-45 FE | 2018 | 8840922829 | 20 | 2024-10-01 | 21450 | A | SR-192 | 2025-08-16 | TRADE | 13650 |
| A1335 | 1060 | 60' STRAIGHT BOOM | Genie | S-60 XC | 2019 | EA21P42005 | 20 | 2024-10-01 | 36600 | A | SR-169 | 2026-05-24 | AUCTION | 25050 |
| C1011 | 4033 | DBL DRUM ROLLER 47IN | Wacker | RD28-120 | 2016 | YTN877660 | 30 | 2016-03-17 | 34777 | N |   | 2026-09-30 | AUCTION | 6200 |
| E1005 | 2035 | MINI EX 3.5T | Bobcat | E35 | 2015 | KH00F50592 | 40 | 2015-11-22 | 37875 | N |   | 2025-03-24 | AUCTION | 6400 |
| E1010 | 2035 | MINI EX 3.5T | Kubota | KX040-4 | 2016 | 0672823775 | 50 | 2016-02-15 | 38108 | N |   | 2026-01-16 | AUCTION | 6700 |
| E1011 | 2120 | COMPACT TRACK LDR | Bobcat | T770 | 2016 | SLP120596 | 10 | 2016-03-10 | 57191 | N |   | 2025-06-03 | AUCTION | 10150 |
| E1022 | 2035 | MINI EX 3.5T | Kubota | KX040-4 | 2017 | ED45T17617 | 40 | 2017-01-26 | 38800 | N |   | 2025-11-27 | RETAIL | 7900 |
| E1033 | 2210 | BACKHOE 4WD EXT | Deere | 310SL | 2017 | NX93N60337 | 50 | 2017-10-06 | 77381 | N |   | 2025-06-17 | RETAIL | 17400 |
| E1044 | 2120 | COMPACT TRACK LDR | Bobcat | T770 | 2018 | 5004088941 | 30 | 2018-04-19 | 62331 | N |   | 2025-06-23 | AUCTION | 15000 |
| E1049 | 2035 | MINI EX 3.5T | Bobcat | E35 | 2018 | H83820942 | 10 | 2018-07-14 | 38625 | N |   | 2025-11-30 | AUCTION | 9550 |
| E1053 | 2310 | WHEEL LDR 2.5YD | Deere | 444 P | 2018 | 0312817110 | 50 | 2018-10-12 | 136677 | N |   | 2025-07-01 | RETAIL | 34950 |
| E1059 | 2120 | COMPACT TRACK LDR | Bobcat | T770 | 2018 | KSF007378 | 10 | 2018-12-16 | 62436 | N |   | 2025-07-01 | AUCTION | 16300 |
| E1060 | 2110 | SKID STEER 2200LB | Bobcat | S650 | 2018 | 1678788755 | 50 | 2018-12-26 | 38829 | N |   | 2024-12-27 | AUCTION | 10150 |
| E1062 | 2080 | MINI EX 8T | Deere | 75G | 2019 | 0126612366 | 40 | 2019-04-09 | 84422 | N |   | 2025-06-27 | RETAIL | 22800 |
| E1068 | 2110 | SKID STEER 2200LB | Case | SR240 | 2019 | MK83Z88402 | 40 | 2019-05-05 | 38753 | N |   | 2026-03-12 | AUCTION | 10550 |
| E1071 | 2210 | BACKHOE 4WD EXT | Deere | 310SL | 2019 | MPC713003 | 30 | 2019-10-11 | 89072 | N |   | 2026-04-06 | TRADE | 25450 |
| E1263 | 2110 | SKID STEER 2200LB | Bobcat | S650 | 2015 | HN50C80157 | 20 | 2024-10-01 | 11950 | A | SR-107 | 2025-05-13 | AUCTION | 6300 |
| E1274 | 2110 | SKID STEER 2200LB | Bobcat | S650 | 2017 | 6017597048 | 20 | 2024-10-01 | 13450 | A | SR-159 | 2025-04-25 | AUCTION | 8100 |
| M1007 | 3080 | TELEHANDLER 8K | Genie | GTH-844 | 2015 | 9063203780 | 10 | 2015-11-01 | 72614 | N |   | 2026-11-08 | RETAIL | 12150 |
| M1013 | 3080 | TELEHANDLER 8K | Genie | GTH-844 | 2015 | M19063967 | 50 | 2015-11-11 | 75747 | N |   | 2025-10-02 | TRADE | 12700 |
| M1017 | 3305 | WHSE FORKLIFT 5K | Hyster | S50FT | 2017 | 9871354279 | 50 | 2017-01-02 | 26481 | N |   | 2025-04-30 | AUCTION | 5350 |
| M1020 | 3080 | TELEHANDLER 8K | JLG | G8-42A | 2017 | CW71C10577 | 30 | 2017-01-04 | 82334 | N |   | 2025-09-30 | RETAIL | 16650 |
| M1024 | 3080 | TELEHANDLER 8K | Genie | GTH-844 | 2017 | SR52R56050 | 30 | 2017-06-17 | 76098 | N |   | 2026-02-13 | TRADE | 16450 |
| M1030 | 3206 | RT FORKLIFT 6K | Case | 586H | 2017 | HN14G78640 | 30 | 2017-11-21 | 49086 | N |   | 2025-03-04 | AUCTION | 11200 |
| M1032 | 3305 | WHSE FORKLIFT 5K | Hyster | S50FT | 2018 | CJ07R86020 | 10 | 2018-01-11 | 25883 | N |   | 2026-07-04 | RETAIL | 6000 |
| M1038 | 3305 | WHSE FORKLIFT 5K | Toyota | 8FGCU25 | 2018 | 0919240721 | 30 | 2018-05-06 | 26561 | N |   | 2026-09-05 | TRADE | 6400 |
| M1041 | 3080 | TELEHANDLER 8K | Genie | GTH-844 | 2019 | 4033744608 | 40 | 2019-03-15 | 80338 | N |   | 2026-07-22 | AUCTION | 21550 |
| M1180 | 3305 | WHSE FORKLIFT 5K | Toyota | 8FGCU25 | 2015 | BY09K39068 | 20 | 2024-10-01 | 5950 | A | SR-173 | 2025-06-05 | AUCTION | 3300 |
| P1003 | 5375 | AIR COMP 375CFM | Sullair | 375 | 2016 | D07497763 | 30 | 2016-01-09 | 50004 | N |   | 2026-07-20 | AUCTION | 8650 |
| P1021 | 5110 | LIGHT TOWER LED | Wacker | LTV6 | 2017 | YCG073512 | 40 | 2017-02-03 | 10786 | N |   | 2026-05-17 | RETAIL | 2200 |
| P1024 | 5020 | GENERATOR 20KW TOW | Doosan | G25 | 2017 | HT26U66793 | 30 | 2017-07-21 | 19463 | N |   | 2025-09-26 | AUCTION | 4250 |
| P1025 | 5070 | GENERATOR 70KW TOW | MQ Power | DCA70 | 2017 | JPH765392 | 10 | 2017-07-26 | 42182 | N |   | 2026-02-21 | AUCTION | 9250 |
| P1031 | 5185 | AIR COMP 185CFM | Sullair | 185 | 2017 | KMJ977782 | 30 | 2017-10-22 | 21186 | N |   | 2026-06-08 | RETAIL | 4800 |
| P1043 | 5070 | GENERATOR 70KW TOW | MQ Power | DCA70 | 2018 | R52372772 | 40 | 2018-03-22 | 41448 | N |   | 2025-06-14 | RETAIL | 9900 |
| P1048 | 5070 | GENERATOR 70KW TOW | Atlas Copco | QAS70 | 2018 | W87861526 | 10 | 2018-05-11 | 42867 | N |   | 2025-11-14 | RETAIL | 10400 |
| P1053 | 5020 | GENERATOR 20KW TOW | Generac | MMG25 | 2018 | NB52K52814 | 30 | 2018-07-13 | 21750 | N |   | 2025-04-15 | AUCTION | 5400 |
| P1055 | 5110 | LIGHT TOWER LED | Generac | MLT6 | 2018 | ZN09R85187 | 40 | 2018-09-20 | 11541 | N |   | 2025-06-10 | AUCTION | 2900 |
| P1058 | 5110 | LIGHT TOWER LED | Generac | MLT6 | 2018 | DE96N95227 | 10 | 2018-10-05 | 10843 | N |   | 2025-08-17 | AUCTION | 2750 |

… (5 more rows in the original file)

**Sheet: Cat-Class**

| CAT\_CLASS | DESCRIPTION | GROUP |
|---|---|---|
| 1019 | 19' ELEC SCISSOR | AERIAL |
| 1026 | 26' ELEC SCISSOR | AERIAL |
| 1032 | 32' RT SCISSOR | AERIAL |
| 1045 | 45' ARTIC BOOM | AERIAL |
| 1060 | 60' STRAIGHT BOOM | AERIAL |
| 1080 | 80' STRAIGHT BOOM | AERIAL |
| 2035 | MINI EX 3.5T | EARTH |
| 2080 | MINI EX 8T | EARTH |
| 2110 | SKID STEER 2200LB | EARTH |
| 2120 | COMPACT TRACK LDR | EARTH |
| 2210 | BACKHOE 4WD EXT | EARTH |
| 2310 | WHEEL LDR 2.5YD | EARTH |
| 2420 | EXCAVATOR 20T | EARTH |
| 3080 | TELEHANDLER 8K | MATERIAL |
| 3100 | TELEHANDLER 10K | MATERIAL |
| 3206 | RT FORKLIFT 6K | MATERIAL |
| 3305 | WHSE FORKLIFT 5K | MATERIAL |
| 4033 | DBL DRUM ROLLER 47IN | COMPACT |
| 4066 | SMOOTH DRUM ROLLER 66IN | COMPACT |
| 4110 | TRENCH ROLLER RC | COMPACT |
| 5020 | GENERATOR 20KW TOW | POWER |
| 5070 | GENERATOR 70KW TOW | POWER |
| 5110 | LIGHT TOWER LED | POWER |
| 5185 | AIR COMP 185CFM | POWER |
| 5375 | AIR COMP 375CFM | POWER |
| 6040 | INDIRECT HEATER 400K | HEAT |
| 6060 | GROUND THAW UNIT | HEAT |

**Sheet: Branch**

| BR | NAME | ST | MANAGER | OPENED |
|---|---|---|---|---|
| 10 | Cheyenne | WY | Noah Dominguez | 1987 |
| 20 | Laramie | WY | Brittany Dubois | 2024 |
| 30 | Casper | WY | Glenda Jones | 1996 |
| 40 | Gillette | WY | Alan Crabtree | 2005 |
| 50 | Scottsbluff | NE | Julia Ray | 2013 |

## YB\_invoice\_lines\_2026-11.csv

[Open the file](inputs/YB_invoice_lines_2026-11.csv) · CSV table, 60 KB

| INV\_NO | INV\_DATE | BR | CONTRACT | LINE | TYPE | UNIT | BILL\_FROM | BILL\_THRU | CYC | RENT | DMG\_WAIVER | ENV\_FEE | HAUL | FUEL | REF\_INV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 744666 | 11/01/2026 | 10 | 61902 | 3 | RN | P1105 | 10/04/2026 | 10/31/2026 | 6 | 575.00 | 0.00 | 8.62 | 185.00 | 0.00 |   |
| 744667 | 11/01/2026 | 10 | 62737 | 3 | RN | P1121 | 10/04/2026 | 10/31/2026 | 4 | 1110.00 | 155.40 | 16.65 | 0.00 | 0.00 |   |
| 744668 | 11/01/2026 | 10 | 62749 | 1 | RN | P1278 | 10/05/2026 | 10/31/2026 | 4 | 640.00 | 0.00 | 9.60 | 145.00 | 154.81 |   |
| 744669 | 11/01/2026 | 10 | 63948 | 1 | RN | E1070 | 10/04/2026 | 10/31/2026 | 1 | 2170.00 | 0.00 | 24.50 | 185.00 | 0.00 |   |
| 744670 | 11/01/2026 | 10 | 64320 | 2 | RN | C1016 | 10/28/2026 | 10/31/2026 | 1 | 745.00 | 104.30 | 11.17 | 280.00 | 24.94 |   |
| 744671 | 11/01/2026 | 20 | 62328 | 1 | RN | P1233 | 10/04/2026 | 10/31/2026 | 5 | 645.00 | 0.00 | 9.67 | 185.00 | 58.41 |   |
| 744672 | 11/01/2026 | 20 | 63474 | 1 | RN | E1256 | 10/28/2026 | 10/31/2026 | 3 | 735.00 | 102.90 | 11.03 | 240.00 | 91.12 |   |
| 744673 | 11/01/2026 | 20 | 63529 | 1 | RN | P1219 | 10/04/2026 | 10/31/2026 | 2 | 1110.00 | 155.40 | 16.65 | 0.00 | 0.00 |   |
| 744674 | 11/01/2026 | 20 | 63951 | 1 | RN | E1268 | 10/04/2026 | 10/31/2026 | 1 | 2090.00 | 292.60 | 24.50 | 95.00 | 0.00 |   |
| 744675 | 11/01/2026 | 30 | 63952 | 1 | RN | A1176 | 10/04/2026 | 10/31/2026 | 1 | 530.00 | 74.20 | 7.95 | 185.00 | 0.00 |   |
| 744676 | 11/01/2026 | 30 | 63955 | 1 | RN | E1195 | 10/04/2026 | 10/31/2026 | 1 | 6115.00 | 856.10 | 24.50 | 220.00 | 0.00 |   |
| 744677 | 11/01/2026 | 30 | 64385 | 1 | RN | E1025 | 10/31/2026 | 10/31/2026 | 1 | 916.00 | 0.00 | 13.74 | 220.00 | 0.00 |   |
| 744678 | 11/01/2026 | 40 | 63537 | 1 | RN | E1317 | 10/04/2026 | 10/31/2026 | 2 | 3640.00 | 0.00 | 24.50 | 0.00 | 0.00 |   |
| 744679 | 11/01/2026 | 40 | 63965 | 1 | RN | P1099 | 10/04/2026 | 10/31/2026 | 1 | 650.00 | 91.00 | 9.75 | 310.00 | 0.00 |   |
| 744680 | 11/01/2026 | 40 | 64065 | 5 | RN | M1156 | 10/11/2026 | 10/31/2026 | 1 | 4805.00 | 672.70 | 24.50 | 335.00 | 0.00 |   |
| 744681 | 11/01/2026 | 40 | 64392 | 2 | RN | E1161 | 10/31/2026 | 10/31/2026 | 1 | 441.00 | 61.74 | 6.61 | 495.00 | 0.00 |   |
| 744681 | 11/01/2026 | 40 | 64392 | 3 | RN | C1050 | 10/31/2026 | 10/31/2026 | 1 | 633.00 | 0.00 | 9.49 | 405.00 | 0.00 |   |
| 744682 | 11/01/2026 | 40 | 64393 | 1 | RN | P1221 | 10/31/2026 | 10/31/2026 | 1 | 143.00 | 20.02 | 2.15 | 310.00 | 0.00 |   |
| 744683 | 11/01/2026 | 50 | 64143 | 1 | RN | P1114 | 10/16/2026 | 10/31/2026 | 1 | 1090.00 | 152.60 | 16.35 | 190.00 | 0.00 |   |
| 744684 | 11/02/2026 | 10 | 62579 | 3 | RN | E1083 | 09/23/2026 | 10/10/2026 | 4 | 7935.00 | 1110.90 | 24.50 | 125.00 | 0.00 |   |
| 744685 | 11/02/2026 | 10 | 63545 | 2 | RN | P1132 | 10/05/2026 | 11/01/2026 | 2 | 1085.00 | 151.90 | 16.27 | 0.00 | 0.00 |   |
| 744686 | 11/02/2026 | 10 | 63576 | 1 | RN | E1243 | 10/07/2026 | 10/25/2026 | 2 | 5350.00 | 749.00 | 24.50 | 240.00 | 0.00 |   |
| 744687 | 11/02/2026 | 10 | 64128 | 1 | RN | A1380 | 10/16/2026 | 11/01/2026 | 1 | 925.00 | 129.50 | 13.88 | 270.00 | 0.00 |   |
| 744688 | 11/02/2026 | 10 | 64208 | 1 | RN | A1194 | 10/21/2026 | 11/01/2026 | 1 | 640.00 | 89.60 | 9.60 | 550.00 | 0.00 |   |
| 744689 | 11/02/2026 | 10 | 64372 | 3 | RN | E1147 | 10/31/2026 | 11/01/2026 | 1 | 794.00 | 0.00 | 11.91 | 310.00 | 0.00 |   |
| 744690 | 11/02/2026 | 20 | 63639 | 2 | RN | E1309 | 10/11/2026 | 11/01/2026 | 2 | 2290.00 | 320.60 | 24.50 | 125.00 | 0.00 |   |
| 744691 | 11/02/2026 | 20 | 63970 | 2 | RN | A1297 | 10/05/2026 | 11/01/2026 | 1 | 1025.00 | 143.50 | 15.38 | 310.00 | 0.00 |   |
| 744691 | 11/02/2026 | 20 | 63970 | 3 | RN | A1306 | 10/05/2026 | 11/01/2026 | 1 | 1030.00 | 144.20 | 15.45 | 145.00 | 0.00 |   |
| 744692 | 11/02/2026 | 20 | 64156 | 1 | RN | A1321 | 10/18/2026 | 11/01/2026 | 1 | 2110.00 | 295.40 | 24.50 | 220.00 | 117.99 |   |
| 744693 | 11/02/2026 | 30 | 61161 | 1 | RN | A1262 | 10/10/2026 | 11/01/2026 | 8 | 1040.00 | 145.60 | 15.60 | 95.00 | 0.00 |   |
| 744694 | 11/02/2026 | 30 | 63552 | 1 | RN | M1122 | 10/05/2026 | 11/01/2026 | 2 | 3175.00 | 444.50 | 24.50 | 0.00 | 0.00 |   |
| 744695 | 11/02/2026 | 30 | 63554 | 1 | RN | P1159 | 10/05/2026 | 11/01/2026 | 2 | 670.00 | 0.00 | 10.05 | 0.00 | 0.00 |   |
| 744696 | 11/02/2026 | 30 | 64173 | 1 | RN | E1109 | 10/19/2026 | 11/01/2026 | 1 | 1500.00 | 210.00 | 22.50 | 270.00 | 98.51 |   |
| 744697 | 11/02/2026 | 30 | 64328 | 2 | RN | E1175 | 10/28/2026 | 11/01/2026 | 1 | 735.00 | 102.90 | 11.03 | 385.00 | 63.72 |   |
| 744698 | 11/02/2026 | 30 | 64406 | 1 | RN | A1377 | 11/01/2026 | 11/01/2026 | 1 | 316.00 | 44.24 | 4.74 | 365.00 | 0.00 |   |
| 744699 | 11/02/2026 | 40 | 62130 | 1 | RN | A1183 | 10/21/2026 | 11/01/2026 | 6 | 720.00 | 100.80 | 10.80 | 240.00 | 0.00 |   |
| 744700 | 11/02/2026 | 40 | 63555 | 2 | RN | P1102 | 10/05/2026 | 11/01/2026 | 2 | 1005.00 | 140.70 | 15.07 | 0.00 | 0.00 |   |
| 744700 | 11/02/2026 | 40 | 63555 | 3 | RN | P1267 | 10/05/2026 | 11/01/2026 | 2 | 610.00 | 85.40 | 9.15 | 0.00 | 0.00 |   |
| 744701 | 11/02/2026 | 40 | 63976 | 1 | RN | A1010 | 10/05/2026 | 11/01/2026 | 1 | 3620.00 | 0.00 | 24.50 | 145.00 | 0.00 |   |
| 744702 | 11/02/2026 | 40 | 63981 | 1 | RN | E1159 | 10/05/2026 | 11/01/2026 | 1 | 3690.00 | 516.60 | 24.50 | 125.00 | 0.00 |   |
| 744703 | 11/02/2026 | 40 | 64392 | 1 | RN | A1235 | 10/31/2026 | 11/01/2026 | 1 | 920.00 | 128.80 | 13.80 | 550.00 | 0.00 |   |
| 744704 | 11/02/2026 | 50 | 63046 | 1 | RN | E1042 | 09/27/2026 | 10/18/2026 | 3 | 3545.00 | 496.30 | 24.50 | 125.00 | 0.00 |   |
| 744705 | 11/02/2026 | 50 | 63556 | 1 | RN | A1124 | 10/05/2026 | 11/01/2026 | 2 | 565.00 | 79.10 | 8.47 | 0.00 | 0.00 |   |
| 744706 | 11/02/2026 | 50 | 64409 | 1 | RN | A1122 | 11/01/2026 | 11/01/2026 | 1 | 60.00 | 8.40 | 0.90 | 220.00 | 0.00 |   |
| 744707 | 11/03/2026 | 10 | 62245 | 3 | RN | A1379 | 09/30/2026 | 10/18/2026 | 5 | 2575.00 | 360.50 | 24.50 | 125.00 | 81.14 |   |
| 744708 | 11/03/2026 | 10 | 63507 | 1 | RN | A1202 | 10/31/2026 | 11/02/2026 | 3 | 400.00 | 0.00 | 6.00 | 125.00 | 0.00 |   |
| 744709 | 11/03/2026 | 10 | 64337 | 1 | RN | E1192 | 10/29/2026 | 11/02/2026 | 1 | 1215.00 | 0.00 | 18.22 | 270.00 | 0.00 |   |
| 744710 | 11/03/2026 | 20 | 62982 | 1 | RN | E1283 | 09/23/2026 | 10/09/2026 | 3 | 3360.00 | 470.40 | 24.50 | 185.00 | 170.98 |   |
| 744711 | 11/03/2026 | 20 | 64351 | 1 | RN | A1372 | 10/29/2026 | 11/02/2026 | 1 | 185.00 | 25.90 | 2.77 | 480.00 | 98.72 |   |
| 744712 | 11/03/2026 | 30 | 62596 | 1 | RN | A1247 | 10/22/2026 | 11/02/2026 | 5 | 2550.00 | 357.00 | 24.50 | 95.00 | 0.00 |   |
| 744713 | 11/03/2026 | 30 | 62769 | 1 | RN | E1063 | 10/06/2026 | 11/02/2026 | 4 | 2010.00 | 281.40 | 24.50 | 0.00 | 0.00 |   |
| 744714 | 11/03/2026 | 30 | 63567 | 1 | RN | P1056 | 10/06/2026 | 11/02/2026 | 2 | 1005.00 | 140.70 | 15.07 | 0.00 | 0.00 |   |
| 744715 | 11/03/2026 | 30 | 63984 | 1 | RN | E1171 | 10/06/2026 | 11/02/2026 | 1 | 3360.00 | 470.40 | 24.50 | 310.00 | 109.89 |   |
| 744716 | 11/03/2026 | 40 | 63569 | 1 | RN | E1094 | 10/06/2026 | 11/02/2026 | 2 | 6040.00 | 845.60 | 24.50 | 0.00 | 0.00 |   |
| 744717 | 11/03/2026 | 40 | 63986 | 1 | RN | A1207 | 10/06/2026 | 11/02/2026 | 1 | 3385.00 | 473.90 | 24.50 | 185.00 | 0.00 |   |
| 744718 | 11/03/2026 | 40 | 63991 | 1 | RN | M1112 | 10/06/2026 | 11/02/2026 | 1 | 1135.00 | 0.00 | 17.02 | 145.00 | 0.00 |   |
| 744719 | 11/03/2026 | 40 | 64065 | 1 | RN | E1230 | 10/11/2026 | 11/02/2026 | 1 | 2140.00 | 0.00 | 24.50 | 190.00 | 0.00 |   |
| 744720 | 11/03/2026 | 40 | 64086 | 1 | RN | M1101 | 10/13/2026 | 11/02/2026 | 1 | 2035.00 | 284.90 | 24.50 | 385.00 | 41.09 |   |
| 744721 | 11/03/2026 | 50 | 63173 | 1 | RN | E1203 | 10/06/2026 | 11/02/2026 | 3 | 3775.00 | 528.50 | 24.50 | 0.00 | 0.00 |   |

… (585 more rows in the original file)

## YB\_invoice\_lines\_hist\_thru\_2026-10.csv

[Open the file](inputs/YB_invoice_lines_hist_thru_2026-10.csv) · CSV table, 1.3 MB

| INV\_NO | INV\_DATE | BR | CONTRACT | LINE | TYPE | UNIT | BILL\_FROM | BILL\_THRU | CYC | RENT | DMG\_WAIVER | ENV\_FEE | HAUL | FUEL | REF\_INV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 731005 | 12/01/2024 | 10 | 50902 | 1 | RN | A1190 | 11/03/2024 | 11/30/2024 | 2 | 2305.00 | 322.70 | 24.50 | 0.00 | 0.00 |   |
| 731006 | 12/01/2024 | 10 | 50909 | 2 | RN | P1151 | 11/03/2024 | 11/30/2024 | 2 | 595.00 | 83.30 | 8.92 | 0.00 | 0.00 |   |
| 731007 | 12/01/2024 | 10 | 51549 | 1 | RN | A1254 | 11/03/2024 | 11/30/2024 | 1 | 500.00 | 70.00 | 7.50 | 125.00 | 0.00 |   |
| 731008 | 12/01/2024 | 10 | 51552 | 1 | RN | A1248 | 11/03/2024 | 11/30/2024 | 1 | 5805.00 | 812.70 | 24.50 | 310.00 | 0.00 |   |
| 731009 | 12/01/2024 | 10 | 51553 | 1 | RN | C1046 | 11/03/2024 | 11/30/2024 | 1 | 4830.00 | 676.20 | 24.50 | 145.00 | 0.00 |   |
| 731010 | 12/01/2024 | 10 | 51732 | 2 | RN | C1055 | 11/12/2024 | 11/30/2024 | 1 | 1765.00 | 247.10 | 24.50 | 480.00 | 149.13 |   |
| 731011 | 12/01/2024 | 10 | 51880 | 1 | RN | E1060 | 11/18/2024 | 11/30/2024 | 1 | 1510.00 | 211.40 | 22.65 | 480.00 | 56.64 |   |
| 731012 | 12/01/2024 | 10 | 52049 | 1 | RN | E1212 | 11/26/2024 | 11/30/2024 | 1 | 780.00 | 109.20 | 11.70 | 270.00 | 70.43 |   |
| 731012 | 12/01/2024 | 10 | 52049 | 4 | RN | M1032 | 11/26/2024 | 11/30/2024 | 1 | 430.00 | 60.20 | 6.45 | 365.00 | 0.00 |   |
| 731013 | 12/01/2024 | 10 | 52066 | 1 | RN | P1115 | 11/27/2024 | 11/30/2024 | 1 | 375.00 | 52.50 | 5.62 | 310.00 | 0.00 |   |
| 731014 | 12/01/2024 | 20 | 50914 | 1 | RN | A1319 | 11/03/2024 | 11/30/2024 | 2 | 2615.00 | 0.00 | 24.50 | 0.00 | 0.00 |   |
| 731015 | 12/01/2024 | 20 | 51484 | 1 | RN | A1339 | 11/28/2024 | 11/30/2024 | 2 | 1340.00 | 187.60 | 20.10 | 240.00 | 0.00 |   |
| 731016 | 12/01/2024 | 30 | 50133 | 3 | RN | A1208 | 11/13/2024 | 11/30/2024 | 4 | 1620.00 | 226.80 | 24.30 | 185.00 | 0.00 |   |
| 731017 | 12/01/2024 | 30 | 50311 | 1 | RN | A1047 | 11/25/2024 | 11/30/2024 | 4 | 175.00 | 0.00 | 2.62 | 95.00 | 0.00 |   |
| 731018 | 12/01/2024 | 30 | 50920 | 1 | RN | M1136 | 11/03/2024 | 11/30/2024 | 2 | 4620.00 | 646.80 | 24.50 | 0.00 | 0.00 |   |
| 731019 | 12/01/2024 | 30 | 51714 | 3 | RN | M1096 | 11/11/2024 | 11/30/2024 | 1 | 3040.00 | 425.60 | 24.50 | 220.00 | 36.12 |   |
| 731020 | 12/01/2024 | 30 | 51910 | 4 | RN | P1073 | 11/19/2024 | 11/30/2024 | 1 | 1600.00 | 224.00 | 24.00 | 220.00 | 0.00 |   |
| 731021 | 12/01/2024 | 30 | 52059 | 2 | RR | RR-2003 | 11/26/2024 | 11/30/2024 | 1 | 2060.00 | 288.40 | 24.50 | 330.00 | 0.00 |   |
| 731022 | 12/01/2024 | 30 | 52100 | 1 | RN | P1006 | 11/29/2024 | 11/30/2024 | 1 | 156.00 | 21.84 | 2.34 | 240.00 | 153.02 |   |
| 731023 | 12/01/2024 | 40 | 48928 | 1 | RN | E1038 | 11/03/2024 | 11/30/2024 | 6 | 7245.00 | 1014.30 | 24.50 | 0.00 | 0.00 |   |
| 731024 | 12/01/2024 | 40 | 49457 | 2 | RN | A1092 | 11/03/2024 | 11/30/2024 | 5 | 6345.00 | 888.30 | 24.50 | 0.00 | 0.00 |   |
| 731025 | 12/01/2024 | 40 | 51570 | 1 | RN | A1207 | 11/03/2024 | 11/30/2024 | 1 | 3305.00 | 462.70 | 24.50 | 95.00 | 0.00 |   |
| 731026 | 12/01/2024 | 40 | 51571 | 1 | RN | E1224 | 11/03/2024 | 11/30/2024 | 1 | 2070.00 | 289.80 | 24.50 | 310.00 | 0.00 |   |
| 731027 | 12/01/2024 | 40 | 51645 | 1 | RN | P1168 | 11/07/2024 | 11/30/2024 | 1 | 635.00 | 88.90 | 9.53 | 190.00 | 0.00 |   |
| 731028 | 12/01/2024 | 40 | 52015 | 1 | RN | P1096 | 11/24/2024 | 11/30/2024 | 1 | 385.00 | 53.90 | 5.77 | 330.00 | 0.00 |   |
| 731029 | 12/01/2024 | 50 | 51763 | 1 | RN | M1069 | 11/12/2024 | 11/30/2024 | 1 | 1160.00 | 162.40 | 17.40 | 240.00 | 0.00 |   |
| 731030 | 12/01/2024 | 50 | 52080 | 1 | RN | P1086 | 11/27/2024 | 11/30/2024 | 1 | 420.00 | 0.00 | 6.30 | 310.00 | 0.00 |   |
| 731031 | 12/01/2024 | 50 | 52125 | 1 | RN | P1216 | 11/30/2024 | 11/30/2024 | 1 | 131.00 | 18.34 | 1.96 | 290.00 | 184.56 |   |
| 731032 | 12/02/2024 | 10 | 49477 | 1 | RN | P1156 | 11/04/2024 | 12/01/2024 | 5 | 1060.00 | 148.40 | 15.90 | 0.00 | 0.00 |   |
| 731033 | 12/02/2024 | 10 | 50930 | 3 | RN | M1033 | 11/04/2024 | 12/01/2024 | 2 | 1895.00 | 265.30 | 24.50 | 0.00 | 0.00 |   |
| 731034 | 12/02/2024 | 10 | 51919 | 1 | RN | A1110 | 11/20/2024 | 12/01/2024 | 1 | 370.00 | 51.80 | 5.55 | 240.00 | 0.00 |   |
| 731035 | 12/02/2024 | 10 | 51948 | 2 | RN | P1194 | 11/21/2024 | 12/01/2024 | 1 | 410.00 | 57.40 | 6.15 | 335.00 | 69.45 |   |
| 731036 | 12/02/2024 | 10 | 52098 | 1 | RN | M1150 | 11/29/2024 | 12/01/2024 | 1 | 1125.00 | 157.50 | 16.88 | 425.00 | 0.00 |   |
| 731037 | 12/02/2024 | 10 | 52131 | 1 | RN | A1282 | 12/01/2024 | 12/01/2024 | 1 | 69.00 | 0.00 | 1.03 | 495.00 | 0.00 |   |
| 731038 | 12/02/2024 | 10 | 52134 | 2 | RN | E1078 | 12/01/2024 | 12/01/2024 | 1 | 667.00 | 93.38 | 10.00 | 310.00 | 0.00 |   |
| 731039 | 12/02/2024 | 20 | 50935 | 1 | RN | E1261 | 11/04/2024 | 12/01/2024 | 2 | 3740.00 | 523.60 | 24.50 | 0.00 | 0.00 |   |
| 731039 | 12/02/2024 | 20 | 50935 | 2 | RN | E1285 | 11/04/2024 | 12/01/2024 | 2 | 3460.00 | 484.40 | 24.50 | 0.00 | 0.00 |   |
| 731040 | 12/02/2024 | 20 | 50937 | 1 | RN | C1057 | 11/04/2024 | 12/01/2024 | 2 | 1905.00 | 266.70 | 24.50 | 0.00 | 0.00 |   |
| 731041 | 12/02/2024 | 20 | 50938 | 1 | RN | P1223 | 11/04/2024 | 12/01/2024 | 2 | 1100.00 | 154.00 | 16.50 | 0.00 | 0.00 |   |
| 731042 | 12/02/2024 | 20 | 51584 | 1 | RN | A1330 | 11/04/2024 | 12/01/2024 | 1 | 2570.00 | 359.80 | 24.50 | 95.00 | 0.00 |   |
| 731042 | 12/02/2024 | 20 | 51584 | 3 | RN | E1296 | 11/04/2024 | 12/01/2024 | 1 | 5535.00 | 0.00 | 24.50 | 145.00 | 0.00 |   |
| 731042 | 12/02/2024 | 20 | 51584 | 5 | RN | P1233 | 11/04/2024 | 12/01/2024 | 1 | 625.00 | 87.50 | 9.38 | 240.00 | 0.00 |   |
| 731043 | 12/02/2024 | 20 | 51856 | 1 | RN | A1336 | 11/17/2024 | 12/01/2024 | 1 | 3142.00 | 439.88 | 24.50 | 435.00 | 70.07 |   |
| 731044 | 12/02/2024 | 30 | 51438 | 1 | RN | A1095 | 11/26/2024 | 12/01/2024 | 2 | 360.00 | 50.40 | 5.40 | 240.00 | 0.00 |   |
| 731045 | 12/02/2024 | 30 | 51604 | 1 | RN | H1018 | 11/05/2024 | 12/01/2024 | 1 | 1425.00 | 199.50 | 21.38 | 365.00 | 155.77 |   |
| 731046 | 12/02/2024 | 30 | 51910 | 1 | RN | A1268 | 11/19/2024 | 12/01/2024 | 1 | 1350.00 | 189.00 | 20.25 | 385.00 | 0.00 |   |
| 731047 | 12/02/2024 | 30 | 52005 | 1 | RN | A1215 | 11/24/2024 | 12/01/2024 | 1 | 1594.00 | 223.16 | 23.91 | 270.00 | 0.00 |   |
| 731048 | 12/02/2024 | 40 | 49353 | 1 | RN | A1235 | 11/24/2024 | 12/01/2024 | 6 | 1910.00 | 267.40 | 24.50 | 125.00 | 0.00 |   |
| 731049 | 12/02/2024 | 40 | 49999 | 1 | RN | C1029 | 11/04/2024 | 12/01/2024 | 4 | 1865.00 | 261.10 | 24.50 | 0.00 | 0.00 |   |
| 731050 | 12/02/2024 | 40 | 50946 | 1 | RN | A1262 | 11/04/2024 | 12/01/2024 | 2 | 1025.00 | 0.00 | 15.38 | 0.00 | 0.00 |   |
| 731051 | 12/02/2024 | 40 | 51406 | 2 | RN | H1052 | 11/24/2024 | 12/01/2024 | 2 | 733.00 | 102.62 | 10.99 | 95.00 | 0.00 |   |
| 731052 | 12/02/2024 | 40 | 51589 | 2 | RN | H1037 | 11/04/2024 | 12/01/2024 | 1 | 1480.00 | 207.20 | 22.20 | 95.00 | 0.00 |   |
| 731053 | 12/02/2024 | 40 | 51931 | 1 | RN | A1010 | 11/20/2024 | 12/01/2024 | 1 | 2430.00 | 340.20 | 24.50 | 385.00 | 0.00 |   |
| 731054 | 12/02/2024 | 40 | 51936 | 1 | RN | M1026 | 11/20/2024 | 12/01/2024 | 1 | 2280.00 | 319.20 | 24.50 | 425.00 | 0.00 |   |
| 731055 | 12/02/2024 | 50 | 51784 | 1 | RN | E1191 | 11/13/2024 | 12/01/2024 | 1 | 3450.00 | 483.00 | 24.50 | 365.00 | 139.41 |   |
| 731056 | 12/03/2024 | 10 | 50954 | 1 | RN | A1016 | 11/05/2024 | 12/02/2024 | 2 | 505.00 | 70.70 | 7.57 | 0.00 | 0.00 |   |
| 731057 | 12/03/2024 | 10 | 51080 | 1 | RN | A1025 | 11/10/2024 | 12/02/2024 | 2 | 1790.00 | 250.60 | 24.50 | 145.00 | 23.12 |   |
| 731058 | 12/03/2024 | 10 | 51595 | 1 | RN | A1166 | 11/05/2024 | 12/02/2024 | 1 | 965.00 | 135.10 | 14.47 | 310.00 | 0.00 |   |
| 731059 | 12/03/2024 | 10 | 51683 | 2 | RN | A1014 | 11/10/2024 | 12/02/2024 | 1 | 1695.00 | 237.30 | 24.50 | 435.00 | 0.00 |   |

… (14,316 more rows in the original file)

## YB\_transfers\_and\_shop.xlsx

[Open the file](inputs/YB_transfers_and_shop.xlsx) · Excel workbook, 118 KB

**Sheet: Transfers**

| XFER\_NO | UNIT | FROM\_BR | TO\_BR | SHIPPED | RECEIVED | REASON |
|---|---|---|---|---|---|---|
| 3309 | A1169 | 40 | 50 | 2024-11-12 | 2024-11-13 | SHOP SPACE |
| 3311 | A1127 | 10 | 40 | 2024-11-20 | 2024-11-23 | REBALANCE |
| 3312 | E1173 | 50 | 40 | 2024-11-27 | 2024-11-28 | REBALANCE |
| 3314 | E1230 | 30 | 40 | 2024-12-11 | 2024-12-14 | SHOP SPACE |
| 3315 | A1303 | 20 | 30 | 2024-12-18 | 2024-12-19 | REBALANCE |
| 3316 | A1040 | 50 | 30 | 2025-01-01 | 2025-01-03 | CUST NEED |
| 3317 | A1232 | 10 | 20 | 2025-01-14 | 2025-01-15 | REBALANCE |
| 3318 | P1006 | 30 | 40 | 2025-01-17 | 2025-01-20 |   |
| 3320 | A1127 | 40 | 10 | 2025-02-04 | 2025-02-07 | CUST NEED |
| 3322 | P1067 | 40 | 20 | 2025-02-10 | 2025-02-11 | REBALANCE |
| 3324 | A1328 | 20 | 30 | 2025-02-13 | 2025-02-15 | SHOP SPACE |
| 3326 | E1257 | 20 | 10 | 2025-02-14 | 2025-02-17 | REBALANCE |
| 3327 | A1232 | 20 | 10 | 2025-03-06 | 2025-03-09 | CUST NEED |
| 3328 | P1232 | 20 | 30 | 2025-03-15 | 2025-03-17 | REBALANCE |
| 3329 | M1013 | 40 | 50 | 2025-03-31 | 2025-04-02 | CUST NEED |
| 3330 | A1342 | 20 | 40 | 2025-04-02 | 2025-04-04 | CUST NEED |
| 3331 | E1086 | 10 | 40 | 2025-04-08 | 2025-04-10 | CUST NEED |
| 3332 | E1173 | 40 | 50 | 2025-04-15 | 2025-04-16 | CUST NEED |
| 3333 | M1084 | 10 | 40 | 2025-04-19 | 2025-04-22 | REBALANCE |
| 3335 | A1091 | 50 | 30 | 2025-04-20 | 2025-04-21 |   |
| 3336 | H1029 | 10 | 50 | 2025-04-21 | 2025-04-23 | CUST NEED |
| 3337 | M1036 | 10 | 30 | 2025-05-05 | 2025-05-08 |   |
| 3339 | P1243 | 20 | 40 | 2025-05-18 | 2025-05-19 | CUST NEED |
| 3340 | M1152 | 50 | 20 | 2025-05-23 | 2025-05-24 |   |
| 3341 | H1058 | 30 | 10 | 2025-05-24 | 2025-05-26 | REBALANCE |
| 3342 | A1124 | 10 | 50 | 2025-06-04 | 2025-06-05 | SHOP SPACE |
| 3344 | A1146 | 30 | 40 | 2025-06-07 | 2025-06-10 |   |
| 3345 | A1206 | 50 | 30 | 2025-06-21 | 2025-06-23 |   |
| 3347 | M1028 | 30 | 50 | 2025-07-03 | 2025-07-05 | CUST NEED |
| 3349 | A1156 | 10 | 40 | 2025-07-05 | 2025-07-08 |   |
| 3351 | A1270 | 30 | 20 | 2025-07-11 | 2025-07-12 | CUST NEED |
| 3353 | P1229 | 20 | 30 | 2025-07-13 | 2025-07-14 | SHOP SPACE |
| 3355 | M1173 | 20 | 30 | 2025-07-18 | 2025-07-21 | CUST NEED |
| 3356 | A1091 | 30 | 50 | 2025-08-11 | 2025-08-14 | CUST NEED |
| 3358 | H1058 | 10 | 30 | 2025-08-18 | 2025-08-21 | CUST NEED |
| 3360 | A1177 | 30 | 50 | 2025-08-30 | 2025-09-01 | SHOP SPACE |
| 3362 | C1025 | 50 | 20 | 2025-08-31 | 2025-09-02 | CUST NEED |
| 3364 | E1224 | 30 | 40 | 2025-09-02 | 2025-09-05 | REBALANCE |
| 3365 | M1152 | 20 | 50 | 2025-09-04 | 2025-09-07 | CUST NEED |
| 3367 | M1084 | 40 | 10 | 2025-09-25 | 2025-09-28 | CUST NEED |
| 3369 | A1095 | 30 | 20 | 2025-09-26 | 2025-09-29 |   |
| 3370 | A1179 | 50 | 10 | 2025-09-26 | 2025-09-27 | REBALANCE |
| 3372 | M1168 | 20 | 50 | 2025-10-12 | 2025-10-13 | REBALANCE |
| 3373 | P1048 | 50 | 10 | 2025-10-13 | 2025-10-15 | SHOP SPACE |
| 3375 | M1176 | 20 | 10 | 2025-10-17 | 2025-10-18 |   |
| 3376 | P1186 | 30 | 20 | 2025-10-18 | 2025-10-21 | CUST NEED |
| 3378 | P1009 | 40 | 30 | 2025-10-27 | 2025-10-30 | CUST NEED |
| 3379 | C1022 | 40 | 10 | 2025-11-24 | 2025-11-25 | CUST NEED |
| 3380 | A1282 | 20 | 40 | 2025-11-27 | 2025-11-30 | CUST NEED |
| 3381 | A1211 | 30 | 10 | 2025-12-04 | 2025-12-06 | REBALANCE |
| 3382 | E1028 | 30 | 50 | 2025-12-05 | 2025-12-08 | SHOP SPACE |
| 3383 | P1072 | 10 | 50 | 2025-12-08 | 2025-12-09 | SHOP SPACE |
| 3385 | E1219 | 40 | 30 | 2025-12-14 | 2025-12-17 | CUST NEED |
| 3387 | E1150 | 10 | 30 | 2025-12-21 | 2025-12-23 | CUST NEED |
| 3388 | P1125 | 30 | 20 | 2025-12-21 | 2025-12-23 | CUST NEED |
| 3389 | A1067 | 10 | 20 | 2025-12-26 | 2025-12-27 |   |
| 3391 | M1010 | 40 | 10 | 2025-12-28 | 2025-12-29 | REBALANCE |
| 3393 | M1165 | 20 | 40 | 2026-01-05 | 2026-01-06 | REBALANCE |
| 3395 | A1179 | 10 | 50 | 2026-01-09 | 2026-01-10 | CUST NEED |

… (47 more rows in the original file)

**Sheet: Shop**

| WO | UNIT | BR | DOWN | UP | REASON |
|---|---|---|---|---|---|
| 90122 | A1013 | 30 | 2024-11-08 | 2024-11-09 | FIELD SVC - ON SITE |
| 90123 | A1153 | 10 | 2024-11-11 | 2024-11-22 | TIRES |
| 90125 | E1051 | 10 | 2024-11-11 | 2024-11-18 | WAIT PARTS |
| 90128 | M1079 | 30 | 2024-11-11 | 2024-11-19 | HYD HOSE |
| 90131 | A1169 | 40 | 2024-11-12 | 2024-11-16 | ANNUAL INSP |
| 90134 | A1088 | 40 | 2024-11-12 | 2024-11-17 | ENGINE |
| 90135 | A1031 | 10 | 2024-11-12 | 2024-11-15 | ANNUAL INSP |
| 90137 | E1153 | 30 | 2024-11-12 | 2024-11-15 | ANNUAL INSP |
| 90138 | M1013 | 40 | 2024-11-12 | 2024-11-20 | WAIT PARTS |
| 90140 | M1087 | 50 | 2024-11-12 | 2024-11-15 | ENGINE |
| 90141 | H1067 | 10 | 2024-11-12 | 2024-11-14 | ENGINE |
| 90142 | E1045 | 10 | 2024-11-13 | 2024-11-14 | ENGINE |
| 90143 | M1180 | 20 | 2024-11-13 | 2024-11-18 | HYD HOSE |
| 90144 | P1115 | 10 | 2024-11-13 | 2024-11-16 | ENGINE |
| 90147 | P1192 | 10 | 2024-11-13 | 2024-11-21 | ANNUAL INSP |
| 90149 | A1128 | 10 | 2024-11-14 | 2024-11-18 | BATTERIES |
| 90151 | E1132 | 50 | 2024-11-14 | 2024-11-21 | HYD HOSE |
| 90152 | C1022 | 40 | 2024-11-14 | 2024-11-20 | ELECTRICAL |
| 90154 | P1017 | 10 | 2024-11-14 | 2024-11-17 | BATTERIES |
| 90155 | A1138 | 10 | 2024-11-15 | 2024-11-18 | ANNUAL INSP |
| 90156 | A1288 | 20 | 2024-11-15 | 2024-11-20 | BATTERIES |
| 90158 | A1122 | 50 | 2024-11-15 | 2024-12-14 | PM SERVICE |
| 90159 | E1107 | 10 | 2024-11-15 | 2024-11-20 | ELECTRICAL |
| 90161 | M1142 | 10 | 2024-11-15 | 2024-11-22 | ELECTRICAL |
| 90164 | C1015 | 50 | 2024-11-15 | 2024-11-26 | DAMAGE RPR |
| 90167 | P1082 | 50 | 2024-11-15 | 2024-12-04 | BATTERIES |
| 90169 | A1100 | 30 | 2024-11-16 | 2024-11-19 | TIRES |
| 90171 | A1018 | 30 | 2024-11-16 | 2024-11-20 | WAIT PARTS |
| 90174 | M1028 | 30 | 2024-11-16 | 2024-11-23 | HYD HOSE |
| 90175 | P1209 | 50 | 2024-11-16 | 2024-11-26 | ELECTRICAL |
| 90177 | P1212 | 30 | 2024-11-16 | 2024-11-20 | BATTERIES |
| 90180 | A1172 | 10 | 2024-11-17 | 2024-11-19 | FIELD SVC - ON SITE |
| 90181 | M1173 | 20 | 2024-11-17 | 2024-11-30 | ELECTRICAL |
| 90182 | A1282 | 20 | 2024-11-18 | 2024-12-01 | TIRES |
| 90185 | A1160 | 40 | 2024-11-18 | 2024-11-21 | ANNUAL INSP |
| 90187 | A1327 | 20 | 2024-11-18 | 2024-11-19 | ENGINE |
| 90190 | E1247 | 20 | 2024-11-18 | 2024-11-28 | DAMAGE RPR |
| 90192 | M1117 | 40 | 2024-11-18 | 2024-11-20 | DAMAGE RPR |
| 90194 | C1028 | 50 | 2024-11-18 | 2024-11-24 | BATTERIES |
| 90195 | P1119 | 30 | 2024-11-18 | 2024-12-12 | DAMAGE RPR |
| 90197 | A1174 | 50 | 2024-11-19 | 2024-11-28 | ANNUAL INSP |
| 90198 | A1206 | 50 | 2024-11-19 | 2024-11-22 | ENGINE |
| 90199 | E1233 | 10 | 2024-11-19 | 2024-11-21 | BATTERIES |
| 90200 | E1136 | 10 | 2024-11-19 | 2024-11-20 | DAMAGE RPR |
| 90202 | E1042 | 50 | 2024-11-19 | 2024-11-23 | WAIT PARTS |
| 90205 | E1195 | 30 | 2024-11-19 | 2024-11-23 | TIRES |
| 90206 | M1090 | 30 | 2024-11-19 | 2024-11-25 | ELECTRICAL |
| 90208 | M1058 | 30 | 2024-11-19 | 2024-11-27 | PM SERVICE |
| 90211 | C1009 | 10 | 2024-11-19 | 2024-11-21 | WAIT PARTS |
| 90214 | P1025 | 10 | 2024-11-19 | 2024-11-24 | BATTERIES |
| 90217 | P1043 | 40 | 2024-11-19 | 2024-11-21 | FIELD SVC - ON SITE |
| 90219 | P1189 | 30 | 2024-11-19 | 2024-11-22 | HYD HOSE |
| 90220 | M1010 | 40 | 2024-11-20 | 2024-11-22 | PM SERVICE |
| 90222 | M1047 | 50 | 2024-11-20 | 2024-12-04 | ENGINE |
| 90223 | C1031 | 10 | 2024-11-20 | 2024-12-03 | ENGINE |
| 90226 | P1096 | 40 | 2024-11-20 | 2024-11-23 | BATTERIES |
| 90229 | P1006 | 30 | 2024-11-20 | 2024-11-28 | TIRES |
| 90231 | P1055 | 40 | 2024-11-20 | 2024-12-04 | ANNUAL INSP |
| 90234 | P1003 | 30 | 2024-11-20 | 2024-11-22 | BATTERIES |

… (3,335 more rows in the original file)

## turndown\_log\_dec25-nov26.xlsx

[Open the file](inputs/turndown_log_dec25-nov26.xlsx) · Excel workbook, 13 KB

**Sheet: log**

| date | br | who called | what they wanted | days | why we said no | notes |
|---|---|---|---|---|---|---|
| 2025-12-01 | 20 | Wind River Builders Co | skid steer | 1 | too far |   |
| 2025-12-01 | 30 | Wind River Builders Co | skid steer | 1 | too far |   |
| 2025-12-02 | 30 | Prairie Wind Excavating | ground thaw | 60 | all out |   |
| 2025-12-04 | 10 | Medicine Bow Concrete | indirect heater | 1 | none avail |   |
| 2025-12-04 | 20 | Absaroka Mechanical Inc | smooth drum | 2 | none avail |   |
| 2025-12-04 | 20 | Medicine Bow Concrete | heater 400k | 1 | none avail |   |
| 2025-12-05 | 30 | Tongue River Builders Llc | Indirect htr | 3 | none avail | offered from other yard - too slow |
| 2025-12-06 | 30 | Goshen Electric Co | frost fighter | 1 | none avail |   |
| 2025-12-07 | 40 | Belle Butte Drywall Llc | big heater | 7 | none avail |   |
| 2025-12-07 | 50 | Iron Mountain Pipeline | heater 400k | 3 | none avail |   |
| 2025-12-08 | 20 | Sundance Painting Inc | heater 400k | 1 | NA |   |
| 2025-12-08 | 50 | Sundance Painting Inc | heater 400k | 1 | NA |   |
| 2025-12-10 | 10 | Prairie Wind Roofing | thaw unit | 14 | none avail | needed same day |
| 2025-12-13 | 40 | Platte River Electric Co | indirect heater | 30 | all out |   |
| 2025-12-14 | 10 | Wagonhound Builders Llc | ground thaw | 60 | all out |   |
| 2025-12-15 | 20 | Goshen Energy Services | heater 400k | 2 | none avail |   |
| 2025-12-15 | 40 | Lone Tree Energy Services | frost fighter | 14 | none avail | sent to competitor |
| 2025-12-17 | 20 | Prairie Wind Excavating Co | hose heater / ground thaw | 30 | none avail |   |
| 2025-12-17 | 50 | Red Canyon Pipeline Inc | Indirect htr | 1 | all out |   |
| 2025-12-17 | 50 | Prairie Wind Excavating Co | ground thaw | 30 | none avail |   |
| 2025-12-18 | 10 | Tongue River Pipeline Llc | hose heater / ground thaw | 14 | none avail |   |
| 2025-12-19 | 10 | Sundance Masonry | E3000 | 14 | none avail | offered smaller, no |
| 2025-12-21 | 10 | Antelope Electric Llc | indirect heater | 3 | all out |   |
| 2025-12-21 | 10 | Granite Springs Roofing Co | ground thaw | 2 | none avail |   |
| 2025-12-22 | 10 | Sundance Masonry | hose heater / ground thaw | 2 | none avail |   |
| 2025-12-23 | 50 | Bear Lodge Roofing Inc | frost fighter | 60 | none avail |   |
| 2025-12-24 | 30 | Powder Basin Steel Erectors Co | big heater | 30 | none avail |   |
| 2025-12-24 | 50 | Red Canyon Pipeline Inc | 185 compressor | 3 | price | offered smaller, no |
| 2025-12-29 | 50 | Iron Mountain Pipeline | hose heater / ground thaw | 30 | all out |   |
| 2026-01-01 | 30 | Niobrara Framing Llc | big heater | 7 | none avail | offered smaller, no |
| 2026-01-04 | 10 | Antelope Masonry Co | big heater | 1 | none avail |   |
| 2026-01-05 | 10 | Ten Sleep Roofing Inc | frost fighter | 1 | NA |   |
| 2026-01-05 | 40 | Ten Sleep Wind Services | Indirect htr | 7 | none avail |   |
| 2026-01-07 | 20 | Bighorn Painting | hose heater / ground thaw | 7 | NA |   |
| 2026-01-07 | 30 | Bear Lodge Utilities Inc | big heater | 7 | none avail |   |
| 2026-01-10 | 30 | Lodgepole Concrete | frost fighter | 3 | none avail |   |
| 2026-01-12 | 10 | Wind River Paving Inc | heater 400k | 14 | all out | offered from other yard - too slow |
| 2026-01-13 | 40 | Antelope Wind Services Co | Indirect htr | 2 | none avail |   |
| 2026-01-15 | 10 | Prairie Wind Roofing | frost fighter | 30 | none avail |   |
| 2026-01-15 | 10 | Laramie Peak Paving | indirect heater | 60 | none avail | offered from other yard - too slow |
| 2026-01-16 | 20 | Prairie Wind Excavating Co | small mini | 14 | price |   |
| 2026-01-16 | 30 | Dry Fork Builders Inc | heater 400k | 2 | all out | will call back |
| 2026-01-16 | 40 | Chalk Bluff Framing Llc | indirect heater | 3 | NA |   |
| 2026-01-17 | 10 | Iron Mountain Electric Co | indirect heater | 2 | NA |   |
| 2026-01-19 | 10 | Sundance Masonry | frost fighter | 3 | NA | needed same day |
| 2026-01-19 | 40 | Sagebrush Electric Llc | 10K telehandler | 2 | all out |   |
| 2026-01-21 | 10 | Absaroka Painting Co | E3000 | 60 | none avail | regular, unhappy |
| 2026-01-21 | 50 | Absaroka Painting Co | ground thaw | 60 | none avail |   |
| 2026-01-22 | 40 | Tongue River Builders Co | Indirect htr | 60 | NA |   |
| 2026-01-23 | 10 | Laramie Peak Paving | ground thaw | 14 | NA |   |
| 2026-01-23 | 20 | Medicine Bow Masonry Llc | Indirect htr | 3 | none avail |   |
| 2026-01-26 | 10 | Laramie Peak Paving | ground thaw | 1 | none avail |   |
| 2026-01-26 | 30 | Goshen Wind Services Inc | E3000 | 30 | NA |   |
| 2026-01-29 | 40 | Bighorn Masonry | reach lift 10,000 | 2 | none avail |   |
| 2026-01-30 | 30 | Wind River Builders Co | 60 boom | 7 | price |   |
| 2026-01-31 | 50 | Iron Mountain Pipeline | big heater | 3 | none avail | will call back |
| 2026-02-02 | 40 | Tongue River Drywall Inc | E3000 | 14 | NA |   |
| 2026-02-03 | 10 | Tongue River Drywall Inc | heater 400k | 14 | none avail |   |
| 2026-02-03 | 40 | Tongue River Drywall Inc | frost fighter | 14 | none avail |   |

… (170 more rows in the original file)
