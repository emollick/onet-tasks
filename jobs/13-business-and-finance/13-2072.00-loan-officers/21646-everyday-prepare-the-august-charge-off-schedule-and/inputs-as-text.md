# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Agency\_Placement\_Sheet.xlsx

[Open the file](inputs/Agency_Placement_Sheet.xlsx) · Excel workbook, 7 KB

**Sheet: Agencies**

| Agency placement sheet, effective 07/01/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Code | Agency | Office | Licensed to collect in | Service | Gets | Fee on money collected | Send |
| SMR | Suncoast Meridian Recovery, LLC | Tampa, FL | FL | Contingency collection | Any balance cleared for placement that does not meet the LQP test | 27% | First business day after month-end |
| HRG | Harbell Receivables Group, Inc. | Marietta, GA | GA, AL, SC, NC, TN, VA | Contingency collection | Any balance cleared for placement. Customer lives in one of these states now | 29% | First business day after month-end |
| LQP | Ledbetter &amp; Quaid, P.A. | Orlando, FL | FL | Law firm, suit and wage garnishment | Total placed \$3,500.00 or more, and employment verified in the 180 days before charge-off with nothing since then showing the job has ended | 33% plus court costs | First business day after month-end |
| State is the customer's current state on CR410, not the store's. |   |   |   |   |   |   |   |
| No agency holds a license in any state not listed. Texas is out until Harbell's bond is renewed. |   |   |   |   |   |   |   |
| One account goes to one agency. Second placements are handled in February and are not part of the monthly run. |   |   |   |   |   |   |   |

**Sheet: File layout**

| Placement file layout, all agencies |   |   |
|---|---|---|
| CSV with a header row, one file per agency, named BRN\_&lt;agency code&gt;\_&lt;YYYYMM&gt;.csv (example: BRN\_SMR\_202607.csv). |   |   |
| Dates YYYY-MM-DD. Amounts with two decimals, no commas or dollar signs. |   |   |
| Name, SSN, street address and phones are added by RecoverNet at upload, matched on ACCT\_NO. |   |   |
| # | Field | Content |
| 1 | ACCT\_NO | As on CR410, with the dash |
| 2 | PRODUCT | RIC or REV |
| 3 | OPEN\_DATE | Contract or account open date |
| 4 | OLDEST\_DUE | Due date of the oldest unpaid payment |
| 5 | LAST\_PMT\_DATE | Last customer payment that cleared. Leave out returned items, and resale or insurance money |
| 6 | LAST\_PMT\_AMT | Amount of that payment |
| 7 | CHGOFF\_DATE | Month-end date of the charge-off |
| 8 | PRINCIPAL | Principal placed |
| 9 | FIN\_CHG | Finance charge placed |
| 10 | LATE\_CHG | Late charges placed |
| 11 | TOTAL\_PLACED | Sum of the three |
| 12 | CITY | Current city |
| 13 | STATE | Two letters |
| 14 | ZIP | Five digits |
| 15 | COBUYER | Y or N |
| 16 | RESTRICT | ATTY = contact attorney only.  CEASE = written stop-contact request.  NOWORK = do not call at work.  COBUY = primary deceased, contact co-buyer only.  Blank if none |

## CR-214\_ChargeOff\_and\_Placement\_Policy.pdf

[Open the file](inputs/CR-214_ChargeOff_and_Placement_Policy.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Brannock Home Furnishings, Inc.   CR-214 rev. 9   Internal
Page 1
Charge-Off and Agency Placement Policy
Policy CR-214, revision 9. Effective 01/01/2026. Owner: Consumer Credit Manager. Approved: Walter Jenkins, Vice
President, Credit.
1. Scope
This policy covers customer balances owed to Brannock Home Furnishings on retail installment contracts (RIC) and
Brannock Home Accounts, our revolving account (REV). The time limits match the ones in our receivables financing
agreement, so nobody at Brannock may extend them account by account except as section 3 allows.
2. When an account is charged off
2.1   Standard clock. A RIC is charged off at the month-end when it is 120 or more days past due. A REV account
is charged off at the month-end when it is 180 or more days past due. Days are counted from the due date of
the oldest unpaid payment to the last calendar day of the month.
2.2   Bankruptcy. Charge off within 60 days after we first receive notice of the filing, or on the standard clock if that
comes first. We post once a month, so take the account in the last month-end that falls inside the 60 days.
Chapter 7 and Chapter 13 are treated alike. If the case is dismissed, the account goes back to the standard
clock and is handled like any other.
2.3   Fraud. Charge off within 90 days after fraud is confirmed, or on the standard clock if that comes first, using the
same last-month-end rule. A claim that is closed as not substantiated has no effect.
2.4   Deceased. The standard clock applies. A co-buyer who signed the contract owes the full balance, and the
account goes forward on the co-buyer under the ordinary rules.
2.5   Posted money only. Work from payments that have posted. A promise, a scheduled ACH or a settlement offer
does not keep an account off the schedule. If a scheduled payment would bring the account under the limit by
the last business day, say so in the comment and Loss Accounting will pull the account if the money posts.
2.6   How payments count. Each full contract payment moves the oldest due date ahead one month. A payment of
90% or more of the contract amount counts as full. Anything less lowers the balance but does not move the
due date. Settlement, resale and insurance money does not move the due date. Payments apply to accrued
finance charge first, then principal, then late charges.
2.7   Accruals. Finance charge and late charges stop at 90 days past due. After that the balance changes only
when money posts.
3. What may keep an account from being charged off
3.1   Insurance claim. A credit life, disability or property claim that has been filed and has a claim number holds the
account for up to 90 days from the filing date. A denial ends the hold.
3.2   Re-age. An account may be re-aged to current when the customer has signed a re-age plan and made three
full payments in a row, the account has been open nine months or more, it has not been re-aged in the past
12 months, and it has not been re-aged more than once in the past five years. While a signed plan is running
and payments are on time, the account may be held for up to three month-ends. The Consumer Credit
Manager approves every re-age.
3.3   Merchandise coming back. When the customer has signed a surrender and pickup is scheduled, charge the
principal down to the outlet resale value less pickup and handling, and reverse all accrued finance charge and
late charges. The remaining principal stays on the books until the sale. Nothing is placed until the goods are
sold and the deficiency letter is mailed. After that the remaining balance follows the ordinary rules.
Nothing else stops the clock. Military service, an open dispute, an attorney letter, hardship and a partial payment do
not.

--- page 2 of 2 ---
Brannock Home Furnishings, Inc.   CR-214 rev. 9   Internal
Page 2
4. Charged off but not placed
Every charged-off account is placed with an agency except the ones below. Use the first reason that fits.
Code
Reason
What happens next
BK
Open or discharged bankruptcy, whether or not there is a
co-buyer
Bankruptcy desk keeps the claim
DEC
Customer deceased and no co-buyer on the contract
Estate desk watches for probate
FRD
Confirmed fraud or identity theft
Principal posts to 7410 Fraud losses and not to
the allowance
MIL
Customer on active duty
Compliance releases it after service ends
DSP
Written dispute still open
Compliance releases it when the dispute closes
SET
Settlement paid as agreed. The unpaid remainder is charged
off
If the principal forgiven is $600.00 or more, write
"1099-C" in the comment for Tax
SML
Total balance under $150.00
No further work
LIC
No agency on the placement sheet is licensed where the
customer lives now
Held until one is
Customers with an attorney, a written stop-contact request or a limit on calls at work are placed in the usual way,
with the restriction shown in the placement file. A bankruptcy scrub hit counts only with match code A (name and
SSN). Match code C is name only and has to be confirmed by the bankruptcy desk.
5. The monthly schedule
Loan Servicing lists every account on report CR410 and gives each one decision.
Decision
Meaning
CO-P
Charge off and place with an agency
CO-N
Charge off, not placed. Give the reason code from section 4
CD
Charge down for merchandise coming back. Reason REP
HOLD
Past the limit but held under section 3. Reason INS (insurance) or RAGE (re-age plan running)
RA
Re-age to current. Reason RAGE. Approval is always Manager
NR
Not reached. No clock in section 2 calls for charge-off this month-end
The amount charged off is the whole balance: principal, accrued finance charge and late charges. Principal goes
against the allowance (1190). Accrued finance charge and late charges are reversed out of income (4110 and
4150). The same total is what goes to the agency.
Approval is set by the total charged off on the account:
Total charged off
Approval
Up to $1,500.00
Officer (Loan Servicing)
$1,500.01 to $7,500.00
Manager (Consumer Credit Manager)
Over $7,500.00
VP (Vice President, Credit)
6. Placement
The agency placement sheet shows which agency gets which account and the file layout. Placement files go out on
the first business day after month-end, once the schedule is approved. An account that Loss Accounting pulls before
posting is taken out of the placement file too.
```

## CR410\_ChargeOff\_Candidates\_2026-08-21.xlsx

[Open the file](inputs/CR410_ChargeOff_Candidates_2026-08-21.xlsx) · Excel workbook, 18 KB

**Sheet: CR410**

| BRANNOCK CREDIT   CR410  CHARGE-OFF CANDIDATES |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aged at close of business Fri 08/21/2026   Run 08/21/2026 21:14   Month-end 08/31/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Select: RIC 105+ days, REV 165+ days, or status BK / DEC / FRD at any age.   Names suppressed on this export. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ACCT NO | PROD | STORE | OPEN DT | ORIG AMT / HIGH CR | APR | TERM | PMT AMT | OLDEST DUE | DAYS PD 08/21 | PRINCIPAL | ACCR FIN CHG | LATE CHG | TOTAL BAL | LAST PMT DT | LAST PMT AMT |
| 004-156143 | RIC | 004 | 2025-07-16 | 5890 | 0.1899 | 48 | 176.08 | 2026-04-15 | 128 | 5204.69 | 311.4 | 44 | 5560.09 | 2026-03-21 | 176.08 |
| 004-190091 | RIC | 004 | 2025-05-05 | 2850 | 0.2149 | 36 | 108.09 | 2026-05-03 | 110 | 2169.77 | 145.63 | 21.6 | 2337 | 2026-04-09 | 108.09 |
| 004-278104 | REV | 004 | 2024-05-03 | 3400 | 0.1799 |   | 135 | 2026-03-03 | 171 | 1379.15 | 0 | 40 | 1419.15 | 2026-08-11 | 135 |
| 004-323389 | RIC | 004 | 2024-12-13 | 4120 | 0.2099 | 36 | 155.2 | 2026-04-14 | 129 | 2733.86 | 168.22 | 38.8 | 2940.88 | 2026-03-28 | 155.2 |
| 004-346550 | RIC | 004 | 2025-03-10 | 3760 | 0.1999 | 36 | 139.72 | 2026-04-08 | 135 | 2753.59 | 173.43 | 27.96 | 2954.98 | 2026-03-14 | 139.72 |
| 004-360484 | RIC | 004 | 2025-02-19 | 3560 | 0.2149 | 36 | 135.02 | 2026-04-19 | 124 | 2535.52 | 126.67 | 27 | 2689.19 | 2026-07-17 | 45 |
| 004-363309 | RIC | 004 | 2025-12-22 | 6120 | 0.1999 | 36 | 227.41 | 2026-05-22 | 91 | 5624.96 | 351.19 | 45.48 | 6021.63 | 2026-04-28 | 227.41 |
| 004-410606 | RIC | 004 | 2025-08-07 | 9640 | 0.2149 | 48 | 301.06 | 2026-04-05 | 138 | 8725.77 | 575.39 | 60.2 | 9361.36 | 2026-03-14 | 301.06 |
| 004-428782 | REV | 004 | 2024-05-11 | 1650 | 0.1799 |   | 65 | 2026-03-08 | 166 | 672.39 | 32.81 | 60 | 765.2 | 2026-02-27 | 65 |
| 004-429990 | RIC | 004 | 2025-03-08 | 2240 | 0.1899 | 36 | 82.1 | 2026-05-05 | 108 | 1591.74 | 79.5 | 20.5 | 1691.74 | 2026-04-29 | 82.1 |
| 004-605282 | REV | 004 | 2024-09-21 | 2300 | 0.1799 |   | 90 | 2026-05-20 | 93 | 1098 | 57.36 | 60 | 1215.36 | 2026-05-04 | 90 |
| 004-633476 | RIC | 004 | 2024-12-28 | 3920 | 0.2149 | 36 | 148.67 | 2026-04-27 | 116 | 2612.63 | 156.9 | 52.01 | 2821.54 | 2026-04-15 | 148.67 |
| 004-635153 | REV | 004 | 2024-09-04 | 1850 | 0.1799 |   | 75 | 2026-02-05 | 197 | 1009.38 | 55.72 | 30 | 1095.1 | 2026-01-14 | 75 |
| 004-681407 | RIC | 004 | 2025-01-04 | 2420 | 0.2149 | 36 | 91.78 | 2026-04-03 | 140 | 1662.43 | 109.62 | 13.77 | 1785.82 | 2026-03-12 | 91.78 |
| 005-313160 | RIC | 005 | 2025-02-15 | 2790 | 0.1999 | 36 | 103.67 | 2026-04-17 | 126 | 1975.79 | 124.44 | 20.72 | 2120.95 | 2026-03-23 | 103.67 |
| 005-664251 | RIC | 005 | 2025-04-05 | 3080 | 0.2099 | 36 | 116.02 | 2026-05-02 | 111 | 2287.2 | 126.27 | 34.8 | 2448.27 | 2026-04-26 | 116.02 |
| 007-330049 | REV | 007 | 2024-05-09 | 2480 | 0.1799 |   | 100 | 2026-02-10 | 192 | 1038.58 | 57.33 | 40 | 1135.91 | 2026-01-19 | 100 |
| 007-347242 | RIC | 007 | 2025-03-08 | 1340 | 0.2149 | 36 | 50.82 | 2026-04-07 | 136 | 990.36 | 65.31 | 10.16 | 1065.83 | 2026-03-16 | 50.82 |
| 007-499193 | RIC | 007 | 2025-01-17 | 2620 | 0.1799 | 36 | 94.71 | 2026-04-18 | 125 | 1782.1 | 94.84 | 18.96 | 1895.9 | 2026-04-06 | 94.71 |
| 007-514386 | RIC | 007 | 2025-06-26 | 4350 | 0.1799 | 36 | 157.24 | 2026-04-24 | 119 | 3490.35 | 184.07 | 31.44 | 3705.86 | 2026-04-07 | 157.24 |
| 007-516203 | RIC | 007 | 2025-01-24 | 3150 | 0.1899 | 36 | 115.45 | 2026-04-26 | 117 | 2140.53 | 128.07 | 23.08 | 2291.68 | 2026-04-01 | 115.45 |
| 007-595109 | REV | 007 | 2024-08-30 | 3300 | 0.1799 |   | 130 | 2026-02-26 | 176 | 1767.29 | 88.85 | 50 | 1906.14 | 2026-02-14 | 130 |
| 008-225343 | RIC | 008 | 2024-07-01 | 640 | 0.1799 | 24 | 31.95 | 2026-05-02 | 111 | 95.21 | 4.97 | 8 | 108.18 | 2026-04-16 | 31.95 |
| 011-108729 | RIC | 011 | 2025-05-21 | 4990 | 0.1899 | 36 | 182.89 | 2026-04-23 | 120 | 3895.64 | 233.08 | 45.7 | 4174.42 | 2026-03-29 | 182.89 |
| 011-443025 | REV | 011 | 2024-09-10 | 2650 | 0.1799 |   | 105 | 2026-02-12 | 190 | 1496.34 | 78.91 | 70 | 1645.25 | 2026-01-26 | 105 |
| 011-507767 | RIC | 011 | 2025-06-17 | 2680 | 0.2149 | 36 | 101.64 | 2026-06-20 | 62 | 2051.11 | 102.65 | 10.16 | 2163.92 | 2026-05-29 | 101.64 |
| 012-110831 | REV | 012 | 2025-01-13 | 2750 | 0.1799 |   | 110 | 2026-02-14 | 188 | 1862.1 | 65.55 | 50 | 1977.65 | 2026-06-05 | 40 |
| 012-203231 | RIC | 012 | 2024-10-21 | 3890 | 0.2099 | 36 | 146.54 | 2026-03-23 | 151 | 2476.41 | 159.5 | 29.32 | 2665.23 | 2026-03-01 | 146.54 |
| 012-220739 | RIC | 012 | 2024-08-17 | 1980 | 0.1999 | 36 | 73.57 | 2026-04-17 | 126 | 1087.45 | 68.49 | 18.4 | 1174.34 | 2026-03-23 | 73.57 |
| 012-222118 | REV | 012 | 2024-08-30 | 420 | 0.1799 |   | 25 | 2026-03-01 | 173 | 62.87 | 3.07 | 50 | 115.94 | 2026-02-20 | 25 |
| 012-262816 | RIC | 012 | 2025-06-14 | 2060 | 0.1999 | 36 | 76.55 | 2026-04-14 | 129 | 1672.37 | 93.42 | 19.15 | 1784.94 | 2026-04-02 | 76.55 |
| 012-572490 | RIC | 012 | 2025-02-08 | 5180 | 0.1999 | 36 | 192.48 | 2026-04-11 | 132 | 3707.6 | 196.96 | 48.1 | 3952.66 | 2026-04-04 | 192.48 |
| 015-155969 | RIC | 015 | 2024-04-29 | 3240 | 0.2099 | 36 | 122.05 | 2026-05-01 | 112 | 1456.63 | 0 | 30.5 | 1487.13 | 2026-08-14 | 122.05 |
| 015-312435 | RIC | 015 | 2024-11-12 | 3180 | 0.2099 | 36 | 119.79 | 2026-04-10 | 133 | 2009.61 | 82.9 | 17.97 | 2110.48 | 2026-06-26 | 50 |
| 015-381221 | RIC | 015 | 2025-02-21 | 2350 | 0.1799 | 36 | 84.95 | 2026-04-21 | 122 | 1657.01 | 83.3 | 17 | 1757.31 | 2026-04-09 | 84.95 |
| 015-481993 | REV | 015 | 2025-01-04 | 2250 | 0.1799 |   | 90 | 2026-03-04 | 170 | 1468.7 | 68.05 | 50 | 1586.75 | 2026-02-28 | 90 |
| 015-485082 | RIC | 015 | 2024-12-28 | 3320 | 0.1799 | 36 | 120.01 | 2026-04-28 | 115 | 2159.91 | 119.23 | 24 | 2303.14 | 2026-04-06 | 120.01 |
| 018-415270 | RIC | 018 | 2024-09-18 | 1620 | 0.1899 | 36 | 59.37 | 2026-04-15 | 128 | 932.75 | 47.07 | 14.85 | 994.67 | 2026-04-08 | 59.37 |
| 018-446720 | RIC | 018 | 2025-08-02 | 5320 | 0.2149 | 36 | 201.77 | 2026-05-02 | 111 | 4465.65 | 265.55 | 40.36 | 4771.56 | 2026-04-21 | 201.77 |
| 018-641417 | REV | 018 | 2024-11-18 | 3600 | 0.1799 |   | 145 | 2026-02-18 | 184 | 928.4 | 0 | 60 | 988.4 | 2026-08-14 | 1400 |
| 019-134753 | RIC | 019 | 2025-06-03 | 1190 | 0.2149 | 36 | 45.13 | 2026-05-01 | 112 | 941.26 | 55.97 | 9.04 | 1006.27 | 2026-04-20 | 45.13 |
| 019-409555 | RIC | 019 | 2024-10-26 | 2940 | 0.1799 | 36 | 106.27 | 2026-04-22 | 121 | 1744.94 | 98.9 | 15.93 | 1859.77 | 2026-03-28 | 106.27 |
| 021-154907 | RIC | 021 | 2025-07-01 | 5460 | 0.1899 | 36 | 200.11 | 2026-04-29 | 114 | 4407.34 | 233.89 | 40.04 | 4681.27 | 2026-04-17 | 200.11 |
| 021-172773 | REV | 021 | 2024-11-12 | 6200 | 0.1799 |   | 250 | 2026-02-15 | 187 | 3825.52 | 192.32 | 50 | 4067.84 | 2026-02-03 | 250 |
| 021-494389 | RIC | 021 | 2025-07-26 | 4480 | 0.1999 | 36 | 166.47 | 2026-04-27 | 116 | 3718.64 | 234.21 | 33.28 | 3986.13 | 2026-04-02 | 166.47 |
| 022-465288 | RIC | 022 | 2025-04-17 | 6050 | 0.1999 | 48 | 184.07 | 2026-04-18 | 125 | 5112.58 | 225.6 | 46 | 5384.18 | 2026-06-19 | 60 |
| 022-649995 | RIC | 022 | 2024-08-31 | 2310 | 0.1999 | 36 | 85.84 | 2026-04-29 | 114 | 1264.31 | 79.63 | 17.16 | 1361.1 | 2026-04-04 | 85.84 |
| 022-682413 | RIC | 022 | 2025-06-02 | 4260 | 0.2099 | 36 | 160.47 | 2026-05-01 | 112 | 3356.67 | 204.61 | 32.08 | 3593.36 | 2026-04-15 | 160.47 |
| 023-115282 | REV | 023 | 2024-03-22 | 1420 | 0.1799 |   | 55 | 2026-02-20 | 182 | 552.87 | 30.52 | 40 | 623.39 | 2026-01-29 | 55 |
| 023-157957 | RIC | 023 | 2025-04-28 | 2560 | 0.1799 | 36 | 92.54 | 2026-04-30 | 113 | 1930.77 | 106.58 | 18.52 | 2055.87 | 2026-04-08 | 92.54 |
| 023-350793 | RIC | 023 | 2024-12-07 | 1760 | 0.1899 | 36 | 64.51 | 2026-05-08 | 105 | 1111.87 | 58.43 | 16.15 | 1186.45 | 2026-04-27 | 64.51 |
| 023-672266 | RIC | 023 | 2025-03-29 | 2470 | 0.2149 | 36 | 93.68 | 2026-04-25 | 118 | 1821.2 | 120.09 | 28.08 | 1969.37 | 2026-04-03 | 93.68 |
| 024-308608 | RIC | 024 | 2024-06-18 | 1880 | 0.1799 | 36 | 67.96 | 2026-04-19 | 124 | 911.79 | 51.68 | 13.6 | 977.07 | 2026-03-25 | 67.96 |
| 024-392932 | RIC | 024 | 2024-10-03 | 2210 | 0.1899 | 36 | 81 | 2026-05-03 | 110 | 1265.06 | 75.03 | 20.25 | 1360.34 | 2026-04-09 | 81 |
| 024-393754 | REV | 024 | 2024-11-04 | 2100 | 0.1799 |   | 85 | 2026-03-06 | 168 | 1215.63 | 67.11 | 50 | 1332.74 | 2026-02-12 | 85 |
| 026-332697 | RIC | 026 | 2024-12-21 | 1480 | 0.2099 | 36 | 55.75 | 2026-04-24 | 119 | 981.87 | 63.24 | 8.37 | 1053.48 | 2026-04-02 | 55.75 |

… (15 more rows and more columns in the original file)

## ChargeOff\_Schedule\_2026-07.xlsx

[Open the file](inputs/ChargeOff_Schedule_2026-07.xlsx) · Excel workbook, 18 KB

**Sheet: Schedule**

| Brannock Credit   Charge-Off Schedule   Month-end 07/31/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prepared: Joseph Vega, Loan Servicing, 07/28/2026     Approved: Deborah Simpson, Consumer Credit Manager, 07/30/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Acct No | Prod | Store | St | Oldest Due | Days PD at Month-end | Principal | Accr Fin Chg | Late Chg | Total Bal | Decision | Reason | Principal Charged Off | Fin Chg Reversed | Late Chg Reversed | Total Charged Off |
| 004-170885 | RIC | 004 | FL | 2026-04-22 | 100 | 2082.93 | 134.16 | 26.65 | 2243.74 | CO-N | BK | 2082.93 | 134.16 | 26.65 | 2243.74 |
| 004-195811 | RIC | 004 | FL | 2026-03-25 | 128 | 874.3 | 48.26 | 11.65 | 934.21 | CO-P |   | 874.3 | 48.26 | 11.65 | 934.21 |
| 004-278104 | REV | 004 | FL | 2026-02-03 | 178 | 1514.15 | 0 | 40 | 1554.15 | NR |   |   |   |   |   |
| 004-317609 | RIC | 004 | FL | 2026-03-31 | 122 | 1586.04 | 88.47 | 29.16 | 1703.67 | CO-P |   | 1586.04 | 88.47 | 29.16 | 1703.67 |
| 004-333330 | RIC | 004 | FL | 2026-03-21 | 132 | 5065.36 | 280.34 | 44.65 | 5390.35 | CO-P |   | 5065.36 | 280.34 | 44.65 | 5390.35 |
| 004-346550 | RIC | 004 | FL | 2026-04-08 | 114 | 2753.59 | 173.43 | 27.96 | 2954.98 | NR |   |   |   |   |   |
| 004-363309 | RIC | 004 | FL | 2026-05-22 | 70 | 5624.96 | 271.1 | 34.11 | 5930.17 | NR |   |   |   |   |   |
| 004-363539 | RIC | 004 | FL | 2026-03-24 | 129 | 3169.68 | 189.57 | 28.56 | 3387.81 | CO-P |   | 3169.68 | 189.57 | 28.56 | 3387.81 |
| 004-382374 | REV | 004 | FL | 2026-02-06 | 175 | 1070.48 | 53.82 | 50 | 1174.3 | NR |   |   |   |   |   |
| 004-410606 | RIC | 004 | FL | 2026-04-05 | 117 | 8725.77 | 575.39 | 60.2 | 9361.36 | NR |   |   |   |   |   |
| 004-448414 | RIC | 004 | FL | 2026-03-17 | 136 | 2786.01 | 149.67 | 25.16 | 2960.84 | CO-P |   | 2786.01 | 149.67 | 25.16 | 2960.84 |
| 004-605282 | REV | 004 | FL | 2026-05-20 | 72 | 1098 | 44.38 | 50 | 1192.38 | NR |   |   |   |   |   |
| 004-635153 | REV | 004 | FL | 2026-02-05 | 176 | 1009.38 | 55.72 | 30 | 1095.1 | NR |   |   |   |   |   |
| 004-681407 | RIC | 004 | FL | 2026-04-03 | 119 | 1662.43 | 109.62 | 13.77 | 1785.82 | NR |   |   |   |   |   |
| 005-646068 | RIC | 005 | FL | 2026-03-26 | 127 | 3167.47 | 171.74 | 35.2 | 3374.41 | CO-P |   | 3167.47 | 171.74 | 35.2 | 3374.41 |
| 005-671379 | RIC | 005 | FL | 2026-03-14 | 139 | 2365.04 | 121.75 | 31.6 | 2518.39 | CO-P |   | 2365.04 | 121.75 | 31.6 | 2518.39 |
| 007-347242 | RIC | 007 | FL | 2026-04-07 | 115 | 990.36 | 65.31 | 10.16 | 1065.83 | NR |   |   |   |   |   |
| 007-463869 | REV | 007 | FL | 2026-01-22 | 190 | 1611.63 | 84.99 | 50 | 1746.62 | CO-P |   | 1611.63 | 84.99 | 50 | 1746.62 |
| 007-516203 | RIC | 007 | FL | 2026-04-26 | 96 | 2140.53 | 128.07 | 23.08 | 2291.68 | NR |   |   |   |   |   |
| 011-234133 | RIC | 011 | FL | 2026-03-30 | 123 | 1911.53 | 125.32 | 29.65 | 2066.5 | CO-P |   | 1911.53 | 125.32 | 29.65 | 2066.5 |
| 011-312350 | REV | 011 | FL | 2026-02-01 | 180 | 1191.33 | 67.53 | 30 | 1288.86 | CO-P |   | 1191.33 | 67.53 | 30 | 1288.86 |
| 011-363073 | RIC | 011 | FL | 2026-03-27 | 126 | 2906.98 | 142.17 | 38.95 | 3088.1 | CO-P |   | 2906.98 | 142.17 | 38.95 | 3088.1 |
| 011-451471 | REV | 011 | FL | 2026-01-13 | 199 | 1247.13 | 62.7 | 50 | 1359.83 | CO-P |   | 1247.13 | 62.7 | 50 | 1359.83 |
| 011-592901 | RIC | 011 | FL | 2026-03-12 | 141 | 63.81 | 3.29 | 9.18 | 76.28 | CO-N | SML | 63.81 | 3.29 | 9.18 | 76.28 |
| 012-203231 | RIC | 012 | FL | 2026-03-23 | 130 | 2476.41 | 159.5 | 29.32 | 2665.23 | HOLD | INS |   |   |   |   |
| 012-429863 | RIC | 012 | FL | 2026-03-29 | 124 | 1321.88 | 79.64 | 12.21 | 1413.73 | CO-N | DEC | 1321.88 | 79.64 | 12.21 | 1413.73 |
| 012-587466 | RIC | 012 | FL | 2026-03-10 | 143 | 1841.74 | 115.44 | 16.32 | 1973.5 | CO-P |   | 1841.74 | 115.44 | 16.32 | 1973.5 |
| 015-155969 | RIC | 015 | FL | 2026-04-01 | 121 | 1578.68 | 0 | 30.5 | 1609.18 | HOLD | RAGE |   |   |   |   |
| 015-312435 | RIC | 015 | FL | 2026-04-10 | 112 | 2009.61 | 82.9 | 17.97 | 2110.48 | NR |   |   |   |   |   |
| 015-383547 | RIC | 015 | FL | 2026-04-02 | 120 | 2095.43 | 111.32 | 23.95 | 2230.7 | CO-P |   | 2095.43 | 111.32 | 23.95 | 2230.7 |
| 015-485082 | RIC | 015 | FL | 2026-04-28 | 94 | 2159.91 | 117.1 | 24 | 2301.01 | NR |   |   |   |   |   |
| 015-618727 | RIC | 015 | FL | 2026-03-07 | 146 | 1503.2 | 89.9 | 24.3 | 1617.4 | CO-P |   | 1503.2 | 89.9 | 24.3 | 1617.4 |
| 018-243991 | RIC | 018 | FL | 2026-03-19 | 134 | 2688.55 | 153.13 | 28.16 | 2869.84 | CO-P |   | 2688.55 | 153.13 | 28.16 | 2869.84 |
| 018-381555 | RIC | 018 | FL | 2026-04-01 | 121 | 869.2 | 41.56 | 15.2 | 925.96 | CO-P |   | 869.2 | 41.56 | 15.2 | 925.96 |
| 018-457896 | REV | 018 | FL | 2026-01-26 | 186 | 2002.35 | 95.73 | 60 | 2158.08 | CO-P |   | 2002.35 | 95.73 | 60 | 2158.08 |
| 021-681980 | RIC | 021 | FL | 2026-04-06 | 116 | 1398.94 | 86.08 | 19.2 | 1504.22 | NR |   |   |   |   |   |
| 022-158080 | RIC | 022 | FL | 2026-03-15 | 138 | 2713.02 | 170.06 | 32.04 | 2915.12 | CO-P |   | 2713.02 | 170.06 | 32.04 | 2915.12 |
| 022-343329 | RIC | 022 | FL | 2026-03-18 | 135 | 1072.66 | 69.09 | 14.6 | 1156.35 | CO-P |   | 1072.66 | 69.09 | 14.6 | 1156.35 |
| 022-682413 | RIC | 022 | FL | 2026-05-01 | 91 | 3356.67 | 194.96 | 32.08 | 3583.71 | NR |   |   |   |   |   |
| 023-192996 | REV | 023 | FL | 2026-01-30 | 182 | 1606.9 | 91.08 | 30 | 1727.98 | CO-P |   | 1606.9 | 91.08 | 30 | 1727.98 |
| 023-567450 | REV | 023 | FL | 2026-03-19 | 134 | 1421.54 | 76.37 | 40 | 1537.91 | CO-N | BK | 1421.54 | 76.37 | 40 | 1537.91 |
| 024-250655 | RIC | 024 | FL | 2026-03-22 | 131 | 2924.21 | 170.45 | 46.2 | 3140.86 | CO-P |   | 2924.21 | 170.45 | 46.2 | 3140.86 |
| 024-308608 | RIC | 024 | FL | 2026-04-19 | 103 | 911.79 | 51.68 | 13.6 | 977.07 | NR |   |   |   |   |   |
| 024-479511 | RIC | 024 | FL | 2026-03-08 | 145 | 2528.06 | 135.82 | 22.76 | 2686.64 | CO-P |   | 2528.06 | 135.82 | 22.76 | 2686.64 |
| 024-660445 | REV | 024 | FL | 2026-01-17 | 195 | 870.52 | 43.76 | 50 | 964.28 | CO-P |   | 870.52 | 43.76 | 50 | 964.28 |
| 026-237124 | RIC | 026 | FL | 2026-03-05 | 148 | 3240.29 | 184.56 | 35.2 | 3460.05 | CO-P |   | 3240.29 | 184.56 | 35.2 | 3460.05 |
| 026-515051 | RIC | 026 | FL | 2026-03-11 | 142 | 2145.64 | 110.46 | 21.48 | 2277.58 | CO-P |   | 2145.64 | 110.46 | 21.48 | 2277.58 |
| 026-610608 | REV | 026 | FL | 2026-01-09 | 203 | 1954.69 | 93.45 | 50 | 2098.14 | CO-P |   | 1954.69 | 93.45 | 50 | 2098.14 |
| 029-183723 | REV | 029 | FL | 2026-01-04 | 208 | 952.73 | 52.59 | 30 | 1035.32 | CO-P |   | 952.73 | 52.59 | 30 | 1035.32 |
| 036-398217 | RIC | 036 | GA | 2026-03-20 | 133 | 1930.54 | 112.53 | 21.92 | 2064.99 | CO-P |   | 1930.54 | 112.53 | 21.92 | 2064.99 |
| 036-401806 | RIC | 036 | GA | 2026-03-04 | 149 | 1084.97 | 66.43 | 22.08 | 1173.48 | CO-P |   | 1084.97 | 66.43 | 22.08 | 1173.48 |
| 037-290500 | RIC | 037 | GA | 2026-03-28 | 125 | 1109.53 | 60.16 | 15.6 | 1185.29 | CO-P |   | 1109.53 | 60.16 | 15.6 | 1185.29 |
| 037-680475 | RIC | 037 | GA | 2026-03-13 | 140 | 3634.43 | 177.34 | 30.72 | 3842.49 | CO-P |   | 3634.43 | 177.34 | 30.72 | 3842.49 |
| 039-362152 | RIC | 039 | AL | 2026-04-09 | 113 | 1289.55 | 77.16 | 19.7 | 1386.41 | NR |   |   |   |   |   |
| Total |   |   |   |   |   | 113313 | 6217.05 | 1608.8 | 121138 |   |   | 71541.3 | 3970.83 | 1083.15 | 76595.3 |

… (more columns in the original file)

**Sheet: Posting**

| Posting for Loss Accounting   07/31/2026 |   |   |   |   |
|---|---|---|---|---|
| GL | Account | What | Debit | Credit |
| 1190 | Allowance for credit losses | Principal, all but fraud | 71541.3 |   |
| 7410 | Fraud losses | Principal, fraud | 0 |   |
| 4110 | Finance charge income | Accrued finance charge reversed | 3970.83 |   |
| 4150 | Late charge income | Late charges reversed | 1083.15 |   |
| 1310 | Contracts receivable, RIC | Principal |   | 58682.5 |
| 1320 | Accounts receivable, REV | Principal |   | 12858.8 |
| 1330 | Accrued finance charge receivable |   |   | 3970.83 |
| 1340 | Late charges receivable |   |   | 1083.15 |
|   | Total |   | 76595.3 | 76595.3 |

**Sheet: Recap**

| Recap   07/31/2026 |   |   |
|---|---|---|
| Decision | Accts | Total charged off |
| CO-P | 32 | 71323.6 |
| CO-N | 4 | 5271.66 |
| CD | 0 | 0 |
| HOLD | 2 | 0 |
| RA | 0 | 0 |
| NR | 16 | 0 |
| Total | 54 | 76595.3 |
| Agency | Accts | Total placed |
| SMR | 27 | 57667 |
| HRG | 4 | 8266.25 |
| LQP | 1 | 5390.35 |
| Total | 32 | 71323.6 |

## Collector\_Notes\_2026-08-21.csv

[Open the file](inputs/Collector_Notes_2026-08-21.csv) · CSV table, 35 KB

| ACCT\_NO | DATE | TIME | USER | CODE | NOTE |
|---|---|---|---|---|---|
| 004-156143 | 04/27/2026 | 06:02 | SYS | LTR | Reminder letter 1 sent, text sent same day. |
| 004-156143 | 05/11/2026 | 13:09 | MF | PTP | TT cust, PTP \$176.08 on 5/23 at the store. |
| 004-156143 | 05/27/2026 | 12:47 | MF | BP | Promise for 5/23 not kept. LM cell. |
| 004-156143 | 06/04/2026 | 13:02 | MF | CALL | Wrong number on home line, removed. Cell still good. |
| 004-156143 | 06/04/2026 | 13:05 | JF | POE | Employer verified by phone, theme park maintenance, full time, 6 yrs. |
| 004-156143 | 06/24/2026 | 09:18 | MF | CALL | Text reply: "cant right now". |
| 004-156143 | 07/09/2026 | 12:40 | MF | CALL | LM cell, third this week. |
| 004-156143 | 07/27/2026 | 17:56 | MF | LTR | Final demand mailed, email copy sent. |
| 004-156143 | 08/04/2026 | 13:22 | MF | CALL | No answer, no reply to final demand. |
| 004-190091 | 05/12/2026 | 06:02 | SYS | LTR | Auto reminder letter 1 sent. |
| 004-190091 | 06/01/2026 | 13:20 | JF | CALL | RPC. AC went out and that took the money. |
| 004-190091 | 06/25/2026 | 11:05 | JF | CALL | RPC. Daughter in hospital, could not talk. |
| 004-190091 | 07/13/2026 | 10:08 | JF | CALL | Skip search, new cell found, LM. |
| 004-190091 | 07/29/2026 | 14:32 | JF | CALL | RPC. Filing for unemployment, waiting on approval. |
| 004-190091 | 08/17/2026 | 14:37 | JF | LTR | Final demand letter mailed, 10 days. |
| 004-190091 | 08/21/2026 | 17:07 | JF | CALL | Cust hung up. |
| 004-278104 | 01/21/2026 | 12:52 | JT | CALL | LM cell. |
| 004-278104 | 03/12/2026 | 17:25 | JT | CALL | RPC. Slow season, works for a pool builder. |
| 004-278104 | 06/10/2026 | 11:46 | JT | CALL | Pd \$135.00 by phone. |
| 004-278104 | 07/09/2026 | 12:24 | JT | CALL | Pd \$135.00 by phone. |
| 004-278104 | 08/11/2026 | 12:53 | JT | CALL | Pd \$135.00 by phone. Wants us to bring the acct current like we did last Nov. Told her I would put the request in the notes. |
| 004-323389 | 05/14/2026 | 14:36 | MF | CALL | RPC, upset, says all calls go to her lawyer. |
| 004-323389 | 05/20/2026 | 13:38 | SM | ATTY | Letter of representation rec'd, consumer attorney in Winter Park. Not a bankruptcy. Attorney name on acct screen. No direct contact with cust. |
| 004-323389 | 06/25/2026 | 14:33 | SM | ATTY | Atty asked for pay history, sent. |
| 004-323389 | 08/06/2026 | 13:06 | SM | ATTY | Final demand sent to atty. |
| 004-323389 | 08/20/2026 | 15:36 | SM | ATTY | No reply from atty to final demand. |
| 004-346550 | 05/13/2026 | 17:22 | JT | CALL | RPC. Asked what we would take to close it. |
| 004-346550 | 06/10/2026 | 08:38 | JT | SIF | Settlement letter mailed, \$1,500.00 by 6/30/26, void after. |
| 004-346550 | 07/01/2026 | 08:24 | JT | SIF | Nothing rec'd. Offer expired 6/30. |
| 004-346550 | 07/22/2026 | 19:20 | JT | CALL | LM cell. Hung up on second try. |
| 004-346550 | 08/07/2026 | 16:04 | JT | LTR | Final demand mailed for full balance. |
| 004-360484 | 04/30/2026 | 06:02 | SYS | TEXT | Reminder text sent, no reply. |
| 004-360484 | 05/18/2026 | 17:44 | JF | PTP | RPC. Promised one pmt of \$135.02 by 5/30. |
| 004-360484 | 06/01/2026 | 09:33 | JF | BP | BP, nothing posted by 5/30. No answer today. |
| 004-360484 | 06/10/2026 | 17:38 | JF | CALL | No answer x2, diff times of day. |
| 004-360484 | 06/24/2026 | 15:00 | JF | CALL | RPC. Asked about refinancing, turned down for past due status. |
| 004-360484 | 07/17/2026 | 17:30 | JF | CALL | Number no longer in service. Email sent. |
| 004-360484 | 07/17/2026 | 17:33 | JF | CALL | RPC. Paid \$45.00, says that is all there is. Adv it does not move the due date. |
| 004-360484 | 08/01/2026 | 09:57 | JF | LTR | Final demand mailed. No returned mail so far. |
| 004-360484 | 08/10/2026 | 19:17 | JF | CALL | No answer, no reply to final demand. |
| 004-363309 | 06/10/2026 | 09:08 | MF | CALL | Person at this number says she never bought anything from us. Sent ID theft affidavit form. |
| 004-363309 | 06/17/2026 | 13:13 | SM | FRD | Affidavit and OPD police report rec'd. ID on the contract is not hers, confirmed identity theft. First four payments came from a prepaid card. Status FRD. |
| 004-363309 | 06/24/2026 | 14:54 | SM | FRD | Credit bureaus told to block tradeline. No further contact with victim. |
| 004-410606 | 04/17/2026 | 08:26 | JT | CALL | RPC. Says it slipped by, will pay online. |
| 004-410606 | 05/07/2026 | 09:38 | JT | CALL | RPC. Daughter in hospital, could not talk. |
| 004-410606 | 05/28/2026 | 17:51 | MF | POE | Employer verified by phone, co-buyer is RN at hospital, full time. |
| 004-410606 | 05/30/2026 | 12:50 | JT | CALL | RPC, short call. "Call me next week." |
| 004-410606 | 06/15/2026 | 15:52 | JT | CALL | RPC. Cannot give a pay date. |
| 004-410606 | 07/01/2026 | 15:31 | JT | CALL | RPC. Asked about refinancing, turned down for past due status. |
| 004-410606 | 07/18/2026 | 14:47 | JT | LTR | Final demand letter mailed, 10 days. |
| 004-410606 | 07/28/2026 | 12:46 | JT | CALL | LM cell after final demand. |
| 004-428782 | 03/18/2026 | 10:11 | JT | CALL | LM home, no call back. |
| 004-428782 | 04/03/2026 | 08:26 | JT | PTP | RPC. Promised one pmt of \$65.00 by 4/13. |
| 004-428782 | 04/15/2026 | 10:42 | JT | BP | BP, nothing posted by 4/13. No answer today. |
| 004-428782 | 04/29/2026 | 12:52 | JT | CALL | RPC. Says spouse handles the bills, asked us to try another day. |
| 004-428782 | 05/13/2026 | 17:08 | JT | CALL | No contact this month. Skip search shows same address and phone. |
| 004-428782 | 06/01/2026 | 12:50 | JT | CALL | No answer x2, diff times of day. |
| 004-428782 | 06/30/2026 | 14:04 | JT | CALL | Number no longer in service. Email sent. |
| 004-428782 | 07/28/2026 | 11:02 | JT | CALL | RPC. Asked about refinancing, turned down for past due status. |

… (374 more rows in the original file)

## Payment\_History\_2025-09\_to\_2026-08-23.csv

[Open the file](inputs/Payment_History_2025-09_to_2026-08-23.csv) · CSV table, 30 KB

| ACCT\_NO | POST\_DATE | TRAN | CHANNEL | AMOUNT | TO\_FIN\_CHG | TO\_PRINCIPAL | TO\_LATE\_CHG | REF |
|---|---|---|---|---|---|---|---|---|
| 004-156143 | 09/16/2025 | PMT | WEB | 176.08 | 105.55 | 70.53 | 0.00 | 4417110 |
| 004-156143 | 10/19/2025 | PMT | WEB | 176.08 | 98.31 | 77.77 | 0.00 | 4445463 |
| 004-156143 | 11/14/2025 | PMT | MAIL | 176.08 | 76.41 | 99.67 | 0.00 | 4470656 |
| 004-156143 | 12/17/2025 | PMT | WEB | 176.08 | 95.27 | 80.81 | 0.00 | 4498876 |
| 004-156143 | 01/27/2026 | PMT | WEB | 176.08 | 116.64 | 59.44 | 0.00 | 4542209 |
| 004-156143 | 03/03/2026 | PMT | STORE | 176.08 | 98.49 | 77.59 | 0.00 | 4575836 |
| 004-156143 | 03/21/2026 | PMT | WEB | 176.08 | 49.92 | 126.16 | 0.00 | 4591093 |
| 004-190091 | 09/03/2025 | PMT | WEB | 108.09 | 48.80 | 59.29 | 0.00 | 4407368 |
| 004-190091 | 10/02/2025 | PMT | PHONE | 108.09 | 44.63 | 63.46 | 0.00 | 4431536 |
| 004-190091 | 11/02/2025 | PMT | WEB | 108.09 | 46.55 | 61.54 | 0.00 | 4462973 |
| 004-190091 | 12/03/2025 | PMT | MAIL | 108.09 | 45.43 | 62.66 | 0.00 | 4489900 |
| 004-190091 | 01/19/2026 | PMT | PHONE | 108.09 | 67.15 | 40.94 | 0.00 | 4533439 |
| 004-190091 | 02/08/2026 | PMT | WEB | 108.09 | 28.09 | 80.00 | 0.00 | 4557916 |
| 004-190091 | 03/12/2026 | PMT | WEB | 108.09 | 43.44 | 64.65 | 0.00 | 4584247 |
| 004-190091 | 04/09/2026 | PMT | WEB | 108.09 | 36.94 | 71.15 | 0.00 | 4602516 |
| 004-278104 | 09/12/2025 | PMT | MAIL | 135.00 | 27.79 | 107.21 | 0.00 | 4414149 |
| 004-278104 | 10/08/2025 | PMT | MAIL | 135.00 | 24.43 | 110.57 | 0.00 | 4435625 |
| 004-278104 | 11/12/2025 | PMT | PHONE | 135.00 | 30.98 | 104.02 | 0.00 | 4469636 |
| 004-278104 | 06/10/2026 | PMT | PHONE | 135.00 | 92.55 | 42.45 | 0.00 | 4612204 |
| 004-278104 | 07/09/2026 | PMT | PHONE | 135.00 | 0.00 | 135.00 | 0.00 | 4614384 |
| 004-278104 | 08/11/2026 | PMT | PHONE | 135.00 | 0.00 | 135.00 | 0.00 | 4615878 |
| 004-323389 | 09/13/2025 | PMT | WEB | 155.20 | 64.70 | 90.50 | -0.00 | 4415829 |
| 004-323389 | 10/20/2025 | PMT | WEB | 155.20 | 70.61 | 84.59 | -0.00 | 4445887 |
| 004-323389 | 11/11/2025 | PMT | WEB | 155.20 | 40.92 | 114.28 | -0.00 | 4468977 |
| 004-323389 | 12/30/2025 | PMT | PHONE | 155.20 | 87.91 | 67.29 | -0.00 | 4511360 |
| 004-323389 | 01/16/2026 | PMT | WEB | 155.20 | 29.84 | 125.36 | -0.00 | 4531578 |
| 004-323389 | 02/16/2026 | PMT | STORE | 155.20 | 52.18 | 103.02 | -0.00 | 4565659 |
| 004-323389 | 03/28/2026 | PMT | STORE | 155.20 | 64.96 | 90.24 | 0.00 | 4593413 |
| 004-346550 | 09/07/2025 | PMT | STORE | 139.72 | 57.01 | 82.71 | 0.00 | 4409997 |
| 004-346550 | 10/10/2025 | PMT | WEB | 139.72 | 59.20 | 80.52 | 0.00 | 4437828 |
| 004-346550 | 11/09/2025 | PMT | STORE | 139.72 | 52.49 | 87.23 | -0.00 | 4467260 |
| 004-346550 | 12/20/2025 | PMT | PHONE | 139.72 | 69.78 | 69.94 | 0.00 | 4501391 |
| 004-346550 | 01/13/2026 | PMT | STORE | 139.72 | 39.93 | 99.79 | -0.00 | 4527753 |
| 004-346550 | 02/13/2026 | PMT | PHONE | 139.72 | 49.88 | 89.84 | 0.00 | 4564019 |
| 004-346550 | 03/14/2026 | PMT | WEB | 139.72 | 45.23 | 94.49 | 0.00 | 4585960 |
| 004-360484 | 09/19/2025 | PMT | WEB | 135.02 | 56.77 | 78.25 | 0.00 | 4420309 |
| 004-360484 | 10/21/2025 | PMT | PHONE | 135.02 | 57.13 | 77.89 | 0.00 | 4447745 |
| 004-360484 | 11/25/2025 | PMT | WEB | 135.02 | 60.88 | 74.14 | 0.00 | 4481314 |
| 004-360484 | 12/31/2025 | PMT | PHONE | 135.02 | 61.04 | 73.98 | 0.00 | 4514593 |
| 004-360484 | 01/27/2026 | PMT | STORE | 135.02 | 44.61 | 90.41 | 0.00 | 4542423 |
| 004-360484 | 02/28/2026 | PMT | WEB | 135.02 | 51.16 | 83.86 | 0.00 | 4571380 |
| 004-360484 | 03/25/2026 | PMT | WEB | 135.02 | 38.74 | 96.28 | 0.00 | 4592192 |
| 004-360484 | 07/17/2026 | PMT | WEB | 45.00 | 45.00 | 0.00 | 0.00 | 4614820 |
| 004-363309 | 01/24/2026 | PMT | STORE | 227.41 | 110.61 | 116.80 | 0.00 | 4537957 |
| 004-363309 | 03/06/2026 | PMT | MAIL | 227.41 | 134.80 | 92.61 | -0.00 | 4579127 |
| 004-363309 | 03/30/2026 | PMT | WEB | 227.41 | 77.69 | 149.72 | 0.00 | 4594635 |
| 004-363309 | 04/28/2026 | PMT | STORE | 227.41 | 91.50 | 135.91 | 0.00 | 4610009 |
| 004-410606 | 09/09/2025 | PMT | WEB | 301.06 | 187.30 | 113.76 | -0.00 | 4411807 |
| 004-410606 | 10/05/2025 | PMT | WEB | 301.06 | 145.83 | 155.23 | 0.00 | 4432903 |
| 004-410606 | 11/02/2025 | PMT | WEB | 301.06 | 154.49 | 146.57 | 0.00 | 4463021 |
| 004-410606 | 12/13/2025 | PMT | WEB | 301.06 | 222.67 | 78.39 | 0.00 | 4498075 |
| 004-410606 | 01/21/2026 | PMT | PHONE | 301.06 | 210.01 | 91.05 | 0.00 | 4536098 |
| 004-410606 | 02/07/2026 | PMT | WEB | 301.06 | 90.63 | 210.43 | 0.00 | 4557705 |
| 004-410606 | 03/14/2026 | PMT | PHONE | 301.06 | 182.26 | 118.80 | 0.00 | 4586548 |
| 004-428782 | 09/09/2025 | PMT | WEB | 65.00 | 12.56 | 52.44 | 0.00 | 4411978 |
| 004-428782 | 10/14/2025 | PMT | MAIL | 65.00 | 16.00 | 49.00 | 0.00 | 4440936 |
| 004-428782 | 11/20/2025 | PMT | STORE | 65.00 | 16.02 | 48.98 | 0.00 | 4476843 |
| 004-428782 | 12/16/2025 | PMT | STORE | 65.00 | 10.63 | 54.37 | 0.00 | 4498384 |
| 004-428782 | 01/24/2026 | PMT | PHONE | 65.00 | 14.90 | 50.10 | 0.00 | 4538855 |

… (420 more rows in the original file)

## Scrub\_Results\_2026-08-20.csv

[Open the file](inputs/Scrub_Results_2026-08-20.csv) · CSV table, 1 KB

| ACCT\_NO | TYPE | MATCH | CHAPTER | CASE\_OR\_SOURCE | COURT | EVENT\_DATE | STATUS\_08\_20 | FIRST\_REPORTED |
|---|---|---|---|---|---|---|---|---|
| 004-605282 | BK | A | Ch 7 | 6:26-bk-03912 | M.D. Fla. Orlando | 07/06/2026 | Open | 07/09/2026 |
| 007-516203 | BK | A | Ch 13 | 6:26-bk-04106 | M.D. Fla. Orlando | 07/17/2026 | Open | 07/21/2026 |
| 011-507767 | BK | A | Ch 7 | 6:26-bk-04588 | M.D. Fla. Orlando | 08/10/2026 | Open | 08/12/2026 |
| 015-485082 | DEC | A |   |   |   | 05/08/2026 | Deceased, primary only | 06/18/2026 |
| 019-409555 | BK | A | Ch 13 | 6:26-bk-01877 | M.D. Fla. Orlando | 04/02/2026 | Dismissed 06/30/2026 | 04/06/2026 |
| 022-682413 | DEC | A |   |   |   | 05/29/2026 | Deceased | 07/02/2026 |
| 023-672266 | MIL | A |   | DMDC |   | 05/18/2026 | Active duty | 06/15/2026 |
| 024-308608 | DEC | A |   |   |   | 04/11/2026 | Deceased | 05/21/2026 |
| 026-464353 | BK | C | Ch 7 | 6:26-bk-03350 | M.D. Fla. Orlando | 06/10/2026 | Open | 07/22/2026 |
