# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BRWSA\_CII2026\_design\_workbook.xlsx

[Open the file](output/BRWSA_CII2026_design_workbook.xlsx) · Excel workbook, 745 KB

**Sheet: Reconciliation**

| 2026 CII Water Use Survey: frame reconciliation |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Internal. Contains confidential customer records; do not send outside the Authority. Specification RS-2026-014, section 3. Source: CII\_accounts\_extract\_20260706.csv, job CB-2261. |   |   |   |   |   |   |
| Step | Rule | Rows or accounts left | Sites left | Accounts or rows removed | Sites removed | What was removed |
| 0 | Extract as received (one row per account per contact) | 10587 | 7348 |   |   |   |
| 1 | One row per account (CONTACT\_SEQ 1) | 10198 | 7348 | 389 | 0 | Second-contact rows; no accounts lost |
| 2 | Rate classes CM, IN, GV | 8675 | 6443 | 1523 | 905 | Accounts: MF 1,403, HY 64, OW 47, WH 9 |
| 3 | Active accounts (STAT = A) | 7968 | 6051 | 707 | 392 | Accounts: F 554, I 116, S 37 |
| 4 | Service types W, WS, IRR | 7334 | 6013 | 634 | 38 | Accounts: FL 621, RCL 13 |
| 5 | Group into sites; at least one W or WS account | 7238 | 5917 | 96 | 96 | Sites with irrigation meters only |
| 6 | At least one W or WS account opened on or before 06/30/2025 | 7020 | 5715 | 218 | 202 | Sites whose W and WS accounts were all opened after 06/30/2025 |
| 7 | Assign sector from the lead account; drop OUT | 6833 | 5573 | 187 | 142 | Sites coded OUT: 138 by NAICS, 4 by property use code |
| 8 | Annual use of at least 12 kgal = FRAME | 6543 | 5283 | 290 | 290 | Sites under 12 kgal, including 3 with a net credit; together they used 927 kgal |
| Agreement checks |   |   |   |   |   |   |
|   | Check | Count | Should equal (last row: at most) | Result |   |   |
|   | Rows in Frame sheet = sites left after step 8 | 5283 | 5283 | OK |   |   |
|   | Sum of N over the 28 strata = frame | 5283 | 5283 | OK |   |   |
|   | Rows in Selected sheet = sites issued in Allocation | 1398 | 1398 | OK |   |   |
|   | SELECTED flags in Frame (worksheet formula) = sites issued | 1398 | 1398 | OK |   |   |
|   | Selected sites that the Frame formula also selects | 1398 | 1398 | OK |   |   |
|   | Sum of base weights = frame | 5283 | 5283 | OK |   |   |
|   | Strata where the weights do not add back to the frame count | 0 | 0 | OK |   |   |
|   | Rows in contractor file GFR\_26-118\_SAMPLE\_v1.xlsx (typed count) | 1398 | 1398 | OK |   |   |
|   | Sites with CERT\_FLAG Y, Selected = Allocation | 372 | 372 | OK |   |   |
|   | Classes still short of sites after recalculation | 0 | 0 | OK |   |   |
|   | Contract ceiling not exceeded | 1398 | 1500 | OK |   |   |
| Notes |   |   |   |   |   |   |
| Sector: the NAICS code of the lead account set the sector for 5,103 frame sites (longest matching prefix; no match = OFF). NAICS was blank for 180, and the property use code was used. |   |   |   |   |   |   |
| Lead account: no site had two W or WS accounts tied for highest use, so no tie rule was needed. |   |   |   |   |   |   |
| Annual use: sum of KGAL\_12M over the W, WS and IRR accounts left after step 4, credits included. Use billed to closed accounts at the same premise is not counted, as section 3 directs. |   |   |   |   |   |   |
| Step 6 removes 202 sites. The extract shows a closed (STAT = F) account at 16 of them, so some are existing premises that changed hands during the year rather than new ones. |   |   |   |   |   |   |
| Steps 7 and 8 count the accounts at the sites kept. Step 7 is applied before step 8, so a site coded OUT is not also counted as under 12 kgal. |   |   |   |   |   |   |

**Sheet: Allocation**

| 2026 CII Water Use Survey: sample size, allocation and draw parameters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Internal. Blue = input; black = formula. Water in kgal per year. Specification RS-2026-014, sections 4 to 7. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| z for 95 percent confidence |   |   |   | 1.96 |   |   |   |   |   |   |   |   |   |   |   |
| Target margin of error (share of sector total) |   |   |   | 0.1 |   |   |   |   |   |   |   |   |   |   |   |
| Minimum completes per sampled class |   |   |   | 10 |   |   |   |   |   |   |   |   |   |   |   |
| Sector enumerated completely below (sites) |   |   |   | 150 |   |   |   |   |   |   |   |   |   |   |   |
| Contract ceiling, issued sites |   |   |   | 1500 |   |   |   |   |   |   |   |   |   |   |   |
| Seed for the draw |   |   |   | 20260714 |   |   |   |   |   |   |   |   |   |   |   |
| A. Results by sector |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sector | Sector name |   |   | Frame sites | Enumerated completely? | 2026 PCI total, planned | Variance allowed for target | Sites issued | Expected completes | Sampling variance of total | Expected margin, kgal (+/-) | Expected margin, % (+/-) | Inside 10%? |   |   |
| LOD | Lodging |   |   | 414 | No | 754052 | 1,480,097,924.57 | 179 | 114 | 1,378,026,354.80 | 72758.7 | 0.0965 | Yes |   |   |
| FDS | Food service |   |   | 1426 | No | 126034 | 41,348,836.83 | 377 | 168 | 40,840,510.97 | 12525.7 | 0.0994 | Yes |   |   |
| OFF | Office, retail and other commercial |   |   | 2445 | No | 393077 | 402,200,978.57 | 328 | 155 | 394,660,891.44 | 38937.5 | 0.0991 | Yes |   |   |
| IND | Industrial, wholesale and warehousing |   |   | 474 | No | 459995 | 550,800,187.49 | 168 | 91 | 541,797,981.93 | 45622 | 0.0992 | Yes |   |   |
| INS | Schools, worship and public institutions |   |   | 322 | No | 254121 | 168,100,485.84 | 144 | 91 | 153,353,664.63 | 24271.9 | 0.0955 | Yes |   |   |
| HLT | Hospitals and residential care |   |   | 107 | Yes | 202379 | 106,615,107.35 | 107 | 65 | 43,650,126.16 | 12949.4 | 0.064 | Yes |   |   |
| LWV | Laundries and vehicle wash |   |   | 95 | Yes | 165918 | 71,659,680.14 | 95 | 45 | 94,162,451.05 | 19019.3 | 0.1146 | NO |   |   |
| All | All seven sectors |   |   | 5283 |   | 2355576 |   | 1398 | 729 | 2,646,491,980.98 | 100830 | 0.0428 | Yes |   |   |
| Contract check: issued sites against ceiling, and sites unused |   |   |   |   |   |   |   | Within | 102 |   |   |   |   |   |   |
| Margins treat the systematic sample as a simple random sample within each stratum, and completes as a random subsample of the sites issued. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Allocation by stratum (28 strata) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stratum and 2026 frame |   |   |   | 2021 results and 2026 planned total |   |   |   |   |   | Treatment | First calculation (Neyman, with fpc) |   |   |   |   |
| Stratum | Sector | Size class | Frame sites N | Issued 2021 | Completed 2021 | Yield 2021 | Mean PCI 2021 | Std dev PCI 2021 (S) | 2026 PCI total = N x mean | Treatment | N x S | N x S squared | Completes, unrounded | Completes, rounded up, min 10 | Sites needed at 2021 yield |
| LOD-1 | LOD | 1 | 92 | 30 | 15 | 0.5 | 21 | 34 | 1932 | Sample | 3128 | 106352 | 0.5229 | 10 | 20 |
| LOD-2 | LOD | 2 | 114 | 38 | 20 | 0.5263 | 132 | 158 | 15048 | Sample | 18012 | 2845896 | 3.0112 | 10 | 19 |
| LOD-3 | LOD | 3 | 171 | 74 | 41 | 0.5541 | 1742 | 1985 | 297882 | Sample | 339435 | 673778475 | 56.7462 | 57 | 103 |
| LOD-4 | LOD | 4 | 37 | 35 | 35 | 1 | 11870 | 7640 | 439190 | Certainty |   |   |   |   |   |
| FDS-1 | FDS | 1 | 610 | 118 | 47 | 0.3983 | 11 | 22 | 6710 | Sample | 13420 | 295240 | 23.5798 | 24 | 61 |
| FDS-2 | FDS | 2 | 646 | 190 | 84 | 0.4421 | 72 | 64 | 46512 | Sample | 41344 | 2646016 | 72.6441 | 73 | 166 |
| FDS-3 | FDS | 3 | 168 | 62 | 29 | 0.4677 | 384 | 231 | 64512 | Sample | 38808 | 8964648 | 68.1881 | 69 | 148 |
| FDS-4 | FDS | 4 | 2 | 3 | 3 | 1 | 4150 | 1890 | 8300 | Certainty |   |   |   |   |   |
| OFF-1 | OFF | 1 | 1673 | 170 | 66 | 0.3882 | 14 | 25 | 23422 | Sample | 41825 | 1045625 | 22.0352 | 23 | 60 |
| OFF-2 | OFF | 2 | 550 | 154 | 69 | 0.4481 | 118 | 152 | 64900 | Sample | 83600 | 12707200 | 44.044 | 45 | 101 |
| OFF-3 | OFF | 3 | 213 | 129 | 64 | 0.4961 | 1015 | 693 | 216195 | Sample | 147609 | 102293037 | 77.7666 | 78 | 158 |
| OFF-4 | OFF | 4 | 9 | 8 | 8 | 1 | 9840 | 6120 | 88560 | Certainty |   |   |   |   |   |
| IND-1 | IND | 1 | 236 | 60 | 27 | 0.45 | 26 | 58 | 6136 | Sample | 13688 | 793904 | 3.4568 | 10 | 23 |
| IND-2 | IND | 2 | 127 | 62 | 31 | 0.5 | 187 | 266 | 23749 | Sample | 33782 | 8986012 | 8.5314 | 10 | 20 |
| IND-3 | IND | 3 | 97 | 80 | 42 | 0.525 | 1930 | 2260 | 187210 | All issued | 219220 | 495437200 | 55.3625 | 56 | 107 |
| IND-4 | IND | 4 | 14 | 15 | 15 | 1 | 17350 | 12400 | 242900 | Certainty |   |   |   |   |   |
| INS-1 | INS | 1 | 84 | 32 | 17 | 0.5312 | 35 | 52 | 2940 | Sample | 4368 | 227136 | 2.1082 | 10 | 19 |
| INS-2 | INS | 2 | 131 | 48 | 28 | 0.5833 | 201 | 239 | 26331 | Sample | 31309 | 7482851 | 15.1109 | 16 | 28 |
| INS-3 | INS | 3 | 96 | 62 | 39 | 0.629 | 1280 | 1145 | 122880 | Sample | 109920 | 125858400 | 53.0516 | 54 | 86 |
| INS-4 | INS | 4 | 11 | 10 | 10 | 1 | 9270 | 5480 | 101970 | Certainty |   |   |   |   |   |
| HLT-1 | HLT | 1 | 19 | 21 | 11 | 0.5238 | 22 | 31 | 418 | Sector enumerated |   |   |   |   |   |
| HLT-2 | HLT | 2 | 31 | 29 | 16 | 0.5517 | 121 | 139 | 3751 | Sector enumerated |   |   |   |   |   |
| HLT-3 | HLT | 3 | 44 | 41 | 25 | 0.6098 | 1240 | 1190 | 54560 | Sector enumerated |   |   |   |   |   |
| HLT-4 | HLT | 4 | 13 | 12 | 12 | 1 | 11050 | 7310 | 143650 | Certainty |   |   |   |   |   |
| LWV-1 | LWV | 1 | 13 | 15 | 6 | 0.4 | 84 | 71 | 1092 | Sector enumerated |   |   |   |   |   |
| LWV-2 | LWV | 2 | 37 | 35 | 16 | 0.4571 | 438 | 206 | 16206 | Sector enumerated |   |   |   |   |   |
| LWV-3 | LWV | 3 | 42 | 39 | 20 | 0.5128 | 2310 | 1480 | 97020 | Sector enumerated |   |   |   |   |   |
| LWV-4 | LWV | 4 | 3 | 3 | 3 | 1 | 17200 | 3960 | 51600 | Certainty |   |   |   |   |   |
| All |   |   | 5283 |   |   |   |   |   | 2355576 |   |   |   |   |   |   |
| C. How to rerun the draw |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Software: Python 3.13.18, NumPy 2.5.3, pandas 3.0.5. Generator: numpy.random.default\_rng(20260714), which is PCG64. Seeded once for the whole draw. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Frame is already in draw order. Within a stratum it is sorted by DIST (alphabetical), SERV\_ZIP, ANNUAL\_KGAL ascending. Ties are broken by PREM\_ID. SEQ numbers the sites 1 to N. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. One uniform number u is drawn for each sampled stratum, going down table B in row order (LOD-1 first, INS-3 last). Strata issued in full use no random number. The numbers are in column AG. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Interval k = N / issued. Random start = u x k. The selection points are start, start + k, start + 2k and so on, one per site to issue. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Each point is rounded up to a whole number; the site with that SEQ is selected. Every site in a stratum issued in full is selected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Column SELECTED in Frame repeats this with a worksheet formula from columns AH and AI, so the draw can be checked without Python. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. SAMPLE\_ID is numbered by STRATUM (alphabetical), then SITE\_ZIP. Ties are ordered by site name and address, so the number says nothing about water use. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (16 more rows and more columns in the original file)

**Sheet: Frame**

| PREM\_ID | STRATUM | SECTOR | SIZE\_CLASS | SEQ | SELECTED | DIST | SERV\_ZIP | ANNUAL\_KGAL | ACCOUNTS | LEAD\_ACCT\_NO | SITE\_NAME | SERV\_ADDR | SERV\_CITY | RATE\_CL | NAICS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1002584 | LOD-1 | LOD | 1 | 1 | 0 | BE | 33139 | 32 | 1 | 5618851-01 | LITTLE RIVER MOTEL LLC | 2158 COLLINS AVE | MIAMI BEACH | CM | 721110 |
| P1004123 | LOD-1 | LOD | 1 | 2 | 0 | BE | 33139 | 37 | 1 | 5510294-01 | FLAGLER NORTH SUITES | 1582 ALTON RD | MIAMI BEACH | CM | 721110 |
| P1003290 | LOD-1 | LOD | 1 | 3 | 0 | BE | 33139 | 41 | 1 | 3767633-01 | SUNSET HOTEL | 601 LINCOLN RD | MIAMI BEACH | CM | 721110 |
| P1004275 | LOD-1 | LOD | 1 | 4 | 0 | BE | 33139 | 45 | 1 | 3385519-02 | CHARLES SUITES | 1425 OCEAN DR | MIAMI BEACH | CM | 721110 |
| P1001512 | LOD-1 | LOD | 1 | 5 | 1 | BE | 33139 | 48 | 1 | 4868308-01 | GRANADA BAY GUEST HOUSE INC | 358 COLLINS AVE | MIAMI BEACH | CM | 721191 |
| P1002648 | LOD-1 | LOD | 1 | 6 | 0 | BE | 33139 | 51 | 2 | 1309606-01 | SUNSET SOUTH MOTEL | 481 LINCOLN RD | MIAMI BEACH | CM | 721110 |
| P1003158 | LOD-1 | LOD | 1 | 7 | 0 | BE | 33139 | 55 | 1 | 3607306-04 | PUERTA DEL SOL PARK HOTEL | 1579 ALTON RD | MIAMI BEACH | CM | 721110 |
| P1000404 | LOD-1 | LOD | 1 | 8 | 0 | BE | 33139 | 60 | 1 | 1767839-01 | SALAZAR INN CO | 1469 WEST AVE | MIAMI BEACH | CM | 721110 |
| P1000204 | LOD-1 | LOD | 1 | 9 | 0 | BE | 33139 | 67 | 2 | 3197272-02 | MAGIC CITY BAY RV PARK | 1253 ALTON RD | MIAMI BEACH | CM | 721211 |
| P1001776 | LOD-1 | LOD | 1 | 10 | 1 | BE | 33139 | 68 | 1 | 5425175-01 | BISCAYNE HOTEL CORP | 672 WASHINGTON AVE | MIAMI BEACH | CM | 721110 |
| P1000483 | LOD-1 | LOD | 1 | 11 | 0 | BE | 33139 | 152 | 1 | 6219991-01 | SEAGRAPE GARDENS HOTEL &amp; SUITES | 1335 OCEAN DR | MIAMI BEACH | CM | 721110 |
| P1003655 | LOD-1 | LOD | 1 | 12 | 0 | BE | 33139 | 163 | 1 | 1845891-01 | GULFSTREAM HOTEL &amp; SUITES | 651 WEST AVE | MIAMI BEACH | CM | 721110 |
| P1001346 | LOD-1 | LOD | 1 | 13 | 0 | BE | 33139 | 171 | 1 | 1757800-02 | COHEN &amp; SONS MOTEL | 1956 COLLINS AVE | MIAMI BEACH | CM | 721110 |
| P1000140 | LOD-1 | LOD | 1 | 14 | 1 | BE | 33139 | 174 | 1 | 1518846-01 | LITTLE RIVER GROVE HOTEL | 1242 OCEAN DR | MIAMI BEACH | CM | 721110 |
| P1001082 | LOD-1 | LOD | 1 | 15 | 0 | BE | 33139 | 179 | 1 | 3687647-01 | LITTLE RIVER POINT RV PARK | 828 OCEAN DR | MIAMI BEACH | CM | 721211 |
| P1003362 | LOD-1 | LOD | 1 | 16 | 0 | BE | 33140 | 34 | 1 | 2327912-01 | OCEAN HOTEL &amp; SUITES | 3548 INDIAN CREEK DR | MIAMI BEACH | CM | 721110 |
| P1002559 | LOD-1 | LOD | 1 | 17 | 0 | BE | 33140 | 52 | 2 | 5066106-03 | MIRAMAR PARK INN INC | 3747 COLLINS AVE | MIAMI BEACH | CM |   |
| P1003422 | LOD-1 | LOD | 1 | 18 | 0 | BE | 33140 | 55 | 1 | 5411516-02 | FLAGLER MOTEL LLC | 760 41 ST | MIAMI BEACH | CM | 721110 |
| P1004252 | LOD-1 | LOD | 1 | 19 | 1 | BE | 33140 | 63 | 1 | 4266296-01 | LOUIS HOTEL | 566 41 ST | MIAMI BEACH | CM | 721110 |
| P1003618 | LOD-1 | LOD | 1 | 20 | 0 | BE | 33140 | 64 | 1 | 6151541-02 | REDLAND HOTEL &amp; SUITES | 724 41 ST | MIAMI BEACH | CM | 721110 |
| P1002176 | LOD-1 | LOD | 1 | 21 | 0 | BE | 33140 | 70 | 1 | 4133838-03 | ROYAL POINCIANA RESORT | 4882 INDIAN CREEK DR | MIAMI BEACH | CM | 721110 |
| P1003729 | LOD-1 | LOD | 1 | 22 | 0 | BE | 33140 | 135 | 1 | 1626256-03 | MENDEZ SUITES | 5366 COLLINS AVE | MIAMI BEACH | CM | 721110 |
| P1004409 | LOD-1 | LOD | 1 | 23 | 1 | BE | 33140 | 194 | 1 | 3770024-01 | PELICAN MOTEL CORP | 4550 COLLINS AVE | MIAMI BEACH | CM | 721110 |
| P1003827 | LOD-1 | LOD | 1 | 24 | 0 | BE | 33154 | 46 | 1 | 5846904-05 | JOSEPH MOTEL | 9654 HARDING AVE | BAL HARBOUR | CM | 721110 |
| P1000757 | LOD-1 | LOD | 1 | 25 | 0 | BE | 33154 | 55 | 1 | 2130771-01 | BAYSIDE RESORT | 9910 COLLINS AVE | BAL HARBOUR | CM | 721110 |
| P1000874 | LOD-1 | LOD | 1 | 26 | 0 | CE | 33125 | 207 | 2 | 6580553-03 | LITTLE RIVER INN | 1780 NW 9 ST | MIAMI | CM | 721110 |
| P1001580 | LOD-1 | LOD | 1 | 27 | 0 | CE | 33126 | 62 | 1 | 4284030-01 | COCOPLUM RESORT | 2007 NW 70 AVE | MIAMI | CM | 721110 |
| P1000578 | LOD-1 | LOD | 1 | 28 | 1 | CE | 33126 | 66 | 1 | 2343000-01 | BLUE HERON RESORT | 888 NW 67 AVE | MIAMI | CM | 721110 |
| P1003784 | LOD-1 | LOD | 1 | 29 | 0 | CE | 33126 | 128 | 1 | 6845034-01 | HATUEY GUEST HOUSE INC | 4877 NW 16 ST | MIAMI | CM | 721191 |
| P1002226 | LOD-1 | LOD | 1 | 30 | 0 | CE | 33126 | 146 | 1 | 4628861-02 | PIERRE BEACH HOTEL CORP | 574 NW 50 AVE | MIAMI | CM | 721110 |
| P1002698 | LOD-1 | LOD | 1 | 31 | 0 | CE | 33128 | 65 | 1 | 5034038-01 | TAMIAMI HOTEL &amp; SUITES | 548 NW 3 ST | MIAMI | CM | 721110 |
| P1001215 | LOD-1 | LOD | 1 | 32 | 0 | CE | 33128 | 120 | 1 | 2754401-01 | SEAGRAPE HOTEL &amp; SUITES | 617 NW 7 AVE | MIAMI | CM | 721110 |
| P1003481 | LOD-1 | LOD | 1 | 33 | 1 | CE | 33128 | 185 | 1 | 2199239-01 | LA RAMPA HOTEL #2 | 331 NW 5 ST | MIAMI | CM | 721110 |
| P1003324 | LOD-1 | LOD | 1 | 34 | 0 | CE | 33130 | 78 | 1 | 5340178-02 | ARCH CREEK RV PARK | 620 SW 1 ST | MIAMI | CM | 721211 |
| P1003433 | LOD-1 | LOD | 1 | 35 | 0 | CE | 33131 | 24 | 1 | 4189355-03 | BANYAN RESORT | 63 BISCAYNE BLVD | MIAMI | CM | 721110 |
| P1001892 | LOD-1 | LOD | 1 | 36 | 0 | CE | 33131 | 27 | 1 | 3019104-06 | CAMAGUEY MOTEL | 1052 BRICKELL BAY DR | MIAMI | CM | 721110 |
| P1004499 | LOD-1 | LOD | 1 | 37 | 1 | CE | 33131 | 40 | 1 | 3443017-04 | HERRERA &amp; SONS BEACH HOTEL | 1606 BRICKELL AVE | MIAMI | CM | 721110 |
| P1001011 | LOD-1 | LOD | 1 | 38 | 0 | CE | 33131 | 44 | 1 | 5462976-02 | BAYSIDE SUITES | 150 SE 2 AVE | MIAMI | CM | 721110 |
| P1001651 | LOD-1 | LOD | 1 | 39 | 0 | CE | 33131 | 67 | 1 | 4632608-02 | CUTLER SUITES LLC | 181 SE 1 ST | MIAMI | CM | 721110 |
| P1003991 | LOD-1 | LOD | 1 | 40 | 0 | CE | 33131 | 71 | 2 | 3978375-02 | SUNSET RESORT | 189 SE 1 ST | MIAMI | CM | 721110 |
| P1000388 | LOD-1 | LOD | 1 | 41 | 0 | CE | 33131 | 73 | 1 | 1187584-01 | ROYAL POINCIANA SUITES CORP | 1082 BRICKELL BAY DR | MIAMI | CM | 721110 |
| P1000243 | LOD-1 | LOD | 1 | 42 | 1 | CE | 33131 | 83 | 1 | 1698176-02 | MARTINEZ BROS HOTEL &amp; SUITES | 1174 BRICKELL BAY DR | MIAMI | CM | 721110 |
| P1001713 | LOD-1 | LOD | 1 | 43 | 0 | CE | 33131 | 102 | 1 | 3376593-01 | PUIG HOTEL &amp; SUITES | 37 SE 2 AVE | MIAMI | CM | 721110 |
| P1000471 | LOD-1 | LOD | 1 | 44 | 0 | CE | 33131 | 112 | 1 | 5314299-01 | LA RAMPA HOTEL | 168 SE 2 AVE | MIAMI | CM | 721110 |
| P1002289 | LOD-1 | LOD | 1 | 45 | 0 | CE | 33132 | 13 | 1 | 1595712-05 | EL MORRO MOTEL | 1010 NE 3 AVE | MIAMI | CM | 721110 |
| P1003004 | LOD-1 | LOD | 1 | 46 | 1 | CE | 33132 | 21 | 1 | 1048909-01 | TAMIAMI HOTEL | 1452 NE 1 AVE | MIAMI | CM | 721110 |
| P1003378 | LOD-1 | LOD | 1 | 47 | 0 | CE | 33132 | 30 | 1 | 2352260-01 | SMITH MOTEL | 1972 NE 2 AVE | MIAMI | CM | 721110 |
| P1001936 | LOD-1 | LOD | 1 | 48 | 0 | CE | 33132 | 37 | 1 | 1047998-01 | SNAPPER CREEK RESORT | 326 NE 4 AVE | MIAMI | CM | 721110 |
| P1002354 | LOD-1 | LOD | 1 | 49 | 0 | CE | 33132 | 58 | 1 | 4575366-01 | NARANJA BAY INN | 418 NE 4 ST | MIAMI | CM | 721110 |
| P1001420 | LOD-1 | LOD | 1 | 50 | 0 | CE | 33132 | 59 | 1 | 3664610-03 | RIVERSIDE INN | 165 NE 6 ST | MIAMI | CM | 721110 |
| P1003552 | LOD-1 | LOD | 1 | 51 | 1 | CE | 33132 | 65 | 2 | 1173815-01 | TORRES HOTEL &amp; SUITES INC | 1264 NE 4 AVE | MIAMI | CM | 721110 |
| P1001117 | LOD-1 | LOD | 1 | 52 | 0 | CE | 33132 | 67 | 1 | 3704777-01 | PINO HOTEL &amp; SUITES | 308 NE 11 ST | MIAMI | CM | 721110 |
| P1003249 | LOD-1 | LOD | 1 | 53 | 0 | CE | 33132 | 73 | 1 | 2658189-03 | BLAKE BROS HOTEL LLC | 285 NE 5 ST | MIAMI | CM | 721110 |
| P1002788 | LOD-1 | LOD | 1 | 54 | 0 | CE | 33132 | 74 | 1 | 6850787-01 | HATUEY PARK HOTEL &amp; SUITES | 212 NE 16 ST | MIAMI | CM | 721110 |
| P1000498 | LOD-1 | LOD | 1 | 55 | 0 | CE | 33132 | 81 | 1 | 1769747-01 | PALM GARDENS HOTEL &amp; SUITES | 284 NE 1 AVE | MIAMI | CM | 721110 |
| P1002095 | LOD-1 | LOD | 1 | 56 | 1 | CE | 33132 | 112 | 1 | 6670246-03 | RODRIGUEZ &amp; SONS SUITES | 1571 NE 3 AVE | MIAMI | CM | 721110 |
| P1000669 | LOD-1 | LOD | 1 | 57 | 0 | CE | 33132 | 146 | 1 | 2810893-03 | TORRES RV PARK | 366 NE 14 ST | MIAMI | CM | 721211 |
| P1003108 | LOD-1 | LOD | 1 | 58 | 0 | CE | 33134 | 35 | 1 | 5848226-01 | PONCE HOTEL &amp; SUITES | 4916 SW 11 ST | CORAL GABLES | CM | 721110 |
| P1004352 | LOD-1 | LOD | 1 | 59 | 0 | CE | 33134 | 35 | 1 | 4504509-05 | MILLER &amp; SONS INN | 4610 SW 18 ST | CORAL GABLES | CM | 721110 |

… (5,224 more rows and more columns in the original file)

**Sheet: Selected**

| SAMPLE\_ID | PREM\_ID | STRATUM | CERT\_FLAG | SITE\_NAME | DIST | SERV\_ZIP | ANNUAL\_KGAL | SEQ | PROB\_SELECTION | BASE\_WEIGHT |
|---|---|---|---|---|---|---|---|---|---|---|
| CII26-0001 | P1034907 | FDS-1 | N | DESIR &amp; SONS BISTRO | WE | 33010 | 60 | 452 | 0.1 | 10 |
| CII26-0002 | P1048280 | FDS-1 | N | WILLIAMS BROS BAKERY CAFE | WE | 33010 | 170 | 462 | 0.1 | 10 |
| CII26-0003 | P1022374 | FDS-1 | N | EGRET ICE CREAM | WE | 33012 | 79 | 472 | 0.1 | 10 |
| CII26-0004 | P1028206 | FDS-1 | N | AIRPORT WEST DRIVE-IN | NO | 33014 | 54 | 252 | 0.1 | 10 |
| CII26-0005 | P1036381 | FDS-1 | N | MARLIN PIZZERIA | NO | 33014 | 142 | 262 | 0.1 | 10 |
| CII26-0006 | P1043321 | FDS-1 | N | MARLIN STEAKHOUSE | WE | 33016 | 51 | 482 | 0.1 | 10 |
| CII26-0007 | P1044566 | FDS-1 | N | COCOPLUM LAKES SANDWICH SHOP CORP | SO | 33030 | 103 | 362 | 0.1 | 10 |
| CII26-0008 | P1038340 | FDS-1 | N | TROPIC COFFEE LLC | SO | 33032 | 77 | 372 | 0.1 | 10 |
| CII26-0009 | P1035552 | FDS-1 | N | MARLIN GARDENS SEAFOOD | WE | 33122 | 137 | 502 | 0.1 | 10 |
| CII26-0010 | P1046293 | FDS-1 | N | SUAREZ BROS TACOS | WE | 33122 | 34 | 492 | 0.1 | 10 |
| CII26-0011 | P1028980 | FDS-1 | N | ARCH CREEK GROVE STEAKHOUSE | CE | 33125 | 125 | 62 | 0.1 | 10 |
| CII26-0012 | P1045644 | FDS-1 | N | CUTLER GARDENS CHICKEN | CE | 33125 | 39 | 52 | 0.1 | 10 |
| CII26-0013 | P1032922 | FDS-1 | N | OCEAN TACOS | CE | 33126 | 174 | 82 | 0.1 | 10 |
| CII26-0014 | P1048045 | FDS-1 | N | SABAL JUICE BAR | CE | 33126 | 62 | 72 | 0.1 | 10 |
| CII26-0015 | P1045146 | FDS-1 | N | IZNAGA BURGERS | CE | 33127 | 60 | 92 | 0.1 | 10 |
| CII26-0016 | P1044608 | FDS-1 | N | VISTA MAR SOUTH PIZZERIA | CE | 33127 | 89 | 102 | 0.1 | 10 |
| CII26-0017 | P1024362 | FDS-1 | N | LA CEIBA SUSHI | CE | 33128 | 69 | 112 | 0.1 | 10 |
| CII26-0018 | P1045526 | FDS-1 | N | BETANCOURT &amp; SONS COFFEE | CE | 33130 | 79 | 122 | 0.1 | 10 |
| CII26-0019 | P1024659 | FDS-1 | N | DOLPHIN STEAKHOUSE | CE | 33130 | 158 | 132 | 0.1 | 10 |
| CII26-0020 | P1047196 | FDS-1 | N | NARANJA RESTAURANT | CE | 33131 | 47 | 142 | 0.1 | 10 |
| CII26-0021 | P1024795 | FDS-1 | N | MANGROVE TACOS #7 | CE | 33132 | 46 | 152 | 0.1 | 10 |
| CII26-0022 | P1030011 | FDS-1 | N | TORRES TACOS | CE | 33132 | 147 | 162 | 0.1 | 10 |
| CII26-0023 | P1042077 | FDS-1 | N | TAMIAMI STEAKHOUSE #4 LLC | CE | 33133 | 77 | 172 | 0.1 | 10 |
| CII26-0024 | P1040981 | FDS-1 | N | SAN LAZARO LOUNGE | CE | 33134 | 45 | 182 | 0.1 | 10 |
| CII26-0025 | P1046908 | FDS-1 | N | TRADEWINDS NORTH CAFETERIA LLC | CE | 33134 | 106 | 192 | 0.1 | 10 |
| CII26-0026 | P1036985 | FDS-1 | N | SUNSET STEAKHOUSE | CE | 33135 | 28 | 202 | 0.1 | 10 |
| CII26-0027 | P1040234 | FDS-1 | N | CALVO BROS CAFETERIA INC | CE | 33137 | 77 | 212 | 0.1 | 10 |
| CII26-0028 | P1020594 | FDS-1 | N | MANGROVE TACOS | NO | 33138 | 134 | 272 | 0.1 | 10 |
| CII26-0029 | P1030157 | FDS-1 | N | BETANCOURT BROS SUSHI | BE | 33139 | 102 | 12 | 0.1 | 10 |
| CII26-0030 | P1047551 | FDS-1 | N | COCOPLUM BEACH SUSHI | BE | 33139 | 141 | 22 | 0.1 | 10 |
| CII26-0031 | P1040325 | FDS-1 | N | SOUTHERN CROSS RESTAURANT | BE | 33139 | 25 | 2 | 0.1 | 10 |
| CII26-0032 | P1050627 | FDS-1 | N | BLUE HERON TRATTORIA | BE | 33140 | 49 | 32 | 0.1 | 10 |
| CII26-0033 | P1048335 | FDS-1 | N | SOUTHERN CROSS STEAKHOUSE INC | BE | 33140 | 101 | 42 | 0.1 | 10 |
| CII26-0034 | P1024194 | FDS-1 | N | CALVO TACOS | CE | 33142 | 51 | 222 | 0.1 | 10 |
| CII26-0035 | P1038263 | FDS-1 | N | EL FARO GRILL | CE | 33142 | 78 | 232 | 0.1 | 10 |
| CII26-0036 | P1037800 | FDS-1 | N | LAMAR LOUNGE | CE | 33142 | 125 | 242 | 0.1 | 10 |
| CII26-0037 | P1022223 | FDS-1 | N | BAPTISTE &amp; SONS CAFE LLC | SO | 33143 | 59 | 382 | 0.1 | 10 |
| CII26-0038 | P1029223 | FDS-1 | N | BRAVO BROS GRILL | WE | 33144 | 110 | 512 | 0.1 | 10 |
| CII26-0039 | P1025913 | FDS-1 | N | FRANGIPANI BISTRO LLC | NO | 33147 | 57 | 282 | 0.1 | 10 |
| CII26-0040 | P1047114 | FDS-1 | N | GRANADA SUSHI | NO | 33147 | 244 | 292 | 0.1 | 10 |
| CII26-0041 | P1032596 | FDS-1 | N | GREENE COFFEE | WE | 33155 | 95 | 522 | 0.1 | 10 |
| CII26-0042 | P1036037 | FDS-1 | N | IXORA CAFE | WE | 33155 | 196 | 532 | 0.1 | 10 |
| CII26-0043 | P1026080 | FDS-1 | N | MIRAMAR TRATTORIA | SO | 33156 | 32 | 392 | 0.1 | 10 |
| CII26-0044 | P1028836 | FDS-1 | N | TARPON CAFETERIA | SO | 33156 | 146 | 402 | 0.1 | 10 |
| CII26-0045 | P1029617 | FDS-1 | N | SUNSET CAFETERIA | SO | 33157 | 102 | 412 | 0.1 | 10 |
| CII26-0046 | P1046678 | FDS-1 | N | PALM GRILL #5 LLC | NO | 33160 | 118 | 312 | 0.1 | 10 |
| CII26-0047 | P1026035 | FDS-1 | N | VEGA COFFEE | NO | 33160 | 18 | 302 | 0.1 | 10 |
| CII26-0048 | P1049340 | FDS-1 | N | MARTINEZ SANDWICH SHOP LLC | NO | 33161 | 68 | 322 | 0.1 | 10 |
| CII26-0049 | P1043547 | FDS-1 | N | REDLAND GRILL #4 | NO | 33162 | 109 | 332 | 0.1 | 10 |
| CII26-0050 | P1050117 | FDS-1 | N | PELICAN GARDENS SUSHI | WE | 33165 | 84 | 542 | 0.1 | 10 |
| CII26-0051 | P1023524 | FDS-1 | N | COHEN &amp; SONS ICE CREAM | WE | 33166 | 174 | 572 | 0.1 | 10 |
| CII26-0052 | P1051467 | FDS-1 | N | SEAGRAPE CHICKEN | WE | 33166 | 120 | 562 | 0.1 | 10 |
| CII26-0053 | P1043018 | FDS-1 | N | SMITH BROS ICE CREAM | WE | 33166 | 53 | 552 | 0.1 | 10 |
| CII26-0054 | P1033556 | FDS-1 | N | MILLER BROS RESTAURANT | NO | 33169 | 130 | 352 | 0.1 | 10 |
| CII26-0055 | P1040898 | FDS-1 | N | PUIG SEAFOOD LLC | NO | 33169 | 60 | 342 | 0.1 | 10 |
| CII26-0056 | P1035914 | FDS-1 | N | LA RAMPA TACOS | WE | 33172 | 54 | 582 | 0.1 | 10 |
| CII26-0057 | P1029565 | FDS-1 | N | MENDEZ CAFETERIA #2 LLC | WE | 33172 | 153 | 592 | 0.1 | 10 |
| CII26-0058 | P1038108 | FDS-1 | N | LITTLE RIVER TRATTORIA | SO | 33176 | 101 | 422 | 0.1 | 10 |
| CII26-0059 | P1039650 | FDS-1 | N | PELICAN BURGERS #7 LLC | WE | 33178 | 102 | 602 | 0.1 | 10 |

… (1,339 more rows in the original file)

## BRWSA\_CII2026\_sampling\_statement.docx

[Open the file](output/BRWSA_CII2026_sampling_statement.docx) · Word document, 41 KB

Biscayne Regional Water & Sewer Authority, Water Resources Planning. July 2026. For the consumptive use permit file. Sampling specification RS-2026-014, version 1.0.

The Authority will survey commercial, industrial and institutional (CII) customers to estimate how much water they use for process, cooling and irrigation (PCI use). The survey will be issued to 1,398 of the 5,283 sites in the survey population, and about 729 are expected to complete it. Six of the seven sectors are expected to meet the target margin of error of plus or minus 10 percent at 95 percent confidence. **One is expected to miss it: laundries and vehicle wash, at plus or minus 11.5 percent, even though the survey goes to every site in that sector.** For all sectors together the expected margin is plus or minus 4.3 percent.

#### 1. Population and frame

The population is every CII site that was in business through the twelve months ending June 30, 2026. A site is one customer location with all its meters taken together. The frame is the list from which the sample is drawn. It was built from the billing records as of June 30, 2026, in the order shown in Table 1.

Table 1. What was excluded, and how many

| **Step**                                                                                         | **Removed** | **Left**  |
|--------------------------------------------------------------------------------------------------|-------------|-----------|
| Billing accounts, all customers except single-family residential                                 |             | 10,198    |
| Multi-family (1,403), construction hydrant (64), Authority-owned (47) and wholesale (9) accounts | 1,523       | 8,675     |
| Accounts closed, inactive or shut off                                                            | 707         | 7,968     |
| Fire line (621) and reclaimed water (13) accounts                                                | 634         | 7,334     |
| **Sites: the 7,334 remaining accounts grouped by location**                                      |             | **6,013** |
| Sites with irrigation meters only (medians and landscape tracts)                                 | 96          | 5,917     |
| Sites whose current water accounts were all opened after June 30, 2025                           | 202         | 5,715     |
| Sites outside the survey: agriculture, residential buildings, condominium associations           | 142         | 5,573     |
| Sites using less than 12,000 gallons a year                                                      | 290         | 5,283     |
| **Sites in the frame**                                                                           |             | **5,283** |

#### 2. Strata and sample

The frame is divided into 28 groups, called strata: seven sectors by four classes of annual water use. The survey is issued to every site in class 4, the largest users, and to every site in the two sectors with fewer than 150 sites: hospitals and residential care, and laundries and vehicle wash. Elsewhere the sample is concentrated where PCI use varies most from site to site. Class 3 of the industrial sector needed more sites than it has, so all 97 are issued.

Table 2. Sites in the frame, sites issued for survey, and base weight, by stratum

[TABLE]

#### 3. How the sample was drawn

Within each sampled stratum the sites were listed by service district, then ZIP code, then annual use. A starting point was chosen at random, and sites were then taken at a fixed interval down the list. This gives every site in a stratum the same chance of selection and spreads the sample across districts and sizes. Each stratum has its own random start. All starts come from one recorded seed (20260714, NumPy 2.5.3 random generator), so the draw can be repeated exactly from the Authority’s design workbook.

#### 4. Expected precision

The margin of error is the range around the survey estimate that should contain the true sector total 95 times in 100. Table 3 gives the margin expected for each sector’s total PCI use.

Table 3. Expected margin of error for total PCI use, 95 percent confidence

| **Sector**                               | **Sites issued** | **Expected completed** | **Planned total, million gal/yr** | **Margin, million gal/yr (±)** | **Margin, percent (±)** | **Within 10%?** |
|------------------------------------------|------------------|------------------------|-----------------------------------|--------------------------------|-------------------------|-----------------|
| Lodging                                  | 179              | 114                    | 754.1                             | 72.8                           | 9.6                     | Yes             |
| Food service                             | 377              | 168                    | 126.0                             | 12.5                           | 9.9                     | Yes             |
| Office, retail and other commercial      | 328              | 155                    | 393.1                             | 38.9                           | 9.9                     | Yes             |
| Industrial, wholesale and warehousing    | 168              | 91                     | 460.0                             | 45.6                           | 9.9                     | Yes             |
| Schools, worship and public institutions | 144              | 91                     | 254.1                             | 24.3                           | 9.6                     | Yes             |
| Hospitals and residential care           | 107              | 65                     | 202.4                             | 12.9                           | 6.4                     | Yes             |
| **Laundries and vehicle wash**           | **95**           | **45**                 | **165.9**                         | **19.0**                       | **11.5**                | **No**          |
| **All sectors**                          | **1,398**        | **729**                | **2,355.6**                       | **100.8**                      | **4.3**                 | **Yes**         |

**Laundries and vehicle wash will miss the 10 percent target, at 11.5 percent.** All 95 sites are already issued, so a larger sample is not possible. Only a better response would narrow the margin. At the 2021 response, 21 of the 42 class 3 sites would complete the survey; if 24 did, the sector would come just inside 10 percent.

These are planning figures. They assume that PCI use varies from site to site as it did in 2021, that sites in classes 1 to 3 respond at the 2021 rates, and that every class 4 site responds. They cover sampling error only, not errors in reported use or differences between sites that respond and sites that do not. The margins achieved will be calculated after fieldwork closes on October 30, 2026.

#### 5. Base weights

Each issued site carries a base weight: the number of frame sites in its stratum divided by the number issued. In class 1 of food service, for example, 610 sites divided by 61 issued gives a weight of 10, so each issued site stands for ten. Where every site is issued the weight is 1. In all 28 strata the weights add back to the number of sites in the frame, 5,283 in total. Table 2 shows weights to two decimals; the design workbook holds them unrounded. Adjustment for sites that do not respond will follow fieldwork.

Ronald Wong, Director, Water Resources Planning

Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## GFR\_26-118\_SAMPLE\_v1.xlsx

[Open the file](output/GFR_26-118_SAMPLE_v1.xlsx) · Excel workbook, 126 KB

**Sheet: SAMPLE**

| SAMPLE\_ID | STRATUM | CERT\_FLAG | SITE\_NAME | SITE\_ADDR | SITE\_CITY | SITE\_STATE | SITE\_ZIP | CONTACT | PHONE | MAIL\_ADDR | MAIL\_CITY | MAIL\_STATE | MAIL\_ZIP | LANG\_PREF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CII26-0001 | FDS-1 | N | DESIR &amp; SONS BISTRO | 465 E 28 ST | HIALEAH | FL | 33010 | IVAN HERRERA | 7865558529 | 465 E 28 ST | HIALEAH | FL | 33010 | S |
| CII26-0002 | FDS-1 | N | WILLIAMS BROS BAKERY CAFE | 1224 E 4 AVE | HIALEAH | FL | 33010 |   | 3055552430 | 1224 E 4 AVE | HIALEAH | FL | 33010 | E |
| CII26-0003 | FDS-1 | N | EGRET ICE CREAM | 5297 W 8 AVE | HIALEAH | FL | 33012 | ORLANDO COHEN | 7865553618 | PO BOX 71760 | MIAMI | FL | 33116 | S |
| CII26-0004 | FDS-1 | N | AIRPORT WEST DRIVE-IN | 7551 NW 160 ST | MIAMI LAKES | FL | 33014 | MARTA VEGA | 6455553658 | 7551 NW 160 ST | MIAMI LAKES | FL | 33014 | E |
| CII26-0005 | FDS-1 | N | MARLIN PIZZERIA | 6861 NW 148 ST | MIAMI LAKES | FL | 33014 | MARIE PEREZ | 6455557441 | 6861 NW 148 ST | MIAMI LAKES | FL | 33014 | E |
| CII26-0006 | FDS-1 | N | MARLIN STEAKHOUSE | 1611 W 67 ST | HIALEAH | FL | 33016 | ROSE ROTH | 7865552453 | 14685 NW 60 AVE | MIAMI LAKES | FL | 33014 | S |
| CII26-0007 | FDS-1 | N | COCOPLUM LAKES SANDWICH SHOP CORP | 28350 SW 182 AVE | HOMESTEAD | FL | 33030 | IVAN SALAZAR | 3055557903 | 28350 SW 182 AVE | HOMESTEAD | FL | 33030 | E |
| CII26-0008 | FDS-1 | N | TROPIC COFFEE LLC | 22018 SW 138 AVE | HOMESTEAD | FL | 33032 | OSCAR ROSS | 7865554981 | 2756 MAIN ST STE 943 | FT LAUDERDALE | FL | 33303 | E |
| CII26-0009 | FDS-1 | N | MARLIN GARDENS SEAFOOD | 2229 NW 81 AVE | MIAMI | FL | 33122 | ERNESTO ROSS | 7865553278 | 2229 NW 81 AVE | MIAMI | FL | 33122 | E |
| CII26-0010 | FDS-1 | N | SUAREZ BROS TACOS | 2281 NW 80 AVE | MIAMI | FL | 33122 | ERNESTO SALAZAR | 6455559221 | 2281 NW 80 AVE | MIAMI | FL | 33122 | E |
| CII26-0011 | FDS-1 | N | ARCH CREEK GROVE STEAKHOUSE | 2562 NW 7 ST | MIAMI | FL | 33125 | RAFAEL LOUIS | 7865557867 | 2562 NW 7 ST | MIAMI | FL | 33125 | S |
| CII26-0012 | FDS-1 | N | CUTLER GARDENS CHICKEN | 3511 NW 13 ST | MIAMI | FL | 33125 | ANDRE JOSEPH | 3055558868 | 3511 NW 13 ST | MIAMI | FL | 33125 | S |
| CII26-0013 | FDS-1 | N | OCEAN TACOS | 1865 NW 45 AVE | MIAMI | FL | 33126 |   | 3055557116 | 1865 NW 45 AVE | MIAMI | FL | 33126 | H |
| CII26-0014 | FDS-1 | N | SABAL JUICE BAR | 809 NW 73 AVE | MIAMI | FL | 33126 | PEDRO MENDEZ | 7865555851 | 809 NW 73 AVE | MIAMI | FL | 33126 | E |
| CII26-0015 | FDS-1 | N | IZNAGA BURGERS | 2996 NW 16 AVE | MIAMI | FL | 33127 | RAFAEL BAPTISTE | 7865555109 | 2996 NW 16 AVE | MIAMI | FL | 33127 | E |
| CII26-0016 | FDS-1 | N | VISTA MAR SOUTH PIZZERIA | 2714 NW 8 AVE | MIAMI | FL | 33127 | ORLANDO DESIR | 3055550225 | 2714 NW 8 AVE | MIAMI | FL | 33127 | E |
| CII26-0017 | FDS-1 | N | LA CEIBA SUSHI | 695 NW 11 AVE | MIAMI | FL | 33128 | SUSAN ROSS | 3055557412 | PO BOX 76027 | MIAMI | FL | 33152 | E |
| CII26-0018 | FDS-1 | N | BETANCOURT &amp; SONS COFFEE | 1143 SW 11 AVE | MIAMI | FL | 33130 | PIERRE ROTH | 3055559244 | 1143 SW 11 AVE | MIAMI | FL | 33130 | S |
| CII26-0019 | FDS-1 | N | DOLPHIN STEAKHOUSE | 1472 SW 1 AVE | MIAMI | FL | 33130 | PATRICIA MENDEZ | 7865552816 | 1472 SW 1 AVE | MIAMI | FL | 33130 | S |
| CII26-0020 | FDS-1 | N | NARANJA RESTAURANT | 1422 BRICKELL AVE | MIAMI | FL | 33131 | SERGIO PINO | 3055556320 | PO BOX 46593 | MIAMI | FL | 33155 | S |
| CII26-0021 | FDS-1 | N | MANGROVE TACOS #7 | 192 NE 18 ST | MIAMI | FL | 33132 | YOLANDA HERRERA | 3055556968 | 192 NE 18 ST | MIAMI | FL | 33132 | S |
| CII26-0022 | FDS-1 | N | TORRES TACOS | 484 NE 14 ST | MIAMI | FL | 33132 | ANA LOPEZ | 3055556189 | 484 NE 14 ST | MIAMI | FL | 33132 | E |
| CII26-0023 | FDS-1 | N | TAMIAMI STEAKHOUSE #4 LLC | 1956 SW 22 ST | MIAMI | FL | 33133 | ROBERT RODRIGUEZ | 3055557036 | 1956 SW 22 ST | MIAMI | FL | 33133 | E |
| CII26-0024 | FDS-1 | N | SAN LAZARO LOUNGE | 4018 SW 57 AVE | CORAL GABLES | FL | 33134 | RAFAEL TORRES | 3055556542 | 4018 SW 57 AVE | CORAL GABLES | FL | 33134 | S |
| CII26-0025 | FDS-1 | N | TRADEWINDS NORTH CAFETERIA LLC | 4337 SW 19 ST | CORAL GABLES | FL | 33134 | TANYA ROSS |   | PO BOX 75862 | MIAMI | FL | 33145 | E |
| CII26-0026 | FDS-1 | N | SUNSET STEAKHOUSE | 2838 SW 2 ST | MIAMI | FL | 33135 | ELENA MEDINA | 7865554589 | 2838 SW 2 ST | MIAMI | FL | 33135 | E |
| CII26-0027 | FDS-1 | N | CALVO BROS CAFETERIA INC | 330 NE 62 ST | MIAMI | FL | 33137 | MIGUEL SMITH | 7865556475 | PO BOX 80723 | MIAMI | FL | 33145 | S |
| CII26-0028 | FDS-1 | N | MANGROVE TACOS | 6877 NE 3 AVE | MIAMI | FL | 33138 | MARIA SALAZAR | 3055556944 | 6877 NE 3 AVE | MIAMI | FL | 33138 | S |
| CII26-0029 | FDS-1 | N | BETANCOURT BROS SUSHI | 1749 WEST AVE | MIAMI BEACH | FL | 33139 | LUIS VALDES |   | 1749 WEST AVE | MIAMI BEACH | FL | 33139 | S |
| CII26-0030 | FDS-1 | N | COCOPLUM BEACH SUSHI | 453 WASHINGTON AVE | MIAMI BEACH | FL | 33139 |   | 3055554466 | 453 WASHINGTON AVE | MIAMI BEACH | FL | 33139 | E |
| CII26-0031 | FDS-1 | N | SOUTHERN CROSS RESTAURANT | 744 LINCOLN RD | MIAMI BEACH | FL | 33139 | SERGIO ROJAS | 3055558455 | PO BOX 49379 | MIAMI | FL | 33145 | S |
| CII26-0032 | FDS-1 | N | BLUE HERON TRATTORIA | 3465 COLLINS AVE | MIAMI BEACH | FL | 33140 | PIERRE COHEN | 6455554418 | 435 PEACHTREE ST STE 2183 | DALLAS | TX | 75214 | E |
| CII26-0033 | FDS-1 | N | SOUTHERN CROSS STEAKHOUSE INC | 634 41 ST | MIAMI BEACH | FL | 33140 | LOURDES CABRERA | 7865552279 | 634 41 ST | MIAMI BEACH | FL | 33140 | S |
| CII26-0034 | FDS-1 | N | CALVO TACOS | 2828 NW 33 AVE | MIAMI | FL | 33142 | ANDRE LOUIS | 3055558489 | 2828 NW 33 AVE | MIAMI | FL | 33142 | E |
| CII26-0035 | FDS-1 | N | EL FARO GRILL | 2212 NW 50 ST | MIAMI | FL | 33142 | OSCAR VALDES | 7865555272 | 2212 NW 50 ST | MIAMI | FL | 33142 | S |
| CII26-0036 | FDS-1 | N | LAMAR LOUNGE | 2455 NW 27 AVE | MIAMI | FL | 33142 | MARIE SUAREZ | 3055553335 | 2455 NW 27 AVE | MIAMI | FL | 33142 | S |
| CII26-0037 | FDS-1 | N | BAPTISTE &amp; SONS CAFE LLC | 7710 SW 57 AVE | SOUTH MIAMI | FL | 33143 |   | 3055554321 | 7275 MARKET ST STE 573 | BOSTON | MA | 02108 | E |
| CII26-0038 | FDS-1 | N | BRAVO BROS GRILL | 847 SW 73 AVE | MIAMI | FL | 33144 | YOLANDA SALAZAR |   | 847 SW 73 AVE | MIAMI | FL | 33144 | S |
| CII26-0039 | FDS-1 | N | FRANGIPANI BISTRO LLC | 3326 NW 76 ST | MIAMI | FL | 33147 |   | 7865550902 | 3326 NW 76 ST | MIAMI | FL | 33147 | E |
| CII26-0040 | FDS-1 | N | GRANADA SUSHI | 10074 NW 32 AVE | MIAMI | FL | 33147 | PEDRO CASTRO | 3055550848 | 10074 NW 32 AVE | MIAMI | FL | 33147 | E |
| CII26-0041 | FDS-1 | N | GREENE COFFEE | 7060 SW 49 ST | MIAMI | FL | 33155 | STEVEN LOUIS | 3055552136 | 7060 SW 49 ST | MIAMI | FL | 33155 | E |
| CII26-0042 | FDS-1 | N | IXORA CAFE | 6646 SW 51 ST | MIAMI | FL | 33155 | DAVID VEGA | 7865556164 | PO BOX 4236 | MIAMI | FL | 33155 | E |
| CII26-0043 | FDS-1 | N | MIRAMAR TRATTORIA | 10987 SW 67 AVE | PINECREST | FL | 33156 | TERESA VALDES | 3055557013 | 10987 SW 67 AVE | PINECREST | FL | 33156 | S |
| CII26-0044 | FDS-1 | N | TARPON CAFETERIA | 7628 SW 110 ST | PINECREST | FL | 33156 | CLAUDIA FERNANDEZ | 3055551242 | 3023 SW 22 ST | MIAMI | FL | 33133 | E |
| CII26-0045 | FDS-1 | N | SUNSET CAFETERIA | 16134 SW 87 AVE | PALMETTO BAY | FL | 33157 | ANDRE CASTRO | 3055550027 | 8578 PEACHTREE ST STE 1295 | BOSTON | MA | 02108 | E |
| CII26-0046 | FDS-1 | N | PALM GRILL #5 LLC | 3310 NE 174 ST | NORTH MIAMI BEACH | FL | 33160 | JORGE MENDEZ | 3055550985 | 847 NE 168 ST | NORTH MIAMI BEACH | FL | 33162 | E |
| CII26-0047 | FDS-1 | N | VEGA COFFEE | 16279 NE 22 AVE | NORTH MIAMI BEACH | FL | 33160 |   | 3055557165 | 2383 PEACHTREE ST STE 2351 | DALLAS | TX | 75236 | S |
| CII26-0048 | FDS-1 | N | MARTINEZ SANDWICH SHOP LLC | 11824 NE 6 AVE | NORTH MIAMI | FL | 33161 | TERESA ACOSTA |   | 16338 NE 10 AVE | NORTH MIAMI BEACH | FL | 33162 | E |
| CII26-0049 | FDS-1 | N | REDLAND GRILL #4 | 1131 NE 162 ST | NORTH MIAMI BEACH | FL | 33162 |   | 6455557002 | 1131 NE 162 ST | NORTH MIAMI BEACH | FL | 33162 | S |
| CII26-0050 | FDS-1 | N | PELICAN GARDENS SUSHI | 4830 SW 110 AVE | MIAMI | FL | 33165 | RAFAEL PINO | 7865558548 | 4830 SW 110 AVE | MIAMI | FL | 33165 | S |
| CII26-0051 | FDS-1 | N | COHEN &amp; SONS ICE CREAM | 9555 NW 80 AVE | MEDLEY | FL | 33166 | PEDRO QUINTANA | 3055553181 | 9555 NW 80 AVE | MEDLEY | FL | 33166 | E |
| CII26-0052 | FDS-1 | N | SEAGRAPE CHICKEN | 9654 NW 87 AVE | MEDLEY | FL | 33166 | CARLOS GREENE | 7865559618 | 9654 NW 87 AVE | MEDLEY | FL | 33166 | E |
| CII26-0053 | FDS-1 | N | SMITH BROS ICE CREAM | 7946 NW 80 ST | MEDLEY | FL | 33166 | RAFAEL SUAREZ | 7865559560 | 7946 NW 80 ST | MEDLEY | FL | 33166 | S |
| CII26-0054 | FDS-1 | N | MILLER BROS RESTAURANT | 19407 NW 18 AVE | MIAMI GARDENS | FL | 33169 |   | 6455556280 | 19407 NW 18 AVE | MIAMI GARDENS | FL | 33169 | E |
| CII26-0055 | FDS-1 | N | PUIG SEAFOOD LLC | 1836 NW 172 ST | MIAMI GARDENS | FL | 33169 | SERGIO ACOSTA | 3055555794 | 1745 ALTON RD | MIAMI BEACH | FL | 33139 | E |
| CII26-0056 | FDS-1 | N | LA RAMPA TACOS | 944 NW 106 AVE | DORAL | FL | 33172 |   | 3055556722 | 3381 CORPORATE BLVD STE 1212 | ATLANTA | GA | 30321 | H |
| CII26-0057 | FDS-1 | N | MENDEZ CAFETERIA #2 LLC | 888 NW 101 AVE | DORAL | FL | 33172 |   | 7865557530 | 6950 LAKE AVE STE 1801 | BOSTON | MA | 02124 | E |
| CII26-0058 | FDS-1 | N | LITTLE RIVER TRATTORIA | 10074 SW 103 AVE | MIAMI | FL | 33176 | RAFAEL GREENE | 3055555322 | 10074 SW 103 AVE | MIAMI | FL | 33176 | E |
| CII26-0059 | FDS-1 | N | PELICAN BURGERS #7 LLC | 6234 NW 90 AVE | DORAL | FL | 33178 |   | 6455559190 | PO BOX 31387 | MIAMI | FL | 33155 | S |

… (1,339 more rows in the original file)
