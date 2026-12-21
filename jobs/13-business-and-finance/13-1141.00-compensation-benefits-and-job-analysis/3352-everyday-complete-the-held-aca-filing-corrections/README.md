# Complete the held ACA filing corrections

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Compensation, Benefits, and Job Analysis Specialists](../README.md) › everyday assignment for O\*NET task 3352

> **O\*NET task:** Ensure company compliance with federal and state laws, including reporting requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Determine which of 66 held employees need a 2025 Form 1095-C, code each month, and finish the employer's 1094-C totals for IRS and DC filing. |
|:---|:---|
| Employer (invented) | Rock Creek Center for the Performing Arts, Washington, DC |
| To hand over | Completed Excel correction workbook, with a short cover email |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Campbell <rcampbell@rockcreekcenter-arts.org>  
> **To:** Jacob Bailey <jbailey@rockcreekcenter-arts.org>  
> **Date:** Wednesday, March 11, 2026, 9:42 AM  
> **Subject:** ACA forms, the 66 Lanyard kicked back
>
> Hi Jacob,
>
> Good news first: Lanyard took 874 of our 2025 1095-Cs with no fuss. The other 66 people are on hold because the coverage, job and hours feeds didn't agree with each other. No shock, given the year we had. Can you work through them?
>
> What I need is Lanyard's correction workbook (the .xlsx, attached) filled in and ready to upload:
>
> - The 1095-C tab: for each person, whether they get a form at all, and if so lines 14, 15 and 16 for every month. A few words in the note column on the odd ones would be great, so we both remember why next year.
> - The 1094-C tab: final numbers for the whole filing, so their accepted forms plus whatever you end up with from the held ones.
>
> Patrick pulled the job history, benefits, measurement, stagehand fund and W-2 files, all cut down to the held people. Names and SSNs are stripped out, so just go by employee ID. Our setup doc has the 2025 rules and rates. Maria's hold report has the counts for the forms they already accepted.
>
> When you send it back, put a few lines in the email telling me who, if anybody, has full-time months with no offer or no safe harbor, and which months. I'd rather hear it from you than from the IRS.
>
> Lanyard wants it by close of business on the 20th to make the March 24 transmission. If I could have it by Tuesday the 17th I'll have time to look it over. They use the same data for the DC filing in April, so we only have to do this once.
>
> Thanks!  
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025\_ACA\_filing\_setup.docx](inputs/2025_ACA_filing_setup.docx) · Word document, 39 KB
- [HRIS\_job\_history\_held.csv](inputs/HRIS_job_history_held.csv) · CSV table, 15 KB
- [Lanyard\_held\_forms\_correction\_TY2025.xlsx](inputs/Lanyard_held_forms_correction_TY2025.xlsx) · Excel workbook, 15 KB
- [Lanyard\_hold\_report\_TY2025.pdf](inputs/Lanyard_hold_report_TY2025.pdf) · PDF, 4 KB
- [W2\_box1\_tipped\_FB\_2025.csv](inputs/W2_box1_tipped_FB_2025.csv) · CSV table, 1 KB
- [benefits\_offers\_elections\_2025.csv](inputs/benefits_offers_elections_2025.csv) · CSV table, 4 KB
- [measurement\_results\_held.xlsx](inputs/measurement_results_held.xlsx) · Excel workbook, 7 KB
- [stagecraft\_fund\_remittances\_2025.xlsx](inputs/stagecraft_fund_remittances_2025.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Lanyard\_held\_forms\_correction\_TY2025.xlsx](output/Lanyard_held_forms_correction_TY2025.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Hi Rosemary,
>
> The Lanyard workbook is filled in and ready for your review. Of the 66 held people, 55 get a form and 11 don't. With the 874 already accepted, the filing total is 929.
>
> **Full-time months with no offer or no safe harbor**
>
> | Employee | Months | What happened |
> |---|---|---|
> | 17500, Stage Door Attendant | Jan–Dec, no offer | Averaged 33.4 hours in initial measurement, so full time for all of 2025. The first offer on record is for 1/1/26. |
> | 17915, Wardrobe Technician | Jun–Sep, no offer | Hired 5/12, but the new-hire packet was missed. Coverage was due 7/1 and started 10/1. |
> | 17180, Server | Jan–Dec, offered but no safe harbor | Waived. Unpaid leave cut W-2 wages to \$14,866.28. The limit is \$1,340.94 for the year and our lowest plan costs \$1,416.00, so it misses by about \$75. |
>
> - **Possible cost:** A penalty applies only if that person got a premium tax credit on the exchange. At the 2025 IRS rate of \$362.50 a month (my figure, not from our setup doc), the most it could be is \$4,350 each for 17500 and 17180, and \$1,450 for 17915.
> - **The larger penalty:** We should be clear of it. At least 99% of full-time staff were offered coverage every month, so the 1094-C offer column is "Yes" all year.
>
> **Calls to check**
> - **17915, June:** I left line 16 blank for June as well as Jul–Sep. The IRS waiting-period relief requires coverage by the first day of the fourth full month (9/1), and we missed that. May is still protected as a partial first month.
> - **15770:** Coverage was cancelled for nonpayment during unpaid leave. IRS rules still treat that as an offer for the rest of the plan year, so Sep–Dec are coded as offered and affordable.
> - **Line 15:** This is always the HD30 employee-only rate for the person's pay tier. It leaves out the tobacco surcharge and the biometric credit, so it won't always match the deduction.
>
> **Two things outside the held group**
> - **Accepted forms:** Maria's report shows 2 to 4 full-time people each month with no offer among the 874. It doesn't give IDs, so please ask her for the list; those are the same kind of exposure.
> - **Employee copies:** As I understand it, 2025 forms were due to employees by March 2. Please confirm with Maria that we posted the website notice that covers this, or get these 55 out right away.
>
> The note column explains the odd ones and every "no form." I left it blank for seven routine new hires.
>
> Files are in output/:
> - Lanyard_held_forms_correction_TY2025.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 8 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The workbook is complete and its totals agree with the source files, so it can be uploaded as it is. But Rosemary specifically asked to be told who could trigger IRS penalties, and that message is missing.
  - Write the requested email lines naming the three employees with full-time months lacking an offer or penalty protection, and the months, using the notes already in the workbook. (5 minutes)
- **8 minutes** (counts). The workbook is complete and its codes and monthly totals hold up, so it can be uploaded. But Rosemary asked to be told directly who exposes the employer to penalties, and that message is missing.
  - Write the requested email lines naming employees 17500 (no offer all year), 17915 (no offer June to September) and 17180 (no safe harbor all year), with short reasons. (8 minutes)
- **8 minutes**. The upload workbook is complete, and its codes, amounts and totals agree with the source files. But Rosemary specifically asked to be told who exposes the employer to IRS penalties, and that is only in row notes.
  - Write the requested email lines naming 17500 (no offer, all year), 17915 (no offer, June to September) and 17180 (offered, but no safe harbor, all year). (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The requested email lines on who had full-time months with no offer or no safe harbor are missing. They should name 17500 (no offer, all year), 17915 (no offer, June-September) and 17180 (no safe harbor, all year). These appear only in row notes. *(missing)*

Slips that would do no harm:

1. The note for employee 16589 says the new measurement period runs from September. It starts October 1, 2025; September is only the partial month of rehire. The codes entered for September to December are still correct. *(fact or figure)*

The verdict: The workbook is accurate and ready to upload: all 66 people are coded correctly and the company-wide totals add up. But the requested email naming the three people with penalty exposure is missing, so Rosemary would have to find them in the row notes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every form decision, monthly code and company-wide total checks out, including hard cases like rehires, late offers and the failed wage test. | The month-by-month coding handles the hard cases correctly, and the company-wide totals tie exactly to the individual forms. | The codes, dollar amounts and company-wide monthly counts are right throughout, including the hard cases, so the workbook can be uploaded as it stands. |
| What holds it back | The requested email lines naming who had full-time months with no offer or no safe harbor are missing; they sit only in row notes. | The requested email lines naming the three people with exposed months are missing; she must find them in the row notes. | The email lines naming the three people with no offer or no safe harbor were requested but never written; the facts sit only in row notes. |
| Why this grade | The upload file is complete and correct, where most specialists would miscode someone. But the manager asked to be told directly about three risky employees and must find them in capitalised notes instead. | The workbook is ready to upload, with tricky cases coded correctly where many professionals would slip. The short warning she asked for is missing, though the same facts sit in clearly marked notes. | The government filing data, which is the hard and risky part, is correct where many professionals would slip. The short warning about three problem employees is missing, but capitalised row notes hold the facts. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form codes follow the setup rules, the monthly totals add up, and the email names the people with exposure. The one slip is a start month in an internal note that never goes to the IRS.
- **Nothing** (counts). The form codes follow the setup rules, and the filing totals add up month by month. The one slip is a loosely worded month in an internal note that never goes to the IRS and changes no code.
- **Nothing**. The form codes, dollar amounts and filing totals agree with the source files, and the email names the three exposed people. The only slip is a start month in one private note, which never reaches the IRS.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The internal note for rehired employee 16589 says the new hours-measurement period runs from September. It starts October 1, 2025, the first of the month after the September 15 rehire. The codes on the form are still correct. *(fact or figure)*

The verdict: The workbook is ready to upload: the form decisions, monthly codes, dollar amounts and company-wide totals all match the source files. The email clearly names the three people with exposure and their months. The only slip is a wrong start month in one internal note.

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
| What it does best | All 66 people are coded correctly, including the tricky ones, and the filing totals tie exactly to the accepted forms plus the held ones. | It codes all 66 held people correctly, including the traps, and the company-wide monthly totals tie out exactly. | Every held employee is coded correctly month by month, including the traps, and the company-wide monthly counts reconcile exactly to the forms. |
| What holds it back | One internal note gives the wrong start month for a rehired employee's new measurement period, which changes nothing on the form. | One internal note gives the wrong start month for a rehired employee's new measurement period, and seven routine hires have no note. | One internal note gives September instead of October 1 as the start of a rehired employee's new measurement period; no code is affected. |
| Why this grade | The workbook can be uploaded as it stands. It gets right several traps most specialists would miss at least once, and the email names the three exposed employees, their months, the possible cost and what to check. | The workbook can be uploaded as it stands. Most experienced people would miscode at least one tricky case here. The email names the three exposed employees, their months and possible cost, and raises two useful issues outside the request. | The workbook can be uploaded as it stands. It gets right the hard cases most specialists would slip on, and the email names the three exposed employees, their months, likely cost and two useful follow-ups. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt lines 14, 15 and 16 for all 66 held people by month from job history, offers, measurement, fund and W-2 files: every month matched, apart from 15770 Sep-Dec and 17180, which I checked by hand and found right
- Form count: 55 Y and 11 N; 874 + 55 = 929, matches lines 18 and 20
- 1094-C full-time counts: accepted plus held full-time outside limited non-assessment periods gives 807, 810, 816, 821, 820, 817, 811, 817, 829, 832, 830, 827; all 12 match
- 1094-C total employee counts match the hold report; MEC offer rate is 99.3% to 99.5% every month, so 'Yes' and the 99% claim hold
- Pay tiers and line 15: tier set on 1/1 or coverage-start base; tobacco surcharge, biometric credit and mid-year raises correctly ignored
- W-2 safe harbor: 17180 fails (\$1,340.94 against \$1,416.00); 15913, 16391, 16911 and 17605 (8/12) pass
- Rate-of-pay safe harbor: every waived or dropped REG, FXT and VAR person passes, so 2H is right
- Rehires: 16200 and 16589 over 13 weeks, 16424 under 13 weeks; coding is right
- 17915: fourth full month starts 9/1 and coverage began 10/1, so June-Sep blank and May 2D are right
- 15770: nonpayment termination still counts as an offer through the plan year, so 1E/2H is right
- Template: tabs, headers, column order, dropdowns and 0.00 format on line 15 are unchanged
- Message claims: penalty figures (\$362.50 a month, \$4,350, \$1,450), seven blank notes, and 2 to 4 accepted people a month without an offer all check out

Inspector 2:

- Coded all 66 held people from the inputs before opening the work (form Y/N, lines 14, 15 and 16 for 12 months) and compared by script: 55 Y and 11 N, with no differences in any cell.
- Rehire breaks: 16200 and 16589 are over 13 weeks and treated as new hires; 16424 is under 13 weeks with no new wait. All correct.
- Line 15 tiers: set on the Jan 1 or coverage-start base, with the tobacco surcharge and biometric credit left out (16726, 17901, 17942, 16866, 16612, 15589, 17765). All correct.
- Safe harbor tests: rate of pay passes for every REG, FXT and VAR person coded 2H. W-2 passes for 15913, 16391, 16911 and 17605 (at 8/12). 17180 fails, \$1,340.94 against \$1,416.00.
- Stagehand 2E months match the fund remittances, including 15163 through Sep, 15589 through Aug and 17940 from Jun.
- 17915: coverage was due 7/1 and offered 10/1, after the 9/1 fourth-full-month deadline. May 2D and Jun-Sep blank is right.
- 1094-C: 874 + 55 = 929. Monthly full-time counts rebuilt as accepted plus held match all 12 months (807 to 832). Total employee counts match the hold report.
- Offer rate recalculated at 99.3% to 99.5% every month, so the 'at least 99%' claim and the 'Yes' entries hold.
- Message: the three exposure cases and their months, the \$362.50 monthly penalty figures, the 2 to 4 no-offer gap among accepted forms, the March 2 employee-copy date and the seven blank notes all check out.
- Template: tabs, headers, IDs, hold codes and dropdowns are unchanged; line 15 is numeric and formatted with cents; N rows are empty.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 55 of the 66 held employees need a form; 11 do not because they were never full time outside a limited non-assessment period in 2025: 15261, 15739, 17173, 17609, 17653, 17837, 17993, 18002, 18053, 18063, 18076. Three of these (15261, 15739, 17173) measured under 30 hours; two (17609, 17653) failed initial measurement; three (17837, 17993, 18002) were still measuring at year-end; three (18053, 18063, 18076) were in the waiting period through December.
   - The work **agrees**
2. 1094-C lines 18 and 20 = 929 (874 accepted + 55 held). Line 19 marked, line 21 No, line 22 none.
   - The work **agrees**
3. 1094-C full-time counts, column (b), Jan-Dec: 807, 810, 816, 821, 820, 817, 811, 817, 829, 832, 830, 827 = accepted counts plus held full-time employees of 36, 36, 37, 38, 39, 41, 43, 45, 44, 43, 43, 43. Column (a) is Yes every month (over 99% offered). Column (c) is carried from the hold report unchanged because it already includes held people: 1148, 1156, 1171, 1189, 1202, 1174, 1096, 1088, 1213, 1236, 1241, 1228.
   - The work **agrees**
4. Full-time months with no line 16 code: 17500 all 12 months (1H, averaged 33.4 hours in initial measurement but never offered for 2025); 17915 June-September (1H, hired May 12, not offered until October 1, after the first day of the fourth full month; May is 2D as first partial month); 17180 all 12 months (1E, \$118, waived, W-2 safe harbor fails: 9.02% x \$14,866.28 = \$1,340.94, below \$1,416.00).
   - The work **agrees**
5. Line 15 is the lowest-cost self-only HD30 rate for the pay tier (\$118, \$158 or \$212), not the payroll deduction, with no tobacco surcharge and no wellness credit applied. Tier is fixed at January 1 or first coverage: 16866 stays at \$118 after the July raise, 15142 stays at \$158 after the hours cut.
   - The work **agrees**
6. Fixed-term staff (17658, 17725, 17851, 17943) are 1C in offered months because spouses are not eligible; other offered months are 1E. Stagehands are 1H/2E in every month a fund contribution was owed; 15589 is 1H/2E January-August, then 1E/\$158/2C September-December.
   - The work **agrees**
7. 15770 stays 1E/\$158 all year: 2C January-August, then 2H September-December, because coverage ended for non-payment of premium and the offer is treated as continuing. 15142 and 17118 stay 1E all year after dropping to part time in the stability period.
   - The work **agrees**
8. Former employees on COBRA or retiree coverage (15450, 16726, 10621) are 1H/2A after the month coverage as an employee ended. Rehires: 16424 is 2A May-June then 1E/2C from July; 16200 is 2A March-June, 2D July-August, 1E/2C from September; 16589 is 2A April-August, 2D September-December. Waivers passing the test take 2H, tipped staff 2F (15913, 16391, 16911, and 17605 from May).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
