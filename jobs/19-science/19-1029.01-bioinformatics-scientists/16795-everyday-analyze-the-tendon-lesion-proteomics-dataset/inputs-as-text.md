# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DIA-NN\_handover.eml

[Open the file](inputs/DIA-NN_handover.eml) · email, 2 KB

```
From: Miguel Kealoha <mkealoha@eastriverortho.org>
To: Brenda Huang <bhuang@eastriverortho.org>
Cc: Samantha Campbell <scampbell@eastriverortho.org>, Leilani Maldonado <lmaldonado@eastriverortho.org>
Date: Wed, 17 Dec 2025 10:42:18 -0500
Subject: ERI-2409 tendon DIA search finished

Hi Brenda,

The tendon search is done and in the study folder. Details for whoever picks up the stats:

  Instrument   timsTOF HT, dia-PASEF, 60 SPD method, 200 ng on column
  Software     DIA-NN 2.2.0, library-free, all 35 runs searched together with MBR on
  Database     UniProt human reviewed, canonical, release 2025_03, plus our contaminant FASTA (Cont_ prefix)
  Digestion    Guanidine and bead-beating extraction, Lys-C/trypsin, up to 1 missed cleavage
  Mods         Carbamidomethyl (C) fixed. Oxidation (M) and hydroxyproline variable, max 2
  FDR          1% precursor, 1% protein group
  Quant        QuantUMS high precision, RT-dependent normalization, MaxLFQ gene groups

Files: report.gg_matrix.tsv (gene groups by run) and report.stats.tsv (per-run stats). Intensities are linear and blank means not quantified.

Two runs to know about. PT04_L lost spray about six minutes in, so I reinjected it on the 4th and that one looks fine. Both injections are in the matrix. PT09_N was a tiny piece and we loaded everything we had, about 60 ng, so it is thin. There is no tissue left to repeat it.

Leilani and I went through the sample sheet together yesterday and it is current.

Best,
Miguel

Miguel Kealoha
Proteomics Core, East River Orthopedic Research Institute
New York, NY
```

## ERI2409\_analysis\_plan\_v1.2.docx

[Open the file](inputs/ERI2409_analysis_plan_v1.2.docx) · Word document, 39 KB

| Study                  | Molecular profile of the patellar tendinopathy lesion (ERI-2409)  |
|------------------------|-------------------------------------------------------------------|
| Principal investigator | Ingrid Reyes                                                      |
| Plan author            | Samantha Campbell, Biostatistics                                  |
| Reviewed by            | Miguel Kealoha, Proteomics Core; Adaeze Castillo, Targeted Assays |
| Version                | 1.2, 24 November 2025 (final before data acquisition)             |

#### 1. Question and design

Which proteins differ in abundance between the lesion and normal-appearing tendon of the same patient? Fourteen adults having surgery for chronic patellar tendinopathy each gave two biopsies from the same tendon, one from the lesion and one from adjacent normal tissue (28 biopsies). Both biopsies from a patient are digested on the same plate. Runs are randomized within plate, with a pooled digest at the start, middle and end.

#### 2. Data

The analysis uses the DIA-NN gene-group matrix (report.gg_matrix.tsv, 1% FDR, MaxLFQ intensities). Gene groups that start with Cont\_ come from the contaminant FASTA and are removed first. Where a group lists several genes, the first gene is used for gene-set matching.

#### 3. Run quality and exclusions

- Where a sample was reinjected, only the reinjection is used.

- A study run fails if it has fewer than 60% of the median number of non-contaminant gene groups across the study runs (one run per sample, pools not counted).

- If either run of a pair fails, the whole pair is left out of all comparisons.

- Technical precision is reported as the median coefficient of variation across the three pools in each batch, on the linear scale, using gene groups seen in all three pools after median-centering.

#### 4. Normalization and filtering

- Intensities are log2-transformed. Each retained study run is median-centered, with medians taken over the gene groups quantified in every retained study run.

- A gene group is tested if it is quantified in both samples of at least 9 pairs.

- Missing values are not imputed.

#### 5. Primary comparison

Lesion minus adjacent normal, with participant as a blocking factor, using limma (participant + region, default empirical Bayes moderation, no trend) or an equivalent implementation. P values are adjusted by Benjamini-Hochberg across all tested gene groups. A protein is called differentially abundant at adjusted P \< 0.05 and \|log2 fold change\| of at least 1.

#### 6. Blood-adjusted sensitivity analysis

Lesions are more vascular and bleed more at biopsy. The blood index of a run is the mean normalized log2 intensity of HBA1, HBB, HBD and CA1. The primary model is refitted with the blood index as an added covariate (participant + region + blood index), on the same gene groups. A differentially abundant protein is "retained" if its adjusted region effect has the same sign and a Benjamini-Hochberg adjusted P \< 0.05. The primary result remains the headline result. The sensitivity result is shown next to it.

#### 7. Proteins seen in one region only

Gene groups that fail the filter in section 4 but are quantified in at least 9 retained samples of one region and at most 2 of the other are listed separately with their counts. They are not tested.

#### 8. Gene sets

The 13 sets in tendon_gene_sets_v3.gmt are tested with a competitive test on the moderated t statistics of all tested gene groups (cameraPR with the default inter-gene correlation of 0.01, or preranked GSEA; state which). Run it for the primary and the blood-adjusted model. Adjust across the 13 sets within each model.

#### 9. Selection for targeted assay (PRM)

The first PRM panel has 20 places. A protein qualifies if it meets all of the following:

- differentially abundant in the primary comparison and retained after blood adjustment;

- quantified in both samples of at least 12 pairs;

- at least 3 proteotypic sequences in the DIA-NN matrix (N.Proteotypic.Sequences);

- not a member of the ERYTHROCYTE or BLOOD_PLASMA gene sets.

Qualifying proteins are ranked by primary P value. The first 20 go on the panel and the rest are listed as reserves in rank order.

#### 10. Outputs

| Output           | Contents                                                                                                                                                                                                                                                                                         |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Results workbook | Run QC with inclusion status; all tested gene groups with number of pairs, log2 fold change, 95% confidence interval, t, P and adjusted P from the primary model, and log2 fold change, P and adjusted P from the blood-adjusted model; single-region proteins; gene sets; PRM list and reserves |
| Figures          | Run QC; principal component plot; volcano plot; primary against blood-adjusted fold change; heatmap of the PRM proteins                                                                                                                                                                          |
| Text             | Methods and results paragraphs suitable for the manuscript draft                                                                                                                                                                                                                                 |

#### Version history

| 1.0 | 3 October 2025   | First version                                      |
|-----|------------------|----------------------------------------------------|
| 1.1 | 29 October 2025  | Blood-adjusted analysis added after pilot biopsies |
| 1.2 | 24 November 2025 | PRM panel size set to 20; gene sets updated to v3  |

## ERI2409\_sample\_sheet.xlsx

[Open the file](inputs/ERI2409_sample_sheet.xlsx) · Excel workbook, 10 KB

**Sheet: Runs**

| Run file | Sample ID | Participant | Region | Prep batch | Run order | Acquired | Injection | Tissue wet mass (mg) | Peptide yield (µg) | On column (ng) | Visual blood (0-3) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20251202\_ERI2409\_B1\_01\_POOL1\_S1-A1\_1\_4392.d | POOL1 |   | Pool | 1 | 1 | 2025-12-02 | 1 |   |   | 200 |   | Equal-mass pool of all study digests |
| 20251202\_ERI2409\_B1\_02\_PT03\_L\_S1-A2\_1\_4393.d | PT03\_L | PT03 | Lesion | 1 | 2 | 2025-12-02 | 1 | 6 | 19.5 | 200 | 2 |   |
| 20251202\_ERI2409\_B1\_03\_PT04\_L\_S1-A3\_1\_4394.d | PT04\_L | PT04 | Lesion | 1 | 3 | 2025-12-02 | 1 | 4.2 | 10.2 | 200 | 1 | Spray dropout from \~6 min. Reinjected 4 Dec, use reinjection. |
| 20251202\_ERI2409\_B1\_04\_PT02\_L\_S1-B1\_1\_4395.d | PT02\_L | PT02 | Lesion | 1 | 4 | 2025-12-02 | 1 | 3.1 | 9.8 | 200 | 1 |   |
| 20251202\_ERI2409\_B1\_05\_PT01\_N\_S1-B2\_1\_4396.d | PT01\_N | PT01 | Adjacent normal | 1 | 5 | 2025-12-02 | 1 | 5.3 | 12.8 | 200 | 1 |   |
| 20251202\_ERI2409\_B1\_06\_PT06\_L\_S1-B3\_1\_4397.d | PT06\_L | PT06 | Lesion | 1 | 6 | 2025-12-02 | 1 | 4.3 | 11.3 | 200 | 0 |   |
| 20251202\_ERI2409\_B1\_07\_PT02\_N\_S1-C1\_1\_4398.d | PT02\_N | PT02 | Adjacent normal | 1 | 7 | 2025-12-02 | 1 | 5.7 | 19.3 | 200 | 0 |   |
| 20251202\_ERI2409\_B1\_08\_PT04\_N\_S1-C2\_1\_4399.d | PT04\_N | PT04 | Adjacent normal | 1 | 8 | 2025-12-02 | 1 | 6 | 20.3 | 200 | 0 |   |
| 20251202\_ERI2409\_B1\_09\_POOL2\_S1-C3\_1\_4400.d | POOL2 |   | Pool | 1 | 9 | 2025-12-02 | 1 |   |   | 200 |   |   |
| 20251202\_ERI2409\_B1\_10\_PT01\_L\_S1-D1\_1\_4401.d | PT01\_L | PT01 | Lesion | 1 | 10 | 2025-12-02 | 1 | 3.9 | 11.1 | 200 | 3 |   |
| 20251202\_ERI2409\_B1\_11\_PT05\_L\_S1-D2\_1\_4402.d | PT05\_L | PT05 | Lesion | 1 | 11 | 2025-12-02 | 1 | 3.3 | 9 | 200 | 2 |   |
| 20251202\_ERI2409\_B1\_12\_PT06\_N\_S1-D3\_1\_4403.d | PT06\_N | PT06 | Adjacent normal | 1 | 12 | 2025-12-02 | 1 | 7.4 | 21.3 | 200 | 0 | Collected in second tube, label confirmed by LM |
| 20251202\_ERI2409\_B1\_13\_PT07\_N\_S1-E1\_1\_4404.d | PT07\_N | PT07 | Adjacent normal | 1 | 13 | 2025-12-02 | 1 | 5.4 | 12.7 | 200 | 0 |   |
| 20251202\_ERI2409\_B1\_14\_PT07\_L\_S1-E2\_1\_4405.d | PT07\_L | PT07 | Lesion | 1 | 14 | 2025-12-02 | 1 | 4 | 11.9 | 200 | 1 |   |
| 20251202\_ERI2409\_B1\_15\_PT05\_N\_S1-E3\_1\_4406.d | PT05\_N | PT05 | Adjacent normal | 1 | 15 | 2025-12-02 | 1 | 4.8 | 9.6 | 200 | 1 |   |
| 20251202\_ERI2409\_B1\_16\_PT03\_N\_S1-F1\_1\_4407.d | PT03\_N | PT03 | Adjacent normal | 1 | 16 | 2025-12-02 | 1 | 3.8 | 9 | 200 | 0 |   |
| 20251202\_ERI2409\_B1\_17\_POOL3\_S1-F2\_1\_4408.d | POOL3 |   | Pool | 1 | 17 | 2025-12-02 | 1 |   |   | 200 |   |   |
| 20251204\_ERI2409\_B1\_18\_PT04\_L\_R2\_S1-F3\_1\_4409.d | PT04\_L | PT04 | Lesion | 1 | 18 | 2025-12-04 | 2 | 4.2 | 10.2 | 200 | 1 | Reinjection of run 03, same digest |
| 20251209\_ERI2409\_B2\_01\_POOL4\_S2-A1\_1\_4432.d | POOL4 |   | Pool | 2 | 1 | 2025-12-09 | 1 |   |   | 200 |   |   |
| 20251209\_ERI2409\_B2\_02\_PT13\_N\_S2-A2\_1\_4433.d | PT13\_N | PT13 | Adjacent normal | 2 | 2 | 2025-12-09 | 1 | 5.5 | 17.5 | 200 | 0 |   |
| 20251209\_ERI2409\_B2\_03\_PT08\_N\_S2-A3\_1\_4434.d | PT08\_N | PT08 | Adjacent normal | 2 | 3 | 2025-12-09 | 1 | 6.6 | 14 | 200 | 1 |   |
| 20251209\_ERI2409\_B2\_04\_PT11\_N\_S2-B1\_1\_4435.d | PT11\_N | PT11 | Adjacent normal | 2 | 4 | 2025-12-09 | 1 | 5.5 | 17.7 | 200 | 2 |   |
| 20251209\_ERI2409\_B2\_05\_PT11\_L\_S2-B2\_1\_4436.d | PT11\_L | PT11 | Lesion | 2 | 5 | 2025-12-09 | 1 | 5.9 | 12.3 | 200 | 3 | Visible clot trimmed at bench before homogenization |
| 20251209\_ERI2409\_B2\_06\_PT14\_N\_S2-B3\_1\_4437.d | PT14\_N | PT14 | Adjacent normal | 2 | 6 | 2025-12-09 | 1 | 4.6 | 10.2 | 200 | 1 |   |
| 20251209\_ERI2409\_B2\_07\_PT09\_L\_S2-C1\_1\_4438.d | PT09\_L | PT09 | Lesion | 2 | 7 | 2025-12-09 | 1 | 4.9 | 16.5 | 200 | 1 |   |
| 20251209\_ERI2409\_B2\_08\_PT14\_L\_S2-C2\_1\_4439.d | PT14\_L | PT14 | Lesion | 2 | 8 | 2025-12-09 | 1 | 5.9 | 17.1 | 200 | 3 |   |
| 20251209\_ERI2409\_B2\_09\_POOL5\_S2-C3\_1\_4440.d | POOL5 |   | Pool | 2 | 9 | 2025-12-09 | 1 |   |   | 200 |   |   |
| 20251209\_ERI2409\_B2\_10\_PT13\_L\_S2-D1\_1\_4441.d | PT13\_L | PT13 | Lesion | 2 | 10 | 2025-12-09 | 1 | 3.8 | 9.9 | 200 | 1 |   |
| 20251209\_ERI2409\_B2\_11\_PT08\_L\_S2-D2\_1\_4442.d | PT08\_L | PT08 | Lesion | 2 | 11 | 2025-12-09 | 1 | 5 | 10.7 | 200 | 3 |   |
| 20251209\_ERI2409\_B2\_12\_PT12\_N\_S2-D3\_1\_4443.d | PT12\_N | PT12 | Adjacent normal | 2 | 12 | 2025-12-09 | 1 | 4.1 | 12.1 | 200 | 1 |   |
| 20251209\_ERI2409\_B2\_13\_PT12\_L\_S2-E1\_1\_4444.d | PT12\_L | PT12 | Lesion | 2 | 13 | 2025-12-09 | 1 | 7.2 | 21.1 | 200 | 2 |   |
| 20251209\_ERI2409\_B2\_14\_PT10\_N\_S2-E2\_1\_4445.d | PT10\_N | PT10 | Adjacent normal | 2 | 14 | 2025-12-09 | 1 | 7.1 | 23.6 | 200 | 1 |   |
| 20251209\_ERI2409\_B2\_15\_PT10\_L\_S2-E3\_1\_4446.d | PT10\_L | PT10 | Lesion | 2 | 15 | 2025-12-09 | 1 | 5.8 | 12.8 | 200 | 1 |   |
| 20251209\_ERI2409\_B2\_16\_PT09\_N\_S2-F1\_1\_4447.d | PT09\_N | PT09 | Adjacent normal | 2 | 16 | 2025-12-09 | 1 | 1.2 | 0.1 | 60 | 0 | Very small piece, low digest yield. All of it loaded. |
| 20251209\_ERI2409\_B2\_17\_POOL6\_S2-F2\_1\_4448.d | POOL6 |   | Pool | 2 | 17 | 2025-12-09 | 1 |   |   | 200 |   |   |

**Sheet: Participants**

| Participant | Age at surgery | Sex | BMI | Side | Symptom duration (months) | VISA-P (pre-op) | Surgery date | Biopsy pair collected |
|---|---|---|---|---|---|---|---|---|
| PT01 | 30 | M | 26.8 | R | 44 | 30 | 2025-04-09 | Yes |
| PT02 | 30 | F | 24.9 | L | 37 | 29 | 2025-04-17 | Yes |
| PT03 | 46 | M | 25.4 | R | 43 | 44 | 2025-04-29 | Yes |
| PT04 | 29 | M | 27.7 | L | 37 | 40 | 2025-05-07 | Yes |
| PT05 | 41 | F | 22.5 | R | 9 | 31 | 2025-05-22 | Yes |
| PT06 | 38 | F | 25.1 | R | 25 | 57 | 2025-05-27 | Yes |
| PT07 | 38 | M | 26.4 | R | 22 | 57 | 2025-06-11 | Yes |
| PT08 | 30 | M | 25.8 | R | 40 | 58 | 2025-06-26 | Yes |
| PT09 | 46 | F | 29.2 | L | 14 | 47 | 2025-07-01 | Yes |
| PT10 | 40 | M | 28.2 | L | 42 | 42 | 2025-07-16 | Yes |
| PT11 | 43 | M | 21.6 | R | 41 | 44 | 2025-07-24 | Yes |
| PT12 | 41 | F | 25.8 | R | 17 | 35 | 2025-08-05 | Yes |
| PT13 | 26 | M | 24.5 | L | 16 | 41 | 2025-08-13 | Yes |
| PT14 | 29 | F | 29.4 | R | 48 | 39 | 2025-08-28 | Yes |

**Sheet: Key**

| Field | Meaning |
|---|---|
| Region | Lesion = macroscopically abnormal tendon at the resection site. Adjacent normal = normal-appearing tendon from the same patellar tendon, at least 10 mm from the lesion edge |
| Sample ID | Participant\_L (lesion) or Participant\_N (adjacent normal) |
| Prep batch | Digestion plate. Both samples from a participant are always on the same plate |
| Visual blood | Bench score before washing: 0 none, 1 trace, 2 moderate, 3 heavy |
| Injection | 1 = first injection, 2 = reinjection |
| VISA-P | Victorian Institute of Sport Assessment, patellar. 0 to 100, higher is better |
| Last updated | 2025-12-16 MK / LM |

## report.gg\_matrix.tsv

[Open the file](inputs/report.gg_matrix.tsv) · table, 320 KB

| Genes | N.Sequences | N.Proteotypic.Sequences | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_01\_POOL1\_S1-A1\_1\_4392.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_02\_PT03\_L\_S1-A2\_1\_4393.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_03\_PT04\_L\_S1-A3\_1\_4394.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_04\_PT02\_L\_S1-B1\_1\_4395.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_05\_PT01\_N\_S1-B2\_1\_4396.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_06\_PT06\_L\_S1-B3\_1\_4397.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_07\_PT02\_N\_S1-C1\_1\_4398.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_08\_PT04\_N\_S1-C2\_1\_4399.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_09\_POOL2\_S1-C3\_1\_4400.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_10\_PT01\_L\_S1-D1\_1\_4401.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_11\_PT05\_L\_S1-D2\_1\_4402.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_12\_PT06\_N\_S1-D3\_1\_4403.d | D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_13\_PT07\_N\_S1-E1\_1\_4404.d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1BG | 9 | 8 | 149887 | 176266 |   | 161497 | 156534 | 115616 | 102552 | 180339 | 269999 | 539309 | 1.28015e+06 | 178702 | 134928 |
| A2M | 49 | 47 | 7418.02 | 14399.3 |   | 10608.9 | 15078.7 | 7807.39 | 5123.95 | 13211.3 | 11231.9 | 54583.9 | 25194.5 | 6905.03 | 18201.8 |
| AARS1 | 3 | 3 | 13713.1 | 25207.5 |   | 26102.8 | 10946.1 | 27881.7 | 15616.2 | 25091.6 | 19565.4 | 27856.4 | 45895.2 | 28607.2 | 33808.4 |
| ABI3BP | 1 | 1 | 4602.33 | 6183.36 |   |   |   | 9803.96 |   | 20474.8 |   |   | 7066.72 | 8690.99 | 6588.03 |
| ACACA | 4 | 4 | 59912.5 | 88677.9 |   | 123147 | 177620 | 103056 | 27466.2 | 196656 | 91898.5 | 106765 | 112989 | 110574 | 89161 |
| ACADM | 2 | 2 | 8359.17 | 21835.5 |   | 8748.15 | 13992.8 | 10789.5 | 8069.95 | 11665.4 | 11819.2 | 15240 | 7470.09 | 21533.6 | 23017.3 |
| ACADVL | 7 | 7 | 17706.5 | 20788.1 |   | 12568.8 | 35222.8 | 12989.1 | 12016.2 | 26111.3 | 24891.1 | 24319.7 | 15652.9 | 26744.8 | 35487.9 |
| ACAN | 24 | 24 | 332693 | 701712 | 224695 | 751911 | 403299 | 930390 | 77337.8 | 196554 | 537563 | 1.84003e+06 | 1.97221e+06 | 216378 | 193019 |
| ACAT1 | 11 | 11 | 167622 | 168102 | 136869 | 398072 | 394874 | 176478 | 358272 | 428614 | 285417 | 597446 | 234218 | 197718 | 183842 |
| ACLY | 2 | 2 | 13372.4 | 25128.6 |   | 36142.3 | 20216.6 | 34171.1 | 17434.9 | 20628.8 | 14324.8 | 29353.4 | 8451.34 | 9521.57 | 17897.7 |
| ACO2 | 1 | 1 |   | 4434.49 |   | 10516.9 | 17487.1 | 4217.95 |   | 7507.88 | 6902.58 | 16147.9 | 8728.15 |   | 7141.37 |
| ACOT1 | 3 | 3 | 5168.9 | 7194.24 |   | 9187.87 | 9377.15 | 7067.19 |   | 8638.51 | 8163.92 | 11880.4 | 15744.5 |   | 5620.27 |
| ACSL1 | 2 | 2 | 5989.25 | 7975.45 |   | 6757.99 | 5372.18 | 11862.2 |   | 15439 | 8858.93 | 8347.09 | 14228.9 |   | 16888.1 |
| ACSL3 | 1 | 1 |   | 7753.47 |   | 11254.6 | 8515.45 |   |   | 28391.9 | 8517.85 | 13262.1 | 4635.9 |   | 18924.4 |
| ACSL4 | 3 | 3 | 7147.39 |   |   | 7363.67 | 9030.29 | 21296.8 | 8742.9 |   | 10152.3 | 14292.8 | 15640.6 | 21657.3 | 12779 |
| ACTA2;ACTG2 | 6 | 6 | 152537 | 267597 | 54922.6 | 194094 | 307603 | 198115 | 145612 | 138454 | 202144 | 736845 | 422123 | 314492 | 297310 |
| ACTB;ACTG1 | 8 | 8 | 47037.7 | 39895.7 |   | 112927 | 103779 | 74245.8 | 68143 | 47573.9 | 66506.4 | 151773 | 107770 | 93471.2 | 140163 |
| ACTN1 | 15 | 13 | 696850 | 466578 | 321935 | 777977 | 986649 | 788566 | 575338 | 661689 | 851819 | 2.17691e+06 | 1.25109e+06 | 711268 | 1.67239e+06 |
| ACTN2 | 5 | 5 | 59864.4 | 43335.9 |   | 264144 | 254653 | 12048.3 | 95241.2 | 44808.1 | 68742.2 | 176022 | 138490 | 6775.73 | 94130.6 |
| ACTN3 | 2 | 2 | 47566.7 | 45922 |   | 45323.3 | 53418.3 | 115036 | 14692.8 | 4641.69 | 45958.8 | 39525.6 | 112011 | 59524.8 | 48997.8 |
| ACTN4 | 23 | 21 | 657374 | 858424 | 507321 | 832897 | 612333 | 630941 | 239793 | 912896 | 670944 | 1.47435e+06 | 2.10761e+06 | 836430 | 1.56941e+06 |
| ACTR2 | 7 | 7 | 87854.5 | 132035 | 151258 | 193630 | 87557 | 209611 | 105757 | 136959 | 122077 | 117972 | 155256 | 106560 | 250873 |
| ACTR3 | 5 | 4 | 174770 | 88572.1 | 102881 | 224923 | 210439 | 472706 | 155383 | 303356 | 179360 | 316871 | 487523 | 261353 | 591472 |
| ACY1 | 1 | 1 | 6771.15 | 7802.03 |   | 11907.5 | 11012.6 | 10718.8 | 6781.68 | 17260.6 | 10135.1 | 14399 | 14324.7 | 12917 | 12220.9 |
| ADAMTSL4 | 18 | 16 | 444495 | 664228 | 198896 | 1.36562e+06 | 450998 | 412373 | 623500 | 434922 | 534591 | 627572 | 850909 | 763476 | 1.01648e+06 |
| ADH1B | 1 | 1 |   |   |   |   |   |   |   |   | 3309 |   |   | 5511.58 | 6104.1 |
| ADH5 | 2 | 2 | 9863.67 | 14268.2 |   | 12300.5 | 31398.5 | 13714.2 |   | 18391.5 | 12932.5 | 40123.4 | 30283.5 | 15182.3 | 15846.3 |
| ADK | 1 | 1 | 3519.37 | 8159.02 |   | 7884.73 | 7869.03 |   | 6306.46 | 3150.38 |   | 7595.73 |   | 8241.85 |   |
| ADRM1 | 8 | 8 | 39749.4 | 145592 |   | 58580.9 | 78793.5 | 81788.4 | 21635.1 | 71197.3 | 72235 | 110503 | 69903.2 | 52739.8 | 45604.3 |
| AEBP1 | 5 | 5 | 27336.9 | 21286.2 |   | 41467.9 | 22753.7 | 59526 | 32296 | 50921.7 | 28256.7 | 39015.5 | 36928.7 | 30786.1 | 19052.7 |
| AHCY | 3 | 3 |   | 10838 |   | 14136.5 | 12694.7 | 27014.7 | 9882.27 | 11826.4 | 11977.8 | 7867.1 | 13005.8 | 23118.1 | 19413.4 |
| AHNAK | 92 | 90 | 80134.4 | 69671.3 |   | 157483 | 211561 | 58619.3 | 60964.5 | 88688 | 104523 | 186848 | 206715 | 269266 | 144752 |
| AHNAK2 | 3 | 3 | 19804 | 27873 |   | 15570.1 | 12895.2 | 19844.3 | 9036.51 | 19159.1 | 19270.2 | 25882.8 | 58903.6 | 13462.3 | 32506.7 |
| AHSA1 | 7 | 7 | 46965.1 | 56599.5 | 56597.4 | 42554.7 | 68015.4 | 129138 | 21287.2 | 67009.8 | 47461.2 | 66742.3 | 61095.9 | 95786.1 | 46461.2 |
| AHSG | 9 | 9 | 3.07195e+06 | 3.08016e+06 | 2.25529e+06 | 5.93719e+06 | 2.45714e+06 | 686055 | 2.12084e+06 | 2.75273e+06 | 3.4921e+06 | 6.83568e+06 | 1.54771e+07 | 1.99975e+06 | 2.06245e+06 |
| AHSP | 3 | 3 | 30018.5 | 14234.5 |   | 21490.2 | 43836.5 | 13321.8 | 46477.6 | 10788.4 | 47571.4 | 219642 | 343451 | 22177.3 | 14993.6 |
| AIF1 | 7 | 6 | 49360.9 | 28068.1 |   | 59054.3 | 100598 | 58235.4 | 31820.5 | 149797 | 95518.6 | 182208 | 144636 | 43350.7 | 162062 |
| AK2 | 8 | 7 | 57580.1 | 136152 |   | 121109 | 72689.5 | 124542 | 101832 | 47474.8 | 73439.3 | 136423 | 129654 | 207585 | 116466 |
| AKR1A1 | 2 | 2 | 29048.1 | 21946.2 |   | 44395 | 66560.8 | 47921.2 | 28181.1 | 59222.2 | 33913.4 | 57507.9 | 68215 | 35959.8 | 38390.8 |
| AKR1B1 | 4 | 3 | 60018.7 | 74400.5 |   | 113354 | 92006.2 | 56094.4 | 57669 | 95872.4 | 83082.8 | 137800 | 111361 | 80111.9 | 155084 |
| AKR1C1 | 5 | 5 | 71958.6 | 123856 |   | 97633.4 | 55384.7 | 79624.4 | 76619.4 | 135732 | 89055.2 | 128545 | 206391 | 104056 | 283511 |
| AKR1C2 | 4 | 3 | 45058.5 | 59532.6 |   | 199924 | 42522.7 | 28900.4 | 65472 | 99115.2 | 60301.2 | 69924.4 | 62733.9 | 61370.7 | 122512 |
| AKR1C3 | 2 | 2 | 9722.77 | 18135.9 |   | 11803.5 | 34127 | 12429.8 | 13770.7 | 14749.5 | 12980.3 | 29234.8 | 28996.9 | 21494.3 | 22994.5 |
| AKR7A2 | 3 | 3 | 35908.5 | 28037 |   | 91374.3 | 138611 | 116943 | 37362.1 | 51363.1 | 51773.8 | 120772 | 86523.4 | 92930.1 | 65955.8 |
| ALB | 66 | 65 | 7.05901e+06 | 1.34471e+07 | 990877 | 5.25671e+06 | 3.42001e+06 | 3.8993e+06 | 2.7307e+06 | 1.78538e+06 | 5.84182e+06 | 1.50458e+07 | 3.95918e+07 | 8.43159e+06 | 8.75545e+06 |
| ALDH1A1 | 1 | 1 |   | 3932.78 |   |   |   | 3947.57 | 4030.42 | 7723.23 |   |   |   | 13691.5 | 10687.2 |
| ALDH1A3 | 7 | 7 | 111745 | 222412 | 126179 | 175318 | 202319 | 136554 | 120354 | 165408 | 157660 | 173871 | 230269 | 173530 | 161103 |
| ALDH2 | 3 | 3 | 36260 | 27755.5 |   | 36766.7 | 32442.2 | 21468.7 | 22924.2 | 31656 | 42378.1 | 52274.5 | 78138.6 | 33512 | 79303.6 |
| ALDH3A2 | 10 | 8 | 120475 | 160639 | 76077.3 | 378015 | 216754 | 214742 | 212089 | 191035 | 181023 | 404649 | 354125 | 249998 | 229656 |
| ALDH4A1 | 4 | 3 | 30013.3 | 56160.3 |   | 113850 | 28849.4 | 56875.9 | 44909.5 | 36322.1 | 40187.4 | 24981.8 | 46280.3 | 52740.6 | 44402.9 |
| ALDH6A1 | 2 | 2 | 7568.59 | 5557.88 |   | 16996 |   | 12153 | 7589.97 | 13257.3 | 7297.71 | 15672.5 | 5065.64 |   | 8241.67 |
| ALDH7A1 | 2 | 2 | 9815.63 | 10393.3 |   | 9390.27 | 6031.78 | 10119.2 | 5694.38 | 37936.1 | 15153.5 | 12916.4 | 26197.7 | 19789.1 | 17569.9 |
| ALDH9A1 | 2 | 2 | 17928.5 | 18155.3 |   | 25171.2 | 25178.6 | 10540.5 | 14548.9 | 49594.4 | 18180 | 38042.9 | 16802.2 | 32270 | 22573.2 |
| ALDOA | 1 | 1 |   | 4401.08 |   |   | 11560.1 | 4295.39 |   | 4133.07 |   |   | 15784.2 | 9629.79 |   |
| ALDOC | 5 | 5 | 35461.3 | 53325.5 |   | 92801.6 | 52959.3 | 40797.4 | 18506.4 | 53498.7 | 40201.5 | 78687.3 | 48692.6 | 42397.2 | 71015.4 |
| AMBP | 11 | 9 | 1.50395e+06 | 1.94901e+06 | 533020 | 3.53553e+06 | 1.52642e+06 | 579331 | 1.34978e+06 | 1.19558e+06 | 2.20533e+06 | 5.91761e+06 | 4.77993e+06 | 854776 | 3.19365e+06 |
| AMPD2 | 1 | 1 | 3231 |   |   | 6452.09 |   | 4671.57 |   | 3581.53 |   |   | 6456.25 |   |   |
| ANGPTL2 | 2 | 2 | 8802.6 | 12914 |   | 15671.1 | 10352.3 | 9040.23 | 7833.72 | 16260 | 9706.14 | 17852.5 | 8867.07 | 13624.7 | 16051.6 |
| ANGPTL7 | 3 | 3 | 2042.46 |   |   |   |   |   |   | 5244.11 |   |   | 3595.04 |   |   |

… (1,214 more rows and more columns in the original file)

## report.stats.tsv

[Open the file](inputs/report.stats.tsv) · table, 6 KB

| File.Name | Precursors.Identified | Proteins.Identified | Total.Quantity | MS1.Signal | MS2.Signal | FWHM.Scans | FWHM.RT | Median.Mass.Acc.MS1 | Median.Mass.Acc.MS1.Corrected | Median.Mass.Acc.MS2 | Median.Mass.Acc.MS2.Corrected | Normalisation.Instability | Median.RT.Prediction.Acc | Average.Peptide.Length | Average.Peptide.Charge |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_01\_POOL1\_S1-A1\_1\_4392.d | 9787 | 1116 | 3.55536e+08 | 1.31004e+10 | 5.28413e+09 | 3.539 | 0.069 | 6.298 | 3.364 | 7.928 | 6.915 | 0.112 | 0.096 | 12.935 | 2.263 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_02\_PT03\_L\_S1-A2\_1\_4393.d | 10081 | 1113 | 5.14422e+08 | 2.08413e+10 | 8.43367e+09 | 3.504 | 0.069 | 6.724 | 3.12 | 8.115 | 6.722 | 0.146 | 0.099 | 12.964 | 2.283 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_03\_PT04\_L\_S1-A3\_1\_4394.d | 577 | 254 | 1.91799e+08 | 7.39246e+09 | 3.00513e+09 | 3.003 | 0.068 | 5.816 | 3.109 | 7.629 | 7.299 | 0.389 | 0.099 | 12.981 | 2.256 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_04\_PT02\_L\_S1-B1\_1\_4395.d | 10214 | 1165 | 5.90905e+08 | 2.35356e+10 | 1.02683e+10 | 3.502 | 0.067 | 5.872 | 3.325 | 7.258 | 6.938 | 0.107 | 0.085 | 12.965 | 2.299 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_05\_PT01\_N\_S1-B2\_1\_4396.d | 10435 | 1127 | 4.20869e+08 | 1.84058e+10 | 6.89955e+09 | 3.48 | 0.067 | 6.589 | 3.273 | 8.032 | 6.885 | 0.119 | 0.091 | 12.827 | 2.264 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_06\_PT06\_L\_S1-B3\_1\_4397.d | 10371 | 1149 | 4.78452e+08 | 1.91523e+10 | 7.76677e+09 | 3.602 | 0.071 | 6.073 | 2.944 | 8.759 | 6.874 | 0.109 | 0.083 | 12.97 | 2.287 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_07\_PT02\_N\_S1-C1\_1\_4398.d | 8047 | 995 | 2.62343e+08 | 1.03481e+10 | 4.42372e+09 | 3.708 | 0.07 | 6.813 | 3.227 | 8.494 | 6.786 | 0.109 | 0.097 | 13.016 | 2.275 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_08\_PT04\_N\_S1-C2\_1\_4399.d | 10328 | 1170 | 4.39407e+08 | 1.7336e+10 | 6.48855e+09 | 3.558 | 0.068 | 6.113 | 3.005 | 7.451 | 6.928 | 0.104 | 0.104 | 12.775 | 2.287 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_09\_POOL2\_S1-C3\_1\_4400.d | 11048 | 1174 | 4.17135e+08 | 1.6877e+10 | 6.46592e+09 | 3.486 | 0.068 | 6.633 | 3.11 | 6.994 | 7.179 | 0.09 | 0.097 | 12.888 | 2.269 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_10\_PT01\_L\_S1-D1\_1\_4401.d | 10618 | 1152 | 9.25539e+08 | 3.54994e+10 | 1.50902e+10 | 3.627 | 0.068 | 6.639 | 2.756 | 7.985 | 6.725 | 0.127 | 0.11 | 12.953 | 2.259 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_11\_PT05\_L\_S1-D2\_1\_4402.d | 11285 | 1189 | 9.65569e+08 | 3.55983e+10 | 1.49766e+10 | 3.572 | 0.068 | 5.733 | 2.97 | 7.98 | 6.649 | 0.104 | 0.108 | 12.957 | 2.268 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_12\_PT06\_N\_S1-D3\_1\_4403.d | 10152 | 1128 | 4.16528e+08 | 1.56797e+10 | 6.23234e+09 | 3.48 | 0.07 | 5.366 | 3.09 | 8.128 | 7.069 | 0.125 | 0.107 | 12.977 | 2.278 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_13\_PT07\_N\_S1-E1\_1\_4404.d | 10603 | 1137 | 4.3208e+08 | 1.80805e+10 | 7.7928e+09 | 3.499 | 0.067 | 5.56 | 3.192 | 7.645 | 6.958 | 0.149 | 0.113 | 12.707 | 2.266 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_14\_PT07\_L\_S1-E2\_1\_4405.d | 10100 | 1137 | 5.79875e+08 | 2.32351e+10 | 9.45055e+09 | 3.486 | 0.068 | 5.81 | 3.204 | 7.381 | 7.014 | 0.091 | 0.108 | 12.94 | 2.248 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_15\_PT05\_N\_S1-E3\_1\_4406.d | 10964 | 1170 | 4.9057e+08 | 2.14553e+10 | 7.98846e+09 | 3.711 | 0.067 | 5.901 | 3.264 | 7.584 | 6.618 | 0.132 | 0.102 | 12.766 | 2.295 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_16\_PT03\_N\_S1-F1\_1\_4407.d | 10119 | 1122 | 3.68166e+08 | 1.53028e+10 | 6.16194e+09 | 3.606 | 0.07 | 5.861 | 3.077 | 7.705 | 6.77 | 0.126 | 0.11 | 12.883 | 2.271 |
| D:\\Data\\2025\\ERI2409\\20251202\_ERI2409\_B1\_17\_POOL3\_S1-F2\_1\_4408.d | 11355 | 1191 | 4.51382e+08 | 1.85918e+10 | 7.08995e+09 | 3.511 | 0.068 | 5.581 | 3.097 | 7.377 | 7.027 | 0.108 | 0.106 | 12.948 | 2.282 |
| D:\\Data\\2025\\ERI2409\\20251204\_ERI2409\_B1\_18\_PT04\_L\_R2\_S1-F3\_1\_4409.d | 10156 | 1142 | 5.40485e+08 | 2.08127e+10 | 7.88681e+09 | 3.482 | 0.069 | 5.588 | 3.068 | 6.824 | 6.606 | 0.127 | 0.108 | 13.053 | 2.276 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_01\_POOL4\_S2-A1\_1\_4432.d | 11231 | 1188 | 4.84036e+08 | 2.05902e+10 | 8.33854e+09 | 3.492 | 0.068 | 6.43 | 3.119 | 6.913 | 6.715 | 0.145 | 0.101 | 12.892 | 2.284 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_02\_PT13\_N\_S2-A2\_1\_4433.d | 9057 | 1074 | 2.83186e+08 | 1.18801e+10 | 4.41973e+09 | 3.428 | 0.068 | 5.886 | 3.086 | 7.648 | 7.162 | 0.11 | 0.107 | 12.786 | 2.257 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_03\_PT08\_N\_S2-A3\_1\_4434.d | 9984 | 1130 | 4.44964e+08 | 1.70683e+10 | 6.40465e+09 | 3.628 | 0.071 | 5.223 | 3.003 | 8.198 | 6.769 | 0.127 | 0.106 | 12.896 | 2.259 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_04\_PT11\_N\_S2-B1\_1\_4435.d | 10186 | 1130 | 4.01355e+08 | 1.63666e+10 | 6.44206e+09 | 3.587 | 0.064 | 6.597 | 3.201 | 8.213 | 6.914 | 0.123 | 0.113 | 12.862 | 2.263 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_05\_PT11\_L\_S2-B2\_1\_4436.d | 10165 | 1126 | 7.49856e+08 | 3.17468e+10 | 1.25512e+10 | 3.346 | 0.068 | 6.518 | 3.039 | 7.703 | 6.916 | 0.117 | 0.094 | 12.88 | 2.268 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_06\_PT14\_N\_S2-B3\_1\_4437.d | 8694 | 1043 | 3.29385e+08 | 1.29442e+10 | 5.30558e+09 | 3.719 | 0.068 | 5.952 | 3.113 | 7.733 | 7.175 | 0.162 | 0.095 | 12.822 | 2.271 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_07\_PT09\_L\_S2-C1\_1\_4438.d | 9448 | 1118 | 4.86901e+08 | 1.84173e+10 | 7.81782e+09 | 3.429 | 0.068 | 5.939 | 3.215 | 8.081 | 6.972 | 0.106 | 0.11 | 12.805 | 2.276 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_08\_PT14\_L\_S2-C2\_1\_4439.d | 10820 | 1153 | 9.98702e+08 | 4.48328e+10 | 1.74156e+10 | 3.454 | 0.069 | 5.907 | 3.238 | 7.667 | 7.061 | 0.126 | 0.09 | 12.937 | 2.287 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_09\_POOL5\_S2-C3\_1\_4440.d | 11677 | 1183 | 5.48751e+08 | 2.24999e+10 | 9.37386e+09 | 3.559 | 0.068 | 5.976 | 3.199 | 7.965 | 6.906 | 0.149 | 0.111 | 12.927 | 2.271 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_10\_PT13\_L\_S2-D1\_1\_4441.d | 9627 | 1117 | 4.83382e+08 | 1.92319e+10 | 7.99603e+09 | 3.589 | 0.067 | 5.763 | 2.992 | 7.965 | 6.912 | 0.101 | 0.099 | 12.843 | 2.264 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_11\_PT08\_L\_S2-D2\_1\_4442.d | 10393 | 1134 | 5.63671e+08 | 2.37034e+10 | 8.55427e+09 | 3.48 | 0.068 | 6.084 | 2.981 | 7.154 | 6.728 | 0.084 | 0.098 | 12.749 | 2.278 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_12\_PT12\_N\_S2-D3\_1\_4443.d | 10484 | 1124 | 3.26798e+08 | 1.36437e+10 | 5.19012e+09 | 3.643 | 0.067 | 6.557 | 3.027 | 8.229 | 6.763 | 0.122 | 0.107 | 12.957 | 2.303 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_13\_PT12\_L\_S2-E1\_1\_4444.d | 9765 | 1110 | 4.77801e+08 | 1.92552e+10 | 7.53602e+09 | 3.584 | 0.067 | 6.141 | 3.16 | 7.992 | 6.72 | 0.115 | 0.11 | 12.849 | 2.28 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_14\_PT10\_N\_S2-E2\_1\_4445.d | 9204 | 1069 | 3.42721e+08 | 1.41213e+10 | 5.43162e+09 | 3.575 | 0.069 | 5.698 | 3.121 | 7.883 | 6.818 | 0.104 | 0.109 | 12.804 | 2.267 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_15\_PT10\_L\_S2-E3\_1\_4446.d | 9995 | 1126 | 4.72838e+08 | 2.01067e+10 | 7.58594e+09 | 3.644 | 0.07 | 5.773 | 3.031 | 7.88 | 7.016 | 0.083 | 0.096 | 12.848 | 2.265 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_16\_PT09\_N\_S2-F1\_1\_4447.d | 1655 | 432 | 2.56959e+08 | 1.01553e+10 | 4.24406e+09 | 3.237 | 0.066 | 6.885 | 3.232 | 7.919 | 7.005 | 0.465 | 0.098 | 12.88 | 2.287 |
| D:\\Data\\2025\\ERI2409\\20251209\_ERI2409\_B2\_17\_POOL6\_S2-F2\_1\_4448.d | 10818 | 1186 | 4.56469e+08 | 1.87e+10 | 6.72275e+09 | 3.569 | 0.071 | 6.149 | 3.142 | 7.787 | 7.099 | 0.161 | 0.091 | 12.917 | 2.255 |

… (more columns in the original file)

## tendon\_gene\_sets\_v3.gmt

[Open the file](inputs/tendon_gene_sets_v3.gmt) · GMT file, 4 KB

```
COLLAGENS	Matrisome: fibrillar, FACIT, network and beaded collagens	COL1A1	COL1A2	COL2A1	COL3A1	COL4A1	COL4A2	COL5A1	COL5A2	COL5A3	COL6A1	COL6A2	COL6A3	COL6A6	COL8A1	COL11A1	COL11A2	COL12A1	COL14A1	COL15A1	COL16A1	COL18A1	COL21A1	COL22A1	COL7A1	COL9A1	COL10A1	COL24A1	COL27A1
PROTEOGLYCANS	Matrisome: SLRPs, hyalectans, link proteins	DCN	BGN	FMOD	LUM	PRELP	ASPN	OGN	CHAD	VCAN	ACAN	HAPLN1	HAPLN3	PRG4	HSPG2	OMD	PODN	SRPX2	ECM2	KERA	EPYC	NCAN	BCAN	ESM1
ECM_GLYCOPROTEINS	Matrisome: structural ECM glycoproteins	FN1	TNC	TNXB	COMP	THBS1	THBS2	THBS3	THBS4	CILP	CILP2	POSTN	TGFBI	FBN1	FBN2	FBLN1	FBLN2	FBLN5	EFEMP1	EFEMP2	ELN	EMILIN1	EMILIN2	MFAP2	MFAP4	MFAP5	MGP	MATN2	MATN3	MATN4	LAMA2	LAMA4	LAMA5	LAMB1	LAMB2	LAMC1	NID1	NID2	SPARC	SPP1	VTN	VWA1	AEBP1	DPT	ABI3BP	FNDC1	LTBP1	LTBP2	LTBP4	IGFBP5	IGFBP6	IGFBP7	ECM1	EDIL3	SMOC1	SMOC2	CRTAC1	TNN	PCOLCE	PCOLCE2	NPNT	VWF	MATN1	TNR	SPON1	SPON2	IBSP
ECM_REGULATORS	Matrisome: proteases, inhibitors, crosslinking enzymes	MMP2	MMP3	MMP14	TIMP1	TIMP2	TIMP3	HTRA1	HTRA3	LOX	LOXL1	LOXL2	LOXL3	PLOD1	PLOD2	PLOD3	P4HA1	P4HA2	P4HB	P3H1	P3H3	CRTAP	SERPINH1	SERPINF1	SERPINE2	SERPINB1	SERPINB6	TGM2	F13A1	CTSB	CTSD	CTSK	CTSZ	CTSS	ADAMTSL4	BMP1	CST3	CSTB	CTSG	A2M	ITIH1	ITIH2	ITIH3	ITIH4	ITIH5	MMP1	MMP9	MMP13	ADAMTS4	ADAMTS5
SECRETORY_PATHWAY	ER folding, translocon, glycosylation, COPI/COPII	HSPA5	HSP90B1	CALR	CANX	PDIA3	PDIA4	PDIA6	PDIA5	ERP29	ERP44	TXNDC5	HYOU1	GANAB	PRKCSH	UGGT1	DNAJB11	DNAJC3	SDF2L1	MANF	FKBP7	FKBP9	FKBP10	FKBP11	PPIB	PPIC	RCN1	RCN3	CALU	SSR1	SSR4	RPN1	RPN2	DDOST	STT3A	STT3B	SEC61B	SEC22B	LMAN1	LMAN2	TMED2	TMED9	TMED10	SEC13	SEC23A	SEC24C	SEC31A	COPA	COPB1	COPB2	COPG1	COPE	ARCN1	SAR1A	MIA3	KDELR2	P4HB	SERPINH1
CYTOSOLIC_RIBOSOME	Large and small subunit proteins	RPL3	RPL4	RPL5	RPL6	RPL7	RPL7A	RPL8	RPL9	RPL10	RPL10A	RPL11	RPL12	RPL13	RPL13A	RPL14	RPL15	RPL17	RPL18	RPL18A	RPL19	RPL21	RPL22	RPL23	RPL23A	RPL24	RPL26	RPL27	RPL27A	RPL28	RPL30	RPL31	RPL32	RPL34	RPL35	RPL35A	RPL36	RPL37A	RPL38	RPLP0	RPLP1	RPLP2	RPSA	RPS2	RPS3	RPS3A	RPS4X	RPS5	RPS6	RPS7	RPS8	RPS9	RPS10	RPS11	RPS12	RPS13	RPS14	RPS15	RPS15A	RPS16	RPS17	RPS18	RPS19	RPS20	RPS21	RPS23	RPS24	RPS25	RPS26	RPS27	RPS28
PROTEASOME	20S core, 19S and 11S regulators	PSMA1	PSMA2	PSMA3	PSMA4	PSMA5	PSMA6	PSMA7	PSMB1	PSMB2	PSMB3	PSMB4	PSMB5	PSMB6	PSMB7	PSMB8	PSMB9	PSMB10	PSMC1	PSMC2	PSMC3	PSMC4	PSMC5	PSMC6	PSMD1	PSMD2	PSMD3	PSMD4	PSMD5	PSMD6	PSMD7	PSMD8	PSMD11	PSMD12	PSMD13	PSMD14	PSME1	PSME2	ADRM1
GLYCOLYSIS_PPP	Glycolysis, glycogen and pentose phosphate	HK1	GPI	PFKL	PFKM	PFKP	ALDOA	ALDOC	TPI1	GAPDH	PGK1	PGAM1	ENO1	ENO2	PKM	LDHA	LDHB	PGM1	PGM2	TALDO1	TKT	PGD	G6PD	PGLS	UGP2	PYGB	PYGL	GBE1	AKR1B1	AKR1A1	UGDH
OXPHOS	Respiratory chain complexes I-V	ATP5F1A	ATP5F1B	ATP5F1C	ATP5F1D	ATP5PB	ATP5PD	ATP5PF	ATP5PO	ATP5MG	ATP5ME	NDUFA4	NDUFA9	NDUFS1	NDUFS2	NDUFS3	NDUFV1	NDUFB10	UQCRC1	UQCRC2	UQCRFS1	UQCRB	CYC1	CYCS	COX4I1	COX5A	COX5B	COX6B1	COX6C	MT-CO2	SDHA	SDHB	NDUFA2	NDUFS8	COX7A2
STRIATED_MUSCLE	Sarcomere and muscle-restricted proteins	MYH1	MYH2	MYH7	MYL1	MYL2	MYL3	MYLPF	MYBPC1	MYBPC2	TTN	NEB	ACTN2	ACTN3	TNNT1	TNNT3	TNNI1	TNNI2	TNNC1	TNNC2	TPM3	CKM	CA3	MB	DES	CASQ1	ATP2A1	ATP2A2	LDB3	MYOZ1	PYGM	FHL1	TCAP	CRYAB	HSPB6	HSPB7	PVALB
MYELOID	Neutrophil and macrophage markers	MPO	ELANE	LTF	LYZ	S100A8	S100A9	S100A12	CAMP	DEFA3	AZU1	ITGAM	ITGB2	CD14	CD163	MRC1	CORO1A	LCP1	CYBB	PTPRC	AIF1	CHIT1	MNDA	CD68	MMP8
ERYTHROCYTE	Red cell cytosol and membrane	HBA1	HBB	HBD	CA1	CA2	SLC4A1	SPTA1	SPTB	ANK1	EPB41	EPB42	BLVRB	PRDX2	CAT	AHSP
BLOOD_PLASMA	Liver-derived and circulating plasma proteins, immunoglobulins	ALB	TF	HP	HPX	APOA1	APOA2	APOA4	APOB	APOC3	APOD	APOE	APOH	CLU	FGA	FGB	FGG	F2	PLG	KNG1	HRG	AHSG	AMBP	ORM1	SERPINA1	SERPINA3	SERPINC1	SERPIND1	SERPING1	C3	C4B	C1QA	C1QB	C1QC	C5	C6	C7	C8A	C8B	C8G	C9	CFB	CFH	CFI	C1R	C1S	TTR	RBP4	GC	LRG1	A1BG	CP	AZGP1	IGHG1	IGHG2	IGHG3	IGHG4	IGHA1	IGHM	IGKC	IGLC2	JCHAIN	CPN2	GSN	FETUB	F9	F10	PROS1	LBP	IGLC3	SERPINA4	F13B
```
