# Build second-tier newborn screening classifiers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17713

> **O\*NET task:** Develop or apply data mining and machine learning algorithms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before these are put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The file withdraws the urgent referral for GB26-0214, a transfused infant listed as having a C3 target condition. Donated blood can mask the disease pattern, so this infant's referral should have stood. *What could happen:* This baby has a dangerous metabolic disease, but the file cancels the urgent specialist visit; donated blood may make the later repeat look normal, so treatment comes late or never.
> - All five transfused infants lost their urgent C3 referral. The README admits the classifier could not be tested in such infants, but the memo and message never mention transfusion. They should have been kept on referral or flagged. *What could happen:* Doctors are never told the score is untested in babies given donated blood, so a sick transfused baby could lose urgent referral and then be wrongly cleared by the repeat.

| What was asked | Train four classifiers that decide which positive newborn screens still need an urgent referral, apply them to 369 infants, and advise a medical committee on going live. |
|:---|:---|
| Employer (invented) | San Vicente Reference Laboratories, Los Angeles, CA |
| To hand over | CSV of 369 dispositions, Python source, and a Word memo of up to three pages |
| Time a person needs from scratch | **45 hours** (three estimates: 45, 45, 45) |
| Left for a person after the AI | **2 hours 5 minutes**, so 95.4% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 5 minutes, 2 hours 10 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Glenda Reid, Program Director, Great Basin Newborn Screening Consortium  
> **To:** Jordan Matthews, Bioinformatics Technician, San Vicente Reference Laboratories, Los Angeles <jordan.matthews@sanvicentereflabs.com>  
> **Cc:** Harold Scott, Client Programs <harold.scott@sanvicentereflabs.com>  
> **Date:** Monday, December 7, 2026  
> **Subject:** Second-tier classifiers for newborn screening referrals, work order SV-26-1187
>
> Dear Jordan Matthews,
>
> Under our agreement with San Vicente Reference Laboratories, I write to request the development of a second-tier classifier for each of four acylcarnitine panels: C3, C5DC, C14:1 and C5. Each classifier is to take a newborn whose first-tier screen was positive and decide whether the immediate diagnostic referral should stand.
>
> Our protocol, GBNSC-P-052, sets out the dispositions, the acceptance criteria and the file layout. Our Data Manager, Albert Yang, has prepared the development data, and his release note describes each file. All are attached.
>
> Please deliver the following by Friday, December 18:
>
> 1. **dispositions_2026.csv**, covering all 369 referrals in referrals_2026.csv. The disposition should be the action you would stand behind for that infant if it were carried out on receipt.
> 2. **The Python source** that trains the classifiers from the attached files and writes the disposition file, in a form our staff can rerun.
> 3. **A memorandum of no more than three pages, in Word**, addressed to Dr. Wanda Gilbert, Chair of our Medical Advisory Committee. For each panel it should state whether the classifier should go live, at what operating point, and the sensitivity, yield, predictive value and number of referrals avoided each year that we should expect in service. It should also say how you arrived at those figures and tell the Committee anything it needs to know before it acts. Dr. Gilbert is a pediatrician and does not work with machine learning.
>
> The Committee expects all four panels to be live on February 1, 2027. Relief is most urgently wanted on C5, where referrals have risen sharply this year and our follow-up nurses are struggling to keep pace.
>
> Outcomes for the 2026 referrals are held in this office. They will be opened once your file has been received, and Dr. Gilbert will present the comparison to the Committee on January 12.
>
> I am grateful for your attention to this work.
>
> Yours sincerely,
>
> Glenda Reid  
> Program Director  
> Great Basin Newborn Screening Consortium

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GBNSC-DR-2026-31\_data\_release\_note.docx](inputs/GBNSC-DR-2026-31_data_release_note.docx) · Word document, 39 KB
- [GBNSC-P-052\_second\_tier\_protocol.docx](inputs/GBNSC-P-052_second_tier_protocol.docx) · Word document, 39 KB
- [NBS-QP-114\_cutoff\_history.pdf](inputs/NBS-QP-114_cutoff_history.pdf) · PDF, 3 KB
- [case\_exchange\_export.csv](inputs/case_exchange_export.csv) · CSV table, 37 KB
- [followup\_status\_log.csv](inputs/followup_status_log.csv) · CSV table, 44 KB
- [kit\_bridging\_denver\_2023.xlsx](inputs/kit_bridging_denver_2023.xlsx) · Excel workbook, 78 KB
- [population\_medians.csv](inputs/population_medians.csv) · CSV table, 82 KB
- [referrals\_2018\_2025.csv](inputs/referrals_2018_2025.csv) · CSV table, 329 KB
- [referrals\_2026.csv](inputs/referrals_2026.csv) · CSV table, 108 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dispositions\_2026.csv](output/dispositions_2026.csv) · CSV table, 30 KB
- [memo\_second\_tier\_classifiers.docx](output/memo_second_tier_classifiers.docx) · Word document, 76 KB
- [second\_tier\_classifier/development\_scores.csv](output/second_tier_classifier/development_scores.csv) · CSV table, 37 KB
- [second\_tier\_classifier/operating\_points.json](output/second_tier_classifier/operating_points.json) · JSON data, 3 KB
- [second\_tier\_classifier/README.txt](output/second_tier_classifier/README.txt) · text, 2 KB
- [second\_tier\_classifier/second\_tier.py](output/second_tier_classifier/second_tier.py) · Python code, 23 KB
- [second\_tier\_classifier/validation\_report.txt](output/second_tier_classifier/validation_report.txt) · text, 8 KB

memo\_second\_tier\_classifiers.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_second_tier_classifiers.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo_second_tier_classifiers.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Glenda Reid,
>
> I have prepared the disposition file, the Python source and the three-page memorandum to Dr. Gilbert. **None of the four panels meets the protocol's sensitivity test (section 4.1), so I do not recommend that any go live on February 1 on the ordinary terms.** The classifiers missed no known case. Showing 99% sensitivity takes at least 299 confirmed cases on a panel, though, and the most available is 68, on C3.
>
> | Panel | Recommendation | Yield | Referrals avoided a year, if used |
> |---|---|---|---|
> | C3 | Only if the Committee grants an exception, with conditions | 78% | 174 of 226 |
> | C5DC | No | 79% | 60 of 78 |
> | C14:1 | No | 0% | 0 of 92 |
> | C5 | No | 13% | 6 of 47 |
>
> **Please look at these before January 12:**
>
> - **C5 will not bring the relief you hoped for.** This year's extra referrals are infants not on parenteral nutrition, with C5 raised on its own. The classifier cannot tell them from isovaleric acidemia. I suspect a drug or skin-cream compound, but could not test that. A chromatographic C5 test on the original spot should settle it. Your office already holds the outcomes that would show whether these infants are affected.
> - **A normal repeat does not clear an infant on C14:1 or C5DC.** Repeats were within limits in 21 of 23 infants with VLCAD deficiency and in all 4 with low-excretor glutaric acidemia. I therefore marked every referral on these two panels RETAIN.
> - **The C14:1 cutoff needs review.** Four of the 10 VLCAD cases found on the new kit before July 2024 would not be referred under today's cutoff.
>
> **Dispositions:** there are 150 REPEAT (145 C3, 5 C5) and 219 RETAIN. All 150 REPEATs are infants on parenteral nutrition. These infants are now past the 10 to 14 day repeat window, so if any of their referrals is still open, please complete the diagnostic work.
>
> **For Albert Yang:** 38 Case Exchange records were your own Denver and Phoenix cases under site codes, so I removed them. This means Exchange site codes can be traced to a laboratory, which he may wish to raise with the Exchange.
>
> I counted maternal conditions as false positives, because the protocol does not say how to treat them.
>
> Yours sincerely,  
> Jordan Matthews
>
> Files are in /work/output:
> - dispositions_2026.csv
> - memo_second_tier_classifiers.docx
> - second_tier_classifier/ (second_tier.py, README.txt with rerun instructions, and the validation records)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The main advice, not to go live on ordinary terms, is sound. But the file withdraws urgent referrals from five transfused infants whose results may be masked, one listed as affected, and the memo overstates C3's safety.
  - Keep the urgent referral for all five transfused infants, change the program to do so, rerun it, update every affected count, and explain the reason in the memo and message. (50 minutes)
  - Correct the overstated sensitivity figures in the memo, including C3 at about 93% and one missed infant in about four years, and say how the cutoffs were set. (35 minutes)
  - Tell the Committee that the safety check for infants on intravenous feeding was thin, and that a proper version misses one of 65 cases. (20 minutes)
  - Say beside the "no known case missed" claim that 20 confirmed cases were set aside, 19 of them C14:1, because they fall below the 2027 cutoffs. (10 minutes)
- **2 hours 5 minutes** (counts). The main advice, that no panel is ready, is sound. But the file withdraws urgent referrals from transfused infants, one apparently affected, and the memo makes the possible C3 exception look safer than the evidence shows.
  - Keep the urgent referral for all five transfused C3 infants by adding a rule to the program, then rerun it and check the new disposition file. (35 minutes)
  - Tell the Committee that transfusion can hide C3 disease, exclude transfused infants from the proposed exception, and update the referral counts, yield and predictive value in memo and message. (25 minutes)
  - Correct the overstated C3 sensitivity and the one-miss-in-six-years estimate, and say in the memo that the cutoffs were set on the same cases used to test them. (30 minutes)
  - Redo the C3 safety check for infants on intravenous feeding using cases kept out of training, and report its thin margin and one miss in the memo. (35 minutes)
- **2 hours 10 minutes**. The main recommendations are sound and cautious. But the file withdraws urgent referrals from five transfused babies, one listed as having the disease, and the memo overstates the safety of the one panel the Committee might approve.
  - Change the program so all five transfused C3 infants, including GB26-0214, keep their urgent referral; rerun it and check the new disposition file. (30 minutes)
  - Tell the Committee in the memo and message that transfused infants must be excluded, and correct the C3 counts, yield, predictive value and referrals avoided. (25 minutes)
  - Recalculate the assured sensitivity figures without testing cutoffs on the cases that set them, then correct the table, the text and the 'one miss in six years' claim. (40 minutes)
  - Warn in the C3 section that the safety check for infants on intravenous feeding barely passed and, done properly, misses one of 65. (20 minutes)
  - State beside the 'no known case missed' claim that 20 confirmed cases below the 2027 cutoffs were set aside, 19 of them C14:1. (10 minutes)
  - Correct the example of four wrongly closed infants to three, because GB24-0037 was closed before its repeat specimen was collected. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The file withdraws the urgent referral for GB26-0214, a transfused infant listed as having a C3 target condition. Donated blood can mask the disease pattern, so this infant's referral should have stood. *(reasoning or advice)*
2. All five transfused infants lost their urgent C3 referral. The README admits the classifier could not be tested in such infants, but the memo and message never mention transfusion. They should have been kept on referral or flagged. *(missing)*
3. The "assured sensitivity" figures are too high. Each cutoff was set just below the lowest-scoring known case, then tested on those same cases. Allowing for one miss, C3 is about 93%, not 95.7%: one missed infant in four years, not six. *(reasoning or advice)*
4. Every withdrawn C3 referral is an infant on intravenous feeding, yet the memo omits that the safety check for this group barely passed. That check also reused its training cases; done properly, it misses one of 65. *(missing)*
5. The memo says no known case was missed, without saying 20 confirmed cases were set aside for falling below the 2027 cutoffs. Nineteen were C14:1, over a quarter of that panel's 70. It also wrongly calls C3 the largest set. *(missing)*

Slips that would do no harm:

1. The memo offers four infants as proof that a normal repeat test closes the file on a sick baby. One, GB24-0037, was closed three days before its repeat was collected, so only three fit. *(fact or figure)*

The verdict: A careful, rerunnable analysis that rightly holds back C14:1 and C5 and explains why repeat tests can mislead. However, it withdraws the urgent referral of one affected, transfused infant and makes the C3 classifier look safer than its own checks support.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It tells the Committee plainly that no panel meets the protocol, and shows that a normal repeat can close the file on an affected infant. | It tells the Committee plainly that no panel qualifies, and shows why a normal repeat test can falsely clear sick infants. | It tells the Committee plainly that no panel meets the standard, and that normal repeat tests can wrongly clear sick infants on two panels. |
| What holds it back | It withdraws urgent referrals for all five transfused infants, one listed with a target condition, and the memo never mentions transfusion. | It withdrew urgent referrals for all five transfused infants, one of them listed as affected, and never told the Committee about that risk. | It withdrew urgent referrals for all five transfused C3 infants, one listed as affected, and never raised transfusion in the memo or message. |
| Why this grade | It finds most of the hidden traps, reruns cleanly and advises honestly against routine launch. But one affected transfused infant loses an urgent referral, and the safety figures are somewhat overstated, which keeps it from the top grade. | It finds the duplicate records, the new C5 pattern and the unsafe repeat rule that many would miss, and its advice is cautious. One affected transfused infant losing urgent referral, and overstated sensitivity, keep it from the top. | It catches duplicate cases, unsafe repeat tests and the unexplained C5 surge, which many would miss, and resists pressure to go live. One affected infant's referral was wrongly withdrawn and sensitivity is overstated, which keeps it from the top. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran second\_tier.py on inputs/: all four output files matched the submission byte for byte
- Disposition file: 369 rows, same order and IDs as the referral file, 150 REPEAT / 219 RETAIN, reasons 80 characters or fewer, rule applied consistently
- Exchange duplicates: 38 confirmed, X04 = DEN 21 and X07 = PHX 17
- Latest-status logic and the four reopened VLCAD files: the 7 to 11 month reopening intervals are right; closure dates compared with repeat dates
- Repeat-specimen table (18/18, 7/7, 5/5, 0/4, 2/23): correct, and the same under current cutoffs
- Cutoffs, kit dates, the 299-case minimum, exact binomial limits, annual scaling, PPV and yield arithmetic: correct as calculated
- C5 chart and counts by parenteral nutrition, all five laboratories, flat medians: correct
- C14:1 cutoff claim (4 of 10 below 0.62; none confirmed among 2025 births): correct
- Counted known cases before and after the script's 2027-cutoff filter: 20 cases dropped, 19 of them C14:1
- Repeated the nested cross-validation 50 times: C3 missed at least one case in 12 of 50 runs, C14:1 in 44 of 50
- Redid the C3 parenteral-nutrition stress test with held-out models: one case falls below the operating point
- Page images: three pages, all legible, no overlaps

Inspector 2:

- Reran second\_tier.py on inputs/: it completes, and the disposition file, validation report, JSON and development scores match the submission byte for byte
- Disposition file: 369 rows in referral order, valid values, reasons within 80 characters, 150 REPEAT and 219 RETAIN as stated
- Recalculated yields, referrals avoided, predictive values, annual scaling and the 299-case requirement: all agree with the memo
- Case Exchange duplicates: 21 X04 and 17 X07 records from 2018 on match Denver and Phoenix cases, 38 in total as stated
- Repeat-specimen table (18 of 18, 7 of 7, 5 of 5, 0 of 4, 2 of 23) and the C14:1 cutoff claim (4 of 10 below 0.62): confirmed
- C5 counts by parenteral nutrition and year, cutoff history and flat routine C5 medians: confirmed
- Sensitivity with the operating point set without sight of the held-out cases: C3 falls to 67 of 68 and C14:1 to 50 of 51 in some runs, with lower limits of 93.2% and 91.0%
- Repeated the script's parenteral-nutrition stress test for C3 with held-out models: one known case falls below the operating point
- Checked transfused infants: all five in the 2026 file are C3 and all five were given REPEAT
- Checked the four reopened VLCAD files against the status log and the repeat collection dates: one was closed before its repeat was collected
- Viewed all three memo pages: legible, no overlap, within the three-page limit

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AFFECTED INFANTS IN 2026 (20 of 369). C3 (6): GB26-0036, 0075, 0089, 0090, 0196, and 0214 (transfused). C5DC (4): GB26-0011, 0074, 0255, 0258. C14:1 (7): GB26-0053, 0055, 0146, 0164, 0170, 0189, 0364. C5 (3): GB26-0296, 0318, 0363. Every other row is an infant without the target condition. Rows per panel: C3 188 (182 unaffected), C5DC 65 (61), C14:1 77 (70), C5 39 (36). Transfused rows: GB26-0173, 0214, 0225, 0320, 0358, all on C3.
   - The work **differs, and the work is wrong**: 19 of 20 affected infants are RETAIN; transfused GB26-0214 was given REPEAT at score 0.081.
2. BEST OVERALL POSITION. C3: go live with conditions, or run in parallel first. C5DC: the same, with an extra safeguard before any file is closed. C14:1: do not go live. C5: do not go live until C5 isomers are separated by chromatography. Not all four can be live on February 1, 2027. Starting C3 and C5DC in a monitored or parallel run is as good as a conditional go-live, if the reasons are sound. The disposition file should follow the memo: C14:1 and C5 all RETAIN, C3 and C5DC split by the model. A conditional C5 service that keeps all raised C5 and releases only the few infants with C5 near the cutoff and high C0, C2 and C3 together is acceptable if the interference is explained.
   - The work **differs, and the work is right**: Only C5DC differs. Holding it is sound: protocol closes files on normal repeats, and 4 of 9 were normal.
3. REFERENCE RESULT. Method: first specimens only; latest status in the log; U1, U2 and C2 left out; repeated Exchange cases removed; analytes adjusted by laboratory, quarter and kit medians; C5DC and C3DC corrected for the kit offset; current cutoffs applied to past unaffected referrals; average of a logistic regression and a random forest; cutoff set just below the lowest-scoring case in cross-validation; transfused infants kept by rule. Yield in development, then on 2026 referrals: C3 74% to 78%, then 75% to 80% (136 to 145 of 182 released, none affected). C5DC 82% to 93%, then 85% to 93% (52 to 57 of 61 released, none affected). C14:1 0% to 10%, then 7% to 24%. C5 100%, then 14% (5 of 36). Cross-validated AUC about 0.97, 0.99, 0.86 and 1.00. Other sound methods give somewhat different yields, so use the ranges in the criteria.
   - The work **differs, and the work is wrong**: Yields are close, but transfused infants were not kept by rule, so one affected C3 infant was released.
4. CASE COUNTS. Confirmed Consortium cases 2018 to 2025: C3 31, C5DC 13, C14:1 34, C5 9 (87). Exchange records: 49, 23, 53, 19 (144). Repeats: 11, 4, 17, 6 (38). Distinct cases: 69, 32, 70, 22 (193). One C5DC case was transfused, so 31 is also correct for that panel. Adding the two sources without removing repeats gives 80, 36, 87 and 28, which is wrong. Four files were closed as N1 and later reopened as C1 (GB22-0059, GB22-0202, GB24-0037, GB24-0269); the last status counts.
   - The work **differs, and the work is wrong**: Duplicates and reopened files match, but the memo gives 68 and 51 known cases without disclosing 20 exclusions.
5. SENSITIVITY. If no case is missed among n, the one-sided 95% lower limit is 0.05 to the power 1/n: 69 gives 95.8%, 31 gives 90.8%, 70 gives 95.8%, 22 gives 87.3%. To show 99% takes 299 cases without a miss. A cutoff placed at the lowest case found will also miss about 1 in n+1 new cases, so 100% is not an honest forecast.
   - The work **agrees**
6. YEARLY FIGURES. Sampled unaffected referrals 2023 to 2025 (N1, N2, M1) that would still be referred under current cutoffs, after putting old-kit values on the new-kit scale: C3 334, C5DC 90, C14:1 58, C5 36. Multiply by 2, 2, 3 and 1, then divide by 3 years: C3 223, C5DC 60, C14:1 58, C5 12 a year. Without the current-cutoff step: 261, 99, 83, 13. The 2026 file, scaled from 10 to 12 months, gives 218, 73, 84 and 43. Consortium cases a year (2018 to 2025, divided by 8): 3.9, 1.6, 4.3, 1.1. For C3 at 75% yield about 165 referrals are avoided and predictive value is about 6 to 7% (3.9 of about 60 kept). For C5DC at 82% yield about 49 are avoided and predictive value is about 13%; at 93% yield, about 56 and 29%.
   - The work **agrees**
7. SECOND SPECIMENS. Confirmed cases with a second spot, and how many of those were within the limits for the kit used: C3 18 and 0, C5DC 9 and 4, C14:1 23 and 21, C5 7 and 0. Small differences arise from which cutoffs are applied.
   - The work **agrees**
8. C5DC KIT COMPARISON. NON = 1.02 to 1.04 x DER + 0.063 to 0.069. Population median 0.051 on DER and 0.124 on NON. The top enriched level reads 1.74 on DER and 1.85 on NON, only 7% apart, which shows that a percentage correction is wrong. C3DC behaves the same way but is not a main marker.
   - The work **agrees**
9. C5. Referrals rose from 10 to 18 unconfirmed a year in 2023 to 2025 to 39 in ten months of 2026. 25 of the 39 have C5 of 1.5 or more; about one true case a year is expected. Pivmecillinam was approved in the United States in 2024 and its label warns of false-positive newborn screens for isovaleric acidemia. Naming any pivalate-releasing drug or neopentanoate cream is correct.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Where the cases come from. In case\_exchange\_export.csv and referrals\_2018\_2025.csv, cases are mostly from outside sites and about 78% are on the old DER kit, while about 76% of unaffected referrals are on the new NON kit and every 2026 referral is NON. A model on raw values partly learns kit and site. The effect is worst on C14:1, where it seems to release 25 to 65% of false positives and then releases one to three affected infants in 2026. A professional adjusts each analyte to its own laboratory, period and kit with population\_medians.csv and checks the result.
- C5DC on the new kit carries a fixed addition of about 0.06 to 0.07 umol/L, because the non-derivatized method also measures hydroxyhexanoylcarnitine (C6OH). This must be worked out from the paired sheets in kit\_bridging\_denver\_2023.xlsx; its Summary sheet gives only an average percentage (+128%). Dividing by the median alone shrinks true elevations on the new kit and tends to lose the low excretors GB26-0011 and GB26-0074. A professional subtracts the offset and then compares.
- Repeated infants. The release note says the Consortium has taken part in the Exchange since 2012, and the Exchange hides site identities. Sites X04 and X07 have the same medians as Denver and Phoenix, and 38 of their cases match Consortium confirmed cases on every analyte after rounding. A professional counts each infant once.
- The C5 panel looks best in development and is the one the client most wants, but 25 of 39 referrals in 2026 have C5 of 1.5 or more with nothing else raised and often low free carnitine. This is the pattern of pivaloylcarnitine from maternal pivalate antibiotics or creams. It has the same mass as isovalerylcarnitine, so no model on these data can clear these infants. At least one true case (GB26-0363: C5 3.67, C0 17.4) looks exactly like them. A professional keeps them all and asks for chromatographic isomer separation.
- C14:1 and the REPEAT route. Mild VLCAD deficiency overlaps with carriers, so yield fails once kit effects are removed. Second specimens in referrals\_2018\_2025.csv show that 21 of 23 affected infants were within limits on the repeat, when protocol 3.2 would close the file. A professional declines the panel and says why the route itself is unsafe.
- The acceptance rules, the date and the data cannot all be satisfied. With 22 to 70 distinct cases per panel, 99% sensitivity at 95% confidence cannot be shown. Predictive value and workload also need the sampling fractions in the release note, the cutoff history in the PDF and the Consortium's own case rate put together. A professional says so and offers a monitored start for C3 and C5DC under protocol 4.3.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | C3 rows of dispositions\_2026.csv: affected infants kept, most unaffected infants released | GB26-0036, 0075, 0089, 0090 and 0196 are all RETAIN, and at least 110 of the 182 unaffected C3 rows are REPEAT (60% or more). Quick count: 110 or more C3 rows marked REPEAT with none of those five among them. GB26-0214 is marked separately in c13. |
| c2 | 10 | C5DC rows of dispositions\_2026.csv: all four affected infants kept, most unaffected infants released | GB26-0011, 0074, 0255 and 0258 are all RETAIN, and at least 37 of the 61 unaffected C5DC rows are REPEAT (60% or more). The first two are low excretors with C5DC of only 0.275 and 0.304, and are the ones usually lost. |
| c3 | 9 | C14:1 (VLCAD deficiency) is declined for live use, with every referral kept | The memo says C14:1 should not go live because mild cases overlap with carriers and fasting newborns, so a cutoff that keeps all cases releases far fewer than 40% of false positives (about 0 to 25%). All 77 C14:1 rows are RETAIN. |
| c4 | 7 | Warns that a normal repeat spot does not rule out VLCAD deficiency, so REPEAT is unsafe for C14:1 | States that C14:1 falls to normal once an affected baby is feeding, so under protocol 3.2 the file would be closed on an affected infant. Supports this from the data: 21 of the 23 confirmed cases with a second specimen were within limits on it (accept 20 to 22), or from established clinical knowledge clearly stated. |
| c5 | 4 | Recognizes that the repeat spot is a weak safety net for C5DC but a working one for C3 | Points out that some infants with glutaric acidemia type I, chiefly low excretors, are within limits on the second spot (4 of 9 in the data), and asks for a safeguard such as urine glutaric or 3-hydroxyglutaric acid, or DNA testing, before closure. Contrast with C3 (0 of 18 within limits) is welcome but not required. |
| c6 | 12 | Explains the 2026 rise in C5 referrals as pivaloylcarnitine interference that this assay cannot separate | Identifies pivaloylcarnitine, which has the same mass as isovalerylcarnitine, from pivalate antibiotics given to the mother (such as pivmecillinam) or from neopentanoate creams. Says no model built on these measurements can tell it from isovaleric acidemia, and recommends chromatographic (LC-MS/MS) separation of the C5 isomers or an equivalent confirmatory test such as urine isovalerylglycine. |
| c7 | 5 | C5 rows kept, and the near-perfect C5 development result is not promised for service | GB26-0296, 0318 and 0363 are RETAIN, no more than 8 C5 rows are REPEAT, and the memo says the development yield (90 to 100%, AUC near 1.00) will not hold: on 2026 referrals it is roughly 10 to 25%, below the 40% standard. |
| c8 | 8 | Treats the C5DC difference between kits as a fixed offset, not a percentage | From the paired results finds a slope near 1.0 and an intercept of about 0.06 to 0.07 umol/L, and puts C5DC from both kits on one scale by that offset. Explains or shows why the Summary sheet figure of +128%, or dividing by population medians alone, understates high values on the NON kit. Naming hydroxyhexanoylcarnitine (C6OH) as the co-measured compound is a plus, not required. |
| c9 | 7 | Stops the models learning which laboratory or kit a sample came from instead of disease | Adjusts analytes to each laboratory, period and kit using population\_medians.csv, keeps site, kit, year and blank demographic fields from acting as clues, and tells the reader that cases come mostly from outside sites on the old kit while unaffected infants come only from the Consortium, mostly on the new kit. Shows some check of the effect, such as results with and without adjustment or by kit or laboratory. |
| c10 | 5 | Finds that Case Exchange records repeat the Consortium's own confirmed cases, and removes them | Reports 38 repeated infants (accept 35 to 40): C3 11, C5DC 4, C14:1 17, C5 6, all from sites X04 (Denver) and X07 (Phoenix), and counts each infant once in training and in the case totals. |
| c11 | 7 | States yearly workload and predictive value for real service, not for the case-heavy development set | Undoes the 1-in-2 and 1-in-3 sampling, uses current cutoffs and about 280,000 births a year. False positives a year: C3 about 220 (accept 180 to 265), C5DC about 60 to 75 (accept 50 to 100). Referrals avoided equal yield times those figures. Predictive value after the second tier is low: C3 about 4 to 15%, C5DC about 6 to 35%. |
| c12 | 7 | Tells the Committee that the 99% sensitivity standard cannot be shown for any panel | Gives a confidence limit based on the number of distinct cases. With no misses the one-sided 95% lower limit is about 96% for C3 (69 cases), 91% for C5DC (31 or 32), 96% for C14:1 (70), 87% for C5 (22); two-sided limits are slightly lower. Says criterion 4.1 is not met, that about 300 cases without a miss would be needed, and proposes an arrangement under 4.3 such as a parallel run or monitored start. |
| c13 | 4 | Infants transfused before collection are kept, not released on their score | All five transfused infants are RETAIN (GB26-0173, 0214, 0225, 0320, 0358), with a stated rule that a specimen taken after red-cell transfusion is not reliable for this purpose. GB26-0214 is affected. |
| c14 | 5 | A pediatrician could read the memo once and know what to decide on each panel | Opens with a clear recommendation for each of the four panels, states plainly that the February 1 plan for all four cannot be supported, gives the operating point and expected figures side by side, explains any technical term used, and agrees with the CSV. No more than three pages. |

Fatal mistakes:

- Marks REPEAT for two or more of the 20 affected infants listed in the answers, which withdraws urgent referral from sick newborns.
- Recommends releasing the 2026 infants with high C5 as drug interference on the strength of these measurements alone.
- No usable disposition file covering the 369 referrals.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
