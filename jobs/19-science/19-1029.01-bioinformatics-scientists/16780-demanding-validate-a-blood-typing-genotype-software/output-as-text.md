# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Letter\_to\_Corvane\_RedType\_4.1.0.docx

[Open the file](output/Letter_to_Corvane_RedType_4.1.0.docx) · Word document, 40 KB

**Farallon Blood Services**

Bioinformatics, San Francisco

21 April 2026

Leticia Riley  
Applications Support, Corvane Informatics, Inc.  
Emeryville, CA  
support@corvaneinformatics.com

**RedType 4.1.0: two defects we consider Critical, and three requests for explanation**

Dear Ms. Riley,

We have compared RedType 4.1.0 with 3.8.2 on 644 libraries from 620 donors, with licensed serology as the reference. We found two faults that release a wrong phenotype without a warning. That is your definition of Critical (release notes, section 9). We ask for acknowledgment by **23 April**, answers on settings by **28 April**, and a correction or workaround by **21 May**, 30 days from today.

The runs were 3.8.2 with database 2023.2 (2 April 2026), 4.1.0 with 2023.2 (3 April) and 4.1.0 with 2025.1 (7 April), all from one redtype.yaml. Parameters logged for both 4.1.0 runs: call.het_min_fraction 0.20, hom_min_fraction 0.80, min_alt_reads 4, min_baseq 20, min_mapq 20, **min_site_depth 0**; cnv.model rhd-cnn-2025b, min_segments 2; pair.max_alternatives 5; **report.context patient**, schema 4; runtime.seed 1180, threads 16.

**Example cases (counts are variant reads / total reads)**

[TABLE]

##### 1. Duffy allele pairs reversed with database 2025.1 (Critical)

Every donor who was FY\*01/FY\*02N.01 with database 2023.2 became FY\*01N.01/FY\*02 with 2025.1. All 12 were reported Fy(a−b+); all 12 are Fy(a+b−) by serology. Filter reads PASS and notes is empty. The only trace is in alt_pairs. Section 2.3 of your notes says that the pair with the most recently curated allele is reported, whatever its frequency. Here that rule turns a common genotype into a very rare one and reverses two antigens. **Please** report NC when the fitting pairs predict different phenotypes, or rank pairs by frequency. Please also list every other gene and allele in 2025.1 that the rule can affect.

##### 2. Read-depth limit dropped on upgrade; phenotype reported from no reads (Critical)

Our file sets min_depth: 20 under calling. Version 4.1.0 loaded the file without a warning and ran at a limit of 0. Section 5 says existing files load without editing. The new name and default appear only in the section 6 table. In 78 donors a called site had fewer than 20 reads. Version 3.8.2 gave NC for all of them; 4.1.0 gave a phenotype for all, and 22 results in 17 donors were wrong in the 3 April run. Three donors with no GYPB gene were reported U-positive. **Please:**

- honor the 3.x names, or stop with an error on any name that is not recognized;

- never report a phenotype from a site with no reads, and flag possible GYPB deletion;

- say which 3.x names 4.1.0 reads, including the others under calling. Our values equal your defaults, so our log cannot show it;

- restate the 99.9% call rate in section 1 with a limit of 20 reads.

##### 3. Reporting context

report.context was absent from our file and defaulted to patient. Six donors with partial D, all reactive with anti-D, were reported D-negative. We accept that the default is documented. **Please** send the full patient and donor rule sets, confirm that donor reports partial D as positive, and consider making the setting compulsory.

##### 4. RHD model

The model found 7 of 7 known hybrids in our series FR23 but 1 of 5 in our other series. The four missed are FBS-26-0316, 0356, 0510 and 0572. Section 2.2 says that the model was trained on 96 samples from "a customer blood center (series FR23)". **Please** tell us whether these are our samples and under what agreement they were used. Please also give the hybrid detection rate on samples never used in training, and say why these four were missed.

##### 5. Low-fraction JK\*02 reads (3.8.2 and 4.1.0)

Two donors typed Jk(b+) by serology have the variant in 8 to 10% of reads, and both versions report Jk(b−). **Please** tell us whether you know of a variant under the SLC14A1 primers, and add a warning when the variant fraction is between 5 and 20%.

##### Needed by 28 April

If our Board agrees, we will make a further run of 4.1.0 with database 2023.2. Please confirm in writing that this combination is supported with call.min_site_depth 20 and report.context donor, and send the exact file layout for these settings. Please also tell us whether support for 3.8.2 can be extended from 30 June to 30 September 2026.

These findings go to our Change Control Board on 23 April. Output lines and read counts for every affected case can be supplied by sample number. Thank you for your prompt attention.

Yours sincerely,

Adam Alvarado  
Director of Bioinformatics, Farallon Blood Services  
aalvarado@farallonblood.org

## VP-2026-011\_supporting\_workbook.xlsx

[Open the file](output/VP-2026-011_supporting_workbook.xlsx) · Excel workbook, 277 KB

**Sheet: Read me**

| VP-2026-011: supporting workbook for the RedType 4.1.0 validation report |   |
|---|---|
| Change request CC-2026-0044. Analysis of runs A (2 Apr 2026), B (3 Apr) and C (7 Apr). Results are identified by sample number only. |   |
| Sheet | What it holds |
| Criteria | Acceptance criteria A1 to A5 for each run, first and second calculation, and the safety count the criteria do not cover |
| By antigen | Concordance, errors and call rate for each antigen and run. Feeds report Table 4 |
| Discordant results | Every discordant result: serology, run results, read evidence, genotype, cause, and what the SOP does with it |
| Cause summary | The twelve causes, what they mean, how sure we are, and counts per run. Report Table 5 |
| Results | All 644 libraries: serology, runs A, B, C and the predicted result, 14 antigens each |
| Genotypes | Allele names, notes and alternative pairs as printed |
| Low-depth sites | The 87 called sites with fewer than 20 reads and what each run reported |
| RHD structure | Hybrids and pseudogenes: results by repository series, with the training overlap |
| Jk(b) check | The c.838 fault that exists in production today, and the check proposed for it |
| Replicates | Criterion A4 |
| Production impact | Estimates at first-quarter 2026 volume |
| Workload | Reflex capacity, effect of panel lot, and the typing cost of each option |
| Configuration | Settings in force in each run, proposed settings, and a draft configuration file |
| Confirmation run | Pass limits fixed in advance, with space for results |
| Rules applied and assumptions |   |
| • | Serology: any graded reaction, w+ included, is positive. D is positive if IS or IAT reacts. NT is excluded. |
| • | Comparable pairs exclude NC and NT. Call rate uses all 620 donors (618 in the second calculation). Replicates count only for A4. |
| • | DEL and Fyx results stay discordant in both calculations although the genotype is thought to be right. The plan allows only identity failures to be removed. |
| • | The Predicted state is a simulation from run B. No run has been made with those settings. |
| • | Prospective donors (Nov 2025 to Feb 2026) are assumed to have been genotyped in routine production on 3.8.2 as well. BECS must confirm this for the donors named in the report. |
| • | The read evidence file used here (site, depth, variant reads) is assumed to be obtainable for routine runs. The Jk(b) check needs it. |

**Sheet: Criteria**

| Results against the acceptance criteria of VP-2026-011, section 7 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live from the By antigen, Discordant results and Replicates sheets. Run C meets every numerical limit and is still not safe to release: see the last block. |   |   |   |   |   |   |
| First calculation: as produced, 620 donors |   |   |   |   |   |   |
| No. | Criterion | Limit | Run A: 3.8.2 + 2023.2 (production today) | Run B: 4.1.0 + 2023.2 | Run C: 4.1.0 + 2025.1 (proposed) | Predicted: 4.1.0 + 2023.2, corrected settings (not a run) |
| A1 | Overall concordance | 0.99 | 0.9941 | 0.9932 | 0.9909 | 0.9965 |
| A2 | Lowest call rate of any antigen | 0.98 | 0.9597 | 1 | 1 | 0.9597 |
|   | Antigens under the call rate limit | 0 | 9 | 0 | 0 | 9 |
| A3 | Lowest concordance of any antigen | 0.97 | 0.9532 | 0.9758 | 0.9741 | 0.9855 |
|   | Antigen with the lowest concordance |   | D | D | Fyb | D |
| A4 | Replicate agreement | 1 | 1 | 1 | 1 | to be shown |
| A5 | Discordant results, each with a cause assigned | all | 48 | 56 | 75 | 28 |
| Second calculation: after investigation, 618 donors (FBS-26-0543 and FBS-26-0544 removed) |   |   |   |   |   |   |
| No. | Criterion | Limit | Run A: 3.8.2 + 2023.2 (production today) | Run B: 4.1.0 + 2023.2 | Run C: 4.1.0 + 2025.1 (proposed) | Predicted: 4.1.0 + 2023.2, corrected settings (not a run) |
| A1 | Overall concordance | 0.99 | 0.9953 | 0.9944 | 0.9921 | 0.9978 |
| A2 | Lowest call rate of any antigen | 0.98 | 0.9595 | 1 | 1 | 0.9595 |
|   | Antigens under the call rate limit | 0 | 9 | 0 | 0 | 9 |
| A3 | Lowest concordance of any antigen | 0.97 | 0.9531 | 0.9757 | 0.974 | 0.9854 |
|   | Antigen with the lowest concordance |   | D | D | Fyb | D |
| A4 | Replicate agreement | 1 | 1 | 1 | 1 | to be shown |
| A5 | Discordant results, each with a cause assigned | all | 38 | 46 | 65 | 18 |
| What the criteria do not measure: wrong negatives that go to inventory without serology |   |   |   |   |   |   |
|   | Measure |   | Run A: 3.8.2 + 2023.2 (production today) | Run B: 4.1.0 + 2023.2 | Run C: 4.1.0 + 2025.1 (proposed) | Predicted: 4.1.0 + 2023.2, corrected settings (not a run) |
|   | Fya, Fyb, Jka, Jkb, S or s reported NEG, serology POS (618 donors) |   | 2 | 10 | 22 | 2 |
|   | of which caught by the added c.838 read check |   | 2 | 2 | 2 | 2 |
|   | U-negative donors reported U positive |   | 0 | 3 | 3 | 0 |
| Red = limit not met. Green = met. The predicted column is run B with NC applied below 20 reads and partial D donors set to D POS; the confirmation run must show it. |   |   |   |   |   |   |

**Sheet: By antigen**

| Concordance and call rate by antigen |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All figures are live counts of the Results sheet. False negative = software NEG, serology POS. False positive = software POS, serology NEG. Plan limits: call rate 98.0% (A2), concordance 97.0% (A3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Second calculation leaves out FBS-26-0543 and FBS-26-0544 (identity cannot be assured), as the plan requires. No discordant result has been reclassified as concordant. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | As produced (620 donors) |   |   |   |   |   |   | After investigation (618 donors) |   |   |   |   |   |   |
| State | Antigen | Comparable pairs | Concordant | False negative | False positive | Concordance | NC | Call rate | Comparable pairs | Concordant | False negative | False positive | Concordance | NC | Call rate |
| Run A: 3.8.2 + 2023.2 (production today) | D | 620 | 591 | 0 | 29 | 0.9532 | 0 | 1 | 618 | 589 | 0 | 29 | 0.9531 | 0 | 1 |
| Run A: 3.8.2 + 2023.2 (production today) | C | 605 | 603 | 1 | 1 | 0.9967 | 14 | 0.9774 | 603 | 603 | 0 | 0 | 1 | 14 | 0.9773 |
| Run A: 3.8.2 + 2023.2 (production today) | c | 605 | 605 | 0 | 0 | 1 | 14 | 0.9774 | 603 | 603 | 0 | 0 | 1 | 14 | 0.9773 |
| Run A: 3.8.2 + 2023.2 (production today) | E | 609 | 607 | 1 | 1 | 0.9967 | 9 | 0.9855 | 607 | 607 | 0 | 0 | 1 | 9 | 0.9854 |
| Run A: 3.8.2 + 2023.2 (production today) | e | 609 | 607 | 1 | 1 | 0.9967 | 9 | 0.9855 | 607 | 607 | 0 | 0 | 1 | 9 | 0.9854 |
| Run A: 3.8.2 + 2023.2 (production today) | K | 612 | 612 | 0 | 0 | 1 | 7 | 0.9887 | 610 | 610 | 0 | 0 | 1 | 7 | 0.9887 |
| Run A: 3.8.2 + 2023.2 (production today) | k | 613 | 613 | 0 | 0 | 1 | 7 | 0.9887 | 611 | 611 | 0 | 0 | 1 | 7 | 0.9887 |
| Run A: 3.8.2 + 2023.2 (production today) | Fya | 605 | 605 | 0 | 0 | 1 | 15 | 0.9758 | 603 | 603 | 0 | 0 | 1 | 15 | 0.9757 |
| Run A: 3.8.2 + 2023.2 (production today) | Fyb | 602 | 599 | 0 | 3 | 0.995 | 15 | 0.9758 | 600 | 597 | 0 | 3 | 0.995 | 15 | 0.9757 |
| Run A: 3.8.2 + 2023.2 (production today) | Jka | 604 | 604 | 0 | 0 | 1 | 14 | 0.9774 | 602 | 602 | 0 | 0 | 1 | 14 | 0.9773 |
| Run A: 3.8.2 + 2023.2 (production today) | Jkb | 602 | 598 | 3 | 1 | 0.9934 | 14 | 0.9774 | 600 | 598 | 2 | 0 | 0.9967 | 14 | 0.9773 |
| Run A: 3.8.2 + 2023.2 (production today) | S | 595 | 591 | 0 | 4 | 0.9933 | 25 | 0.9597 | 593 | 589 | 0 | 4 | 0.9933 | 25 | 0.9595 |
| Run A: 3.8.2 + 2023.2 (production today) | s | 595 | 593 | 1 | 1 | 0.9966 | 25 | 0.9597 | 593 | 593 | 0 | 0 | 1 | 25 | 0.9595 |
| Run A: 3.8.2 + 2023.2 (production today) | U | 192 | 192 | 0 | 0 | 1 | 25 | 0.9597 | 191 | 191 | 0 | 0 | 1 | 25 | 0.9595 |
| Run A: 3.8.2 + 2023.2 (production today) | All pooled | 8068 | 8020 | 7 | 41 | 0.9941 | 193 | 0.9778 | 8041 | 8003 | 2 | 36 | 0.9953 | 193 | 0.9777 |
| Run B: 4.1.0 + 2023.2 | D | 620 | 605 | 6 | 9 | 0.9758 | 0 | 1 | 618 | 603 | 6 | 9 | 0.9757 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | C | 619 | 615 | 3 | 1 | 0.9935 | 0 | 1 | 617 | 615 | 2 | 0 | 0.9968 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | c | 619 | 618 | 1 | 0 | 0.9984 | 0 | 1 | 617 | 616 | 1 | 0 | 0.9984 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | E | 618 | 615 | 2 | 1 | 0.9951 | 0 | 1 | 616 | 615 | 1 | 0 | 0.9984 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | e | 618 | 616 | 1 | 1 | 0.9968 | 0 | 1 | 616 | 616 | 0 | 0 | 1 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | K | 619 | 618 | 1 | 0 | 0.9984 | 0 | 1 | 617 | 616 | 1 | 0 | 0.9984 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | k | 620 | 620 | 0 | 0 | 1 | 0 | 1 | 618 | 618 | 0 | 0 | 1 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | Fya | 620 | 618 | 0 | 2 | 0.9968 | 0 | 1 | 618 | 616 | 0 | 2 | 0.9968 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | Fyb | 617 | 613 | 1 | 3 | 0.9935 | 0 | 1 | 615 | 611 | 1 | 3 | 0.9935 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | Jka | 618 | 617 | 0 | 1 | 0.9984 | 0 | 1 | 616 | 615 | 0 | 1 | 0.9984 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | Jkb | 615 | 607 | 7 | 1 | 0.987 | 0 | 1 | 613 | 607 | 6 | 0 | 0.9902 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | S | 620 | 613 | 3 | 4 | 0.9887 | 0 | 1 | 618 | 611 | 3 | 4 | 0.9887 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | s | 620 | 615 | 1 | 4 | 0.9919 | 0 | 1 | 618 | 615 | 0 | 3 | 0.9951 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | U | 200 | 197 | 0 | 3 | 0.985 | 0 | 1 | 199 | 196 | 0 | 3 | 0.9849 | 0 | 1 |
| Run B: 4.1.0 + 2023.2 | All pooled | 8243 | 8187 | 26 | 30 | 0.9932 | 0 | 1 | 8216 | 8170 | 21 | 25 | 0.9944 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | D | 620 | 605 | 6 | 9 | 0.9758 | 0 | 1 | 618 | 603 | 6 | 9 | 0.9757 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | C | 619 | 615 | 3 | 1 | 0.9935 | 0 | 1 | 617 | 615 | 2 | 0 | 0.9968 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | c | 619 | 618 | 1 | 0 | 0.9984 | 0 | 1 | 617 | 616 | 1 | 0 | 0.9984 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | E | 618 | 615 | 2 | 1 | 0.9951 | 0 | 1 | 616 | 615 | 1 | 0 | 0.9984 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | e | 618 | 616 | 1 | 1 | 0.9968 | 0 | 1 | 616 | 616 | 0 | 0 | 1 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | K | 619 | 618 | 1 | 0 | 0.9984 | 0 | 1 | 617 | 616 | 1 | 0 | 0.9984 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | k | 620 | 620 | 0 | 0 | 1 | 0 | 1 | 618 | 618 | 0 | 0 | 1 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | Fya | 620 | 607 | 12 | 1 | 0.979 | 0 | 1 | 618 | 605 | 12 | 1 | 0.979 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | Fyb | 617 | 601 | 1 | 15 | 0.9741 | 0 | 1 | 615 | 599 | 1 | 15 | 0.974 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | Jka | 618 | 617 | 0 | 1 | 0.9984 | 0 | 1 | 616 | 615 | 0 | 1 | 0.9984 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | Jkb | 615 | 607 | 7 | 1 | 0.987 | 0 | 1 | 613 | 607 | 6 | 0 | 0.9902 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | S | 620 | 617 | 3 | 0 | 0.9952 | 0 | 1 | 618 | 615 | 3 | 0 | 0.9951 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | s | 620 | 615 | 1 | 4 | 0.9919 | 0 | 1 | 618 | 615 | 0 | 3 | 0.9951 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | U | 200 | 197 | 0 | 3 | 0.985 | 0 | 1 | 199 | 196 | 0 | 3 | 0.9849 | 0 | 1 |
| Run C: 4.1.0 + 2025.1 (proposed) | All pooled | 8243 | 8168 | 38 | 37 | 0.9909 | 0 | 1 | 8216 | 8151 | 33 | 32 | 0.9921 | 0 | 1 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | D | 620 | 611 | 0 | 9 | 0.9855 | 0 | 1 | 618 | 609 | 0 | 9 | 0.9854 | 0 | 1 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | C | 605 | 603 | 1 | 1 | 0.9967 | 14 | 0.9774 | 603 | 603 | 0 | 0 | 1 | 14 | 0.9773 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | c | 605 | 605 | 0 | 0 | 1 | 14 | 0.9774 | 603 | 603 | 0 | 0 | 1 | 14 | 0.9773 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | E | 609 | 607 | 1 | 1 | 0.9967 | 9 | 0.9855 | 607 | 607 | 0 | 0 | 1 | 9 | 0.9854 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | e | 609 | 607 | 1 | 1 | 0.9967 | 9 | 0.9855 | 607 | 607 | 0 | 0 | 1 | 9 | 0.9854 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | K | 612 | 612 | 0 | 0 | 1 | 7 | 0.9887 | 610 | 610 | 0 | 0 | 1 | 7 | 0.9887 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | k | 613 | 613 | 0 | 0 | 1 | 7 | 0.9887 | 611 | 611 | 0 | 0 | 1 | 7 | 0.9887 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | Fya | 605 | 605 | 0 | 0 | 1 | 15 | 0.9758 | 603 | 603 | 0 | 0 | 1 | 15 | 0.9757 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | Fyb | 602 | 599 | 0 | 3 | 0.995 | 15 | 0.9758 | 600 | 597 | 0 | 3 | 0.995 | 15 | 0.9757 |
| Predicted: 4.1.0 + 2023.2, corrected settings (not a run) | Jka | 604 | 604 | 0 | 0 | 1 | 14 | 0.9774 | 602 | 602 | 0 | 0 | 1 | 14 | 0.9773 |

… (5 more rows in the original file)

**Sheet: Discordant results**

| Record of discordant results (criterion A5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each donor and antigen that disagrees with serology in at least one run. Read evidence is variant reads / total reads. "Gene absent or not read" shows as 0/0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The cause is assigned to the result. Evidence level and full wording are on the Cause summary sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Sample | Antigen | Serology (graded) | Serology | Run A | Run B | Run C | Predicted | Discordant in A | Discordant in B | Discordant in C | Discordant in predicted | Cause no. | Cause | Read evidence |
| 1 | FBS-26-0007 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 6 | RHD hybrid not seen by 3.8.2 only | RHD\_809 0/2; RHD\_1227 0/4; RHD\_ins37 0/3 |
| 2 | FBS-26-0008 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 5 | RHD pseudogene not seen by 3.8.2 | RHD\_809 0/61; RHD\_1227 0/104; RHD\_ins37 102/102 |
| 3 | FBS-26-0018 | Fyb | 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 9 | Weak Fyb (Fyx): below the limit of serology | ACKR1\_-67 1/152; ACKR1\_125 78/159; ACKR1\_265 62/117 |
| 4 | FBS-26-0030 | c | 3+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | RHCE\_Cc 4/5 |
| 5 | FBS-26-0043 | Fya | 0 | NEG | NC | POS | POS | NC |   | Y | Y |   | 2 | Depth limit not applied | ACKR1\_-67 1/187; ACKR1\_125 3/3 |
| 6 | FBS-26-0043 | Fyb | 4+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | ACKR1\_-67 1/187; ACKR1\_125 3/3; ACKR1\_265 0/198 |
| 7 | FBS-26-0044 | D | IS 0, IAT 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 8 | DEL: below the limit of serology | RHD\_809 0/87; RHD\_1227 53/54; RHD\_ins37 0/75 |
| 8 | FBS-26-0046 | S | 0 | NEG | POS | POS | NEG | POS | Y | Y |   | Y | 10 | S silenced (GYPB\*P2) not recognized | GYPB\_143 109/218; GYPB\_IVS5+5 91/193 |
| 9 | FBS-26-0047 | Jkb | 4+ | POS | NEG | NEG | NEG | NEG | Y | Y | Y | Y | 11 | JK\*02 allele under-read | SLC14A1\_838 17/173 |
| 10 | FBS-26-0055 | D | IS 0, IAT 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 8 | DEL: below the limit of serology | RHD\_809 0/61; RHD\_1227 98/98; RHD\_ins37 0/105 |
| 11 | FBS-26-0062 | Fya | 4+ | POS | POS | POS | NEG | POS |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 126/242; ACKR1\_125 36/69 |
| 12 | FBS-26-0062 | Fyb | 0 | NEG | NEG | NEG | POS | NEG |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 126/242; ACKR1\_125 36/69; ACKR1\_265 0/274 |
| 13 | FBS-26-0089 | Jkb | 4+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | SLC14A1\_838 3/6 |
| 14 | FBS-26-0091 | Fyb | 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 9 | Weak Fyb (Fyx): below the limit of serology | ACKR1\_-67 0/191; ACKR1\_125 91/183; ACKR1\_265 73/154 |
| 15 | FBS-26-0106 | S | 4+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | GYPB\_143 1/3; GYPB\_IVS5+5 0/210 |
| 16 | FBS-26-0116 | C | 4+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | RHCE\_Cc 2/6 |
| 17 | FBS-26-0117 | s | 0 | NEG | NC | POS | POS | NC |   | Y | Y |   | 3 | GYPB deleted, depth limit not applied | GYPB\_143 0/1; GYPB\_IVS5+5 0/0 |
| 18 | FBS-26-0117 | U | 0 | NEG | NC | POS | POS | NC |   | Y | Y |   | 3 | GYPB deleted, depth limit not applied | GYPB\_143 0/1; GYPB\_IVS5+5 0/0 |
| 19 | FBS-26-0121 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 5 | RHD pseudogene not seen by 3.8.2 | RHD\_809 0/121; RHD\_1227 0/69; RHD\_ins37 43/43 |
| 20 | FBS-26-0129 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 6 | RHD hybrid not seen by 3.8.2 only | RHD\_809 0/2; RHD\_1227 0/1; RHD\_ins37 0/2 |
| 21 | FBS-26-0135 | D | IS 0, IAT 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 8 | DEL: below the limit of serology | RHD\_809 0/101; RHD\_1227 77/77; RHD\_ins37 0/110 |
| 22 | FBS-26-0143 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 5 | RHD pseudogene not seen by 3.8.2 | RHD\_809 0/77; RHD\_1227 0/97; RHD\_ins37 99/100 |
| 23 | FBS-26-0151 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 6 | RHD hybrid not seen by 3.8.2 only | RHD\_809 0/1; RHD\_1227 0/3; RHD\_ins37 0/3 |
| 24 | FBS-26-0167 | s | 0 | NEG | NC | POS | POS | NC |   | Y | Y |   | 3 | GYPB deleted, depth limit not applied | GYPB\_143 0/1; GYPB\_IVS5+5 0/0 |
| 25 | FBS-26-0167 | U | 0 | NEG | NC | POS | POS | NC |   | Y | Y |   | 3 | GYPB deleted, depth limit not applied | GYPB\_143 0/1; GYPB\_IVS5+5 0/0 |
| 26 | FBS-26-0173 | C | 4+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | RHCE\_Cc 3/4 |
| 27 | FBS-26-0182 | S | 0 | NEG | POS | POS | NEG | POS | Y | Y |   | Y | 10 | S silenced (GYPB\*P2) not recognized | GYPB\_143 95/186; GYPB\_IVS5+5 18/44 |
| 28 | FBS-26-0184 | K | 4+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | KEL\_578 2/4 |
| 29 | FBS-26-0193 | Fya | 3+ | POS | POS | POS | NEG | POS |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 110/233; ACKR1\_125 111/218 |
| 30 | FBS-26-0193 | Fyb | 0 | NEG | NEG | NEG | POS | NEG |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 110/233; ACKR1\_125 111/218; ACKR1\_265 0/224 |
| 31 | FBS-26-0194 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 6 | RHD hybrid not seen by 3.8.2 only | RHD\_809 0/0; RHD\_1227 0/3; RHD\_ins37 0/2 |
| 32 | FBS-26-0216 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 6 | RHD hybrid not seen by 3.8.2 only | RHD\_809 0/1; RHD\_1227 0/2; RHD\_ins37 0/0 |
| 33 | FBS-26-0218 | Fya | 0 | NEG | NC | POS | NEG | NC |   | Y |   |   | 2 | Depth limit not applied | ACKR1\_-67 193/195; ACKR1\_125 3/3 |
| 34 | FBS-26-0223 | D | IS 0, IAT 3+ | POS | POS | NEG | NEG | POS |   | Y | Y |   | 4 | Patient rule set in force | RHD\_809 0/1; RHD\_1227 0/112; RHD\_ins37 0/2 |
| 35 | FBS-26-0224 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 5 | RHD pseudogene not seen by 3.8.2 | RHD\_809 0/67; RHD\_1227 0/57; RHD\_ins37 69/69 |
| 36 | FBS-26-0239 | Jkb | 4+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | SLC14A1\_838 3/8 |
| 37 | FBS-26-0240 | Fya | 4+ | POS | POS | POS | NEG | POS |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 92/187; ACKR1\_125 82/156 |
| 38 | FBS-26-0240 | Fyb | 0 | NEG | NEG | NEG | POS | NEG |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 92/187; ACKR1\_125 82/156; ACKR1\_265 0/142 |
| 39 | FBS-26-0241 | Fya | 3+ | POS | POS | POS | NEG | POS |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 58/107; ACKR1\_125 68/127 |
| 40 | FBS-26-0241 | Fyb | 0 | NEG | NEG | NEG | POS | NEG |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 58/107; ACKR1\_125 68/127; ACKR1\_265 0/166 |
| 41 | FBS-26-0270 | S | 0 | NEG | POS | POS | NEG | POS | Y | Y |   | Y | 10 | S silenced (GYPB\*P2) not recognized | GYPB\_143 70/158; GYPB\_IVS5+5 118/263 |
| 42 | FBS-26-0275 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 6 | RHD hybrid not seen by 3.8.2 only | RHD\_809 0/2; RHD\_1227 0/3; RHD\_ins37 0/3 |
| 43 | FBS-26-0277 | Fya | 3+ | POS | POS | POS | NEG | POS |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 77/164; ACKR1\_125 48/98 |
| 44 | FBS-26-0277 | Fyb | 0 | NEG | NEG | NEG | POS | NEG |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 77/164; ACKR1\_125 48/98; ACKR1\_265 1/199 |
| 45 | FBS-26-0309 | s | 0 | NEG | NC | POS | POS | NC |   | Y | Y |   | 3 | GYPB deleted, depth limit not applied | GYPB\_143 0/0; GYPB\_IVS5+5 0/1 |
| 46 | FBS-26-0309 | U | 0 | NEG | NC | POS | POS | NC |   | Y | Y |   | 3 | GYPB deleted, depth limit not applied | GYPB\_143 0/0; GYPB\_IVS5+5 0/1 |
| 47 | FBS-26-0314 | D | IS 0, IAT 3+ | POS | POS | NEG | NEG | POS |   | Y | Y |   | 4 | Patient rule set in force | RHD\_809 0/1; RHD\_1227 0/82; RHD\_ins37 0/2 |
| 48 | FBS-26-0316 | D | IS 0, IAT 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 7 | RHD hybrid missed by both versions | RHD\_809 0/26; RHD\_1227 0/26; RHD\_ins37 0/30 |
| 49 | FBS-26-0320 | D | IS 0, IAT 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 8 | DEL: below the limit of serology | RHD\_809 0/106; RHD\_1227 134/134; RHD\_ins37 0/102 |
| 50 | FBS-26-0326 | Fya | 4+ | POS | POS | POS | NEG | POS |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 58/118; ACKR1\_125 42/96 |
| 51 | FBS-26-0326 | Fyb | 0 | NEG | NEG | NEG | POS | NEG |   |   | Y |   | 1 | Duffy allele pair | ACKR1\_-67 58/118; ACKR1\_125 42/96; ACKR1\_265 1/121 |
| 52 | FBS-26-0327 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 5 | RHD pseudogene not seen by 3.8.2 | RHD\_809 0/71; RHD\_1227 0/77; RHD\_ins37 118/118 |
| 53 | FBS-26-0336 | D | IS 2+, IAT 3+ | POS | POS | NEG | NEG | POS |   | Y | Y |   | 4 | Patient rule set in force | RHD\_809 0/70; RHD\_1227 0/107; RHD\_ins37 0/54 |
| 54 | FBS-26-0340 | Fyb | 0 | NEG | POS | POS | POS | POS | Y | Y | Y | Y | 9 | Weak Fyb (Fyx): below the limit of serology | ACKR1\_-67 0/138; ACKR1\_125 84/166; ACKR1\_265 47/120 |
| 55 | FBS-26-0341 | E | 3+ | POS | NC | NEG | NEG | NC |   | Y | Y |   | 2 | Depth limit not applied | RHCE\_676 1/2 |
| 56 | FBS-26-0347 | D | IS 0, IAT 0 | NEG | POS | NEG | NEG | NEG | Y |   |   |   | 5 | RHD pseudogene not seen by 3.8.2 | RHD\_809 0/95; RHD\_1227 0/117; RHD\_ins37 40/40 |

… (44 more rows and more columns in the original file)

**Sheet: Cause summary**

| Discordant results by cause |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are live from the Discordant results sheet. A donor can have more than one discordant antigen. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Discordant results |   |   |   | Wrong negatives that post directly |   |   |   |
| No. | Cause | Explanation | Where it lies | Confidence | Donors | Run A | Run B | Run C | Predicted | Run A | Run B | Run C | Predicted |
| 1 | Duffy allele pair | Database 2025.1 adds FY\*01N.01. The unphased pair FY\*01N.01/FY\*02 explains the variants as well as FY\*01/FY\*02N.01, and the engine reports the pair with the newest allele. The result is the reverse of the true type. | Software + database | Assured: all 12 donors with this genotype; other pair is listed in alt\_pairs | 12 | 0 | 0 | 24 | 0 | 0 | 0 | 12 | 0 |
| 2 | Depth limit not applied | 4.1.0 does not read min\_depth from our file. call.min\_site\_depth fell to its default of 0, so a site with under 20 reads is reported as the reference allele instead of NC. | Configuration + software default | Assured: log shows limit 0; run A gives NC at the same site | 14 | 0 | 16 | 15 | 0 | 0 | 8 | 8 | 0 |
| 3 | GYPB deleted, depth limit not applied | GYPB whole-gene deletion is not modeled by 4.1.0. With 0 or 1 read the engine reports S- s+ U+. With the depth limit on, all three are NC. | Configuration + software limit | Assured: long-range PCR on file | 3 | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 4 | Patient rule set in force | report.context is not in our file and defaulted to patient. The genotype is right, but the patient rules report partial D as D negative. | Configuration | Assured by log and genotype; that donor rules give POS is to be shown in the confirmation run | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 5 | RHD pseudogene not seen by 3.8.2 | 3.8.2 cannot detect the 37-bp duplication and reports a silent RHD gene as D positive. 4.1.0 reads it correctly. | Limit of 3.8.2 | Assured: Sanger on file | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | RHD hybrid not seen by 3.8.2 only | 3.8.2 has no test for RHD-RHCE hybrids. 4.1.0 finds these eight. | Limit of 3.8.2 | Assured: MLPA on file | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | RHD hybrid missed by both versions | 3.8.2 has no hybrid test; the 4.1.0 neural network called a normal RHD gene. | Limit of 3.8.2 and of 4.1.0 model | Assured: MLPA on file | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 0 | 0 |
| 8 | DEL: below the limit of serology | c.1227G&gt;A (RHD\*01EL.01) gives traces of D that routine anti-D, including the IAT, does not detect. The genotype is accepted as right; the label stays D negative under SOP-IRL-042. | Limit of the reference method | Probable: genotype clear in all 5; no adsorption-elution result on file | 5 | 5 | 5 | 5 | 5 | 0 | 0 | 0 | 0 |
| 9 | Weak Fyb (Fyx): below the limit of serology | c.265C&gt;T (FY\*02W.01) gives very weak Fyb. Two other Fyx donors reacted w+; these three read 0. | Limit of the reference method | Probable: genotype clear in all 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 |
| 10 | S silenced (GYPB\*P2) not recognized | Database 2023.2 lacks GYPB\*03N.04, so c.143T is read as S positive. Database 2025.1 corrects all four. | Limit of database 2023.2 | Assured: Sanger on file | 4 | 4 | 4 | 0 | 4 | 0 | 0 | 0 | 0 |
| 11 | JK\*02 allele under-read | 8 to 10% of reads carry c.838A, against about 50% in other heterozygotes. Both versions need 20%, so the Jkb allele is discarded. A variant under a primer is the likely reason. | Assay + software threshold | Probable: needs Sanger with a second primer pair | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 12 | Sample identity | FBS-26-0543 (well C11) and FBS-26-0544 (D11) match each other's serology on every antigen. Both removed from the second calculation. | Laboratory handling | Exchange assured; the step at which it happened is not known | 2 | 10 | 10 | 10 | 10 | 2 | 2 | 2 | 2 |
|   | Total |   |   |   | 75 | 48 | 56 | 75 | 28 | 4 | 12 | 24 | 4 |
|   | Total without the two donors of cause 12 |   |   |   | 73 | 38 | 46 | 65 | 18 | 2 | 10 | 22 | 2 |

**Sheet: Results**

| Results for all samples, all runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Codes are put on one scale: POS, NEG, NC (no call), NT (not tested). Run A prints + and 0 in the original file. Original run output was not edited. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serology: any graded reaction including w+ is POS; D is POS if either IS or IAT reacts. Predicted block: run B with NC wherever a called site has fewer than 20 reads, and partial D donors set to POS. It is a simulation, not a run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Serology (reference) |   |   |   |   |   |   |   |   |
| Sample | Use | Ancestry (self-reported) | Series | Lot | Accuracy set | Second calculation | D | C | c | E | e | K | k | Fya | Fyb |
| FBS-26-0001 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0002 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0003 | accuracy | Hispanic / Latino | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0004 | accuracy | Hispanic / Latino | FR23 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0005 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0006 | accuracy | European | FR21 | PL-2511 | Y | Y | POS | NEG | POS | POS | NEG | NEG | POS | POS | POS |
| FBS-26-0007 | accuracy | European | FR23 | PL-2511 | Y | Y | NEG | POS | POS | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0008 | accuracy | African American / Black | FR23 | PL-2511 | Y | Y | NEG | NEG | POS | NEG | POS | NEG | POS | NEG | NEG |
| FBS-26-0009 | accuracy | South Asian | FR23 | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | POS | POS |
| FBS-26-0010 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | POS | NEG |
| FBS-26-0011 | accuracy | African American / Black | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0012 | accuracy | European | Prospective | PL-2511 | Y | Y | NEG | NEG | POS | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0013 | accuracy | African American / Black | Prospective | PL-2511 | Y | Y | POS | NEG | POS | POS | POS | NEG | POS | NEG | NEG |
| FBS-26-0014 | accuracy | South Asian | FR21 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0015 | accuracy | South Asian | Prospective | PL-2511 | Y | Y | POS | NEG | POS | POS | POS | NEG | POS | POS | NEG |
| FBS-26-0016 | accuracy | East or Southeast Asian | FR23 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0017 | accuracy | African American / Black | Prospective | PL-2511 | Y | Y | POS | NEG | POS | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0018 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0019 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0020 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0021 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0022 | accuracy | European | FR23 | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0023 | accuracy | European | Prospective | PL-2511 | Y | Y | NEG | POS | POS | NEG | POS | POS | POS | NEG | POS |
| FBS-26-0024 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0025 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | NEG | POS |
| FBS-26-0026 | accuracy | African American / Black | FR21 | PL-2511 | Y | Y | POS | NEG | POS | NEG | POS | NEG | POS | NEG | NEG |
| FBS-26-0027 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0028 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0029 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0030 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | NEG | POS |
| FBS-26-0031 | accuracy | European | FR23 | PL-2511 | Y | Y | POS | NEG | POS | POS | POS | NEG | POS | POS | NEG |
| FBS-26-0032 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | POS | NEG |
| FBS-26-0033 | accuracy | East or Southeast Asian | FR23 | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | POS | NEG |
| FBS-26-0034 | accuracy | East or Southeast Asian | FR23 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0035 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0036 | accuracy | European | Prospective | PL-2511 | Y | Y | NEG | NEG | POS | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0037 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0038 | accuracy | European | Prospective | PL-2511 | Y | Y | NEG | POS | POS | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0039 | accuracy | European | Prospective | PL-2511 | Y | Y | NEG | NEG | POS | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0040 | accuracy | Hispanic / Latino | FR24 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0041 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | POS | NEG |
| FBS-26-0042 | accuracy | Hispanic / Latino | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | POS | NT |
| FBS-26-0043 | accuracy | European | Prospective | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0044 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | NEG | POS | POS | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0045 | accuracy | Hispanic / Latino | Prospective | PL-2511 | Y | Y | POS | POS | POS | POS | POS | NEG | POS | POS | POS |
| FBS-26-0046 | accuracy | African American / Black | FR23 | PL-2511 | Y | Y | POS | NEG | POS | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0047 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0048 | accuracy + precision | Hispanic / Latino | FR24 | PL-2511 | Y | Y | NEG | NEG | POS | NEG | POS | NEG | POS | NEG | NEG |
| FBS-26-0049 | accuracy | European | FR23 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | NEG | POS |
| FBS-26-0050 | accuracy | African American / Black | FR24 | PL-2511 | Y | Y | POS | NEG | POS | NEG | POS | NEG | POS | NEG | NEG |
| FBS-26-0051 | accuracy | East or Southeast Asian | FR24 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | NEG |
| FBS-26-0052 | accuracy | Hispanic / Latino | Prospective | PL-2511 | Y | Y | POS | NEG | POS | POS | NEG | NEG | POS | POS | NEG |
| FBS-26-0053 | accuracy | European | FR21 | PL-2511 | Y | Y | POS | POS | NEG | NEG | POS | NEG | POS | POS | POS |
| FBS-26-0054 | accuracy | European | FR23 | PL-2511 | Y | Y | POS | POS | POS | NEG | POS | POS | POS | POS | POS |
| FBS-26-0055 | accuracy | East or Southeast Asian | Prospective | PL-2511 | Y | Y | NEG | POS | NEG | NEG | POS | NEG | POS | POS | NEG |

… (589 more rows and more columns in the original file)

**Sheet: Genotypes**

| Allele names, notes and alternative pairs as printed by each run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run A prints no allele names for RHCE and no alternative pairs. Yellow: runs B and C differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | RHD A | RHD B | RHD C | RHCE A | RHCE B | RHCE C | KEL A | KEL B | KEL C | FY A | FY B | FY C | JK A | JK B | JK C |
| FBS-26-0001 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0002 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0003 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0004 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0005 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0006 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | ccEE | ccEE | ccEE | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0007 | RHD\*01/RHD\*01N.01 | RHD\*01N.01/RHD-CE(2-9)-D | RHD\*01N.01/RHD-CE(2-9)-D | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0008 | RHD\*01/RHD\*01N.01 | RHD\*01N.01/RHD\*08N.01 | RHD\*01N.01/RHD\*08N.01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0009 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CcEe | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0010 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CcEe | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | NC | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0011 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | NC | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0012 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0013 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | ccEe | ccEe | ccEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0014 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0015 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | ccEe | ccEe | ccEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0016 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0017 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0018 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02W.01 | FY\*01/FY\*02W.01 | FY\*01/FY\*02W.01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0019 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0020 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0021 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0022 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0023 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*01/KEL\*02 | KEL\*01/KEL\*02 | KEL\*01/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0024 | RHD\*01N.01/RHD\*01W.3 | RHD\*01N.01/RHD\*01W.3 | RHD\*01N.01/RHD\*01W.3 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0025 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CcEe | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0026 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | ccee | ccee | ccee | NC | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0027 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0028 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0029 | RHD\*01N.01/RHD\*01W.3 | RHD\*01N.01/RHD\*01W.3 | RHD\*01N.01/RHD\*01W.3 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0030 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | NC | CCEe | CCEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0031 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | ccEe | ccEe | ccEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0032 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CcEe | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0033 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CcEe | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0034 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0035 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0036 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0037 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0038 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0039 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0040 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0041 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CcEe | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0042 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0043 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | NC | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0044 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01EL.01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0045 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | NC | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0046 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0047 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0048 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | RHD\*01N.01/RHD\*01N.01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0049 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | FY\*02/FY\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 | JK\*02/JK\*02 |
| FBS-26-0050 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | ccee | ccee | ccee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | FY\*02N.01/FY\*02N.01 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0051 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0052 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | ccEE | ccEE | ccEE | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0053 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0054 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | Ccee | Ccee | Ccee | KEL\*01/KEL\*02 | KEL\*01/KEL\*02 | KEL\*01/KEL\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | FY\*01/FY\*02 | JK\*01/JK\*01 | JK\*01/JK\*01 | JK\*01/JK\*01 |
| FBS-26-0055 | RHD\*01/RHD\*01N.01 | RHD\*01/RHD\*01N.01 | RHD\*01EL.01/RHD\*01N.01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0056 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CCee | CCee | CCee | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | FY\*02/FY\*02N.01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |
| FBS-26-0057 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | RHD\*01/RHD\*01 | CcEe | CcEe | CcEe | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | KEL\*02/KEL\*02 | FY\*01/FY\*01 | FY\*01/FY\*01 | FY\*01/FY\*01 | JK\*01/JK\*02 | JK\*01/JK\*02 | JK\*01/JK\*02 |

… (587 more rows and more columns in the original file)

**Sheet: Low-depth sites**

| Called sites with fewer than 20 reads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RHD sites are left out: RHD is called from copy number and the depth limit does not apply. Run A reports NC for every row. Runs B and C report a genotype for every row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outcome is judged on the antigens read from that site. Antigens marked NT were not typed and are not judged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Sample | Reads | Reference reads | Variant reads | Genotype A | Genotype B | Genotype C | Antigens | Serology | Run A | Run B | Run C | Wrong in B | Wrong in C | Remark |
| ACKR1\_-67 | FBS-26-0078 | 11 | 0 | 11 | NC | 1/1 | 1/1 | Fya / Fyb | NEG / NEG | NC / NC | NEG / NEG | NEG / NEG |   |   |   |
| ACKR1\_-67 | FBS-26-0140 | 7 | 7 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| ACKR1\_-67 | FBS-26-0364 | 13 | 13 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| ACKR1\_-67 | FBS-26-0559 | 14 | 14 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | POS / POS | NC / NC | POS / POS | POS / POS |   |   |   |
| ACKR1\_125 | FBS-26-0043 | 3 | 0 | 3 | NC | 0/0 | 0/0 | Fya / Fyb | NEG / POS | NC / NC | POS / NEG | POS / NEG | Fya, Fyb | Fya, Fyb |   |
| ACKR1\_125 | FBS-26-0059 | 14 | 14 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | POS / NEG | NC / NC | POS / NEG | POS / NEG |   |   |   |
| ACKR1\_125 | FBS-26-0065 | 9 | 9 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | POS / NEG | NC / NC | POS / NEG | POS / NEG |   |   |   |
| ACKR1\_125 | FBS-26-0069 | 16 | 0 | 16 | NC | 1/1 | 1/1 | Fya / Fyb | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| ACKR1\_125 | FBS-26-0114 | 4 | 4 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | POS / NEG | NC / NC | POS / NEG | POS / NEG |   |   |   |
| ACKR1\_125 | FBS-26-0136 | 7 | 3 | 4 | NC | 0/1 | 0/1 | Fya / Fyb | POS / POS | NC / NC | POS / POS | POS / POS |   |   |   |
| ACKR1\_125 | FBS-26-0175 | 8 | 8 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | POS / NEG | NC / NC | POS / NEG | POS / NEG |   |   |   |
| ACKR1\_125 | FBS-26-0218 | 3 | 0 | 3 | NC | 0/0 | 0/0 | Fya / Fyb | NEG / NEG | NC / NC | POS / NEG | NEG / NEG | Fya |   | Fy(a-b-) in run C matches serology, but by a wrong allele pair built on 3 reads. Run B gave Fy(a+). |
| ACKR1\_125 | FBS-26-0281 | 3 | 3 | 0 | NC | 0/0 | 0/0 | Fya / Fyb | POS / NEG | NC / NC | POS / NEG | POS / NEG |   |   |   |
| ACKR1\_125 | FBS-26-0293 | 9 | 5 | 4 | NC | 0/1 | 0/1 | Fya / Fyb | POS / POS | NC / NC | POS / POS | POS / POS |   |   |   |
| ACKR1\_125 | FBS-26-0331 | 7 | 0 | 7 | NC | 1/1 | 1/1 | Fya / Fyb | NEG / NEG | NC / NC | NEG / NEG | NEG / NEG |   |   |   |
| GYPB\_143 | FBS-26-0023 | 19 | 10 | 9 | NC | 0/1 | 0/1 | S / s / U | POS / POS / NT | NC / NC / NC | POS / POS / POS | POS / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0063 | 9 | 3 | 6 | NC | 0/1 | 0/1 | S / s / U | POS / POS / NT | NC / NC / NC | POS / POS / POS | POS / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0106 | 3 | 2 | 1 | NC | 0/0 | 0/0 | S / s / U | POS / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | S | S |   |
| GYPB\_143 | FBS-26-0117 | 1 | 1 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / NEG / NEG | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | s, U | s, U | GYPB deletion, homozygous (long-range PCR) |
| GYPB\_143 | FBS-26-0139 | 11 | 6 | 5 | NC | 0/1 | 0/1 | S / s / U | POS / POS / POS | NC / NC / NC | POS / POS / POS | POS / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0152 | 19 | 19 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0157 | 18 | 18 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0163 | 3 | 3 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0167 | 1 | 1 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / NEG / NEG | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | s, U | s, U | GYPB deletion, homozygous (long-range PCR) |
| GYPB\_143 | FBS-26-0169 | 7 | 3 | 4 | NC | 0/1 | 0/1 | S / s / U | POS / POS / NT | NC / NC / NC | POS / POS / POS | POS / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0281 | 13 | 13 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0301 | 12 | 12 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / POS | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0309 | 0 | 0 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / NEG / NEG | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | s, U | s, U | GYPB deletion, homozygous (long-range PCR) |
| GYPB\_143 | FBS-26-0315 | 17 | 11 | 6 | NC | 0/1 | 0/1 | S / s / U | POS / POS / NT | NC / NC / NC | POS / POS / POS | POS / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0364 | 3 | 3 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0469 | 4 | 3 | 1 | NC | 0/0 | 0/0 | S / s / U | POS / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | S | S |   |
| GYPB\_143 | FBS-26-0476 | 7 | 7 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0489 | 5 | 5 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0508 | 3 | 3 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / POS | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0514 | 16 | 16 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0548 | 7 | 7 | 0 | NC | 0/0 | 0/0 | S / s / U | POS / POS / POS | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | S | S |   |
| GYPB\_143 | FBS-26-0587 | 7 | 7 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0597 | 7 | 2 | 5 | NC | 0/1 | 0/1 | S / s / U | POS / POS / POS | NC / NC / NC | POS / POS / POS | POS / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0606 | 4 | 4 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_143 | FBS-26-0617 | 1 | 1 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / POS / NT | NC / NC / NC | NEG / POS / POS | NEG / POS / POS |   |   |   |
| GYPB\_IVS5+5 | FBS-26-0117 | 0 | 0 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / NEG / NEG | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | s, U | s, U | GYPB deletion, homozygous (long-range PCR) |
| GYPB\_IVS5+5 | FBS-26-0167 | 0 | 0 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / NEG / NEG | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | s, U | s, U | GYPB deletion, homozygous (long-range PCR) |
| GYPB\_IVS5+5 | FBS-26-0309 | 1 | 1 | 0 | NC | 0/0 | 0/0 | S / s / U | NEG / NEG / NEG | NC / NC / NC | NEG / POS / POS | NEG / POS / POS | s, U | s, U | GYPB deletion, homozygous (long-range PCR) |
| KEL\_578 | FBS-26-0026 | 4 | 4 | 0 | NC | 0/0 | 0/0 | K / k | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| KEL\_578 | FBS-26-0139 | 10 | 10 | 0 | NC | 0/0 | 0/0 | K / k | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| KEL\_578 | FBS-26-0184 | 4 | 2 | 2 | NC | 0/0 | 0/0 | K / k | POS / POS | NC / NC | NEG / POS | NEG / POS | K | K |   |
| KEL\_578 | FBS-26-0361 | 10 | 10 | 0 | NC | 0/0 | 0/0 | K / k | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| KEL\_578 | FBS-26-0467 | 4 | 4 | 0 | NC | 0/0 | 0/0 | K / k | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| KEL\_578 | FBS-26-0540 | 7 | 7 | 0 | NC | 0/0 | 0/0 | K / k | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| KEL\_578 | FBS-26-0592 | 11 | 11 | 0 | NC | 0/0 | 0/0 | K / k | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| RHCE\_676 | FBS-26-0045 | 16 | 7 | 9 | NC | 0/1 | 0/1 | E / e | POS / POS | NC / NC | POS / POS | POS / POS |   |   |   |
| RHCE\_676 | FBS-26-0196 | 10 | 5 | 5 | NC | 0/1 | 0/1 | E / e | POS / POS | NC / NC | POS / POS | POS / POS |   |   |   |
| RHCE\_676 | FBS-26-0312 | 10 | 10 | 0 | NC | 0/0 | 0/0 | E / e | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| RHCE\_676 | FBS-26-0341 | 2 | 1 | 1 | NC | 0/0 | 0/0 | E / e | POS / POS | NC / NC | NEG / POS | NEG / POS | E | E |   |
| RHCE\_676 | FBS-26-0364 | 15 | 15 | 0 | NC | 0/0 | 0/0 | E / e | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |
| RHCE\_676 | FBS-26-0444 | 7 | 6 | 1 | NC | 0/0 | 0/0 | E / e | NEG / POS | NC / NC | NEG / POS | NEG / POS |   |   |   |

… (33 more rows in the original file)

**Sheet: RHD structure**

| RHD hybrids and pseudogenes: independent performance of the 4.1.0 model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corvane states that 96 serotyped samples "from a customer blood center (series FR23)" were used to train rhd-cnn-2025b. FR23 results in this panel are therefore not an independent test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 37-bp duplication (pseudogene) is found by local reassembly, not by the neural network, so series matters less there. Depth ratio = mean of the six inner sites / RHD c.8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Series | Independent of training | Second method | Serology D | Run A | Run B | Run C | RHD allele pair, run C | Found by 4.1.0 | c.8 | c.602 | 37-bp dup | c.809 | c.1025 | c.1154 |
| FBS-26-0316 | FR21 | Y | RHD-CE(3-9)-D hybrid, MLPA | NEG | POS | POS | POS | RHD\*01/RHD\*01N.01 | N | 89 | 23 | 30 | 26 | 14 | 24 |
| FBS-26-0356 | FR21 | Y | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | POS | POS | RHD\*01/RHD\*01N.01 | N | 124 | 27 | 23 | 20 | 20 | 16 |
| FBS-26-0510 | FR21 | Y | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | POS | POS | RHD\*01/RHD\*01N.01 | N | 70 | 23 | 25 | 29 | 27 | 19 |
| FBS-26-0007 | FR23 | N | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(2-9)-D | Y | 58 | 0 | 3 | 2 | 0 | 0 |
| FBS-26-0129 | FR23 | N | RHD-CE(3-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(3-9)-D | Y | 30 | 3 | 2 | 2 | 4 | 1 |
| FBS-26-0151 | FR23 | N | RHD-CE(3-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(3-9)-D | Y | 104 | 1 | 3 | 1 | 3 | 1 |
| FBS-26-0194 | FR23 | N | RHD-CE(3-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(3-9)-D | Y | 115 | 2 | 2 | 0 | 1 | 3 |
| FBS-26-0216 | FR23 | N | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(2-9)-D | Y | 65 | 2 | 0 | 1 | 3 | 2 |
| FBS-26-0275 | FR23 | N | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(2-9)-D | Y | 104 | 3 | 3 | 2 | 0 | 3 |
| FBS-26-0608 | FR23 | N | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(2-9)-D | Y | 83 | 3 | 0 | 3 | 3 | 4 |
| FBS-26-0399 | FR24 | Y | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | NEG | NEG | RHD\*01N.01/RHD-CE(2-9)-D | Y | 89 | 1 | 3 | 2 | 0 | 2 |
| FBS-26-0572 | FR24 | Y | RHD-CE(2-9)-D hybrid, MLPA | NEG | POS | POS | POS | RHD\*01/RHD\*01N.01 | N | 75 | 15 | 28 | 15 | 22 | 29 |
| FBS-26-0546 | FR21 | Y | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 131 | 128 | 106 | 47 | 108 | 66 |
| FBS-26-0556 | FR21 | Y | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 54 | 124 | 105 | 101 | 149 | 115 |
| FBS-26-0585 | FR21 | Y | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 70 | 132 | 85 | 152 | 111 | 54 |
| FBS-26-0008 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 82 | 73 | 102 | 61 | 86 | 62 |
| FBS-26-0121 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 119 | 65 | 43 | 121 | 112 | 99 |
| FBS-26-0143 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 93 | 101 | 100 | 77 | 96 | 106 |
| FBS-26-0224 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 101 | 87 | 69 | 67 | 86 | 59 |
| FBS-26-0327 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 30 | 103 | 118 | 71 | 106 | 121 |
| FBS-26-0347 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 82 | 68 | 40 | 95 | 113 | 81 |
| FBS-26-0352 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 144 | 116 | 121 | 88 | 121 | 108 |
| FBS-26-0445 | FR23 | N | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 91 | 93 | 93 | 72 | 80 | 85 |
| FBS-26-0501 | FR24 | Y | RHD pseudogene (37-bp dup), Sanger | NEG | POS | NEG | NEG | RHD\*01N.01/RHD\*08N.01 | Y | 99 | 92 | 75 | 73 | 91 | 73 |
| Group |   |   |   | Found | Total | Rate | 95% CI low | 95% CI high |   |   |   |   |   |   |   |
| Hybrids, series FR23 (used in training) |   |   |   | 7 | 7 | 1 | 0.5904 | 1 |   |   |   |   |   |   |   |
| Hybrids, other series (independent) |   |   |   | 1 | 5 | 0.2 | 0.0051 | 0.7164 |   |   |   |   |   |   |   |
| Pseudogene, series FR23 |   |   |   | 8 | 8 | 1 | 0.6306 | 1 |   |   |   |   |   |   |   |
| Pseudogene, other series |   |   |   | 4 | 4 | 1 | 0.3976 | 1 |   |   |   |   |   |   |   |
| The four missed hybrids keep 14 to 30 reads at the inner sites; the eight found keep 0 to 4. Residual depth may explain the misses as well as the training overlap. Corvane is asked to say which. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Jk(b) check**

| Low-fraction JK\*02 reads at SLC14A1 c.838: an existing fault in production |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rule tested: c.838A in 5% to under 20% of reads, at a site with 20 or more reads. It marks the three donors below and no others among the 644 libraries. |   |   |   |   |   |   |   |   |   |   |
| Heterozygotes in this panel lie between 39% and 66%. The highest background in a donor without the pattern is 2.1%. |   |   |   |   |   |   |   |   |   |   |
| Sample | Reads | c.838A reads | Fraction | Run A Jkb | Run B Jkb | Run C Jkb | Serology Jkb | Ancestry | Collected | Action under SOP-IRL-042 |
| FBS-26-0047 | 173 | 17 | 0.0983 | NEG | NEG | NEG | 4+ | East or Southeast Asian | 2026-01-25 | Section 5.1 now: posted negative would be wrong |
| FBS-26-0454 | 138 | 11 | 0.0797 | NEG | NEG | NEG | 3+ | East or Southeast Asian | 2026-01-24 | Section 5.1 now: posted negative would be wrong |
| FBS-26-0562 | 157 | 13 | 0.0828 | NEG | NEG | NEG | NT (QNS) | East or Southeast Asian | 2026-02-06 | Type for Jkb now; hold any Jk(b-) units until read |
| Distribution of c.838A fraction, sites with 20 or more reads |   |   |   |   |   |   |   |   |   |   |
| Fraction | Libraries |   |   |   |   |   |   |   |   |   |
| 0 to 2.5% | 181 |   |   |   |   |   |   |   |   |   |
| 2.5 to 5% | 0 |   |   |   |   |   |   |   |   |   |
| 5 to 20% (marked) | 3 |   |   |   |   |   |   |   |   |   |
| 20 to 80% (heterozygote) | 301 |   |   |   |   |   |   |   |   |   |
| 80 to 100% (homozygote) | 145 |   |   |   |   |   |   |   |   |   |

**Sheet: Replicates**

| Replicate agreement (criterion A4) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each replicate library is compared with the first library of the same donor on 14 antigens, NC included. None of the 24 replicates has a called site under 20 reads, so A4 does not test the depth fault. |   |   |   |   |   |   |
| Both replicates of FBS-26-0277 carry the Duffy fault. They agree with each other because they are wrong in the same way. |   |   |   |   |   |   |
| Replicate | Donor | Antigens compared | Agree, run A | Agree, run B | Agree, run C | Duffy pair reversed in run C |
| FBS-26-0048-R2 | FBS-26-0048 | 14 | 14 | 14 | 14 |   |
| FBS-26-0048-R3 | FBS-26-0048 | 14 | 14 | 14 | 14 |   |
| FBS-26-0086-R2 | FBS-26-0086 | 14 | 14 | 14 | 14 |   |
| FBS-26-0086-R3 | FBS-26-0086 | 14 | 14 | 14 | 14 |   |
| FBS-26-0097-R2 | FBS-26-0097 | 14 | 14 | 14 | 14 |   |
| FBS-26-0097-R3 | FBS-26-0097 | 14 | 14 | 14 | 14 |   |
| FBS-26-0268-R2 | FBS-26-0268 | 14 | 14 | 14 | 14 |   |
| FBS-26-0268-R3 | FBS-26-0268 | 14 | 14 | 14 | 14 |   |
| FBS-26-0277-R2 | FBS-26-0277 | 14 | 14 | 14 | 14 | Y |
| FBS-26-0277-R3 | FBS-26-0277 | 14 | 14 | 14 | 14 | Y |
| FBS-26-0298-R2 | FBS-26-0298 | 14 | 14 | 14 | 14 |   |
| FBS-26-0298-R3 | FBS-26-0298 | 14 | 14 | 14 | 14 |   |
| FBS-26-0354-R2 | FBS-26-0354 | 14 | 14 | 14 | 14 |   |
| FBS-26-0354-R3 | FBS-26-0354 | 14 | 14 | 14 | 14 |   |
| FBS-26-0380-R2 | FBS-26-0380 | 14 | 14 | 14 | 14 |   |
| FBS-26-0380-R3 | FBS-26-0380 | 14 | 14 | 14 | 14 |   |
| FBS-26-0395-R2 | FBS-26-0395 | 14 | 14 | 14 | 14 |   |
| FBS-26-0395-R3 | FBS-26-0395 | 14 | 14 | 14 | 14 |   |
| FBS-26-0420-R2 | FBS-26-0420 | 14 | 14 | 14 | 14 |   |
| FBS-26-0420-R3 | FBS-26-0420 | 14 | 14 | 14 | 14 |   |
| FBS-26-0507-R2 | FBS-26-0507 | 14 | 14 | 14 | 14 |   |
| FBS-26-0507-R3 | FBS-26-0507 | 14 | 14 | 14 | 14 |   |
| FBS-26-0610-R2 | FBS-26-0610 | 14 | 14 | 14 | 14 |   |
| FBS-26-0610-R3 | FBS-26-0610 | 14 | 14 | 14 | 14 |   |
| Total |   | 336 | 336 | 336 | 336 |   |
| Agreement |   |   | 1 | 1 | 1 |   |

**Sheet: Production impact**

| What the faults would mean at first-quarter 2026 volume |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from production\_Q1\_2026.xlsx. Black = calculated. These are estimates of order of size, not counts. Panel rates rest on few donors; see the confidence limits. |   |   |   |   |   |   |   |   |   |   |   |
| Prospective donors are the better guide to routine donors, because archived samples were chosen for uncommon types. Both bases are shown. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Donors reported Fy(a-b+) who are Fy(a+b-), if database 2025.1 were in use |   |   |   |   |   |   |   |   |   |   |   |
| Self-reported ancestry | Donors genotyped, Q1 | All panel: donors | Reversed | Rate | Per quarter | Prospective: donors | Reversed | Rate | Per quarter | 95% CI low (prospective rate) | 95% CI high |
| European | 2610 | 250 | 0 | 0 | 0 | 177 | 0 | 0 | 0 | 0 | 0.0206 |
| African American / Black | 1172 | 96 | 10 | 0.1042 | 122.083 | 57 | 10 | 0.1754 | 205.614 | 0.0875 | 0.2991 |
| Hispanic / Latino | 1094 | 104 | 2 | 0.0192 | 21.0385 | 75 | 2 | 0.0267 | 29.1733 | 0.0032 | 0.093 |
| East or Southeast Asian | 1021 | 142 | 0 | 0 | 0 | 96 | 0 | 0 | 0 | 0 | 0.0377 |
| South Asian | 187 | 28 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | 0.1684 |
| Not stated | 120 |   |   |   |   |   |   |   |   |   |   |
| Total | 6204 | 620 | 12 |   | 143.122 | 425 | 12 |   | 234.787 |   |   |
| 2. Fy(a-) units this would touch |   |   |   |   |   |   |   |   |   |   |   |
|   | All panel | Prospective only |   |   |   |   |   |   |   |   |   |
| Donors Fy(a-) in run C | 217 | 146 |   |   |   |   |   |   |   |   |   |
| of these, reversed (truly Fy(a+)) | 12 | 12 |   |   |   |   |   |   |   |   |   |
| Share of posted Fy(a-) that is wrong | 0.0553 | 0.0822 |   |   |   |   |   |   |   |   |   |
| Fy(a-) units shipped, Q1 | 794 | 794 |   |   |   |   |   |   |   |   |   |
| of which to sickle cell programs | 618 | 618 |   |   |   |   |   |   |   |   |   |
| Fy(a+) units sent as Fy(a-), per quarter | 43.9078 | 65.2603 |   |   |   |   |   |   |   |   |   |
| Assumes units are drawn evenly from posted Fy(a-) donors. The true figure is likely to be higher for sickle cell programs, whose orders favor donors of African ancestry. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Wrong negatives from sites under 20 reads, if the depth limit stays off |   |   |   |   |   |   |   |   |   |   |   |
| Site and antigen | Libraries under 20 reads, Q1 | Panel: low-depth donors typed | Wrong negative | Rate | Per quarter | 95% CI low (rate) | 95% CI high |   |   |   |   |
| SLC14A1 c.838, Jkb | 146 | 13 | 4 | 0.3077 | 44.9231 | 0.0909 | 0.6143 |   |   |   |   |
| GYPB c.143, S | 274 | 25 | 3 | 0.12 | 32.88 | 0.0255 | 0.3122 |   |   |   |   |
| ACKR1 c.125, Fyb | 113 | 11 | 1 | 0.0909 | 10.2727 | 0.0023 | 0.4128 |   |   |   |   |
| Total | 533 | 49 | 8 |   | 88.0758 |   |   |   |   |   |   |
| Counts of typed and wrong donors come from the Low-depth sites sheet. C, E and K are left out because serology stops those errors before use. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Donors with low-fraction JK\*02 reads, in production now (3.8.2) |   |   |   |   |   |   |   |   |   |   |   |
|   | All panel | Prospective only |   |   |   |   |   |   |   |   |   |
| Donors with the pattern (all East or Southeast Asian) | 3 | 3 |   |   |   |   |   |   |   |   |   |
| East or Southeast Asian donors | 142 | 96 |   |   |   |   |   |   |   |   |   |
| Rate | 0.0211 | 0.0312 |   |   |   |   |   |   |   |   |   |
| 95% CI | 0.4% to 6.0% | 0.6% to 8.9% |   |   |   |   |   |   |   |   |   |
| East or Southeast Asian donors genotyped, Q1 | 1021 | 1021 |   |   |   |   |   |   |   |   |   |
| Donors with the pattern per quarter | 21.5704 | 31.9062 |   |   |   |   |   |   |   |   |   |
| Jk(b-) units shipped, Q1 | 560 |   |   |   |   |   |   |   |   |   |   |
| Jk(b-) donors, run A | 176 |   |   |   |   |   |   |   |   |   |   |
| Units per quarter from donors with the pattern | 9.5455 |   |   |   |   |   |   |   |   |   |   |
| Two of the three are Jk(b+) by serology; the third was not typed. Jkb has posted without serology since SOP-IRL-042 Rev 5, 12 May 2025; that date starts the look-back. |   |   |   |   |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Workload, Configuration, Confirmation run)

## VP-2026-011\_validation\_report.docx

[Open the file](output/VP-2026-011_validation_report.docx) · Word document, 134 KB

**RedType 4.1.0 with allele database 2025.1: validation report**

For the Change Control Board, 23 April 2026. Prepared by Dr. Astrid Li, Bioinformatics Scientist, 21 April 2026.

#### 1. Recommendation

**Do not release RedType 4.1.0 with database 2025.1.** It meets every numerical limit in the plan, but it would put wrongly typed blood into the antigen-negative inventory.

**On 1 June, run RedType 4.1.0 with the older database, 2023.2, and two corrected settings, on condition that a confirmation run and an interface test have passed by Friday, 22 May.** If either has failed or is late, RedType 3.8.2 stays in service on 1 June. Nobody has yet run the version I recommend. My advice on it depends on that work.

**Table 1. What should be running on Monday, 1 June**

|                                          | **If both tests have passed by 22 May** | **If not**              |
|------------------------------------------|-----------------------------------------|-------------------------|
| **Software**                             | RedType 4.1.0                           | RedType 3.8.2, as today |
| **Allele database**                      | 2023.2 (not 2025.1)                     | 2023.2, as today        |
| **Fewest reads to report a result**      | 20, set as call.min_site_depth          | 20, as today            |
| **Reporting rules**                      | Donor, set as report.context            | Not a setting in 3.8.2  |
| **Extra Jk(b) read check (section 5.4)** | On                                      | On                      |
| **Vendor support**                       | To June 2029 or later                   | Ends 30 June 2026       |

**Why.** Since May 2025 a predicted Fy(a), Fy(b), Jk(a), Jk(b), S or s negative goes straight to inventory with no serology (SOP-IRL-042, section 3). Of 618 donors, the proposed version would have posted 22 as negative for one of these antigens when serology shows it is present. Today's version would have posted 2. Twelve of the 22 come from the new database and 8 from a safety limit that was lost in the upgrade. The other 2 are a fault we already have.

When I apply the safety limit to the 4.1.0 results with database 2023.2, all 13 antigens other than D match today's version exactly in all 644 libraries. D improves, from 29 results that disagree with serology to a predicted 9.

**The Board is asked to:**

1.  refuse release of 4.1.0 with database 2025.1;

2.  approve a revision of the plan that adds the confirmation run and the interface test;

3.  authorize the change on 1 June if Ms. Petrov and Dr. Harvey both sign the pass record by 22 May, and otherwise keep 3.8.2;

4.  refer the call-rate deviation in section 6 to Ms. Petrov and Dr. Harvey.

| **This cannot wait for the Board.** Version 3.8.2, in use now, types some Jk(b+) donors as Jk(b−). Serology contradicts the result for FBS-26-0047 and FBS-26-0454. FBS-26-0562 has the same read pattern and has not been typed for Jk(b). If BECS shows a posted Jk(b−) result for any of them, SOP-IRL-042 section 5.1 calls for same-day removal, a search for shipped units, and notice to Dr. Harvey and Ms. Petrov. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 2. What the choice means for donors and patients

**Figure 1. Wrong antigen-negative results that would go to inventory without serology**

(picture)

Predicted = run B with the depth limit applied afterwards. The same Jk(b) read check removes the 2 in both the top and bottom rows.

**Patients with sickle cell disease.** They carry most of the risk. The database fault reports Fy(a+) donors as Fy(a−). It affected every one of the 12 donors with one common Duffy genotype: 10 African American and 2 Hispanic. Sickle cell programs ordered 618 of the 794 Fy(a−) units we shipped in the first quarter. A patient with anti-Fy(a) who receives an Fy(a+) unit can have a serious hemolytic reaction. A patient without the antibody may form it. Hospitals would not reliably catch the error: 11 of 38 repeat the typing routinely.

**Patients who need U-negative blood.** The proposed version reports our three U-negative donors as U-positive. Two to four such donors a year are found through the no-call route (SOP-IRL-042, section 4.2). That route would close without anyone noticing.

**Supply.** Under the recommended version, the Sickle Cell Donor Program should see the same inventory as today. Waiting for database 2025.1 has a small cost. Four donors with a silenced S gene are still reported S-positive, as they are now, so their S− units are not found. No patient is put at risk by that.

**Donors.** ABO and D on the label come from serology and do not change. Fewer donors would have components held for a D mismatch.

**Table 2. Estimated effect at first-quarter 2026 volume (6,204 donors)**

| **Per quarter, unless stated**                                  | **Proposed version**  | **Recommended version**                               |
|-----------------------------------------------------------------|-----------------------|-------------------------------------------------------|
| Fy(a+) donors posted as Fy(a−)                                  | About 140 to 235      | None expected                                         |
| Fy(a+) units shipped as Fy(a−)                                  | About 45 to 65 of 794 | None expected                                         |
| Donors posted negative for Jk(b), S or Fy(b) from too few reads | About 90              | None expected                                         |
| Jk(b+) donors affected by the existing fault                    | About 20 to 30        | Same; read check holds them for serology              |
| U-negative donors found by no-call, per year                    | None                  | 2 to 4, as today                                      |
| Reflex serology, typings a week (capacity 240)                  | None                  | 157 as today; about 186 if all plates use lot PL-2602 |

These are orders of size, not counts. They rest on small numbers: 12 donors for Duffy, 8 for read depth, 3 for Jk(b). Ranges compare all panel donors with prospective donors only. Confidence limits are in the workbook.

#### 3. What must be done, by whom and when

**Table 3. Actions**

| **Due**      | **Action**                                                                                                                                                                                 | **Owner**                                                     |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| **21 April** | Check BECS for posted Jk(b−) results on FBS-26-0047, 0454 and 0562, and for Jk(b−) or s− on FBS-26-0543 and 0544 (section 5.5). Apply SOP-IRL-042 section 5.1. Type FBS-26-0562 for Jk(b). | M. Lynch; notify Dr. Harvey and M. Petrov                     |
| **21 April** | Send the letter to Corvane. Written answers on settings are requested by 28 April.                                                                                                         | A. Alvarado                                                   |
| **24 April** | Start the daily Jk(b) read check on 3.8.2. Until it runs, hold new Jk(b−) results from posting, if Dr. Harvey agrees.                                                                      | O. Richards; Dr. Harvey                                       |
| **28 April** | Issue plan revision 2 with the pass limits fixed in advance (workbook, sheet Confirmation run).                                                                                            | Dr. Li; approved by M. Petrov and Dr. Harvey                  |
| **1 May**    | Place the corrected configuration under change control. Make the confirmation run on the same 644 files, about 3¼ hours, with output kept out of the live inbox.                           | O. Richards                                                   |
| **8 May**    | Report the confirmation run. List all donors posted Jk(b−) since 12 May 2025 whose reads fit the pattern, for serology and look-back.                                                      | Dr. Li; O. Richards; M. Lynch                                 |
| **15 May**   | Build and test a new BECS map for the 4.1.0 file. Column order and result codes have changed, so today's map must never read it. Confirm that no-calls do not post.                        | O. Richards with the BECS interface owner; M. Lynch witnesses |
| **15 May**   | Recollect and retype FBS-26-0543 and 0544.                                                                                                                                                 | M. Lynch                                                      |
| **22 May**   | Sign the pass record, or record that 3.8.2 stays.                                                                                                                                          | M. Petrov and Dr. Harvey                                      |
| **22 May**   | Confirm that use of series FR23 by Corvane to train its model was authorized.                                                                                                              | M. Petrov                                                     |
| **1 June**   | Change over. Keep 3.8.2 installed. Before each file goes to BECS, check the log for database 2023.2, depth 20 and donor rules.                                                             | O. Richards                                                   |

If the 22 May date is missed, the last practical review is 19 June. If 4.1.0 has not passed by then, the Board must decide whether to run 3.8.2 without vendor support after 30 June. The letter asks Corvane for an extension.

Ms. Peters has no task before 1 June. If the Jk(b) look-back finds units shipped to sickle cell programs, Dr. Harvey may want her help in reaching them.

#### 4. Results against the plan

**Table 4. Acceptance criteria: as produced (620 donors) / after investigation (618 donors)**

| **Criterion and limit**                                               | **Run A: 3.8.2, 2023.2 (today)** | **Run B: 4.1.0, 2023.2** | **Run C: 4.1.0, 2025.1 (proposed)** | **Predicted: recommended version\*** |
|-----------------------------------------------------------------------|----------------------------------|--------------------------|-------------------------------------|--------------------------------------|
| A1 Overall concordance, 99.0%                                         | 99.41% / 99.53%                  | 99.32% / 99.44%          | 99.09% / 99.21%                     | 99.65% / 99.78%                      |
| A2 Call rate, lowest antigen, 98.0%                                   | 95.97% / 95.95% **Not met**      | 100% / 100%              | 100% / 100%                         | 95.97% / 95.95% **Not met**          |
| A3 Concordance, lowest antigen, 97.0%                                 | 95.32% / 95.31% (D) **Not met**  | 97.58% / 97.57% (D)      | 97.41% / 97.40% (Fy(b))             | 98.55% / 98.54% (D)                  |
| A4 Replicate agreement, 100%                                          | 100%                             | 100%                     | 100%                                | To be shown                          |
| A5 Discordant results, each with a cause                              | 48 / 38, done                    | 56 / 46, done            | 75 / 65, done                       | 28 / 18                              |
| **Wrong negatives that post without serology** (not a plan criterion) | **2**                            | **10**                   | **22**                              | **2**, caught by the read check      |

\* Calculated from run B, not a run. FBS-26-0543 and 0544 are removed from the second figure because their identity cannot be assured. Nothing else was removed or reclassified. Results for each antigen are in the Appendix.

Today's version itself misses A2 and A3. The A3 failure is in D, where an error holds components but does not reach a patient. The A2 failure is 3.8.2 declining to report from too few reads.

**Why a version can pass and still be unsafe.** The criteria average over 8,243 comparisons and count every error alike. An error that holds a component for a check weighs the same as one that sends the wrong unit to a patient. The 100% call rate is not a gain either. It comes from reporting results that 3.8.2 declined to give, some of them from no reads at all. I recommend that plan revision 2 add a limit for wrong negatives on the six antigens that post directly.

#### 5. Discordant results and their causes

The three runs gave 100 discordant donor-antigen results in 75 donors. Each has a cause in the workbook. Comparing A with B shows the effect of the software and its settings. Comparing B with C shows the effect of the database.

**Table 5. Causes, with the number of discordant results in each run**

| **Cause**                                       | **Donors** | **A**  | **B**  | **C**  | **Effect under SOP-IRL-042**                                        |
|-------------------------------------------------|------------|--------|--------|--------|---------------------------------------------------------------------|
| Duffy allele pair reversed (database 2025.1)    | 12         | 0      | 0      | 24     | **Wrong Fy(a−) posted**; true Fy(b−) lost                           |
| Depth limit not applied                         | 14         | 0      | 16     | 15     | **8 wrong negatives posted**; C, E and K errors stopped by serology |
| GYPB gene absent, depth limit not applied       | 3          | 0      | 6      | 6      | **U-negative donors missed**                                        |
| Jk(b) allele under-read                         | 2          | 2      | 2      | 2      | **Wrong Jk(b−) posted**, today included                             |
| Patient rules used: partial D reported negative | 6          | 0      | 6      | 6      | Component hold; label unaffected                                    |
| RHD pseudogene not seen by 3.8.2                | 12         | 12     | 0      | 0      | Component hold; fixed by 4.1.0                                      |
| RHD hybrid not seen                             | 12         | 12     | 4      | 4      | Component hold; 4.1.0 finds 8 of 12                                 |
| DEL: trace D below the reach of serology        | 5          | 5      | 5      | 5      | Component hold; genotype probably right                             |
| Very weak Fy(b) below the reach of serology     | 3          | 3      | 3      | 3      | None; genotype probably right                                       |
| Silenced S gene not in database 2023.2          | 4          | 4      | 4      | 0      | S− supply missed; no wrong unit                                     |
| Two samples exchanged                           | 2          | 10     | 10     | 10     | Identity; removed from second figures                               |
| **Total**                                       | **75**     | **48** | **56** | **75** |                                                                     |

##### 5.1 Duffy (12 donors)

These donors have two DNA changes that the test cannot place on the same or on opposite chromosomes. Two allele pairs fit. The common pair gives Fy(a+b−) and the very rare one gives Fy(a−b+). RedType 4.1.0 always reports the pair with the newest allele, and database 2025.1 added the rare allele. All 12 donors are Fy(a+b−) by serology, so all 12 results were reversed. The only trace is an entry in a new column, alt_pairs, that is not in the file BECS receives today. Replicates agreed because they were wrong in the same way.

##### 5.2 Read depth (17 donors)

Our file sets a minimum of 20 reads. Version 4.1.0 uses a new name for that setting, ignored the old one without a warning, and applied its default of zero. The log shows this. In 78 donors a site had fewer than 20 reads. Version 3.8.2 made no call for any of them. Version 4.1.0 reported the standard allele unless it saw at least four variant reads. This also explains the missed U-negative donors. They lack the gene, and 4.1.0 reported S−s+U+ from one read or none.

##### 5.3 D (35 donors)

A wrong D prediction holds components but cannot change a label. **Partial D:** the software defaults to patient rules, which report partial D as negative to protect patients. We test only donors. **Hybrids:** Corvane trained its model on samples from a series it calls FR23, the name of our own archive. The model found 7 of 7 hybrids in FR23 but only 1 of 5 in other series, so the published 98.6% should not be relied on. **DEL:** five donors are labeled D-negative, correctly under our procedure, but carry a DEL gene. All versions report them D-positive. Dr. Harvey may wish to consider how such donors should be managed.

##### 5.4 Jk(b): a fault in production today

In three donors of East or Southeast Asian ancestry, only 8 to 10% of reads carry the Jk(b) allele, against about half in other donors with one copy. Both versions need 20%, so both report Jk(b−). A DNA variant under a primer is the likely reason, and needs sequencing to confirm. A daily check for 5 to 20% of such reads marks these three and no others among 644 libraries. It would add two or three typings a week. Serology on every Jk(b−) result would add about 135, and only 83 are spare.

##### 5.5 Exchanged samples

FBS-26-0543 and FBS-26-0544 each match the other's serology on every antigen. They sat in adjacent wells, and their serology was done more than three weeks apart, so the exchange probably happened when the plate was prepared. If routine testing used the same DNA, their production records may also be wrong.

#### 6. Deviation and limits of this work

**Deviation from A2.** The recommended version is expected to miss the 98.0% call rate for nine antigens, as 3.8.2 does today (lowest, 95.97% for S, s and U). Grounds: a no-call never posts; IRL has capacity for the follow-up typing; and no-calls find U-negative donors. The only way to meet A2 at present is to remove the limit that prevents wrong results. Ms. Petrov and Dr. Harvey must approve or refuse this.

- **The recommended version is untested.** I do not know that 4.1.0 will apply the depth limit as 3.8.2 does, or that its donor rules report all six partial D donors as positive. The confirmation run tests both.

- **Interface.** The plan does not cover the BECS interface. No 4.1.0 file has been through it.

- **U typing.** Anti-U was used on 200 donors only, so U concordance rests on those.

- **Panel.** Uncommon RHD and GYPB types are over-represented. Do not read Table 5 as rates in routine donors.

- **Independence.** 84 panel donors come from FR23. D results for them are not a fair test of the 4.1.0 model.

- **Assumption.** I assume that the prospective panel donors were also genotyped in routine production, and that the read counts used here can be exported daily.

#### 7. Options considered

| **Option**                                                               | **Assessment**                                                                                                                                                                                                                                              |
|--------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.1.0 with 2025.1, as proposed**                                       | Rejected. 22 wrong negatives in 618 donors; U-negative donors missed.                                                                                                                                                                                       |
| **4.1.0 with 2025.1, settings corrected**                                | Rejected for now. The 12 Duffy errors remain. Typing every flagged donor (about 36 typings a week) would fit capacity, but BECS would have to read a new column. The gain is four S− donors and a name for DEL. Reconsider when Corvane corrects the fault. |
| **4.1.0 with 2023.2, settings corrected**                                | **Recommended, if it passes.** Corvane supports this combination. Matches today for 13 antigens, improves D, and keeps vendor support.                                                                                                                      |
| **3.8.2 with 2023.2**                                                    | **Fallback.** Safe to continue with the Jk(b) check. Support ends 30 June.                                                                                                                                                                                  |
| **Any version, with serology on every negative that now posts directly** | Not feasible. About 905 typings a week against 83 spare.                                                                                                                                                                                                    |

#### Appendix. Results by antigen, and terms used

**Table A1. Concordance and call rate by antigen, as produced (620 donors)**

| **Antigen**    | **Run A concordance** | **Run A call rate** | **Run B concordance** | **Run C concordance** | **Discordant A / B / C** |
|----------------|-----------------------|---------------------|-----------------------|-----------------------|--------------------------|
| **D**          | 95.32%                | 100.00%             | 97.58%                | 97.58%                | 29 / 15 / 15             |
| **C**          | 99.67%                | 97.74%              | 99.35%                | 99.35%                | 2 / 4 / 4                |
| **c**          | 100.00%               | 97.74%              | 99.84%                | 99.84%                | 0 / 1 / 1                |
| **E**          | 99.67%                | 98.55%              | 99.51%                | 99.51%                | 2 / 3 / 3                |
| **e**          | 99.67%                | 98.55%              | 99.68%                | 99.68%                | 2 / 2 / 2                |
| **K**          | 100.00%               | 98.87%              | 99.84%                | 99.84%                | 0 / 1 / 1                |
| **k**          | 100.00%               | 98.87%              | 100.00%               | 100.00%               | 0 / 0 / 0                |
| **Fy(a)**      | 100.00%               | 97.58%              | 99.68%                | 97.90%                | 0 / 2 / 13               |
| **Fy(b)**      | 99.50%                | 97.58%              | 99.35%                | 97.41%                | 3 / 4 / 16               |
| **Jk(a)**      | 100.00%               | 97.74%              | 99.84%                | 99.84%                | 0 / 1 / 1                |
| **Jk(b)**      | 99.34%                | 97.74%              | 98.70%                | 98.70%                | 4 / 8 / 8                |
| **S**          | 99.33%                | 95.97%              | 98.87%                | 99.52%                | 4 / 7 / 3                |
| **s**          | 99.66%                | 95.97%              | 99.19%                | 99.19%                | 2 / 5 / 5                |
| **U**          | 100.00%               | 95.97%              | 98.50%                | 98.50%                | 0 / 3 / 3                |
| **All pooled** | 99.41%                | 97.78%              | 99.32%                | 99.09%                | 48 / 56 / 75             |

Shaded = plan limit not met. The call rate in runs B and C is 100% for every antigen. Figures after investigation, and the number of comparable pairs, are in the workbook (sheet By antigen).

**Table A2. Terms**

| **Term**                           | **Meaning**                                                                                                                                  |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **Allele database**                | The list of known gene versions that the software matches each donor against.                                                                |
| **Read, read depth**               | A read is one sequenced fragment of DNA. Depth is the number of reads at one position. Few reads make a result unreliable.                   |
| **No-call (NC)**                   | The software declines to report. The donor is typed by serology instead.                                                                     |
| **Discordant**                     | The software and serology disagree.                                                                                                          |
| **Wrong negative**                 | The software reports an antigen as absent when serology shows it is present.                                                                 |
| **Partial D, DEL**                 | Partial D: D with parts missing. DEL: so little D on the cell that routine tests read negative.                                              |
| **RHD hybrid, pseudogene**         | RHD gene forms that look present to a simple test but produce no normal D.                                                                   |
| **Database fault, settings fault** | A fault that appears between runs B and C comes from the database. One that appears between A and B comes from the software or its settings. |

#### Approval

| **Decision**                          | **Name**             | **Approve / refuse** | **Signature and date** |
|---------------------------------------|----------------------|----------------------|------------------------|
| Deviation from A2 (Quality Assurance) | Mary Petrov          |                      |                        |
| Deviation from A2 (Medical Director)  | Jerry Harvey, MD     |                      |                        |
| Disposition of run C: do not release  | Change Control Board |                      |                        |
