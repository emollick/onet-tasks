# Review a stepped-wedge dialysis trial protocol

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16262

> **O\*NET task:** Review clinical or other medical research protocols and recommend appropriate statistical analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review the protocol for a phased dialysis infection trial and recommend the right analysis for each objective before the funder releases payment. |
|:---|:---|
| Employer (invented) | Camellia Kidney Health Fund, Sacramento, CA |
| To hand over | Word review letter (8 pages or fewer) and Excel comment log |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **41 minutes**, so 97.4% of a person's time is saved (three judges: 40 minutes, 41 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** George Fowler <george.fowler@camelliakidney.org>  
> **Sent:** Monday, May 11, 2026, 8:52 AM  
> **Subject:** CLEAR-Line protocol, your turn
>
> Morning,
>
> The Feather River folks sent v2.1 of the CLEAR-Line protocol last week, and it's yours to review. It's the dialysis catheter infection trial, twelve of their facilities, rolling out in waves. Everything I have on it is in the folder.
>
> What I need to know is whether the statistical plan will answer the questions they say they're asking. If it won't, tell them what analysis you'd use instead, objective by objective, and anything about the setup that has to change for that analysis to work. Liam Henderson reviewed v1 for us back in February and they took his comments, so you're not starting cold.
>
> Two things back from you, please:
>
> 1. A review letter to Ingrid Cooper, copied to Otis Thompson, as a Word doc. Doris's note in the folder covers how we do these. Otis will read page one and decide from that whether he's comfortable, so make page one count.
> 2. The comment log, as an Excel file, so Sean Howard can work down it.
>
> Your letter is what releases payment 2 (\$386,000), so be clear about where we stand. They're planning to randomize on June 15 and start collecting data September 1, and after that we're stuck with whatever we agreed to. The money, the twelve facilities and the end date are set, so please don't ask them for things they can't do.
>
> You don't have to write Sean's full analysis plan for him or rerun his power calculation. If something in there needs redoing, say so and say why, and he can take it from there.
>
> I'd like to send it Friday, so get it to me by end of day Thursday if you can. No need to check in along the way. If you have to make an assumption, make it and tell them you did.
>
> Thanks,  
> George
>
> George Fowler  
> Program Director, Camellia Kidney Health Fund  
> Sacramento, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Award\_CKHF-2025-031\_Schedule\_2.pdf](inputs/Award_CKHF-2025-031_Schedule_2.pdf) · PDF, 4 KB
- [Buttes\_Lab\_client\_notice\_26-017.pdf](inputs/Buttes_Lab_client_notice_26-017.pdf) · PDF, 3 KB
- [CKHF\_how\_we\_write\_reviews.docx](inputs/CKHF_how_we_write_reviews.docx) · Word document, 38 KB
- [CLEAR-Line\_Protocol\_v2.1.docx](inputs/CLEAR-Line_Protocol_v2.1.docx) · Word document, 47 KB
- [CLEAR-Line\_Toolkit\_v3.pdf](inputs/CLEAR-Line_Toolkit_v3.pdf) · PDF, 6 KB
- [CLEAR-Line\_data\_dictionary.csv](inputs/CLEAR-Line_data_dictionary.csv) · CSV table, 3 KB
- [CLEAR-Line\_pilot\_data.xlsx](inputs/CLEAR-Line_pilot_data.xlsx) · Excel workbook, 8 KB
- [FRDC\_facility\_roster\_and\_history.xlsx](inputs/FRDC_facility_roster_and_history.xlsx) · Excel workbook, 24 KB
- [FW\_survey\_dates\_and\_price.eml](inputs/FW_survey_dates_and_price.eml) · email, 1 KB
- [Ops\_call\_notes\_2026-04-22.docx](inputs/Ops_call_notes_2026-04-22.docx) · Word document, 39 KB
- [Protocol\_v2.1\_Appendix\_B\_schedule.xlsx](inputs/Protocol_v2.1_Appendix_B_schedule.xlsx) · Excel workbook, 7 KB
- [Response\_to\_external\_review\_v1.0.docx](inputs/Response_to_external_review_v1.0.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CLEAR-Line\_v2.1\_comment\_log.xlsx](output/CLEAR-Line_v2.1_comment_log.xlsx) · Excel workbook, 14 KB
- [CLEAR-Line\_v2.1\_review\_letter.docx](output/CLEAR-Line_v2.1_review_letter.docx) · Word document, 46 KB

CLEAR-Line\_v2.1\_review\_letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CLEAR-Line_v2.1_review_letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CLEAR-Line_v2.1_review_letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> George,
>
> The review letter (five pages) and the comment log (24 comments, 15 of them required before randomization) are ready.
>
> **Where we stand:** accept with conditions. As written, the statistical plan would not answer their main question or most of the others. Ten changes fix that, all within what the award allows. Payment 2 stays unreleased until those changes are in the protocol and we've checked them. June 15 still works if they send a revised version by June 1. If they need longer, the draw can slip without delaying September 1.
>
> **The biggest problems**
> - **Too few units:** each access coordinator's two facilities must start together, so there are six units to randomize, not twelve. With Lincoln, Manteca and Tracy unable to start in January, the planned test could never properly reach significance. The fix is six go-live dates, one coordinator at a time. The last start moves from September 1 to November 1.
> - **Wrong measure:** they count infections per day on a catheter, which gives no credit for getting catheters out.
> - **Wrong model:** it adjusts for how often facilities draw cultures, which the program itself changes. It also assumes the full benefit arrives at once.
>
> **What Otis should know:** even when fixed, this is a small trial. My rough simulation gives about an even chance of confirming a 40% reduction, and nearer three in ten if the benefit builds as slowly as it did in the pilot. Page one says so.
>
> **Before you send it**
> 1. **February review:** the letter reverses three changes that came from Liam's comments: the culture adjustment, stratifying by region and the interim analysis. It says the culture advice was wrong. You may want to tell him first.
> 2. **Payment wording:** Schedule 2 can be read as releasing payment 2 on acceptance "with or without conditions." Our review guide says only after the conditions are met and checked. The letter follows our guide; please confirm with Doris.
> 3. **Fund agreement:** the letter says it is the Fund's written agreement to these changes, which Schedule 2 requires. Please confirm you're happy to give that.
> 4. **Signature:** I left the reviewer's name blank, and dated the letter Friday, May 15.
>
> **Main assumption:** all twelve facilities can adopt the "culture first" fever step by August 1 for under the award's \$10,000 limit. I had no price for cultures. It works if each of about 350 extra sets costs under roughly \$28, and the letter asks them to confirm.
>
> Files are in output/:
> - CLEAR-Line_v2.1_review_letter.docx
> - CLEAR-Line_v2.1_comment_log.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The review is sound, practical and finds the plan's serious faults. But page one, which the board chair relies on, overstates what the award permits and what the trial tests, and one deadline could lose a data check.
  - Correct page one's promise that the award allows all ten changes: say early fever testing depends on costing under \$10,000, and add what happens if it costs more. (25 minutes)
  - Say on page one and in the main table that the trial tests the program apart from the early fever-testing step, which every facility will already have. (10 minutes)
  - Change the closing note that second-tier comments can wait, so the records comparison between old and new systems is arranged before March 2027. (5 minutes)
- **41 minutes** (counts). The review finds the plan's real flaws and gives workable replacements for every objective. A few sentences overpromise to the board chair or could mislead on timing, and need short corrections before this binding letter goes out.
  - Say on page one that the early culture step is allowed only if it costs under \$10,000, and add what happens if it costs more. (20 minutes)
  - Settle with the grants manager whether payment can be withheld, because the award contract seems to release it on acceptance even with conditions. (10 minutes)
  - Correct page one and the main table: the trial tests the program apart from the culture step, which every facility gets beforehand. (6 minutes)
  - State in the closing section that the old-versus-new records comparison must happen around March 15, 2027, and cannot wait until the data are locked. (4 minutes)
  - Put the reviewer's name in the blank signature line. (1 minute)
- **45 minutes**. The review finds the plan's real flaws and offers workable replacements within the fixed money and dates. But page one, which the board chair relies on, overstates what the award allows and what the trial will test.
  - Say on page one that the award allows the "culture first" change only if it costs under \$10,000, and add what happens if it costs more. (30 minutes)
  - Correct page one and the main table to say the trial tests the rest of the program, because every facility gets "culture first" beforehand. (10 minutes)
  - Change the closing instruction so the comparison of old and new patient records is arranged before March 2027, not left until the data are finalized. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page one tells the board chair the award allows all ten changes. The 'culture first' change is allowed only if it costs under \$10,000, and the reviewer had no price. That doubt appears only on page 4, with no fallback. *(reasoning or advice)*
2. The letter says all second-tier comments can wait until just before data lock in January 2028. One of them needs records pulled from both the old and new systems around March 15, 2027, so waiting could lose that check. *(reasoning or advice)*
3. Page one and the main table say the trial tests the program as a whole. Because every facility gets the 'culture first' step beforehand, it can test only the rest of the program, as page 4 itself says. *(reasoning or advice)*

Slips that would do no harm:

1. Page one says adjusting for culture volume would make a useless program appear to cut infections by about a third. That is the worst case, true only if extra cultures find no additional infections; it should say 'up to'. *(reasoning or advice)*
2. The letter says the protocol's own model gave a ratio of 0.99 to 1.01 on the pilot pattern. That needs infections counted per patient-month; the protocol's per-catheter-day version gives about 1.10. The switch is not disclosed, though the conclusion holds. *(fact or figure)*

The verdict: A strong, usable review: it finds the serious flaws, and its six-date rollout and replacement analyses hold up when recalculated. Page one overstates two things, that the award covers every change and that the whole program is tested, and one deadline is too loose.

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
| What it does best | It spots that only six units can be randomized, and gives a workable six-date schedule and matching analysis within the award's limits. | It finds the trial really has six units to randomize, not twelve, and offers a workable six-date schedule within the award's limits. | It spots that only six coordinator pairs can be randomized and gives a workable six-date schedule that respects every limit in the award. |
| What holds it back | Page one tells the board chair the award allows every change, though the culture-first step depends on an unconfirmed cost under \$10,000. | Page one says the award allows every change and the whole program is tested, though the culture-first step is unpriced and falls outside the comparison. | Page one tells the board chair the award allows every change, though the culture-first step depends on a cost nobody has confirmed. |
| Why this grade | It finds the deep flaws most reviewers would only partly catch, and gives practical fixes for each objective. It is also clear about the payment. The overstated cost certainty and one mistimed comment are quick to correct. | It catches the flaws that would have ruined the trial, many buried in call notes and data, and gives practical fixes for each objective. Page one overclaims in two places, but the letter's later pages give the caveats. | It finds the flaws that would sink the trial, gives a practical fix for each objective, and is candid about the odds. The overstatements on page one and one mistimed comment are quick to correct. |

<details>
<summary>1 report that did not hold when checked</summary>

- The estimate of extra cultures is too low, so the \$28 break-even price is too high. It applies the pilot's nine-month average rise of 53% to facilities still in usual care. In the pilot that average was held down because catheter patients fell from 30% to 13%. Facilities waiting to go live will keep their catheters, so their cultures should rise by more.
  - Dropped: I reproduced about 359 sets at 53% and 417 at 62%. The gap rests on 25 pilot sets. The estimate is labeled rough, its method stated, confirmation requested.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the pilot table, the 41%, 9% and 53% changes, 703 vs 619, 370/770, 15.0 per 1,000 and 26 deaths a month from the workbooks: all match.
- Regressed monthly BSI on log culture sets in the 24-month history: exponent 0.96 to 1.03, so the 'one for one' claim holds. The three zero-culture months are correctly named.
- Enumerated the orders: 36 with strata and pairs, 16 after the January exclusions, 288 under the new six-date scheme. All correct, as are the 225 first groups and the 0.004 minimum p.
- Checked the eight-week notice dates, the 60-day survey notice, and the Lincoln, Manteca and Tracy constraints against the new dates: correct.
- Simulated the recommended design with my own code: type I error 5%, and about 48% power for a 40% reduction, which agrees with the letter. I got about 66% for a 50% reduction and about 42% for the pilot pattern, against 75% and 30% in the letter. The letter labels its figures rough, so I do not report this as an error.
- Refitted the section 9.3 GEE to the pilot pattern in all 16 orders: 0.99 to 1.02 only when patient-months is the offset. With the protocol's catheter-day offset it gives about 1.10 to 1.12.
- Rebuilt the 350 extra culture sets: the arithmetic reproduces (about 35 a month for 10.3 months), but the 53% input does not suit facilities still in usual care.
- Compared the letter and log: the ten conditions map to comments 1 to 15 and the classes agree. The timing given for class B does not fit comment 20.
- Viewed all letter pages and three of the four log page images: all readable, five pages, required log columns present.

Inspector 2:

- Recounted the randomization: 36 coordinator-pair orders with region strata, 16 once Lincoln, Manteca and Tracy are barred from January, and 288 under the six proposed dates. All correct, and 1/16 = 0.0625 as stated.
- Recalculated the history workbook: 703 catheter BSI (619 is the Deaths total), 770 all BSI in 51,441 patient-months, 370 with admission, 1.56 per 1,000 catheter-days, three zero-culture months, catheter use 30.3% to 28.8%. All match.
- Recalculated the pilot table (all BSI 19/9/7/3; rates 17.6/16.7/13.0/5.5; catheter-day rate 1.75 to 1.59; cultures up 53%). All match.
- Refitted BSI on log culture sets: exponent 0.96 to 1.02, as stated.
- Ran the pilot pattern through a GEE for all 16 orders. With all BSI per patient-month the rate ratio is 0.99 to 1.02. With the protocol's own catheter BSI and catheter-day offset it is 1.09 to 1.13.
- Checked the interim figures: 225 possible first steps, minimum p 0.0044, information about 40% with facility effects. They hold.
- Simulated power for the recommended design with the stated settings: about 45% for a 40% reduction, 62 to 67% for 50%, 37 to 38% for the pilot build-up. The submission says about 50, 75 and 30. Broadly in line for figures it calls rough.
- Recalculated extra culture sets averaged over the 288 orders: about 359, so about \$28 a set under the \$10,000 limit. This holds.
- Checked the go-live dates against the crew contract, Lincoln move, IT freeze, lab changeover months, eight-week notices and the 60-day survey notice. All are consistent.
- Checked the letter and log against the house guide: recommendation wording, objective table, length, columns and classes, and letter-to-log cross-references. They comply and agree with each other.
- Viewed letter pages 1 to 3 and the first log page. They are readable with no overlap or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALLOCATIONS. Pairs: VAC-1 Yuba City+Marysville, VAC-2 Roseville+Lincoln, VAC-3 Chico+Oroville (North); VAC-4 Elk Grove+Galt, VAC-5 Stockton North+Lodi, VAC-6 Manteca+Tracy (South). Protocol count: (6!/(2!2!2!)) squared = 90 x 90 = 8,100. Real count: one North and one South pair per step gives 3! x 3! = 36. VAC-2 not in step 1 leaves 4 North orders. VAC-6 not in step 1 leaves 4 South orders. 4 x 4 = 16, smallest p = 1/16 = 0.0625. With only one of the two constraints: 24, p 0.042. Section 9.4 counts the drawn allocation, so p cannot be lower than this.
   - The work **agrees**
2. FIXES (all checked by enumeration). Three steps without stratification, constraints kept: 36 allocations, smallest p 0.028. Six go-live dates two months apart (January to November 2027), each pair alone, VAC-2 and VAC-6 not before May: 288 allocations; keeping one North and one South pair in each successive block of two dates: 128, smallest p 0.0078. Pairs one month apart within each step also give 128. Crews can do this: two crews are paid all through 2027, a pair takes about three weeks, and the award lets the grantee change the number and spacing of dates. Accept any other scheme whose count is right. Changing the GEE cluster from facility to pair is NOT enough by itself: with 6 clusters, uncorrected robust standard errors give too many false positives (our simulations: roughly 13 to 17% by facility and 20 to 23% by pair, against a nominal 5%). A mixed model with a small-sample correction (Kenward-Roger or Satterthwaite type, or a t reference with about 4 to 5 degrees of freedom) is defensible if its weakness is admitted. Many reviewers will add that with 6 units the trial may be better presented as estimation than as a confirmatory test. That is reasonable.
   - The work **agrees**
3. PILOT TOTALS. Usual care, 6 months: 1,082 patient-months, 9,740 catheter-days, 31 culture sets, 17 catheter BSI, 19 BSI in all patients, 9 BSI admissions, 40 antimicrobial starts. CLEAR-Line, 9 months: 1,621 patient-months, 9,438 catheter-days, 71 sets, 15 catheter BSI, 19 all BSI, 7 BSI admissions, 44 antimicrobial starts. Catheter BSI per 1,000 catheter-days: 1.75 to 1.59, ratio 0.91. Catheter BSI per 100 patient-months: 1.57 to 0.93, ratio 0.59. All BSI per 100 patient-months: 1.76 to 1.17, ratio 0.67. Leaving out the go-live month: 0.88, 0.53 and 0.63. Culture sets per 100 patient-months: 2.9 to 4.4, ratio 1.53. Antimicrobial starts ratio 0.73. Share of patients with a catheter: 30% before, 19% on average after, about 13% in months 7 to 9. The numbers are small and there was no concurrent comparison, so the pilot illustrates the problem and proves nothing about size. A good letter says so.
   - The work **agrees**
4. DENOMINATOR. The patients who keep catheters are the higher-risk ones, so the rate per catheter-day can stay flat or rise while patients are better off. Secondary endpoint 3 (BSI admissions) uses catheter-days too and needs the same change. Counting all access types also catches infections that move to fistulas and grafts. The subgroup by access type has the same flaw, since the program changes access type.
   - The work **agrees**
5. CULTURING AND LABORATORY. Both make infections easier to find, mostly in later or CLEAR-Line months. The culture order is part of the treatment, so culture volume must not be an adjustment variable. The laboratory date is fixed by outside events, so it should be adjusted for. Applying the culture-first rule everywhere by August 2026 is allowed (local policy changes under \$10,000 in total); the trial then tests the remaining elements. Manteca and Tracy can take a new order set before their freeze starts on 1 December 2026. Because the protocol puts one North and one South pair in each step, the laboratory change is nearly balanced against treatment; without stratification it can shift the rate ratio by about 6% either way if not adjusted for.
   - The work **agrees**
6. TIME SINCE GO-LIVE. Illustration under the protocol design: if the true rate ratio falls steadily to 0.50 over nine months, the average over months 2 to 12 is about 0.61, but the single-indicator model returns about 0.87. If nothing happens for four months and then the ratio is 0.50, it returns about 1.07, apparent harm. The single indicator gives the third exposure period negative weight (about 1.09, 0.21 and -0.30 for periods 1, 2 and 3). Workers need not produce these figures. Modeling by exposure time widens the confidence interval; a strong letter admits the cost.
   - The work **agrees**
7. INTERIM. At month 8, 8 of 48 planned CLEAR-Line pair-months are complete (17%). Information for a constant effect is about 0.40 to 0.41. With 16 allocations only 4 choices exist for step 1, so a permutation p-value could not be below 0.25. Stopping early for benefit would also end the randomized comparison.
   - The work **agrees**
8. RECOMMENDED ANALYSES. Primary: monthly BSI count (all access types) at pair and facility level, patient-month offset, Poisson or negative binomial mixed model (or GEE with a small-sample correction), fixed calendar-time terms, laboratory-system term, terms for time since go-live, random effects for pair, facility and time within cluster, and a permutation test over the real allocation list as amended. Catheter use: the same structure with monthly proportions. Mortality: Cox or monthly discrete-time model, calendar time as the time scale or as a covariate, time-varying program status, late entry for new patients, clustering by pair; little power, so treat as supportive. BSI admission: as primary, per patient-month. Survey: one wave at baseline and one in mid-rollout, live against not yet live, adjusted for baseline, few clusters, descriptive or cautious. Antimicrobial starts: the patient-month offset is already right; other changes follow the primary model. Safety: rate by patient-month in the same model with a confidence interval; a p-value above 0.05 does not show safety, and more access procedures are expected because the program generates them.
   - The work **agrees**
9. KEEP AS IS. Stepped-wedge design, all-patient inclusion and consent waiver, 21-day rule, categorical calendar time, regional balance, removal of the go-live month from the main contrast, rule for patients who move between facilities.
   - The work **differs, and the work is right**: It drops regional balance to gain 288 orders, explains why, and adjusts for the lab change; the rest is kept.
10. RECOMMENDATION. "Accept with conditions" fits best, since every essential change is allowed by the award and can be made before June 15 or with a short delay before September 1. "Return" is acceptable if the reason is the need to redesign the rollout and recheck power. "Accept" and "Decline" are not.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Six units, 16 allocations. The protocol (5.3, 9.4) says 12 facilities and 8,100 allocations. The roster shows which facilities share a coordinator; the operations notes say both must go live together and that Lincoln cannot start before May 1; the roster remarks bar Manteca and Tracy until after April 30. Put together, the permutation test can never give p below 0.0625. A professional counts the allocations and changes the rollout or the method of inference.
- Denominator changed by the treatment. The protocol only names "access review"; Toolkit section 5 shows that it removes catheters, and the pilot workbook shows catheter share falling. A professional moves the primary endpoint to patient-months for all in-center patients. The data dictionary confirms pt\_months is already collected.
- Detection bias and a wrong earlier fix. Toolkit section 4 is a standing order to culture before antibiotics. Protocol 2.1 shows that usual care often does not. The pilot shows about 50% more cultures. The first reviewer's comment led the team to adjust for culture volume, which the program changes. A professional removes that term and equalizes culturing before baseline or supports the result with another outcome.
- Effect that builds over months. Protocol 6.1 assumes an immediate, constant effect. The pilot and operations note 4 show catheters coming out over several months. A single indicator gives a distorted estimate in a stepped-wedge design. A professional models time since go-live.
- Survey waves with no comparison. Appendix B puts the waves when everyone is in usual care and when everyone is live. No model can rescue that. The survey email allows a wave to move at no cost, while a third wave is not funded.
- Laboratory change by region. The protocol says period effects cover it; the laboratory notice gives different dates for North and South. A professional adjusts for the system in use and keeps regional balance, which is what protects the comparison. This makes simply dropping stratification a less attractive fix for the permutation problem.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that six coordinator pairs, not twelve facilities, are the units being randomized. | States that facilities sharing an access coordinator must go live on the same day, so there are 6 randomized units (Yuba City+Marysville, Roseville+Lincoln, Chico+Oroville, Elk Grove+Galt, Stockton North+Lodi, Manteca+Tracy), and that the primary analysis must treat the pair as the cluster. |
| c2 | 12 | Shows the permutation test in section 9.4 cannot reach significance under the real rollout constraints. | Counts 16 allowed allocations, not 8,100 (pairs, one North and one South per step, Lincoln's pair and the Manteca/Tracy pair not in January), and says the smallest possible p-value is 1/16 = 0.0625, above 0.049 or 0.05, so the trial could not succeed whatever the effect. |
| c3 | 8 | Offers a rollout or inference fix that works within twelve facilities, 2027 dates and the known constraints. | Gives a specific fix and shows it works. Best: stagger the pairs so each has its own go-live date in 2027, still balanced by region (for example 1 Jan, Mar, May, Jul, Sep, Nov: 128 allocations, smallest p 0.008; 288 without regional balance). Also acceptable: dropping stratification (36 allocations, smallest p 0.028) with the loss of balance discussed, or a named small-sample model-based method at pair level with its low degrees of freedom and limits admitted. |
| c4 | 12 | Rejects catheter-days as the primary denominator because the program itself removes catheters. | Explains that access review takes catheters out, so catheter-days are changed by the treatment and a per-catheter-day rate hides infections prevented by removing lines. Recommends BSI per patient-month among all in-center patients as primary, with the catheter-day rate kept as secondary. Counting BSI in all access types is best, and an equivalent fixed-population denominator is acceptable. |
| c5 | 6 | Uses pilot data to show the planning effect of 0.60 does not belong to the stated endpoint. | Recomputes the pilot: catheter BSI per 1,000 catheter-days went from about 1.75 to 1.59 (ratio about 0.91), while per patient-month the ratio was about 0.59 (catheter BSI) or 0.67 (all BSI). Says the 41% came from monthly counts, so the 83% power claim does not apply and must be redone. Small differences from leaving out the go-live month are fine. |
| c6 | 9 | Handles the increase in blood culturing caused by the fever-response order, and removes culture volume from the model. | Links the standing order to more cultures after go-live (pilot: about 2.9 to 4.4 sets per 100 patient-months, up about 50%), so more infections are found under CLEAR-Line. Says adjusting for culture volume is wrong because the program changes it. Gives a real remedy: the same culture-first rule at all facilities before September 2026, or an outcome less dependent on culturing as support, with culture rates reported. |
| c7 | 5 | Corrects the claim that period effects account for the laboratory change. | States that the new system starts 1 March 2027 in the North and 1 July 2027 in the South and finds about 18% more positives (71 against 60), so common period terms do not absorb it. Recommends a term for the system in use by facility and month (or region-by-time terms). Treats this as fixable, not fatal. |
| c8 | 10 | Challenges the immediate, constant effect and recommends an analysis that lets the effect grow with time since go-live. | Explains that catheters come out over months (pilot share fell from about 30% to about 13% by months 7 to 9), so one before/after indicator can badly misstate the effect in a stepped-wedge trial. Recommends effects by time since go-live, with a defined target such as the average over a stated exposure period, and notes that the last step has only four months of follow-up. |
| c9 | 8 | Recognizes that the survey dates make a program effect on quality of life impossible to estimate. | Says all facilities are in usual care in September 2026 and all are live in December 2027, so no analysis can separate the program from time. Recommends moving wave 2 to a month when some facilities are live and others not (for example August 2027; April 2027 also works), free with 60 days' notice, and comparing live with not-yet-live facilities adjusted for baseline and clustering. Or reports the survey as descriptive only. |
| c10 | 5 | Rejects the month 8 interim analysis and its 0.50 information fraction. | Explains that half the patient-months is not half the information: only the first step is live, about one-sixth of planned CLEAR-Line exposure (information about 0.40 even under a constant effect), and early follow-up understates a growing effect. Recommends dropping efficacy and futility stopping and keeping safety monitoring. |
| c11 | 5 | Replaces the before/after and pooled tests for mortality and catheter use with time-adjusted, clustered analyses. | For mortality: program status changes with the calendar for each patient (time-varying exposure), compared within calendar time, with clustering, in place of the log-rank test. For catheter use: monthly data from all 16 months in a model with time, program and cluster, in place of the September 2026 against December 2027 chi-square test. |
| c12 | 3 | Objects to dropping low-adherence months from the primary analysis. | Says excluding CLEAR-Line months scoring under 80 breaks the randomized comparison, since adherence is measured only after go-live, and makes analysis by randomized schedule with all such months the primary one. |
| c13 | 4 | Gives one clear funding recommendation tied to changes required before randomization. | "Accept with conditions" or "Return", with a short list of must-fix items to be checked before the June 15 draw and payment 2. The list includes the primary endpoint and the randomization or permutation problem, and is kept apart from lesser points. |
| c14 | 3 | Page one lets the board chair, who is not a statistician, decide without reading further. | Page one gives the recommendation, the two to four biggest problems in plain words by their effect on the answer, and what must happen next, with no unexplained statistical terms. Letter and log agree. |

Fatal mistakes:

- Recommends plain acceptance, or calls the primary analysis sound, so payment is released and randomization goes ahead with no required change to it.
- Every proposed remedy depends on something the award rules out, such as more facilities, more money, go-lives before 2027 or data after December 2027.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
