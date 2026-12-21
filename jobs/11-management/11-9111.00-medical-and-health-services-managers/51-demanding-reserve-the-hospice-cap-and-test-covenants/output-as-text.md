# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Q3\_2026\_Cap\_Reserve\_and\_Covenants.xlsx

[Open the file](output/Q3_2026_Cap_Reserve_and_Covenants.xlsx) · Excel workbook, 1.6 MB

**Sheet: Summary**

| Q3 2026 Medicare cap reserve, covenants and cash - summary |   |   |   |   |
|---|---|---|---|---|
| Elm Fork Hospice, LLC (45-1796) and Cedar Prairie Hospice (74-1791). Every figure on this page is a live link. Amounts in dollars. |   |   |   |   |
| What we owe Medicare (Cedar Prairie, 74-1791) | Expected in the end | Already paid | Still to pay | What it is |
| Cap year 2023 | 45467.1 | 0 | 45467.1 | Seller's period. Was under the cap when determined |
| Cap year 2024 | 311680 | 207126 | 104554 | Seller's period. Recount since the 2025 letter |
| Cap year 2025 | 831849 | 411833 | 420016 | Straddles the closing. Final letter still to come |
| Cap year 2026 | 1,477,926.87 | 0 | 1,477,926.87 | Our full year. First payment due February 2027 |
| Total | 2,666,922.87 | 618959 | 2,047,963.66 |   |
| The entry at 09/30/2026 |   |   |   |   |
| Account 2350 on the books | 224500 |   |   | Two placeholders, one for a year that is now closed |
| Account 2350 as it should be | 2,047,963.66 |   |   | Reserve\_JE |
| Entry 1: increase the reserve | 1,823,463.65 |   |   | Debit 4190, credit 2350 |
| Entry 2: receivable from seller's escrow | 442874 |   |   | Needs a written claim received by 11/30/2026 |
| Entry 3: term loan shown as current | 3,857,142.90 |   |   | Presentation only |
| Bank covenants at 09/30/2026 |   |   |   |   |
| 7.1 Fixed Charge Coverage Ratio (at least 1.20) | 0.3221 |   |   | Fails. 1.87x before the entries |
| 7.2 Liquidity (at least 2,000,000) | 2,538,122.97 |   |   | Passes on cash alone |
| 7.7 Capital spending, year to date (not over 400,000) | 265000 |   |   | Passes |
| Shortfall on 7.1 | 1,076,823.19 |   |   | More than the 500,000 equity cure allows. A waiver is needed |
| 7.1 at 06/30/2026, corrected | 0.5272 |   |   | Certified at 1.88x in August. A corrected certificate is due |
| Cash |   |   |   |   |
| Cap year 2026 payment, February 2027 | 1,069,785.45 |   |   | With the self-determination |
| Planning case, 12/31/2026 | 2,338,766.30 |   |   | Cash |
| Planning case, 03/31/2027 | 2,161,104.91 |   |   | Bank minimum is 2,000,000 |
| 03/31/2027 if the cap year 2025 demand also arrives | 1,790,248.01 |   |   | Below the minimum |
| Requests |   |   |   |   |
| 1. Memory care outreach team | No |   |   | Submitted margin 537,920; after the cap -190,431 |
| 2. Clinical record and billing system | Yes, with consent |   |   | Sign by 11/30/2026, only after Trinity consents in writing |
| 3. Waxahachie relocation | No |   |   | Breaks the FY2027 capital limit; renew the lease by 02/26/2027 |
| 4. Hospital liaison nurse | Yes |   |   | Loses 38,600 a year on its own; removes far more in cap liability |
| 5. Member distribution, 12/15/2026 | No |   |   | Loan agreement does not allow it |
| Checks (each should read OK) |   |   |   |   |
| Contractor beneficiary counts reproduced (5 of 5) | OK |   |   | Erosion A |
| Payments agree to the general ledger | OK |   |   | Payments |
| PS&amp;R plus open-claim days agree to the stay extract | OK |   |   | Payments |
| Entries balance; balance sheet balances | OK |   |   | Reserve\_JE, GL\_BS |
| Reserve after entries agrees to the calculation | OK |   |   | GL\_BS, Cap |
| Escrow balance agrees to the bank statement | OK |   |   | Escrow |
| How to follow it |   |   |   |   |
| Stays (patient days) &gt; CP\_Count and EF\_Count (beneficiaries) &gt; Erosion (final count) |   |   |   |   |
| PSR and OpenClaims &gt; Payments &gt; Cap (count x cap amount against payments) |   |   |   |   |
| Cap &gt; Reserve\_JE (entries), with Escrow (seller's share) &gt; GL\_PL and GL\_BS (before and after) |   |   |   |   |
| GL\_PL and GL\_BS &gt; FCCR &gt; Certificate, Covenants, Q2\_Corrected |   |   |   |   |
| Requests and Cash (through March) &gt; Sensitivity. Assumptions and dates are on Notes |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |
|---|---|---|
| Blue = typed in from a source document or a judgment. Change blue cells only; everything else recalculates. |   |   |
| Dates |   |   |
| Count date: census and PS&amp;R as of | 2026-10-31 | Stay extract Read me; PS&amp;R header |
| Balance sheet date | 2026-09-30 |   |
| Date this result is known to a Responsible Officer | 2026-11-12 | Assumed: the day these drafts are delivered. Starts the 3-Business-Day clock in 6.3 |
| Date the escrow claim notice goes to the courier | 2026-11-13 | Recommended. Next Business Day counts as received (APA 11.2) |
| Cap amount per beneficiary |   |   |
| Cap year 2022 | 31297.6 | Determination HC-22-74179-0611, line 2 |
| Cap year 2023 | 32486.9 | Determination HC-23-74179-0388, line 2 |
| Cap year 2024 | 33494 | Determination HC-24-74179-0702, line 2 |
| Cap year 2025 | 34465.3 | Self-determination filed 02/25/2026, line 2 |
| Cap year 2026 | 35361.4 | Q2 certificate file, Cap check tab; agrees to the rate in use for cap year 2026 |
| Contractor determinations and payments already made - Cedar Prairie |   |   |
| Cap year 2022 sequestration share | 0.0073 | Determination line 8 |
| Sequestration, cap years 2023-2026 | 0.02 | Determinations; PS&amp;R |
| Cap year 2022 total Medicare payments | 3,980,163.91 | Determination line 6 (PS&amp;R in the folder starts with cap year 2023) |
| Cap year 2022 overpayment determined | 217109 | Line 9, before our ownership |
| Cap year 2023 overpayment determined | 0 | Line 9: none |
| Cap year 2024 overpayment determined and paid | 207126 | Line 9; escrow claim no. 1 |
| Cap year 2025 self-determination paid 02/25/2026 | 411833 | Wire 0225-118 |
| Part of the February 2026 payment charged to income (4190) | 321833 | Account 2350 detail, 02/25/2026: 411,833.26 less the 90,000 reserve |
| Cap year 2022 determination date | 2023-08-22 |   |
| Cap year 2023 determination date | 2024-07-30 |   |
| Cap year 2024 determination date | 2025-08-12 |   |
| Reopening window, months | 36 | 42 CFR 405.1885: three years from the determination |
| Cap count projection |   |   |
| Erosion basis used for the reserve (1 to 5) | 1 | 1 = average of the latest two cap years (used). 2 = average of all years. 3 = latest year only. 4 = no erosion after 10/31/2026. 5 = only to January 31, 2027 |
| Purchase agreement and escrow |   |   |
| Deductible, applied once | 50000 | APA 8.3 |
| Escrow deposit | 600000 | APA Art. I; escrow statement |
| Claim no. 1 paid to us 10/24/2025 | 157126 | Escrow statement |
| Last day a cap claim can be received | 2026-11-30 | APA 8.5 |
| Escrow balance released to seller | 2026-12-01 | APA 8.6 |
| Loan agreement |   |   |
| Fixed Charge Coverage Ratio, minimum | 1.2 | 7.1 |
| Liquidity, minimum | 2000000 | 7.2 |
| Limit on prior-period payor settlement add-back | 250000 | Adjusted EBITDA (d) |
| Equity cure, maximum | 500000 | 7.9 |
| Revolving Commitment | 1000000 | Undrawn |
| Distribution test: coverage including the distribution | 1.35 | 7.6(b) |
| Distribution test: Liquidity after payment | 2500000 | 7.6(c) |
| Unfinanced capital expenditures, per fiscal year | 400000 | 7.7(a) |
| Single project needing consent while a Default exists, over | 50000 | 7.7(b) |
| Default rate premium | 0.03 | 2.9, at the bank's election |
| Bank holidays used in Business Day counts |   |   |
| Veterans Day | 2026-11-11 |   |
| Thanksgiving | 2026-11-26 | The Friday after is treated as a Business Day (banks open) |
| Christmas | 2026-12-25 |   |
| New Year's Day | 2027-01-01 |   |
| Martin Luther King Jr. Day | 2027-01-18 |   |
| Presidents Day | 2027-02-15 |   |
| Cash timing |   |   |
| Month escrow money arrives | 2027-01-31 | Undisputed claim is payable about 12/31/2026 (Escrow tab); January used to be safe |
| Month cap year 2026 is paid | 2027-02-28 | Self-determination due five months after year end. 02/28/2027 is a Sunday: pay by Friday 02/26 |
| Month the cap year 2025 final demand is paid, if it comes | 2027-01-31 | Not in the planning case. Overdue against the July-August pattern of earlier years; 15 days to pay |
| Months from service to cash, new admissions | 1 | Assumed |

**Sheet: Stays**

| Patient days: every stay, both provider numbers and other hospices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: stay extract pulled 11/02/2026, sorted by beneficiary. Columns A to H are the source; columns I onward are calculated. Medicare Advantage (MCR-xx MA) counts: original Medicare pays hospice for these patients. VA, Medicaid, commercial and charity days do not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start and Through are both days of care. "End used" fills a blank Through with the count date. Rows 5-6 hold the cap year or cut-off date each column measures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Cedar Prairie Medicare days in cap year |   |   |   |   | Elm Fork Medicare days in cap year |
|   |   |   |   |   |   |   |   |   |   | 2022 | 2023 | 2024 | 2025 | 2026 | 2024 |
| Provider | MRN | Bene\_key | Payer | Start | Through | Discharge reason | Place of care / other hospice | Medi-care | End used | days | days | days | days | days | days |
| 74-1791 | CP8598 | 2252WG9R | MCR-UHC MA | 2025-05-24 | 2026-07-13 | Deceased | SNF | 1 | 2026-07-13 | 0 | 0 | 0 | 130 | 286 | 0 |
| 74-1791 | CP7713 | 2288KN79 | CHARITY | 2022-09-20 | 2024-10-04 | Deceased | ALF | 0 | 2024-10-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF45284 | 22AZHX68 | VA-CCN | 2025-03-08 | 2025-04-20 | Deceased | SNF | 0 | 2025-04-20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF45418 | 22L79W8Y | MCR-A | 2025-05-02 | 2026-04-23 | Deceased | SNF | 1 | 2026-04-23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF45574 | 22Y98MU2 | MCR-A | 2025-06-30 | 2025-07-16 | Deceased | Home | 1 | 2025-07-16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF43997 | 22YDDFFH | MCR-A | 2024-01-06 | 2024-01-07 | Deceased | Home | 1 | 2024-01-07 | 0 | 0 | 0 | 0 | 0 | 2 |
| 45-1796 | EF42695 | 22YWD9P9 | MCR-HUM MA | 2022-10-26 | 2022-12-15 | Deceased | ALF | 1 | 2022-12-15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF44806 | 22ZC5ZCD | MCR-A | 2024-09-25 | 2025-02-20 | Deceased | SNF | 1 | 2025-02-20 | 0 | 0 | 0 | 0 | 0 | 6 |
| 45-1796 | EF42965 | 2389M3TR | MCR-A | 2023-01-31 | 2023-02-09 | Deceased | Home | 1 | 2023-02-09 | 0 | 0 | 0 | 0 | 0 | 0 |
| Other |   | 23GG4RMH | MCR | 2021-06-07 | 2021-06-11 |   | Red Oak Hospice Services | 1 | 2021-06-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF41344 | 23GG4RMH | MCR-A | 2021-06-12 | 2022-08-17 | Deceased | Home | 1 | 2022-08-17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 74-1791 | CP8752 | 23PQSVTA | MCR-UHC MA | 2025-11-13 | 2026-01-21 | Deceased | Home | 1 | 2026-01-21 | 0 | 0 | 0 | 0 | 70 | 0 |
| 74-1791 | CP8570 | 24E3MXJF | CHARITY | 2025-04-21 | 2025-04-21 | Deceased | Home | 0 | 2025-04-21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF44808 | 24MYX4AP | CHARITY | 2024-09-25 | 2024-09-28 | Deceased | SNF | 0 | 2024-09-28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF41919 | 24PZ7DVR | MCR-A | 2022-02-20 | 2022-02-20 | Deceased | Home | 1 | 2022-02-20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF42492 | 24XGQHKM | MCR-HUM MA | 2022-08-26 | 2022-09-12 | Deceased | ALF | 1 | 2022-09-12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF41232 | 25EV5T4A | MCR-UHC MA | 2020-06-26 | 2021-09-02 | Revoked | Home | 1 | 2021-09-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF41232 | 25EV5T4A | MCR-UHC MA | 2021-11-05 | 2023-01-22 | Deceased | Home | 1 | 2023-01-22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF44278 | 25GZY7NC | MCR-HUM MA | 2024-03-23 | 2024-10-22 | Deceased | SNF | 1 | 2024-10-22 | 0 | 0 | 0 | 0 | 0 | 192 |
| 45-1796 | EF42176 | 25UWFMKS | MCR-UHC MA | 2022-05-17 | 2022-05-20 | Deceased | Home | 1 | 2022-05-20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 74-1791 | CP7880 | 2664Q6BQ | MCR-A | 2023-04-16 | 2023-06-01 | Deceased | SNF | 1 | 2023-06-01 | 0 | 47 | 0 | 0 | 0 | 0 |
| 74-1791 | CP7603 | 26FRBALA | MCR-A | 2022-04-24 | 2024-04-29 | Deceased | ALF memory care | 1 | 2024-04-29 | 160 | 365 | 212 | 0 | 0 | 0 |
| 45-1796 | EF44297 | 27A4UA5U | MCR-A | 2024-03-27 | 2024-04-04 | Deceased | Home | 1 | 2024-04-04 | 0 | 0 | 0 | 0 | 0 | 9 |
| 45-1796 | EF43548 | 27FY2ZJY | MCR-HUM MA | 2023-08-03 | 2023-12-19 | Deceased | SNF | 1 | 2023-12-19 | 0 | 0 | 0 | 0 | 0 | 80 |
| 45-1796 | EF44094 | 27P7XKS7 | MCR-UHC MA | 2024-01-31 | 2024-07-13 | Deceased | Home | 1 | 2024-07-13 | 0 | 0 | 0 | 0 | 0 | 165 |
| 45-1796 | EF41724 | 27YFH7M3 | MCR-AET MA | 2021-12-20 | 2022-01-11 | Deceased | Home | 1 | 2022-01-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF46484 | 285NP5QF | MCR-A | 2026-05-12 | 2026-07-07 | Deceased | SNF | 1 | 2026-07-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 74-1791 | CP7905 | 28HUD7A9 | MCR-A | 2023-05-12 | 2023-05-14 | Deceased | ALF memory care | 1 | 2023-05-14 | 0 | 3 | 0 | 0 | 0 | 0 |
| 45-1796 | EF44000 | 28KPRAYN | MCR-A | 2024-01-07 | 2024-02-10 | Deceased | ALF | 1 | 2024-02-10 | 0 | 0 | 0 | 0 | 0 | 35 |
| 45-1796 | EF43401 | 28MPUTVH | MCR-A | 2023-06-15 | 2023-06-20 | Deceased | SNF | 1 | 2023-06-20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF42121 | 28XPPAUK | MCR-A | 2022-04-28 | 2022-05-03 | Deceased | Home | 1 | 2022-05-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF44309 | 28XRQEYY | COMM-BCBSTX | 2024-03-29 | 2024-05-05 | Deceased | ALF memory care | 0 | 2024-05-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 74-1791 | CP8951 | 29BYRYKV | MCR-A | 2026-05-19 | 2026-10-11 | Deceased | ALF | 1 | 2026-10-11 | 0 | 0 | 0 | 0 | 135 | 0 |
| 45-1796 | EF42495 | 29LHNXUQ | MCR-A | 2022-08-26 | 2023-01-06 | Deceased | Home | 1 | 2023-01-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| Other |   | 29LMGA7T | MCR | 2026-05-05 | 2026-05-21 |   | Navarro County Hospice | 1 | 2026-05-21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 74-1791 | CP8953 | 29LMGA7T | MCR-A | 2026-05-22 | 2026-08-02 | No longer terminally ill | SNF | 1 | 2026-08-02 | 0 | 0 | 0 | 0 | 73 | 0 |
| 74-1791 | CP8953 | 29LMGA7T | MCR-A | 2026-09-06 | 2026-09-29 | Deceased | SNF | 1 | 2026-09-29 | 0 | 0 | 0 | 0 | 24 | 0 |
| 74-1791 | CP9056 | 29R3LWWY | MCR-A | 2026-08-28 |   |   | ALF memory care | 1 | 2026-10-31 | 0 | 0 | 0 | 0 | 34 | 0 |
| 74-1791 | CP8373 | 29TEE8JH | MCR-A | 2024-10-06 | 2024-10-20 | Deceased | ALF | 1 | 2024-10-20 | 0 | 0 | 0 | 15 | 0 | 0 |
| 45-1796 | EF46462 | 2A2FJG2G | MCR-A | 2026-05-01 | 2026-06-17 | Deceased | Home | 1 | 2026-06-17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF44521 | 2A5BD275 | MCR-A | 2024-06-15 | 2024-07-16 | Deceased | Home | 1 | 2024-07-16 | 0 | 0 | 0 | 0 | 0 | 32 |
| 45-1796 | EF46079 | 2AG2JMT6 | MCR-AET MA | 2025-12-25 | 2025-12-28 | Deceased | Home | 1 | 2025-12-28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 74-1791 | CP7868 | 2AQXEUUP | MCR-A | 2023-04-08 | 2023-05-07 | Deceased | ALF memory care | 1 | 2023-05-07 | 0 | 30 | 0 | 0 | 0 | 0 |
| 45-1796 | EF46670 | 2AR2LKAD | COMM-BCBSTX | 2026-07-23 | 2026-08-16 | Deceased | SNF | 0 | 2026-08-16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF45924 | 2ATSWQ3S | VA-CCN | 2025-10-29 | 2026-02-12 | Deceased | Home | 0 | 2026-02-12 | 0 | 0 | 0 | 0 | 0 | 0 |
| Other |   | 2AXYVSK2 | MCR | 2025-10-29 | 2026-02-16 |   | Bluebonnet Family Hospice | 1 | 2026-02-16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF46228 | 2AXYVSK2 | MCR-A | 2026-02-17 | 2026-02-20 | Deceased | Home | 1 | 2026-02-20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF41475 | 2AZEVBKP | MCR-AET MA | 2021-09-28 | 2021-10-04 | Deceased | SNF | 1 | 2021-10-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF43719 | 2B9YVPXC | MCR-A | 2023-09-28 | 2023-09-29 | Deceased | SNF | 1 | 2023-09-29 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF45681 | 2BX2F4ED | MCR-A | 2025-08-03 | 2025-08-05 | Moved out of area | Home | 1 | 2025-08-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF41596 | 2CLWDKJ5 | MCR-A | 2021-11-02 | 2022-02-28 | Deceased | SNF | 1 | 2022-02-28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF46333 | 2D8CH3K2 | MCR-A | 2026-03-18 | 2026-04-07 | Deceased | SNF | 1 | 2026-04-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45-1796 | EF43453 | 2DMYUE64 | MCR-A | 2023-07-05 | 2025-01-20 | Transferred | ALF memory care | 1 | 2025-01-20 | 0 | 0 | 0 | 0 | 0 | 366 |
| Other |   | 2DMYUE64 | MCR | 2025-01-21 | 2025-02-23 |   | Bluebonnet Family Hospice | 1 | 2025-02-23 | 0 | 0 | 0 | 0 | 0 | 0 |

… (4,139 more rows and more columns in the original file)

**Sheet: CP\_Count**

| Cedar Prairie (74-1791): beneficiary count, patient-by-patient proportional method |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Share of each patient = Medicare days here in the cap year / all Medicare hospice days at every hospice through the cut-off date (42 CFR 418.309(c)). Sum of shares = beneficiaries for the cap. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The bottom number keeps growing while a patient stays in care, so the share, and our cap, keep shrinking after year end. Totals show at least 1 to avoid dividing by zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Days here in cap year |   |   |   |   | All hospice days through |   |   |   |   |   |   |   |   |   |
| Total | 22175 | 22075 | 24256 | 27893 | 34649 | 42218 | 48266 | 57997 | 66924 | 73389 | 81884 | 84373 | 94025 | 101355 | 114339 |
| Bene\_key | 2022 | 2023 | 2024 | 2025 | 2026 | 2022-10-31 | 2023-01-31 | 2023-06-30 | 2023-10-31 | 2024-01-31 | 2024-05-31 | 2024-06-30 | 2024-10-31 | 2025-01-31 | 2025-06-30 |
| 2252WG9R | 0 | 0 | 0 | 130 | 286 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 38 |
| 23PQSVTA | 0 | 0 | 0 | 0 | 70 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2664Q6BQ | 0 | 47 | 0 | 0 | 0 | 1 | 1 | 47 | 47 | 47 | 47 | 47 | 47 | 47 | 47 |
| 26FRBALA | 160 | 365 | 212 | 0 | 0 | 191 | 283 | 433 | 556 | 648 | 737 | 737 | 737 | 737 | 737 |
| 28HUD7A9 | 0 | 3 | 0 | 0 | 0 | 1 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 29BYRYKV | 0 | 0 | 0 | 0 | 135 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 29LMGA7T | 0 | 0 | 0 | 0 | 97 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 29R3LWWY | 0 | 0 | 0 | 0 | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 29TEE8JH | 0 | 0 | 0 | 15 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 15 | 15 | 15 |
| 2AQXEUUP | 0 | 30 | 0 | 0 | 0 | 1 | 1 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| 2E47ZSGV | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2EENN5J5 | 0 | 0 | 300 | 147 | 0 | 1 | 1 | 1 | 101 | 193 | 314 | 344 | 467 | 559 | 583 |
| 2EYLFBPY | 0 | 0 | 145 | 233 | 0 | 1 | 1 | 1 | 1 | 1 | 23 | 53 | 176 | 268 | 378 |
| 2F8WLF8V | 0 | 0 | 0 | 3 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 3 |
| 2H7QJRWK | 0 | 0 | 260 | 365 | 365 | 1 | 1 | 1 | 1 | 17 | 138 | 168 | 291 | 383 | 533 |
| 2LV6TDEW | 0 | 83 | 0 | 0 | 0 | 1 | 1 | 75 | 83 | 83 | 83 | 83 | 83 | 83 | 83 |
| 2PJVFEGC | 177 | 0 | 0 | 0 | 0 | 936 | 936 | 936 | 936 | 936 | 936 | 936 | 936 | 936 | 936 |
| 2PP7L4W5 | 0 | 0 | 107 | 256 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 15 | 138 | 230 | 363 |
| 2QZVUY4A | 0 | 0 | 0 | 49 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 6 | 49 | 49 |
| 2SHPUMH3 | 14 | 0 | 0 | 0 | 0 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 |
| 2TATKN5N | 0 | 0 | 12 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 12 | 12 | 12 |
| 2UEQLT8H | 112 | 0 | 0 | 0 | 0 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 112 |
| 2V8UE7SH | 0 | 16 | 0 | 0 | 0 | 1 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| 2XUGGJPA | 365 | 279 | 0 | 0 | 0 | 767 | 859 | 1009 | 1015 | 1015 | 1015 | 1015 | 1015 | 1015 | 1015 |
| 2Y49GC7U | 0 | 0 | 0 | 37 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 26 | 37 |
| 2Z6L8YLN | 0 | 7 | 0 | 0 | 0 | 1 | 1 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| 33DTK72T | 5 | 0 | 0 | 0 | 0 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| 34F65YUS | 0 | 7 | 0 | 0 | 0 | 1 | 1 | 1 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| 366GP5ZS | 0 | 205 | 48 | 0 | 0 | 1 | 1 | 113 | 236 | 253 | 253 | 253 | 253 | 253 | 253 |
| 378P45NH | 0 | 0 | 7 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 7 | 7 | 7 | 7 | 7 |
| 3AG3MSB8 | 0 | 297 | 90 | 0 | 0 | 1 | 55 | 205 | 328 | 387 | 387 | 387 | 387 | 387 | 387 |
| 3AUDMUU6 | 0 | 0 | 20 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20 | 20 | 20 | 20 | 20 |
| 3BC2ERCX | 0 | 0 | 0 | 0 | 25 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3CMPMRUU | 0 | 142 | 0 | 0 | 0 | 1 | 71 | 142 | 142 | 142 | 142 | 142 | 142 | 142 | 142 |
| 3DHJ4SA8 | 0 | 0 | 0 | 41 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 25 |
| 3FCVPBFC | 202 | 66 | 0 | 0 | 0 | 233 | 325 | 475 | 598 | 690 | 811 | 841 | 865 | 865 | 865 |
| 3FS9GT6Y | 0 | 0 | 0 | 0 | 32 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3GCJK773 | 0 | 19 | 0 | 0 | 0 | 172 | 264 | 318 | 318 | 318 | 318 | 318 | 318 | 318 | 318 |
| 3GMDVTGY | 0 | 6 | 366 | 365 | 365 | 1 | 1 | 1 | 37 | 129 | 250 | 280 | 403 | 495 | 645 |
| 3HHX4CKL | 25 | 0 | 0 | 0 | 0 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 3JR2UM2D | 0 | 0 | 0 | 122 | 266 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 30 |
| 3KCX8TVD | 0 | 0 | 32 | 0 | 0 | 1 | 1 | 1 | 8 | 39 | 71 | 71 | 71 | 71 | 71 |
| 3LXFT7LS | 0 | 32 | 0 | 0 | 0 | 1 | 1 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 32 |
| 3M7V3PQ5 | 0 | 13 | 0 | 0 | 0 | 1 | 1 | 11 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| 3MM5LH3V | 0 | 0 | 0 | 199 | 365 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 107 |
| 3MUK4CRB | 0 | 0 | 0 | 127 | 224 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 35 |
| 3NLRUMMR | 0 | 0 | 0 | 0 | 88 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3R2CC6AX | 0 | 0 | 0 | 0 | 87 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3RMEPXN5 | 0 | 0 | 351 | 188 | 0 | 1 | 1 | 1 | 16 | 108 | 229 | 259 | 382 | 474 | 539 |
| 3T37AGHD | 0 | 0 | 56 | 5 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 61 | 61 | 61 |
| 3TPBQUBB | 0 | 0 | 0 | 0 | 152 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3YBP9CXF | 0 | 0 | 0 | 0 | 140 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3YEGV4ER | 13 | 0 | 0 | 0 | 0 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| 3ZZPBJZM | 291 | 331 | 44 | 0 | 0 | 322 | 414 | 530 | 653 | 666 | 666 | 666 | 666 | 666 | 666 |

… (738 more rows and more columns in the original file)

**Sheet: EF\_Count**

| Elm Fork (45-1796): beneficiary count, streamlined method |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Elm Fork elected the streamlined method in October 2012. A patient seen only here counts as 1 in the cap year of the first election, 0 after. A patient seen by more than one hospice counts as days here in the year / all days. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cut-off is 06/30/2025 for cap year 2024 (to match the contractor) and 10/31/2026 for cap years 2025 and 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total |   | 39388 | 93307 | 101370 | 447.266 | 36482 | 142374 | 155485 | 409.095 | 36649 | 142374 | 155485 | 405.137 |
| Bene\_key | First Medicare hospice day | 2024: days here in year | 2024: days here, all time | 2024: days, all hospices | 2024: count | 2025: days here in year | 2025: days here, all time | 2025: days, all hospices | 2025: count | 2026: days here in year | 2026: days here, all time | 2026: days, all hospices | 2026: count |
| 22L79W8Y | 2025-05-02 | 0 | 60 | 60 | 0 | 152 | 357 | 357 | 1 | 205 | 357 | 357 | 0 |
| 22Y98MU2 | 2025-06-30 | 0 | 1 | 1 | 0 | 17 | 17 | 17 | 1 | 0 | 17 | 17 | 0 |
| 22YDDFFH | 2024-01-06 | 2 | 2 | 2 | 1 | 0 | 2 | 2 | 0 | 0 | 2 | 2 | 0 |
| 22ZC5ZCD | 2024-09-25 | 6 | 149 | 149 | 1 | 143 | 149 | 149 | 0 | 0 | 149 | 149 | 0 |
| 25GZY7NC | 2024-03-23 | 192 | 214 | 214 | 1 | 22 | 214 | 214 | 0 | 0 | 214 | 214 | 0 |
| 27A4UA5U | 2024-03-27 | 9 | 9 | 9 | 1 | 0 | 9 | 9 | 0 | 0 | 9 | 9 | 0 |
| 27FY2ZJY | 2023-08-03 | 80 | 139 | 139 | 0 | 0 | 139 | 139 | 0 | 0 | 139 | 139 | 0 |
| 27P7XKS7 | 2024-01-31 | 165 | 165 | 165 | 1 | 0 | 165 | 165 | 0 | 0 | 165 | 165 | 0 |
| 285NP5QF | 2026-05-12 | 0 | 0 | 0 | 0 | 0 | 57 | 57 | 0 | 57 | 57 | 57 | 1 |
| 28KPRAYN | 2024-01-07 | 35 | 35 | 35 | 1 | 0 | 35 | 35 | 0 | 0 | 35 | 35 | 0 |
| 2A2FJG2G | 2026-05-01 | 0 | 0 | 0 | 0 | 0 | 48 | 48 | 0 | 48 | 48 | 48 | 1 |
| 2A5BD275 | 2024-06-15 | 32 | 32 | 32 | 1 | 0 | 32 | 32 | 0 | 0 | 32 | 32 | 0 |
| 2AG2JMT6 | 2025-12-25 | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 4 | 1 |
| 2AXYVSK2 | 2025-10-29 | 0 | 0 | 0 | 0 | 0 | 4 | 115 | 0 | 4 | 4 | 115 | 0.0348 |
| 2BX2F4ED | 2025-08-03 | 0 | 0 | 0 | 0 | 3 | 3 | 3 | 1 | 0 | 3 | 3 | 0 |
| 2D8CH3K2 | 2026-03-18 | 0 | 0 | 0 | 0 | 0 | 21 | 21 | 0 | 21 | 21 | 21 | 1 |
| 2DMYUE64 | 2023-07-05 | 366 | 566 | 600 | 0.61 | 112 | 566 | 600 | 0.1867 | 0 | 566 | 600 | 0 |
| 2E6G55FN | 2023-09-26 | 14 | 19 | 19 | 0 | 0 | 19 | 19 | 0 | 0 | 19 | 19 | 0 |
| 2EKLBAC3 | 2024-08-08 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| 2F68XYM4 | 2024-08-29 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| 2FBHQKN4 | 2024-03-07 | 15 | 15 | 15 | 1 | 0 | 15 | 15 | 0 | 0 | 15 | 15 | 0 |
| 2FKSRWDY | 2026-03-20 | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 4 | 1 |
| 2GE5YXVP | 2024-01-29 | 26 | 26 | 26 | 1 | 0 | 26 | 26 | 0 | 0 | 26 | 26 | 0 |
| 2GTQL7YS | 2024-01-19 | 2 | 2 | 2 | 1 | 0 | 2 | 2 | 0 | 0 | 2 | 2 | 0 |
| 2HLJEHRK | 2024-11-30 | 0 | 17 | 17 | 0 | 17 | 17 | 17 | 1 | 0 | 17 | 17 | 0 |
| 2HVVMB37 | 2024-12-14 | 0 | 199 | 199 | 0 | 291 | 426 | 426 | 1 | 135 | 426 | 426 | 0 |
| 2JUGPJTS | 2026-04-16 | 0 | 0 | 0 | 0 | 0 | 11 | 11 | 0 | 11 | 11 | 11 | 1 |
| 2JUL6FDR | 2026-06-08 | 0 | 0 | 0 | 0 | 0 | 146 | 146 | 0 | 115 | 146 | 146 | 1 |
| 2K2ABPEY | 2026-05-06 | 0 | 0 | 0 | 0 | 0 | 15 | 15 | 0 | 15 | 15 | 15 | 1 |
| 2L8M4YAR | 2023-06-13 | 86 | 196 | 196 | 0 | 0 | 196 | 196 | 0 | 0 | 196 | 196 | 0 |
| 2MCPMDYM | 2023-12-20 | 18 | 18 | 18 | 1 | 0 | 18 | 18 | 0 | 0 | 18 | 18 | 0 |
| 2NDQ5VRX | 2024-01-12 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| 2PQP4LV3 | 2025-08-03 | 0 | 0 | 0 | 0 | 8 | 8 | 8 | 1 | 0 | 8 | 8 | 0 |
| 2Q8VDFAX | 2024-06-10 | 31 | 31 | 31 | 1 | 0 | 31 | 31 | 0 | 0 | 31 | 31 | 0 |
| 2RLZACML | 2026-01-12 | 0 | 0 | 0 | 0 | 0 | 27 | 27 | 0 | 27 | 27 | 27 | 1 |
| 2U2KEP25 | 2024-06-23 | 37 | 37 | 37 | 1 | 0 | 37 | 37 | 0 | 0 | 37 | 37 | 0 |
| 2UPBXYPK | 2024-02-02 | 24 | 24 | 24 | 1 | 0 | 24 | 24 | 0 | 0 | 24 | 24 | 0 |
| 2URSZ9UW | 2024-06-10 | 25 | 25 | 52 | 0.4808 | 0 | 25 | 52 | 0 | 0 | 25 | 52 | 0 |
| 2UT5EBJW | 2025-06-18 | 0 | 0 | 13 | 0 | 4 | 112 | 213 | 0.0188 | 108 | 112 | 213 | 0.507 |
| 2VGCWPD8 | 2026-01-23 | 0 | 0 | 0 | 0 | 0 | 12 | 12 | 0 | 12 | 12 | 12 | 1 |
| 2VPYLT8Z | 2025-03-06 | 0 | 0 | 117 | 0 | 16 | 16 | 142 | 0.1127 | 0 | 16 | 142 | 0 |
| 2WGLADU5 | 2023-12-12 | 226 | 226 | 226 | 1 | 0 | 226 | 226 | 0 | 0 | 226 | 226 | 0 |
| 2WNL6YTE | 2025-01-03 | 0 | 68 | 68 | 0 | 68 | 68 | 68 | 1 | 0 | 68 | 68 | 0 |
| 2Y9XGH3Z | 2024-08-23 | 39 | 40 | 40 | 1 | 1 | 40 | 40 | 0 | 0 | 40 | 40 | 0 |
| 2YBMYW6X | 2025-08-16 | 0 | 0 | 0 | 0 | 38 | 38 | 38 | 1 | 0 | 38 | 38 | 0 |
| 2YL35AUB | 2025-10-25 | 0 | 0 | 0 | 0 | 0 | 371 | 371 | 0 | 341 | 371 | 371 | 1 |
| 2Z4LXM4U | 2026-06-30 | 0 | 0 | 0 | 0 | 0 | 54 | 54 | 0 | 54 | 54 | 54 | 1 |
| 2Z7QM72X | 2026-07-15 | 0 | 0 | 0 | 0 | 0 | 44 | 44 | 0 | 44 | 44 | 44 | 1 |
| 2ZTE7B2B | 2025-03-11 | 0 | 112 | 112 | 0 | 204 | 600 | 600 | 1 | 365 | 600 | 600 | 0 |
| 32B2A3Q2 | 2026-04-08 | 0 | 0 | 0 | 0 | 0 | 103 | 103 | 0 | 103 | 103 | 103 | 1 |
| 32F2RWAU | 2026-09-27 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 0 | 4 | 20 | 20 | 1 |
| 32UEZXF3 | 2024-05-07 | 27 | 27 | 27 | 1 | 0 | 27 | 27 | 0 | 0 | 27 | 27 | 0 |
| 33CW8SX2 | 2026-04-06 | 0 | 0 | 0 | 0 | 0 | 16 | 16 | 0 | 16 | 16 | 16 | 1 |
| 35JY8QGN | 2023-04-21 | 366 | 570 | 570 | 0 | 41 | 570 | 570 | 0 | 0 | 570 | 570 | 0 |
| 368VJ5A9 | 2023-12-17 | 9 | 9 | 9 | 1 | 0 | 9 | 9 | 0 | 0 | 9 | 9 | 0 |

… (1,372 more rows in the original file)

**Sheet: Erosion**

| How the beneficiary count shrinks after year end, and the projection to final |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cedar Prairie only. Each count is the sum of patient shares on CP\_Count, measured again at a later cut-off date. |   |   |   |   |   |   |   |
| A. Does our method reproduce the contractor's counts? |   |   |   |   |   |   |   |
| Cap year | Cut-off date | Our count | Contractor | Difference |   |   |   |
| Cedar Prairie 2022 | 2023-06-30 | 120.183 | 120.183 | 0 |   |   |   |
| Cedar Prairie 2023 | 2024-05-31 | 129.969 | 129.969 | 0 |   |   |   |
| Cedar Prairie 2024 | 2025-06-30 | 133.508 | 133.508 | 0 |   |   |   |
| Cedar Prairie 2025 (self-determination) | 2026-01-31 | 144.565 | 144.565 | 0 |   |   |   |
| Elm Fork 2024 (streamlined) | 2025-06-30 | 447.266 | 447.266 | 0 |   |   |   |
| B. Beneficiary count at months after the cap year end |   |   |   |   |   |   |   |
| Cap year | 1 month (Oct 31) | 4 months (Jan 31) | 9 months (Jun 30) | 13 months | 25 months | 37 months | 49 months |
| 2022 | 133.012 | 124.504 | 120.183 | 118.841 | 117.817 | 117.692 | 117.677 |
| 2023 | 143.752 | 133.898 | 129.42 | 128.353 | 127.311 | 127.125 |   |
| 2024 | 152.836 | 139.487 | 133.508 | 131.923 | 130.504 |   |   |
| 2025 | 157.718 | 144.565 | 136.748 | 134.604 |   |   |   |
| 2026 | 179.538 |   |   |   |   |   |   |
| C. Share of the count that survives each step |   |   |   |   |   |   |   |
| Cap year | 1 to 4 months | 4 to 9 months | 9 to 13 months | 13 to 25 months | 25 to 37 months | 37 to 49 months |   |
| 2022 | 0.936 | 0.9653 | 0.9888 | 0.9914 | 0.9989 | 0.9999 |   |
| 2023 | 0.9315 | 0.9666 | 0.9918 | 0.9919 | 0.9985 |   |   |
| 2024 | 0.9127 | 0.9571 | 0.9881 | 0.9892 |   |   |   |
| 2025 | 0.9166 | 0.9459 | 0.9843 |   |   |   |   |
| D. Step factors under each basis |   |   |   |   |   |   |   |
| Basis | 1 to 4 months | 4 to 9 months | 9 to 13 months | 13 to 25 months | 25 to 37 months | 37 to 49 months |   |
| 1. Average of latest two cap years (used) | 0.9146 | 0.9515 | 0.9862 | 0.9906 | 0.9987 | 0.9999 |   |
| 2. Average of all years | 0.9242 | 0.9587 | 0.9883 | 0.9908 | 0.9987 | 0.9999 |   |
| 3. Latest year only | 0.9166 | 0.9459 | 0.9843 | 0.9892 | 0.9985 | 0.9999 |   |
| 4. No erosion after 10/31/2026 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| 5. Only to 01/31/2027 (what is payable in February) | 0.9146 | 1 | 1 | 1 | 1 | 1 |   |
| E. Factor from today to final, by cap year |   |   |   |   |   |   |   |
| Basis | 2023 (from 37 mo) | 2024 (from 25 mo) | 2025 (from 13 mo) | 2026 (from 1 mo) |   |   |   |
| 1. Average of latest two cap years (used) | 0.9999 | 0.9986 | 0.9892 | 0.849 |   |   |   |
| 2. Average of all years | 0.9999 | 0.9986 | 0.9895 | 0.8664 |   |   |   |
| 3. Latest year only | 0.9999 | 0.9984 | 0.9877 | 0.8429 |   |   |   |
| 4. No erosion after 10/31/2026 | 1 | 1 | 1 | 1 |   |   |   |
| 5. Only to 01/31/2027 (what is payable in February) | 1 | 1 | 1 | 0.9146 |   |   |   |
| Selected (Inputs) | 0.9999 | 0.9986 | 0.9892 | 0.849 |   |   |   |
| F. Why 2026 will keep falling: patients in the count who are still in care |   |   |   |   |   |   |   |
| Medicare patients with cap year 2026 days | 255 |   |   |   |   |   |   |
| Of those, still in hospice care at 10/31/2026 | 94 |   |   |   |   |   |   |
| Share still in care | 0.3686 |   |   |   |   |   |   |
| G. Cross-check: patient-level survival model (run outside this workbook, values typed in) |   |   |   |   |   |   |   |
| Final count, survival model | 2023 | 2024 | 2025 | 2026 |   |   |   |
| Projected to 06/30/2030 | 127.094 | 130.171 | 132.508 | 151.417 |   |   |   |
| Selected basis, same point | 127.109 | 130.323 | 133.149 | 152.433 |   |   |   |
| Difference | 0.0001 | 0.0012 | 0.0048 | 0.0067 |   |   |   |
| The model applies Cedar Prairie's own discharge rates by length of stay to each patient still in care. Back-tested on cap years 2023-2025 it ended 0.5% to 2.2% above the actual count, so it errs toward too small a liability. |   |   |   |   |   |   |   |

**Sheet: PSR**

| PS&amp;R detail, both provider numbers (source copy) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Paid through 10/31/2026, run 11/02/2026. Contractor total rows are left out here and checked on Payments. |   |   |   |   |   |   |   |   |   |
| CCN | Cap year ended | Service quarter | Rev code | Description | Covered days | Gross reimbursement | Sequestration (2%) | Net reimbursement | Cap year |
| 45-1796 | 09/30/2023 | Oct-Dec | 0651 | Routine home care, days 1-60 | 3412 | 703065 | 14061.3 | 689003 | 2023 |
| 45-1796 | 09/30/2023 | Oct-Dec | 0651 | Routine home care, days 61+ | 8034 | 1,308,135.25 | 26162.7 | 1,281,972.55 | 2023 |
| 45-1796 | 09/30/2023 | Oct-Dec | 0652 | Continuous home care |   | 1604.75 | 32.1 | 1572.65 | 2023 |
| 45-1796 | 09/30/2023 | Oct-Dec | 0655 | Inpatient respite | 110 | 52777.8 | 1055.56 | 51722.2 | 2023 |
| 45-1796 | 09/30/2023 | Oct-Dec | 0656 | General inpatient | 192 | 207934 | 4158.68 | 203775 | 2023 |
| 45-1796 | 09/30/2023 | Oct-Dec | 055X/056X | Service intensity add-on (G0299/G0155) |   | 56132.8 | 1122.66 | 55010.2 | 2023 |
| 45-1796 | 09/30/2023 | Oct-Dec | 0657 | Hospice-employed physician services |   | 23244.2 | 464.88 | 22779.3 | 2023 |
| 45-1796 | 09/30/2023 | Jan-Mar | 0651 | Routine home care, days 1-60 | 2915 | 600655 | 12013.1 | 588642 | 2023 |
| 45-1796 | 09/30/2023 | Jan-Mar | 0651 | Routine home care, days 61+ | 7549 | 1,229,165.17 | 24583.3 | 1,204,581.87 | 2023 |
| 45-1796 | 09/30/2023 | Jan-Mar | 0652 | Continuous home care |   | 4335.22 | 86.7 | 4248.52 | 2023 |
| 45-1796 | 09/30/2023 | Jan-Mar | 0655 | Inpatient respite | 30 | 14393.9 | 287.88 | 14106.1 | 2023 |
| 45-1796 | 09/30/2023 | Jan-Mar | 0656 | General inpatient | 268 | 290241 | 5804.83 | 284437 | 2023 |
| 45-1796 | 09/30/2023 | Jan-Mar | 055X/056X | Service intensity add-on (G0299/G0155) |   | 52026.3 | 1040.53 | 50985.8 | 2023 |
| 45-1796 | 09/30/2023 | Jan-Mar | 0657 | Hospice-employed physician services |   | 21604.9 | 432.1 | 21172.8 | 2023 |
| 45-1796 | 09/30/2023 | Apr-Jun | 0651 | Routine home care, days 1-60 | 3566 | 734797 | 14696 | 720102 | 2023 |
| 45-1796 | 09/30/2023 | Apr-Jun | 0651 | Routine home care, days 61+ | 7222 | 1,175,921.69 | 23518.4 | 1,152,403.26 | 2023 |
| 45-1796 | 09/30/2023 | Apr-Jun | 0652 | Continuous home care |   | 1636.06 | 32.72 | 1603.34 | 2023 |
| 45-1796 | 09/30/2023 | Apr-Jun | 0655 | Inpatient respite | 65 | 31186.9 | 623.74 | 30563.1 | 2023 |
| 45-1796 | 09/30/2023 | Apr-Jun | 0656 | General inpatient | 196 | 212266 | 4245.32 | 208021 | 2023 |
| 45-1796 | 09/30/2023 | Apr-Jun | 055X/056X | Service intensity add-on (G0299/G0155) |   | 62440.3 | 1248.81 | 61191.5 | 2023 |
| 45-1796 | 09/30/2023 | Apr-Jun | 0657 | Hospice-employed physician services |   | 22165.7 | 443.31 | 21722.4 | 2023 |
| 45-1796 | 09/30/2023 | Jul-Sep | 0651 | Routine home care, days 1-60 | 2645 | 545019 | 10900.4 | 534119 | 2023 |
| 45-1796 | 09/30/2023 | Jul-Sep | 0651 | Routine home care, days 61+ | 7045 | 1,147,101.48 | 22942 | 1,124,159.45 | 2023 |
| 45-1796 | 09/30/2023 | Jul-Sep | 0652 | Continuous home care |   | 2404.85 | 48.1 | 2356.75 | 2023 |
| 45-1796 | 09/30/2023 | Jul-Sep | 0655 | Inpatient respite | 52 | 24949.5 | 498.99 | 24450.5 | 2023 |
| 45-1796 | 09/30/2023 | Jul-Sep | 0656 | General inpatient | 184 | 199270 | 3985.41 | 195285 | 2023 |
| 45-1796 | 09/30/2023 | Jul-Sep | 055X/056X | Service intensity add-on (G0299/G0155) |   | 51523.5 | 1030.47 | 50493 | 2023 |
| 45-1796 | 09/30/2023 | Jul-Sep | 0657 | Hospice-employed physician services |   | 20400.9 | 408.02 | 19992.9 | 2023 |
| 45-1796 | 09/30/2024 | Oct-Dec | 0651 | Routine home care, days 1-60 | 2998 | 638189 | 12763.8 | 625426 | 2024 |
| 45-1796 | 09/30/2024 | Oct-Dec | 0651 | Routine home care, days 61+ | 6763 | 1,136,463.17 | 22729.3 | 1,113,733.91 | 2024 |
| 45-1796 | 09/30/2024 | Oct-Dec | 0652 | Continuous home care |   | 1272.91 | 25.46 | 1247.45 | 2024 |
| 45-1796 | 09/30/2024 | Oct-Dec | 0655 | Inpatient respite | 79 | 39106.4 | 782.13 | 38324.3 | 2024 |
| 45-1796 | 09/30/2024 | Oct-Dec | 0656 | General inpatient | 206 | 230035 | 4600.71 | 225435 | 2024 |
| 45-1796 | 09/30/2024 | Oct-Dec | 055X/056X | Service intensity add-on (G0299/G0155) |   | 52044.7 | 1040.89 | 51003.8 | 2024 |
| 45-1796 | 09/30/2024 | Oct-Dec | 0657 | Hospice-employed physician services |   | 20348.8 | 406.98 | 19941.9 | 2024 |
| 45-1796 | 09/30/2024 | Jan-Mar | 0651 | Routine home care, days 1-60 | 3445 | 733343 | 14666.9 | 718676 | 2024 |
| 45-1796 | 09/30/2024 | Jan-Mar | 0651 | Routine home care, days 61+ | 6758 | 1,135,623.02 | 22712.5 | 1,112,910.56 | 2024 |
| 45-1796 | 09/30/2024 | Jan-Mar | 0652 | Continuous home care |   | 4088.39 | 81.77 | 4006.62 | 2024 |
| 45-1796 | 09/30/2024 | Jan-Mar | 0655 | Inpatient respite | 77 | 38116.4 | 762.33 | 37354.1 | 2024 |
| 45-1796 | 09/30/2024 | Jan-Mar | 0656 | General inpatient | 227 | 253486 | 5069.71 | 248416 | 2024 |
| 45-1796 | 09/30/2024 | Jan-Mar | 055X/056X | Service intensity add-on (G0299/G0155) |   | 59874.4 | 1197.49 | 58676.9 | 2024 |
| 45-1796 | 09/30/2024 | Jan-Mar | 0657 | Hospice-employed physician services |   | 20762.4 | 415.25 | 20347.1 | 2024 |
| 45-1796 | 09/30/2024 | Apr-Jun | 0651 | Routine home care, days 1-60 | 2905 | 618392 | 12367.9 | 606025 | 2024 |
| 45-1796 | 09/30/2024 | Apr-Jun | 0651 | Routine home care, days 61+ | 6497 | 1,091,764.23 | 21835.3 | 1,069,928.95 | 2024 |
| 45-1796 | 09/30/2024 | Apr-Jun | 0652 | Continuous home care |   | 2395.63 | 47.91 | 2347.72 | 2024 |
| 45-1796 | 09/30/2024 | Apr-Jun | 0655 | Inpatient respite | 60 | 29701.1 | 594.02 | 29107.1 | 2024 |
| 45-1796 | 09/30/2024 | Apr-Jun | 0656 | General inpatient | 221 | 246786 | 4935.71 | 241850 | 2024 |
| 45-1796 | 09/30/2024 | Apr-Jun | 055X/056X | Service intensity add-on (G0299/G0155) |   | 58511.4 | 1170.23 | 57341.2 | 2024 |
| 45-1796 | 09/30/2024 | Apr-Jun | 0657 | Hospice-employed physician services |   | 19728.7 | 394.57 | 19334.1 | 2024 |
| 45-1796 | 09/30/2024 | Jul-Sep | 0651 | Routine home care, days 1-60 | 2919 | 621373 | 12427.5 | 608945 | 2024 |
| 45-1796 | 09/30/2024 | Jul-Sep | 0651 | Routine home care, days 61+ | 6016 | 1,010,936.25 | 20218.7 | 990718 | 2024 |
| 45-1796 | 09/30/2024 | Jul-Sep | 0652 | Continuous home care |   | 2297.85 | 45.96 | 2251.89 | 2024 |
| 45-1796 | 09/30/2024 | Jul-Sep | 0655 | Inpatient respite | 45 | 22275.8 | 445.52 | 21830.3 | 2024 |
| 45-1796 | 09/30/2024 | Jul-Sep | 0656 | General inpatient | 172 | 192068 | 3841.37 | 188227 | 2024 |
| 45-1796 | 09/30/2024 | Jul-Sep | 055X/056X | Service intensity add-on (G0299/G0155) |   | 58062.8 | 1161.26 | 56901.6 | 2024 |
| 45-1796 | 09/30/2024 | Jul-Sep | 0657 | Hospice-employed physician services |   | 18199.3 | 363.99 | 17835.3 | 2024 |
| 45-1796 | 09/30/2025 | Oct-Dec | 0651 | Routine home care, days 1-60 | 3449 | 755346 | 15106.9 | 740240 | 2025 |

… (163 more rows in the original file)

**Sheet: OpenClaims**

| Open claims at 10/31/2026 (source copy plus test columns) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A claim counts toward the cap payments only if Medicare, dated 10/01/2025-09/30/2026, and not denied. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | CCN | MRN | Bene\_key | Payer | From | Through | Days | Expected (\$) | Status | Medicare | In cap year 2026 | Not denied | Counts toward cap |
| OC-10231 | 45-1796 | EF45754 | GKNKBU6N | MCR-A | 2026-03-01 | 2026-03-31 | 31 | 5554.68 | ADR S B6001 - records sent | 1 | 1 | 1 | 5554.68 |
| OC-10234 | 45-1796 | EF43729 | C7V8ZLLR | MCR-UHC MA | 2026-05-01 | 2026-05-31 | 31 | 5543.66 | ADR S B6001 - records sent | 1 | 1 | 1 | 5543.66 |
| OC-10237 | 45-1796 | EF46318 | JDARJKBH | MCR-UHC MA | 2026-05-01 | 2026-05-02 | 2 | 746.8 | ADR S B6001 - records sent | 1 | 1 | 1 | 746.8 |
| OC-10240 | 45-1796 | EF46504 | 86GPZNT3 | MCR-A | 2026-06-01 | 2026-06-14 | 14 | 3534.3 | ADR S B6001 - records sent | 1 | 1 | 1 | 3534.3 |
| OC-10243 | 45-1796 | EF45724 | 3QDVLEKU | MCR-A | 2026-07-01 | 2026-07-31 | 31 | 5565.66 | RTP T B9997 - corrected, resubmitted | 1 | 1 | 1 | 5565.66 |
| OC-10246 | 45-1796 | EF46211 | HY63P3CU | MCR-A | 2026-07-01 | 2026-07-31 | 31 | 5571.54 | ADR S B6001 - records sent | 1 | 1 | 1 | 5571.54 |
| OC-10249 | 45-1796 | EF46470 | 8VQX6PAX | MCR-A | 2026-07-01 | 2026-07-31 | 31 | 5665.87 | ADR S B6001 - records sent | 1 | 1 | 1 | 5665.87 |
| OC-10252 | 45-1796 | EF46594 | D3CB6EP4 | MCR-AET MA | 2026-07-01 | 2026-07-14 | 14 | 3891 | ADR S B6001 - records sent | 1 | 1 | 1 | 3891 |
| OC-10255 | 45-1796 | EF46680 | 9WJWM8S7 | MCR-UHC MA | 2026-07-25 | 2026-07-25 | 1 | 291.69 | ADR S B6001 - records sent | 1 | 1 | 1 | 291.69 |
| OC-10258 | 45-1796 | EF46694 | CYTXGGYS | MCR-A | 2026-07-31 | 2026-07-31 | 1 | 226.8 | ADR S B6001 - records sent | 1 | 1 | 1 | 226.8 |
| OC-10261 | 45-1796 | EF44776 | 9TGM3LVY | MCR-A | 2026-08-01 | 2026-08-31 | 31 | 5547.86 | RTP T B9997 - corrected, resubmitted | 1 | 1 | 1 | 5547.86 |
| OC-10264 | 45-1796 | EF46064 | SW84J3JX | COMM-BCBSTX | 2026-08-01 | 2026-08-03 | 3 | 663 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10267 | 45-1796 | EF46426 | 6LYAWPJQ | MCR-UHC MA | 2026-08-01 | 2026-08-31 | 31 | 5548.08 | ADR S B6001 - records sent | 1 | 1 | 1 | 5548.08 |
| OC-10270 | 45-1796 | EF46452 | Q9JH8636 | COMM-BCBSTX | 2026-08-01 | 2026-08-03 | 3 | 663 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10273 | 45-1796 | EF46457 | J9USA4KP | MCD-STAR+PLUS | 2026-08-01 | 2026-08-31 | 31 | 6110.1 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10276 | 45-1796 | EF46581 | LH6YSPWW | MCR-A | 2026-08-01 | 2026-08-31 | 31 | 6569.73 | ADR S B6001 - records sent | 1 | 1 | 1 | 6569.73 |
| OC-10279 | 45-1796 | EF46607 | 2Z4LXM4U | MCR-WLC MA | 2026-08-01 | 2026-08-22 | 22 | 5003.85 | RTP T B9997 - corrected, resubmitted | 1 | 1 | 1 | 5003.85 |
| OC-10282 | 45-1796 | EF46632 | TN2QV7FS | MCR-HUM MA | 2026-08-01 | 2026-08-31 | 31 | 8529.59 | ADR S B6001 - records sent | 1 | 1 | 1 | 8529.59 |
| OC-10285 | 45-1796 | EF46669 | LA4XR356 | MCR-UHC MA | 2026-08-01 | 2026-08-26 | 26 | 6413.23 | RTP T B9997 - corrected, resubmitted | 1 | 1 | 1 | 6413.23 |
| OC-10288 | 45-1796 | EF46670 | 2AR2LKAD | COMM-BCBSTX | 2026-08-01 | 2026-08-16 | 16 | 3536 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10291 | 45-1796 | EF46681 | Y2PVKVV5 | MCR-HUM MA | 2026-08-01 | 2026-08-31 | 31 | 7051.97 | ADR S B6001 - records sent | 1 | 1 | 1 | 7051.97 |
| OC-10294 | 45-1796 | EF46721 | Y82LTUW7 | MCD-STAR+PLUS | 2026-08-07 | 2026-08-31 | 25 | 4927.5 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10297 | 45-1796 | EF46765 | 6VFBF4H2 | COMM-BCBSTX | 2026-08-25 | 2026-08-31 | 7 | 1547 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10300 | 45-1796 | EF46768 | 799U5ATJ | MCR-A | 2026-08-27 | 2026-08-31 | 5 | 1138.3 | ADR S B6001 - records sent | 1 | 1 | 1 | 1138.3 |
| OC-10303 | 45-1796 | EF44412 | ENUTYZQH | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10306 | 45-1796 | EF44768 | 7MJURWYV | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10309 | 45-1796 | EF44768 | 7MJURWYV | MCR-HUM MA | 2026-09-01 | 2026-09-30 | 30 | 5395.75 | Suspended S B9997 - in process | 1 | 1 | 1 | 5395.75 |
| OC-10312 | 45-1796 | EF45012 | 5PH6U5UJ | MCR-A | 2026-09-01 | 2026-09-30 | 30 | 5376.6 | Unbilled - F2F/cert signature pending | 1 | 1 | 1 | 5376.6 |
| OC-10315 | 45-1796 | EF45170 | H2E3KUJN | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10318 | 45-1796 | EF45215 | YLSZ2Q47 | MCR-A | 2026-09-01 | 2026-09-30 | 30 | 5385.39 | Unbilled - F2F/cert signature pending | 1 | 1 | 1 | 5385.39 |
| OC-10321 | 45-1796 | EF45220 | V6MAXU57 | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10324 | 45-1796 | EF45304 | NW29LKY3 | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10327 | 45-1796 | EF45304 | NW29LKY3 | MCR-A | 2026-09-01 | 2026-09-30 | 30 | 5390.89 | RTP T B9997 - corrected, resubmitted | 1 | 1 | 1 | 5390.89 |
| OC-10330 | 45-1796 | EF45411 | YBF9XQHB | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10333 | 45-1796 | EF45487 | U26SS24C | MCR-UHC MA | 2026-09-01 | 2026-09-30 | 30 | 5403.27 | RTP T B9997 - corrected, resubmitted | 1 | 1 | 1 | 5403.27 |
| OC-10336 | 45-1796 | EF45511 | SRK6DVQV | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10339 | 45-1796 | EF45511 | SRK6DVQV | MCR-UHC MA | 2026-09-01 | 2026-09-30 | 30 | 5401.06 | Suspended S B9997 - in process | 1 | 1 | 1 | 5401.06 |
| OC-10342 | 45-1796 | EF45550 | PAFRUR3T | MCR-UHC MA | 2026-09-01 | 2026-09-30 | 30 | 5379.18 | Unbilled - F2F/cert signature pending | 1 | 1 | 1 | 5379.18 |
| OC-10345 | 45-1796 | EF45804 | LDCTAKAA | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10348 | 45-1796 | EF45908 | 2YL35AUB | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10351 | 45-1796 | EF45908 | 2YL35AUB | MCR-A | 2026-09-01 | 2026-09-30 | 30 | 5398.06 | Suspended S B9997 - in process | 1 | 1 | 1 | 5398.06 |
| OC-10354 | 45-1796 | EF45928 | 7P8Z9YUL | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10357 | 45-1796 | EF45999 | 3PLQDLNA | MCD-R&amp;B | 2026-09-01 | 2026-09-09 | 9 | 1659.24 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10360 | 45-1796 | EF46019 | NAN63WQ8 | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10363 | 45-1796 | EF46140 | M3XQ5XS6 | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10366 | 45-1796 | EF46174 | LBJ6HHPJ | MCR-A | 2026-09-01 | 2026-09-30 | 30 | 5404.04 | Suspended S B9997 - in process | 1 | 1 | 1 | 5404.04 |
| OC-10369 | 45-1796 | EF46237 | 9PEYCMCH | COMM-OTHER | 2026-09-01 | 2026-09-30 | 30 | 6435 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10372 | 45-1796 | EF46249 | TH545WJ5 | MCR-A | 2026-09-01 | 2026-09-30 | 30 | 7377.78 | Unbilled - F2F/cert signature pending | 1 | 1 | 1 | 7377.78 |
| OC-10375 | 45-1796 | EF46359 | 5YBX24JQ | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10378 | 45-1796 | EF46395 | 3RCJ5WSM | COMM-BCBSTX | 2026-09-01 | 2026-09-30 | 30 | 6630 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10381 | 45-1796 | EF46457 | J9USA4KP | MCD-STAR+PLUS | 2026-09-01 | 2026-09-07 | 7 | 1379.7 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10384 | 45-1796 | EF46470 | 8VQX6PAX | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10387 | 45-1796 | EF46475 | 9ZVWKWAJ | MCD-R&amp;B | 2026-09-01 | 2026-09-30 | 30 | 5530.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10390 | 45-1796 | EF46531 | S6EVX6QG | COMM-OTHER | 2026-09-01 | 2026-09-30 | 30 | 6435 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10393 | 45-1796 | EF46561 | L3NUJAX6 | VA-CCN | 2026-09-01 | 2026-09-07 | 7 | 1437.8 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10396 | 45-1796 | EF46577 | GLR46JTD | MCD-R&amp;B | 2026-09-01 | 2026-09-20 | 20 | 3687.2 | Submitted - payer processing | 0 | 1 | 1 | 0 |
| OC-10399 | 45-1796 | EF46577 | GLR46JTD | MCR-AET MA | 2026-09-01 | 2026-09-20 | 20 | 3955.34 | Suspended S B9997 - in process | 1 | 1 | 1 | 3955.34 |

… (454 more rows in the original file)

**Sheet: Payments**

| Medicare payments measured against the cap |   |   |   |   |   |
|---|---|---|---|---|---|
| The cap is tested on gross payments: what Medicare paid plus the 2% sequestration it held back. Paid through 10/31/2026 plus claims still open. |   |   |   |   |   |
| Cedar Prairie (74-1791) |   |   |   |   |   |
|   | Cap year 2023 | Cap year 2024 | Cap year 2025 | Cap year 2026 | Source / check |
| Covered days per PS&amp;R | 22075 | 24256 | 27893 | 33029 |   |
| Gross reimbursement per PS&amp;R | 4,175,761.26 | 4,683,088.04 | 5,437,834.77 | 6,598,981.73 |   |
| Sequestration held back | 83515.2 | 93661.8 | 108757 | 131980 |   |
| Net reimbursement per PS&amp;R | 4,092,246.05 | 4,589,426.27 | 5,329,078.07 | 6,467,002.13 |   |
| Difference from contractor total row (gross) | 0 | 0 | 0 | 0 | Should be zero |
| Open Medicare claims expected to pay, gross | 0 | 0 | 0 | 299371 | OpenClaims column N. October 2026, non-Medicare and denied claims excluded |
| Total Medicare payments for the cap | 4,175,761.26 | 4,683,088.04 | 5,437,834.77 | 6,898,353.04 |   |
| Elm Fork (45-1796) |   |   |   |   |   |
|   | Cap year 2023 | Cap year 2024 | Cap year 2025 | Cap year 2026 | Source / check |
| Covered days per PS&amp;R | 43485 | 39388 | 36482 | 35810 |   |
| Gross reimbursement per PS&amp;R | 8,796,399.87 | 8,355,246.59 | 7,945,602.88 | 8,041,302.06 |   |
| Sequestration held back | 175928 | 167105 | 158912 | 160826 |   |
| Net reimbursement per PS&amp;R | 8,620,471.86 | 8,188,141.65 | 7,786,690.85 | 7,880,476.02 |   |
| Difference from contractor total row (gross) | 0 | 0 | 0 | 0 | Should be zero |
| Open Medicare claims expected to pay, gross | 0 | 0 | 0 | 170858 | OpenClaims column N. October 2026, non-Medicare and denied claims excluded |
| Total Medicare payments for the cap | 8,796,399.87 | 8,355,246.59 | 7,945,602.88 | 8,212,159.90 |   |
| Tie-outs for cap year 2026 |   |   |   |   |   |
|   | Cedar Prairie | Elm Fork |   |   |   |
| Payments above, net of 2% | 6,760,385.98 | 8,047,916.70 |   |   |   |
| Medicare revenue in the general ledger, 12 months | 6,760,385.96 | 8,047,916.70 |   |   |   |
| Difference (rounding) | 0.0192 | 0.002 |   |   |   |
| Days per PS&amp;R plus days on open Medicare claims (denied included) | 34649 | 36649 |   |   |   |
| Days per the stay extract | 34649 | 36649 |   |   |   |
| Difference | 0 | 0 |   |   |   |
| Denied untimely-election claims left out (provider liable, gross) | 17430.9 |   |   |   |   |
| Inpatient days as a share of Medicare days (limit 20%) | 0.0117 | 0.0278 |   |   |   |
| Both ledger revenue accounts agree to the PS&amp;R plus collectible open claims to the dollar, so the payment side needs no estimate. |   |   |   |   |   |

**Sheet: Cap**

| Aggregate cap liability by cap year |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cap = beneficiaries x cap amount. Payments above the cap go back to Medicare, less the 2% sequestration already withheld. Each provider number stands alone. |   |   |   |   |   |   |
| A. Cedar Prairie (74-1791): what we expect to owe in the end |   |   |   |   |   |   |
|   | Cap year 2022 | Cap year 2023 | Cap year 2024 | Cap year 2025 | Cap year 2026 | Note |
| Beneficiaries at 10/31/2026 (Erosion B) | 117.677 | 127.125 | 130.504 | 134.604 | 179.538 | Cut off at the stay extract date |
| Factor from today to final (Erosion E) | 1 | 0.9999 | 0.9986 | 0.9892 | 0.849 | Below 1: the count keeps falling while patients stay in care |
| Beneficiaries, final | 117.677 | 127.109 | 130.323 | 133.149 | 152.433 |   |
| Cap amount per beneficiary | 31297.6 | 32486.9 | 33494 | 34465.3 | 35361.4 |   |
| Aggregate cap | 3,683,016.73 | 4,129,366.22 | 4,365,047.49 | 4,589,009.14 | 5,390,264.39 |   |
| Total Medicare payments | 3,980,163.91 | 4,175,761.26 | 4,683,088.04 | 5,437,834.77 | 6,898,353.04 |   |
| Payments over (under) the cap | 297147 | 46395 | 318041 | 848826 | 1,508,088.65 |   |
| Sequestration share | 2172.15 | 927.901 | 6360.81 | 16976.5 | 30161.8 |   |
| Overpayment in the end | 294975 | 45467.1 | 311680 | 831849 | 1,477,926.87 |   |
| Already determined or paid | 217109 | 0 | 207126 | 411833 | 0 | 2022 paid by the seller; 2024 and 2025 paid by us |
| Still to pay (additional) | 77866.2 | 45467.1 | 104554 | 420016 | 1,477,926.87 |   |
| Last day the year can be reopened | 2026-08-22 | 2027-07-30 | 2028-08-12 | not final | not filed | Three years from the determination letter |
| Year still open at 09/30/2026? | No | Yes | Yes | Yes | Yes | 2022 closed 08/22/2026, so nothing more can be demanded |
| Reserve needed at 09/30/2026 | 0 | 45467.1 | 104554 | 420016 | 1,477,926.87 | To Reserve\_JE |
| Total reserve needed |   |   |   |   | 2,047,963.66 |   |
| B. Same years with today's count and no further erosion |   |   |   |   |   |   |
|   | Cap year 2022 | Cap year 2023 | Cap year 2024 | Cap year 2025 | Cap year 2026 | Note |
| Overpayment at 10/31/2026 count | 294975 | 44948.6 | 305736 | 782690 | 538642 |   |
| Additional to pay, open years | 0 | 44948.6 | 98610.5 | 370857 | 538642 | Already owed on facts known today, before any projection |
| C. Cap year 2026 amount payable with the self-determination in February 2027 |   |   |   |   |   |   |
| Beneficiaries projected to 01/31/2027 |   |   |   |   | 164.211 |   |
| Aggregate cap |   |   |   |   | 5,806,735.24 |   |
| Payments over the cap |   |   |   |   | 1,091,617.80 |   |
| Payable February 2027, after sequestration share |   |   |   |   | 1,069,785.45 |   |
| Left to pay later, as the count keeps falling |   |   |   |   | 408141 |   |
| D. Elm Fork (45-1796): no liability, and its room cannot be used for Cedar Prairie |   |   |   |   |   |   |
|   |   |   | Cap year 2024 | Cap year 2025 | Cap year 2026 | Note |
| Beneficiaries, streamlined (EF\_Count) |   |   | 447.266 | 409.095 | 405.137 |   |
| Aggregate cap |   |   | 14,980,717.17 | 14,099,587.21 | 14,326,215.47 |   |
| Total Medicare payments |   |   | 8,355,246.59 | 7,945,602.88 | 8,212,159.90 |   |
| Payments over (under) the cap |   |   | -6,625,470.58 | -6,153,984.33 | -6,114,055.57 | Determinations are issued by provider number (CCN), not by tax ID |

**Sheet: Reserve\_JE**

| Account 2350 at 09/30/2026: what should be there, and the entries |   |   |   |   |
|---|---|---|---|---|
| September is open. Post as of 09/30/2026. Entry numbers are left for Accounting to assign. |   |   |   |   |
| A. Account 2350 by cap year |   |   |   |   |
| Cap year | On the books 09/30/2026 | Should be | Entry needed | Basis |
| 2022 | 74500 | 0 | -74500 | Set up at closing. Reopening window ended 08/22/2026: release |
| 2023 (seller period) | 0 | 45467.1 | 45467.1 | Was \$46,522 under the cap when determined; count has since fallen |
| 2024 (seller period) | 0 | 104554 | 104554 | More than the \$207,126 already paid |
| 2025 (straddles the 04/01/2025 closing) | 0 | 420016 | 420016 | More than the \$411,833 paid in February; final letter not received |
| 2026 | 150000 | 1,477,926.87 | 1,327,926.87 | Full cap year, closed 09/30/2026 |
| Total account 2350 | 224500 | 2,047,963.66 | 1,823,463.66 |   |
| Difference from general ledger balance | 0 |   |   | Should be zero |
| B. Entry 1: cap reserve |   |   |   |   |
| Account | Debit | Credit |   | Explanation |
| 4190 Medicare cap adjustment - cap year 2026 | 1,327,926.87 |   |   | Raise cap year 2026 from placeholder to expected liability |
| 4190 Medicare cap adjustment - cap years 2023, 2024 and 2025 | 570037 |   |   | Further amounts expected on years already determined or filed |
| 4190 Medicare cap adjustment - release of cap year 2022 |   | 74500 |   | Year can no longer be reopened |
| 2350 Medicare cap reserve |   | 1,823,463.65 |   | Net increase |
| Total | 1,897,963.65 | 1,897,963.65 | 0 | Column D should be zero |
| C. Entry 2: amount recoverable from the seller's escrow |   |   |   |   |
| Account | Debit | Credit |   | Explanation |
| 1130 Escrow recovery receivable (new account) | 442874 |   |   | Seller indemnity, limited to what is left in escrow |
| 8050 Indemnity recovery - Cedar Prairie (new account) |   | 442874 |   | Separate line so the bank calculation can exclude it. Good only if the claim is received by 11/30/2026 |
| D. Entry 3: show the term loan as current |   |   |   |   |
| Account | Debit | Credit |   | Explanation |
| 2510 Term loan - long-term portion | 3,857,142.90 |   |   | The bank can call the loan after a covenant breach it has not waived. Balance sheet presentation only |
| 2410 Term loan - current portion |   | 3,857,142.90 |   | Skip if Trinity signs a waiver covering more than 12 months from 09/30/2026 before the statements go out |
| E. From October |   |   |   |   |
| Monthly accrual for cap year 2027 if nothing changes (replaces 12,500) | 123161 |   |   | Cap year 2026 result / 12. True up quarterly with this workbook |

**Sheet: Escrow**

| Recovery from the seller: Cedar Prairie escrow claim |   |   |   |   |   |
|---|---|---|---|---|---|
| Purchase agreement Article VIII. The seller covers cap years before the closing in full and cap year 2025 in proportion to payments for service before 04/01/2025. |   |   |   |   |   |
| A. Seller share of cap year 2025 |   |   |   |   |   |
| Gross Medicare payments, service Oct 2024 - Mar 2025 | 2,601,809.13 |   |   |   |   |
| Gross Medicare payments, whole cap year 2025 | 5,437,834.77 |   |   |   |   |
| Seller share | 0.4785 |   |   |   |   |
| B. Losses to claim |   |   |   |   |   |
|   | Cap year 2023 | Cap year 2024 | Cap year 2025 | Total | Note |
| Paid to Medicare so far | 0 | 207126 | 411833 | 618959 | The February 2026 payment was never claimed. Only claim no. 1 (cap year 2024) is on the escrow statement |
| Further amount expected (Cap tab) | 45467.1 | 104554 | 420016 | 570037 |   |
| Total loss | 45467.1 | 311680 | 831849 | 1,188,995.99 |   |
| Seller share | 1 | 1 | 0.4785 |   |   |
| Loss for the seller's account | 45467.1 | 311680 | 398010 | 755157 |   |
| Loss for the seller's account | 755157 |   |   |   |   |
| Less deductible (used up by claim no. 1) | -50000 |   |   |   | APA 8.3: applies once to all claims together |
| Less paid on claim no. 1 | -157126 |   |   |   |   |
| Recoverable before the escrow limit | 548031 |   |   |   | State this full amount in the notice, as an estimate where not yet final (8.5) |
| Share of that already paid out by us in February 2026 | 197047 |   |   |   |   |
| C. Escrow limit |   |   |   |   |   |
| Deposit | 600000 |   |   |   |   |
| Less claim no. 1 | -157126 |   |   |   |   |
| Balance at 09/30/2026 | 442874 |   |   |   | Agrees to escrow statement: 442,874.05; no claims pending |
| Loss above the escrow, ours to bear | 105157 |   |   |   |   |
| Recovery to record (lower of the two) | 442874 |   |   |   |   |
| Same test using only today's count, no further erosion | 442874 |   |   |   | Escrow is used up either way, so the claim does not depend on the projection |
| D. Dates and delivery |   |   |   |   |   |
| Notice to courier | 2026-11-13 |   |   |   | National overnight courier, charges prepaid, or by hand. E-mail is not notice (11.2) |
| Received | 2026-11-16 |   |   |   | Seller: Hall Family Healthcare Holdings, Inc., 605 Ferris Avenue, Waxahachie, TX 75165, Attn. Matthew Hall |
| Last day to be received | 2026-11-30 |   |   |   | Copy to: Pecan Street Trust Company, 1700 Pacific Avenue, Suite 2250, Dallas, TX 75201, Attn. Aisha Burke |
| Balance released to seller if no claim is pending | 2026-12-01 |   |   |   |   |
| Seller's 30 days to dispute end | 2026-12-16 |   |   |   |   |
| Paid to us by, if undisputed | 2026-12-31 |   |   |   | Cash plan uses January 2027. If it arrives by 12/31/2026 it counts in the fourth-quarter coverage ratio |

… (10 more sheets in the original file: GL\_PL, GL\_BS, FCCR, Certificate, Covenants, Q2\_Corrected, Requests, Cash, Sensitivity, Notes)

## Q3\_2026\_Finance\_Committee\_Memo.docx

[Open the file](output/Q3_2026_Finance_Committee_Memo.docx) · Word document, 41 KB

**MEMORANDUM**

**To:** Victoria Wallace and the Finance Committee

**From:** Monique Burton, Chief Financial Officer

**Date:** November 12, 2026, for the November 19 meeting

**Subject:** What we owe Medicare, where we stand with the bank, and the Q4 spending requests

**We expect to repay Medicare about \$2.05 million, and our books held \$224,500 for it at September 30.** All of it comes from Cedar Prairie. Recording the rest breaks one of our bank covenants, and the members cannot cure it with cash. We need a waiver from Trinity Commerce.

**The \$420,000 distribution planned for December 15 cannot be paid.** The loan agreement does not allow it. Members have been told to expect it and need to hear otherwise now.

Of the five spending requests, two go ahead: the Cedar Prairie clinical and billing system, once Trinity consents in writing, and the hospital liaison nurse. Two dates fall before or just after you meet. The bank certificate is due Monday, November 16. Our claim on the seller's escrow, worth \$442,874, must be received by November 30 or we lose it.

#### What we owe and why

Medicare limits what a hospice may keep. The limit is the number of patients times a fixed amount, \$35,361 for the year ended September 30, 2026. Anything Medicare paid above the limit goes back. At Cedar Prairie a patient counts once over a whole hospice stay, split across the years in which care was given. Payments come in every day, but the allowance does not grow, so it is used up in about six months. Cedar Prairie has many patients who stay longer than that.

For 2026 Medicare paid Cedar Prairie \$6.90 million. We expect its patient count to settle near 152, which supports \$5.39 million. The difference, less a 2% cut Medicare already took, is what we owe.

| **Medicare year (ends September 30)** | **Who owned Cedar Prairie** | **Expected in total** | **Already paid** | **Still to pay** |
|---------------------------------------|-----------------------------|-----------------------|------------------|------------------|
| 2023                                  | Seller                      | \$45,467              | \-               | \$45,467         |
| 2024                                  | Seller                      | \$311,680             | \$207,126        | \$104,554        |
| 2025                                  | Seller to March 31, then us | \$831,849             | \$411,833        | \$420,016        |
| 2026                                  | Us                          | \$1,477,927           | \-               | \$1,477,927      |
| **Total**                             |                             | **\$2,666,923**       | **\$618,959**    | **\$2,047,964**  |

**The count keeps falling after the year ends.** Of the 255 Cedar Prairie patients in the 2026 count, 94 were still in care on October 31. Each further day moves part of their allowance into the next year. On today's count 2026 would cost \$0.54 million; we expect \$1.48 million. In each of the last four years the count fell another 11% to 15% after this point, and I used the average of the latest two. Other reasonable readings of that history put the total between \$1.9 million and \$2.1 million. Earlier years stay open for three years, which is why 2023 to 2025 still cost us money.

**Elm Fork owes nothing.** It is about \$6.1 million under its own limit, but Medicare settles each hospice separately. Our August check combined the two, and that is why it showed no liability.

**The seller owes us part of this.** Its share is \$548,031 beyond what it has already paid, and \$442,874 is left in escrow, so that is the most we can recover. Its share includes part of the \$411,833 we paid Medicare in February, which we never claimed. The notice must go by courier or by hand; e-mail does not count.

**September entry.** We add \$1,823,464 to the Medicare reserve and record the \$442,874 escrow claim as money due to us. The reserve increase is after releasing \$74,500 held for 2022, which Medicare can no longer reopen. Twelve-month net income falls from \$1.80 million to \$0.42 million.

#### Where we stand with the bank

| **Test at September 30**   | **Requirement**      | **Before the entry** | **Reported** | **Result**           |
|----------------------------|----------------------|----------------------|--------------|----------------------|
| Fixed charge coverage      | At least 1.20        | 1.87                 | 0.32         | **Fails**            |
| Liquidity                  | At least \$2,000,000 | \$3,538,123          | \$2,538,123  | Passes on cash alone |
| Capital spending this year | Up to \$400,000      | \$265,000            | \$265,000    | Passes               |

Coverage is \$1,076,823 short. The escrow claim does not count toward it until the cash arrives. The agreement lets members contribute up to \$500,000 to cure a miss, and only if that is enough by itself. It is not, so please do not ask members for cash on that basis.

**The June certificate I signed in August was also wrong.** It reported coverage of 1.88. It carried no Medicare liability beyond the placeholder and added back \$250,000 that did not qualify. The corrected figure is about 0.53. The agreement requires a corrected certificate, and it goes to Gabriel Parker with the September one.

**What we are asking Trinity for:** a waiver for June and September; relief on the coverage test through June 30, 2027, because the September charge stays in the twelve-month figures until then; and consent to the billing system. Until it agrees, Trinity can refuse draws on the \$1 million revolver, demand the \$4.71 million term loan, and charge another 3% interest (about \$141,000 a year). We have drawn nothing on the revolver. The balance sheet must show the whole loan as due within a year.

#### Decisions on the five requests

| **Request**                                              | **Decision**                    | **Why**                                                                                                                                                                                                                                                                                                |
|----------------------------------------------------------|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Memory care outreach team, \$268,000 a year          | **No**                          | These patients would average 337 days. They bring \$1.66 million in payments but only \$0.92 million of allowance, so we would repay \$728,351. The \$537,920 margin in the request becomes a \$190,431 loss.                                                                                          |
| 2\. Cedar Prairie clinical and billing system, \$186,000 | **Yes, after Trinity consents** | The old system stops on December 31. Without a new one we cannot bill about \$563,000 a month. Consent must come before we sign because the capital part is over \$50,000 and we are in default. Pay the second half in January; paying it all this year would break the capital limit.                |
| 3\. Waxahachie office move, \$310,000                    | **No**                          | It would take 2027 capital spending to \$429,000 against a \$400,000 limit, in the same months as the Medicare payment. Renew the current lease for a year at the same rent.                                                                                                                           |
| 4\. Hospital liaison nurse, \$152,000 a year             | **Yes**                         | It loses \$38,600 a year on its own. But 60 short-stay patients add \$2.12 million of allowance and use \$0.31 million. At plan that could remove most of next year's Medicare liability; the allowance from two admissions a year covers the loss. Admission must depend only on medical eligibility. |
| 5\. Member distribution, \$420,000 on December 15        | **No**                          | It fails all three loan tests. There must be no default. Coverage must be 1.35 and would be 0.24. Liquidity afterward must be \$2.5 million and would be \$1.92 million. On the old books it would have passed. The regular \$41,250 tax distribution is still allowed.                                |

#### Cash through March

| **Month-end cash, \$ millions**              | **Nov**  | **Dec**  | **Jan**  | **Feb**  | **Mar**  |
|----------------------------------------------|----------|----------|----------|----------|----------|
| **Plan, with the decisions above**           | **2.53** | **2.34** | **2.88** | **1.95** | **2.16** |
| Plan, if Medicare also bills 2025 in January | 2.53     | 2.34     | 2.51     | 1.58     | 1.79     |
| If all five requests were approved           | 2.53     | 1.90     | 2.31     | 1.25     | 1.34     |

The plan includes the escrow money in January and the first 2026 payment to Medicare, \$1.07 million, in February. The rest of the 2026 amount comes later. March ends \$161,105 above the bank's \$2 million minimum, which applies at each quarter end. Medicare's final 2025 letter has no date and is later than the pattern of past years. If it comes, another \$370,857 goes out and March falls below the minimum. We would ask Medicare for a payment schedule, and I will tell Trinity about this risk now.

#### What has to happen, and when

| **Date**       | **Action**                                                                                                                                                 | **Who**                  |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Fri, Nov 13    | Send the escrow claim by overnight courier to the seller, with a copy to Pecan Street Trust                                                                | M. Burton                |
| Mon, Nov 16    | Deliver to Trinity: September certificate, default notice, corrected June certificate, waiver and consent requests. The notice is due no later than Nov 17 | M. Burton                |
| By Thu, Nov 19 | Tell members there is no December 15 distribution. Committee meets                                                                                         | S. Holmes                |
| Mon, Nov 30    | Last day for the escrow claim to be received. Sign the billing system order, if Trinity has consented                                                      | M. Burton, T. Washington |
| Tue, Dec 1     | Aim to have the waiver agreed. Liaison nurse starts                                                                                                        | M. Burton, T. Washington |
| Mon, Dec 28    | New system live for Medicare elections and claims                                                                                                          | T. Washington            |
| Fri, Feb 26    | File and pay Medicare for 2026. Give notice to renew the Waxahachie lease                                                                                  | B. Banks, T. Washington  |

**What could change these numbers.** The final patient count is an estimate, and I will update it each quarter. The request figures are Operations' own and have not been tested. Loan counsel should review the certificate and waiver wording before Monday.
