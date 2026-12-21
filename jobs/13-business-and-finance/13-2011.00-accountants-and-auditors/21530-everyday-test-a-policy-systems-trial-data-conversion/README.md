# Test a policy system's trial data conversion

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Accountants and Auditors](../README.md) › everyday assignment for O\*NET task 21530

> **O\*NET task:** Conduct pre-implementation audits to determine if systems and programs under development will work as planned.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test an insurer's trial load of 4,151 policies into its new system against eight acceptance criteria and rate whether it is ready to go live. |
|:---|:---|
| Employer (invented) | Alum Creek Mutual Insurance Company, Columbus, OH |
| To hand over | Excel workpaper |
| Time a person needs from scratch | **21 hours** (three estimates: 21, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beatriz Ward <bward@alumcreekmutual.com>  
> **To:** Ryan Simmons <rsimmons@alumcreekmutual.com>  
> **Cc:** Anthony Lindqvist <alindqvist@alumcreekmutual.com>  
> **Date:** Thursday, July 16, 2026, 8:42 AM  
> **Subject:** PolicyHarbor Mock 2 testing
>
> Hi Ryan,
>
> Welcome back! I hope the lake was everything you wanted it to be.
>
> The Mock 2 files for PolicyHarbor came in while you were out, and I'd love for you to take the testing. The Steering Committee meets Wednesday the 22nd, and Astrid is counting on us to say whether the Farm & Rural conversion is ready.
>
> Please test the Mock 2 load against the eight acceptance criteria in section 6 of the Conversion Plan and put it all in one Excel workpaper, reference PI-26-03. I'd like it to have:
>
> - a front tab with our readiness rating, the result for each criterion, and what has to be fixed before cutover. I'll take this page into the meeting, so write it for Astrid and Olga
> - the testing behind each criterion, including your own unearned premium calculation and the retest of the Mock 1 defects
> - the written and unearned premium differences between PMS and PolicyHarbor, by product, broken out by cause
> - an exception list by policy number that Piotr and Adaeze can work from
>
> Attached:
>
> - the June 30 PMS extract and the PolicyHarbor policy file from Mock 2
> - the Conversion Plan and the crosswalk
> - Harborline's load control report
> - Piotr's Mock 1 defect log
> - Olga's June unearned premium tie-out. I've already reviewed this one, so you can rely on the balances
>
> Could you have it to Anthony by end of day Monday? He's set aside Tuesday morning to review, and then he and I will go through it together. He hasn't been close to this project, so please make sure he can follow each number back to its source.
>
> Thank you, Ryan. I'm so glad this one is in your hands.
>
> Beatriz
>
> Beatriz Ward, CPA, CIA  
> Director of Internal Audit  
> Alum Creek Mutual Insurance Company, Columbus, Ohio

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GL\_Unearned\_Premium\_Tieout\_0626.xlsx](inputs/GL_Unearned_Premium_Tieout_0626.xlsx) · Excel workbook, 7 KB
- [Mock1\_Defect\_Log.xlsx](inputs/Mock1_Defect_Log.xlsx) · Excel workbook, 6 KB
- [Mock2\_Load\_Control\_Report.txt](inputs/Mock2_Load_Control_Report.txt) · text, 2 KB
- [PMS\_INFORCE\_20260630.csv](inputs/PMS_INFORCE_20260630.csv) · CSV table, 454 KB
- [PMS\_to\_PolicyHarbor\_Crosswalk\_v2.0.xlsx](inputs/PMS_to_PolicyHarbor_Crosswalk_v2.0.xlsx) · Excel workbook, 11 KB
- [PolicyHarbor\_Conversion\_and\_Acceptance\_Plan\_v2.1.pdf](inputs/PolicyHarbor_Conversion_and_Acceptance_Plan_v2.1.pdf) · PDF, 8 KB
- [PolicyHarbor\_Mock2\_Policies\_20260630.csv](inputs/PolicyHarbor_Mock2_Policies_20260630.csv) · CSV table, 637 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PI-26-03\_PolicyHarbor\_Mock2\_Testing.xlsx](output/PI-26-03_PolicyHarbor_Mock2_Testing.xlsx) · Excel workbook, 3.5 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Beatriz,
>
> The Mock 2 workpaper, PI-26-03, is ready for Anthony. **My rating is Not ready: only AC-2 (no duplicates) is met.** Section 7 of the Conversion Plan then requires the causes to be fixed, and Mock 3 (August 8) run and passed, before the August 19 decision. The plan has no later test date if Mock 3 fails.
>
> Four problems cause every failure:
>
> | Problem | Effect in Mock 2 |
> |---|---|
> | Farmowners was loaded on build 4.1.7, not 4.2.1 | 48 return premiums loaded as charges, overstating written premium by \$82,780 and unearned by \$53,272. 259 bank-draft policies loaded as direct bill. |
> | Endorsement premium is earned over the full term, not from the endorsement date | 330 policies across all products; unearned understated by a net \$23,245 |
> | Agents 0488 and 0491 are missing from the producer table | 29 policies rejected: \$78,412 written, \$70,935 unearned |
> | The policy status file was two days older than the policy extract | 7 cancelled policies loaded as active: \$25,765 written, \$12,768 unearned |
>
> **Likely questions on Wednesday**
> - **Farmowners passes the unearned premium total (AC-7) only because its errors offset.** It is off by \$839, or 0.02%. Correcting the farm build alone would move it to about 1.07% short.
> - **Two Mock 1 defects marked closed are not fixed for Farmowners.** These are D-02 (return premiums) and D-07 (bank draft). The endorsement error is not in the defect log, and build 4.2.1 does not fix it.
>
> I relied on Olga's balances as you asked, and the PMS extract agrees to them for all four products. Every written and unearned difference is explained, with nothing left over. Anthony should start with the Guide tab, which shows how to trace a number back to its source.
>
> **To confirm before the meeting**
> 1. Can Harborline run the reject detail report (CNV-910)? I inferred the missing agents from the data, because the control report doesn't name the rejected field.
> 2. Can Piotr confirm how the status file is scheduled? I inferred that cause from the file times and cancellation dates.
> 3. Do Piotr and Adaeze accept the fixes I put against their names? The owners are my proposal and I haven't discussed them with either.
> 4. Can Harborline show that second mortgagees are now on the policies? D-03 shows no duplicates, but neither file has a mortgagee field.
>
> I tested the policy file only, not bills, bank drafts or commissions. The sign-off dates are blank for the three of us.
>
> Ryan
>
> Files are in /work/output:
> - PI-26-03_PolicyHarbor_Mock2_Testing.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Everything requested is there. The "not ready" rating follows the plan's rules, the key counts I recalculated from the source files match, every difference is traced to a cause, and the front page is clear enough for the meeting.
- **Nothing** (counts). The main counts and premium totals matched when I recalculated them from the source files. The "Not ready" rating follows the plan's rules, every dollar difference is explained, and the front page is clear enough for the meeting.
- **Nothing**. The "Not ready" rating is right, and the main counts and dollar totals match my own recalculation from the source files. Every difference is explained by cause, the front page reads plainly, and a reviewer can trace each figure.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workpaper correctly rates the conversion not ready, traces every premium difference to a proven cause, and gives a complete policy-level fix list. Its counts, dollar amounts and conclusions held up when recalculated from the source files, and no real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every premium difference is traced to one of four root causes with nothing unexplained, using live formulas back to the source files. | Every premium difference is traced to a named root cause with nothing unexplained, including showing that Farmowners passes one test only because errors offset. | Every premium difference is traced by policy to a root cause with nothing left unexplained, including errors that offset and hide behind a pass. |
| What holds it back | The summary page and the very wide policy-level tabs are dense, and some causes and owners still need confirming with Piotr and Harborline. | The front page is dense for a committee meeting, and the detail tabs and exception list print very small. | The test tabs are dense, and a reviewer new to the project must work through long formulas and a very wide policy sheet. |
| Why this grade | It gives the right "Not ready" rating, finds all four root causes, and shows that Farmowners passes one test only because errors offset. The reviewer can trace every figure, and the fix list is ready to use. | The rating is right and my recount of the key figures matched. It finds all four underlying causes, including a new calculation error, and lets a newcomer trace every number through live formulas. Few professionals would deliver this much. | It gives the right "Not ready" rating on a clear one-page front sheet and finds all four root causes. Its figures agree to the source reports, and the live formulas let the reviewer trace them. Few professionals would deliver this much. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main figures from the source files and they matched. The rating follows the plan, and every difference is traced to a cause. The overlap between two errors is explained in the workbook and changes no conclusion or fix.
- **Nothing** (counts). I recomputed the main counts and dollar figures from the source files and they agree. The rating, causes and fixes are sound. The overlap between two errors is explained in the causes tab and changes no decision.
- **Nothing**. The rating, counts and dollar differences match my own recalculation from the source files. The two farm figures that seem inconsistent are both right, are explained on a supporting tab, and change no decision or fix.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The front page and message say the old farm program overstated unearned premium by \$53,272, yet their "fix it alone" result implies about \$38,600. Two errors overlap on 48 policies; only a back tab says so, so the figures look inconsistent. *(wording)*

The verdict: The workpaper reaches the right rating, Not ready, and its counts, dollar differences and causes all hold up and trace to source. The only flaw is small: the front page doesn't explain that two unearned premium errors overlap, so two figures seem not to match.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It explains every premium difference by product and cause to zero, and shows Farmowners passes its unearned premium test only because errors offset. | Explains every dollar of premium difference by product and cause with nothing left over, and shows that Farmowners passes only because its errors offset. | Every premium difference is traced to a named cause with nothing unexplained, and it shows Farmowners passes one test only because errors cancel out. |
| What holds it back | The front page gives \$53,272 for the farm sign error without saying it overlaps the endorsement error, so the fix-alone figure looks inconsistent. | The front page gives a \$53,272 farm effect that does not square with its own fix-it-alone figure unless the reader finds a back-tab note. | The front page gives \$53,272 for the farm program error without saying it overlaps another error, so the "fix it alone" figure looks inconsistent. |
| Why this grade | The rating is right, all four root causes are found, and every number traces by live formula to the source files. The front page is ready for the meeting; the only slip is a small unexplained overlap. | The rating is right, all four root causes are found, and every number traces by live formula to its source. The front page is ready for the meeting, and the one inconsistency is harmless. | The rating is right, all eight tests cover every policy, and live formulas trace each number to its source. It finds root causes many would miss and states what is inferred. The only slip is a small unexplained overlap. |

<details>
<summary>1 report that did not hold when checked</summary>

- The note says that before offsets the four problems add up to \$160,219. That figure is not before offsets. It adds absolute net totals by product and cause, so increases and decreases within the endorsement error are still netted. The true gross figure on the workpaper's own split is about \$164,688.
  - Dropped: The four problems' stated totals do add up to \$160,219, and the endorsement figure is already labelled net. "Before offsets" means offsets between problems.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt scope from the PMS extract under Plan 4.1: 4,173 in scope, 4,144 loaded, 29 missing, 7 cancelled policies loaded, no duplicates. All agree with the workpaper by product.
- Retested all 15 AC-3 and AC-4 fields through the crosswalk: 48 endorsement premium signs, 259 pay plans and 31 truncated names are wrong, everything else agrees. Same as the workpaper.
- Recalculated unearned premium for every policy under Plan section 5: 323 policies differ by more than \$1.00 (92.2% pass), and the largest difference from PMS is \$0.70. Agrees.
- Recomputed the AC-5 and AC-7 differences by product, in dollars and percent: they match, including Farmowners at -0.02%.
- Recomputed the differences by cause: rejects, cancelled policies, farm sign error, endorsement period and rounding add up with nothing left over. The farm-build-only projection of -1.07% is right.
- Confirmed the endorsement cause: base plus endorsement earned over the full term reproduces all 4,144 in-scope loaded balances to the cent.
- Checked the reject cause: agents 0488 and 0491 are absent from the Producer table, they account for all 29 rejects, and every other code on those policies is in the crosswalk.
- Checked the cancelled-policy cause: the 7 policies were cancelled June 29 and 30, after the June 28 status file. Agrees.
- Agreed the figures to CNV-900, UPR-410 and the \$1,284 manual journal entry. All are stated correctly.
- Checked AC-8 against the defect log: D-02 and D-07 fail for Farmowners only, and the other five severity 1 and 2 defects are corrected. D-08 is handled correctly as deferred.
- Compared the PMS Data and PH Data tabs with the source CSV files cell by cell: no value differences.
- Checked Policy Test formulas in all 4,414 rows: consistent, with no error values anywhere in the workbook.
- Checked the Exceptions list: 704 lines and 612 policies. The endorsement and sign amounts, policy sets and cross-references to other causes are correct.
- Applied the rating rule in Plan section 7: Not ready is the correct rating, and the Mock 3 and decision dates match the Plan.
- Checked the message and Guide claims against the files, and viewed the Summary and most test tab page images: the claims hold and nothing is cut off.

Inspector 2:

- Rebuilt scope from the PMS extract under Plan 4.1: 4,173 in scope, 4,144 loaded, 29 missing (agents 0488 and 0491), 7 cancelled policies loaded, no duplicates. All agree to the workpaper.
- Retested all 15 AC-3 and AC-4 fields against the crosswalk: 48 endorsement premium, 259 pay plan and 31 name differences. All agree.
- Recalculated written premium by product (+49,890 / -15,046 / -4,373 / -338) and unearned premium by product (-839.21 / -22,272.76 / -4,637.43 / -388.56). All agree.
- Recalculated section 5 unearned premium for every policy: 323 of 4,144 are over \$1.00 (92.2% within). The full-term formula reproduces every PolicyHarbor balance to the cent. Agrees.
- Retested defects D-01 to D-08: only D-02 and D-07 fail, and only on Farmowners. Agrees.
- Agreed the CNV-900 counts and dollars and the UPR-410 tie-out balances to the files. The JE 0626-118 explanation is correct.
- Compared the PMS Data and PH Data tabs with the CSV inputs cell by cell: no differences.
- Checked Policy Test formulas for consistency down all 4,414 rows: no breaks. A full recalculation in LibreOffice gave the same values.
- Checked the Exceptions list: 704 lines, 612 policies. Counts and dollars agree to the test tabs, and all 330 endorsement lines match my figures.
- Recomputed the cause 3 / cause 4 split in the other order: the Farmowners sign effect is \$38,576, not \$53,272, and the endorsement-period effect is \$8,549, not \$23,245.
- Viewed the rendered report tabs: the Summary fits one page and nothing important is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rating: Not ready. AC-1, AC-3, AC-4, AC-5, AC-6, AC-7 and AC-8 are not met; only AC-2 (no duplicates) is met. Under plan section 7 the causes must be corrected and Mock 3 (August 8) run and passed before the August 19 decision.
   - The work **agrees**
2. AC-1: 4,173 of 4,414 PMS records are in scope (FO 1,151, HO 1,625, DF 970, PU 427). 4,151 loaded, of which 4,144 are in scope. 29 in-scope policies are missing (FO 9, HO 14, DF 5, PU 1; written premium \$78,412, PMS unearned \$70,934.56), all from agents 0488 and 0491, which are not in the crosswalk built from the April 30 agency master. This equals the 29 E214 rejects.
   - The work **agrees**
3. AC-1, other direction: 7 cancelled policies loaded as ACTIVE (FO 2, HO 4, DF 1; written \$25,765, unearned \$12,768.28). They are all the cancellations processed June 29 and 30, after the June 28 status snapshot used for the load.
   - The work **agrees**
4. AC-3 and AC-4: endorsement premium disagrees on 48 policies, all Farmowners returns loaded as positive (98.84% agreement; written premium overstated \$82,780). All other critical fields agree 100%. Pay plan disagrees on 259 policies, all Farmowners EFT loaded as MON-DIR (93.75%, fails 99.0%). Named insured is cut off on 31 policies (99.25%, passes).
   - The work **agrees**
5. AC-8: D-02 and D-07 are closed in the log but still occur in Farmowners only, because CNV-FARM ran on build 4.1.7 and both fixes are in 4.2.1. D-01, D-03, D-04, D-05 and D-06 retest clean. D-08 is severity 3 and deferred, still present on 31 policies.
   - The work **agrees**
6. AC-6: 323 of 4,144 policies are more than \$1.00 from the independent calculation (92.21% within, 99.5% required), all with endorsements (FO 139, HO 117, DF 55, PU 12). PolicyHarbor earns endorsement premium from the policy effective date, not the endorsement date as section 5.3 requires; that assumption reproduces every PolicyHarbor value to the cent. This is a new defect in all products.
   - The work **agrees**
7. AC-5: written premium differences are FO +\$49,890 (+0.68%), HO -\$15,046 (-0.42%), DF -\$4,373 (-0.45%), PU -\$338 (-0.17%), total +\$30,133 on \$12,079,093. All four exceed 0.05%. By cause: missing policies -\$78,412, cancelled policies +\$25,765, sign error +\$82,780.
   - The work **agrees**
8. AC-7: unearned premium is \$6,044,468.83 against \$6,072,606.79 in PMS, -\$28,137.96. FO -\$839.21 (-0.02%, within 0.10%), HO -\$22,272.76 (-1.24%), DF -\$4,637.43 (-0.92%), PU -\$388.56 (-0.39%). By cause: missing -\$70,934.56, cancelled +\$12,768.28, sign error about +\$53,272, endorsement earning dates about -\$23,245, rounding about +\$1 (the sign and date split depends on the order measured). Farmowners passes only because large errors offset.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
