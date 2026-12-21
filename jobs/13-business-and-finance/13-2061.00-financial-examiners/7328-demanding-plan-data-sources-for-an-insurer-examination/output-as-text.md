# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Application\_Evaluation\_Workbook.xlsx

[Open the file](output/1_Application_Evaluation_Workbook.xlsx) · Excel workbook, 4.3 MB

**Sheet: Summary**

| Prairie Meridian: application evaluation and data plan |   |   |   |
|---|---|---|---|
| Illinois Department of Insurance, contract FE-26-0117. Examination as of December 31, 2025. Supports worksheet P-4.2. |   |   |   |
|   | Prepared by: |   | Reviewed by: |
| Internal to the examination team. Some entries draw on the walkthrough notes (P-4.3), which the Company has not seen. Do not send this workbook to the Company. |   |   |   |
| Conclusions |   |   |   |
| 1. Take claims from the source systems, not from the claims mart. The mart agrees with Schedule P only because Schedule P is drawn from it. It holds 1,325 claims in the wrong accident year. |   |   |   |
| 2. Place no reliance on controls in ClaimVista, the warehouse, BP-470, or Corvane's SOC 1 report for CompTrack. Rely on CustodyOne after evaluation, and use the premium mart once we have agreed it to the registers. |   |   |   |
| 3. The work fits in 520 hours if journal-entry testing (GL-1) and intercompany pooling (RP-1) are limited. Otherwise it is 24 hours over. |   |   |   |
| 4. CLM/400 is the most urgent extract. Programming must be finished by September 18, and the system is gone on September 30. ClaimVista must be delivered by September 4. |   |   |   |
| Key figures |   |   |   |
|   | Figure | Amount | Where it is worked |
|   | Claims in the wrong accident year, case-incurred | 79,475,630.49 | AY moves |
|   | Net movement between accident years in Schedule P | 27,125,066.08 | AY moves, SchP by AY |
|   | Corvane fees reported as DCC | 3917040 | WC bridge |
|   | Workers' compensation loss and DCC missing at year-end | 1,124,330.08 | WC bridge |
|   | of which case reserves missing from the ledger | 638525 | WC bridge |
|   | Ceded losses understated | 1,324,505.58 | Ceded |
|   | Nonadmitted uncollected premium understated | 949894 | Uncollected prem |
| Hours |   |   |   |
|   |   | Hours | Where it is worked |
|   | Work on the ten procedures, including 8 hours of SOC 1 evaluation | 498 | Hours |
|   | Examiner-in-charge review and Department meetings | 16 | Hours |
|   | Unallocated | 6 | Hours |
|   | Approved | 520 | Hours |
| Guide to the tabs |   |   |   |
|   | Applications; Procedures |   | The evaluation and the plan. Read these first. |
|   | Hours; Timetable; Weekly hours |   | The choice of approach, deadlines and where the hours fall. Yellow cells can be changed. |
|   | Recon results |   | One line for each test, linked to the working. |
|   | SchP by AY; AY moves; WC bridge; Ceded; Uncollected prem; Other tie-outs; Change log |   | The workings. All are formulas on the data tabs. |
|   | Draft request review; Assumptions |   | What became of the August 3 draft; assumptions and open points. |
|   | D1 to D5 |   | The trial extracts as supplied, with our calculated columns at the right. Filter on them to list the claims behind any figure. |

**Sheet: Applications**

| Evaluation of each application |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What each system can be used for in this examination, on the evidence we have seen. Ratings apply to this examination only. |   |   |   |   |   |   |   |   |
| ID | Application | Rating | What we found | What we may rely on | What we must test ourselves | How to use it | Procedures | Time limit |
| A1 | Atlas PAS | Records usable; no control reliance planned | Change log: 88 changes, none moved by the developer and none without an approver. Eleven "earning routine regression fix" changes in 2025. One emergency change, approved next day. Two of 40 leavers kept inquiry access; neither signed in. | Register AT-REG-1231 as an independent total. It is printed before the warehouse load. | Written and unearned premium, by full recomputation. The repeated earning fixes are a reason to recompute rather than test the routine. | Register totals only. No direct extract of policies. | PR-1 | Register by 9/25 |
| A2 | PMS/400 | Records usable; being withdrawn | In-house system. Holds all commercial policies effective before 10/1/2025. Leaves with the partition on 9/30. Not in the 2025 change log, so we have no evidence about changes to it. | Register PM-REG-1231 as an independent total. | Written and unearned premium, by recomputation from the premium mart. | Register totals only. A direct extract needs 48 programmer hours we cannot have. | PR-1 | 9/18 for any programming; 9/30 absolute |
| A3 | CLM/400 | Essential; being withdrawn | The only dated payment and reserve history for commercial claims before 11/13/2023. ClaimVista holds that history as one balance per claim: 6,313 claims, 210,863,750.63. No archive copy is planned. | Nothing yet. It is the original record, but its totals must be proved to ClaimVista conversion balances. | Completeness: paid to 11/12/2023 by claim must equal conv\_bal\_paid. Loss dates in ClaimVista against the CLM/400 master, all 6,313 claims. | Take first. Full transactions for every claim open at 12/31/2015 or active since. | RV-1, RV-2 | 9/18 for programming; 9/30 absolute |
| A4 | ClaimVista | Records usable; controls not reliable | Claims agree with the mart to the cent: 8,120 claims, no difference. Since the new release tool came in on 7/14/2025, developers moved 31 of 48 changes themselves. PA-110 was at WARN for the commercial liability desk from 8/22 to 11/6/2025. Holds 29 notices of Corvane claims (12,080,674.03) that … | Claim records as the population for commercial and personal lines, once totals agree to the ledger. Case reserves by line agree to the ledger through a direct feed. | Payment authority, coverage, dates, amounts and coding, on an expanded sample. Exclude type N from every total. | Main source for PMM and PMC claims from 11/13/2023. | RV-1, RV-2, RV-3, RI-1 | 9/4, before the storage job on 9/5 |
| A5 | CompTrack (Corvane) | Records usable; no assurance on controls | The Corvane SOC 1 report covers CasualtyPoint. It says that claims on the platform acquired in March 2024 are for a later period. CompTrack is that platform. Reserves are overwritten; month-end images last nine months. The trial extract holds 20 claims and December changes to 341 others that are … | Nothing from the SOC 1 report. Payment history is complete by design and is ours to test. | Everything in RV-4, on an expanded sample at Corvane. Fee type, to separate handling fees from DCC. The 12/31/2025 image. | Main source for KIC claims and for the RV-4 sample. | RV-1, RV-2, RV-4 | 9/25; image deleted 9/30 |
| A6a | MDW: claims mart | Not a primary source | Agrees with Schedule P in all 62 line and year cells because Schedule P is drawn from it. Wrong accident year on 1,325 claims. Corvane fees of 3,917,040.00 in DCC. Workers' compensation a month behind. 4 of its 2025 changes have no approver. | As a copy of what the Company reported. Its amounts by claim for PMM and PMC. | Accident year, expense type and cut-off, all from source. | (1) The comparison side of RV-1. (2) Snapshots at 1/31/2024, 1/31/2025 and 1/31/2026 for December workers' compensation reserves, because each should hold the bordereau for the month before. | RV-1, RV-2 | 9/25 |
| A6b | MDW: premium mart | Usable after agreement to registers | Not part of the 2023 rebuild. Agrees to both policy-system registers except one explained policy (1,412 written, 706 unearned). Ten policies traced without exception. Two changes to the Atlas load had no approver. | As the population for recomputation, after we agree it to the original registers. | Agreement to the registers ourselves, then all policies recomputed. Policy dates on a sample. | Main source for PR-1. | PR-1 | 9/25 |
| A7 | ReCede | Calculation sound; input wrong | Applies retention and limit as the treaty table says. But it takes the treaty year from mart ACC\_YR. On our recomputation 357 claims get the wrong retention and 8 cessions change, 1,324,505.58 in all. | As the Company's record of what it ceded and billed. | Treaty year from loss date, retention and cession on every claim above retention. Treaty terms to signed contracts. | Comparison side of RI-1. Our own cessions start from RV-1 data. | RI-1 | 9/25 |
| A8 | BillPoint | Records usable; aging report is not | BP-470 ages from the last invoice. 73 installments over 90 days past due sit in younger buckets because they were re-invoiced, and 12 in OVER 90 are not yet that old. It also leaves out later installments on the same policies. | Open items as the population. They agree to BP-470 in total. | Age of every item from contract due date. Due dates to policies on a sample. | Open-item file for PR-2. BP-470 only as the Company's figure. | PR-2 | 9/25 |
| A9 | Ledgerline | Usable for comparison | Change log: 37 changes, no exception on our two tests. Takes PMM and PMC claims directly from ClaimVista, but workers' compensation from the mart. Holds no accident year. | Line totals for PMM and PMC case reserves. | Manual and top-side entries in the accounts in scope. It cannot confirm workers' compensation or accident year. | Comparison totals for RV-1 and PR-1. Population for GL-1. | RV-1, GL-1 | 9/25 |
| A10 | CustodyOne (Northbridge) | Reliable, subject to 8 hours' evaluation | Unqualified SOC 1 Type 2 report on the platform the Company uses, 10/1/2024 to 9/30/2025. Management letter covers the last three months. One minor access exception. The Company says Treasury performs both user controls. | Existence, pricing and income controls, after we evaluate the report. | Treasury's monthly comparison and quarterly access reviews (IT-11), especially for October to December. Holdings in total to the custodian. | Holdings report for IN-1. | IN-1 | 9/25 |
| E1 | PoolCalc.xlsx | Recompute | Simple workbook, 72/18/10. Its inputs include the reserves and premium we are testing. | Pool percentages, once agreed to the pooling agreement. | Year-end settlement. | Recompute year-end only. | RP-1 | 9/25 |
| E2 | SchP\_Cube.xlsx | Not a source | Query on the claims mart, refreshed 1/8/2026 before the December bordereau. No automated control. The same workbook supplied the appointed actuary on 1/15/2026. | As the record of what was reported. | Every line and accident year, from source. | Comparison side of RV-1. Year-end copies for 2019 to 2022 are the fallback for workers' compensation case reserves. | RV-1, RV-2 | 9/25 |
| Company assurances we considered and do not rely on |   |   |   |   |   |   |   |   |
| 1. Internal audit review IA-25-09, rated Effective. It agreed mart totals to Schedule P and to the ledger. Schedule P comes from the mart, the ledger has no accident year, and the ledger takes workers' compensation from the mart. The test could not have found any of the three errors. |   |   |   |   |   |   |   |   |
| 2. Statutory Reporting's quarterly agreement "with no differences since the rebuild" (questionnaire 6.2). The same comparison, with the same limit. |   |   |   |   |   |   |   |   |
| 3. Load controls on the claims mart (count and dollar total). They prove that what was sent was loaded. They do not test the year, the expense type or the month. |   |   |   |   |   |   |   |   |
| 4. The statement that developers cannot move their own changes (questionnaire 4.3). The log supplied with it shows 31 that did. |   |   |   |   |   |   |   |   |

**Sheet: Procedures**

| Plan for each of the ten procedures |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One approach for each, from the options in P-4.2. Hours are linked to the Hours tab. |   |   |   |   |   |   |   |   |   |
| Ref | Activity, inherent risk | Approach, scope | Take the data from | Data due | What we may rely on | What we test ourselves | Why this approach and not the others | Watch for | Exam hours |
| RV-1 | Reserves<br>High | B<br>Full | ClaimVista (PMM, PMC), CompTrack (KIC), CLM/400 master for loss dates. Compare with SchP\_Cube and the mart. | 8/28 to 9/4 | Ledger case reserves by line for PMM and PMC, as a total check. | All claims by key, amounts, accident year, expense type and cut-off. Personal lines, which the trial did not cover. Loss dates to CLM/400. | A relies on the mart, which agrees with Schedule P only because it is the source. A would also cost more: 22 hours plus 82 of testing. | Leave out the 29 N records. Use report year for 17.2. Compare at 12/31, not at the mart's November balance. | 54 |
| RV-2 | Reserves<br>High | B<br>Full | CLM/400 transactions to 11/12/2023, ClaimVista from 11/13/2023, CompTrack payments and images. | 8/28 to 9/11 | Nothing. Prove each file by tying it to a closing balance. | Opening and closing totals by claim. CLM/400 paid to conversion balances. Diagonals to SchP\_Cube year-end copies. | A would carry the wrong accident year into the triangles. The mart has no snapshots before January 2024. | The conversion entry dated 11/13/2023 must not be read as a 2023 payment. Workers' compensation case at year-ends 2019 to 2022 may exist only in old bordereaux or in SchP\_Cube copies, which may also be a month behind. | 62 |
| RV-3 | Claims<br>High | B<br>Full | ClaimVista payments and reserve changes; claim files. | 8/28 | Nothing from PA-110 or the coding edits. | Expanded sample to claim files. A separate stratum for liability payments from 8/22 to 11/6/2025. | A needs ClaimVista testing (44), which is likely to fail on change control. It would save only 6 hours. | Payments over authority while the edit was at WARN. Split payments just below a limit. | 108 |
| RV-4 | Claims<br>High | B<br>Full | CompTrack, not the bordereau. Files at Corvane. | 9/4 | Nothing from the SOC 1 report; it leaves out CompTrack. | Expanded sample on site from 10/19: coverage, compensability, reserves, payments, fees. Bordereau to CompTrack. | A relies on a report that does not cover the platform. A sample from the mart would miss the 20 December claims. | Send the sample list by 9/25. No SOC 1 hours are needed (10 saved). | 64 |
| PR-1 | Premium<br>Moderate | B<br>Full | MDW premium mart; registers AT-REG-1231 and PM-REG-1231. | 8/21 to 8/28 | The premium mart as a population, once we have agreed it to the registers. | Agreement to the original registers. All policies recomputed. Policy terms on a sample. | A costs 32 plus testing of Atlas PAS and MDW. C needs 48 programmer hours, which would bring the total to 100 of 76. | The reinstated policy CPK4471926. The warehouse faults are in the claims mart; they do not disqualify the premium mart. | 56 |
| PR-2 | Premium<br>Moderate | B<br>Full | BillPoint open items. | 8/28 | Open balances, which agree to BP-470 in total. | Age of every item from contract due date; later installments on the same policies; due dates to policies on a sample. | A relies on an aging date that re-invoicing resets. A costs 32 with testing; B costs 28. | Largely done on the trial extract. Extend to cash received after year-end. | 28 |
| RI-1 | Reinsurance<br>Moderate | B<br>Full | ReCede cessions; loss dates and amounts from RV-1; signed treaties. | 8/28 | ReCede arithmetic, as observed. The year it uses is not reliable. | Cessions on every claim above the retention for its loss year. Paid recoverables on a sample. Both separate contracts. | A would repeat the Company's error: the recomputation agrees if it uses the year in ReCede. C would leave the known error unmeasured. | Claims near a treaty-year boundary: loss 2019 reported 2020, loss 2022 reported 2023. | 60 |
| IN-1 | Investments<br>Moderate | A<br>Full | CustodyOne holdings; SOC 1 report; Treasury evidence IT-11. | 8/28 | Northbridge controls, after evaluation (8 hours, included). | Holdings in total to the custodian. Treasury's user controls. October to December changes. | B costs 50 hours against 26 and no error is indicated. If the evaluation fails, we have no hours for B. | The report ends 9/30/2025. The letter is from management, not the auditor. | 26 |
| GL-1 | Financial reporting<br>Moderate | C<br>Limited | Ledgerline. | 8/28 | Ledger totals, for completeness of the population. | Manual and top-side entries to reserve, premium and ceded accounts. | Saves 18 hours against B. These accounts hold the errors we know of. The moderate rating permits it. A costs 50. | Given up: entries to other accounts. The separate general IT review should note this. | 30 |
| RP-1 | Related party<br>Low | B<br>Limited | PoolCalc.xlsx at 12/31/2025; pooling agreement. | 8/21 | The percentages, once agreed to the agreement. | Year-end settlement. Effect of any reserve or premium adjustment on each company at 72/18/10. | Saves 12 hours against A. Low risk. Quarterly settlements are superseded by the year-end balance. | Given up: first three quarters. | 10 |
| Total |   |   |   |   |   |   |   |   | 498 |
| Review | Examiner-in-charge review, Department meetings |   |   |   |   |   |   |   | 16 |
| Spare | Unallocated |   |   |   |   |   |   |   | 6 |

**Sheet: Hours**

| Hours: choice of approach for each procedure |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Enter 1 against the chosen approach. Testing hours follow automatically from the applications the chosen approaches rely on. |   |   |   |   |   |   |   |   |   |   |   |
| Options and hours are from worksheet P-4.2. The recommended plan is column H. Columns I to L are alternatives for comparison. |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Approach | Description | Scope | Needs testing of | Exam hours | Company programmer hours | Our plan | No cuts: full scope throughout | Cut RI-1 instead of GL-1 | PR-1 direct from PMS/400 | Draft of 8/3: A throughout |
| RV-1 | A | Agree MDW claims mart to Schedule P support | Full | MDW, ClaimVista | 22 | 0 | 0 | 0 | 0 | 0 | 1 |
| RV-1 | B | Agree source-system extracts to Schedule P support, 100% of claims by key | Full | None | 54 | 0 | 1 | 1 | 1 | 1 | 0 |
| RV-2 | A | Build triangles from MDW claims mart | Full | MDW, ClaimVista | 18 | 0 | 0 | 0 | 0 | 0 | 1 |
| RV-2 | B | Build triangles from transaction history: CLM/400, ClaimVista, CompTrack | Full | None | 62 | 52 | 1 | 1 | 1 | 1 | 0 |
| RV-3 | A | Reduced sample, relying on payment authority edit PA-110 and coding edits | Full | ClaimVista | 58 | 0 | 0 | 0 | 0 | 0 | 1 |
| RV-3 | B | Expanded sample, no reliance on controls | Full | None | 108 | 0 | 1 | 1 | 1 | 1 | 0 |
| RV-4 | A | Reduced sample from bordereau, relying on Corvane controls | Full | Corvane SOC 1 | 26 | 0 | 0 | 0 | 0 | 0 | 1 |
| RV-4 | B | Expanded sample on site at Corvane, drawn from CompTrack | Full | None | 64 | 0 | 1 | 1 | 1 | 1 | 0 |
| PR-1 | A | Reduced sample, relying on Atlas PAS rating and earning controls and on MDW | Full | Atlas PAS, MDW | 32 | 0 | 0 | 0 | 0 | 0 | 1 |
| PR-1 | B | Recompute 100% from MDW premium mart after agreeing it to source registers | Full | None | 56 | 0 | 1 | 1 | 1 | 0 | 0 |
| PR-1 | C | Recompute 100% from Atlas PAS and PMS/400 direct extracts | Full | None | 70 | 48 | 0 | 0 | 0 | 1 | 0 |
| PR-2 | A | Rely on BillPoint aging report BP-470 | Full | BillPoint | 10 | 0 | 0 | 0 | 0 | 0 | 1 |
| PR-2 | B | Re-age 100% of open items | Full | None | 28 | 0 | 1 | 1 | 1 | 1 | 0 |
| RI-1 | A | Reduced sample, relying on ReCede treaty application | Full | ReCede | 34 | 0 | 0 | 0 | 0 | 0 | 1 |
| RI-1 | B | Recompute cessions on all claims above retention and sample paid recoverables | Full | None | 60 | 0 | 1 | 1 | 0 | 1 | 0 |
| RI-1 | C | Five largest reinsurers only | Limited | None | 38 | 0 | 0 | 0 | 1 | 0 | 0 |
| IN-1 | A | Rely on service organization; confirm holdings in total | Full | CustodyOne SOC 1 | 18 | 0 | 1 | 1 | 1 | 1 | 1 |
| IN-1 | B | Position-level confirmation and pricing | Full | None | 50 | 0 | 0 | 0 | 0 | 0 | 0 |
| GL-1 | A | Reduced sample, relying on Ledgerline posting controls | Full | Ledgerline | 26 | 0 | 0 | 0 | 0 | 0 | 1 |
| GL-1 | B | Full-year analytics and expanded sample | Full | None | 48 | 0 | 0 | 1 | 1 | 0 | 0 |
| GL-1 | C | Top-side and manual entries to reserve, premium and ceded accounts only | Limited | None | 30 | 0 | 1 | 0 | 0 | 1 | 0 |
| RP-1 | A | Recompute all four quarters | Full | None | 22 | 0 | 0 | 1 | 0 | 0 | 1 |
| RP-1 | B | Recompute year-end settlement only | Limited | None | 10 | 0 | 1 | 0 | 1 | 1 | 0 |
| Application testing needed before reliance |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Application |   |   | Hours |   | Our plan | No cuts | Cut RI-1 | PR-1 direct | Draft 8/3 |
|   |   | ClaimVista |   |   | 44 |   | 0 | 0 | 0 | 0 | 44 |
|   |   | Atlas PAS |   |   | 26 |   | 0 | 0 | 0 | 0 | 26 |
|   |   | BillPoint |   |   | 22 |   | 0 | 0 | 0 | 0 | 22 |
|   |   | MDW |   |   | 38 |   | 0 | 0 | 0 | 0 | 38 |
|   |   | Ledgerline |   |   | 24 |   | 0 | 0 | 0 | 0 | 24 |
|   |   | ReCede |   |   | 20 |   | 0 | 0 | 0 | 0 | 20 |
|   |   | CustodyOne SOC 1 evaluation |   |   | 8 |   | 8 | 8 | 8 | 8 | 8 |
|   |   | Corvane SOC 1 evaluation |   |   | 10 |   | 0 | 0 | 0 | 0 | 10 |
| Total against the approved hours |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Measure |   |   |   |   | Our plan | No cuts | Cut RI-1 | PR-1 direct | Draft 8/3 |
|   |   | Procedure hours |   |   |   |   | 490 | 520 | 486 | 504 | 266 |
|   |   | Application testing hours |   |   |   |   | 8 | 8 | 8 | 8 | 192 |
|   |   | Work hours |   |   |   |   | 498 | 528 | 494 | 512 | 458 |
|   |   | Examiner-in-charge review and Department meetings |   |   |   |   | 16 | 16 | 16 | 16 | 16 |
|   |   | Total |   |   |   |   | 514 | 544 | 510 | 528 | 474 |
|   |   | Approved hours (contract limit) |   |   |   |   | 520 | 520 | 520 | 520 | 520 |
|   |   | Unallocated (over limit if negative) |   |   |   |   | 6 | -24 | 10 | -8 | 46 |
|   |   | CLM/400 and PMS/400 programmer hours needed |   |   |   |   | 52 | 52 | 52 | 100 | 0 |
|   |   | Programmer hours available, 8/24 to 9/18 |   |   |   |   | 76 | 76 | 76 | 76 | 76 |
|   |   | Programmer hours spare (short if negative) |   |   |   |   | 24 | 24 | 24 | -24 | 76 |
|   |   | Check: one approach for each of ten procedures |   |   |   |   | OK | OK | OK | OK | OK |
| What we give up. GL-1: journal entries outside the reserve, premium and ceded accounts are not tested (18 hours saved). RP-1: quarterly settlements for the first three quarters are not recomputed (12 hours saved). Both are permitted: GL-1 is moderate risk and RP-1 low risk, and the reasons are … |   |   |   |   |   |   |   |   |   |   |   |
| Why not RI-1. A limited approach to reinsurance would save 22 hours and, with RP-1, would also fit. But the five largest reinsurers would not necessarily include the claims with the wrong retention, and the trial data already show an error there. We have no comparable sign of error in journal … |   |   |   |   |   |   |   |   |   |   |   |
| Neither cut is enough alone. With RP-1 limited only, the work comes to 516 hours against 504 available. With GL-1 limited only, it comes to 510. |   |   |   |   |   |   |   |   |   |   |   |
| Reliance would save less than it appears. RV-1 approach A needs 22 hours plus 82 of testing (ClaimVista 44, MDW 38), against 54 for approach B. PR-2 approach A needs 32 against 28, and GL-1 approach A 50 against 48. RV-3 approach A would save 6 hours (102 against 108) but depends on a control that … |   |   |   |   |   |   |   |   |   |   |   |
| The 6 unallocated hours are held for a second rerun of one extract. Hours already spent on planning this workstream are not shown in P-4.2 and are assumed to be outside the 520. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Timetable**

| Timetable: extracts, deadlines and weekly hours |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Dates are calculated from the date the request is sent. Change C5 to see the effect of a later start. |   |   |   |   |   |   |   |
|   | Request sent | 2026-08-14 |   |   |   |   |   |
|   | Company holiday (Labor Day) | 2026-09-07 |   |   |   |   |   |
| Extracts |   |   |   |   |   |   |   |
|   | Extract | Lead time, business days | Earliest delivery | Due date requested | Must be in hand by | Days to spare | Why the last date matters |
| 1 | CLM/400, part 1: claim master with loss dates | 5 | 2026-08-21 | 2026-08-28 | 2026-09-18 | 21 | Programming starts 8/24. The programmer leaves 9/18. The partition is returned 9/30. |
| 2 | CLM/400, part 2: payment transactions | 5 | 2026-08-21 | 2026-09-04 | 2026-09-18 | 14 | As above. 40 of the 52 programmer hours fall by this date. |
| 3 | CLM/400, part 3: reserve transactions | 5 | 2026-08-21 | 2026-09-11 | 2026-09-18 | 7 | As above. Leaves a week for a rerun. |
| 4 | ClaimVista: claims and transactions | 10 | 2026-08-28 | 2026-08-28 | 2026-09-04 | 7 | The storage job on 9/5 moves payment rows on claims closed more than 24 months. Restore takes 30 business days. |
| 5 | CompTrack: claims, payments, 12/31/2025 reserve image | 15 | 2026-09-04 | 2026-09-04 | 2026-09-25 | 21 | The 12/31/2025 image is deleted 9/30. A second run from 9/4 would take until 9/28, inside the close, so we ask Corvane to hold the image. |
| 6 | MDW: mart, month-end snapshots, bordereau table, premium mart | 5 | 2026-08-21 | 2026-08-21 | 2026-09-25 | 35 | No extracts 9/28 to 10/16. |
| 7 | Schedule P and pooling workbooks | 2 | 2026-08-18 | 2026-08-21 | 2026-09-25 | 35 | As above. |
| 8 | Policy registers at 12/31/2025 | 10 | 2026-08-28 | 2026-08-28 | 2026-09-25 | 28 | PMS/400 is withdrawn with the partition on 9/30. |
| 9 | BillPoint, ReCede | 10 | 2026-08-28 | 2026-08-28 | 2026-09-25 | 28 | No extracts 9/28 to 10/16. |
| 10 | Ledgerline, CustodyOne | 5 | 2026-08-21 | 2026-08-28 | 2026-09-25 | 28 | No extracts 9/28 to 10/16. |
| Fixed dates |   |   |   |   |   |   |   |
|   | CLM/400 programming can start | 2026-08-24 |   |   |   |   |   |
|   | ClaimVista storage job | 2026-09-05 |   |   |   |   |   |
|   | Control testing starts | 2026-09-14 |   |   |   |   |   |
|   | Last day of the IBM i programmer | 2026-09-18 |   |   |   |   |   |
|   | Third-quarter close: no extracts through 10/16 | 2026-09-28 |   |   |   |   |   |
|   | Partition returned; CompTrack 12/31/2025 image deleted | 2026-09-30 |   |   |   |   |   |
|   | Detail fieldwork starts, to 11/20 | 2026-10-05 |   |   |   |   |   |
|   | Corvane site visit | 2026-10-19 |   |   |   |   |   |
| Programmer hours on the IBM i partition |   |   |   |   |   |   |   |
|   | Week beginning | Available | Planned, CLM/400 | Left for rerun |   |   |   |
|   | August 24 | 20 | 20 | 0 |   |   |   |
|   | August 31 | 20 | 20 | 0 |   |   |   |
|   | September 8 (Labor Day week) | 16 | 12 | 4 |   |   |   |
|   | September 14 | 20 | 0 | 20 |   |   |   |
|   | Total | 76 | 52 | 24 |   |   |   |
| A direct extract from PMS/400 for PR-1 would need a further 48 hours, 100 in all against 76. CLM/400 comes first because nothing else holds the dated history. Premium can be tested from the premium mart, which agrees to the registers. The programmer's hours and leaving date come from our … |   |   |   |   |   |   |   |
| Exam hours by week are on the next tab. |   |   |   |   |   |   |   |

**Sheet: Weekly hours**

| Exam hours by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours from the recommended plan, placed where the data will be in hand. Weeks begin on the date shown (2026). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | 2026-08-17 | 2026-08-24 | 2026-08-31 | 2026-09-08 | 2026-09-14 | 2026-09-21 | 2026-09-28 | 2026-10-05 | 2026-10-12 | 2026-10-19 | 2026-10-26 | 2026-11-02 | 2026-11-09 | 2026-11-16 | Total |
| RV-1 | 0 | 0 | 8 | 10 | 14 | 14 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 54 |
| RV-2 | 0 | 4 | 8 | 10 | 12 | 10 | 12 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 62 |
| RV-3 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 16 | 20 | 0 | 20 | 20 | 16 | 8 | 108 |
| RV-4 | 0 | 0 | 0 | 0 | 8 | 4 | 0 | 0 | 0 | 40 | 12 | 0 | 0 | 0 | 64 |
| PR-1 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 14 | 12 | 0 | 4 | 12 | 0 | 0 | 56 |
| PR-2 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 8 | 10 | 0 | 0 | 0 | 0 | 0 | 28 |
| RI-1 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 8 | 12 | 18 | 16 | 60 |
| IN-1 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 8 | 10 | 0 | 0 | 0 | 0 | 0 | 26 |
| GL-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 12 | 12 | 30 |
| RP-1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 |
| Review | 2 | 0 | 2 | 0 | 2 | 0 | 2 | 0 | 2 | 0 | 2 | 0 | 2 | 2 | 16 |
| Total | 2 | 4 | 18 | 20 | 44 | 36 | 52 | 52 | 54 | 46 | 46 | 44 | 48 | 48 | 514 |
| Unallocated |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 6 |
| Before October 5 the work is acceptance checks, reconciliation, aging and sample selection on data already delivered. Tests to claim and policy files start with detail fieldwork. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reserve triangles (RV-2) go to the Department's actuary in the week of October 5. That leaves six weeks of fieldwork for questions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The Corvane sample should be chosen by September 25 and the list sent before the close begins, so that the files are ready on October 19. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IN-1 includes the 8 hours to evaluate the CustodyOne SOC 1 report. The plan needs no more than 54 hours in any week. Staffing is for the Examiner-in-Charge to settle. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If CLM/400 part 2 is late, RV-2 moves and nothing else does. If the partition closes before we accept the files, RV-2 cannot be done for year-ends before 2023 and loss dates cannot be proved. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Recon results**

| Results of the trial extracts and the figures affected |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every figure links to the tab where it is worked. Trial scope: commercial lines, claims reported from 1/1/2016, direct, before pooling. |   |   |   |   |   |   |   |
| Ref | Test | Result | Records | Amount | Multiple of tolerable error (3,000,000) | Figures affected | Procedures |
| 1 | Mart extract to Schedule P support (file 10), 62 line and year cells | No difference. Not evidence: Schedule P is drawn from the mart. | 62 | 0 |   | None | RV-1 |
| 2 | ClaimVista claims (type C) to mart, every claim | Same claims, same amounts. | 8120 | 0 |   | None | RV-1 |
| 3 | Accident year | Wrong year on converted claims (report year used) and on 17.2 claims opened since cutover (loss year used). | 1325 | 79,475,630.49 | 26.4919 | Schedule P by accident year, all five lines. Triangles given to the appointed actuary. ReCede treaty year. | RV-1, RV-2, RI-1 |
| 3a | Same, net movement between years | What changes in Schedule P after offsets. |   | 27,125,066.08 | 9.0417 | As above | RV-1, RV-2 |
| 4 | Corvane fees in workers' compensation DCC | Mart adds exp\_admin to DCC. It is adjusting and other expense. | 1380 | 3917040 | 1.3057 | Schedule P line 16, loss and DCC triangles and the split of expense. Total loss and expense does not change. | RV-1, RV-2, RV-4 |
| 5 | Workers' compensation cut-off | Schedule P and the ledger hold November balances. 20 claims are missing and 341 have changed. | 361 | 1,124,330.08 | 0.3748 | Line 16 paid and case; ledger account 2110; net income and surplus unless IBNR already covers it. | RV-1, RV-2, RV-4 |
| 5a | of which case reserves | Understated in the ledger. |   | 638525 | 0.2128 | Ledger account 2110, line 16 | RV-1 |
| 6 | Ceded casualty losses | Wrong treaty year, so retention too high on 8 claims that exceed it. Ceded amounts understated. | 8 | 1,324,505.58 | 0.4415 | Reinsurance recoverable, paid and case. Runs in the Company's favor. | RI-1 |
| 6a | of which paid, so billable now |   |   | 1,182,903.92 | 0.3943 | Recoverable on paid losses | RI-1 |
| 7 | Uncollected premium over 90 days | Understated. BP-470 ages from last invoice and leaves out later installments. | 229 | 949894 | 0.3166 | Nonadmitted assets; surplus. | PR-2 |
| 8 | Notices of Corvane claims in ClaimVista (type N) | Duplicates of CompTrack. The mart leaves them out; a raw ClaimVista total would not. | 29 | 12,080,674.03 | 4.0269 | None reported. Would double count if left in our extracts. | RV-1, RV-2 |
| 9 | Converted balances posted as one entry | Payments before cutover have no dates in ClaimVista. | 6313 | 210,863,750.63 |   | No figure is wrong. Triangles cannot be built without CLM/400. | RV-2 |
| 10 | Premium mart to registers (file 10) | One explained policy. Independent, so it counts. | 1 | -1412 |   | None | PR-1 |
| 11 | Change log: developer moved own change | ClaimVista only, from 7/17/2025. | 31 |   |   | None directly. Removes reliance on ClaimVista controls. | RV-3 |
| 12 | Change log: no approver | MDW only. | 18 |   |   | None directly | RV-1 |
| These are estimates from trial extracts, not findings. They have not been discussed with the Company. The full extracts, personal lines and the claim files may change them. Items 5, 6 and 7 differ in sign and in certainty, so they should not be netted against each other yet. |   |   |   |   |   |   |   |
| Against planning materiality (6,000,000) and tolerable error (3,000,000): the accident-year and fee errors exceed tolerable error in the figures they affect, but neither changes total reported loss and loss adjustment expense on its own. The cut-off, ceded and uncollected-premium errors change … |   |   |   |   |   |   |   |

**Sheet: SchP by AY**

| Schedule P support against our figures, by line and accident year |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Direct, before pooling and reinsurance. Claims reported on or after 1/1/2016. All figures from the trial extracts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns D to F: file 10, as the Company reported. G: our total of the mart extract. I to K: our total from ClaimVista and CompTrack, correct accident year, no Corvane fees, 12/31/2025 balances. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Name | Accident year | Reported paid loss + DCC | Reported case | Reported case-incurred | Mart extract, case-incurred | Mart less reported | Our paid loss + DCC | Our case | Our case-incurred | Change in paid | Change in case | Change in case-incurred |
| 05.1 | CMP, non-liability | 2015 &amp; prior | 0 | 0 | 0 | 0 | 0 | 79054.1 | 0 | 79054.1 | 79054.1 | 0 | 79054.1 |
| 05.1 | CMP, non-liability | 2016 | 2,100,642.67 | 0 | 2,100,642.67 | 2,100,642.67 | 0 | 2,316,960.40 | 0 | 2,316,960.40 | 216318 | 0 | 216318 |
| 05.1 | CMP, non-liability | 2017 | 4,130,791.32 | 0 | 4,130,791.32 | 4,130,791.32 | 0 | 3,843,155.90 | 0 | 3,843,155.90 | -287635 | 0 | -287635 |
| 05.1 | CMP, non-liability | 2018 | 3,192,930.32 | 0 | 3,192,930.32 | 3,192,930.32 | 0 | 3,548,354.91 | 0 | 3,548,354.91 | 355425 | 0 | 355425 |
| 05.1 | CMP, non-liability | 2019 | 4,113,513.37 | 0 | 4,113,513.37 | 4,113,513.37 | 0 | 3,803,673.88 | 0 | 3,803,673.88 | -309839 | 0 | -309839 |
| 05.1 | CMP, non-liability | 2020 | 5,136,826.30 | 5200 | 5,142,026.30 | 5,142,026.30 | 0 | 5,209,332.46 | 5200 | 5,214,532.46 | 72506.2 | 0 | 72506.2 |
| 05.1 | CMP, non-liability | 2021 | 4,352,384.61 | 31450 | 4,383,834.61 | 4,383,834.61 | 0 | 4,321,555.72 | 31450 | 4,353,005.72 | -30828.9 | 0 | -30828.9 |
| 05.1 | CMP, non-liability | 2022 | 3,559,388.87 | 0 | 3,559,388.87 | 3,559,388.87 | 0 | 3,542,541.26 | 0 | 3,542,541.26 | -16847.6 | 0 | -16847.6 |
| 05.1 | CMP, non-liability | 2023 | 3,146,363.64 | 89300 | 3,235,663.64 | 3,235,663.64 | 0 | 3,068,212.45 | 89300 | 3,157,512.45 | -78151.2 | 0 | -78151.2 |
| 05.1 | CMP, non-liability | 2024 | 4,634,580.40 | 742500 | 5,377,080.40 | 5,377,080.40 | 0 | 4,634,580.40 | 742500 | 5,377,080.40 | 0 | 0 | 0 |
| 05.1 | CMP, non-liability | 2025 | 1,354,362.31 | 2752300 | 4,106,662.31 | 4,106,662.31 | 0 | 1,354,362.31 | 2752300 | 4,106,662.31 | 0 | 0 | 0 |
| 05.1 total | CMP, non-liability |   | 35,721,783.81 | 3620750 | 39,342,533.81 | 39,342,533.81 | 0 | 35,721,783.81 | 3620750 | 39,342,533.81 | 0 | 0 | 0 |
| 05.2 | CMP, liability | 2015 &amp; prior | 0 | 0 | 0 | 0 | 0 | 2,068,384.71 | 0 | 2,068,384.71 | 2,068,384.71 | 0 | 2,068,384.71 |
| 05.2 | CMP, liability | 2016 | 5,689,360.73 | 7450 | 5,696,810.73 | 5,696,810.73 | 0 | 5,096,954.91 | 26350 | 5,123,304.91 | -592406 | 18900 | -573506 |
| 05.2 | CMP, liability | 2017 | 9,457,292.12 | 33450 | 9,490,742.12 | 9,490,742.12 | 0 | 9,369,295.78 | 20200 | 9,389,495.78 | -87996.3 | -13250 | -101246 |
| 05.2 | CMP, liability | 2018 | 7,217,601.52 | 88850 | 7,306,451.52 | 7,306,451.52 | 0 | 7,535,475.12 | 90700 | 7,626,175.12 | 317874 | 1850 | 319724 |
| 05.2 | CMP, liability | 2019 | 6,508,684.64 | 117000 | 6,625,684.64 | 6,625,684.64 | 0 | 6,649,123.88 | 206100 | 6,855,223.88 | 140439 | 89100 | 229539 |
| 05.2 | CMP, liability | 2020 | 7,715,509.46 | 236000 | 7,951,509.46 | 7,951,509.46 | 0 | 7,806,860.01 | 1247350 | 9,054,210.01 | 91350.6 | 1011350 | 1,102,700.55 |
| 05.2 | CMP, liability | 2021 | 8,661,724.48 | 2345350 | 11,007,074.48 | 11,007,074.48 | 0 | 12,071,902.16 | 2206850 | 14,278,752.16 | 3,410,177.68 | -138500 | 3,271,677.68 |
| 05.2 | CMP, liability | 2022 | 11,050,020.40 | 2485950 | 13,535,970.40 | 13,535,970.40 | 0 | 8,457,829.06 | 2950900 | 11,408,729.06 | -2,592,191.34 | 464950 | -2,127,241.34 |
| 05.2 | CMP, liability | 2023 | 7,493,350.22 | 4327750 | 11,821,100.22 | 11,821,100.22 | 0 | 4,737,717.94 | 2893350 | 7,631,067.94 | -2,755,632.28 | -1434400 | -4,190,032.28 |
| 05.2 | CMP, liability | 2024 | 6,234,868.06 | 3984050 | 10,218,918.06 | 10,218,918.06 | 0 | 6,234,868.06 | 3984050 | 10,218,918.06 | 0 | 0 | 0 |
| 05.2 | CMP, liability | 2025 | 1,664,134.32 | 5436600 | 7,100,734.32 | 7,100,734.32 | 0 | 1,664,134.32 | 5436600 | 7,100,734.32 | 0 | 0 | 0 |
| 05.2 total | CMP, liability |   | 71,692,545.95 | 19062450 | 90,754,995.95 | 90,754,995.95 | 0 | 71,692,545.95 | 19062450 | 90,754,995.95 | 0 | 0 | 0 |
| 16 | Workers' compensation | 2019 | 6,743,943.33 | 61825 | 6,805,768.33 | 6,805,768.33 | 0 | 6,280,805.33 | 56275 | 6,337,080.33 | -463138 | -5550 | -468688 |
| 16 | Workers' compensation | 2020 | 7,123,551.34 | 94375 | 7,217,926.34 | 7,217,926.34 | 0 | 6,573,788.54 | 87450 | 6,661,238.54 | -549763 | -6925 | -556688 |
| 16 | Workers' compensation | 2021 | 6,906,584.41 | 165725 | 7,072,309.41 | 7,072,309.41 | 0 | 6,320,052.15 | 160550 | 6,480,602.15 | -586532 | -5175 | -591707 |
| 16 | Workers' compensation | 2022 | 6,186,987.10 | 187025 | 6,374,012.10 | 6,374,012.10 | 0 | 5,704,451.51 | 172025 | 5,876,476.51 | -482536 | -15000 | -497536 |
| 16 | Workers' compensation | 2023 | 6,147,708.68 | 1264500 | 7,412,208.68 | 7,412,208.68 | 0 | 5,661,158.47 | 1292225 | 6,953,383.47 | -486550 | 27725 | -458825 |
| 16 | Workers' compensation | 2024 | 7,661,977.50 | 2439075 | 10,101,052.50 | 10,101,052.50 | 0 | 7,093,079.55 | 2523800 | 9,616,879.55 | -568898 | 84725 | -484173 |
| 16 | Workers' compensation | 2025 | 2,909,819.40 | 4272200 | 7,182,019.40 | 7,182,019.40 | 0 | 2,616,001.29 | 4830925 | 7,446,926.29 | -293818 | 558725 | 264907 |
| 16 total | Workers' compensation |   | 43,680,571.76 | 8484725 | 52,165,296.76 | 52,165,296.76 | 0 | 40,249,336.84 | 9123250 | 49,372,586.84 | -3,431,234.92 | 638525 | -2,792,709.92 |
| 17.1 | Other liability, occurrence | 2015 &amp; prior | 1225.56 | 9700 | 10925.6 | 10925.6 | 0 | 9,571,613.16 | 231350 | 9,802,963.16 | 9,570,387.60 | 221650 | 9,792,037.60 |
| 17.1 | Other liability, occurrence | 2016 | 8,642,368.93 | 66500 | 8,708,868.93 | 8,708,868.93 | 0 | 6,734,032.74 | 109400 | 6,843,432.74 | -1,908,336.19 | 42900 | -1,865,436.19 |
| 17.1 | Other liability, occurrence | 2017 | 6,582,535.91 | 201200 | 6,783,735.91 | 6,783,735.91 | 0 | 7,706,497.41 | 360550 | 8,067,047.41 | 1,123,961.50 | 159350 | 1,283,311.50 |
| 17.1 | Other liability, occurrence | 2018 | 7,213,404.91 | 279500 | 7,492,904.91 | 7,492,904.91 | 0 | 9,401,067.85 | 529250 | 9,930,317.85 | 2,187,662.94 | 249750 | 2,437,412.94 |
| 17.1 | Other liability, occurrence | 2019 | 11,536,802.60 | 385700 | 11,922,502.60 | 11,922,502.60 | 0 | 9,711,876.70 | 694850 | 10,406,726.70 | -1,824,925.90 | 309150 | -1,515,775.90 |
| 17.1 | Other liability, occurrence | 2020 | 9,758,094.19 | 1001450 | 10,759,544.19 | 10,759,544.19 | 0 | 9,407,115.63 | 1654350 | 11,061,465.63 | -350979 | 652900 | 301921 |
| 17.1 | Other liability, occurrence | 2021 | 8,421,069.62 | 2946600 | 11,367,669.62 | 11,367,669.62 | 0 | 7,218,999.35 | 5738000 | 12,956,999.35 | -1,202,070.27 | 2791400 | 1,589,329.73 |
| 17.1 | Other liability, occurrence | 2022 | 9,401,067.30 | 7587600 | 16,988,667.30 | 16,988,667.30 | 0 | 5,328,944.11 | 4887550 | 10,216,494.11 | -4,072,123.19 | -2700050 | -6,772,173.19 |
| 17.1 | Other liability, occurrence | 2023 | 7,079,867.61 | 6969550 | 14,049,417.61 | 14,049,417.61 | 0 | 3,556,289.68 | 5242500 | 8,798,789.68 | -3,523,577.93 | -1727050 | -5,250,627.93 |
| 17.1 | Other liability, occurrence | 2024 | 3,156,444.31 | 5838700 | 8,995,144.31 | 8,995,144.31 | 0 | 3,156,444.31 | 5838700 | 8,995,144.31 | 0 | 0 | 0 |
| 17.1 | Other liability, occurrence | 2025 | 237167 | 3114500 | 3,351,667.19 | 3,351,667.19 | 0 | 237167 | 3114500 | 3,351,667.19 | 0 | 0 | 0 |
| 17.1 total | Other liability, occurrence |   | 72,030,048.13 | 28401000 | 100,431,048.13 | 100,431,048.13 | 0 | 72,030,048.13 | 28401000 | 100,431,048.13 | 0 | 0 | 0 |
| 17.2 | Other liability, claims-made | 2015 &amp; prior | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17.2 | Other liability, claims-made | 2016 | 3,282,834.03 | 3900 | 3,286,734.03 | 3,286,734.03 | 0 | 3,282,834.03 | 3900 | 3,286,734.03 | 0 | 0 | 0 |
| 17.2 | Other liability, claims-made | 2017 | 4,463,292.57 | 1600 | 4,464,892.57 | 4,464,892.57 | 0 | 4,463,292.57 | 1600 | 4,464,892.57 | 0 | 0 | 0 |
| 17.2 | Other liability, claims-made | 2018 | 3,005,426.45 | 32350 | 3,037,776.45 | 3,037,776.45 | 0 | 3,005,426.45 | 32350 | 3,037,776.45 | 0 | 0 | 0 |
| 17.2 | Other liability, claims-made | 2019 | 4,304,322.33 | 37050 | 4,341,372.33 | 4,341,372.33 | 0 | 4,247,031.11 | 32050 | 4,279,081.11 | -57291.2 | -5000 | -62291.2 |
| 17.2 | Other liability, claims-made | 2020 | 5,903,648.93 | 494400 | 6,398,048.93 | 6,398,048.93 | 0 | 5,903,648.93 | 494400 | 6,398,048.93 | 0 | 0 | 0 |
| 17.2 | Other liability, claims-made | 2021 | 5,370,499.10 | 354250 | 5,724,749.10 | 5,724,749.10 | 0 | 5,149,872.23 | 150300 | 5,300,172.23 | -220627 | -203950 | -424577 |
| 17.2 | Other liability, claims-made | 2022 | 4,175,756.92 | 447450 | 4,623,206.92 | 4,623,206.92 | 0 | 3,678,790.75 | 338800 | 4,017,590.75 | -496966 | -108650 | -605616 |
| 17.2 | Other liability, claims-made | 2023 | 4,712,299.18 | 2029600 | 6,741,899.18 | 6,741,899.18 | 0 | 4,150,129.97 | 1140550 | 5,290,679.97 | -562169 | -889050 | -1,451,219.21 |
| 17.2 | Other liability, claims-made | 2024 | 1,831,386.01 | 3098250 | 4,929,636.01 | 4,929,636.01 | 0 | 2,270,570.31 | 2135500 | 4,406,070.31 | 439184 | -962750 | -523566 |
| 17.2 | Other liability, claims-made | 2025 | 167830 | 1503000 | 1,670,830.15 | 1,670,830.15 | 0 | 1,065,699.32 | 3672400 | 4,738,099.32 | 897869 | 2169400 | 3,067,269.17 |
| 17.2 total | Other liability, claims-made |   | 37,217,295.67 | 8001850 | 45,219,145.67 | 45,219,145.67 | 0 | 37,217,295.67 | 8001850 | 45,219,145.67 | 0 | 0 | 0 |

… (27 more rows in the original file)

**Sheet: AY moves**

| Accident year: claims the mart holds in the wrong year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Compares mart ACC\_YR with the year of loss (report year for line 17.2). |   |   |   |   |   |   |   |
| Line | Claims compared | Case-incurred compared | Claims in wrong year | Case-incurred in wrong year | of which paid | of which case | Cause |
| 05.1 CMP, non-liability | 1500 | 39,342,533.81 | 33 | 1,097,622.63 | 1,097,622.63 | 0 | Claims converted from CLM/400: since specification v1.4 (11/27/2023) the mart has used the year of report because the conversion file had no loss date. |
| 05.2 CMP, liability | 1900 | 90,754,995.95 | 437 | 21,938,406.89 | 18,297,956.89 | 3640450 | Claims converted from CLM/400: since specification v1.4 (11/27/2023) the mart has used the year of report because the conversion file had no loss date. |
| 17.1 Other liability, occurrence | 1300 | 100,431,048.13 | 662 | 47,504,414.58 | 40,618,764.58 | 6885650 | Claims converted from CLM/400: since specification v1.4 (11/27/2023) the mart has used the year of report because the conversion file had no loss date. |
| 17.2 Other liability, claims-made | 520 | 45,219,145.67 | 56 | 5,118,258.75 | 2,297,258.75 | 2821000 | Claims opened in ClaimVista since cutover: the mart uses loss year, and claims-made business is assigned to the year of report. The converted claims on this line carry the report year and are right. |
| 19.4 Commercial auto liability | 2900 | 98,901,170.53 | 137 | 3,816,927.64 | 3,705,627.64 | 111300 | Claims converted from CLM/400: since specification v1.4 (11/27/2023) the mart has used the year of report because the conversion file had no loss date. |
| Total | 8120 | 374,648,894.09 | 1325 | 79,475,630.49 | 66,017,230.49 | 13458400 |   |
| Net movement between accident years |   |   |   |   |   |   |   |
| Line |   | Net amount moved between years |   |   |   |   |   |
| 05.1 CMP, non-liability |   | 723303 |   |   |   |   |   |
| 05.2 CMP, liability |   | 6,992,025.78 |   |   |   |   |   |
| 17.1 Other liability, occurrence |   | 15,404,013.21 |   |   |   |   |   |
| 17.2 Other liability, claims-made |   | 3,067,269.17 |   |   |   |   |   |
| 19.4 Commercial auto liability |   | 938455 |   |   |   |   |   |
| Total |   | 27,125,066.08 |   |   |   |   |   |
| How to read this. The amount in the wrong year is large because each claim counts in full. Movements in opposite directions partly cancel within a line and year, so the net amount is what changes in Schedule P. The total for each line does not change, which is why agreeing totals cannot find the … |   |   |   |   |   |   |   |
| The converted commercial claims not affected are those reported in the same year as the loss. The 17.2 treatment follows our understanding of the annual statement instructions (claims-made losses by year of report). If loss year were used instead, 246 claims and 21,898,939.64 of 17.2 would be in … |   |   |   |   |   |   |   |

**Sheet: WC bridge**

| Workers' compensation (line 16): from the Schedule P support to CompTrack at 12/31/2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Direct, KIC. Two separate errors: Corvane fees in DCC, and a bordereau one month behind. |   |   |   |   |   |   |
| Step | Item | Paid loss | Paid DCC | Case | Case-incurred | Source |
| 1 | In the mart and in Schedule P (1,380 claims, bordereau for November 2025) | 36,787,628.51 | 6,892,943.25 | 8484725 | 52,165,296.76 | D3\_Mart |
| 2 | Less Corvane handling fees carried as DCC (exp\_admin on those claims) | 0 | -3917040 | 0 | -3917040 | D2\_CompTrack, column J. These are adjusting and other expense. |
| 3 | Add December activity on claims already in the mart | 430102 | 36872.2 | 119550 | 586524 | D2\_CompTrack, columns X to Z |
| 4 | Add claims reported in December, not in the mart | 17266.8 | 1564.61 | 518975 | 537806 | D2\_CompTrack, claims with no mart row |
| 5 | Corrected loss and DCC at 12/31/2025 | 37,234,996.77 | 3,014,340.07 | 9123250 | 49,372,586.84 | Steps 1 to 4 |
| 6 | CompTrack total, taken directly | 37,234,996.77 | 3,014,340.07 | 9123250 | 49,372,586.84 | D2\_CompTrack |
|   | Check (should be zero) | 0 | 0 | 0 | 0 |   |
| Figures used elsewhere |   |   |   |   |   |   |
|   | Measure | Amount or count |   |   |   |   |
|   | Claims in CompTrack, not in the mart | 20 |   |   |   |   |
|   | Claims in both with a different balance | 341 |   |   |   |   |
|   | Latest report date in the mart | 2025-11-29 |   |   |   |   |
|   | Latest report date in CompTrack | 2025-12-27 |   |   |   |   |
|   | Cut-off: loss and DCC missing from Schedule P (steps 3 + 4) | 1,124,330.08 |   |   |   |   |
|   | of which case reserve missing from the ledger | 638525 |   |   |   |   |
|   | of which paid | 485805 |   |   |   |   |
|   | Corvane fees on the December claims, also unrecorded | 54915 |   |   |   |   |
|   | Corvane fees in mart DCC as a share of mart DCC | 0.5683 |   |   |   |   |
|   | Net change to line 16 case-incurred | -2,792,709.92 |   |   |   |   |
| Why the mart is a month behind. Corvane's file for a month arrives about the 20th of the next month (interface IF-04). The Schedule P refresh ran on January 8, 2026 and was not repeated, so it held November balances. The ledger takes workers' compensation from the mart (IF-06) and shows the same … |   |   |   |   |   |   |
| Limit. The trial extract gives fees at 12/31/2025 only. We assume that fees on the 1,380 claims did not change in December. 1,039 of those claims agree to the mart to the cent, fee included, which supports this. The full extract will give dated fee transactions. |   |   |   |   |   |   |
| Classification. Defense counsel and medical bill review are DCC. Claim handling fees are adjusting and other expense. The reclassification does not change total loss and loss adjustment expense; it does change the loss and DCC triangles. |   |   |   |   |   |   |

**Sheet: Ceded**

| Casualty excess of loss: cessions by mart year and by loss year |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lines 05.2, 17.1 and 19.4. Treaties are on a losses-occurring basis and DCC is included. ReCede takes the treaty year from mart ACC\_YR (IF-09). |   |   |   |   |   |   |   |   |   |   |   |
| Treaty years |   |   | Retention | Upper limit |   |   |   |   |   |   |   |
| 2016-2019 and prior |   |   | 250000 | 5000000 |   |   |   |   |   |   |   |
| 2020-2022 |   |   | 500000 | 5000000 |   |   |   |   |   |   |   |
| 2023-2025 |   |   | 750000 | 5000000 |   |   |   |   |   |   |   |
| Measure |   |   | At mart year | At loss year | Change |   |   |   |   |   |   |
| Ceded case-incurred |   |   | 29,982,212.82 | 31,306,718.40 | 1,324,505.58 |   |   |   |   |   |   |
| of which ceded paid |   |   | 20,190,881.47 | 21,373,785.39 | 1,182,903.92 |   |   |   |   |   |   |
| of which ceded case |   |   | 9,791,331.35 | 9,932,933.01 | 141602 |   |   |   |   |   |   |
| Claims ceding |   |   | 98 | 101 | 3 |   |   |   |   |   |   |
| Claims given the wrong retention |   |   |   | 357 |   |   |   |   |   |   |   |
| Claims where the cession changes |   |   |   | 8 |   |   |   |   |   |   |   |
| The claims where the cession changes |   |   |   |   |   |   |   |   |   |   |   |
| Claim | Line | Loss date | Report date | Retention, mart year | Retention, loss year | Paid loss + DCC | Case loss + DCC | Ceded incurred, mart year | Ceded incurred, loss year | Change, incurred | Change, paid |
| A20-10313 | 17.1 | 2018-07-27 | 2020-02-22 | 500000 | 250000 | 502671 | 0 | 2670.96 | 252671 | 250000 | 250000 |
| A20-10382 | 17.1 | 2019-12-18 | 2020-03-06 | 500000 | 250000 | 686820 | 0 | 186820 | 436820 | 250000 | 250000 |
| A20-10457 | 17.1 | 2018-11-27 | 2020-03-18 | 500000 | 250000 | 869422 | 0 | 369422 | 619422 | 250000 | 250000 |
| A21-10107 | 17.1 | 2019-11-24 | 2021-01-19 | 500000 | 250000 | 84620.7 | 175700 | 0 | 10320.7 | 10320.7 | 0 |
| A21-10399 | 17.1 | 2019-12-28 | 2021-03-15 | 500000 | 250000 | 252022 | 0 | 0 | 2021.62 | 2021.62 | 2021.62 |
| A22-10934 | 17.1 | 2019-09-18 | 2022-06-18 | 500000 | 250000 | 430882 | 133200 | 64082.3 | 314082 | 250000 | 180882 |
| A23-10103 | 05.2 | 2022-12-23 | 2023-01-18 | 750000 | 500000 | 851900 | 816900 | 918800 | 1,168,800.14 | 250000 | 250000 |
| A23-10335 | 05.2 | 2022-12-14 | 2023-03-08 | 750000 | 500000 | 464363 | 97800 | 0 | 62163.3 | 62163.3 | 0 |
| Total |   |   |   |   |   | 4,142,700.80 | 1223600 | 1,541,795.22 | 2,866,300.80 | 1,324,505.58 | 1,182,903.92 |
| Check to all claims |   |   |   |   |   |   |   |   |   | 0 | 0 |
| These are our recomputations, not ReCede output; no ReCede trial extract was supplied. The understatement is an amount the Group may be able to bill, so it runs in the Company's favor once corrected. Each claim is treated as one occurrence. The three cessions recomputed during the walkthrough used … |   |   |   |   |   |   |   |   |   |   |   |
| Not covered: line 17.2 and workers' compensation, which are ceded under separate contracts we have not seen. Both take ACC\_YR and amounts from the same mart, so the same errors reach them. The contracts are in the data request. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Uncollected prem**

| Commercial direct bill: uncollected premium over 90 days, aged from the contract due date |   |   |   |   |
|---|---|---|---|---|
| BP-470 ages from the date of the last invoice. Re-invoicing a past-due account starts the count again. |   |   |   |   |
|   | As-of date | 2025-12-31 |   |   |
|   | Days past due beyond which the installment is nonadmitted | 90 |   |   |
| Ref | Item | Open items | Amount | Basis |
| a | Nonadmitted by the Company (BP-470, OVER 90) | 38 | 249388 | Agrees to file 10, SR-25-22: 38 items, 249,387.51 |
| b | Less items in OVER 90 that are 90 days or less past due | -12 | -72629.7 | Invoices go out about 20 days before the due date, so age from invoice date overstates |
| c | Add items over 90 days past due that BP-470 shows in a younger bucket | 73 | 470922 | All of these were re-invoiced at least twice |
| d | Installments over 90 days past the contract due date | 99 | 647680 | a + b + c |
| e | Add installments on the same policies not yet due | 80 | 401550 | Future installments recorded on a policy with an installment over 90 days due |
| f | Add installments on the same policies 1 to 90 days past due | 50 | 150051 | Later installments on the same policies. All fall after the first overdue installment |
| g | Nonadmitted, recomputed | 229 | 1,199,281.57 | d + e + f |
| h | Understatement of nonadmitted premium |   | 949894 | g less a. Reduces surplus, before tax |
| i | Same, on the narrower reading (d + e only) |   | 799843 | If only installments not yet due count as future installments |
| j | Policies with an installment over 90 days due | 66 |   |   |
| BP-470 bucket against age from contract due date (amounts) |   |   |   |   |
|   | BP-470 bucket | Open items | Open balance | of which over 90 days past the contract due date |
|   | NOT DUE | 2183 | 9,454,779.41 | 0 |
|   | 0-30 | 94 | 493233 | 257764 |
|   | 31-60 | 174 | 927763 | 212294 |
|   | 61-90 | 20 | 129561 | 863.54 |
|   | OVER 90 | 38 | 249388 | 176758 |
|   | Total | 2509 | 11,254,723.53 | 647680 |
| Rule applied, from our understanding of SSAP No. 6: if an installment is over ninety days due, that amount and all future installments recorded on the policy are nonadmitted. We gave no credit for related unearned premium, which follows the Company's own treatment of BP-470. Please confirm both … |   |   |   |   |
| The open-item records themselves appear usable. Balances agree to BP-470 in every bucket. Contract due dates still need to be traced to policies on a sample. |   |   |   |   |

… (9 more sheets in the original file: Other tie-outs, Change log, Draft request review, Assumptions, D1\_ClaimVista, D2\_CompTrack, D3\_Mart, D4\_BillPoint, D5\_ChangeLog)

## 2\_Memorandum\_to\_Department.docx

[Open the file](output/2_Memorandum_to_Department.docx) · Word document, 75 KB

**Brannock Whitlow LLP**

**MEMORANDUM**

**To:** Fatima Nelson, Supervising Examiner, Illinois Department of Insurance

**From:** Marilyn Perez, Examiner-in-Charge

**Date:** August 14, 2026

**Subject:** Prairie Meridian Insurance Group as of December 31, 2025: use of the Company's data, and three decisions needed by August 21

We recommend that the examination take claim data from the systems where claims are recorded, and not from the Company's data warehouse. The Company would prefer us to use the warehouse. But the warehouse is the source of Schedule P, and our trial shows that it holds 1,325 commercial claims in the wrong accident year. The Company's controls have not found this because they compare Schedule P with the warehouse it came from.

The work fits within the approved 520 hours if two lower-risk procedures are limited. We are not asking for more hours.

#### Decisions we need from you by Friday, August 21

1.  **Preserve the old claims system.** CLM/400 is the only dated record of commercial claim payments and reserves before November 13, 2023. The computer goes back to its lessor on September 30, and the Company plans no archive. The same computer holds PMS/400, the older policy system. Please write to the Company directing it to keep a complete, readable copy of both until the Department releases it. Our data request asks for this too, but a direction from the Department will carry more weight. The CIO has said he would look at a written request.

2.  **Agree to a limited scope for two procedures.** For journal entries (moderate risk), we would test only manual and top-side entries to the reserve, premium and ceded accounts. For intercompany pooling (low risk), we would recompute only the year-end settlement. Your planning memorandum of June 24 permits both where the reasons are documented. The reasons are given under "Effect on the examination" below.

3.  **Agree that we raise the Schedule P errors with the Company now.** We recommend doing so in the week of August 24, and asking the Company to tell its appointed actuary, who received the same figures on January 15. The alternative is to wait until we have full data in late September. That would give firmer figures but leave the Company less time to correct them. We suggest that you decide whether to require a corrected Schedule P after we report on the full data, in the week of October 5.

#### What the trial data showed

The Company supplied trial extracts for commercial lines. We compared every claim and every open premium installment in them. Tolerable error for this examination is \$3.0 million.

| **What is wrong**                                                                                                                                                                              | **Amount**                                                                 | **What it affects**                                                                      |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| **Accident year.** For claims converted from CLM/400, the warehouse uses the year the claim was reported, not the year of loss. For claims-made policies it does the opposite on newer claims. | \$79.5 million of losses on 1,325 claims; \$27.1 million net between years | Schedule P by year and the loss triangles. Totals by line do not change.                 |
| **Claim handling fees.** Fees paid to Corvane, the workers' compensation administrator, are counted as defense and cost containment.                                                           | \$3.9 million, or 57% of the workers' compensation amount                  | Workers' compensation triangles and the split of expense. Total expense does not change. |
| **Workers' compensation cut-off.** Schedule P and the ledger hold November balances. The December file arrived after the January 8 refresh.                                                    | \$1.1 million understated, of which \$0.6 million is case reserves         | Losses and reserves. Reduces surplus unless the bulk reserve already covers it.          |
| **Ceded losses.** The reinsurance system takes its treaty year from the warehouse, so it applies too high a retention.                                                                         | \$1.3 million understated on 8 claims                                      | Reinsurance recoverable. Runs in the Company's favor.                                    |
| **Overdue premium.** The aging report counts from the last invoice. Sending a new invoice makes an old debt look current.                                                                      | \$0.9 million understated                                                  | Nonadmitted assets. Reduces surplus.                                                     |

The first two exceed tolerable error in the figures they affect. The other three change reported balances. Each is below tolerable error, and small against Group surplus of \$183.6 million. The chart shows what correcting the accident year does to the five property and liability lines. Reported losses fall by 22% for 2023 and by 20% for 2022, and \$12.2 million moves to years before 2016.

**Change in case-incurred loss and defense cost when the accident year is corrected**

(picture)

**These are estimates, not findings.** They cover commercial claims reported since January 1, 2016, before pooling and, except for the ceded line, before reinsurance. Personal lines were not in the trial. The overdue premium figure counts all later installments on a policy with one installment over 90 days due; on a narrower reading it is \$0.8 million. For claims-made policies we have used the year of report, which is how we read the annual statement instructions. We have not yet discussed any of this with the Company.

#### What we recommend using, and why

A system's records can be usable even when its controls are not. We would use the records below and prove them ourselves.

| **Procedure (risk)**            | **Data from**                   | **What we rely on**                                            | **Hours** |
|---------------------------------|---------------------------------|----------------------------------------------------------------|-----------|
| RV-1 Schedule P data (high)     | ClaimVista, CompTrack, CLM/400  | Ledger totals by line as a check, except workers' compensation | 54        |
| RV-2 Loss triangles (high)      | CLM/400, ClaimVista, CompTrack  | Nothing; each file is tied to balances                         | 62        |
| RV-3 Claim files (high)         | ClaimVista                      | Nothing; expanded sample                                       | 108       |
| RV-4 Corvane claims (high)      | CompTrack, at Corvane           | Nothing; expanded sample on site                               | 64        |
| PR-1 Premium (moderate)         | Warehouse premium data          | Policy-system registers, printed before the warehouse load     | 56        |
| PR-2 Overdue premium (moderate) | BillPoint open items            | Open balances, not the aging report                            | 28        |
| RI-1 Ceded losses (moderate)    | ReCede, with our own loss dates | ReCede's arithmetic, not its treaty year                       | 60        |
| IN-1 Investments (moderate)     | CustodyOne                      | Service auditor's report, after evaluation                     | 26        |
| GL-1 Journal entries (moderate) | Ledgerline                      | Ledger totals. Limited scope                                   | 30        |
| RP-1 Pooling (low)              | Pooling workbook                | Pool percentages, once agreed to the agreement. Limited scope  | 10        |
| **Total**                       |                                 |                                                                | **498**   |

**ClaimVista (current claims system).** Since a new release tool came into use in July 2025, developers have put 31 of 48 changes into production themselves. The Company told us this could not happen. Two of those changes concern the payment authority check for commercial liability. One turned it from a stop to a warning on August 22, 2025. The other turned it back on November 6, 76 days later. We will sample payments from that period separately.

**Corvane (workers' compensation).** The service auditor's report is clean, but it covers a different claims platform from the one that holds this Company's claims. It gives us no assurance, so we will draw the sample from CompTrack and test it on site from October 19.

**Warehouse premium data.** The errors above are in the claims side of the warehouse. The premium side was not part of the 2023 rebuild, and it agrees with registers printed by the policy systems, apart from one explained policy of \$1,412. We can use it.

**CustodyOne (investments).** The service auditor's report covers the right platform for nine months of 2025, and a management letter covers the other three. Relying on it saves 24 hours.

**Internal audit.** The 2025 review of the warehouse was rated Effective. Its test agreed the warehouse to Schedule P and the ledger. Schedule P is drawn from the warehouse, the ledger has no accident year, and workers' compensation reaches the ledger through the warehouse. The test could not have found these errors, and we place no weight on it.

#### Effect on the examination

**Hours.** The plan uses 498 hours, plus 16 for review and status meetings. Six remain for a repeated extract. With no limits on scope, the work would exceed the contract by 24 hours.

**What we would give up.** We would not test journal entries to accounts other than reserves, premium and ceded balances, or recompute pooling for the first three quarters. We chose these because we have seen no sign of error in either. Limiting reinsurance instead would also fit the hours, but we already know of an error there.

**Calendar.** Draft report and fieldwork dates do not change, but the extracts must come earlier than planned. One programmer can extract from CLM/400. He leaves on September 18 and has 76 hours for us before then; we need 52. Older payment detail in ClaimVista goes to storage on September 5. Corvane deletes its December 31 reserve image on September 30. No extracts are run from September 28 to October 16. The request therefore goes out today, with the first deliveries due August 21.

**What may still be missing.** Corvane overwrites reserves, so workers' compensation reserves for year-ends 2019 to 2022 may survive only in old monthly files or in summary form. Paid triangles are not affected. If we find a gap, we will tell you and the Department's actuary before the triangles are delivered in the week of October 5.

This memorandum includes matters that we have not raised with the Company, including staffing. Please do not forward it.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Marilyn Perez, Examiner-in-Charge

## 3\_Data\_Request\_to\_Company.docx

[Open the file](output/3_Data_Request_to_Company.docx) · Word document, 46 KB

**Brannock Whitlow LLP**

**Data request**

**To:** Agnieszka Wheeler, Internal Audit, Prairie Meridian Insurance Group

**From:** Marilyn Perez, Examiner-in-Charge, for the Illinois Department of Insurance

**Date:** August 14, 2026

**Subject:** Financial condition examination as of December 31, 2025, contract FE-26-0117: data files and records

Dear Ms. Wheeler,

Thank you for the trial extracts. This request covers the full files for the examination. It lists 18 items, due between August 21 and September 11. The dates follow the lead times in your application inventory (Rev. 3) and finish before the third-quarter close.

We know that the Company would prefer to supply everything from the Meridian Data Warehouse. We will use it for premium. For claims we need dated transactions and other detail that the warehouse does not hold, so those items come from the claims systems.

#### 1. Please arrange these three things first

1.  **By August 28: keep ClaimVista payment detail online.** The annual storage job is scheduled for September 5 and would move payment rows on claims closed more than 24 months. Please hold commercial claims out of the job, or postpone it, until we accept items 4 to 6.

2.  **By September 4: keep Corvane's December 31, 2025 month-end image.** It is due to be deleted on September 30, 2026. Please ask Corvane to keep it until we accept items 8 and 9, and to confirm this in writing.

3.  **By September 11: preserve CLM/400 and PMS/400.** The partition lease ends on September 30, 2026. Before the partition or its tapes are released, please make a complete copy of the data files of both systems, with record layouts and code tables, in a form that can be read without the IBM i. Please keep the copy until the Department releases it. By September 11, please send us a note of what will be copied, in what format, where it will be held and who is responsible. If this cannot be done by September 30, please tell us at once so that an extension of the lease can be considered.

#### 2. Items and due dates

| **Item** | **File**                                            | **Source owner**                          | **Due 2026** |
|----------|-----------------------------------------------------|-------------------------------------------|--------------|
| 1        | CLM/400: claim master                               | Systems Programming                       | Aug 28       |
| 2        | CLM/400: payment and recovery transactions          | Systems Programming                       | Sep 4        |
| 3        | CLM/400: reserve transactions                       | Systems Programming                       | Sep 11       |
| 4        | ClaimVista: claims                                  | Claims Systems                            | Aug 28       |
| 5        | ClaimVista: payment and recovery transactions       | Claims Systems                            | Aug 28       |
| 6        | ClaimVista: reserve transactions                    | Claims Systems                            | Aug 28       |
| 7        | ClaimVista: payment authority settings, 2025        | Claims Systems                            | Aug 28       |
| 8        | CompTrack: claims and reserves at 12/31/2025        | Corvane                                   | Sep 4        |
| 9        | CompTrack: payment transactions                     | Corvane                                   | Sep 4        |
| 10       | Workers' compensation reserves at earlier year-ends | Data Warehouse; Corvane                   | Sep 4        |
| 11       | MDW: claims mart and snapshots                      | Data Warehouse                            | Aug 21       |
| 12       | MDW: premium mart                                   | Data Warehouse                            | Aug 21       |
| 13       | Policy registers AT-REG-1231 and PM-REG-1231        | Underwriting Systems; Systems Programming | Aug 28       |
| 14       | Schedule P and pooling workbooks                    | Statutory Reporting                       | Aug 21       |
| 15       | BillPoint: open items and later cash                | Premium Accounting                        | Aug 28       |
| 16       | ReCede: cessions and treaties                       | Reinsurance Accounting                    | Aug 28       |
| 17       | Ledgerline: trial balance and journal entries       | Statutory Reporting                       | Aug 28       |
| 18       | CustodyOne: holdings and service auditor's report   | Treasury                                  | Aug 28       |

Please send each file when it is ready; do not wait for the others. **If work has to be put in order, take items 1 to 3 first, then 4 to 6, then 8 and 9.** For items 1 to 3 we estimate about 52 hours of programming. Please schedule it to start on Monday, August 24.

We will tell you within three business days of receipt whether a file is accepted. If something has to be run again, we need the new CLM/400 file by September 18 and any other new file by September 25. For CompTrack that is shorter than the usual 15 business days, so please ask Corvane to agree to it now.

#### 3. How to prepare every file

- **Format.** Pipe-delimited text (\|), UTF-8, one header row using the field names below, one row for each record. No subtotals or page breaks.

- **Dates** as YYYY-MM-DD. Leave an unknown date empty; please do not fill it with another date.

- **Amounts** as plain numbers with two decimals, no commas or currency signs. Payments positive, recoveries negative, in the transaction files.

- **Codes and numbers** as text. Keep leading zeros (line 05.1, not 5.1) and claim and policy numbers exactly as the system holds them.

- **No conversion or derivation.** Send values as the source system stores them. If a field we list does not exist, leave the column empty and say so. If it has another name, use ours and tell us yours.

- **File name:** item number, system and date of run, for example 02_CLM400_PAYMENTS_20260904.txt.

- **Control sheet with each file:** record count, total of each amount field, date and time of run, the selection statement or program used, the name of the person who ran it, and any record left out.

- **Code lists:** one for each coded field (status, transaction type, reserve type, expense type, source).

- **Personal information:** please leave out Social Security numbers, dates of birth, claimant names, addresses and medical details. The claim number is enough.

- **Delivery:** through the secure file exchange. Please do not send data by email.

Companies and lines: unless an item says otherwise, include PMM, PMC and KIC on a direct basis, before pooling and reinsurance. All balances are as of December 31, 2025.

#### 4. The items in detail

##### Item 1. CLM/400: claim master (due August 28)

**Include** every PMM and PMC commercial claim that was open at any time on or after January 1, 2016, or had a payment, recovery or reserve transaction on or after that date. Include claims closed without payment, claims that were reopened, and claims that were not converted to ClaimVista. Do not limit by date of loss.

| **Field**                              | **Meaning**                                                                                          |
|----------------------------------------|------------------------------------------------------------------------------------------------------|
| claim_no, co_cd, asl                   | Claim number, company, annual statement line. If ClaimVista uses a different number, add cv_claim_no |
| policy_no, policy_form                 | Policy number and base form                                                                          |
| loss_dt, rpt_dt                        | Date of loss from the claim master; date first reported                                              |
| status, close_dt, reopen_dt            | At November 12, 2023; latest date of each                                                            |
| occurrence_id, cat_cd                  | Occurrence number, if the system links claims; catastrophe code                                      |
| paid_loss_tot, paid_dcc_tot, recov_tot | Cumulative amounts at November 12, 2023                                                              |
| case_loss, case_dcc                    | Reserve at November 12, 2023                                                                         |
| conv_ind                               | Y if converted to ClaimVista, otherwise N with the reason                                            |

##### Item 2. CLM/400: payment and recovery transactions (due September 4)

**Include** every payment, void, reissue, recovery and adjustment on the claims in item 1, from the opening of the claim to November 12, 2023. Please start from the first transaction, even where it is before 2016.

| **Field**             | **Meaning**                                                                  |
|-----------------------|------------------------------------------------------------------------------|
| claim_no, trans_id    | Claim number; unique transaction number                                      |
| trans_dt, post_dt     | Date of payment or recovery; date posted, if different                       |
| trans_type            | Payment, void, reissue, salvage, subrogation, deductible, adjustment         |
| loss_exp_cd, exp_type | Loss or expense; expense type (defense counsel, expert, adjusting and so on) |
| amount                | Signed amount                                                                |
| user_id               | User who entered it                                                          |

**Check before sending.** For each converted claim, total loss and defense cost payments, before recoveries, should equal conv_bal_paid in ClaimVista. For the claims in the trial extract that is 6,313 claims and \$210,863,750.63. Please list any claim that does not agree.

##### Item 3. CLM/400: reserve transactions (due September 11)

**Include** every reserve set-up, change and closing entry on the claims in item 1, from the opening of the claim to November 12, 2023.

| **Field**                    | **Meaning**                                                                             |
|------------------------------|-----------------------------------------------------------------------------------------|
| claim_no, trans_id, trans_dt | Claim number; unique transaction number; date of change                                 |
| res_type                     | Loss or defense and cost containment; other types if held                               |
| change_amt, balance_after    | Signed change; reserve after the change. If balance_after is not stored, leave it empty |
| user_id                      | User who entered it                                                                     |

**Check before sending.** The sum of changes for each claim should equal the case reserves in item 1.

##### Item 4. ClaimVista: claims (due August 28)

**Include** all companies, commercial and personal lines, and all record types, including notice records (clm_typ_cd = N). Select every claim that was open at any time on or after January 1, 2016, or had a transaction on or after that date. Balances at December 31, 2025.

| **Field**                                                                                                                                                                          | **Meaning**                                                                                                                |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| claim_no, co_cd, asl, policy_no, policy_form, clm_typ_cd, loss_dt, rpt_dt, status, close_dt, conv_ind, conv_bal_paid, paid_loss, paid_dcc, recov_amt, case_loss, case_dcc, ext_ref | The 18 fields of the trial extract, in the same order and with the meanings in your inventory (tab "Trial extract fields") |
| occurrence_id, cat_cd                                                                                                                                                              | Occurrence number, if linked; catastrophe code                                                                             |
| reopen_dt                                                                                                                                                                          | Latest reopening date                                                                                                      |
| office_cd, adjuster_id                                                                                                                                                             | Handling office; adjuster at December 31, 2025                                                                             |

**Check before sending.** For commercial claims reported from January 1, 2016, the file should give the trial totals: 8,149 records (8,120 claims and 29 notices), paid_loss \$262,350,317.57, paid_dcc \$47,866,908.84, recov_amt \$4,032,458.29, case_loss \$66,657,025.00 and case_dcc \$13,887,775.00.

##### Item 5. ClaimVista: payment and recovery transactions (due August 28)

**Include** (a) commercial lines: all transactions from November 13, 2023 to December 31, 2025, including the conversion balance entries; and (b) personal lines: all transactions from January 1 to December 31, 2025.

| **Field**                                | **Meaning**                                                                              |
|------------------------------------------|------------------------------------------------------------------------------------------|
| claim_no, trans_id, trans_dt, post_dt    | Claim number; unique transaction number; payment date; posting date                      |
| trans_type                               | Payment, void, reissue, salvage, subrogation, deductible, adjustment, conversion balance |
| loss_exp_cd, exp_type                    | Loss or expense; expense type                                                            |
| amount                                   | Signed amount                                                                            |
| coverage_cd                              | Coverage paid                                                                            |
| payee_id, payee_type                     | Payee number; claimant, attorney, vendor and so on. No claimant names                    |
| desk_cd, entered_by                      | Claims desk; user who entered the payment                                                |
| authority_limit, approver_id, approve_dt | Limit of the user at the time; who approved it and when, if approval was needed          |
| edit_result                              | Result of edit PA-110 for the payment, if stored                                         |

##### Item 6. ClaimVista: reserve transactions (due August 28)

**Include** the same claims and periods as item 5. Fields: claim_no, trans_id, trans_dt, res_type, change_amt, balance_after, entered_by, approver_id, approve_dt. Please mark conversion entries. The sum of changes on each commercial claim should equal its case reserves in item 4.

##### Item 7. ClaimVista: payment authority settings (due August 28)

**Please supply** (a) the table of payment and reserve authority limits for each user and desk during 2025, with the date each limit began and ended; and (b) the settings of edit PA-110 for each desk during 2025, with the same dates. A system report or screen print with the run date is acceptable.

##### Item 8. CompTrack: claims and reserves at December 31, 2025 (due September 4)

**Include** every KIC claim on the platform, whatever its date of loss. Take reserves from the December 31, 2025 month-end image, not the current balance.

| **Field**                                                                                                                   | **Meaning**                                                                                   |
|-----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| ct_claim, juris, loss_dt, rpt_dt, status, paid_ind, paid_med, exp_legal, exp_medcc, exp_admin, case_ind, case_med, case_exp | The 13 fields of the trial extract, in the same order and with the meanings in your inventory |
| policy_no, employer_id                                                                                                      | KIC policy number; employer number                                                            |
| close_dt, reopen_dt                                                                                                         | Latest date of each                                                                           |
| adjuster_id, office_cd                                                                                                      | Corvane adjuster and office at December 31, 2025                                              |
| claim_type                                                                                                                  | Medical only, indemnity, other                                                                |

**Check before sending.** The trial extract had 1,400 claims, paid_ind \$17,648,140.15, paid_med \$19,586,856.62, exp_legal \$2,038,585.64, exp_medcc \$975,754.43, exp_admin \$3,971,955.00 and case reserves of \$9,123,250.00 in total. Please explain any difference.

##### Item 9. CompTrack: payment transactions (due September 4)

**Include** every payment, void and recovery on the claims in item 8, from the first transaction to December 31, 2025. Add transactions from January 1 to January 31, 2026 in a separate file.

| **Field**                           | **Meaning**                                                                                                                                         |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| ct_claim, trans_id, trans_dt        | Claim number; unique transaction number; payment date                                                                                               |
| category                            | Indemnity, medical, defense counsel, medical bill review and network, claim handling and adjusting fee, other. Keep each fee as its own transaction |
| amount                              | Signed amount                                                                                                                                       |
| payee_id, payee_type                | Payee number and type. No claimant names                                                                                                            |
| entered_by, approver_id, approve_dt | User who entered it; who released it and when, if release was needed                                                                                |
| authority_limit                     | Limit of the user at the time, if stored                                                                                                            |

**Check before sending.** For each claim, the sum by category to December 31, 2025 should equal item 8.

##### Item 10. Workers' compensation reserves at earlier year-ends (due September 4)

We need case reserves by claim at December 31 of each year from 2019 to 2024. We understand that CompTrack keeps only the current balance. Please supply, for each year-end, whatever is held: the December bordereau as received by the Company, Corvane's own copy, or a year-end reserve report. If nothing is held for a year, please say so in writing. Fields: ct_claim, status, case_ind, case_med, case_exp, and the date of the balances.

##### Item 11. MDW: claims mart and snapshots (due August 21)

**Please supply as separate files:**

> \(a\) Table CLM_FACT, all lines and all fields in mapping specification MDW-SPEC-014, in the version read by the January 8, 2026 Schedule P refresh. Please say which snapshot or load that was. For the trial scope the file should give 9,500 claims and \$426,814,190.85 of paid and case amounts.
>
> \(b\) The month-end snapshots of January 31, 2024, January 31, 2025 and January 31, 2026, for LOAD_SRC = CT only.
>
> \(c\) Table STG_CORV_BDX, every period still held. Please list the periods.

##### Item 12. MDW: premium mart (due August 21)

**Include** all companies, all lines and both policy systems: every policy transaction with written premium in 2025, and every policy with unearned premium at December 31, 2025. One row for each policy, line and transaction. Add policy CPK4471926 as loaded on January 2, 2026 in a separate file.

| **Field**                          | **Meaning**                                                                                                       |
|------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| policy_no, co_cd, asl, state       | Policy number, company, annual statement line, state                                                              |
| source_sys                         | Atlas PAS or PMS/400                                                                                              |
| eff_dt, exp_dt                     | Policy effective and expiry dates                                                                                 |
| trans_dt, trans_eff_dt, trans_type | Processing date; effective date of the transaction; new, renewal, endorsement, cancellation, reinstatement, audit |
| written_prem                       | Written premium of the transaction, signed                                                                        |
| unearned_prem                      | Unearned premium at December 31, 2025                                                                             |
| earning_method                     | Daily, monthly or other                                                                                           |

**Check before sending.** Totals should agree to workpaper SR-25-18: \$156,787,019.47 written and \$65,255,163.01 unearned.

##### Item 13. Policy registers (due August 28)

**Please supply** registers AT-REG-1231 (Atlas PAS) and PM-REG-1231 (PMS/400) complete and unaltered, as printed at 23:40 on December 31, 2025, with policy detail if the print has it. PDF or print files are acceptable. If only totals were kept, please tell us by August 21. Please also confirm that PM-REG-1231 will be kept after September 30.

##### Item 14. Schedule P and pooling workbooks (due August 21)

> \(a\) SchP_Cube.xlsx: the copy refreshed on January 8, 2026, and every year-end copy held for earlier years. Keep queries and formulas in place.
>
> \(b\) Workpapers SR-25-31 and SR-25-33 with their support, and the triangles sent to the appointed actuary on January 15, 2026.
>
> \(c\) PoolCalc.xlsx at December 31, 2025, the pooling agreement with all amendments, and evidence of the year-end settlement.

##### Item 15. BillPoint: open items and later cash (due August 28)

**Please supply three files** for commercial direct-bill policies: (a) all open installments at December 31, 2025; (b) every invoice issued on those installments; and (c) cash, credits, cancellations and write-offs applied to them from January 1 to July 31, 2026. Please add report BP-470 as run on December 31, 2025.

| **Field**                                                                                                                 | **Meaning**                                                                                   |
|---------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| \(a\) policy_no, eff_dt, pay_plan, inst_no, inst_due_dt, inst_amt, open_bal, last_inv_dt, reinv_cnt, age_days, age_bucket | The 11 fields of the trial extract, in the same order and with the meanings in your inventory |
| \(a\) co_cd, asl, policy_status, cancel_dt                                                                                | Company; line; policy status and cancellation date, if any                                    |
| \(b\) policy_no, inst_no                                                                                                  | Policy and installment                                                                        |
| \(b\) invoice_no, invoice_dt, invoice_amt                                                                                 | One row for each invoice, including re-invoices                                               |
| \(c\) policy_no, inst_no, trans_dt, trans_type, amount                                                                    | One row for each item applied                                                                 |

**Check before sending.** File (a) should have 2,509 items and an open balance of \$11,254,723.53.

##### Item 16. ReCede: cessions and treaties (due August 28)

**Include** every claim with a ceded paid or case amount at December 31, 2025, under every contract, including those for line 17.2 and workers' compensation.

| **Field**                                               | **Meaning**                             |
|---------------------------------------------------------|-----------------------------------------|
| claim_no, co_cd, asl, acc_yr                            | As held in ReCede                       |
| treaty_id, treaty_year                                  | Contract and treaty year applied        |
| gross_paid, gross_case                                  | Amounts to which the treaty was applied |
| retention, upper_limit                                  | As applied                              |
| ceded_paid, ceded_case                                  | Total ceded                             |
| reinsurer_id, share_pct, reinsurer_paid, reinsurer_case | One row for each reinsurer              |
| bill_dt, bill_amt, collected_dt, collected_amt          | Billing and collection to July 31, 2026 |

**Please add** signed copies, with endorsements, of the casualty excess contracts for treaty years 2016 to 2025 and of the contracts covering line 17.2 and workers' compensation.

##### Item 17. Ledgerline: trial balance and journal entries (due August 28)

> \(a\) Statutory trial balance by company and line at December 31, 2025, and the chart of accounts.
>
> \(b\) All 2025 entries to accounts for loss and loss expense paid, case reserves (including 2110), other loss reserves, written and unearned premium, and ceded premium, losses and recoverables. Include any entry dated in 2026 but recorded for 2025, and any top-side entry made outside the ledger.

| **Field**                                | **Meaning**                                                   |
|------------------------------------------|---------------------------------------------------------------|
| journal_id, line_no, co_cd, account, asl | Entry, line, company, account, annual statement line          |
| entry_dt, effective_dt, period           | Date entered; effective date; accounting period               |
| amount, description                      | Debit positive, credit negative; text of the entry            |
| source_cd                                | Manual, top-side or automated feed, with the name of the feed |
| prepared_by, approved_by, approve_dt     | Users and date                                                |

**Check before sending.** For each account, opening balance plus entries should equal the closing trial balance. Please list the accounts you included.

##### Item 18. CustodyOne: holdings and service auditor's report (due August 28)

> \(a\) Holdings at December 31, 2025 by company: CUSIP, description, par or shares, cost, amortized cost, statement value, fair value, price source, accrued income and custodian account.
>
> \(b\) The custodian's own statements at December 31, 2025.
>
> \(c\) The full Northbridge SOC 1 report for the period to September 30, 2025, with the January 9, 2026 letter.
>
> \(d\) Treasury's monthly comparisons to custodian statements for October to December 2025 and the fourth-quarter user access review, if not already in IT-11.

#### 5. Questions to answer in writing (due August 28)

**Q1.** Which claims platform or platforms have held KIC workers' compensation claims since April 2019? If claims were moved, when, and did they move with dated history or as balances? Does Corvane's SOC 1 report for 2025 cover the platform now in use? Please obtain Corvane's written reply.

**Q2.** Did KIC have workers' compensation claims with dates of loss before April 1, 2019? If so, who administers them and where are the records?

**Q3.** Where are personal-lines claims reported before June 2019? If they were brought into ClaimVista, was it with dated history or as balances?

**Q4.** Have earlier annual storage jobs already moved any payment rows needed for item 5? If so, please start the vendor restore now and tell us which claims are affected.

**Q5.** Are there claims or claim transactions for the three companies held in any system not named in this request?

#### 6. What comes next

By September 25 we will send lists of the claim and policy files that we wish to see, including those for our visit to Corvane on October 19. Please ask Corvane to set aside a workspace, read-only access to CompTrack, and a person to contact for that week.

If any item cannot be supplied as described, or a date cannot be met, please tell us by **Wednesday, August 19**. Please do not send a substitute without asking. Questions about this request can come directly to me at marilyn.perez@brannockwhitlow.com.

Thank you for your help.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Marilyn Perez  
Examiner-in-Charge, Insurance Regulatory Examinations  
Brannock Whitlow LLP, Chicago
