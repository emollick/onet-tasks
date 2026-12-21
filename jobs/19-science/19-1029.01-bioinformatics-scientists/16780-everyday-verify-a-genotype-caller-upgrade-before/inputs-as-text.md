# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AmpSeer\_3.4.0\_release\_notes.pdf

[Open the file](inputs/AmpSeer_3.4.0_release_notes.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
AS-RN-340   AmpSeer 3.4.0 Release Notes
Page 1
AmpSeer 3.4.0 Release Notes
Brightmoor Informatics  |  Released 6 July 2026  |  Document AS-RN-340
These notes cover all changes between 3.2.4 and 3.4.0, including those first released in 3.3.0 (limited
availability). Panel files built for 3.x need no conversion.
Changes to genotype calling
AS-1182  Heterozygote model. Versions up to 3.2.x called genotypes from fixed windows on the alternate
allele fraction: below 0.20 homozygous reference, 0.25 to 0.75 heterozygous, above 0.80 homozygous
alternate, no call in between. 3.4.0 replaces the windows with a beta-binomial likelihood whose expected
heterozygote fraction is estimated for each marker from the run. Markers that amplify one allele preferentially
should show fewer missed heterozygotes and fewer no-calls. Genotypes with GQ below 20 are set to no call.
AS-1207  Primer clipping. Primer bases are now clipped by genome position. Any read base aligned inside a
primer footprint listed in the panel file is removed before counting. In 3.2.x, only the primers of the amplicon to
which a read was assigned were clipped. The new method is faster and does not depend on amplicon
assignment. It is controlled by --primer-clip, with values coordinate (default) and amplicon (3.2.x
behaviour).
AS-1214  Minimum depth. The default for --min-depth is lowered from 10 to 8 reads.
AS-1215  Minimum base quality. The default for --min-baseq is raised from 20 to 25. Reported depths will
be slightly lower than before on the same data.
Changes to output
AS-1190  Indel normalization. Insertions and deletions are written left-aligned and parsimonious, as is usual
for VCF. 3.2.x wrote the representation found in the panel file. POS, REF and ALT may therefore differ from
earlier output for indels in repeated sequence. SNP records are unchanged.
AS-1221  New FORMAT field. AB, the alternate allele fraction, is added after GQ.
Performance and maintenance
AS-1198  Read alignment is multi-threaded per sample; typical 96-well runs complete in about 60% of the
previous time.
AS-1203  Python 3.8 support removed.
AS-1226  ampseer call now exits with code 2 when the FASTQ directory is empty (previously 0).
Defaults at a glance
Option
3.2.4
3.4.0
--min-depth
10
8
--min-baseq
20
25
--min-gq
not available
20
--primer-clip
not available (amplicon-based)
coordinate
--threads
1
1

--- page 2 of 2 ---
AS-RN-340   AmpSeer 3.4.0 Release Notes
Page 2
Known issues
AS-1230  Panels with more than 5,000 amplicons may exceed 32 GB of memory at 32 threads. Reduce
--threads.
AS-1233  The HTML run summary does not display marker names longer than 24 characters.
Support for 3.2.x ends on 31 December 2026. Users running accredited methods should verify the release on
their own panel and reference material before routine use.
```

## FRM-BI-031\_verification\_report\_form.docx

[Open the file](inputs/FRM-BI-031_verification_report_form.docx) · Word document, 39 KB

**Software Verification Report**

| **Report no.**            |     |
|---------------------------|-----|
| **Verification plan**     |     |
| **Change request**        |     |
| **Software and supplier** |     |
| **Current version**       |     |
| **Candidate version**     |     |
| **Methods affected**      |     |
| **Report date**           |     |

#### 1 Conclusion

| ☐ A. Accepted | ☐ B. Accepted with restrictions | ☐ C. Not accepted |
|---------------|---------------------------------|-------------------|

*\[State the outcome under the decision rule, the main reasons, and what is to happen next.\]*

#### 2 Material, data and settings

*\[Plate, files, program settings for each version, reference documents with issue numbers.\]*

#### 3 Exclusions and deviations from the plan

*\[Wells excluded and why; anything done otherwise than planned. Enter “None” where applicable.\]*

#### 4 Results against acceptance criteria

| **No.** | **Criterion and limit**                                                             | **Current version** | **Candidate version** | **Candidate: met / not met** |
|---------|-------------------------------------------------------------------------------------|---------------------|-----------------------|------------------------------|
| AC-1    | Overall call rate: ≥ 97.0%                                                          |                     |                       |                              |
| AC-2    | Genotype concordance: ≥ 99.5%                                                       |                     |                       |                              |
| AC-3    | Heterozygote sensitivity: ≥ 99.0%                                                   |                     |                       |                              |
| AC-4    | Performance of each marker: Every marker: call rate ≥ 95.0% and concordance ≥ 98.0% |                     |                       |                              |
| AC-5    | Replicate reproducibility: ≥ 99.5%                                                  |                     |                       |                              |
| AC-6    | No-template controls: ≤ 5 of 96 in every NTC well                                   |                     |                       |                              |
| AC-7    | Low-input wells (2 ng): Call rate ≥ 95.0% and concordance ≥ 98.5%                   |                     |                       |                              |
| AC-8    | Regressed genotypes: ≤ 0.20%                                                        |                     |                       |                              |
| AC-9    | Output compatibility: 96 records, all matching; all four fields present             |                     |                       |                              |

#### 5 Criteria not met: investigation

*\[For each: markers or wells concerned, probable cause and evidence, effect on reportable results, proposed action.\]*

#### 6 Differences between versions

*\[Corrected, Regressed, Neither, No reference, Lost and Gained, with comment. Refer to the workbook for the full list.\]*

#### 7 Supplier's release notes

*\[One row for each listed change that can alter the output.\]*

| **Change** | **Seen in the test data? (yes / no / not assessable)** | **Evidence and comment** |
|------------|--------------------------------------------------------|--------------------------|
|            |                                                        |                          |
|            |                                                        |                          |
|            |                                                        |                          |
|            |                                                        |                          |
|            |                                                        |                          |

#### 8 Open issues and actions

| **No.** | **Issue** | **Severity (critical / major / minor)** | **Action** | **Proposed owner** |
|---------|-----------|-----------------------------------------|------------|--------------------|
|         |           |                                         |            |                    |
|         |           |                                         |            |                    |
|         |           |                                         |            |                    |
|         |           |                                         |            |                    |

#### 9 Signatures

| **Role**                            | **Name** | **Signature** | **Date** |
|-------------------------------------|----------|---------------|----------|
| Prepared by (Bioinformatics)        |          |               |          |
| Reviewed by (Genotyping Methods)    |          |               |          |
| Approved by (Laboratory Operations) |          |               |          |

## PM-TOM96\_panel\_manifest\_issue4.xlsx

[Open the file](inputs/PM-TOM96_panel_manifest_issue4.xlsx) · Excel workbook, 23 KB

**Sheet: Markers**

| HRS-TOM96 panel manifest, issue 4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Haw River Seed Laboratories, Inc.   \|   Doc. PM-TOM96   \|   Effective 3 March 2025   \|   Coordinates 1-based, S. lycopersicum SL4.0, forward strand |   |   |   |   |   |   |   |   |   |   |
| Marker ID | Class | Locus | Trait | CHROM | POS | REF | ALT | Variant type | Flanking sequence, 40 bp each side \[REF/ALT\] | Primary amplicon |
| HRT-01 | T | Cf-9 | Leaf mould resistance | SL4.0ch01 | 3156126 | C | T | SNP | GGGGGTTCTAGTTTTCATTGGTCATTGGTCTGTGCCGCAT\[C/T\]TTCATCATCTGTAATTTGTATAAAAACGGCCGGAGTAGCT | AMP-001 |
| HRB-001 | B |   |   | SL4.0ch01 | 8296419 | C | T | SNP | GGAATTAGGCACAGGCTGCTTATCGCTTCCAAACACAGTC\[C/T\]TAAAGGTCGTCACAGGATTGACAATCATAGAGAGACTGGT | AMP-002 |
| HRB-002 | B |   |   | SL4.0ch01 | 20152571 | C | T | SNP | TTGCATTGGATAATGACAGCCCGCCTACCTCATCATGCAT\[C/T\]CCTCGTCCGGAGTACATAGACGTGCCCCTATCATAATGCG | AMP-003 |
| HRB-003 | B |   |   | SL4.0ch01 | 33107692 | T | C | SNP | AAACGACTATCTAGTGGTCTCCGTTCCAATAGATATGACC\[T/C\]TATCAGTCGATGAATGCTATCTTGCGCATATGTTAATCGA | AMP-004 |
| HRB-004 | B |   |   | SL4.0ch01 | 43892158 | G | T | SNP | TGTCGCATGGATCGCACATGTTTCGTTGAGCATACTCTTG\[G/T\]AATTGGATCTTACAATACGCACATATTTTGATGTGAAATG | AMP-005 |
| HRB-005 | B |   |   | SL4.0ch01 | 57051748 | T | TAT | Insertion | TGCACGTCGAGGTGTTGCTTTTTATCAGTACATATATATA\[T/TAT\]GTGAGGGGGCCCGGGAACGGGGTGATGTGTCGAACACGTG | AMP-006 |
| HRB-006 | B |   |   | SL4.0ch01 | 72978130 | T | A | SNP | ACTGTGTTCTCTGGCCAGCGGTCGTATGACCGGCCGTACG\[T/A\]TACATAAGTGTTGCCTCCACCGGAGACGTGACTTTCCTAG | AMP-007 |
| HRB-007 | B |   |   | SL4.0ch01 | 83636914 | G | A | SNP | CGTCCGGAGACCTAAACTCTTGTAATGAATCCTTCGAATC\[G/A\]AGGACTTTTGTTACCGTCCAATTCCTGTAGAGCCGCTCTA | AMP-008 |
| HRB-008 | B |   |   | SL4.0ch02 | 5252047 | A | G | SNP | CATCCGAGAAAAGTACCACTTCCCATCTAAGTGAGTAGTT\[A/G\]GTTGTGAAGACCGAAAGCTTGACGGGTACAAGCGCGCCTG | AMP-009 |
| HRB-009 | B |   |   | SL4.0ch02 | 12603669 | C | T | SNP | TAACGCTCAGACTACTAATCAAGGTACGCCGTGCGTAACC\[C/T\]GCCCAACCGTAAACTTACACGGTAGAAGGGCAGCATGAAT | AMP-010 |
| HRB-010 | B |   |   | SL4.0ch02 | 17108939 | T | G | SNP | TGATCCTCGCTTGAAGATTTGTTATTGCGCTAACCGGTGA\[T/G\]AACCATTCAGGCACAAACCCTGTCGTTCGGTCATCGCCTG | AMP-011 |
| HRB-011 | B |   |   | SL4.0ch02 | 26628157 | T | C | SNP | TAATATAGCACCCGATGTGATCATTCCACGTCAGCCCAAT\[T/C\]ATATGGACACTGCACTTTGCCATAAGCTTCGTATATTCCG | AMP-012 |
| HRB-012 | B |   |   | SL4.0ch02 | 34541600 | A | G | SNP | TGAAGTTTTTGCCTAATGAGGGTCTATGTTTGGAACGAAT\[A/G\]TGAGGGATGTAACAGTCCTGACCTCTACCGAATAAGGTAT | AMP-013 |
| HRB-013 | B |   |   | SL4.0ch02 | 41886380 | G | A | SNP | ATAGTCCTCACTCGGGAAACCGAGTCATTACATGATGCGA\[G/A\]ACGACGTACACGACGTTATTTTTGAATGAACTTTGAAACT | AMP-014 |
| HRB-014 | B |   |   | SL4.0ch02 | 48081246 | T | C | SNP | CATCCGACTGCAGATTCTTCAGTGCCGAGATGATTAGTTA\[T/C\]GTTGTCTTAGTGATTCTCCTGTCGTCTTTTCAGGTGGAGG | AMP-015 |
| HRB-015 | B |   |   | SL4.0ch03 | 5542105 | C | G | SNP | AGGCTGCTGTGAAAAAGCTACCTATACCCAGTGTTAAATT\[C/G\]CCCCCGATCATTCGTGGCCTCAGAGTCTAAGTCTTCTGCT | AMP-016 |
| HRB-016 | B |   |   | SL4.0ch03 | 13024352 | C | T | SNP | TCTCATTTGTCTATGTTGCTTCGGCAGTAGGAGTGGTAGC\[C/T\]ACAGGGTGAATGGGGTAGCCTCACAACCCAAAACGGAGAA | AMP-017 |
| HRB-017 | B |   |   | SL4.0ch03 | 22725142 | C | T | SNP | CTTAGGGAGTTGTATGAGGATTCCTGAAACTCCGTCTATC\[C/T\]CATTCCATTGGTACTAGAGCAAAGCAACTGGTCCCTGGTG | AMP-018 |
| HRB-018 | B |   |   | SL4.0ch03 | 32316829 | A | G | SNP | TTTATCCGGAAGACTTCTTCAGCTATGCGTCTAGTCGCGA\[A/G\]GGACAATTCTGTTTTTTTTGCATAGCCGTACTATGTACTC | AMP-019 |
| HRB-019 | B |   |   | SL4.0ch03 | 41170293 | T | A | SNP | CCTACCTCAAAAAGACTTCAGTAAAAAGCTTGCATGCGCA\[T/A\]GGCTATCCACTCTGGAGAGACGTGCTACCCATGCGGCATT | AMP-020 |
| HRB-020 | B |   |   | SL4.0ch03 | 51120420 | T | C | SNP | CCTGCGCAGCCAACACCGAAGCTCAGCCCGCGTGGTCAAT\[T/C\]TCCTGGCTAGGAACGATTCTAATTACCGCGGCTTCAATGC | AMP-021 |
| HRB-021 | B |   |   | SL4.0ch03 | 61986085 | C | T | SNP | TCTACATTGTTCGAATAAGATCTCGGTACTCTATTCAAGC\[C/T\]GTGAGCAATGTCATTTGTTTTATGCGGGATCACAACTATC | AMP-022 |
| HRB-022 | B |   |   | SL4.0ch04 | 4476869 | G | A | SNP | GATTCACACCGTGAAAACTCGTCCCCGTGATAATGGGTCT\[G/A\]TGCATATAGTTCCACTACTAGTGGCCGACGCACGTGGTTC | AMP-023 |
| HRB-023 | B |   |   | SL4.0ch04 | 14774676 | A | G | SNP | TCCCGGCCCAAAGGCCCAAGTCCCTCATACTGGGTGCTAT\[A/G\]TGTTCTATCTTAAACGAATATAGAGCTTCTGTTGATTGCC | AMP-024 |
| HRB-024 | B |   |   | SL4.0ch04 | 24731484 | C | T | SNP | CCGGACCGAAGGGCGATGTGCCCGAGACGACAACAGGTCG\[C/T\]ACCGGCGTACCCATTCAGACATTGCATGGAGGAGGGCTGG | AMP-025 |
| HRB-025 | B |   |   | SL4.0ch04 | 31103698 | T | G | SNP | GCGCGTTGCAAAGACTGAAGACGAGTGCCAGATATTTTCG\[T/G\]TCCCTGACATACGATGATGAAACATCTATGGAACGGTGCG | AMP-026 |
| HRB-026 | B |   |   | SL4.0ch04 | 40473637 | TT | T | Deletion | GGGGGAGATAGTATCACCCCTCACATGGCGCCGCATTTTT\[TT/T\]ATATTGATTCAATGTTGACGGACGCTATAGAGGTAGCCTC | AMP-027 |
| HRB-027 | B |   |   | SL4.0ch04 | 50879668 | C | T | SNP | TAACCCCGCTCCCCAATCATCAACATGGCCATTTCCGGGT\[C/T\]CCTGAGCTAGTTGAGATATGTGGGTATAGCCCGCCCGATA | AMP-028 |
| HRB-028 | B |   |   | SL4.0ch04 | 58607248 | G | A | SNP | TGCAAGCACAAGTGTCCGTAAATCACCGAACATAGGCGCT\[G/A\]TCGTTTCGTCTTTTGGTCAGCGCTATTCTTGATAGGTATA | AMP-029 |
| HRT-02 | T | rin | Ripening inhibitor | SL4.0ch05 | 5212508 | CACGG | C | Deletion | AAGCCTTATTGATGTAAAACGACCGCTAAGATGTGGCGAA\[CACGG/C\]TCTGTCTCCCCTAGCATTTCTAAGGTCGCCAACCTTGACT | AMP-030 |
| HRB-029 | B |   |   | SL4.0ch05 | 5420244 | T | A | SNP | ATTGCGACTGTGTGGCGATAGAGCGGATGCGTCACTAGGA\[T/A\]ACGCCCATCATCTAGGATCGGGTAACTAGGCGGGTCAGAA | AMP-031 |
| HRT-03 | T | Pto | Bacterial speck resistance | SL4.0ch05 | 6429728 | A | G | SNP | TATATGGGCAAGCTATACTGAGGCCGAATAGCCTCCAAGT\[A/G\]AAGATTAGTATGACCCACTTGAGTAGCAGTAGTCCCTTTG | AMP-032 |
| HRB-030 | B |   |   | SL4.0ch05 | 14668359 | T | C | SNP | AGGGGTAACATGTTTCTAGCCAGCGTTTCGTATCGTGTGG\[T/C\]TCCGTCCCCGGTTCCGGTGAGCGAAGCACGCTAATAAGTC | AMP-033 |
| HRB-031 | B |   |   | SL4.0ch05 | 24025211 | T | G | SNP | AGTGGCTGGGGAATCCACGCATTGAGATTCCAGCCATAGA\[T/G\]ATATGGGTGAGGCACCCAGTCAAGGTGTAAACAGGGTAAT | AMP-034 |
| HRB-032 | B |   |   | SL4.0ch05 | 34421217 | A | G | SNP | CCGCCGATCTCTCTGTCTCAGGGCAGTCGAACACTATTCC\[A/G\]TTACTACCGCGGTGCACGACCCCTCTGCTGAAAGGCTATG | AMP-035 |
| HRB-033 | B |   |   | SL4.0ch05 | 41655123 | A | G | SNP | TGTATCGCCGGGTGACGCGACTACACCTTGATTAGTTACT\[A/G\]GATGCGGCTTAGTGCTAGCTGTAGCCGTTGTTGGTTCGGT | AMP-036 |
| HRB-034 | B |   |   | SL4.0ch05 | 52974411 | G | A | SNP | CCTAAGATTTTGCTGGCGCGTTATGATTCTTGCACAACCT\[G/A\]TTCCCTGACTGGGGAACGAGATGCTATCCAAGTAGGTTCC | AMP-037 |
| HRB-035 | B |   |   | SL4.0ch05 | 62508668 | G | A | SNP | GACGTAGCAGACTCACCGGTAGAACACTCGTGATCTTGGC\[G/A\]AAATTGGCGGCGCGCGCCGGACCAGGGGCCATGCTTGCTG | AMP-038 |
| HRT-04 | T | Mi-1.2 | Root-knot nematode resistance | SL4.0ch06 | 2330645 | A | G | SNP | TTTTGATCGCACAACGACACCAACAGTGCCTGTACACTCA\[A/G\]TATACCTGTCCAATTGGCGGAACTCTAGTAACTGCATAGA | AMP-039 |
| HRB-036 | B |   |   | SL4.0ch06 | 4896620 | C | T | SNP | GCGTGCATGAATAAAGAGTTTACCCTAAAACTATCGCGGC\[C/T\]AACACTCCTGCGTTCCCTGCCCGGATTCCCTGTAGCTTCG | AMP-040 |
| HRB-037 | B |   |   | SL4.0ch06 | 9339849 | G | A | SNP | ATACGTTTCGTACCATGAATTGTTGCGTCATTTCCCCAAC\[G/A\]GGTTCGCCAGACCCGACACCTCGGTTTAGGGGACACTGAG | AMP-041 |
| HRB-038 | B |   |   | SL4.0ch06 | 15135528 | C | A | SNP | TTGGCCTTAGACTGATCATTAAGACAACCTGAGAAGCATG\[C/A\]ACTAGCGAGTCCCCTATGAATGATTGATTGAATTGGCTAT | AMP-042 |
| HRB-039 | B |   |   | SL4.0ch06 | 25071588 | G | A | SNP | ATCTCTGTTGGGCCCTGGGCTCTGGCAGTAAACAAGTCCG\[G/A\]GATTACCTTTAGATCGATGTCACGCGGGGACATCACCCTC | AMP-043 |
| HRT-05 | T | Ty-1 | TYLCV resistance | SL4.0ch06 | 30959466 | T | TCT | Insertion | TACTCCGCTGCCTGATAGCGGCGGCGATTTGGGCTCTCTC\[T/TCT\]ACTGTCCTTGAGTTTTAGAGAGCCGCGGTCCCAGGGTGGA | AMP-044 |
| HRB-040 | B |   |   | SL4.0ch06 | 32127376 | C | T | SNP | ACAGGTGTCCCATCAGGACCATGATGCTTGTCTATCGAGA\[C/T\]GTAGTTTATGTGTCCAAAAAAGCTCTACGGGGGCTCGACT | AMP-045 |
| HRB-041 | B |   |   | SL4.0ch06 | 36459603 | G | T | SNP | CGCATTTACGTGCGCTCGAGTTTCGGTCAAACAGCCGCAG\[G/T\]AACCTAGAGGCCGAAATCTGCCTAGTAGACGTAGGAACTA | AMP-046 |
| HRT-06 | T | sp | Determinate habit | SL4.0ch06 | 42421893 | G | A | SNP | ACAAGTTCAAGTATCAACTACAGTGGGGCCCAGTTAATTG\[G/A\]TCCAACGCGTATCGCGGTATCTAAAATTGCACACCCACTC | AMP-047 |
| HRB-042 | B |   |   | SL4.0ch06 | 44480038 | A | G | SNP | TGCCGCAAACTTGCCAGACAGATGCAGACAATGGCTGTTT\[A/G\]CCACAAATAGACGTCGAACAATGATACTTGTTATATAACC | AMP-048 |
| HRB-043 | B |   |   | SL4.0ch07 | 3523934 | C | T | SNP | GTAGCACTTACGCTAATAAATGGTTCCCTCAAAAAGTGTA\[C/T\]AAGCTTAACGCCTGAAACCATTACCCTTATATTGGTAAGA | AMP-049 |
| HRB-044 | B |   |   | SL4.0ch07 | 16032718 | T | C | SNP | AGCTCCCAATCTCAACCGAACATTAATCAGCACCATCTAT\[T/C\]GAGCCGATCACGCTCGTCGCAAACGTAGGCAGTTTTTTCT | AMP-050 |
| HRB-045 | B |   |   | SL4.0ch07 | 25636771 | C | A | SNP | CCTTCAATACAGGGCAGGTATAAGGGTAGTAGATTTTGCT\[C/A\]GGTAGGCTTGCAGGAGAGCGCTGCGCGATTTTCTCTAAAT | AMP-051 |
| HRB-046 | B |   |   | SL4.0ch07 | 33574216 | C | G | SNP | CCGTATCCGTTGTCAATAACTAGGCCATATGGGCTTATAG\[C/G\]TCCCAAGGCTCTACCCGCTAGTCTCGGCCGCCCGGGGGGT | AMP-052 |
| HRB-047 | B |   |   | SL4.0ch07 | 44779064 | GCTAA | G | Deletion | TCGACCCCGCGATGTATACAAACAAGACTCAGCGGTAGGT\[GCTAA/G\]ACTCTCCGCCGAGTATAGTTATGCAACAAGCTTATGAGCT | AMP-053 |
| HRB-048 | B |   |   | SL4.0ch07 | 52214709 | A | G | SNP | ATAGAGTAAGTCTTCGAGCAGCAACATCTTATACATCATT\[A/G\]ACACAGCTAAGGATATCCTGGGCTCGATATGACGTTGTGA | AMP-054 |
| HRT-07 | T | I-3 | Fusarium wilt race 3 resistance | SL4.0ch07 | 60901995 | TATT | T | Deletion | GCGAAACACGGCCACCGAGCCATCCGACGATGATTATTAT\[TATT/T\]GAGGTGGGAAGAGCGTTTCCCCTTGCCGAGATCTGACTAC | AMP-055 |
| HRB-049 | B |   |   | SL4.0ch07 | 64912063 | C | T | SNP | GAATAAGTGCCTGATCGAATAACAATACTTAATCTACTTC\[C/T\]ATCCGTATACTTATTAGTGCGTACCAACCGCTTAATGTCC | AMP-056 |
| HRB-050 | B |   |   | SL4.0ch08 | 5742976 | G | A | SNP | CCCCTGTGCTTGGCATAAACTACCTCTGCGAAGGCGTCGA\[G/A\]TAACACGTAGTCGAATCGGCTACGGTATTACTCCCGGTGT | AMP-057 |

… (39 more rows in the original file)

**Sheet: Amplicons**

| Amplicon and primer coordinates |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1-based, inclusive. Two multiplex pools, amplified separately and combined before indexing. Oligo sequences are held in PM-TOM96-OL (restricted). |   |   |   |   |   |   |   |   |   |   |
| Amplicon | Marker region | CHROM | Amplicon start | Amplicon end | Fwd primer start | Fwd primer end | Rev primer start | Rev primer end | Pool | Role |
| AMP-001 | HRT-01 | SL4.0ch01 | 3156040 | 3156206 | 3156040 | 3156062 | 3156186 | 3156206 | 1 | Primary |
| AMP-097 | HRT-01 | SL4.0ch01 | 3156168 | 3156344 | 3156168 | 3156192 | 3156324 | 3156344 | 2 | Overlap tile |
| AMP-002 | HRB-001 | SL4.0ch01 | 8296278 | 8296479 | 8296278 | 8296298 | 8296457 | 8296479 | 2 | Primary |
| AMP-003 | HRB-002 | SL4.0ch01 | 20152499 | 20152691 | 20152499 | 20152521 | 20152668 | 20152691 | 1 | Primary |
| AMP-004 | HRB-003 | SL4.0ch01 | 33107626 | 33107814 | 33107626 | 33107647 | 33107795 | 33107814 | 2 | Primary |
| AMP-005 | HRB-004 | SL4.0ch01 | 43892106 | 43892289 | 43892106 | 43892129 | 43892270 | 43892289 | 1 | Primary |
| AMP-006 | HRB-005 | SL4.0ch01 | 57051662 | 57051842 | 57051662 | 57051684 | 57051822 | 57051842 | 2 | Primary |
| AMP-007 | HRB-006 | SL4.0ch01 | 72978082 | 72978289 | 72978082 | 72978102 | 72978267 | 72978289 | 1 | Primary |
| AMP-008 | HRB-007 | SL4.0ch01 | 83636821 | 83636988 | 83636821 | 83636840 | 83636968 | 83636988 | 2 | Primary |
| AMP-009 | HRB-008 | SL4.0ch02 | 5251928 | 5252127 | 5251928 | 5251951 | 5252109 | 5252127 | 1 | Primary |
| AMP-010 | HRB-009 | SL4.0ch02 | 12603553 | 12603753 | 12603553 | 12603572 | 12603729 | 12603753 | 2 | Primary |
| AMP-011 | HRB-010 | SL4.0ch02 | 17108830 | 17109005 | 17108830 | 17108848 | 17108981 | 17109005 | 1 | Primary |
| AMP-012 | HRB-011 | SL4.0ch02 | 26628055 | 26628234 | 26628055 | 26628078 | 26628215 | 26628234 | 2 | Primary |
| AMP-013 | HRB-012 | SL4.0ch02 | 34541488 | 34541667 | 34541488 | 34541506 | 34541643 | 34541667 | 1 | Primary |
| AMP-014 | HRB-013 | SL4.0ch02 | 41886315 | 41886517 | 41886315 | 41886333 | 41886493 | 41886517 | 2 | Primary |
| AMP-015 | HRB-014 | SL4.0ch02 | 48081156 | 48081366 | 48081156 | 48081177 | 48081346 | 48081366 | 1 | Primary |
| AMP-016 | HRB-015 | SL4.0ch03 | 5542025 | 5542198 | 5542025 | 5542045 | 5542178 | 5542198 | 2 | Primary |
| AMP-017 | HRB-016 | SL4.0ch03 | 13024247 | 13024413 | 13024247 | 13024266 | 13024394 | 13024413 | 1 | Primary |
| AMP-018 | HRB-017 | SL4.0ch03 | 22725072 | 22725287 | 22725072 | 22725090 | 22725264 | 22725287 | 2 | Primary |
| AMP-019 | HRB-018 | SL4.0ch03 | 32316730 | 32316957 | 32316730 | 32316751 | 32316933 | 32316957 | 1 | Primary |
| AMP-020 | HRB-019 | SL4.0ch03 | 41170187 | 41170380 | 41170187 | 41170206 | 41170360 | 41170380 | 2 | Primary |
| AMP-098 | HRB-019 | SL4.0ch03 | 41170279 | 41170496 | 41170279 | 41170303 | 41170473 | 41170496 | 1 | Overlap tile |
| AMP-021 | HRB-020 | SL4.0ch03 | 51120271 | 51120485 | 51120271 | 51120292 | 51120462 | 51120485 | 1 | Primary |
| AMP-022 | HRB-021 | SL4.0ch03 | 61985986 | 61986196 | 61985986 | 61986008 | 61986176 | 61986196 | 2 | Primary |
| AMP-023 | HRB-022 | SL4.0ch04 | 4476763 | 4476951 | 4476763 | 4476787 | 4476933 | 4476951 | 1 | Primary |
| AMP-024 | HRB-023 | SL4.0ch04 | 14774619 | 14774813 | 14774619 | 14774639 | 14774794 | 14774813 | 2 | Primary |
| AMP-025 | HRB-024 | SL4.0ch04 | 24731328 | 24731548 | 24731328 | 24731348 | 24731524 | 24731548 | 1 | Primary |
| AMP-026 | HRB-025 | SL4.0ch04 | 31103624 | 31103854 | 31103624 | 31103642 | 31103835 | 31103854 | 2 | Primary |
| AMP-027 | HRB-026 | SL4.0ch04 | 40473585 | 40473752 | 40473585 | 40473606 | 40473733 | 40473752 | 1 | Primary |
| AMP-028 | HRB-027 | SL4.0ch04 | 50879579 | 50879746 | 50879579 | 50879597 | 50879726 | 50879746 | 2 | Primary |
| AMP-029 | HRB-028 | SL4.0ch04 | 58607135 | 58607309 | 58607135 | 58607158 | 58607286 | 58607309 | 1 | Primary |
| AMP-030 | HRT-02 | SL4.0ch05 | 5212442 | 5212663 | 5212442 | 5212465 | 5212643 | 5212663 | 2 | Primary |
| AMP-031 | HRB-029 | SL4.0ch05 | 5420166 | 5420340 | 5420166 | 5420184 | 5420317 | 5420340 | 1 | Primary |
| AMP-032 | HRT-03 | SL4.0ch05 | 6429659 | 6429845 | 6429659 | 6429678 | 6429823 | 6429845 | 2 | Primary |
| AMP-033 | HRB-030 | SL4.0ch05 | 14668272 | 14668453 | 14668272 | 14668290 | 14668429 | 14668453 | 1 | Primary |
| AMP-034 | HRB-031 | SL4.0ch05 | 24025131 | 24025336 | 24025131 | 24025151 | 24025316 | 24025336 | 2 | Primary |
| AMP-035 | HRB-032 | SL4.0ch05 | 34421120 | 34421343 | 34421120 | 34421144 | 34421321 | 34421343 | 1 | Primary |
| AMP-036 | HRB-033 | SL4.0ch05 | 41655033 | 41655253 | 41655033 | 41655054 | 41655229 | 41655253 | 2 | Primary |
| AMP-037 | HRB-034 | SL4.0ch05 | 52974323 | 52974529 | 52974323 | 52974341 | 52974511 | 52974529 | 1 | Primary |
| AMP-038 | HRB-035 | SL4.0ch05 | 62508591 | 62508767 | 62508591 | 62508613 | 62508748 | 62508767 | 2 | Primary |
| AMP-039 | HRT-04 | SL4.0ch06 | 2330595 | 2330797 | 2330595 | 2330617 | 2330777 | 2330797 | 1 | Primary |
| AMP-099 | HRT-04 | SL4.0ch06 | 2330762 | 2330933 | 2330762 | 2330785 | 2330913 | 2330933 | 2 | Overlap tile |
| AMP-040 | HRB-036 | SL4.0ch06 | 4896561 | 4896789 | 4896561 | 4896585 | 4896771 | 4896789 | 2 | Primary |
| AMP-041 | HRB-037 | SL4.0ch06 | 9339687 | 9339916 | 9339687 | 9339709 | 9339894 | 9339916 | 1 | Primary |
| AMP-042 | HRB-038 | SL4.0ch06 | 15135387 | 15135609 | 15135387 | 15135411 | 15135591 | 15135609 | 2 | Primary |
| AMP-043 | HRB-039 | SL4.0ch06 | 25071472 | 25071681 | 25071472 | 25071496 | 25071660 | 25071681 | 1 | Primary |
| AMP-044 | HRT-05 | SL4.0ch06 | 30959320 | 30959537 | 30959320 | 30959343 | 30959514 | 30959537 | 2 | Primary |
| AMP-100 | HRT-05 | SL4.0ch06 | 30959502 | 30959691 | 30959502 | 30959526 | 30959667 | 30959691 | 1 | Overlap tile |
| AMP-045 | HRB-040 | SL4.0ch06 | 32127319 | 32127493 | 32127319 | 32127338 | 32127475 | 32127493 | 1 | Primary |
| AMP-046 | HRB-041 | SL4.0ch06 | 36459459 | 36459679 | 36459459 | 36459479 | 36459655 | 36459679 | 2 | Primary |
| AMP-047 | HRT-06 | SL4.0ch06 | 42421823 | 42421988 | 42421823 | 42421846 | 42421965 | 42421988 | 1 | Primary |
| AMP-048 | HRB-042 | SL4.0ch06 | 44479926 | 44480104 | 44479926 | 44479946 | 44480080 | 44480104 | 2 | Primary |
| AMP-049 | HRB-043 | SL4.0ch07 | 3523824 | 3524032 | 3523824 | 3523848 | 3524012 | 3524032 | 1 | Primary |
| AMP-050 | HRB-044 | SL4.0ch07 | 16032597 | 16032784 | 16032597 | 16032620 | 16032766 | 16032784 | 2 | Primary |
| AMP-051 | HRB-045 | SL4.0ch07 | 25636654 | 25636860 | 25636654 | 25636676 | 25636840 | 25636860 | 1 | Primary |
| AMP-052 | HRB-046 | SL4.0ch07 | 33574162 | 33574336 | 33574162 | 33574183 | 33574312 | 33574336 | 2 | Primary |
| AMP-053 | HRB-047 | SL4.0ch07 | 44778985 | 44779161 | 44778985 | 44779009 | 44779143 | 44779161 | 1 | Primary |

… (49 more rows in the original file)

**Sheet: Issue history**

| Issue history |   |   |   |
|---|---|---|---|
| Issue | Date | Change | Approved |
| 1 | 14 Sep 2021 | First issue. 88 markers, KASP conversions. | A. Fuller |
| 2 | 8 Nov 2022 | Class T loci extended to 12; HRT-05 and HRT-07 added. Indel positions carried over from the KASP assay sheets. | A. Fuller |
| 3 | 22 Jan 2024 | Coordinates lifted from SL3.0 to SL4.0. No change to alleles. | G. Delgado |
| 4 | 3 Mar 2025 | Ten overlap tiles (AMP-097 to AMP-106) added for flanking haplotype sequence in customer reports. No marker changes. | G. Delgado |

## RM-TOM96-GT\_reference\_genotypes\_issue3.xlsx

[Open the file](inputs/RM-TOM96-GT_reference_genotypes_issue3.xlsx) · Excel workbook, 13 KB

**Sheet: Genotypes**

| Reference genotypes, HRS-TOM96 reference material set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Haw River Seed Laboratories, Inc.   \|   Doc. RM-TOM96-GT issue 3   \|   11 May 2026   \|   Coding is explained on the Notes sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marker ID | HRL-014 | HRL-022 | HRL-031 | HRL-038 | HRL-045 | HRL-057 | HRL-063 | HRL-071 | HRL-080 | HRL-088 | HRL-096 | HRL-103 | HRF-207 | HRF-211 | HRF-218 |
| HRT-01 | C/C | T/T | T/T | C/C | T/T | C/C | T/T | T/T | T/T | T/T | T/T | C/C | C/C | T/T | T/T |
| HRB-001 | C/C | C/C | C/C | T/T | C/C | C/C | C/C | T/T | C/C | C/C | C/C | T/T | C/T | C/C | C/C |
| HRB-002 | T/T | T/T | C/C | C/C | T/T | T/T | T/T | T/T | T/T | T/T | C/C | C/C | C/T | T/T | C/T |
| HRB-003 | T/T | T/T | C/C | C/C | C/C | C/C | C/C | C/C | C/C | C/C | T/T | T/T | C/T | C/T | C/C |
| HRB-004 | T/T | G/G | G/G | T/T | G/G | G/G | G/G | T/T | G/G | T/T | T/T | G/G | T/T | G/G | G/G |
| HRB-005 | D/D | D/D | D/D | D/D | D/D | D/D | D/D | D/D | I/I | I/I | I/I | D/D | D/D | D/D | D/I |
| HRB-006 | T/T | T/T | A/A | T/T | T/T | T/T | T/T | T/T | A/A | A/A | T/T | T/T | T/T | T/T | A/A |
| HRB-007 | G/G | G/G | A/A | A/A | A/A | G/G | G/G | G/G | G/G | G/G | G/G | G/G | A/G | G/G | A/G |
| HRB-008 | A/A | A/A | A/A | A/A | G/G | G/G | A/A | G/G | A/A | G/G | A/A | G/G | A/A | A/A | A/A |
| HRB-009 | C/C | C/C | C/C | C/C | T/T | C/C | C/C | C/C | T/T | T/T | C/C | T/T | C/C | C/C | C/T |
| HRB-010 | T/T | T/T | G/G | G/G | G/G | G/G | G/G | G/G | T/T | G/G | T/T | G/G | G/T | G/T | G/T |
| HRB-011 | T/T | T/T | C/C | T/T | T/T | C/C | T/T | C/C | C/C | C/C | C/C | C/C | T/T | T/T | C/C |
| HRB-012 | A/A | G/G | G/G | A/A | A/A | A/A | G/G | A/A | A/A | G/G | G/G | G/G | A/A | G/G | A/G |
| HRB-013 | A/A | G/G | G/G | G/G | G/G | A/A | G/G | G/G | A/A | G/G | G/G | A/A | A/G | G/G | A/G |
| HRB-014 | T/T | C/C | T/T | T/T | T/T | C/C | T/T | C/C | C/C | T/T | C/C | C/C | T/T | C/T | C/T |
| HRB-015 | G/G | C/C | C/C | G/G | C/C | C/C | C/C | G/G | G/G | G/G | C/C | C/C | G/G | C/C | C/G |
| HRB-016 | C/C | C/C | C/C | C/C | C/C | T/T | C/C | C/C | T/T | T/T | T/T | C/C | C/C | C/C | C/T |
| HRB-017 | C/C | NE | T/T | C/C | C/C | T/T | C/C | C/C | T/T | T/T | C/C | T/T | C/C | NE | T/T |
| HRB-018 | A/A | A/A | G/G | G/G | G/G | A/A | G/G | G/G | G/G | A/A | A/A | G/G | A/G | A/G | G/G |
| HRB-019 | T/T | T/T | A/A | A/A | T/T | T/T | A/A | A/A | T/T | T/T | A/A | T/T | A/T | A/T | A/T |
| HRB-020 | T/T | T/T | T/T | C/C | T/T | C/C | T/T | C/C | T/T | C/C | C/C | T/T | C/T | T/T | T/T |
| HRB-021 | C/C | T/T | C/C | C/C | T/T | C/C | T/T | T/T | C/C | C/C | C/C | C/C | C/C | T/T | C/C |
| HRB-022 | G/G | A/A | G/G | A/A | A/A | A/A | G/G | A/A | G/G | A/A | G/G | G/G | A/G | A/G | G/G |
| HRB-023 | G/G | A/A | G/G | G/G | A/A | A/A | G/G | A/A | A/A | A/A | A/A | G/G | G/G | A/G | A/G |
| HRB-024 | C/C | C/C | T/T | T/T | T/T | C/C | T/T | T/T | C/C | T/T | C/C | C/C | C/T | C/T | C/T |
| HRB-025 | T/T | T/T | T/T | G/G | T/T | T/T | G/G | G/G | G/G | G/G | G/G | G/G | G/T | G/T | G/T |
| HRB-026 | I/I | I/I | D/D | D/D | I/I | I/I | I/I | I/I | I/I | I/I | D/D | D/D | D/I | I/I | D/I |
| HRB-027 | T/T | T/T | C/C | T/T | C/C | T/T | C/C | C/C | T/T | C/C | T/T | C/C | T/T | C/T | C/T |
| HRB-028 | G/G | A/A | A/A | G/G | G/G | G/G | A/A | A/A | A/A | G/G | G/G | G/G | G/G | A/A | A/A |
| HRT-02 | I/I | I/I | I/I | D/D | I/I | D/D | I/I | I/I | D/D | D/D | I/I | I/I | D/I | I/I | D/I |
| HRB-029 | A/A | A/A | A/A | A/A | T/T | A/A | T/T | A/A | T/T | A/A | A/A | T/T | A/A | A/T | A/T |
| HRT-03 | A/A | A/A | G/G | A/A | G/G | A/A | A/A | G/G | A/A | A/A | G/G | A/A | A/A | A/A | A/G |
| HRB-030 | T/T | T/T | T/T | T/T | C/C | C/C | T/T | T/T | C/C | C/C | T/T | C/C | T/T | T/T | C/T |
| HRB-031 | T/T | T/T | G/G | G/G | G/G | G/G | T/T | G/G | G/G | T/T | G/G | G/G | G/T | T/T | G/G |
| HRB-032 | A/A | G/G | G/G | A/A | G/G | G/G | A/A | G/G | G/G | G/G | G/G | G/G | A/A | A/G | G/G |
| HRB-033 | A/A | A/A | A/A | G/G | A/A | G/G | A/A | A/A | A/A | G/G | A/A | G/G | A/G | A/A | A/A |
| HRB-034 | G/G | A/A | A/A | G/G | A/A | A/A | A/A | G/G | G/G | G/G | G/G | A/A | G/G | A/A | A/G |
| HRB-035 | G/G | A/A | G/G | G/G | A/A | G/G | G/G | G/G | G/G | A/A | A/A | G/G | G/G | A/G | G/G |
| HRT-04 | A/A | A/A | A/A | A/A | G/G | G/G | A/A | A/A | G/G | A/A | G/G | G/G | A/A | A/A | A/G |
| HRB-036 | C/C | C/C | C/C | T/T | T/T | T/T | C/C | T/T | C/C | C/C | C/C | C/C | C/T | C/C | C/C |
| HRB-037 | G/G | G/G | A/A | G/G | G/G | A/A | A/A | G/G | G/G | G/G | G/G | A/A | G/G | A/G | A/G |
| HRB-038 | C/C | C/C | A/A | C/C | A/A | A/A | C/C | C/C | A/A | A/A | A/A | C/C | C/C | C/C | A/A |
| HRB-039 | G/G | A/A | A/A | G/G | G/G | A/A | A/A | A/A | G/G | G/G | G/G | A/A | G/G | A/A | A/G |
| HRT-05 | D/D | I/I | I/I | D/D | I/I | D/D | I/I | D/D | I/I | D/D | D/D | I/I | D/D | I/I | I/I |
| HRB-040 | C/C | C/C | C/C | T/T | C/C | C/C | T/T | NE | C/C | T/T | C/C | T/T | C/T | C/T | C/C |
| HRB-041 | T/T | T/T | T/T | T/T | T/T | G/G | G/G | G/G | G/G | G/G | T/T | G/G | T/T | G/T | G/T |
| HRT-06 | G/G | G/G | A/A | G/G | A/A | A/A | G/G | G/G | G/G | A/A | G/G | A/A | G/G | G/G | A/G |
| HRB-042 | G/G | A/A | G/G | A/A | A/A | A/A | A/A | A/A | A/A | G/G | G/G | A/A | A/G | A/A | A/G |
| HRB-043 | C/C | C/C | C/C | T/T | C/C | C/C | C/C | T/T | C/C | T/T | T/T | C/C | C/T | C/C | C/C |
| HRB-044 | T/T | C/C | T/T | T/T | T/T | C/C | T/T | T/T | T/T | C/C | T/T | T/T | T/T | C/T | T/T |
| HRB-045 | C/C | C/C | A/A | C/C | A/A | A/A | A/A | C/C | C/C | A/A | A/A | C/C | C/C | A/C | A/C |
| HRB-046 | G/G | C/C | C/C | C/C | C/C | G/G | C/C | G/G | C/C | C/C | C/C | C/C | C/G | C/C | C/C |
| HRB-047 | I/I | I/I | I/I | D/D | D/D | I/I | D/D | D/D | I/I | I/I | D/D | D/D | D/I | D/I | I/I |
| HRB-048 | A/A | G/G | A/A | A/A | G/G | A/A | A/A | A/A | A/A | G/G | G/G | A/A | A/A | A/G | A/A |
| HRT-07 | I/I | I/I | I/I | D/D | D/D | D/D | I/I | D/D | I/I | D/D | I/I | I/I | D/I | I/I | I/I |
| HRB-049 | T/T | C/C | C/C | T/T | T/T | C/C | T/T | C/C | C/C | C/C | C/C | C/C | T/T | C/T | C/C |
| HRB-050 | G/G | A/A | G/G | G/G | G/G | G/G | A/A | A/A | G/G | G/G | G/G | A/A | G/G | A/A | G/G |

… (39 more rows and more columns in the original file)

**Sheet: Notes**

| Basis | Inbred genotypes assigned from KASP (two independent runs) confirmed by Sanger sequencing. Hybrid genotypes derived from the parent lines and confirmed on KASP. |
|---|---|
| SNP coding | Nucleotides on the SL4.0 forward strand. Heterozygotes are written alphabetically (A/G), not in REF/ALT order. |
| Indel coding | I = the longer allele, D = the shorter allele, whichever of the two is REF. D/I = heterozygote. |
| NE | Not established. The line is still segregating at the marker, so no reference genotype is assigned to it or to hybrids made from it. |
| Custodian | E. Day, Reference Materials |
| Hybrid | Pedigree (seed parent x pollen parent) |
| HRF-207 | HRL-014 x HRL-038 |
| HRF-211 | HRL-022 x HRL-063 |
| HRF-218 | HRL-031 x HRL-080 |
| HRF-224 | HRL-045 x HRL-088 |
| HRF-230 | HRL-057 x HRL-071 |
| HRF-236 | HRL-014 x HRL-096 |
| HRF-241 | HRL-038 x HRL-103 |
| HRF-249 | HRL-063 x HRL-088 |

## RP26-03\_ampseer-3.2.4.vcf

[Open the file](inputs/RP26-03_ampseer-3.2.4.vcf) · VCF file, 159 KB

```
##fileformat=VCFv4.2
##fileDate=20260828
##source=AmpSeer 3.2.4
##reference=S_lycopersicum_SL4.0.fa
##ampseerCommand="ampseer call --panel HRS-TOM96_v4.panel --fastq-dir /data/runs/RP26-03/fastq --min-depth 10 --min-baseq 20 --threads 16 --out RP26-03_ampseer-3.2.4.vcf"
##contig=<ID=SL4.0ch01,length=90863682>
##contig=<ID=SL4.0ch02,length=53473368>
##contig=<ID=SL4.0ch03,length=65298490>
##contig=<ID=SL4.0ch04,length=64459972>
##contig=<ID=SL4.0ch05,length=65269487>
##contig=<ID=SL4.0ch06,length=47258699>
##contig=<ID=SL4.0ch07,length=67883646>
##contig=<ID=SL4.0ch08,length=63995357>
##contig=<ID=SL4.0ch09,length=68513564>
##contig=<ID=SL4.0ch10,length=64792705>
##contig=<ID=SL4.0ch11,length=54379777>
##contig=<ID=SL4.0ch12,length=66688036>
##FILTER=<ID=PASS,Description="All filters passed">
##INFO=<ID=NS,Number=1,Type=Integer,Description="Number of samples with a called genotype">
##INFO=<ID=DP,Number=1,Type=Integer,Description="Total filtered depth across samples">
##INFO=<ID=AC,Number=A,Type=Integer,Description="Alternate allele count in called genotypes">
##INFO=<ID=AN,Number=1,Type=Integer,Description="Total number of alleles in called genotypes">
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
##FORMAT=<ID=AD,Number=R,Type=Integer,Description="Filtered allelic depths, reference then alternate">
##FORMAT=<ID=DP,Number=1,Type=Integer,Description="Filtered read depth">
##FORMAT=<ID=GQ,Number=1,Type=Integer,Description="Genotype quality, Phred-scaled">
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	RP26-03_A01	RP26-03_B01	RP26-03_C01	RP26-03_D01	RP26-03_E01	RP26-03_F01	RP26-03_G01	RP26-03_H01	RP26-03_A02	RP26-03_B02	RP26-03_C02	RP26-03_D02	RP26-03_E02	RP26-03_F02	RP26-03_G02	RP26-03_H02	RP26-03_A03	RP26-03_B03	RP26-03_C03	RP26-03_D03	RP26-03_E03	RP26-03_F03	RP26-03_G03	RP26-03_H03	RP26-03_A04	RP26-03_B04	RP26-03_C04	RP26-03_D04	RP26-03_E04	RP26-03_F04	RP26-03_G04	RP26-03_H04	RP26-03_A05	RP26-03_B05	RP26-03_C05	RP26-03_D05	RP26-03_E05	RP26-03_F05	RP26-03_G05	RP26-03_H05	RP26-03_A06	RP26-03_B06	RP26-03_C06	RP26-03_D06	RP26-03_E06	RP26-03_F06	RP26-03_G06	RP26-03_H06	RP26-03_A07	RP26-03_B07	RP26-03_C07	RP26-03_D07	RP26-03_E07	RP26-03_F07	RP26-03_G07	RP26-03_H07	RP26-03_A08	RP26-03_B08	RP26-03_C08	RP26-03_D08	RP26-03_E08	RP26-03_F08	RP26-03_G08	RP26-03_H08	RP26-03_A09	RP26-03_B09	RP26-03_C09	RP26-03_D09	RP26-03_E09	RP26-03_F09	RP26-03_G09	RP26-03_H09	RP26-03_A10	RP26-03_B10	RP26-03_C10	RP26-03_D10	RP26-03_E10	RP26-03_F10	RP26-03_G10	RP26-03_H10	RP26-03_A11	RP26-03_B11	RP26-03_C11	RP26-03_D11	RP26-03_E11	RP26-03_F11	RP26-03_G11	RP26-03_H11	RP26-03_A12	RP26-03_B12	RP26-03_C12	RP26-03_D12	RP26-03_E12	RP26-03_F12	RP26-03_G12	RP26-03_H12
SL4.0ch01	3156126	HRT-01	C	T	990	PASS	NS=91;DP=10316;AC=128;AN=182	GT:AD:DP:GQ	0/0:116,1:117:96	1/1:1,127:128:96	1/1:0,53:53:88	0/0:150,0:150:99	1/1:0,71:71:99	0/0:86,0:86:99	1/1:0,82:82:99	1/1:0,75:75:99	1/1:0,126:126:99	1/1:1,217:218:98	1/1:0,79:79:99	0/0:142,0:142:99	0/0:144,2:146:93	1/1:2,143:145:93	1/1:0,114:114:99	0/0:184,0:184:99	1/1:0,71:71:99	0/0:75,0:75:99	1/1:1,90:91:95	1/1:0,164:164:99	1/1:0,88:88:99	1/1:2,288:290:97	1/1:2,114:116:91	./.:0,6:6:.	0/0:79,0:79:99	0/0:154,0:154:99	1/1:1,71:72:93	1/1:2,52:54:73	0/0:102,0:102:99	1/1:0,78:78:99	0/0:210,0:210:99	1/1:0,70:70:99	1/1:1,117:118:96	1/1:1,109:110:95	1/1:0,108:108:99	1/1:0,99:99:99	0/0:362,3:365:96	0/0:147,0:147:99	1/1:0,53:53:88	1/1:0,109:109:99	1/1:0,113:113:99	0/1:64,77:141:99	0/1:50,45:95:99	0/0:172,1:173:97	1/1:2,237:239:96	0/0:81,1:82:94	1/1:0,145:145:99	./.:0,1:1:.	1/1:1,143:144:97	1/1:0,140:140:99	0/1:59,73:132:98	0/1:105,117:222:99	0/0:88,1:89:94	1/1:0,114:114:99	0/0:235,2:237:96	1/1:0,39:39:65	1/1:0,169:169:99	1/1:2,208:210:95	0/1:38,29:67:91	0/1:49,60:109:99	0/0:136,1:137:96	1/1:0,149:149:99	0/0:73,0:73:99	1/1:0,106:106:99	1/1:0,12:12:20	1/1:2,257:259:96	0/1:164,135:299:99	0/1:91,112:203:99	0/0:94,0:94:99	1/1:0,97:97:99	0/0:106,0:106:99	./.:0,0:0:.	1/1:0,102:102:99	1/1:0,73:73:99	1/1:0,114:114:99	0/1:73,87:160:99	0/1:42,31:73:87	0/0:116,0:116:99	1/1:0,85:85:99	1/1:0,46:46:77	1/1:1,24:25:33	1/1:0,31:31:52	1/1:0,54:54:90	1/1:0,39:39:65	1/1:1,106:107:95	1/1:1,27:28:38	1/1:1,59:60:92	1/1:0,40:40:67	1/1:0,36:36:60	1/1:0,32:32:53	1/1:0,17:17:28	1/1:0,57:57:95	1/1:0,46:46:77	1/1:0,30:30:50	./.:0,3:3:.	./.:1,0:1:.
SL4.0ch01	8296419	HRB-001	C	T	990	PASS	NS=91;DP=12304;AC=38;AN=182	GT:AD:DP:GQ	0/0:263,2:265:96	0/0:242,0:242:99	0/0:74,1:75:93	1/1:2,290:292:97	0/0:112,1:113:96	0/0:159,0:159:99	0/0:63,0:63:99	1/1:1,113:114:96	0/0:109,0:109:99	0/0:225,1:226:98	0/0:91,0:91:99	1/1:0,126:126:99	0/0:124,1:125:96	0/0:74,0:74:99	0/0:205,2:207:95	1/1:1,72:73:93	0/0:130,1:131:96	0/0:114,1:115:96	0/0:171,1:172:97	1/1:1,131:132:96	0/0:152,1:153:97	0/0:170,0:170:99	0/0:158,0:158:99	./.:0,0:0:.	1/1:0,218:218:99	0/0:169,1:170:97	0/0:160,1:161:97	0/0:111,0:111:99	1/1:1,163:164:97	0/0:85,0:85:99	0/0:97,0:97:99	0/0:79,0:79:99	1/1:2,142:144:93	0/0:150,1:151:97	0/0:76,0:76:99	0/0:116,1:117:96	1/1:0,242:242:99	0/1:62,54:116:99	0/0:160,0:160:99	0/0:290,1:291:98	0/0:322,4:326:94	0/1:136,157:293:99	0/0:140,1:141:96	1/1:0,131:131:99	0/0:138,0:138:99	0/1:99,95:194:99	0/0:234,0:234:99	./.:0,1:1:.	0/0:175,1:176:97	0/0:184,2:186:95	0/1:105,110:215:99	0/0:87,1:88:94	1/1:1,144:145:97	0/0:275,3:278:95	0/1:102,75:177:87	0/0:94,0:94:99	0/0:129,0:129:99	0/0:119,0:119:99	0/1:99,89:188:99	0/0:120,2:122:92	1/1:1,122:123:96	0/0:130,1:131:96	0/1:67,127:194:48	0/0:65,0:65:99	./.:8,0:8:.	0/0:109,0:109:99	0/1:98,85:183:99	0/0:166,0:166:99	1/1:1,115:116:96	0/0:92,0:92:99	0/1:92,91:183:99	./.:3,0:3:.	0/0:121,0:121:99	0/0:107,0:107:99	0/0:175,1:176:97	0/1:64,114:178:55	0/0:90,0:90:99	1/1:0,184:184:99	0/0:205,0:205:99	0/0:46,0:46:77	0/0:41,0:41:68	0/0:66,0:66:99	0/0:13,0:13:22	0/0:23,0:23:38	0/0:28,0:28:47	0/0:60,0:60:99	0/0:50,0:50:83	0/0:94,0:94:99	0/0:28,0:28:47	0/0:21,1:22:28	0/0:41,0:41:68	0/0:47,0:47:78	0/0:92,0:92:99	0/0:14,0:14:23	0/0:57,0:57:95	./.:3,3:6:.
SL4.0ch01	20152571	HRB-002	C	T	990	PASS	NS=91;DP=12835;AC=134;AN=182	GT:AD:DP:GQ	1/1:1,229:230:98	1/1:3,273:276:95	0/0:109,2:111:91	0/0:129,1:130:96	1/1:1,121:122:96	1/1:1,222:223:98	1/1:1,168:169:97	1/1:1,213:214:98	1/1:0,192:192:99	1/1:1,197:198:97	0/0:118,0:118:99	0/0:79,0:79:99	1/1:0,268:268:99	1/1:0,149:149:99	0/0:145,0:145:99	0/0:186,1:187:97	1/1:2,176:178:94	1/1:2,166:168:94	1/1:0,133:133:99	1/1:0,114:114:99	1/1:0,154:154:99	1/1:0,112:112:99	0/0:131,1:132:96	./.:0,4:4:.	0/0:125,2:127:92	1/1:1,145:146:97	1/1:1,144:145:97	0/0:111,0:111:99	0/0:154,1:155:97	1/1:1,98:99:95	1/1:0,139:139:99	1/1:2,169:171:94	1/1:0,128:128:99	1/1:0,208:208:99	1/1:2,136:138:93	0/0:140,0:140:99	0/0:154,2:156:94	0/1:76,80:156:99	1/1:1,117:118:96	0/1:82,82:164:99	1/1:1,271:272:98	1/1:0,94:94:99	0/1:62,68:130:99	0/0:143,1:144:97	1/1:1,249:250:98	0/1:39,39:78:99	1/1:2,110:112:91	./.:4,2:6:.	0/1:73,54:127:88	1/1:0,145:145:99	1/1:1,157:158:97	0/1:111,150:261:88	0/0:130,2:132:92	1/1:1,169:170:97	0/1:84,86:170:99	1/1:0,58:58:97	0/1:67,61:128:99	1/1:0,264:264:99	1/1:0,166:166:99	0/1:43,51:94:99	0/0:76,0:76:99	1/1:1,91:92:95	0/1:112,98:210:99	1/1:0,153:153:99	./.:4,3:7:.	1/1:1,344:345:99	1/1:0,240:240:99	0/1:65,73:138:99	0/0:176,0:176:99	1/1:0,171:171:99	0/1:134,105:239:95	./.:0,3:3:.	1/1:2,180:182:95	0/1:85,123:208:79	1/1:0,179:179:99	1/1:1,239:240:98	0/1:34,44:78:93	0/0:142,0:142:99	1/1:0,49:49:82	1/1:0,61:61:99	1/1:0,50:50:83	1/1:0,64:64:99	1/1:0,46:46:77	1/1:0,23:23:38	1/1:0,48:48:80	1/1:0,23:23:38	1/1:0,83:83:99	1/1:0,96:96:99	1/1:0,68:68:99	1/1:0,24:24:40	1/1:0,30:30:50	1/1:0,79:79:99	1/1:0,37:37:62	1/1:0,44:44:73	1/1:0,61:61:99	./.:3,1:4:.
SL4.0ch01	33107692	HRB-003	T	C	990	PASS	NS=90;DP=13648;AC=131;AN=180	GT:AD:DP:GQ	0/0:290,3:293:95	0/0:134,2:136:93	1/1:2,109:111:91	1/1:0,150:150:99	1/1:2,161:163:94	1/1:2,181:183:95	1/1:2,244:246:96	1/1:2,293:295:97	1/1:0,160:160:99	1/1:2,213:215:95	0/0:124,1:125:96	0/0:155,1:156:97	0/0:179,1:180:97	0/0:126,0:126:99	1/1:1,106:107:95	1/1:0,231:231:99	1/1:0,139:139:99	1/1:0,92:92:99	1/1:1,80:81:94	1/1:0,111:111:99	1/1:1,111:112:96	1/1:2,217:219:95	0/0:246,1:247:98	./.:0,0:0:.	0/0:42,0:42:70	0/0:104,0:104:99	0/0:223,2:225:96	1/1:0,101:101:99	1/1:0,95:95:99	1/1:0,84:84:99	1/1:0,220:220:99	1/1:1,80:81:94	1/1:0,113:113:99	1/1:1,273:274:98	1/1:2,307:309:97	0/0:147,1:148:97	0/0:195,1:196:97	0/1:105,90:195:99	0/1:25,62:87:20	1/1:3,215:218:93	1/1:0,138:138:99	1/1:0,135:135:99	0/0:132,0:132:99	0/1:145,161:306:99	./.:0,9:9:.	0/1:77,79:156:99	0/1:65,85:150:92	./.:1,0:1:.	1/1:3,279:282:95	1/1:0,164:164:99	1/1:1,190:191:97	0/0:92,0:92:99	0/1:74,85:159:99	1/1:2,288:290:97	0/1:51,73:124:81	0/1:36,40:76:99	1/1:1,124:125:96	1/1:1,212:213:98	1/1:1,290:291:98	0/0:136,0:136:99	0/1:119,88:207:88	1/1:0,173:173:99	0/1:76,84:160:99	0/1:99,159:258:67	./.:0,9:9:.	1/1:1,261:262:98	1/1:1,257:258:98	0/0:309,3:312:95	0/1:84,83:167:99	1/1:0,137:137:99	0/1:79,39:118:40	./.:2,0:2:.	0/1:43,39:82:99	1/1:2,253:255:96	1/1:0,149:149:99	1/1:0,186:186:99	0/0:189,0:189:99	0/1:127,98:225:93	1/1:2,183:185:95	1/1:0,61:61:99	1/1:0,33:33:55	1/1:0,62:62:99	1/1:0,67:67:99	1/1:0,16:16:27	1/1:0,26:26:43	1/1:0,11:11:20	1/1:0,48:48:80	1/1:0,132:132:99	1/1:0,51:51:85	1/1:0,28:28:47	1/1:0,21:21:35	1/1:0,51:51:85	1/1:0,56:56:93	1/1:0,48:48:80	1/1:0,63:63:99	./.:0,0:0:.
SL4.0ch01	43892158	HRB-004	G	T	990	PASS	NS=89;DP=14578;AC=77;AN=178	GT:AD:DP:GQ	1/1:0,209:209:99	0/0:175,2:177:94	0/0:110,1:111:95	1/1:1,267:268:98	0/0:158,0:158:99	0/0:301,0:301:99	0/0:286,0:286:99	1/1:0,286:286:99	0/0:116,1:117:96	1/1:2,235:237:96	1/1:1,141:142:96	0/0:278,2:280:96	1/1:1,125:126:96	0/0:132,0:132:99	0/0:318,1:319:98	1/1:1,232:233:98	0/0:157,0:157:99	0/0:123,0:123:99	0/0:144,0:144:99	1/1:0,96:96:99	0/0:220,0:220:99	1/1:0,194:194:99	1/1:0,99:99:99	./.:2,0:2:.	0/0:243,1:244:98	1/1:2,171:173:94	0/0:184,2:186:95	0/0:47,0:47:78	1/1:1,321:322:98	0/0:73,0:73:99	0/0:330,3:333:95	0/0:113,0:113:99	1/1:1,216:217:98	0/0:143,1:144:97	1/1:2,141:143:93	1/1:0,170:170:99	0/0:152,1:153:97	1/1:0,79:79:99	0/0:82,1:83:94	0/0:160,0:160:99	0/1:77,86:163:99	0/1:176,184:360:99	1/1:0,154:154:99	0/1:112,102:214:99	0/1:148,99:247:75	1/1:0,94:94:99	0/0:133,1:134:96	./.:1,0:1:.	0/0:235,0:235:99	0/1:43,81:124:48	0/1:161,140:301:99	1/1:1,207:208:98	0/1:77,75:152:99	0/1:110,93:203:99	1/1:0,144:144:99	0/0:80,2:82:88	0/0:186,5:191:87	0/1:94,100:194:99	0/1:105,102:207:99	1/1:0,99:99:99	0/1:65,61:126:99	0/1:232,250:482:99	1/1:1,157:158:97	0/0:151,0:151:99	./.:9,0:9:.	0/1:130,120:250:99	0/1:56,89:145:68	1/1:0,231:231:99	0/1:50,56:106:99	0/1:43,48:91:99	1/1:0,233:233:99	./.:0,0:0:.	0/0:187,1:188:97	0/0:142,1:143:97	0/1:34,34:68:99	0/1:94,133:227:82	1/1:0,91:91:99	0/1:79,87:166:99	0/1:74,92:166:98	0/0:13,0:13:22	./.:1,2:3:.	./.:7,0:7:.	0/1:26,18:44:58	0/0:67,0:67:99	0/1:24,40:64:62	0/0:81,0:81:99	0/1:63,34:97:50	0/0:24,1:25:33	0/1:77,103:180:89	0/0:51,0:51:85	0/1:52,45:97:99	0/0:55,1:56:85	0/1:21,37:58:54	0/0:71,0:71:99	0/1:23,44:67:47	./.:0,2:2:.
SL4.0ch01	57051748	HRB-005	T	TAT	990	PASS	NS=91;DP=14878;AC=44;AN=182	GT:AD:DP:GQ	0/0:222,2:224:96	0/0:206,2:208:95	0/0:130,0:130:99	0/0:245,1:246:98	0/0:93,0:93:99	0/0:127,0:127:99	0/0:239,0:239:99	0/0:223,3:226:93	1/1:0,137:137:99	1/1:1,122:123:96	1/1:2,235:237:96	0/0:158,0:158:99	0/0:323,2:325:97	0/0:108,0:108:99	0/0:187,1:188:97	0/0:63,0:63:99	0/0:208,0:208:99	0/0:145,2:147:93	0/0:153,2:155:94	0/0:110,0:110:99	1/1:0,153:153:99	1/1:3,237:240:94	1/1:1,287:288:98	./.:2,0:2:.	0/0:143,0:143:99	0/0:192,0:192:99	0/0:208,3:211:93	0/0:238,1:239:98	0/0:238,1:239:98	0/0:84,0:84:99	0/0:198,0:198:99	0/0:99,1:100:95	0/0:110,1:111:95	1/1:1,274:275:98	1/1:1,264:265:98	1/1:0,122:122:99	0/0:228,3:231:94	0/0:143,1:144:97	0/0:88,0:88:99	0/1:99,84:183:99	0/1:149,137:286:99	0/0:112,0:112:99	0/1:123,105:228:99	0/0:383,1:384:99	0/1:131,96:227:86	0/0:136,2:138:93	0/0:184,1:185:97	./.:1,1:2:.	0/1:101,132:233:92	0/1:98,119:217:99	0/0:76,0:76:99	0/1:59,66:125:99	0/0:119,1:120:96	0/1:61,37:98:64	0/0:232,2:234:96	0/0:227,1:228:98	0/1:81,82:163:99	0/1:231,224:455:99	0/0:237,1:238:98	0/1:64,69:133:99	0/0:318,0:318:99	0/1:126,138:264:99	0/0:112,0:112:99	0/0:132,1:133:96	./.:2,2:4:.	0/1:136,139:275:99	0/0:170,1:171:97	0/1:43,37:80:99	0/0:154,1:155:97	0/1:46,67:113:79	0/0:300,1:301:98	./.:0,1:1:.	0/0:200,2:202:95	0/1:130,114:244:99	0/1:160,115:275:84	0/0:175,0:175:99	0/1:77,99:176:94	0/0:138,3:141:89	0/1:78,83:161:99	0/0:28,0:28:47	0/1:14,13:27:45	0/0:72,0:72:99	0/1:51,22:73:26	0/0:82,0:82:99	0/1:21,34:55:60	0/0:57,0:57:95	0/1:8,9:17:28	0/0:27,0:27:45	0/0:24,5:29:20	0/0:39,0:39:65	0/1:17,15:32:53	0/0:30,0:30:50	./.:55,14:69:.	0/0:28,0:28:47	0/1:21,31:52:67	0/1:9,9:18:30
SL4.0ch01	72978130	HRB-006	T	A	990	PASS	NS=91;DP=22299;AC=45;AN=182	GT:AD:DP:GQ	0/0:293,0:293:99	0/0:403,2:405:98	1/1:2,260:262:96	0/0:526,0:526:99	0/0:190,0:190:99	0/0:12,0:12:20	0/0:271,1:272:98	0/0:299,1:300:98	1/1:0,215:215:99	1/1:1,383:384:99	0/0:397,1:398:99	0/0:438,2:440:98	0/0:399,1:400:99	0/0:270,1:271:98	1/1:0,301:301:99	0/0:180,0:180:99	0/0:211,1:212:98	0/0:167,1:168:97	0/0:217,1:218:98	0/0:220,2:222:95	1/1:2,356:358:97	1/1:3,486:489:97	0/0:146,0:146:99	./.:1,2:3:.	0/0:293,0:293:99	0/0:367,2:369:97	0/0:349,2:351:97	1/1:1,280:281:98	0/0:284,2:286:97	0/0:171,0:171:99	0/0:328,1:329:98	0/0:208,2:210:95	0/0:144,0:144:99	1/1:0,289:289:99	1/1:1,186:187:97	0/0:279,0:279:99	0/0:271,0:271:99	0/0:228,1:229:98	0/0:205,0:205:99	1/1:1,336:337:99	0/1:112,121:233:99	0/0:247,2:249:96	0/0:178,0:178:99	0/0:231,2:233:96	0/1:133,153:286:99	0/0:210,0:210:99	0/0:335,2:337:97	./.:0,5:5:.	1/1:1,393:394:99	0/1:111,152:263:86	0/0:187,0:187:99	0/0:318,5:323:92	0/0:255,3:258:94	0/1:147,197:344:89	0/0:208,0:208:99	0/0:414,0:414:99	1/1:2,251:253:96	0/1:189,173:362:99	0/0:398,1:399:99	0/0:164,3:167:91	0/0:332,0:332:99	0/1:131,126:257:99	0/0:365,5:370:93	0/0:343,1:344:99	1/1:0,10:10:20	0/1:145,129:274:99	0/0:317,0:317:99	0/0:453,2:455:98	0/0:137,0:137:99	0/1:81,74:155:99	0/0:266,1:267:98	./.:0,0:0:.	0/0:239,1:240:98	1/1:0,294:294:99	0/1:141,117:258:99	0/0:454,3:457:97	0/0:166,1:167:97	0/0:274,2:276:96	0/1:7,9:16:25	0/0:43,0:43:72	0/1:77,90:167:99	0/0:162,1:163:97	0/1:44,23:67:47	0/0:80,1:81:94	0/1:17,25:42:54	0/0:156,0:156:99	0/1:25,37:62:77	0/0:64,0:64:99	0/1:67,115:182:59	0/0:28,0:28:47	0/1:86,57:143:74	0/0:69,1:70:93	./.:10,31:41:.	0/0:74,0:74:99	0/1:41,50:91:99	./.:0,0:0:.
SL4.0ch01	83636914	HRB-007	G	A	990	PASS	NS=91;DP=23669;AC=61;AN=182	GT:AD:DP:GQ	0/0:502,1:503:99	0/0:436,1:437:99	1/1:2,250:252:96	1/1:0,224:224:99	1/1:2,232:234:96	0/0:321,0:321:99	0/0:272,0:272:99	0/0:355,3:358:96	0/0:227,1:228:98	0/0:257,1:258:98	0/0:194,2:196:95	0/0:302,1:303:98	0/0:433,2:435:98	0/0:222,1:223:98	1/1:0,234:234:99	1/1:0,149:149:99	1/1:1,320:321:98	0/0:219,0:219:99	0/0:368,2:370:97	0/0:203,2:205:95	0/0:166,0:166:99	0/0:277,3:280:95	0/0:290,0:290:99	./.:0,0:0:.	0/0:362,0:362:99	0/0:558,3:561:97	0/0:192,2:194:95	1/1:0,185:185:99	1/1:3,273:276:95	1/1:0,196:196:99	0/0:342,3:345:96	0/0:190,2:192:95	0/0:277,1:278:98	0/0:295,1:296:98	0/0:281,2:283:96	0/0:202,0:202:99	0/0:326,4:330:94	0/1:185,152:337:99	0/0:141,1:142:96	0/1:198,187:385:99	0/1:191,247:438:93	0/0:409,4:413:95	0/0:274,1:275:98	0/1:177,184:361:99	0/0:209,1:210:98	0/1:305,220:525:85	0/0:216,1:217:98	./.:1,0:1:.	0/1:161,173:334:99	0/1:73,103:176:82	0/0:501,3:504:97	0/0:237,6:243:88	0/1:159,136:295:99	0/0:330,1:331:98	0/1:138,135:273:99	0/0:250,3:253:94	0/1:206,221:427:99	0/1:91,80:171:99	0/0:288,1:289:98	0/0:168,0:168:99	0/1:166,108:274:72	0/0:181,2:183:95	0/1:76,84:160:99	0/0:239,0:239:99	0/1:5,5:10:20	0/1:339,351:690:99	0/0:525,1:526:99	0/0:230,0:230:99	0/1:261,203:464:94	0/0:94,0:94:99	0/1:90,197:287:32	./.:0,2:2:.	0/0:187,0:187:99	0/1:216,172:388:97	0/1:180,135:315:89	0/0:563,3:566:97	0/0:263,1:264:98	0/1:112,109:221:99	0/0:258,0:258:99	1/1:0,142:142:99	0/1:29,17:46:46	1/1:0,18:18:30	0/1:46,20:66:27	1/1:0,79:79:99	0/1:70,131:201:49	1/1:1,110:111:95	0/1:81,27:108:20	1/1:0,124:124:99	./.:8,2:10:.	1/1:0,52:52:87	0/1:46,19:65:21	1/1:0,87:87:99	0/1:44,42:86:99	1/1:1,115:116:96	0/1:31,23:54:79	./.:0,0:0:.
SL4.0ch02	5252047	HRB-008	A	G	990	PASS	NS=90;DP=12044;AC=90;AN=180	GT:AD:DP:GQ	0/0:223,0:223:99	0/0:156,0:156:99	0/0:106,1:107:95	0/0:254,2:256:96	1/1:0,107:107:99	1/1:1,190:191:97	0/0:252,1:253:98	1/1:0,90:90:99	0/0:143,0:143:99	1/1:1,180:181:97	0/0:98,2:100:90	1/1:1,136:137:96	0/0:149,0:149:99	0/0:199,0:199:99	0/0:160,0:160:99	0/0:71,1:72:93	1/1:3,219:222:93	1/1:0,102:102:99	0/0:90,1:91:95	1/1:0,182:182:99	0/0:172,1:173:97	1/1:1,286:287:98	0/0:319,1:320:98	./.:0,0:0:.	1/1:1,172:173:97	0/0:218,1:219:98	0/0:255,2:257:96	0/0:118,0:118:99	0/0:200,0:200:99	1/1:0,91:91:99	1/1:4,424:428:95	0/0:34,0:34:57	1/1:1,109:110:95	0/0:71,4:75:73	1/1:2,143:145:93	0/0:102,0:102:99	1/1:0,168:168:99	0/0:121,1:122:96	0/0:66,0:66:99	0/0:95,0:95:99	1/1:0,101:101:99	1/1:0,149:149:99	0/0:63,0:63:99	0/1:74,78:152:99	0/1:121,124:245:99	0/0:57,0:57:95	0/0:120,0:120:99	./.:0,2:2:.	0/0:121,2:123:92	1/1:0,74:74:99	1/1:0,70:70:99	0/0:112,0:112:99	0/1:54,43:97:97	0/1:101,99:200:99	0/0:134,0:134:99	0/0:88,0:88:99	0/0:175,0:175:99	1/1:1,197:198:97	1/1:2,254:256:96	0/0:78,0:78:99	0/1:83,71:154:99	0/1:84,70:154:99	0/0:260,0:260:99	0/0:174,2:176:94	./.:5,0:5:.	1/1:0,157:157:99	1/1:0,114:114:99	0/0:255,1:256:98	0/1:54,61:115:99	0/1:82,70:152:99	0/0:273,1:274:98	./.:0,4:4:.	0/0:111,0:111:99	0/0:85,0:85:99	1/1:0,79:79:99	1/1:0,160:160:99	0/0:73,0:73:99	0/1:69,89:158:93	0/1:48,34:82:82	1/1:0,17:17:28	1/1:1,23:24:32	1/1:0,24:24:40	1/1:0,17:17:28	1/1:0,13:13:22	1/1:0,69:69:99	1/1:0,67:67:99	1/1:1,33:34:48	1/1:0,51:51:85	1/1:0,29:29:48	1/1:1,65:66:92	1/1:0,48:48:80	./.:0,6:6:.	1/1:0,83:83:99	1/1:1,51:52:78	1/1:0,76:76:99	./.:0,1:1:.
SL4.0ch02	12603669	HRB-009	C	T	990	PASS	NS=91;DP=14239;AC=80;AN=182	GT:AD:DP:GQ	0/0:305,0:305:99	0/0:153,0:153:99	0/0:118,0:118:99	0/0:346,1:347:99	1/1:1,128:129:96	0/0:184,1:185:97	0/0:132,1:133:96	0/0:203,0:203:99	1/1:0,253:253:99	1/1:3,214:217:93	0/0:152,1:153:97	1/1:1,230:231:98	0/0:156,1:157:97	0/0:261,0:261:99	0/0:189,0:189:99	0/0:181,1:182:97	1/1:1,216:217:98	0/0:178,1:179:97	0/0:77,0:77:99	0/0:190,0:190:99	1/1:1,137:138:96	1/1:0,227:227:99	0/0:216,1:217:98	./.:0,3:3:.	1/1:0,182:182:99	0/0:192,1:193:97	0/0:165,3:168:91	0/0:100,1:101:95	0/0:123,0:123:99	1/1:0,115:115:99	0/0:258,2:260:96	0/0:113,1:114:96	0/0:176,2:178:94	1/1:1,106:107:95	1/1:0,142:142:99	0/0:70,2:72:86	1/1:2,193:195:95	0/0:126,1:127:96	0/0:61,0:61:99	0/1:88,69:157:95	1/1:0,151:151:99	0/0:203,2:205:95	0/0:196,1:197:97	0/1:104,83:187:97	0/1:90,67:157:88	0/0:216,0:216:99	0/0:93,1:94:95	./.:0,0:0:.	0/1:77,83:160:99	1/1:0,141:141:99	0/0:173,0:173:99	0/0:320,3:323:95	0/1:71,68:139:99	0/1:89,89:178:99	0/0:195,1:196:97	0/0:146,0:146:99	0/1:126,131:257:99	1/1:1,291:292:98	0/0:194,2:196:95	0/0:145,0:145:99	0/1:80,77:157:99	0/1:77,118:195:72	0/0:92,1:93:95	0/0:61,0:61:99	./.:2,3:5:.	1/1:1,176:177:97	0/0:370,0:370:99	0/0:252,1:253:98	0/1:72,81:153:99	0/1:70,69:139:99	0/0:261,1:262:98	./.:3,0:3:.	0/0:217,0:217:99	0/1:43,61:104:82	1/1:2,140:142:93	0/0:73,0:73:99	0/0:148,1:149:97	0/1:62,45:107:85	0/1:101,115:216:99	1/1:0,33:33:55	1/1:0,83:83:99	1/1:1,151:152:97	1/1:0,54:54:90	1/1:0,35:35:58	1/1:1,71:72:93	1/1:0,72:72:99	1/1:0,108:108:99	1/1:1,102:103:95	1/1:0,29:29:48	1/1:1,17:18:22	1/1:0,21:21:35	1/1:0,50:50:83	1/1:0,44:44:73	1/1:0,22:22:37	1/1:0,153:153:99	./.:0,2:2:.

… (the rest is in the original file)
```

## RP26-03\_ampseer-3.4.0.vcf

[Open the file](inputs/RP26-03_ampseer-3.4.0.vcf) · VCF file, 202 KB

```
##fileformat=VCFv4.2
##fileDate=20260828
##source=AmpSeer 3.4.0
##reference=S_lycopersicum_SL4.0.fa
##ampseerCommand="ampseer call --panel HRS-TOM96_v4.panel --fastq-dir /data/runs/RP26-03/fastq --min-depth 8 --min-baseq 25 --min-gq 20 --primer-clip coordinate --threads 16 --out RP26-03_ampseer-3.4.0.vcf"
##contig=<ID=SL4.0ch01,length=90863682>
##contig=<ID=SL4.0ch02,length=53473368>
##contig=<ID=SL4.0ch03,length=65298490>
##contig=<ID=SL4.0ch04,length=64459972>
##contig=<ID=SL4.0ch05,length=65269487>
##contig=<ID=SL4.0ch06,length=47258699>
##contig=<ID=SL4.0ch07,length=67883646>
##contig=<ID=SL4.0ch08,length=63995357>
##contig=<ID=SL4.0ch09,length=68513564>
##contig=<ID=SL4.0ch10,length=64792705>
##contig=<ID=SL4.0ch11,length=54379777>
##contig=<ID=SL4.0ch12,length=66688036>
##FILTER=<ID=PASS,Description="All filters passed">
##INFO=<ID=NS,Number=1,Type=Integer,Description="Number of samples with a called genotype">
##INFO=<ID=DP,Number=1,Type=Integer,Description="Total filtered depth across samples">
##INFO=<ID=AC,Number=A,Type=Integer,Description="Alternate allele count in called genotypes">
##INFO=<ID=AN,Number=1,Type=Integer,Description="Total number of alleles in called genotypes">
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
##FORMAT=<ID=AD,Number=R,Type=Integer,Description="Filtered allelic depths, reference then alternate">
##FORMAT=<ID=DP,Number=1,Type=Integer,Description="Filtered read depth">
##FORMAT=<ID=GQ,Number=1,Type=Integer,Description="Genotype quality, Phred-scaled">
##FORMAT=<ID=AB,Number=1,Type=Float,Description="Alternate allele fraction">
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	RP26-03_A01	RP26-03_B01	RP26-03_C01	RP26-03_D01	RP26-03_E01	RP26-03_F01	RP26-03_G01	RP26-03_H01	RP26-03_A02	RP26-03_B02	RP26-03_C02	RP26-03_D02	RP26-03_E02	RP26-03_F02	RP26-03_G02	RP26-03_H02	RP26-03_A03	RP26-03_B03	RP26-03_C03	RP26-03_D03	RP26-03_E03	RP26-03_F03	RP26-03_G03	RP26-03_H03	RP26-03_A04	RP26-03_B04	RP26-03_C04	RP26-03_D04	RP26-03_E04	RP26-03_F04	RP26-03_G04	RP26-03_H04	RP26-03_A05	RP26-03_B05	RP26-03_C05	RP26-03_D05	RP26-03_E05	RP26-03_F05	RP26-03_G05	RP26-03_H05	RP26-03_A06	RP26-03_B06	RP26-03_C06	RP26-03_D06	RP26-03_E06	RP26-03_F06	RP26-03_G06	RP26-03_H06	RP26-03_A07	RP26-03_B07	RP26-03_C07	RP26-03_D07	RP26-03_E07	RP26-03_F07	RP26-03_G07	RP26-03_H07	RP26-03_A08	RP26-03_B08	RP26-03_C08	RP26-03_D08	RP26-03_E08	RP26-03_F08	RP26-03_G08	RP26-03_H08	RP26-03_A09	RP26-03_B09	RP26-03_C09	RP26-03_D09	RP26-03_E09	RP26-03_F09	RP26-03_G09	RP26-03_H09	RP26-03_A10	RP26-03_B10	RP26-03_C10	RP26-03_D10	RP26-03_E10	RP26-03_F10	RP26-03_G10	RP26-03_H10	RP26-03_A11	RP26-03_B11	RP26-03_C11	RP26-03_D11	RP26-03_E11	RP26-03_F11	RP26-03_G11	RP26-03_H11	RP26-03_A12	RP26-03_B12	RP26-03_C12	RP26-03_D12	RP26-03_E12	RP26-03_F12	RP26-03_G12	RP26-03_H12
SL4.0ch01	3156126	HRT-01	C	T	990	PASS	NS=91;DP=9698;AC=128;AN=182	GT:AD:DP:GQ:AB	0/0:114,1:115:99:0.01	1/1:1,120:121:99:0.99	1/1:0,47:47:87:1.00	0/0:144,0:144:99:0.00	1/1:0,69:69:99:1.00	0/0:81,0:81:99:0.00	1/1:0,79:79:99:1.00	1/1:0,69:69:99:1.00	1/1:0,120:120:99:1.00	1/1:1,209:210:99:1.00	1/1:0,72:72:99:1.00	0/0:134,0:134:99:0.00	0/0:134,1:135:99:0.01	1/1:1,134:135:99:0.99	1/1:0,106:106:99:1.00	0/0:176,0:176:99:0.00	1/1:0,63:63:99:1.00	0/0:69,0:69:99:0.00	1/1:1,82:83:99:0.99	1/1:0,154:154:99:1.00	1/1:0,82:82:99:1.00	1/1:2,277:279:99:0.99	1/1:2,100:102:99:0.98	./.:0,6:6:.:1.00	0/0:71,0:71:99:0.00	0/0:146,0:146:99:0.00	1/1:1,63:64:88:0.98	1/1:1,48:49:71:0.98	0/0:99,0:99:99:0.00	1/1:0,74:74:99:1.00	0/0:202,0:202:99:0.00	1/1:0,62:62:99:1.00	1/1:1,109:110:99:0.99	1/1:1,103:104:99:0.99	1/1:0,100:100:99:1.00	1/1:0,93:93:99:1.00	0/0:340,3:343:99:0.01	0/0:138,0:138:99:0.00	1/1:0,51:51:92:1.00	1/1:0,105:105:99:1.00	1/1:0,108:108:99:1.00	0/1:58,73:131:99:0.56	0/1:50,44:94:99:0.47	0/0:167,1:168:99:0.01	1/1:2,226:228:99:0.99	0/0:77,1:78:99:0.01	1/1:0,136:136:99:1.00	./.:0,1:1:.:1.00	1/1:1,134:135:99:0.99	1/1:0,124:124:99:1.00	0/1:56,68:124:99:0.55	0/1:101,110:211:99:0.52	0/0:83,1:84:99:0.01	1/1:0,108:108:99:1.00	0/0:222,1:223:99:0.00	1/1:0,37:37:74:1.00	1/1:0,159:159:99:1.00	1/1:2,195:197:99:0.99	0/1:36,26:62:99:0.42	0/1:48,59:107:99:0.55	0/0:126,1:127:99:0.01	1/1:0,138:138:99:1.00	0/0:73,0:73:99:0.00	1/1:0,100:100:99:1.00	1/1:0,11:11:29:1.00	1/1:2,242:244:99:0.99	0/1:152,123:275:99:0.45	0/1:88,100:188:99:0.53	0/0:89,0:89:99:0.00	1/1:0,88:88:99:1.00	0/0:101,0:101:99:0.00	./.:0,0:0:.:.	1/1:0,95:95:99:1.00	1/1:0,68:68:99:1.00	1/1:0,110:110:99:1.00	0/1:67,84:151:99:0.56	0/1:38,28:66:99:0.42	0/0:111,0:111:99:0.00	1/1:0,78:78:99:1.00	1/1:0,44:44:83:1.00	1/1:1,22:23:33:0.96	1/1:0,28:28:61:1.00	1/1:0,46:46:86:1.00	1/1:0,33:33:68:1.00	1/1:1,100:101:99:0.99	1/1:1,26:27:40:0.96	1/1:1,57:58:82:0.98	1/1:0,40:40:78:1.00	1/1:0,34:34:70:1.00	1/1:0,31:31:65:1.00	1/1:0,16:16:39:1.00	1/1:0,52:52:93:1.00	1/1:0,44:44:83:1.00	1/1:0,27:27:59:1.00	./.:0,3:3:.:1.00	./.:1,0:1:.:0.00
SL4.0ch01	8296419	HRB-001	C	T	990	PASS	NS=92;DP=11569;AC=38;AN=184	GT:AD:DP:GQ:AB	0/0:247,2:249:99:0.01	0/0:229,0:229:99:0.00	0/0:71,1:72:94:0.01	1/1:2,277:279:99:0.99	0/0:99,1:100:99:0.01	0/0:149,0:149:99:0.00	0/0:60,0:60:99:0.00	1/1:1,108:109:99:0.99	0/0:106,0:106:99:0.00	0/0:216,1:217:99:0.00	0/0:86,0:86:99:0.00	1/1:0,113:113:99:1.00	0/0:118,1:119:99:0.01	0/0:70,0:70:99:0.00	0/0:200,1:201:99:0.00	1/1:1,67:68:93:0.99	0/0:122,1:123:99:0.01	0/0:101,1:102:99:0.01	0/0:159,1:160:99:0.01	1/1:1,126:127:99:0.99	0/0:145,1:146:99:0.01	0/0:163,0:163:99:0.00	0/0:148,0:148:99:0.00	./.:0,0:0:.:.	1/1:0,206:206:99:1.00	0/0:156,1:157:99:0.01	0/0:153,1:154:99:0.01	0/0:108,0:108:99:0.00	1/1:1,155:156:99:0.99	0/0:82,0:82:99:0.00	0/0:90,0:90:99:0.00	0/0:77,0:77:99:0.00	1/1:2,138:140:99:0.99	0/0:139,0:139:99:0.00	0/0:69,0:69:99:0.00	0/0:114,1:115:99:0.01	1/1:0,224:224:99:1.00	0/1:57,48:105:99:0.46	0/0:148,0:148:99:0.00	0/0:273,1:274:99:0.00	0/0:307,4:311:99:0.01	0/1:128,148:276:99:0.54	0/0:130,1:131:99:0.01	1/1:0,124:124:99:1.00	0/0:131,0:131:99:0.00	0/1:94,93:187:99:0.50	0/0:219,0:219:99:0.00	./.:0,1:1:.:1.00	0/0:168,0:168:99:0.00	0/0:171,2:173:99:0.01	0/1:99,105:204:99:0.51	0/0:81,1:82:99:0.01	1/1:1,135:136:99:0.99	0/0:257,3:260:99:0.01	0/1:93,70:163:99:0.43	0/0:86,0:86:99:0.00	0/0:115,0:115:99:0.00	0/0:115,0:115:99:0.00	0/1:95,85:180:99:0.47	0/0:114,2:116:99:0.02	1/1:1,115:116:99:0.99	0/0:125,1:126:99:0.01	0/1:61,122:183:99:0.67	0/0:63,0:63:99:0.00	0/0:8,0:8:21:0.00	0/0:104,0:104:99:0.00	0/1:92,80:172:99:0.47	0/0:155,0:155:99:0.00	1/1:0,106:106:99:1.00	0/0:84,0:84:99:0.00	0/1:87,80:167:99:0.48	./.:2,0:2:.:0.00	0/0:112,0:112:99:0.00	0/0:101,0:101:99:0.00	0/0:163,1:164:99:0.01	0/1:60,106:166:99:0.64	0/0:83,0:83:99:0.00	1/1:0,175:175:99:1.00	0/0:195,0:195:99:0.00	0/0:45,0:45:83:0.00	0/0:35,0:35:70:0.00	0/0:60,0:60:99:0.00	0/0:13,0:13:32:0.00	0/0:18,0:18:42:0.00	0/0:24,0:24:53:0.00	0/0:56,0:56:96:0.00	0/0:45,0:45:83:0.00	0/0:87,0:87:99:0.00	0/0:24,0:24:53:0.00	0/0:21,1:22:30:0.05	0/0:37,0:37:73:0.00	0/0:46,0:46:84:0.00	0/0:84,0:84:99:0.00	0/0:14,0:14:34:0.00	0/0:53,0:53:92:0.00	./.:3,3:6:.:0.50
SL4.0ch01	20152571	HRB-002	C	T	990	PASS	NS=91;DP=12067;AC=134;AN=182	GT:AD:DP:GQ:AB	1/1:1,211:212:99:1.00	1/1:3,265:268:99:0.99	0/0:101,2:103:99:0.02	0/0:123,1:124:99:0.01	1/1:1,115:116:99:0.99	1/1:1,209:210:99:1.00	1/1:1,154:155:99:0.99	1/1:1,206:207:99:1.00	1/1:0,183:183:99:1.00	1/1:1,179:180:99:0.99	0/0:111,0:111:99:0.00	0/0:72,0:72:99:0.00	1/1:0,255:255:99:1.00	1/1:0,144:144:99:1.00	0/0:139,0:139:99:0.00	0/0:181,1:182:99:0.01	1/1:2,164:166:99:0.99	1/1:2,157:159:99:0.99	1/1:0,127:127:99:1.00	1/1:0,109:109:99:1.00	1/1:0,145:145:99:1.00	1/1:0,107:107:99:1.00	0/0:121,1:122:99:0.01	./.:0,4:4:.:1.00	0/0:117,2:119:99:0.02	1/1:1,139:140:99:0.99	1/1:1,134:135:99:0.99	0/0:100,0:100:99:0.00	0/0:143,1:144:99:0.01	1/1:1,95:96:99:0.99	1/1:0,131:131:99:1.00	1/1:2,157:159:99:0.99	1/1:0,122:122:99:1.00	1/1:0,201:201:99:1.00	1/1:2,128:130:99:0.98	0/0:119,0:119:99:0.00	0/0:144,2:146:99:0.01	0/1:71,78:149:99:0.52	1/1:1,106:107:99:0.99	0/1:77,74:151:99:0.49	1/1:1,251:252:99:1.00	1/1:0,90:90:99:1.00	0/1:59,64:123:99:0.52	0/0:138,1:139:99:0.01	1/1:1,235:236:99:1.00	0/1:34,37:71:99:0.52	1/1:1,101:102:99:0.99	./.:2,2:4:.:0.50	0/1:72,51:123:99:0.41	1/1:0,135:135:99:1.00	1/1:1,142:143:99:0.99	0/1:106,139:245:99:0.57	0/0:127,2:129:99:0.02	1/1:0,159:159:99:1.00	0/1:76,79:155:99:0.51	1/1:0,56:56:98:1.00	0/1:66,56:122:99:0.46	1/1:0,251:251:99:1.00	1/1:0,148:148:99:1.00	0/1:41,50:91:99:0.55	0/0:69,0:69:99:0.00	1/1:1,88:89:99:0.99	0/1:104,91:195:99:0.47	1/1:0,143:143:99:1.00	./.:2,3:5:.:0.60	1/1:1,325:326:99:1.00	1/1:0,221:221:99:1.00	0/1:57,72:129:99:0.56	0/0:168,0:168:99:0.00	1/1:0,156:156:99:1.00	0/1:122,96:218:99:0.44	./.:0,2:2:.:1.00	1/1:2,175:177:99:0.99	0/1:80,118:198:99:0.60	1/1:0,166:166:99:1.00	1/1:1,222:223:99:1.00	0/1:33,40:73:99:0.55	0/0:139,0:139:99:0.00	1/1:0,46:46:86:1.00	1/1:0,58:58:99:1.00	1/1:0,47:47:88:1.00	1/1:0,60:60:99:1.00	1/1:0,42:42:81:1.00	1/1:0,20:20:47:1.00	1/1:0,46:46:86:1.00	1/1:0,23:23:53:1.00	1/1:0,78:78:99:1.00	1/1:0,93:93:99:1.00	1/1:0,66:66:99:1.00	1/1:0,23:23:53:1.00	1/1:0,28:28:61:1.00	1/1:0,76:76:99:1.00	1/1:0,35:35:72:1.00	1/1:0,44:44:84:1.00	1/1:0,58:58:99:1.00	./.:3,1:4:.:0.25
SL4.0ch01	33107692	HRB-003	T	C	990	PASS	NS=92;DP=12849;AC=135;AN=184	GT:AD:DP:GQ:AB	0/0:277,3:280:99:0.01	0/0:123,2:125:99:0.02	1/1:2,101:103:96:0.98	1/1:0,141:141:99:1.00	1/1:2,152:154:99:0.99	1/1:2,171:173:99:0.99	1/1:2,234:236:99:0.99	1/1:2,272:274:99:0.99	1/1:0,153:153:99:1.00	1/1:2,201:203:99:0.99	0/0:113,1:114:99:0.01	0/0:143,1:144:99:0.01	0/0:170,1:171:99:0.01	0/0:118,0:118:99:0.00	1/1:1,101:102:99:0.99	1/1:0,213:213:99:1.00	1/1:0,132:132:99:1.00	1/1:0,89:89:99:1.00	1/1:1,74:75:89:0.99	1/1:0,103:103:99:1.00	1/1:1,99:100:99:0.99	1/1:2,201:203:99:0.99	0/0:230,1:231:99:0.00	./.:0,0:0:.:.	0/0:40,0:40:85:0.00	0/0:103,0:103:99:0.00	0/0:209,2:211:99:0.01	1/1:0,93:93:99:1.00	1/1:0,91:91:99:1.00	1/1:0,75:75:99:1.00	1/1:0,199:199:99:1.00	1/1:1,76:77:90:0.99	1/1:0,107:107:99:1.00	1/1:1,260:261:99:1.00	1/1:2,291:293:99:0.99	0/0:141,1:142:99:0.01	0/0:183,1:184:99:0.01	0/1:97,85:182:99:0.47	0/1:25,56:81:99:0.69	1/1:3,197:200:99:0.98	1/1:0,124:124:99:1.00	1/1:0,132:132:99:1.00	0/0:126,0:126:99:0.00	0/1:137,148:285:99:0.52	1/1:0,9:9:22:1.00	0/1:72,74:146:99:0.51	0/1:62,80:142:99:0.56	./.:1,0:1:.:0.00	1/1:3,257:260:99:0.99	1/1:0,159:159:99:1.00	1/1:1,182:183:99:0.99	0/0:84,0:84:99:0.00	0/1:72,77:149:99:0.52	1/1:2,276:278:99:0.99	0/1:49,73:122:99:0.60	0/1:33,37:70:99:0.53	1/1:1,116:117:99:0.99	1/1:1,203:204:99:1.00	1/1:1,273:274:99:1.00	0/0:129,0:129:99:0.00	0/1:113,83:196:99:0.42	1/1:0,163:163:99:1.00	0/1:73,78:151:99:0.52	0/1:94,150:244:99:0.61	1/1:0,9:9:22:1.00	1/1:1,242:243:99:1.00	1/1:1,236:237:99:1.00	0/0:291,2:293:99:0.01	0/1:78,80:158:99:0.51	1/1:0,130:130:99:1.00	0/1:74,39:113:99:0.35	./.:1,0:1:.:0.00	0/1:40,37:77:99:0.48	1/1:2,233:235:99:0.99	1/1:0,145:145:99:1.00	1/1:0,178:178:99:1.00	0/0:181,0:181:99:0.00	0/1:123,88:211:99:0.42	1/1:2,170:172:99:0.99	1/1:0,60:60:92:1.00	1/1:0,33:33:62:1.00	1/1:0,60:60:92:1.00	1/1:0,64:64:96:1.00	1/1:0,15:15:34:1.00	1/1:0,23:23:47:1.00	1/1:0,11:11:26:1.00	1/1:0,45:45:77:1.00	1/1:0,123:123:99:1.00	1/1:0,48:48:80:1.00	1/1:0,26:26:52:1.00	1/1:0,21:21:44:1.00	1/1:0,50:50:82:1.00	1/1:0,54:54:87:1.00	1/1:0,48:48:80:1.00	1/1:0,61:61:93:1.00	./.:0,0:0:.:.
SL4.0ch01	43892158	HRB-004	G	T	990	PASS	NS=90;DP=13706;AC=77;AN=180	GT:AD:DP:GQ:AB	1/1:0,199:199:99:1.00	0/0:164,2:166:99:0.01	0/0:102,1:103:99:0.01	1/1:1,250:251:99:1.00	0/0:147,0:147:99:0.00	0/0:284,0:284:99:0.00	0/0:272,0:272:99:0.00	1/1:0,265:265:99:1.00	0/0:108,1:109:99:0.01	1/1:2,224:226:99:0.99	1/1:1,133:134:99:0.99	0/0:262,2:264:99:0.01	1/1:1,119:120:99:0.99	0/0:121,0:121:99:0.00	0/0:300,1:301:99:0.00	1/1:0,212:212:99:1.00	0/0:152,0:152:99:0.00	0/0:115,0:115:99:0.00	0/0:137,0:137:99:0.00	1/1:0,88:88:99:1.00	0/0:204,0:204:99:0.00	1/1:0,189:189:99:1.00	1/1:0,93:93:99:1.00	./.:2,0:2:.:0.00	0/0:228,1:229:99:0.00	1/1:2,162:164:99:0.99	0/0:173,2:175:99:0.01	0/0:43,0:43:88:0.00	1/1:1,308:309:99:1.00	0/0:72,0:72:99:0.00	0/0:310,3:313:99:0.01	0/0:106,0:106:99:0.00	1/1:1,208:209:99:1.00	0/0:136,1:137:99:0.01	1/1:2,133:135:99:0.99	1/1:0,161:161:99:1.00	0/0:147,1:148:99:0.01	1/1:0,74:74:99:1.00	0/0:77,1:78:99:0.01	0/0:148,0:148:99:0.00	0/1:71,83:154:99:0.54	0/1:163,169:332:99:0.51	1/1:0,144:144:99:1.00	0/1:102,94:196:99:0.48	0/1:139,96:235:99:0.41	1/1:0,84:84:99:1.00	0/0:123,1:124:99:0.01	./.:1,0:1:.:0.00	0/0:219,0:219:99:0.00	0/1:41,78:119:99:0.66	0/1:154,132:286:99:0.46	1/1:1,189:190:99:0.99	0/1:74,69:143:99:0.48	0/1:104,87:191:99:0.46	1/1:0,134:134:99:1.00	0/0:74,2:76:93:0.03	0/0:179,5:184:99:0.03	0/1:85,95:180:99:0.53	0/1:95,96:191:99:0.50	1/1:0,95:95:99:1.00	0/1:62,59:121:99:0.49	0/1:212,237:449:99:0.53	1/1:1,146:147:99:0.99	0/0:143,0:143:99:0.00	0/0:8,0:8:23:0.00	0/1:120,112:232:99:0.48	0/1:50,86:136:99:0.63	1/1:0,220:220:99:1.00	0/1:47,53:100:99:0.53	0/1:42,46:88:99:0.52	1/1:0,221:221:99:1.00	./.:0,0:0:.:.	0/0:179,1:180:99:0.01	0/0:135,1:136:99:0.01	0/1:31,34:65:99:0.52	0/1:89,123:212:99:0.58	1/1:0,83:83:99:1.00	0/1:72,80:152:99:0.53	0/1:73,84:157:99:0.54	0/0:12,0:12:33:0.00	./.:1,2:3:.:0.67	./.:7,0:7:.:0.00	0/1:23,18:41:99:0.44	0/0:64,0:64:99:0.00	0/1:23,36:59:99:0.61	0/0:77,0:77:99:0.00	0/1:60,30:90:99:0.33	0/0:23,1:24:38:0.04	0/1:72,99:171:99:0.58	0/0:46,0:46:92:0.00	0/1:48,44:92:99:0.48	0/0:52,1:53:83:0.02	0/1:21,34:55:99:0.62	0/0:62,0:62:99:0.00	0/1:23,42:65:99:0.65	./.:0,2:2:.:1.00
SL4.0ch01	57051738	HRB-005	C	CAT	990	PASS	NS=92;DP=14005;AC=46;AN=184	GT:AD:DP:GQ:AB	0/0:207,2:209:99:0.01	0/0:194,2:196:99:0.01	0/0:122,0:122:99:0.00	0/0:233,1:234:99:0.00	0/0:87,0:87:99:0.00	0/0:117,0:117:99:0.00	0/0:225,0:225:99:0.00	0/0:209,3:212:99:0.01	1/1:0,135:135:99:1.00	1/1:1,116:117:99:0.99	1/1:2,223:225:99:0.99	0/0:148,0:148:99:0.00	0/0:304,2:306:99:0.01	0/0:100,0:100:99:0.00	0/0:179,1:180:99:0.01	0/0:59,0:59:97:0.00	0/0:199,0:199:99:0.00	0/0:130,1:131:99:0.01	0/0:144,2:146:99:0.01	0/0:102,0:102:99:0.00	1/1:0,146:146:99:1.00	1/1:3,225:228:99:0.99	1/1:1,267:268:99:1.00	./.:1,0:1:.:0.00	0/0:135,0:135:99:0.00	0/0:186,0:186:99:0.00	0/0:193,3:196:99:0.02	0/0:225,1:226:99:0.00	0/0:231,1:232:99:0.00	0/0:76,0:76:99:0.00	0/0:188,0:188:99:0.00	0/0:94,1:95:99:0.01	0/0:105,1:106:99:0.01	1/1:1,256:257:99:1.00	1/1:1,247:248:99:1.00	1/1:0,116:116:99:1.00	0/0:215,3:218:99:0.01	0/0:135,1:136:99:0.01	0/0:78,0:78:99:0.00	0/1:92,79:171:99:0.46	0/1:140,128:268:99:0.48	0/0:105,0:105:99:0.00	0/1:118,98:216:99:0.45	0/0:357,1:358:99:0.00	0/1:124,87:211:99:0.41	0/0:128,2:130:99:0.02	0/0:174,1:175:99:0.01	./.:1,1:2:.:0.50	0/1:93,123:216:99:0.57	0/1:92,113:205:99:0.55	0/0:69,0:69:99:0.00	0/1:55,62:117:99:0.53	0/0:112,1:113:99:0.01	0/1:60,34:94:99:0.36	0/0:218,2:220:99:0.01	0/0:208,1:209:99:0.00	0/1:77,76:153:99:0.50	0/1:215,210:425:99:0.49	0/0:224,1:225:99:0.00	0/1:60,67:127:99:0.53	0/0:308,0:308:99:0.00	0/1:120,131:251:99:0.52	0/0:100,0:100:99:0.00	0/0:127,1:128:99:0.01	./.:2,2:4:.:0.50	0/1:128,133:261:99:0.51	0/0:160,1:161:99:0.01	0/1:40,36:76:99:0.47	0/0:144,1:145:99:0.01	0/1:42,61:103:99:0.59	0/0:285,1:286:99:0.00	./.:0,1:1:.:1.00	0/0:191,2:193:99:0.01	0/1:127,106:233:99:0.45	0/1:150,111:261:99:0.43	0/0:165,0:165:99:0.00	0/1:71,93:164:99:0.57	0/0:131,2:133:99:0.02	0/1:71,80:151:99:0.53	0/0:24,0:24:52:0.00	0/1:13,13:26:99:0.50	0/0:66,0:66:99:0.00	0/1:49,19:68:98:0.28	0/0:73,0:73:99:0.00	0/1:19,34:53:99:0.64	0/0:53,0:53:91:0.00	0/1:8,9:17:86:0.53	0/0:25,0:25:54:0.00	0/1:23,5:28:21:0.18	0/0:38,0:38:73:0.00	0/1:17,15:32:99:0.47	0/0:28,0:28:58:0.00	0/1:51,14:65:59:0.22	0/0:27,0:27:57:0.00	0/1:20,27:47:99:0.57	0/1:9,7:16:75:0.44
SL4.0ch01	72978130	HRB-006	T	A	990	PASS	NS=92;DP=20975;AC=46;AN=184	GT:AD:DP:GQ:AB	0/0:272,0:272:99:0.00	0/0:383,2:385:99:0.01	1/1:2,244:246:99:0.99	0/0:496,0:496:99:0.00	0/0:174,0:174:99:0.00	0/0:10,0:10:27:0.00	0/0:256,1:257:99:0.00	0/0:280,1:281:99:0.00	1/1:0,199:199:99:1.00	1/1:1,353:354:99:1.00	0/0:385,1:386:99:0.00	0/0:416,2:418:99:0.00	0/0:381,1:382:99:0.00	0/0:259,1:260:99:0.00	1/1:0,281:281:99:1.00	0/0:170,0:170:99:0.00	0/0:200,1:201:99:0.00	0/0:153,1:154:99:0.01	0/0:205,1:206:99:0.00	0/0:206,2:208:99:0.01	1/1:2,335:337:99:0.99	1/1:3,467:470:99:0.99	0/0:135,0:135:99:0.00	./.:1,2:3:.:0.67	0/0:270,0:270:99:0.00	0/0:349,2:351:99:0.01	0/0:322,2:324:99:0.01	1/1:0,258:258:99:1.00	0/0:259,2:261:99:0.01	0/0:161,0:161:99:0.00	0/0:296,1:297:99:0.00	0/0:197,2:199:99:0.01	0/0:141,0:141:99:0.00	1/1:0,274:274:99:1.00	1/1:1,176:177:99:0.99	0/0:267,0:267:99:0.00	0/0:259,0:259:99:0.00	0/0:215,1:216:99:0.00	0/0:192,0:192:99:0.00	1/1:1,306:307:99:1.00	0/1:107,113:220:99:0.51	0/0:229,1:230:99:0.00	0/0:162,0:162:99:0.00	0/0:219,2:221:99:0.01	0/1:121,140:261:99:0.54	0/0:198,0:198:99:0.00	0/0:313,1:314:99:0.00	./.:0,5:5:.:1.00	1/1:0,378:378:99:1.00	0/1:106,144:250:99:0.58	0/0:173,0:173:99:0.00	0/0:297,5:302:99:0.02	0/0:237,3:240:99:0.01	0/1:138,184:322:99:0.57	0/0:196,0:196:99:0.00	0/0:391,0:391:99:0.00	1/1:2,240:242:99:0.99	0/1:183,165:348:99:0.47	0/0:374,1:375:99:0.00	0/0:155,3:158:99:0.02	0/0:311,0:311:99:0.00	0/1:124,117:241:99:0.49	0/0:345,5:350:99:0.01	0/0:324,1:325:99:0.00	1/1:0,10:10:25:1.00	0/1:138,121:259:99:0.47	0/0:307,0:307:99:0.00	0/0:434,2:436:99:0.00	0/0:127,0:127:99:0.00	0/1:79,70:149:99:0.47	0/0:254,1:255:99:0.00	./.:0,0:0:.:.	0/0:229,1:230:99:0.00	1/1:0,274:274:99:1.00	0/1:133,107:240:99:0.45	0/0:418,2:420:99:0.00	0/0:154,1:155:99:0.01	0/0:256,2:258:99:0.01	0/1:7,9:16:75:0.56	0/0:41,0:41:82:0.00	0/1:73,82:155:99:0.53	0/0:155,1:156:99:0.01	0/1:42,22:64:99:0.34	0/0:77,1:78:99:0.01	0/1:16,24:40:99:0.60	0/0:146,0:146:99:0.00	0/1:25,34:59:99:0.58	0/0:61,0:61:99:0.00	0/1:63,108:171:99:0.63	0/0:26,0:26:59:0.00	0/1:82,51:133:99:0.38	0/0:64,1:65:92:0.02	0/1:9,30:39:50:0.77	0/0:67,0:67:99:0.00	0/1:38,48:86:99:0.56	./.:0,0:0:.:.
SL4.0ch01	83636914	HRB-007	G	A	990	PASS	NS=91;DP=22207;AC=61;AN=182	GT:AD:DP:GQ:AB	0/0:470,1:471:99:0.00	0/0:414,1:415:99:0.00	1/1:1,245:246:99:1.00	1/1:0,206:206:99:1.00	1/1:2,220:222:99:0.99	0/0:303,0:303:99:0.00	0/0:250,0:250:99:0.00	0/0:339,3:342:99:0.01	0/0:215,1:216:99:0.00	0/0:238,1:239:99:0.00	0/0:178,2:180:99:0.01	0/0:283,1:284:99:0.00	0/0:409,1:410:99:0.00	0/0:207,1:208:99:0.00	1/1:0,215:215:99:1.00	1/1:0,140:140:99:1.00	1/1:1,303:304:99:1.00	0/0:202,0:202:99:0.00	0/0:339,2:341:99:0.01	0/0:191,2:193:99:0.01	0/0:153,0:153:99:0.00	0/0:262,3:265:99:0.01	0/0:278,0:278:99:0.00	./.:0,0:0:.:.	0/0:339,0:339:99:0.00	0/0:531,3:534:99:0.01	0/0:186,2:188:99:0.01	1/1:0,175:175:99:1.00	1/1:2,257:259:99:0.99	1/1:0,191:191:99:1.00	0/0:320,2:322:99:0.01	0/0:178,2:180:99:0.01	0/0:256,1:257:99:0.00	0/0:280,0:280:99:0.00	0/0:269,2:271:99:0.01	0/0:192,0:192:99:0.00	0/0:303,4:307:99:0.01	0/1:176,148:324:99:0.46	0/0:131,1:132:99:0.01	0/1:187,175:362:99:0.48	0/1:180,228:408:99:0.56	0/0:382,3:385:99:0.01	0/0:256,1:257:99:0.00	0/1:166,173:339:99:0.51	0/0:199,1:200:99:0.01	0/1:289,202:491:99:0.41	0/0:197,1:198:99:0.01	./.:1,0:1:.:0.00	0/1:154,165:319:99:0.52	0/1:67,97:164:99:0.59	0/0:463,2:465:99:0.00	0/0:226,6:232:99:0.03	0/1:145,127:272:99:0.47	0/0:313,1:314:99:0.00	0/1:127,126:253:99:0.50	0/0:236,3:239:99:0.01	0/1:198,206:404:99:0.51	0/1:87,72:159:99:0.45	0/0:270,1:271:99:0.00	0/0:151,0:151:99:0.00	0/1:151,99:250:99:0.40	0/0:167,2:169:99:0.01	0/1:69,76:145:99:0.52	0/0:230,0:230:99:0.00	0/1:5,4:9:50:0.44	0/1:317,335:652:99:0.51	0/0:496,1:497:99:0.00	0/0:215,0:215:99:0.00	0/1:240,193:433:99:0.45	0/0:82,0:82:99:0.00	0/1:84,181:265:99:0.68	./.:0,2:2:.:1.00	0/0:176,0:176:99:0.00	0/1:205,167:372:99:0.45	0/1:172,126:298:99:0.42	0/0:540,3:543:99:0.01	0/0:244,1:245:99:0.00	0/1:101,102:203:99:0.50	0/0:236,0:236:99:0.00	1/1:0,136:136:99:1.00	0/1:25,16:41:99:0.39	1/1:0,16:16:40:1.00	0/1:43,18:61:99:0.30	1/1:0,73:73:99:1.00	0/1:67,124:191:99:0.65	1/1:1,103:104:99:0.99	0/1:74,25:99:99:0.25	1/1:0,111:111:99:1.00	./.:8,2:10:.:0.20	1/1:0,45:45:86:1.00	0/1:43,16:59:86:0.27	1/1:0,82:82:99:1.00	0/1:37,41:78:99:0.53	1/1:1,109:110:99:0.99	0/1:30,21:51:99:0.41	./.:0,0:0:.:.

… (the rest is in the original file)
```

## RP26-03\_plate\_layout.csv

[Open the file](inputs/RP26-03_plate_layout.csv) · CSV table, 7 KB

| plate\_id | well | vcf\_sample | entry | well\_type | replicate | input\_ng | dna\_lot | i7\_index | comment |
|---|---|---|---|---|---|---|---|---|---|
| RP26-03 | A01 | RP26-03\_A01 | HRL-014 | Inbred | 1 | 10.0 | RM-25-361 | UDP0001 |   |
| RP26-03 | B01 | RP26-03\_B01 | HRL-022 | Inbred | 1 | 10.0 | RM-25-413 | UDP0002 |   |
| RP26-03 | C01 | RP26-03\_C01 | HRL-031 | Inbred | 1 | 10.0 | RM-26-109 | UDP0003 |   |
| RP26-03 | D01 | RP26-03\_D01 | HRL-038 | Inbred | 1 | 10.0 | RM-26-414 | UDP0004 |   |
| RP26-03 | E01 | RP26-03\_E01 | HRL-045 | Inbred | 1 | 10.0 | RM-26-282 | UDP0005 |   |
| RP26-03 | F01 | RP26-03\_F01 | HRL-057 | Inbred | 1 | 10.0 | RM-25-300 | UDP0006 |   |
| RP26-03 | G01 | RP26-03\_G01 | HRL-063 | Inbred | 1 | 10.0 | RM-25-345 | UDP0007 |   |
| RP26-03 | H01 | RP26-03\_H01 | HRL-071 | Inbred | 1 | 10.0 | RM-26-211 | UDP0008 |   |
| RP26-03 | A02 | RP26-03\_A02 | HRL-080 | Inbred | 1 | 10.0 | RM-26-481 | UDP0009 |   |
| RP26-03 | B02 | RP26-03\_B02 | HRL-088 | Inbred | 1 | 10.0 | RM-26-121 | UDP0010 |   |
| RP26-03 | C02 | RP26-03\_C02 | HRL-096 | Inbred | 1 | 10.0 | RM-25-208 | UDP0011 |   |
| RP26-03 | D02 | RP26-03\_D02 | HRL-103 | Inbred | 1 | 10.0 | RM-25-249 | UDP0012 |   |
| RP26-03 | E02 | RP26-03\_E02 | HRL-014 | Inbred | 2 | 10.0 | RM-25-361 | UDP0013 |   |
| RP26-03 | F02 | RP26-03\_F02 | HRL-022 | Inbred | 2 | 10.0 | RM-25-413 | UDP0014 |   |
| RP26-03 | G02 | RP26-03\_G02 | HRL-031 | Inbred | 2 | 10.0 | RM-26-109 | UDP0015 |   |
| RP26-03 | H02 | RP26-03\_H02 | HRL-038 | Inbred | 2 | 10.0 | RM-26-414 | UDP0016 |   |
| RP26-03 | A03 | RP26-03\_A03 | HRL-045 | Inbred | 2 | 10.0 | RM-26-282 | UDP0017 |   |
| RP26-03 | B03 | RP26-03\_B03 | HRL-057 | Inbred | 2 | 10.0 | RM-25-300 | UDP0018 |   |
| RP26-03 | C03 | RP26-03\_C03 | HRL-063 | Inbred | 2 | 10.0 | RM-25-345 | UDP0019 |   |
| RP26-03 | D03 | RP26-03\_D03 | HRL-071 | Inbred | 2 | 10.0 | RM-26-211 | UDP0020 |   |
| RP26-03 | E03 | RP26-03\_E03 | HRL-080 | Inbred | 2 | 10.0 | RM-26-481 | UDP0021 |   |
| RP26-03 | F03 | RP26-03\_F03 | HRL-088 | Inbred | 2 | 10.0 | RM-26-121 | UDP0022 | Re-quantified 26 Aug (Qubit) |
| RP26-03 | G03 | RP26-03\_G03 | HRL-096 | Inbred | 2 | 10.0 | RM-25-208 | UDP0023 |   |
| RP26-03 | H03 | RP26-03\_H03 | NTC | NTC | 1 | 0.0 | Water W-2231 | UDP0024 |   |
| RP26-03 | A04 | RP26-03\_A04 | HRL-103 | Inbred | 2 | 10.0 | RM-25-249 | UDP0025 |   |
| RP26-03 | B04 | RP26-03\_B04 | HRL-014 | Inbred | 3 | 10.0 | RM-25-361 | UDP0026 |   |
| RP26-03 | C04 | RP26-03\_C04 | HRL-022 | Inbred | 3 | 10.0 | RM-25-413 | UDP0027 |   |
| RP26-03 | D04 | RP26-03\_D04 | HRL-031 | Inbred | 3 | 10.0 | RM-26-109 | UDP0028 |   |
| RP26-03 | E04 | RP26-03\_E04 | HRL-038 | Inbred | 3 | 10.0 | RM-26-414 | UDP0029 |   |
| RP26-03 | F04 | RP26-03\_F04 | HRL-045 | Inbred | 3 | 10.0 | RM-26-282 | UDP0030 |   |
| RP26-03 | G04 | RP26-03\_G04 | HRL-057 | Inbred | 3 | 10.0 | RM-25-300 | UDP0031 |   |
| RP26-03 | H04 | RP26-03\_H04 | HRL-063 | Inbred | 3 | 10.0 | RM-25-345 | UDP0032 |   |
| RP26-03 | A05 | RP26-03\_A05 | HRL-071 | Inbred | 3 | 10.0 | RM-26-211 | UDP0033 |   |
| RP26-03 | B05 | RP26-03\_B05 | HRL-080 | Inbred | 3 | 10.0 | RM-26-481 | UDP0034 |   |
| RP26-03 | C05 | RP26-03\_C05 | HRL-088 | Inbred | 3 | 10.0 | RM-26-121 | UDP0035 |   |
| RP26-03 | D05 | RP26-03\_D05 | HRL-096 | Inbred | 3 | 10.0 | RM-25-208 | UDP0036 |   |
| RP26-03 | E05 | RP26-03\_E05 | HRL-103 | Inbred | 3 | 10.0 | RM-25-249 | UDP0037 |   |
| RP26-03 | F05 | RP26-03\_F05 | HRF-207 | F1 hybrid | 1 | 10.0 | RM-26-322 | UDP0038 |   |
| RP26-03 | G05 | RP26-03\_G05 | HRF-211 | F1 hybrid | 1 | 10.0 | RM-26-259 | UDP0039 |   |
| RP26-03 | H05 | RP26-03\_H05 | HRF-218 | F1 hybrid | 1 | 10.0 | RM-26-151 | UDP0040 |   |
| RP26-03 | A06 | RP26-03\_A06 | HRF-224 | F1 hybrid | 1 | 10.0 | RM-25-118 | UDP0041 |   |
| RP26-03 | B06 | RP26-03\_B06 | HRF-230 | F1 hybrid | 1 | 10.0 | RM-25-101 | UDP0042 |   |
| RP26-03 | C06 | RP26-03\_C06 | HRF-236 | F1 hybrid | 1 | 10.0 | RM-26-119 | UDP0043 |   |
| RP26-03 | D06 | RP26-03\_D06 | HRF-241 | F1 hybrid | 1 | 10.0 | RM-26-158 | UDP0044 | Seal lifted slightly, no visible loss |
| RP26-03 | E06 | RP26-03\_E06 | HRF-249 | F1 hybrid | 1 | 10.0 | RM-26-488 | UDP0045 |   |
| RP26-03 | F06 | RP26-03\_F06 | HRF-207 | F1 hybrid | 2 | 10.0 | RM-26-322 | UDP0046 |   |
| RP26-03 | G06 | RP26-03\_G06 | HRF-211 | F1 hybrid | 2 | 10.0 | RM-26-259 | UDP0047 |   |
| RP26-03 | H06 | RP26-03\_H06 | NTC | NTC | 2 | 0.0 | Water W-2231 | UDP0048 |   |
| RP26-03 | A07 | RP26-03\_A07 | HRF-218 | F1 hybrid | 2 | 10.0 | RM-26-151 | UDP0049 |   |
| RP26-03 | B07 | RP26-03\_B07 | HRF-224 | F1 hybrid | 2 | 10.0 | RM-25-118 | UDP0050 |   |
| RP26-03 | C07 | RP26-03\_C07 | HRF-230 | F1 hybrid | 2 | 10.0 | RM-25-101 | UDP0051 |   |
| RP26-03 | D07 | RP26-03\_D07 | HRF-236 | F1 hybrid | 2 | 10.0 | RM-26-119 | UDP0052 |   |
| RP26-03 | E07 | RP26-03\_E07 | HRF-241 | F1 hybrid | 2 | 10.0 | RM-26-158 | UDP0053 |   |
| RP26-03 | F07 | RP26-03\_F07 | HRF-249 | F1 hybrid | 2 | 10.0 | RM-26-488 | UDP0054 |   |
| RP26-03 | G07 | RP26-03\_G07 | HRF-207 | F1 hybrid | 3 | 10.0 | RM-26-322 | UDP0055 |   |
| RP26-03 | H07 | RP26-03\_H07 | HRF-211 | F1 hybrid | 3 | 10.0 | RM-26-259 | UDP0056 |   |
| RP26-03 | A08 | RP26-03\_A08 | HRF-218 | F1 hybrid | 3 | 10.0 | RM-26-151 | UDP0057 |   |
| RP26-03 | B08 | RP26-03\_B08 | HRF-224 | F1 hybrid | 3 | 10.0 | RM-25-118 | UDP0058 |   |
| RP26-03 | C08 | RP26-03\_C08 | HRF-230 | F1 hybrid | 3 | 10.0 | RM-25-101 | UDP0059 |   |

… (37 more rows in the original file)

## SVP-2026-014\_verification\_plan.docx

[Open the file](inputs/SVP-2026-014_verification_plan.docx) · Word document, 40 KB

**Software Verification Plan SVP-2026-014**

AmpSeer genotype caller: version 3.2.4 to version 3.4.0, HRS-TOM96 tomato panel

| **Change request**    | CR-2026-0187                                                                                                                  |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **System**            | AmpSeer (Brightmoor Informatics), command-line genotype caller, server GNB-SEQ02                                              |
| **Current version**   | 3.2.4, in production since 17 February 2025                                                                                   |
| **Candidate version** | 3.4.0, installed in the validation environment 24 July 2026                                                                   |
| **Methods affected**  | TM-GEN-012 Hybrid purity of tomato seed lots; TM-GEN-015 Trait genotype of tomato seed lots (both within ISO/IEC 17025 scope) |
| **Prepared by**       | G. Delgado, Genotyping Methods Lead                                                                                           |
| **Approved by**       | K. Henderson, Director of Laboratory Operations, 20 August 2026                                                               |

#### 1 Purpose

To establish whether AmpSeer 3.4.0, run at the supplier's default settings, may replace 3.2.4 for reportable tomato genotypes. The supplier has announced the end of support for 3.2.x on 31 December 2026.

#### 2 Test material

Reference plate RP26-03 is to be prepared and sequenced (2 x 150 bp) on 27 August 2026. One set of FASTQ files is to be processed by both versions, so that any difference between the two outputs is due to the software.

| **Well type** | **Wells** | **Content**                                       |
|---------------|-----------|---------------------------------------------------|
| Inbred        | 36        | 12 inbred lines, 3 replicates each, 10 ng         |
| F1 hybrid     | 40        | 8 F1 hybrids, 5 replicates each, 10 ng            |
| Low input     | 16        | HRL-045 and HRF-224, 8 replicates each, 2 ng      |
| NTC           | 4         | No-template control, positions H03, H06, H09, H12 |

Reference genotypes are those in RM-TOM96-GT issue 3. Marker definitions are those in PM-TOM96 issue 4. Class T markers are trait-linked and are reported individually to customers; Class B markers are background markers used for hybrid purity.

#### 3 Definitions and rules of calculation

- Standard wells are the Inbred and F1 hybrid wells (76).

- A standard well with a call rate below 80% under the current version is a laboratory failure. It is excluded from the calculations for both versions and recorded in the report. The remaining standard wells are the included standard wells.

- A called genotype is any GT other than ./. in the VCF as delivered. No further filter is applied.

- Genotypes marked NE in the reference count towards call rate but not towards any comparison with the reference.

- Percentages are reported to two decimals and compared with the limits before rounding.

- All criteria are calculated for both versions, except AC-8 and AC-9, which concern the candidate only. The results for 3.2.4 are for comparison; the decision rests on 3.4.0.

#### 4 Acceptance criteria

| **No.** | **Criterion**              | **Calculation**                                                                                                                                                                                        | **Limit**                                               |
|---------|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| AC-1    | Overall call rate          | Called genotypes / (included standard wells x 96 markers)                                                                                                                                              | ≥ 97.0%                                                 |
| AC-2    | Genotype concordance       | Called genotypes equal to the reference / called genotypes with an established reference                                                                                                               | ≥ 99.5%                                                 |
| AC-3    | Heterozygote sensitivity   | Reference heterozygotes called heterozygous / reference heterozygotes with a called genotype                                                                                                           | ≥ 99.0%                                                 |
| AC-4    | Performance of each marker | Call rate and concordance calculated as in AC-1 and AC-2 for each of the 96 markers separately                                                                                                         | Every marker: call rate ≥ 95.0% and concordance ≥ 98.0% |
| AC-5    | Replicate reproducibility  | All pairs of included standard wells of the same entry, pooled: identical genotypes / genotypes called in both wells of the pair. Markers NE for the entry are left out                                | ≥ 99.5%                                                 |
| AC-6    | No-template controls       | Markers with a called genotype in each NTC well                                                                                                                                                        | ≤ 5 of 96 in every NTC well                             |
| AC-7    | Low-input wells (2 ng)     | Call rate and concordance as in AC-1 and AC-2, over the 16 low-input wells                                                                                                                             | Call rate ≥ 95.0% and concordance ≥ 98.5%               |
| AC-8    | Regressed genotypes        | Included standard wells: genotypes called by both versions where the current version equals the reference and the candidate does not / genotypes called by both versions with an established reference | ≤ 0.20%                                                 |
| AC-9    | Output compatibility       | CHROM, POS, REF and ALT of each candidate record against the panel manifest; FORMAT contains GT, AD, DP and GQ                                                                                         | 96 records, all matching; all four fields present       |

AC-9 exists because the LIMS import (interface LIMS-IF-04) identifies each marker by CHROM, POS, REF and ALT and rejects a record that does not match the manifest.

#### 5 Investigation

For each criterion that is not met, the report is to state the markers or wells concerned, the probable cause with the evidence for it, the effect on reportable results, and the action proposed.

Genotypes called by both versions that differ are to be listed individually, for included standard wells and low-input wells, and classed as Corrected (candidate equals reference, current does not), Regressed (the reverse), Neither, or No reference. Genotypes called by only one version are to be counted by marker as Lost (called by the current version only) or Gained (called by the candidate only).

For each record that fails AC-9, both representations are to be listed, with a statement of whether they describe the same alleles.

#### 6 Decision rule

| **Outcome**                   | **Condition**                                                                                                                                                                                                                                 |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A. Accepted                   | All criteria are met.                                                                                                                                                                                                                         |
| B. Accepted with restrictions | The only criteria not met are AC-4 and/or AC-9; no more than 5 markers fail AC-4 and none of them is Class T; and a manifest correction covering every AC-9 mismatch is set out in the report. Markers failing AC-4 are masked in production. |
| C. Not accepted               | Any other result. The current version stays in production. A further configuration or version is subject to a new run of this plan.                                                                                                           |

#### 7 Records

The verification is reported on form FRM-BI-031 as SVR-2026-014. It is accompanied by one workbook holding the criterion results, the results for each marker and each well, the list of differing genotypes and the AC-9 comparison, so that a reviewer can trace every figure in the report.
