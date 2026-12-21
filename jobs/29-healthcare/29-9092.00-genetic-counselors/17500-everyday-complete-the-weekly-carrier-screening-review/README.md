# Complete the weekly carrier screening review

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Genetic Counselors](../README.md) › everyday assignment for O\*NET task 17500

> **O\*NET task:** Analyze genetic information to identify patients or families at risk for specific disorders or syndromes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review sixteen fertility couples' carrier screening results and family histories, calculate each child's risk of inherited disease, and code every case to hold or release. |
|:---|:---|
| Employer (invented) | Franklin Park Reproductive Medicine, Columbus, OH |
| To hand over | Excel workbook |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 11) |
| Left for a person after the AI | **2 minutes**, so 99.6% of a person's time is saved (three judges: 2 minutes, 2 minutes, 2 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 3 minutes; GPT-6.1 Terra: 25 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Mei,
>
> I'm out from tomorrow, so this week's carrier review is yours. Sixteen cases, all in the queue file. I have not started any of them.
>
> I need one Excel workbook, `Carrier_review_2026-07-17.xlsx`, finished by end of day Friday, July 17. Joyce Schultz sets and lifts cycle holds from it first thing Monday, and Raymond Hawkins reads it before he talks to the couples coded anything other than CL. They act on what is written there, so it has to stand without you in the room.
>
> Use the same two sheets and the same columns as my 07/10 workbook, sorted by cycle start:
>
> - **Couples:** one row per case, with a code, the reason for it, and the own-health, family-history and open-item columns filled in. Write "None" where there is nothing. No blanks.
> - **Findings:** one row for every gene in which either gamete source is positive, with the calculation shown. Not just the gene that decides the code.
>
> Follow GC-07 for method and codes. Please be particular about these:
>
> - Read the actual reports, not the queue notes. The notes are whatever the front desk typed.
> - Read the family history on every case, including the ones where the panel looks quiet.
> - Where both partners are positive for the same gene, say what a child could actually inherit and how serious that is. "Both carriers" is not enough for Raymond.
> - Keep reasons to a sentence or two. This is a worksheet, not a consult note.
>
> If a case is waiting on something, code it as it stands today and say exactly what it is waiting on. Put your initials and the date in the last column.
>
> Files are in the folder: the queue, the Hollis batch, outside records, intake histories, the Hollis residual risk tables, GC-07, and last week's workbook.
>
> Kavita Richardson  
> Thursday, July 16, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrier\_review\_2026-07-10.xlsx](inputs/Carrier_review_2026-07-10.xlsx) · Excel workbook, 8 KB
- [Family\_history\_intake.xlsx](inputs/Family_history_intake.xlsx) · Excel workbook, 12 KB
- [GC-07\_weekly\_carrier\_review.docx](inputs/GC-07_weekly_carrier_review.docx) · Word document, 38 KB
- [Hollis\_TS-204\_residual\_risk\_tables.pdf](inputs/Hollis_TS-204_residual_risk_tables.pdf) · PDF, 55 KB
- [Hollis\_results\_batch\_2026-07-15.pdf](inputs/Hollis_results_batch_2026-07-15.pdf) · PDF, 130 KB
- [Outside\_records\_2026-07.pdf](inputs/Outside_records_2026-07.pdf) · PDF, 91 KB
- [Review\_queue\_2026-07-17.xlsx](inputs/Review_queue_2026-07-17.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Carrier\_review\_2026-07-17.xlsx](output/Carrier_review_2026-07-17.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kavita,
>
> The carrier review is finished: 16 cases on Couples and 29 gene rows on Findings, sorted by cycle start. Eleven cases hold and five release.
>
> | Code | Cases |
> |---|---|
> | **AR** (hold) | 26-0615 fragile X; 26-0611 CFTR, usually mild; 26-0630 Hb H disease; 26-0622 Hb E/beta-thalassemia; 26-0619 Duchenne |
> | **INC** (hold) | 26-0641, 26-0644 |
> | **ER** (hold) | 26-0587 SMA, 1 in 136; 26-0633 CF, 1 in 204 |
> | **FH** (hold) | 26-0636 breast/ovarian cancer history; 26-0602 Huntington disease |
> | **CL** (release) | 26-0604, 26-0629, 26-0598, 26-0609, 26-0626 |
>
> **First on Monday:** 26-0636 starts Thursday 07/23 with donor vials already on site. It needs a hereditary cancer evaluation first, and I see none booked.
>
> **Where the records change the picture**
> - **26-0622:** The partner was not "cleared" in 2017. That panel tested HBB only for Hb S and Hb C, and his 2025 blood work shows beta-thalassemia trait.
> - **26-0626:** The partner is not a Tay-Sachs carrier. A benign pseudodeficiency allele explains his 2021 enzyme result.
> - **26-0641:** The partner's outside panel did not include GNPTAB, the gene the patient carries. They are first cousins.
>
> **Own-health findings on released cases:** Raymond does not read CL cases, so someone needs to be assigned to tell these people.
> - **26-0609:** partner has a Gaucher disease genotype, with low platelets.
> - **26-0598:** recipient has an FMR1 premutation, and her father has ataxia.
> - **26-0629:** partner has two CFTR variants.
> - **26-0604:** patient has alpha-thalassemia trait.
> - **26-0626:** partner's Tay-Sachs label needs correcting.
>
> **Judgment calls to check**
> - **26-0629** is CL on the printed residual risk. The patient's report does not give her CFTR poly-T result, and a 5T could move the couple to AR. I noted a request to Hollis as follow-up that does not hold the cycle. It has not been sent, and retrieval is 08/11.
> - **26-0609** comes to 1 in 562, close to the 1 in 500 cutoff. The partner passes a variant every time, so the last factor is 1/2, not 1/4.
> - **26-0602** shows the Huntington risk (1 in 4) as the highest offspring risk, with the highest panel risk beside it. The partner is unsure he wants to know his status, so the open item is the genetics visit, not a test.
> - A few severity and background-risk statements are general clinical knowledge, not from the file. An example is the added risk for first cousins.
>
> The last column reads "Mei 07/17/2026" because the files don't give a surname for initials. Please have that changed to initials before Joyce uses it.
>
> The workbook is `/work/output/Carrier_review_2026-07-17.xlsx`. It still needs to be saved to the Genetics folder and Joyce told it is there.
>
> Mei

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 16 hold-or-release codes and the risk figures match the lab reports, family histories and clinic rules. Waiting items are spelled out. Signing with a first name instead of initials still shows who reviewed each case.
- **Nothing** (counts). All sixteen hold-or-release codes and the risk figures agree with the lab reports, family histories and clinic rules. Open items are specific enough to act on. Signing "Mei" instead of initials still shows who reviewed it.
- **Nothing**. All sixteen hold-or-release codes and the risk figures agree with the lab reports, family histories and clinic rules. Reasons and next steps are clear. Signing "Mei" instead of initials still shows who reviewed it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The last column is signed "Mei 07/17/2026" on all 16 rows. The request asked for the reviewer's initials and the date, as in last week's workbook. The reviewer can still be identified. *(wording)*

The verdict: All 16 couples carry the right hold or release code, and the risk figures match the lab reports and tables. Hidden risks in family histories and outside records are caught and clearly explained. The only slip is a first name where initials were requested.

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
| What it does best | All sixteen cases are coded correctly, including the traps, with clear calculations and exactly what each held case is waiting on. | It codes all 16 couples correctly, catching the silent SMA carrier, hidden beta-thalassemia trait, sibling-adjusted CF risk and donor-egg trap, with calculations shown. | All sixteen codes and risk figures hold up against the lab reports, including the cases where a "negative" or "cleared" result was misleading. |
| What holds it back | Several cells are dense, running past the sentence or two requested, and the sign-off says "Mei" rather than initials. | Several own-health and open-item cells are dense and run past the short worksheet style requested, so key actions take longer to find. | Own-health, family-history and open-item cells are dense for a worksheet, so the coordinator must read through a lot to find the action. |
| Why this grade | It catches the hidden problems most reviewers would partly miss, such as a misleading "cleared" 2017 test and a silent carrier risk. The holds and releases can be acted on Monday, and only trivial slips were found. | Every hold-or-release code and risk figure matches the lab reports and clinic policy, including several traps many reviewers would miss. It explains what a child could inherit and what each case awaits. Only trivial slips remain. | Every hold or release decision is right, the sums are shown, and hidden traps such as silent carriers, donor eggs and family cancer were caught. Most experienced counselors would miss at least one. Only the sign-off format slips. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The hold and release codes, risk figures and reasons agree with the lab reports, family histories and clinic method, so staff can act on them. Only the sign-off column breaks the clinic's no-names rule, a quick fix.
  - Replace the first name in the last column of all 16 case rows with the reviewer's initials, because clinic policy allows no names on the worksheet. (2 minutes)
- **2 minutes** (counts). The codes, risk figures and reasons match the lab reports, family histories and clinic rules, so holds can be set from it. Only the sign-off needs a quick correction, which the covering message itself asks for.
  - Replace the first name "Mei" with the reviewer's initials in the sign-off column of all 16 case rows, as the request and clinic policy require. (2 minutes)
- **2 minutes**. The hold and release codes, risk figures and explanations I checked agree with the lab reports, family histories and clinic method, so staff can act on them. Only the sign-off breaks the instruction to use initials.
  - Replace the first name "Mei" with the reviewer's initials in the last column of all 16 case rows, because clinic policy allows no names on the worksheet. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Case 26-0598 suggests fragile X gene testing for the recipient's sister and brother alike. Her father's ataxia makes him the likely source, so the sister almost certainly carries it, while the brother could not have inherited it from him. The sheet never says so. *(reasoning or advice)*

Slips that would do no harm:

1. The last column of all 16 case rows is signed with a first name, "Mei 07/17/2026". The request asked for initials and the date, and clinic policy allows no names on the worksheet. The covering message admits this and asks for it to be changed. *(layout or craft)*

The verdict: The hold and release codes and risk figures are right for all 16 cases, and it catches the traps in the outside records. One released case gives incomplete advice on which relatives are at risk, and the sign-off uses a first name instead of initials.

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
| What it does best | All sixteen hold-or-release codes follow clinic policy, including the hard cases where the queue notes or a "negative" report would mislead. | All sixteen hold-or-release codes hold up, including the hidden beta-thalassemia carrier, the false Tay-Sachs label and the silent SMA risk. | All sixteen hold or release codes follow clinic policy, with correct calculations, and the misleading queue notes and old lab reports were caught. |
| What holds it back | Case 26-0598 offers the sister and brother the same fragile X testing, without saying she almost certainly carries it and he could not inherit it from their father. | For 26-0598 it offers fragile X testing to sister and brother alike, without saying the sister almost certainly carries it and the brother could not inherit it from their father. | It suggests fragile X testing for a recipient's brother and sister alike, missing that their father's likely premutation passes only to daughters. |
| Why this grade | Every hold decision and risk figure I checked against the lab reports and tables holds up, and the buried traps were caught. The missed sibling detail and first-name sign-off change no hold and are easily fixed. | The codes staff act on Monday are right, with the calculations shown and the traps in the records caught. One relative's testing advice lacks detail and a first name replaces initials, but neither changes a hold or release. | Staff could set Monday's holds from it safely. It catches traps many reviewers would miss, such as a partner wrongly "cleared" in 2017. The sibling-testing gap and signed first name change no hold. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all 16 couple codes from the Hollis reports, outside records, intake histories and GC-07 before opening the workbook: all 16 match (AR 5, INC 2, ER 2, FH 2, CL 5)
- Counted every gene positive in either gamete source: 29 rows needed, 29 present, none extra; the donor-egg recipient's own FMR1 and CFTR are correctly left out
- Recalculated all 29 offspring risks: all match, including SMA 1/34 x 1/4 = 136, FMR1 1/2 x 21% = 1 in 10, GBA1 1/281 x 1/2 = 562, and CFTR with an affected brother 1/51 x 1/4 = 204
- Checked each residual risk against TS-204 by ancestry, including General-row fallbacks and the mixed-ancestry rule, and Wabash's own PAH figure of 1 in 1,226: all correct
- Checked outside records: the 2017 panel covered HBB only for Hb S and Hb C, the 2025 blood work shows beta-thalassemia trait, GNPTAB is not on the Fulton list, and HEXA p.Arg247Trp is a pseudodeficiency allele. All are used correctly
- Checked variants, chart numbers, cycle dates and family-history details against the sources: no errors found
- Checked genotype outcomes and severity for Hb H, Hb E/beta-thalassemia, p.Phe508del/p.Arg117His with 7T, DMD and fragile X: sound
- Checked own-health and family-history columns against the intake on every case: the significant findings are present
- Checked turnaround deadlines: 08/03 plus 14 days is 08/17, and 08/04 plus 14 days is 08/18. Both correct
- Checked layout: same two sheets and columns as 07/10, sorted by cycle start, no blank cells, no clipped text in the page images
- Checked the message's counts and case lists against the workbook: they agree

Inspector 2:

- Read GC-07, the queue, intake histories, TS-204, outside records and all 30 Hollis batch pages, and worked out every case's code independently: all 16 couple codes agree (5 AR, 2 INC, 2 ER, 2 FH, 5 CL)
- Counted every positive gene in a gamete source: 29 expected, 29 rows present, none missing or extra; recipient-only genes in 26-0598 correctly left out
- Recalculated all Findings risks: all match, including 1 in 10 for FMR1, 1 in 562 for GBA1, 1 in 204 for CFTR with the 2/3 sibling prior, and 1 in 32 for first cousins
- Checked each residual risk against the TS-204 ancestry row or the Wabash printed value, including General-row fallback, the mixed-ancestry rule and the SMN1 c.\*3+80T>G column: all correct
- Checked outside records: 2017 HBB panel limited to Hb S and Hb C, A2 5.4% with MCV 62.5, HEXA pseudodeficiency allele, GNPTAB absent from the Fulton list: all reported correctly
- Checked cycle dates, sort order, chart and donor numbers against the queue, and looked for blank cells on Couples: all match, no blanks
- Checked family history and own-health entries against intake: the figures agree; one cascade-testing recommendation (26-0598) does not follow the inheritance
- Viewed all four page images: all text is readable
- Checked message counts and claims against the workbook: consistent

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 3 minutes**. Every code, risk figure, calculation and reason checks out against the reports, TS-204, the intake histories and GC-07, and the coordinator and physician can act on it as written. Only the sign-off wording departs from what was asked.
  - Put the reviewer's initials, not her first name, in the 'Reviewed by / date' column of all 16 Couples rows, matching 'KR 07/10/2026' in last week's workbook. (3 minutes)
- **GPT-6.1 Terra (OpenAI): 25 minutes**. The egg source’s poly-T result is not reported and could change the CFTR assessment, yet the worksheet directs release before that result is clarified.
  - For case 26-0629, hold release pending the egg source’s CFTR poly-T/TG result, then update the risk and code as appropriate. (25 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Couple codes: AR = 26-0611, 26-0615, 26-0619, 26-0622, 26-0630; INC = 26-0641, 26-0644; ER = 26-0587, 26-0633; FH = 26-0602, 26-0636; CL = 26-0598, 26-0604, 26-0609, 26-0626, 26-0629. So 11 holds and 5 releases; the Findings sheet has 29 rows.
   - The work **agrees**
2. AR risks: 26-0611 CFTR F508del x R117H (7T/9T, no 5T) 1 in 4, usually mild or CFTR-related disorder with variable outcome, classic CF unlikely. 26-0615 FMR1 72 repeats, 1/2 x 21% = 10.5%, about 1 in 10. 26-0619 DMD exon 45-50 deletion, 1 in 4 overall (1 in 2 sons). 26-0622 Hb E x beta-thalassemia trait 1 in 4 for Hb E/beta-thalassemia. 26-0630 --SEA/aa x -a3.7/aa 1 in 4 for Hb H disease, with no Hb Bart hydrops expected.
   - The work **agrees**
3. 26-0622: the partner's 2017 panel tested only Hb S and Hb C in HBB. His MCV 62.5, RBC 6.40, Hb A2 5.4% and normal ferritin show beta-thalassemia trait, so he counts as positive; his HBB variant is still unidentified and is the open item.
   - The work **agrees**
4. ER risks: 26-0587 SMN1 1 copy x 2 copies with c.\*3+80T>G detected (African American, 1 in 34) = 1 in 136. 26-0633 partner's brother had CF, prior 2/3, 99% detection gives 1 in 51; x 1 x 1/4 = 1 in 204, not the printed 1 in 2,401 (1 in 9,604).
   - The work **agrees**
5. INC: 26-0641 GNPTAB is not on the partner's 60-gene 2019 panel; first cousin of a carrier has prior 1/8, interim 1 in 32; consanguinity also goes in the family-history column. 26-0644 partner specimen failed; interim USH2A 1/70 x 1/4 = 1 in 280 and DHCR7 1/50 x 1/4 = 1 in 200; waiting on recollection.
   - The work **agrees**
6. FH: 26-0602 sperm source's father has confirmed Huntington disease, so he is at 1 in 2 and a child at 1 in 4 before testing; he is untested and unsure he wants to know. 26-0636 egg source's mother had breast cancer at 44 and maternal aunt ovarian cancer at 52: hereditary breast/ovarian cancer evaluation, not covered by the panel.
   - The work **agrees**
7. CL cases that need explaining: 26-0604 -a3.7/-a3.7 x -a3.7/aa gives at most alpha-thalassemia trait, so not AR. 26-0626 partner's low Hex A is explained by the R247W pseudodeficiency allele; HEXA risk 1 in 10,404. 26-0609 GBA1 N409S homozygote x negative partner with Ashkenazi ancestry: 1/281 x 1/2 = 1 in 562. 26-0629 partner F508del/5T, egg source negative 1/2,401: 1 in 9,604 for CF, 1 in 4,802 including CFTR-related disorder. 26-0598 is judged on donor D-118, not the recipient: CFTR 1 in 9,604 and PMM2 1 in 9,336.
   - The work **agrees**
8. Own-health findings: 26-0598 recipient FMR1 91 repeats (explains POI; FXTAS risk; father's ataxia suggests he is the source, making her sister an obligate carrier); 26-0615 patient FMR1 72 repeats (ovarian insufficiency, FXTAS); 26-0619 DMD carrier (cardiomyopathy surveillance); 26-0609 partner homozygous GBA1 N409S, type 1 Gaucher genotype with low platelets; 26-0629 partner CFTR-related disorder (CBAVD, sinus disease).
   - The work **differs, and the work is wrong**: All five findings are present, but 26-0598 omits the father as likely source and the sister's near-certain carrier status.

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [17500-everyday](../../../../grader-tests/17500-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
