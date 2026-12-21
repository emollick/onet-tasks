# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-07\_exposure\_file\_procedure.docx

[Open the file](inputs/CR-07_exposure_file_procedure.docx) · Word document, 38 KB

**Harrisburg Coffee Merchants, LP**

**CR-07 Month-end Counterparty Exposure File**

Credit & Market Risk. Owner: Graciela Foster, Director of Risk. Revision 4, effective 1 September 2025.

#### 1. Scope

The file carries one line for every external counterparty in the master, including those with nothing outstanding. The affiliate HCM Warehouse & Logistics and the sundry account C-9000 (sample sales) are left out and appear only as reconciling items. Futures broker and bank balances are reported by Treasury.

The as-of date is the last business day of the month. Every figure is taken at close on that date.

#### 2. Sources

| Data                                                                   | Source                                               | Owner                  |
|------------------------------------------------------------------------|------------------------------------------------------|------------------------|
| Names, codes, groups, netting status, limits                           | ERP extract: CP_MASTER, CP_GROUPS                    | Risk                   |
| Receivables, releases not invoiced, supplier advances, ledger balances | ERP extract: AR_OPEN, REL_NOT_INV, SUPP_ADV, GL_CTRL | Accounting (S. Jordan) |
| Open physical contracts                                                | CTRM export                                          | Trading (J. Cruz)      |
| Futures settlements and differentials                                  | Tremont Softs closing sheet                          | External               |
| Insured buyer limits                                                   | Corvane schedule of approved buyer limits            | External, via F. Perez |
| Letters of credit, deposits, guarantees                                | Collateral register                                  | Treasury (F. Vasquez)  |
| Credit scores and alerts                                               | Northfield portfolio monitor                         | External               |

#### 3. Measurement

**Receivables.** Open amounts are aged by days past due: not due, 1-30, 31-60, 61-90 and over 90. Credit memos and unapplied cash are shown in their own column and reduce the customer's balance. If the net balance is a credit it counts as zero in gross exposure and is not set against any other component.

**Released not invoiced and supplier advances.** Taken at the ledger value outstanding.

**Contract replacement value.** Calculated contract by contract on open (undelivered) bags. Market price is the settlement for the contract's terminal month plus the current differential for the grade on the contract's own basis (FOB or EXD HOU). Outright contracts are valued at the contract price. On price-to-be-fixed contracts, fixed bags are valued at the average fix level plus the contract differential; unfixed bags carry only the difference between the contract and market differentials. A sale gains value for us when the contract price is above market, a purchase when it is below. Use 2.20462 lb per kg. No discounting.

**Netting.** Where the master shows close-out netting, exposure is the net of all the counterparty's contract values, with a floor of zero. Where it does not, exposure is the sum of the positive contract values only. Contracts are never netted between members of a group.

**Gross exposure.** Net receivables (not below zero) + released not invoiced + supplier advances + contract replacement exposure.

**Insurance.** The insurable balance is open coffee invoices plus released not invoiced, less credit memos and unapplied cash, and excludes anything the policy does not cover. The insured amount follows the insurer's schedule and its notes. Invoices in dispute stay in the insurable balance until the insurer rules on them. The policy first loss is not applied in this file.

**Collateral.** Standby letters of credit, bank advance payment guarantees and cash deposits count at face value if in force on the as-of date, and only up to the exposure left after insurance. Parent and personal guarantees, crop pledges and liens are on the register for information and are given no value.

**Net exposure and limits.** Net exposure is gross exposure less insured amount less collateral applied. It is compared with the limit for the counterparty, or for the group where a group limit applies. Status is OVER LIMIT above 100%, WATCH from 90% to 100%, otherwise Within.

#### 4. Exceptions tab

List every instance of the following, with its source and who should follow it up:

- an obligor at OVER LIMIT or WATCH

- a receivable more than 60 days past due, or a supplier advance past its liquidation date

- countable collateral that has expired while still on the register as held, or that expires within 60 days

- no external credit report, or a latest report more than 12 months old

- a limit review date that has passed

- a change in insurer cover effective since the last file

- a legal or insolvency alert from the bureau

- a contract with bags still open more than 30 days after its shipment period ended

- anything that will not match or reconcile

#### 5. Tie-out and issue

Receivables tie to GL 1200 plus 1205, releases to 1215, advances to 1310, and open bags to the CTRM totals, purchases and sales separately. Differences are explained on the Reconciliation tab. Tabs and columns follow the previous month's issued file so that the two can be compared line by line.

## CTRM\_open\_contracts\_2026-02-27.csv

[Open the file](inputs/CTRM_open_contracts_2026-02-27.csv) · CSV table, 19 KB

| contract\_no | trade\_date | side | cp\_code | cp\_name | grade\_code | grade\_desc | bag\_kg | bags\_contract | bags\_delivered | bags\_open | price\_type | terminal | term\_month | outright\_price | differential |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S25-0263 | 2025-07-08 | S | KESTVANE | KESTREL &amp; VANE | ETH-SID4 | Ethiopia Sidama natural gr 4 | 60 | 640 | 320 | 320 | OUTRIGHT | KC | May-26 | 326.50 |   |
| S25-0265 | 2025-07-14 | S | HALVORS | HALVORSEN | COL-EXC | Colombia Excelso EP | 70 | 1925 | 1650 | 275 | OUTRIGHT | KC | May-26 | 330.25 |   |
| S25-0268 | 2025-07-14 | S | TIDEWTR | TIDEWATER GREEN | COL-EXC | Colombia Excelso EP | 70 | 550 | 275 | 275 | OUTRIGHT | KC | May-26 | 331.75 |   |
| S25-0278 | 2025-07-17 | S | RIVRBND | RIVERBEND CB | PER-MCM | Peru HB MCM EP | 69 | 1100 | 825 | 275 | OUTRIGHT | KC | May-26 | 327.75 |   |
| P25-0171 | 2025-07-21 | P | NILECRST | NILE CREST | UGA-S15 | Uganda robusta scr 15 | 60 | 1920 | 1280 | 640 | PTBF | RC | May-26 |   | 40.00 |
| S25-0283 | 2025-07-22 | S | BLUESTEM | BLUESTEM COOP | PER-FTO | Peru FT/Organic MCM | 69 | 825 | 550 | 275 | PTBF | KC | May-26 |   | 58.50 |
| S25-0287 | 2025-07-28 | S | DELTACRN | DELTA CROWN | HND-HG | Honduras HG EP | 69 | 825 | 550 | 275 | PTBF | KC | May-26 |   | 26.50 |
| S25-0290 | 2025-07-28 | S | THREEFK | THREE FORKS | PER-FTO | Peru FT/Organic MCM | 69 | 550 | 275 | 275 | OUTRIGHT | KC | May-26 | 368.00 |   |
| S25-0295 | 2025-08-07 | S | TIDEWTR | TIDEWATER GREEN | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 640 | 320 | 320 | OUTRIGHT | KC | May-26 | 337.50 |   |
| S25-0298 | 2025-08-11 | S | MERRIMAC | MERRIMAC FOODSVC | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 2240 | 1920 | 320 | PTBF | KC | May-26 |   | 11.00 |
| P25-0176 | 2025-08-11 | P | VALEIPE | VALE DO IPÊ | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 1280 | 640 | 640 | OUTRIGHT | KC | May-26 | 316.25 |   |
| S25-0304 | 2025-08-14 | S | LARKSPUR | LARKSPUR | HND-HG | Honduras HG EP | 69 | 825 | 550 | 275 | OUTRIGHT | KC | May-26 | 362.25 |   |
| S25-0311 | 2025-08-18 | S | GULFLANT | GULF LANTERN | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 640 | 320 | 320 | OUTRIGHT | KC | May-26 | 350.25 |   |
| S25-0312 | 2025-08-21 | S | REDGATE | RED GATE | GTM-SHB | Guatemala SHB EP | 69 | 825 | 550 | 275 | OUTRIGHT | KC | May-26 | 397.00 |   |
| S25-0317 | 2025-08-27 | S | OLDMILL | OLD MILL PL | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 1920 | 1280 | 640 | OUTRIGHT | KC | May-26 | 362.00 |   |
| S25-0323 | 2025-09-02 | S | KESTVANE | KESTREL &amp; VANE | SUM-MAN | Sumatra Mandheling gr 1 DP | 60 | 960 | 320 | 640 | OUTRIGHT | KC | May-26 | 470.25 |   |
| S25-0324 | 2025-09-02 | S | CALLINST | CALLOWAY INSTANT | VNM-G2 | Vietnam robusta gr 2 5% BB | 60 | 2560 | 2240 | 320 | PTBF | RC | May-26 |   | 240.00 |
| P25-0194 | 2025-09-05 | P | VALLESC | VALLE ESCONDIDO | PER-FTO | Peru FT/Organic MCM | 69 | 550 | 275 | 275 | PTBF | KC | May-26 |   | 40.50 |
| S25-0326 | 2025-09-08 | S | REDGATE | RED GATE | ETH-SID4 | Ethiopia Sidama natural gr 4 | 60 | 960 | 320 | 640 | OUTRIGHT | KC | May-26 | 414.25 |   |
| P25-0197 | 2025-09-10 | P | ALTOCAN | ALTO CAÑÓN | COL-EXC | Colombia Excelso EP | 70 | 825 | 275 | 550 | PTBF | KC | May-26 |   | 21.50 |
| S25-0329 | 2025-09-11 | S | BRAZTBL | BRAZOS TABLE | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 2240 | 320 | 1920 | PTBF | KC | May-26 |   | 10.50 |
| S25-0332 | 2025-09-12 | S | OLDMILL | OLD MILL PL | VNM-G2 | Vietnam robusta gr 2 5% BB | 60 | 1600 | 320 | 1280 | PTBF | RC | May-26 |   | 230.00 |
| P25-0199 | 2025-09-12 | P | VALLESC | VALLE ESCONDIDO | PER-FTO | Peru FT/Organic MCM | 69 | 825 | 550 | 275 | OUTRIGHT | KC | May-26 | 420.25 |   |
| S25-0333 | 2025-09-15 | S | MERRIMAC | MERRIMAC FOODSVC | COL-EXC | Colombia Excelso EP | 70 | 1100 | 550 | 550 | PTBF | KC | May-26 |   | 43.50 |
| S25-0334 | 2025-09-17 | S | THREEFK | THREE FORKS | SUM-MAN | Sumatra Mandheling gr 1 DP | 60 | 320 | 0 | 320 | OUTRIGHT | KC | May-26 | 494.50 |   |
| S25-0337 | 2025-09-19 | S | PRWIND | PRAIRIE WIND | COL-EXC | Colombia Excelso EP | 70 | 1375 | 1100 | 275 | PTBF | KC | May-26 |   | 45.00 |
| S25-0338 | 2025-09-22 | S | BRAZTBL | BRAZOS TABLE | COL-EXC | Colombia Excelso EP | 70 | 1650 | 1100 | 550 | OUTRIGHT | KC | May-26 | 428.00 |   |
| S25-0342 | 2025-09-25 | S | SANDHILL | SANDHILL | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 320 | 0 | 320 | OUTRIGHT | KC | May-26 | 397.00 |   |
| P25-0202 | 2025-09-25 | P | BOACOLH | BOA COLHEITA | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 1920 | 320 | 1600 | OUTRIGHT | KC | May-26 | 378.50 |   |
| P25-0204 | 2025-09-25 | P | NORTVERD | NORTE VERDE | PER-FTO | Peru FT/Organic MCM | 69 | 1100 | 825 | 275 | OUTRIGHT | KC | May-26 | 434.50 |   |
| S25-0349 | 2025-09-29 | S | RIVRBND | RIVERBEND CB | PER-MCM | Peru HB MCM EP | 69 | 825 | 275 | 550 | PTBF | KC | May-26 |   | 33.00 |
| P25-0207 | 2025-09-29 | P | STELMOHN | SAN TELMO HN | HND-HG | Honduras HG EP | 69 | 1375 | 550 | 825 | PTBF | KC | May-26 |   | 14.00 |
| S25-0350 | 2025-10-03 | S | THREEFK | THREE FORKS | GTM-SHB | Guatemala SHB EP | 69 | 550 | 0 | 550 | OUTRIGHT | KC | May-26 | 437.00 |   |
| S25-0351 | 2025-10-06 | S | GULFLANT | GULF LANTERN | COL-EXC | Colombia Excelso EP | 70 | 825 | 275 | 550 | PTBF | KC | May-26 |   | 40.50 |
| P25-0214 | 2025-10-06 | P | TANPHUOC | TAN PHUOC LOC | VNM-G2 | Vietnam robusta gr 2 5% BB | 60 | 2880 | 2560 | 320 | OUTRIGHT | RC | May-26 | 4485.00 |   |
| P25-0215 | 2025-10-06 | P | TANPHUOC | TAN PHUOC LOC | VNM-G2 | Vietnam robusta gr 2 5% BB | 60 | 3200 | 1600 | 1600 | OUTRIGHT | RC | May-26 | 4430.00 |   |
| S25-0354 | 2025-10-13 | S | WEXFORD | WEXFORD | VNM-G2 | Vietnam robusta gr 2 5% BB | 60 | 1920 | 320 | 1600 | OUTRIGHT | RC | May-26 | 4805.00 |   |
| P25-0219 | 2025-10-13 | P | ABAYHIGH | ABAY HIGHLANDS | ETH-SID4 | Ethiopia Sidama natural gr 4 | 60 | 960 | 320 | 640 | OUTRIGHT | KC | May-26 | 418.50 |   |
| S25-0357 | 2025-10-14 | S | COPRKET | COPPER KETTLE | GTM-SHB | Guatemala SHB EP | 69 | 550 | 0 | 550 | OUTRIGHT | KC | May-26 | 435.50 |   |
| P25-0220 | 2025-10-15 | P | GAYOLEST | GAYO LESTARI | SUM-MAN | Sumatra Mandheling gr 1 DP | 60 | 640 | 0 | 640 | PTBF | KC | May-26 |   | 80.50 |
| S25-0359 | 2025-10-16 | S | GULFLANT | GULF LANTERN | COL-EXC | Colombia Excelso EP | 70 | 1100 | 275 | 825 | OUTRIGHT | KC | May-26 | 437.50 |   |
| S25-0363 | 2025-10-20 | S | COPRKET | COPPER KETTLE | COL-SUP | Colombia Supremo scr 17/18 | 70 | 825 | 0 | 825 | OUTRIGHT | KC | May-26 | 437.25 |   |
| S25-0366 | 2025-10-20 | S | CALLINST | CALLOWAY INSTANT | VNM-G2 | Vietnam robusta gr 2 5% BB | 60 | 1920 | 1280 | 640 | PTBF | RC | May-26 |   | 250.00 |
| P25-0221 | 2025-10-20 | P | STELMOHN | SAN TELMO HN | HND-HG | Honduras HG EP | 69 | 1100 | 275 | 825 | OUTRIGHT | KC | May-26 | 401.25 |   |
| S25-0368 | 2025-10-21 | S | PRWIND | PRAIRIE WIND | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 2240 | 1600 | 640 | PTBF | KC | May-26 |   | 11.00 |
| S25-0369 | 2025-10-24 | S | HALVORS | HALVORSEN | GTM-SHB | Guatemala SHB EP | 69 | 1925 | 0 | 1925 | PTBF | KC | May-26 |   | 45.00 |
| P25-0228 | 2025-10-24 | P | STARUFIN | SANTA RUFINA | MEX-PW | Mexico HG EP prime washed | 69 | 550 | 275 | 275 | PTBF | KC | May-26 |   | 16.00 |
| S25-0370 | 2025-10-30 | S | GULFLANT | GULF LANTERN | PER-MCM | Peru HB MCM EP | 69 | 1100 | 0 | 1100 | PTBF | KC | May-26 |   | 29.00 |
| S25-0373 | 2025-11-03 | S | MERRIMAC | MERRIMAC FOODSVC | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 960 | 320 | 640 | OUTRIGHT | KC | May-26 | 396.00 |   |
| S25-0376 | 2025-11-03 | S | BLUESTEM | BLUESTEM COOP | NIC-SHG | Nicaragua SHG EP | 69 | 825 | 0 | 825 | OUTRIGHT | KC | May-26 | 420.75 |   |
| S25-0377 | 2025-11-03 | S | PRWIND | PRAIRIE WIND | COL-EXC | Colombia Excelso EP | 70 | 1375 | 825 | 550 | PTBF | KC | May-26 |   | 38.50 |
| S25-0381 | 2025-11-06 | S | WEXFORD | WEXFORD | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 1280 | 0 | 1280 | OUTRIGHT | KC | May-26 | 385.00 |   |
| S25-0384 | 2025-11-07 | S | MERRIMAC | MERRIMAC FOODSVC | GTM-SHB | Guatemala SHB EP | 69 | 1375 | 0 | 1375 | PTBF | KC | May-26 |   | 44.50 |
| S25-0385 | 2025-11-10 | S | OLDMILL | OLD MILL PL | HND-HG | Honduras HG EP | 69 | 825 | 275 | 550 | PTBF | KC | May-26 |   | 30.00 |
| P25-0230 | 2025-11-10 | P | BOACOLH | BOA COLHEITA | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 1920 | 0 | 1920 | OUTRIGHT | KC | May-26 | 363.75 |   |
| P25-0231 | 2025-11-11 | P | ALTOCAN | ALTO CAÑÓN | COL-EXC | Colombia Excelso EP | 70 | 825 | 0 | 825 | PTBF | KC | May-26 |   | 14.50 |
| P25-0235 | 2025-11-13 | P | BOACOLH | BOA COLHEITA | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 3200 | 0 | 3200 | PTBF | KC | May-26 |   | -10.50 |
| S25-0388 | 2025-11-14 | S | PRWIND | PRAIRIE WIND | BRA-1718 | Brazil NY 2/3 scr 17/18 SS FC | 60 | 1280 | 960 | 320 | OUTRIGHT | KC | May-26 | 395.50 |   |
| P25-0236 | 2025-11-14 | P | SERRAZUL | SERRANO AZUL | COL-EXC | Colombia Excelso EP | 70 | 825 | 275 | 550 | PTBF | KC | May-26 |   | 24.00 |

… (50 more rows and more columns in the original file)

## Collateral\_register\_2026-02.xlsx

[Open the file](inputs/Collateral_register_2026-02.xlsx) · Excel workbook, 7 KB

**Sheet: Register**

| Collateral and guarantee register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Treasury Operations - F. Vasquez - reviewed 02/27/2026 |   |   |   |   |   |   |   |   |   |
| Amounts in USD. Originals in the Sabine State Bank vault except COL-034. |   |   |   |   |   |   |   |   |   |
| Ref | Counterparty | CP ID | Instrument | Issuer / obligor | Amount | Issued | Expiry | Status | Remarks |
| COL-017 | Riverbend CB | CP0124 | UCC-1 (equipment, 2nd lien) | Riverbend Cold Brew Company | 300000 | 2025-03-03 | 2030-03-03 | Held |   |
| COL-019 | Copper Kettle | CP0115 | Standby L/C | Front Range Commercial Bank | 250000 | 2025-02-18 | 2026-02-15 | Held | Renewal asked for 01/22; no amendment recd |
| COL-022 | Brazos Table | CP0101 | Parent guarantee | Brazos Table Brands, Inc. | 3000000 | 2024-06-03 |   | Held | Covers all G01 subsidiaries |
| COL-024 | Merrimac Foodsvc | CP0106 | Standby L/C | Mid-South Trust Bank | 500000 | 2025-04-14 | 2026-04-10 | Held | Renewal not yet requested |
| COL-027 | Wexford | CP0131 | Parent guarantee | Wexford Holdings plc | 2000000 | 2025-05-12 | 2027-05-12 | Held |   |
| COL-029 | Northgate Vending | CP0118 | Standby L/C | Gateway Merchants Bank | 150000 | 2025-01-31 | 2026-01-31 | Released | Returned to issuer 02/03/26, not renewed |
| COL-031 | Calloway Instant | CP0122 | Standby L/C | Sabine State Bank, N.A. | 1000000 | 2025-09-02 | 2026-12-31 | Held | Draw on sight; auto-extends |
| COL-033 | Nile Crest | CP0214 | Advance payment guarantee (bank) | Equatorial Bank Uganda Ltd., confirmed Sabine State Bank | 300000 | 2026-01-20 | 2026-04-30 | Held | Secures AD0429 |
| COL-034 | Boa Colheita | CP0203 | CPR (crop pledge) | Boa Colheita Exportação de Café Ltda. | 400000 | 2025-12-15 | 2026-09-30 | Held | Registered B3; secures AD0421 |
| COL-035 | Three Forks | CP0113 | Cash deposit | Held in HCM deposit acct 2310 | 100000 | 2025-11-06 |   | Held |   |
| COL-036 | Vale do Ipê | CP0204 | Advance payment guarantee (bank) | Banco Litoral Paulista S.A. | 350000 | 2026-01-06 | 2026-06-30 | Held | Secures AD0424 |
| COL-037 | Kestrel &amp; Vane | CP0116 | Personal guarantee | R. Vane / T. Kestrel | 500000 | 2026-01-29 |   | Held | Unlimited in time |

## Corvane\_buyer\_limit\_schedule\_2026-02-27.pdf

[Open the file](inputs/Corvane_buyer_limit_schedule_2026-02-27.pdf) · PDF, 5 KB

```
Corvane Trade Credit Insurance Company   Policy TCP-0048217   Schedule run 27 Feb 2026
Page 1
Schedule of Approved Buyer Limits
Corvane Trade Credit Insurance Company
Policyholder
Policy no.
Policy period
Insured percentage
Currency
Harrisburg Coffee Merchants, LP
TCP-0048217
1 Jul 2025 to 30 Jun 2026
90%
USD
Buyer ID
Buyer
Limit USD
Status
Effective
Remarks
US8583652
AMHERST STREET COFFEE INC
0
Pending
20 Feb 2026
Application 200,000
received 20 Feb 2026
US3842298
BLUESTEM ROASTING COOPERATIVE
200,000
Approved
01 Jul 2025
US8767974
BRAZOS TABLE COFFEE LLC
1,000,000
Approved
01 Jul 2025
US3636659
CALLOWAY INSTANT PRODUCTS LP
1,500,000
Approved
11 Aug 2025
US5481771
CEDAR ROW BEVERAGE SERVICES INC
0
Declined
01 Jul 2025
Declined - no financial
statements supplied
US6603992
COPPER KETTLE ROASTING CO LLC
500,000
Approved
01 Jul 2025
US4122994
DELTA CROWN ROASTING COMPANY LLC
500,000
Approved
15 Sep 2025
US9435283
GULF LANTERN COFFEE ROASTERS INC
750,000
Approved
20 Oct 2025
US2355844
HALVORSEN COFFEE CO
1,250,000
Approved
02 Feb 2026
Increase approved (prev.
750,000)
US1686117
KESTREL & VANE COFFEE LLC
0
Withdrawn
09 Feb 2026
See note 3. Limit in force to
8 Feb 2026: 600,000
US1861242
LARKSPUR COFFEE HOLDINGS LLC
400,000
Approved
01 Jul 2025
US3324305
MERRIMAC FOODSERVICE COFFEE CO
1,250,000
Approved
01 Jul 2025
US7358893
NORTHGATE VENDING & COFFEE SVCS
INC
500,000
Approved
01 Jul 2025
US7263134
OLD MILL PRIVATE LABEL ROASTING LLC
1,000,000
Approved
01 Jul 2025
US6676160
PINEWOOD COFFEE COMPANY
250,000
Approved
01 Jul 2025
US8089828
PRAIRIE WIND GROCERS INC
1,500,000
Approved
01 Jul 2025
US1107962
RED GATE ROASTERS LLC
400,000
Approved
01 Jul 2025
US4993182
RIVERBEND COLD BREW COMPANY
750,000
Approved
01 Jul 2025
US3825752
SANDHILL COFFEE LLC
150,000
Approved
01 Jul 2025
US8779956
THREE FORKS COFFEE WORKS INC
300,000
Approved
01 Jul 2025
US2861390
TIDEWATER GREEN COFFEE TRADING LLC
750,000
Approved
01 Jul 2025
Notes
1. Limits apply to the named buyer only. The policy carries no discretionary limit for buyers not listed. Pending applications give no
cover until approved.
2. Cover attaches to coffee sold and released to the buyer, invoiced or not. Undelivered contract balances, washout settlements,
storage, carry and interest charges are outside the policy.
3. Where a limit is withdrawn, releases made before the effective date stay covered up to the limit in force at the time of release.
Releases made on or after the effective date have no cover.
4. The insured percentage applies to the lower of the covered balance and the buyer limit.
5. An aggregate first loss of USD 75,000 applies per policy year. It is not allocated to individual buyers.
6. The policyholder must report any buyer invoice more than 60 days past due within 10 days of month-end.
```

## ERP\_extract\_2026-02-27.xlsx

[Open the file](inputs/ERP_extract_2026-02-27.xlsx) · Excel workbook, 25 KB

**Sheet: CP\_MASTER**

| Counterparty master - active records |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run 02/28/2026 06:12  User SHJORDAN  Company 010 Harrisburg Coffee Merchants, LP  Balances at 02/27/2026 close |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CP ID | Legal name | Short name | Type | City | Country | CTRM code | ERP cust no | ERP vendor no | Group | Agreement | Close-out netting | Terms | Limit USD | Limit approved | Next review |
| CP0101 | Brazos Table Coffee LLC | Brazos Table | Roaster | Waco, TX | US | BRAZTBL | C-1014 |   | G01 | GCA contract + netting addendum | Y | Net 30 |   |   |   |
| CP0102 | Old Mill Private Label Roasting LLC | Old Mill PL | Roaster | Tulsa, OK | US | OLDMILL | C-1015 |   | G01 | GCA contract + netting addendum | Y | Net 30 |   |   |   |
| CP0103 | Cedar Row Beverage Services, Inc. | Cedar Row | Roaster | San Antonio, TX | US | CEDROW | C-1021 |   | G01 | GCA contract, no netting addendum | N | Net 45 |   |   |   |
| CP0106 | Merrimac Foodservice Coffee Company | Merrimac Foodsvc | Roaster | Memphis, TN | US | MERRIMAC | C-1030 |   | G02 | GCA contract + netting addendum | Y | Net 45 |   |   |   |
| CP0107 | Delta Crown Roasting Company, LLC | Delta Crown | Roaster | New Orleans, LA | US | DELTACRN | C-1033 |   | G02 | GCA contract, no netting addendum | N | Net 30 |   |   |   |
| CP0110 | Red Gate Roasters LLC | Red Gate | Roaster | Austin, TX | US | REDGATE | C-1042 |   |   | GCA contract, no netting addendum | N | Net 30 | 400000 | 2025-06-12 | 2026-06-30 |
| CP0111 | Pinewood Coffee Company | Pinewood | Roaster | Shreveport, LA | US | PINEWOOD | C-1047 |   |   | GCA contract, no netting addendum | N | Net 30 | 400000 | 2025-09-18 | 2026-03-31 |
| CP0112 | Gulf Lantern Coffee Roasters, Inc. | Gulf Lantern | Roaster | Mobile, AL | US | GULFLANT | C-1048 |   |   | GCA contract + netting addendum | Y | Net 45 | 400000 | 2025-12-11 | 2026-12-31 |
| CP0113 | Three Forks Coffee Works, Inc. | Three Forks | Roaster | Dallas, TX | US | THREEFK | C-1052 |   |   | GCA contract, no netting addendum | N | Net 30 | 250000 | 2025-07-17 | 2026-07-31 |
| CP0114 | Halvorsen Coffee Co. | Halvorsen | Roaster | Minneapolis, MN | US | HALVORS | C-1055 |   |   | GCA contract + netting addendum | Y | Net 60 | 750000 | 2025-10-16 | 2026-10-31 |
| CP0115 | Copper Kettle Roasting Co., LLC | Copper Kettle | Roaster | Denver, CO | US | COPRKET | C-1058 |   |   | GCA contract, no netting addendum | N | Net 45 | 500000 | 2025-11-13 | 2026-05-31 |
| CP0116 | Kestrel &amp; Vane Coffee LLC | Kestrel &amp; Vane | Roaster | Kansas City, MO | US | KESTVANE | C-1061 |   |   | GCA contract, no netting addendum | N | Net 45 | 250000 | 2025-07-17 | 2026-07-31 |
| CP0117 | Mesa Alta Coffee Roasters, LLC | Mesa Alta | Roaster | Albuquerque, NM | US | MESALTA | C-1063 |   |   | GCA contract, no netting addendum | N | Net 30 | 200000 | 2025-05-22 | 2026-05-31 |
| CP0118 | Northgate Vending &amp; Coffee Services, Inc. | Northgate Vending | Roaster | St. Louis, MO | US | NGATEVND | C-1066 |   |   | GCA contract, no netting addendum | N | Net 30 | 250000 | 2025-10-16 | 2026-10-31 |
| CP0119 | Bluestem Roasting Cooperative | Bluestem Coop | Roaster | Wichita, KS | US | BLUESTEM | C-1069 |   |   | GCA contract, no netting addendum | N | Net 30 | 200000 | 2025-08-14 | 2026-08-31 |
| CP0120 | Amherst Street Coffee, Inc. | Amherst Street | Roaster | Houston, TX | US | AMHERST | C-1070 |   |   | GCA contract, no netting addendum | N | Net 30 | 200000 | 2025-05-22 | 2026-05-31 |
| CP0121 | Prairie Wind Grocers, Inc. | Prairie Wind | Roaster | Oklahoma City, OK | US | PRWIND | C-1074 |   |   | GCA contract + netting addendum | Y | Net 60 | 1000000 | 2025-12-11 | 2026-12-31 |
| CP0122 | Calloway Instant Products, LP | Calloway Instant | Roaster | Beaumont, TX | US | CALLINST | C-1077 |   |   | GCA contract + netting addendum | Y | Net 45 | 750000 | 2025-08-14 | 2026-08-31 |
| CP0123 | Sandhill Coffee LLC | Sandhill | Roaster | Midland, TX | US | SANDHILL | C-1080 |   |   | GCA contract, no netting addendum | N | Net 30 | 150000 | 2024-12-12 | 2025-12-31 |
| CP0124 | Riverbend Cold Brew Company | Riverbend CB | Roaster | Nashville, TN | US | RIVRBND | C-1083 |   |   | GCA contract, no netting addendum | N | Net 45 | 500000 | 2025-11-13 | 2026-05-31 |
| CP0125 | Larkspur Beverage Group, LLC | Larkspur | Roaster | Phoenix, AZ | US | LARKSPUR | C-1086 |   |   | GCA contract, no netting addendum | N | Net 30 | 500000 | 2025-12-11 | 2026-12-31 |
| CP0130 | Tidewater Green Coffee Trading LLC | Tidewater Green | Merchant | Norfolk, VA | US | TIDEWTR | C-1090 | V-2090 |   | GCA contract + netting addendum | Y | Net 30 | 500000 | 2025-10-16 | 2026-10-31 |
| CP0131 | Wexford Commodities (USA) Inc. | Wexford | Merchant | New York, NY | US | WEXFORD | C-1091 | V-2091 |   | GCA contract + netting addendum | Y | Net 30 | 1750000 | 2025-09-18 | 2026-09-30 |
| CP0201 | Exportadora Serrano Azul S.A.S. | Serrano Azul | Exporter | Armenia | CO | SERRAZUL |   | V-2014 |   | GCA contract, no netting addendum | N | CAD / per contract | 500000 | 2025-09-18 | 2026-09-30 |
| CP0202 | Cooperativa Regional Alto Cañón Ltda. | Alto Cañón | Exporter | Neiva | CO | ALTOCAN |   | V-2017 |   | GCA contract, no netting addendum | N | CAD / per contract | 500000 | 2025-05-22 | 2026-05-31 |
| CP0203 | Boa Colheita Exportação de Café Ltda. | Boa Colheita | Exporter | Varginha | BR | BOACOLH |   | V-2022 |   | GCA contract + netting addendum | Y | CAD / per contract | 1250000 | 2025-11-13 | 2026-11-30 |
| CP0204 | Comércio de Café Vale do Ipê S.A. | Vale do Ipê | Exporter | Santos | BR | VALEIPE |   | V-2023 |   | GCA contract, no netting addendum | N | CAD / per contract | 500000 | 2025-07-17 | 2026-07-31 |
| CP0205 | Santa Rufina Cafés Especiales S.A. de C.V. | Santa Rufina | Exporter | Xalapa | MX | STARUFIN |   | V-2028 |   | GCA contract, no netting addendum | N | CAD / per contract | 300000 | 2025-09-18 | 2026-09-30 |
| CP0206 | Norte Verde Export S.A.C. | Norte Verde | Exporter | Jaén | PE | NORTVERD |   | V-2031 |   | GCA contract, no netting addendum | N | CAD / per contract | 150000 | 2025-06-12 | 2026-06-30 |
| CP0207 | Cooperativa Agraria Valle Escondido | Valle Escondido | Exporter | Moyobamba | PE | VALLESC |   | V-2032 |   | GCA contract, no netting addendum | N | CAD / per contract | 100000 | 2025-06-12 | 2026-06-30 |
| CP0208 | San Telmo Comercio Exterior, S.A. | San Telmo GT | Exporter | Guatemala City | GT | STELMOGT |   | V-2036 | G03 | GCA contract, no netting addendum | N | CAD / per contract |   |   |   |
| CP0209 | San Telmo Honduras, S. de R.L. | San Telmo HN | Exporter | San Pedro Sula | HN | STELMOHN |   | V-2037 | G03 | GCA contract, no netting addendum | N | CAD / per contract |   |   |   |
| CP0210 | Beneficio Las Brumas, S.A. | Las Brumas | Exporter | Matagalpa | NI | LASBRUM |   | V-2040 |   | GCA contract, no netting addendum | N | CAD / per contract | 200000 | 2025-01-30 | 2026-01-31 |
| CP0211 | Tan Phuoc Loc Import-Export JSC | Tan Phuoc Loc | Exporter | Buon Ma Thuot | VN | TANPHUOC |   | V-2044 |   | GCA contract, no netting addendum | N | CAD / per contract | 250000 | 2025-12-11 | 2026-12-31 |
| CP0212 | PT Gayo Lestari Kopindo | Gayo Lestari | Exporter | Medan | ID | GAYOLEST |   | V-2047 |   | GCA contract, no netting addendum | N | CAD / per contract | 100000 | 2025-06-12 | 2026-06-30 |
| CP0213 | Abay Highlands Coffee Export PLC | Abay Highlands | Exporter | Addis Ababa | ET | ABAYHIGH |   | V-2050 |   | GCA contract, no netting addendum | N | CAD / per contract | 300000 | 2025-08-14 | 2026-08-31 |
| CP0214 | Nile Crest Commodities Ltd. | Nile Crest | Exporter | Kampala | UG | NILECRST |   | V-2053 |   | GCA contract, no netting addendum | N | CAD / per contract | 250000 | 2026-01-15 | 2027-01-31 |
| CP0900 | HCM Warehouse &amp; Logistics, LLC | HCM Warehouse | Affiliate | Houston, TX | US |   | C-9100 |   |   |   |   | Net 30 |   |   |   |

… (more columns in the original file)

**Sheet: CP\_GROUPS**

| Counterparty groups with a shared limit |   |   |   |   |
|---|---|---|---|---|
| Run 02/28/2026 06:12  User SHJORDAN  Company 010 Harrisburg Coffee Merchants, LP  Balances at 02/27/2026 close |   |   |   |   |
| Group | Group name | Limit USD | Limit approved | Next review |
| G01 | Brazos Table Brands, Inc. | 1500000 | 2025-09-18 | 2026-09-30 |
| G02 | Merrimac Foodservice Holdings, LLC | 500000 | 2025-08-14 | 2026-08-31 |
| G03 | Grupo Cafetalero San Telmo | 1000000 | 2025-10-16 | 2026-10-31 |

**Sheet: AR\_OPEN**

| A/R open items by customer |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run 02/28/2026 06:12  User SHJORDAN  Company 010 Harrisburg Coffee Merchants, LP  Balances at 02/27/2026 close |   |   |   |   |   |   |   |   |   |   |   |
| Doc types: IN coffee invoice  CM credit memo  UC unapplied cash  WO contract washout  SC storage/carry recharge  IC intercompany |   |   |   |   |   |   |   |   |   |   |   |
| Cust no | Customer | Type | Doc no | Doc date | Release date | Due date | Contract | Bags | Original USD | Open USD | Remark |
| C-1014 | Brazos Table | IN | IN41743 | 2026-01-30 | 2026-01-26 | 2026-03-01 | S25-0284 | 320 | 135452 | 135452 |   |
| C-1014 | Brazos Table | IN | IN41785 | 2026-02-04 | 2026-02-03 | 2026-03-06 | S25-0284 | 320 | 135452 | 135452 |   |
| C-1014 | Brazos Table | IN | IN41809 | 2026-02-10 | 2026-02-09 | 2026-03-12 | S25-0329 | 320 | 136828 | 136828 |   |
| C-1014 | Brazos Table | IN | IN41828 | 2026-02-13 | 2026-02-09 | 2026-03-15 | S25-0338 | 275 | 181639 | 181639 |   |
| C-1014 | Brazos Table | CM | CM1186 | 2026-02-19 |   | 2026-02-19 |   |   | -9322.75 | -9322.75 | Short weight claim |
| C-1014 | Brazos Table | IN | IN41861 | 2026-02-19 | 2026-02-17 | 2026-03-21 | S25-0338 | 275 | 181639 | 181639 |   |
| C-1015 | Old Mill PL | IN | IN41700 | 2026-01-22 | 2026-01-21 | 2026-02-21 | S25-0260 | 320 | 80851.2 | 80851.2 |   |
| C-1015 | Old Mill PL | IN | IN41713 | 2026-01-26 | 2026-01-20 | 2026-02-25 | S25-0317 | 320 | 153230 | 153230 |   |
| C-1015 | Old Mill PL | IN | IN41751 | 2026-01-30 | 2026-01-26 | 2026-03-01 | S25-0317 | 320 | 153230 | 153230 |   |
| C-1015 | Old Mill PL | IN | IN41762 | 2026-01-30 | 2026-01-29 | 2026-03-01 | S25-0385 | 275 | 152020 | 152020 |   |
| C-1015 | Old Mill PL | IN | IN41811 | 2026-02-11 | 2026-02-09 | 2026-03-13 | S25-0317 | 320 | 153230 | 153230 |   |
| C-1015 | Old Mill PL | IN | IN41834 | 2026-02-17 | 2026-02-13 | 2026-03-19 | S25-0332 | 320 | 77798.4 | 77798.4 |   |
| C-1015 | Old Mill PL | IN | IN41835 | 2026-02-17 | 2026-02-13 | 2026-03-19 | S25-0340 | 320 | 133293 | 133293 |   |
| C-1015 | Old Mill PL | IN | IN41878 | 2026-02-23 | 2026-02-20 | 2026-03-25 | S25-0340 | 320 | 128256 | 128256 |   |
| C-1021 | Cedar Row | IN | IN41645 | 2026-01-12 | 2026-01-09 | 2026-02-26 | S25-0390 | 275 | 177501 | 177501 |   |
| C-1021 | Cedar Row | IN | IN41702 | 2026-01-23 | 2026-01-22 | 2026-03-09 | S25-0306 | 275 | 161735 | 161735 |   |
| C-1030 | Merrimac Foodsvc | IN | IN41623 | 2026-01-09 | 2026-01-05 | 2026-02-23 | S25-0226 | 275 | 166515 | 124515 | Part paid 02/18/26 |
| C-1030 | Merrimac Foodsvc | IN | IN41665 | 2026-01-16 | 2026-01-14 | 2026-03-02 | S25-0298 | 320 | 151219 | 151219 |   |
| C-1030 | Merrimac Foodsvc | IN | IN41735 | 2026-01-30 | 2026-01-29 | 2026-03-16 | S25-0226 | 275 | 162478 | 162478 |   |
| C-1030 | Merrimac Foodsvc | IN | IN41764 | 2026-02-02 | 2026-01-27 | 2026-03-19 | S25-0298 | 320 | 147008 | 147008 |   |
| C-1030 | Merrimac Foodsvc | CM | CM1184 | 2026-02-11 |   | 2026-02-11 |   |   | -14850 | -14850 | Quality allowance - moisture claim |
| C-1030 | Merrimac Foodsvc | IN | IN41869 | 2026-02-20 | 2026-02-19 | 2026-04-06 | S25-0298 | 320 | 128679 | 128679 |   |
| C-1030 | Merrimac Foodsvc | IN | IN41890 | 2026-02-24 | 2026-02-23 | 2026-04-10 | S25-0333 | 275 | 141088 | 141088 |   |
| C-1042 | Red Gate | IN | IN41798 | 2026-02-06 | 2026-02-05 | 2026-03-08 | S25-0326 | 320 | 175347 | 175347 |   |
| C-1042 | Red Gate | IN | IN41840 | 2026-02-18 | 2026-02-17 | 2026-03-20 | S25-0312 | 275 | 166076 | 166076 |   |
| C-1042 | Red Gate | IN | IN41885 | 2026-02-24 | 2026-02-23 | 2026-03-26 | S25-0312 | 275 | 166076 | 166076 |   |
| C-1047 | Pinewood | IN | IN41244 | 2025-10-24 | 2025-10-23 | 2025-11-23 | S25-0319 | 275 | 157709 | 57709.2 | Balance withheld - quality dispute, arbitration pending |
| C-1047 | Pinewood | IN | IN41618 | 2026-01-07 | 2026-01-06 | 2026-02-06 | S25-0389 | 320 | 164553 | 164553 |   |
| C-1047 | Pinewood | IN | IN41679 | 2026-01-20 | 2026-01-16 | 2026-02-19 | S25-0389 | 320 | 164553 | 164553 |   |
| C-1047 | Pinewood | WO | WO0127 | 2026-01-20 |   | 2026-02-03 |   |   | 48262.5 | 48262.5 | Washout 275 bg Honduras - settlement inv |
| C-1048 | Gulf Lantern | IN | IN41670 | 2026-01-20 | 2026-01-16 | 2026-03-06 | S25-0242 | 320 | 153844 | 153844 |   |
| C-1048 | Gulf Lantern | IN | IN41688 | 2026-01-21 | 2026-01-20 | 2026-03-07 | S25-0311 | 320 | 148256 | 148256 |   |
| C-1048 | Gulf Lantern | IN | IN41813 | 2026-02-11 | 2026-02-09 | 2026-03-28 | S25-0351 | 275 | 149916 | 149916 |   |
| C-1048 | Gulf Lantern | IN | IN41826 | 2026-02-12 | 2026-02-11 | 2026-03-29 | S25-0359 | 275 | 185670 | 185670 |   |
| C-1052 | Three Forks | IN | IN41668 | 2026-01-20 | 2026-01-16 | 2026-02-19 | S25-0241 | 275 | 161683 | 161683 |   |
| C-1052 | Three Forks | IN | IN41733 | 2026-01-27 | 2026-01-26 | 2026-02-26 | S25-0290 | 275 | 153944 | 153944 |   |
| C-1052 | Three Forks | SC | SC2310 | 2026-01-31 |   | 2026-02-15 |   |   | 4125 | 4125 | Storage &amp; carry Jan |
| C-1055 | Halvorsen | IN | IN41223 | 2025-10-08 | 2025-10-06 | 2025-12-07 | S25-0255 | 275 | 186532 | 3412.5 | Short paid - freight deduction disputed |
| C-1055 | Halvorsen | IN | IN41598 | 2026-01-05 | 2025-12-30 | 2026-03-06 | S25-0343 | 275 | 154488 | 154488 |   |
| C-1055 | Halvorsen | IN | IN41615 | 2026-01-07 | 2026-01-05 | 2026-03-08 | S25-0343 | 275 | 153547 | 153547 |   |
| C-1055 | Halvorsen | IN | IN41621 | 2026-01-08 | 2026-01-07 | 2026-03-09 | S25-0265 | 275 | 140155 | 140155 |   |
| C-1055 | Halvorsen | IN | IN41650 | 2026-01-13 | 2026-01-12 | 2026-03-14 | S25-0265 | 275 | 140155 | 140155 |   |
| C-1055 | Halvorsen | IN | IN41659 | 2026-01-14 | 2026-01-12 | 2026-03-15 | S25-0343 | 275 | 154593 | 154593 |   |
| C-1055 | Halvorsen | IN | IN41690 | 2026-01-21 | 2026-01-20 | 2026-03-22 | S25-0343 | 275 | 155011 | 155011 |   |
| C-1055 | Halvorsen | IN | IN41740 | 2026-01-30 | 2026-01-28 | 2026-03-31 | S25-0265 | 275 | 140155 | 140155 |   |
| C-1055 | Halvorsen | IN | IN41783 | 2026-02-04 | 2026-02-03 | 2026-04-05 | S25-0265 | 275 | 140155 | 140155 |   |
| C-1055 | Halvorsen | UC | UC0838 | 2026-02-24 |   | 2026-02-24 |   |   | -62000 | -62000 | ACH recd, no remittance advice |
| C-1058 | Copper Kettle | IN | IN41577 | 2025-12-30 | 2025-12-26 | 2026-02-13 | S25-0251 | 275 | 162690 | 81689.7 | Part paid 02/18/26 |
| C-1058 | Copper Kettle | IN | IN41732 | 2026-01-27 | 2026-01-26 | 2026-03-13 | S25-0267 | 320 | 126457 | 126457 |   |
| C-1058 | Copper Kettle | SC | SC2311 | 2026-01-31 |   | 2026-02-15 |   |   | 5362.5 | 5362.5 | Storage &amp; carry Jan |
| C-1058 | Copper Kettle | IN | IN41821 | 2026-02-12 | 2026-02-11 | 2026-03-29 | S25-0267 | 320 | 126457 | 126457 |   |
| C-1058 | Copper Kettle | IN | IN41875 | 2026-02-23 | 2026-02-20 | 2026-04-09 | S25-0293 | 275 | 141813 | 141813 |   |
| C-1058 | Copper Kettle | IN | IN41880 | 2026-02-24 | 2026-02-23 | 2026-04-10 | S25-0297 | 320 | 140849 | 140849 |   |
| C-1061 | Kestrel &amp; Vane | IN | IN41557 | 2025-12-29 | 2025-12-26 | 2026-02-12 | S25-0243 | 275 | 156600 | 156600 |   |
| C-1061 | Kestrel &amp; Vane | IN | IN41579 | 2025-12-30 | 2025-12-29 | 2026-02-13 | S25-0320 | 320 | 192596 | 192596 |   |
| C-1061 | Kestrel &amp; Vane | SC | SC2292 | 2025-12-31 |   | 2026-01-15 |   |   | 9840 | 9840 | Storage &amp; carry Q4 |

… (63 more rows in the original file)

**Sheet: REL\_NOT\_INV**

| Coffee released from warehouse, invoice not yet raised |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Run 02/28/2026 06:12  User SHJORDAN  Company 010 Harrisburg Coffee Merchants, LP  Balances at 02/27/2026 close |   |   |   |   |   |   |   |
| Cust no | Customer | Release no | Release date | Contract | Grade | Bags | Value USD |
| C-1058 | Copper Kettle | DO30073 | 2026-02-25 | S25-0251 | COL-SUP | 275 | 137057 |
| C-1030 | Merrimac Foodsvc | DO30074 | 2026-02-27 | S25-0333 | COL-EXC | 275 | 139391 |
| C-1077 | Calloway Instant | DO30079 | 2026-02-27 | S25-0366 | VNM-G2 | 320 | 74668.8 |
| C-1030 | Merrimac Foodsvc | DO30082 | 2026-02-26 | S25-0373 | BRA-1718 | 320 | 167622 |
| C-1074 | Prairie Wind | DO30084 | 2026-02-27 | S25-0377 | COL-EXC | 275 | 137269 |
| C-1015 | Old Mill PL | DO30086 | 2026-02-27 | S25-0317 | BRA-1718 | 320 | 153230 |
| TOTAL |   |   |   |   |   | 1785 | 809236 |

**Sheet: SUPP\_ADV**

| Supplier advances outstanding (account 1310) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run 02/28/2026 06:12  User SHJORDAN  Company 010 Harrisburg Coffee Merchants, LP  Balances at 02/27/2026 close |   |   |   |   |   |   |   |   |
| Vendor no | Supplier | Advance no | Paid | Contract | Advanced USD | Applied USD | Outstanding USD | Liquidation date |
| V-2014 | Serrano Azul | AD0417 | 2025-12-04 | P25-0236 | 420000 | 210000 | 210000 | 2026-03-31 |
| V-2017 | Alto Cañón | AD0409 | 2025-11-12 | P25-0231 | 350000 | 140000 | 210000 | 2026-02-15 |
| V-2017 | Alto Cañón | AD0428 | 2026-01-20 | P25-0259 | 180000 | 0 | 180000 | 2026-04-30 |
| V-2022 | Boa Colheita | AD0421 | 2025-12-16 | P25-0202 | 900000 | 225000 | 675000 | 2026-04-30 |
| V-2022 | Boa Colheita | AD0433 | 2026-02-04 | P25-0202 | 500000 | 0 | 500000 | 2026-06-30 |
| V-2023 | Vale do Ipê | AD0424 | 2026-01-08 | P25-0248 | 600000 | 120000 | 480000 | 2026-05-31 |
| V-2028 | Santa Rufina | AD0426 | 2026-01-14 | P25-0228 | 240000 | 60000 | 180000 | 2026-04-15 |
| V-2031 | Norte Verde | AD0398 | 2025-09-25 | P25-0204 | 300000 | 212500 | 87500 | 2025-12-31 |
| V-2036 | San Telmo GT | AD0430 | 2026-01-27 | P25-0247 | 375000 | 0 | 375000 | 2026-05-31 |
| V-2036 | San Telmo GT | AD0413 | 2025-11-20 | P25-0163 | 200000 | 160000 | 40000 | 2026-02-28 |
| V-2037 | San Telmo HN | AD0431 | 2026-01-27 | P25-0221 | 450000 | 90000 | 360000 | 2026-05-31 |
| V-2040 | Las Brumas | AD0435 | 2026-02-11 | P26-0010 | 160000 | 0 | 160000 | 2026-04-30 |
| V-2050 | Abay Highlands | AD0419 | 2025-12-10 | P25-0219 | 275000 | 82500 | 192500 | 2026-03-15 |
| V-2053 | Nile Crest | AD0429 | 2026-01-22 | P25-0265 | 400000 | 0 | 400000 | 2026-04-15 |
| TOTAL |   |   |   |   | 5350000 | 1300000 | 4050000 |   |

**Sheet: GL\_CTRL**

| Trial balance extract, current asset accounts |   |   |
|---|---|---|
| Run 02/28/2026 06:12  User SHJORDAN  Company 010 Harrisburg Coffee Merchants, LP  Balances at 02/27/2026 close |   |   |
| Account | Description | Balance USD (Dr/-Cr) |
| 1010 | Operating cash - Sabine State Bank | 2,184,366.18 |
| 1040 | Margin deposits - futures broker | 3912750 |
| 1200 | Accounts receivable - trade | 14,021,856.82 |
| 1205 | Unapplied cash receipts | -361550 |
| 1215 | Released not invoiced | 809236 |
| 1290 | Allowance for doubtful accounts | -185000 |
| 1310 | Advances to coffee suppliers | 4050000 |
| 1350 | Green coffee inventory - Houston | 28,406,119.73 |
| 1355 | Green coffee afloat | 9,127,540.06 |
| 1410 | Prepaid insurance and freight | 318205 |

## Exposure\_file\_2026-01-30\_issued.xlsx

[Open the file](inputs/Exposure_file_2026-01-30_issued.xlsx) · Excel workbook, 34 KB

**Sheet: Exposure**

| Harrisburg Coffee Merchants, LP - Counterparty exposure file |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 30 January 2026. US dollars unless shown. Prepared by Fatima Jimenez. Issued 5 February 2026 (values only). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | CP ID | Counterparty | Type | Country | A/R not due | A/R 1-30 | A/R 31-60 | A/R 61-90 | A/R &gt;90 | Credits &amp; unapplied | A/R net | Released not invoiced | Supplier advances | Open contracts | Open lbs |
| G01 | CP0101 | Brazos Table Coffee LLC | Roaster | US | 1,232,968.86 | 0 | 0 | 0 | 0 | 0 | 1,232,968.86 | 0 | 0 | 5 | 761201 |
| G01 | CP0102 | Old Mill Private Label Roasting LLC | Roaster | US | 689344 | 0 | 0 | 0 | 0 | 0 | 689344 | 0 | 0 | 4 | 549281 |
| G01 | CP0103 | Cedar Row Beverage Services, Inc. | Roaster | US | 812865 | 0 | 0 | 0 | 0 | 0 | 812865 | 0 | 0 | 0 | 0 |
| G02 | CP0106 | Merrimac Foodservice Coffee Company | Roaster | US | 1,245,460.69 | 0 | 0 | 0 | 0 | 0 | 1,245,460.69 | 147008 | 0 | 4 | 590562 |
| G02 | CP0107 | Delta Crown Roasting Company, LLC | Roaster | US | 154885 | 0 | 0 | 0 | 0 | 0 | 154885 | 0 | 0 | 2 | 167331 |
|   | CP0110 | Red Gate Roasters LLC | Roaster | US | 164976 | 0 | 0 | 0 | 0 | 0 | 164976 | 0 | 0 | 2 | 252484 |
|   | CP0111 | Pinewood Coffee Company | Roaster | US | 377368 | 0 | 157709 | 57709.2 | 0 | 0 | 592786 | 0 | 0 | 1 | 41833 |
|   | CP0112 | Gulf Lantern Coffee Roasters, Inc. | Roaster | US | 455245 | 0 | 0 | 0 | 0 | 0 | 455245 | 0 | 0 | 4 | 506733 |
|   | CP0113 | Three Forks Coffee Works, Inc. | Roaster | US | 315627 | 6187.5 | 0 | 0 | 0 | 0 | 321815 | 0 | 0 | 4 | 293325 |
|   | CP0114 | Halvorsen Coffee Co. | Roaster | US | 1,318,411.28 | 0 | 3412.5 | 0 | 0 | 0 | 1,321,823.78 | 0 | 0 | 4 | 885652 |
|   | CP0115 | Copper Kettle Roasting Co., LLC | Roaster | US | 289147 | 443212 | 0 | 0 | 0 | 0 | 732359 | 0 | 0 | 6 | 379912 |
|   | CP0116 | Kestrel &amp; Vane Coffee LLC | Roaster | US | 349195 | 9840 | 0 | 0 | 0 | 0 | 359035 | 0 | 0 | 3 | 253972 |
|   | CP0117 | Mesa Alta Coffee Roasters, LLC | Roaster | US | 158546 | 0 | 0 | 0 | 0 | 0 | 158546 | 0 | 0 | 1 | 41833 |
|   | CP0118 | Northgate Vending &amp; Coffee Services, Inc. | Roaster | US | 227363 | 150246 | 0 | 0 | 0 | -38400 | 339208 | 0 | 0 | 2 | 253972 |
|   | CP0119 | Bluestem Roasting Cooperative | Roaster | US | 168418 | 0 | 0 | 0 | 0 | 0 | 168418 | 0 | 0 | 3 | 209164 |
|   | CP0120 | Amherst Street Coffee, Inc. | Roaster | US | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 254413 |
|   | CP0121 | Prairie Wind Grocers, Inc. | Roaster | US | 1,426,446.17 | 0 | 0 | 0 | 0 | -21780 | 1,404,666.17 | 327999 | 0 | 5 | 760208 |
|   | CP0122 | Calloway Instant Products, LP | Roaster | US | 1,530,969.60 | 251347 | 0 | 0 | 0 | 0 | 1,782,316.80 | 81600 | 0 | 4 | 1015889 |
|   | CP0123 | Sandhill Coffee LLC | Roaster | US | 0 | 148150 | 0 | 0 | 0 | 0 | 148150 | 0 | 0 | 2 | 84768 |
|   | CP0124 | Riverbend Cold Brew Company | Roaster | US | 750987 | 0 | 3712.5 | 0 | 0 | 0 | 754700 | 0 | 0 | 5 | 463081 |
|   | CP0125 | Larkspur Beverage Group, LLC | Roaster | US | 798503 | 151539 | 0 | 0 | 0 | 0 | 950042 | 0 | 0 | 2 | 125498 |
|   | CP0130 | Tidewater Green Coffee Trading LLC | Merchant | US | 450377 | 0 | 0 | 0 | 0 | 0 | 450377 | 0 | 0 | 3 | 169425 |
|   | CP0131 | Wexford Commodities (USA) Inc. | Merchant | US | 187201 | 0 | 0 | 0 | 0 | 0 | 187201 | 0 | 0 | 5 | 1097570 |
|   | CP0201 | Exportadora Serrano Azul S.A.S. | Exporter | CO | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 315000 | 5 | 848780 |
|   | CP0202 | Cooperativa Regional Alto Cañón Ltda. | Exporter | CO | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 390000 | 4 | 466829 |
|   | CP0203 | Boa Colheita Exportação de Café Ltda. | Exporter | BR | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 900000 | 5 | 1566162 |
|   | CP0204 | Comércio de Café Vale do Ipê S.A. | Exporter | BR | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 600000 | 4 | 677259 |
|   | CP0205 | Santa Rufina Cafés Especiales S.A. de C.V. | Exporter | MX | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 240000 | 2 | 167330 |
|   | CP0206 | Norte Verde Export S.A.C. | Exporter | PE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 87500 | 3 | 418327 |
|   | CP0207 | Cooperativa Agraria Valle Escondido | Exporter | PE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 125498 |
| G03 | CP0208 | San Telmo Comercio Exterior, S.A. | Exporter | GT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 495000 | 3 | 460159 |
| G03 | CP0209 | San Telmo Honduras, S. de R.L. | Exporter | HN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 450000 | 4 | 585658 |
|   | CP0210 | Beneficio Las Brumas, S.A. | Exporter | NI | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | CP0211 | Tan Phuoc Loc Import-Export JSC | Exporter | VN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 1904792 |
|   | CP0212 | PT Gayo Lestari Kopindo | Exporter | ID | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 169315 |
|   | CP0213 | Abay Highlands Coffee Export PLC | Exporter | ET | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 275000 | 1 | 126986 |
|   | CP0214 | Nile Crest Commodities Ltd. | Exporter | UG | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 400000 | 3 | 338629 |
| TOTAL |   |   |   |   | 13,104,305.38 | 1,160,521.83 | 164834 | 57709.2 | 0 | -60180 | 14,427,190.51 | 556607 | 4152500 | 118 | 17013831 |

… (more columns in the original file)

**Sheet: Limits**

| Harrisburg Coffee Merchants, LP - Net exposure against limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 30 January 2026. US dollars unless shown. Prepared by Fatima Jimenez. Issued 5 February 2026 (values only). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit ID | Obligor | Members | Gross exposure | Insured | Collateral applied | Net exposure | Limit | Headroom | Utilization | Prior month net | Change | Next review | Status |
| G01 | Brazos Table Brands, Inc. | CP0101, CP0102, CP0103 | 2,869,003.04 | 1,520,409.47 | 0 | 1,348,593.57 | 1500000 | 151406 | 0.8991 | 944773 | 403821 | 2026-09-30 | Within |
| G02 | Merrimac Foodservice Holdings, LLC | CP0106, CP0107 | 1,611,443.73 | 1,264,396.90 | 331558 | 15488.5 | 500000 | 484511 | 0.031 | 48133.5 | -32645 | 2026-08-31 | Within |
| CP0110 | Red Gate Roasters LLC |   | 242250 | 148479 | 0 | 93771.1 | 400000 | 306229 | 0.2344 | 217055 | -123284 | 2026-06-30 | Within |
| CP0111 | Pinewood Coffee Company |   | 597451 | 225000 | 0 | 372451 | 400000 | 27549.2 | 0.9311 | 285848 | 86602.6 | 2026-03-31 | WATCH |
| CP0112 | Gulf Lantern Coffee Roasters, Inc. |   | 566202 | 409721 | 0 | 156481 | 400000 | 243519 | 0.3912 | 152892 | 3588.55 | 2026-12-31 | Within |
| CP0113 | Three Forks Coffee Works, Inc. |   | 438158 | 270000 | 100000 | 68158.4 | 250000 | 181842 | 0.2726 | 0 | 68158.4 | 2026-07-31 | Within |
| CP0114 | Halvorsen Coffee Co. |   | 1,321,823.78 | 675000 | 0 | 646824 | 750000 | 103176 | 0.8624 | 1,714,229.70 | -1,067,405.92 | 2026-10-31 | Within |
| CP0115 | Copper Kettle Roasting Co., LLC |   | 864339 | 450000 | 250000 | 164339 | 500000 | 335661 | 0.3287 | 185100 | -20761.2 | 2026-05-31 | Within |
| CP0116 | Kestrel &amp; Vane Coffee LLC |   | 422042 | 314276 | 0 | 107766 | 250000 | 142234 | 0.4311 | 83257.5 | 24508.3 | 2026-07-31 | Within |
| CP0117 | Mesa Alta Coffee Roasters, LLC |   | 184126 | 0 | 0 | 184126 | 200000 | 15873.5 | 0.9206 | 498855 | -314728 | 2026-05-31 | WATCH |
| CP0118 | Northgate Vending &amp; Coffee Services, Inc. |   | 339208 | 305288 | 33920.8 | 0 | 250000 | 250000 | 0 | 0 | 0 | 2026-10-31 | Within |
| CP0119 | Bluestem Roasting Cooperative |   | 261956 | 151576 | 0 | 110380 | 200000 | 89620.3 | 0.5519 | 234541 | -124161 | 2026-08-31 | Within |
| CP0120 | Amherst Street Coffee, Inc. |   | 35647.6 | 0 | 0 | 35647.6 | 200000 | 164352 | 0.1782 | 325375 | -289728 | 2026-05-31 | Within |
| CP0121 | Prairie Wind Grocers, Inc. |   | 1,807,660.45 | 1350000 | 0 | 457660 | 1000000 | 542340 | 0.4577 | 188861 | 268799 | 2026-12-31 | Within |
| CP0122 | Calloway Instant Products, LP |   | 1,863,916.80 | 1350000 | 513917 | 0 | 750000 | 750000 | 0 | 0 | 0 | 2026-08-31 | Within |
| CP0123 | Sandhill Coffee LLC |   | 181529 | 133335 | 0 | 48193.1 | 150000 | 101807 | 0.3213 | 37854.1 | 10339 | 2025-12-31 | Within |
| CP0124 | Riverbend Cold Brew Company |   | 763803 | 675000 | 0 | 88802.9 | 500000 | 411197 | 0.1776 | 72230.4 | 16572.5 | 2026-05-31 | Within |
| CP0125 | Larkspur Beverage Group, LLC |   | 962822 | 360000 | 0 | 602822 | 500000 | -102822 | 1.2056 | 165908 | 436914 | 2026-12-31 | OVER LIMIT |
| CP0130 | Tidewater Green Coffee Trading LLC |   | 450377 | 405340 | 0 | 45037.7 | 500000 | 454962 | 0.0901 | 42820.6 | 2217.19 | 2026-10-31 | Within |
| CP0131 | Wexford Commodities (USA) Inc. |   | 472583 | 0 | 0 | 472583 | 1750000 | 1,277,417.03 | 0.27 | 268949 | 203634 | 2026-09-30 | Within |
| CP0201 | Exportadora Serrano Azul S.A.S. |   | 326883 | 0 | 0 | 326883 | 500000 | 173117 | 0.6538 | 423183 | -96300 | 2026-09-30 | Within |
| CP0202 | Cooperativa Regional Alto Cañón Ltda. |   | 398063 | 0 | 0 | 398063 | 500000 | 101937 | 0.7961 | 358912 | 39151.2 | 2026-05-31 | Within |
| CP0203 | Boa Colheita Exportação de Café Ltda. |   | 900000 | 0 | 0 | 900000 | 1250000 | 350000 | 0.72 | 900000 | 0 | 2026-11-30 | Within |
| CP0204 | Comércio de Café Vale do Ipê S.A. |   | 611302 | 0 | 350000 | 261302 | 500000 | 238698 | 0.5226 | 40127.6 | 221174 | 2026-07-31 | Within |
| CP0205 | Santa Rufina Cafés Especiales S.A. de C.V. |   | 240000 | 0 | 0 | 240000 | 300000 | 60000 | 0.8 | 0 | 240000 | 2026-09-30 | Within |
| CP0206 | Norte Verde Export S.A.C. |   | 99422.3 | 0 | 0 | 99422.3 | 150000 | 50577.7 | 0.6628 | 96912.4 | 2509.96 | 2026-06-30 | Within |
| CP0207 | Cooperativa Agraria Valle Escondido |   | 1045.82 | 0 | 0 | 1045.82 | 100000 | 98954.2 | 0.0105 | 418.33 | 627.49 | 2026-06-30 | Within |
| G03 | Grupo Cafetalero San Telmo | CP0208, CP0209 | 967590 | 0 | 0 | 967590 | 1000000 | 32410.4 | 0.9676 | 210667 | 756922 | 2026-10-31 | WATCH |
| CP0210 | Beneficio Las Brumas, S.A. |   | 0 | 0 | 0 | 0 | 200000 | 200000 | 0 | 0 | 0 | 2026-01-31 | Within |
| CP0211 | Tan Phuoc Loc Import-Export JSC |   | 27648 | 0 | 0 | 27648 | 250000 | 222352 | 0.1106 | 5760 | 21888 | 2026-12-31 | Within |
| CP0212 | PT Gayo Lestari Kopindo |   | 20360.1 | 0 | 0 | 20360.1 | 100000 | 79639.9 | 0.2036 | 98153.8 | -77793.7 | 2026-06-30 | Within |
| CP0213 | Abay Highlands Coffee Export PLC |   | 275000 | 0 | 0 | 275000 | 300000 | 25000 | 0.9167 | 275000 | 0 | 2026-08-31 | WATCH |
| CP0214 | Nile Crest Commodities Ltd. |   | 413824 | 0 | 300000 | 113824 | 250000 | 136176 | 0.4553 | 4416 | 109408 | 2027-01-31 | Within |
| TOTAL |   |   | 20,537,478.85 | 10,007,820.46 | 1,879,395.93 | 8,650,262.46 |   |   |   | 7,880,233.34 | 770029 |   |   |

**Sheet: Contract\_Value**

| Harrisburg Coffee Merchants, LP - Open contract replacement values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 30 January 2026. US dollars unless shown. Prepared by Fatima Jimenez. Issued 5 February 2026 (values only). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract | Side | CP ID | Counterparty | Grade | Basis | Terminal | Month | Price type | Open bags | Kg/bag | Open lbs | Bags fixed | Fixed price | Bags unfixed | Unfixed price |
| S25-0229 | S | CP0124 | Riverbend CB | COL-EXC | EXD HOU | KC | Mar-26 | PTBF | 275 | 70 | 42439 | 0 |   | 275 | 370.6 |
| S25-0237 | S | CP0124 | Riverbend CB | BRA-1718 | EXD HOU | KC | Mar-26 | PTBF | 320 | 60 | 42329 | 0 |   | 320 | 330.6 |
| S25-0251 | S | CP0115 | Copper Kettle | COL-SUP | EXD HOU | KC | Mar-26 | PTBF | 275 | 70 | 42439 | 0 |   | 275 | 362.1 |
| P25-0168 | P | CP0212 | Gayo Lestari | SUM-MAN | FOB | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 374.5 | 0 |   |
| S25-0263 | S | CP0116 | Kestrel &amp; Vane | ETH-SID4 | EXD HOU | KC | Mar-26 | OUTRIGHT | 640 | 60 | 84657 | 640 | 326.5 | 0 |   |
| S25-0265 | S | CP0114 | Halvorsen | COL-EXC | EXD HOU | KC | Mar-26 | OUTRIGHT | 550 | 70 | 84878 | 550 | 330.25 | 0 |   |
| S25-0267 | S | CP0115 | Copper Kettle | BRA-1718 | EXD HOU | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 298.75 | 0 |   |
| S25-0268 | S | CP0130 | Tidewater Green | COL-EXC | EXD HOU | KC | Mar-26 | OUTRIGHT | 275 | 70 | 42439 | 275 | 331.75 | 0 |   |
| S25-0278 | S | CP0124 | Riverbend CB | PER-MCM | EXD HOU | KC | Mar-26 | OUTRIGHT | 825 | 69 | 125498 | 825 | 327.75 | 0 |   |
| P25-0171 | P | CP0214 | Nile Crest | UGA-S15 | FOB | RC | Mar-26 | PTBF | 960 | 60 | 126986 | 0 |   | 960 | 4080 |
| S25-0283 | S | CP0119 | Bluestem Coop | PER-FTO | EXD HOU | KC | Mar-26 | PTBF | 275 | 69 | 41833 | 0 |   | 275 | 384.6 |
| S25-0284 | S | CP0101 | Brazos Table | BRA-1718 | EXD HOU | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 320 | 0 |   |
| S25-0287 | S | CP0107 | Delta Crown | HND-HG | EXD HOU | KC | Mar-26 | PTBF | 275 | 69 | 41833 | 0 |   | 275 | 352.6 |
| S25-0290 | S | CP0113 | Three Forks | PER-FTO | EXD HOU | KC | Mar-26 | OUTRIGHT | 275 | 69 | 41833 | 275 | 368 | 0 |   |
| S25-0293 | S | CP0115 | Copper Kettle | GTM-SHB | EXD HOU | KC | Mar-26 | PTBF | 275 | 69 | 41833 | 0 |   | 275 | 373.1 |
| S25-0295 | S | CP0130 | Tidewater Green | BRA-1718 | EXD HOU | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 337.5 | 0 |   |
| S25-0297 | S | CP0115 | Copper Kettle | BRA-1718 | EXD HOU | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 332.75 | 0 |   |
| S25-0298 | S | CP0106 | Merrimac Foodsvc | BRA-1718 | EXD HOU | KC | Mar-26 | PTBF | 640 | 60 | 84657 | 0 |   | 640 | 337.1 |
| P25-0176 | P | CP0204 | Vale do Ipê | BRA-1718 | FOB | KC | Mar-26 | OUTRIGHT | 640 | 60 | 84657 | 640 | 316.25 | 0 |   |
| S25-0304 | S | CP0125 | Larkspur | HND-HG | EXD HOU | KC | Mar-26 | OUTRIGHT | 275 | 69 | 41833 | 275 | 362.25 | 0 |   |
| S25-0311 | S | CP0112 | Gulf Lantern | BRA-1718 | EXD HOU | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 350.25 | 0 |   |
| P25-0179 | P | CP0212 | Gayo Lestari | SUM-MAN | FOB | KC | Mar-26 | PTBF | 320 | 60 | 42329 | 0 |   | 320 | 412.6 |
| S25-0312 | S | CP0110 | Red Gate | GTM-SHB | EXD HOU | KC | Mar-26 | OUTRIGHT | 825 | 69 | 125498 | 825 | 397 | 0 |   |
| S25-0317 | S | CP0102 | Old Mill PL | BRA-1718 | EXD HOU | KC | Mar-26 | OUTRIGHT | 1280 | 60 | 169315 | 1280 | 362 | 0 |   |
| P25-0183 | P | CP0204 | Vale do Ipê | BRA-1718 | FOB | KC | Mar-26 | PTBF | 960 | 60 | 126986 | 0 |   | 960 | 312.1 |
| S25-0323 | S | CP0116 | Kestrel &amp; Vane | SUM-MAN | EXD HOU | KC | Mar-26 | OUTRIGHT | 960 | 60 | 126986 | 960 | 470.25 | 0 |   |
| S25-0324 | S | CP0122 | Calloway Instant | VNM-G2 | EXD HOU | RC | Mar-26 | PTBF | 1280 | 60 | 169315 | 0 |   | 1280 | 4280 |
| S25-0325 | S | CP0119 | Bluestem Coop | NIC-SHG | EXD HOU | KC | Mar-26 | OUTRIGHT | 275 | 69 | 41833 | 275 | 403 | 0 |   |
| P25-0192 | P | CP0201 | Serrano Azul | COL-SUP | FOB | KC | Mar-26 | OUTRIGHT | 1100 | 70 | 169756 | 1100 | 391.75 | 0 |   |
| P25-0194 | P | CP0207 | Valle Escondido | PER-FTO | FOB | KC | Mar-26 | PTBF | 275 | 69 | 41833 | 0 |   | 275 | 366.6 |
| S25-0326 | S | CP0110 | Red Gate | ETH-SID4 | EXD HOU | KC | Mar-26 | OUTRIGHT | 960 | 60 | 126986 | 960 | 414.25 | 0 |   |
| P25-0197 | P | CP0202 | Alto Cañón | COL-EXC | FOB | KC | Mar-26 | PTBF | 825 | 70 | 127317 | 550 | 353.45 | 275 | 347.6 |
| S25-0329 | S | CP0101 | Brazos Table | BRA-1718 | EXD HOU | KC | Mar-26 | PTBF | 2240 | 60 | 296301 | 0 |   | 2240 | 336.6 |
| S25-0332 | S | CP0102 | Old Mill PL | VNM-G2 | EXD HOU | RC | Mar-26 | PTBF | 1600 | 60 | 211644 | 1280 | 4179 | 320 | 4270 |
| P25-0199 | P | CP0207 | Valle Escondido | PER-FTO | FOB | KC | Mar-26 | OUTRIGHT | 550 | 69 | 83665 | 550 | 420.25 | 0 |   |
| S25-0333 | S | CP0106 | Merrimac Foodsvc | COL-EXC | EXD HOU | KC | Mar-26 | PTBF | 1100 | 70 | 169756 | 0 |   | 1100 | 369.6 |
| S25-0334 | S | CP0113 | Three Forks | SUM-MAN | EXD HOU | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 494.5 | 0 |   |
| S25-0337 | S | CP0121 | Prairie Wind | COL-EXC | EXD HOU | KC | Mar-26 | PTBF | 550 | 70 | 84878 | 0 |   | 550 | 371.1 |
| S25-0338 | S | CP0101 | Brazos Table | COL-EXC | EXD HOU | KC | Mar-26 | OUTRIGHT | 1100 | 70 | 169756 | 1100 | 428 | 0 |   |
| S25-0340 | S | CP0102 | Old Mill PL | BRA-1718 | EXD HOU | KC | Mar-26 | PTBF | 640 | 60 | 84657 | 0 |   | 640 | 337.1 |
| S25-0342 | S | CP0123 | Sandhill | BRA-1718 | EXD HOU | KC | Mar-26 | OUTRIGHT | 320 | 60 | 42329 | 320 | 397 | 0 |   |
| P25-0202 | P | CP0203 | Boa Colheita | BRA-1718 | FOB | KC | Mar-26 | OUTRIGHT | 1920 | 60 | 253972 | 1920 | 378.5 | 0 |   |
| P25-0204 | P | CP0206 | Norte Verde | PER-FTO | FOB | KC | Mar-26 | OUTRIGHT | 825 | 69 | 125498 | 825 | 434.5 | 0 |   |
| S25-0349 | S | CP0124 | Riverbend CB | PER-MCM | EXD HOU | KC | Mar-26 | PTBF | 825 | 69 | 125498 | 0 |   | 825 | 359.1 |
| P25-0207 | P | CP0209 | San Telmo HN | HND-HG | FOB | KC | Mar-26 | PTBF | 825 | 69 | 125498 | 0 |   | 825 | 340.1 |
| P25-0210 | P | CP0214 | Nile Crest | UGA-S15 | FOB | RC | Mar-26 | PTBF | 640 | 60 | 84657 | 0 |   | 640 | 4140 |
| S25-0350 | S | CP0113 | Three Forks | GTM-SHB | EXD HOU | KC | Mar-26 | OUTRIGHT | 550 | 69 | 83665 | 550 | 437 | 0 |   |
| S25-0351 | S | CP0112 | Gulf Lantern | COL-EXC | EXD HOU | KC | Mar-26 | PTBF | 825 | 70 | 127317 | 0 |   | 825 | 366.6 |
| P25-0211 | P | CP0206 | Norte Verde | PER-MCM | FOB | KC | Mar-26 | PTBF | 1100 | 69 | 167331 | 0 |   | 1100 | 342.1 |
| P25-0214 | P | CP0211 | Tan Phuoc Loc | VNM-G2 | FOB | RC | Mar-26 | OUTRIGHT | 1600 | 60 | 211644 | 1600 | 4485 | 0 |   |
| P25-0215 | P | CP0211 | Tan Phuoc Loc | VNM-G2 | FOB | RC | Mar-26 | OUTRIGHT | 3200 | 60 | 423287 | 3200 | 4430 | 0 |   |
| S25-0354 | S | CP0131 | Wexford | VNM-G2 | EXD HOU | RC | Mar-26 | OUTRIGHT | 1920 | 60 | 253972 | 1920 | 4805 | 0 |   |
| P25-0219 | P | CP0213 | Abay Highlands | ETH-SID4 | FOB | KC | Mar-26 | OUTRIGHT | 960 | 60 | 126986 | 960 | 418.5 | 0 |   |
| S25-0357 | S | CP0115 | Copper Kettle | GTM-SHB | EXD HOU | KC | May-26 | OUTRIGHT | 550 | 69 | 83665 | 550 | 435.5 | 0 |   |
| P25-0220 | P | CP0212 | Gayo Lestari | SUM-MAN | FOB | KC | May-26 | PTBF | 640 | 60 | 84657 | 0 |   | 640 | 406.35 |
| S25-0359 | S | CP0112 | Gulf Lantern | COL-EXC | EXD HOU | KC | Mar-26 | OUTRIGHT | 1100 | 70 | 169756 | 1100 | 437.5 | 0 |   |
| S25-0361 | S | CP0131 | Wexford | GTM-SHB | EXD HOU | KC | Mar-26 | OUTRIGHT | 1650 | 69 | 250996 | 1650 | 447.5 | 0 |   |

… (62 more rows and more columns in the original file)

**Sheet: Reconciliation**

| Harrisburg Coffee Merchants, LP - Tie-out to ledger and contract system |   |
|---|---|
| As of 30 January 2026. US dollars unless shown. Prepared by Fatima Jimenez. Issued 5 February 2026 (values only). |   |
| Item | Amount |
| A/R net per Exposure tab | 14,427,190.51 |
| Add: HCM Warehouse &amp; Logistics (affiliate, out of scope) | 41260.2 |
| Add: C-9000 sundry sample sales (out of scope) | 2046.55 |
| A/R subledger | 14,470,497.24 |
| GL 1200 + GL 1205 | 14,470,497.24 |
| Difference | 0 |
| Released not invoiced per Exposure tab | 556607 |
| GL 1215 | 556607 |
| Difference | 0 |
| Supplier advances per Exposure tab | 4152500 |
| GL 1310 | 4152500 |
| Difference | 0 |
| Open bags per Contract\_Value tab, purchases | 60075 |
| CTRM total, purchases | 60075 |
| Open bags per Contract\_Value tab, sales | 60875 |
| CTRM total, sales | 60875 |
| Difference | 0 |

**Sheet: Exceptions**

| Harrisburg Coffee Merchants, LP - Exceptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| As of 30 January 2026. US dollars unless shown. Prepared by Fatima Jimenez. Issued 5 February 2026 (values only). |   |   |   |   |   |   |
| No | Type | ID | Counterparty | Detail | Source | Follow-up |
| 1 | Limit | CP0111 | Pinewood Coffee Company | WATCH: net 372,451 against limit 400,000 (93.1%) | CP\_MASTER / CP\_GROUPS | G. Foster |
| 2 | Limit | CP0117 | Mesa Alta Coffee Roasters, LLC | WATCH: net 184,126 against limit 200,000 (92.1%) | CP\_MASTER / CP\_GROUPS | G. Foster |
| 3 | Limit | CP0125 | Larkspur Beverage Group, LLC | OVER LIMIT: net 602,822 against limit 500,000 (120.6%) | CP\_MASTER / CP\_GROUPS | G. Foster |
| 4 | Limit | G03 | Grupo Cafetalero San Telmo | WATCH: net 967,590 against limit 1,000,000 (96.8%) | CP\_MASTER / CP\_GROUPS | G. Foster |
| 5 | Limit | CP0213 | Abay Highlands Coffee Export PLC | WATCH: net 275,000 against limit 300,000 (91.7%) | CP\_MASTER / CP\_GROUPS | G. Foster |
| 6 | Past due | CP0111 | Pinewood | IN41244: 57,709.15 open, 68 days past due. Balance withheld - quality dispute, arbitration pending | AR\_OPEN | S. Jordan |
| 7 | Past due | CP0206 | Norte Verde | Advance AD0398: 87,500.00 outstanding past liquidation date 12/31/2025 | SUPP\_ADV | S. Jordan |
| 8 | Collateral | CP0115 | Copper Kettle | COL-019 Standby L/C 250,000 expires 02/15/2026 (16 days) | Collateral register | F. Vasquez |
| 9 | Credit report | CP0123 | Sandhill | Latest report 11/14/2024, more than 12 months old | Bureau file | F. Jimenez |
| 10 | Credit report | CP0207 | Valle Escondido | No external credit report held | Bureau file | F. Jimenez |
| 11 | Credit report | CP0210 | Las Brumas | Latest report 01/21/2025, more than 12 months old | Bureau file | F. Jimenez |
| 12 | Limit review | CP0123 | Sandhill Coffee LLC | Limit review was due 12/31/2025 | CP\_MASTER | G. Foster |
| 13 | Bureau alert | CP0111 | Pinewood | State tax lien filed 01/13/2026 USD 18,420 | Bureau file | G. Foster |
| 14 | Overdue shipment | CP0124 | Riverbend CB | S25-0229: 275 bags still open, shipment period ended 11/30/2025 | Contract export | E. Spencer / G. Shaw |

## Northfield\_portfolio\_monitor\_2026-03-02.csv

[Open the file](inputs/Northfield_portfolio_monitor_2026-03-02.csv) · CSV table, 3 KB

| bureau\_no | company\_name | country | credit\_score | risk\_class | days\_beyond\_terms | report\_date | last\_financials | alert |
|---|---|---|---|---|---|---|---|---|
| 311905740 | BENEFICIO LAS BRUMAS SA | NI | 47 | 3 |   | 2025-01-21 | 2023-12-31 |   |
| 315704940 | TAN PHUOC LOC IMPORT-EXPORT JSC | VN | 61 | 2 |   | 2025-12-16 | 2024-12-31 |   |
| 324081254 | SANDHILL COFFEE LLC | US | 50 | 3 | 17 | 2024-11-14 | 2023-12-31 |   |
| 341144123 | DELTA CROWN ROASTING COMPANY LLC | US | 57 | 3 | 11 | 2025-10-02 | 2024-12-31 |   |
| 365677006 | GULF LANTERN COFFEE ROASTERS INC | US | 68 | 2 | 8 | 2025-12-03 | 2025-06-30 |   |
| 387236114 | BOA COLHEITA EXPORTAÇÃO DE CAFÉ LTDA | BR | 67 | 2 |   | 2025-10-30 | 2024-12-31 |   |
| 419494177 | AMHERST STREET COFFEE INC | US | 52 | 3 | 9 | 2026-02-19 | 2024-12-31 |   |
| 431553981 | HALVORSEN COFFEE CO | US | 83 | 1 | 2 | 2026-02-06 | 2025-09-30 |   |
| 446042265 | SAN TELMO COMERCIO EXTERIOR SA | GT | 65 | 2 |   | 2025-11-05 | 2024-12-31 |   |
| 451992542 | SAN TELMO HONDURAS S DE RL | HN | 60 | 3 |   | 2025-11-05 | 2024-12-31 |   |
| 459000378 | COMÉRCIO DE CAFÉ VALE DO IPÊ SA | BR | 62 | 2 |   | 2025-07-08 | 2024-12-31 |   |
| 478417827 | THREE FORKS COFFEE WORKS INC | US | 44 | 3 | 26 | 2025-07-15 | 2024-12-31 |   |
| 481373719 | COOPERATIVA REGIONAL ALTO CAÑÓN LTDA | CO | 51 | 3 |   | 2025-04-22 | 2024-12-31 |   |
| 488086998 | NILE CREST COMMODITIES LTD | UG | 49 | 3 |   | 2026-01-15 | 2025-06-30 |   |
| 505502252 | WEXFORD COMMODITIES (USA) INC | US | 85 | 1 | 1 | 2025-09-04 | 2025-03-31 |   |
| 534902078 | PT GAYO LESTARI KOPINDO | ID | 53 | 3 |   | 2025-05-27 | 2024-12-31 |   |
| 541371142 | ABAY HIGHLANDS COFFEE EXPORT PLC | ET | 45 | 3 |   | 2025-07-30 | 2024-07-07 |   |
| 542711848 | RIVERBEND COLD BREW COMPANY | US | 39 | 4 | 21 | 2026-02-10 | 2024-12-31 |   |
| 574755562 | MESA ALTA COFFEE ROASTERS LLC | US | 63 | 2 | 1 | 2025-05-19 | 2024-12-31 |   |
| 577418253 | PINEWOOD COFFEE COMPANY | US | 41 | 4 | 23 | 2025-09-09 | 2023-12-31 | State tax lien filed 01/13/2026 USD 18,420 |
| 577716822 | CALLOWAY INSTANT PRODUCTS LP | US | 70 | 2 | 7 | 2026-01-20 | 2025-09-30 |   |
| 584281998 | OLD MILL PRIVATE LABEL ROASTING LLC | US | 66 | 2 | 6 | 2025-11-18 | 2024-12-31 |   |
| 610091911 | TIDEWATER GREEN COFFEE TRADING LLC | US | 72 | 2 | 2 | 2025-10-14 | 2024-12-31 |   |
| 694974575 | CEDAR ROW BEVERAGE SERVICES INC | US | 48 | 3 | 15 | 2025-08-06 |   |   |
| 709210079 | COPPER KETTLE ROASTING CO LLC | US | 46 | 3 | 19 | 2025-10-27 | 2024-12-31 |   |
| 718835699 | NORTHGATE VENDING &amp; COFFEE SERVICES INC | US | 55 | 3 | 12 | 2025-09-30 | 2024-12-31 |   |
| 728155132 | EXPORTADORA SERRANO AZUL SAS | CO | 64 | 2 |   | 2025-08-28 | 2024-12-31 |   |
| 748248859 | LARKSPUR BEVERAGE GROUP LLC | US | 58 | 3 | 8 | 2025-12-09 | 2024-12-31 | Name change recorded 11/2025 |
| 787638687 | COOPERATIVA AGRARIA VALLE ESCONDIDO | PE |   |   |   |   |   | Not rated - no report on file |
| 809958518 | RED GATE ROASTERS LLC | US | 59 | 3 | 7 | 2025-06-24 | 2024-12-31 |   |
| 813659048 | KESTREL &amp; VANE COFFEE LLC | US | 6 | 5 | 58 | 2026-02-20 | 2024-12-31 | Chapter 11 petition filed 02/18/2026, Bankr. W.D. Mo. |
| 879125961 | MERRIMAC FOODSERVICE COFFEE COMPANY | US | 74 | 2 | 5 | 2026-01-12 | 2025-06-30 |   |
| 893858778 | BLUESTEM ROASTING COOPERATIVE | US | 69 | 2 | 4 | 2025-08-20 | 2024-12-31 |   |
| 926264657 | PRAIRIE WIND GROCERS INC | US | 79 | 1 | 2 | 2025-12-11 | 2025-09-30 |   |
| 972984594 | NORTE VERDE EXPORT SAC | PE | 43 | 3 |   | 2025-06-12 | 2024-12-31 |   |
| 973493191 | SANTA RUFINA CAFÉS ESPECIALES SA DE CV | MX | 54 | 3 |   | 2025-09-17 | 2024-12-31 |   |
| 978835601 | BRAZOS TABLE COFFEE LLC | US | 71 | 2 | 4 | 2025-11-18 | 2024-12-31 |   |

## Tremont\_Softs\_closing\_sheet\_2026-02-27.pdf

[Open the file](inputs/Tremont_Softs_closing_sheet_2026-02-27.pdf) · PDF, 5 KB

```
Tremont Softs Brokerage, Inc. Indications only. Not an offer to buy or sell.
Page 1
Tremont Softs Brokerage, Inc.
Coffee closing sheet  |  Friday 27 February 2026  |  Desk: New York / Houston
1. Futures settlements
ICE Arabica "C" (KC), USc/lb
Settle
Prior day
Change
Open int.
Mar-26
286.90
291.45
-4.55
212
May-26
281.35
286.10
-4.75
88,431
Jul-26
275.60
280.15
-4.55
39,760
Sep-26
270.95
275.30
-4.35
24,118
Dec-26
266.20
270.35
-4.15
21,904
Mar-27
263.85
267.90
-4.05
7,655
ICE Robusta (RC), USD/MT
Settle
Prior day
Change
Open int.
Mar-26
3,655
3,702
-47
146
May-26
3,612
3,655
-43
41,207
Jul-26
3,548
3,588
-40
20,318
Sep-26
3,486
3,524
-38
11,250
Nov-26
3,431
3,467
-36
6,873
Jan-27
3,390
3,424
-34
1,904
2. Physical differentials
Mid-market indications for prompt to three months forward. Arabica in USc/lb over/under KC, robusta in USD/MT over/under RC.
FOB = FOB origin port. EXD HOU = ex-dock Houston, duty and entry paid.
Code
Grade
Terminal
FOB
EXD HOU
Week chg FOB
BRA-1718
Brazil NY 2/3 scr 17/18 SS FC
KC
-9.00
+11.00
+1.00
COL-EXC
Colombia Excelso EP
KC
+24.00
+42.00
+1.50
COL-SUP
Colombia Supremo scr 17/18
KC
+29.00
+47.00
+1.50
GTM-SHB
Guatemala SHB EP
KC
+35.00
+52.00
+1.00
HND-HG
Honduras HG EP
KC
+9.00
+26.00
unch
NIC-SHG
Nicaragua SHG EP
KC
+19.00
+36.00
+0.50
MEX-PW
Mexico HG EP prime washed
KC
+15.00
+29.00
+1.00
PER-MCM
Peru HB MCM EP
KC
+13.00
+31.00
+1.00
PER-FTO
Peru FT/Organic MCM
KC
+41.00
+60.00
unch
ETH-SID4
Ethiopia Sidama natural gr 4
KC
+21.00
+40.00
+0.50
SUM-MAN
Sumatra Mandheling gr 1 DP
KC
+88.00
+107.00
+2.00
VNM-G2
Vietnam robusta gr 2 5% BB
RC
-95
+215
+15
UGA-S15
Uganda robusta scr 15
RC
+80
+370
+10
3. Desk notes
The KC May contract gave back a further 4.75 cents on the day as Brazil rain forecasts held and funds kept trimming length.
Differentials have firmed slightly since the turn of the month as origin holders resist the lower board. Roaster cover is thin beyond
July. March KC is in its delivery period; physical business is quoted against May and later.
Robusta followed arabica lower. Vietnam farmgate selling was slow after Tet and shippers are quoting FOB Ho Chi Minh at smaller
discounts. Uganda screen 15 is steady.
```
