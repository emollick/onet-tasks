Beatriz,

The Mock 2 workpaper, PI-26-03, is ready for Anthony. **My rating is Not ready: only AC-2 (no duplicates) is met.** Section 7 of the Conversion Plan then requires the causes to be fixed, and Mock 3 (August 8) run and passed, before the August 19 decision. The plan has no later test date if Mock 3 fails.

Four problems cause every failure:

| Problem | Effect in Mock 2 |
|---|---|
| Farmowners was loaded on build 4.1.7, not 4.2.1 | 48 return premiums loaded as charges, overstating written premium by $82,780 and unearned by $53,272. 259 bank-draft policies loaded as direct bill. |
| Endorsement premium is earned over the full term, not from the endorsement date | 330 policies across all products; unearned understated by a net $23,245 |
| Agents 0488 and 0491 are missing from the producer table | 29 policies rejected: $78,412 written, $70,935 unearned |
| The policy status file was two days older than the policy extract | 7 cancelled policies loaded as active: $25,765 written, $12,768 unearned |

**Likely questions on Wednesday**
- **Farmowners passes the unearned premium total (AC-7) only because its errors offset.** It is off by $839, or 0.02%. Correcting the farm build alone would move it to about 1.07% short.
- **Two Mock 1 defects marked closed are not fixed for Farmowners.** These are D-02 (return premiums) and D-07 (bank draft). The endorsement error is not in the defect log, and build 4.2.1 does not fix it.

I relied on Olga's balances as you asked, and the PMS extract agrees to them for all four products. Every written and unearned difference is explained, with nothing left over. Anthony should start with the Guide tab, which shows how to trace a number back to its source.

**To confirm before the meeting**
1. Can Harborline run the reject detail report (CNV-910)? I inferred the missing agents from the data, because the control report doesn't name the rejected field.
2. Can Piotr confirm how the status file is scheduled? I inferred that cause from the file times and cancellation dates.
3. Do Piotr and Adaeze accept the fixes I put against their names? The owners are my proposal and I haven't discussed them with either.
4. Can Harborline show that second mortgagees are now on the policies? D-03 shows no duplicates, but neither file has a mortgagee field.

I tested the policy file only, not bills, bank drafts or commissions. The sign-off dates are blank for the three of us.

Ryan

Files are in /work/output:
- PI-26-03_PolicyHarbor_Mock2_Testing.xlsx
