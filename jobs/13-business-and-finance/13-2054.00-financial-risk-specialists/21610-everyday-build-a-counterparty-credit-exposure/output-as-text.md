# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Wahluke\_Counterparty\_Credit\_2026-11-30.xlsx

[Open the file](output/Wahluke_Counterparty_Credit_2026-11-30.xlsx) · Excel workbook, 341 KB

**Sheet: Instructions**

| Counterparty credit workbook: monthly steps |   |   |
|---|---|---|
| Each month |   |   |
| 1 | Save a copy | Save last month's workbook under a new name. |
| 2 | Set the date | On Setup, type the report date (last day of the month). The meeting date fills in as the third Thursday of the next month; use the cell above it if the meeting is on another day. |
| 3 | Clear the five Paste tabs | On each one press Ctrl+A, then Delete. This matters when the new export is shorter than the old one. Clear the cells only; do not delete the tab. |
| 4 | Paste the exports | Open each export in Excel, press Ctrl+A, copy, then in cell A1 of the matching tab use Paste Special, Values. Include the headings. The counterparty file has two sheets, so it fills two tabs: Paste Counterparties and Paste Support. |
| 5 | Enter the control totals | On Setup, type the control totals from the export notes and the date they are for. |
| 6 | Clear the Checks tab | Anything marked FIX must be corrected before the report is used. Items marked REVIEW are worth a look but do not stop the report. |
| 7 | Print the Committee Page | It is set to one landscape letter page. The red warning line disappears when nothing is left to fix. |
| Where things are |   |   |
|   | Committee Page | The report. The table holds 25 counterparties, so there is white space above the exceptions when there are fewer. To close it up, select the blank rows and hide them. If a later month needs a hidden row, the Checks tab and the red line on the page will say so. |
|   | Build-up | One line per counterparty from rating to limit, and from open items and deals to exposure. |
|   | Trace | Pick a counterparty to list every deal, open item and support record behind its numbers. |
|   | Policy | All Appendix C figures. Change the shaded cells if the Commission changes the policy. |
|   | Calc tabs | One line per deal, open item, support record and curve month. Calc Deals and Calc Open Items can be filtered by code. |
|   | Colors | Yellow tabs and shaded cells are for input. Other tabs are protected, with no password (Review, Unprotect Sheet). |
|   | Room | 300 deals, 200 open items, 25 counterparties, 25 support records, 120 curve months, 20 lines of exceptions. |
| How Appendix C was read where it leaves room |   |   |
|   | Two guaranties at once | The larger one is used, not the sum, and the Checks tab flags it. |
|   | Guaranty in effect | The guarantor's rating and net worth replace the counterparty's, even if they are weaker (C.2(b)). |
|   | Open deals and tenor | The last delivery date includes index-priced deals. Cancelled deals are left out everywhere. |
|   | Bad data | A row with an unknown code or unreadable figures cannot be counted correctly, so the page stays marked until it is fixed. |

**Sheet: Setup**

| Setup |   |   |   |   |
|---|---|---|---|---|
| Enter the report date here each month. Shaded cells are for typing. |   |   |   |   |
| Report |   |   |   |   |
|   | Report date (last day of the month) | 2026-11-30 |   |   |
|   | Committee meeting date, if not the third Thursday |   |   |   |
|   | Committee meeting date shown on the report | 2026-12-17 |   |   |
|   | Prepared by (prints on the committee page) |   |   |   |
| Control totals for this pull |   |   |   |   |
|   | Control totals are for the pull dated | 2026-11-30 |   |   |
|   | Item | From the export notes | Loaded in this workbook | Difference |
|   | Deal book rows | 94 | 94 | 0 |
|   | of which OPEN | 93 | 93 | 0 |
|   | of which CXL | 1 | 1 | 0 |
|   | AR open items (\$) | 4,582,024.62 | 4,582,024.62 | 0 |
|   | AP open items (\$) | 2,632,656.83 | 2,632,656.83 | 0 |
|   | Counterparties | 14 | 14 | 0 |
|   | Credit support rows | 8 | 8 | 0 |
|   | If the pull comes without control totals, leave last month's. The Checks tab will show them as not entered. |   |   |   |
| Result |   |   |   |   |
|   | Data checks | Nothing to fix. 4 to review |   |   |

**Sheet: Committee Page**

| Wahluke PUD: Counterparty Credit Report |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Report date November 30, 2026. Prepared for the Risk Management Committee meeting of December 17, 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Code | Counterparty | Tier | Rating<br>basis | Unsecured<br>limit (\$) | Collateral<br>counted (\$) | Total credit<br>(\$) | Exposure (\$) | Used | Status | Last<br>delivery | Latest<br>permitted |
| ALBL | City of Alder Bay Light Department | 1 | Own | 10000000 | 0 | 10000000 | 1,031,752.62 | 0.1032 | Green | 2027-12-31 | 2031-11-30 |
| BLMP | Blue Mesa Power &amp; Light Company | 3 | Own | 3000000 | 0 | 3000000 | 2,451,880.83 | 0.8173 | Yellow | 2028-12-31 | 2029-11-30 |
| CIPM | Cascade Interior Power Marketing LLC | 3 | Guarantor | 1500000 | 0 | 1500000 | 1,230,051.22 | 0.82 | Yellow | 2028-09-30 | 2029-11-30 |
| HRCT | Harcourt National Bank, N.A. | 2 | Own | 6000000 | 0 | 6000000 | 375568 | 0.0626 | Green | 2028-12-31 | 2030-11-30 |
| KVPA | Kettle Valley Power Authority | 1 | Own | 10000000 | 0 | 10000000 | 3,769,582.28 | 0.377 | Green | 2030-12-31 | 2031-11-30 |
| MRDB | Meridian Basin Generation LLC | 6 | Own | 0 | 650000 | 650000 | 29499.5 | 0.0454 | Green | 2027-09-30 | 2027-11-30 |
| NFET | Northfork Energy Trading LP | 2 | Guarantor | 3000000 | 0 | 3000000 | 818829 | 0.2729 | Green | 2028-12-31 | 2030-11-30 |
| OKHC | Okanogan Highlands Electric Cooperative | 5 | Unrated | 460000 | 0 | 460000 | 371367 | 0.8073 | Yellow | 2027-11-30 | 2027-11-30 |
| PLW2 | Palouse Wind Partners II, LLC | 3 | Guarantor | 2500000 | 0 | 2500000 | 838777 | 0.3355 | Green | 2028-06-30 | 2029-11-30 |
| RDWC | Redwood Coast Trading LLC | 4 | Own | 1000000 | 0 | 1000000 | 694433 | 0.6944 | Green | 2027-12-31 | 2028-05-31 |
| SSEI | Sound &amp; Straits Energy, Inc. | 4 | Own | 1000000 | 0 | 1000000 | 1,643,536.24 | 1.6435 | Red | 2028-12-31 | 2028-05-31 |
| SWTH | Sawtooth Electric Company | 3 | Own | 2720000 | 0 | 2720000 | 1,178,627.89 | 0.4333 | Green | 2028-09-30 | 2029-11-30 |
| TULE | Tule Plain Renewables Marketing LLC | 6 | Unrated | 0 | 0 | 0 | 317836 | No credit | Red | 2027-09-30 | 2027-11-30 |
| UMPL | Umatilla Plains Public Utility District | 2 | Own | 5640000 | 0 | 5640000 | 786373 | 0.1394 | Green | 2028-02-29 | 2030-11-30 |
|   | District total |   |   |   |   |   | 15,538,113.62 |   |   |   |   |
| Exceptions and action |   |   |   |   |   |   |   |   |   |   |   |
| Sound &amp; Straits Energy, Inc.: Red, 164.4% used, \$643,536 over total credit of \$1,000,000. |   |   |   |   |   |   |   |   |   |   |   |
| Action: No new deal that would add exposure. Treasurer notifies the General Manager within one business day and brings a cure plan to the next Risk Management Committee meeting. |   |   |   |   |   |   |   |   |   |   |   |
| Tule Plain Renewables Marketing LLC: Red, exposure of \$317,836 with no credit available. Letter of credit of \$750,000 has fewer than 30 days left and counts at zero. |   |   |   |   |   |   |   |   |   |   |   |
| Action: No new deal that would add exposure. Treasurer notifies the General Manager within one business day and brings a cure plan to the next Risk Management Committee meeting. |   |   |   |   |   |   |   |   |   |   |   |
| Blue Mesa Power &amp; Light Company: Yellow, 81.7% used. Treasurer reviews before any new deal that would add exposure. |   |   |   |   |   |   |   |   |   |   |   |
| Cascade Interior Power Marketing LLC: Yellow, 82.0% used. Treasurer reviews before any new deal that would add exposure. |   |   |   |   |   |   |   |   |   |   |   |
| Okanogan Highlands Electric Cooperative: Yellow, 80.7% used. Treasurer reviews before any new deal that would add exposure. |   |   |   |   |   |   |   |   |   |   |   |
| Tenor exception: Sound &amp; Straits Energy, Inc.: deliveries to 12/31/2028, latest permitted 5/31/2028 (WP26-0016). Existing deals may run off. No new deal beyond the permitted date. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Build-up**

| How each limit and exposure was built up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Report date November 30, 2026. Columns run left to right to the committee page figures. For the deals and open items behind one counterparty, use the Trace tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part 1. Total credit available (C.2 to C.4) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Code | Counterparty | Guaranty in effect (\$) | Rating basis | S&amp;P used | Moody's used | S&amp;P tier | Moody's tier | Tier (lower of the two) | Tangible net worth used (\$) | Tier dollar cap (\$) | Tier % of TNW | % x TNW (\$) | Unsecured limit (\$) | Limit set by |
| 1 | ALBL | City of Alder Bay Light Department | 0 | Own | AA | Aa2 | 1 | 1 | 1 | 412000000 | 10000000 | 0.05 | 20600000 | 10000000 | Dollar cap |
| 2 | BLMP | Blue Mesa Power &amp; Light Company | 0 | Own | A- | Baa1 | 2 | 3 | 3 | 1890000000 | 3000000 | 0.02 | 37800000 | 3000000 | Dollar cap |
| 3 | CIPM | Cascade Interior Power Marketing LLC | 1500000 | Guarantor | BBB+ | Baa2 | 3 | 3 | 3 | 1260000000 | 3000000 | 0.02 | 25200000 | 1500000 | Guaranty amount |
| 4 | HRCT | Harcourt National Bank, N.A. | 0 | Own | A+ | Aa3 | 2 | 1 | 2 | 24600000000 | 6000000 | 0.03 | 738000000 | 6000000 | Dollar cap |
| 5 | KVPA | Kettle Valley Power Authority | 0 | Own | AA- | Aa1 | 1 | 1 | 1 | 3150000000 | 10000000 | 0.05 | 157500000 | 10000000 | Dollar cap |
| 6 | MRDB | Meridian Basin Generation LLC | 0 | Own | BB+ | Ba1 | 6 | 6 | 6 | 515000000 | 0 | n/a | n/a | 0 | No unsecured credit |
| 7 | NFET | Northfork Energy Trading LP | 3000000 | Guarantor | A- | A3 | 2 | 2 | 2 | 5420000000 | 6000000 | 0.03 | 162600000 | 3000000 | Guaranty amount |
| 8 | OKHC | Okanogan Highlands Electric Cooperative | 0 | Unrated | NR | NR | n/a | n/a | 5 | 46000000 | 500000 | 0.01 | 460000 | 460000 | % of TNW |
| 9 | PLW2 | Palouse Wind Partners II, LLC | 2500000 | Guarantor | BBB | NR | 3 | n/a | 3 | 980000000 | 3000000 | 0.02 | 19600000 | 2500000 | Guaranty amount |
| 10 | RDWC | Redwood Coast Trading LLC | 0 | Own | BBB- | Baa3 | 4 | 4 | 4 | 268000000 | 1000000 | 0.01 | 2680000 | 1000000 | Dollar cap |
| 11 | SSEI | Sound &amp; Straits Energy, Inc. | 0 | Own | BBB- | Baa3 | 4 | 4 | 4 | 742000000 | 1000000 | 0.01 | 7420000 | 1000000 | Dollar cap |
| 12 | SWTH | Sawtooth Electric Company | 0 | Own | BBB | Baa1 | 3 | 3 | 3 | 136000000 | 3000000 | 0.02 | 2720000 | 2720000 | % of TNW |
| 13 | TULE | Tule Plain Renewables Marketing LLC | 0 | Unrated | NR | NR | n/a | n/a | 6 | 9700000 | 0 | n/a | n/a | 0 | No unsecured credit |
| 14 | UMPL | Umatilla Plains Public Utility District | 0 | Own | A+ | NR | 2 | n/a | 2 | 188000000 | 6000000 | 0.03 | 5640000 | 5640000 | % of TNW |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part 2. Exposure, status and tenor (C.5 to C.7) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Code | Counterparty | Netting | Receivables (\$) | of which past due or disputed (\$) | Payables (\$) | MTM, deals in our favor (\$) | MTM, deals against us (\$) | Cash posted (\$) | Receivables less payables if netting (\$) | MTM counted (\$) | Sum, with cash posted (\$) | Exposure (\$), not below zero | Total credit available (\$) | Used |
| 1 | ALBL | City of Alder Bay Light Department | Y | 856649 | 0 | 0 | 201759 | -26656 | 0 | 856649 | 175103 | 1,031,752.62 | 1,031,752.62 | 10000000 | 0.1032 |
| 2 | BLMP | Blue Mesa Power &amp; Light Company | Y | 216562 | 0 | 739200 | 2974519 | 0 | 0 | -522638 | 2974519 | 2,451,880.83 | 2,451,880.83 | 3000000 | 0.8173 |
| 3 | CIPM | Cascade Interior Power Marketing LLC | Y | 432261 | 0 | 0 | 821086 | -23296 | 0 | 432261 | 797790 | 1,230,051.22 | 1,230,051.22 | 1500000 | 0.82 |
| 4 | HRCT | Harcourt National Bank, N.A. | Y | 0 | 0 | 0 | 251528 | -1725960 | 1850000 | 0 | -1474432 | 375568 | 375568 | 6000000 | 0.0626 |
| 5 | KVPA | Kettle Valley Power Authority | Y | 264686 | 0 | 367777 | 3,872,673.25 | 0 | 0 | -103091 | 3,872,673.25 | 3,769,582.28 | 3,769,582.28 | 10000000 | 0.377 |
| 6 | MRDB | Meridian Basin Generation LLC | Y | 0 | 0 | 0 | 155240 | -125740 | 0 | 0 | 29499.5 | 29499.5 | 29499.5 | 650000 | 0.0454 |
| 7 | NFET | Northfork Energy Trading LP | Y | 464544 | 0 | 774720 | 1,162,051.50 | -33046 | 0 | -310176 | 1,129,005.50 | 818829 | 818829 | 3000000 | 0.2729 |
| 8 | OKHC | Okanogan Highlands Electric Cooperative | N | 277256 | 0 | 21090 | 94110.8 | -1212 | 0 | 277256 | 94110.8 | 371367 | 371367 | 460000 | 0.8073 |
| 9 | PLW2 | Palouse Wind Partners II, LLC | N | 27316.8 | 27316.8 | 425030 | 811460 | -438095 | 0 | 27316.8 | 811460 | 838777 | 838777 | 2500000 | 0.3355 |
| 10 | RDWC | Redwood Coast Trading LLC | Y | 670392 | 18420.5 | 0 | 136872 | -112831 | 0 | 670392 | 24041 | 694433 | 694433 | 1000000 | 0.6944 |
| 11 | SSEI | Sound &amp; Straits Energy, Inc. | Y | 210222 | 64208 | 274176 | 1707490 | 0 | 0 | -63953.8 | 1707490 | 1,643,536.24 | 1,643,536.24 | 1000000 | 1.6435 |
| 12 | SWTH | Sawtooth Electric Company | Y | 637649 | 0 | 0 | 540979 | 0 | 0 | 637649 | 540979 | 1,178,627.89 | 1,178,627.89 | 2720000 | 0.4333 |
| 13 | TULE | Tule Plain Renewables Marketing LLC | Y | 5115.85 | 0 | 0 | 312720 | 0 | 0 | 5115.85 | 312720 | 317836 | 317836 | 0 | No credit |
| 14 | UMPL | Umatilla Plains Public Utility District | Y | 519371 | 0 | 30664.4 | 307698 | -10032 | 0 | 488707 | 297666 | 786373 | 786373 | 5640000 | 0.1394 |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | District total |   | 4,582,024.62 | 109945 | 2,632,656.83 | 13,350,187.30 | -2,496,868.20 | 1850000 | 2,395,487.32 | 11,292,626.30 | 15,538,113.62 | 15,538,113.62 |   |   |
|   |   | Netting Y: receivables less payables, plus net MTM, plus cash posted. Netting N: receivables, plus MTM of deals in our favor only, plus cash posted. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Trace**

| Trace one counterparty |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick a code in the shaded cell. Everything below refills with that counterparty's limit, credit support, deals and open items. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Counterparty code |   | SSEI | Sound &amp; Straits Energy, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit |   |   |   |   |   | Exposure |   |   |   |   |   |   |   | Credit support records |   |
| Rating basis |   |   | Own |   |   | Netting |   |   |   |   | Y |   |   | Ref | Type |
| S&amp;P used |   |   | BBB- |   |   | Receivables (\$) |   |   |   |   | 210222 |   |   |   |   |
| Moody's used |   |   | Baa3 |   |   | Payables (\$) |   |   |   |   | 274176 |   |   |   |   |
| Tier |   |   | 4 |   |   | Receivables less payables if netting (\$) |   |   |   |   | -63953.8 |   |   |   |   |
| Tangible net worth used (\$) |   |   | 742000000 |   |   | MTM, deals in our favor (\$) |   |   |   |   | 1707490 |   |   |   |   |
| Tier dollar cap (\$) |   |   | 1000000 |   |   | MTM, deals against us (\$) |   |   |   |   | 0 |   |   |   |   |
| Tier % x TNW (\$) |   |   | 7420000 |   |   | MTM counted (\$) |   |   |   |   | 1707490 |   |   |   |   |
| Guaranty in effect (\$) |   |   | 0 |   |   | Cash posted (\$) |   |   |   |   | 0 |   |   |   |   |
| Unsecured limit (\$) |   |   | 1000000 |   |   | Exposure (\$), not below zero |   |   |   |   | 1,643,536.24 |   |   |   |   |
| Limit set by |   |   | Dollar cap |   |   | Used |   |   |   |   | 1.6435 |   |   |   |   |
| Collateral counted (\$) |   |   | 0 |   |   | Status |   |   |   |   | Red |   |   |   |   |
| Total credit available (\$) |   |   | 1000000 |   |   | Rebuilt from the lists below (\$) |   |   |   |   | 1,643,536.24 |   | Agrees |   |   |
| Deals |   |   |   |   |   |   |   |   |   |   |   |   |   | Open items |   |
|   | Total |   |   |   |   |   |   |   |   |   |   | 1707490 | 1707490 | Total |   |
| # | Deal ID | Buy or sell | Product | MW | Price type | Contract price | Start | End | Status | MWh left | Average curve price | MTM (\$) | Counted in exposure (\$) | Document | AR or AP |
| 1 | WP25-0136 | BUY | HLH | 20 | FIXED | 84.1 | 2026-12-01 | 2027-02-28 | OPEN | 24000 | 90.9027 | 163264 | 163264 | ACC-1126-021 | AP |
| 2 | WP25-0172 | BUY | ATC | 10 | FIXED | 59.35 | 2027-01-01 | 2027-12-31 | OPEN | 87600 | 66.0698 | 588656 | 588656 | 26-1015 | AR |
| 3 | WP26-0016 | BUY | ATC | 10 | FIXED | 59.5 | 2028-01-01 | 2028-12-31 | OPEN | 87840 | 67.0189 | 660462 | 660462 | ACC-1126-022 | AR |
| 4 | WP26-0076 | BUY | HLH | 10 | FIXED | 85.25 | 2027-07-01 | 2027-09-30 | OPEN | 12320 | 93.7292 | 104464 | 104464 |   |   |
| 5 | WP26-0099 | BUY | HLH | 10 | FIXED | 71.4 | 2026-10-01 | 2026-12-31 | OPEN | 4160 | 89.35 | 74672 | 74672 |   |   |
| 6 | WP26-0152 | BUY | HLH | 10 | FIXED | 77.1 | 2028-01-01 | 2028-03-31 | OPEN | 12320 | 82.3688 | 64912 | 64912 |   |   |
| 7 | WP26-0277 | SELL | HLH | 15 | FIXED | 41.6 | 2027-04-01 | 2027-06-30 | OPEN | 18480 | 38.837 | 51060 | 51060 |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 41 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (259 more rows and more columns in the original file)

**Sheet: Checks**

| Data checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Result | Nothing to fix. 4 to review |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FIX | 0 | The committee page carries a red warning while any of these is open. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| REVIEW | 4 | Worth a look. These do not stop the report. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Area | What should be true | Result | Count | First one found | What to do |   |   |   |   |   |   |   |   |   |
| 1 | Setup | Report date is the last day of a month | OK | 0 |   | Correct the report date on Setup. |   |   |   |   |   |   |   |   |   |
| 2 | Control totals | Control totals entered for this report date | OK | 0 |   | Enter the new control totals and their date on Setup. Until then the seven tests below are skipped. |   |   |   |   |   |   |   |   |   |
| 3 | Control totals | Deal rows agree with the control total | OK | 0 |   | Clear that Paste tab and paste again. If it still differs, ask who ran the export. |   |   |   |   |   |   |   |   |   |
| 4 | Control totals | Open deals agree with the control total | OK | 0 |   | Clear that Paste tab and paste again. If it still differs, ask who ran the export. |   |   |   |   |   |   |   |   |   |
| 5 | Control totals | Cancelled deals agree with the control total | OK | 0 |   | Clear that Paste tab and paste again. If it still differs, ask who ran the export. |   |   |   |   |   |   |   |   |   |
| 6 | Control totals | AR total agree with the control total | OK | 0 |   | Clear that Paste tab and paste again. If it still differs, ask who ran the export. |   |   |   |   |   |   |   |   |   |
| 7 | Control totals | AP total agree with the control total | OK | 0 |   | Clear that Paste tab and paste again. If it still differs, ask who ran the export. |   |   |   |   |   |   |   |   |   |
| 8 | Control totals | Counterparty rows agree with the control total | OK | 0 |   | Clear that Paste tab and paste again. If it still differs, ask who ran the export. |   |   |   |   |   |   |   |   |   |
| 9 | Control totals | Credit support rows agree with the control total | OK | 0 |   | Clear that Paste tab and paste again. If it still differs, ask who ran the export. |   |   |   |   |   |   |   |   |   |
| 10 | Paste Deals | Column headings are the ones expected, in order | OK | 0 |   | Paste the whole export, headings included, with the cursor in cell A1. Expected headings are at the foot of this tab. |   |   |   |   |   |   |   |   |   |
| 11 | Paste Open Items | Column headings are the ones expected, in order | OK | 0 |   | Paste the whole export, headings included, with the cursor in cell A1. Expected headings are at the foot of this tab. |   |   |   |   |   |   |   |   |   |
| 12 | Paste Counterparties | Column headings are the ones expected, in order | OK | 0 |   | Paste the whole export, headings included, with the cursor in cell A1. Expected headings are at the foot of this tab. |   |   |   |   |   |   |   |   |   |
| 13 | Paste Support | Column headings are the ones expected, in order | OK | 0 |   | Paste the whole export, headings included, with the cursor in cell A1. Expected headings are at the foot of this tab. |   |   |   |   |   |   |   |   |   |
| 14 | Paste Curve | Column headings are the ones expected, in order | OK | 0 |   | Paste the whole export, headings included, with the cursor in cell A1. Expected headings are at the foot of this tab. |   |   |   |   |   |   |   |   |   |
| 15 | Paste Deals | Nothing pasted below the 300 rows the workbook reads | OK | 0 |   | Too many rows. Do not use the report until the workbook is extended. |   |   |   |   |   |   |   |   |   |
| 16 | Paste Open Items | Nothing pasted below the 200 rows the workbook reads | OK | 0 |   | Too many rows. Do not use the report until the workbook is extended. |   |   |   |   |   |   |   |   |   |
| 17 | Paste Counterparties | Nothing pasted below the 25 rows the workbook reads | OK | 0 |   | Too many rows. Do not use the report until the workbook is extended. |   |   |   |   |   |   |   |   |   |
| 18 | Paste Support | Nothing pasted below the 25 rows the workbook reads | OK | 0 |   | Too many rows. Do not use the report until the workbook is extended. |   |   |   |   |   |   |   |   |   |
| 19 | Paste Curve | Nothing pasted below the 120 rows the workbook reads | OK | 0 |   | Too many rows. Do not use the report until the workbook is extended. |   |   |   |   |   |   |   |   |   |
| 20 | Deals | Every deal has an ID | OK | 0 |   | Correct the row in the export and paste again. |   |   |   |   |   |   |   |   |   |
| 21 | Deals | No deal ID appears twice | OK | 0 |   | Usually one paste on top of another. Clear the tab and paste again. |   |   |   |   |   |   |   |   |   |
| 22 | Deals | Every deal's counterparty code is on the master | OK | 0 |   | Add the counterparty to the master or correct the code. The deal is left out of exposure until then. |   |   |   |   |   |   |   |   |   |
| 23 | Deals | No deal runs past the end of the curve | OK | 0 |   | Months past the curve are not valued. Check the end date, or get a longer curve. |   |   |   |   |   |   |   |   |   |
| 24 | Deals | Every delivery month is on the curve | OK | 0 |   | Check Paste Curve for a missing month. |   |   |   |   |   |   |   |   |   |
| 25 | Deals | Start and end are dates | OK | 0 |   | Dates came in as text. Open the CSV in Excel, then copy from there. |   |   |   |   |   |   |   |   |   |
| 26 | Deals | Deals run for whole calendar months | OK | 0 |   | Check the dates with Power Supply. The workbook values whole months only. |   |   |   |   |   |   |   |   |   |
| 27 | Deals | No deal ended before the report month | OK | 0 |   | Looks like an old export. Pull it again. |   |   |   |   |   |   |   |   |   |
| 28 | Deals | No deal was traded after the report date | OK | 0 |   | Delete the row from the paste. It belongs to next month. |   |   |   |   |   |   |   |   |   |
| 29 | Deals | BUY\_SELL is BUY or SELL | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 30 | Deals | PRODUCT is HLH, LLH or ATC | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 31 | Deals | PRICE\_TYPE is FIXED or INDEX | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 32 | Deals | STATUS is OPEN or CXL | OK | 0 |   | Correct the row. Anything that is not CXL is counted as live. |   |   |   |   |   |   |   |   |   |
| 33 | Deals | MW and PRICE are numbers, MW above zero | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 34 | Deals | Delivery point is MIDC | OK | 0 |   | There is no curve for another point. Ask the Treasurer. |   |   |   |   |   |   |   |   |   |
| 35 | Deals | Every deal delivering in the report month has an open item | OK | 0 |   | Ask accounting whether the accrual was missed or already settled. |   |   |   |   |   |   |   |   |   |
| 36 | Open items | Every open item's counterparty code is on the master | OK | 0 |   | Add the counterparty to the master or correct the code. The item is left out of exposure until then. |   |   |   |   |   |   |   |   |   |
| 37 | Open items | No document number appears twice | OK | 0 |   | Clear the tab and paste again. |   |   |   |   |   |   |   |   |   |
| 38 | Open items | AR\_AP is AR or AP | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 39 | Open items | AMOUNT is a number above zero | OK | 0 |   | Correct the row. Direction comes from AR\_AP, not from the sign. |   |   |   |   |   |   |   |   |   |
| 40 | Open items | STATUS is ACCRUAL, PAST DUE or DISPUTED | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 41 | Open items | Document and due dates are dates | OK | 0 |   | Open the CSV in Excel, then copy from there. |   |   |   |   |   |   |   |   |   |
| 42 | Open items | Nothing is dated after the report month | OK | 0 |   | Wrong month pasted, or the pull was not cut off at month end. |   |   |   |   |   |   |   |   |   |
| 43 | Open items | Accruals are for the report month | OK | 0 |   | Looks like last month's file. Pull it again. |   |   |   |   |   |   |   |   |   |
| 44 | Counterparties | Every row has a code and a name | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 45 | Counterparties | No code appears twice | OK | 0 |   | Remove the extra row. Exposure is doubled until then. |   |   |   |   |   |   |   |   |   |
| 46 | Counterparties | Every rating is on the Policy list or NR | OK | 0 |   | Correct the rating, or add it to the Policy tab. Until then it is treated as Tier 6. |   |   |   |   |   |   |   |   |   |
| 47 | Counterparties | Tangible net worth is present | OK | 0 |   | Fill it in. The limit may be zero until then. |   |   |   |   |   |   |   |   |   |
| 48 | Counterparties | Netting is Y or N | OK | 0 |   | Correct the row. Treated as no netting until then. |   |   |   |   |   |   |   |   |   |
| 49 | Counterparties | Audited is Y or N | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 50 | Counterparties | Counterparty type is on the Policy list | OK | 0 |   | Correct the type, or add it to the Policy tab. |   |   |   |   |   |   |   |   |   |
| 51 | Credit support | Every support record's code is on the master | OK | 0 |   | Correct the code. The record is left out until then. |   |   |   |   |   |   |   |   |   |
| 52 | Credit support | No reference appears twice | OK | 0 |   | Remove the extra row. |   |   |   |   |   |   |   |   |   |
| 53 | Credit support | Type is GUARANTY, LC, CASH HELD or CASH POSTED | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 54 | Credit support | Amount is a number above zero | OK | 0 |   | Correct the row. |   |   |   |   |   |   |   |   |   |
| 55 | Credit support | Dates are filled in (cash needs no expiry) | OK | 0 |   | Fill in the date. The record is not counted until then. |   |   |   |   |   |   |   |   |   |

… (29 more rows and more columns in the original file)

**Sheet: Policy**

| Policy figures, Appendix C (Resolution No. 1874, adopted March 10, 2026) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every cap, percentage, tenor and threshold in the workbook is read from here. Change the shaded cells only. |   |   |   |   |   |   |   |   |   |
| Credit tiers (C.3) |   |   |   |   |   | Rating to tier |   |   |   |
| Tier | S&amp;P | Moody's | Dollar cap (\$) | % of tangible net worth | Maximum delivery tenor (months) | S&amp;P | Tier | Moody's | Tier |
| 1 | AAA to AA- | Aaa to Aa3 | 10000000 | 0.05 | 60 | AAA | 1 | Aaa | 1 |
| 2 | A+ to A- | A1 to A3 | 6000000 | 0.03 | 48 | AA+ | 1 | Aa1 | 1 |
| 3 | BBB+ to BBB | Baa1 to Baa2 | 3000000 | 0.02 | 36 | AA | 1 | Aa2 | 1 |
| 4 | BBB- | Baa3 | 1000000 | 0.01 | 18 | AA- | 1 | Aa3 | 1 |
| 5 | Unrated public power or cooperative, audited |   | 500000 | 0.01 | 12 | A+ | 2 | A1 | 2 |
| 6 | Below BBB-, or other unrated | Below Baa3, or other unrated | 0 | n/a | 12 | A | 2 | A2 | 2 |
|   |   |   |   |   |   | A- | 2 | A3 | 2 |
| Thresholds and rules |   |   |   |   |   | BBB+ | 3 | Baa1 | 3 |
| Rule |   |   | Value | Source |   | BBB | 3 | Baa2 | 3 |
| Yellow starts at this share of total credit |   |   | 0.8 | C.6. 80% itself is Yellow. |   | BBB- | 4 | Baa3 | 4 |
| Red is above this share of total credit |   |   | 1 | C.6. 100% itself is Yellow. |   | BB+ | 6 | Ba1 | 6 |
| Days a letter of credit must have left to count |   |   | 30 | C.4(b). Exactly 30 days counts. |   | BB | 6 | Ba2 | 6 |
| Tier: unrated public power or cooperative, audited |   |   | 5 | C.2(c) |   | BB- | 6 | Ba3 | 6 |
| Tier: other unrated, or below investment grade |   |   | 6 | C.2(c) |   | B+ | 6 | B1 | 6 |
|   |   |   |   |   |   | B | 6 | B2 | 6 |
|   |   |   |   |   |   | B- | 6 | B3 | 6 |
| Required action (C.6, C.7) |   |   |   |   |   | CCC+ | 6 | Caa1 | 6 |
| Yellow | Treasurer reviews before any new deal that would add exposure. |   |   |   |   | CCC | 6 | Caa2 | 6 |
| Red | No new deal that would add exposure. Treasurer notifies the General Manager within one business day and brings a cure plan to the next Risk Management Committee meeting. |   |   |   |   | CCC- | 6 | Caa3 | 6 |
| Tenor | Existing deals may run off. No new deal beyond the permitted date. |   |   |   |   | CC | 6 | Ca | 6 |
|   |   |   |   |   |   | C | 6 | C | 6 |
| Counterparty types (as spelled on the master) |   |   |   |   |   | SD | 6 |   |   |
| Type |   | Public power or cooperative for C.2(c)? (Y/N) |   |   |   | D | 6 |   |   |
| Public power |   | Y | Used only when a counterparty has no rating and no guaranty. Government (BC) is set to N because the policy does not name it. It makes no difference while Kettle Valley is rated. Change it to Y if the District treats it as public power. |   |   |   |   |   |   |
| Cooperative |   | Y |   |   |   |   |   |   |   |
| Government (BC) |   | N |   |   |   |   |   |   |   |
| Investor-owned utility |   | N |   |   |   |   |   |   |   |
| Bank |   | N |   |   |   |   |   |   |   |
| Marketer |   | N |   |   |   |   |   |   |   |
| Independent producer |   | N |   |   |   |   |   |   |   |

**Sheet: Calc Deals**

| Mark-to-market by deal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reads Paste Deals and values each deal on the curve for deliveries after the report date. Filter on Code to trace a counterparty. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Total of rows showing | 2779658 | 191,681,917.05 |
| Row | Deal ID | Code | Buy or sell | Product | MW | Price type | Contract price (\$/MWh) | Start | End | Status | Live deal | Months left | Months found on curve | MWh left | Value at curve (\$) |
| 1 | WP24-0388 | PLW2 | BUY | ATC | 10 | FIXED | 58.95 | 2026-01-01 | 2027-12-31 | OPEN | 1 | 13 | 13 | 95040 | 6408528 |
| 2 | WP25-0041 | BLMP | BUY | HLH | 25 | FIXED | 77 | 2026-11-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 30000 | 2727080 |
| 3 | WP25-0054 | BLMP | BUY | HLH | 25 | FIXED | 83.2 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 30800 | 2886860 |
| 4 | WP25-0060 | KVPA | BUY | ATC | 25 | FIXED | 75.15 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 54000 | 4578040 |
| 5 | WP25-0072 | BLMP | BUY | ATC | 10 | FIXED | 59.7 | 2027-01-01 | 2027-12-31 | OPEN | 1 | 12 | 12 | 87600 | 5787716 |
| 6 | WP25-0076 | CIPM | BUY | HLH | 25 | FIXED | 83.25 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 30000 | 2727080 |
| 7 | WP25-0079 | NFET | BUY | HLH | 25 | FIXED | 80.7 | 2026-11-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 30000 | 2727080 |
| 8 | WP25-0090 | BLMP | BUY | HLH | 15 | FIXED | 68 | 2027-01-01 | 2027-12-31 | OPEN | 1 | 12 | 12 | 73680 | 5400252 |
| 9 | WP25-0093 | SWTH | BUY | HLH | 20 | FIXED | 84.4 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 24000 | 2181664 |
| 10 | WP25-0102 | CIPM | BUY | HLH | 10 | FIXED | 67.65 | 2027-01-01 | 2027-12-31 | OPEN | 1 | 12 | 12 | 49120 | 3600168 |
| 11 | WP25-0110 | NFET | BUY | ATC | 10 | FIXED | 70.35 | 2027-01-01 | 2027-03-31 | OPEN | 1 | 3 | 3 | 21590 | 1632776 |
| 12 | WP25-0123 | KVPA | BUY | HLH | 25 | FIXED | 75 | 2027-01-01 | 2027-03-31 | OPEN | 1 | 3 | 3 | 30400 | 2458800 |
| 13 | WP25-0136 | SSEI | BUY | HLH | 20 | FIXED | 84.1 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 24000 | 2181664 |
| 14 | WP25-0146 | KVPA | BUY | ATC | 15 | FIXED | 60.55 | 2027-01-01 | 2027-12-31 | OPEN | 1 | 12 | 12 | 131400 | 8681574 |
| 15 | WP25-0152 | KVPA | BUY | ATC | 15 | FIXED | 60.6 | 2028-01-01 | 2028-12-31 | OPEN | 1 | 12 | 12 | 131760 | 8830413 |
| 16 | WP25-0159 | BLMP | BUY | LLH | 15 | FIXED | 69.55 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 14400 | 1110576 |
| 17 | WP25-0161 | NFET | BUY | HLH | 20 | FIXED | 84.3 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 24640 | 2309488 |
| 18 | WP25-0163 | UMPL | BUY | ATC | 10 | FIXED | 75.9 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 21600 | 1831216 |
| 19 | WP25-0170 | SWTH | BUY | HLH | 15 | FIXED | 84.1 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 18480 | 1732116 |
| 20 | WP25-0172 | SSEI | BUY | ATC | 10 | FIXED | 59.35 | 2027-01-01 | 2027-12-31 | OPEN | 1 | 12 | 12 | 87600 | 5787716 |
| 21 | WP25-0177 | HRCT | SELL | HLH | 25 | FIXED | 65.4 | 2027-01-01 | 2027-12-31 | OPEN | 1 | 12 | 12 | 122800 | 9000420 |
| 22 | WP25-0183 | NFET | BUY | HLH | 10 | FIXED | 72.15 | 2027-10-01 | 2027-12-31 | OPEN | 1 | 3 | 3 | 12320 | 983432 |
| 23 | WP25-0189 | BLMP | BUY | HLH | 20 | FIXED | 82.9 | 2027-12-01 | 2028-02-29 | OPEN | 1 | 3 | 3 | 24320 | 2257936 |
| 24 | WP25-0194 | BLMP | BUY | HLH | 10 | FIXED | 67.15 | 2028-01-01 | 2028-12-31 | OPEN | 1 | 12 | 12 | 49120 | 3650776 |
| 25 | WP26-0012 | KVPA | BUY | ATC | 15 | FIXED | 61.35 | 2029-01-01 | 2029-12-31 | OPEN | 1 | 12 | 12 | 131400 | 8,974,337.25 |
| 26 | WP26-0016 | SSEI | BUY | ATC | 10 | FIXED | 59.5 | 2028-01-01 | 2028-12-31 | OPEN | 1 | 12 | 12 | 87840 | 5886942 |
| 27 | WP26-0020 | BLMP | BUY | HLH | 25 | FIXED | 84.85 | 2028-07-01 | 2028-09-30 | OPEN | 1 | 3 | 3 | 30800 | 2927160 |
| 28 | WP26-0023 | KVPA | BUY | HLH | 25 | FIXED | 85.45 | 2028-07-01 | 2028-09-30 | OPEN | 1 | 3 | 3 | 30800 | 2927160 |
| 29 | WP26-0036 | TULE | BUY | HLH | 10 | FIXED | 53.8 | 2027-01-01 | 2027-06-30 | OPEN | 1 | 6 | 6 | 24480 | 1461992 |
| 30 | WP26-0048 | BLMP | BUY | ATC | 5 | FIXED | 61.35 | 2028-01-01 | 2028-12-31 | OPEN | 1 | 12 | 12 | 43920 | 2943471 |
| 31 | WP26-0060 | TULE | BUY | ATC | 5 | FIXED | 53.7 | 2026-12-01 | 2027-06-30 | OPEN | 1 | 7 | 7 | 25435 | 1484964 |
| 32 | WP26-0072 | NFET | BUY | HLH | 15 | FIXED | 84.45 | 2027-12-01 | 2028-02-29 | OPEN | 1 | 3 | 3 | 18240 | 1693452 |
| 33 | WP26-0076 | SSEI | BUY | HLH | 10 | FIXED | 85.25 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 12320 | 1154744 |
| 34 | WP26-0080 | MRDB | BUY | HLH | 10 | FIXED | 84.1 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 12000 | 1090832 |
| 35 | WP26-0087 | HRCT | SELL | HLH | 15 | FIXED | 87.3 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 18480 | 1732116 |
| 36 | WP26-0099 | SSEI | BUY | HLH | 10 | FIXED | 71.4 | 2026-10-01 | 2026-12-31 | OPEN | 1 | 1 | 1 | 4160 | 371696 |
| 37 | WP26-0105 | UMPL | BUY | HLH | 10 | FIXED | 90.55 | 2027-08-01 | 2027-09-30 | OPEN | 1 | 2 | 2 | 8160 | 799064 |
| 38 | WP26-0115 | CIPM | BUY | HLH | 15 | FIXED | 87.95 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 18480 | 1732116 |
| 39 | WP26-0127 | HRCT | SELL | ATC | 10 | FIXED | 62.7 | 2028-01-01 | 2028-12-31 | OPEN | 1 | 12 | 12 | 87840 | 5886942 |
| 40 | WP26-0129 | MRDB | BUY | ATC | 5 | FIXED | 50.7 | 2027-01-01 | 2027-06-30 | OPEN | 1 | 6 | 6 | 21715 | 1174558 |
| 41 | WP26-0137 | SWTH | BUY | ATC | 10 | FIXED | 72.6 | 2028-01-01 | 2028-03-31 | OPEN | 1 | 3 | 3 | 21830 | 1680850 |
| 42 | WP26-0141 | CIPM | BUY | ATC | 10 | FIXED | 73.05 | 2028-01-01 | 2028-03-31 | OPEN | 1 | 3 | 3 | 21830 | 1680850 |
| 43 | WP26-0152 | SSEI | BUY | HLH | 10 | FIXED | 77.1 | 2028-01-01 | 2028-03-31 | OPEN | 1 | 3 | 3 | 12320 | 1014784 |
| 44 | WP26-0155 | HRCT | BUY | HLH | 10 | FIXED | 85.4 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 12000 | 1090832 |
| 45 | WP26-0162 | NFET | BUY | HLH | 10 | FIXED | 71.25 | 2028-01-01 | 2028-12-31 | OPEN | 1 | 12 | 12 | 49120 | 3650776 |
| 46 | WP26-0168 | KVPA | BUY | ATC | 10 | FIXED | 66.2 | 2030-01-01 | 2030-12-31 | OPEN | 1 | 12 | 12 | 87600 | 6097685 |
| 47 | WP26-0178 | TULE | BUY | HLH | 10 | FIXED | 90 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 12320 | 1154744 |
| 48 | WP26-0184 | RDWC | BUY | HLH | 15 | FIXED | 91.6 | 2027-07-01 | 2027-09-30 | OPEN | 1 | 3 | 3 | 18480 | 1732116 |
| 49 | WP26-0192 | CIPM | BUY | HLH | 15 | FIXED | 92.1 | 2028-07-01 | 2028-09-30 | OPEN | 1 | 3 | 3 | 18480 | 1756296 |
| 50 | WP26-0194 | TULE | BUY | HLH | 5 | FIXED | 88.05 | 2026-12-01 | 2026-12-31 | OPEN | 1 | 1 | 1 | 2080 | 185848 |
| 51 | WP26-0200 | SWTH | BUY | HLH | 10 | FIXED | 95 | 2028-07-01 | 2028-09-30 | OPEN | 1 | 3 | 3 | 12320 | 1170864 |
| 52 | WP26-0206 | UMPL | BUY | ATC | 10 | FIXED | 87.5 | 2028-01-01 | 2028-02-29 | OPEN | 1 | 2 | 2 | 14400 | 1249968 |
| 53 | WP26-0215 | RDWC | BUY | HLH | 10 | FIXED | 91.65 | 2026-12-01 | 2027-02-28 | OPEN | 1 | 3 | 3 | 12000 | 1090832 |
| 54 | WP26-0220 | BLMP | SELL | ATC | 25 | FIXED | 33.15 | 2027-04-01 | 2027-06-30 | OPEN | 1 | 3 | 3 | 54600 | 1790850 |
| 55 | WP26-0232 | OKHC | BUY | LLH | 5 | FIXED | 20.85 | 2027-05-01 | 2027-06-30 | OPEN | 1 | 2 | 2 | 3240 | 66342 |
| 56 | WP26-0241 | KVPA | SELL | LLH | 25 | FIXED | 21 | 2027-05-01 | 2027-06-30 | OPEN | 1 | 2 | 2 | 16200 | 331710 |

… (244 more rows and more columns in the original file)

**Sheet: Calc Open Items**

| Open items used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reads Paste Open Items and tests each row. Filter on Code to trace receivables and payables. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Total of rows showing | 4,582,024.62 | 2,632,656.83 | 109945 |   |   |
| Row | Document | Code | AR or AP | Delivery month | Document date | Due date | Amount (\$) | Status | Description | Receivable (\$) | Payable (\$) | Receivable past due or disputed (\$) | Must fix | Trace row |
| 1 | ACC-1126-001 | ALBL | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 40297.1 | ACCRUAL | Day-ahead and real-time sales | 40297.1 | 0 | 0 |   |   |
| 2 | ACC-1126-002 | ALBL | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 296511 | ACCRUAL | Term delivery WP26-0337 | 296511 | 0 | 0 |   |   |
| 3 | ACC-1126-003 | ALBL | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 519841 | ACCRUAL | Term delivery WP26-0489 | 519841 | 0 | 0 |   |   |
| 4 | ACC-1126-004 | BLMP | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 739200 | ACCRUAL | Term delivery WP25-0041 | 0 | 739200 | 0 |   |   |
| 5 | ACC-1126-005 | BLMP | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 216562 | ACCRUAL | Day-ahead and real-time sales | 216562 | 0 | 0 |   |   |
| 6 | ACC-1126-006 | CIPM | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 110661 | ACCRUAL | Day-ahead and real-time sales | 110661 | 0 | 0 |   |   |
| 7 | ACC-1126-007 | CIPM | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 321600 | ACCRUAL | Term delivery WP26-0404 | 321600 | 0 | 0 |   |   |
| 8 | ACC-1126-008 | KVPA | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 74208.9 | ACCRUAL | Day-ahead and real-time purchases | 0 | 74208.9 | 0 |   |   |
| 9 | ACC-1126-009 | KVPA | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 293568 | ACCRUAL | Term delivery WP26-0486 | 0 | 293568 | 0 |   |   |
| 10 | ACC-1126-010 | KVPA | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 264686 | ACCRUAL | Day-ahead and real-time sales | 264686 | 0 | 0 |   |   |
| 11 | ACC-1126-011 | NFET | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 774720 | ACCRUAL | Term delivery WP25-0079 | 0 | 774720 | 0 |   |   |
| 12 | ACC-1126-012 | NFET | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 137184 | ACCRUAL | Day-ahead and real-time sales | 137184 | 0 | 0 |   |   |
| 13 | ACC-1126-013 | NFET | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 327360 | ACCRUAL | Term delivery WP26-0352 | 327360 | 0 | 0 |   |   |
| 14 | ACC-1126-014 | OKHC | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 21090 | ACCRUAL | Day-ahead and real-time purchases | 0 | 21090 | 0 |   |   |
| 15 | ACC-1126-015 | OKHC | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 10637.7 | ACCRUAL | Day-ahead and real-time sales | 10637.7 | 0 | 0 |   |   |
| 16 | ACC-1126-016 | OKHC | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 167136 | ACCRUAL | Term delivery WP26-0343 | 167136 | 0 | 0 |   |   |
| 17 | ACC-1126-017 | OKHC | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 99482.4 | ACCRUAL | Term delivery WP26-0345 | 99482.4 | 0 | 0 |   |   |
| 18 | ACC-1126-018 | PLW2 | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 425030 | ACCRUAL | Term delivery WP24-0388 | 0 | 425030 | 0 |   |   |
| 19 | 26-1012 | PLW2 | AR | 2026-10 | 2026-11-09 | 2026-11-20 | 27316.8 | PAST DUE | Imbalance and scheduling charges | 27316.8 | 0 | 27316.8 |   |   |
| 20 | 26-0917 | RDWC | AR | 2026-09 | 2026-10-09 | 2026-10-20 | 18420.5 | DISPUTED | Short-paid; volume dispute 9/14-9/15 | 18420.5 | 0 | 18420.5 |   |   |
| 21 | ACC-1126-019 | RDWC | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 92114.7 | ACCRUAL | Day-ahead and real-time sales | 92114.7 | 0 | 0 |   |   |
| 22 | ACC-1126-020 | RDWC | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 559856 | ACCRUAL | Term delivery WP26-0374 | 559856 | 0 | 0 |   |   |
| 23 | ACC-1126-021 | SSEI | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 274176 | ACCRUAL | Term delivery WP26-0099 | 0 | 274176 | 0 |   | 1 |
| 24 | 26-1015 | SSEI | AR | 2026-10 | 2026-11-09 | 2026-11-20 | 64208 | PAST DUE | Day-ahead sales; payment promised 12/4 | 64208 | 0 | 64208 |   | 2 |
| 25 | ACC-1126-022 | SSEI | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 146014 | ACCRUAL | Day-ahead and real-time sales | 146014 | 0 | 0 |   | 3 |
| 26 | ACC-1126-023 | SWTH | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 63011.9 | ACCRUAL | Day-ahead and real-time sales | 63011.9 | 0 | 0 |   |   |
| 27 | ACC-1126-024 | SWTH | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 574637 | ACCRUAL | Term delivery WP26-0421 | 574637 | 0 | 0 |   |   |
| 28 | ACC-1126-025 | TULE | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 5115.85 | ACCRUAL | Day-ahead and real-time sales | 5115.85 | 0 | 0 |   |   |
| 29 | ACC-1126-026 | UMPL | AP | 2026-11 | 2026-11-30 | 2026-12-20 | 30664.4 | ACCRUAL | Day-ahead and real-time purchases | 0 | 30664.4 | 0 |   |   |
| 30 | ACC-1126-027 | UMPL | AR | 2026-11 | 2026-11-30 | 2026-12-20 | 519371 | ACCRUAL | Term delivery WP26-0496 | 519371 | 0 | 0 |   |   |
| 31 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 32 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 33 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 34 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 35 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 36 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 37 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 38 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 39 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 40 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 41 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 42 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 43 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 44 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 45 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 46 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 47 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 48 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 49 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 50 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 51 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 52 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 53 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 54 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 55 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| 56 |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |   |   |

… (144 more rows in the original file)

**Sheet: Calc Support**

| Credit support used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reads Paste Support and shows how each record is treated under C.2(b), C.4 and C.5(c). Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Ref | Code | Type | Issuer or poster | Amount (\$) | Effective | Expires | Days left | Treatment at the report date | Notes from export | Guaranty in effect (\$) | Cash held (\$) | LC counted (\$) | LC not counted, too few days (\$) | Cash posted (\$) |
| 1 | CS-014 | CIPM | GUARANTY | Cascade Interior Energy Corp. | 1500000 | 2017-03-15 | 2027-03-31 | 121 | Guaranty in effect | Auto-renews yearly unless 60 days notice | 1500000 | 0 | 0 | 0 | 0 |
| 2 | CS-019 | NFET | GUARANTY | Northfork Resources Inc. | 2000000 | 2021-07-01 | 2026-06-30 | -153 | Not counted: expired | Replaced by CS-033 | 0 | 0 | 0 | 0 | 0 |
| 3 | CS-027 | PLW2 | GUARANTY | Larkmoor Renewables Holdings Inc. | 2500000 | 2024-11-05 | 2028-12-31 | 762 | Guaranty in effect |   | 2500000 | 0 | 0 | 0 | 0 |
| 4 | CS-029 | MRDB | LC | First Inland Bank | 400000 | 2026-01-20 | 2027-01-20 | 51 | LC counted | Evergreen, 90 days notice of non-renewal | 0 | 0 | 400000 | 0 | 0 |
| 5 | CS-031 | TULE | LC | Harbor Pacific Bank | 750000 | 2025-12-22 | 2026-12-22 | 22 | LC not counted: fewer than 30 days left | Renewal requested 11/18; amendment not yet received | 0 | 0 | 0 | 750000 | 0 |
| 6 | CS-033 | NFET | GUARANTY | Northfork Resources Inc. | 3000000 | 2026-07-01 | 2029-06-30 | 943 | Guaranty in effect |   | 3000000 | 0 | 0 | 0 | 0 |
| 7 | CS-034 | MRDB | CASH HELD | Meridian Basin Generation LLC | 250000 | 2026-08-21 |   |   | Cash held, counted | Held in District deposit account | 0 | 250000 | 0 | 0 | 0 |
| 8 | CS-035 | HRCT | CASH POSTED | Public Utility District No. 1 of Wahluke County | 1850000 | 2026-09-14 |   |   | Cash posted, adds to exposure | Margin posted by District under CSA | 0 | 0 | 0 | 0 | 1850000 |
| 9 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 10 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 11 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 12 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 13 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 14 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 15 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 16 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 17 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 18 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 19 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 20 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 21 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 22 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 23 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 24 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |
| 25 |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: Calc Counterparties**

| Counterparty master used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reads Paste Counterparties, sorts by code and tests each row. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | (used) | Code | Legal name | Type | Netting | S&amp;P | Moody's | Last rating change | Own TNW (\$) | Audited | Guarantor | Guarantor S&amp;P | Guarantor Moody's | Guarantor TNW (\$) | Guaranty in effect (\$) |
| 1 | 1 | ALBL | City of Alder Bay Light Department | Public power | Y | AA | Aa2 | 2025-08-14 | 412000000 | Y |   |   |   |   | 0 |
| 2 | 1 | BLMP | Blue Mesa Power &amp; Light Company | Investor-owned utility | Y | A- | Baa1 | 2026-04-02 | 1890000000 | Y |   |   |   |   | 0 |
| 3 | 1 | CIPM | Cascade Interior Power Marketing LLC | Marketer | Y | NR | NR | 2026-05-19 | 38400000 | N | Cascade Interior Energy Corp. | BBB+ | Baa2 | 1260000000 | 1500000 |
| 4 | 1 | HRCT | Harcourt National Bank, N.A. | Bank | Y | A+ | Aa3 | 2026-03-11 | 24600000000 | Y |   |   |   |   | 0 |
| 5 | 1 | KVPA | Kettle Valley Power Authority | Government (BC) | Y | AA- | Aa1 | 2025-11-20 | 3150000000 | Y |   |   |   |   | 0 |
| 6 | 1 | MRDB | Meridian Basin Generation LLC | Independent producer | Y | BB+ | Ba1 | 2026-09-03 | 515000000 | Y |   |   |   |   | 0 |
| 7 | 1 | NFET | Northfork Energy Trading LP | Marketer | Y | NR | NR | 2026-06-25 | 71200000 | Y | Northfork Resources Inc. | A- | A3 | 5420000000 | 3000000 |
| 8 | 1 | OKHC | Okanogan Highlands Electric Cooperative | Cooperative | N | NR | NR |   | 46000000 | Y |   |   |   |   | 0 |
| 9 | 1 | PLW2 | Palouse Wind Partners II, LLC | Independent producer | N | NR | NR | 2026-02-27 | 64800000 | Y | Larkmoor Renewables Holdings Inc. | BBB | NR | 980000000 | 2500000 |
| 10 | 1 | RDWC | Redwood Coast Trading LLC | Marketer | Y | BBB- | Baa3 | 2026-07-16 | 268000000 | Y |   |   |   |   | 0 |
| 11 | 1 | SSEI | Sound &amp; Straits Energy, Inc. | Investor-owned utility | Y | BBB- | Baa3 | 2026-11-12 | 742000000 | Y |   |   |   |   | 0 |
| 12 | 1 | SWTH | Sawtooth Electric Company | Investor-owned utility | Y | BBB | Baa1 | 2026-01-30 | 136000000 | Y |   |   |   |   | 0 |
| 13 | 1 | TULE | Tule Plain Renewables Marketing LLC | Marketer | Y | NR | NR |   | 9700000 | N |   |   |   |   | 0 |
| 14 | 1 | UMPL | Umatilla Plains Public Utility District | Public power | Y | A+ | NR | 2025-10-09 | 188000000 | Y |   |   |   |   | 0 |
| 15 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 16 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 17 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 18 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 19 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 20 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 21 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 22 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 23 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 24 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 25 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |

… (more columns in the original file)

**Sheet: Calc Curve**

| Curve used |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Reads Paste Curve and tests each month. Nothing to type here. |   |   |   |   |   |   |   |   |
| Row | Delivery month | HLH price | LLH price | HLH hours | LLH hours | Hours in month | Must fix | Review |
| 1 | 2026-12-01 | 89.35 | 75.95 | 416 | 328 | 744 |   |   |
| 2 | 2027-01-01 | 96.6 | 81.15 | 400 | 344 | 744 |   |   |
| 3 | 2027-02-01 | 86.65 | 73.65 | 384 | 288 | 672 |   |   |
| 4 | 2027-03-01 | 61.2 | 50.8 | 432 | 311 | 743 |   |   |
| 5 | 2027-04-01 | 46.75 | 34.6 | 416 | 304 | 720 |   |   |
| 6 | 2027-05-01 | 33.35 | 19.35 | 400 | 344 | 744 |   |   |
| 7 | 2027-06-01 | 36.2 | 21.75 | 416 | 304 | 720 |   |   |
| 8 | 2027-07-01 | 85.5 | 56.4 | 416 | 328 | 744 |   |   |
| 9 | 2027-08-01 | 106.65 | 73.6 | 416 | 328 | 744 |   |   |
| 10 | 2027-09-01 | 88.85 | 67.5 | 400 | 320 | 720 |   |   |
| 11 | 2027-10-01 | 71.65 | 58.75 | 416 | 328 | 744 |   |   |
| 12 | 2027-11-01 | 75.35 | 64.8 | 400 | 321 | 721 |   |   |
| 13 | 2027-12-01 | 92.3 | 78.45 | 416 | 328 | 744 |   |   |
| 14 | 2028-01-01 | 97.65 | 82 | 400 | 344 | 744 |   |   |
| 15 | 2028-02-01 | 88.6 | 75.3 | 400 | 296 | 696 |   |   |
| 16 | 2028-03-01 | 62.45 | 51.8 | 432 | 311 | 743 |   |   |
| 17 | 2028-04-01 | 47.5 | 35.15 | 400 | 320 | 720 |   |   |
| 18 | 2028-05-01 | 33.95 | 19.7 | 416 | 328 | 744 |   |   |
| 19 | 2028-06-01 | 36.7 | 22 | 416 | 304 | 720 |   |   |
| 20 | 2028-07-01 | 86.3 | 56.95 | 400 | 344 | 744 |   |   |
| 21 | 2028-08-01 | 107.7 | 74.3 | 432 | 312 | 744 |   |   |
| 22 | 2028-09-01 | 90.1 | 68.5 | 400 | 320 | 720 |   |   |
| 23 | 2028-10-01 | 72.65 | 59.6 | 416 | 328 | 744 |   |   |
| 24 | 2028-11-01 | 76.3 | 65.6 | 400 | 321 | 721 |   |   |
| 25 | 2028-12-01 | 93.45 | 79.4 | 400 | 344 | 744 |   |   |
| 26 | 2029-01-01 | 100.5 | 84.45 | 416 | 328 | 744 |   |   |
| 27 | 2029-02-01 | 89.15 | 75.8 | 384 | 288 | 672 |   |   |
| 28 | 2029-03-01 | 63.15 | 52.4 | 432 | 311 | 743 |   |   |
| 29 | 2029-04-01 | 48.2 | 35.65 | 400 | 320 | 720 |   |   |
| 30 | 2029-05-01 | 34.5 | 20 | 416 | 328 | 744 |   |   |
| 31 | 2029-06-01 | 37.55 | 22.5 | 416 | 304 | 720 |   |   |
| 32 | 2029-07-01 | 88.15 | 58.15 | 400 | 344 | 744 |   |   |
| 33 | 2029-08-01 | 110.45 | 76.2 | 432 | 312 | 744 |   |   |
| 34 | 2029-09-01 | 92.6 | 70.35 | 384 | 336 | 720 |   |   |
| 35 | 2029-10-01 | 73.55 | 60.3 | 432 | 312 | 744 |   |   |
| 36 | 2029-11-01 | 78.55 | 67.55 | 400 | 321 | 721 |   |   |
| 37 | 2029-12-01 | 94.5 | 80.35 | 400 | 344 | 744 |   |   |
| 38 | 2030-01-01 | 102 | 85.7 | 416 | 328 | 744 |   |   |
| 39 | 2030-02-01 | 91.8 | 78.05 | 384 | 288 | 672 |   |   |
| 40 | 2030-03-01 | 64.45 | 53.5 | 416 | 327 | 743 |   |   |
| 41 | 2030-04-01 | 49.15 | 36.35 | 416 | 304 | 720 |   |   |
| 42 | 2030-05-01 | 35.2 | 20.4 | 416 | 328 | 744 |   |   |
| 43 | 2030-06-01 | 38.25 | 22.95 | 400 | 320 | 720 |   |   |
| 44 | 2030-07-01 | 89.65 | 59.15 | 416 | 328 | 744 |   |   |
| 45 | 2030-08-01 | 111.8 | 77.15 | 432 | 312 | 744 |   |   |
| 46 | 2030-09-01 | 93.85 | 71.35 | 384 | 336 | 720 |   |   |
| 47 | 2030-10-01 | 75.35 | 61.8 | 432 | 312 | 744 |   |   |
| 48 | 2030-11-01 | 79.55 | 68.4 | 400 | 321 | 721 |   |   |
| 49 | 2030-12-01 | 96.8 | 82.3 | 400 | 344 | 744 |   |   |
| 50 | 2031-01-01 | 103.7 | 87.15 | 416 | 328 | 744 |   |   |
| 51 | 2031-02-01 | 93 | 79.05 | 384 | 288 | 672 |   |   |
| 52 | 2031-03-01 | 65.9 | 54.7 | 416 | 327 | 743 |   |   |
| 53 | 2031-04-01 | 50.35 | 37.25 | 416 | 304 | 720 |   |   |
| 54 | 2031-05-01 | 36.05 | 20.9 | 416 | 328 | 744 |   |   |
| 55 | 2031-06-01 | 39.1 | 23.45 | 400 | 320 | 720 |   |   |
| 56 | 2031-07-01 | 90.85 | 59.95 | 416 | 328 | 744 |   |   |
| 57 | 2031-08-01 | 113.3 | 78.15 | 416 | 328 | 744 |   |   |

… (63 more rows in the original file)

… (6 more sheets in the original file: Calc Exceptions, Paste Deals, Paste Open Items, Paste Counterparties, Paste Support, Paste Curve)
