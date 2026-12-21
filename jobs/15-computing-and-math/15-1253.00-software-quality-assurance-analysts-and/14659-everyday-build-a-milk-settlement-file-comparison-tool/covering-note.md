Janet,

The compare tool is ready: `Compare_Tool.zip`, with the script, settings, both sets of results, the checks and Logan's two-page how-to. I tested it on Python 3.12, but not on a Windows PC. Please have Reggie unzip it to `C:\Compare` and run `py checks\run_checks.py` on one of yours before Thursday. It should end with "30 of 30 checks passed".

**Results**

| | November advance | October final |
|---|---|---|
| Result | PASS (exit code 0) | FAIL (exit code 1) |
| DIFFERENCE lines | 0 | 49, across 17 producers |
| MISSING lines | 0 | 3 |
| ACCEPTED lines | 7 | 205 |

November agrees with Logan's hand check. I also worked out both sets with a second, separate program, and every line matched. The October report is ready to forward to Dylan's developers.

**Before the 17th**
1. **CRD-7656, second stop charge:** Do you want to raise the limit on AD-10 and AD-11? It is 40.00, but the charge was 62.50 on October final (31.25 on the November advance). It will probably show as a DIFFERENCE again on November final. I left the limit as agreed.
2. **CRD-8799, ACH sign-up:** Which pay method is right? AD-06 says this producer signed up for ACH on 9/21. In October DairyLedger had ACH and PatronPay had CHECK. On the November advance both have CHECK, so the tool has nothing to report.
3. **CRD-3643, no milk in October:** PatronPay shows a $185.00 health plan deduction and net pay of -185.00. DairyLedger only exports producers with milk, so anyone in this position will show as MISSING IN NEW and fail the run. Under rule 5 that can't be accepted.

**Where the rules were silent, I assumed:**
- A deduction code that isn't in the settings is reported as a DIFFERENCE and noted in the summary.
- The tool stops with exit code 2 if a producer appears twice in a file, a settings file has a mistake, or DairyLedger changes its export version.
- When a run stops, the reason is saved in the output folder, so an overnight failure leaves a record.
- Each run gets its own file names, so earlier reports are never overwritten.

For overnight runs, Logan has to change the two file names in the Task Scheduler task each time. The how-to covers this.

The zip includes your four data files because the checks use them, so treat it as payroll data.
