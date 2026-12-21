# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## claimcore-regression-27.1.zip

[Open the file](output/claimcore-regression-27.1.zip) · ZIP archive, 26 KB

```
claimcore-regression-27.1/README.md  (3,197 bytes)
claimcore-regression-27.1/helpers.py  (5,546 bytes)
claimcore-regression-27.1/run_suite.py  (1,745 bytes)
claimcore-regression-27.1/fixtures/negative_claims.json  (3,006 bytes)
claimcore-regression-27.1/tests/__init__.py  (0 bytes)
claimcore-regression-27.1/tests/test_benefits.py  (13,959 bytes)
claimcore-regression-27.1/tests/test_cob.py  (2,753 bytes)
claimcore-regression-27.1/tests/test_eligibility.py  (5,570 bytes)
claimcore-regression-27.1/tests/test_eob.py  (2,742 bytes)
claimcore-regression-27.1/tests/test_frequency.py  (5,588 bytes)
claimcore-regression-27.1/tests/test_grid.py  (1,824 bytes)
claimcore-regression-27.1/tests/test_runout.py  (7,296 bytes)
claimcore-regression-27.1/tests/test_submission.py  (7,862 bytes)
claimcore-regression-27.1/data/benefit_grid.csv  (53,061 bytes)
claimcore-regression-27.1/data/fee_schedule.csv  (3,079 bytes)
```

## Memo\_ClaimCore\_27.1\_rc2.docx

[Open the file](output/Memo_ClaimCore_27.1_rc2.docx) · Word document, 39 KB

**To:** Raymond Castro, Release Manager; Cheyenne Munoz  
**From:** Quality Assurance  
**Date:** December 14, 2026  
**Subject:** ClaimCore 27.1: updated regression suite, and release candidate 2 against it

**Release candidate 2 is not ready for the gate.** The updated suite ends with exit code 1. Of 133 tests, 111 pass, 21 do not, and 1 is skipped as already agreed (EOB_05, DEF-431). The 21 come from seven faults in rc2, each contrary to a signed or issued document. A zero on Friday needs a new release candidate. I recommend against skipping any of the 21, because every one of these faults changes what we pay.

#### What is wrong in rc2

|        | **Fault**                                                                                    | **Example: rc2 pays / should pay**                                          | **Who**                       | **Document**      |
|--------|----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|-------------------------------|-------------------|
| **F1** | Deductible and maximum are taken from the plan year of the received date, not of the service | 1040 filling of Dec. 18 received Jan. 20, deductible met: \$38.40 / \$78.40 | All groups with 2026 services | CC-INT-003, 5.2   |
| **F2** | A service already paid is paid again under a new claim number                                | 1720 claim sent twice: a further \$175.60 / returned (E30)                  | All groups                    | CC-INT-003, 4     |
| **F3** | 1187 has lost the alternate benefit on composites. The signed amendment does not remove it   | One-surface composite: \$122.60 / \$81.00                                   | 1187                          | Amendment 2       |
| **F4** | 1533 is still on 2026 terms. The amendment was signed Dec. 4, after the Nov. 30 cut-off      | Crown: \$448.72 / \$538.47. Maximum \$1,000 / \$1,200                       | 1533                          | Amendment 1       |
| **F5** | 1040 has lost the alternate benefit for 2026 services too                                    | 2026 composite: \$119.00 / \$78.40                                          | 1040                          | Amendment 3       |
| **F6** | D4341 is \$263.00 in the 2027 schedule; it was issued as \$236.00                            | Scaling at 80%: \$210.40 / \$188.80                                         | All groups                    | Fee Schedule 2027 |
| **F7** | Half cents are not always rounded up                                                         | Crown at 50%: \$448.72 / \$448.73                                           | All groups                    | CC-INT-003, 5.6   |

Examples assume the deductible is met, except F2. The register has a sheet with each fault in full: tests, place in the build, and source. None is in the Defect Log yet.

#### What we should know before Friday

1.  **A new candidate is needed by Friday, 3:00 PM, or the gate should move.** There are 13 days between the gate and go-live, so a later gate is better than correcting payments in January. Mr. Moretti is out until Thursday. If Mr. Sorensen is available, F4 and F6 are configuration only and can start now; F1, F2, F5 and F7 need code. F3 should be done together with F5, because the setting needs an effective date for each group.

2.  **The January groups have been told their benefits will be correct on the first.** On rc2 that is not so for 1533 (187 covered lives) and 1187 (148), and F1 and F2 reach the other groups as well. Ms. Roberts should know.

3.  **2025 claims must be finished in 26.2.** 27.1 returns every 2025 service (E15). The release notes rely on the filing limit, but a claim received by December 31 and not yet processed is still payable. Please ask Systems to clear those before the cut-over.

4.  **The nightly run changes suite and build together.** The 27.1 suite does not run against 26.2. The 26.2 suite stays in place through the last 26.2 night.

#### What changed in the suite

It had 75 tests and now has 133: 73 kept and brought up to date, 60 added, 2 withdrawn (EOB_06 and EOB_07, the remittance CSV). Expected amounts come from the signed plan documents and the issued schedules, not from rc2. They cover 2027 terms for every group, 2026 terms for services still to be paid, the run-out of 1608 to March 31, the July 1 change for 1262, and the new group 1811.

- **Checks that had stopped checking.** The benefit grid ran only the rows of the calendar year; on January 1 it would have run none and passed. The schedule test compared the build with itself. A one-cent tolerance hid F7. All now test what they say.

- **Dates are fixed.** The suite gives the same answer at the gate and on any night after it.

- **Skips.** FRQ_08, COB_04 and EOB_08 are active again, because their defects are closed. FRQ_08 now expects the cleaning to be denied, as Ms. Carroll ruled (DEF-427).

**Where I did not follow Mr. Moretti’s notes.** The rejection tests did need attention: they passed only on the missing NPI, and that hid F2. The composite amounts for 1187, and for 1040 in 2026, were not re-baselined, because the alternate benefit still applies there (F3, F5). BEN_10 had the right seed date; the engine was wrong (F1). I did not use his offer of rc2 results as expected values.

To test the suite itself, I corrected the seven faults in a scratch copy of rc2: it ends with zero. With any one fault put back, it ends with 1. The build you sent is untouched.

#### Open questions for Thursday

- **Ms. Carroll:** Is a cleaning also denied when the scaling of the same day is on another claim? rc2 pays it.

- **Ms. Carroll:** What does the member owe for a cleaning denied as part of scaling? rc2 shows the full \$73.75.

- **Ms. Carroll and Mr. Moretti:** The claim has no field for the quadrant. Once F2 is corrected, a second quadrant of scaling on the same day, sent on another claim, will be returned as a duplicate. Is that intended?

- **Mr. Moretti:** If the primary payment is not a valid amount, rc2 stops with a program error. Should it return S02?

The suite does not test these four, so they do not affect the exit code. The register lists them with two smaller points.

## Test\_Register\_27.1.xlsx

[Open the file](output/Test_Register_27.1.xlsx) · Excel workbook, 26 KB

**Sheet: Register 27.1**

| Test ID | Module | What it checks | Action for 27.1 | What was done | Why | Source (document it rests on) | Benefit year | State | Result on rc2 | rc2 finding | Last reviewed | Reviewed by | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SUB\_01 | test\_submission.py | A complete claim is processed | Updated | Rendering NPI added to every claim the suite builds. Also checks that the reject code list is empty. | Version 3 makes the rendering NPI required. | CC-INT-003 s.2, 3 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_02 | test\_submission.py | No member number - returned, S01 | Updated | Rendering NPI added, so the named field is the only one missing. Must return S01 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_03 | test\_submission.py | No received date - returned, S01 | Updated | Rendering NPI added, so the named field is the only one missing. Must return S01 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_04 | test\_submission.py | No billing NPI - returned, S01 | Updated | Rendering NPI added, so the named field is the only one missing. Must return S01 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_05 | test\_submission.py | Claim without services - returned, S01 | Updated | Rendering NPI added, so the named field is the only one missing. Must return S01 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_06 | test\_submission.py | Date of service not a date - returned, S02 | Updated | Rendering NPI added; date moved to 2027. Must return S02 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_07 | test\_submission.py | Negative charge - returned, S02 | Updated | Rendering NPI added; date moved to 2027. Must return S02 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_08 | test\_submission.py | Procedure code not on file - returned, E40 | Updated | Rendering NPI added to the captured claim. Must return E40 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_09 | test\_submission.py | Crown without a tooth number - returned, E50 | Updated | Rendering NPI added to the captured claim. Must return E50 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.4; Group Benefit Summary 2026, Service categories | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_10 | test\_submission.py | Service dated after the claim was received - returned, E60 | Updated | Rendering NPI added to the captured claim. Must return E60 and nothing else. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. | CC-INT-003 s.4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_11 | test\_submission.py | Same member, code, date and tooth sent again under a new claim number - returned, E30 | Updated | Rendering NPI added to both captured claims. The first must be paid, the second must return E30. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. With the NPI in place it finds a fault in rc2. | CC-INT-003 s.4 (E30) | - | Active | Not passed | F2 | 2026-12-14 |   | Pair taken from a returned submission, May 2026 |
| SUB\_12 | test\_submission.py | Same claim number sent twice, for another service - second one returned, E30 | Updated | The second claim now carries another service, so only the claim number is repeated. Must return E30. | On rc2 the 26.2 version passes on the missing rendering NPI alone, so it proves nothing about this rule. The old version also repeated the service, which is a separate reason. | CC-INT-003 s.4 (E30) | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_13 | test\_submission.py | Same code and date on another tooth is paid | Updated | Moved to 2027; line status checked. | New claim layout. | CC-INT-003 s.4 (E30) | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_14 | test\_submission.py | Same code and tooth on another date is paid | Updated | Moved to 2027; line status checked. | New claim layout. | CC-INT-003 s.4 (E30) | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_15 | test\_submission.py | No rendering NPI - returned, S01 | Added | New test. | New required field, S01. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_16 | test\_submission.py | Billing or rendering NPI with a wrong check digit or length - returned, S02 | Added | New test. | Length and check digit are checked on both NPI fields, S02. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_17 | test\_submission.py | The same NPI in both fields is accepted | Added | New test. | A solo practice may send one number in both fields. | CC-INT-003 s.2 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_18 | test\_submission.py | Charge of 0.00 - returned, S02 | Added | New test. | DEF-420 is fixed in 27.1 and had no test. | CC-INT-003 s.2, 4; DEF-420 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_19 | test\_submission.py | Network other than IN or OUT - returned, S02 | Added | New test. | Values allowed for network, S02. | CC-INT-003 s.2, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_20 | test\_submission.py | A claim that fails a schema edit carries its S codes only, not the claim edits | Added | New test. | Version 3 rule: a schema failure returns S codes only. | CC-INT-003 s.4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_21 | test\_submission.py | A claim with three faults carries all three E codes, ascending | Added | New test. | Version 3 rule: every claim edit that applies is returned, ascending. | CC-INT-003 s.3, 4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_22 | test\_submission.py | Received after the processing date - returned, E61; on the day itself - accepted | Added | New test. | E61 had no test. Boundary day included. | CC-INT-003 s.4 (E61) | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_23 | test\_submission.py | Without as\_of the processing date is the system date | Added | New test. | The suite now fixes the processing date, so the default needs its own test. | CC-INT-003 s.4 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_24 | test\_submission.py | Version 3 field names, amounts as text with two decimals, lines in claim order | Added | New test. | Renamed fields, amounts as text, lines in claim order. | CC-INT-003 s.3 | - | Active | Passed |   | 2026-12-14 |   |   |
| SUB\_25 | test\_submission.py | Cleaning already paid, sent again under a new claim number - returned, E30 | Added | New test. | Duplicate checking was rewritten in 27.1; SUB\_11 covers only services with a tooth number. | CC-INT-003 s.4 (E30); CC-REL-271 s.6 | - | Active | Not passed | F2 | 2026-12-14 |   |   |
| SUB\_26 | test\_submission.py | One bad line returns the whole claim; corrected, it is paid under the same number | Added | New test. | A claim is accepted or returned as a whole; a returned one can be corrected and sent again. | CC-INT-003 s.4 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_01 | test\_benefits.py | 1040: preventive at 100%, no deductible | Updated | Moved to 2027: pays \$73.75 (was \$71.50). Version 3 claim and result fields; amounts compared to the cent. | Services from January 1, 2027 use the 2027 schedule. | Group Benefit Summary 2026; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_02 | test\_benefits.py | 1040: filling, \$50 deductible then 80% | Updated | Moved to 2027: pays \$41.00, member \$60.25 (was \$38.40, \$59.60). Version 3 claim and result fields; amounts compared to the cent. | Services from January 1, 2027 use the 2027 schedule. | Group Benefit Summary 2026; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_03 | test\_benefits.py | 1040: crown, \$50 deductible then 50% | Updated | Moved to 2027: pays \$423.73, member \$473.72 (was \$410.63, \$460.62). Version 3 claim and result fields; amounts compared to the cent. | Services from January 1, 2027 use the 2027 schedule. | Group Benefit Summary 2026; Fee Schedule 2027; CC-INT-003 s.5.6 | 2027 | Active | Not passed | F7 | 2026-12-14 |   |   |
| BEN\_04 | test\_benefits.py | 1040: deductible is not taken again on a later claim in the year | Updated | Moved to 2027: pays \$100.20 (was \$97.20). Version 3 claim and result fields; amounts compared to the cent. | Services from January 1, 2027 use the 2027 schedule. | Group Benefit Summary 2026; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_05 | test\_benefits.py | 1720, 2026 service: \$100 deductible, \$98.00 filling uses most of it and the next line the rest | Updated | Amounts unchanged. Processing date fixed. Version 3 claim and result fields; amounts compared to the cent. | Kept on a 2026 service: those are still paid on the 2026 terms after go-live. From 2027 the deductible is \$50 (BEN\_31). | Group Benefit Summary 2026; Fee Schedule 2026; CC-INT-003 s.5.1 | 2026 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_06 | test\_benefits.py | 1040: \$1,650.00 already paid, \$1,750 maximum, crown pays the last \$100.00 | Updated | Moved to 2027: maximum \$1,750, with \$1,650.00 already paid (was \$1,500, \$1,400.00). Version 3 claim and result fields; amounts compared to the cent. | New maximum for 1040. | 1040 Amendment 3, 2.1; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_07 | test\_benefits.py | 1040: nothing left of the \$1,750 maximum | Updated | Moved to 2027: maximum \$1,750 used up (was \$1,500). Version 3 claim and result fields; amounts compared to the cent. | New maximum for 1040. RUN\_07 covers the 2026 maximum. | 1040 Amendment 3, 2.1 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_08 | test\_benefits.py | 1040, 2026 service: posterior composite paid as amalgam | Updated | Expected amount NOT changed: \$78.40 on the amalgam. Processing date fixed. Version 3 claim and result fields; amounts compared to the cent. | The amendment removes the alternate benefit only for services from January 1, 2027. BEN\_22 tests the new rule. | Group Benefit Summary 2026; Fee Schedule 2026; 1040 Amendment 3, s.1 | 2026 | Active | Not passed | F5 | 2026-12-14 |   | Mr. Moretti's note 3 asks to re-baseline. Not done for 2026 services. |
| BEN\_09 | test\_benefits.py | 1187: two-surface posterior composite paid as amalgam after the \$75 deductible | Updated | Moved to 2027: \$75 deductible, still paid as amalgam: \$40.20, member \$152.05 (was \$57.20, \$129.30). Version 3 claim and result fields; amounts compared to the cent. | Amendment 2 changes the deductible and the filing limit only. The alternate benefit stays in force. | Group Benefit Summary 2026; 1187 Amendment 2, 2.1 and s.3; Fee Schedule 2027 | 2027 | Active | Not passed | F3 | 2026-12-14 |   | Mr. Moretti's note 3 asks to re-baseline to the composite. Not done: no signed document supports it. |
| BEN\_10 | test\_benefits.py | 1262: posterior composite paid as composite | Updated | Service and plan year moved forward together: March 2027, plan year from July 1, 2026. Pays \$122.60 (was \$119.00). Version 3 claim and result fields; amounts compared to the cent. | The 26.2 seed date was right for a March 2026 service. rc2 failed it because it uses the received date (finding F1). RUN\_06 covers that. | Group Benefit Summary 2026; Fee Schedule 2027; CC-INT-003 s.5.2 | 2027 | Active | Passed |   | 2026-12-14 |   | Mr. Moretti's note 3 says the seed date was wrong. It was not. |
| BEN\_11 | test\_benefits.py | 1187: out of network filling at 60%, member owes the rest of the charge | Updated | Moved to 2027, deductible \$75: pays \$60.75, member \$49.25 (was \$58.80, \$51.20). Version 3 claim and result fields; amounts compared to the cent. | Services from January 1, 2027 use the 2027 schedule. | Group Benefit Summary 2026; Fee Schedule 2027; CC-INT-003 s.5.3 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_12 | test\_benefits.py | Molar root canal: basic for 1040, major for 1187 | Updated | Moved to 2027: \$669.40 and \$418.38 (was \$649.88, \$406.18). Version 3 claim and result fields; amounts compared to the cent. | Services from January 1, 2027 use the 2027 schedule. | Group Benefit Summary 2026; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_13 | test\_benefits.py | 1305: scaling and root planing, \$75 deductible then 50% | Updated | Moved to 2027: pays \$80.50 (was \$76.50). Charge raised to \$300.00 so that the schedule governs. Version 3 claim and result fields; amounts compared to the cent. | Scaling stays a major service for 1305. At the old charge a wrong schedule amount could go unseen. | Group Benefit Summary 2026; 1305 Amendment 5, 2.1; Fee Schedule 2027 | 2027 | Active | Not passed | F6 | 2026-12-14 |   |   |
| BEN\_14 | test\_benefits.py | 1305, 2026 service: periodontal maintenance is a major service | Updated | Amount unchanged, \$52.25. Processing date fixed. Version 3 claim and result fields; amounts compared to the cent. | Kept on a 2026 service: those are still paid on the 2026 terms after go-live. BEN\_28 tests the 2027 rule. | Group Benefit Summary 2026; Fee Schedule 2026; CC-INT-003 s.5.1 | 2026 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_15 | test\_benefits.py | 1419, 2026 service: cleaning counts toward the \$2,000 maximum | Updated | Amount unchanged, \$20.00. Processing date fixed. Version 3 claim and result fields; amounts compared to the cent. | Kept on a 2026 service: those are still paid on the 2026 terms after go-live. BEN\_29 and BEN\_30 test the 2027 rule. | Group Benefit Summary 2026; Fee Schedule 2026; CC-INT-003 s.5.1 | 2026 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_16 | test\_benefits.py | 1720, 2026 service: \$100 deductible | Updated | Amount unchanged, \$17.20. Processing date fixed. Version 3 claim and result fields; amounts compared to the cent. | Kept on a 2026 service: those are still paid on the 2026 terms after go-live. BEN\_31 tests the 2027 deductible. | Group Benefit Summary 2026; Fee Schedule 2026; CC-INT-003 s.5.1 | 2026 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_17 | test\_benefits.py | 1040: family of four, all with fillings - the fourth pays no deductible | Updated | Expected result reversed: the fourth member pays no deductible and the plan pays \$81.00. Moved to 2027. Version 3 claim and result fields; amounts compared to the cent. | The 26.2 test was written to match the defect. DEF-398 is fixed in 27.1. | CC-INT-003 s.5.5; DEF-398; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_18 | test\_benefits.py | 1533: crown at 60%, deductible met | Updated | Moved to 2027 at 60%: pays \$538.47 (was 50%, \$435.63). Version 3 claim and result fields; amounts compared to the cent. | Amendment signed December 4. It is not in the release notes. | 1533 Amendment 1, 2.1; Fee Schedule 2027 | 2027 | Active | Not passed | F4 | 2026-12-14 |   |   |
| BEN\_19 | test\_benefits.py | 1533: \$1,100.00 already paid, \$1,200 maximum | Updated | Moved to 2027: maximum \$1,200, with \$1,100.00 already paid (was \$1,000, \$900.00). Version 3 claim and result fields; amounts compared to the cent. | Amendment signed December 4. It is not in the release notes. | 1533 Amendment 1, 2.2; Fee Schedule 2027 | 2027 | Active | Not passed | F4 | 2026-12-14 |   |   |
| BEN\_20 | test\_benefits.py | Charge lower than the schedule: the charge is the allowed amount | Updated | Moved to 2027; amounts unchanged (\$60.00, \$48.00). Version 3 claim and result fields; amounts compared to the cent. | Version 3 layout. | CC-INT-003 s.5.3 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_21 | test\_benefits.py | Claim totals are the sum of the lines | Updated | Moved to 2027: \$114.75 paid, \$60.25 member. Allowed and deductible totals added. Version 3 claim and result fields; amounts compared to the cent. | Services from January 1, 2027 use the 2027 schedule. | CC-INT-003 s.3; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_22 | test\_benefits.py | 1040: posterior composite paid as composite from January 1, 2027 | Added | New test. | Alternate benefit ends for 1040 on January 1, 2027. | 1040 Amendment 3, 2.2; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_23 | test\_benefits.py | 1187: \$75 deductible from January 1, 2027 | Added | New test. | Deductible rises to \$75. | 1187 Amendment 2, 2.1; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_24 | test\_benefits.py | 1187: family limit is three deductibles of \$75 | Added | New test. | Family limit stays at three deductibles, now of \$75. | 1187 Amendment 2, 2.1; CC-INT-003 s.5.5 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_25 | test\_benefits.py | 1262: root canal is still a basic service on June 30, 2027 | Added | New test. | The change waits for the plan year that begins July 1, 2027. | 1262 Amendment 4, s.1 and 2.2; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_26 | test\_benefits.py | 1262: root canal is a major service from July 1, 2027 | Added | New test. | First day of the new rule. | 1262 Amendment 4, s.1 and 2.2; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_27 | test\_benefits.py | 1262: maximum \$1,250 to June 30, 2027 and \$1,500 from July 1 | Added | New test. | New maximum from July 1, 2027, old one until then. | 1262 Amendment 4, s.1 and 2.1 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_28 | test\_benefits.py | 1305: periodontal maintenance at 100% with no deductible from January 1, 2027 | Added | New test. | D4910 becomes preventive: 100%, no deductible. | 1305 Amendment 5, 2.1; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_29 | test\_benefits.py | 1419: cleaning is paid in full although the \$2,000 maximum is used up | Added | New test. | Preventive is no longer subject to the maximum. | 1419 Amendment 2, 2.1; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_30 | test\_benefits.py | 1419: cleaning does not reduce what is left of the maximum, which is still \$2,000 | Added | New test. | Preventive no longer reduces the maximum, which stays at \$2,000. | 1419 Amendment 2, 2.1; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_31 | test\_benefits.py | 1720: \$50 deductible from January 1, 2027 | Added | New test. | Deductible falls to \$50. | 1720 Amendment 6, 2.1; Fee Schedule 2027 | 2027 | Active | Passed |   | 2026-12-14 |   |   |
| BEN\_32 | test\_benefits.py | 1533: crown at 60% out of network too | Added | New test. | The 60% applies in and out of network. | 1533 Amendment 1, 2.1; Fee Schedule 2027 | 2027 | Active | Not passed | F4 | 2026-12-14 |   |   |
| BEN\_33 | test\_benefits.py | 1811: \$50 deductible on basic and major services, none on preventive | Added | New test. | New group. | 1811 Schedule of Benefits; Fee Schedule 2027 | 2027 | Active | Not passed | F7 | 2026-12-14 |   |   |

… (76 more rows in the original file)

**Sheet: rc2 findings**

| Finding | Summary | What the document says | What rc2 does | Example | Who is affected | Tests that show it | Where in rc2 | Source | Defect number |
|---|---|---|---|---|---|---|---|---|---|
| F1 | Accumulators use the received date | Deductible, maximum and plan-year counts belong to the plan year of the date of service, whatever the received date. | Takes the plan year of the received date for the deductible and the maximum. (Frequency counts are right.) | 1040 filling of 12/18/2026 received 1/20/2027, 2026 deductible met: pays \$38.40, should pay \$78.40. 1040 cleaning of 12/18/2026 with the 2026 maximum used up: pays \$71.50, should pay nothing. The amounts are also booked to 2027. | Every group with a January plan year, on every 2026 service received from January 1. Group 1262 on services before July 1 received after it. | RUN\_02, RUN\_03, RUN\_04, RUN\_06, RUN\_07, RUN\_11 | engine.py, \_line(): period is set from received | CC-INT-003 s.5.2 |   |
| F2 | A service already paid is paid again | A line that repeats a service already paid (same member, code, date, tooth) is returned with E30. | Checks the claim number only. | 1720 claim 26-0511-0060 sent again as 26-0608-0112: the second claim is paid a further \$175.60. | All groups. | SUB\_11, SUB\_25 | edits.py, claim\_edits(): no check against services paid | CC-INT-003 s.4 (E30) |   |
| F3 | 1187: alternate benefit switched off without a document | Amendment 2 changes the deductible and the filing limit. Every other provision remains, so posterior composites are paid as amalgam. | Pays composites as composites, for 2026 and 2027 services. The release notes list the change. The renewal log shows it was quoted October 22 and expected, but it is not in the amendment signed November 13. | D2391 in 2027, deductible met: pays \$122.60, should pay \$81.00. D2392: pays \$153.80, should pay \$100.20. | 1187 (148 covered lives). | BEN\_09, BEN\_37, GRD\_01 (10 rows) | groups.json, 1187, alternate\_benefit\_composites | 1187 Amendment 2, 2.1, 2.2 and s.3; Group Benefit Summary 2026, Terms 2026 and Renewal log |   |
| F4 | 1533: Amendment 1 not loaded | From January 1, 2027 major services are paid at 60%, in and out of network, and the maximum is \$1,200. | Stays on the 2026 terms, 50% and \$1,000. The amendment came back December 4; the release was loaded from changes received through November 30. | Crown D2740 in 2027, deductible met: pays \$448.72, should pay \$538.47. With \$1,100.00 already paid: pays nothing, should pay \$100.00. | 1533 (187 covered lives). | BEN\_18, BEN\_19, BEN\_32, GRD\_01 (16 rows) | groups.json, 1533: no 2027 version | 1533 Amendment 1, 2.1 and 2.2 |   |
| F5 | 1040: alternate benefit also gone for 2026 services | The alternate benefit ends for services from January 1, 2027. Earlier services are paid on the old terms, whenever received. | The setting is now held once for each group, without a date, so it is off for 2026 services too. | D2391 of 12/18/2026, deductible met: pays \$119.00, should pay \$78.40. | 1040 (212 covered lives), 2026 services. Correcting F3 does not correct this one; the setting needs a date. | BEN\_08, RUN\_08, GRD\_01 (2 rows) | groups.json and engine.py: one setting for each group | 1040 Amendment 3, s.1 and 2.2; CC-INT-003 s.5.1; CC-REL-271 s.6 |   |
| F6 | D4341 wrong in the 2027 schedule | \$236.00 | \$263.00 (digits exchanged). The other 43 amounts of 2027 and all 44 of 2026 are right. | Scaling in 2027 charged at \$300.00, 80% group, deductible met: pays \$210.40, should pay \$188.80. | All groups on 2027 services, wherever the charge is above \$236.00. | BEN\_13, GRD\_02, GRD\_01 (18 rows) | fees\_2027.csv, D4341 | Fee Schedule 2027 |   |
| F7 | Half cents are not always rounded up | Nearest cent, a half cent going up. | Rounds a half cent to the even cent, so about half of them go down. | Crown D2740 in 2027 at 50%: \$448.725 is paid as \$448.72, should be \$448.73. | All groups. One cent on a line. Mostly 50% services. The old tolerance of one cent hid it. | BEN\_03, BEN\_33, BEN\_36, GRD\_01 (62 rows) | money.py, round\_cents(): no rounding rule given | CC-INT-003 s.5.6 |   |
| Row counts are the grid rows that fail with that fault alone. Together 106 of the 539 rows fail on rc2; some rows fail for two reasons. |   |   |   |   |   |   |   |   |   |
| Defect number is blank: these are not yet in the Defect Log. |   |   |   |   |   |   |   |   |   |

**Sheet: Open points**

| No. | Point | What rc2 does today | Why it is open | For | In the suite? |
|---|---|---|---|---|---|
| 1 | Cleaning sent on a separate claim for the day of scaling | Pays it (\$73.75). It is denied with B02 only when both are on one claim. | DEF-427 says a cleaning on that day "is not paid separately". It was raised on a single claim, and does not say whether the rule reaches across claims. | Ms. Carroll | No. FRQ\_08 covers one claim. |
| 2 | What the member owes for a cleaning denied with B02 | In network, shows the member owing the full \$73.75. | If the cleaning is part of the scaling, the member may owe nothing. No document says. | Ms. Carroll | No. FRQ\_08 checks the denial and the plan payment only. |
| 3 | Two quadrants of D4341 on one day | Pays both. | The claim has no field for the quadrant. Once F2 is corrected, a second quadrant sent on another claim will be returned as a duplicate (E30), which is what section 4 says. | Ms. Carroll, Mr. Moretti | No. |
| 4 | primary\_paid that is not a valid amount | Text: the engine stops with a program error and returns no result. Negative amount: accepted, and added to what the member owes. | Section 4 gives S02 for an amount that is not valid, but section 2 sets no limits for this field. | Mr. Moretti | No. Add a test when the rule is confirmed. |
| 5 | Not eligible and also late | Returns E10 only, even when the claim was also filed late or after the run-out. | Section 4 says every code that applies is returned. It may be meant that no filing limit applies where there is no coverage. | Mr. Moretti | No. ELG\_17 and ELG\_18 ask for E10 and allow others. |
| 6 | 2025 services after the cut-over | Returns them with E15, including a claim received in time by December 31, 2026. | The release notes rely on the filing limit, which runs from the received date. A claim received in December and processed in January is still payable. | Ms. Munoz, Systems | ELG\_20 checks E15 as the release notes describe it. |
