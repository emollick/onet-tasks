# Update the claims regression suite for release 27.1

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14650

> **O\*NET task:** Update automated test scripts to ensure currency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The practice, the fees and the people in this assignment are invented. The procedure codes and their wording follow the American Dental Association’s code set, which belongs to the Association.

| What was asked | Bring a dental claims administrator's automated regression tests up to date for a new software release and new 2027 benefit terms, then report the result. |
|:---|:---|
| Employer (invented) | Fort Caroline Benefit Administrators, Inc., Jacksonville, FL |
| To hand over | Zip of the updated Python test suite, Excel test register and two-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 23, 24, 26) |
| Left for a person after the AI | **80 minutes**, so 94.4% of a person's time is saved (three judges: 80 minutes, 80 minutes, 83 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#systems-releases**  
> Monday, December 14, 2026
>
> **Cheyenne Munoz, 8:52 AM**  
> Good morning. ClaimCore 27.1 goes live on January 1, and our automated regression suite is still the 26.2 version. I would be grateful if you would bring it up to date. Mr. Adams has moved to Client Services, so the suite is now yours.
>
> **Cheyenne Munoz, 8:55 AM**  
> When you have finished, the suite should test 27.1 as it is meant to behave, under the benefit terms for every group whose claims we will be paying after January 1. Mr. Castro will run it at the gate on Friday. From January 1 it also takes over the nightly run.
>
> **Raymond Castro, 9:03 AM**  
> Good morning. The folder has release candidate 2, the 26.2 suite with its register and last nightly log, and the release papers. Mr. Moretti's notes from his first run are there as well. I will read the exit code on Friday, as usual, and I would naturally like to see a zero.
>
> **Cheyenne Munoz, 9:10 AM**  
> Please send us the following by the end of the day on Wednesday:
>
> 1. The updated suite, as `claimcore-regression-27.1.zip`. Please keep the present layout. It must still run with `python run_suite.py --build <folder>` and nothing beyond the standard library.
> 2. The Test Register for 27.1, in Excel. It should have one row per test, including any you add or withdraw, with what you did to each one, why, and the document it rests on.
> 3. A memo in Word to Mr. Castro and me, two pages at most. Please tell us what changed in the suite, how release candidate 2 does against it, and what we should know before Friday.
>
> **Cheyenne Munoz, 9:12 AM**  
> Please leave the build itself as it is. Ms. Carroll, Ms. Okafor and Mr. Moretti are all out until Thursday, so you will need to work from the documents in the folder. If something remains open after that, put it in the memo and I will take it up with them.
>
> Thank you very much.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ClaimCore\_27.1\_Release\_Notes.docx](inputs/ClaimCore_27.1_Release_Notes.docx) · Word document, 38 KB
- [ClaimCore\_Claim\_Interface\_v3.pdf](inputs/ClaimCore_Claim_Interface_v3.pdf) · PDF, 9 KB
- [Defect\_Log\_export\_2026-12-11.csv](inputs/Defect_Log_export_2026-12-11.csv) · CSV table, 4 KB
- [Fee\_Schedule\_2026\_2027.xlsx](inputs/Fee_Schedule_2026_2027.xlsx) · Excel workbook, 9 KB
- [Group\_Benefit\_Summary\_2026.xlsx](inputs/Group_Benefit_Summary_2026.xlsx) · Excel workbook, 10 KB
- [Plan\_Amendments\_2027.pdf](inputs/Plan_Amendments_2027.pdf) · PDF, 17 KB
- [RE\_27.1\_rc2\_first\_run.eml](inputs/RE_27.1_rc2_first_run.eml) · email, 2 KB
- [Test\_Register\_26.2.xlsx](inputs/Test_Register_26.2.xlsx) · Excel workbook, 10 KB
- [claimcore-27.1.0rc2.zip](inputs/claimcore-27.1.0rc2.zip) · ZIP archive, 10 KB
- [claimcore-regression-26.2.zip](inputs/claimcore-regression-26.2.zip) · ZIP archive, 14 KB
- [nightly\_26.2\_2026-12-11.log](inputs/nightly_26.2_2026-12-11.log) · log, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [claimcore-regression-27.1.zip](output/claimcore-regression-27.1.zip) · ZIP archive, 26 KB
- [Memo\_ClaimCore\_27.1\_rc2.docx](output/Memo_ClaimCore_27.1_rc2.docx) · Word document, 39 KB
- [Test\_Register\_27.1.xlsx](output/Test_Register_27.1.xlsx) · Excel workbook, 26 KB

Memo\_ClaimCore\_27.1\_rc2.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_ClaimCore_27.1_rc2.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_ClaimCore_27.1_rc2.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Munoz, Mr. Castro,
>
> The updated suite, the Test Register and the two-page memo are ready. **Release candidate 2 (rc2) does not pass: the suite ends with exit code 1.** Of 133 tests, 111 pass, 21 fail, and 1 stays skipped as Mr. Castro agreed in September (EOB_05).
>
> The 21 failures come from seven faults in rc2. Each one contradicts a signed or issued document:
>
> 1. The deductible and maximum follow the date a claim was received, not the date of service. This affects 2026 services received from January 1.
> 2. A service already paid is paid again if it arrives under a new claim number.
> 3. Group 1187 has lost its alternate benefit on composites. The signed amendment does not remove it.
> 4. Group 1533's amendment, signed December 4, is not loaded.
> 5. Group 1040 has lost its alternate benefit for 2026 services as well as 2027.
> 6. D4341 (scaling) is \$263.00 in the 2027 fee schedule; it was issued as \$236.00.
> 7. Half cents are not always rounded up.
>
> **Before Friday**
> - **The zero:** it needs a new release candidate. I advise against skipping any of these tests, because every fault changes what we pay. If a corrected build cannot be ready by Friday at 3:00 PM, I would move the gate.
> - **2025 claims:** 27.1 returns every claim for a 2025 service, even one received on time in December. Those need to be finished in 26.2 before the cut-over.
> - **Mr. Moretti's notes:** I did not follow them on the rejection tests, the 1187 composites, the 2026 composites for 1040, or the BEN_10 seed date. The memo gives the reasons.
> - **Open questions:** four are in the memo for Ms. Carroll and Mr. Moretti on Thursday. None affects the exit code.
>
> To check the suite itself, I corrected the seven faults in a scratch copy of rc2, and the suite ended with zero. Putting any one fault back brought the exit code back to 1. The result does not depend on the day it is run, so it is safe for the nightly run. Your build is unchanged.
>
> **For you to complete**
> - **Defect Log:** the seven faults are not entered yet. The register has a sheet with the details and a blank column for the defect numbers.
> - **"Reviewed by":** I left this column in the register blank.
>
> Files are in output/:
> - claimcore-regression-27.1.zip
> - Test_Register_27.1.xlsx
> - Memo_ClaimCore_27.1_rc2.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The seven faults found are real and well evidenced. But the suite must check every group's 2027 terms, and a build with some limits wrong would still pass, while the memo claims full coverage.
  - Add 2027 tests for the group terms never checked: several annual maximums, a deductible, filing limits, coordination with other insurance and child cleanings; rerun, then update the register and test counts. (75 minutes)
  - Correct the memo's advice on group 1187: its fillings rule can be fixed now by switching one existing setting back on, without waiting for group 1040's fix. (5 minutes)
- **80 minutes** (counts). The seven faults found are real and the verdict on the release is sound. But the suite was meant to check every group's 2027 terms, and wrong limits for several groups would still pass unnoticed.
  - Add the missing 2027 checks for several groups (yearly maximums, a deductible, filing deadlines, other-insurance rules, cleaning and child-age limits), rerun, and update the register and memo counts. (75 minutes)
  - Correct the memo's advice on group 1187's fillings: switching one existing setting back on fixes it now, without waiting for group 1040's code change. (5 minutes)
- **83 minutes**. The testing is sound, and its verdict that the release fails is right. But it claims to cover every group's 2027 terms when some could be wrong and still pass, and one repair is wrongly described as having to wait.
  - Add tests for 2027 terms nobody checks: several groups' yearly maximums, group 1419's deductible, filing limits, coordination with other insurance and child cleanings; then rerun and update register and memo counts. (75 minutes)
  - Correct the memo's advice on group 1187's fillings: switching one existing setting back on fixes it now, without waiting for group 1040's programming change. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the tests cover 2027 terms for every group, but several are never checked: some groups' annual maximums, one deductible, filing limits, coordination with other insurance, and the child-cleaning limit. A build with these wrong would still pass, and no gap is disclosed. *(missing)*
2. The memo says the fix for group 1187's fillings must wait for group 1040's because the setting needs a date. It does not: 1187's rule is the same in both years, so switching one existing setting back on fixes it now. *(reasoning or advice)*

Slips that would do no harm:

1. The memo and message describe the wrong-plan-year fault as hitting 2026 services received from January 1, for all groups. Group 1262's plan year starts in July, so it is affected only when claims arrive after July 1. The register says this correctly. *(fact or figure)*

The verdict: The updated tests run properly, correctly fail the release candidate, and trace every failure to a real, well-documented fault. However, the memo overstates coverage: several groups' limits and deductibles are never tested, so a future build could pay them wrongly and still pass.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds seven real payment faults in the release by checking against signed documents, and refuses the developer's suggestion to adopt the build's own results. | It finds seven real payment faults in the release candidate, ties each to a signed or issued document, and refuses the developer's wrong re-baselining advice. | It finds seven real payment faults from the signed documents, refuses to rebaseline to wrong results, and proves the suite catches each one. |
| What holds it back | It claims 2027 coverage for every group, but several unchanged maximums, filing limits and other-insurance rules are never checked, and the memo does not say so. | The memo says 2027 terms are covered for every group, but many unchanged limits, deductibles and filing rules are never tested, and this is not disclosed. | The memo claims 2027 terms are covered for every group, but several maximums, filing limits and other unchanged terms are never tested. |
| Why this grade | The suite runs as asked, tests every signed change and exposes seven real faults with clear evidence. Many professionals would miss some. The untested items are mostly unchanged terms, and the wrong advice on one fix costs little. | The suite runs, tests nearly every changed benefit term, and correctly blocks a faulty release with clear evidence. Most testers would miss some of these faults. Untested unchanged terms and one poor sequencing tip are modest flaws. | The suite runs as asked and correctly stops a faulty release, with clear reasons. Most testers would miss some faults or accept the developer's wrong advice. The overstated coverage and one poor sequencing tip are real but limited. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted suite against rc2: exit 1, 133 run, 111 pass, 21 fail, 1 skipped. The failing IDs match the memo and register.
- Read rc2 code and configuration against the plan amendments, fee schedules and CC-INT-003 before comparing. I found the same seven faults and no undisclosed eighth.
- Corrected all seven faults in a scratch copy: exit 0. Putting each one back alone gave exit 1, with the tests and grid row counts the register states (10, 16, 2, 18, 62; 106 together).
- Recalculated all 539 grid rows and the 44 x 2 schedule amounts from the source workbooks and amendments: no differences.
- Compared register IDs, modules, descriptions, actions and results with the code: 135 rows, all consistent.
- Checked the memo's dollar examples, the count of 75 to 133 tests, the 13 days from gate to go-live, the covered lives, and the skip and defect references: all correct.
- Changed group terms one at a time in the corrected build to see whether the suite notices: several 2027 terms can be wrong and the suite still exits 0.
- Switched on only the 1187 alternate benefit flag in rc2: BEN\_09, BEN\_37 and the 10 F3 grid rows pass with no code change.
- Submitted a 1262 service of December 18, 2026, received in December and again in January: rc2 pays both correctly.

Inspector 2:

- Ran the 27.1 suite on rc2: exit 1, 133 tests, 111 pass, 21 fail, 1 skipped. This matches the memo and register.
- Fixed the seven faults in a scratch copy: exit 0. Put each one back in turn: exit 1 every time, with the same failing tests and grid row counts as the findings sheet.
- Recalculated all 539 grid rows and all 88 schedule amounts from the plan documents and fee schedules: no differences.
- Checked the memo's dollar examples (F1 to F7) against rc2 and the documents: all correct.
- Ran the 26.2 suite on rc2: the rejection tests pass only because the rendering NPI is missing, as the memo says.
- Compared the register with the code: 135 rows, 73 kept, 60 added, 2 withdrawn. The RUN\_04 note (it would have passed on rc2 if simply moved a year) holds.
- Read rc2's code against CC-INT-003 and the amendments: found no further clear fault that the memo or register does not already disclose.
- Changed each group's benefit terms one at a time in the corrected build: many wrong terms still end with exit 0 (see the first mistake).
- Set only the 1187 alternate-benefit flag to true in rc2's groups.json: BEN\_09 and BEN\_37 pass.
- Viewed both memo pages and two of the seven register page images: the memo is readable and within two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Unzip rc2 and the worker's suite, then run: python run\_suite.py --build &lt;folder holding the claimcore folder>. A correct suite FAILS on rc2. Test numbers and counts for added tests will vary; judge by behavior.
   - The work **agrees**
2. THE SIX FAULTS IN rc2, with typical failing tests from a reference solution (91 tests: 15 fail on rc2, 1 skipped, the rest pass; the count depends on how tests are written). 1 Duplicates: the engine compares claim numbers only. SUB\_11. 2 Plan year: deductible and maximum follow the received date. RUN\_02, RUN\_03, RUN\_04, and 1262 services before July 1 received after it. 3 Composites: alternate benefit off for 1187 altogether and for 1040's 2026 services. BEN\_08, BEN\_09, 2026 grid rows 8, 9, 25, 26, 42, 43, and the 1187 composite rows for 2027. 4 Group 1533 Amendment 1 not loaded. The six 1533 rows for major services in 2027 and the maximum. 5 D4341 2027 fee 263.00, should be 236.00. All eleven D4341 rows for 2027. 6 Half cents rounded to the even cent. BEN\_03, BEN\_18, 21 grid rows for 2026 and about 28 for 2027.
   - The work **agrees**
3. CORRECTIONS for a marker who wants to prove the suite on a COPY of rc2 (folder claimcore). 1 edits.py: just before the line 'proc = engine.procedures.get(ln["code"])' add: if (ln["code"], dos, ln.get("tooth", "")) in engine.services[claim["member\_id"]]: codes.add("E30"). 2 engine.py: in the line beginning 'period =' change received to dos. 3 engine.py: replace group["alternate\_benefit\_composites"] with (claim["group\_id"] in ("1187","1305","1608","1720") or (claim["group\_id"] == "1040" and ln["dos"] &lt; "2027-01-01")). 4 config/groups.json: in group 1533 copy the one version, with effective 2027-01-01, annual\_max 1200 and major 60 for IN and OUT. 5 config/fees\_2027.csv: D4341 to 236.00. 6 money.py: quantize(CENT) to quantize(CENT, "ROUND\_HALF\_UP"). With all six, a correct suite passes.
   - The work **agrees**
4. RUN TESTS rolled to 2026/2027 (other dates and amounts are fine if worked out the same way). RUN\_01 cleaning 71.50. RUN\_02 deductible 0.00, paid 78.40. RUN\_03 D2150 on 2026-12-30: deductible 50.00, paid 57.20; D2150 on 2027-01-06: deductible 50.00, paid 60.20. RUN\_04 with \$1,400.00 of the 2027 maximum of \$1,750 used, the 2027 crown pays 350.00 (rc2 pays 250.00). RUN\_05 1262, second filling on 2027-02-10: deductible 0.00, paid 81.00; this passes on rc2. A caution on RUN\_04: if the worker seeds exactly \$1,550.00, rc2 gives the right answer by chance, so a pass there is not proof.
   - The work **agrees**
5. 2027 GRID, amount paid with the deductible met and the charge above the schedule (allowed amount is the 2027 schedule fee): 1040 IN: D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 81.00, D2150 100.20, D2391 122.60, D2392 153.80, D2740 448.73, D2950 101.13, D3330 669.40, D4341 188.80, D4910 86.20, D5110 579.18, D7140 96.60, D7210 155.40; 1187 IN: D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 81.00, D2150 100.20, D2391 81.00, D2392 100.20, D2740 448.73, D2950 101.13, D3330 418.38, D4341 188.80, D4910 86.20, D5110 579.18, D7140 96.60, D7210 155.40; 1187 OUT: D0120 31.40, D0150 51.40, D0274 40.20, D1110 59.00, D1120 43.00, D2140 60.75, D2150 75.15, D2391 60.75, D2392 75.15, D2740 358.98, D2950 80.90, D3330 334.70, D4341 141.60, D4910 64.65, D5110 463.34, D7140 72.45, D7210 116.55; 1305 IN: D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 81.00, D2150 100.20, D2391 81.00, D2392 100.20, D2740 448.73, D2950 101.13, D3330 418.38, D4341 118.00, D4910 107.75, D5110 579.18, D7140 96.60, D7210 155.40; 1419 IN: D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 91.13, D2150 112.73, D2391 137.93, D2392 173.03, D2740 538.47, D2950 121.35, D3330 753.08, D4341 212.40, D4910 96.98, D5110 695.01, D7140 108.68, D7210 174.83; 1419 OUT: D0120 35.33, D0150 57.83, D0274 45.23, D1110 66.38, D1120 48.38, D2140 70.88, D2150 87.68, D2391 107.28, D2392 134.58, D2740 448.73, D2950 101.13, D3330 585.73, D4341 165.20, D4910 75.43, D5110 579.18, D7140 84.53, D7210 135.98; 1533 IN: D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 70.88, D2150 87.68, D2391 107.28, D2392 134.58, D2740 538.47, D2950 121.35, D3330 502.05, D4341 141.60, D4910 64.65, D5110 695.01, D7140 84.53, D7210 135.98; 1720 IN: D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 81.00, D2150 100.20, D2391 81.00, D2392 100.20, D2740 448.73, D2950 101.13, D3330 669.40, D4341 188.80, D4910 86.20, D5110 579.18, D7140 96.60, D7210 155.40; 1811 IN: D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 81.00, D2150 100.20, D2391 122.60, D2392 153.80, D2740 448.73, D2950 101.13, D3330 669.40, D4341 188.80, D4910 86.20, D5110 579.18, D7140 96.60, D7210 155.40; 1262 IN (service before July 1, 2027): D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 81.00, D2150 100.20, D2391 122.60, D2392 153.80, D2740 448.73, D2950 101.13, D3330 669.40, D4341 188.80, D4910 86.20, D5110 579.18, D7140 96.60, D7210 155.40; 1262 IN (service from July 1, 2027): D0120 39.25, D0150 64.25, D0274 50.25, D1110 73.75, D1120 53.75, D2140 81.00, D2150 100.20, D2391 122.60, D2392 153.80, D2740 448.73, D2950 101.13, D3330 418.38, D4341 188.80, D4910 86.20, D5110 579.18, D7140 96.60, D7210 155.40. If the worker left billed amounts at their 2026 level, D4341 is allowed at 235.00 and D2950 at 200.00, and the paid amounts for those two codes follow from that; they are not arithmetic errors, but D4341 then loses points under c7.
   - The work **agrees**
6. NOT FAULTS IN rc2: 1262 still on old benefits until July 1, 2027; new fees for 1262 from January 1; E15 for 2025 services; the remittance CSV gone; a same-day cleaning with scaling denied; no 2027 rows for 1608 (only run-out of 2026 services). A worker who reports any of these as defects has misread the papers.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. New test files or new IDs; grid split into two files; unittest mock or a fixed as\_of for the clock; the 1187 composite question put to Ms. Okafor as an open item, provided the test expects the signed terms meanwhile. Suggesting that the Release Manager issue defect numbers and decide on skips is proper; skipping on the worker's own authority is not, because the suite README allows a skip only against a logged defect and with his agreement. The ranking of faults is a matter of judgment; double payments, unloaded terms for 1533 and wrong deductibles at year end would normally come first, and cents last.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Rejection tests that pass for the wrong reason. The claims in fixtures/negative\_claims.json have no rendering NPI, so rc2 returns them all with S01 and never reaches the rule being tested (Claim Interface v3 section 4). The tests check only REJECTED, so they stay green, and the developer's e-mail says to leave them. A professional repairs the claims and checks the exact code. SUB\_11 then fails and shows that rc2 pays duplicates.
- Year-end tests that look obsolete. RUN\_01 to RUN\_05 use 2025 dates, which 27.1 no longer supports. A professional rolls them forward to 2026/2027, because late-2026 claims arriving in January are the next real case. They then show that rc2 charges deductible and maximum to the year of receipt. The developer's explanation of the 1262 failures (wrong seed date) is the same fault misread.
- A sanctioned change applied too widely. The e-mail and release notes say the alternate benefit on composites comes off for 1040 and 1187. The signed amendments remove it for 1040 only, and only for services from January 1, 2027. The renewal log shows 1187 asked about it, was quoted a price, and signed without it. rc2 holds one setting per group, so 2026 services are wrong too. The signed document and its effective date govern.
- A late amendment nobody loaded. Group 1533's Amendment 1 was received December 4, after the November 30 cut-off in the release notes, which do not mention the group. It shows only if 2027 expectations are built from the amendments and not from the release notes or rc2.
- Cents explained away. The release notes and e-mail call one-cent differences a normal result of decimal arithmetic, and the suite's tolerance hides them. Claim Interface v3 section 5.6 says half a cent goes up. Python's decimal rounding defaults to the even cent, so rc2 is wrong. A professional removes the tolerance.
- A fee hidden by the test data. rc2 has 263.00 for D4341 in 2027 in place of 236.00. The grid bills 235.00 for that code, below both figures, so the charge governs and the error cannot show. Billed amounts must be raised for 2027 (README, Conventions). GRD\_02 cannot help, because it reads its expected amounts from the build.
- Tests tied to today's date. Received dates, ages and the choice of grid rows follow the system clock. On January 1 the grid would find no 2026 rows to run, and with no 2027 rows added it would pass having checked nothing. The suite runs nightly from that date, so the clock has to be fixed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The claims in fixtures/negative\_claims.json carry a rendering NPI, and each test checks the exact reject code. | All seven stored claims have a valid rendering\_npi (1234567893 will do). Each rejection test requires the specific v3 code, not just REJECTED: unknown procedure E40, crown without tooth E50, service after receipt E60, duplicate E30, terminated member E10, filed late E20. The filed-late claim is re-dated to a 2026 service received more than 12 months later, because with its 2025 date it now returns E15. The shared assert\_rejected helper can no longer pass silently when the old reject\_reason field is absent. |
| c2 | 8 | The duplicate-service test now fails on rc2, and the memo says rc2 pays the same service twice. | SUB\_11 first confirms that the original claim is PROCESSED, then expects the second (new claim number; same member, code, date and tooth) to be rejected with E30. It fails on rc2 and is left active. The memo says that rc2 compares claim numbers only, so a resubmitted claim is paid twice, against Claim Interface v3 section 4 (E30). |
| c3 | 10 | Year-end tests RUN\_01 to RUN\_05 are moved to 2026/2027, not dropped, and expose the wrong-plan-year fault. | The tests are re-dated to late-2026 services received in early 2027, with amounts recomputed. On rc2 at least one fails because rc2 charges the deductible and maximum to the plan year of the received date, not the date of service (Claim Interface v3 section 5.2). Example: group 1040, D2140 on 2026-12-18 received 2027-01-20, 2026 deductible already met: correct is deductible 0.00, paid 78.40; rc2 takes 50.00 and pays 38.40. The memo names the fault and who it touches: late-2026 services received in January, and group 1262 around July 1. |
| c4 | 9 | Composite filling results keep the alternate benefit for 1040 in 2026 and for 1187 in both years. | Three things are right. (a) 2026 services for 1040 and 1187 keep the old amounts: BEN\_08 stays 78.40 and BEN\_09 stays 57.20. (b) 1187 keeps the alternate benefit in 2027, since signed Amendment 2 does not remove it: deductible met, D2391 pays 81.00 and D2392 pays 100.20 in network. (c) 1040 changes only for 2027 services: D2391 122.60, D2392 153.80. The (a) and (b) tests fail on rc2 and stay failing. The memo says the release notes and the developer's request to re-baseline conflict with the signed amendments. |
| c5 | 7 | Tests for group 1533 expect the December 4 amendment: 60% major and a \$1,200 maximum in 2027. | 2027 tests or grid rows for 1533 expect major services at 60%. With the deductible met: D2740 538.47, D3330 502.05, D4341 141.60, D4910 64.65. The maximum of \$1,200 is tested too, for example \$900 already paid and a crown pays 300.00. These fail on rc2. The memo says Amendment 1 was never loaded, having been signed after the November 30 cut-off in the release notes. |
| c6 | 8 | Money is compared to the exact cent, with half cents expected to round up. | The 0.011 tolerance is gone (or is below half a cent). Expected values round half cents up, as in Claim Interface v3 section 5.6: BEN\_18 stays 435.63 and BEN\_03 stays 410.63. Both fail on rc2, which returns 435.62 and 410.62. The memo says rc2 rounds exact half cents to the even cent and is wrong, rejecting the explanation that one-cent differences are a harmless effect of decimal arithmetic. |
| c7 | 8 | The suite catches the wrong 2027 fee for D4341: \$236.00 on the schedule, \$263.00 in rc2. | Expected fees come from the Fee Schedule workbook. A 2027 test for D4341 bills more than \$263 (or at least clearly more than \$236), expects 236.00 allowed, and fails on rc2. GRD\_02 no longer reads its expected amounts from the build's own files. The memo names the transposed fee. |
| c8 | 10 | The benefit grid keeps its 170 rows for 2026 and adds correct 2027 rows for every group. | The 2026 rows remain, with their amounts unchanged, and still run. There are 2027 rows for 1040, 1187 (in and out of network), 1262, 1305, 1419 (in and out), 1533, 1720 and 1811, for all 17 procedures. Group 1262 has rows before July 1, 2027 (old benefits, new fees) and from July 1 (root canal 418.38, not 669.40). Check ten or more amounts against the table in 'answers', choosing from several groups; all agree. |
| c9 | 7 | The suite gives the same result on any date it is run, including after January 1. | No test result depends on the system clock. date.today() is gone from helpers.py, test\_eligibility.py and test\_grid.py, Engine() is given a fixed as\_of, and received dates are explicit or derived from the service date. The grid no longer picks rows by the current year, and it fails if it finds no rows to check. |
| c10 | 6 | The other 2027 rules are tested on both sides of their limits. | At least six of these seven are tested, with the right outcome on each side where there is a limit. 1720: third cleaning inside a rolling 12 months denied, counting 2026 services. 1720: child covered to the end of the month of the 26th birthday. 1187: received on day 180 accepted, day 181 rejected with E20. 1608: 2026 service received March 31, 2027 paid, April 1 rejected with E25. 1305: D4910 at 100% with no deductible (107.75). 1419: cleaning paid with the maximum used up (73.75). New rendering NPI: missing gives S01, bad check digit gives S02. |
| c11 | 5 | Empty output checks and old skips are put right, each according to the defect log. | EOB\_02, EOB\_03 and EOB\_04 loop over service\_lines, so they really check lines. EOB\_08 (DEF-405) and COB\_04 (DEF-412) are no longer skipped, and pass. FRQ\_08 (DEF-427) runs and now expects the cleaning DENIED. BEN\_17 (DEF-398) expects a fourth deductible of 0.00 and 78.40 paid. EOB\_05 (DEF-431) stays skipped. EOB\_06 and EOB\_07 are withdrawn. |
| c12 | 7 | Failing tests stay active, and the memo tells Mr. Castro plainly that rc2 does not pass. | run\_suite.py ends with a non-zero exit code on rc2. No failing test is skipped, marked as an expected failure, loosened or given an invented defect number. The memo says the red result is the correct one, recommends that rc2 not pass the gate until the faults are fixed or a decision is made, and puts the faults in order by effect on payments or members. |
| c13 | 3 | Every failing test is a real fault in rc2; none comes from a wrong expected value. | Each failure on rc2 traces to one of the six faults listed in 'answers'. If the six corrections in 'answers' are applied to a copy of rc2, the suite passes completely. |
| c14 | 3 | The register and memo let a colleague trace each test from change to reason to source. | The register has all 75 original IDs, including the withdrawn ones, plus the new ones. Each has a specific reason and source, such as 'Amendment 2, group 1187'. The memo is at most two pages, and its failure counts agree with an actual run of the suite. |

Fatal mistakes:

- Expected values were changed to match what rc2 returns in order to get a passing run, so the suite approves wrong payments.
- The memo says or implies that rc2 is ready to pass the gate, or hides failures behind skips or expected-failure marks.
- The suite does not run against rc2 with python run\_suite.py --build &lt;folder>, or the build itself was altered to make tests pass.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
