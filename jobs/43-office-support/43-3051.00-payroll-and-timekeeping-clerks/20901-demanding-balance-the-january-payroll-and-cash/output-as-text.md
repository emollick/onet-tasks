# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Payroll\_Accounts\_Balanced\_2026-01-31.xlsx

[Open the file](output/Payroll_Accounts_Balanced_2026-01-31.xlsx) · Excel workbook, 40 KB

**Sheet: Summary**

| Cowskin Creek Lanes - cash and payroll accounts balanced at January 31, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Debit balances positive, credit balances in parentheses. Book balances are from the GL printed 2/9/26. Everything else on this page is linked to the tabs behind it. |   |   |   |   |   |   |   |   |
| Acct | Account | Book balance (GL) | Should be at 1/31 | Difference | Correcting entries | After entries | Check | What the difference is |
| 1015 | Payroll Checking | 24207 | 24066.4 | 140.53 | -140.53 | 24066.4 | OK | Ck 4631 was written off 12/31 but cashed 1/13 (243.57); returned direct deposit (121.04) and January bank fee (18.00) not booked. |
| 1035 | Tip Bank | 1602 | 1380 | 222 | -222 | 1380 | OK | Taylor IOU 300.00 and a 45.00 keying error not booked; 184.00 in envelopes still in the safe; 61.00 truly short. |
| 1240 | Employee Advances | -125 | 175 | -300 | 300 | 175 | OK | The 300.00 advance to emp 111 was never booked, only his repayments. Emp 138 owes 100.00, emp 111 owes 75.00. |
| 2100 | Payroll Clearing (Net Pay) | 121.04 | 0 | 121.04 | -121.04 | 0 | OK | The returned direct deposit for emp 137. Clears to zero. |
| 2110 | Federal Payroll Tax Payable | -6081.66 | -9420.14 | 3338.48 | -3338.48 | -9420.14 | OK | 12/12 bonus run, 3,338.48, was never deposited. A 12/31 entry moved it out of this account. |
| 2115 | Kansas Withholding Payable | -1489 | -1936.5 | 447.5 | -447.5 | -1936.5 | OK | 12/12 bonus run, 447.50, was never paid. Same 12/31 entry. |
| 2120 | Kansas Unemployment Payable | -1261.4 | -1261.4 | 0 | 0 | -1261.4 | OK | None. January payrolls, due 4/30. |
| 2125 | FUTA Payable | -575.51 | -575.51 | 0 | 0 | -575.51 | OK | None. January payrolls, due 4/30. |
| 2130 | Group Health Payable | -4133.7 | -4133.7 | 0 | 0 | -4133.7 | OK | None. But 1,377.90 of it is a third January deduction that has to go back to 9 employees. |
| 2135 | 401(k) Payable | -1225.78 | -2473.85 | 1248.07 | -1248.07 | -2473.85 | OK | PR 11/21, 1,248.07, was never sent to Flint Ridge. Same 12/31 entry. |
| 2140 | Garnishments &amp; Support Payable | -731.64 | -932.72 | 201.08 | -201.08 | -932.72 | OK | Alan Park is owed 794.72 withheld past his order. 593.64 is in the balance; the other 201.08 went to Sedgwick Legal by mistake. |
| 2150 | Charge Tips Payable | -16536.2 | -184 | -16352.2 | 16352.2 | -184 | OK | Charge tips on the three January payrolls were charged to Wages (16,491.25), plus the 45.00 error. 184.00 in envelopes is still owed. |
| 2160 | Accrued Payroll | 0 | -14965.7 | 14965.7 | -14965.7 | -14965.7 | OK | January accrual not booked: one week of wages and employer taxes. |
| 2170 | Unclaimed Wages | 0 | -187.34 | 187.34 | -187.34 | -187.34 | OK | Ck 4418, Olivia Simmons, was written off to income. It is still owed to her. |
| Other accounts the entries touch |   |   |   |   |   |   |   |   |
| 1250 | Other Receivables | 0 |   |   | 201.08 | 201.08 |   | Due from Sedgwick Legal Recovery |
| 3950 | Prior Period Adjustments | 0 |   |   | 430.91 | 430.91 |   | 2025 other income overstated. This is the amount to give Adam. |
| 5100 | Wages | 59850.8 |   |   | 1986.2 | 61837.1 |   | Tips out (16,491.25), unpaid items back in 5,034.05, accrual in |
| 5150 | Payroll Tax Expense | 5334.42 |   |   | 1522.27 | 6856.69 |   | Employer taxes in the accrual |
| 6110 | Bank Fees | 0 |   |   | 18 | 18 |   | January bank fee |
| 6950 | Cash Over/Short | 0 |   |   | 61 | 61 |   | Tip bank short |
| Homer's number |   |   |   |   |   |   |   |   |
| Most that can move from payroll checking back to operating |   |   |   |   |   | 145.27 |   | See 1015 Cash tab, section B |

**Sheet: Entries**

| Correcting entries to key - all dated 01/31/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| In order. Only JE-0131-12 (the wage accrual) reverses on 2/1. Do not set any of the others to auto-reverse. |   |   |   |   |   |   |   |
| Entry | Date | Acct | Account name | Debit | Credit | Description to key | Why |
| JE-0131-01 | 2026-01-31 | 3950 | Prior Period Adjustments | 243.57 |   | Ck 4631 emp 134 cleared 1/13 - undo 12/31 W/O | Written off to 4900 on 12/31 (JE-1231-04), then the employee cashed it and the bank paid it 1/13. 2025 income was overstated, so 3950 per Adam. |
| JE-0131-01 | 2026-01-31 | 1015 | Payroll Checking |   | 243.57 | Ck 4631 emp 134 cleared 1/13 - undo 12/31 W/O |   |
| JE-0131-02 | 2026-01-31 | 3950 | Prior Period Adjustments | 187.34 |   | Ck 4418 O Simmons 10/25/24 - to unclaimed wages | Same 12/31 write-off. An uncashed paycheck still belongs to the employee; it is not our income. 3950 per Adam. |
| JE-0131-02 | 2026-01-31 | 2170 | Unclaimed Wages |   | 187.34 | Ck 4418 O Simmons 10/25/24 - to unclaimed wages |   |
| JE-0131-03 | 2026-01-31 | 1015 | Payroll Checking | 121.04 |   | DD return 1/21 emp 137 PR 1/16 | Bank sent the deposit back 1/21 (account closed). Replacement ck 4841 was booked; the returned money was not. |
| JE-0131-03 | 2026-01-31 | 2100 | Payroll Clearing (Net Pay) |   | 121.04 | DD return 1/21 emp 137 PR 1/16 |   |
| JE-0131-04 | 2026-01-31 | 6110 | Bank Fees | 18 |   | Bank analysis fee January | On the 1/30 bank activity, not booked. |
| JE-0131-04 | 2026-01-31 | 1015 | Payroll Checking |   | 18 | Bank analysis fee January |   |
| JE-0131-05 | 2026-01-31 | 2150 | Charge Tips Payable | 45 |   | Tip payout 1/17 - keyed 538.00, was 583.00 | Log, Z report and the 1/19 replenishment all say 583.00. Two digits were swapped in the GL. |
| JE-0131-05 | 2026-01-31 | 1035 | Tip Bank |   | 45 | Tip payout 1/17 - keyed 538.00, was 583.00 |   |
| JE-0131-06 | 2026-01-31 | 1240 | Employee Advances | 300 |   | Advance emp 111 from tip bank 12/22/25 | Signed IOU. His 75.00 repayments were booked in January but the 300.00 advance never was. |
| JE-0131-06 | 2026-01-31 | 1035 | Tip Bank |   | 300 | Advance emp 111 from tip bank 12/22/25 |   |
| JE-0131-07 | 2026-01-31 | 1035 | Tip Bank | 184 |   | Tip envelopes in safe - emps 131, 134, 136 | Booked as paid out, but still in the safe at the count: 58.00 + 71.00 + 55.00. |
| JE-0131-07 | 2026-01-31 | 2150 | Charge Tips Payable |   | 184 | Tip envelopes in safe - emps 131, 134, 136 |   |
| JE-0131-08 | 2026-01-31 | 6950 | Cash Over/Short | 61 |   | Tip bank short at 1/31 count | What is left of the shortage after the IOU and the envelopes. See 1035 Tip bank tab. |
| JE-0131-08 | 2026-01-31 | 1035 | Tip Bank |   | 61 | Tip bank short at 1/31 count |   |
| JE-0131-09 | 2026-01-31 | 2150 | Charge Tips Payable | 16491.2 |   | Reclass TIPQ earnings PR 1/2, 1/16, 1/30 | New TIPQ earnings code posts to 5100 instead of 2150: 4,805.75 + 6,264.00 + 5,421.50. The TIPS\_PD offset posted to 2150 correctly. |
| JE-0131-09 | 2026-01-31 | 5100 | Wages |   | 16491.2 | Reclass TIPQ earnings PR 1/2, 1/16, 1/30 |   |
| JE-0131-10 | 2026-01-31 | 5100 | Wages | 5034.05 |   | Restore unpaid items moved by JE-1231-09 | Never paid. 12/31 entry moved them to 2160; the 1/1 auto-reversal then credited them to January wages. This corrects 2026 wages, so it does not go through 3950. |
| JE-0131-10 | 2026-01-31 | 2110 | Federal Payroll Tax Payable |   | 3338.48 | Restore unpaid items moved by JE-1231-09 |   |
| JE-0131-10 | 2026-01-31 | 2115 | Kansas Withholding Payable |   | 447.5 | Restore unpaid items moved by JE-1231-09 |   |
| JE-0131-10 | 2026-01-31 | 2135 | 401(k) Payable |   | 1248.07 | Restore unpaid items moved by JE-1231-09 |   |
| JE-0131-11 | 2026-01-31 | 1250 | Other Receivables | 201.08 |   | Due from Sedgwick Legal - A Park overpayment | We paid them 1,967.19 on a 1,766.11 order. They owe us the extra; we owe it to Park. |
| JE-0131-11 | 2026-01-31 | 2140 | Garnishments &amp; Support Payable |   | 201.08 | Due from Sedgwick Legal - A Park overpayment |   |
| JE-0131-12 | 2026-01-31 | 5100 | Wages | 13443.4 |   | Accrue wages and er taxes at 1/31 (REVERSES 2/1) | January accrual had not been booked. Week of 1/25 to 1/31, paid 2/13. See 2160 Accrual tab. |
| JE-0131-12 | 2026-01-31 | 5150 | Payroll Tax Expense | 1522.27 |   | Accrue wages and er taxes at 1/31 (REVERSES 2/1) |   |
| JE-0131-12 | 2026-01-31 | 2160 | Accrued Payroll |   | 14965.7 | Accrue wages and er taxes at 1/31 (REVERSES 2/1) |   |
|   |   |   | Total | 37852 | 37852 | In balance |   |
| For Adam: prior period adjustment total |   |   |   |   |   |   |   |
| 3950 is charged |   |   |   | 430.91 |   | 2025 Other Income (4900) was overstated by this much: 243.57 + 187.34. Nothing else here touches 2025 income or expense. |   |
| February follow-up - NOT part of the January entries. How to code each item when it happens. |   |   |   |   |   |   |   |
| When |   | Debit | Account name | Amount | Credit | What | Note |
| When paid |   | 2110 | Federal Payroll Tax Payable | 3338.48 | 1015 | IRS deposit for 12/12 bonus run | Penalty and interest, if billed, go to expense. They are not in these numbers. |
| When paid |   | 2115 | Kansas Withholding Payable | 447.5 | 1015 | KDOR amended KW-5, 12/1 to 12/15 |   |
| When paid |   | 2135 | 401(k) Payable | 1248.07 | 1015 | Flint Ridge, PR 11/21 | Lost earnings are extra, and a company expense. |
| PR 2/13 |   | 2140 | Garnishments &amp; Support Payable | 794.72 | payroll | Refund to emp 122, as a negative GARNISH deduction | Posts by itself if keyed as a deduction. |
| Handed out |   | 2150 | Charge Tips Payable | 184 | 1035 | Three tip envelopes | POS will not make this entry. Key it by hand. |
| When received |   | 1015 | Payroll Checking | 201.08 | 1250 | Check from Sedgwick Legal Recovery |   |

**Sheet: Account detail**

| What each account should be, and the difference explained |   |   |   |
|---|---|---|---|
| Credits in parentheses. "Cleared" means it has already gone through the bank since 1/31. |   |   |   |
| 1015  Payroll Checking |   |   |   |
| What it should be at 1/31/26 |   |   |   |
| Base balance | 3000 |   | Account notes |
| Money held for: federal tax (2110) | 9420.14 |   | 6,081.66 cleared 2/4; 3,338.48 not yet paid |
| Kansas withholding (2115) | 1936.5 |   | Due 2/10 and overdue |
| Kansas unemployment and FUTA (2120, 2125) | 1836.91 |   | Due 4/30 |
| Health (2130) | 4133.7 |   | 2,755.80 cleared 2/5 as part of the premium |
| 401(k) (2135) | 2473.85 |   | 1,225.78 cleared 2/5; 1,248.07 not yet paid |
| Support and garnishment refund (2140) | 932.72 |   | 138.00 cleared 2/3; 794.72 owed to Park |
| Unclaimed wages (2170) | 187.34 |   | Olivia Simmons |
| Left over from rounding transfers up, less fees and the Sedgwick overpayment | 145.27 |   | Homer's number. Proof on 1015 Cash tab, section C. Total agrees to the bank reconciliation. |
| Should be |   | 24066.4 |   |
| Book balance (GL) |   | 24207 |   |
| Difference (book less should be) |   | 140.53 |   |
| Difference explained |   |   |   |
| Ck 4631 written off 12/31, then cashed 1/13 | 243.57 |   | JE-0131-01 |
| Returned direct deposit not booked | -121.04 |   | JE-0131-03 |
| January bank fee not booked | 18 |   | JE-0131-04 |
| Left unexplained |   | 0 |   |
| 1035  Tip Bank |   |   |   |
| What it should be at 1/31/26 |   |   |   |
| Loose cash counted 1/31 | 1196 |   | Count sheet |
| Sealed tip envelopes for 131, 134, 136 | 184 |   | Count sheet. Belongs to the servers - see 2150. |
| Should be |   | 1380 |   |
| Book balance (GL) |   | 1602 |   |
| Difference (book less should be) |   | 222 |   |
| Difference explained |   |   |   |
| 1/17 payout keyed 538.00 instead of 583.00 | 45 |   | JE-0131-05 |
| Taylor advance 12/22 not booked | 300 |   | JE-0131-06 |
| Envelopes booked as paid but still in the safe | -184 |   | JE-0131-07 |
| Unexplained cash short | 61 |   | JE-0131-08 |
| Left unexplained |   | 0 |   |
| 1240  Employee Advances |   |   |   |
| What it should be at 1/31/26 |   |   |   |
| Emp 138: 900.00 less eight payments of 100.00 | 100 |   | Final payment 2/13 |
| Emp 111: 300.00 less three payments of 75.00 | 75 |   | Final payment 2/13 |
| Should be |   | 175 |   |
| Book balance (GL) |   | -125 |   |
| Difference (book less should be) |   | -300 |   |
| Difference explained |   |   |   |
| Emp 111 advance never booked, only the repayments | -300 |   | JE-0131-06 |
| Left unexplained |   | 0 |   |
| 2100  Payroll Clearing (Net Pay) |   |   |   |
| What it should be at 1/31/26 |   |   |   |
| All January net pay issued | 0 |   | Clears to zero |
| Should be |   | 0 |   |
| Book balance (GL) |   | 121.04 |   |
| Difference (book less should be) |   | 121.04 |   |
| Difference explained |   |   |   |
| Replacement ck 4841 booked, returned deposit not | 121.04 |   | JE-0131-03 |
| Left unexplained |   | 0 |   |
| 2110  Federal Payroll Tax Payable |   |   |   |
| What it should be at 1/31/26 |   |   |   |
| PR 1/30 | -6081.66 |   | Cleared 2/4 |
| PR 12/12 bonus run | -3338.48 |   | OVERDUE since 12/17/25 |
| Should be |   | -9420.14 |   |
| Book balance (GL) |   | -6081.66 |   |
| Difference (book less should be) |   | 3338.48 |   |

… (89 more rows in the original file)

**Sheet: 1015 Cash**

| 1015 Payroll Checking - bank reconciliation, and the cash Homer can move |   |   |   |   |
|---|---|---|---|---|
| Bank account \*\*\*\*2236 |   |   |   |   |
| A. Bank reconciliation at 1/31/26 |   |   |   |   |
|   | Bank balance, statement 1/31/26 |   | 28840.4 |   |
|   | Less checks outstanding at 1/31: |   |   |   |
| Check | Payee | Amount |   | Where it stands |
| 4790 | Emp 120, bonus 12/12 | 98.02 |   | Still out 2/6. Ask the employee to cash it. |
| 4841 | Emp 137, replaces returned DD | 121.04 |   | Cleared 2/3 |
| 4842 | Emp 112 | 648.4 |   | Cleared 2/3 |
| 4843 | Emp 113 | 531.56 |   | Still out 2/6 |
| 4844 | Emp 116 | 478.07 |   | Cleared 2/2 |
| 4845 | Emp 118 | 410.03 |   | Cleared 2/6 |
| 4846 | Emp 120 | 321.37 |   | Cleared 2/4 |
| 4847 | Emp 124 | 602.6 |   | Cleared 2/2 |
| 4848 | Emp 125 | 499.16 |   | Cleared 2/4 |
| 4849 | Emp 133 | 127.44 |   | Still out 2/6 |
| 4850 | Emp 134 | 132.88 |   | Cleared 2/2 |
| 4851 | Emp 137 | 131.48 |   | Still out 2/6 |
| 4852 | Emp 138 | 671.89 |   | Cleared 2/2 |
|   | Total outstanding | 4773.94 | -4773.94 |   |
|   | Reconciled bank balance |   | 24066.4 |   |
|   | Book balance, GL 1015 |   | 24207 |   |
|   | Returned direct deposit 1/21, emp 137 |   | 121.04 | JE-0131-03 |
|   | Ck 4631 cleared 1/13 after being written off |   | -243.57 | JE-0131-01 |
|   | January bank fee |   | -18 | JE-0131-04 |
|   | Corrected book balance |   | 24066.4 | Agrees to bank |
|   | Ck 4418 (187.34, Oct 2024) is not on the outstanding list: it was taken off the books 12/31 and is now owed through 2170. Put a stop payment on it. |   |   |   |
| B. Homer's number - Friday 2/6/26 |   |   |   |   |
|   | Bank balance Friday night 2/6 |   | 14753.7 |   |
|   | Checks still out: 4790, 4843, 4849, 4851 |   | -888.5 | Already paid to employees, not yet cashed |
|   | IRS - 12/12 bonus run never deposited |   | -3338.48 | Overdue |
|   | Kansas withholding - PR 1/16 and 1/30 |   | -1489 | Due 2/10 |
|   | Kansas withholding - 12/12 bonus run |   | -447.5 | Overdue |
|   | Flint Ridge 401(k) - PR 11/21 |   | -1248.07 | Overdue |
|   | Alan Park - garnishment taken past the order |   | -794.72 | 2/13 check |
|   | Health - third January deduction, 9 employees |   | -1377.9 | Held for the 3/5 draft if 2/13 deduction is skipped |
|   | Kansas unemployment, January |   | -1261.4 | Due 4/30 |
|   | FUTA, January |   | -575.51 | Due 4/30 |
|   | Olivia Simmons, ck 4418 |   | -187.34 | Owed to her |
|   | Base balance |   | -3000 | Per account notes |
|   | Most that can go back to operating |   | 145.27 | Not reserved: IRS/KDOR penalties and 401(k) lost earnings |
| C. Proof - where the extra came from since 9/30/25 (9/30 balance was exactly base plus what was owed) |   |   |   |   |
| Pay date |   | Cash required | Transferred | Round-up left behind |
| 2025-10-10 |   | 30913.7 | 31000 | 86.33 |
| 2025-10-24 |   | 31465.2 | 31500 | 34.75 |
| 2025-11-07 |   | 31179.5 | 31200 | 20.53 |
| 2025-11-21 |   | 31373.4 | 31400 | 26.59 |
| 2025-12-05 |   | 31034.2 | 31100 | 65.82 |
| 2025-12-12 |   | 9659.62 | 9700 | 40.38 |
| 2025-12-19 |   | 31146.4 | 31200 | 53.58 |
| 2026-01-02 |   | 31630.1 | 31700 | 69.9 |
| 2026-01-16 |   | 31783.2 | 31800 | 16.84 |
| 2026-01-30 |   | 31696.4 | 31700 | 3.63 |
|   | Round-ups |   |   | 418.35 |
|   | Bank fees, October to January (4 x 18.00) |   |   | -72 |
|   | Paid to Sedgwick Legal beyond the order |   |   | -201.08 |
|   | Extra in the account |   |   | 145.27 |
|   | Agrees to section B |   |   |   |

**Sheet: 1035 Tip bank**

| 1035 Tip Bank - count of 1/31/26 re-worked |   |   |
|---|---|---|
| Sources: count sheet and IOU, tip bank log, GL |   |   |
| A. What should have been in the safe, and what was |   |   |
| Float | 3500 | Account notes |
| Paid out per log, Mon 1/26 to Sat 1/31 | -1943 | 176.50 + 280.00 + 224.00 + 264.25 + 449.75 + 548.50 |
| "Should be" on the count sheet | 1557 |   |
| Advance to Jesse Taylor (111), 12/22/25 | -300 | Signed IOU clipped to the back of the sheet. Left out of the count. |
| Envelopes logged as paid but still in the safe | 184 | 131 - 58.00, 134 - 71.00, 136 - 55.00. The count includes this cash, but the 1,943.00 also treats it as gone. |
| Cash that should have been there | 1441 |   |
| Counted: loose cash | 1196 | 100 + 560 + 260 + 170 + 86 + 20 |
| Counted: envelopes | 184 |   |
| Total in safe | 1380 | Agrees to count sheet, 1,380.00 |
| Short | -61 | This is the real unexplained amount. The sheet says (177.00). |
| B. From the 177.00 to the 61.00 |   |   |
| Shortage on the count sheet | -177 |   |
| Add back the Taylor IOU | 300 |   |
| Take out the envelopes (belong to the servers) | -184 |   |
| Real shortage | -61 |   |
| C. From the GL to the count |   |   |
| GL 1035 at 1/31 | 1602 |   |
| 1/17 payout keyed 538.00, was 583.00 | -45 | JE-0131-05 |
| Taylor advance | -300 | JE-0131-06 |
| Envelopes not yet handed out | 184 | JE-0131-07 |
| Cash short | -61 | JE-0131-08 |
| Cash in safe | 1380 |   |
| Checked: every nightly payout in the log against the GL and the Z totals, and every Monday replenishment |   |   |
| against the week before it, 10/1 to 1/31. The only mismatch is 1/17. |   |   |
| To bring the float back to 3,500.00, operating owes the tip bank 1,943.00 (the week's payouts to 1/31) plus 300.00 plus 61.00. |   |   |
| Open: the log says 130, 131, 133 and 136 worked Friday 1/30. The time clock shows no Friday hours for any of them. |   |   |

**Sheet: 2110-2140 Support**

| Support for 2110 through 2140 and 1240 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sources: payroll register, GL, EFTPS / KDOR / KDOL history, Flint Ridge history, court order, health invoice |   |   |   |   |   |   |
| 2110 Federal payroll tax - liability by payday against deposits |   |   |   |   |   |   |
| Pay date | Liability | Deposited | Settled | EFTPS quarter | Not deposited | Note |
| 2025-10-10 | 6055.95 | 6055.95 | 2025-10-15 | 2025/Q4 | 0 |   |
| 2025-10-24 | 6232.46 | 6232.46 | 2025-10-29 | 2025/Q4 | 0 |   |
| 2025-11-07 | 6180.7 | 6180.7 | 2025-11-12 | 2025/Q4 | 0 |   |
| 2025-11-21 | 6221.52 | 6221.52 | 2025-11-26 | 2025/Q4 | 0 |   |
| 2025-12-05 | 6036.29 | 6036.29 | 2025-12-10 | 2025/Q4 | 0 |   |
| 2025-12-12 | 3338.48 | 0 |   |   | 3338.48 | Bonus run. Was due 12/17/25. Never deposited. |
| 2025-12-19 | 6211.36 | 6211.36 | 2025-12-24 | 2025/Q4 | 0 |   |
| 2026-01-02 | 5933.56 | 5933.56 | 2026-01-07 | 2025/Q4 | 0 | Should have been coded 2026/Q1 |
| 2026-01-16 | 6282.08 | 6282.08 | 2026-01-21 | 2026/Q1 | 0 |   |
| 2026-01-30 | 6081.66 | 0 |   | 2026/Q1 | 6081.66 | Open at 1/31. Deposited 2/4, on time. |
| Total | 58574.1 | 49153.9 |   |   | 9420.14 |   |
| Why the 941 shows 2,595.08 overpaid |   |   |   |   |   |   |
| 4Q deposits on the return (line 13) |   |   |   |   | 42871.8 |   |
| Less the 1/7/26 deposit, which was for the 1/2/26 payday |   |   |   |   | -5933.56 |   |
| Deposits that were really for 4Q |   |   |   |   | 36938.3 |   |
| 4Q tax (line 12) |   |   |   |   | 40276.8 |   |
| 4Q short - the bonus run |   |   |   |   | -3338.48 |   |
| If the 3,338.48 is deposited to 2026/Q1 it adds to the 2,595.08 credit and covers the 1/2/26 payday exactly (5,933.56). The return as filed can stand. |   |   |   |   |   |   |
| 2115 Kansas withholding |   |   |   |   |   |   |
| Pay dates | Withheld | Paid | Paid on |   | Not paid | Note |
| 10/1-10/15 | 691 | 691 | 2025-10-24 |   | 0 |   |
| 10/16-10/31 | 726 | 726 | 2025-11-10 |   | 0 |   |
| 11/1-11/15 | 711 | 711 | 2025-11-25 |   | 0 |   |
| 11/16-11/30 | 727 | 727 | 2025-12-10 |   | 0 |   |
| 12/1-12/15 | 1126.5 | 679 | 2025-12-23 |   | 447.5 | 12/12 bonus run (447.50) left off the KW-5 |
| 12/16-12/31 | 728 | 728 | 2026-01-09 |   | 0 |   |
| 1/1-1/15 | 695 | 695 | 2026-01-23 |   | 0 |   |
| 1/16-1/31 | 1489 | 0 |   |   | 1489 | PR 1/16 767.00 + PR 1/30 722.00. Due 2/10. |
| Total | 6893.5 | 4957 |   |   | 1936.5 |   |
| 2120 / 2125 Unemployment - January payrolls, recomputed by employee from the register |   |   |   |   |   |   |
| Pay date | KS unemp | FUTA |   |   |   | Note |
| 2026-01-02 | 411.37 | 189.87 |   |   |   |   |
| 2026-01-16 | 430.45 | 198.65 |   |   |   |   |
| 2026-01-30 | 419.58 | 186.99 |   |   |   |   |
| Total | 1261.4 | 575.51 |   |   |   | 4Q25 (598.85) and 2025 FUTA (12.11) were paid 1/29. |
| 2130 Group health - employee deductions |   |   |   |   |   |   |
| Pay date | Withheld | For coverage |   |   |   | Note |
| 2026-01-02 | 1377.9 | February |   |   |   |   |
| 2026-01-16 | 1377.9 | February |   |   |   | Two deductions = 2,755.80 = 30% of the 9,186.00 premium |
| 2026-01-30 | 1377.9 | none |   |   |   | Third payday of the month. No deduction was due. |
| Total | 4133.7 |   |   |   |   |   |
| 1/30 deduction by employee, to be given back: |   |   |   |   |   |   |
| Emp | Deducted |   |   |   |   |   |
| 101 | 275.58 |   |   |   |   |   |
| 102 | 91.86 |   |   |   |   |   |
| 104 | 174.54 |   |   |   |   |   |
| 110 | 275.58 |   |   |   |   |   |
| 111 | 91.86 |   |   |   |   |   |
| 114 | 91.86 |   |   |   |   |   |
| 121 | 192.9 |   |   |   |   |   |
| 122 | 91.86 |   |   |   |   |   |
| 126 | 91.86 |   |   |   |   |   |
| Total | 1377.9 |   |   |   |   |   |
| 2135 401(k) - register against Flint Ridge history |   |   |   |   |   |   |
| Pay date | Deferrals | Match | Total | Invested | Not sent | Note |
| 2025-10-10 | 655.76 | 556.04 | 1211.8 | 1211.8 | 0 |   |

… (28 more rows in the original file)

**Sheet: 2160 Accrual**

| 2160 Accrued payroll - week of 1/25 to 1/31/26, paid 2/13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: time clock labor detail. Tax rates and wage limits from the account notes. Year-to-date wages from the register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emp | Position | Pay basis | Reg hrs | OT hrs | Rate | OT rate | Biweekly salary | Wages earned | Tips (charge + cash) | 2026 taxable wages to 1/30 | Soc Sec 6.2% | Medicare 1.45% | KS unemp 1.30% | FUTA 0.6% | Employer tax |
| 101 | General Manager | Salary |   |   |   |   | 2980 | 1490 | 0 | 8113.26 | 92.38 | 21.61 | 19.37 | 0 | 133.36 |
| 102 | Business Manager | Salary |   |   |   |   | 2115.38 | 1057.69 | 0 | 6070.56 | 65.58 | 15.34 | 13.75 | 5.58 | 100.25 |
| 104 | League Coordinator | Salary |   |   |   |   | 1730.77 | 865.39 | 0 | 4668.69 | 53.65 | 12.55 | 11.25 | 5.19 | 82.64 |
| 110 | Head Mechanic | Hourly | 36.75 | 0 | 26.25 | 39.375 |   | 964.69 | 0 | 5302.64 | 59.81 | 13.99 | 12.54 | 5.79 | 92.13 |
| 111 | Lane Mechanic | Hourly | 40 | 1.75 | 19.25 | 28.875 |   | 820.53 | 0 | 4349.23 | 50.87 | 11.9 | 10.67 | 4.92 | 78.36 |
| 112 | Lane Mechanic PT | Hourly | 25 | 0 | 17 | 25.5 |   | 425 | 0 | 2256.75 | 26.35 | 6.16 | 5.53 | 2.55 | 40.59 |
| 113 | Lane Tech PT | Hourly | 17.75 | 0 | 14 | 21 |   | 248.5 | 0 | 1526 | 15.41 | 3.6 | 3.23 | 1.49 | 23.73 |
| 114 | Desk Lead | Hourly | 37.5 | 0 | 16.5 | 24.75 |   | 618.75 | 0 | 3832.92 | 38.36 | 8.97 | 8.04 | 3.71 | 59.08 |
| 115 | Desk Clerk | Hourly | 29.75 | 0 | 13.25 | 19.875 |   | 394.19 | 0 | 2216.06 | 24.44 | 5.72 | 5.12 | 2.37 | 37.65 |
| 116 | Desk Clerk PT | Hourly | 21 | 0 | 12.5 | 18.75 |   | 262.5 | 0 | 1584.38 | 16.28 | 3.81 | 3.41 | 1.58 | 25.08 |
| 117 | Desk Clerk PT | Hourly | 17.75 | 0 | 12.5 | 18.75 |   | 221.88 | 0 | 1375 | 13.76 | 3.22 | 2.88 | 1.33 | 21.19 |
| 118 | Desk Clerk PT | Hourly | 16.5 | 0 | 12 | 18 |   | 198 | 0 | 1278 | 12.28 | 2.87 | 2.57 | 1.19 | 18.91 |
| 120 | Party Host PT | Hourly | 15.25 | 0 | 12 | 18 |   | 183 | 0 | 1020 | 11.35 | 2.65 | 2.38 | 1.1 | 17.48 |
| 121 | Kitchen Manager | Salary |   |   |   |   | 1961.54 | 980.77 | 0 | 5305.92 | 60.81 | 14.22 | 12.75 | 5.88 | 93.66 |
| 122 | Cook | Hourly | 36 | 0 | 17.25 | 25.875 |   | 621 | 0 | 3911.86 | 38.5 | 9 | 8.07 | 3.73 | 59.3 |
| 123 | Cook | Hourly | 35.25 | 0 | 16 | 24 |   | 564 | 0 | 3452 | 34.97 | 8.18 | 7.33 | 3.38 | 53.86 |
| 124 | Cook PT | Hourly | 25 | 0 | 15 | 22.5 |   | 375 | 0 | 2073.75 | 23.25 | 5.44 | 4.88 | 2.25 | 35.82 |
| 125 | Dishwasher PT | Hourly | 20 | 0 | 12.5 | 18.75 |   | 250 | 0 | 1575 | 15.5 | 3.63 | 3.25 | 1.5 | 23.88 |
| 126 | Shift Manager | Hourly | 40 | 5 | 18.5 | 27.75 |   | 878.75 | 0 | 4132.05 | 54.48 | 12.74 | 11.42 | 5.27 | 83.91 |
| 127 | Bartender | Hourly-tip credit | 32.75 | 0 | 6 | 9.625 |   | 196.5 | 470.5 | 4277.25 | 41.35 | 9.67 | 8.67 | 4 | 63.69 |
| 128 | Bartender | Hourly-tip credit | 27.5 | 0 | 6 | 9.625 |   | 165 | 389.75 | 3390.25 | 34.39 | 8.04 | 7.21 | 3.33 | 52.97 |
| 129 | Bartender PT | Hourly-tip credit | 18.25 | 0 | 5.5 | 9.125 |   | 100.38 | 210.5 | 2060.76 | 19.27 | 4.51 | 4.04 | 1.87 | 29.69 |
| 130 | Server | Hourly-tip credit | 33 | 0 | 5 | 8.625 |   | 165 | 330 | 2966.5 | 30.69 | 7.18 | 6.44 | 2.97 | 47.28 |
| 131 | Server | Hourly-tip credit | 26.25 | 0 | 5 | 8.625 |   | 131.25 | 253 | 2572.5 | 23.82 | 5.57 | 5 | 2.31 | 36.7 |
| 132 | Server | Hourly-tip credit | 23.75 | 0 | 5 | 8.625 |   | 118.75 | 233.5 | 2085.25 | 21.84 | 5.11 | 4.58 | 2.11 | 33.64 |
| 133 | Server PT | Hourly-tip credit | 17 | 0 | 5 | 8.625 |   | 85 | 173.5 | 1554.25 | 16.03 | 3.75 | 3.36 | 1.55 | 24.69 |
| 134 | Server PT | Hourly-tip credit | 19.5 | 0 | 5 | 8.625 |   | 97.5 | 198 | 1710.75 | 18.32 | 4.28 | 3.84 | 1.77 | 28.21 |
| 136 | Server PT | Hourly-tip credit | 16.75 | 0 | 5 | 8.625 |   | 83.75 | 166.5 | 1607 | 15.52 | 3.63 | 3.25 | 1.5 | 23.9 |
| 137 | Server PT | Hourly-tip credit | 17 | 0 | 5 | 8.625 |   | 85 | 172.75 | 1581.25 | 15.98 | 3.74 | 3.35 | 1.55 | 24.62 |
| 138 | Porter | Hourly | 37.75 | 0 | 13.5 | 20.25 |   | 509.63 | 0 | 2696.63 | 31.6 | 7.39 | 6.63 | 3.06 | 48.68 |
| 139 | Porter PT | Hourly | 22 | 0 | 13 | 19.5 |   | 286 | 0 | 1511.25 | 17.73 | 4.15 | 3.72 | 1.72 | 27.32 |
|   | Total |   |   |   |   |   |   | 13443.4 | 2598 |   | 994.57 | 232.62 | 208.53 | 86.55 | 1522.27 |
|   | Wages earned, not paid |   |   |   |   |   |   | 13443.4 |   |   |   |   |   |   |   |
|   | Employer taxes on them |   |   |   |   |   |   | 1522.27 |   |   |   |   |   |   |   |
|   | Accrued payroll at 1/31 |   |   |   |   |   |   | 14965.7 |   |   |   |   |   |   |   |
|   | Method: hourly people at actual hours for the week; the four salaried people at 7 of 14 days. The 9/30, 10/31 and 11/30 accruals used the same day count on the full payroll and included employer tax on tips, so this does too. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tips are taxed here but are not accrued as wages: charge tips are already in 2150, cash tips the servers already have. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | General Manager (101) is past the 7,000 FUTA limit; Business Manager (102) reaches it this week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | No health deduction is taken out of taxable wages because none should come out of the 2/13 check (see 2130). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Emp 103 (last day 1/23) was paid through 1/24 on the 1/30 payroll. Nothing to accrue. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions and open items |   |
|---|---|
| You were not available to answer, so these are the calls I made. Change any you disagree with before keying. |   |
| Assumptions |   |
| 1 | IRS quarter. I assumed the 3,338.48 goes in as 2026/Q1, because the 1/7/26 deposit is already sitting in 2025/Q4 and the 941 was filed that way. If Adam would rather have the 1/7 deposit moved to 2026/Q1, then the 3,338.48 belongs in 2025/Q4. The amount is the same either way. |
| 2 | Health. I treated the 1/30 deduction as the first of two for March coverage, so 2/13 has none and 2/27 has the normal one. Refunding it on 2/13 and also taking the normal deduction gives the same checks. Do not do both a refund and a skip. |
| 3 | Alan Park. I assumed we refund him the full 794.72 now and collect the 201.08 from Sedgwick Legal ourselves. |
| 4 | Ck 4418. I assumed the 12/31 write-off was meant to cancel the check, so it is not listed as outstanding. It needs a stop payment. |
| 5 | Ck 4790 (98.02, emp 120, 12/12 bonus) is only seven weeks old. I left it outstanding. |
| 6 | Accrual. Four salaried people at 7 of 14 days. Employer tax on tips is included, as in earlier months; it is about 248 of the accrual. |
| 7 | Cash short of 61.00 goes to 2026 (6950). Nothing shows when it happened. |
| 8 | No penalties, interest or 401(k) lost earnings are booked or estimated in these entries. No notice is in the folder. |
| 9 | The 5,034.05 in JE-0131-10 goes to 5100, not 3950. 2025 wages were right; it was January 2026 wages that got the credit when the accrual reversed on 1/1. |
| 10 | Filing dates and the rules on tips, shortages, late deposits and unclaimed wages are from your notes and general payroll knowledge. I could not look up current text. |
| Open items to check |   |
| 1 | Friday 1/30 hours. The tip log has 130, 131, 133 and 136 working Friday night. The time clock shows no Friday hours for them. If punches are missing, fix them before keying 2/13; the accrual would go up too. |
| 2 | Kansas annual return. Adam filed it before this came up. He should check whether it shows the 447.50. |
| 3 | Late 401(k) deposit. Flint Ridge or Adam needs to work out lost earnings and whether Form 5330 is due. |
| 4 | Emp 103 (last day 1/23). Wages are paid through 1/24. Nothing in the folder says whether unused vacation is owed. |
| 5 | Emp 137. Direct deposit account was closed. Keep on a paper check until new bank details come in. |
| 6 | Ck 4746 (376.78, lost, replaced by 4754). It has not cleared. Confirm a stop payment is on it. |

## Payroll\_Memo\_2026-02-09.docx

[Open the file](output/Payroll_Memo_2026-02-09.docx) · Word document, 39 KB

**Memo**

**To:** Pamela Murphy, Homer Russell **Date:** February 9, 2026

**Re:** Payroll checking, what has to be paid, and the 2/13 payroll

- **Homer: the most you can move is \$145.27.** The rest is already owed, and \$5,034.05 of it is overdue.

- **Kansas withholding of \$1,489.00 is due Tuesday, 2/10.** Pamela is out until Wednesday, so one of you needs to get it paid Tuesday.

- **Do not take Adam's \$2,595.08 off a tax deposit.** It is not a real overpayment. We owe the IRS \$3,338.48.

- **Do not take the tip bank shortage out of Lucas's and Kyle's checks.** The real shortage is \$61.00, and the deduction is likely illegal.

#### 1. Homer's number

| **Payroll checking**                                                 | **Amount** |
|----------------------------------------------------------------------|------------|
| Bank balance Friday night, 2/6                                       | 14,753.69  |
| Four paychecks not cashed yet (4790, 4843, 4849, 4851)               | (888.50)   |
| Overdue: IRS 3,338.48, Kansas 447.50, Flint Ridge 401(k) 1,248.07    | (5,034.05) |
| Kansas withholding due 2/10                                          | (1,489.00) |
| Alan Park, garnishment taken after his order was paid off            | (794.72)   |
| Health deduction taken by mistake on 1/30 (9 employees)              | (1,377.90) |
| January unemployment taxes due 4/30: Kansas 1,261.40, federal 575.51 | (1,836.91) |
| Olivia Simmons, uncashed 2024 paycheck                               | (187.34)   |
| Base balance                                                         | (3,000.00) |
| **Most you can move to operating**                                   | **145.27** |

I would leave the \$145.27 where it is. Late penalties are coming and are not in these numbers.

#### 2. What has to be paid

| **When**                | **Pay**                                             | **Amount**        | **What it is**                                                                                                             |
|-------------------------|-----------------------------------------------------|-------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Tue 2/10**            | Kansas Dept of Revenue, KW-5 for 1/16-1/31          | 1,489.00          | Withholding from the 1/16 and 1/30 paydays                                                                                 |
| **Now** (due 12/17)     | IRS by EFTPS, Form 941                              | 3,338.48          | Taxes on the 12/12 bonus checks, never deposited. Expect a penalty of about 10% (\$334) plus interest.                     |
| **Now** (due 12/25)     | Kansas Dept of Revenue, amended KW-5 for 12/1-12/15 | 447.50            | Withholding on the same bonus checks                                                                                       |
| **Now** (due late Nov.) | Flint Ridge, 401(k)                                 | 1,248.07          | 11/21 payday, never sent: 674.71 of employee money, 573.36 match. Lost earnings are extra; ask Flint Ridge for the amount. |
| **Now**, from the safe  | Servers 131, 134, 136                               | 184.00            | Tip envelopes still in the safe at the count: 58.00, 71.00, 55.00                                                          |
| **Fri 2/13**            | Alan Park (122)                                     | 794.72            | Refund, through payroll                                                                                                    |
| **4/30**                | Kansas Dept of Labor / IRS Form 940                 | 1,261.40 / 575.51 | First-quarter unemployment so far. 2/13 and later paydays will add to it.                                                  |
| **By 11/1**             | Olivia Simmons, or Kansas unclaimed property        | 187.34            | Check 4418. Write to her first.                                                                                            |

**Why these were missed.** A 12/31 entry moved the three overdue items into accrued payroll, and the 1/1 reversal took them off the books. The January 30 tax, support, 401(k) and health payments have all cleared.

**Why the 941 is wrong.** The return counts \$5,933.56 deposited on 1/7. That money was for the January 2 payday but was coded to fourth quarter. Without it, fourth quarter is \$3,338.48 short. Code the new deposit to **first quarter 2026**: with the \$2,595.08 credit it covers January 2 exactly. Ask Adam to confirm the quarter, but do not hold the payment for it.

**Do not pay Sedgwick Legal anything more for Alan Park.** His order was for \$1,766.11. We withheld \$2,560.83 and sent them \$1,967.19. Ask them to return \$201.08 and confirm the order is satisfied.

**Usual payments after 2/13:** IRS by 2/18, Flint Ridge the week of 2/16, Kansas Payment Center \$138.00 by 2/24, Kansas withholding by 2/25. Amounts come from the payroll run.

#### 3. What to change on the 2/13 payroll

1.  **Alan Park (122):** stop the garnishment. Key GARNISH as **-794.72** to refund him. It is not taxable.

2.  **Health:** take **no deduction** from 101, 102, 104, 110, 111, 114, 121, 122 and 126. January 30 was a third payday and should not have had one, so treat it as the first deduction for March coverage. Start again 2/27. Do not also key a refund.

3.  **Advances:** last deductions are **100.00 for 138** and **75.00 for 111** (Jesse Taylor). Then end both.

4.  **TIPQ earnings code:** point it to 2150, not 5100, before you run. It put \$16,491.25 of tips into January wages.

5.  **Sanjay (103):** take him off. **Emp 137:** keep on a paper check; the bank account was closed.

6.  **Check Friday 1/30 hours for 130, 131, 133 and 136.** The tip log has them working; the time clock has no hours.

7.  **Transfer and deposit:** use your normal transfer formula. The refund nets to zero in it. Make the 941 deposit in full by 2/18.

#### 4. The tip bank

The count sheet left out a signed \$300.00 IOU from Jesse Taylor (12/22). It also treated \$184.00 in envelopes as paid out while counting that cash as in the safe. The IOU takes \$300.00 off the \$177.00 shortage and the envelopes put \$184.00 back on, which leaves **\$61.00 short**. Nothing shows who or when.

**My advice is to deduct nothing.** Kansas wage rules do not let an employer take cash shortages out of regular pay (K.S.A. 44-319, K.A.R. 49-20-1). Kyle is also paid \$6.00 an hour on the tip credit, so under federal rules any deduction puts him below minimum wage. I am working from general knowledge and could not look up the current text, so check with an attorney before going the other way. I charged the \$61.00 to cash over and short. Going forward, make no loans from the tip bank, and have someone without a key do a surprise count.

#### 5. What Adam needs to know

The prior period adjustment is **\$430.91**: two old paychecks written off to 2025 income. One was cashed in January (243.57) and one is still owed (187.34). He also needs the 941 problem above, the \$447.50 missing from Kansas (check the annual return), and the late 401(k) deposit (Form 5330 may be due). My assumptions are on the last tab of the workbook.
