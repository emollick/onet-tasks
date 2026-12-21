# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-10-14\_Gardner\_funding\_and\_patent.eml

[Open the file](inputs/2026-10-14_Gardner_funding_and_patent.eml) · email, 2 KB

```
From: Lucas Gardner <lgardner@kickapoocreekpopcorn.com>
To: Yuki Guerrero <yguerrero@kickapoocreekpopcorn.com>
Cc: Theresa Porter <tporter@kickapoocreekpopcorn.com>
Date: Wed, 14 Oct 2026 16:47:10 -0500
Subject: funding line etc for the paper

Hi Yuki,

Theresa said you need the boring bits from me.

Funding: Central Illinois Popcorn Growers Council, grant CIPGC-2022-07. They paid for the 2023 and 2025 field trials and the sequencing. They like to see the number. Nobody at the Council had a say in the design or the write-up.

Who we are, if the journal asks: all five authors are on the payroll here, and Theresa and I own the company between us. We sell popcorn hybrids with KC27 as a parent and we plan to sell qPE1 marker testing to other breeders.

Patent: I have an hour with our patent attorney on Thursday Nov 12 to talk about a provisional on the qPE1 markers and the KC27 haplotype. Nothing is filed yet. Two of the people asking about a license are in Spain and France, so it is not only a US thing. Until that is sorted please keep the KASP primer sequences out of anything that leaves the building. If the journal wants them, tell them they can have them under a material transfer agreement or whatever you think is reasonable.

D914 is licensed but the license lets us publish on it. I checked.

Lucas

Lucas Gardner
Business Manager, Kickapoo Creek Popcorn Genetics
Peoria, IL
```

## GGR\_instructions\_research\_notes.pdf

[Open the file](inputs/GGR_instructions_research_notes.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Grain Genetics Reports, Instructions for authors, Research Notes
Page 1
Grain Genetics Reports
Instructions for authors: Research Notes. Revised February 2026. Special issue “Specialty Maize” closes 30
October 2026.
1. Scope
Research Notes report a single complete finding in the genetics of grain crops. They go to two referees and are
read mostly by breeders and geneticists.
2. Length and layout
Item
Limit
Title
20 words
Abstract
200 words, one paragraph, no citations
Main text (Introduction to the end of Discussion)
2,500 words
Figures and tables in the main text
4 in total
References
30
Supplementary material
One .xlsx file, sheets named Table S1, Table S2 and
so on, each with a title row
Submit one Word file, 12 point, double spaced, with line and page numbers. Order: title, authors and affiliations,
abstract, up to six keywords, Introduction, Materials and methods, Results, Discussion, Data availability,
Funding, Competing interests, Author contributions, References. Place each table and figure, with its legend,
near its first mention.
3. Figures
• Width 85 mm (one column) or 174 mm (two columns). Maximum height 220 mm.
• Lettering in a sans serif face, 7 to 9 point at final size. Panels marked A, B, C.
• Supply each figure as a separate file as well: PDF for line work, or TIFF at 600 dpi.
• Colours must be readable by colour-blind readers and in grey.
• No title inside the figure. The legend must stand alone.
4. Statistics
• Give n and the meaning of any error bar in each legend.
• Give effect sizes with 95% confidence intervals and exact P values. Write P < 0.0001 below that level.
• Name the test used and the software.
5. Nomenclature
Follow the maize nomenclature standard kept by the maize community database. Give the reference assembly for
every physical position. Use gene model identifiers for genes that have not been named by function.
6. Data availability
Readers must be able to repeat the work. Genotypes, phenotypes and marker positions belong in the
supplementary file or a public archive. Primer sequences are expected for markers used in mapping. If any cannot
be released, say so in the statement, give the terms on which they can be had, and tell the Editor when you
submit.

--- page 2 of 2 ---
Grain Genetics Reports, Instructions for authors, Research Notes
Page 2
7. Funding and competing interests
Name each funder and grant number and the part the funder played. Declare employment, ownership, patents
filed or planned, and products linked to the work.
8. Author contributions
Use CRediT roles. All authors must have read and approved the submitted version.
9. References
Cite by name and year in the text. List alphabetically: Author AA, Author BB (year) Title. Journal volume:pages.
Give the first ten authors, then “et al.”
10. What happens after you submit
The editorial office checks format within three working days. Manuscripts that pass are sent to referees and, at
the same time, posted with a DOI on our open preprint server, GrainRxiv. Authors who do not want this must
untick the box on page 2 of the submission form. A posted preprint cannot be withdrawn. First decisions take
about six weeks. There is no charge for Research Notes in special issues.
```

## RL\_analysis\_notes.txt

[Open the file](inputs/RL_analysis_notes.txt) · text, 3 KB

```
qPE1 paper, analysis notes
Ryan Lee, 18 Sep 2026
For whoever writes it up. R 4.3.2, qtl 1.66, DESeq2 1.42.

1. GENOTYPE QC (marker_qc_f2.csv)
   112 F2 plants, KC27 x D914, GBS. 1,214 SNP markers after call rate and MAF.
   Tested each marker for 1:2:1. Dropped 32 at p < 1e-4, left 1,182 for the scan.
   The 32 are all one run at the top of chr4, hardly any DD calls. Paralog junk,
   GBS does that.
   KK = KC27 homozygote, DD = D914 homozygote. Missing calls filled from flanking markers.
   cM are interpolated from a consensus map, not re-estimated.

2. F2:3 SCAN (scan_f23_lod.csv, f23_family_means.csv)
   112 F2:3 families, 2 sites 2023, 2 reps each, phenotype = mean of the two site means.
   Trait is popping expansion (EV, cm3/g). Mean 15.1, SD 4.6, range 4.0 to 27.7.
   Sites correlate r = 0.80.
   Haley-Knott, additive + dominance, one QTL at a time.
   1,000 permutations: 5% genome-wide LOD = 3.85, 10% = 3.51

  QTL    chr marker             cM    LOD  p(gw)   1.5-LOD interval (bp, v5)     %var       a      d
  qPE1     1 S1_26000842       40.5   7.82   0.000    18,095,314 -  29,635,787    27.5    3.73   0.16
  qPE5     5 S5_195841122     108.2   4.54   0.008   191,973,633 - 204,199,701    17.0   -2.59  -1.22
  -        8 S8_118105440      72.9   2.91   0.314    84,582,449 - 143,136,703    11.3    2.28   0.41

   a > 0 means the KC27 allele raises EV. p(gw) 0.000 = none of 1,000 permutations.
   Family means by genotype at the peak, KK / KD / DD:
     chr1   18.9 (n=22)  15.3 (n=65)  11.4 (n=25)
     chr5   13.2 (n=28)  14.6 (n=57)  18.4 (n=27)
     chr8   17.2 (n=26)  15.3 (n=61)  12.6 (n=25)
   chr1 KK - DD = 7.5, 95% CI 5.1 to 9.9. By site 6.5 Peoria, 8.4 Manito.
   Nothing else in the genome over threshold.

3. NILs, 2025 (popping_log_2025.xlsx)
   NIL-K minus NIL-D, t test on pops:
     Peoria   33.5 vs 29.7   diff 3.8   n = 18 and 18   p = 4.1e-11
     Manito   34.9 vs 25.7   diff 9.2   n = 18 and 18   p = 5.0e-22
     both     34.2 vs 27.7   diff 6.5   n = 36 and 36   p = 2.6e-22
              95% CI 5.6 to 7.4
   Lines up with the 7.5 from the F2:3s.

4. FINE MAPPING (qPE1_recombinants.xlsx)
   12 homozygous recombinants, 11 KASP markers. Called K-like or D-like on the mean over sites.
   Right side: R08 and R07 put it left of KPE1-08.
   Left side: R09 puts it right of KPE1-06.
   Interval KPE1-06 to KPE1-08, 23,508,277 to 24,412,095, 0.90 Mb.

5. GENES (qPE1_region_genes_rnaseq.xlsx)
   19 gene models between KPE1-06 and KPE1-08. One of the 19 is differentially expressed in 20 DAP
   pericarp: Zm00001eb007960, cellulose synthase A subunit, up 3.1-fold in NIL-K, padj 4.3e-05.

Figures are up to you. I have nothing drawn that is fit to show anybody.
```

## f23\_family\_means.csv

[Open the file](inputs/f23_family_means.csv) · CSV table, 5 KB

| family | geno\_S1\_26000842 | geno\_S5\_195841122 | geno\_S8\_118105440 | EV\_Peoria23 | H2O\_Peoria23 | EV\_Manito23 | H2O\_Manito23 | EV\_mean |
|---|---|---|---|---|---|---|---|---|
| PD-001 | KD | KD | DD | 15.7 | 13.9 | 17.4 | 14.2 | 16.55 |
| PD-002 | KD | KD | DD | 15.6 | 13.7 | 20.7 | 13.9 | 18.15 |
| PD-003 | KK | DD | KD | 22.5 | 13.9 | 23.8 | 14.1 | 23.15 |
| PD-004 | KD | KD | KK | 24.7 | 13.9 | 27.7 | 13.9 | 26.20 |
| PD-005 | DD | DD | KK | 21.8 | 14.1 | 17.7 | 14.1 | 19.75 |
| PD-006 | DD | DD | DD | 16.2 | 13.9 | 16.6 | 14.0 | 16.40 |
| PD-007 | DD | KD | KD | 12.5 | 14.0 | 9.0 | 14.3 | 10.75 |
| PD-008 | DD | DD | DD | 9.1 | 14.1 | 3.0 | 13.7 | 6.05 |
| PD-009 | KD | KD | KK | 17.3 | 13.8 | 17.5 | 14.0 | 17.40 |
| PD-010 | KD | KD | DD | 12.2 | 14.1 | 11.7 | 14.1 | 11.95 |
| PD-011 | KD | KK | DD | 14.5 | 14.0 | 9.9 | 14.2 | 12.20 |
| PD-012 | DD | KK | KD | 10.4 | 13.8 | 9.3 | 14.2 | 9.85 |
| PD-013 | KD | DD | KD | 10.8 | 14.0 | 11.4 | 14.0 | 11.10 |
| PD-014 | KD | KK | KD | 11.6 | 13.9 | 12.8 | 14.3 | 12.20 |
| PD-015 | KD | DD | KD | 15.1 | 13.6 | 14.1 | 14.1 | 14.60 |
| PD-016 | KD | KD | KK | 13.2 | 13.9 | 11.6 | 13.9 | 12.40 |
| PD-017 | KD | DD | KD | 15.7 | 14.3 | 18.0 | 14.1 | 16.85 |
| PD-018 | KD | KK | DD | 9.0 | 13.9 | 5.8 | 14.0 | 7.40 |
| PD-019 | DD | KD | DD | 4.4 | 14.1 | 9.4 | 14.0 | 6.90 |
| PD-020 | KD | DD | DD | 15.7 | 13.9 | 11.3 | 14.1 | 13.50 |
| PD-021 | KD | KD | DD | 15.3 | 13.9 | 14.8 | 14.2 | 15.05 |
| PD-022 | KD | KK | KK | 14.4 | 13.6 | 14.3 | 14.1 | 14.35 |
| PD-023 | DD | KD | KD | 11.0 | 13.9 | 6.8 | 14.2 | 8.90 |
| PD-024 | KK | KD | KD | 21.6 | 13.8 | 22.6 | 13.7 | 22.10 |
| PD-025 | KK | KK | KD | 15.5 | 14.1 | 15.7 | 14.0 | 15.60 |
| PD-026 | DD | KD | KD | 18.4 | 13.9 | 11.9 | 13.9 | 15.15 |
| PD-027 | KD | KD | KD | 16.2 | 13.9 | 9.4 | 13.9 | 12.80 |
| PD-028 | KD | KD | DD | 9.5 | 13.9 | 11.1 | 14.0 | 10.30 |
| PD-029 | DD | DD | KD | 17.3 | 13.9 | 11.8 | 14.0 | 14.55 |
| PD-030 | KD | DD | KK | 24.9 | 14.0 | 25.4 | 14.2 | 25.15 |
| PD-031 | KK | DD | KD | 26.4 | 14.0 | 24.0 | 14.0 | 25.20 |
| PD-032 | DD | KK | DD | 4.9 | 14.1 | 3.0 | 14.0 | 3.95 |
| PD-033 | KD | KD | KK | 17.7 | 14.0 | 13.9 | 14.0 | 15.80 |
| PD-034 | KK | KK | KD | 17.1 | 14.0 | 18.7 | 13.9 | 17.90 |
| PD-035 | KD | KD | KD | 17.2 | 14.0 | 13.8 | 14.0 | 15.50 |
| PD-036 | KD | DD | KK | 21.4 | 14.1 | 24.9 | 14.0 | 23.15 |
| PD-037 | KD | DD | KD | 23.3 | 13.9 | 21.3 | 14.3 | 22.30 |
| PD-038 | KK | KD | KD | 15.7 | 14.0 | 11.3 | 13.9 | 13.50 |
| PD-039 | KK | KD | KK | 17.6 | 13.9 | 15.1 | 13.9 | 16.35 |
| PD-040 | DD | KD | DD | 12.4 | 13.9 | 5.5 | 14.1 | 8.95 |
| PD-041 | KD | KD | DD | 17.1 | 13.9 | 19.7 | 14.1 | 18.40 |
| PD-042 | KD | KD | KD | 11.7 | 13.9 | 13.9 | 13.8 | 12.80 |
| PD-043 | KD | KD | KK | 18.3 | 14.0 | 14.2 | 13.9 | 16.25 |
| PD-044 | KK | KK | KD | 18.8 | 14.0 | 17.1 | 13.9 | 17.95 |
| PD-045 | DD | KD | KK | 11.6 | 14.0 | 6.3 | 14.0 | 8.95 |
| PD-046 | KD | DD | KD | 20.1 | 14.0 | 21.7 | 14.1 | 20.90 |
| PD-047 | KK | KD | KD | 20.2 | 14.0 | 25.0 | 14.3 | 22.60 |
| PD-048 | KD | KK | KK | 12.7 | 14.1 | 10.2 | 13.9 | 11.45 |
| PD-049 | KD | KD | KD | 18.9 | 14.0 | 18.0 | 13.7 | 18.45 |
| PD-050 | KK | KK | KD | 17.9 | 14.0 | 15.4 | 13.8 | 16.65 |
| PD-051 | KD | KD | KD | 16.6 | 13.7 | 17.0 | 13.8 | 16.80 |
| PD-052 | KD | DD | KK | 18.7 | 13.9 | 15.0 | 14.0 | 16.85 |
| PD-053 | DD | KD | KD | 13.0 | 13.8 | 9.4 | 13.9 | 11.20 |
| PD-054 | KK | KK | KK | 19.6 | 14.1 | 23.7 | 13.8 | 21.65 |
| PD-055 | KD | DD | KD | 16.9 | 14.1 | 12.4 | 14.1 | 14.65 |
| PD-056 | KD | KK | KD | 17.4 | 13.9 | 10.4 | 13.8 | 13.90 |
| PD-057 | DD | KK | DD | 13.2 | 14.1 | 6.1 | 13.8 | 9.65 |
| PD-058 | KD | KD | DD | 12.6 | 13.7 | 12.1 | 14.1 | 12.35 |
| PD-059 | KD | KD | KD | 17.6 | 13.9 | 12.2 | 13.9 | 14.90 |

… (53 more rows in the original file)

## lines\_and\_crosses.xlsx

[Open the file](inputs/lines_and_crosses.xlsx) · Excel workbook, 8 KB

**Sheet: Lines**

| Kickapoo Creek Popcorn Genetics, working line sheet, updated T. Porter 6 Mar 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| line | type | origin | kernel | dent-sterile | days to silk | EV typical | stalk lodging % | notes |
| KC11 | popcorn inbred | KC pop. 2, S7 | pearl, yellow | yes | 66 | 31 | 22 | good silk, small ear |
| KC19 | popcorn inbred | KC pop. 2, S8 | pearl, white | yes | 68 | 30 | 28 |   |
| KC27 | popcorn inbred | (KC11 x KC08) S8 | pearl, yellow | yes | 69 | 34 | 31 | best popper we have, falls over |
| KC31 | popcorn inbred | South American synthetic, S6 | rice, yellow | no | 74 | 29 | 18 | takes dent pollen, keep isolated |
| KC33 | popcorn inbred | KC27 x KC19, S6 | pearl, yellow | yes | 68 | 33 | 26 |   |
| KC40 | popcorn inbred | KC27 x KC31, S5 | pearl, yellow | seg. | 71 | 31 | 21 | not fixed, do not use for seed blocks |
| D914 | dent inbred | stiff stalk type, licensed 2018 | dent, yellow | no | 73 | 2 | 4 | stalk and root donor |
| D922 | dent inbred | non stiff stalk type, licensed 2018 | dent, yellow | no | 75 | 2 | 6 |   |
| NIL-K | NIL | KC27\*4/D914, BC3F3 | pearl, yellow | yes | 69 | 34 | 30 | qPE1 from KC27 |
| NIL-D | NIL | KC27\*4/D914, BC3F3 | pearl, yellow | yes | 69 |   | 29 | qPE1 from D914 |

**Sheet: Crosses**

| date | nursery | cross no. | female | male | ears pollinated | ears saved | kernels | what for | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 2020-07-14 | Peoria | 20-031 | KC11 | KC19 | 8 | 8 | 2310 | hybrid test |   |
| 2020-07-15 | Peoria | 20-034 | KC27 | KC19 | 8 | 7 | 1985 | KC33 pop. |   |
| 2020-07-18 | Peoria | 20-041 | KC27 | D914 | 6 | 1 | 3 | mapping F1 | poor set, 5 ears blank. Silks fine. 3 kernels look like selfs, tossed |
| 2020-07-19 | Peoria | 20-042 | D914 | KC27 | 6 | 6 | 2644 | mapping F1 | full set |
| 2020-07-20 | Peoria | 20-044 | KC27 | D914 | 5 | 0 | 0 | mapping F1 | tried again fresh pollen, nothing |
| 2020-07-20 | Peoria | 20-047 | KC31 | D914 | 5 | 5 | 1702 | stalk, side project | good set |
| 2020-07-22 | Peoria | 20-052 | KC19 | D922 | 4 | 0 | 0 | stalk, side project | blank |
| 2020-07-22 | Peoria | 20-053 | D922 | KC19 | 4 | 4 | 1590 | stalk, side project |   |
| 2021-07-12 | Peoria | 21-006 | F1 (20-042) | self | 10 | 10 | 3870 | F2 | used ear 4 for the 112 F2 |
| 2021-07-14 | Peoria | 21-009 | F1 (20-042) | KC27 | 6 | 6 | 1933 | BC1 |   |
| 2021-07-21 | Peoria | 21-018 | KC33 | self | 12 | 12 | 3105 | S3 |   |
| 2022-01-28 | Juana Diaz PR | 22W-03 | BC1 | KC27 | 14 | 13 | 2890 | BC2 | KC27 as male all the way through |
| 2022-07-09 | Peoria | 22-011 | F2 plants | self | 112 | 112 |   | F2:3 families PD-001 to PD-112 | all 112 made seed |
| 2022-07-19 | Peoria | 22-020 | BC2 | KC27 | 16 | 15 | 3322 | BC3 |   |
| 2022-07-23 | Peoria | 22-027 | KC40 | self | 10 | 9 | 2016 | S4 |   |
| 2023-07-11 | Peoria | 23-002 | F2:3 rows | sib | 448 | 431 |   | 2023 trial grain | with Manito |
| 2024-01-25 | Juana Diaz PR | 24W-01 | BC3F1 (het qPE1) | self | 9 | 9 | 2460 | BC3F2 family BC3-0417 and sisters | picked on chr1 after 2023 popping |
| 2024-07-16 | Peoria | 24-008 | BC3F2 recombinants | self | 31 | 29 |   | BC3F3 | 1,140 plants screened |
| 2025-02-03 | Juana Diaz PR | 25W-101 to 161 | BC3F3 homozygotes | sib | 84 | 84 |   | NILs and R01 to R12, trial seed |   |

## marker\_qc\_f2.csv

[Open the file](inputs/marker_qc_f2.csv) · CSV table, 70 KB

| marker | chr | pos\_bp\_v5 | cM | n\_called | n\_KK | n\_KD | n\_DD | chisq\_121 | p\_121 | kept |
|---|---|---|---|---|---|---|---|---|---|---|
| S1\_726633 | 1 | 726633 | 1.31 | 111 | 32 | 60 | 19 | 3.77 | 1.51e-01 | Y |
| S1\_2339997 | 1 | 2339997 | 4.17 | 109 | 31 | 57 | 21 | 2.06 | 3.56e-01 | Y |
| S1\_3933974 | 1 | 3933974 | 6.95 | 110 | 29 | 59 | 22 | 1.47 | 4.79e-01 | Y |
| S1\_4640143 | 1 | 4640143 | 8.17 | 99 | 25 | 54 | 20 | 1.32 | 5.16e-01 | Y |
| S1\_10960450 | 1 | 10960450 | 18.63 | 109 | 26 | 56 | 27 | 0.1 | 9.51e-01 | Y |
| S1\_12477847 | 1 | 12477847 | 21.03 | 103 | 25 | 54 | 24 | 0.26 | 8.77e-01 | Y |
| S1\_13519101 | 1 | 13519101 | 22.65 | 107 | 26 | 56 | 25 | 0.25 | 8.81e-01 | Y |
| S1\_14505621 | 1 | 14505621 | 24.16 | 108 | 27 | 54 | 27 | 0.0 | 1.00e+00 | Y |
| S1\_17347773 | 1 | 17347773 | 28.43 | 105 | 25 | 55 | 25 | 0.24 | 8.88e-01 | Y |
| S1\_18095314 | 1 | 18095314 | 29.52 | 106 | 23 | 57 | 26 | 0.77 | 6.79e-01 | Y |
| S1\_20486702 | 1 | 20486702 | 32.97 | 112 | 26 | 61 | 25 | 0.91 | 6.34e-01 | Y |
| S1\_20574153 | 1 | 20574153 | 33.09 | 107 | 23 | 60 | 24 | 1.6 | 4.50e-01 | Y |
| S1\_21872048 | 1 | 21872048 | 34.91 | 109 | 23 | 60 | 26 | 1.28 | 5.29e-01 | Y |
| S1\_22563459 | 1 | 22563459 | 35.87 | 98 | 19 | 55 | 24 | 1.98 | 3.72e-01 | Y |
| S1\_24077920 | 1 | 24077920 | 37.94 | 108 | 24 | 60 | 24 | 1.33 | 5.13e-01 | Y |
| S1\_24590651 | 1 | 24590651 | 38.63 | 104 | 21 | 59 | 24 | 2.06 | 3.57e-01 | Y |
| S1\_25385505 | 1 | 25385505 | 39.69 | 107 | 21 | 61 | 25 | 2.4 | 3.01e-01 | Y |
| S1\_26000842 | 1 | 26000842 | 40.5 | 109 | 22 | 64 | 23 | 3.33 | 1.89e-01 | Y |
| S1\_26618101 | 1 | 26618101 | 41.31 | 102 | 20 | 59 | 23 | 2.69 | 2.61e-01 | Y |
| S1\_26627281 | 1 | 26627281 | 41.32 | 112 | 22 | 65 | 25 | 3.05 | 2.17e-01 | Y |
| S1\_26816943 | 1 | 26816943 | 41.57 | 108 | 22 | 64 | 22 | 3.7 | 1.57e-01 | Y |
| S1\_27762029 | 1 | 27762029 | 42.8 | 111 | 22 | 63 | 26 | 2.32 | 3.14e-01 | Y |
| S1\_28992328 | 1 | 28992328 | 44.37 | 110 | 21 | 63 | 26 | 2.78 | 2.49e-01 | Y |
| S1\_29635787 | 1 | 29635787 | 45.18 | 107 | 23 | 58 | 26 | 0.93 | 6.30e-01 | Y |
| S1\_31498442 | 1 | 31498442 | 47.48 | 108 | 23 | 60 | 25 | 1.41 | 4.95e-01 | Y |
| S1\_33018170 | 1 | 33018170 | 49.31 | 112 | 25 | 61 | 26 | 0.91 | 6.34e-01 | Y |
| S1\_33267870 | 1 | 33267870 | 49.61 | 101 | 20 | 58 | 23 | 2.41 | 3.00e-01 | Y |
| S1\_33536984 | 1 | 33536984 | 49.93 | 109 | 23 | 60 | 26 | 1.28 | 5.29e-01 | Y |
| S1\_33597162 | 1 | 33597162 | 50.0 | 107 | 22 | 60 | 25 | 1.75 | 4.17e-01 | Y |
| S1\_33868234 | 1 | 33868234 | 50.32 | 110 | 24 | 60 | 26 | 0.98 | 6.12e-01 | Y |
| S1\_37215942 | 1 | 37215942 | 54.18 | 104 | 24 | 58 | 22 | 1.46 | 4.82e-01 | Y |
| S1\_38044852 | 1 | 38044852 | 55.1 | 111 | 24 | 60 | 27 | 0.89 | 6.40e-01 | Y |
| S1\_43330843 | 1 | 43330843 | 60.73 | 112 | 23 | 58 | 31 | 1.29 | 5.26e-01 | Y |
| S1\_45849676 | 1 | 45849676 | 63.25 | 106 | 22 | 55 | 29 | 1.08 | 5.84e-01 | Y |
| S1\_45942339 | 1 | 45942339 | 63.34 | 111 | 24 | 57 | 30 | 0.73 | 6.94e-01 | Y |
| S1\_46536584 | 1 | 46536584 | 63.92 | 108 | 23 | 57 | 28 | 0.8 | 6.72e-01 | Y |
| S1\_46741081 | 1 | 46741081 | 64.12 | 112 | 24 | 58 | 30 | 0.79 | 6.75e-01 | Y |
| S1\_47098832 | 1 | 47098832 | 64.47 | 109 | 24 | 55 | 30 | 0.67 | 7.15e-01 | Y |
| S1\_48649129 | 1 | 48649129 | 65.94 | 96 | 21 | 54 | 21 | 1.5 | 4.72e-01 | Y |
| S1\_49498455 | 1 | 49498455 | 66.72 | 108 | 26 | 57 | 25 | 0.35 | 8.39e-01 | Y |
| S1\_50277205 | 1 | 50277205 | 67.44 | 112 | 26 | 61 | 25 | 0.91 | 6.34e-01 | Y |
| S1\_53009805 | 1 | 53009805 | 69.87 | 106 | 29 | 54 | 23 | 0.72 | 6.99e-01 | Y |
| S1\_53821216 | 1 | 53821216 | 70.56 | 100 | 27 | 52 | 21 | 0.88 | 6.44e-01 | Y |
| S1\_55925674 | 1 | 55925674 | 72.33 | 110 | 30 | 57 | 23 | 1.04 | 5.96e-01 | Y |
| S1\_57968733 | 1 | 57968733 | 73.98 | 108 | 29 | 56 | 23 | 0.81 | 6.65e-01 | Y |
| S1\_59235911 | 1 | 59235911 | 74.97 | 106 | 28 | 54 | 24 | 0.34 | 8.44e-01 | Y |
| S1\_61036758 | 1 | 61036758 | 76.34 | 108 | 31 | 53 | 24 | 0.94 | 6.24e-01 | Y |
| S1\_62656728 | 1 | 62656728 | 77.52 | 101 | 27 | 51 | 23 | 0.33 | 8.49e-01 | Y |
| S1\_63492322 | 1 | 63492322 | 78.12 | 106 | 27 | 53 | 26 | 0.02 | 9.91e-01 | Y |
| S1\_64592985 | 1 | 64592985 | 78.9 | 105 | 25 | 53 | 27 | 0.09 | 9.58e-01 | Y |
| S1\_65718483 | 1 | 65718483 | 79.67 | 109 | 27 | 56 | 26 | 0.1 | 9.51e-01 | Y |
| S1\_69059689 | 1 | 69059689 | 81.85 | 110 | 26 | 54 | 30 | 0.33 | 8.49e-01 | Y |
| S1\_69313524 | 1 | 69313524 | 82.01 | 106 | 23 | 53 | 30 | 0.92 | 6.30e-01 | Y |
| S1\_70162089 | 1 | 70162089 | 82.54 | 103 | 22 | 53 | 28 | 0.79 | 6.75e-01 | Y |
| S1\_70300611 | 1 | 70300611 | 82.63 | 108 | 25 | 55 | 28 | 0.2 | 9.03e-01 | Y |
| S1\_71568937 | 1 | 71568937 | 83.39 | 111 | 27 | 54 | 30 | 0.24 | 8.85e-01 | Y |
| S1\_72166145 | 1 | 72166145 | 83.75 | 112 | 27 | 55 | 30 | 0.2 | 9.06e-01 | Y |
| S1\_74583197 | 1 | 74583197 | 85.13 | 107 | 25 | 54 | 28 | 0.18 | 9.15e-01 | Y |
| S1\_78318057 | 1 | 78318057 | 87.11 | 107 | 28 | 53 | 26 | 0.08 | 9.59e-01 | Y |

… (1,155 more rows in the original file)

## popcorn\_refs.bib

[Open the file](inputs/popcorn_refs.bib) · BIB file, 4 KB

```
@article{Babu2006, author={Babu, R. and Nair, S. K. and Kumar, A. and Rao, H. S. and Verma, P. and Gahalain, A. and Singh, I. S. and Gupta, H. S.}, title={Mapping {QTLs} for popping ability in a popcorn x flint corn cross}, journal={Theoretical and Applied Genetics}, year={2006}, volume={112}, pages={1392--1399}}

@article{Bradbury2007, author={Bradbury, P. J. and Zhang, Z. and Kroon, D. E. and Casstevens, T. M. and Ramdoss, Y. and Buckler, E. S.}, title={{TASSEL}: software for association mapping of complex traits in diverse samples}, journal={Bioinformatics}, year={2007}, volume={23}, pages={2633--2635}}

@article{Broman2003, author={Broman, K. W. and Wu, H. and Sen, S. and Churchill, G. A.}, title={{R/qtl}: {QTL} mapping in experimental crosses}, journal={Bioinformatics}, year={2003}, volume={19}, pages={889--890}}

@article{Churchill1994, author={Churchill, G. A. and Doerge, R. W.}, title={Empirical threshold values for quantitative trait mapping}, journal={Genetics}, year={1994}, volume={138}, pages={963--971}}

@article{Dobin2013, author={Dobin, A. and Davis, C. A. and Schlesinger, F. and Drenkow, J. and Zaleski, C. and Jha, S. and Batut, P. and Chaisson, M. and Gingeras, T. R.}, title={{STAR}: ultrafast universal {RNA}-seq aligner}, journal={Bioinformatics}, year={2013}, volume={29}, pages={15--21}}

@article{Dofing1991, author={Dofing, S. M. and D'Croz-Mason, N. and Thomas-Compton, M. A.}, title={Inheritance of expansion volume and yield in two popcorn x dent corn crosses}, journal={Crop Science}, year={1991}, volume={31}, pages={715--718}}

@article{Elshire2011, author={Elshire, R. J. and Glaubitz, J. C. and Sun, Q. and Poland, J. A. and Kawamoto, K. and Buckler, E. S. and Mitchell, S. E.}, title={A robust, simple genotyping-by-sequencing ({GBS}) approach for high diversity species}, journal={PLoS ONE}, year={2011}, volume={6}, pages={e19379}}

@article{Haley1992, author={Haley, C. S. and Knott, S. A.}, title={A simple regression method for mapping quantitative trait loci in line crosses using flanking markers}, journal={Heredity}, year={1992}, volume={69}, pages={315--324}}

@article{Hufford2021, author={Hufford, M. B. and others}, title={De novo assembly, annotation, and comparative analysis of 26 diverse maize genomes}, journal={Science}, year={2021}, volume={373}, pages={655--662}}

@article{Li2006, author={Li, Y. L. and Dong, Y. B. and Niu, S. Z.}, title={{QTL} analysis of popping fold and the consistency of {QTLs} under two environments in popcorn}, journal={Acta Genetica Sinica}, year={2006}, volume={33}, pages={724--732}}

@article{Love2014, author={Love, M. I. and Huber, W. and Anders, S.}, title={Moderated estimation of fold change and dispersion for {RNA}-seq data with {DESeq2}}, journal={Genome Biology}, year={2014}, volume={15}, pages={550}}

@article{Lu2003, author={Lu, H.-J. and Bernardo, R. and Ohm, H. W.}, title={Mapping {QTL} for popping expansion volume in popcorn with simple sequence repeat markers}, journal={Theoretical and Applied Genetics}, year={2003}, volume={106}, pages={423--427}}

@article{Semagn2014, author={Semagn, K. and Babu, R. and Hearne, S. and Olsen, M.}, title={Single nucleotide polymorphism genotyping using {Kompetitive Allele Specific PCR} ({KASP}): overview of the technology and its application in crop improvement}, journal={Molecular Breeding}, year={2014}, volume={33}, pages={1--14}}

@incollection{Ziegler2001, author={Ziegler, K. E.}, title={Popcorn}, booktitle={Specialty Corns}, editor={Hallauer, A. R.}, edition={2nd}, publisher={CRC Press}, address={Boca Raton, FL}, year={2001}, pages={199--234}}
```

## popping\_log\_2025.xlsx

[Open the file](inputs/popping_log_2025.xlsx) · Excel workbook, 30 KB

**Sheet: README**

| 2025 popping log, qPE1 NIL and recombinant trial |   |
|---|---|
| T. Sims, last touched 24 Nov 2025 |   |
| Sheets | Peoria (Farmington Rd) and Manito (irrigated sand). One line per pop, three pops per plot. |
| Plots | Single row, 17.5 ft, hand-sibbed ears only, bulked within plot and shelled together. |
| Reps | NILs 6 per site, KC27 check 8 per site, recombinants 4 per site. |
| R09 | No stand at Peoria (crusted, then crows). Manito only. |
| dry\_bin | Which bin dryer the ear bags went through. Peoria has one dryer (P1). Manito has two (A, B). |
| H2O\_pct | Dickey-john GAC 2500, whole plot lot, read the morning it was popped. Target is 14. |
| Popper | 1200 W hot air, 25 g per pop, 2 L cylinder, read to nearest 5 mL. |
| EV\_cm3\_g | vol\_mL / grain\_g |
| unpopped\_pct | By weight, anything left on a 6.35 mm round-hole screen. |
| Initials | TS Terrence, MV Marisol |
| Remnant | About 400 g from every plot is in the cold room, shelf 3, tubs marked by plot. |

**Sheet: Peoria**

| site | plot | rep | entry | harvested | dry\_bin | H2O\_pct | popped | by | pop\_no | grain\_g | vol\_mL | EV\_cm3\_g | unpopped\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Peoria | 101 | 1 | NIL-D | 2025-09-29 | P1 | 14.2 | 2025-11-04 | MV | 1 | 25 | 765 | 30.6 | 7.8 |
| Peoria | 101 | 1 | NIL-D | 2025-09-29 | P1 | 14.2 | 2025-11-04 | MV | 2 | 25 | 795 | 31.8 | 8.2 |
| Peoria | 101 | 1 | NIL-D | 2025-09-29 | P1 | 14.2 | 2025-11-04 | MV | 3 | 25 | 765 | 30.6 | 9 |
| Peoria | 102 | 1 | R05 | 2025-09-30 | P1 | 14.1 | 2025-11-05 | MV | 1 | 25 | 760 | 30.4 | 10.6 |
| Peoria | 102 | 1 | R05 | 2025-09-30 | P1 | 14.1 | 2025-11-05 | MV | 2 | 25 | 725 | 29 | 7 |
| Peoria | 102 | 1 | R05 | 2025-09-30 | P1 | 14.1 | 2025-11-05 | MV | 3 | 25 | 745 | 29.8 | 3.9 |
| Peoria | 103 | 1 | R10 | 2025-09-29 | P1 | 13.6 | 2025-11-04 | TS | 1 | 25 | 775 | 31 | 5.1 |
| Peoria | 103 | 1 | R10 | 2025-09-29 | P1 | 13.6 | 2025-11-04 | TS | 2 | 25 | 780 | 31.2 | 3.5 |
| Peoria | 103 | 1 | R10 | 2025-09-29 | P1 | 13.6 | 2025-11-04 | TS | 3 | 25 | 750 | 30 | 9.7 |
| Peoria | 104 | 1 | R02 | 2025-09-30 | P1 | 13.9 | 2025-11-04 | MV | 1 | 25 | 735 | 29.4 | 9.4 |
| Peoria | 104 | 1 | R02 | 2025-09-30 | P1 | 13.9 | 2025-11-04 | MV | 2 | 25 | 780 | 31.2 | 9.4 |
| Peoria | 104 | 1 | R02 | 2025-09-30 | P1 | 13.9 | 2025-11-04 | MV | 3 | 25 | 770 | 30.8 | 8.7 |
| Peoria | 105 | 1 | R06 | 2025-09-29 | P1 | 13.9 | 2025-11-04 | TS | 1 | 25 | 760 | 30.4 | 4.6 |
| Peoria | 105 | 1 | R06 | 2025-09-29 | P1 | 13.9 | 2025-11-04 | TS | 2 | 25 | 770 | 30.8 | 8.3 |
| Peoria | 105 | 1 | R06 | 2025-09-29 | P1 | 13.9 | 2025-11-04 | TS | 3 | 25 | 790 | 31.6 | 3.6 |
| Peoria | 106 | 1 | R04 | 2025-09-30 | P1 | 13.9 | 2025-11-03 | TS | 1 | 25 | 855 | 34.2 | 5.3 |
| Peoria | 106 | 1 | R04 | 2025-09-30 | P1 | 13.9 | 2025-11-03 | TS | 2 | 25 | 830 | 33.2 | 4.5 |
| Peoria | 106 | 1 | R04 | 2025-09-30 | P1 | 13.9 | 2025-11-03 | TS | 3 | 25 | 825 | 33 | 6.6 |
| Peoria | 107 | 1 | R03 | 2025-09-29 | P1 | 14 | 2025-11-03 | TS | 1 | 25 | 775 | 31 | 5.9 |
| Peoria | 107 | 1 | R03 | 2025-09-29 | P1 | 14 | 2025-11-03 | TS | 2 | 25 | 800 | 32 | 7 |
| Peoria | 107 | 1 | R03 | 2025-09-29 | P1 | 14 | 2025-11-03 | TS | 3 | 25 | 805 | 32.2 | 8.9 |
| Peoria | 108 | 1 | R12 | 2025-09-30 | P1 | 14.2 | 2025-11-03 | TS | 1 | 25 | 775 | 31 | 5.1 |
| Peoria | 108 | 1 | R12 | 2025-09-30 | P1 | 14.2 | 2025-11-03 | TS | 2 | 25 | 805 | 32.2 | 5.3 |
| Peoria | 108 | 1 | R12 | 2025-09-30 | P1 | 14.2 | 2025-11-03 | TS | 3 | 25 | 805 | 32.2 | 7.1 |
| Peoria | 109 | 1 | R07 | 2025-09-29 | P1 | 14 | 2025-11-05 | MV | 1 | 25 | 720 | 28.8 | 6.8 |
| Peoria | 109 | 1 | R07 | 2025-09-29 | P1 | 14 | 2025-11-05 | MV | 2 | 25 | 720 | 28.8 | 5.1 |
| Peoria | 109 | 1 | R07 | 2025-09-29 | P1 | 14 | 2025-11-05 | MV | 3 | 25 | 695 | 27.8 | 6.5 |
| Peoria | 110 | 1 | R01 | 2025-09-30 | P1 | 13.7 | 2025-11-06 | TS | 1 | 25 | 845 | 33.8 | 6.8 |
| Peoria | 110 | 1 | R01 | 2025-09-30 | P1 | 13.7 | 2025-11-06 | TS | 2 | 25 | 825 | 33 | 6.2 |
| Peoria | 110 | 1 | R01 | 2025-09-30 | P1 | 13.7 | 2025-11-06 | TS | 3 | 25 | 855 | 34.2 | 4.8 |
| Peoria | 111 | 1 | NIL-K | 2025-09-29 | P1 | 13.9 | 2025-11-05 | TS | 1 | 25 | 810 | 32.4 | 6.6 |
| Peoria | 111 | 1 | NIL-K | 2025-09-29 | P1 | 13.9 | 2025-11-05 | TS | 2 | 25 | 850 | 34 | 3.3 |
| Peoria | 111 | 1 | NIL-K | 2025-09-29 | P1 | 13.9 | 2025-11-05 | TS | 3 | 25 | 850 | 34 | 9 |
| Peoria | 112 | 1 | R08 | 2025-09-30 | P1 | 13.7 | 2025-11-06 | TS | 1 | 25 | 840 | 33.6 | 6.6 |
| Peoria | 112 | 1 | R08 | 2025-09-30 | P1 | 13.7 | 2025-11-06 | TS | 2 | 25 | 810 | 32.4 | 5.8 |
| Peoria | 112 | 1 | R08 | 2025-09-30 | P1 | 13.7 | 2025-11-06 | TS | 3 | 25 | 830 | 33.2 | 5.6 |
| Peoria | 113 | 1 | KC27 | 2025-09-29 | P1 | 13.8 | 2025-11-05 | TS | 1 | 25 | 830 | 33.2 | 4.5 |
| Peoria | 113 | 1 | KC27 | 2025-09-29 | P1 | 13.8 | 2025-11-05 | TS | 2 | 25 | 865 | 34.6 | 8.1 |
| Peoria | 113 | 1 | KC27 | 2025-09-29 | P1 | 13.8 | 2025-11-05 | TS | 3 | 25 | 835 | 33.4 | 6.4 |
| Peoria | 114 | 1 | R11 | 2025-09-30 | P1 | 13.9 | 2025-11-05 | TS | 1 | 25 | 815 | 32.6 | 11.7 |
| Peoria | 114 | 1 | R11 | 2025-09-30 | P1 | 13.9 | 2025-11-05 | TS | 2 | 25 | 815 | 32.6 | 6.1 |
| Peoria | 114 | 1 | R11 | 2025-09-30 | P1 | 13.9 | 2025-11-05 | TS | 3 | 25 | 845 | 33.8 | 7.1 |
| Peoria | 201 | 2 | R08 | 2025-09-29 | P1 | 14 | 2025-11-04 | TS | 1 | 25 | 870 | 34.8 | 5.4 |
| Peoria | 201 | 2 | R08 | 2025-09-29 | P1 | 14 | 2025-11-04 | TS | 2 | 25 | 845 | 33.8 | 1 |
| Peoria | 201 | 2 | R08 | 2025-09-29 | P1 | 14 | 2025-11-04 | TS | 3 | 25 | 875 | 35 | 4.9 |
| Peoria | 202 | 2 | R12 | 2025-09-30 | P1 | 13.9 | 2025-11-04 | TS | 1 | 25 | 830 | 33.2 | 4.6 |
| Peoria | 202 | 2 | R12 | 2025-09-30 | P1 | 13.9 | 2025-11-04 | TS | 2 | 25 | 870 | 34.8 | 4.9 |
| Peoria | 202 | 2 | R12 | 2025-09-30 | P1 | 13.9 | 2025-11-04 | TS | 3 | 25 | 835 | 33.4 | 2.3 |
| Peoria | 203 | 2 | NIL-D | 2025-09-29 | P1 | 14.1 | 2025-11-03 | TS | 1 | 25 | 695 | 27.8 | 8.3 |
| Peoria | 203 | 2 | NIL-D | 2025-09-29 | P1 | 14.1 | 2025-11-03 | TS | 2 | 25 | 715 | 28.6 | 9.6 |
| Peoria | 203 | 2 | NIL-D | 2025-09-29 | P1 | 14.1 | 2025-11-03 | TS | 3 | 25 | 735 | 29.4 | 6.2 |
| Peoria | 204 | 2 | KC27 | 2025-09-30 | P1 | 13.6 | 2025-11-06 | TS | 1 | 25 | 805 | 32.2 | 5.8 |
| Peoria | 204 | 2 | KC27 | 2025-09-30 | P1 | 13.6 | 2025-11-06 | TS | 2 | 25 | 850 | 34 | 4.6 |
| Peoria | 204 | 2 | KC27 | 2025-09-30 | P1 | 13.6 | 2025-11-06 | TS | 3 | 25 | 815 | 32.6 | 7.4 |
| Peoria | 205 | 2 | R01 | 2025-09-29 | P1 | 13.7 | 2025-11-05 | TS | 1 | 25 | 855 | 34.2 | 5 |
| Peoria | 205 | 2 | R01 | 2025-09-29 | P1 | 13.7 | 2025-11-05 | TS | 2 | 25 | 875 | 35 | 8.5 |
| Peoria | 205 | 2 | R01 | 2025-09-29 | P1 | 13.7 | 2025-11-05 | TS | 3 | 25 | 895 | 35.8 | 6.5 |
| Peoria | 206 | 2 | R11 | 2025-09-30 | P1 | 13.6 | 2025-11-04 | MV | 1 | 25 | 840 | 33.6 | 6.8 |
| Peoria | 206 | 2 | R11 | 2025-09-30 | P1 | 13.6 | 2025-11-04 | MV | 2 | 25 | 790 | 31.6 | 7.8 |

… (133 more rows in the original file)

**Sheet: Manito**

| site | plot | rep | entry | harvested | dry\_bin | H2O\_pct | popped | by | pop\_no | grain\_g | vol\_mL | EV\_cm3\_g | unpopped\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Manito | 101 | 1 | R09 | 2025-10-09 | B | 11.7 | 2025-11-18 | TS | 1 | 25 | 710 | 28.4 | 12.9 |
| Manito | 101 | 1 | R09 | 2025-10-09 | B | 11.7 | 2025-11-18 | TS | 2 | 25 | 735 | 29.4 | 9.7 |
| Manito | 101 | 1 | R09 | 2025-10-09 | B | 11.7 | 2025-11-18 | TS | 3 | 25 | 705 | 28.2 | 11.1 |
| Manito | 102 | 1 | R05 | 2025-10-02 | A | 14.1 | 2025-11-10 | TS | 1 | 25 | 730 | 29.2 | 4.2 |
| Manito | 102 | 1 | R05 | 2025-10-02 | A | 14.1 | 2025-11-10 | TS | 2 | 25 | 765 | 30.6 | 5.3 |
| Manito | 102 | 1 | R05 | 2025-10-02 | A | 14.1 | 2025-11-10 | TS | 3 | 25 | 755 | 30.2 | 9.6 |
| Manito | 103 | 1 | R07 | 2025-10-09 | B | 12 | 2025-11-18 | TS | 1 | 25 | 625 | 25 | 12.7 |
| Manito | 103 | 1 | R07 | 2025-10-09 | B | 12 | 2025-11-18 | TS | 2 | 25 | 630 | 25.2 | 13.6 |
| Manito | 103 | 1 | R07 | 2025-10-09 | B | 12 | 2025-11-18 | TS | 3 | 25 | 605 | 24.2 | 12.6 |
| Manito | 104 | 1 | R04 | 2025-10-02 | A | 14.1 | 2025-11-11 | TS | 1 | 25 | 900 | 36 | 11.9 |
| Manito | 104 | 1 | R04 | 2025-10-02 | A | 14.1 | 2025-11-11 | TS | 2 | 25 | 885 | 35.4 | 8.8 |
| Manito | 104 | 1 | R04 | 2025-10-02 | A | 14.1 | 2025-11-11 | TS | 3 | 25 | 915 | 36.6 | 5.2 |
| Manito | 105 | 1 | R12 | 2025-10-09 | B | 11.7 | 2025-11-18 | MV | 1 | 25 | 695 | 27.8 | 14.7 |
| Manito | 105 | 1 | R12 | 2025-10-09 | B | 11.7 | 2025-11-18 | MV | 2 | 25 | 700 | 28 | 12 |
| Manito | 105 | 1 | R12 | 2025-10-09 | B | 11.7 | 2025-11-18 | MV | 3 | 25 | 735 | 29.4 | 12.5 |
| Manito | 106 | 1 | KC27 | 2025-10-02 | A | 14 | 2025-11-10 | TS | 1 | 25 | 820 | 32.8 | 10.4 |
| Manito | 106 | 1 | KC27 | 2025-10-02 | A | 14 | 2025-11-10 | TS | 2 | 25 | 860 | 34.4 | 4 |
| Manito | 106 | 1 | KC27 | 2025-10-02 | A | 14 | 2025-11-10 | TS | 3 | 25 | 865 | 34.6 | 6.9 |
| Manito | 107 | 1 | R02 | 2025-10-09 | B | 11.8 | 2025-11-19 | TS | 1 | 25 | 680 | 27.2 | 15.7 |
| Manito | 107 | 1 | R02 | 2025-10-09 | B | 11.8 | 2025-11-19 | TS | 2 | 25 | 655 | 26.2 | 15.1 |
| Manito | 107 | 1 | R02 | 2025-10-09 | B | 11.8 | 2025-11-19 | TS | 3 | 25 | 645 | 25.8 | 15.6 |
| Manito | 108 | 1 | R03 | 2025-10-02 | A | 14.1 | 2025-11-10 | TS | 1 | 25 | 850 | 34 | 7.3 |
| Manito | 108 | 1 | R03 | 2025-10-02 | A | 14.1 | 2025-11-10 | TS | 2 | 25 | 830 | 33.2 | 7.5 |
| Manito | 108 | 1 | R03 | 2025-10-02 | A | 14.1 | 2025-11-10 | TS | 3 | 25 | 810 | 32.4 | 7.1 |
| Manito | 109 | 1 | NIL-D | 2025-10-09 | B | 11.6 | 2025-11-18 | TS | 1 | 25 | 665 | 26.6 | 12.8 |
| Manito | 109 | 1 | NIL-D | 2025-10-09 | B | 11.6 | 2025-11-18 | TS | 2 | 25 | 645 | 25.8 | 14.6 |
| Manito | 109 | 1 | NIL-D | 2025-10-09 | B | 11.6 | 2025-11-18 | TS | 3 | 25 | 680 | 27.2 | 16.7 |
| Manito | 110 | 1 | R11 | 2025-10-02 | A | 14.1 | 2025-11-11 | MV | 1 | 25 | 845 | 33.8 | 4.6 |
| Manito | 110 | 1 | R11 | 2025-10-02 | A | 14.1 | 2025-11-11 | MV | 2 | 25 | 795 | 31.8 | 6.6 |
| Manito | 110 | 1 | R11 | 2025-10-02 | A | 14.1 | 2025-11-11 | MV | 3 | 25 | 815 | 32.6 | 8.3 |
| Manito | 111 | 1 | R10 | 2025-10-09 | B | 11.8 | 2025-11-17 | TS | 1 | 25 | 645 | 25.8 | 13.4 |
| Manito | 111 | 1 | R10 | 2025-10-09 | B | 11.8 | 2025-11-17 | TS | 2 | 25 | 615 | 24.6 | 11.1 |
| Manito | 111 | 1 | R10 | 2025-10-09 | B | 11.8 | 2025-11-17 | TS | 3 | 25 | 625 | 25 | 15.3 |
| Manito | 112 | 1 | R06 | 2025-10-09 | B | 12.1 | 2025-11-17 | TS | 1 | 25 | 635 | 25.4 | 14.8 |
| Manito | 112 | 1 | R06 | 2025-10-09 | B | 12.1 | 2025-11-17 | TS | 2 | 25 | 665 | 26.6 | 14.7 |
| Manito | 112 | 1 | R06 | 2025-10-09 | B | 12.1 | 2025-11-17 | TS | 3 | 25 | 660 | 26.4 | 17.2 |
| Manito | 113 | 1 | R01 | 2025-10-02 | A | 13.9 | 2025-11-10 | TS | 1 | 25 | 880 | 35.2 | 7.9 |
| Manito | 113 | 1 | R01 | 2025-10-02 | A | 13.9 | 2025-11-10 | TS | 2 | 25 | 925 | 37 | 9.2 |
| Manito | 113 | 1 | R01 | 2025-10-02 | A | 13.9 | 2025-11-10 | TS | 3 | 25 | 900 | 36 | 6.8 |
| Manito | 114 | 1 | R08 | 2025-10-02 | A | 13.8 | 2025-11-12 | MV | 1 | 25 | 905 | 36.2 | 6.3 |
| Manito | 114 | 1 | R08 | 2025-10-02 | A | 13.8 | 2025-11-12 | MV | 2 | 25 | 935 | 37.4 | 3.9 |
| Manito | 114 | 1 | R08 | 2025-10-02 | A | 13.8 | 2025-11-12 | MV | 3 | 25 | 915 | 36.6 | 1 |
| Manito | 115 | 1 | NIL-K | 2025-10-02 | A | 14 | 2025-11-12 | MV | 1 | 25 | 895 | 35.8 | 5.5 |
| Manito | 115 | 1 | NIL-K | 2025-10-02 | A | 14 | 2025-11-12 | MV | 2 | 25 | 870 | 34.8 | 10.1 |
| Manito | 115 | 1 | NIL-K | 2025-10-02 | A | 14 | 2025-11-12 | MV | 3 | 25 | 880 | 35.2 | 4.2 |
| Manito | 201 | 2 | R06 | 2025-10-09 | B | 12 | 2025-11-19 | TS | 1 | 25 | 665 | 26.6 | 10.3 |
| Manito | 201 | 2 | R06 | 2025-10-09 | B | 12 | 2025-11-19 | TS | 2 | 25 | 705 | 28.2 | 11.7 |
| Manito | 201 | 2 | R06 | 2025-10-09 | B | 12 | 2025-11-19 | TS | 3 | 25 | 710 | 28.4 | 15.3 |
| Manito | 202 | 2 | R03 | 2025-10-02 | A | 13.7 | 2025-11-10 | MV | 1 | 25 | 855 | 34.2 | 5.9 |
| Manito | 202 | 2 | R03 | 2025-10-02 | A | 13.7 | 2025-11-10 | MV | 2 | 25 | 905 | 36.2 | 8 |
| Manito | 202 | 2 | R03 | 2025-10-02 | A | 13.7 | 2025-11-10 | MV | 3 | 25 | 880 | 35.2 | 9 |
| Manito | 203 | 2 | KC27 | 2025-10-02 | A | 13.8 | 2025-11-11 | MV | 1 | 25 | 840 | 33.6 | 7 |
| Manito | 203 | 2 | KC27 | 2025-10-02 | A | 13.8 | 2025-11-11 | MV | 2 | 25 | 850 | 34 | 7 |
| Manito | 203 | 2 | KC27 | 2025-10-02 | A | 13.8 | 2025-11-11 | MV | 3 | 25 | 885 | 35.4 | 6.1 |
| Manito | 204 | 2 | R07 | 2025-10-09 | B | 11.9 | 2025-11-19 | TS | 1 | 25 | 690 | 27.6 | 9.2 |
| Manito | 204 | 2 | R07 | 2025-10-09 | B | 11.9 | 2025-11-19 | TS | 2 | 25 | 660 | 26.4 | 16 |
| Manito | 204 | 2 | R07 | 2025-10-09 | B | 11.9 | 2025-11-19 | TS | 3 | 25 | 690 | 27.6 | 12.1 |
| Manito | 205 | 2 | R04 | 2025-10-02 | A | 14.1 | 2025-11-12 | TS | 1 | 25 | 825 | 33 | 10.2 |
| Manito | 205 | 2 | R04 | 2025-10-02 | A | 14.1 | 2025-11-12 | TS | 2 | 25 | 865 | 34.6 | 3.8 |

… (145 more rows in the original file)

## qPE1\_draft\_intro\_methods\_EP\_v3.docx

[Open the file](inputs/qPE1_draft_intro_methods_EP_v3.docx) · Word document, 38 KB

**\[TITLE\]**

Yuki Guerrero, Ryan Lee, Emma Payne, Terrence Sims, Theresa Porter

Kickapoo Creek Popcorn Genetics, Peoria, IL, USA

Corresponding author: Theresa Porter, tporter@kickapoocreekpopcorn.com

#### Abstract

\[Yuki\]

#### Introduction

Popcorn (*Zea mays* L. subsp. *mays*) is grown for one property that other maize lacks. When a kernel at the right moisture is heated, the pericarp holds steam until the translucent endosperm gelatinizes and expands. Popping expansion, the volume of popped corn per unit weight of grain, is the main measure of quality in the trade (Ziegler 2001).

Popcorn has been bred apart from dent maize and lags behind it in stalk strength, root strength and yield. Crossing to dent is the obvious way to close the gap, but the progeny pop poorly, and expansion must then be recovered over several backcrosses (Dofing et al. 1991). Markers for the loci that matter most would shorten that work.

Several groups have mapped quantitative trait loci (QTL) for popping expansion (Lu et al. 2003; Babu et al. 2006; Li et al. 2006). Few of these loci have been tested in near-isogenic lines (NILs), and their effects in elite popcorn are mostly unknown.

Here we mapped QTL for popping expansion in a cross between the elite popcorn inbred KC27 and the dent inbred D914. We then tested the largest, on chromosome 1, in NILs in the KC27 background and narrowed its position with recombinants.

#### Materials and methods

##### Plant material

KC27 is a yellow pearl popcorn inbred. D914 is a stiff stalk dent inbred with strong stalks. A single F1 ear of D914 × KC27 was grown and self-pollinated, and 112 F2 plants from one F2 ear were genotyped and selfed to give 112 F2:3 families. For the NILs, the F1 was backcrossed three times to KC27, with KC27 as the male. A BC3F1 plant heterozygous for the chromosome 1 QTL was selfed. Sister BC3F3 lines homozygous for the KC27 allele (NIL-K) or the D914 allele (NIL-D) were taken from one BC3F2 family. From the same family, 1,140 BC3F2 plants were screened for recombination between markers KPE1-01 and KPE1-11, and 12 homozygous recombinant lines (R01 to R12) were derived.

##### Field trials

The F2:3 families were grown in 2023 at Peoria, IL (silt loam) and Manito, IL (irrigated sand) in randomized complete blocks with two replicates per site. NIL-K, NIL-D, R01 to R12 and KC27 were grown at the same sites in 2025, with six replicates of each NIL, four of each recombinant and eight of KC27 per site. Plots were single rows 5.3 m long. Ears were sib-pollinated by hand, and grain was bulked within plots.

##### Popping expansion

All grain was equilibrated to 14% moisture before popping. Three 25 g samples per plot were popped in a 1,200 W hot-air popper. Popped volume was read in a 2 L graduated cylinder to the nearest 5 mL, and expansion was expressed as cm3 per g of unpopped grain.

##### Genotyping

F2 plants were genotyped by sequencing (Elshire et al. 2011) with *Ape*KI, and SNPs were called in TASSEL (Bradbury et al. 2007) against B73 RefGen_v5 (Hufford et al. 2021). Markers that departed from 1:2:1 segregation at P \< 0.0001 were discarded as genotyping errors, which left 1,182 markers. The chromosome 1 region was genotyped with 11 KASP assays (Semagn et al. 2014).

##### QTL analysis

Single-QTL scans used Haley-Knott regression (Haley and Knott 1992) in R/qtl (Broman et al. 2003) on the mean of the two site means, with additive and dominance terms. The 5% genome-wide threshold came from 1,000 permutations (Churchill and Doerge 1994). QTL intervals are 1.5-LOD intervals.

##### NIL comparison and fine mapping

NIL-K and NIL-D were compared by two-sample t tests on individual popped samples (n = 36 per line, both sites). Each recombinant was classed as KC27-like or D914-like by its mean over sites, relative to the midpoint of the two NILs.

##### RNA sequencing

Pericarp was peeled from kernels 20 days after pollination from three Peoria plots of each NIL in 2025, with eight ears pooled per plot. Libraries were sequenced as 2 × 150 bp reads, aligned with STAR (Dobin et al. 2013) and tested in DESeq2 (Love et al. 2014). Genes with adjusted P \< 0.05 and an absolute log2 fold change of at least 1 were called differentially expressed.

#### Results

\[Yuki\]

#### Discussion

\[Yuki\]

#### References

\[from popcorn_refs.bib\]

## qPE1\_recombinants.xlsx

[Open the file](inputs/qPE1_recombinants.xlsx) · Excel workbook, 9 KB

**Sheet: graphical genotypes**

| qPE1 recombinants, BC3F3 homozygous, KASP, K = KC27 allele, D = D914 allele. All in KC27 background. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| marker | KPE1-01 | KPE1-02 | KPE1-03 | KPE1-04 | KPE1-05 | KPE1-06 | KPE1-07 | KPE1-08 | KPE1-09 | KPE1-10 | KPE1-11 | Peoria25 | Manito25 | mean | call |
| pos (bp, v5) | 19214306 | 20387118 | 21126442 | 21874015 | 22691530 | 23508277 | 23980164 | 24412095 | 25377621 | 26402388 | 27215940 |   |   |   |   |
| NIL-K | K | K | K | K | K | K | K | K | K | K | K | 33.5 | 34.9 | 34.2 | K-like |
| NIL-D | D | D | D | D | D | D | D | D | D | D | D | 29.7 | 25.7 | 27.7 | D-like |
| R01 | D | K | K | K | K | K | K | K | K | K | K | 33.9 | 35.3 | 34.6 | K-like |
| R02 | K | K | D | D | D | D | D | D | D | D | D | 29.5 | 25.4 | 27.5 | D-like |
| R03 | K | K | K | K | K | K | K | K | K | K | D | 33.1 | 34.5 | 33.8 | K-like |
| R04 | D | D | D | K | K | K | K | K | K | K | K | 33.4 | 34.8 | 34.1 | K-like |
| R05 | D | D | D | D | D | D | D | D | K | K | K | 29.9 | 31.2 | 30.5 | D-like |
| R06 | D | D | D | D | D | D | D | D | D | K | K | 30.2 | 26.1 | 28.1 | D-like |
| R07 | D | D | D | D | D | D | D | K | K | K | K | 29.6 | 25.9 | 27.7 | D-like |
| R08 | K | K | K | K | K | K | K | D | D | D | D | 33.8 | 35.1 | 34.4 | K-like |
| R09 | K | K | K | K | K | K | D | D | D | D | D |   | 29.4 | 29.4 | D-like |
| R10 | K | K | K | D | D | D | D | D | D | D | D | 29.3 | 25.3 | 27.3 | D-like |
| R11 | D | D | K | K | K | K | K | K | K | K | K | 33 | 34.4 | 33.7 | K-like |
| R12 | K | K | K | K | K | K | K | K | K | D | D | 33.6 | 29.3 | 31.4 | K-like |
| call: mean above NIL midpoint (31.0) = K-like, below = D-like. Plot values in popping\_log\_2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R09: no Peoria stand, mean is Manito. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Values are popping expansion, cm3/g. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: NIL background**

| Check of the two NILs against KC27 with the GBS panel (1,214 markers), 25W seed |   |   |   |   |
|---|---|---|---|---|
| line | BC gen | % KC27 alleles | chr1 segment from D914 (Mb, v5) | other D914 segments |
| NIL-K | BC3F3 | 99.2 | none | chr2 188.2-193.0; chr8 14.1-17.3 |
| NIL-D | BC3F3 | 98.3 | 18.9-27.6 | chr2 188.2-193.0; chr8 14.1-17.3 |
| Sister lines out of one BC3F2 family (BC3-0417). The chr2 and chr8 bits are fixed in both, so they cancel. |   |   |   |   |
| Recombinants came out of 1,140 BC3F2 plants from the same family, KASP on KPE1-01 and KPE1-11, then filled in. |   |   |   |   |

**Sheet: markers**

| marker | chr | pos\_bp\_v5 | KC27 | D914 | assay |
|---|---|---|---|---|---|
| KPE1-01 | 1 | 19214306 | G | A | KASP, primers held by L. Gardner |
| KPE1-02 | 1 | 20387118 | C | T | KASP, primers held by L. Gardner |
| KPE1-03 | 1 | 21126442 | A | G | KASP, primers held by L. Gardner |
| KPE1-04 | 1 | 21874015 | T | C | KASP, primers held by L. Gardner |
| KPE1-05 | 1 | 22691530 | G | T | KASP, primers held by L. Gardner |
| KPE1-06 | 1 | 23508277 | C | A | KASP, primers held by L. Gardner |
| KPE1-07 | 1 | 23980164 | A | C | KASP, primers held by L. Gardner |
| KPE1-08 | 1 | 24412095 | G | A | KASP, primers held by L. Gardner |
| KPE1-09 | 1 | 25377621 | T | C | KASP, primers held by L. Gardner |
| KPE1-10 | 1 | 26402388 | C | T | KASP, primers held by L. Gardner |
| KPE1-11 | 1 | 27215940 | A | G | KASP, primers held by L. Gardner |

## qPE1\_region\_genes\_rnaseq.xlsx

[Open the file](inputs/qPE1_region_genes_rnaseq.xlsx) · Excel workbook, 18 KB

**Sheet: genes 18.9-27.6**

| Genes in the NIL-D chr1 segment, B73 v5. RNA-seq: pericarp 20 DAP, Peoria 2025, NIL-K vs NIL-D, 3 plots each, DESeq2. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| gene\_id | start | end | strand | annotation | norm\_counts\_NIL-K | norm\_counts\_NIL-D | log2FC (K/D) | padj | D914 coding change vs KC27 (WGS) |
| Zm00001eb006620 | 18954232 | 18960232 | + | protein kinase superfamily protein | 403.1 | 385.4 | 0.06 | 0.65 | missense x4 |
| Zm00001eb006630 | 18990325 | 18994019 | + | tetratricopeptide repeat protein | 126.7 | 112.1 | 0.18 | 0.89 | none predicted |
| Zm00001eb006640 | 19048632 | 19049909 | - | uncharacterized protein | 231.9 | 241.8 | -0.06 | 0.95 | missense x3 |
| Zm00001eb006650 | 19057546 | 19058146 | - | aspartyl protease family protein | 671.1 | 772.8 | -0.2 | 0.86 | missense x4 |
| Zm00001eb006660 | 19070098 | 19074603 | + | ATP synthase subunit | 392.8 | 305.7 | 0.36 | 0.74 | none predicted |
| Zm00001eb006680 | 19116144 | 19121630 | - | uncharacterized protein | 185.5 | 160 | 0.21 | 0.85 | none predicted |
| Zm00001eb006690 | 19163018 | 19167536 | - | trehalose-phosphate phosphatase | 334.7 | 365.8 | -0.13 | 0.92 | none predicted |
| Zm00001eb006700 | 19184034 | 19186691 | - | nucleolar protein | 2.7 | 4.6 | -0.74 | NA | none predicted |
| Zm00001eb006710 | 19218391 | 19221406 | + | histone H2A | 103.6 | 98.9 | 0.07 | 0.78 | none predicted |
| Zm00001eb006720 | 19253291 | 19255386 | + | SAUR family protein | 0 | 0 | 0.78 | NA | none predicted |
| Zm00001eb006740 | 19291059 | 19295228 | + | pentatricopeptide repeat-containing protein | 575.2 | 449.5 | 0.36 | 0.78 | none predicted |
| Zm00001eb006750 | 19300718 | 19302951 | + | protein kinase superfamily protein | 196.4 | 203.4 | -0.05 | 0.89 | none predicted |
| Zm00001eb006760 | 19308233 | 19313659 | + | uncharacterized protein | 118.9 | 119.7 | -0.01 | 0.76 | none predicted |
| Zm00001eb006770 | 19353916 | 19358311 | - | mitochondrial carrier protein | 1 | 1.2 | -0.23 | NA | none predicted |
| Zm00001eb006780 | 19390413 | 19393801 | - | uncharacterized protein | 133208 | 116294 | 0.2 | 0.77 | none predicted |
| Zm00001eb006790 | 19444616 | 19446697 | + | uncharacterized protein | 70.2 | 70.2 | 0 | 0.82 | missense x4 |
| Zm00001eb006800 | 19479395 | 19485395 | - | uncharacterized protein | 388.5 | 428.4 | -0.14 | 0.91 | none predicted |
| Zm00001eb006810 | 19503713 | 19509713 | - | GDSL esterase/lipase | 1 | 1.1 | -0.17 | NA | none predicted |
| Zm00001eb006830 | 19532033 | 19537266 | - | auxin response factor | 2846.6 | 2576.6 | 0.14 | 0.84 | missense x4 |
| Zm00001eb006840 | 19538919 | 19541749 | - | heat shock protein 70 | 725 | 785.6 | -0.12 | 0.8 | none predicted |
| Zm00001eb006850 | 19550486 | 19552148 | + | BTB/POZ domain protein | 1.7 | 1.8 | -0.09 | NA | none predicted |
| Zm00001eb006860 | 19589171 | 19595171 | + | AP2/ERF transcription factor | 26.3 | 23.6 | 0.16 | 0.94 | missense x1 |
| Zm00001eb006870 | 19669257 | 19672325 | + | uncharacterized protein | 5.5 | 3.8 | 0.52 | NA | missense x1 |
| Zm00001eb006880 | 19682688 | 19687943 | - | DnaJ-domain protein | 1547 | 1415.6 | 0.13 | 0.66 | missense x3 |
| Zm00001eb006900 | 19725310 | 19729398 | - | pentatricopeptide repeat-containing protein | 18.9 | 25.3 | -0.42 | 0.68 | missense x2 |
| Zm00001eb006910 | 19803377 | 19808166 | - | peroxidase superfamily protein | 668.4 | 251.5 | 1.41 | 0.0032 | missense x2 |
| Zm00001eb006920 | 19842188 | 19847745 | + | uncharacterized protein | 760.8 | 1016.9 | -0.42 | 0.86 | none predicted |
| Zm00001eb006940 | 19981128 | 19984544 | - | protein kinase superfamily protein | 2778.5 | 2410.3 | 0.21 | 0.64 | none predicted |
| Zm00001eb006950 | 19990969 | 19991996 | + | calmodulin-binding protein | 8.4 | 10.6 | -0.35 | 0.73 | missense x4 |
| Zm00001eb006970 | 20095042 | 20098297 | - | uncharacterized protein | 721.2 | 520 | 0.47 | 0.96 | missense x3 |
| Zm00001eb006980 | 20155869 | 20161869 | - | kinesin-like protein | 23136.5 | 25012.8 | -0.11 | 0.94 | none predicted |
| Zm00001eb007000 | 20170180 | 20171904 | - | uncharacterized protein | 261.8 | 221.6 | 0.24 | 0.98 | none predicted |
| Zm00001eb007020 | 20196699 | 20201739 | + | ATP synthase subunit | 808.6 | 699.6 | 0.21 | 0.94 | none predicted |
| Zm00001eb007030 | 20232134 | 20236115 | - | thioredoxin | 183.4 | 190.2 | -0.05 | 0.76 | missense x3 |
| Zm00001eb007050 | 20251243 | 20252643 | + | trehalose-phosphate phosphatase | 476.8 | 446.7 | 0.09 | 0.93 | none predicted |
| Zm00001eb007070 | 20366833 | 20370075 | - | 40S ribosomal protein S9 | 1.6 | 1.7 | -0.04 | NA | missense x4 |
| Zm00001eb007080 | 20377825 | 20381850 | - | uncharacterized protein | 1274.4 | 1423.6 | -0.16 | 0.65 | none predicted |
| Zm00001eb007090 | 20468159 | 20471974 | - | uncharacterized protein | 0.4 | 0.3 | 0.48 | NA | missense x2 |
| Zm00001eb007100 | 20613989 | 20614633 | + | pentatricopeptide repeat-containing protein | 2100.9 | 2803.7 | -0.42 | 0.8 | missense x2 |
| Zm00001eb007110 | 20756290 | 20761122 | + | ABC transporter family protein | 3.1 | 2.3 | 0.47 | NA | none predicted |
| Zm00001eb007120 | 20846769 | 20849911 | + | uncharacterized protein | 1.3 | 0.9 | 0.52 | NA | missense x3 |
| Zm00001eb007140 | 20855534 | 20859302 | - | uncharacterized protein | 429.4 | 480 | -0.16 | 0.79 | none predicted |
| Zm00001eb007150 | 20864023 | 20866786 | - | uncharacterized protein | 2.3 | 2.9 | -0.35 | NA | missense x4 |
| Zm00001eb007160 | 20897183 | 20903183 | + | exocyst complex component | 524.9 | 508 | 0.05 | 0.9 | missense x2 |
| Zm00001eb007180 | 20952702 | 20958271 | + | BTB/POZ domain protein | 86.7 | 100.5 | -0.21 | 0.91 | none predicted |
| Zm00001eb007190 | 20999536 | 21002143 | - | pentatricopeptide repeat-containing protein | 3.4 | 3.7 | -0.12 | NA | none predicted |
| Zm00001eb007200 | 21011679 | 21013353 | + | calmodulin-binding protein | 6195.3 | 5323.3 | 0.22 | 0.91 | missense x2 |
| Zm00001eb007210 | 21057469 | 21059400 | + | heat shock protein 70 | 566.8 | 658.3 | -0.22 | 0.69 | missense x1 |
| Zm00001eb007220 | 21081931 | 21083493 | - | uncharacterized protein | 3.3 | 3.3 | 0.03 | NA | missense x2 |
| Zm00001eb007230 | 21200173 | 21202442 | - | beta-galactosidase | 2.7 | 3.1 | -0.21 | NA | missense x1 |
| Zm00001eb007240 | 21219628 | 21222499 | - | uncharacterized protein | 11198.7 | 10419.3 | 0.1 | 0.71 | missense x4 |
| Zm00001eb007250 | 21238122 | 21241959 | + | AP2/ERF transcription factor | 2675 | 2996.8 | -0.16 | 0.95 | none predicted |
| Zm00001eb007260 | 21278751 | 21283669 | - | GDSL esterase/lipase | 344.7 | 236.2 | 0.55 | 0.95 | none predicted |
| Zm00001eb007270 | 21399771 | 21402576 | - | uncharacterized protein | 266.5 | 255.4 | 0.06 | 0.53 | missense x3 |
| Zm00001eb007280 | 21442761 | 21448761 | + | protein kinase superfamily protein | 1017.6 | 967.5 | 0.07 | 0.95 | none predicted |
| Zm00001eb007290 | 21548562 | 21552869 | - | ATP synthase subunit | 0.1 | 0.2 | -0.32 | NA | none predicted |
| Zm00001eb007300 | 21583210 | 21585823 | + | expansin B family protein | 1595.2 | 421.5 | 1.92 | 0 | none predicted |
| Zm00001eb007310 | 21621028 | 21627028 | - | pentatricopeptide repeat-containing protein | 2127.8 | 2079.3 | 0.03 | 0.73 | missense x3 |

… (139 more rows in the original file)

**Sheet: notes**

| padj | Benjamini-Hochberg over all expressed genes genome-wide, not just this segment. |
|---|---|
| NA | Too few reads for DESeq2 to test. |
| DE cut | padj &lt; 0.05 and \|log2FC\| &gt;= 1 |
| genome-wide | 27,418 genes tested, 61 DE, 7 of them in this segment. |
| coding change | From 18x WGS of D914 and KC27. Coding sequence only, no promoters or structural variants looked at. |
| samples | NIL-K plots 111, 208, 313; NIL-D plots 101, 203, 306. One library per plot, 8 ears pooled. |

## scan\_f23\_lod.csv

[Open the file](inputs/scan_f23_lod.csv) · CSV table, 52 KB

| marker | chr | pos\_bp\_v5 | cM | lod\_mean | lod\_Peoria23 | lod\_Manito23 |
|---|---|---|---|---|---|---|
| S1\_726633 | 1 | 726633 | 1.31 | 1.11 | 1.97 | 0.48 |
| S1\_2339997 | 1 | 2339997 | 4.17 | 1.26 | 1.94 | 0.65 |
| S1\_3933974 | 1 | 3933974 | 6.95 | 1.36 | 2.26 | 0.64 |
| S1\_4640143 | 1 | 4640143 | 8.17 | 1.36 | 2.2 | 0.66 |
| S1\_10960450 | 1 | 10960450 | 18.63 | 4.29 | 4.78 | 3.17 |
| S1\_12477847 | 1 | 12477847 | 21.03 | 5.09 | 5.44 | 3.88 |
| S1\_13519101 | 1 | 13519101 | 22.65 | 6.07 | 6.27 | 4.76 |
| S1\_14505621 | 1 | 14505621 | 24.16 | 5.67 | 5.86 | 4.43 |
| S1\_17347773 | 1 | 17347773 | 28.43 | 6.16 | 5.77 | 5.23 |
| S1\_18095314 | 1 | 18095314 | 29.52 | 6.38 | 6.13 | 5.3 |
| S1\_20486702 | 1 | 20486702 | 32.97 | 6.78 | 6.31 | 5.8 |
| S1\_20574153 | 1 | 20574153 | 33.09 | 7.16 | 6.53 | 6.22 |
| S1\_21872048 | 1 | 21872048 | 34.91 | 7.02 | 6.71 | 5.85 |
| S1\_22563459 | 1 | 22563459 | 35.87 | 7.81 | 7.05 | 6.81 |
| S1\_24077920 | 1 | 24077920 | 37.94 | 6.79 | 6.06 | 6.02 |
| S1\_24590651 | 1 | 24590651 | 38.63 | 6.96 | 6.12 | 6.23 |
| S1\_25385505 | 1 | 25385505 | 39.69 | 7.26 | 6.27 | 6.57 |
| S1\_26000842 | 1 | 26000842 | 40.5 | 7.82 | 6.45 | 7.31 |
| S1\_26618101 | 1 | 26618101 | 41.31 | 7.56 | 6.2 | 7.12 |
| S1\_26627281 | 1 | 26627281 | 41.32 | 7.56 | 6.2 | 7.12 |
| S1\_26816943 | 1 | 26816943 | 41.57 | 7.38 | 6.15 | 6.87 |
| S1\_27762029 | 1 | 27762029 | 42.8 | 7.0 | 5.81 | 6.55 |
| S1\_28992328 | 1 | 28992328 | 44.37 | 7.0 | 5.81 | 6.55 |
| S1\_29635787 | 1 | 29635787 | 45.18 | 6.58 | 5.55 | 6.08 |
| S1\_31498442 | 1 | 31498442 | 47.48 | 5.41 | 4.26 | 5.29 |
| S1\_33018170 | 1 | 33018170 | 49.31 | 5.38 | 4.54 | 5.02 |
| S1\_33267870 | 1 | 33267870 | 49.61 | 5.38 | 4.54 | 5.02 |
| S1\_33536984 | 1 | 33536984 | 49.93 | 4.88 | 4.1 | 4.59 |
| S1\_33597162 | 1 | 33597162 | 50.0 | 4.88 | 4.1 | 4.59 |
| S1\_33868234 | 1 | 33868234 | 50.32 | 4.88 | 4.1 | 4.59 |
| S1\_37215942 | 1 | 37215942 | 54.18 | 5.55 | 5.05 | 4.86 |
| S1\_38044852 | 1 | 38044852 | 55.1 | 5.17 | 4.73 | 4.51 |
| S1\_43330843 | 1 | 43330843 | 60.73 | 5.35 | 4.68 | 4.87 |
| S1\_45849676 | 1 | 45849676 | 63.25 | 5.12 | 4.84 | 4.42 |
| S1\_45942339 | 1 | 45942339 | 63.34 | 5.12 | 4.84 | 4.42 |
| S1\_46536584 | 1 | 46536584 | 63.92 | 5.12 | 4.84 | 4.42 |
| S1\_46741081 | 1 | 46741081 | 64.12 | 5.12 | 4.84 | 4.42 |
| S1\_47098832 | 1 | 47098832 | 64.47 | 5.12 | 4.84 | 4.42 |
| S1\_48649129 | 1 | 48649129 | 65.94 | 4.85 | 4.5 | 4.3 |
| S1\_49498455 | 1 | 49498455 | 66.72 | 3.91 | 3.59 | 3.49 |
| S1\_50277205 | 1 | 50277205 | 67.44 | 3.65 | 3.26 | 3.33 |
| S1\_53009805 | 1 | 53009805 | 69.87 | 3.11 | 3.02 | 2.66 |
| S1\_53821216 | 1 | 53821216 | 70.56 | 3.29 | 2.91 | 3.03 |
| S1\_55925674 | 1 | 55925674 | 72.33 | 3.11 | 2.9 | 2.77 |
| S1\_57968733 | 1 | 57968733 | 73.98 | 3.84 | 3.37 | 3.5 |
| S1\_59235911 | 1 | 59235911 | 74.97 | 3.88 | 3.48 | 3.45 |
| S1\_61036758 | 1 | 61036758 | 76.34 | 3.56 | 3.28 | 3.1 |
| S1\_62656728 | 1 | 62656728 | 77.52 | 4.85 | 4.32 | 4.31 |
| S1\_63492322 | 1 | 63492322 | 78.12 | 4.81 | 4.2 | 4.36 |
| S1\_64592985 | 1 | 64592985 | 78.9 | 5.68 | 4.92 | 5.15 |
| S1\_65718483 | 1 | 65718483 | 79.67 | 5.68 | 4.92 | 5.15 |
| S1\_69059689 | 1 | 69059689 | 81.85 | 6.11 | 5.2 | 5.61 |
| S1\_69313524 | 1 | 69313524 | 82.01 | 6.11 | 5.2 | 5.61 |
| S1\_70162089 | 1 | 70162089 | 82.54 | 6.11 | 5.2 | 5.61 |
| S1\_70300611 | 1 | 70300611 | 82.63 | 6.11 | 5.2 | 5.61 |
| S1\_71568937 | 1 | 71568937 | 83.39 | 5.64 | 4.81 | 5.19 |
| S1\_72166145 | 1 | 72166145 | 83.75 | 5.64 | 4.81 | 5.19 |
| S1\_74583197 | 1 | 74583197 | 85.13 | 5.66 | 4.78 | 5.26 |
| S1\_78318057 | 1 | 78318057 | 87.11 | 6.04 | 4.96 | 5.74 |

… (1,123 more rows in the original file)
