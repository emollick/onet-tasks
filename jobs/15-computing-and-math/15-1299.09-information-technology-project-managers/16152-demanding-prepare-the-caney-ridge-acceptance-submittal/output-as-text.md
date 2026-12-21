# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## D-07\_Acceptance\_Submittal\_Release\_5.3.3.docx

[Open the file](output/D-07_Acceptance_Submittal_Release_5.3.3.docx) · Word document, 47 KB

**Three Forks Utility Data Cooperative**  
Tulsa, Oklahoma

July 31, 2026

Opal Rice, Project Manager  
Caney Ridge Electric Cooperative  
Dewey, Oklahoma

**Acceptance submittal D-07, Release 5.3.3, Agreement CREC-2025-117, Milestone 6**

Dear Ms. Rice:

Three Forks offers Release 5.3.3 of the Customer Information System and Member Portal for acceptance, with five exceptions. We ask Caney Ridge to accept it with those exceptions.

All 46 Class A requirements, the ones covering money, safety and legal duty, are verified. No Severity 1 or Severity 2 defect is present. Those are the two conditions in C.5.2 for you to take up a submittal with exceptions.

These are the exceptions. Section 4 gives the full entry for each.

- **Daily-work requirements (Class B).** 67 of 74 are verified, which is 90.5 percent against the 95 percent required. Two fail and five still need a test on this release.

- **Card payment speed.** With 250 users, the slowest 5 percent of card payments took 3.15 seconds or longer. The limit is 3.0.

- **Outage map speed.** The map changed after our load test, so we have no valid measurement for this release.

- **Converted data.** Two of the 300 sampled accounts were converted with the wrong meter multiplier. The same fault may affect up to 118 accounts.

- **Accessibility.** The portal does not yet meet four of the WCAG 2.1 success criteria.

**The new bill header with your logo is not in this release.** It is built, in Release 5.3.4. In testing, 5.3.4 also charged a late fee one cent too high on 4 of 40 test balances. Release 5.3.3 does not. We will not offer you a release that bills a wrong amount, so bills in ACPT will show the present header during your review. We plan to bring the new header to you in the release that cures the exceptions, by August 28.

Release 5.3.3 is installed in ACPT for your review. Ten business days from today is August 14. To close the converted-data exception we will need your billing clerks again, to check a new sample in the week of August 17.

Sincerely,

Project Manager  
Three Forks Utility Data Cooperative

**With this letter:** Form C-1, and the evidence workbook (Excel), which gives the run behind each requirement and the reason it counts. Member names, addresses and account numbers are left out of all three documents (C.2).

#### 1. Release Baseline

The Release Baseline is **5.3.3**, built July 19, 2026. It is the release installed in ACPT when this submittal is delivered. This is the first review cycle.

**How evidence was counted.** We counted a test run only if it was made in STG or ACPT, and only if every component the test uses is identical in 5.3.3 and in the release the run was made on (C.3). We compared the content of each component, not only its version number. Of the 138 test cases with a governing result, 66 were run on 5.3.3 itself, 62 on 5.3.2 and 10 on 5.3.4. Six have no run that counts.

**A correction to the test tracker.** The tracker labels each run with the release its test cycle was opened for. We checked those labels against the environment log. For 63 of 456 runs a different release was installed: 56 runs made on July 28 are labeled 5.3.4 and ran on 5.3.3, and 7 made on July 20 are labeled 5.3.3 and ran on 5.3.2. We used the installed release. The workbook shows both.

#### 2. Results against each criterion

[TABLE]

##### AC-1 Requirements

Appendix A lists the governing test runs for every requirement. These seven Class B requirements are not verified:

| **Requirement**                | **Result** | **Why**                                                                                                            |
|--------------------------------|------------|--------------------------------------------------------------------------------------------------------------------|
| RPT-02 Aged receivables export | Failed     | TR-4414. Column headings are lost over 10,000 rows (DR-097).                                                       |
| PTL-06 13-month usage export   | Failed     | TR-4549. Blank row at the March 8 clock change (DR-133).                                                           |
| APY-04 AutoPay draft notice    | Not shown  | The calendar component was rebuilt in 5.3.3. The test passed on 5.3.2 and on 5.3.4, but has not been run on 5.3.3. |
| APY-06 Preferred draft day     | Not shown  | Same calendar change. Passed on 5.3.2.                                                                             |
| COL-07 Third-party notice      | Not shown  | Same calendar change. Passed on 5.3.2 and on 5.3.4.                                                                |
| OUT-03 Outage map refresh      | Not shown  | The outage map changed in 5.3.3. Passed on 5.3.2.                                                                  |
| OUT-05 Small outage masking    | Not shown  | The outage map changed in 5.3.3. Passed on 5.3.2.                                                                  |

##### AC-3 Response time

The load test ran in STG on July 15 on Release 5.3.2. These figures cover the 62 minutes when all 250 users were active, not the climb and descent on either side. Nothing the other five transactions use changed in 5.3.3, so their results count. The map did change.

| **Transaction**             | **Requests** | **95th percentile** | **Failed** | **Result** |
|-----------------------------|--------------|---------------------|------------|------------|
| Sign in and account summary | 5,446        | 2.09 s              | 0.02%      | Met        |
| Open bill PDF               | 4,043        | 2.84 s              | 0.07%      | Met        |
| Submit card payment         | 2,963        | 3.15 s              | 0.07%      | Not met    |
| CSR account lookup          | 4,577        | 1.46 s              | 0.04%      | Met        |
| Outage map load             | 2,279        | 2.45 s on 5.3.2     | 0.35%      | Not shown  |
| Usage chart                 | 3,388        | 2.62 s              | 0.00%      | Met        |

##### AC-4 Converted data

Three Forks and your billing clerks checked six critical fields on 300 accounts, drawn at random from the 18,412 in conversion set CV-12. Two had a multiplier of 1 where the old system has 40 and 80. Both were corrected by hand on July 9, but we count them as errors because the sample has to show what the conversion produced. The old system kept the multiplier on the transformer record for 118 accounts. Both of the errors are in that group, and both sampled accounts from that group were wrong. The other 298 accounts were correct.

Control totals agree: 18,412 accounts, \$2,914,406.18 in receivables, \$611,250.00 in deposits.

##### AC-5 Accessibility

Heartland Access Review audited Release 5.3.1 in July (report HAR-26-0188) and found 30 items. These five leave a WCAG 2.1 Level A or AA criterion unmet in 5.3.3:

[TABLE]

Five other open findings (AX-09, AX-16, AX-18, AX-21, AX-26) concern Level AAA or WCAG 2.2, which the agreement does not call for. They are in the workbook for information.

#### 3. Defects present in Release 5.3.3

Eleven defects are present: eight of Severity 3 and three of Severity 4. Accessibility findings are reported under AC-5 and conversion errors under AC-4 (C.3.3), and neither is counted here.

| **No.** | **Sev.** | **Defect**                                                         | **Effect and workaround**                                        |
|---------|----------|--------------------------------------------------------------------|------------------------------------------------------------------|
| DR-097  | 3        | Aged receivables export over 10,000 rows loses its column headings | Figures are right. Export by office.                             |
| DR-104  | 3        | Name search on very common names takes 8 to 10 seconds             | Add the street to the search.                                    |
| DR-109  | 3        | Long outage texts arrive as two messages, sometimes out of order   | Both parts arrive. Deferred by agreement on July 10.             |
| DR-122  | 3        | A bill message over three lines prints across the logo             | Amount and due date stay readable. Keep messages to three lines. |
| DR-125  | 3        | Portal bill list goes to oldest first after paging                 | All bills are there, in the wrong order.                         |
| DR-127  | 3        | Mail file count line includes paperless members                    | The mailed set is right. The count does not match the stack.     |
| DR-128  | 3        | Outage map legend disappears on phones held sideways               | Turn the phone upright.                                          |
| DR-133  | 3        | 13-month usage export has a blank row at 2 am on March 8           | The total is right and the file opens normally.                  |
| DR-091  | 4        | Form 7 page footer shows last year                                 | Text only.                                                       |
| DR-112  | 4        | Pinned note color is hard to see                                   | Appearance only.                                                 |
| DR-114  | 4        | Report schedule list shows time in UTC                             | Times are five hours ahead of Central daylight time.             |

Four points on this list:

- **DR-118, medical hold on a transfer of service.** You found this one on July 17 (TR-4439). We had logged it as Severity 3. Under C.1 it is Severity 2, because a hold was missed. It is fixed in 5.3.3, and the same test now passes (TR-4496).

- **DR-125.** Our log says this was fixed in 5.3.3. The build record shows the bill list did not change until 5.3.4, so we count it as present.

- **DR-131, late charge one cent high.** This is in 5.3.4 only. The same test on 5.3.3 gave 40 right out of 40 (TR-4483). We treat it as Severity 2, because the amount charged is wrong.

- **DR-119 and DR-120, outage map.** Both are recorded as fixed in 5.3.3, but no numbered test run shows it. If both were still present, the Severity 3 count would be nine, still within the limit. DR-120 is Severity 4.

#### 4. Exceptions register

Each cure date is the date we will give you the evidence that closes the exception. All are within the 30 days allowed, which end on Sunday, August 30.

EX-2, EX-3 and EX-5 will be cured in a new release, planned as 5.3.5. It becomes the Release Baseline when you accept the cure (C.5.3), so every test that uses a changed component will be run again on it. It will not carry the component change that we believe causes the one-cent error in 5.3.4.

##### EX-1. Class B requirements

[TABLE]

##### EX-2. Card payment response time

| **Criterion and result**        | AC-3, submit card payment. Not met.                                                                                                                              |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Shortfall**                   | 95th percentile of 3.15 seconds at 250 users. The limit is 3.0. Failures were 0.07 percent, within the limit.                                                    |
| **Effect on members or staff**  | With 250 people on the system at once, about 1 card payment in 20 takes longer than 3.1 seconds. Nearly all complete: 2 of 2,963 failed.                         |
| **Interim measure**             | None needed to complete a payment. If a member clicks twice while waiting, the second payment is stopped with a warning (PAY-09, TR-4541).                       |
| **Cure**                        | Find where the time is spent, correct it, and issue it in the cure release.                                                                                      |
| **Evidence that will close it** | A load test on the cure release, with 250 users held for at least 60 minutes: 3.0 seconds or less and no more than 0.5 percent failed, for all six transactions. |
| **Cure date**                   | **August 28, 2026**                                                                                                                                              |

##### EX-3. Outage map response time

| **Criterion and result**        | AC-3, outage map load. Not shown.                                                                                                                                    |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Shortfall**                   | On 5.3.2 the map measured 2.45 seconds with 0.35 percent failed, which is within both limits. The map and its tiles changed in 5.3.3, so that result does not count. |
| **Effect on members or staff**  | None known. The map could load more slowly than 5.3.2 did when many members open it in an outage.                                                                    |
| **Interim measure**             | None needed. Members can also report an outage without signing in (OUT-04, TR-4552).                                                                                 |
| **Cure**                        | Measure the map in the load test described under EX-2, and correct it if it is over either limit.                                                                    |
| **Evidence that will close it** | The same load test, with the outage map at 3.0 seconds or less and no more than 0.5 percent failed.                                                                  |
| **Cure date**                   | **August 28, 2026**                                                                                                                                                  |

##### EX-4. Converted accounts

| **Criterion and result**        | AC-4. Not shown.                                                                                                                                                                                                                                                                                                                                          |
|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Shortfall**                   | 2 of 300 accounts had the wrong multiplier as converted. At 95 percent confidence the true rate could be as high as 2.1 percent. The limit is 1.0.                                                                                                                                                                                                        |
| **Effect on members or staff**  | An affected member would be billed for only a fraction of the energy used, and could face a correction later. For the two accounts we found, the fractions are one fortieth and one eightieth. Up to 118 larger services, metered through transformers, may be affected. Two of them have been corrected. No residential account in the sample was wrong. |
| **Interim measure**             | No bill should go out from this conversion for any of the 118 until its multiplier has been checked against the old system. We will send you the account list separately, by secure transfer, by August 5.                                                                                                                                                |
| **Cure**                        | Correct the conversion so it reads the multiplier from the transformer record, convert again, and check all 742 instrument-rated accounts. Agree with you when the new set is loaded to ACPT, so it does not disturb your review.                                                                                                                         |
| **Evidence that will close it** | A new random sample of 473 accounts drawn from all converted accounts, with no more than one error as converted. That result shows 1.0 percent or less at 95 percent confidence. Control totals agree.                                                                                                                                                    |
| **Cure date**                   | **August 26, 2026**                                                                                                                                                                                                                                                                                                                                       |

##### EX-5. Accessibility

[TABLE]

#### Appendix A. Governing evidence for each requirement

Run numbers are the governing results for Release 5.3.3. Unless marked, every run is a Pass and the requirement is verified. The requirement wording is in the workbook.

##### Class A, 46 of 46 verified

| **Requirement** | **Governing run** | **Requirement** | **Governing run** |
|-----------------|-------------------|-----------------|-------------------|
| ACC-01          | TR-4474, TR-4293  | PAY-04          | TR-4537           |
| ACC-02          | TR-4294           | PAY-09          | TR-4541           |
| ACC-06          | TR-4299           | APY-01          | TR-4490, TR-4492  |
| MTR-01          | TR-4306, TR-4307  | APY-02          | TR-4493           |
| MTR-02          | TR-4308, TR-4309  | APY-03          | TR-4494           |
| MTR-03          | TR-4310           | COL-01          | TR-4483, TR-4484  |
| RAT-01          | TR-4318, TR-4505  | COL-02          | TR-4485           |
| RAT-02          | TR-4507, TR-4508  | COL-03          | TR-4486           |
| RAT-03          | TR-4509           | HLD-01          | TR-4498           |
| RAT-04          | TR-4511           | HLD-02          | TR-4441, TR-4443  |
| RAT-08          | TR-4514           | DSC-01          | TR-4499           |
| BIL-01          | TR-4459, TR-4515  | DSC-02          | TR-4500           |
| BIL-02          | TR-4331           | DSC-03          | TR-4501           |
| BIL-03          | TR-4516, TR-4518  | CAP-01          | TR-4542           |
| BIL-04          | TR-4519           | GLX-01          | TR-4543           |
| BIL-05          | TR-4521           | GLX-02          | TR-4544           |
| BIL-10          | TR-4525           | SEC-01          | TR-4479           |
| NET-01          | TR-4527           | SEC-02          | TR-4419           |
| PRT-01          | TR-4460           | SEC-03          | TR-4420           |
| BUD-01          | TR-4531           | SEC-06          | TR-4423           |
| PAY-01          | TR-4461           | PTL-01          | TR-4475           |
| PAY-02          | TR-4534           | PTL-03          | TR-4426           |
| PAY-03          | TR-4535, TR-4536  | PTL-04          | TR-4463, TR-4547  |

##### Class B, 67 of 74 verified

| **Requirement** | **Governing run**     | **Requirement** | **Governing run**     |
|-----------------|-----------------------|-----------------|-----------------------|
| ACC-03          | TR-4295, TR-4496      | COL-04          | TR-4487               |
| ACC-04          | TR-4554, TR-4297      | COL-05          | TR-4488               |
| ACC-05          | TR-4298               | COL-06          | TR-4489               |
| ACC-07          | TR-4300               | COL-07          | TC-089: no run counts |
| ACC-08          | TR-4301               | HLD-03          | TR-4445               |
| ACC-09          | TR-4302               | HLD-04          | TR-4447               |
| ACC-10          | TR-4303               | DSC-04          | TR-4503               |
| ACC-12          | TR-4305               | DSC-05          | TR-4504               |
| MTR-04          | TR-4311               | SVO-01          | TR-4390               |
| MTR-05          | TR-4312               | SVO-02          | TR-4437               |
| MTR-06          | TR-4313               | SVO-03          | TR-4392               |
| MTR-07          | TR-4314               | SVO-05          | TR-4394               |
| MTR-08          | TR-4315               | OUT-01          | TR-4464               |
| MTR-10          | TR-4317               | OUT-02          | TR-4551               |
| RAT-05          | TR-4324               | OUT-03          | TC-107: no run counts |
| RAT-06          | TR-4325               | OUT-04          | TR-4552               |
| RAT-07          | TR-4512               | OUT-05          | TC-109: no run counts |
| RAT-09          | TR-4328               | OUT-06          | TR-4465               |
| BIL-06          | TR-4336               | NOT-01          | TR-4402               |
| BIL-07          | TR-4337               | NOT-02          | TR-4403               |
| BIL-08          | TR-4522               | NOT-03          | TR-4404               |
| BIL-09          | TR-4523               | NOT-04          | TR-4405               |
| BIL-11          | TR-4526               | CAP-02          | TR-4408               |
| NET-02          | TR-4528               | CAP-03          | TR-4409               |
| NET-03          | TR-4530               | GLX-03          | TR-4545               |
| PRT-02          | TR-4348               | RPT-01          | TR-4413               |
| PRT-03          | TR-4349               | RPT-02          | TR-4414 (Fail)        |
| PRT-04          | TR-4350               | RPT-03          | TR-4415               |
| BUD-02          | TR-4532               | RPT-04          | TR-4416               |
| BUD-03          | TR-4533               | SEC-04          | TR-4421               |
| PAY-05          | TR-4538               | SEC-05          | TR-4422               |
| PAY-06          | TR-4361               | PTL-02          | TR-4425               |
| PAY-07          | TR-4539               | PTL-05          | TR-4550               |
| PAY-08          | TR-4540               | PTL-06          | TR-4549 (Fail)        |
| APY-04          | TC-079: no run counts | PTL-07          | TR-4553               |
| APY-05          | TR-4495               | PTL-08          | TR-4555               |
| APY-06          | TC-081: no run counts | PTL-09          | TR-4546               |

##### Class C, 9 of 10 verified

| **Requirement** | **Governing run** | **Requirement** | **Governing run**     |
|-----------------|-------------------|-----------------|-----------------------|
| ACC-11          | TR-4304           | SVO-04          | TR-4393               |
| MTR-09          | TR-4316           | OUT-07          | TC-111: no run counts |
| BIL-12          | TR-4341           | NOT-05          | TR-4406               |
| NET-04          | TR-4346           | RPT-05          | TR-4417               |
| PRT-05          | TR-4548           | PTL-10          | TR-4434               |

## D-07\_Evidence\_Workbook\_Release\_5.3.3.xlsx

[Open the file](output/D-07_Evidence_Workbook_Release_5.3.3.xlsx) · Excel workbook, 108 KB

**Sheet: Start here**

| Evidence workbook, deliverable D-07 |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreement CREC-2025-117, Customer Information System and Member Portal. Release Baseline 5.3.3. July 31, 2026. |   |   |   |   |   |
| Criterion | Result | Measured | Limit | Exception | Look in |
| AC-1 Class A | Met | 46 of 46 verified | All | None | Requirements |
| AC-1 Class B | Not met | 67 of 74 verified, 90.5% | 95 percent | EX-1 | Requirements |
| AC-1 Class C | For information | 9 of 10 verified | None | None | Requirements |
| AC-2 Severity 1 and 2 | Met | 0 present | 0 | None | Defects |
| AC-2 Severity 3 | Met | 8 present | 10 | None | Defects |
| AC-3 Response time | Not met | 4 of 6 met. Card payment 3.15 s. Outage map not shown on 5.3.3 | 3.0 s and 0.5 percent failed, each | EX-2, EX-3 | Load test |
| AC-4 Converted data | Not shown | 2 of 300 wrong as converted. Upper 95% bound 2.1% | 1.0 percent at 95 percent confidence | EX-4 | Conversion results |
| AC-5 Accessibility | Not met | 5 findings under 4 success criteria | WCAG 2.1 Level AA | EX-5 | Accessibility |
| To look up a requirement | Open Requirements and find its number. The run numbers shown are its governing evidence. Test cases gives the reason each run counts, and All runs holds the full history. |   |   |   |   |
| How runs were counted | A run counts if it was made in STG or ACPT, and if every component the test uses is identical in 5.3.3 and in the release the run was made on (C.3.2). The governing result is the latest Pass or Fail that counts. |   |   |   |   |
| What "uses" means | The component the test starts in and everything beneath it on the dependency list. "Identical" means the same content fingerprint in the build record, not only the same version number. |   |   |   |   |
| Release each run was made on | Taken from the environment log by date and time. The tracker fills in the release from the test cycle, and for 63 of 456 runs that was not the release installed: 56 made on July 28 ran on 5.3.3, and 7 made on July 20 ran on 5.3.2. Both are shown in All runs. |   |   |   |   |
| Left out on purpose | Member names, addresses and account numbers (C.2). Conversion accounts are shown by sample number. The Supplier holds the key. |   |   |   |   |
| Status words | Verified: every mapped test governs as Pass. Failed: a governing result is Fail. Not shown: no run counts toward 5.3.3. |   |   |   |   |

**Sheet: Requirements**

| Evidence by requirement |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 130 requirements. Status is worked out from the Test cases sheet. |   |   |   |   |   |   |   |   |
| Req ID | Class | Requirement | Status on 5.3.3 | Test cases | Governing run | Where run | Why the run counts | Note |
| ACC-01 | A | Create a service account with member, premise, meter and rate linked in a single transaction | Verified | TC-001, TC-002 | TR-4474, TR-4293 | ACPT 5.3.4, ACPT 5.3.2 | Run on 5.3.4. Nothing this test uses differs between 5.3.4 and 5.3.3. Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-02 | A | Account numbers are unique and carry a valid check digit | Verified | TC-003 | TR-4294 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-03 | B | Transfer of service carries deposit, budget plan and all account flags to the new account | Verified | TC-004, TC-005 | TR-4295, TR-4496 | ACPT 5.3.2, ACPT 5.3.3 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. Run on 5.3.3. |   |
| ACC-04 | B | Search by name, service address, phone, meter or account returns the right account | Verified | TC-006, TC-007 | TR-4554, TR-4297 | ACPT 5.3.4, ACPT 5.3.2 | Run on 5.3.4. Nothing this test uses differs between 5.3.4 and 5.3.3. Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-05 | B | Joint memberships hold two member records with one vote | Verified | TC-008 | TR-4298 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-06 | A | Every change to an account is written to the audit log with user, time, old and new value | Verified | TC-009 | TR-4299 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-07 | B | Final bill account moves to Inactive and stays searchable for seven years | Verified | TC-010 | TR-4300 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-08 | B | Deposits are tracked with interest accrual date and refund eligibility | Verified | TC-011 | TR-4301 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-09 | B | Tax-exempt certificates attach to the account with an expiry date | Verified | TC-012 | TR-4302 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-10 | B | Notes can be pinned and display on the first account screen | Verified | TC-013 | TR-4303 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-11 | C | User can choose the columns shown on the account list | Verified | TC-014 | TR-4304 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| ACC-12 | B | Landlord agreement reverts service to the landlord on tenant move-out | Verified | TC-015 | TR-4305 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-01 | A | Meter reads from the AMI head-end import load with no lost or duplicated intervals | Verified | TC-016, TC-017 | TR-4306, TR-4307 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-02 | A | CT and PT multipliers are applied to registers before billing determinants are formed | Verified | TC-018, TC-019 | TR-4308, TR-4309 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-03 | A | Meter exchange closes the old register and opens the new one with no gap in usage | Verified | TC-020 | TR-4310 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-04 | B | Reads outside high/low limits go to an exception queue | Verified | TC-021 | TR-4311 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-05 | B | Estimated reads are flagged and trued up on the next actual read | Verified | TC-022 | TR-4312 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-06 | B | Meter test results are stored against the meter serial number | Verified | TC-023 | TR-4313 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-07 | B | Rollover of five-dial and six-dial registers is detected | Verified | TC-024 | TR-4314 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-08 | B | Demand reads are reset and stored by billing month | Verified | TC-025 | TR-4315 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-09 | C | Meter inventory can be filtered by purchase year | Verified | TC-026 | TR-4316 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| MTR-10 | B | Unassigned meters with usage appear on a daily exception list | Verified | TC-027 | TR-4317 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| RAT-01 | A | Residential schedule RS-1 bills facility charge, seasonal energy blocks and PCA as published | Verified | TC-028, TC-029 | TR-4318, TR-4505 | ACPT 5.3.2, ACPT 5.3.3 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. Run on 5.3.3. |   |
| RAT-02 | A | General service GS-2 bills demand at the greater of measured or 75 percent ratchet | Verified | TC-030, TC-031 | TR-4507, TR-4508 | ACPT 5.3.3 | Run on 5.3.3. |   |
| RAT-03 | A | Power cost adjustment is applied by effective date, prorated across the cycle | Verified | TC-032 | TR-4509 | ACPT 5.3.3 | Run on 5.3.3. |   |
| RAT-04 | A | State, county and city sales taxes follow the premise tax district | Verified | TC-033 | TR-4511 | ACPT 5.3.3 | Run on 5.3.3. |   |
| RAT-05 | B | Irrigation schedule IR-1 applies the seasonal minimum | Verified | TC-034 | TR-4324 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| RAT-06 | B | Security lights bill by fixture count and wattage | Verified | TC-035 | TR-4325 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| RAT-07 | B | New rate versions can be entered ahead and take effect on their date | Verified | TC-036 | TR-4512 | ACPT 5.3.3 | Run on 5.3.3. |   |
| RAT-08 | A | Rounding is to the cent, half up, at the line level | Verified | TC-037 | TR-4514 | ACPT 5.3.3 | Run on 5.3.3. |   |
| RAT-09 | B | Large power LP-3 applies the power factor penalty below 0.95 | Verified | TC-038 | TR-4328 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| BIL-01 | A | Billing cycle runs to completion and every active account is billed once | Verified | TC-039, TC-040 | TR-4459, TR-4515 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-02 | A | Bill total equals the sum of its lines plus the previous balance | Verified | TC-041 | TR-4331 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| BIL-03 | A | Cancel and rebill reverses the original bill in full | Verified | TC-042, TC-043 | TR-4516, TR-4518 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-04 | A | Proration of facility charge on move-in and move-out | Verified | TC-044 | TR-4519 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-05 | A | Final bill applies the deposit and interest | Verified | TC-045 | TR-4521 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-06 | B | Bills held for review do not print or post until released | Verified | TC-046 | TR-4336 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| BIL-07 | B | Miscellaneous charges post to the next bill | Verified | TC-047 | TR-4337 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| BIL-08 | B | Operation Round Up rounds the bill up and posts the difference to the fund | Verified | TC-048 | TR-4522 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-09 | B | Summary billing groups many accounts under one payer | Verified | TC-049 | TR-4523 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-10 | A | Pre-bill edit report lists bills changed more than 40 percent from the prior year | Verified | TC-050 | TR-4525 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-11 | B | Billing cycle calendar can be changed for one cycle without touching others | Verified | TC-051 | TR-4526 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BIL-12 | C | Operator sees a progress bar during the billing run | Verified | TC-052 | TR-4341 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| NET-01 | A | Net metering credits surplus kWh at the avoided cost rate | Verified | TC-053 | TR-4527 | ACPT 5.3.3 | Run on 5.3.3. |   |
| NET-02 | B | Net metering bill shows delivered, received and net kWh | Verified | TC-054 | TR-4528 | ACPT 5.3.3 | Run on 5.3.3. |   |
| NET-03 | B | Annual true-up clears remaining credits in the anniversary month | Verified | TC-055 | TR-4530 | ACPT 5.3.3 | Run on 5.3.3. |   |
| NET-04 | C | System size in kW is stored with the interconnection record | Verified | TC-056 | TR-4346 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| PRT-01 | A | Printed bill shows amount due, due date, usage and account number as billed | Verified | TC-057 | TR-4460 | ACPT 5.3.3 | Run on 5.3.3. |   |
| PRT-02 | B | OCR scan line passes the lockbox check digit | Verified | TC-058 | TR-4348 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| PRT-03 | B | Bill messages can be targeted by rate class | Verified | TC-059 | TR-4349 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| PRT-04 | B | Mail file is presorted and households paperless members out | Verified | TC-060 | TR-4350 | ACPT 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. |   |
| PRT-05 | C | Bill carries the cooperative logo and color band | Verified | TC-061 | TR-4548 | ACPT 5.3.3 | Run on 5.3.3. | Class C. Passed with the present header. The new header is not in 5.3.3. |
| BUD-01 | A | Budget billing amount is the 12-month average, reset yearly | Verified | TC-062 | TR-4531 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BUD-02 | B | Budget accounts settle up in the anniversary month | Verified | TC-063 | TR-4532 | ACPT 5.3.3 | Run on 5.3.3. |   |
| BUD-03 | B | A missed budget payment drops the plan after two cycles | Verified | TC-064 | TR-4533 | ACPT 5.3.3 | Run on 5.3.3. |   |
| PAY-01 | A | Payments post to the oldest balance first, same day | Verified | TC-065 | TR-4461 | ACPT 5.3.3 | Run on 5.3.3. |   |
| PAY-02 | A | Card payments never store the card number; token only | Verified | TC-066 | TR-4534 | ACPT 5.3.3 | Run on 5.3.3. |   |

… (73 more rows in the original file)

**Sheet: Test cases**

| Evidence by test case |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 144 test cases with the governing run for each on Release 5.3.3. |   |   |   |   |   |   |   |   |   |   |
| Test case | Title | Req ID | Class | Governing run | Result | Started (Central) | Environment | Release run on | Why it counts, or why nothing does | Components the test uses |
| TC-001 | New residential account end to end | ACC-01 | A | TR-4474 | Pass | 2026-07-27 08:31 | ACPT | 5.3.4 | Run on 5.3.4. Nothing this test uses differs between 5.3.4 and 5.3.3. | csr-desktop, db-core, lib-audit, lib-auth-token, svc-account, svc-identity, svc-member |
| TC-002 | New commercial account, three-phase premise | ACC-01 | A | TR-4293 | Pass | 2026-07-13 08:14 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | csr-desktop, db-core, lib-audit, lib-auth-token, svc-account, svc-identity, svc-member |
| TC-003 | Check digit on new and converted accounts | ACC-02 | A | TR-4294 | Pass | 2026-07-13 08:16 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-audit, svc-account |
| TC-004 | Transfer with deposit and budget plan | ACC-03 | B | TR-4295 | Pass | 2026-07-13 08:29 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | csr-desktop, db-core, lib-audit, lib-auth-token, svc-account, svc-identity, svc-member |
| TC-005 | Transfer of a member with an active medical hold, then run the cut list | ACC-03 | B | TR-4496 | Pass | 2026-07-28 09:41 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-holidays, db-core, gw-card, lib-audit, lib-dates, lib-money, svc-account, svc-calendar, svc-collections, svc-disconnect, svc-holds, svc-member, svc-meter, svc-payments, svc-serviceorder |
| TC-006 | Search on each of five keys | ACC-04 | B | TR-4554 | Pass | 2026-07-30 10:11 | ACPT | 5.3.4 | Run on 5.3.4. Nothing this test uses differs between 5.3.4 and 5.3.3. | csr-desktop, db-core, lib-audit, lib-auth-token, svc-account, svc-identity, svc-member |
| TC-007 | Partial and misspelled name search | ACC-04 | B | TR-4297 | Pass | 2026-07-13 08:48 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | csr-desktop, db-core, lib-audit, lib-auth-token, svc-account, svc-identity, svc-member |
| TC-008 | Joint membership add and split | ACC-05 | B | TR-4298 | Pass | 2026-07-13 09:02 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-audit, svc-member |
| TC-009 | Audit entries for 12 field changes | ACC-06 | A | TR-4299 | Pass | 2026-07-13 09:04 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-audit, svc-account, svc-member |
| TC-010 | Close account and search it | ACC-07 | B | TR-4300 | Pass | 2026-07-13 09:10 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-audit, svc-account |
| TC-011 | Deposit refund eligibility at 12 months | ACC-08 | B | TR-4301 | Pass | 2026-07-13 09:40 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-audit, svc-account |
| TC-012 | Tax-exempt certificate expiry warning | ACC-09 | B | TR-4302 | Pass | 2026-07-13 09:41 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-audit, svc-account |
| TC-013 | Pinned note shows on open | ACC-10 | B | TR-4303 | Pass | 2026-07-13 09:47 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | csr-desktop, db-core, lib-audit, lib-auth-token, svc-account, svc-identity, svc-member |
| TC-014 | Column chooser saves per user | ACC-11 | C | TR-4304 | Pass | 2026-07-13 10:03 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | csr-desktop, db-core, lib-audit, lib-auth-token, svc-account, svc-identity, svc-member |
| TC-015 | Tenant move-out with landlord agreement | ACC-12 | B | TR-4305 | Pass | 2026-07-13 10:06 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-audit, svc-account |
| TC-016 | Load 24 h interval file, 18,400 meters | MTR-01 | A | TR-4306 | Pass | 2026-07-13 10:16 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-017 | Reload same file, no duplicates | MTR-01 | A | TR-4307 | Pass | 2026-07-13 10:27 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-018 | Multiplier 40 and 80 registers | MTR-02 | A | TR-4308 | Pass | 2026-07-13 10:41 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-019 | Multiplier change mid-cycle | MTR-02 | A | TR-4309 | Pass | 2026-07-13 10:52 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-020 | Mid-cycle meter exchange | MTR-03 | A | TR-4310 | Pass | 2026-07-13 10:58 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-021 | High, low and zero read exceptions | MTR-04 | B | TR-4311 | Pass | 2026-07-13 11:08 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-022 | Estimate, then true-up | MTR-05 | B | TR-4312 | Pass | 2026-07-13 11:26 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-023 | Record bench test result | MTR-06 | B | TR-4313 | Pass | 2026-07-13 11:29 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter |
| TC-024 | Five-dial rollover | MTR-07 | B | TR-4314 | Pass | 2026-07-13 11:43 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-025 | Demand reset at cycle close | MTR-08 | B | TR-4315 | Pass | 2026-07-13 11:57 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-026 | Inventory filter | MTR-09 | C | TR-4316 | Pass | 2026-07-13 12:04 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter |
| TC-027 | Usage on an unassigned meter | MTR-10 | B | TR-4317 | Pass | 2026-07-13 12:17 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter, svc-readings |
| TC-028 | RS-1 summer, three usage levels | RAT-01 | A | TR-4318 | Pass | 2026-07-13 12:19 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-029 | RS-1 winter, three usage levels | RAT-01 | A | TR-4505 | Pass | 2026-07-28 10:31 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-030 | GS-2 measured demand | RAT-02 | A | TR-4507 | Pass | 2026-07-28 10:44 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-031 | GS-2 ratchet demand | RAT-02 | A | TR-4508 | Pass | 2026-07-28 10:44 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-032 | PCA change mid-cycle | RAT-03 | A | TR-4509 | Pass | 2026-07-28 10:50 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-033 | Tax in four districts | RAT-04 | A | TR-4511 | Pass | 2026-07-28 10:58 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-034 | IR-1 seasonal minimum | RAT-05 | B | TR-4324 | Pass | 2026-07-13 13:14 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-035 | Four fixtures on one account | RAT-06 | B | TR-4325 | Pass | 2026-07-13 13:15 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-036 | Future-dated rate version | RAT-07 | B | TR-4512 | Pass | 2026-07-28 11:07 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-037 | Line rounding, 40 odd-cent cases | RAT-08 | A | TR-4514 | Pass | 2026-07-28 11:17 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-038 | LP-3 at 0.91 power factor | RAT-09 | B | TR-4328 | Pass | 2026-07-13 13:34 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, lib-dates, lib-money, svc-rate-engine |
| TC-039 | Cycle 07 full run | BIL-01 | A | TR-4459 | Pass | 2026-07-21 09:56 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-040 | Restart after forced stop, no double bills | BIL-01 | A | TR-4515 | Pass | 2026-07-28 11:21 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-041 | Footing on 500 bills | BIL-02 | A | TR-4331 | Pass | 2026-07-13 14:02 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-042 | Cancel and rebill one month | BIL-03 | A | TR-4516 | Pass | 2026-07-28 11:28 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-043 | Cancel and rebill three months | BIL-03 | A | TR-4518 | Pass | 2026-07-28 11:37 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-044 | Move-in day 11, move-out day 23 | BIL-04 | A | TR-4519 | Pass | 2026-07-28 11:47 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-045 | Final bill with deposit | BIL-05 | A | TR-4521 | Pass | 2026-07-28 12:02 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-046 | Hold and release ten bills | BIL-06 | B | TR-4336 | Pass | 2026-07-13 15:45 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-047 | Trip charge on next bill | BIL-07 | B | TR-4337 | Pass | 2026-07-13 15:53 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-048 | Round Up opt-in, opt-out | BIL-08 | B | TR-4522 | Pass | 2026-07-28 12:20 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-049 | School district, 31 accounts | BIL-09 | B | TR-4523 | Pass | 2026-07-28 12:21 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-050 | Pre-bill edit thresholds | BIL-10 | A | TR-4525 | Pass | 2026-07-28 12:46 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-051 | Move cycle 12 by one day | BIL-11 | B | TR-4526 | Pass | 2026-07-28 12:56 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-052 | Progress display | BIL-12 | C | TR-4341 | Pass | 2026-07-14 08:09 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-billing, svc-meter, svc-rate-engine, svc-readings |
| TC-053 | Surplus month and deficit month | NET-01 | A | TR-4527 | Pass | 2026-07-28 12:57 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-dates, lib-money, svc-meter, svc-netmeter, svc-rate-engine, svc-readings |
| TC-054 | Three register display | NET-02 | B | TR-4528 | Pass | 2026-07-28 12:59 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-dates, lib-money, svc-meter, svc-netmeter, svc-rate-engine, svc-readings |
| TC-055 | Anniversary true-up | NET-03 | B | TR-4530 | Pass | 2026-07-28 13:18 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-tariff, db-core, lib-dates, lib-money, svc-meter, svc-netmeter, svc-rate-engine, svc-readings |
| TC-056 | Store system size | NET-04 | C | TR-4346 | Pass | 2026-07-14 08:56 | ACPT | 5.3.2 | Run on 5.3.2. Nothing this test uses differs between 5.3.2 and 5.3.3. | db-core, lib-dates, svc-meter |
| TC-057 | Print compare, 50 bills | PRT-01 | A | TR-4460 | Pass | 2026-07-21 10:04 | ACPT | 5.3.3 | Run on 5.3.3. | cfg-print, cfg-tariff, db-core, lib-audit, lib-dates, lib-money, svc-account, svc-bill-print, svc-billing, svc-meter, svc-rate-engine, svc-readings |

… (87 more rows in the original file)

**Sheet: Exceptions**

| Exceptions, in brief |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The full register is in Section 4 of the submittal. This sheet shows what will close each one. |   |   |   |   |   |   |
| No. | Criterion | Status | Shortfall | Evidence that will close it | Cure date | Evidence sheet |
| EX-1 | AC-1 Class B | Not met | 67 of 74 verified, 90.5 percent. 71 needed. Two fail, five not shown. | TC-079, TC-081, TC-089, TC-107 and TC-109 pass by run number on the Release Baseline. That makes 72 of 74, 97.3 percent. | 2026-08-14 | Requirements; Test cases |
| EX-2 | AC-3, submit card payment | Not met | 95th percentile 3.15 s at 250 users. Limit 3.0 s. | Load test on the cure release, 250 users for at least 60 minutes: 3.0 s or less, 0.5 percent failed or less. | 2026-08-28 | Load test |
| EX-3 | AC-3, outage map load | Not shown | Measured on 5.3.2. The map and its tiles changed in 5.3.3. | The same load test as EX-2, outage map within both limits. | 2026-08-28 | Load test; Releases |
| EX-4 | AC-4 | Not shown | 2 of 300 wrong as converted. At 95 percent confidence up to 2.1 percent could be wrong. Limit 1.0 percent. | New random sample of 473 from all converted accounts after the correction, no more than one error as converted. Control totals agree. | 2026-08-26 | Conversion results; Conversion sample |
| EX-5 | AC-5 | Not met | Four success criteria not met: 1.3.1, 1.4.3, 1.4.10, 4.1.3. | Retest of AX-06, AX-11, AX-14, AX-19 and AX-23 on the cure release, all conforming. | 2026-08-28 | Accessibility |

**Sheet: Defects**

| Defects and their state in Release 5.3.3 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Filter "Present in 5.3.3" to Yes for the defects required by C.2(d). Severity follows C.1. Accessibility findings are on their own sheet and are not counted here. |   |   |   |   |   |   |   |   |
| ID | Found in | Component | Version in 5.3.3 | Summary | Severity as logged | Severity under C.1 | Present in 5.3.3 | Basis |
| DR-071 | 5.3.0 | svc-readings | 4.6.1 | Multiplier change mid-cycle uses the new multiplier for the whole cycle | 2 | 2 | No | Fixed in 5.3.1. TC-019 passes (TR-4309). |
| DR-072 | 5.3.0 | svc-rate-engine | 6.3.1 | PCA change mid-cycle not prorated | 2 | 2 | No | Fixed in 5.3.1. TC-032 passes (TR-4509). |
| DR-073 | 5.3.0 | csr-desktop | 5.3.1 | Tab order jumps on the new account screen | 4 | 4 | No | Fixed in 5.3.1. Closed in the log. No numbered test run covers the fix on 5.3.3. |
| DR-074 | 5.3.0 | svc-billing | 8.2.1 | Bill total off when a canceled bill sits in the same cycle | 2 | 2 | No | Fixed in 5.3.2. TC-041 passes (TR-4331). |
| DR-076 | 5.3.0 | svc-payments | 5.5.1 | Returned check fee added twice | 2 | 2 | No | Fixed in 5.3.1. TC-069 passes (TR-4537). |
| DR-078 | 5.3.0 | svc-gl-export | 1.5.3 | Two RUS accounts swapped for irrigation | 2 | 2 | No | Fixed in 5.3.1. TC-121 passes (TR-4544). |
| DR-079 | 5.3.0 | csr-desktop | 5.3.1 | Search by phone fails with dashes | 3 | 3 | No | Fixed in 5.3.1. TC-006 passes (TR-4554). |
| DR-080 | 5.3.0 | portal-shell | 2.5.2 | Registration rejects a last payment with cents | 3 | 3 | No | Fixed in 5.3.1. TC-135 passes (TR-4425). |
| DR-083 | 5.3.0 | svc-rate-engine | 6.3.1 | GS-2 demand reads the prior month | 2 | 2 | No | Fixed in 5.3.1. TC-030 passes (TR-4507). |
| DR-085 | 5.3.0 | svc-collections | 4.1.1 | Notice date counts the holiday as a business day | 2 | 2 | No | Fixed in 5.3.2. TC-084 passes (TR-4485). |
| DR-088 | 5.3.0 | csr-desktop | 5.3.1 | "Recieved" on payment screen | 4 | 4 | No | Fixed in 5.3.1. Closed in the log. No numbered test run covers the fix on 5.3.3. |
| DR-091 | 5.3.0 | svc-reports | 2.8.0 | Form 7 page footer shows last year | 4 | 4 | Yes | Open in the log. |
| DR-097 | 5.3.0 | svc-reports | 2.8.0 | Aged receivables export over 10,000 rows loses its column headings | 3 | 3 | Yes | Open in the log. TC-124 fails (TR-4414). Workaround: export by office. |
| DR-101 | 5.3.1 | svc-billing | 8.2.1 | Release of held bills leaves them marked Held | 3 | 3 | No | Fixed in 5.3.2. TC-046 passes (TR-4336). |
| DR-102 | 5.3.1 | svc-identity | 3.1.1 | Cashier role can see full bank numbers | 2 | 2 | No | Fixed in 5.3.2. TC-129 passes (TR-4419). |
| DR-104 | 5.3.1 | csr-desktop | 5.3.1 | Name search on very common names takes 8 to 10 seconds | 3 | 3 | Yes | Open in the log. Workaround: add the street to the search. |
| DR-105 | 5.3.1 | portal-pay | 2.5.1 | Confirmation number missing on card payments | 2 | 2 | No | Fixed in 5.3.2. TC-137 passes (TR-4463). |
| DR-107 | 5.3.1 | svc-bill-print | 3.7.1 | Left margin 2 mm narrow on duplex | 4 | 4 | No | Fixed in 5.3.2. Closed in the log. No numbered test run covers the fix on 5.3.3. |
| DR-109 | 5.3.1 | svc-notify | 1.9.3 | Long outage texts arrive as two messages, sometimes out of order | 3 | 3 | Yes | Deferred by agreement on July 10. |
| DR-112 | 5.3.2 | csr-desktop | 5.3.1 | Pinned note color hard to see | 4 | 4 | Yes | Open in the log. |
| DR-114 | 5.3.2 | svc-reports | 2.8.0 | Schedule list shows time in UTC | 4 | 4 | Yes | Open in the log. |
| DR-116 | 5.3.2 | svc-payments | 5.5.1 | Kiosk payment missing from account | 2 | 2 | No | Not a defect. The kiosk simulator was off. TC-072 has since passed (TR-4539). |
| DR-118 | 5.3.2 | svc-holds | 1.6.1 | Medical hold does not follow the member on a transfer of service. The new account goes on the cut list | 3 | 2 | No | Fixed in 5.3.3. TC-005 passes (TR-4496). Severity 2 because a hold was missed. Logged as 3. |
| DR-119 | 5.3.2 | portal-outage | 2.5.1 | Outage map stops refreshing after sign-out in another tab | 3 | 3 | No | Fixed in 5.3.3. Closed in the log. No numbered test run covers the fix on 5.3.3. |
| DR-120 | 5.3.2 | gis-tiles | 9.3 | Blank tiles west of Copan at street zoom | 4 | 4 | No | Fixed in 5.3.3. Closed in the log. No numbered test run covers the fix on 5.3.3. |
| DR-122 | 5.3.2 | cfg-print | 12 | Bill message over three lines prints across the logo | 3 | 3 | Yes | Fixed only in 5.3.4 (cfg-print 13). 5.3.3 has cfg-print 12. Amount and due date stay readable. |
| DR-125 | 5.3.2 | portal-bill | 2.5.1 | Bill list goes to oldest first after paging | 3 | 3 | Yes | The log shows this fixed in 5.3.3, but the build record shows portal-bill did not change until 5.3.4. Counted as present. |
| DR-127 | 5.3.2 | svc-bill-print | 3.7.1 | Mail file count line includes paperless members, so it does not match the stack | 3 | 3 | Yes | Fixed only in 5.3.4 (svc-bill-print 3.7.2). 5.3.3 has 3.7.1. The mailed set is right. |
| DR-128 | 5.3.3 | portal-outage | 2.5.1 | Outage map legend disappears on phones in landscape | 3 | 3 | Yes | Open in the log. Workaround: turn the phone. |
| DR-130 | 5.3.4 | host | n/a | Cashier receipt printers do not print in ACPT | 2 | 2 | No | Not a software defect. Print driver on the ACPT host, corrected July 29. |
| DR-131 | 5.3.4 | svc-collections | 4.1.1 | Late charge one cent high on some odd-cent balances | 3 | 2 | No | Only in 5.3.4. TC-082 fails there (TR-4480, 4 of 40) and passes on 5.3.3 (TR-4483, 40 of 40). The one component this test uses that differs is lib-money. Severity 2 because the amount charged is wrong. Being treated as open for 5.3.4. |
| DR-132 | 5.3.4 | cfg-print | 12 | New logo slightly stretched on window envelopes stock | 3 | 3 | No | Only in 5.3.4. The new header is not in 5.3.3. |
| DR-133 | 5.3.4 | portal-usage | 2.5.1 | 13-month usage export has a blank row for 2 am on March 8 (clock change) | 3 | 3 | Yes | Logged on 5.3.4. portal-usage is the same in 5.3.3, so it is present. TC-140 fails (TR-4549). The usage total is right. |

**Sheet: Load test**

| Response time at 250 users |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| July 15, 2026, STG, Release 5.3.2. Measured while all 250 users were active, 8:02 to 9:04 pm, 62 minutes. |   |   |   |   |   |   |   |   |   |   |
| Transaction | Requests | Average, s | 95th percentile, s | Limit, s | Failed requests | Failed | Limit | Changed in 5.3.3? | Result | 95th percentile over the whole run, s (information) |
| Sign in and account summary | 5446 | 1.28 | 2.093 | 3 | 1 | 0.0002 | 0.005 | No | Met | 1.991 |
| Open bill PDF | 4043 | 1.79 | 2.839 | 3 | 3 | 0.0007 | 0.005 | No | Met | 2.653 |
| Submit card payment | 2963 | 1.87 | 3.147 | 3 | 2 | 0.0007 | 0.005 | No | Not met | 2.969 |
| CSR account lookup | 4577 | 0.9 | 1.461 | 3 | 2 | 0.0004 | 0.005 | No | Met | 1.379 |
| Outage map load | 2279 | 1.4 | 2.45 | 3 | 8 | 0.0035 | 0.005 | Yes: portal-outage, gis-tiles | Not shown | 2.306 |
| Usage chart | 3388 | 1.64 | 2.622 | 3 | 0 | 0 | 0.005 | No | Met | 2.479 |
| The whole run lasted 2 hours 18 minutes, including the climb to 250 users and the descent. AC-3 is judged only on the time at 250 users, so the whole-run column is not used. |   |   |   |   |   |   |   |   |   |   |
| Email and text messages were stubbed for the test. None of the six transactions depends on the notification component. |   |   |   |   |   |   |   |   |   |   |
| The raw file holds 36,576 requests, 22,696 of them at 250 users. It is available on request. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Conversion results**

| Converted data results, set CV-12 |   |   |   |
|---|---|---|---|
| Both errors are in the group whose multiplier was kept on the transformer record. All other sampled accounts were correct. |   |   |   |
| Group | Converted | In sample | Errors |
| Residential, self-contained | 15866 | 253 | 0 |
| General service, self-contained | 1571 | 29 | 0 |
| Irrigation, self-contained | 233 | 5 | 0 |
| Instrument-rated, multiplier on meter record | 624 | 11 | 0 |
| Instrument-rated, multiplier on transformer record | 118 | 2 | 2 |
| Total | 18412 | 300 | 2 |
| Error rate in the sample | 0.0067 |   |   |
| Upper 95% confidence bound (one-sided, exact) | 0.0208 |   |   |
| Limit in AC-4 | 0.01 |   |   |
| Rate codes | R10 = RS-1, C20 = GS-2, I40 = IR-1, P60 = LP-3 |   |   |
| Control total, accounts | 18,412 = 18,412 |   |   |
| Control total, receivables | \$2,914,406.18 = \$2,914,406.18 |   |   |
| Control total, deposits | \$611,250.00 = \$611,250.00 |   |   |
| Sample for the cure (EX-4) | 473 accounts, no more than 1 error |   |   |
| Upper 95% bound with 1 error in 473 | 0.01 |   |   |

**Sheet: Conversion sample**

| Converted data sample, set CV-12 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 300 accounts drawn at random on July 7 from all 18,412. Checked July 7 to 9 by Three Forks and Caney Ridge billing staff. Multipliers are shown as converted. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample no. | Group | Rate old | Rate new | Meter number | Multiplier old | Multiplier as converted | Multiplier check | Balance | Deposit | Budget plan | Result | Note |
| 1 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 2 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 3 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 4 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 5 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 6 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 7 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 8 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 9 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 10 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 11 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 12 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 13 | General service, self-contained | C20 | GS-2 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 14 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 15 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 16 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 17 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 18 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 19 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 20 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 21 | Instrument-rated, multiplier on meter record | C20 | GS-2 | Agrees | 40 | 40 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 22 | General service, self-contained | C20 | GS-2 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 23 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 24 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 25 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 26 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 27 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 28 | General service, self-contained | C20 | GS-2 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 29 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 30 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 31 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 32 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 33 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 34 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 35 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 36 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 37 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 38 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 39 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 40 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 41 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 42 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 43 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 44 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 45 | Instrument-rated, multiplier on meter record | C20 | GS-2 | Agrees | 40 | 40 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 46 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 47 | General service, self-contained | C20 | GS-2 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 48 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 49 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 50 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 51 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 52 | Instrument-rated, multiplier on meter record | P60 | LP-3 | Agrees | 40 | 40 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 53 | General service, self-contained | C20 | GS-2 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 54 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 55 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 56 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |
| 57 | Residential, self-contained | R10 | RS-1 | Agrees | 1 | 1 | Agrees | Agrees | Agrees | Agrees | Correct |   |

… (243 more rows in the original file)

**Sheet: Accessibility**

| Accessibility findings, WCAG 2.1 Level AA |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Audit of Release 5.3.1 by Heartland Access Review, July 6 to 8, 2026, report HAR-26-0188. State shown is for 5.3.3. Contrast is recalculated from the color values. |   |   |   |   |   |   |   |   |   |
| Finding | Page | Success criterion | Level | What was found | Size, px | Weight | Contrast (n:1) | State in 5.3.3 | Basis |
| AX-01 | Sign in | 1.3.1 | A | Field labels not tied to inputs |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-02 | Sign in | 2.4.7 | AA | No visible focus on the sign-in button |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-03 | All pages | 2.4.1 | A | No skip link |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-04 | All pages | 3.1.1 | A | Page language not set |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-05 | Home | 1.1.1 | A | Account icon has no text alternative |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-06 | Home, all pages | 1.4.3 | AA | Helper text and field hints, light gray | 14 | 400 | 4.48 | Not met | 4.48:1 is under the 4.5:1 needed for 14 px text. EX-5. |
| AX-07 | Home | 1.4.3 | AA | Balance heading | 24 | 400 | 3.03 | Met | 24 px is large text, 3:1 applies. |
| AX-08 | Home | 1.4.3 | AA | Disabled Continue button label | 16 | 400 | 1.9 | Met | Inactive control, exempt. |
| AX-09 | Home | 1.4.6 | AAA | Body text below 7:1 | 16 | 400 | 4.74 | Outside 2.1 AA | Not part of WCAG 2.1 Level AA. Listed for information. |
| AX-10 | Pay | 3.3.2 | A | Expiry date format not explained |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-11 | Pay | 1.4.3 | AA | "Amount due" caption above the pay box | 18 | 700 | 3.36 | Not met | 18 px bold is 13.5 pt, under the 14 pt that counts as large bold text, so 4.5:1 applies. EX-5. |
| AX-12 | Pay | 3.3.1 | A | Card errors shown by red border only |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-13 | Pay | 1.4.3 | AA | "Total" figure | 19 | 700 | 3.36 | Met | 19 px bold is 14.25 pt, large text, 3:1 applies. |
| AX-14 | Pay | 1.4.10 | AA | At 320 CSS px wide the payment form scrolls sideways, Continue is off screen |   |   |   | Not met | Reflow at 320 px is a Level AA criterion of WCAG 2.1. EX-5. |
| AX-15 | Pay | 2.1.1 | A | Saved card menu cannot be opened by keyboard |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-16 | Pay | 2.5.5 | AAA | Card type buttons 36 by 36 px |   |   |   | Outside 2.1 AA | Not part of WCAG 2.1 Level AA. Listed for information. |
| AX-17 | Pay | 1.4.11 | AA | Outline of text inputs |   |   | 3.03 | Met | 3:1 applies. |
| AX-18 | Pay | 3.3.8 | AA, WCAG 2.2 only | Sign-in again before payment, no paste in code field |   |   |   | Outside 2.1 AA | Not part of WCAG 2.1 Level AA. Listed for information. |
| AX-19 | Pay | 4.1.3 | AA | "Payment declined" and "Payment received" banners are not announced by a screen reader |   |   |   | Not met | Status messages is a Level AA criterion of WCAG 2.1. EX-5. |
| AX-20 | Usage | 1.1.1 | A | Usage chart has no text alternative |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-21 | Usage | 2.4.11 | AA, WCAG 2.2 only | Sticky header covers part of the focused day link |   |   |   | Outside 2.1 AA | Not part of WCAG 2.1 Level AA. Listed for information. |
| AX-22 | Usage | 1.4.1 | A | Peak days shown by color only |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-23 | Bills | 1.3.1 | A | Bill list is a table with no header cells, dates and amounts read without context |   |   |   | Not met | The fix is in 5.3.4 (portal-bill 2.5.2). 5.3.3 has 2.5.1. EX-5. |
| AX-24 | Bills | 2.4.4 | A | Every link reads "View" |   |   |   | Met | Fixed in 5.3.2. Retested 7/16. |
| AX-25 | Bills | 1.4.3 | AA | Bill date text | 14 | 400 | 4.54 | Met | 4.5:1 applies. |
| AX-26 | Bills | 2.5.8 | AA, WCAG 2.2 only | Page number links 20 by 20 px |   |   |   | Outside 2.1 AA | Not part of WCAG 2.1 Level AA. Listed for information. |
| AX-27 | Outage map | 2.1.1 | A | Map markers not reachable by keyboard |   |   |   | Met | Fixed in 5.3.3. Retested 7/22. |
| AX-28 | Outage map | 1.1.1 | A | Marker icons have no names |   |   |   | Met | Fixed in 5.3.3. Retested 7/22. |
| AX-29 | Outage map | 2.4.6 | AA | Two headings both read "Map" |   |   |   | Met | Fixed in 5.3.3. Retested 7/22. |
| AX-30 | Outage map | 1.4.13 | AA | Marker pop-up cannot be dismissed with Esc |   |   |   | Met | Fixed in 5.3.3. Retested 7/22. |

**Sheet: Releases**

| What differs between releases, and where each was installed |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Components that changed or were renumbered between 5.3.2 and 5.3.4. The other 31 have the same fingerprint in all three. |   |   |   |   |   |   |   |   |   |
| Component | 5.3.2 version | 5.3.2 fingerprint | 5.3.3 version | 5.3.3 fingerprint | 5.3.4 version | 5.3.4 fingerprint | 5.3.2 to 5.3.3 differs | 5.3.3 to 5.3.4 differs | Note |
| cfg-print | 12 | 13c5643e1a7d | 12 | 13c5643e1a7d | 13 | 562ba14c8031 | No | Yes |   |
| gis-tiles | 9.2 | 5f4999e0a318 | 9.3 | 7ff4f94510ef | 9.3 | 7ff4f94510ef | Yes | No |   |
| lib-money | 3.0.4 | 32b4cc01b1af | 3.0.4 | 32b4cc01b1af | 3.0.5 | 34f1a8c5e182 | No | Yes | Used by rates, payments and everything above them. Evidence does not carry between 5.3.3 and 5.3.4 for those tests. |
| portal-bill | 2.5.1 | 1afc7dc420db | 2.5.1 | 1afc7dc420db | 2.5.2 | 758d92a98d6d | No | Yes |   |
| portal-outage | 2.5.0 | 360c3eb7b3a0 | 2.5.1 | ccaa02adc188 | 2.5.1 | ccaa02adc188 | Yes | No |   |
| svc-bill-print | 3.7.1 | fc08b20ddfc9 | 3.7.1 | fc08b20ddfc9 | 3.7.2 | 7da12f947b70 | No | Yes |   |
| svc-calendar | 2.1.0 | ff380f72b35b | 2.1.0 | e223ee8dd8e5 | 2.1.0 | e223ee8dd8e5 | Yes | No | Rebuilt in 5.3.3 under the same version number. Tests that use it need evidence on 5.3.3. |
| svc-holds | 1.6.0 | b07d170c1d19 | 1.6.1 | 0e8b08fa20b7 | 1.6.1 | 0e8b08fa20b7 | Yes | No |   |
| svc-notify | 1.9.2 | f66e77fc008c | 1.9.3 | f66e77fc008c | 1.9.3 | f66e77fc008c | No | No | Renumbered only. Content is identical. |
| Release installed in STG and ACPT, from the environment log |   |   |   |   |   |   |   |   |   |
| Environment | Release | From (Central) | Action |   |   |   |   |   |   |
| ACPT | 5.3.0 | 2026-06-26 16:30 | Deploy |   |   |   |   |   |   |
| ACPT | 5.3.1 | 2026-07-02 17:20 | Deploy |   |   |   |   |   |   |
| ACPT | 5.3.2 | 2026-07-10 17:30 | Deploy |   |   |   |   |   |   |
| ACPT | 5.3.3 | 2026-07-20 18:10 | Deploy |   |   |   |   |   |   |
| ACPT | 5.3.4 | 2026-07-27 07:40 | Deploy |   |   |   |   |   |   |
| ACPT | 5.3.3 | 2026-07-28 06:50 | Restore |   |   |   |   |   |   |
| ACPT | 5.3.4 | 2026-07-29 17:20 | Deploy |   |   |   |   |   |   |
| STG | 5.3.0 | 2026-06-26 09:05 | Deploy |   |   |   |   |   |   |
| STG | 5.3.1 | 2026-07-02 08:45 | Deploy |   |   |   |   |   |   |
| STG | 5.3.2 | 2026-07-10 09:30 | Deploy |   |   |   |   |   |   |
| STG | 5.3.3 | 2026-07-20 10:30 | Deploy |   |   |   |   |   |   |
| STG | 5.3.4 | 2026-07-24 09:15 | Deploy |   |   |   |   |   |   |
| The log export ends July 30. Release 5.3.3 is put back in ACPT on July 31, before this submittal is delivered (C.2). |   |   |   |   |   |   |   |   |   |

**Sheet: All runs**

| Every test run since June 29, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Release installed" comes from the environment log. "Label" is the release the tracker filled in. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Test case | Started (Central) | Finished (Central) | Environment | Label in tracker | Release installed | Label differs | Result | Defect | Counts toward 5.3.3 | Reason | Governing run |
| TR-4101 | TC-001 | 2026-06-29 08:10 | 2026-06-29 08:31 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: csr-desktop, db-core, svc-identity. |   |
| TR-4102 | TC-002 | 2026-06-29 08:17 | 2026-06-29 08:46 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: csr-desktop, db-core, svc-identity. |   |
| TR-4103 | TC-003 | 2026-06-29 08:19 | 2026-06-29 08:29 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4104 | TC-004 | 2026-06-29 08:31 | 2026-06-29 09:05 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: csr-desktop, db-core, svc-identity. |   |
| TR-4105 | TC-005 | 2026-06-29 08:32 | 2026-06-29 08:50 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-calendar, svc-collections, svc-holds, svc-payments. |   |
| TR-4106 | TC-006 | 2026-06-29 08:52 | 2026-06-29 09:14 | ACPT | 5.3.0 | 5.3.0 |   | Fail | DR-079 | No | Differs from 5.3.3: csr-desktop, db-core, svc-identity. |   |
| TR-4107 | TC-007 | 2026-06-29 08:52 | 2026-06-29 09:13 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: csr-desktop, db-core, svc-identity. |   |
| TR-4108 | TC-008 | 2026-06-29 09:09 | 2026-06-29 09:47 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4109 | TC-009 | 2026-06-29 09:17 | 2026-06-29 09:56 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4110 | TC-010 | 2026-06-29 09:19 | 2026-06-29 09:45 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4111 | TC-011 | 2026-06-29 09:48 | 2026-06-29 10:07 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4112 | TC-012 | 2026-06-29 09:50 | 2026-06-29 10:20 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4113 | TC-013 | 2026-06-29 09:59 | 2026-06-29 10:22 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: csr-desktop, db-core, svc-identity. |   |
| TR-4114 | TC-014 | 2026-06-29 10:13 | 2026-06-29 10:42 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: csr-desktop, db-core, svc-identity. |   |
| TR-4115 | TC-015 | 2026-06-29 10:25 | 2026-06-29 10:44 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4116 | TC-016 | 2026-06-29 10:26 | 2026-06-29 10:55 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4117 | TC-017 | 2026-06-29 10:43 | 2026-06-29 11:17 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4118 | TC-018 | 2026-06-29 10:45 | 2026-06-29 11:09 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4119 | TC-019 | 2026-06-29 11:00 | 2026-06-29 11:34 | ACPT | 5.3.0 | 5.3.0 |   | Fail | DR-071 | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4120 | TC-020 | 2026-06-29 11:11 | 2026-06-29 11:39 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4121 | TC-021 | 2026-06-29 11:22 | 2026-06-29 11:57 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4122 | TC-022 | 2026-06-29 11:36 | 2026-06-29 12:10 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4123 | TC-023 | 2026-06-29 11:43 | 2026-06-29 12:10 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4124 | TC-024 | 2026-06-29 12:01 | 2026-06-29 12:31 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4125 | TC-025 | 2026-06-29 12:15 | 2026-06-29 12:36 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4126 | TC-026 | 2026-06-29 12:16 | 2026-06-29 12:41 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4127 | TC-027 | 2026-06-29 12:37 | 2026-06-29 12:54 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core, svc-readings. |   |
| TR-4128 | TC-028 | 2026-06-29 12:41 | 2026-06-29 12:59 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4129 | TC-029 | 2026-06-29 12:44 | 2026-06-29 13:03 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4130 | TC-030 | 2026-06-29 12:59 | 2026-06-29 13:16 | ACPT | 5.3.0 | 5.3.0 |   | Fail | DR-083 | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4131 | TC-031 | 2026-06-29 13:04 | 2026-06-29 13:29 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4132 | TC-032 | 2026-06-29 13:04 | 2026-06-29 13:16 | ACPT | 5.3.0 | 5.3.0 |   | Fail | DR-072 | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4133 | TC-033 | 2026-06-29 13:20 | 2026-06-29 13:43 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4134 | TC-034 | 2026-06-29 13:20 | 2026-06-29 13:41 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4135 | TC-035 | 2026-06-29 13:35 | 2026-06-29 13:49 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4136 | TC-036 | 2026-06-29 13:45 | 2026-06-29 14:07 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4137 | TC-037 | 2026-06-29 13:47 | 2026-06-29 14:06 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4138 | TC-038 | 2026-06-29 13:55 | 2026-06-29 14:13 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, svc-rate-engine. |   |
| TR-4139 | TC-039 | 2026-06-29 14:08 | 2026-06-29 15:21 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4140 | TC-040 | 2026-06-29 14:12 | 2026-06-29 15:37 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4141 | TC-041 | 2026-06-29 14:18 | 2026-06-29 15:27 | ACPT | 5.3.0 | 5.3.0 |   | Fail | DR-074 | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4142 | TC-042 | 2026-06-29 15:24 | 2026-06-29 15:41 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4143 | TC-043 | 2026-06-29 15:28 | 2026-06-29 15:53 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4144 | TC-044 | 2026-06-29 15:39 | 2026-06-29 16:17 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4145 | TC-045 | 2026-06-29 15:46 | 2026-06-29 16:05 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4146 | TC-046 | 2026-06-29 15:57 | 2026-06-29 16:12 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4147 | TC-047 | 2026-06-29 16:09 | 2026-06-29 16:25 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4148 | TC-048 | 2026-06-29 16:15 | 2026-06-29 16:42 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4149 | TC-050 | 2026-06-29 16:31 | 2026-06-29 16:42 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4150 | TC-049 | 2026-06-30 08:11 | 2026-06-30 08:46 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4151 | TC-051 | 2026-06-30 08:21 | 2026-06-30 08:51 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4152 | TC-052 | 2026-06-30 08:21 | 2026-06-30 08:51 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-billing, svc-rate-engine, svc-readings. |   |
| TR-4153 | TC-053 | 2026-06-30 08:50 | 2026-06-30 09:14 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-rate-engine, svc-readings. |   |
| TR-4154 | TC-054 | 2026-06-30 08:56 | 2026-06-30 09:31 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-rate-engine, svc-readings. |   |
| TR-4155 | TC-055 | 2026-06-30 08:57 | 2026-06-30 09:10 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-rate-engine, svc-readings. |   |
| TR-4156 | TC-056 | 2026-06-30 09:15 | 2026-06-30 09:48 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: db-core. |   |
| TR-4157 | TC-057 | 2026-06-30 09:15 | 2026-06-30 10:26 | ACPT | 5.3.0 | 5.3.0 |   | Pass |   | No | Differs from 5.3.3: cfg-tariff, db-core, svc-bill-print, svc-billing, svc-rate-engine, svc-readings. |   |

… (399 more rows in the original file)

## D-07\_Form\_C-1\_Release\_5.3.3.docx

[Open the file](output/D-07_Form_C-1_Release_5.3.3.docx) · Word document, 37 KB

#### FORM C-1 SUPPLIER'S STATEMENT OF ACCEPTANCE RESULTS

Agreement CREC-2025-117 Deliverable D-07 Milestone 6

Release Baseline: *5.3.3* Submittal date: *July 31, 2026* Review cycle: ☒ 1 ☐ 2

| **Criterion**         | **Met** | **Not met** | **Not shown** | **Measured value**                                                                                                     | **Exception no.** |
|-----------------------|---------|-------------|---------------|------------------------------------------------------------------------------------------------------------------------|-------------------|
| AC-1 Class A          | ☒       | ☐           | ☐             | 46 of 46 verified                                                                                                      | None              |
| AC-1 Class B          | ☐       | ☒           | ☐             | 67 of 74 verified (90.5%). 2 fail, 5 not shown. Limit 95%                                                              | EX-1              |
| AC-2 Severity 1 and 2 | ☒       | ☐           | ☐             | 0 present                                                                                                              | None              |
| AC-2 Severity 3       | ☒       | ☐           | ☐             | 8 present. Limit 10                                                                                                    | None              |
| AC-3 Response time    | ☐       | ☒           | ☐             | At 250 users for 62 min: card payment 3.15 s (limit 3.0 s). Outage map not shown on 5.3.3. Other four meet both limits | EX-2, EX-3        |
| AC-4 Converted data   | ☐       | ☐           | ☒             | 2 of 300 in error as converted. Upper 95% bound 2.1% (limit 1.0%). Control totals agree                                | EX-4              |
| AC-5 Accessibility    | ☐       | ☒           | ☐             | 4 WCAG 2.1 A/AA success criteria not met: 1.3.1, 1.4.3, 1.4.10, 4.1.3                                                  | EX-5              |

Check one:

☐ The Release Baseline meets every criterion in C.4.

☒ The Release Baseline is submitted with exceptions. Every Class A requirement is verified and no Severity 1 or 2 defect is present. All exceptions are in the attached register.

The results above are for the Release Baseline named on this form. The evidence is held by the Supplier and is available on request.

Supplier Project Manager: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_

Supplier Test Lead: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_

## Note\_to\_Nadia\_D-07.docx

[Open the file](output/Note_to_Nadia_D-07.docx) · Word document, 38 KB

To: Nadia Evans July 30, 2026

Caney Ridge D-07: we send 5.3.3, not 5.3.4

Tomorrow by 5:00 we send Release 5.3.3 for acceptance, with five exceptions. **Opal won't get the new logo header yet.** It is in 5.3.4, which I can't put in front of her. Right now 5.3.4 is in ACPT, so nothing goes out until Andre puts 5.3.3 back.

##### Why

- **5.3.4 gets some late charges wrong.** 4 of 40 came out a cent high on July 27. The clean rerun on July 28 was on 5.3.3, because Andre had put it back that morning. Exhibit C makes any wrong amount Severity 2, and one of those gets the whole package returned unreviewed.

- **5.3.4 is mostly untested.** 56 runs labeled 5.3.4 were really on 5.3.3. Only 16 of 46 Class A requirements are proven on 5.3.4, and there are no testers until August 10.

- **5.3.3 qualifies.** All 46 Class A requirements are verified and it has no Severity 1 or 2 defect.

Our numbers are worse than Michael's draft in five places:

|                        | **Draft** | **What we send**   | **Reason**                                                                              |
|------------------------|-----------|--------------------|-----------------------------------------------------------------------------------------|
| **Class B**            | 97.3%     | 90.5%, needs 95%   | Five tests don't count for 5.3.3                                                        |
| **Card payment**       | 2.97 s    | 3.15 s, limit 3.0  | Draft included the ramp up and down                                                     |
| **Converted data**     | 0 errors  | 2 of 300           | Fixing two by hand doesn't fix the other 116 at risk                                    |
| **Accessibility**      | Meets AA  | 4 criteria not met | Two open items are AA. Two contrast items were closed wrongly. One fix is only in 5.3.4 |
| **Severity 3 defects** | 6         | 8, limit 10        | Three fixes aren't in 5.3.3. DR-132 is only in 5.3.4                                    |

##### Before it goes

1.  **Andre, by noon (he leaves then):** put 5.3.3 back in ACPT, check it against the build record, check the CV-12 data and the cashier printers, and log it. Then nobody touches ACPT until Opal finishes. It took 40 minutes last time.

2.  **Andre, Emma and Frank, by noon:** confirm the cure dates of August 14, 26 and 28, and Frank's August 5 account list. I set them and nobody has agreed to them yet.

3.  **Michael and I:** go over the changed results, then sign Form C-1. He also reopens DR-131 as Severity 2.

4.  **Me:** call Opal in the morning about the logo, so she doesn't learn it from the letter.

5.  **Andre, when he can:** tell us what changed in the calendar component. It was rebuilt in 5.3.3 with no new version number and no release note, and the workbook shows that.

If 5.3.3 isn't back in ACPT by 5:00, we hold the package. Being late costs \$2,145 a business day. Sending it with the wrong release installed risks that plus one of our two review cycles.

**What I chose to tell Opal:** the 5.3.4 late charge error, the 63 mislabeled test runs, and that the medical hold defect she found was logged one severity too low. She would find all three herself.

##### Milestone 6 money (\$214,500)

| **If we**              | **What happens to the money**                                                                                                                                                |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Send 5.3.3 on time** | \$128,700 (60%) when they accept with exceptions. Their ten business days end August 14. \$85,800 (40%) when the last exception closes, planned for August 28. No reduction. |
| **Send 5.3.4**         | Returned unreviewed, one of two cycles used. \$2,145 off for each business day from August 3. That is \$10,725 before testers are even back.                                 |
