# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PI-26-03\_PolicyHarbor\_Mock2\_Testing.xlsx

[Open the file](output/PI-26-03_PolicyHarbor_Mock2_Testing.xlsx) · Excel workbook, 3.5 MB

**Sheet: Summary**

| PolicyHarbor Phase 1, Farm &amp; Rural: Mock 2 readiness |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Internal Audit workpaper PI-26-03. For the Steering Committee, July 22, 2026. Draft, subject to review. |   |   |   |   |   |   |   |
| NOT READY |   |   | Mock 2 meets 1 of the eight acceptance criteria. Four problems cause every failure. Under the Conversion Plan they must be corrected, and Mock 3 (August 8) run and passed, before the August 19 decision. The August 29 cutover is still possible, but the Plan has no later test date if Mock 3 fails. |   |   |   |   |
| Result for each criterion |   |   |   |   |   |   |   |
| No. | Criterion | Result | What we found |   |   |   |   |
| AC-1 | All in-scope policies loaded, nothing else | Not met | 29 of 4,173 in-scope policies did not load. 7 policies cancelled on June 29 and 30 loaded as active. |   |   |   |   |
| AC-2 | No duplicates | Met | 4,151 policies loaded, none of them twice. |   |   |   |   |
| AC-3 | Critical fields agree (100%) | Not met | Seven of eight fields agree on every policy. Endorsement premium is wrong on 48 Farmowners policies: credits to the insured loaded as charges. |   |   |   |   |
| AC-4 | Other fields agree (99.0%) | Not met | Six of seven fields pass. Pay plan agrees on only 93.8%: all 259 Farmowners policies on monthly bank draft loaded as direct bill. |   |   |   |   |
| AC-5 | Written premium by product (within 0.05%) | Not met | No product passes. Farmowners +0.68%, Country Homeowners −0.42%, Dwelling Fire −0.45%, Umbrella −0.17%. |   |   |   |   |
| AC-6 | Unearned premium by policy (99.5% within \$1.00) | Not met | 92.2% of policies are within \$1.00 of our own calculation. 323 are not. |   |   |   |   |
| AC-7 | Unearned premium by product (within 0.10%) | Not met | Three of four products fail. Farmowners passes at −0.02%, but only because its errors offset. Fixing the farm build alone would move it to −1.07%. |   |   |   |   |
| AC-8 | Mock 1 defects corrected (severity 1 and 2) | Not met | 5 of 7 are corrected. D-02 and D-07 are marked closed in the log but still fail on every Farmowners policy they apply to. |   |   |   |   |
| What has to be fixed before cutover |   |   |   |   |   |   |   |
| No. | Problem | Effect in Mock 2 |   |   | Fix, in time for Mock 3 on August 8 |   | Owner (proposed) |
| 1 | Farmowners was loaded with an old version of the conversion program | Credits on 48 policies became charges, overstating written premium by \$82,780 and unearned by \$53,272. 259 insureds would get paper bills and no bank draft. |   |   | Run the farm job on build 4.2.1 or later, as the other products were. Reopen Mock 1 defects D-02 and D-07 and prove both on farm policies. |   | Adaeze McDonald, Harborline |
| 2 | Endorsement premium is earned over the wrong period | Affects all 330 policies with an endorsement, in every product. Unearned premium is understated by a net \$23,245. Not in the Mock 1 defect log, and present in the current build. |   |   | Correct the calculation so each endorsement is earned from its own date (Plan 5.3). |   | Adaeze McDonald, Harborline |
| 3 | Two agencies are missing from the producer table | All 29 of their policies were rejected: \$78,412 of written and \$70,935 of unearned premium. Agents 0488 and 0491, first policies in May. |   |   | Rebuild the table from the current agency master. Run the reject report (CNV-910) with every load and clear it to zero. |   | Piotr Rogers |
| 4 | The policy status file was two days older than the policy file | 7 cancelled policies would go live as active: \$25,765 of written and \$12,768 of unearned premium. |   |   | Take both files at the same month-end point, July 31 for Mock 3. |   | Piotr Rogers |
| Does not hold up the rating: 31 insured names are cut off at 30 characters (D-08, accepted for Mock 2 on June 24). If Harborline has not fixed this by cutover, Policy Services has to correct them by hand. |   |   |   |   |   |   |   |
| Premium differences, PolicyHarbor minus PMS |   |   |   |   |   |   |   |
| Product |   | Policies in scope | Written premium, PMS (\$) | Difference (\$) | Unearned premium, PMS (\$) | Difference (\$) | Unearned difference, % |
| Farmowners |   | 1151 | 7331023 | 49890 | 3,672,304.40 | -839.21 | -0.0002 |
| Country Homeowners |   | 1625 | 3564002 | -15046 | 1,797,491.61 | -22272.8 | -0.0124 |
| Dwelling Fire |   | 970 | 982224 | -4373 | 502680 | -4637.43 | -0.0092 |
| Personal &amp; Farm Umbrella |   | 427 | 201844 | -338 | 100131 | -388.56 | -0.0039 |
| Total |   | 4173 | 12079093 | 30133 | 6,072,606.79 | -28138 | -0.0046 |
| The net unearned difference of \$28,138 hides larger errors in both directions. Before offsets, the four problems add up to \$160,219. Every difference is traced to a cause on the Premium Differences tab. |   |   |   |   |   |   |   |

**Sheet: Guide**

| Guide to this workpaper |   |   |
|---|---|---|
| PI-26-03.  For the reviewer: where each number comes from and what I relied on. |   |   |
| Background |   |   |
| PolicyHarbor replaces PMS, the AS/400 policy system, for the Farm &amp; Rural book on September 1, 2026. Harborline Software has done a second trial load (Mock 2, July 11) of the June 30, 2026 policies. Internal Audit tests that load against eight criteria in section 6 of the Conversion Plan and … |   |   |
| How to trace a number |   |   |
| Summary &gt; test tab &gt; Policy Test &gt; PMS Data or PH Data. Every step is a live formula. Example: the Farmowners written premium difference on Summary comes from Premium Differences E6. Its cause 3 piece (B16) adds up Policy Test column AS for line FO. Policy Test row n reads row n of PMS … |   |   |
| Tabs |   |   |
| Tab | What is in it | Source |
| Summary | Rating, result by criterion, fixes needed. The page for the Steering Committee. | Test tabs |
| AC-1 AC-2 | Missing, extra and duplicate policies, their causes, and agreement to the control report | Policy Test; CNV-900 |
| AC-3 AC-4 | 15 field tests by product | Policy Test; Crosswalk |
| Premium Differences | AC-5, AC-7 and the differences by product and cause | Policy Test; UPR-410 balances from the tie-out |
| AC-6 | Independent unearned premium, cause of the differences, worked examples | Policy Test |
| AC-8 | Retest of Mock 1 defects and suggested log entries | Policy Test; defect log |
| Exceptions | Policy-level list for Piotr and Adaeze | Policy Test, as values |
| Policy Test | All tests and the unearned premium calculation, one row per PMS record | PMS Data, PH Data, Crosswalk |
| PMS Data, PH Data, Crosswalk | The files I was given, unchanged | See below |
| Sources |   |   |
| Document | File | How I checked it |
| PMS extract | PMS\_INFORCE\_20260630.csv, created 06/30/26 23:40 | In-scope count and unearned premium agree to UPR-410 for all four products (AC-1 AC-2 column G; Premium Differences column E). |
| PolicyHarbor policy file | PolicyHarbor\_Mock2\_Policies\_20260630.csv | Count, written and unearned premium agree to CNV-900 (AC-1 AC-2 section D). |
| Conversion Plan | PolicyHarbor\_Conversion\_and\_Acceptance\_Plan\_v2.1.pdf | Scope 4.1, unearned premium 5.1 to 5.4, criteria 6, ratings 7, severity 8. |
| Crosswalk | PMS\_to\_PolicyHarbor\_Crosswalk\_v2.0.xlsx | Used as the rule for every field test. Its Producer table is out of date (AC-1 AC-2 section B). |
| Load control report | Mock2\_Load\_Control\_Report.txt (CNV-900) | Agrees to the file except for the 7 cancelled policies. |
| Mock 1 defect log | Mock1\_Defect\_Log.xlsx, as of 07/09/2026 | Retested on Mock 2 data. Log status was not relied on. |
| Unearned premium tie-out | GL\_Unearned\_Premium\_Tieout\_0626.xlsx, O. Burke 07/08/2026 | Balances relied on as reviewed by B. Ward. I also agreed the subledger balances to the extract. |
| Judgments and limits |   |   |
| Point | What I did | Why it matters |
| Populations | AC-3, AC-4 and AC-6 cover the 4,144 in-scope policies that loaded. AC-5 and AC-7 compare everything loaded (4,151) with everything in scope (4,173). | Missing and extra policies therefore show up in the dollar totals, not in the field tests. |
| "Within \$1.00" | A policy passes AC-6 if the difference is \$1.00 or less. | No policy falls between \$0.89 and \$1.09, so a stricter reading gives the same count. |
| Reject cause | Inferred from the data: all 29 rejects, and no loaded policies, belong to two agents missing from the table. | The control report does not name the field. CNV-910 should confirm it. |
| Cancelled policies cause | Inferred from the file times on CNV-900 and the cancellation dates in PMS. | Piotr should confirm how PMS.STATUS is scheduled. |
| Second mortgagees | Not tested. Neither file carries mortgagee details. | D-03 is corrected as to duplicates. Whether the second mortgagee is now on the policy is still open. |
| What was tested | The policy file only. I did not test bills, bank drafts, commissions or PolicyHarbor screens. | The effects on billing are what the loaded codes would do, not something I saw happen. |
| Owners and dates | Proposed by me from the roles in the Plan. Not yet agreed with Piotr, Adaeze or Policy Services. | Please settle these before the meeting. |
| Sign-off |   |   |
| Role | Name | Date |
| Prepared by | Ryan Simmons |   |
| Reviewed by | Anthony Lindqvist |   |
| Approved by | Beatriz Ward |   |

**Sheet: AC-1 AC-2**

| AC-1 Completeness and AC-2 Duplicates |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.1.  Whole population. Counts come from Policy Test; blue figures are typed from the source named beside them. |   |   |   |   |   |   |   |   |   |   |   |
| A. AC-1: are all in-scope policies loaded, and nothing else? |   |   |   |   |   |   |   |   |   |   |   |
| Product | PMS line | PMS records | Not in scope | In scope | In scope per UPR-410 (tie-out col. D) | Difference | In scope and loaded | In scope, not loaded | % loaded | Out of scope, loaded | Result |
| Farmowners | FO | 1204 | 53 | 1151 | 1151 | 0 | 1142 | 9 | 0.9922 | 2 | Not met |
| Country Homeowners | HO | 1720 | 95 | 1625 | 1625 | 0 | 1611 | 14 | 0.9914 | 4 | Not met |
| Dwelling Fire | DF | 1040 | 70 | 970 | 970 | 0 | 965 | 5 | 0.9948 | 1 | Not met |
| Personal &amp; Farm Umbrella | PU | 450 | 23 | 427 | 427 | 0 | 426 | 1 | 0.9977 | 0 | Not met |
| Total |   | 4414 | 241 | 4173 | 4173 | 0 | 4144 | 29 | 0.9931 | 7 | Not met |
| Scope rule (Plan 4.1): status A or PC, effective on or before June 30, 2026, expiring after June 30, 2026. The net difference in policy counts is only 22 because the 7 policies loaded in error partly hide the 29 that are missing. |   |   |   |   |   |   |   |   |   |   |   |
| B. Why 29 in-scope policies did not load |   |   |   |   |   |   |   |   |   |   |   |
| PMS agent number | In the crosswalk Producer table? | In-scope policies | Loaded | Not loaded | Written premium not loaded | PMS unearned premium not loaded | Earliest effective date |   |   |   |   |
| 0488 | No | 15 | 0 | 15 | 48791 | 43808.7 | 2026-05-12 |   |   |   |   |
| 0491 | No | 14 | 0 | 14 | 29621 | 27125.9 | 2026-05-16 |   |   |   |   |
| All other agents | Yes | 4144 | 4144 | 0 | 0 | 0 |   |   |   |   |   |
| Total |   | 4173 | 4144 | 29 | 78412 | 70934.6 |   |   |   |   |   |
| Cause: agents 0488 and 0491 write all 29 missing policies and are not in the Producer table, which was built from the agency master as of 04/30/2026. Their first policies are dated May 12 and 16. Every other code on the 29 policies is in the crosswalk. CNV-900 shows 29 rejects with E214 (reference … |   |   |   |   |   |   |   |   |   |   |   |
| C. Why 7 cancelled policies loaded as active |   |   |   |   |   |   |   |   |   |   |   |
| Cancellation processed (PMS CANDT) | PMS records, status C | Loaded in error | Written premium loaded | Unearned premium loaded |   |   |   |   |   |   |   |
| On or before June 28, 2026 | 137 | 0 | 0 | 0 |   |   |   |   |   |   |   |
| June 29, 2026 | 4 | 4 | 11524 | 4079.89 |   |   |   |   |   |   |   |
| June 30, 2026 | 3 | 3 | 14241 | 8688.39 |   |   |   |   |   |   |   |
| Total | 144 | 7 | 25765 | 12768.3 |   |   |   |   |   |   |   |
| Cause: CNV-900 shows the status file (PMS.STATUS) was created 06/28/26 22:15, two days before the policy extract (PMS.INFORCE, 06/30/26 23:40). Every cancellation processed after the status file was taken was loaded as ACTIVE; every earlier one was excluded correctly. |   |   |   |   |   |   |   |   |   |   |   |
| D. Agreement to the Load Control Report (CNV-900, run 07/11/26) |   |   |   |   |   |   |   |   |   |   |   |
|   | CNV-PERS per report | CNV-PERS per my count | Difference | CNV-FARM per report | CNV-FARM per my count | Difference | Explanation |   |   |   |   |
| Records read | 3210 | 3210 | 0 | 1204 | 1204 | 0 | Agrees. |   |   |   |   |
| Bypassed, not in scope | 183 | 188 | 5 | 51 | 53 | 2 | The 7 cancelled policies in section C: they should have been bypassed and were loaded. |   |   |   |   |
| Rejected (E214) | 20 | 20 | 0 | 9 | 9 | 0 | Agrees to the 29 missing policies in section B. |   |   |   |   |
| Policies loaded | 3007 | 3007 | 0 | 1144 | 1144 | 0 | Agrees. The file I tested is the file the report describes. |   |   |   |   |
| Written premium loaded | 4728313 | 4728313 | 0 | 7380913 | 7380913 | 0 | Agrees. |   |   |   |   |
| Unearned premium, both jobs (UPR-CALC) | 6,044,468.83 | 6,044,468.83 | 0 |   |   |   | Agrees. |   |   |   |   |
| E. AC-2: is any policy loaded more than once? |   |   |   |   |   |   |   |   |   |   |   |
| Test | Count | Result |   |   |   |   |   |   |   |   |   |
| PolicyHarbor records | 4151 |   |   |   |   |   |   |   |   |   |   |
| PMS policies found more than once in PolicyHarbor | 0 | Met |   |   |   |   |   |   |   |   |   |
| PolicyHarbor records with no PMS record | 0 |   |   |   |   |   |   |   |   |   |   |
| I also looked for one policy loaded under two numbers (same insured, product and effective date). Three pairs came up: DF-0071629 / DF-0072552, FO-0031890 / FO-0036267 and FO-0034320 / FO-0036423. Each pair is two separate policies in PMS, with different coverage limits and premiums. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AC-3 AC-4**

| AC-3 Critical fields and AC-4 Other fields |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.2.  Measured on the in-scope policies that loaded (Plan section 6). Each count adds up a test column in Policy Test. |   |   |   |   |   |   |   |   |   |   |
| A. AC-3: critical fields, 100% required |   |   |   |   |   |   |   |   |   |   |
| PolicyHarbor field | PMS field and crosswalk rule | Policies tested | Disagree FO | Disagree HO | Disagree DF | Disagree PU | Total disagree | % agree | Required | Result |
| EffectiveDate | EFFDT, CYYMMDD to date | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | Met |
| ExpirationDate | EXPDT, CYYMMDD to date | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | Met |
| TermMonths | TRMMO, moved as is | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | Met |
| PolicyStatus | STAT, Status table | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | Met |
| ProducerCode | AGTNO, Producer table | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | Met |
| BasePremium | BASPRM, moved as is | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | Met |
| EndorsementPremium | ENDPRM, signed (trailing minus = return) | 4144 | 48 | 0 | 0 | 0 | 48 | 0.9884 | 1 | Not met |
| EndorsementDate | ENDDT, blank if 0 | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | Met |
| Criterion result |   |   |   |   |   |   |   |   |   | Not met |
| B. AC-4: other fields, at least 99.0% required |   |   |   |   |   |   |   |   |   |   |
| PolicyHarbor field | PMS field and crosswalk rule | Policies tested | Disagree FO | Disagree HO | Disagree DF | Disagree PU | Total disagree | % agree | Required | Result |
| NamedInsured | INSNAM, full length | 4144 | 21 | 6 | 3 | 1 | 31 | 0.9925 | 0.99 | Met |
| County | CNTY, County table | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 0.99 | Met |
| FormCode | FORM, Form table | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 0.99 | Met |
| CoverageLimit | COVA x 1,000 | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 0.99 | Met |
| Deductible | DEDUCT, moved as is | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 0.99 | Met |
| PayPlan | PAYPLN, Pay plan table | 4144 | 259 | 0 | 0 | 0 | 259 | 0.9375 | 0.99 | Not met |
| BillTo | BILTO, Bill-to table | 4144 | 0 | 0 | 0 | 0 | 0 | 1 | 0.99 | Met |
| Criterion result |   |   |   |   |   |   |   |   |   | Not met |
| C. The two failures are confined to Farmowners, the only product loaded on the older build |   |   |   |   |   |   |   |   |   |   |
| What was tested | Load job and build (CNV-900) | Policies of this type | Loaded wrong | % wrong |   |   |   |   |   |   |
| Return-premium endorsements | CNV-FARM, build 4.1.7 | 48 | 48 | 1 |   |   |   |   |   |   |
| Return-premium endorsements | CNV-PERS, build 4.2.1 | 58 | 0 | 0 |   |   |   |   |   |   |
| Monthly EFT (pay plan E) | CNV-FARM, build 4.1.7 | 259 | 259 | 1 |   |   |   |   |   |   |
| Monthly EFT (pay plan E) | CNV-PERS, build 4.2.1 | 674 | 0 | 0 |   |   |   |   |   |   |
| Named insured passes for the book as a whole. All 31 differences are names cut at 30 characters (defect D-08, deferred). Farmowners has 21 of them; on its own that product would be at 98.2%, below the 99.0% line, but the Plan measures the field on the whole population. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Premium Differences**

| AC-5 Written premium, AC-7 Unearned premium, and differences by cause |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.3.  All loaded policies are compared with all in-scope PMS policies. Differences are PolicyHarbor minus PMS. |   |   |   |   |   |   |   |   |   |
| A. AC-5: total written premium by product |   |   |   |   |   |   |   |   |   |
| Product | PMS line | PMS in-scope written premium | PolicyHarbor written premium | Difference | % difference | Required within | Result |   |   |
| Farmowners | FO | 7331023 | 7380913 | 49890 | 0.0068 | 0.0005 | Not met |   |   |
| Country Homeowners | HO | 3564002 | 3548956 | -15046 | -0.0042 | 0.0005 | Not met |   |   |
| Dwelling Fire | DF | 982224 | 977851 | -4373 | -0.0045 | 0.0005 | Not met |   |   |
| Personal &amp; Farm Umbrella | PU | 201844 | 201506 | -338 | -0.0017 | 0.0005 | Not met |   |   |
| Total |   | 12079093 | 12109226 | 30133 | 0.0025 |   | Not met |   |   |
| B. Written premium difference by cause |   |   |   |   |   |   |   |   |   |
| Cause | Farmowners | Country Homeowners | Dwelling Fire | Personal &amp; Farm Umbrella | Total | Policies |   |   |   |
| 1. Rejected: agents 0488 and 0491 not in Producer table | -47192 | -25571 | -5311 | -338 | -78412 | 29 |   |   |   |
| 2. Cancelled June 29 and 30, loaded as active | 14302 | 10525 | 938 | 0 | 25765 | 7 |   |   |   |
| 3. Farm return premiums loaded as charges (D-02) | 82780 | 0 | 0 | 0 | 82780 | 48 |   |   |   |
| Total explained | 49890 | -15046 | -4373 | -338 | 30133 |   |   |   |   |
| Difference per section A | 49890 | -15046 | -4373 | -338 | 30133 |   |   |   |   |
| Unexplained | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| C. AC-7: total unearned premium by product |   |   |   |   |   |   |   |   |   |
| Product | PMS line | PMS subledger UPR-410 (tie-out col. E) | PMS extract, in scope (UPRAMT) | Extract minus UPR-410 | PolicyHarbor unearned premium | Difference, PolicyHarbor minus UPR-410 | % difference | Required within | Result |
| Farmowners | FO | 3,672,304.40 | 3,672,304.40 | 0 | 3,671,465.19 | -839.21 | -0.0002 | 0.001 | Met |
| Country Homeowners | HO | 1,797,491.61 | 1,797,491.61 | 0 | 1,775,218.85 | -22272.8 | -0.0124 | 0.001 | Not met |
| Dwelling Fire | DF | 502680 | 502680 | 0 | 498042 | -4637.43 | -0.0092 | 0.001 | Not met |
| Personal &amp; Farm Umbrella | PU | 100131 | 100131 | 0 | 99742.4 | -388.56 | -0.0039 | 0.001 | Not met |
| Total |   | 6,072,606.79 | 6,072,606.79 | 0 | 6,044,468.83 | -28138 | -0.0046 |   | Not met |
| The general ledger is \$1,284.00 higher than UPR-410 for Farmowners (account 2410-10). That is manual entry JE 0626-118 for an endorsement on FO0031548 keyed on July 2. It is not in the extract and not a conversion difference, and AC-7 is measured against UPR-410, so I have left it out. The … |   |   |   |   |   |   |   |   |   |
| D. Unearned premium difference by cause |   |   |   |   |   |   |   |   |   |
| Cause | Farmowners | Country Homeowners | Dwelling Fire | Personal &amp; Farm Umbrella | Total | Policies |   |   |   |
| 1. Rejected: agents 0488 and 0491 not in Producer table | -42459.9 | -23471.7 | -4707.58 | -295.41 | -70934.6 | 29 |   |   |   |
| 2. Cancelled June 29 and 30, loaded as active | 8392.21 | 4227.02 | 149.05 | 0 | 12768.3 | 7 |   |   |   |
| 3. Farm return premiums loaded as charges (D-02) | 53271.6 | 0 | 0 | 0 | 53271.6 | 48 |   |   |   |
| 4. Endorsement premium earned over the full term | -20040.2 | -3030.72 | -80.43 | -93.34 | -23244.7 | 330 |   |   |   |
| 5. PMS rounds factors to four decimals (expected, Plan 5.4) | -2.97 | 2.63 | 1.53 | 0.19 | 1.38 | 3836 |   |   |   |
| Total explained | -839.21 | -22272.8 | -4637.43 | -388.56 | -28138 |   |   |   |   |
| Difference per section C | -839.21 | -22272.8 | -4637.43 | -388.56 | -28138 |   |   |   |   |
| Unexplained | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| How causes 3 and 4 are split: 48 Farmowners policies have both. Cause 3 is the effect of the wrong sign with the correct section 5 factor. Cause 4 is the effect of the wrong factor on the endorsement amount that was loaded. The total is the same whichever is taken first. |   |   |   |   |   |   |   |   |   |
| E. Farmowners passes AC-7 only because its errors offset |   |   |   |   |   |   |   |   |   |
| Difference from UPR-410 if these fixes were made | Farmowners \$ | Country Homeowners \$ | Dwelling Fire \$ | Umbrella \$ | Farmowners % | Country Homeowners % | Dwelling Fire % | Umbrella % | Products within 0.10% |
| As loaded in Mock 2 | -839.21 | -22272.8 | -4637.43 | -388.56 | -0.0002 | -0.0124 | -0.0092 | -0.0039 | 1 |
| Farm job on build 4.2.1 only (cause 3) | -39414.7 | -22272.8 | -4637.43 | -388.56 | -0.0107 | -0.0124 | -0.0092 | -0.0039 | 0 |
| Causes 3 and 4 fixed | -34070.6 | -19242 | -4557 | -295.22 | -0.0093 | -0.0107 | -0.0091 | -0.0029 | 0 |
| All four causes fixed (rounding only) | -2.97 | 2.63 | 1.53 | 0.19 | 0 | 0 | 0 | 0 | 4 |
| These are projections on June 30 data, not test results. The fixes still have to be proved in Mock 3. |   |   |   |   |   |   |   |   |   |

**Sheet: AC-6**

| AC-6 Unearned premium by policy |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PI-26-03.4.  My own calculation under Plan section 5, from PMS premiums and dates, for every in-scope policy that loaded. |   |   |   |   |   |   |   |   |
| A. Result |   |   |   |   |   |   |   |   |
| Product | PMS line | Policies tested | Within \$1.00 | Over \$1.00 | % within | Required | Largest difference | Result |
| Farmowners | FO | 1142 | 1003 | 139 | 0.8783 |   | 3682.85 |   |
| Country Homeowners | HO | 1611 | 1494 | 117 | 0.9274 |   | 208.05 |   |
| Dwelling Fire | DF | 965 | 910 | 55 | 0.943 |   | 105.72 |   |
| Personal &amp; Farm Umbrella | PU | 426 | 414 | 12 | 0.9718 |   | 64.74 |   |
| Total |   | 4144 | 3821 | 323 | 0.9221 | 0.995 | 3682.85 | Not met |
| B. Formula |   |   |   |   |   |   |   |   |
| Unearned days | Expiration date minus July 1, 2026 (June 30 is fully earned, Plan 5.2) |   |   |   |   |   |   |   |
| Base premium | Base premium x unearned days / (expiration date - effective date) |   |   |   |   |   |   |   |
| Endorsement premium | Endorsement premium x unearned days / (expiration date - endorsement date) |   |   |   |   |   |   |   |
| Unearned premium | Sum of the two, rounded to the cent |   |   |   |   |   |   |   |
| C. What causes the differences |   |   |   |   |   |   |   |   |
| Policies | Loaded | Over \$1.00 |   |   |   |   |   |   |
| No endorsement | 3814 | 0 |   |   |   |   |   |   |
| Endorsement, premium sign loaded correctly | 282 | 275 |   |   |   |   |   |   |
| Endorsement, premium sign loaded wrong (Farmowners) | 48 | 48 |   |   |   |   |   |   |
| Total | 4144 | 323 |   |   |   |   |   |   |
| Cause: PolicyHarbor spreads the endorsement premium over the whole policy term instead of from the endorsement date to expiration. Too little stays unearned on added premium, and too little credit on returned premium. The calculation job (UPR-CALC) ran on engine 4.2.1, the current build, and the … |   |   |   |   |   |   |   |   |
| D. Two checks on the work |   |   |   |   |   |   |   |   |
| Check | Policies | Exceptions | What it shows |   |   |   |   |   |
| My calculation against PMS (UPRAMT), over \$1.00 | 4144 | 0 | My calculation is sound: the largest difference from PMS is \$0.70, within the rounding Plan 5.4 allows. |   |   |   |   |   |
| PolicyHarbor against base and endorsement both earned over the full term | 4151 | 0 | The cause is right: that formula reproduces every PolicyHarbor balance to the cent. |   |   |   |   |   |
| E. Worked examples (type any PMS policy number over a blue one to trace it) |   |   |   |   |   |   |   |   |
|   | No endorsement | Added premium | Returned premium, sign loaded wrong |   |   |   |   |   |
| PMS policy number | HO0052802 | FO0033104 | FO0031388 |   |   |   |   |   |
| Row in Policy Test and PMS Data | 1210 | 401 | 43 |   |   |   |   |   |
| Effective date | 2025-11-25 | 2025-11-07 | 2026-05-12 |   |   |   |   |   |
| Expiration date | 2026-11-25 | 2026-11-07 | 2027-05-12 |   |   |   |   |   |
| Endorsement date | 00:00 | 2026-06-26 | 2026-06-30 |   |   |   |   |   |
| Base premium | 1919 | 7516 | 11663 |   |   |   |   |   |
| Endorsement premium per PMS | 0 | 1945 | -1601 |   |   |   |   |   |
| Unearned days | 147 | 129 | 315 |   |   |   |   |   |
| Base factor | 0.4027 | 0.3534 | 0.863 |   |   |   |   |   |
| Endorsement factor | 0 | 0.9627 | 0.9968 |   |   |   |   |   |
| Correct unearned premium (section 5) | 772.86 | 4528.77 | 8469.4 |   |   |   |   |   |
| Endorsement premium as loaded in PolicyHarbor | 0 | 1945 | 1601 |   |   |   |   |   |
| (Base + loaded endorsement) x base factor | 772.86 | 3343.75 | 11447 |   |   |   |   |   |
| PolicyHarbor unearned premium | 772.86 | 3343.75 | 11447 |   |   |   |   |   |
| Difference | 0 | -1185.02 | 2977.61 |   |   |   |   |   |

**Sheet: AC-8**

| AC-8 Retest of Mock 1 defects |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.5.  Defects from Mock1\_Defect\_Log.xlsx, as of 07/09/2026, retested on every Mock 2 policy they could affect. |   |   |   |   |   |   |   |   |   |   |
| A. Severity 1 and 2 defects (the criterion) |   |   |   |   |   |   |   |   |   |   |
| Defect | Severity | Lines | Description | Fixed in build (log) | Log status | Retest | Policies retested | Still wrong | Result | What I found |
| D-01 | 1 | DF | 6-month terms loaded with a 12-month expiration date | 4.1.7 | Closed | Expiration date and term months on 6-month policies | 337 | 0 | Corrected | All 6-month policies carry the PMS expiration date. |
| D-02 | 1 | All | Return-premium endorsements loaded as positive amounts | 4.2.1 | Closed | Sign and amount of every return-premium endorsement | 106 | 48 | Not corrected | Corrected in the three CNV-PERS products. All 48 Farmowners returns are still positive, because CNV-FARM ran on build 4.1.7. |
| D-03 | 1 | HO, FO | Policies with a second mortgagee loaded twice | 4.1.7 | Closed | Duplicate policy numbers, whole file | 4151 | 0 | Corrected | No duplicates. Neither file has a mortgagee field, so I could not check that the second mortgagee was added to the policy. Harborline should show this separately. |
| D-04 | 1 | All | Pending cancellation (PC) policies dropped | 4.1.7 | Closed | Every in-scope PC policy is loaded as PENDCAN | 24 | 0 | Corrected | All loaded with the right status. |
| D-05 | 2 | All | Coverage limit loaded in thousands | 4.1.7 | Closed | Coverage limit = PMS COVA x 1,000 | 4144 | 0 | Corrected | All agree. |
| D-06 | 2 | All | Leading zeros dropped, producer code blank | 4.1.7 | Closed | Producer code matches the Producer table | 4144 | 0 | Corrected | All agree on loaded policies. The 29 rejects are a different problem: agents missing from the table. |
| D-07 | 2 | All | Monthly EFT (plan E) loaded as MON-DIR | 4.2.1 | Closed | Pay plan on every plan E policy | 933 | 259 | Not corrected | Corrected in the three CNV-PERS products. All 259 Farmowners EFT policies are still MON-DIR, for the same reason as D-02. |
| Criterion result: all severity 1 and 2 defects corrected |   |   |   |   |   |   |   |   | Not met | 5 of 7 corrected |
| B. Severity 3 defect (not part of the criterion) |   |   |   |   |   |   |   |   |   |   |
| Defect | Severity | Lines | Description | Fixed in build (log) | Log status | Retest | Policies retested | Still wrong | Result | What I found |
| D-08 | 3 | All | Named insured cut off at 30 characters | 4.3 (planned) | Deferred | Named insured longer than 30 characters | 31 | 31 | Deferred | Still present, as expected. Accepted for Mock 2 by A. Stallworth on 06/24. Many are trusts, estates and partnerships, so the legal name shown to the insured is incomplete. If build 4.3 is not in by cutover, Policy Services has to correct the names on the Exceptions tab by hand. |
| C. Entries I suggest Piotr make in the defect log |   |   |   |   |   |   |   |   |   |   |
| Defect | Severity | Lines | Description | Action |   |   | Policies | Basis for the severity (Plan section 8) |   |   |
| D-02 | 1 | FO | Return premiums still loaded as charges | Reopen. Run CNV-FARM on build 4.2.1 or later. |   |   | 48 | Misstates written and unearned premium |   |   |
| D-07 | 2 | FO | EFT policies still loaded as direct bill | Reopen. Same fix as D-02. |   |   | 259 | Affects billing |   |   |
| New | 1 | All | Endorsement premium earned over the full term | Correct UPR-CALC to Plan 5.3. |   |   | 330 | Misstates unearned premium |   |   |
| New | 1 | All | Policies rejected: agents 0488 and 0491 not in Producer table | Rebuild the table from the current agency master. |   |   | 29 | Loses policies |   |   |
| New | 1 | HO, FO, DF | Cancelled policies loaded as active | Take PMS.STATUS at the same time as PMS.INFORCE. |   |   | 7 | Adds policies |   |   |

**Sheet: Exceptions**

| Exception list by policy number |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.6.  One line per policy per cause, so a policy with two problems is listed twice (see "Other causes"). Filter on column F for one fix or on column P for one owner. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: this list agrees to the test tabs |   |   |   |   | Cause | Lines on this list | Count per test tabs | Difference |   | Written premium effect | Unearned premium effect | Unearned per Premium Differences | Difference |   |   |
| 704 lines, 612 policies |   |   |   |   | 1. Agent not in Producer table | 29 | 29 | 0 |   | -78412 | -70934.6 | -70934.6 | 0 |   |   |
| Columns Q and R are left blank for replies. |   |   |   |   | 2. Cancelled, loaded as active | 7 | 7 | 0 |   | 25765 | 12768.3 | 12768.3 | 0 |   |   |
|   |   |   |   |   | 3. Farm return premium loaded as charge (D-02) | 48 | 48 | 0 |   | 82780 | 53271.6 | 53271.6 | 0 |   |   |
|   |   |   |   |   | 4. Endorsement earned over full term | 330 | 330 | 0 |   | 0 | -23244.7 | -23244.7 | 0 |   |   |
|   |   |   |   |   | 5. Farm EFT loaded as direct bill (D-07) | 259 | 259 | 0 |   | 0 | 0 | 0 | 0 |   |   |
|   |   |   |   |   | 6. Name cut at 30 characters (D-08) | 31 | 31 | 0 |   | 0 | 0 | 0 | 0 |   |   |
|   |   |   |   |   | Total | 704 | 704 | 0 |   | 30133 | -28139.3 | -28139.3 | 0 |   |   |
| PolicyHarbor policy number | PMS policy number | Product | Named insured (PMS) | Load job | Cause | Field | PMS value | PolicyHarbor should show | PolicyHarbor shows | Written premium effect | Unearned premium effect | Criteria affected | Other causes on this policy | Fix | Owner (proposed) |
| DF-0070423 | DF0070423 | Dwelling Fire | GOODRICH WILLIAM &amp; BRIAN | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | -15.61 | -15.63 | 68.04 | 0 | 83.67 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0070532 | DF0070532 | Dwelling Fire | CALDWELL SCOTT D | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 928.32 | 928.30 | 916.08 | 0 | -12.22 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0070640 | DF0070640 | Dwelling Fire | WILLIAMSON AARON &amp; DONALD | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 579.41 | 579.48 | 543.15 | 0 | -36.33 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0070763 | DF0070763 | Dwelling Fire | CRABTREE BROTHERS GRAIN &amp; LIVESTOCK LLC | CNV-PERS | 6. Name cut at 30 characters (D-08) | NamedInsured | See column D | CRABTREE BROTHERS GRAIN &amp; LIVESTOCK LLC | CRABTREE BROTHERS GRAIN &amp; LIVE | 0 | 0 | None (AC-4 passes) |   | Build 4.3, or correct by hand before cutover | Policy Services |
| DF-0070891 | DF0070891 | Dwelling Fire | CRABTREE MARK &amp; MELISSA | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 618.19 | 618.16 | 608.09 | 0 | -10.07 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0070981 | DF0070981 | Dwelling Fire | POWELL RENTALS LLC | CNV-PERS | 1. Agent not in Producer table | Whole policy | Active, agent 0488 | Loaded | Not loaded | -1242 | -1160.28 | AC-1, AC-5, AC-7 |   | Add the agent to the Producer table and reload | Piotr |
| DF-0071006 | DF0071006 | Dwelling Fire | GINGERICH LARRY H | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 1,232.50 | 1,232.52 | 1,241.01 | 0 | 8.49 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071280 | DF0071280 | Dwelling Fire | YOUNG FRANK M | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 88.07 | 88.11 | 95.05 | 0 | 6.94 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071310 | DF0071310 | Dwelling Fire | DILLON KAREN &amp; RACHEL | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 403.13 | 403.17 | 404.27 | 0 | 1.1 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071343 | DF0071343 | Dwelling Fire | PLANK PROPERTIES LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 18.00 | 17.97 | 23.63 | 0 | 5.66 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071513 | DF0071513 | Dwelling Fire | YOUNG ALICE F | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 75.01 | 74.97 | 80.67 | 0 | 5.7 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071538 | DF0071538 | Dwelling Fire | HOCHSTETLER DONALD &amp; TIMOTHY | CNV-PERS | 1. Agent not in Producer table | Whole policy | Active, agent 0491 | Loaded | Not loaded | -862 | -660.55 | AC-1, AC-5, AC-7 |   | Add the agent to the Producer table and reload | Piotr |
| DF-0071571 | DF0071571 | Dwelling Fire | LEHMAN PAUL L | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 636.25 | 636.30 | 537.87 | 0 | -98.43 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071591 | DF0071591 | Dwelling Fire | VANMETER RENTALS LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 432.09 | 432.08 | 392.26 | 0 | -39.82 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071659 | DF0071659 | Dwelling Fire | BEACHY PROPERTIES LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 225.29 | 225.24 | 206.89 | 0 | -18.35 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071667 | DF0071667 | Dwelling Fire | HERSHBERGER RENTALS LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 374.03 | 374.06 | 358.51 | 0 | -15.55 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0071985 | DF0071985 | Dwelling Fire | NEWLAND HEATHER &amp; SHARON TRUSTEES | CNV-PERS | 6. Name cut at 30 characters (D-08) | NamedInsured | See column D | NEWLAND HEATHER &amp; SHARON TRUSTEES | NEWLAND HEATHER &amp; SHARON TRUST | 0 | 0 | None (AC-4 passes) |   | Build 4.3, or correct by hand before cutover | Policy Services |
| DF-0072074 | DF0072074 | Dwelling Fire | YOUNG DANIEL &amp; DEBORAH | CNV-PERS | 1. Agent not in Producer table | Whole policy | Active, agent 0491 | Loaded | Not loaded | -696 | -567.38 | AC-1, AC-5, AC-7 |   | Add the agent to the Producer table and reload | Piotr |
| DF-0072091 | DF0072091 | Dwelling Fire | HAMMOND HAROLD &amp; SANDRA | CNV-PERS | 1. Agent not in Producer table | Whole policy | Active, agent 0488 | Loaded | Not loaded | -727 | -677.2 | AC-1, AC-5, AC-7 |   | Add the agent to the Producer table and reload | Piotr |
| DF-0072141 | DF0072141 | Dwelling Fire | MCKENZIE RENTALS LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 101.52 | 101.52 | 113.77 | 0 | 12.25 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072143 | DF0072143 | Dwelling Fire | KIRKPATRICK CURTIS D | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 446.67 | 446.65 | 421.19 | 0 | -25.46 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072184 | DF0072184 | Dwelling Fire | MILLER MARK &amp; PAUL | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 490.87 | 490.88 | 474.87 | 0 | -16.01 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072224 | DF0072224 | Dwelling Fire | GARVER BRENDA &amp; TIMOTHY | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 872.28 | 872.34 | 852.41 | 0 | -19.93 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072264 | DF0072264 | Dwelling Fire | BOWERS DOUGLAS F | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 425.36 | 425.36 | 437.83 | 0 | 12.47 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072454 | DF0072454 | Dwelling Fire | SCHMUCKER RENTALS LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 856.99 | 856.96 | 845.21 | 0 | -11.75 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072504 | DF0072504 | Dwelling Fire | MAST DOUGLAS &amp; JASON | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 158.98 | 158.96 | 121.16 | 0 | -37.8 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072575 | DF0072575 | Dwelling Fire | HERSHBERGER PROPERTIES LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 536.72 | 536.69 | 549.18 | 0 | 12.49 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072633 | DF0072633 | Dwelling Fire | BRENNEMAN PROPERTIES LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 383.15 | 383.20 | 385.85 | 0 | 2.65 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072654 | DF0072654 | Dwelling Fire | KNISLEY SANDRA W | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 155.43 | 155.50 | 153.46 | 0 | -2.04 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072701 | DF0072701 | Dwelling Fire | VANMETER LOIS &amp; DIANE | CNV-PERS | 1. Agent not in Producer table | Whole policy | Active, agent 0491 | Loaded | Not loaded | -1784 | -1642.17 | AC-1, AC-5, AC-7 |   | Add the agent to the Producer table and reload | Piotr |
| DF-0072716 | DF0072716 | Dwelling Fire | EBERSOLE PROPERTIES LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 43.00 | 43.00 | 35.93 | 0 | -7.07 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0072980 | DF0072980 | Dwelling Fire | LEHMAN DOUGLAS &amp; JANET | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 467.09 | 467.13 | 449.06 | 0 | -18.07 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073240 | DF0073240 | Dwelling Fire | DETWEILER EARL &amp; RAYMOND | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 277.19 | 277.18 | 275.49 | 0 | -1.69 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073352 | DF0073352 | Dwelling Fire | WORTHINGTON JASON L | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 653.44 | 653.49 | 739.97 | 0 | 86.48 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073431 | DF0073431 | Dwelling Fire | PENNINGTON KAREN J | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 373.55 | 373.54 | 370.79 | 0 | -2.75 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073439 | DF0073439 | Dwelling Fire | YODER PROPERTIES LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 289.77 | 289.75 | 260.61 | 0 | -29.14 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073539 | DF0073539 | Dwelling Fire | MARSHALL DENNIS &amp; WAYNE | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 71.98 | 71.97 | 72.61 | 0 | 0.64 | AC-7 (within \$1.00, passes AC-6) |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073592 | DF0073592 | Dwelling Fire | STUTZMAN STEVEN &amp; MARY | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 565.88 | 565.85 | 582.47 | 0 | 16.62 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073713 | DF0073713 | Dwelling Fire | METZGER NANCY E | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 458.33 | 458.31 | 416.65 | 0 | -41.66 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073835 | DF0073835 | Dwelling Fire | THARP SHARON &amp; THOMAS | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 570.14 | 570.17 | 572.58 | 0 | 2.41 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073844 | DF0073844 | Dwelling Fire | PENNINGTON WAYNE &amp; SUSAN | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 539.87 | 539.85 | 478.45 | 0 | -61.4 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073908 | DF0073908 | Dwelling Fire | YOUNG PAUL S | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 172.31 | 172.31 | 179.90 | 0 | 7.59 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073942 | DF0073942 | Dwelling Fire | ALTMAN PROPERTIES LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 449.06 | 448.99 | 554.71 | 0 | 105.72 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0073993 | DF0073993 | Dwelling Fire | GARVER RENTALS LLC | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 605.80 | 605.76 | 615.55 | 0 | 9.79 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0074294 | DF0074294 | Dwelling Fire | STALEY JANET R | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 679.99 | 680.03 | 784.11 | 0 | 104.08 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0074351 | DF0074351 | Dwelling Fire | FOUST GARY &amp; JASON | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 808.46 | 808.43 | 856.49 | 0 | 48.06 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0074405 | DF0074405 | Dwelling Fire | RINEHART LOIS &amp; STEVEN | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 4.39 | 4.43 | 2.97 | 0 | -1.46 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |
| DF-0074530 | DF0074530 | Dwelling Fire | SLAUGHTER BROTHERS GRAIN &amp; LIVESTOCK LLC | CNV-PERS | 6. Name cut at 30 characters (D-08) | NamedInsured | See column D | SLAUGHTER BROTHERS GRAIN &amp; LIVESTOCK LLC | SLAUGHTER BROTHERS GRAIN &amp; LIV | 0 | 0 | None (AC-4 passes) |   | Build 4.3, or correct by hand before cutover | Policy Services |
| DF-0074570 | DF0074570 | Dwelling Fire | GINGERICH SHARON &amp; DEBORAH | CNV-PERS | 4. Endorsement earned over full term | UnearnedPremium | 1,307.75 | 1,307.82 | 1,324.67 | 0 | 16.85 | AC-6, AC-7 |   | Correct UPR-CALC to Plan 5.3 | Adaeze |

… (655 more rows and more columns in the original file)

**Sheet: Policy Test**

| Policy Test: every PMS record, one row each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.7.  Row n here is row n in PMS Data. Every cell is a formula. In the test columns 1 = yes or disagrees, 0 = no or agrees. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Valuation date |   | 2026-06-30 |   | First unearned day |   | 2026-07-01 |   |   |   |   |   |   |   |   |   |
| PMS record |   |   |   |   |   |   |   |   |   | AC-1 and AC-2 |   |   |   |   |   |
| PMS policy no. | PolicyHarbor policy no. | PMS line | Status | Effective | Expiration | Endorse-ment date | Base premium | Endorse-ment premium, signed | PMS written premium | In scope | Row in PH Data (0 = not found) | Times in PH file | In scope and loaded | In scope, not loaded | Out of scope, loaded |
| FO0031208 | FO-0031208 | FO | A | 2026-03-13 | 2027-03-13 | 00:00 | 6571 | 0 | 6571 | 1 | 972 | 1 | 1 | 0 | 0 |
| FO0031215 | FO-0031215 | FO | A | 2025-12-10 | 2026-12-10 | 00:00 | 6796 | 0 | 6796 | 1 | 973 | 1 | 1 | 0 | 0 |
| FO0031218 | FO-0031218 | FO | A | 2026-04-04 | 2027-04-04 | 00:00 | 8662 | 0 | 8662 | 1 | 974 | 1 | 1 | 0 | 0 |
| FO0031220 | FO-0031220 | FO | A | 2025-10-19 | 2026-10-19 | 00:00 | 5956 | 0 | 5956 | 1 | 975 | 1 | 1 | 0 | 0 |
| FO0031229 | FO-0031229 | FO | A | 2025-10-17 | 2026-10-17 | 00:00 | 12228 | 0 | 12228 | 1 | 976 | 1 | 1 | 0 | 0 |
| FO0031235 | FO-0031235 | FO | A | 2026-05-21 | 2027-05-21 | 00:00 | 6391 | 0 | 6391 | 1 | 977 | 1 | 1 | 0 | 0 |
| FO0031240 | FO-0031240 | FO | A | 2025-12-26 | 2026-12-26 | 2026-05-14 | 4271 | 255 | 4526 | 1 | 978 | 1 | 1 | 0 | 0 |
| FO0031244 | FO-0031244 | FO | A | 2026-01-09 | 2027-01-09 | 00:00 | 2611 | 0 | 2611 | 1 | 979 | 1 | 1 | 0 | 0 |
| FO0031253 | FO-0031253 | FO | A | 2025-07-23 | 2026-07-23 | 00:00 | 11023 | 0 | 11023 | 1 | 980 | 1 | 1 | 0 | 0 |
| FO0031254 | FO-0031254 | FO | A | 2025-08-10 | 2026-08-10 | 00:00 | 2954 | 0 | 2954 | 1 | 981 | 1 | 1 | 0 | 0 |
| FO0031257 | FO-0031257 | FO | A | 2025-07-30 | 2026-07-30 | 00:00 | 5314 | 0 | 5314 | 1 | 982 | 1 | 1 | 0 | 0 |
| FO0031260 | FO-0031260 | FO | A | 2025-09-26 | 2026-09-26 | 00:00 | 9437 | 0 | 9437 | 1 | 983 | 1 | 1 | 0 | 0 |
| FO0031262 | FO-0031262 | FO | A | 2026-06-15 | 2027-06-15 | 00:00 | 8433 | 0 | 8433 | 1 | 984 | 1 | 1 | 0 | 0 |
| FO0031268 | FO-0031268 | FO | C | 2025-12-05 | 2026-12-05 | 00:00 | 4760 | 0 | 4760 | 0 | 0 | 0 | 0 | 0 | 0 |
| FO0031271 | FO-0031271 | FO | A | 2025-10-11 | 2026-10-11 | 00:00 | 6183 | 0 | 6183 | 1 | 985 | 1 | 1 | 0 | 0 |
| FO0031277 | FO-0031277 | FO | A | 2026-06-15 | 2027-06-15 | 00:00 | 3643 | 0 | 3643 | 1 | 986 | 1 | 1 | 0 | 0 |
| FO0031280 | FO-0031280 | FO | A | 2026-06-09 | 2027-06-09 | 00:00 | 2622 | 0 | 2622 | 1 | 0 | 0 | 0 | 1 | 0 |
| FO0031281 | FO-0031281 | FO | A | 2025-11-15 | 2026-11-15 | 00:00 | 10343 | 0 | 10343 | 1 | 987 | 1 | 1 | 0 | 0 |
| FO0031287 | FO-0031287 | FO | A | 2025-11-22 | 2026-11-22 | 00:00 | 5269 | 0 | 5269 | 1 | 988 | 1 | 1 | 0 | 0 |
| FO0031296 | FO-0031296 | FO | A | 2026-03-18 | 2027-03-18 | 00:00 | 6297 | 0 | 6297 | 1 | 989 | 1 | 1 | 0 | 0 |
| FO0031297 | FO-0031297 | FO | A | 2026-01-04 | 2027-01-04 | 00:00 | 2823 | 0 | 2823 | 1 | 990 | 1 | 1 | 0 | 0 |
| FO0031305 | FO-0031305 | FO | A | 2025-11-24 | 2026-11-24 | 2026-04-05 | 6576 | -572 | 6004 | 1 | 991 | 1 | 1 | 0 | 0 |
| FO0031311 | FO-0031311 | FO | E | 2025-06-29 | 2026-06-29 | 00:00 | 5641 | 0 | 5641 | 0 | 0 | 0 | 0 | 0 | 0 |
| FO0031316 | FO-0031316 | FO | A | 2025-12-14 | 2026-12-14 | 00:00 | 2288 | 0 | 2288 | 1 | 992 | 1 | 1 | 0 | 0 |
| FO0031317 | FO-0031317 | FO | A | 2026-04-09 | 2027-04-09 | 00:00 | 6231 | 0 | 6231 | 1 | 993 | 1 | 1 | 0 | 0 |
| FO0031322 | FO-0031322 | FO | A | 2026-01-19 | 2027-01-19 | 00:00 | 6257 | 0 | 6257 | 1 | 994 | 1 | 1 | 0 | 0 |
| FO0031326 | FO-0031326 | FO | A | 2025-09-24 | 2026-09-24 | 2025-10-18 | 3170 | 166 | 3336 | 1 | 995 | 1 | 1 | 0 | 0 |
| FO0031331 | FO-0031331 | FO | A | 2026-01-05 | 2027-01-05 | 00:00 | 13469 | 0 | 13469 | 1 | 996 | 1 | 1 | 0 | 0 |
| FO0031339 | FO-0031339 | FO | A | 2026-05-29 | 2027-05-29 | 00:00 | 8552 | 0 | 8552 | 1 | 997 | 1 | 1 | 0 | 0 |
| FO0031346 | FO-0031346 | FO | A | 2025-08-17 | 2026-08-17 | 00:00 | 4288 | 0 | 4288 | 1 | 998 | 1 | 1 | 0 | 0 |
| FO0031354 | FO-0031354 | FO | A | 2026-05-31 | 2027-05-31 | 00:00 | 12731 | 0 | 12731 | 1 | 999 | 1 | 1 | 0 | 0 |
| FO0031363 | FO-0031363 | FO | A | 2025-11-12 | 2026-11-12 | 00:00 | 12130 | 0 | 12130 | 1 | 1000 | 1 | 1 | 0 | 0 |
| FO0031368 | FO-0031368 | FO | A | 2025-08-07 | 2026-08-07 | 2026-05-20 | 6075 | -848 | 5227 | 1 | 1001 | 1 | 1 | 0 | 0 |
| FO0031372 | FO-0031372 | FO | A | 2025-11-13 | 2026-11-13 | 00:00 | 3961 | 0 | 3961 | 1 | 1002 | 1 | 1 | 0 | 0 |
| FO0031380 | FO-0031380 | FO | A | 2025-10-02 | 2026-10-02 | 00:00 | 5281 | 0 | 5281 | 1 | 1003 | 1 | 1 | 0 | 0 |
| FO0031382 | FO-0031382 | FO | A | 2026-03-27 | 2027-03-27 | 00:00 | 4805 | 0 | 4805 | 1 | 1004 | 1 | 1 | 0 | 0 |
| FO0031384 | FO-0031384 | FO | A | 2026-04-01 | 2027-04-01 | 00:00 | 5019 | 0 | 5019 | 1 | 1005 | 1 | 1 | 0 | 0 |
| FO0031388 | FO-0031388 | FO | A | 2026-05-12 | 2027-05-12 | 2026-06-30 | 11663 | -1601 | 10062 | 1 | 1006 | 1 | 1 | 0 | 0 |
| FO0031389 | FO-0031389 | FO | A | 2025-11-02 | 2026-11-02 | 00:00 | 7401 | 0 | 7401 | 1 | 1007 | 1 | 1 | 0 | 0 |
| FO0031393 | FO-0031393 | FO | A | 2026-01-09 | 2027-01-09 | 2026-06-17 | 9593 | 1110 | 10703 | 1 | 1008 | 1 | 1 | 0 | 0 |
| FO0031395 | FO-0031395 | FO | A | 2026-03-17 | 2027-03-17 | 00:00 | 11345 | 0 | 11345 | 1 | 1009 | 1 | 1 | 0 | 0 |
| FO0031398 | FO-0031398 | FO | A | 2026-05-29 | 2027-05-29 | 00:00 | 7981 | 0 | 7981 | 1 | 1010 | 1 | 1 | 0 | 0 |
| FO0031406 | FO-0031406 | FO | A | 2025-12-23 | 2026-12-23 | 00:00 | 2813 | 0 | 2813 | 1 | 1011 | 1 | 1 | 0 | 0 |
| FO0031408 | FO-0031408 | FO | E | 2025-06-19 | 2026-06-19 | 00:00 | 9916 | 0 | 9916 | 0 | 0 | 0 | 0 | 0 | 0 |
| FO0031416 | FO-0031416 | FO | A | 2026-04-21 | 2027-04-21 | 00:00 | 2521 | 0 | 2521 | 1 | 1012 | 1 | 1 | 0 | 0 |
| FO0031419 | FO-0031419 | FO | A | 2025-07-01 | 2026-07-01 | 00:00 | 6643 | 0 | 6643 | 1 | 1013 | 1 | 1 | 0 | 0 |
| FO0031428 | FO-0031428 | FO | A | 2025-11-22 | 2026-11-22 | 00:00 | 9912 | 0 | 9912 | 1 | 1014 | 1 | 1 | 0 | 0 |
| FO0031437 | FO-0031437 | FO | A | 2026-06-13 | 2027-06-13 | 00:00 | 3480 | 0 | 3480 | 1 | 1015 | 1 | 1 | 0 | 0 |
| FO0031441 | FO-0031441 | FO | A | 2026-05-27 | 2027-05-27 | 00:00 | 11304 | 0 | 11304 | 1 | 1016 | 1 | 1 | 0 | 0 |
| FO0031444 | FO-0031444 | FO | A | 2025-09-09 | 2026-09-09 | 2025-10-13 | 9570 | 340 | 9910 | 1 | 1017 | 1 | 1 | 0 | 0 |
| FO0031453 | FO-0031453 | FO | A | 2026-04-15 | 2027-04-15 | 00:00 | 2859 | 0 | 2859 | 1 | 1018 | 1 | 1 | 0 | 0 |
| FO0031458 | FO-0031458 | FO | A | 2025-12-06 | 2026-12-06 | 00:00 | 11005 | 0 | 11005 | 1 | 1019 | 1 | 1 | 0 | 0 |
| FO0031466 | FO-0031466 | FO | A | 2025-12-03 | 2026-12-03 | 00:00 | 9419 | 0 | 9419 | 1 | 1020 | 1 | 1 | 0 | 0 |
| FO0031469 | FO-0031469 | FO | A | 2025-10-11 | 2026-10-11 | 00:00 | 4318 | 0 | 4318 | 1 | 1021 | 1 | 1 | 0 | 0 |
| FO0031474 | FO-0031474 | FO | A | 2025-11-12 | 2026-11-12 | 2026-03-20 | 4652 | 811 | 5463 | 1 | 1022 | 1 | 1 | 0 | 0 |

… (4,359 more rows and more columns in the original file)

**Sheet: PMS Data**

| PMS extract, June 30, 2026 (as received) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.8.  PMS\_INFORCE\_20260630.csv, 4,414 records in file order. Nothing changed. Dates are CYYMMDD. AGTNO, CNTY, ENDPRM and two negative UPRAMT values (HO0057671, DF0070423) are text so leading zeros and trailing minus signs survive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| POLNO | LOB | INSNAM | EFFDT | EXPDT | TRMMO | STAT | CANDT | AGTNO | CNTY | FORM | COVA | DEDUCT | BASPRM | ENDPRM | ENDDT |
| FO0031208 | FO | BEACHY THOMAS F | 1260313 | 1270313 | 12 | A | 0 | 0404 | 041 | F5 | 860 | 2500 | 6571 | 0.00 | 0 |
| FO0031215 | FO | WAGONER FARMS INC | 1251210 | 1261210 | 12 | A | 0 | 0242 | 023 | F3 | 420 | 1000 | 6796 | 0.00 | 0 |
| FO0031218 | FO | ROWLAND &amp; SONS FARMS | 1260404 | 1270404 | 12 | A | 0 | 0442 | 047 | F3 | 310 | 5000 | 8662 | 0.00 | 0 |
| FO0031220 | FO | HARTLEY CHARLES H | 1251019 | 1261019 | 12 | A | 0 | 0313 | 091 | F3 | 750 | 2500 | 5956 | 0.00 | 0 |
| FO0031229 | FO | THARP PAUL &amp; JASON | 1251017 | 1261017 | 12 | A | 0 | 0369 | 021 | F5 | 510 | 5000 | 12228 | 0.00 | 0 |
| FO0031235 | FO | OVERHOLT SUSAN &amp; GLENN | 1260521 | 1270521 | 12 | A | 0 | 0119 | 041 | F5 | 470 | 2500 | 6391 | 0.00 | 0 |
| FO0031240 | FO | CLEMMONS FAMILY FARMS LLC | 1251226 | 1261226 | 12 | A | 0 | 0345 | 127 | F2 | 830 | 5000 | 4271 | 255.00 | 1260514 |
| FO0031244 | FO | WORTHINGTON GLENN H | 1260109 | 1270109 | 12 | A | 0 | 0204 | 119 | F3 | 640 | 1000 | 2611 | 0.00 | 0 |
| FO0031253 | FO | MARSHALL DAIRY LLC | 1250723 | 1260723 | 12 | A | 0 | 0166 | 073 | F5 | 530 | 2500 | 11023 | 0.00 | 0 |
| FO0031254 | FO | YOUNG JOSEPH &amp; JAMES | 1250810 | 1260810 | 12 | A | 0 | 0404 | 041 | F3 | 650 | 5000 | 2954 | 0.00 | 0 |
| FO0031257 | FO | STALEY FARMS LLC | 1250730 | 1260730 | 12 | A | 0 | 0348 | 129 | F2 | 740 | 2500 | 5314 | 0.00 | 0 |
| FO0031260 | FO | COBLENTZ HAROLD T | 1250926 | 1260926 | 12 | A | 0 | 0313 | 091 | F2 | 640 | 5000 | 9437 | 0.00 | 0 |
| FO0031262 | FO | KELLER SANDRA K | 1260615 | 1270615 | 12 | A | 0 | 0169 | 089 | F3 | 530 | 2500 | 8433 | 0.00 | 0 |
| FO0031268 | FO | MILLER ALICE &amp; WAYNE | 1251205 | 1261205 | 12 | C | 1260307 | 0386 | 023 | F3 | 310 | 2500 | 4760 | 0.00 | 0 |
| FO0031271 | FO | GRUBB FAMILY FARMS LLC | 1251011 | 1261011 | 12 | A | 0 | 0146 | 047 | F5 | 240 | 1000 | 6183 | 0.00 | 0 |
| FO0031277 | FO | MILLER TIMOTHY &amp; AMANDA | 1260615 | 1270615 | 12 | A | 0 | 0115 | 023 | F3 | 700 | 2500 | 3643 | 0.00 | 0 |
| FO0031280 | FO | VANMETER ALICE &amp; FRANK | 1260609 | 1270609 | 12 | A | 0 | 0491 | 117 | F3 | 670 | 1000 | 2622 | 0.00 | 0 |
| FO0031281 | FO | HENSLEY CHRISTINE T | 1251115 | 1261115 | 12 | A | 0 | 0218 | 141 | F3 | 580 | 1000 | 10343 | 0.00 | 0 |
| FO0031287 | FO | KIRKPATRICK ALICE &amp; DOUGLAS | 1251122 | 1261122 | 12 | A | 0 | 0210 | 129 | F5 | 630 | 5000 | 5269 | 0.00 | 0 |
| FO0031296 | FO | ROWLAND TERESA &amp; JANET | 1260318 | 1270318 | 12 | A | 0 | 0314 | 097 | F2 | 460 | 5000 | 6297 | 0.00 | 0 |
| FO0031297 | FO | WALTERS DEBORAH E | 1260104 | 1270104 | 12 | A | 0 | 0261 | 047 | F2 | 590 | 2500 | 2823 | 0.00 | 0 |
| FO0031305 | FO | AMSTUTZ SCOTT B | 1251124 | 1261124 | 12 | A | 0 | 0287 | 083 | F3 | 900 | 1000 | 6576 | 572.00- | 1260405 |
| FO0031311 | FO | NEWLAND CHRISTINE &amp; DONALD | 1250629 | 1260629 | 12 | E | 0 | 0441 | 045 | F2 | 680 | 2500 | 5641 | 0.00 | 0 |
| FO0031316 | FO | STALEY BRENDA M | 1251214 | 1261214 | 12 | A | 0 | 0364 | 141 | F2 | 420 | 2500 | 2288 | 0.00 | 0 |
| FO0031317 | FO | FENSTERMAKER FARMS LLC | 1260409 | 1270409 | 12 | A | 0 | 0178 | 021 | F3 | 440 | 1000 | 6231 | 0.00 | 0 |
| FO0031322 | FO | HAMMOND DONALD &amp; RONALD | 1260119 | 1270119 | 12 | A | 0 | 0269 | 127 | F5 | 870 | 2500 | 6257 | 0.00 | 0 |
| FO0031326 | FO | WORTHINGTON JOAN E | 1250924 | 1260924 | 12 | A | 0 | 0242 | 023 | F3 | 270 | 2500 | 3170 | 166.00 | 1251018 |
| FO0031331 | FO | BAUMGARTNER RONALD B | 1260105 | 1270105 | 12 | A | 0 | 0261 | 047 | F2 | 840 | 1000 | 13469 | 0.00 | 0 |
| FO0031339 | FO | HOCHSTETLER &amp; SONS FARMS | 1260529 | 1270529 | 12 | A | 0 | 0181 | 097 | F5 | 540 | 5000 | 8552 | 0.00 | 0 |
| FO0031346 | FO | SHAFFER FARMS LLC | 1250817 | 1260817 | 12 | A | 0 | 0314 | 097 | F3 | 640 | 1000 | 4288 | 0.00 | 0 |
| FO0031354 | FO | LONGSTRETH RAYMOND &amp; SANDRA | 1260531 | 1270531 | 12 | A | 0 | 0181 | 117 | F3 | 590 | 5000 | 12731 | 0.00 | 0 |
| FO0031363 | FO | BRICKER RAYMOND &amp; KENNETH | 1251112 | 1261112 | 12 | A | 0 | 0225 | 083 | F5 | 730 | 2500 | 12130 | 0.00 | 0 |
| FO0031368 | FO | WINTERS ALICE &amp; ERIC | 1250807 | 1260807 | 12 | A | 0 | 0334 | 117 | F5 | 430 | 2500 | 6075 | 848.00- | 1260520 |
| FO0031372 | FO | KNISLEY HAROLD &amp; SHARON | 1251113 | 1261113 | 12 | A | 0 | 0106 | 021 | F3 | 310 | 2500 | 3961 | 0.00 | 0 |
| FO0031380 | FO | RINEHART FARMS LLC | 1251002 | 1261002 | 12 | A | 0 | 0287 | 083 | F3 | 300 | 5000 | 5281 | 0.00 | 0 |
| FO0031382 | FO | ADKINS ERIC B | 1260327 | 1270327 | 12 | A | 0 | 0106 | 021 | F3 | 710 | 1000 | 4805 | 0.00 | 0 |
| FO0031384 | FO | BLANKENSHIP FARMS LLC | 1260401 | 1270401 | 12 | A | 0 | 0473 | 091 | F5 | 650 | 1000 | 5019 | 0.00 | 0 |
| FO0031388 | FO | SHOEMAKER FARMS LLC | 1260512 | 1270512 | 12 | A | 0 | 0308 | 089 | F2 | 680 | 1000 | 11663 | 1601.00- | 1260630 |
| FO0031389 | FO | GRUBB DAIRY LLC | 1251102 | 1261102 | 12 | A | 0 | 0369 | 021 | F2 | 790 | 2500 | 7401 | 0.00 | 0 |
| FO0031393 | FO | ECKHART CHRISTINE E | 1260109 | 1270109 | 12 | A | 0 | 0169 | 083 | F3 | 260 | 1000 | 9593 | 1110.00 | 1260617 |
| FO0031395 | FO | MAST CAROL &amp; JASON | 1260317 | 1270317 | 12 | A | 0 | 0261 | 047 | F3 | 430 | 2500 | 11345 | 0.00 | 0 |
| FO0031398 | FO | GARVER RUTH &amp; TERESA | 1260529 | 1270529 | 12 | A | 0 | 0386 | 023 | F3 | 830 | 2500 | 7981 | 0.00 | 0 |
| FO0031406 | FO | STOUT ALICE &amp; RAYMOND | 1251223 | 1261223 | 12 | A | 0 | 0369 | 021 | F3 | 540 | 2500 | 2813 | 0.00 | 0 |
| FO0031408 | FO | KNISLEY GARY &amp; RUTH | 1250619 | 1260619 | 12 | E | 0 | 0386 | 159 | F5 | 710 | 2500 | 9916 | 0.00 | 0 |
| FO0031416 | FO | DETWEILER RUTH P | 1260421 | 1270421 | 12 | A | 0 | 0166 | 089 | F2 | 520 | 5000 | 2521 | 0.00 | 0 |
| FO0031419 | FO | BAUMGARTNER GLENN &amp; LARRY | 1250701 | 1260701 | 12 | A | 0 | 0240 | 021 | F5 | 830 | 2500 | 6643 | 0.00 | 0 |
| FO0031428 | FO | FRALEY FAMILY FARMS LLC | 1251122 | 1261122 | 12 | A | 0 | 0473 | 091 | F3 | 280 | 2500 | 9912 | 0.00 | 0 |
| FO0031437 | FO | WINTERS FAMILY FARMS LLC | 1260613 | 1270613 | 12 | A | 0 | 0210 | 129 | F3 | 800 | 5000 | 3480 | 0.00 | 0 |
| FO0031441 | FO | COBLENTZ JOAN A | 1260527 | 1270527 | 12 | A | 0 | 0128 | 045 | F2 | 540 | 2500 | 11304 | 0.00 | 0 |
| FO0031444 | FO | MULLINS CHARLES F | 1250909 | 1260909 | 12 | A | 0 | 0308 | 089 | F3 | 850 | 1000 | 9570 | 340.00 | 1251013 |
| FO0031453 | FO | ZIMMERMAN CAROL J | 1260415 | 1270415 | 12 | A | 0 | 0269 | 073 | F3 | 740 | 5000 | 2859 | 0.00 | 0 |
| FO0031458 | FO | SNIDER &amp; SONS FARMS | 1251206 | 1261206 | 12 | A | 0 | 0115 | 023 | F3 | 470 | 2500 | 11005 | 0.00 | 0 |
| FO0031466 | FO | MULLINS BRIAN &amp; DOUGLAS | 1251203 | 1261203 | 12 | A | 0 | 0443 | 049 | F5 | 770 | 1000 | 9419 | 0.00 | 0 |
| FO0031469 | FO | RATCLIFF FARMS LLC | 1251011 | 1261011 | 12 | A | 0 | 0178 | 023 | F5 | 610 | 2500 | 4318 | 0.00 | 0 |
| FO0031474 | FO | WALTERS CHARLES &amp; DIANE | 1251112 | 1261112 | 12 | A | 0 | 0287 | 083 | F2 | 550 | 2500 | 4652 | 811.00 | 1260320 |
| FO0031476 | FO | HENSLEY DOUGLAS P | 1250814 | 1260814 | 12 | A | 0 | 0269 | 119 | F2 | 260 | 2500 | 6403 | 0.00 | 0 |
| FO0031479 | FO | SNIDER NANCY &amp; STEVEN | 1250923 | 1260923 | 12 | A | 0 | 0404 | 041 | F5 | 720 | 2500 | 3748 | 0.00 | 0 |

… (4,357 more rows and more columns in the original file)

**Sheet: PH Data**

| PolicyHarbor policy file, Mock 2 (as received) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PI-26-03.9.  PolicyHarbor\_Mock2\_Policies\_20260630.csv, 4,151 records in file order. Nothing changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PolicyNumber | ProductCode | NamedInsured | EffectiveDate | ExpirationDate | TermMonths | PolicyStatus | ProducerCode | County | FormCode | CoverageLimit | Deductible | BasePremium | EndorsementPremium | EndorsementDate | WrittenPremium |
| DF-0070404 | DWELL | SLAUGHTER EARL &amp; JEFFREY | 2026-02-09 | 2027-02-09 | 12 | ACTIVE | P20948 | Licking | DP-3 | 120000 | 1000 | 672 | 0 |   | 672 |
| DF-0070405 | DWELL | HOCHSTETLER LARRY &amp; LOIS | 2026-06-04 | 2027-06-04 | 12 | ACTIVE | P21713 | Logan | DP-3 | 160000 | 1000 | 1155 | 0 |   | 1155 |
| DF-0070408 | DWELL | SCHLABACH THOMAS K | 2026-04-23 | 2027-04-23 | 12 | ACTIVE | P21003 | Hocking | DP-3 | 300000 | 500 | 2012 | 0 |   | 2012 |
| DF-0070410 | DWELL | NEWLAND JANET D | 2025-09-15 | 2026-09-15 | 12 | ACTIVE | P21007 | Madison | DP-3 | 220000 | 1000 | 2095 | 0 |   | 2095 |
| DF-0070415 | DWELL | SHOEMAKER KENNETH &amp; THOMAS | 2025-10-20 | 2026-10-20 | 12 | ACTIVE | P20858 | Logan | DP-3 | 180000 | 2500 | 1681 | 0 |   | 1681 |
| DF-0070422 | DWELL | GOODRICH WILLIAM &amp; JEFFREY | 2026-05-23 | 2027-05-23 | 12 | ACTIVE | P21713 | Logan | DP-3 | 220000 | 500 | 795 | 0 |   | 795 |
| DF-0070423 | DWELL | GOODRICH WILLIAM &amp; BRIAN | 2026-01-16 | 2026-07-16 | 6 | ACTIVE | P21708 | Perry | DP-3 | 120000 | 500 | 998 | -177 | 2026-06-19 | 821 |
| DF-0070426 | DWELL | KNISLEY DENNIS &amp; NANCY | 2026-05-21 | 2027-05-21 | 12 | ACTIVE | P20315 | Hocking | DP-1 | 140000 | 1000 | 1219 | 0 |   | 1219 |
| DF-0070433 | DWELL | OVERHOLT CAROL J | 2025-11-29 | 2026-11-29 | 12 | ACTIVE | P21565 | Marion | DP-3 | 160000 | 2500 | 1350 | 0 |   | 1350 |
| DF-0070441 | DWELL | WISEMAN STEVEN D | 2026-05-04 | 2026-11-04 | 6 | PENDCAN | P20890 | Knox | DP-3 | 120000 | 2500 | 484 | 0 |   | 484 |
| DF-0070450 | DWELL | BLANKENSHIP WAYNE E | 2025-12-24 | 2026-12-24 | 12 | ACTIVE | P20890 | Pickaway | DP-1 | 130000 | 500 | 1233 | 0 |   | 1233 |
| DF-0070458 | DWELL | RATCLIFF DALE S | 2026-05-17 | 2026-11-17 | 6 | ACTIVE | P21300 | Ross | DP-3 | 160000 | 500 | 506 | 0 |   | 506 |
| DF-0070465 | DWELL | KAUFFMAN JASON J | 2026-06-30 | 2026-12-30 | 6 | ACTIVE | P21746 | Hocking | DP-3 | 200000 | 500 | 365 | 0 |   | 365 |
| DF-0070470 | DWELL | ZIMMERMAN KAREN S | 2026-06-27 | 2026-12-27 | 6 | ACTIVE | P20450 | Champaign | DP-3 | 100000 | 2500 | 414 | 0 |   | 414 |
| DF-0070476 | DWELL | BRENNEMAN BRIAN &amp; ALICE | 2026-06-22 | 2027-06-22 | 12 | ACTIVE | P21708 | Perry | DP-1 | 310000 | 500 | 1258 | 0 |   | 1258 |
| DF-0070485 | DWELL | DAUGHERTY JASON &amp; PAUL | 2025-09-09 | 2026-09-09 | 12 | ACTIVE | P21775 | Delaware | DP-3 | 200000 | 2500 | 835 | 0 |   | 835 |
| DF-0070495 | DWELL | GRUBB DEBORAH F | 2026-02-05 | 2027-02-05 | 12 | ACTIVE | P20890 | Pickaway | DP-3 | 150000 | 1000 | 960 | 0 |   | 960 |
| DF-0070499 | DWELL | MCKENZIE HAROLD B | 2025-07-22 | 2026-07-22 | 12 | ACTIVE | P21887 | Licking | DP-3 | 290000 | 1000 | 1598 | 0 |   | 1598 |
| DF-0070505 | DWELL | ADKINS BRIAN &amp; MARY | 2026-06-13 | 2026-12-13 | 6 | ACTIVE | P20334 | Franklin | DP-3 | 320000 | 500 | 588 | 0 |   | 588 |
| DF-0070509 | DWELL | CALDWELL JASON &amp; WAYNE | 2026-03-14 | 2026-09-14 | 6 | ACTIVE | P20402 | Madison | DP-1 | 200000 | 500 | 785 | 0 |   | 785 |
| DF-0070511 | DWELL | GARVER PROPERTIES LLC | 2026-03-23 | 2026-09-23 | 6 | ACTIVE | P21625 | Champaign | DP-3 | 290000 | 2500 | 664 | 0 |   | 664 |
| DF-0070519 | DWELL | MCCLELLAND DALE W | 2026-05-29 | 2026-11-29 | 6 | ACTIVE | P20736 | Muskingum | DP-3 | 130000 | 1000 | 562 | 0 |   | 562 |
| DF-0070522 | DWELL | REINHARD PROPERTIES LLC | 2026-01-29 | 2027-01-29 | 12 | ACTIVE | P21220 | Fairfield | DP-1 | 150000 | 500 | 1290 | 0 |   | 1290 |
| DF-0070526 | DWELL | CREMEANS DOUGLAS K | 2025-11-20 | 2026-11-20 | 12 | ACTIVE | P21581 | Fayette | DP-1 | 280000 | 500 | 878 | 0 |   | 878 |
| DF-0070532 | DWELL | CALDWELL SCOTT D | 2026-02-02 | 2027-02-02 | 12 | ACTIVE | P21618 | Delaware | DP-3 | 150000 | 2500 | 1333 | 215 | 2026-03-06 | 1548 |
| DF-0070536 | DWELL | DETWEILER CHRISTINE &amp; JOSEPH | 2025-10-28 | 2026-10-28 | 12 | ACTIVE | P20267 | Union | DP-1 | 160000 | 2500 | 1626 | 0 |   | 1626 |
| DF-0070544 | DWELL | MILLER RENTALS LLC | 2026-04-09 | 2027-04-09 | 12 | ACTIVE | P21015 | Clark | DP-3 | 210000 | 2500 | 1292 | 0 |   | 1292 |
| DF-0070550 | DWELL | KIRKPATRICK RONALD &amp; FRANK | 2026-02-15 | 2026-08-15 | 6 | ACTIVE | P20352 | Fairfield | DP-3 | 260000 | 500 | 608 | 0 |   | 608 |
| DF-0070553 | DWELL | COBLENTZ RENTALS LLC | 2026-06-11 | 2026-12-11 | 6 | ACTIVE | P21015 | Clark | DP-1 | 210000 | 1000 | 451 | 0 |   | 451 |
| DF-0070557 | DWELL | TROYER RENTALS LLC | 2026-06-20 | 2026-12-20 | 6 | ACTIVE | P21618 | Delaware | DP-3 | 150000 | 500 | 824 | 0 |   | 824 |
| DF-0070565 | DWELL | RUTLEDGE ELAINE &amp; NANCY | 2025-07-02 | 2026-07-02 | 12 | ACTIVE | P21040 | Licking | DP-1 | 260000 | 2500 | 1920 | 0 |   | 1920 |
| DF-0070566 | DWELL | BAUMGARTNER JOSEPH &amp; WILLIAM | 2026-03-11 | 2026-09-11 | 6 | ACTIVE | P21625 | Champaign | DP-1 | 260000 | 2500 | 302 | 0 |   | 302 |
| DF-0070573 | DWELL | TACKETT BRIAN &amp; DALE | 2025-10-01 | 2026-10-01 | 12 | ACTIVE | P21015 | Clark | DP-3 | 80000 | 1000 | 1143 | 0 |   | 1143 |
| DF-0070580 | DWELL | FENSTERMAKER RUTH G | 2026-06-14 | 2027-06-14 | 12 | ACTIVE | P21625 | Champaign | DP-1 | 180000 | 2500 | 1893 | 0 |   | 1893 |
| DF-0070581 | DWELL | SHAFFER CAROL &amp; PHILIP | 2025-07-06 | 2026-07-06 | 12 | ACTIVE | P21746 | Hocking | DP-1 | 100000 | 2500 | 1314 | 0 |   | 1314 |
| DF-0070589 | DWELL | JUSTICE SHARON &amp; MICHAEL | 2026-03-22 | 2026-09-22 | 6 | ACTIVE | P20948 | Licking | DP-1 | 120000 | 500 | 613 | 0 |   | 613 |
| DF-0070592 | DWELL | CALDWELL DALE P | 2026-06-19 | 2027-06-19 | 12 | ACTIVE | P20271 | Fayette | DP-3 | 140000 | 1000 | 1311 | 0 |   | 1311 |
| DF-0070609 | DWELL | YOUNG ELAINE S | 2026-02-27 | 2026-08-27 | 6 | ACTIVE | P20625 | Marion | DP-1 | 260000 | 2500 | 708 | 0 |   | 708 |
| DF-0070614 | DWELL | GOODRICH RAYMOND G | 2026-01-06 | 2027-01-06 | 12 | ACTIVE | P21551 | Clark | DP-1 | 150000 | 1000 | 768 | 0 |   | 768 |
| DF-0070615 | DWELL | AMSTUTZ WILLIAM &amp; RAYMOND | 2026-05-11 | 2027-05-11 | 12 | ACTIVE | P21284 | Pickaway | DP-3 | 240000 | 2500 | 1090 | 0 |   | 1090 |
| DF-0070624 | DWELL | GALLOWAY KAREN F | 2026-06-22 | 2026-12-22 | 6 | ACTIVE | P20315 | Hocking | DP-3 | 300000 | 1000 | 514 | 0 |   | 514 |
| DF-0070625 | DWELL | MORELAND MARK B | 2026-03-23 | 2027-03-23 | 12 | ACTIVE | P20267 | Union | DP-3 | 230000 | 1000 | 1282 | 0 |   | 1282 |
| DF-0070634 | DWELL | VANCE MARY &amp; TERESA | 2026-06-27 | 2027-06-27 | 12 | ACTIVE | P20315 | Hocking | DP-3 | 310000 | 2500 | 977 | 0 |   | 977 |
| DF-0070640 | DWELL | WILLIAMSON AARON &amp; DONALD | 2025-10-31 | 2026-10-31 | 12 | ACTIVE | P20267 | Union | DP-3 | 180000 | 1000 | 1481 | 144 | 2026-04-06 | 1625 |
| DF-0070646 | DWELL | ADKINS RENTALS LLC | 2026-01-12 | 2027-01-12 | 12 | ACTIVE | P20858 | Logan | DP-1 | 210000 | 500 | 834 | 0 |   | 834 |
| DF-0070648 | DWELL | VANCE AARON &amp; LARRY | 2026-06-11 | 2026-12-11 | 6 | ACTIVE | P21775 | Delaware | DP-3 | 210000 | 1000 | 744 | 0 |   | 744 |
| DF-0070656 | DWELL | HOLLOWAY JUDITH &amp; GLENN | 2026-02-22 | 2027-02-22 | 12 | ACTIVE | P20890 | Pickaway | DP-3 | 210000 | 500 | 1756 | 0 |   | 1756 |
| DF-0070663 | DWELL | YODER RENTALS LLC | 2026-01-24 | 2027-01-24 | 12 | ACTIVE | P21775 | Delaware | DP-3 | 310000 | 2500 | 815 | 0 |   | 815 |
| DF-0070668 | DWELL | MORELAND SUSAN B | 2026-01-21 | 2027-01-21 | 12 | ACTIVE | P21618 | Franklin | DP-3 | 130000 | 500 | 697 | 0 |   | 697 |
| DF-0070680 | DWELL | ECKHART SHARON J | 2025-07-28 | 2026-07-28 | 12 | ACTIVE | P21713 | Logan | DP-3 | 80000 | 1000 | 2078 | 0 |   | 2078 |
| DF-0070688 | DWELL | HOLLOWAY PROPERTIES LLC | 2026-06-22 | 2026-12-22 | 6 | ACTIVE | P21040 | Licking | DP-3 | 270000 | 500 | 408 | 0 |   | 408 |
| DF-0070690 | DWELL | YODER PAUL H | 2026-03-06 | 2026-09-06 | 6 | ACTIVE | P20625 | Marion | DP-1 | 270000 | 500 | 460 | 0 |   | 460 |
| DF-0070691 | DWELL | KAUFFMAN HAROLD &amp; ERIC | 2026-04-14 | 2027-04-14 | 12 | ACTIVE | P21746 | Hocking | DP-3 | 210000 | 2500 | 1596 | 0 |   | 1596 |
| DF-0070696 | DWELL | EBERSOLE RENTALS LLC | 2026-05-11 | 2027-05-11 | 12 | ACTIVE | P20267 | Union | DP-3 | 260000 | 500 | 1151 | 0 |   | 1151 |
| DF-0070701 | DWELL | CRABTREE CHARLES W | 2026-01-08 | 2026-07-08 | 6 | ACTIVE | P20267 | Union | DP-3 | 90000 | 500 | 761 | 0 |   | 761 |
| DF-0070705 | DWELL | SHOEMAKER RUTH &amp; CHRISTINE | 2026-05-19 | 2026-11-19 | 6 | ACTIVE | P20638 | Morrow | DP-3 | 90000 | 500 | 864 | 0 |   | 864 |
| DF-0070714 | DWELL | MAST STEVEN K | 2026-01-06 | 2027-01-06 | 12 | ACTIVE | P21798 | Fairfield | DP-3 | 180000 | 2500 | 1774 | 0 |   | 1774 |

… (4,094 more rows and more columns in the original file)

**Sheet: Crosswalk**

| Crosswalk tables used for the field tests |   |   |   |   |   |
|---|---|---|---|---|---|
| PI-26-03.10.  Copied from PMS\_to\_PolicyHarbor\_Crosswalk\_v2.0.xlsx. Column A is a lookup key I added: table name, then PMS code. |   |   |   |   |   |
| Lookup key | Table | PMS code | PMS meaning / agency | PolicyHarbor value | Source sheet and row |
| Product\|FO | Product | FO | Farmowners | FARM | Codes, row 2 |
| Product\|HO | Product | HO | Country Homeowners | HOME | Codes, row 3 |
| Product\|DF | Product | DF | Dwelling Fire | DWELL | Codes, row 4 |
| Product\|PU | Product | PU | Personal &amp; Farm Umbrella | UMBR | Codes, row 5 |
| Status\|A | Status | A | Active | ACTIVE | Codes, row 6 |
| Status\|PC | Status | PC | Pending cancellation, notice sent, coverage still in force | PENDCAN | Codes, row 7 |
| Status\|C | Status | C | Cancelled | (not converted) | Codes, row 8 |
| Status\|E | Status | E | Expired, awaiting purge | (not converted) | Codes, row 9 |
| Pay plan\|A | Pay plan | A | Annual | ANNUAL | Codes, row 10 |
| Pay plan\|S | Pay plan | S | Semi-annual | SEMI | Codes, row 11 |
| Pay plan\|Q | Pay plan | Q | Quarterly | QTR | Codes, row 12 |
| Pay plan\|M | Pay plan | M | Monthly, direct bill | MON-DIR | Codes, row 13 |
| Pay plan\|E | Pay plan | E | Monthly, electronic funds transfer | MON-EFT | Codes, row 14 |
| Bill-to\|I | Bill-to | I | Insured | INSURED | Codes, row 15 |
| Bill-to\|M | Bill-to | M | Mortgagee | MORTGAGEE | Codes, row 16 |
| Form\|F2 | Form | F2 | Farm broad form | FARM-BROAD | Codes, row 17 |
| Form\|F3 | Form | F3 | Farm special form | FARM-SPECIAL | Codes, row 18 |
| Form\|F5 | Form | F5 | Farm comprehensive form | FARM-COMP | Codes, row 19 |
| Form\|H3 | Form | H3 | Homeowners special | HO-3 | Codes, row 20 |
| Form\|H5 | Form | H5 | Homeowners comprehensive | HO-5 | Codes, row 21 |
| Form\|H8 | Form | H8 | Homeowners modified | HO-8 | Codes, row 22 |
| Form\|D1 | Form | D1 | Dwelling basic | DP-1 | Codes, row 23 |
| Form\|D3 | Form | D3 | Dwelling special | DP-3 | Codes, row 24 |
| Form\|U1 | Form | U1 | Umbrella | UMB-1 | Codes, row 25 |
| County\|021 | County | 021 |   | Champaign | County, row 2 |
| County\|023 | County | 023 |   | Clark | County, row 3 |
| County\|041 | County | 041 |   | Delaware | County, row 4 |
| County\|045 | County | 045 |   | Fairfield | County, row 5 |
| County\|047 | County | 047 |   | Fayette | County, row 6 |
| County\|049 | County | 049 |   | Franklin | County, row 7 |
| County\|073 | County | 073 |   | Hocking | County, row 8 |
| County\|083 | County | 083 |   | Knox | County, row 9 |
| County\|089 | County | 089 |   | Licking | County, row 10 |
| County\|091 | County | 091 |   | Logan | County, row 11 |
| County\|097 | County | 097 |   | Madison | County, row 12 |
| County\|101 | County | 101 |   | Marion | County, row 13 |
| County\|117 | County | 117 |   | Morrow | County, row 14 |
| County\|119 | County | 119 |   | Muskingum | County, row 15 |
| County\|127 | County | 127 |   | Perry | County, row 16 |
| County\|129 | County | 129 |   | Pickaway | County, row 17 |
| County\|141 | County | 141 |   | Ross | County, row 18 |
| County\|159 | County | 159 |   | Union | County, row 19 |
| Producer\|0106 | Producer | 0106 | Worthington Insurance Services, Champaign Co. | P20450 | Producer, row 5 |
| Producer\|0115 | Producer | 0115 | Amstutz Insurance Agency, Clark Co. | P20286 | Producer, row 6 |
| Producer\|0119 | Producer | 0119 | Detweiler Farm Insurance Agency, Delaware Co. | P20529 | Producer, row 7 |
| Producer\|0128 | Producer | 0128 | Galloway Farm Insurance Agency, Fairfield Co. | P20148 | Producer, row 8 |
| Producer\|0146 | Producer | 0146 | Hartley Farm Insurance Agency, Fayette Co. | P20271 | Producer, row 9 |
| Producer\|0160 | Producer | 0160 | Newland Insurance Agency, Franklin Co. | P20334 | Producer, row 10 |
| Producer\|0166 | Producer | 0166 | Shoemaker &amp; Associates Insurance, Hocking Co. | P21746 | Producer, row 11 |
| Producer\|0169 | Producer | 0169 | VanMeter Insurance Services, Knox Co. | P21682 | Producer, row 12 |
| Producer\|0178 | Producer | 0178 | Fenstermaker Insurance Services, Licking Co. | P20948 | Producer, row 13 |
| Producer\|0180 | Producer | 0180 | Arnett &amp; Associates Insurance, Logan Co. | P21220 | Producer, row 14 |
| Producer\|0181 | Producer | 0181 | Goodrich &amp; Associates Insurance, Madison Co. | P21007 | Producer, row 15 |
| Producer\|0190 | Producer | 0190 | Bricker Insurance Services, Marion Co. | P21565 | Producer, row 16 |
| Producer\|0191 | Producer | 0191 | Coblentz Insurance Agency, Morrow Co. | P21582 | Producer, row 17 |
| Producer\|0204 | Producer | 0204 | Fraley Insurance Agency, Muskingum Co. | P21442 | Producer, row 18 |
| Producer\|0208 | Producer | 0208 | Foust Insurance Agency, Perry Co. | P20169 | Producer, row 19 |

… (31 more rows in the original file)
