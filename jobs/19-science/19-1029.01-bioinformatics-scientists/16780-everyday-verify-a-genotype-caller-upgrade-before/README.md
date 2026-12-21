# Verify a genotype caller upgrade before release

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16780

> **O\*NET task:** Test new and updated bioinformatics tools and software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare two versions of a genotype-calling program on a tomato reference plate, then report whether the new version meets the laboratory's acceptance criteria for production. |
|:---|:---|
| Employer (invented) | Haw River Seed Laboratories, Inc., Greensboro, NC |
| To hand over | Software verification report (Word) and supporting Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order CR-2026-0187**
>
> | | |
> |---|---|
> | Opened | Tuesday, September 8, 2026 |
> | Requested by | Ebony Rahman, Quality Systems Manager (erahman@hawriverseedlabs.com) |
> | Assigned to | Bioinformatics |
> | Due | Friday, September 18, 2026 |
> | Subject | Verification of AmpSeer 3.4.0 on the tomato panel |
>
> Please carry out the data analysis and reporting for Software Verification Plan SVP-2026-014. The plan compares AmpSeer 3.4.0 with 3.2.4, the version now in production, on our HRS-TOM96 tomato genotyping panel.
>
> The laboratory work is complete. Samuel Garrett's team sequenced reference plate RP26-03 on August 27, and both versions were run on the same FASTQ files the following day. The two VCF files are attached, and no further runs are required for this work order.
>
> Please return two files:
>
> 1. **SVR-2026-014.docx**: the Software Verification Report, completed on form FRM-BI-031. It must state which outcome applies under the decision rule in section 6 of the plan.
> 2. **SVR-2026-014_data.xlsx**: the supporting workbook described in section 7 of the plan.
>
> Gary Delgado will review the report, and Keisha Henderson will decide from it whether 3.4.0 goes into production. She will read section 1 first and may read little else, so that section should be complete in itself. The ISO/IEC 17025 assessor will also see both files in October.
>
> Kindly leave the names, signatures and dates in section 9 blank. They are completed in the document system.
>
> **Attachments**
>
> - SVP-2026-014_verification_plan.docx
> - FRM-BI-031_verification_report_form.docx
> - AmpSeer_3.4.0_release_notes.pdf
> - PM-TOM96_panel_manifest_issue4.xlsx
> - RM-TOM96-GT_reference_genotypes_issue3.xlsx
> - RP26-03_plate_layout.csv
> - RP26-03_ampseer-3.2.4.vcf
> - RP26-03_ampseer-3.4.0.vcf
>
> Ebony Rahman  
> Quality Systems Manager  
> Haw River Seed Laboratories, Inc., Greensboro, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AmpSeer\_3.4.0\_release\_notes.pdf](inputs/AmpSeer_3.4.0_release_notes.pdf) · PDF, 5 KB
- [FRM-BI-031\_verification\_report\_form.docx](inputs/FRM-BI-031_verification_report_form.docx) · Word document, 39 KB
- [PM-TOM96\_panel\_manifest\_issue4.xlsx](inputs/PM-TOM96_panel_manifest_issue4.xlsx) · Excel workbook, 23 KB
- [RM-TOM96-GT\_reference\_genotypes\_issue3.xlsx](inputs/RM-TOM96-GT_reference_genotypes_issue3.xlsx) · Excel workbook, 13 KB
- [RP26-03\_ampseer-3.2.4.vcf](inputs/RP26-03_ampseer-3.2.4.vcf) · VCF file, 159 KB
- [RP26-03\_ampseer-3.4.0.vcf](inputs/RP26-03_ampseer-3.4.0.vcf) · VCF file, 202 KB
- [RP26-03\_plate\_layout.csv](inputs/RP26-03_plate_layout.csv) · CSV table, 7 KB
- [SVP-2026-014\_verification\_plan.docx](inputs/SVP-2026-014_verification_plan.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SVR-2026-014.docx](output/SVR-2026-014.docx) · Word document, 127 KB
- [SVR-2026-014\_data.xlsx](output/SVR-2026-014_data.xlsx) · Excel workbook, 1.1 MB

SVR-2026-014.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SVR-2026-014.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SVR-2026-014.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've completed the verification report on form FRM-BI-031 and built the supporting workbook. **Outcome C applies: AmpSeer 3.4.0 at the supplier's default settings is not accepted, and 3.2.4 stays in production.**
>
> **Why 3.4.0 is not accepted**
> - **AC-4 is not met, and this decides the outcome.** HRT-10, the Sw-5b trait marker for tomato spotted wilt virus resistance, was called in 2 of 75 wells, against 75 of 75 with 3.2.4. Background marker HRB-019 was called in 18 of 75. Outcome B is ruled out because HRT-10 is Class T.
> - **The probable cause is the new primer-clipping default.** On our panel, a primer from a second amplicon lies over each of these two markers.
> - **AC-9 is not met.** Five indel markers, including Ty-1 and I-3, are written at new positions with the same alleles, so the LIMS would reject them. The report gives the corrected manifest entries. They must take effect together with the software change, not before.
> - **The other seven criteria are met.**
>
> **What needs your attention**
> 1. **3.2.4 has a weakness of its own.** It misses AC-3 and AC-4: at four background markers it missed or misread 54 of 116 known heterozygotes. This may affect hybrid purity results already reported under TM-GEN-012, so I proposed you as owner of that assessment.
> 2. **The proposed way forward is untested.** It is to repeat the plan with `--primer-clip amplicon`, which needs a revised plan. Supplier support for 3.2.x ends on 31 December 2026.
>
> **Please check before issue**
> - **Report date:** I left this blank as well as section 9. My computer's clock reads 11 December 2026, which does not fit the work order.
> - **Excluded well:** A09 is left out as a laboratory failure, with a 47.92% call rate under 3.2.4.
> - **Deviation:** both versions ran with 16 threads instead of the default of 1. I expect no effect on the genotypes.
> - **Assumptions:** I did not have the FASTQ files, run logs or panel file. I assumed that the panel file matches manifest issue 4, and I relied on the VCF headers and your work order that both runs used the same FASTQ files.
> - **Owners and severity:** the action owners are my proposals. The severity definitions are mine too, because the form gives none.
>
> Files are in output/:
> - SVR-2026-014.docx
> - SVR-2026-014_data.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 22 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The decision to reject the new version is right, and the main figures match the raw files. But the report does not say that a customer-reported trait was misread by both versions, including the one staying in use.
  - State in sections 6 and 8 that both versions misread customer-reported resistance marker HRT-12 in one well, add the three shared low-input errors including HRT-02, and raise the severity rating. (15 minutes)
  - Fill in the empty report date on page 1, or mark it as to be completed at approval. (1 minute)
- **22 minutes** (counts). The decision to reject the new version is right, well evidenced and clearly explained. But the report plays down wrong readings on markers reported to customers, which also affect the version staying in use.
  - Say that both versions misread disease-resistance marker HRT-12 in one well, add the three shared low-input errors, including HRT-02, and raise that issue's severity from Minor. (20 minutes)
  - Fill in the empty Report date box on page 1, or mark it as completed at sign-off. (2 minutes)
- **22 minutes**. The decision to reject the new version is right, well evidenced and clearly explained. But the report plays down a wrong result at a marker customers rely on, which the laboratory and the assessor need to see.
  - Name the disease-resistance marker HRT-12 that both versions misread, add the three shared errors in low-input wells, including trait marker HRT-02, and raise the issue's severity rating and follow-up action. (20 minutes)
  - Fill in the blank report date on page 1, or mark it as set on approval. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Both versions misread a customer-reported disease-resistance marker (HRT-12) in one well. The report says only "seven different markers", rates it Minor against its own severity scale, and omits three more shared errors in low-input wells, one at trait marker HRT-02. *(missing)*

Slips that would do no harm:

1. The Report date box on page 1 is blank with no explanation. The request asked for blanks only in the signature section, so this box should have been filled in or marked as pending. *(missing)*
2. The workbook says its other sheets count from the Genotypes sheet, but the counts for all 112 replicate pairs are typed in, so a reviewer cannot trace them by formula. The numbers themselves are correct. *(layout or craft)*

The verdict: The report reaches the right decision, not to accept the new version, with correct figures, well-evidenced causes and a clear first page. Its main weakness is underplaying errors both versions share, including one at a disease-resistance marker reported to customers.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It reaches the correct "not accepted" outcome, traces the lost resistance marker to an overlapping primer, and explains this in a one-page conclusion. | Reaches the correct "not accepted" decision and proves why: a second primer lies over a key disease-resistance marker, shown with depth and position evidence. | Reaches the correct "not accepted" decision, traces it to primers lying over two markers, and puts everything the director needs on page one. |
| What holds it back | It does not say that one error shared by both versions hits a customer-reported resistance marker, and it rates that issue only Minor. | It does not name a customer-reported resistance marker that both versions misread, rates it minor, and omits three similar errors in low-input wells. | It plays down errors shared by both versions, never saying in the report that a customer-reported resistance marker was misread in one well. |
| Why this grade | The decision is right, the figures hold up, and both failures are explained with evidence and workable fixes. It also flags weaknesses in the current version. The under-reported shared errors and blank date don't change the decision. | The decision, figures and causes are right, page one stands alone, and it flags a weakness in the production version. The under-reported shared errors and blank report date need a quick fix but change nothing in the decision. | The decision, figures and causes are right, and the workbook backs them up. It also flags a weakness in the current software. The under-reported shared errors do not change the decision and are listed in the workbook. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main results from the raw files and they match. The "not accepted" verdict follows the plan's rule, the first section stands alone, and the report date and signatures were left blank and explained.
- **Nothing** (counts). I recalculated the main results from the raw files and they match. The "not accepted" decision follows the plan's rule, causes are supported by evidence, the form is complete, and the first page stands alone.
- **Nothing**. I recalculated the test results from the raw files and they match the report. The "not accepted" decision follows the plan's rule, causes and next steps are explained, and only the dates and signatures are left blank.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report correctly rejects the new software version because it loses nearly all results for a key disease-resistance marker. It explains the likely cause and sets out clear next steps. The results recalculated from the raw files all matched, and no mistakes were found.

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
| What it does best | Reaches the correct outcome, then proves why the two markers fail by checking every marker against every primer and comparing read depth. | It reaches the correct rejection, traces it to primers lying over two markers, and backs every figure with a workbook of live formulas. | It reaches the right decision, traces both failures to specific software changes with evidence, and warns that the current version also misses known hybrids. |
| What holds it back | The report is dense in places, and the clipping cause and proposed fix remain untested, which it openly says. | The report is dense in places, and the proposed fix remains untested, though it says so openly. | The report is dense in places, and its recommended fix, though openly labelled untested, leaves the lab with a tight support deadline. |
| Why this grade | The decision is right and every figure traces to a live workbook. The one-page conclusion stands alone. It also flags a weakness in the current software and warns about the timing of the manifest change, which many professionals would miss. | The decision is right and the figures I recounted match the raw data. The first page stands alone for the director. It also warns of a weakness in the software now in use, which many professionals would miss. | The decision is correct and stands complete on page one. Figures trace to live formulas, causes are proven as far as the data allow, and it flags a risk in already reported results that many would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated AC-1 to AC-9 for both versions from the two VCFs, reference set, manifest and layout with my own code: every numerator, denominator and percentage in the report matches
- Applied the plan section 6 decision rule: HRT-10 (Class T) fails AC-4, so Outcome C is correct
- A09 exclusion: 46/96 = 47.92% under 3.2.4, the only standard well below 80%; correct
- Checked all 96 markers against all 212 primers: only HRT-10 (AMP-105 forward) and HRB-019 (AMP-098 forward) lie inside one, and the next nearest marker is 28 bases away; matches the report
- Depth ratios (about 2% at the two markers, 93.5% to 94.4% elsewhere) and median depths 148/3 and 223/5: reproduced
- AC-9: the same five indels mismatch, with correct positions and alleles. The same-allele sequences agree, and the other four indels cannot be shifted left
- Corrected 16/9, Regressed 0, Neither 0, No reference 0, Lost 131/39, Gained 43/29 and the marker breakdowns: reproduced
- 3.2.4 heterozygote table (54 of 116 missed or misread at four markers) and median allele fractions: reproduced
- Release-note evidence counts (58 of 59, 88 heterozygotes, 28 and 14 at depth 8 or 9, 8 GQ losses): reproduced
- Seven shared errors, with their wells and markers: confirmed
- Workbook: all 9,216 rows of the Genotypes sheet and all 112 replicate pairs match the source files; no formula errors; sampled formulas trace correctly
- SHA-256 values of all eight input files match the Contents sheet
- Program settings, dates, document issues and release-note statements checked against the inputs: correct
- Report form: all nine sections completed, section 9 left blank as asked, blank report date disclosed in the message; the report pages viewed and Figure 1 are legible and agree with the data

Inspector 2:

- Recalculated AC-1 to AC-9 from the two VCFs, plate layout, manifest and reference genotypes: every numerator, denominator and percentage in the report matches (for example AC-1 7054/7200, AC-3 1799/1806, AC-5 10406/10432 over 112 pairs, AC-8 0/6979, AC-9 91/96).
- Applied the section 6 decision rule: HRT-10 is Class T and fails AC-4 (2/75 called), so Outcome C is right. A09 at 46/96 is the only standard well to exclude.
- Checked all 96 markers against all 212 primers: only HRT-10 (AMP-105 forward) and HRB-019 (AMP-098 forward) lie inside one, and the next nearest marker is 28 bases away. Depth ratios (about 2% against 93.5 to 94.4%) and medians match.
- Applied both forms of the five mismatched indels to the manifest flanking sequence: the alleles are identical, the shifts are 10, 6, 8, 9 and 6 bases, the manifest uses the rightmost placement, and the other four indels cannot move.
- Recounted the version differences: Corrected 16 and 9, Regressed, Neither and No reference 0, Lost 131 and 39, Gained 43 and 29. The breakdown by marker, the 4 wrong calls among the 8 other losses and the 7 shared errors in named wells all match.
- Recounted the 3.2.4 heterozygote table (116 reference heterozygotes, 62 correct, 17 homozygous, 37 no call; 114 correct in 3.4.0) and the median allele fractions: all match.
- Recounted the release-note evidence (58 of 59, 88 heterozygotes outside the window, 28 genotypes at depth 8 or 9 with 14 new, AB consistent with AD): all match. All six output-changing items are covered.
- Compared all 9,216 rows of the Genotypes sheet with both VCFs: no mismatches in GT, AD, DP, translated genotype or called flag. A full recalculation of the workbook changed no value and gave no errors.
- Recomputed SHA-256 for all eight input files: all match the Contents sheet.
- Checked program settings, dates, document issues and supplier defaults against the VCF headers, plan and release notes: correct.
- Viewed all seven report pages: the form structure is kept, the tables and figure are readable and agree with the text, and section 9 is blank as asked. The blank report date is disclosed in the message.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every figure reproduces from the VCFs, reference and manifest; the decision rule is applied correctly and the form is complete apart from section 9, left blank as asked. Ready for review and signature.
- **GPT-6.1 Terra (OpenAI): nothing**. The report supports the stated decision and identifies the follow-up actions and limitations. The workbook provides the requested supporting results and traceability.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Exclusion: well A09 (RP26-03\_A09, HRF-218 replicate 4) has a 47.92% call rate under 3.2.4 (46/96), below 80%, so it is a laboratory failure excluded for both versions. This leaves 75 included standard wells and 7,200 genotypes.
   - The work **agrees**
2. Results for 3.4.0: AC-1 7054/7200 = 97.97% (met); AC-2 7015/7022 = 99.90% (met); AC-3 1799/1806 = 99.61% (met); AC-5 10406/10432 = 99.75% (met); AC-6 NTC calls H03 3, H06 2, H09 1, H12 3 (met); AC-7 call rate 1465/1536 = 95.38% and concordance 1462/1465 = 99.80% (met); AC-8 0/6979 = 0.00% (met). AC-4 and AC-9 are not met.
   - The work **agrees**
3. Results for 3.2.4: AC-1 7142/7200 = 99.19%; AC-2 7087/7110 = 99.68%; AC-3 1800/1823 = 98.74% (below limit); AC-4 not reached by HRB-024, HRB-059, HRB-064, HRB-078 (all Class B, all limits met there by 3.4.0); AC-5 10470/10522 = 99.51%; AC-6 NTC calls 0, 2, 1, 4; AC-7 1475/1536 = 96.03% and 1459/1475 = 98.92%.
   - The work **agrees**
4. AC-4 fails for exactly two markers under 3.4.0: HRT-10 (Sw-5b, Class T), 2/75 called = 2.67%, and HRB-019 (Class B), 18/75 = 24.00%. Both were 75/75 under 3.2.4. Median depth falls from 148 to 3 and from 223 to 5.
   - The work **agrees**
5. Cause of the AC-4 failures: each SNP lies inside the forward primer footprint of an overlap tile (HRT-10 at SL4.0ch09:67343499 in AMP-105, 67343489-67343512; HRB-019 at SL4.0ch03:41170293 in AMP-098, 41170279-41170303). The new default --primer-clip coordinate (AS-1207) removes those bases from the primary amplicon's reads too. No other marker lies in a primer footprint, including those at the other eight tiles. Remedy to test: --primer-clip amplicon, with a new run of the plan.
   - The work **agrees**
6. AC-9: five indels do not match the manifest because 3.4.0 left-aligns (AS-1190): HRB-005 57051748 T>TAT to 57051738 C>CAT; HRB-026 40473637 TT>T to 40473631 AT>A; HRT-05 (Ty-1) 30959466 T>TCT to 30959458 G>GCT; HRT-07 (I-3) 60901995 TATT>T to 60901986 GATT>G; HRB-061 45143000 GAG>G to 45142994 CAG>C. The flanking sequences show each pair describes the same alleles. The LIMS would reject them until the manifest is corrected. All required FORMAT fields are present.
   - The work **agrees**
7. Differences: included standard wells have 16 differing genotypes, all Corrected (HRB-024 7, HRB-078 6, HRB-064 3), with 131 Lost (HRT-10 73, HRB-019 57, HRT-06 1) and 43 Gained. Low-input wells have 9 differing, all Corrected, with 39 Lost (16 each at HRT-10 and HRB-019) and 29 Gained. There are no Regressed, Neither or No reference genotypes.
   - The work **agrees**
8. Outcome under the decision rule: C, Not accepted. A Class T marker (HRT-10) fails AC-4, which rules out outcome B even though only two markers fail. 3.2.4 stays in production; its support ends 31 December 2026, so the repeat run has a deadline.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
