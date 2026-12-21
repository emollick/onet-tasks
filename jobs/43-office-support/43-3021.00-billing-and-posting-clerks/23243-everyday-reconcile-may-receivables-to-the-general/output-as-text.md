# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AR\_Control\_Rec\_2026-05.xlsx

[Open the file](output/AR_Control_Rec_2026-05.xlsx) · Excel workbook, 18 KB

**Sheet: Rec**

| Red Hills Linen &amp; Uniform Service, Inc. |   |   |   |   |
|---|---|---|---|---|
| AR Control Reconciliation - Acct 1200     Period 05-2026     As of 05/31/2026 |   |   |   |   |
| Prepared by: |   |   |   |   |
| Reviewed by: |   |   |   |   |
| Ref | A. General ledger | Amount | Type | Action / support |
|   | Balance per GL 1200, 05/31/2026 | 275378 |   | GL detail run 06/02 |
| CR-0529 | Check batch posted in AR 05/29, deposited 06/01 | -1151.92 | Timing | No entry. Clears in June with deposit of 06/01, D70845 |
| WO-0428 | April write-off of Sopchoppy Station Grill, still not in GL | -218.36 | JE | JE tab, set 1. Open from April |
| IB-0514 | Manual entry of route invoices short, linen digits transposed | 270 | JE | JE tab, set 2. Corrects GJ05-003 |
| CR-0514 | Check deposit posted twice, 05/14 and 05/15 | 2262.77 | JE | JE tab, set 3. Reverses CR05-014 |
| CR-0520E | State of Florida ACH posted to Other Income instead of AR | -3506.6 | JE | JE tab, set 4. Corrects CR05-018 |
| AB-0522 | Customer credits rejected by the interface, not in GL | -573.89 | JE | JE tab, set 5 |
|   | Adjusted GL balance | 272460 |   |   |
| Ref | B. AR subledger | Amount | Type | Action / support |
|   | Balance per AR aging, 05/31/2026 | 270621 |   | Aging run 06/02, agrees to roll-forward below |
| CK 4327 | Returned check, Railroad Square Taproom, not reinstated in AR | 1389.28 | AR Adj | AR Adj tab, lines 1-3 |
| CR-0512 | Check 9507, Persimmon Hill, keyed 450.00 too high | 450 | AR Adj | AR Adj tab, line 4 |
| CR-0508 | Check 1366, Lake Ella Cafe &amp; Catering, posted to Lake Ella Inn | 0 | AR Adj | AR Adj tab, lines 5-7. 876.72 moves between customers, net zero |
|   | Adjusted AR balance | 272460 |   |   |
|   | Unreconciled difference (A - B) | 0 |   |   |
|   | C. AR roll-forward | Amount |   |   |
|   | AR balance 04/30/2026 | 263979 |   | April rec |
|   | Invoices | 264104 |   | AR register |
|   | Receipts | -255125 |   |   |
|   | Credits | -2039.98 |   |   |
|   | Write-offs | -297.28 |   |   |
|   | AR balance 05/31/2026 | 270621 |   |   |
|   | Difference to aging | 0 |   |   |
| Ref | D. April open items | Amount | Status | Action / support |
| CR-0430 | Check batch posted in AR 04/30, deposited 05/01 | -2225.9 | Cleared | CR05-001 dated 05/01, deposit D70434 |
| WO-0428 | Write-off of Sopchoppy Station Grill | -218.36 | Not cleared | No entry in period 05. JE set 1 replaces the 05/01 entry on the April JE tab. Post once |
|   | E. Balances to expect once entries are posted | Amount |   |   |
|   | GL 1200, after JE sets 1-5 | 273612 |   |   |
|   | AR aging, after AR Adj lines 1-7 | 272460 |   |   |
|   | Difference, timing item CR-0529 only | 1151.92 |   | Agrees to the CR-0529 line in section A |

**Sheet: Batch Tie-Out**

| Batch tie-out, AR register to GL 1200 - Period 05-2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Batch | AR date | Per AR register | Per GL 1200 | Difference (GL - AR) | Note |
| CR-0430 | 2026-04-30 | -2225.9 | -2225.9 | 0 | Carried in from April. Cleared, GL 05/01 |
| WO-0428 | 2026-04-28 | -218.36 | 0 | 218.36 | Carried in from April. Still not in GL. JE set 1 |
| AB-0501 | 2026-05-01 | -309.77 | -309.77 | 0 |   |
| CR-0501 | 2026-05-01 | -1160.37 | -1160.37 | 0 |   |
| IB-0501 | 2026-05-01 | 12393.8 | 12393.8 | 0 |   |
| CR-0504 | 2026-05-04 | -3169.59 | -3169.59 | 0 |   |
| IB-0504 | 2026-05-04 | 13497 | 13497 | 0 |   |
| CR-0505 | 2026-05-05 | -6957.19 | -6957.19 | 0 |   |
| IB-0505 | 2026-05-05 | 9874.92 | 9874.92 | 0 |   |
| CR-0506 | 2026-05-06 | -2257.53 | -2257.53 | 0 |   |
| CR-0506E | 2026-05-06 | -28656.5 | -28656.5 | 0 |   |
| IB-0506 | 2026-05-06 | 16606.1 | 16606.1 | 0 |   |
| CR-0507 | 2026-05-07 | -5388.22 | -5388.22 | 0 |   |
| IB-0507 | 2026-05-07 | 11774.3 | 11774.3 | 0 |   |
| AB-0508 | 2026-05-08 | -459.24 | -459.24 | 0 |   |
| CR-0508 | 2026-05-08 | -12503 | -12503 | 0 |   |
| IB-0508 | 2026-05-08 | 11949.5 | 11949.5 | 0 |   |
| CR-0511 | 2026-05-11 | -15350.7 | -15350.7 | 0 |   |
| IB-0511 | 2026-05-11 | 13179 | 13179 | 0 |   |
| CR-0512 | 2026-05-12 | -13179.4 | -12729.4 | 450 | Check 9507 keyed 2,612.26 in AR, check is 2,162.26. AR Adj line 4 |
| IB-0512 | 2026-05-12 | 9968.37 | 9968.37 | 0 |   |
| CK 4327 | 2026-05-13 | 0 | 1389.28 | 1389.28 | Returned check, GL only (GJ05-001). Date is bank notice. AR Adj lines 1-3 |
| CR-0513 | 2026-05-13 | -3131.14 | -3131.14 | 0 |   |
| CR-0513E | 2026-05-13 | -23632.1 | -23632.1 | 0 |   |
| IB-0513 | 2026-05-13 | 15968 | 15968 | 0 |   |
| CR-0514 | 2026-05-14 | -2262.77 | -4525.54 | -2262.77 | In GL twice, GJ05-004 and CR05-014. One deposit, D70684. JE set 3 |
| IB-0514 | 2026-05-14 | 11875.3 | 11605.3 | -270 | GL short. Linen keyed 7,690.20, should be 7,960.20 (GJ05-003). JE set 2 |
| AB-0515 | 2026-05-15 | -243.59 | -243.59 | 0 |   |
| CR-0515 | 2026-05-15 | -7101.55 | -7101.55 | 0 |   |
| IB-0515 | 2026-05-15 | 12180.2 | 12180.2 | 0 |   |
| CR-0518 | 2026-05-18 | -4474.27 | -4474.27 | 0 |   |
| IB-0518 | 2026-05-18 | 13089.2 | 13089.2 | 0 |   |
| WO-0518 | 2026-05-18 | -297.28 | -297.28 | 0 |   |
| CR-0519 | 2026-05-19 | -18096.4 | -18096.4 | 0 |   |
| IB-0519 | 2026-05-19 | 9385.67 | 9385.67 | 0 |   |
| CR-0520 | 2026-05-20 | -8928.31 | -8928.31 | 0 |   |
| CR-0520E | 2026-05-20 | -31431.1 | -27924.5 | 3506.6 | State of Florida ACH 3,506.60 posted to 4900. JE set 4 |
| IB-0520 | 2026-05-20 | 15721.5 | 15721.5 | 0 |   |
| CR-0521 | 2026-05-21 | -8627.69 | -8627.69 | 0 |   |
| IB-0521 | 2026-05-21 | 11642.6 | 11642.6 | 0 |   |
| AB-0522 | 2026-05-22 | -573.89 | 0 | 573.89 | Interface rejected, not in GL. JE set 5 |
| CR-0522 | 2026-05-22 | -8933.28 | -8933.28 | 0 |   |
| IB-0522 | 2026-05-22 | 12167.1 | 12167.1 | 0 |   |
| CR-0526 | 2026-05-26 | -5170.81 | -5170.81 | 0 |   |
| IB-0526 | 2026-05-26 | 23028.7 | 23028.7 | 0 |   |
| CR-0527 | 2026-05-27 | -12700 | -12700 | 0 |   |
| CR-0527E | 2026-05-27 | -24245.2 | -24245.2 | 0 |   |
| IB-0527 | 2026-05-27 | 16014.9 | 16014.9 | 0 |   |
| CR-0528 | 2026-05-28 | -6616.21 | -6616.21 | 0 |   |
| IB-0528 | 2026-05-28 | 11786.6 | 11786.6 | 0 |   |
| AB-0529 | 2026-05-29 | -453.49 | -453.49 | 0 |   |
| CR-0529 | 2026-05-29 | -1151.92 | 0 | 1151.92 | Timing, deposited 06/01 (D70845) |
| IB-0529 | 2026-05-29 | 12001.4 | 12001.4 | 0 |   |
| Total |   | 4197.73 | 8955.01 | 4757.28 |   |
| Proof |   | AR | GL 1200 | Difference (GL - AR) |   |
| Opening balance 05/01/2026 |   | 263979 | 266423 | 2444.26 | April open items: 2,225.90 + 218.36 |
| May batches |   | 6641.99 | 11180.9 | 4538.92 |   |
| CR-0430 cleared |   | 0 | -2225.9 | -2225.9 | Posted in AR in April |

… (1 more rows in the original file)

**Sheet: JE**

| GL journal entries to correct acct 1200 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prepared by:                              Approved by:                              Date:                    JE no. assigned by Accounting when posted |   |   |   |   |   |   |
| Set | Entry date | Acct | Account name | Debit | Credit | Description / support |
| 1 | 2026-05-31 | 1290 | Allowance for Doubtful Accts | 218.36 |   | Write-off batch WO-0428, inv 416033, Sopchoppy Station Grill #10094. Approved 04/27. On the April JE tab, not posted in period 05. Replaces that entry; post once. |
| 1 | 2026-05-31 | 1200 | Accounts Receivable - Trade |   | 218.36 | Write-off batch WO-0428, inv 416033, Sopchoppy Station Grill #10094. Approved 04/27. On the April JE tab, not posted in period 05. Replaces that entry; post once. |
| 2 | 2026-05-31 | 1200 | Accounts Receivable - Trade | 270 |   | Route inv batch IB-0514, correct GJ05-003. Linen 7,960.20 per AR register, keyed 7,690.20. Batch 11,875.32, posted 11,605.32. Uniform, facility and tax agree. |
| 2 | 2026-05-31 | 4010 | Linen Rental Revenue |   | 270 | Route inv batch IB-0514, correct GJ05-003. Linen 7,960.20 per AR register, keyed 7,690.20. Batch 11,875.32, posted 11,605.32. Uniform, facility and tax agree. |
| 3 | 2026-05-31 | 1200 | Accounts Receivable - Trade | 2262.77 |   | Check batch CR-0514, reverse duplicate CR05-014 of 05/15. Same deposit already posted by GJ05-004 on 05/14. Deposit log shows one deposit, D70684. |
| 3 | 2026-05-31 | 1010 | Cash - Operating |   | 2262.77 | Check batch CR-0514, reverse duplicate CR05-014 of 05/15. Same deposit already posted by GJ05-004 on 05/14. Deposit log shows one deposit, D70684. |
| 4 | 2026-05-31 | 4900 | Other Income | 3506.6 |   | ACH batch CR-0520E, correct CR05-018. State of Florida DFS for Big Bend State Training Center, invs 419583, 419688, 419793, 419898, trace 407260378. Backup p. 4. |
| 4 | 2026-05-31 | 1200 | Accounts Receivable - Trade |   | 3506.6 | ACH batch CR-0520E, correct CR05-018. State of Florida DFS for Big Bend State Training Center, invs 419583, 419688, 419793, 419898, trace 407260378. Backup p. 4. |
| 5 | 2026-05-31 | 4090 | Credits &amp; Allowances | 533.85 |   | Credit batch AB-0522, CM3347 to CM3352. Interface rejected 05/22 (acct 4095 inactive), will not be resent. Approved by Service 05/22. Backup p. 1-2. |
| 5 | 2026-05-31 | 2200 | Sales Tax Payable | 40.04 |   | Credit batch AB-0522, CM3347 to CM3352. Interface rejected 05/22 (acct 4095 inactive), will not be resent. Approved by Service 05/22. Backup p. 1-2. |
| 5 | 2026-05-31 | 1200 | Accounts Receivable - Trade |   | 573.89 | Credit batch AB-0522, CM3347 to CM3352. Interface rejected 05/22 (acct 4095 inactive), will not be resent. Approved by Service 05/22. Backup p. 1-2. |
|   |   |   | Total | 6831.62 | 6831.62 |   |
|   |   |   | Net change to 1200 | -1766.08 |   |   |

**Sheet: AR Adj**

| AR subledger adjustments |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prepared by:                              Approved by:                              Date:                    Batch no.: |   |   |   |   |   |   |   |   |
| Line | Adj date | Cust No | Customer | Apply to (inv / receipt) | Reason code | Increase AR | Decrease AR | Explanation / support |
| 1 | 2026-05-31 | 10884 | Railroad Square Taproom | 419617 | RC | 459.89 |   | Check 4327 returned NSF 05/13, was receipt R05783 in CR-0507. Reinstate inv dated 04/07/2026, keep original date. Backup p. 3. |
| 2 | 2026-05-31 | 10884 | Railroad Square Taproom | 419722 | RC | 462.73 |   | Check 4327 returned NSF 05/13, was receipt R05783 in CR-0507. Reinstate inv dated 04/14/2026, keep original date. Backup p. 3. |
| 3 | 2026-05-31 | 10884 | Railroad Square Taproom | 419827 | RC | 466.66 |   | Check 4327 returned NSF 05/13, was receipt R05783 in CR-0507. Reinstate inv dated 04/21/2026, keep original date. Backup p. 3. |
| 4 | 2026-05-31 | 10854 | Persimmon Hill Event Catering | R05816 | KE | 450 |   | Check 9507 in CR-0512 is 2,162.26, keyed 2,612.26. Remove the 450.00 left on account. Invs 419526 and 419631 were paid correctly. Backup p. 11. |
| 5 | 2026-05-31 | 10658 | Lake Ella Inn | R05794 | TR | 876.72 |   | Check 1366 in CR-0508 belongs to Lake Ella Cafe &amp; Catering #10651. Remove the receipt left on account here. Backup p. 7. |
| 6 | 2026-05-31 | 10651 | Lake Ella Cafe &amp; Catering | 419544 | TR |   | 432.31 | Apply check 1366, from receipt R05794 on #10658, per check stub. Backup p. 7, customer email 06/02. |
| 7 | 2026-05-31 | 10651 | Lake Ella Cafe &amp; Catering | 419649 | TR |   | 444.41 | Apply check 1366, from receipt R05794 on #10658, per check stub. Backup p. 7, customer email 06/02. |
|   |   |   | Total |   |   | 2716 | 876.72 |   |
|   |   |   | Net change to AR |   |   | 1839.28 |   |   |
