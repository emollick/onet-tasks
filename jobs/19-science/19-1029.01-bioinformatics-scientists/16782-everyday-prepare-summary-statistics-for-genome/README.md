# Prepare summary statistics for genome release R7

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16782

> **O\*NET task:** Prepare summary statistics of information regarding human genomes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Produce the seven-table summary statistics workbook and sample disposition file for a cardiomyopathy registry's latest whole-genome data release. |
|:---|:---|
| Employer (invented) | Cumberland Inherited Cardiomyopathy Registry, Nashville, TN |
| To hand over | Excel workbook of release statistics and a sample disposition CSV |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CUMBERLAND INHERITED CARDIOMYOPATHY REGISTRY**  
> Nashville, Tennessee
>
> **MEMORANDUM**
>
> **To:** Keoni Howard, Bioinformatics Scientist  
> **From:** Svetlana Lindqvist, Scientific Director  
> **Cc:** Jonathan Mendoza, Data Operations; Marilyn Brown, Registry Coordinator  
> **Date:** March 9, 2026  
> **Re:** Summary statistics for Genome Release R7
>
> Please prepare the summary statistics for Genome Release R7 (data freeze February 27, 2026). The Data Access Committee, chaired by Dr. Janice Rose, meets on March 19, and the workbook will be posted for applicant investigators after that meeting. I would be grateful to have it by Friday, March 13.
>
> Kindly provide two files:
>
> 1. **CICR_R7_summary_statistics.xlsx.** This is the complete workbook, with the Notes sheet and Tables 1 through 7, in the same layout as the issued R6 workbook. Investigators will read it without further explanation from us, so the Notes sheet should be written for R7 and not carried forward.
> 2. **CICR_R7_sample_disposition.csv.** This is for internal use. Mr. Mendoza will file it with the release records.
>
> Definitions, thresholds and the order of exclusions are set out in CICR-SOP-014, revision 3. Please follow it as written. The R6 workbook stands as issued and should not be restated.
>
> The following are enclosed:
>
> - CICR-SOP-014_release_statistics_rev3.docx
> - CICR_R6_summary_statistics.xlsx
> - CICR_R7_registry_export.xlsx (samples, curated findings and codes, from Ms. Brown)
> - CICR_R7_alignment_qc.tsv
> - CICR_R7_kinship.kin0
> - CICR_R7_release.bcftools_stats.txt
> - CICR_R7_vep_counts.tsv
> - CICR_R7_unrelated_sfs.tsv
>
> The pipeline outputs are final. Mr. Mendoza closed the R7 callset on March 4.
>
> Thank you for your attention to this.
>
> Svetlana Lindqvist  
> slindqvist@cumberlandicr.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CICR-SOP-014\_release\_statistics\_rev3.docx](inputs/CICR-SOP-014_release_statistics_rev3.docx) · Word document, 40 KB
- [CICR\_R6\_summary\_statistics.xlsx](inputs/CICR_R6_summary_statistics.xlsx) · Excel workbook, 20 KB
- [CICR\_R7\_alignment\_qc.tsv](inputs/CICR_R7_alignment_qc.tsv) · table, 20 KB
- [CICR\_R7\_kinship.kin0](inputs/CICR_R7_kinship.kin0) · KIN0 file, 5 KB
- [CICR\_R7\_registry\_export.xlsx](inputs/CICR_R7_registry_export.xlsx) · Excel workbook, 26 KB
- [CICR\_R7\_release.bcftools\_stats.txt](inputs/CICR_R7_release.bcftools_stats.txt) · text, 31 KB
- [CICR\_R7\_unrelated\_sfs.tsv](inputs/CICR_R7_unrelated_sfs.tsv) · table, 9 KB
- [CICR\_R7\_vep\_counts.tsv](inputs/CICR_R7_vep_counts.tsv) · table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CICR\_R7\_sample\_disposition.csv](output/CICR_R7_sample_disposition.csv) · CSV table, 9 KB
- [CICR\_R7\_summary\_statistics.xlsx](output/CICR_R7_summary_statistics.xlsx) · Excel workbook, 23 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dr. Lindqvist,
>
> The R7 workbook (Notes and Tables 1 to 7) and the sample disposition file are ready. They follow CICR-SOP-014 rev 3 and the R6 layout.
>
> | | R6 | R7 |
> |---|---|---|
> | Samples sequenced | 181 | 218 |
> | Genomes released | 172 | 201 |
> | Families represented | 120 | 140 |
> | Unrelated set | 125 | 145 |
> | Probands with a P/LP variant | 47 of 120 (39.2%) | 52 of 138 (37.7%) |
>
> My released genomes match the sample lists in Mr. Mendoza's callset files exactly, and my unrelated set matches his count. As a check, I ran the same method on the R6 samples. It reproduced the issued R6 figures in Tables 1, 2, 3, 6 and 7. Tables 4 and 5 could not be checked this way, because the R6 callset files were not enclosed.
>
> **What changed, as explained on the Notes sheet**
> - **Ancestry columns:** AMR now has 12 unrelated participants and its own columns. "Other" is now EAS and SAS only, so it is not comparable with "Other" in R6.
> - **Withdrawals:** Two participants whose genomes were in R6 (CICR-1061 and CICR-1144) have since withdrawn consent. They are out of R7.
> - **Reclassification:** MYBPC3 p.Gly507Arg moved from likely pathogenic to uncertain significance in January. That proband now counts under VUS only. R6 is not restated.
> - **Relatives in different families:** The probands of F031 and F130 (CICR-1042 and CICR-1184) are second-degree relatives. Both are released, but only CICR-1184 is in the unrelated set, because it has the higher coverage.
>
> **Please confirm before posting**
> 1. **Are the B08 libraries PCR-free, 2 x 150 bp?** I carried this wording over from R6, and nothing enclosed states it for B08. I also described B08 as following a flow cell change, based only on the notes for its two repeat samples. Mr. Mendoza can settle both.
> 2. **May the four clinics be named?** R6 sent readers to the registry export for site codes, which applicants cannot open, so I spelled them out on the Notes sheet. Delete that line if you would rather not name them, and amend the Table 2 footnote that points to it.
>
> **For follow-up; no table is affected today**
> - **Sex discordance:** CICR-1185 (reported male, XX) and CICR-1207 (reported female, XY) are both in B08 and excluded. The opposite mismatches could mean the two were swapped with each other, though they come from different sites (PRH and SRC).
> - **Registry entry:** Finding FND-0263 (GLA, CICR-1137) is recorded as heterozygous in an XY participant. It should probably read hemizygous; Ms. Brown may wish to correct it.
> - **R6 data already shared:** You may wish to consider whether investigators holding R6 data need to be told about the two withdrawals.
>
> The disposition file contains participant IDs and is for internal use only. The workbook contains none.
>
> Files are in output/:
> - CICR_R7_summary_statistics.xlsx
> - CICR_R7_sample_disposition.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Nearly all the main figures were recalculated from the source files and matched, and the exclusion rules were followed. The two gaps in the Notes are small wording points that change no number and no reader's decision.
- **Nothing** (counts). I recalculated the exclusions, unrelated set and main table figures from the source files, and they matched. The notes are clear and written for this release. The two gaps in wording change no figure and no decision.
- **Nothing**. I recalculated most of the figures, including exclusions, unrelated set, gene counts and variants per genome, and they match the source files. The notes explain nearly every change. The two wording gaps alter no number and would not mislead applicants.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Notes say two people withdrew but not that one was a family's lead patient carrying an MYH7 variant, now represented by an unaffected sibling. The fall in MYH7 cases from 8 to 7 since the last release is left unexplained. *(missing)*
2. The Notes describe a patient related to a newcomer as "enrolled in R6". The registry shows that patient first appeared in release R2 and was simply still included in R6. *(wording)*

The verdict: The tables and the sample file match the source data throughout and follow the registry's written procedure, and the notes are clear and specific to this release. Only two small gaps in the notes remain, and neither affects any figure.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every table follows the written procedure correctly, including hard cases such as cross-family relatives, a reclassified variant and the new ancestry column. | Every table follows the written procedure correctly, including the hidden cross-family relatives, the reclassified variant, the new ancestry column and the XXY participant. | The tables follow the written procedure exactly, and the Notes explain every trap in the data that could mislead an outside investigator. |
| What holds it back | The Notes do not explain why MYH7 cases fell from 8 to 7, and they misdescribe when one related patient enrolled. | The Notes leave the fall in MYH7 cases from 8 to 7 unexplained and loosely say when one related patient enrolled. | The Notes leave the fall in MYH7 cases from 8 to 7 unexplained and misstate when one related patient enrolled. |
| Why this grade | The figures hold up, the layout matches the previous release, and the Notes are freshly written and warn readers about real pitfalls. Most professionals would miss at least one trap here; the remaining slips are minor wording gaps. | Close testing found no mistake that matters, although the data held several traps. The Notes are freshly written and warn readers about the comparisons that would mislead them. The two slips are small wording gaps. | All seven tables and the disposition file are complete, with no error that matters. It handles withdrawals, cross-family kinship, a reclassified variant and new ancestry columns correctly, where many professionals would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The exclusions, unrelated set and gene counts matched when I recalculated them from the source files. The notes explain the new release clearly. The one wording slip, about when an earlier patient joined, changes no figure or decision.
- **Nothing** (counts). I recalculated most of the tables from the source files, including exclusions, the unrelated set and gene counts, and they all matched. The notes are clear. The one loose phrase about an earlier patient misleads nobody and changes no figure.
- **Nothing**. Both requested files are complete, follow the registry's written procedure and last release's layout, and explain the changes clearly. The one confirmed fault is loose wording about when an earlier patient joined; no figure or conclusion changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Notes sheet says the new patient is related to one "enrolled in R6". That earlier patient first appeared in release R2 and was only carried forward into R6. It should say "already in R6". No count or table changes. *(wording)*

The verdict: All seven tables and the sample file match a full recalculation from the source data, and the notes explain clearly what changed since the last release. The only fault is a loose phrase about when one earlier patient joined, which affects no figure.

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
| What it does best | Every exclusion, cross-family relative, reclassification and new ancestry column is handled correctly under the SOP and explained plainly to outside readers. | It applies every procedure rule correctly, including the hidden cross-family relatives, the reclassified variant, the new ancestry column and the XXY participant. | It applies every exclusion, relatedness and ancestry rule correctly, and its rewritten Notes explain what changed since the last release. |
| What holds it back | The Notes sheet is dense, and it states a few unconfirmed B08 library details as fact, flagged only in the message. | The Notes sheet is dense, and it states a few unconfirmed batch B08 details as fact, though the message flags them for checking. | The Notes sheet is dense, and it carries a few unconfirmed statements about the newest batch that must be settled before posting. |
| Why this grade | My recount matched its exclusions, unrelated set and gene counts exactly. It avoids the traps most people would hit, rewrites the notes for this release, and tells the director what to confirm before posting. | All seven tables held up under close testing, and the notes tell outside readers what changed and what to be careful about. Most professionals would miss at least one of the traps or write thinner notes. | My recount matched its released genomes, unrelated set and gene counts. It caught the hidden traps, such as related patients in different families and a reclassified variant, and flagged open questions. Its one known slip is trivial wording. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the SOP section 3 exclusions from the registry and QC files: 4 consent, 4 coverage, 3 contamination, 2 sex discordance, 4 replicate, 201 released, 140 families. All match Table 1.
- Rebuilt the unrelated set by linking pairs at kinship 0.0884 or more and applying the section 4 choice order: 145 participants (EUR 83, AFR 40, AMR 12, SAS 6, EAS 4). It matches.
- Compared the disposition CSV with my own for all 218 rows: status, reason, unrelated flag, participant and family IDs, and sample order. No differences.
- Checked that the released samples equal the sample lists in the bcftools and VEP files, and that the unrelated count equals the SFS header (145). They agree.
- Recalculated 826 cells across Tables 2 to 7, including quartiles, n-1 SDs, per-genome ratios, AF bins, Wilson intervals and X-linked AN for GLA with the XXY participant left out. No differences.
- Checked the R6 column of Table 1 against the issued R6 workbook. It matches.
- Reran the exclusion and unrelated-set rules on the R6 samples at the R6 freeze: 172 released, 120 families, 125 unrelated. The message's claim holds for these counts.
- Checked the Notes figures: B08 counts (37, 35 new, 31 released), four third-degree pairs, saliva mapping, B08 insert size and duplicates, AC = AN sites, the p.Gly507Arg reclassification, and genes and variants new to Tables 6 and 7. All correct.
- Checked the AMR column rule and the Other (EAS, SAS) heading in Tables 2, 4 and 7. They follow SOP section 5.
- Compared sheet order, headings, column widths and number formats with R6. They are consistent, and no IDs appear in the workbook.
- Looked at all eight page images. Nothing is cut off, overlapping or unreadable.
- Checked the message's figures and flagged items (withdrawals, CICR-1042/1184, the sex-discordant pair, FND-0263). They agree with the inputs.

Inspector 2:

- Rebuilt the exclusions from the registry export and QC file in SOP order: 4 consent, 4 coverage, 3 contamination, 2 sex discordance, 4 replicates, 201 released. All match Table 1.
- Compared all 218 rows of the disposition CSV with my own run: status, reason, family and unrelated flag all agree, and the rows are in sample ID order.
- Rebuilt the unrelated set by chaining kinship links of 0.0884 or more: 145 participants, the same members. Four third-degree pairs remain, three within a family and one across families, as the Notes say.
- Recalculated every count, percentage and quartile in Table 2: no differences.
- Recalculated Table 3 parts A and B, including SD with n - 1: no differences.
- Recalculated Table 4 from the PSC lines and VEP counts (ratios per genome, QUARTILE.INC): no differences.
- Recalculated Table 5 from the bcftools summary lines and the site frequency file, including bin edges and Ti/Tv: no differences.
- Recalculated Table 6 by gene and diagnosis, with any P/LP, two or more, VUS only and none: all match (52 of 138).
- Recalculated Table 7 AC, AN, Wilson intervals, homozygotes and the GLA X-linked AN with XXY left out: all match.
- Ran the same method on the R6 samples: the Tables 1, 2, 3 and 6 figures I compared reproduced the issued R6 workbook, as the message claims (FREEMIX matches at the displayed precision).
- Checked the Notes sheet claims on batch B08, saliva, withdrawals, reclassification and new genes against the data: all hold except one wording slip.
- Checked number formats, sheet order and headings against R6, looked for participant IDs in the workbook (none), and viewed the page images of the Notes sheet and Tables 2, 4 and 7: no problems.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Table 1 (R6 / R7 / change): sequenced 181 / 218 / +37; consent withdrawn 2 / 4 / +2; coverage 3 / 4 / +1; contamination 2 / 3 / +1; sex discordance 0 / 2 / +2; replicate 2 / 4 / +2; released 172 / 201 / +29; families 120 / 140 / +20; unrelated 125 / 145 / +20. Exclusions applied in SOP order; CICR-1022-01 is both withdrawn and contaminated and counts as withdrawn; CICR-1001 (confirmed 47,XXY) is released. 201 and 145 agree with the bcftools and SFS file headers.
   - The work **agrees**
2. Ancestry columns: unrelated set is EUR 83, AFR 40, AMR 12, SAS 6, EAS 4, so AMR now has its own column and Other is EAS + SAS (n = 10). Released: EUR 115, AFR 57, AMR 17, Other 12.
   - The work **agrees**
3. Table 3, released genomes: mean autosomal coverage 36.8x, SD 3.0, median 36.4, range 30.5 to 46.9. Batch B08 has 32 released genomes, mean 38.6x; B04 has the highest duplicates (10.2%) and shortest inserts (407 bp).
   - The work **agrees**
4. Table 4, unrelated medians: SNVs per genome 3,604,507 overall, EUR 3,585,726, AFR 4,136,322, AMR 3,674,477, Other 3,649,697; het:hom 1.54 overall, EUR 1.53, AFR 1.95, AMR 1.55, Other 1.48; Ti/Tv 2.06 in all groups.
   - The work **agrees**
5. Table 5: released callset 23,812,130 records (19,617,170 SNVs, 4,194,960 indels), Ti/Tv 2.08, singletons 4,952,858 SNVs and 666,450 indels (23.6% of records). Unrelated set: 17,615,077 SNVs, of which AC=1 4,755,387 (27.0%), AC=2 1,697,594 (9.6%), AC>=3 and AF&lt;5% 4,338,225 (24.6%), AF 5 to &lt;50% 5,026,633 (28.5%), AF>=50% 1,797,238 (10.2%).
   - The work **agrees**
6. Table 6: 138 unrelated probands (HCM 73, DCM 53, ARVC 9, LVNC/RCM 3); 52 have any P/LP variant, yield 37.7% (HCM 30 = 41.1%, DCM 16 = 30.2%, ARVC 5 = 55.6%, LVNC 1 = 33.3%). Top genes MYBPC3 11, TTN 10, MYH7 7, TTR 6. One proband has two P/LP variants; 7 are VUS only (CICR-1007 MYBPC3 c.1519G>A moved from LP to VUS on 2026-01-22); 79 have no reported variant.
   - The work **agrees**
7. Table 7: nine variants qualify (TTN excluded). TTR p.Val142Ile AC 7 / AN 290 = 2.41% (Wilson 1.17 to 4.90%), one homozygote, all in AFR: 7/80 = 8.75%. MYBPC3 p.Arg502Trp AC 7/290, all EUR (7/166 = 4.22%). GLA p.Asn215Ser AC 2 / AN 207 (63 XX x 2 + 81 XY, the XXY participant left out) = 0.97%.
   - The work **agrees**
8. Notes for R7 should cover: AMR now reported separately; two released participants withdrew since R6 (one a proband whose sibling now stands in the unrelated set); MYBPC3 reclassification; two replicates and new batch B08 (longer inserts, fewer duplicates); frequencies come from a disease cohort.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
