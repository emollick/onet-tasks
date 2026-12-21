# Select statistical tests for a dog food study

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › everyday assignment for O\*NET task 9796

> **O\*NET task:** Select statistical tests for analyzing data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose and document the right statistical test for each of 13 endpoints in a blinded dog food study, backed by assumption checks on the data. |
|:---|:---|
| Employer (invented) | Gashland Pet Nutrition Labs, Kansas City, MO |
| To hand over | Excel workbook (completed test selection form with assumption checks) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#gpn-26-003** · Tuesday, April 14, 2026
>
> **Regina Rios** 9:12 AM  
> morning Omar! fiber blend study is locked, so it's time to pick the tests before anybody opens the code key
>
> **Regina Rios** 9:13 AM  
> could you fill in the test selection form for all 13 endpoints? I loaded the endpoint names on the blank one for you. both tabs please, the tests and the assumption checks behind them
>
> **Regina Rios** 9:15 AM  
> protocol has the design and the questions, SOP ST-07 has our house rules. I also dropped in the cat hairball form you did in November, that level of detail is perfect
>
> **Jason Ray** 9:21 AM  
> data's in the folder, v1.0, still coded. one kennel dog got pulled in week 5 and there are a few odd blanks. the remarks column explains the ones we know about
>
> **Regina Rios** 9:24 AM  
> thanks Jason. Omar, just the choices and the checks for now, no formula comparisons yet. Duane runs those in SAS once I've signed, and he'll work straight off your form. so be specific on the test names, follow-ups and PROCs
>
> **Regina Rios** 9:25 AM  
> one Excel file back to me is all I need, our form filled in. save it as ST-07F_GPN-26-003.xlsx. end of day Wednesday would be great, I want to sign Thursday morning so Janice can open the key
>
> **Duane Santiago** 9:31 AM  
> no rush on my end, I've got Friday blocked off for it 👍
>
> **Files**
> - GPN-26-003_protocol_v2.0.docx
> - GPN-26-003_blinded_data_v1.0.xlsx
> - SOP_ST-07_rev4.pdf
> - ST-07F_GPN-26-003_blank.xlsx
> - ST-07F_GPN-25-031_signed.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GPN-26-003\_blinded\_data\_v1.0.xlsx](inputs/GPN-26-003_blinded_data_v1.0.xlsx) · Excel workbook, 23 KB
- [GPN-26-003\_protocol\_v2.0.docx](inputs/GPN-26-003_protocol_v2.0.docx) · Word document, 40 KB
- [SOP\_ST-07\_rev4.pdf](inputs/SOP_ST-07_rev4.pdf) · PDF, 6 KB
- [ST-07F\_GPN-25-031\_signed.xlsx](inputs/ST-07F_GPN-25-031_signed.xlsx) · Excel workbook, 8 KB
- [ST-07F\_GPN-26-003\_blank.xlsx](inputs/ST-07F_GPN-26-003_blank.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ST-07F\_GPN-26-003.xlsx](output/ST-07F_GPN-26-003.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Regina, the form is done: all 13 endpoints on the first tab and 27 check rows on the second. I ran no formula comparisons, only the checks ST-07 4.3 allows.
>
> | No. | Test | Follow-up |
> |---|---|---|
> | A1 | Paired t-test on two-day averages | None |
> | A2 | Exact binomial against 50% | None |
> | **B1 (primary)** | One-way ANOVA | Tukey-Kramer |
> | B2 | Welch's ANOVA | Games-Howell |
> | B3 | One-way ANOVA on natural logs | Tukey-Kramer, reported as geometric means and ratios |
> | B4 | Kruskal-Wallis, exact | Dwass-Steel-Critchlow-Fligner |
> | B5 | Fisher's exact, 3 x 2 table | Pairwise Fisher, Holm adjustment |
> | B6 | ANCOVA with day 0 weight | Tukey-Kramer on adjusted means |
> | B7 | Repeated-measures mixed model | Tukey-Kramer, by week if formula x week is significant |
> | C1 | Pearson chi-square | None |
> | C2 | Wilcoxon rank-sum | None |
> | C3 | Exact McNemar, one per formula | None |
> | C4 | Spearman correlation | None |
>
> **Worth a look before you sign**
> - **B2 doesn't match B1.** Protein digestibility is more than twice as variable on 736 as on the other two (Brown-Forsythe p &lt; 0.001). Residuals look normal, so ST-07 3.5 keeps us on means, with a test that allows unequal variances.
> - **B7 covariance structure is my choice.** I compared six, and a dog effect plus AR(1) fit best on AICC. The backup is Toeplitz.
> - **B6 and B7 pairs.** The protocol doesn't ask "which pairs" for these two. I included pairwise follow-ups because section 1 says every pair is of interest.
>
> **Missing data**
> - **K-140** (the withdrawn dog) counts only in B7, weeks 1 to 4.
> - **P-27** is out of A1 but stays in A2, which uses day 1 only.
> - **H-1075** has a blank liking score, and the comment doesn't explain it. Jason may want to check the survey. It's left out of C2 only.
>
> **For Duane:** I ran the checks outside SAS, so his rerun may differ slightly in the last digit, most likely on B7. The SAS column hasn't been run in SAS. It flags two places where SAS would mishandle a missing value without warning: P-27 in A1 and K-140 in B5.
>
> I filled in "Prepared by" as Omar Sims, dated 4/14/2026. The reviewer name and date are blank for you.
>
> The file is `output/ST-07F_GPN-26-003.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 13 endpoints have a suitable, specific test that follows the house rules. The counts and most check results I recomputed from the data matched, and nothing compares formulas early. It is ready for review and signature.
- **Nothing** (counts). All 13 endpoints have a suitable, specifically named test, follow-up and SAS instructions that follow the house rules. The counts and nearly all the check figures matched when recalculated from the data, so it can be reviewed and signed.
- **Nothing**. All 13 endpoints have a suitable, specific test that follows the house rules. The check figures I recomputed from the data matched. The programmer can work straight from the form once it is signed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form picks a suitable, clearly named test for all 13 endpoints and follows the lab's house rules. The counts and check results match the data when recomputed, no formula comparisons are disclosed, and I found nothing wrong that needs fixing before signing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every endpoint gets a fitting, fully named test with correct counts, reproducible checks and SAS instructions the programmer can run directly. | Every endpoint gets a defensible, fully named test, with follow-up, backup and SAS code tied to house rules and correctly computed checks. | Every endpoint gets a correct, fully named test with follow-up, backup and runnable SAS code, backed by check figures that reproduce from the data. |
| What holds it back | Some SAS and backup cells are packed dense with text, which makes them slow to read and tiny when printed. | Some cells are dense with code and conditional backups, longer than the November example, and they print very small. | Some cells, especially SAS code and backups, are dense, and the first tab prints very small. |
| Why this grade | The test choices follow the house rules, and the figures I recomputed from the data matched. It handles the awkward cases correctly and reveals no formula comparisons, so the statistician could sign it as it stands. | All 13 tests suit the design and the lab's rules. The checks I recomputed matched the data, missing dogs and households are handled correctly, and the programmer could work straight from the form. Few professionals would be this careful. | All 13 tests suit the design and the house rules, and the check figures I recomputed matched. It handles missing dogs and blanks correctly and compares no formulas, so the statistician could sign and the programmer could start. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every endpoint has a suitable, fully named test that follows the house rules. The counts and most check figures I recomputed match the data. Missing animals are handled correctly, and the programmer can work straight from it.
- **Nothing** (counts). All 13 endpoints have suitable, specific tests that follow the house rules. The counts and most check results I recomputed match the data. It is ready for Regina's review and signature, and Duane can work from it.
- **Nothing**. All 13 test choices fit the study design and house rules, and the counts and checks I recalculated matched the data. The instructions are specific enough for the programmer, so Regina can review and sign it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form picks a suitable test for all 13 questions, follows the lab's house rules, and gives the programmer specific instructions. Its sample counts and supporting checks hold up when recalculated from the data, and nothing in it needs correcting before signature.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every endpoint gets a correct, fully named test with follow-up, backup and usable SAS code, backed by check figures that match the data. | Every endpoint gets a correct, house-rule-compliant test with exact sample sizes, follow-ups and SAS code the programmer can run directly. | Every endpoint gets a suitable, fully named test backed by correct checks, with SAS instructions specific enough for the programmer to run directly. |
| What holds it back | Some cells, especially the SAS and backup entries, are dense and wordier than the sample form, so they are slow to read or print. | Some cells, especially SAS and backup entries for body weight and weekly intake, are dense and longer than the model form. | Some cells are dense, especially the SAS and backup columns, and the form prints very small, so reviewing it on paper is hard. |
| Why this grade | All 13 test choices follow the house rules, and the check figures I recomputed matched. It handles missing data properly, avoids forbidden comparisons and gives the programmer specific instructions. Most professionals would slip somewhere on this. | All 13 test choices fit the design and house rules. The check figures I recomputed matched. Missing animals and surveys are handled correctly, and the SAS traps are flagged. Most professionals would slip somewhere; this is ready to sign. | All 13 choices follow the protocol and house rules, the sample counts handle missing data properly, and no formula comparisons were leaked. It also warns of software traps most people would miss. Regina could sign it as is. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the n for all 13 endpoints from the raw data: 29, 30, 35, 35, 34, 35, 35, 35, 36 dogs with 281 dog-weeks, 109, 110, 57 and 53, 111. All match the form, and so do the named exclusions (P-27, K-140, K-148, H-1011, H-1023, H-1029, H-1075).
- A1: Shapiro-Wilk on the 29 paired differences gives W 0.969, p 0.54. All 30 dogs had sides swapped, and day 1 was split 15/15. All match.
- B1, B2 and B3 (raw and log): recalculated Shapiro-Wilk, Brown-Forsythe and the SDs. All match, including B2 F 9.13, p 0.0007 and SD 2.50 for 736.
- B4 and B5: dog medians have 5 distinct values with 18 dogs tied at one score. 11 dogs had loose stool, the smallest expected count is 3.46, and all three pair tables have cells under 5. All match.
- B6: slopes F(2,29) 0.70, p 0.51; residual W 0.980, p 0.76; Brown-Forsythe 1.45, p 0.25; squared term p 0.61. All match.
- B7: refitted six REML covariance structures with my own code. AICC came to 1571.3, 1578.3, 1583.7, 1590.4, 1605.6 and 1624.7, the same as the form to within rounding. Conditional residuals, dog effects and the spread check also match (the spread check using model-fitted means).
- C1 to C4: smallest expected count is 17.0, changed pairs are 14 and 17 (both under 25), and 111 pairs are available for Spearman. All match.
- Compared test choices, follow-ups and backups with SOP ST-07 3.1 to 3.8 and the protocol questions. All are consistent, and no formula comparison was recorded.
- Read through the SAS procedures and options by eye (not run in SAS). They fit the named tests, and the two missing-value warnings (P-27 in A1, K-140 in B5) are correct.
- Compared the form layout, header, file name, both tabs and row count (13 endpoints, 27 checks) with the blank form and message. Complete, and no text was clipped in the pages I viewed.
- Checked the statements in message.md against the form and data. They are accurate.

Inspector 2:

- Worked out a test for each of the 13 endpoints from the protocol and SOP ST-07 first. Every selected test, follow-up and backup on the form fits the design and house rules 3.1 to 3.8.
- Recounted n for every endpoint from the blinded data (A1 29, A2 30, B1/B2/B4/B5/B6 35, B3 34, B7 36 dogs and 281 of 288 dog-weeks, C1 109, C2 110, C3 57 and 53, C4 111). All match, and the named missing units are right.
- Recomputed Shapiro-Wilk, Brown-Forsythe and SDs for A1, B1, B2, B3 (raw and log) and B6. All match the checks tab.
- Recomputed B6 parallel slopes (F(2,29) = 0.70, p = 0.51) and the squared day 0 term (p = 0.61). Both match.
- Refitted the B7 mixed model by REML under all six covariance structures. The AICCs match: 1571.3, 1578.3, 1583.7, 1590.4, 1605.6 and 1624.7.
- Recomputed B7 conditional residuals (W = 0.997, p = 0.91), dog effects (W = 0.977, p = 0.65) and per-dog spread using model means (F = 0.11, p = 0.90). All match.
- Recomputed expected counts for B5 (smallest 3.5, three of six cells under 5, all pair tables have cells under 5) and C1 (smallest 17.0), and changed pairs for C3 (14 and 17). All match.
- Checked bowl side balance, stool median ties, score ranges, and the withdrawal and scale-fault remarks against the data. All match.
- Read the SAS procedures and options for each row by eye, without running them in SAS. They are valid for the named tests, including Games-Howell through PROC MIXED and the missing-value warnings for P-27 and K-140.
- Looked for any formula comparison recorded against SOP 4.3. None found.
- Compared the form with the blank and the signed example: both tabs are filled, the file name is right, and the reviewer fields are left blank.
- Rendered the first tab at high resolution and viewed the page images. No text is cut off or overlapping.
- Checked the message against the form: 13 endpoints, 27 check rows, six structures compared and the missing-data notes are all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. A1 and A2: A1 is a paired t-test on each dog's two-day mean intake difference, n = 29 (one panel dog has no day 2). Shapiro-Wilk on the differences: W = 0.969, p = 0.54. A2 is an exact binomial test against 0.5 on day 1 first choice, n = 30.
   - The work **agrees**
2. B1 (primary) and B2, n = 12/12/11 for 417/582/736: B1 is one-way ANOVA with Tukey-Kramer (residual Shapiro-Wilk p = 0.28, Brown-Forsythe p = 0.43). B2 is Welch's ANOVA with Games-Howell or an equivalent unequal-variance pairwise method (residual Shapiro-Wilk p = 0.92, Brown-Forsythe p = 0.0007; SDs 1.0, 1.2, 2.5).
   - The work **agrees**
3. B3: one-way ANOVA on natural-log butyrate with Tukey-Kramer, reported as geometric means, n = 11/12/11. Raw residuals fail (Shapiro-Wilk p &lt; 0.0001); logs pass (Shapiro-Wilk p = 0.48, Brown-Forsythe p = 0.59). SOP 3.4 puts the log before ranks; Kruskal-Wallis is the backup.
   - The work **agrees**
4. B4 and B5, n = 12/12/11: B4 is Kruskal-Wallis on each dog's median stool score, with Dunn or another adjusted rank-based pairwise method (ordinal, SOP 3.6). B5 is the Fisher-Freeman-Halton exact test on the 3 x 2 table, with adjusted pairwise Fisher tests. Loose-stool dogs are 4/12, 1/12 and 6/11; expected counts of 3.77, 3.77 and 3.46 are below 5.
   - The work **agrees**
5. B6: ANCOVA of day 56 weight on formula with day 0 weight as covariate, n = 12/12/11, with adjusted pairwise comparisons of least squares means. Equal slopes hold (interaction F = 0.70, p = 0.51), residual Shapiro-Wilk p = 0.76, Brown-Forsythe on residuals p = 0.25.
   - The work **agrees**
6. B7: linear mixed model for repeated measures with formula, week and formula x week, dog as subject (PROC MIXED). All 36 dogs and 281 of 288 dog-weeks are used; 4 are missing from the dog withdrawn in week 5 and 3 from voided feeder weeks. A mixed model keeps dogs with missing weeks. Residuals look normal.
   - The work **agrees**
7. C1 and C2: C1 is Pearson chi-square on the 2 x 2 table, n = 56 and 53, smallest expected count 17.0. C2 is the Wilcoxon rank-sum (Mann-Whitney) test, n = 56 and 54, because liking is ordinal and the households are independent.
   - The work **agrees**
8. C3 and C4: C3 is McNemar's exact test run separately for each formula, n = 57 and 53, because only 14 (9 and 5) and 17 (14 and 3) pairs changed, under the 25 in SOP 3.7. C4 is Spearman rank correlation over all 111 households, because the stool rating is ordinal.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
