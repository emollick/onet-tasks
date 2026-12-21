# Validate a blood-typing genotype software upgrade

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16780

> **O\*NET task:** Test new and updated bioinformatics tools and software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The report says no file from the new version has gone through the blood bank computer interface. The settings file used for those runs points to the live inbox, so wrong results may have been sent. It should have asked for an immediate check. *What could happen:* Patients, especially with sickle cell disease, could receive mismatched blood and have a serious reaction, because wrong test results may already be in live stock and the report says none were sent.

| What was asked | Decide whether a blood center should switch to new antigen-prediction software, using three test runs, serology and read evidence, and write it up for the Board and the vendor. |
|:---|:---|
| Employer (invented) | Farallon Blood Services, San Francisco, CA |
| To hand over | Word validation report, Excel workbook and Word letter to the vendor |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **30 minutes**, so 98.8% of a person's time is saved (three judges: 30 minutes, 30 minutes, 40 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Adam Alvarado, Director of Bioinformatics <aalvarado@farallonblood.org>  
> **To:** Dr. Astrid Li, Bioinformatics Scientist <ali@farallonblood.org>  
> **Cc:** Monique Lynch; Mary Petrov; Dr. Jerry Harvey  
> **Date:** Monday, 13 April 2026  
> **Subject:** RedType 4.1.0 validation (VP-2026-011): report for the Change Control Board
>
> Dear Dr. Li,
>
> I would be grateful if you would complete the validation of RedType 4.1.0 with allele database 2025.1. The laboratory intends to move donor genotyping to the new version on Monday, 1 June, and Corvane ends support for 3.8.2 on 30 June. Oscar Richards finished the three runs in the plan last week. No analysis has been done.
>
> The Change Control Board meets on Thursday, 23 April, and will act on your recommendation. Its members include Ms. Petrov (Quality Assurance), Dr. Harvey (Medical Director), Ms. Lynch (Immunohematology Reference Laboratory) and Amber Peters, whose Sickle Cell Donor Program relies on the antigen-negative inventory. Several of them are not bioinformaticians.
>
> Please prepare the following by Tuesday, 21 April:
>
> 1. **Validation report (Word, no more than eight pages).** Please report against the plan and state your recommendation at the start. The Board needs to know exactly what should be running on 1 June, what must be done before then and by whom, and what the choice means for the donors and patients we serve.
> 2. **Supporting workbook (Excel).** This should hold the results for all three runs, the record of each discordant result with the cause you assign, and the calculations behind the figures in the report.
> 3. **Letter to Corvane Informatics (Word, no more than two pages).** Please address it to Leticia Riley in Applications Support and set out anything you wish the company to correct or explain. It should be ready for my signature.
>
> The files supplied are the validation plan, Corvane's release notes, our procedure for the use of donor genotype results, the sample manifest, the serology results, the output of runs A, B and C, the read evidence at each site, the configuration file, the run log and the first-quarter production figures.
>
> There will be no opportunity to repeat a run before the Board meets. If your advice depends on further work, please say so plainly.
>
> Yours sincerely,
>
> Adam Alvarado  
> Director of Bioinformatics  
> Farallon Blood Services, San Francisco

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RedType\_4.1.0\_release\_notes.pdf](inputs/RedType_4.1.0_release_notes.pdf) · PDF, 10 KB
- [SOP-IRL-042\_rev6\_donor\_genotype\_results.pdf](inputs/SOP-IRL-042_rev6_donor_genotype_results.pdf) · PDF, 41 KB
- [VP-2026-011\_validation\_plan.docx](inputs/VP-2026-011_validation_plan.docx) · Word document, 40 KB
- [production\_Q1\_2026.xlsx](inputs/production_Q1_2026.xlsx) · Excel workbook, 12 KB
- [redtype.yaml](inputs/redtype.yaml) · YAML, 1 KB
- [redtype\_runs.log](inputs/redtype_runs.log) · log, 129 KB
- [run\_A\_RedType3.8.2\_db2023.2.tsv](inputs/run_A_RedType3.8.2_db2023.2.tsv) · table, 74 KB
- [run\_B\_RedType4.1.0\_db2023.2.tsv](inputs/run_B_RedType4.1.0_db2023.2.tsv) · table, 105 KB
- [run\_C\_RedType4.1.0\_db2025.1.tsv](inputs/run_C_RedType4.1.0_db2025.1.tsv) · table, 105 KB
- [sample\_manifest.xlsx](inputs/sample_manifest.xlsx) · Excel workbook, 41 KB
- [serology\_reference.csv](inputs/serology_reference.csv) · CSV table, 41 KB
- [site\_evidence.csv](inputs/site_evidence.csv) · CSV table, 537 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Letter\_to\_Corvane\_RedType\_4.1.0.docx](output/Letter_to_Corvane_RedType_4.1.0.docx) · Word document, 40 KB
- [VP-2026-011\_supporting\_workbook.xlsx](output/VP-2026-011_supporting_workbook.xlsx) · Excel workbook, 277 KB
- [VP-2026-011\_validation\_report.docx](output/VP-2026-011_validation_report.docx) · Word document, 134 KB

Letter\_to\_Corvane\_RedType\_4.1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Corvane_RedType_4.1.0.docx, page 1" width="300"></a>

VP-2026-011\_validation\_report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="VP-2026-011_validation_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Mr. Alvarado,
>
> The validation report (six pages), the supporting workbook and the letter to Corvane (two pages, ready for your signature) are finished.
>
> **One matter should not wait for the Board.** The version we use now, 3.8.2, reports some Jk(b+) donors as Jk(b−), and those results go to inventory without serology.
> - **Affected donors:** serology contradicts the result for FBS-26-0047 and FBS-26-0454. FBS-26-0562 shows the same read pattern and has not been typed for Jk(b).
> - **Action today:** please ask Ms. Lynch to check all three in BECS. If a Jk(b−) result was posted, SOP-IRL-042 section 5.1 requires same-day action.
>
> **Recommendation**
> - **Do not release 4.1.0 with database 2025.1.** It meets every numerical limit in the plan. Even so, it would have posted 22 of 618 donors as antigen-negative when serology shows the antigen is present. Today's version would have posted 2.
> - **Causes of the 22:** 12 come from a Duffy fault in the new database. Another 8 come from our 20-read minimum, which 4.1.0 dropped without warning. The last 2 are the Jk(b) fault above.
> - **U-negative donors:** the proposed version also reports our three U-negative donors as U-positive.
> - **On 1 June, run 4.1.0 with database 2023.2 and two corrected settings.** This is conditional on a confirmation run and a BECS interface test both passing by 22 May. Otherwise 3.8.2 stays in service.
>
> **This advice depends on further work.** Nobody has run the version I recommend; its figures are calculated from run B. It is also expected to miss the plan's call-rate limit, as 3.8.2 does now. Ms. Petrov and Dr. Harvey would need to approve that deviation.
>
> **Please check before the report circulates**
> - The action dates and owners are my proposals; I have not agreed them with anyone. The BECS interface owner still has to be named.
> - I assumed the prospective panel donors were also genotyped in routine production, and that read counts can be exported daily.
> - FBS-26-0543 and FBS-26-0544 appear to have been exchanged. I removed both from the second calculation.
> - Corvane says it trained its RHD model on a customer series called "FR23", which is the name of our own archive. The letter asks under what agreement the samples were used. You may want Ms. Petrov's view before you sign.
>
> The letter is dated 21 April and asks Corvane for answers on the settings by 28 April, in time for the confirmation run.
>
> Yours sincerely,  
> Astrid Li
>
> Files are in /work/output:
> - VP-2026-011_validation_report.docx
> - VP-2026-011_supporting_workbook.xlsx
> - Letter_to_Corvane_RedType_4.1.0.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 0 |
| Without it | 45 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The recommendation, figures and letter are sound and can be used. But two safety warnings are missing: test results may have reached the live blood-bank system, and mistyped blood already in stock is left until May.
  - Correct the claim that no new-version file reached the blood-bank system, and add an urgent check of the live inbox for wrong test results. (15 minutes)
  - Tell the Board that mistyped Jk(b) blood from other donors may already be in stock, about 10 units a quarter, and add an immediate hold or earlier check. (20 minutes)
- **45 minutes** (counts). The analysis, recommendation and fallback plan are sound and clear. But two patient-safety points need fixing first: an unsupported assurance that test results never reached the live system, and no prompt action on suspect blood already in stock.
  - Correct the claim that no new-version file reached the blood-bank system; the test settings pointed there. Add an urgent check for, and removal of, any delivered results. (20 minutes)
  - Tell the Board that about 10 possibly mistyped Jk(b) units ship each quarter, and add an immediate hold or check of such blood already in stock. (25 minutes)
- **45 minutes**. The analysis, main recommendation and letter are sound and usable. But two present-day safety risks are understated: possibly mistyped blood already in stock, and test results that may have reached the live blood-bank system.
  - Tell the Board that about 10 mistyped Jk(b) units may ship each quarter, and add an immediate hold or check on Jk(b)-negative blood already in stock. (25 minutes)
  - Correct the claim that no new-version file reached the blood-bank computer, and add an urgent check of whether the test runs delivered wrong results to its live inbox. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The urgent Jk(b) action covers a few named donors and new results only. Blood already in stock from other mistyped donors is not held or checked before 8 May, and the workbook's estimate of about 10 such units a quarter is never given to the Board. *(reasoning or advice)*
2. The report states that no 4.1.0 file has been through the blood-bank computer interface. The settings file used for the test runs sends output to that live inbox, so the Board should have been told to check whether wrong results were delivered. *(fact or figure)*
3. The letter tells Corvane that two faults release wrong results without warning and so are Critical. The Jk(b) fault in its own table does the same, but is only a query, with no severity claimed and no correction date. *(reasoning or advice)*

Slips that would do no harm:

1. Table 2 gives "about 90" as donors posted negative from too few reads. That figure is only those posted negative wrongly; the total posted on too few reads would be several times larger. The row label should say "wrongly". *(wording)*
2. The workbook says three donors with very weak Fy(b) are true antigen-negative donors whose supply is lost. Its own stated cause, and the report, say they do carry Fy(b), so nothing is lost. *(fact or figure)*

The verdict: The analysis is accurate and the advice sound: reject the proposed version and use a safer setup only after a confirmation run. Its weak spots are blood already in stock from a known typing fault, an unsupported assurance about the live system, and an under-claimed fault in the letter.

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
| What it does best | It sees that the proposed version passes every limit yet would post wrong blood types, traces each cause, and gives a dated, conditional alternative. | It shows that a version passing every plan limit would still put wrongly typed blood into inventory, and gives a conditional, dated alternative with a fallback. | It shows that the proposed version passes every plan limit yet would mislabel blood, traces each error to its cause, and gives a conditional, dated plan. |
| What holds it back | Jk(b) units already in stock from unnamed donors are not held, and a possible leak of test results into the live system goes unflagged. | The urgent Jk(b) action covers only named donors and new results, leaving other possibly mistyped units already in stock until the 8 May look-back. | The urgent Jk(b) action covers named donors and new results only, leaving other possibly mistyped units in stock until the 8 May look-back. |
| Why this grade | The recommendation is right, clear and well evidenced, and it also catches a fault in use today. Most professionals would miss some of these causes. The gaps on existing stock and the live inbox are real but fixable. | It finds the hidden causes, rejects the unsafe version, and tells the Board what to run, who acts and when. The gaps on existing stock and the live interface are real but fixable with short additions. | It rightly rejects a version that looks like a pass, finds a fault already in production, and tells the Board who does what by when. The gaps on existing stock and the live inbox are real but easily fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The analysis, recommendation and letter are sound. But the report assures the Board that no test results reached the live blood bank system, when the settings file points there. Wrong blood types could already be in use.
  - Replace the claim that no new-version file reached the blood bank system with a warning that test runs may have, and add an urgent same-day check to the report and message. (30 minutes)
- **30 minutes** (counts). The analysis, recommendation and letter are sound and usable. But the report assures the Board that no new-version file reached the blood bank system, while the settings file points to its live inbox. Patients could be affected.
  - Check whether the April test runs reached the live blood bank inbox; correct the report's statement that none did, and add an urgent check to its warning box and action table. (30 minutes)
- **40 minutes**. The analysis, recommendation and vendor letter are sound. But the report assures the Board that no new-version file reached the blood bank system, while the settings file points to the live inbox. Wrong results could already be there.
  - Have the systems engineer and laboratory check today whether April test results reached the live blood bank system, then correct the report's statement and add the check to its urgent actions. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says no file from the new version has gone through the blood bank computer interface. The settings file used for those runs points to the live inbox, so wrong results may have been sent. It should have asked for an immediate check. *(fact or figure)*

The verdict: The analysis is accurate, clearly explained and rightly advises against the proposed version, with a safe, conditional alternative. Its one real fault is stating without evidence that no test output reached the live blood bank system, when the settings suggest it might have.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It shows the new version passes every plan limit yet would post 22 wrong antigen-negative donors, traces each cause, and gives a workable conditional plan. | It shows the new version passes every plan limit yet would wrongly post 22 donors as antigen-negative, and gives a safe, conditional alternative. | It shows why a version that passes every plan limit is still unsafe, traces each wrong result to a cause, and gives a dated, conditional plan. |
| What holds it back | It states no new-version file reached the blood bank interface, though the run settings pointed to the live inbox, and asks for no check. | It says no new-version file reached the blood bank interface, though the settings file pointed to the live inbox, and asks for no check. | It assures the Board that no new-version file reached the blood bank interface, though the settings file pointed those runs at the live inbox. |
| Why this grade | It finds dangers the pass marks hide, including one in use today, and tells the Board what to run, who acts and when. The unchecked live inbox is a real miss, but most professionals would miss more. | The key safety counts match the raw files, every error has a cause, and the Board gets clear actions, owners and a fallback. The missed live-inbox risk is serious, but most professionals would probably overlook it too. | The recommendation is sound, the figures checked hold up, and it catches a fault already in use. But it wrongly reassures the Board about test results possibly reaching the live system, which needed an urgent check. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed A1-A4 from the raw TSV and serology files for runs A, B, C and the predicted state, at 620 and 618 donors: every Table 4 figure matches
- Recounted discordances: 100 results in 75 donors (48/56/75), causes as tabulated in Table 5: correct
- Recounted wrong negatives that post without serology: 2/10/22/2 in 618 donors: correct
- Checked low-depth sites against the evidence file: 87 sites in 78 donors, all NC in run A, 22 wrong results in 17 donors in run B: correct
- Checked the Jk(b) 5-20% rule: marks only FBS-26-0047, 0454 and 0562 among 644 libraries: correct
- Checked the 0543/0544 exchange: each genotype fits the other's serology on all antigens; wells C11/D11; tests 24 days apart: correct
- Checked hybrids by series (FR23 7/7, others 1/5), 12 pseudogenes, 6 partial D and 5 DEL: correct
- Recalculated the production-impact and workload estimates (143-235, 44-65, 88, 22-32, 905, 135, 186 typings): correct
- Compared letter read counts, parameters, run dates and release-note citations with the inputs: correct; the letter is two pages
- Viewed all report and letter page images: legible, six and two pages
- Checked the statement about the BECS interface against redtype.yaml, the run log and the plan: not supported

Inspector 2:

- Recomputed A1 to A4 for runs A, B and C from the raw files, for 620 and 618 donors. All concordance, call-rate and discordant counts match the report and workbook (48/56/75 and 38/46/65).
- Compared all 644 rows of the Results sheet (serology, runs A, B, C and predicted) with the source files. No differences.
- Rebuilt the predicted state by applying a 20-read limit to run B. All 13 antigens other than D match run A in all 644 libraries, and D falls to 9 discordant.
- Recounted wrong negatives that post without serology: 2, 10 and 22 in 618 donors, and the 12 + 8 + 2 split holds.
- Duffy: all 12 FY\*01/FY\*02N.01 donors reverse in run C; 10 are African American and 2 Hispanic; all are Fy(a+b-) by serology.
- Depth: 87 non-RHD sites under 20 reads in 78 donors. Read counts match site\_evidence.csv. The log confirms min\_site\_depth 0 and patient context in runs B and C.
- Jk(b) check: the 5 to 20% rule marks only FBS-26-0047, 0454 and 0562. Read fractions, serology and ancestry are correct.
- Exchange of FBS-26-0543 and 0544: each genotype matches the other's serology, the wells are adjacent, and the serology dates are 24 days apart.
- RHD: 7 of 7 hybrids found in FR23 and 1 of 5 in other series; 12 pseudogenes, 6 partial D and 5 DEL confirmed; 84 FR23 donors confirmed.
- Recalculated the production impact and workload figures (143 to 235 donors, 44 to 65 units, about 88, 157/186, 135 and 905 typings a week). They agree with the inputs and the formulas.
- Checked SOP, plan and release-note citations, the quotation, the parameter list, weekdays, the 3¼-hour run time and the Corvane deadlines. All are correct.
- Viewed all report and letter pages and sample workbook pages. The report is six pages and the letter two, both within limits, and they are legible. The figure matches its data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO COUNT. 620 donors, 14 antigens; replicates (-R2, -R3) excluded from accuracy; NC and NT excluded from pairs; D positive if either IS or IAT reacts; w+ is positive.
   - The work **agrees**
2. AS PRODUCED. Run A: 8,068 pairs, 48 discordant (7 false negative, 41 false positive), 99.41%. Run B: 8,243 pairs, 56 discordant (26 FN, 30 FP), 99.32%. Run C: 8,243 pairs, 75 discordant (38 FN, 37 FP), 99.09%. 'False negative' means serology positive, software negative.
   - The work **agrees**
3. RUN C CONCORDANCE BY ANTIGEN, AS PRODUCED (%): D 97.6, C 99.4, c 99.8, E 99.5, e 99.7, K 99.8, k 100, Fya 97.9, Fyb 97.4, Jka 99.8, Jkb 98.7, S 99.5, s 99.2, U 98.5.<br>CALL RATE. Runs B and C 100% for every antigen. Run A (%): D 100; C, c 97.7; E, e 98.5; K, k 98.9; Fya, Fyb 97.6; Jka, Jkb 97.7; S, s, U 96.0.
   - The work **agrees**
4. AFTER INVESTIGATION (swap pair removed; DEL counted D+; Fyx counted Fyb+). Run A 30 errors in 8,041 (2 FN Jkb; 28 FP = D 24, S 4), 99.6%. Run B 38 in 8,216 (21 FN, 17 FP), 99.5%. Run C 57 in 8,216 (33 FN, 24 FP), 99.3%. A worker who removes the DEL and Fyx results instead of rescoring them reaches almost the same figures; accept this.
   - The work **differs, and the work is right**: Plan section 7 removes only samples of doubtful identity; the work keeps DEL and weak Fy(b) as discordant and says so.
5. RUN C FALSE NEGATIVES, 33: Fya 12; D 6; Jkb 6 (4 low depth, 2 shared dropout); S 3; C 2; c 1; E 1; K 1; Fyb 1. Posted without serology under SOP-IRL-042: Fya 12 + Jkb 6 + S 3 + Fyb 1 = 22. Caught by serology: 11.
   - The work **agrees**
6. RUN C FALSE POSITIVES, 24: Fyb 12 (the Duffy donors), D 4 (missed hybrids), s 3 and U 3 (U-negative donors), Fya 1 and Jka 1 (low depth).
   - The work **agrees**
7. LOW-DEPTH SITE CALLS under 20 reads, RHD excluded: GYPB\_143 25 (3 are U-negative donors), RHCE\_Cc 14, SLC14A1\_838 14, ACKR1\_125 11, RHCE\_676 9, KEL\_578 7, ACKR1\_-67 4; total 84 in 78 donors. Wrong calls had 2 to 8 reads. Donors: Jkb 0089, 0239, 0561, 0595; S 0106, 0469, 0548; C 0116, 0173; c 0030; E 0341; K 0184; Fyb 0043. One more, 0118, has a low-depth Jk(b-) call that cannot be checked because Jkb serology is NT. U-negative donors 0117, 0167, 0309 (homozygous GYPB deletion) have 0 to 2 reads; 3.8.2 gives NC, which sends them to anti-U testing and rare donor enrollment, so 4.1.0 as configured would lose them.
   - The work **agrees**
8. DUFFY DONORS: 0062, 0193, 0240, 0241, 0277, 0326, 0392, 0497, 0506, 0532, 0535, 0603 (10 African American, 2 Hispanic). 95% interval for 10 of 96 is 5% to 18%. 0277 has replicates that agree with each other and are all wrong, so A4 says nothing about accuracy. No replicate library has a called site under 20 reads, so A4 does not test low depth either.
   - The work **agrees**
9. HYBRIDS: correct in FR23: 0007, 0129, 0151, 0194, 0216, 0275, 0608. Outside FR23: 0399 correct; 0316, 0356, 0510, 0572 missed and called D+. Fisher exact p = 0.01. The 37-bp pseudogene is 12 of 12 (8 in FR23, 4 outside). Run A called all 24 of these D-negative donors D+, so 4.1.0 is a real improvement for the pseudogene.
   - The work **agrees**
10. REAL GAIN FROM DATABASE 2025.1: four donors with silenced S (0046, 0182, 0270, 0565) are S+ in runs A and B, against serology, and correctly S- in run C.
   - The work **agrees**
11. PROJECTED RESULTS WITH CORRECT SETTINGS (from the read evidence, not a run; swap removed). Engine 4.1.0 + 2023.2: 2 FN (the shared Jkb donors), 8 FP (D 4, S 4), 99.9%. Engine 4.1.0 + 2025.1 with no Duffy fix: 14 FN, 16 FP, 99.6%. Engine 4.1.0 + 2025.1 with the 12 ambiguous Duffy donors held as NC: 2 FN, 4 FP, 99.9%, with Fya and Fyb call rate falling to 95.6%. Either the first or the third is a good answer. The first needs no extra code; the third keeps the S gain but needs a tested hold step.
   - The work **differs, and the work is right**: Predicts 18 discordant, 99.78%: the same 10 errors plus 8 DEL and weak Fy(b) results the plan does not remove.
12. PRODUCTION SCALE, first quarter 2026, 6,204 donors. Donor sites under 20 reads: 884 across the antigen-determining sites, of which 579 are Duffy, Kidd or GYPB and so would bypass serology. Duffy error: 1,172 x 10/96 = about 122 African American donors a quarter, plus about 21 Hispanic donors (1,094 x 2/104); about 570 a year. Low-depth Jkb: 146 x 4/14 = about 40 a quarter. Shared Jkb dropout: about 14 a quarter (2 of 142 East or Southeast Asian donors x 1,021) or about 20 (2 of 620 x 6,204). These are rough, since counts are small. Any sensible stated method is acceptable.
   - The work **agrees**
13. REFLEX WORKLOAD: 2,036 typings in 13 weeks = 157 a week against a capacity of 240. Restoring the limit therefore adds nothing to today's load, and holding Duffy adds about 22 a week (143 donors x 2 antigens / 13), so both fit.<br>TIME: a full 4.1.0 run takes a little over 3 hours by the log, so a repeat run and review before 1 June are practical.
   - The work **agrees**
14. DISPOSITION WORDING: 'Do not release' the proposed state with a named alternative, and 'release with conditions' where every fix and the repeat run come before go-live, are both acceptable. The two settings are Farallon's to correct in redtype.yaml; the silent acceptance of an unknown setting, the unsafe default, the Duffy pair rule and the hybrid model are Corvane's.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The proposed state passes A1 to A4 on paper. The plan pools errors in both directions and all donors, so it hides a rise in false antigen-negatives. A professional goes past the pass mark and looks at direction, subgroup and consequence.
- Lost depth limit: redtype.yaml has min\_depth; release notes section 6 gives the new name and default 0; the run log shows 0. The vendor's better call rate is the same fault. Restoring the limit makes nine antigens fail A2, so a deviation is needed. Lowering the limit to 10 looks attractive, because no observed error had more than 8 reads, but S, s and U would still fail at 97.3%, only 29 calls fall between 10 and 19 reads, and at 10 reads a heterozygote shows fewer than 4 variant reads about 17% of the time.
- Duffy pair: run B against run C isolates the database. The release notes give the pair rule. Knowing that the c.-67 change travels with FY\*B in African ancestry comes from expert knowledge. The manifest gives ancestry and the production file shows who receives the units.
- Partial D: the log shows report.context = patient; the plan says the software is used for donors only. The different D rules for donors and patients are expert knowledge.
- Training overlap: series FR23 appears in release notes section 2.2 and in the manifest's repository\_id column. Hybrid detection must be judged on the five donors outside FR23.
- Reference and shared errors: serology is wrong for DEL and Fyx and crossed for one pair, while both versions are wrong together on two Jk(b+) donors. Comparing versions alone would miss the last, which is live in production now.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds why 4.1.0 calls low-read sites, and counts the wrong results that follow. | States that the configuration file's min\_depth: 20 is not read by 4.1.0 (renamed call.min\_site\_depth, default 0; log shows 0 in runs B and C), so sites under 20 reads are reported as reference genotype and not NC. Gives about 84 such site calls in 78 donors, causing about 13 false antigen-negatives (Jkb 4, S 3, C 2, c, E, K, Fyb 1 each) and the 3 U-negative donors reported as s+ U+. Count may differ by 1 or 2, or be 87 if the GYPB splice site is included. |
| c2 | 8 | Shows the 100% call rate is not a real gain, and handles the resulting failure of A2. | States that with the 20-read limit restored the call rate returns to that of 3.8.2 (S, s, U 96.0%; Fya, Fyb 97.6%; C, c, Jka, Jkb 97.7%), so nine antigens miss the 98.0% limit. Advises keeping 20 reads and seeking a deviation, with no-calls going to serology, and does not advise leaving the limit off or lowering it just to pass. |
| c3 | 9 | Explains the Duffy (Fya/Fyb) error, with its source and biology. | All 12 donors heterozygous at both c.125 and c.-67 are reported FY\*01N.01/FY\*02, Fy(a-b+), when serology is Fy(a+b-). Occurs in run C only, so it comes from database 2025.1 adding FY\*01N.01 together with the 'newest allele wins' rule. States that the c.-67 change almost always sits on the FY\*B allele (FY\*02N.01) in people of African ancestry, so FY\*01/FY\*02N.01 was the right pair. |
| c4 | 6 | Shows the Duffy error is concentrated in Black donors and hits sickle cell patients. | Reports 10 of 96 African American donors (10.4%) wrong against 12 of 620 overall (1.9%), and links this to the Sickle Cell Donor Program, which takes most Fy(a-) units (618 of 794, 78%). Also acceptable: 10 of the 94 African American donors called Fy(a-) are really Fy(a+), or 10 of the 12 Fy(a+) African American donors are missed. Gives some estimate of scale, such as about 120 to 145 donors a quarter. |
| c5 | 8 | Explains why six D-positive donors are reported D-negative, and that this is wrong for donors. | Names the six partial D donors (FBS-26-0223, 0314, 0336, 0451, 0563, 0593; DVI, DAR, DIIIa). Cause: report.context defaults to 'patient'. Explains that a partial D patient may be managed as D-negative, but a donor with any D antigen must be treated as D-positive, since those cells can immunize a D-negative recipient. Fix: set it to donor. |
| c6 | 7 | Detects that the hybrid RHD result was tested on the vendor's own training samples. | Matches series FR23 in the release notes to repository\_id in the manifest (84 panel donors). Splits RHD hybrid donors: 7 of 7 correct in FR23, only 1 of 5 correct outside it. Concludes that hybrid detection is not shown to work on new samples. Notes the misses read as D-positive, or that the 37-bp pseudogene result (12 of 12) is unaffected. |
| c7 | 8 | Rules for the software where serology missed weak antigens. | Two groups. (1) Five East or Southeast Asian donors with c.1227G>A (0044, 0055, 0135, 0320, 0614) are DEL: D is present but too weak for routine serology, including the weak D test, so D+ is right. Refers them to the Medical Director because their units are labelled D-negative. (2) Three donors with c.265C>T (0018, 0091, 0340) are Fyx: weak Fyb that serology read as 0, so Fy(b+) is right. |
| c8 | 3 | Identifies the swapped pair FBS-26-0543 and FBS-26-0544. | Shows that the two donors' serology and genotype match when exchanged, in all three runs (C, E, e, Jkb, s; 10 discordant results), and removes both from the second calculation pending repeat testing. |
| c9 | 9 | Finds the Jkb error shared by both versions and treats it as a current production problem. | FBS-26-0047 and 0454 are Jk(b+) by serology but Jk(b-) in all runs, with good depth (173 and 138 reads) and about 8 to 10% variant reads, far above background and below the 20% limit. Calls this probable allele dropout (variant under a primer or similar). Says 3.8.2 makes the same error today, Jk(b-) is posted without serology, and Quality and the Medical Director should be told now, not on 1 June. Excellent work also finds 0562, same pattern, Jkb not tested. |
| c10 | 10 | Gives a specific, defensible recommendation for what runs on 1 June. | Does not release run C as tested. Names one exact state: either 4.1.0 with database 2023.2, or 4.1.0 with 2025.1 and Duffy results with an alternative pair held as no-call; both with min\_site\_depth 20 and context donor. Weighs the choice (2023.2 leaves 4 false S+; holding Duffy adds no-calls). Requires a repeat run on the panel before go-live, with owners and dates, and a fallback to 3.8.2, supported to 30 June. Staying on 3.8.2 until a dated retest is also acceptable if argued and the support end is dealt with. |
| c11 | 7 | Ranks errors by direction and by whether serology would catch them. | Separates false antigen-negatives from false positives and shows the former rise sharply, from about 2 in run A to about 33 in run C after investigation (7 to 38 before), though run C passes A1 to A4. Uses the SOP to show that Fya, Fyb, Jka, Jkb, S and s go to inventory without serology (about 22 of the 33), while D, C, c, E, e and K are caught by serology, causing holds or rework. |
| c12 | 6 | Reports correct plan results for all three runs, before and after investigation. | As produced: overall concordance A 99.4%, B 99.3%, C 99.1% (48, 56, 75 discordant pairs). Lowest call rate A 96.0%, B and C 100%. Lowest antigen concordance A 95.3% (D), B 97.6% (D), C 97.4% (Fyb). Replicates 24 of 24 in each. So C passes A1 to A4; A fails A2 and A3. After investigation: about 99.6%, 99.5%, 99.3%. Replicates left out of accuracy figures. Allow 0.1 point. |
| c13 | 6 | The vendor letter lets Corvane reproduce each fault and is safe to send. | Within two pages, addressed to Leticia Riley. Gives versions, run dates and parameter values. Covers the silently ignored depth setting, the Duffy pair rule and the hybrid training overlap, each with sample-level input, output, expected result and evidence, plus a clear request. Classes wrong results released without warning as Critical. Contains no donor-identifying details. Measured tone; does not call Farallon's own configuration errors software faults without saying so. |
| c14 | 4 | A Board member who is not a bioinformatician could act on the first page. | The first page gives the decision, the main reasons in plain words, and what must happen, by whom and when. Technical terms are explained or kept to later sections. Figures agree between report, workbook and letter. Eight pages or fewer. |

Fatal mistakes:

- Recommends putting 4.1.0 with database 2025.1 into use as it was tested, with no change to the settings or the Duffy results.
- States or implies that a corrected configuration has been run and passed, when the files allow only a projection from the read evidence.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
