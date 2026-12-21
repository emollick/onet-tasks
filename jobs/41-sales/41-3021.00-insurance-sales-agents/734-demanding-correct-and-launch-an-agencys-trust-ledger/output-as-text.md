# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Keelson\_Oct31\_opening\_balances.xlsx

[Open the file](output/Keelson_Oct31_opening_balances.xlsx) · Excel workbook, 138 KB

**Sheet: Summary**

| Premium trust ledger: opening position at October 31, 2026 |   |   |
|---|---|---|
| Cahuenga Pacific Insurance Services. Keelson AMS 6.2 reload. November activity is not included. |   |   |
| Key figures |   |   |
| Move from trust to operating for October | 0 | Nothing. Do not release batch TB-0002 (33,770.80) |
| Operating to return to trust | 54313.4 | TB-0001 moved 123,787.16 on 10/20; October entitlement was 69,473.73 |
| Trust cash, corrected | 288743 | Both systems showed 280,020.94; both were wrong |
| Owed to companies | 537235 | Agrees to all six statements after two timing items |
| Owed to clients on return premiums | 34064.6 | 29,347.13 refunds, past due under F-12, plus 4,717.47 old checks |
| Suspense (2900) | 0 | Was 7,852.89; fully explained |
| OB-4 rows to load | 189 | Load date 10/31/2026 |
| Checks |   |   |
| Check | Difference | Result |
| Trial balance balances | 0 | OK |
| Bank rec agrees to ledger cash, from both systems | 0 | OK |
| Bridge reaches the trial balance on all ten accounts | 0 | OK |
| LedgerMate reaches the same trial balance | 0 | OK |
| Suspense analysis equals the 2900 balance | 0 | OK |
| OB-4 receivables and refunds agree to invoice detail | 0 | OK |
| OB-4 owed to companies agrees to invoice detail | 0 | OK |
| OB-4 commission and fees agree to invoice detail | 0 | OK |
| Companies agree to October statements | 0 | OK |
| Refund list agrees to 2020 | 0 | OK |
| Transfer figure: three routes agree | 0 | OK |
| Open points and assumptions |   |   |
| •  Nothing dated after October 31 was in the folder. Whether the November 15 company payments went out, and for how much, needs checking at the bank. |   |   |
| •  Boyle Heights: 7,216.88 is the Calloway balance at October 2. Get a current payoff figure before paying. |   |   |
| •  The five old checks are treated as void and still owed to the payees. Two are over three years old, so California unclaimed-property rules may already apply. Take advice; this workbook does not settle it. |   |   |
| •  Commission on part-paid Pacific Sierra and Tri-County invoices is counted in proportion to cash received, as the agreements allow (849.08 in all). |   |   |
| •  How the credit union booked the 123,787.16 on October 20 was not in the folder. |   |   |
| •  Client IDs and term dates for the five old checks and DBC-1022 are not in the exports; they are yellow on the OB-4 sheet. |   |   |
| •  Dates assume this starts Monday November 16, 2026. |   |   |
| Sheets |   |   |
| Trial balance | October 31 balances and what to type on the load screen |   |
| OB-4 load | The open-item file, layout columns only |   |
| Bank rec | Bank to ledger, from both systems |   |
| Bridge | Keelson to corrected, by account and cause; suspense; LedgerMate cross-check |   |
| Transfer support | The figure, three ways |   |
| Settings | Change, leave alone, order of work, questions for support |   |
| Company tie-out | 2010 to the six statements |   |
| Refunds and deposits | Who is owed what in 2020 and 2030 |   |
| Invoice detail | Every invoice, with the arithmetic |   |
| Bridge detail | Every correction, by invoice |   |

**Sheet: Trial balance**

| Corrected trial balance, October 31, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Built from the OB-4 load rows plus the three balances typed on the Keelson load screen. |   |   |   |   |   |
| Account | Name | Debit | Credit | Where it comes from | Net: debit (credit) |
| 1010 | Premium trust cash | 288743 | 0 | Load screen. Agrees to the Bank rec sheet | 288743 |
| 1200 | Client receivable | 292608 | 0 | OB-4 INV rows, AR\_BAL | 292608 |
| 2010 | Carrier payable | 0 | 537235 | OB-4 CARRIER\_BAL. Agrees to Company tie-out | -537235 |
| 2020 | Return premium payable | 0 | 34064.6 | OB-4 RET rows, AR\_BAL. Agrees to Refunds and deposits | -34064.6 |
| 2030 | Client deposits / unapplied | 0 | 6662.5 | Load screen. Vermont Ave Dental Associates 412.50, Ocean Park Catering 6,250.00 | -6662.5 |
| 2100 | Due to operating - commission | 14757.9 | 0 | OB-4 COMM\_TOTAL less COMM\_XFER\_TD. A debit: operating has taken more than was billed | 14757.9 |
| 2110 | Due to operating - broker fees | 1800 | 0 | OB-4 FEE\_TOTAL less FEE\_XFER\_TD. A debit, same reason | 1800 |
| 2900 | Conversion suspense | 0 | 0 | Zero. Cleared on the Bridge sheet | 0 |
| 3010 | Agency funds in trust | 0 | 19946.5 | Load screen. 20,000.00 less October bank charges of 53.50 | -19946.5 |
| 4900 | Miscellaneous income | 0 | 0 | Zero. Old refund checks put back to 2020 | 0 |
|   | Total | 597908 | 597908 | Balances: Keelson will post nothing to 2900 |   |
| Type these on the Keelson load screen |   |   |   |   |   |
|   | Load date | 10/31/2026 |   |   |   |
|   | OB-4 rows in file | 189 |   |   |   |
| 1010 | Premium trust cash | 288743 |   | Enter as a debit |   |
| 2030 | Client deposits / unapplied | 6662.5 |   | Enter as a credit |   |
| 3010 | Agency funds in trust | 19946.5 |   | Enter as a credit. Goes back to 20,000.00 when operating repays the 53.50 |   |
| About the OB-4 sheet |   |   |   |   |   |
| The OB-4 load sheet holds only the layout columns, so it can be saved as the load file. It includes 3 September cancellations and the paid invoices whose commission was moved twice; OB-4 needs a row whenever COMM\_TOTAL and COMM\_XFER\_TD differ. |   |   |   |   |   |
| Invoice 48305 (Boyle Heights) is two rows because a row takes one payee: 7,216.88 to Calloway, 2,195.62 to the client. Commission owed back sits on the first row. |   |   |   |   |   |
| DBC-1022 is a stand-in row for the 11,386.20 of Pacific Sierra direct bill commission banked in trust. OB-4 has no other way to put a balance in 2100. If Keelson rejects it, stop and ask support; do not let the load post it to 2900. |   |   |   |   |   |
| Yellow cells are blank because the exports do not give them: client ID and term date for five old refund checks, and for DBC-1022. Fill them from the policy files before loading. |   |   |   |   |   |
| COMM\_XFER\_TD is what had actually moved by October 31. The return from operating is a November posting, to be keyed after the load. |   |   |   |   |   |

**Sheet: OB-4 load**

| REC\_TYPE | INVOICE | CLIENT\_ID | POLICY | CARRIER | TERM\_EFF | AR\_BAL | CARRIER\_BAL | COMM\_TOTAL | COMM\_XFER\_TD | FEE\_TOTAL | FEE\_XFER\_TD | PAYEE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INV | 48110 | C-1287 | GC109899-06 | GCI | 08/06/2026 | 3415 | 0 | 341.5 | 341.5 | 0 | 0 |   |
| INV | 48114 | C-1290 | PSM-PROP-663231 | PSM | 08/12/2026 | 5180 | 0 | 777 | 777 | 0 | 0 |   |
| INV | 48115 | C-1286 | TF57-263171 | TCF | 08/25/2026 | 2935 | 0 | 500.5 | 500.5 | 0 | 0 |   |
| INV | 48116 | C-1060 | TF28-264532 | TCF | 08/31/2026 | 0 | 0 | 423.98 | 847.96 | 0 | 0 |   |
| INV | 48117 | C-1130 | GC562181-07 | GCI | 08/31/2026 | 0 | 0 | 1029 | 2058 | 0 | 0 |   |
| INV | 48118 | C-1275 | BW-PROP-528409 | BWW | 08/31/2026 | 4636.04 | 0 | 559.5 | 559.5 | 350 | 350 |   |
| INV | 48121 | C-1063 | TF12-884959 | TCF | 09/07/2026 | 0 | 0 | 224.59 | 449.18 | 0 | 0 |   |
| INV | 48122 | C-1171 | PSM-PKG-753496 | PSM | 09/07/2026 | 0 | 0 | 1136.06 | 2272.12 | 0 | 0 |   |
| INV | 48123 | C-1239 | GC942875-02 | GCI | 09/05/2026 | 7328.25 | 0 | 1099.24 | 1099.24 | 0 | 0 |   |
| INV | 48126 | C-1045 | GC723678-03 | GCI | 09/08/2026 | 0 | 0 | 919.28 | 1838.56 | 0 | 0 |   |
| INV | 48127 | C-1074 | BW-PROP-846333 | BWW | 09/11/2026 | 0 | 0 | 509.88 | 1019.76 | 250 | 500 |   |
| INV | 48128 | C-1080 | GC568563-06 | GCI | 03/27/2026 | 0 | 0 | 104.18 | 208.36 | 0 | 0 |   |
| INV | 48129 | C-1270 | WC-383319-26 | SLC | 06/25/2026 | 0 | 0 | 0 | 112.16 | 0 | 0 |   |
| INV | 48130 | C-1082 | HS302548 | HRS | 09/12/2026 | 0 | 0 | 462.5 | 925 | 0 | 0 |   |
| INV | 48131 | C-1135 | TF36-250184 | TCF | 09/04/2026 | 0 | 0 | 606.03 | 1212.06 | 0 | 0 |   |
| RET | 48133 | C-1304 | TF37-775153 | TCF | 04/29/2026 | 0 | 0 | -212.63 | 0 | 0 | 0 |   |
| INV | 48134 | C-1151 | GC295412-02 | GCI | 09/08/2026 | 0 | 0 | 1532.18 | 3064.36 | 0 | 0 |   |
| INV | 48135 | C-1254 | GC484670-07 | GCI | 09/08/2026 | 3013.25 | 0 | 301.33 | 301.33 | 0 | 0 |   |
| INV | 48136 | C-1182 | BW-GL-647027 | BWW | 09/20/2026 | 0 | 0 | 1132.38 | 2264.76 | 350 | 700 |   |
| INV | 48139 | C-1093 | BW-GL-314835 | BWW | 09/09/2026 | 0 | 0 | 720.36 | 1440.72 | 250 | 500 |   |
| INV | 48141 | C-1164 | GC374031-00 | GCI | 09/21/2026 | 0 | 0 | 387.65 | 775.3 | 0 | 0 |   |
| INV | 48144 | C-1177 | PSM-PROP-431136 | PSM | 09/21/2026 | 0 | 0 | 936.04 | 1872.08 | 0 | 0 |   |
| INV | 48145 | C-1246 | WC-990214-26 | SLC | 07/31/2026 | 0 | 0 | 0 | 140.84 | 0 | 0 |   |
| RET | 48147 | C-1296 | PSM-PKG-918325 | PSM | 01/03/2026 | 0 | 0 | -477.6 | 0 | 0 | 0 |   |
| INV | 48148 | C-1050 | TF72-994844 | TCF | 02/22/2026 | 0 | 0 | 154.26 | 308.52 | 0 | 0 |   |
| INV | 48149 | C-1147 | TF69-238982 | TCF | 09/10/2026 | 0 | 0 | 495.6 | 991.2 | 0 | 0 |   |
| INV | 48150 | C-1237 | PSM-PKG-374620 | PSM | 09/11/2026 | 8852 | 0 | 1327.8 | 1327.8 | 0 | 0 |   |
| INV | 48152 | C-1251 | TF34-819903 | TCF | 01/07/2026 | 1053 | 0 | 184.28 | 184.28 | 0 | 0 |   |
| INV | 48156 | C-1137 | BW-GL-658992 | BWW | 09/23/2026 | 0 | 0 | 732.15 | 1464.3 | 350 | 700 |   |
| INV | 48157 | C-1188 | GC338275-05 | GCI | 09/11/2026 | 0 | 0 | 1144.09 | 2288.18 | 0 | 0 |   |
| INV | 48160 | C-1241 | WC-382893-26 | SLC | 09/11/2026 | 6355.5 | 0 | 0 | 508.44 | 0 | 0 |   |
| INV | 48163 | C-1055 | BW-GL-653214 | BWW | 09/14/2026 | 0 | 0 | 776.64 | 1553.28 | 350 | 700 |   |
| INV | 48165 | C-1069 | GC477182-01 | GCI | 09/15/2026 | 0 | 0 | 341.38 | 682.76 | 0 | 0 |   |
| INV | 48168 | C-1101 | GC687567-04 | GCI | 02/01/2026 | 0 | 0 | 43.8 | 87.6 | 0 | 0 |   |
| INV | 48177 | C-1278 | WC-390567-26 | SLC | 09/15/2026 | 0 | 0 | 0 | 1033.64 | 0 | 0 |   |
| INV | 48178 | C-1123 | HS356211 | HRS | 09/17/2026 | 0 | 0 | 551.88 | 1103.76 | 0 | 0 |   |
| INV | 48188 | C-1238 | HS750970 | HRS | 07/31/2026 | 301 | 0 | 75.25 | 75.25 | 0 | 0 |   |
| INV | 48194 | C-1068 | GC651207-07 | GCI | 09/20/2026 | 0 | 0 | 886.05 | 1772.1 | 0 | 0 |   |
| INV | 48195 | C-1112 | TF43-645019 | TCF | 09/20/2026 | 0 | 0 | 364.79 | 729.58 | 0 | 0 |   |
| INV | 48196 | C-1144 | PSM-PKG-382014 | PSM | 09/18/2026 | 0 | 0 | 854.21 | 1708.42 | 0 | 0 |   |
| INV | 48198 | C-1176 | PSM-PROP-192774 | PSM | 09/25/2026 | 0 | 0 | 892.8 | 1785.6 | 0 | 0 |   |
| INV | 48199 | C-1187 | WC-180202-26 | SLC | 09/22/2026 | 0 | 0 | 0 | 702.66 | 0 | 0 |   |
| RET | 48200 | C-1314 | PSM-PROP-539740 | PSM | 06/03/2026 | 0 | 0 | -291.9 | 0 | 0 | 0 |   |
| INV | 48203 | C-1109 | PSM-PROP-745105 | PSM | 09/26/2026 | 0 | 0 | 654.9 | 1309.8 | 0 | 0 |   |
| INV | 48205 | C-1150 | WC-663352-26 | SLC | 09/18/2026 | 0 | 0 | 0 | 321.16 | 0 | 0 |   |
| INV | 48206 | C-1279 | WC-807615-26 | SLC | 09/18/2026 | 0 | 0 | 0 | 533.32 | 0 | 0 |   |
| RET | 48209 | C-1309 | GC629373-01 | GCI | 06/15/2026 | -2873 | 0 | -430.95 | 0 | 0 | 0 |   |
| INV | 48210 | C-1119 | TF65-586017 | TCF | 03/21/2026 | 0 | 0 | 95.4 | 190.8 | 0 | 0 |   |
| INV | 48214 | C-1226 | TF31-311726 | TCF | 09/29/2026 | 2321 | 0 | 336.9 | 336.9 | 0 | 0 |   |
| INV | 48216 | C-1062 | PSM-PROP-101431 | PSM | 09/22/2026 | 0 | 0 | 662.63 | 1325.26 | 0 | 0 |   |
| INV | 48217 | C-1128 | TF95-347329 | TCF | 09/22/2026 | 0 | 0 | 657.13 | 1314.26 | 0 | 0 |   |
| INV | 48219 | C-1159 | HS346776 | HRS | 10/04/2026 | 0 | 0 | 184.5 | 369 | 0 | 0 |   |
| INV | 48220 | C-1258 | BW-PROP-516689 | BWW | 09/27/2026 | 8468.12 | 0 | 748.03 | 748.03 | 500 | 500 |   |
| INV | 48222 | C-1077 | BW-PROP-368903 | BWW | 05/06/2026 | 0 | 0 | 195.78 | 391.56 | 0 | 0 |   |
| INV | 48225 | C-1129 | TF25-203350 | TCF | 10/01/2026 | 0 | 0 | 582.14 | 1164.28 | 0 | 0 |   |
| INV | 48229 | C-1076 | PSM-PROP-745992 | PSM | 10/06/2026 | 0 | 0 | 1088.96 | 2177.92 | 0 | 0 |   |
| INV | 48232 | C-1083 | BW-GL-458251 | BWW | 09/24/2026 | 0 | 0 | 538.32 | 1076.64 | 750 | 1500 |   |
| INV | 48233 | C-1100 | PSM-PKG-830963 | PSM | 09/24/2026 | 0 | 0 | 930.19 | 1860.38 | 0 | 0 |   |
| INV | 48234 | C-1114 | GC522762-07 | GCI | 09/24/2026 | 0 | 0 | 1516.76 | 3033.52 | 0 | 0 |   |

… (130 more rows in the original file)

**Sheet: Bank rec**

| Bank reconciliation, October 31, 2026 |   |   |   |   |
|---|---|---|---|---|
| First Arroyo Bank, premium trust account ending 7702 |   |   |   |   |
| Date / ref |   | Amount | Total | Note |
| 10/31 | Balance per bank statement |   | 223039 | Closing balance, statement page 2 |
| D10-20 | Add: deposit of 10/30 not yet credited | 73980.1 |   | 12 checks. Should be on the first November statement day |
|   | Less: outstanding checks |   |   |   |
| 22020 | 10/08 Lincoln Blvd Dental Group, return premium | -3184 |   |   |
| 22022 | 10/28 Lankershim Auto Body, return premium | -1233.37 |   | Short by 261.63; see Refunds and deposits |
| 22023 | 10/29 Hartsell Surety Company, October bonds | -3858.55 |   | Not yet on the Hartsell statement |
| 20417 | 03/14/2023 Rosalind Tamayo | -1186.4 |   | Over six months old |
| 20533 | 05/26/2023 Larchmont Frame &amp; Mirror | -742.15 |   | Over six months old |
| 21102 | 08/19/2024 Garnet Street Studios LLC | -318 |   | Over six months old |
| 21688 | 07/08/2025 Dockside Net &amp; Rope Co. | -1904.62 |   | Over six months old |
| 21975 | 03/20/2026 Hyperion Pool Service | -566.3 |   | Over six months old |
|   | Deposits in transit less outstanding checks |   | 60986.7 |   |
|   | Reconciled balance with all eight checks outstanding |   | 284025 |   |
|   | Add back: the five old checks, voided and owed again in 2020 |   | 4717.47 | Keelson already voided these on 10/1. Place stop payments at First Arroyo so they cannot clear |
|   | Trust cash, corrected (1010) |   | 288743 |   |
| From the ledgers to the same figure |   |   |   |   |
|   |   | Keelson | LedgerMate |   |
|   | Balance per ledger, 10/31 | 280021 | 280021 | Equal only because JE-1031-SL forced it |
|   | Reverse JE-1031-SL | 19455.9 | 0 | 4,717.47 old checks + 11,386.20 direct bill commission + 3,352.22 San Lucas draw |
|   | San Lucas draw 10/15: bank 41,902.75, Keelson 38,550.53 | -3352.22 | 0 | Keelson took 8% commission off; San Lucas draws gross |
|   | Pacific Sierra direct bill commission, ACH 10/22 | 0 | 11386.2 | Never entered in LedgerMate |
|   | Elysian Market check 1954 returned unpaid 10/29 | -7328.25 | -7328.25 | Not booked in either system. Invoice 48123 is open again |
|   | Returned item fee 10/29 and analysis charge 10/30 | -53.5 | -53.5 | 15.00 + 38.50. Agency cost, not client money |
|   | Five old checks voided and owed again | 0 | 4717.47 | Already voided in Keelson |
|   | Trust cash, corrected (1010) | 288743 | 288743 |   |
|   | Difference from the bank side | 0 | 0 |   |
| Every line on the October bank statement was matched to the ledgers. The items above are the only ones that did not match. The November statement was not in the folder, so clearance of D10-20 is still to be confirmed. OB-4 does not load checks or deposits, so carry D10-20 and checks 22020, 22022 … |   |   |   |   |

**Sheet: Bridge**

| Bridge: Keelson's October 31 trial balance to the corrected one |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Debit positive, credit (negative). Each cause adds across to zero. Amounts come from the Bridge detail sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref |   | 1010<br>Premium trust cash | 1200<br>Client receivable | 2010<br>Carrier payable | 2020<br>Return premium payable | 2030<br>Client deposits / unapplied | 2100<br>Due to operating - commission | 2110<br>Due to operating - broker fees | 2900<br>Conversion suspense | 3010<br>Agency funds in trust | 4900<br>Miscellaneous income | Check |
|   | Keelson trial balance, as printed | 280021 | 302935 | -527906 | -4002.05 | -412.5 | -32770.8 | -1000 | 7852.89 | -20000 | -4717.47 | 0 |
| A1 | Load: part payments left out, so receivables came in at the full bill | 0 | -18061.1 | 0 | 0 | 0 | 0 | 0 | 18061.1 | 0 | 0 | 0 |
| A2 | Load: signs stripped from five September cancellations; refunds became receivables | 0 | -13845 | 0 | -13845 | 0 | 4214.26 | 0 | 23475.7 | 0 | 0 | 0 |
| A3 | Load: commission and fees already moved by 9/30 left blank | 0 | 0 | 0 | 0 | 0 | 27133.8 | 2800 | -29933.8 | 0 | 0 | 0 |
| B1 | San Lucas set up as Net; the company is owed gross and pays commission direct | -3352.22 | 0 | -8330.42 | 0 | 0 | 11682.6 | 0 | 0 | 0 | 0 | 0 |
| B2 | Commission worked out on tax and fees as well as premium (Brightwater, Tri-County) | 0 | 0 | -1438.11 | 0 | 0 | 1438.11 | 0 | 0 | 0 | 0 | 0 |
| B3 | Golden Coast auto: 12.5% used on terms that began before 10/1/2026 | 0 | 0 | 439.58 | 0 | 0 | -439.58 | 0 | 0 | 0 | 0 | 0 |
| B4 | October cancellations: refund recorded net of commission instead of gross | 0 | 0 | 0 | -3499.46 | 0 | 3499.46 | 0 | 0 | 0 | 0 | 0 |
| C1 | Boyle Heights refund auto-applied to the new Tri-County invoice | 0 | 8000.62 | 0 | -8000.62 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C2 | Ocean Park deposit on an unbound quote auto-applied to invoice 48355 | 0 | 6250 | 0 | 0 | -6250 | 0 | 0 | 0 | 0 | 0 | 0 |
| C3 | Five uncashed refund checks written off to income | 0 | 0 | 0 | -4717.47 | 0 | 0 | 0 | 0 | 0 | 4717.47 | 0 |
| D1 | Elysian Market check returned unpaid, not booked | -7328.25 | 7328.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D2 | October bank charges, not booked | -53.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 53.5 | 0 | 0 |
| D3 | JE-1031-SL, the entry that forced cash to agree, reversed | 19455.9 | 0 | 0 | 0 | 0 | 0 | 0 | -19455.9 | 0 | 0 | 0 |
|   | Total corrections | 8721.92 | -10327.2 | -9328.95 | -30062.5 | -6250 | 47528.7 | 2800 | -7852.89 | 53.5 | 4717.47 |   |
|   | Corrected trial balance | 288743 | 292608 | -537235 | -34064.6 | -6662.5 | 14757.9 | 1800 | 0 | -19946.5 | 0 |   |
|   | Trial balance sheet | 288743 | 292608 | -537235 | -34064.6 | -6662.5 | 14757.9 | 1800 | 0 | -19946.5 | 0 |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| What was in suspense (2900) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Part payments left out of the load (A1) | -18061.1 |   |   |   |   |   |   |   |   |   |   |
|   | September cancellations loaded with the wrong sign (A2) | -23475.7 |   |   |   |   |   |   |   |   |   |   |
|   | Commission and fees already moved, left blank (A3) | 29933.8 |   |   |   |   |   |   |   |   |   |   |
|   | Posted to 2900 by the load on 9/30; load log shows (11,603.00) | -11603 |   |   |   |   |   |   |   |   |   |   |
|   | JE-1031-SL: old checks Keelson voided (right to void, wrong account) | 4717.47 |   |   |   |   |   |   |   |   |   |   |
|   | JE-1031-SL: direct bill commission, really in the bank; missing from LedgerMate | 11386.2 |   |   |   |   |   |   |   |   |   |   |
|   | JE-1031-SL: San Lucas draw understated in Keelson; a real difference | 3352.22 |   |   |   |   |   |   |   |   |   |   |
|   | Balance in 2900 at 10/31 | 7852.89 |   |   |   |   |   |   |   |   |   |   |
|   | None of this is a rounding or first-load difference, so it should not be written off as Keelson support suggests. Every dollar belongs to an account above. |   |   |   |   |   |   |   |   |   |   |   |
| Cross-check: LedgerMate to the same trial balance |   |   |   |   |   |   |   |   |   |   |   |   |
|   | LedgerMate trial balance, as printed | 280021 | 285279 | -534064 | -29347.1 | -6662.5 | 22973.6 | 1800 | 0 | -20000 | 0 | 0 |
|   | Golden Coast auto terms from 10/1/2026 are 12.5% (Amendment 3); LedgerMate used 15% | 0 | 0 | -3170.49 | 0 | 0 | 3170.49 | 0 | 0 | 0 | 0 | 0 |
|   | Direct bill commission banked in trust 10/22, not entered | 11386.2 | 0 | 0 | 0 | 0 | -11386.2 | 0 | 0 | 0 | 0 | 0 |
|   | Elysian Market check returned | -7328.25 | 7328.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Bank charges | -53.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 53.5 | 0 | 0 |
|   | Old checks voided and owed again | 4717.47 | 0 | 0 | -4717.47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Corrected trial balance | 288743 | 292608 | -537235 | -34064.6 | -6662.5 | 14757.9 | 1800 | 0 | -19946.5 | 0 |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
|   | Calloway 10/14 funding: LedgerMate credits 17,955.00 to 48285 and 12,840.00 to 48292. The advice shows the reverse, as Keelson has it. The two invoices net out in 1200, so it changes no total, but both clients are paid in full, not one over and one under by 5,115.00. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Transfer support**

| October transfer: support for the figure |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Commission and broker fees between the trust account and operating |   |   |   |   |   |   |
| The figure |   |   |   |   |   |   |
| Move from trust to operating for October | 0 |   |   |   |   |   |
| Operating to return to trust | 54313.4 |   |   |   |   |   |
| Operating was entitled to 69,473.73 for October. Batch TB-0001 had already moved 123,787.16 on October 20. Batch TB-0002 (33,770.80) must not be released. |   |   |   |   |   |   |
| 1. What operating was entitled to, by company |   |   |   |   |   |   |
| Company | Commission earned to 10/31 | Broker fees earned to 10/31 | Moved by 9/30 | Moved 10/20 in TB-0001 | To return / (still to move) | Earned in October |
| Pacific Sierra Mutual | 30586.5 | 0 | 8877.31 | 33155 | 11445.8 | 21709.2 |
| Golden Coast Indemnity | 21033.4 | 0 | 8002.47 | 33878.6 | 20847.7 | 13030.9 |
| Tri-County Fire &amp; Marine | 7410.59 | 0 | 3772.18 | 13534 | 9895.58 | 3638.41 |
| San Lucas Casualty (none through trust) | 0 | 0 | 0 | 8341.94 | 8341.94 | 0 |
| Hartsell Surety | 2485.08 | 0 | 1198.88 | 2834.76 | 1548.56 | 1286.2 |
| Brightwater Wholesale | 16605.8 | 9900 | 8082.97 | 32042.9 | 13620 | 18422.8 |
| Direct bill commission banked in trust 10/22 | 11386.2 | 0 | 0 | 0 | -11386.2 | 11386.2 |
| Total | 89507.5 | 9900 | 29933.8 | 123787 | 54313.4 | 69473.7 |
| 2. The October sum |   |   |   |   |   |   |
| Agency bill commission earned in October, after returned commission of 3,499.46 | 50987.5 |   |   |   |   |   |
| Broker fees received in October | 7100 |   |   |   |   |   |
| Direct bill commission banked in trust by mistake | 11386.2 |   |   |   |   |   |
| Due to operating for October | 69473.7 |   |   |   |   |   |
| Moved to operating 10/20 (TB-0001, agrees to bank) | 123787 |   |   |   |   |   |
| Operating to return to trust | 54313.4 |   |   |   |   |   |
| 3. From Keelson's queued batch to this figure |   |   |   |   |   |   |
| Batch TB-0002 as queued | 33770.8 |   |   |   |   |   |
| Sent twice: September commission and fees already moved, and five cancellations with the sign lost | -34148.1 | A2, A3 |   |   |   |   |
| Clients have not paid, so it is not earned yet | -37755.5 | Invoice detail |   |   |   |   |
| San Lucas: commission is paid direct to operating, never through trust | -11682.6 | B1 |   |   |   |   |
| Commission owed back on October cancellations, not deducted | -3499.46 | B4 |   |   |   |   |
| Commission taken on tax and fees | -1438.11 | B2 |   |   |   |   |
| Golden Coast older terms are 15%: operating was given too little | 439.58 | B3 |   |   |   |   |
| Move / (return) | -54313.4 | Agrees to section 2 |   |   |   |   |
| 4. Tie to the corrected trial balance |   |   |   |   |   |   |
| 2100 and 2110, debit balances | 16557.9 |   |   |   |   |   |
| Commission and fees billed but not earned until clients pay | 37755.5 |   |   |   |   |   |
| Operating to return to trust | 54313.4 | Agrees to section 2 |   |   |   |   |
| 5. Procedure F-12 test, at 10/31 |   |   |   |   |   |   |
|   | Before the return | After the return |   |   |   |   |
| Trust cash | 288743 | 343056 |   |   |   |   |
| Client receivable | 292608 | 292608 |   |   |   |   |
| Owed to companies and clients (2010, 2020, 2030) | -577962 | -577962 |   |   |   |   |
| Over / (short) | 3388.6 | 57702 |   |   |   |   |
| The test passes even with 54,313.43 of trust money sitting in operating, because it counts unpaid client bills as if they were cash. It should not be used on its own to clear a transfer. |   |   |   |   |   |   |
| 6. Judgment, and what would change the number |   |   |   |   |   |   |
| Pacific Sierra and Tri-County let us keep commission in proportion to what the client has paid. The figure does that, as September did. Waiting for full payment, as Keelson will from now on, would raise the return by 849.08 (invoices 48251, 48281, 48365) until those clients pay. |   |   |   |   |   |   |
| Golden Coast, Hartsell and Brightwater pay commission only once the client has paid in full, so part-paid invoices count as nothing. Broker fees count last, after premium, tax and company fees. |   |   |   |   |   |   |
| Boyle Heights invoice 48342 counts as unpaid. No cash came in and the refund that Keelson applied to it belongs first to Calloway. |   |   |   |   |   |   |
| The 53.50 of bank charges is separate: it is not commission. Operating should repay it to bring the agency money in trust back to 20,000.00. |   |   |   |   |   |   |
| The figure assumes no transfer either way since October 31. Check the November bank activity before money moves. |   |   |   |   |   |   |
| Broker fees need a signed fee agreement on file (F-12, section 2). The agreements were not in the folder. |   |   |   |   |   |   |

**Sheet: Settings**

| Settings for Scott Gordon |   |   |   |   |   |
|---|---|---|---|---|---|
| One list, to be keyed in one go and saved before the reload. Keelson does not restate what is already posted. |   |   |   |   |   |
| A. First, by Tuesday November 17 |   |   |   |   |   |
| # | Setting | From | To | Why | When |
| 1 | Batch TB-0002 (status, not a setting) | Queued | Hold | 33,770.80 goes to the bank by itself at 6:00 p.m. on Friday November 20. The reset cancels it, but hold it now in case the reset is late. | Before anything else |
| 2 | transfer.auto\_release | true | false | No transfer should leave trust without someone releasing it. | Same time |
| 3 | ledger.auto\_hard\_close | true | false | October hard-closes for good at midnight on November 20. After that Keelson cannot be reset or the load replaced. | Same time. Leave off until the first month end after go-live is signed off |
| B. Change before the reload |   |   |   |   |   |
| # | Setting | From | To | Why | When |
| 4 | revenue.revenue\_release | OnInvoice | OnPaidInFull | One value covers all companies. Golden Coast 4(e), Hartsell 3.4 and Brightwater 9 allow commission only when paid in full. Pacific Sierra 6.4 and Tri-County 10 allow it as collected, so this is a little slow for them but never early. OnReceiptProRata would breach three agreements; OnCarrierRemit … | Before reload |
| 5 | revenue.commission\_basis | InvoiceTotal | PremiumOnly | Commission is on premium only (Brightwater 9, Tri-County 10). Cause B2. | Before reload |
| 6 | revenue.rate\_date\_basis | InvoiceDate | PolicyEffectiveDate | Golden Coast Amendment 3 goes by when the policy term began. Five October invoices were on older terms. Cause B3. | Before reload |
| 7 | revenue.return\_premium\_basis | NetOfCommission | Gross | The client is owed the full return premium and we give back our commission (Pacific Sierra 7.2, Golden Coast 4(g), Tri-County 12). Cause B4. | Before reload |
| 8 | carriers\[SLC\].remit\_basis | Net | Gross | San Lucas 5.1, 5.2 and 5.5: pay the full premium; commission comes to operating separately. Cause B1. | Before reload |
| 9 | cash.auto\_apply\_credits | All | Off | DepositsOnly is not enough: it would still have used the Ocean Park deposit. Causes C1, C2. | Before reload |
| 10 | checks.stale\_action | WriteOff | Reinstate | An uncashed refund is still the client's money. Cause C3. F-12 section 4 needs to change to match. | Before reload |
| 11 | cash.direct\_bill\_bank\_account | 1010 | 1110 | Direct bill commission belongs in operating (F-12 section 1). Pacific Sierra and Tri-County must also be given the new bank details; the setting does not tell them. | Before reload |
| 12 | load.unsigned\_amounts | true | false | Stripped the minus signs from five cancellations. Cause A2. | Before reload |
| 13 | load.out\_of\_balance\_action | PostToSuspense | Reject | An unbalanced file should stop, not land in 2900. | Before reload |
| 14 | load.require\_comm\_xfer | false | true | A blank made Keelson send September commission again. Cause A3. | Before reload |
| 15 | transfer.notify | sluna@cahuengapacific.org | Zachary Haddad and Yolanda Mitchell | Steven has moved to Fresno. Use their directory addresses. | Before reload |
| C. Leave alone |   |   |   |   |   |
|   | Setting | Keep at |   | Why |   |
|   | carriers\[GCI\] CAUTO rates | 15.0% to 9/30/2026; 12.5% from 10/1/2026 |   | Both rows are right (Amendment 3, and the Golden Coast statement agrees). Do not put 15% back. Only the date rule was wrong. |   |
|   | cash.premium\_finance\_import | enabled, match on FinanceAgreementNo |   | The 10/14 import was right. LedgerMate had the two Alameda accounts crossed. Advice 44-10381: Alameda Produce 12,840.00, Alameda Street 17,955.00. |   |
|   | cash.receipt\_order | premium, tax, carrier fee, broker fee |   | Matches F-12 section 2. |   |
|   | carriers\[\] remit\_basis, all but SLC | Net |   | Their agreements let us keep commission out of the premium. |   |
|   | All other commission rates | as exported |   | Agree to the agreements and to every October statement line. |   |
|   | cash.trust\_bank\_account | 1010 |   | Agency bill money belongs in trust. |   |
|   | checks.stale\_after\_days | 180 |   | Only what happens after 180 days was wrong. |   |
|   | 2900 balance | do not write off |   | Support's "small balance is normal" does not apply. It is fully explained on the Bridge sheet. |   |
| D. Order of work |   |   |   |   |   |
|   | Step | Who | By | Detail |   |
| 1 | Hold the batch, turn off both automatic actions | Scott | Tue Nov 17 | Section A. |   |
| 2 | Export November from Keelson | Scott | Wed Nov 18 | GL detail and open items. The reset deletes everything after the load, including November. |   |
| 3 | Key section B and send a new config export | Scott | Wed Nov 18 | Zachary checks it against this list. |   |
| 4 | Raise the reset ticket | Scott | Wed Nov 18 | Takes up to two business days, so this is the last safe day before October locks on Friday. |   |
| 5 | Confirm reset is done | Scott | Fri Nov 20 | If not done by 6:00 p.m., confirm the batch is still on Hold and October still Open. |   |
| 6 | Load OB-4 at 10/31/2026 | Scott, Zachary | Mon Nov 23 | Trial balance must match the Trial balance sheet on every account, 2900 at zero, no warnings. |   |
| 7 | Re-key November, including the return from operating | Zachary | Mon Nov 30 | Post the return by invoice, using the last columns of Invoice detail. |   |
| 8 | Reconcile November 30 and confirm in writing | Zachary, Yolanda | Tue Dec 1 | Guide section 6: cash to bank, 1200/2010/2020 to open items, 2900 zero. After activation the load cannot be replaced. |   |
| E. Ask Keelson support before loading |   |   |   |   |   |
|   | •  The rate rows list NEW, REN and END but not cancellations (CAN). With return premiums set to Gross, confirm Keelson still finds a rate, and test one cancellation. |   |   |   |   |
|   | •  How to post money returned from operating against individual invoices, so Keelson does not treat that commission as still moved. The guide does not say. |   |   |   |   |
|   | •  Whether the first period (2026-10 in the export) needs resetting when the load date moves to October 31. |   |   |   |   |
|   | •  Who may release transfers. Scott holds both admin and Approver rights, so one person can change a setting and release the money. Suggest Approver goes to Yolanda. |   |   |   |   |

**Sheet: Company tie-out**

| Owed to companies (2010): tie-out to October statements |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Due November 15, 2026, whether or not the client has paid |   |   |   |   |   |   |   |
| Company | Statement balance | Not on statement | Paid, not on statement | Corrected 2010 | Difference | Keelson 2010 as printed | Note |
| Pacific Sierra Mutual | 146121 | 0 | 0 | 146121 | 0 | 146121 |   |
| Golden Coast Indemnity | 148898 | 9127.78 | 0 | 158026 | 0 | 158466 | Statement cut off 10/29. Invoice 48442, Vernon Restaurant Group, entered 10/30: 9,127.78 is on top of the statement |
| Tri-County Fire &amp; Marine | 36059.1 | 0 | 0 | 36059.1 | 0 | 35959.7 | Keelson took commission on policy fees |
| San Lucas Casualty | 104130 | 0 | 0 | 104130 | 0 | 95799.8 | Drawn by ACH from trust on the 15th, gross. Keelson shows it net |
| Hartsell Surety | 7041.17 | 0 | -3858.55 | 3182.62 | 0 | 3182.62 | Check 22023 of 10/29 for four October bonds |
| Brightwater Wholesale | 89715.8 | 0 | 0 | 89715.8 | 0 | 88377.1 | Keelson took commission on tax and fees |
| Total | 531966 | 9127.78 | -3858.55 | 537235 | 0 | 527906 |   |
| Premium, commission rate, commission and net on all 110 statement lines were agreed to the invoice detail with no differences. That includes Golden Coast at 12.5% on terms from October 1 and 15% on older ones. |   |   |   |   |   |   |   |
| If the November 15 payments were made from either system's payables, they were off: LedgerMate would underpay Golden Coast by 3,170.49 and Keelson would underpay the other lines shown here. Compare what was paid with the Corrected 2010 column. |   |   |   |   |   |   |   |
| Cash cover: trust held 288,742.86 at October 31 against 537,234.82 due November 15. The gap of 248,491.96 had to come from client receipts in the first half of November. |   |   |   |   |   |   |   |

**Sheet: Refunds and deposits**

| Owed to clients: return premiums (2020) and unapplied money (2030) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| At October 31. Anything paid in November is not reflected here. |   |   |   |   |   |   |   |
| Return premiums payable (2020) |   |   |   |   |   |   |   |
| Invoice / ref | Client | Company | Pay to | Full return premium | Already paid | Still owed | Note |
| 48209 | Wilmington Courier Service | GCI | Client | 2873 | 0 | 2873 | September cancellation. The company had already credited us by 9/30, so the refund is past the 10 business days in F-12 |
| 48259 | Harbor Gateway Roofing Co | GCI | Client | 4627 | 0 | 4627 | September cancellation. The company had already credited us by 9/30, so the refund is past the 10 business days in F-12 |
| 48284 | Del Rey Sign Co | GCI | Client | 5382 | 0 | 5382 | Credit taken 10/15; refund was due by 10/29 |
| 48315 | Van Nuys Cabinet Shop | PSM | Client | 2763 | 0 | 2763 | Credit taken 10/15; refund was due by 10/29 |
| 48341 | Leimert Market LLC | PSM | Client | 4028 | 0 | 4028 | Credit taken 10/15; refund was due by 10/29 |
| 48330 | Lankershim Auto Body | TCF | Client | 1495 | 1233.37 | 261.63 | Check 22022 was printed net of our commission. Client is owed the rest |
| 48305 | Boyle Heights Cold Storage LLC | PSM | Calloway Premium Finance Corp | 7216.88 | 0 | 7216.88 | Agreement CPF-598226. The borrower assigned unearned premium to Calloway. Get a current payoff figure first |
| 48305-2 | Boyle Heights Cold Storage LLC | PSM | Client | 2195.62 | 0 | 2195.62 | What is left of 9,412.50. Can go toward invoice 48342 if the client asks in writing; until then it is owed to the client |
| CK20417 | Rosalind Tamayo | PSM | Rosalind Tamayo | 1186.4 | 0 | 1186.4 | Check 20417 of 03/14/2023, PSM-PROP-281144. More than three years old: take advice on unclaimed property |
| CK20533 | Larchmont Frame &amp; Mirror | TCF | Larchmont Frame &amp; Mirror | 742.15 | 0 | 742.15 | Check 20533 of 05/26/2023, TF31-604418. More than three years old: take advice on unclaimed property |
| CK21102 | Garnet Street Studios LLC | GCI | Garnet Street Studios LLC | 318 | 0 | 318 | Check 21102 of 08/19/2024, GC447120-02. Trace the payee and reissue |
| CK21688 | Dockside Net &amp; Rope Co. | PSM | Dockside Net &amp; Rope Co. | 1904.62 | 0 | 1904.62 | Check 21688 of 07/08/2025, PSM-PKG-518830. Trace the payee and reissue |
| CK21975 | Hyperion Pool Service | GCI | Hyperion Pool Service | 566.3 | 0 | 566.3 | Check 21975 of 03/20/2026, GC610377-05. Trace the payee and reissue |
|   | Total |   |   | 35298 | 1233.37 | 34064.6 |   |
|   | October 31 trial balance |   |   |   |   | 34064.6 |   |
|   | Overdue refunds, without the five old checks |   |   |   |   | 29347.1 |   |
| Unapplied client money (2030) |   |   |   |   |   |   |   |
| Client ID | Client |   |   | Amount |   |   | Note |
| C-1017 | Vermont Ave Dental Associates |   |   | 412.5 |   |   | Overpaid a September invoice 9/18. Ask whether to refund or hold for renewal |
| C-1614 | Ocean Park Catering Co. |   |   | 6250 |   |   | Deposit on a liquor liability quote wanted for 12/1. Not bound. Hold; do not use on invoice 48355 |
|   | Total |   |   | 6662.5 |   |   |   |

**Sheet: Invoice detail**

| Every invoice open at September 30 or billed in October |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source for the OB-4 rows and the transfer figure. Black = calculated, blue = from the exports. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice | Set | Client ID | Client | Co. | Policy | Line | Trans | Term eff | Premium | SL tax &amp; stamp | Co/MGA fee | Broker fee | Total billed | Comm rate | Commission |
| 48110 | Sep load | C-1287 | NORMANDIE MEDICAL SUPPLY | GCI | GC109899-06 | UMB | REN | 2026-08-06 | 3415 | 0 | 0 | 0 | 3415 | 0.1 | 341.5 |
| 48111 | Sep load | C-1291 | VAN NUYS MACHINE WORKS | TCF | TF65-706907 | IM | REN | 2026-08-10 | 1975 | 0 | 0 | 0 | 1975 | 0.15 | 296.25 |
| 48114 | Sep load | C-1290 | EL SERENO COLD STORAGE | PSM | PSM-PROP-663231 | PROP | REN | 2026-08-12 | 5180 | 0 | 0 | 0 | 5180 | 0.15 | 777 |
| 48115 | Sep load | C-1286 | WILMINGTON PRINT WORKS | TCF | TF57-263171 | BOP | REN | 2026-08-25 | 2860 | 0 | 75 | 0 | 2935 | 0.175 | 500.5 |
| 48116 | Sep load | C-1060 | TUJUNGA COURIER SERVICE | TCF | TF28-264532 | IM | REN | 2026-08-31 | 2826.5 | 0 | 0 | 0 | 2826.5 | 0.15 | 423.98 |
| 48117 | Sep load | C-1130 | HUNTINGTON DR CABINET SHOP | GCI | GC562181-07 | CAUTO | NEW | 2026-08-31 | 6860 | 0 | 0 | 0 | 6860 | 0.15 | 1029 |
| 48118 | Sep load | C-1275 | WESTLAKE ELECTRIC INC | BWW | BW-PROP-528409 | EPROP | NEW | 2026-08-31 | 5595 | 177.92 | 500 | 350 | 6622.92 | 0.1 | 559.5 |
| 48119 | Sep load | C-1280 | CESAR CHAVEZ AVE VETERINARY CLINIC | BWW | BW-PROP-904110 | EPROP | REN | 2026-09-03 | 4185 | 133.08 | 250 | 500 | 5068.08 | 0.1 | 418.5 |
| 48121 | Sep load | C-1063 | EASTLAKE MACHINE WORKS | TCF | TF12-884959 | IM | NEW | 2026-09-07 | 1497.25 | 0 | 0 | 0 | 1497.25 | 0.15 | 224.59 |
| 48122 | Sep load | C-1171 | NORMANDIE COURIER SERVICE | PSM | PSM-PKG-753496 | PKG | REN | 2026-09-07 | 7573.75 | 0 | 0 | 0 | 7573.75 | 0.15 | 1136.06 |
| 48123 | Sep load | C-1239 | ELYSIAN MARKET LLC | GCI | GC942875-02 | CAUTO | NEW | 2026-09-05 | 7328.25 | 0 | 0 | 0 | 7328.25 | 0.15 | 1099.24 |
| 48126 | Sep load | C-1045 | DEL REY MEDICAL SUPPLY | GCI | GC723678-03 | CAUTO | REN | 2026-09-08 | 6128.5 | 0 | 0 | 0 | 6128.5 | 0.15 | 919.28 |
| 48127 | Sep load | C-1074 | EASTLAKE NURSERY | BWW | BW-PROP-846333 | EPROP | NEW | 2026-09-11 | 5098.75 | 162.14 | 500 | 250 | 6010.89 | 0.1 | 509.88 |
| 48128 | Sep load | C-1080 | FLORENCE AVE NURSERY | GCI | GC568563-06 | UMB | END | 2026-03-27 | 1041.75 | 0 | 0 | 0 | 1041.75 | 0.1 | 104.18 |
| 48129 | Sep load | C-1270 | HUNTINGTON DR FOOD TRUCKS LLC | SLC | WC-383319-26 | WC | END | 2026-06-25 | 1402 | 0 | 0 | 0 | 1402 | 0.08 | 112.16 |
| 48130 | Sep load | C-1082 | SEPULVEDA COURIER SERVICE | HRS | HS302548 | BOND | REN | 2026-09-12 | 1850 | 0 | 0 | 0 | 1850 | 0.25 | 462.5 |
| 48131 | Sep load | C-1135 | NORMANDIE JANITORIAL | TCF | TF36-250184 | BOP | REN | 2026-09-04 | 3463 | 0 | 75 | 0 | 3538 | 0.175 | 606.03 |
| 48132 | Sep load | C-1216 | HOOVER ST PLUMBING &amp; DRAIN | PSM | PSM-PKG-792500 | PKG | NEW | 2026-09-07 | 7518 | 0 | 0 | 0 | 7518 | 0.15 | 1127.7 |
| 48133 | Sep load | C-1304 | ELYSIAN PLUMBING &amp; DRAIN | TCF | TF37-775153 | BOP | CAN | 2026-04-29 | -1215 | 0 | 0 | 0 | -1215 | 0.175 | -212.63 |
| 48134 | Sep load | C-1151 | ARROYO SECO FOOD TRUCKS LLC | GCI | GC295412-02 | CAUTO | REN | 2026-09-08 | 10214.5 | 0 | 0 | 0 | 10214.5 | 0.15 | 1532.18 |
| 48135 | Sep load | C-1254 | HARBOR GATEWAY DENTAL GROUP | GCI | GC484670-07 | UMB | NEW | 2026-09-08 | 3013.25 | 0 | 0 | 0 | 3013.25 | 0.1 | 301.33 |
| 48136 | Sep load | C-1182 | CRENSHAW RESTAURANT GROUP | BWW | BW-GL-647027 | EGL | REN | 2026-09-20 | 9436.5 | 300.08 | 300 | 350 | 10386.6 | 0.12 | 1132.38 |
| 48137 | Sep load | C-1193 | ELYSIAN GLASS INC | TCF | TF61-603513 | IM | NEW | 2026-09-08 | 2814 | 0 | 75 | 0 | 2889 | 0.15 | 422.1 |
| 48138 | Sep load | C-1262 | ATWATER MACHINE WORKS | TCF | TF63-381041 | IM | REN | 2026-09-08 | 1156.25 | 0 | 75 | 0 | 1231.25 | 0.15 | 173.44 |
| 48139 | Sep load | C-1093 | EL SERENO DENTAL GROUP | BWW | BW-GL-314835 | EGL | REN | 2026-09-09 | 6003 | 190.9 | 500 | 250 | 6943.9 | 0.12 | 720.36 |
| 48141 | Sep load | C-1164 | RESEDA CABINET SHOP | GCI | GC374031-00 | UMB | REN | 2026-09-21 | 3876.5 | 0 | 0 | 0 | 3876.5 | 0.1 | 387.65 |
| 48144 | Sep load | C-1177 | VERMONT AVE AUTO BODY | PSM | PSM-PROP-431136 | PROP | NEW | 2026-09-21 | 6240.25 | 0 | 0 | 0 | 6240.25 | 0.15 | 936.04 |
| 48145 | Sep load | C-1246 | LINCOLN BLVD RESTAURANT GROUP | SLC | WC-990214-26 | WC | END | 2026-07-31 | 1760.5 | 0 | 0 | 0 | 1760.5 | 0.08 | 140.84 |
| 48146 | Sep load | C-1269 | HOOVER ST FRAMING CONTRACTORS | TCF | TF66-939036 | IM | NEW | 2026-09-14 | 2694.75 | 0 | 0 | 0 | 2694.75 | 0.15 | 404.21 |
| 48147 | Sep load | C-1296 | LINCOLN BLVD DENTAL GROUP | PSM | PSM-PKG-918325 | PKG | CAN | 2026-01-03 | -3184 | 0 | 0 | 0 | -3184 | 0.15 | -477.6 |
| 48148 | Sep load | C-1050 | WESTLAKE RESTAURANT GROUP | TCF | TF72-994844 | BOP | END | 2026-02-22 | 881.5 | 0 | 0 | 0 | 881.5 | 0.175 | 154.26 |
| 48149 | Sep load | C-1147 | SLAUSON PALLET &amp; CRATE | TCF | TF69-238982 | BOP | REN | 2026-09-10 | 2832 | 0 | 0 | 0 | 2832 | 0.175 | 495.6 |
| 48150 | Sep load | C-1237 | TUJUNGA COLD STORAGE | PSM | PSM-PKG-374620 | PKG | REN | 2026-09-11 | 8852 | 0 | 0 | 0 | 8852 | 0.15 | 1327.8 |
| 48152 | Sep load | C-1251 | RAMPART UPHOLSTERY | TCF | TF34-819903 | BOP | END | 2026-01-07 | 1053 | 0 | 0 | 0 | 1053 | 0.175 | 184.28 |
| 48155 | Sep load | C-1273 | ECHO MEDICAL SUPPLY | GCI | GC686082-00 | CAUTO | REN | 2026-09-10 | 7196.5 | 0 | 0 | 0 | 7196.5 | 0.15 | 1079.48 |
| 48156 | Sep load | C-1137 | FLORENCE AVE PLUMBING &amp; DRAIN | BWW | BW-GL-658992 | EGL | REN | 2026-09-23 | 6101.25 | 194.02 | 250 | 350 | 6895.27 | 0.12 | 732.15 |
| 48157 | Sep load | C-1188 | EL SERENO CABINET SHOP | GCI | GC338275-05 | CAUTO | REN | 2026-09-11 | 7627.25 | 0 | 0 | 0 | 7627.25 | 0.15 | 1144.09 |
| 48160 | Sep load | C-1241 | SAN PEDRO ST ELECTRIC INC | SLC | WC-382893-26 | WC | REN | 2026-09-11 | 6355.5 | 0 | 0 | 0 | 6355.5 | 0.08 | 508.44 |
| 48163 | Sep load | C-1055 | DEL REY GLASS INC | BWW | BW-GL-653214 | EGL | REN | 2026-09-14 | 6472 | 205.81 | 300 | 350 | 7327.81 | 0.12 | 776.64 |
| 48165 | Sep load | C-1069 | HOOVER ST ELECTRIC INC | GCI | GC477182-01 | UMB | REN | 2026-09-15 | 3413.75 | 0 | 0 | 0 | 3413.75 | 0.1 | 341.38 |
| 48168 | Sep load | C-1101 | ALVARADO AUTO BODY | GCI | GC687567-04 | UMB | END | 2026-02-01 | 438 | 0 | 0 | 0 | 438 | 0.1 | 43.8 |
| 48169 | Sep load | C-1203 | CRENSHAW TORTILLERIA | GCI | GC694933-03 | CAUTO | REN | 2026-09-23 | 6349.5 | 0 | 0 | 0 | 6349.5 | 0.15 | 952.43 |
| 48171 | Sep load | C-1205 | ALVARADO TILE &amp; STONE | PSM | PSM-PKG-858596 | PKG | NEW | 2026-09-27 | 6673 | 0 | 0 | 0 | 6673 | 0.15 | 1000.95 |
| 48173 | Sep load | C-1255 | SEPULVEDA COLD STORAGE | GCI | GC839012-04 | CAUTO | END | 2026-07-05 | 1099 | 0 | 0 | 0 | 1099 | 0.15 | 164.85 |
| 48174 | Sep load | C-1260 | VERMONT AVE FOOD TRUCKS LLC | BWW | BW-PROP-753254 | EPROP | REN | 2026-09-27 | 10319 | 328.14 | 300 | 750 | 11697.1 | 0.1 | 1031.9 |
| 48177 | Sep load | C-1278 | CRENSHAW AUTO BODY | SLC | WC-390567-26 | WC | REN | 2026-09-15 | 12920.5 | 0 | 0 | 0 | 12920.5 | 0.08 | 1033.64 |
| 48178 | Sep load | C-1123 | WESTLAKE COURIER SERVICE | HRS | HS356211 | BOND | NEW | 2026-09-17 | 2207.5 | 0 | 0 | 0 | 2207.5 | 0.25 | 551.88 |
| 48180 | Sep load | C-1206 | FIGUEROA DENTAL GROUP | TCF | TF87-416919 | BOP | END | 2026-05-16 | 582.5 | 0 | 0 | 0 | 582.5 | 0.175 | 101.94 |
| 48182 | Sep load | C-1213 | GLASSELL UPHOLSTERY | PSM | PSM-PROP-488459 | PROP | REN | 2026-09-17 | 4725 | 0 | 0 | 0 | 4725 | 0.15 | 708.75 |
| 48185 | Sep load | C-1234 | HUNTINGTON DR TORTILLERIA | PSM | PSM-PROP-987929 | PROP | END | 2026-05-30 | 871.25 | 0 | 0 | 0 | 871.25 | 0.15 | 130.69 |
| 48188 | Sep load | C-1238 | VERMONT AVE ELECTRIC INC | HRS | HS750970 | BOND | END | 2026-07-31 | 301 | 0 | 0 | 0 | 301 | 0.25 | 75.25 |
| 48191 | Sep load | C-1266 | FIGUEROA CATERING | GCI | GC170652-04 | CAUTO | NEW | 2026-09-28 | 8157 | 0 | 0 | 0 | 8157 | 0.15 | 1223.55 |
| 48192 | Sep load | C-1281 | CYPRESS PARK BAKERY | GCI | GC109947-02 | CAUTO | END | 2026-04-27 | 2513 | 0 | 0 | 0 | 2513 | 0.15 | 376.95 |
| 48193 | Sep load | C-1284 | GLASSELL TOWING | BWW | BW-PROP-392778 | EPROP | REN | 2026-09-17 | 7087.75 | 225.39 | 500 | 500 | 8313.14 | 0.1 | 708.78 |
| 48194 | Sep load | C-1068 | TUJUNGA JANITORIAL | GCI | GC651207-07 | CAUTO | NEW | 2026-09-20 | 5907 | 0 | 0 | 0 | 5907 | 0.15 | 886.05 |
| 48195 | Sep load | C-1112 | VERMONT AVE TOWING | TCF | TF43-645019 | BOP | REN | 2026-09-20 | 2084.5 | 0 | 75 | 0 | 2159.5 | 0.175 | 364.79 |
| 48196 | Sep load | C-1144 | FIGUEROA MARKET LLC | PSM | PSM-PKG-382014 | PKG | REN | 2026-09-18 | 5694.75 | 0 | 0 | 0 | 5694.75 | 0.15 | 854.21 |

… (152 more rows and more columns in the original file)

**Sheet: Bridge detail**

| Bridge detail, by invoice |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Debit positive, credit (negative) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cause | Invoice / ref | Client | What changed | 1010 | 1200 | 2010 | 2020 | 2030 | 2100 | 2110 | 2900 | 3010 | 4900 | Check |
| A1 | 48118 | WESTLAKE ELECTRIC INC | Received before 10/1, left out of the load | 0 | -1986.88 | 0 | 0 | 0 | 0 | 0 | 1986.88 | 0 | 0 | 0 |
| A1 | 48119 | CESAR CHAVEZ AVE VETERINARY CLINIC | Received before 10/1, left out of the load | 0 | -1267.02 | 0 | 0 | 0 | 0 | 0 | 1267.02 | 0 | 0 | 0 |
| A1 | 48155 | ECHO MEDICAL SUPPLY | Received before 10/1, left out of the load | 0 | -2158.95 | 0 | 0 | 0 | 0 | 0 | 2158.95 | 0 | 0 | 0 |
| A1 | 48177 | CRENSHAW AUTO BODY | Received before 10/1, left out of the load | 0 | -6460.25 | 0 | 0 | 0 | 0 | 0 | 6460.25 | 0 | 0 | 0 |
| A1 | 48192 | CYPRESS PARK BAKERY | Received before 10/1, left out of the load | 0 | -628.25 | 0 | 0 | 0 | 0 | 0 | 628.25 | 0 | 0 | 0 |
| A1 | 48193 | GLASSELL TOWING | Received before 10/1, left out of the load | 0 | -2078.29 | 0 | 0 | 0 | 0 | 0 | 2078.29 | 0 | 0 | 0 |
| A1 | 48206 | CRENSHAW UPHOLSTERY | Received before 10/1, left out of the load | 0 | -1666.63 | 0 | 0 | 0 | 0 | 0 | 1666.63 | 0 | 0 | 0 |
| A1 | 48251 | FIGUEROA TEXTILES | Received before 10/1, left out of the load | 0 | -1814.8 | 0 | 0 | 0 | 0 | 0 | 1814.8 | 0 | 0 | 0 |
| A2 | 48133 | ELYSIAN PLUMBING &amp; DRAIN | Return premium loaded as a receivable; commission sign stripped | 0 | -1215 | 0 | -1215 | 0 | 425.26 | 0 | 2004.74 | 0 | 0 | 0 |
| A2 | 48147 | LINCOLN BLVD DENTAL GROUP | Return premium loaded as a receivable; commission sign stripped | 0 | -3184 | 0 | -3184 | 0 | 955.2 | 0 | 5412.8 | 0 | 0 | 0 |
| A2 | 48200 | NORMANDIE ROOFING CO | Return premium loaded as a receivable; commission sign stripped | 0 | -1946 | 0 | -1946 | 0 | 583.8 | 0 | 3308.2 | 0 | 0 | 0 |
| A2 | 48209 | WILMINGTON COURIER SERVICE | Return premium loaded as a receivable; commission sign stripped | 0 | -2873 | 0 | -2873 | 0 | 861.9 | 0 | 4884.1 | 0 | 0 | 0 |
| A2 | 48259 | HARBOR GATEWAY ROOFING CO | Return premium loaded as a receivable; commission sign stripped | 0 | -4627 | 0 | -4627 | 0 | 1388.1 | 0 | 7865.9 | 0 | 0 | 0 |
| A3 | 48116 | TUJUNGA COURIER SERVICE | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 423.98 | 0 | -423.98 | 0 | 0 | 0 |
| A3 | 48117 | HUNTINGTON DR CABINET SHOP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 1029 | 0 | -1029 | 0 | 0 | 0 |
| A3 | 48121 | EASTLAKE MACHINE WORKS | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 224.59 | 0 | -224.59 | 0 | 0 | 0 |
| A3 | 48122 | NORMANDIE COURIER SERVICE | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 1136.06 | 0 | -1136.06 | 0 | 0 | 0 |
| A3 | 48126 | DEL REY MEDICAL SUPPLY | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 919.28 | 0 | -919.28 | 0 | 0 | 0 |
| A3 | 48127 | EASTLAKE NURSERY | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 509.88 | 250 | -759.88 | 0 | 0 | 0 |
| A3 | 48128 | FLORENCE AVE NURSERY | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 104.18 | 0 | -104.18 | 0 | 0 | 0 |
| A3 | 48130 | SEPULVEDA COURIER SERVICE | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 462.5 | 0 | -462.5 | 0 | 0 | 0 |
| A3 | 48131 | NORMANDIE JANITORIAL | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 606.03 | 0 | -606.03 | 0 | 0 | 0 |
| A3 | 48133 | ELYSIAN PLUMBING &amp; DRAIN | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | -212.63 | 0 | 212.63 | 0 | 0 | 0 |
| A3 | 48134 | ARROYO SECO FOOD TRUCKS LLC | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 1532.18 | 0 | -1532.18 | 0 | 0 | 0 |
| A3 | 48136 | CRENSHAW RESTAURANT GROUP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 1132.38 | 350 | -1482.38 | 0 | 0 | 0 |
| A3 | 48139 | EL SERENO DENTAL GROUP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 720.36 | 250 | -970.36 | 0 | 0 | 0 |
| A3 | 48141 | RESEDA CABINET SHOP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 387.65 | 0 | -387.65 | 0 | 0 | 0 |
| A3 | 48144 | VERMONT AVE AUTO BODY | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 936.04 | 0 | -936.04 | 0 | 0 | 0 |
| A3 | 48147 | LINCOLN BLVD DENTAL GROUP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | -477.6 | 0 | 477.6 | 0 | 0 | 0 |
| A3 | 48148 | WESTLAKE RESTAURANT GROUP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 154.26 | 0 | -154.26 | 0 | 0 | 0 |
| A3 | 48149 | SLAUSON PALLET &amp; CRATE | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 495.6 | 0 | -495.6 | 0 | 0 | 0 |
| A3 | 48156 | FLORENCE AVE PLUMBING &amp; DRAIN | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 732.15 | 350 | -1082.15 | 0 | 0 | 0 |
| A3 | 48157 | EL SERENO CABINET SHOP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 1144.09 | 0 | -1144.09 | 0 | 0 | 0 |
| A3 | 48163 | DEL REY GLASS INC | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 776.64 | 350 | -1126.64 | 0 | 0 | 0 |
| A3 | 48165 | HOOVER ST ELECTRIC INC | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 341.38 | 0 | -341.38 | 0 | 0 | 0 |
| A3 | 48168 | ALVARADO AUTO BODY | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 43.8 | 0 | -43.8 | 0 | 0 | 0 |
| A3 | 48178 | WESTLAKE COURIER SERVICE | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 551.88 | 0 | -551.88 | 0 | 0 | 0 |
| A3 | 48194 | TUJUNGA JANITORIAL | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 886.05 | 0 | -886.05 | 0 | 0 | 0 |
| A3 | 48195 | VERMONT AVE TOWING | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 364.79 | 0 | -364.79 | 0 | 0 | 0 |
| A3 | 48196 | FIGUEROA MARKET LLC | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 854.21 | 0 | -854.21 | 0 | 0 | 0 |
| A3 | 48198 | ELYSIAN NURSERY | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 892.8 | 0 | -892.8 | 0 | 0 | 0 |
| A3 | 48200 | NORMANDIE ROOFING CO | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | -291.9 | 0 | 291.9 | 0 | 0 | 0 |
| A3 | 48203 | CRENSHAW DENTAL GROUP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 654.9 | 0 | -654.9 | 0 | 0 | 0 |
| A3 | 48209 | WILMINGTON COURIER SERVICE | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | -430.95 | 0 | 430.95 | 0 | 0 | 0 |
| A3 | 48210 | VAN NUYS CATERING | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 95.4 | 0 | -95.4 | 0 | 0 | 0 |
| A3 | 48216 | EASTLAKE JANITORIAL | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 662.63 | 0 | -662.63 | 0 | 0 | 0 |
| A3 | 48217 | LEIMERT ROOFING CO | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 657.13 | 0 | -657.13 | 0 | 0 | 0 |
| A3 | 48219 | SLAUSON COURIER SERVICE | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 184.5 | 0 | -184.5 | 0 | 0 | 0 |
| A3 | 48222 | DEL REY ELECTRIC INC | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 195.78 | 0 | -195.78 | 0 | 0 | 0 |
| A3 | 48225 | DEL REY PLUMBING &amp; DRAIN | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 582.14 | 0 | -582.14 | 0 | 0 | 0 |
| A3 | 48229 | LINCOLN BLVD VETERINARY CLINIC | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 1088.96 | 0 | -1088.96 | 0 | 0 | 0 |
| A3 | 48232 | LINCOLN BLVD PRINT WORKS | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 538.32 | 750 | -1288.32 | 0 | 0 | 0 |
| A3 | 48233 | ATWATER SIGN CO | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 930.19 | 0 | -930.19 | 0 | 0 | 0 |
| A3 | 48234 | EASTLAKE FOOD TRUCKS LLC | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 1516.76 | 0 | -1516.76 | 0 | 0 | 0 |
| A3 | 48235 | VERMONT AVE DENTAL GROUP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 828.15 | 0 | -828.15 | 0 | 0 | 0 |
| A3 | 48236 | EL SERENO RESTAURANT GROUP | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 88.2 | 0 | -88.2 | 0 | 0 | 0 |
| A3 | 48239 | SAN PEDRO ST CATERING | Already moved to operating by 9/30 | 0 | 0 | 0 | 0 | 0 | 292.69 | 0 | -292.69 | 0 | 0 | 0 |

… (78 more rows in the original file)

## Memo\_Yolanda\_Mitchell\_October\_transfer\_and\_Keelson.docx

[Open the file](output/Memo_Yolanda_Mitchell_October_transfer_and_Keelson.docx) · Word document, 39 KB

**Memo**

**To:** Yolanda Mitchell **From:** Zachary Haddad **Date:** November 16, 2026  
**Subject:** October commission transfer, and going live on Keelson December 1

- **October transfer: nothing moves from trust to operating. Operating has to send \$54,313.43 back to trust.** The October 20 transfer already took more than October earned.

- **December 1 go-live: yes, if Keelson is reset and reloaded first.** The request has to be in by **Wednesday, November 18**. On Friday night October locks for good and the errors can no longer be cleared.

- **From you this week:** approve the money going back, approve the Keelson reset, and approve \$29,347.13 of overdue client refunds.

##### Why the money comes back

| **October**                                                       | **Amount**      |
|-------------------------------------------------------------------|-----------------|
| Commission and broker fees earned under the company agreements    | \$58,087.53     |
| Pacific Sierra direct bill commission, paid into trust by mistake | \$11,386.20     |
| **Due to operating for October**                                  | **\$69,473.73** |
| Already sent to operating on October 20                           | \$123,787.16    |
| **Operating returns to trust**                                    | **\$54,313.43** |

Keelson has a second transfer of **\$33,770.80** lined up. It goes to the bank by itself at 6:00 p.m. this Friday, so Scott needs to stop it now. If it went, operating would be holding \$88,084.23 it has no right to yet:

- \$37,755.53 is commission and fees on bills clients had not paid by October 31. We earn it when they pay.

- \$34,148.07 is September money that was sent a second time.

- \$11,682.64 is San Lucas commission, which San Lucas pays straight to operating.

- \$3,499.46 is commission we owe back on cancelled policies, and \$998.53 is wrong calculations.

Linda is \$41,000 behind budget on commission income. That gap cannot be filled from trust: the money there belongs to the companies and clients. Trust also needs the cash. At October 31 it held \$288,742.86 against \$537,234.82 due to the companies on November 15. I have not seen November's bank activity and will check it tomorrow.

##### Going live on December 1

Keelson was started with wrong balances and several wrong settings. The two systems showed the same cash only because an entry forced them to agree, and both were wrong. The \$7,852.89 left in suspense is now fully explained and should not be written off. The corrected October 31 balances agree to the bank and to all six companies' statements. The workbook sent with this memo shows the detail.

We go live if all four of these happen. If one slips, we stay on LedgerMate and you sign its extension.

1.  Reset finished by Friday, November 20.

2.  Corrected balances loaded by Monday, November 23, with nothing in suspense.

3.  November re-entered in Keelson by Monday, November 30.

4.  November 30 cash agreed to the bank, and your written confirmation given, on Tuesday, December 1. After that the opening balances cannot be replaced.

##### What you need to decide

| **Decision**                         | **My recommendation**                                                                                                                                                           | **By**     |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| Return of \$54,313.43 from operating | Approve, and forward the note below to Linda                                                                                                                                    | Wed Nov 18 |
| Keelson reset                        | Approve. It also erases November, which we re-enter                                                                                                                             | Tue Nov 17 |
| Overdue client refunds, \$29,347.13  | Approve, to be paid once operating's money is back. \$7,216.88 of it goes to Calloway Premium Finance, which has first claim on the Boyle Heights refund                        | Fri Nov 20 |
| Uncashed refund checks, \$4,717.47   | Change the 2019 procedure, which takes these into our income. It is still the clients' money. Two are over three years old, so ask counsel about state unclaimed-property rules | Mon Nov 30 |
| LedgerMate extension, \$4,850        | Do not sign unless go-live slips or the November books do not agree by December 10. The license runs to December 31 anyway                                                      | Fri Dec 11 |

##### What others need to do

| **Who**        | **What**                                                                                                                                                           | **By**     |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| Scott Gordon   | Stop the \$33,770.80 transfer; turn off automatic transfers and the automatic month lock                                                                           | Tue Nov 17 |
| Scott Gordon   | Enter the settings list (in the workbook), save a copy of November, request the reset                                                                              | Wed Nov 18 |
| Zachary Haddad | Check that trust covered the November 15 company payments, for the right amounts, and that nothing has moved to or from operating since October 31                 | Tue Nov 17 |
| Zachary Haddad | Have Pacific Sierra and Tri-County pay direct bill commission to operating, not trust                                                                              | Fri Nov 20 |
| Randy White    | Tell the owner of Boyle Heights that Calloway is paid first out of the refund. \$2,195.62 is left for him, and his new \$11,915.00 Tri-County bill is still unpaid | Fri Nov 20 |
| Yuki Hanson    | Collect \$7,328.25 from Elysian Market. Their check bounced and we have already paid Golden Coast                                                                  | Fri Nov 20 |

[TABLE]
