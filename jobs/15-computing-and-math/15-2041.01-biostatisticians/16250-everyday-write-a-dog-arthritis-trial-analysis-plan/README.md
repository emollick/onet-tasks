# Write a dog arthritis trial analysis plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16250

> **O\*NET task:** Write detailed analysis plans and descriptions of analyses and findings for research protocols or reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full statistical analysis plan for a masked, placebo-controlled field trial of an arthritis pain drug in pet dogs, before the trial data are unmasked. |
|:---|:---|
| Employer (invented) | Ault Ridge Veterinary Trials, LLC, Cincinnati, OH |
| To hand over | Statistical analysis plan (Word document) |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **25 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, 30 minutes; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Biostatistician taking over Study ARV-2603  
> **From:** Wei Perkins, Ault Ridge Veterinary Trials, LLC  
> **Date:** Thursday, October 8, 2026  
> **Re:** ARV-2603 (MAH-214, canine osteoarthritis): Statistical Analysis Plan
>
> Dear colleague,
>
> From Monday I am assigned full-time to another study, and ARV-2603 passes to you. The one item outstanding is the Statistical Analysis Plan, which I have not begun. Please write it in full.
>
> The plan goes to Julia Howard and Sophia Lockhart at Merrow Animal Health for review on October 23, and is to be signed on November 6, well before the database is locked. Fatima Begay will read it for us as study director, and Steven Hughes will program from it.
>
> The folder contains:
>
> - the protocol, version 3.0
> - the approved minutes of our statistics call with Merrow on September 24
> - Dr. Howard's e-mail of October 1, which settles the three items the minutes leave open
> - the data specification, for dataset and variable names
> - the masked status listing as of October 2
> - our SAP template, FRM-ST-04
>
> The minutes and the e-mail add to the protocol in several places and take precedence over it for the analysis. Where all of them are silent, the choice is yours; kindly record it in Section 10 of the plan. The status listing shows the kinds of deviation that have occurred so far. The population rules should settle each of them, but please do not assign individual dogs in the plan. That is done at the masked data review meeting.
>
> Table shells are not required, only the list of outputs. The study remains masked, and no analysis is to be run.
>
> Please return one Word document, completed on the template and named ARV-2603_SAP_v1.0_draft.docx. Enter yourself as "Study biostatistician" without a name, and leave the signature and date lines blank.
>
> With thanks for taking this on,
>
> Wei Perkins

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ARV-2603\_Data\_Specification\_v1.2.xlsx](inputs/ARV-2603_Data_Specification_v1.2.xlsx) · Excel workbook, 15 KB
- [ARV-2603\_Masked\_Status\_Listing\_2026-10-02.xlsx](inputs/ARV-2603_Masked_Status_Listing_2026-10-02.xlsx) · Excel workbook, 23 KB
- [ARV-2603\_Protocol\_v3.0.pdf](inputs/ARV-2603_Protocol_v3.0.pdf) · PDF, 169 KB
- [ARV-2603\_Statistics\_Call\_Minutes\_2026-09-24.docx](inputs/ARV-2603_Statistics_Call_Minutes_2026-09-24.docx) · Word document, 40 KB
- [FRM-ST-04\_SAP\_Template\_rev3.docx](inputs/FRM-ST-04_SAP_Template_rev3.docx) · Word document, 40 KB
- [RE\_ARV-2603\_SAP\_open\_items\_14-16.eml](inputs/RE_ARV-2603_SAP_open_items_14-16.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ARV-2603\_SAP\_v1.0\_draft.docx](output/ARV-2603_SAP_v1.0_draft.docx) · Word document, 72 KB

ARV-2603\_SAP\_v1.0\_draft.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ARV-2603_SAP_v1.0_draft.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ARV-2603_SAP_v1.0_draft.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Wei,
>
> The ARV-2603 Statistical Analysis Plan is written in full on FRM-ST-04 (27 pages) and ready for Fatima to read before it goes to Merrow. I dated it October 23, the day it is due to them.
>
> I tested the population rules on every deviation, rescue and withdrawal in the October 2 listing. Each was settled without a judgment call, except one Day 56 result that is still to come. No dog is named in the plan, and no study analysis was run.
>
> **For Julia and Sophia**
>
> Section 10.1 lists what the minutes and e-mail add to the protocol. Section 10.2 lists my own 28 choices, which Merrow has not yet seen. These matter most:
>
> - **Wrong bottle (C10, C24).** Doses from another dog's bottle count as not taken, and none are allowed in the week before the questionnaire. For safety, a dog is grouped by the product it took on more days. The treatment-received variable in the data records only the first bottle, so it would misplace such a dog.
> - **Compliance formula (C8).** Repeat doses after vomiting are subtracted. This is my one adjustment to a protocol formula. Without it, a dog treated as the protocol allows could exceed 120%.
> - **Incomplete questionnaires (C2).** If PSS or PIS is missing, there is no result, even when the other score alone shows non-success.
> - **Early termination questionnaires (C14).** These never stand in for a Day 28 or Day 56 questionnaire.
> - **Models (C1, C18, C19).** The protocol gives no estimation method, covariance structure or steps for non-convergence, so I set them. PSS, PIS and orthopedic results come from the Day 28 evaluable set up to Day 28, and from the Day 56 set after that.
>
> **For Steven, before the masked review (Section 10.3)**
>
> - Dispensing data hold one record per period, so a replaced bottle needs its own record.
> - If rescue starts between two tablet counts, the doses missed before that date must come from the owner diary by query.
> - The data specification is inconsistent on how many physical examination records there are per visit.
>
> **Before it is sent or signed**
>
> - The SAS statements have not been run, as I had no SAS here.
> - The literature references are from memory and need checking.
> - The biostatistician's name, all signatures and all dates are blank.
> - If page numbers shift in Word, right-click the contents list and choose Update Field.
>
> The plan is in `output/ARV-2603_SAP_v1.0_draft.docx`.
>
> Study biostatistician

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 3 |
| Without it | 50 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The plan is complete, careful and ready to program from. But two rules on which dogs count in the main analysis depart from the approved minutes, and the sponsor is told they only fill gaps.
  - Keep dogs that failed treatment in the main analysis despite an earlier withheld drug or unmasking, as the approved minutes say, and correct the rule table, examples and list of choices. (25 minutes)
  - Limit the withheld-drug exclusion to body-wide medication as agreed, or openly tell the sponsor that excluding joint injections and laser-type therapies goes beyond the minutes. (15 minutes)
- **50 minutes** (counts). The plan is complete, careful and ready to program from. But two rules on which dogs count in the main analysis depart from what the sponsor agreed, and the plan tells the sponsor they only fill gaps.
  - Keep dogs that failed treatment in the main analysis despite an earlier withheld drug or unmasking, as the approved minutes require, and correct every rule, table and note affected. (30 minutes)
  - Limit the withheld-drug exclusion to body-wide medication as the minutes say, or openly present joint injections and laser-type therapies as a proposed departure needing the sponsor's agreement. (20 minutes)
- **50 minutes**. The plan is complete, careful and ready to program from. But two rules on which dogs count in the main analysis go against what the sponsor agreed, and the plan tells the sponsor they only fill gaps.
  - Keep dogs that failed treatment in the main analysis despite earlier withheld medication or unmasking, as the approved minutes require, and correct the decision table, choices list and related text. (30 minutes)
  - Stop excluding dogs for joint injections or physical therapies such as laser, or openly present this to the sponsor as a departure from the minutes, not a filled gap. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan drops a dog that failed treatment from the main analysis if it earlier had a withheld drug for another reason or was unmasked. The approved minutes keep such failures in, subject only to eligibility and dosing compliance. The plan calls this filling a gap. *(reasoning or advice)*

Slips that would do no harm:

1. The plan also excludes dogs given joint injections or physical therapies such as laser, although the minutes exclude only systemic use of a medication. The choice is disclosed, but the plan wrongly tells the sponsor it merely fills a gap. *(reasoning or advice)*

The verdict: A thorough, programmable plan that carries over nearly all the agreed rules, models and test order correctly. Its main fault is removing some treatment failures that the approved minutes keep in the main analysis, and presenting that to the sponsor as merely filling a gap.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A numbered, step-by-step rule table settles every deviation seen so far, with each rule traced to the protocol, minutes, e-mail or a declared choice. | Ordered step-by-step rules, worked compliance examples and exact dataset variables let the programmer place every dog and code every analysis. | Turns scattered decisions into an ordered, step-by-step rule table, with models, formulas and variable definitions a programmer could work from directly. |
| What holds it back | It removes some treatment failures from the main analysis for earlier withheld medication or unmasking, against the minutes, and tells the sponsor this only fills a gap. | It removes some treatment failures from the main analysis for earlier withheld medication or unmasking, contrary to the approved minutes, and calls this gap-filling. | It removes some treatment failures from the main analysis, against the approved minutes, and tells the sponsor this only fills a gap. |
| Why this grade | The plan is complete, programmable and carefully sourced, beyond what most statisticians would deliver. One population rule departs from the agreed minutes, but it affects few dogs, is openly listed, and can be corrected during sponsor review. | The plan is complete, programmable and traces nearly every rule to its source. One population rule departs from the agreed minutes, but it affects rare cases, is openly listed for comment and is quickly corrected at review. | A complete, programmable plan that is more thorough than most. One rule departs from the agreed minutes, but it affects few dogs, is listed for sponsor comment, and can be corrected in the planned review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. This is a complete, programmable draft that follows the sponsor's decisions and lists the writer's own choices for comment. The remaining faults are rare cases or small omissions that the planned review can handle.
- **Nothing** (the middle answer). A complete, careful plan on the right template that follows the sponsor's decisions and openly lists its own choices for comment. The remaining gaps are rare cases or wording, which the planned review will settle before signature.
- **30 minutes**. The plan is complete, follows the agreed decisions closely and can be programmed from. Two rules deciding which dogs count in the main analysis need a short correction before the sponsor reviews it.
  - Close the gap that lets a dog whose visit was not held, but whose questionnaire exists, enter the main analysis without its dosing being checked. (15 minutes)
  - Limit the medication exclusion to what the sponsor agreed, or clearly flag the added joint injections and physical therapies as a widening for the sponsor to approve. (15 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Limit the exclusion to medication given systemically, removing joint injections and physical therapies from the definition, the choices table and the programming rule, and list any wider exclusion as a question for the sponsor.
- **25 minutes** (counts). Limit the exclusion to whole-body medication in Section 4.4, choice C5 and the programming definition of the withheld-medication date, and put joint injections and physical therapies to the sponsor as an open question.
- **25 minutes**. Limit the exclusion to whole-body medication in the definition, the choices list and the derived-variable table; report joint injections and physical therapies as deviations, raising any wider rule with the sponsor.

### Confirmed mistakes

Mistakes that matter:

1. The plan drops dogs from the main analysis for joint injections or physical therapies such as laser, given for reasons other than arthritis pain. The sponsor agreed to exclude only systemic medication, yet the plan presents this wider rule as merely filling a gap. *(reasoning or advice)*

Slips that would do no harm:

1. A dog whose Day 28 or Day 56 visit was not held, but whose questionnaire exists, skips the dosing check and can enter the main analysis. The protocol requires acceptable dosing for every dog in it. *(reasoning or advice)*
2. The covering message says every case in the status listing was settled except one Day 56 result. At least two are open: one dog's visit is still to come, and another's second tablet count is not in the listing. *(fact or figure)*
3. The plan says Section 10 lists every addition to the protocol, but it omits the extra descriptive success tables and the exclusion of dogs already rated 'Excellent' from the quality of life analysis. *(missing)*

The verdict: A thorough, programmable plan that carries over nearly all the agreed rules, models and testing order correctly. Its main fault is excluding more dogs for other treatments than the sponsor agreed, while calling that gap-filling; the other faults are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | An ordered twelve-step rule table, with worked compliance examples and defined variables, lets a programmer place nearly every dog without asking anyone. | Its ordered, step-by-step population rules, with worked compliance examples and a table of real deviations, settle nearly every dog without argument. | A twelve-step ordered table, worked compliance examples and exact variable definitions let a programmer place nearly every dog without further judgment. |
| What holds it back | It widens the sponsor's agreed medication exclusion to physical therapies and joint injections, and describes this as filling a gap. | It widens the sponsor's agreed medication exclusion to physical therapies and joint injections, and describes this as only filling a gap. | It widens the sponsor's agreed exclusion for systemic medication to physical therapies and joint injections, and presents this as gap-filling, not a departure. |
| Why this grade | The plan is complete, follows nearly every sponsor decision, and could be programmed from directly. The one overreach on excluded treatments is listed openly for sponsor comment and is easily corrected before signing. | The plan is complete, follows the sponsor's decisions closely and can be programmed from directly. One exclusion rule goes beyond what was agreed, but it is listed openly for sponsor comment and is easy to change before signing. | The plan is complete, follows the sponsor's decisions closely and can be programmed from. Its one notable overreach is openly listed for sponsor comment before signing, so it is easily corrected. Most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Minutes items 1-13 and e-mail items 14-16 traced into SAP Sections 4, 5, 7, 8 and 10: all carried over correctly except the widening of item 7
- Population rules (Table 7) run against the deviations, rescues and withdrawals in the 2 October listing: assignments agree with the minutes and e-mail
- Compliance worked examples (Table 11) recalculated: 90.0, 88.9, 100.0/121.4, 75.0/85.7 and 91.7% all correct
- Sample size recalculated with the uncorrected chi-square: 81% power, as stated
- Dataset and variable names checked against data specification v1.2: correct
- SAS statements read for syntax and for match to the described models (not run): no error found
- References checked from knowledge: citations look right
- Document rendered: 27 pages, contents page numbers match, template guidance removed, header and footer filled in, no dog named, signatures blank
- Output list checked: 14.1, 14.2, 14.3 and 16.2 numbering, with title, population and section given
- Section 10 checked for completeness against the body of the plan: a few additions are not recorded

Inspector 2:

- Read the protocol, minutes items 1-16, e-mail, data specification and status listing first; checked every decision against the plan. All are carried in, with the right day ranges, test order and populations.
- Ran each listed deviation, rescue and withdrawal through Tables 6-8. The table results agree with the minutes and e-mail, but some dogs cannot be settled from the listing.
- Recalculated power for 52% v 30% with 120 and 60 dogs: 81.1% by normal approximation, 81.2% by exact enumeration. The plan's 81% is right.
- Recalculated all the compliance worked examples in Table 11: all correct.
- Read the GLIMMIX, MIXED, FREQ and LIFETEST statements against the stated models and the direction of effect. No error found; not run, as there is no SAS here.
- Checked dataset, variable and codelist names against data specification v1.2, including RR = 999, the first-bottle-only TRTA, DOSEMISS in doses and the missing All-Treated flag: correct.
- Checked the literature references from knowledge: the citations look correct.
- Rendered the Word file: 27 pages, contents page numbers match, no template guidance left, signature and date lines blank, no dog named.
- Checked the output list against 14.1, 14.2, 14.3 and 16.2 numbering and the planned analyses: complete.
- Looked for dogs that Table 7 would place wrongly: found one route that skips the compliance check.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Primary variable and model: success on Day 28 = decrease from Day 0 of at least 1 in PSS AND at least 2 in PIS, on unrounded scores. Logistic (binomial, logit) mixed model with treatment fixed, site and site-by-treatment random, no covariates, in the Day 28 Evaluable Population (protocol 8.1, 12.4; minutes 1, 10). Treatment must be tested against site-by-treatment, not dog-level, degrees of freedom: at most 11 with 12 site classes ((12-1)(2-1)), fewer after pooling. Kenward-Roger needs pseudo-likelihood estimation in PROC GLIMMIX; it is not available with Laplace or quadrature. The plan must state what happens on non-convergence or a zero variance estimate. Effectiveness requires two-sided p &lt; 0.05 in favor of MAH-214.
   - The work **agrees**
2. Day 28 failure rules: first rescue on or before the Day 28 visit date (including that day), or withdrawal for reason code 1 on or before it, is a failure that stays in the Evaluable Population even if the questionnaire is missing, late or by another respondent, provided eligibility and compliance are met (minutes 2 to 4). Withdrawal for an adverse event or other reason with no Day 28 questionnaire is not evaluable, but is a failure in the All-Treated analysis.
   - The work **agrees**
3. Day 28 exclusions from the Evaluable Population: ineligible on criteria affecting effectiveness, compliance outside 80% to 120%, respondent different from Day 0, questionnaire outside Day 23 to Day 33 (not the protocol window of +/-3 days), withheld medication for a non-OA reason, or score missing under the item rule (PSS needs 3 of 4 items, PIS 5 of 6). Day 56 is decided separately with the same rules, range Day 51 to Day 61 and compliance over Day 0 to Day 56 (minutes 1 to 7; e-mail item 16).
   - The work **differs, and the work is wrong**: Core rules match, but withheld-medication exclusion is widened to joint injections and physical therapies, beyond minutes item 7.
4. Populations: Evaluable (separate for Day 28 and Day 56), All-Treated (added by the minutes: all randomized dogs with at least one dose, as randomized, no usable result = failure) and Safety (at least one dose; by treatment received is the standard choice). The All-Treated Population is an addition to the protocol and belongs in Section 10. No multiple imputation or tipping point analysis (minutes 8).
   - The work **agrees**
5. Multiplicity: fixed sequence, each two-sided 5%, stopping at the first non-significant result: (1) success Day 28, (2) success Day 56, (3) change in PIS on Day 28, (4) change in Orthopedic Total Score on Day 28. PSS, quality of life and other visits have nominal p-values only (minutes 14; e-mail item 14).
   - The work **agrees**
6. Small sites: sites with fewer than 6 Evaluable dogs are combined into one class; if that class is still below 6 it joins the smallest remaining site. Fixed at masked data review and used in every model and both populations (minutes 9). As of 2 October, Sites 07, 11 and 12 (4, 3 and 2 dogs randomized) would fall under the rule; if that held at the end there would be 10 site classes and 9 containment degrees of freedom.
   - The work **agrees**
7. Compliance = 100 x (TABDISP - TABRET) / (TABDAY x days between the two dispensing or return dates), by period because the weight band can change on Day 28. Study day = date minus Day 0 date, with no +1. The Day 0 dose comes from bottle 1, the Day 28 dose from bottle 2, and no dose is given on the Day 56 visit day, so a Day 28 visit gives 28 expected doses. Check: dog 10-008, (35 - 17)/28 = 64.3%, not acceptable. If the bottle is not returned, use expected doses minus diary missed doses: dog 08-009, 27/28 = 96.4%, acceptable.
   - The work **differs, and the work is right**: Same formula, but also subtracts repeat doses after vomiting; a reasonable adjustment, openly disclosed as C8.
8. Other analyses: change in PSS, PIS and Orthopedic Total Score by repeated measures mixed models in the Evaluable Population, omitting scores after first rescue, with one supportive analysis using all scores; quality of life improved by at least one category on Days 28 and 56 with the primary model, excluding and footnoting dogs rated Excellent on Day 0; time to rescue by Kaplan-Meier in the All-Treated Population, descriptive; safety descriptive only. One supportive primary analysis adds Day 0 PIS. Outputs are numbered 14.1, 14.2, 14.3 and 16.2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
