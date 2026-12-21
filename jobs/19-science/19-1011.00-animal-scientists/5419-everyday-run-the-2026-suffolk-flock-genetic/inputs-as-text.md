# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LP-07\_Nucleus\_Recording\_and\_Evaluation.pdf

[Open the file](inputs/LP-07_Nucleus_Recording_and_Evaluation.pdf) · PDF, 79 KB

```
--- page 1 of 3 ---
Rivard Lamb & Provision Co.  |  Livestock Programs
LP-07  Suffolk Nucleus Recording and Evaluation
Rev. 4, effective 2/3/2025.  Owner: Kathryn Franklin, Director of Livestock Programs.  Farm contact: Dwight 
Mendez, Sanilac farm.
1. The flock
The nucleus is a purebred Suffolk flock at our Sanilac County farm. It was set up in 2019 with ewes and rams 
from four registered flocks, and supplies terminal sires to the contract growers who lamb for the Detroit plant. 
Full performance recording began with the 2022 crop. The evaluation is run once a year, in May, after the last 
scan day, and uses every crop from 2022 on.
2. Recording through the season
Event
When
Recorded
Lambing
January to early February
Number, sex, sire, dam, birth type, birth weight. Every lamb is 
numbered, including those born dead.
Weaning
Two dates in March
Weight in lb, rearing type, weaning group. Ear punch to the lab 
for codon 171.
Scanning
Two dates in May
Weight in lb, eye muscle depth and fat depth in mm at the 12th 
rib, scan group.
Ram lamb inspection
Week of the last scan
Legs, mouth, testes and scrotal circumference, on the ram lambs 
still held.
3. Traits evaluated
Code
Trait
Field
Age window
WWT
Weaning weight, lb
wean_wt
45 to 75 days
PWWT
Scan weight, lb
scan_wt
100 to 140 days
EMD
Eye muscle depth, mm (not adjusted for weight)
emd_mm
100 to 140 days
Birth weight, fat depth and scrotal circumference are recorded but not evaluated. Scrotal circumference is kept 
for the July breeding soundness exam.
4. Data edits
Apply these in order, separately for each trait. An excluded lamb stays in the pedigree and still gets an EBV. List 
every exclusion in the workbook.
1.
Leave out bottle lambs (rear_type B).
2.
Leave out records taken outside the age window. Age is recording date minus birth date.
3.
Leave out records more than 4 SD from their contemporary group mean, using the within-group SD pooled 
over all groups.
4.
Leave out contemporary groups with fewer than 5 records remaining.
5. Models
One single-trait animal model per trait, variance components by REML, with the full pedigree. Any software 
that does this is acceptable.
LP-07  Suffolk Nucleus Recording and Evaluation  |  Rev. 4, 2/3/2025  |  Page 1

--- page 2 of 3 ---
Rivard Lamb & Provision Co.  |  Livestock Programs
Effect
WWT
PWWT
EMD
Contemporary group (fixed)
wean_grp
scan_grp
scan_grp
Birth and rearing class (fixed)
yes
yes
yes
Age of rearing dam (fixed): 2, 3, 4 to 6, 7 and over
yes
yes
yes
Age at recording, linear (covariate)
yes
yes
yes
Animal (random, pedigree relationships)
yes
yes
yes
Rearing dam (random, unrelated)
yes
yes
no
Group codes carry crop, lambing block and sex, so none of these is fitted again. Birth and rearing class has four 
levels: born and reared single; born multiple, reared single; reared as twin; reared as triplet.
Heritability is additive variance over the sum of all the random components, residual included. Report it with a 
standard error, and the dam fraction (c2) likewise. Genetic correlations are re-estimated every third year and 
are next due in 2027.
6. EBVs and index

EBVs are in trait units, set so that all lambs numbered in the 2022 crop average zero.

Accuracy is the square root of 1 - PEV / ((1 + F) Va).

Index = 100 + 0.30 x WWT EBV + 0.55 x PWWT EBV + 3.0 x EMD EBV.
7. Flock composition
For each crop, report codon 171 genotype counts and R allele frequency (lambs with a result), and mean and 
maximum inbreeding (all lambs numbered). Inbreeding is from the full pedigree, with unknown parents, coded 
0, taken as unrelated founders.
8. Ram lamb shortlist
Twelve ram lambs go to the breeding group each year, taken in index order from those that meet all of the 
following, with no more than three by any one sire:

on farm;

scan weight and eye muscle depth both kept after the edits in section 4;

codon 171 RR or QR (QQ and untyped lambs are not used);

inbreeding no higher than 6.25%;

legs scored 3 or better, mouth OK, both testes down.
9. What goes out
The evaluation workbook, with the tabs Parameters, Sires, Ram lambs, Flock by crop, Excluded records and All 
EBVs, and a short write-up for the breeding group.
Appendix. Codes in the flock records
Field
Meaning
lamb_id
R, two-digit crop, then number in birth order. Purchased stock keep the registry prefix: CVS, 
TRF, PRS, HSF.
sex
R ram, E ewe. The pedigree file uses M and F.
dam / rear_dam
Ewe that bore the lamb / ewe that reared it. They differ for fostered lambs.
dam_age
Age in years of the rearing ewe at lambing.
LP-07  Suffolk Nucleus Recording and Evaluation  |  Rev. 4, 2/3/2025  |  Page 2

--- page 3 of 3 ---
Rivard Lamb & Provision Co.  |  Livestock Programs
Field
Meaning
birth_type
Lambs born in the litter, live or dead.
rear_type
Lambs reared by the ewe to weaning; B for bottle; blank if the lamb died before weaning.
wean_grp, scan_grp
Crop, block (A, B, or C for late lambs) and sex, with pen number for rams at scanning.
status
Retained: entered the nucleus. Shipped: to the plant or a contract grower. On farm: still 
held. Died.
codon_171
RR, QR or QQ; NC means no call by the lab.
LP-07  Suffolk Nucleus Recording and Evaluation  |  Rev. 4, 2/3/2025  |  Page 3
```

## Ram\_Lamb\_Inspection\_2026.xlsx

[Open the file](inputs/Ram_Lamb_Inspection_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Ram lambs 2026**

| Ram lamb inspection, 2026 crop |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sanilac farm. Looked over Thu 5/14/26, status updated Mon 5/18. D. Mendez / D. Cooper. Legs 1-5, 5 best. |   |   |   |   |   |   |   |
| Lamb | Pen | Legs | Mouth | Testes | SC, cm | Status | Notes |
| R26-0002 | R1 | 4 | OK | OK | 31 | On farm |   |
| R26-0003 | R2 | 3 | OK | OK | 27.5 | On farm |   |
| R26-0004 | R1 | 4 | OK | OK | 26 | On farm |   |
| R26-0010 | R2 | 5 | OK | 1 DOWN | 26.5 | On farm | stands square |
| R26-0014 | R2 | 5 | OK | OK | 24.5 | On farm | horn buds, small |
| R26-0015 | R1 | 3 | OK | OK | 27 | On farm |   |
| R26-0020 | R1 | 5 | OK | OK | 29.5 | On farm | moves really well |
| R26-0021 | R1 | 3 | OK | OK | 28 | Shipped 5/15 | hernia |
| R26-0022 | R2 | 2 | OK | OK | 26 | On farm | weak pasterns both hinds |
| R26-0023 | R1 | 3 | OK | OK | 30.5 | On farm |   |
| R26-0025 | R2 | 3 | OK | OK | 29 | On farm | black wool on neck |
| R26-0032 | R1 | 4 | OK | OK | 31 | On farm | ringworm spot L ear, treated |
| R26-0035 | R2 | 3 | OK | OK | 27.5 | On farm |   |
| R26-0038 | R2 | 3 | OK | OK | 29 | On farm |   |
| R26-0039 | R2 | 3 | OK | OK | 30.5 | On farm |   |
| R26-0041 | R2 | 2 | OK | OK | 29.5 | On farm | weak pasterns both hinds |
| R26-0042 | R1 | 5 | OK | OK | 30 | On farm |   |
| R26-0049 | R2 | 4 | OK | OK | 27 | On farm | thick over the loin |
| R26-0050 | R1 | 4 | UNDER | OK | 26.5 | On farm |   |
| R26-0051 | R2 | 3 | OK | OK | 31 | On farm |   |
| R26-0053 | R2 | 2 | OK | OK | 29 | On farm | weak pasterns both hinds |
| R26-0056 | R1 | 4 | OK | OK | 31.5 | On farm |   |
| R26-0064 | R2 | 5 | OK | OK | 25.5 | On farm | moves really well |
| R26-0065 | R1 | 2 | OK | OK | 28 | On farm | sickle hocked |
| R26-0072 | R2 | 4 | OK | OK | 26.5 | On farm |   |
| R26-0076 | R1 | 3 | OK | OK | 29.5 | On farm |   |
| R26-0094 | R1 | 4 | OK | OK | 25.5 | On farm | thick over the loin |
| R26-0099 | R2 | 4 | OK | OK | 30 | On farm |   |
| R26-0111 | R1 | 4 | OK | OK | 27.5 | On farm | a bit narrow in front |
| R26-0113 | R2 | 5 | OK | OK | 31 | On farm |   |
| R26-0115 | R2 | 4 | OK | OK | 28 | On farm |   |
| R26-0117 | R1 | 4 | OK | OK | 27.5 | On farm |   |
| R26-0119 | R2 | 5 | OK | OK | 26.5 | On farm | best feet in the pen |
| R26-0121 | R1 | 4 | OK | OK | 28.5 | On farm |   |
| R26-0122 | R2 | 3 | OK | OK | 27.5 | On farm |   |
| R26-0124 | R2 | 4 | OK | OK | 26.5 | On farm |   |
| R26-0125 | R1 | 2 | OK | OK | 27.5 | On farm | soft in pasterns |
| R26-0128 | R2 | 4 | OK | OK | 28.5 | On farm | a bit narrow in front |
| R26-0134 | R2 | 2 | OK | OK | 29.5 | On farm | toes out in front, short strided |
| R26-0135 | R2 | 3 | OK | OK | 30 | On farm |   |
| R26-0139 | R1 | 4 | OK | OK | 25 | On farm |   |
| R26-0141 | R2 | 4 | OK | OK | 27 | On farm |   |
| R26-0142 | R2 | 4 | OK | OK | 26 | Died 5/16 | bloat |
| R26-0143 | R1 | 3 | OK | OK | 27 | On farm |   |
| R26-0147 | R2 | 3 | OK | OK | 29 | On farm |   |
| R26-0148 | R2 | 3 | OK | OK | 27 | On farm |   |
| R26-0149 | R2 | 4 | OK | OK | 24 | On farm | a bit narrow in front |
| R26-0150 | R1 | 5 | UNDER | OK | 29.5 | On farm | best feet in the pen |
| R26-0152 | R2 | 3 | OK | OK | 28.5 | On farm |   |
| R26-0155 | R2 | 3 | OK | OK | 23.5 | On farm |   |
| R26-0156 | R2 | 3 | OK | OK | 30 | On farm |   |
| R26-0162 | R2 | 4 | OK | OK | 29.5 | On farm |   |
| R26-0163 | R2 | 3 | OK | OK | 29 | On farm |   |
| R26-0168 | R2 | 4 | OK | OK | 28.5 | On farm |   |
| R26-0177 | R1 | 5 | OK | OK | 27 | On farm | moves really well |
| R26-0178 | R2 | 2 | OK | OK | 26.5 | On farm | soft in pasterns |
| R26-0179 | R1 | 4 | OK | OK | 31.5 | On farm |   |

… (13 more rows in the original file)

## Suffolk\_Nucleus\_Evaluation\_2025.xlsx

[Open the file](inputs/Suffolk_Nucleus_Evaluation_2025.xlsx) · Excel workbook, 122 KB

**Sheet: Parameters**

| Rivard Suffolk nucleus: genetic parameters, 2025 evaluation |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crops 2022-2025. Single-trait animal models per LP-07. Run 5/22/2025, M. Thomas. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trait | Records | Sires | Groups | Mean | SD | Va | V dam | Ve | Vp | h2 | SE h2 | Dam c2 | SE c2 |
| Weaning weight, lb | 954 | 35 | 16 | 54.74 | 8.93 | 12.809 | 9.796 | 37.748 | 60.353 | 0.212 | 0.079 | 0.162 | 0.042 |
| Scan weight, lb | 887 | 35 | 24 | 105.18 | 13.7 | 32.372 | 4.359 | 80.259 | 116.99 | 0.277 | 0.095 | 0.037 | 0.037 |
| Eye muscle depth, mm | 887 | 35 | 24 | 29.17 | 2.45 | 1.636 |   | 3.267 | 4.903 | 0.334 | 0.081 |   |   |
| Dam effect is not fitted for eye muscle depth (LP-07, section 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sires**

| Sires with lambs in the evaluation |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EBV base: 2022 crop = 0. Sorted on index. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sire | Source | Crops | Lambs | 171 | WWT EBV | WWT acc | PWWT EBV | PWWT acc | EMD EBV | EMD acc | Index | F |
| R24-0191 | Home | 2025 | 18 | RR | 0.3276 | 0.7353 | 6.9456 | 0.7693 | 3.052 | 0.8003 | 113.074 | 0 |
| R24-0244 | Home | 2025 | 20 | RR | 4.3583 | 0.7286 | 11.8615 | 0.7624 | 0.3504 | 0.7925 | 108.882 | 0 |
| R24-0192 | Home | 2025 | 17 | QR | 0.4463 | 0.6975 | 6.175 | 0.7175 | 1.6221 | 0.7524 | 108.397 | 0 |
| R23-0022 | Home | 2024 | 26 | QR | -1.3486 | 0.7703 | 1.0973 | 0.8036 | 2.668 | 0.83 | 108.203 | 0 |
| R22-0136 | Home | 2023 | 25 | QR | -2.0825 | 0.7693 | -1.2548 | 0.7957 | 3.0558 | 0.822 | 107.853 | 0 |
| R24-0073 | Home | 2025 | 21 | RR | 0.2201 | 0.7342 | 4.5699 | 0.7721 | 1.7058 | 0.8031 | 107.697 | 0 |
| R24-0002 | Home | 2025 | 17 | QR | -0.8059 | 0.7176 | 9.7903 | 0.7432 | 0.6507 | 0.7764 | 107.095 | 0 |
| R22-0173 | Home | 2023, 2024 | 45 | QR | -2.6126 | 0.8252 | 3.8583 | 0.8456 | 1.8001 | 0.8661 | 106.739 | 0 |
| R24-0177 | Home | 2025 | 18 | RR | 0.8958 | 0.7233 | 4.6462 | 0.759 | 1.1968 | 0.79 | 106.415 | 0 |
| R23-0036 | Home | 2024 | 30 | QR | -1.6104 | 0.7692 | 1.2691 | 0.8035 | 1.9536 | 0.8306 | 106.076 | 0 |
| R22-0099 | Home | 2023, 2024, 2025 | 72 | RR | 5.5679 | 0.8535 | 8.6865 | 0.8721 | -0.1686 | 0.8894 | 105.942 | 0 |
| R23-0105 | Home | 2024 | 25 | QR | -1.7976 | 0.7598 | 1.1104 | 0.7971 | 1.8164 | 0.822 | 105.521 | 0 |
| HSF-1861 | Hartwick Stock Farm | 2023 | 21 | RR | -2.9624 | 0.719 | 1.823 | 0.7364 | 1.7796 | 0.7617 | 105.453 | 0 |
| R22-0260 | Home | 2023 | 27 | QR | 1.7297 | 0.7588 | 3.6703 | 0.7883 | 0.6325 | 0.8158 | 104.435 | 0 |
| R24-0172 | Home | 2025 | 18 | QR | 0.0234 | 0.7315 | 2.4022 | 0.7606 | 0.901 | 0.7916 | 104.031 | 0 |
| R22-0182 | Home | 2023 | 25 | RR | 1.7104 | 0.7482 | -0.3137 | 0.7817 | 1.1964 | 0.8111 | 103.93 | 0 |
| R22-0104 | Home | 2023 | 25 | RR | 2.8647 | 0.7647 | 5.3889 | 0.79 | -0.0299 | 0.8174 | 103.734 | 0 |
| R23-0215 | Home | 2024, 2025 | 42 | QR | -3.0972 | 0.7896 | 1.932 | 0.8156 | 1.1962 | 0.8422 | 103.722 | 0 |
| R23-0138 | Home | 2024 | 25 | QR | -2.4569 | 0.7563 | 0.4452 | 0.7851 | 1.2413 | 0.8132 | 103.232 | 0 |
| R21-0017 | Home | 2022 | 28 | QR | 2.9976 | 0.7608 | 2.4719 | 0.7797 | 0.2614 | 0.8074 | 103.043 | 0 |
| R20-0275 | Home | 2022, 2023, 2024 | 81 | QR | 3.8823 | 0.8577 | 4.9965 | 0.8745 | -0.3212 | 0.8907 | 102.949 | 0 |
| PRS-1804 | Pigeon River Suffolks | 2022 | 17 | RR | 1.5707 | 0.6547 | 2.8521 | 0.6619 | 0.1997 | 0.6968 | 102.639 | 0 |
| R21-0173 | Home | 2022 | 23 | QR | 2.5313 | 0.6984 | 4.3984 | 0.7209 | -0.3179 | 0.7511 | 102.225 | 0 |
| R21-0220 | Home | 2022, 2023, 2024 | 73 | RR | -2.8818 | 0.8533 | -1.6982 | 0.871 | 1.2469 | 0.887 | 101.942 | 0 |
| R21-0031 | Home | 2022 | 23 | QR | 1.5019 | 0.7327 | 3.3745 | 0.7626 | -0.1612 | 0.7888 | 101.823 | 0 |
| R23-0208 | Home | 2024, 2025 | 48 | QR | 4.6817 | 0.8114 | 3.6194 | 0.8341 | -0.6682 | 0.8567 | 101.391 | 0 |
| TRF-1820 | Tuscola Ridge Farm | 2022 | 21 | QQ | 1.7403 | 0.7254 | 1.5367 | 0.7604 | -0.0475 | 0.7906 | 101.225 | 0 |
| HSF-1856 | Hartwick Stock Farm | 2022 | 25 | QR | -4.5567 | 0.7692 | -6.8997 | 0.8005 | 1.8295 | 0.8245 | 100.327 | 0 |
| R23-0044 | Home | 2024, 2025 | 49 | RR | -2.464 | 0.813 | -0.4577 | 0.8365 | 0.4206 | 0.8588 | 100.271 | 0 |
| R20-0049 | Home | 2022 | 29 | RR | 1.6242 | 0.7386 | 0.1223 | 0.7718 | -0.1193 | 0.7976 | 100.197 | 0 |
| R21-0148 | Home | 2022, 2023 | 52 | QR | 2.6315 | 0.8196 | 1.8271 | 0.8393 | -0.9669 | 0.8589 | 98.894 | 0 |
| R22-0111 | Home | 2023 | 25 | RR | -0.5904 | 0.752 | 3.2337 | 0.783 | -1.2267 | 0.8136 | 97.921 | 0 |
| R21-0064 | Home | 2022 | 18 | QR | -1.4628 | 0.6787 | -3.3541 | 0.717 | -0.0042 | 0.7471 | 97.704 | 0 |
| TRF-1826 | Tuscola Ridge Farm | 2025 | 21 | QR | -6.1868 | 0.6706 | -7.1901 | 0.6976 | 0.7454 | 0.7321 | 96.426 | 0 |
| PRS-1797 | Pigeon River Suffolks | 2022, 2023 | 51 | QR | -5.1266 | 0.807 | -5.8485 | 0.8312 | -1.9136 | 0.8529 | 89.504 | 0 |

**Sheet: Ram lambs**

| 2025 ram lambs held after scanning |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ranked on index. Shortlist rules per LP-07, section 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank | Lamb | Sire | Dam | 171 | Legs | Mouth | Testes | WWT EBV | WWT acc | PWWT EBV | PWWT acc | EMD EBV | EMD acc | Index | F |
| 1 | R25-0174 | R24-0191 | R23-0111 | RR | 2 | OK | OK | -0.1437 | 0.5744 | 4.7839 | 0.6239 | 3.229 | 0.6634 | 112.275 | 0.0156 |
| 2 | R25-0210 | R24-0191 | R21-0061 | RR | 2 | OK | OK | 1.4372 | 0.5719 | 9.718 | 0.6218 | 1.5769 | 0.6627 | 110.507 | 0.0312 |
| 3 | R25-0128 | R24-0244 | R22-0063 | RR | 2 | OK | OK | 3.6246 | 0.5713 | 10.2133 | 0.6259 | 1.038 | 0.6677 | 109.819 | 0.0156 |
| 4 | R25-0025 | R23-0215 | R23-0293 | QR | 4 | OK | OK | 0.7803 | 0.5834 | 1.9762 | 0.6246 | 2.7041 | 0.6623 | 109.433 | 0 |
| 5 | R25-0091 | R24-0073 | R23-0050 | RR | 4 | OK | OK | -0.2746 | 0.6003 | 3.6626 | 0.6385 | 2.4181 | 0.6748 | 109.186 | 0.0625 |
| 6 | R25-0024 | R24-0073 | R22-0163 | QR | 4 | OK | OK | 1.3874 | 0.6024 | 7.381 | 0.6466 | 1.3994 | 0.6818 | 108.674 | 0.0234 |
| 7 | R25-0194 | R24-0177 | R22-0205 | QR | 3 | OK | OK | 0.9704 | 0.5781 | 7.711 | 0.6255 | 1.3376 | 0.6658 | 108.545 | 0.0234 |
| 8 | R25-0023 | R24-0073 | R22-0163 | RR | 2 | OVER | OK | 1.1718 | 0.5937 | 4.8461 | 0.6392 | 1.7879 | 0.6774 | 108.381 | 0.0234 |
| 9 | R25-0110 | R24-0191 | R23-0018 | RR | 5 | OVER | OK | -1.2654 | 0.584 | 6.027 | 0.6306 | 1.7458 | 0.6682 | 108.173 | 0.0234 |
| 10 | R25-0071 | R24-0073 | R20-0013 | QR | 3 | OK | OK | 3.0538 | 0.5755 | 7.595 | 0.6319 | 0.8531 | 0.6783 | 107.653 | 0.0664 |
| 11 | R25-0021 | R24-0191 | R21-0012 | QR | 3 | OK | OK | -1.4703 | 0.5498 | 2.6977 | 0.6124 | 2.0991 | 0.6597 | 107.34 | 0.0078 |
| 12 | R25-0090 | R24-0191 | HSF-1832 | RR | 3 | OK | OK | -0.181 | 0.5439 | 4.7009 | 0.6115 | 1.5566 | 0.6629 | 107.201 | 0 |
| 13 | R25-0179 | R24-0177 | R21-0223 | QR | 3 | OK | OK | 0.3451 | 0.537 | 4.0781 | 0.5898 | 1.568 | 0.6335 | 107.05 | 0 |
| 14 | R25-0062 | R24-0002 | R22-0115 | QR | 4 | OK | OK | 1.6733 | 0.5721 | 8.5475 | 0.621 | 0.5488 | 0.6627 | 106.849 | 0 |
| 15 | R25-0009 | R24-0192 | HSF-1758 | QR | 3 | OK | OK | -0.2146 | 0.5519 | 2.7133 | 0.6116 | 1.758 | 0.661 | 106.702 | 0.0156 |
| 16 | R25-0028 | R22-0099 | HSF-1776 | RR | 3 | OK | OK | 3.5958 | 0.5714 | 5.7686 | 0.627 | 0.8148 | 0.6698 | 106.696 | 0 |
| 17 | R25-0022 | R24-0073 | R22-0163 | RR | 4 | OK | OK | -0.4963 | 0.5937 | 3.3656 | 0.6431 | 1.6544 | 0.6813 | 106.665 | 0.0234 |
| 18 | R25-0184 | R22-0099 | R21-0068 | RR | 3 | OK | OK | 2.6007 | 0.5815 | 6.0173 | 0.6232 | 0.7637 | 0.6599 | 106.381 | 0.0156 |
| 19 | R25-0130 | R23-0208 | R23-0021 | QQ | 3 | OK | OK | 3.2826 | 0.5831 | 4.5962 | 0.6276 | 0.9127 | 0.6644 | 106.251 | 0 |
| 20 | R25-0129 | R24-0244 | R22-0063 | RR | 3 | OK | OK | 2.3191 | 0.5713 | 6.605 | 0.6259 | 0.6375 | 0.6677 | 106.241 | 0.0156 |
| 21 | R25-0070 | R24-0073 | R20-0013 | QR | 4 | OK | OK | 1.023 | 0.5755 | 4.3224 | 0.6319 | 1.1535 | 0.6783 | 106.145 | 0.0664 |
| 22 | R25-0119 | R24-0073 | CVS-1774 | RR | 3 | OK | OK | 0.2607 | 0.5456 | 2.9772 | 0.6055 | 1.4678 | 0.6526 | 106.119 | 0 |
| 23 | R25-0151 | R24-0073 | R22-0051 | RR | 3 | OK | OK | 1.283 | 0.5734 | 3.6107 | 0.6254 | 1.2294 | 0.6667 | 106.059 | 0.0195 |
| 24 | R25-0049 | R24-0002 | R23-0014 | QR | 4 | OK | 1 DOWN | 0.5753 | 0.5665 | 5.5645 | 0.6127 | 0.9345 | 0.6535 | 106.037 | 0 |
| 25 | R25-0118 | R24-0073 | CVS-1774 | RR | 3 | OK | OK | -0.3195 | 0.5456 | 3.3128 | 0.6055 | 1.3677 | 0.6526 | 105.829 | 0 |
| 26 | R25-0014 | R22-0099 | R23-0037 | RR | 3 | OK | OK | 3.0705 | 0.5936 | 7.7325 | 0.6343 | 0.21 | 0.6693 | 105.804 | 0 |
| 27 | R25-0114 | R24-0172 | R23-0186 | QR | 3 | OK | OK | 0.2646 | 0.5788 | 5.024 | 0.6207 | 0.9817 | 0.661 | 105.788 | 0.0078 |
| 28 | R25-0164 | R24-0177 | R21-0028 | RR | 4 | OVER | OK | -1.1246 | 0.5803 | 2.2397 | 0.6335 | 1.6022 | 0.6769 | 105.701 | 0.0625 |
| 29 | R25-0163 | R24-0177 | R21-0028 | RR | 4 | OK | OK | -0.1092 | 0.5803 | 4.1171 | 0.6324 | 1.1117 | 0.675 | 105.567 | 0.0625 |
| 30 | R25-0002 | R23-0215 | R23-0213 | RR | 2 | OK | OK | -1.0071 | 0.5846 | 6.2318 | 0.6321 | 0.5713 | 0.6706 | 104.839 | 0 |
| 31 | R25-0107 | R24-0002 | R23-0266 | QR | 4 | OK | OK | -1.27 | 0.5772 | 1.2244 | 0.6206 | 1.4978 | 0.6591 | 104.786 | 0.0312 |
| 32 | R25-0202 | R23-0208 | R23-0090 | RR | 4 | OK | OK | 3.2572 | 0.5953 | 2.4147 | 0.6331 | 0.7869 | 0.6678 | 104.666 | 0.0156 |
| 33 | R25-0142 | R24-0244 | R23-0146 | RR | 4 | OK | OK | 2.8228 | 0.6248 | 8.2813 | 0.6669 | -0.2937 | 0.7012 | 104.521 | 0.125 |
| 34 | R25-0098 | R23-0044 | R23-0170 | QR | 3 | OVER | OK | -1.1099 | 0.5899 | 1.2606 | 0.6346 | 1.371 | 0.6714 | 104.473 | 0 |
| 35 | R25-0159 | R24-0073 | R20-0170 | QR | 5 | OK | OK | 1.4286 | 0.5423 | 3.4922 | 0.6068 | 0.6858 | 0.6562 | 104.407 | 0 |
| 36 | R25-0102 | R23-0215 | R22-0005 | QR | 4 | OK | OK | 0.9429 | 0.5763 | 1.6621 | 0.6257 | 1.0676 | 0.6658 | 104.4 | 0 |
| 37 | R25-0086 | R23-0215 | HSF-1787 | RR | 4 | OK | OK | 0.0068 | 0.5699 | 0.2657 | 0.6251 | 1.4106 | 0.6704 | 104.38 | 0 |
| 38 | R25-0018 | R24-0177 | R23-0075 | RR | 4 | OK | OK | 4.4933 | 0.5666 | 2.7634 | 0.6158 | 0.4955 | 0.6556 | 104.354 | 0.0039 |
| 39 | R25-0105 | R24-0244 | R21-0129 | QR | 3 | OK | OK | 2.714 | 0.5492 | 5.0974 | 0.6101 | 0.2293 | 0.6571 | 104.306 | 0.0078 |
| 40 | R25-0035 | R23-0215 | R22-0119 | QR | 2 | OK | OK | -0.1656 | 0.585 | 6.4116 | 0.6292 | 0.1753 | 0.667 | 104.003 | 0 |
| 41 | R25-0180 | R24-0177 | PRS-1772 | QR | 4 | OK | OK | 0.5583 | 0.5337 | -0.5025 | 0.5907 | 1.367 | 0.6369 | 103.992 | 0 |
| 42 | R25-0047 | R24-0177 | R23-0091 | RR | 3 | OK | OK | -1.309 | 0.5618 | 1.0322 | 0.6162 | 1.2463 | 0.6582 | 103.914 | 0 |
| 43 | R25-0125 | R24-0177 | R23-0079 | RR | 5 | OK | OK | 1.4653 | 0.5664 | 5.8895 | 0.6176 | 0.0478 | 0.658 | 103.822 | 0 |
| 44 | R25-0113 | R24-0172 | R23-0186 | QR | 4 | OK | OK | -1.331 | 0.5788 | 3.5974 | 0.6207 | 0.6813 | 0.661 | 103.623 | 0.0078 |
| 45 | R25-0127 | R24-0073 | R23-0214 | RR | 4 | OK | OK | -0.2767 | 0.5696 | 2.7646 | 0.6165 | 0.6883 | 0.656 | 103.502 | 0 |
| 46 | R25-0026 | R24-0244 | HSF-1844 | QR | 3 | OK | OK | 1.8919 | 0.5392 | 7.3098 | 0.6021 | -0.365 | 0.6512 | 103.493 | 0 |
| 47 | R25-0143 | R24-0002 | R20-0107 | QR | 3 | OK | OK | 0.2981 | 0.5382 | 5.0371 | 0.5979 | 0.2071 | 0.6463 | 103.481 | 0 |
| 48 | R25-0068 | R22-0099 | R22-0056 | RR | 5 | OK | OK | 1.5218 | 0.5954 | 1.2319 | 0.6399 | 0.6868 | 0.677 | 103.195 | 0 |
| 49 | R25-0051 | R22-0099 | R20-0209 | QR | 4 | OK | OK | 4.5103 | 0.5852 | 6.0853 | 0.6402 | -0.509 | 0.6849 | 103.173 | 0.0312 |
| 50 | R25-0185 | R22-0099 | R21-0068 | RR | 3 | OK | OK | 1.8755 | 0.5815 | 5.1469 | 0.6272 | -0.1475 | 0.6645 | 102.951 | 0.0156 |
| 51 | R25-0170 | R22-0099 | R21-0181 | RR | 4 | OK | OK | 3.7904 | 0.5784 | 2.6761 | 0.6246 | 0.0375 | 0.6654 | 102.722 | 0 |
| 52 | R25-0069 | R22-0099 | R22-0056 | RR | 5 | OK | OK | -1.3793 | 0.5954 | 1.5135 | 0.6431 | 0.6534 | 0.6803 | 102.379 | 0 |
| 53 | R25-0135 | R24-0172 | CVS-1834 | QR | 2 | OVER | OK | -0.7705 | 0.5463 | -0.4971 | 0.6009 | 0.8428 | 0.6475 | 102.024 | 0 |
| 54 | R25-0201 | R23-0044 | R23-0243 | RR | 5 | OK | OK | 0.3329 | 0.5866 | 3.67 | 0.6245 | -0.0972 | 0.6602 | 101.827 | 0 |
| 55 | R25-0074 | R22-0099 | PRS-1766 | QR | 4 | OK | OK | 1.8783 | 0.5673 | 2.2576 | 0.6226 | -0.0253 | 0.6668 | 101.729 | 0 |
| 56 | R25-0012 | TRF-1826 | R20-0091 | QR | 3 | OK | OK | -1.538 | 0.5279 | -3.6222 | 0.5888 | 1.3825 | 0.6366 | 101.694 | 0 |
| 57 | R25-0121 | R23-0044 | R21-0221 | QR | 3 | OK | OK | -2.6226 | 0.5778 | -1.1991 | 0.6225 | 1.0338 | 0.6622 | 101.655 | 0 |

… (14 more rows and more columns in the original file)

**Sheet: Flock by crop**

| Flock composition and trend by crop |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All lambs numbered in the crop; codon 171 on lambs with a result. |   |   |   |   |   |   |   |   |   |   |   |   |
| Crop | Lambs | 171 tested | RR | QR | QQ | R freq | Mean F | Max F | Mean WWT EBV | Mean PWWT EBV | Mean EMD EBV | Mean index |
| 2022 | 281 | 244 | 58 | 128 | 58 | 0.5 | 0.0018 | 0.0625 | 0 | 0 | 0 | 100 |
| 2023 | 298 | 259 | 80 | 151 | 28 | 0.6004 | 0.0052 | 0.0625 | -0.1193 | 0.8103 | 0.1996 | 101.009 |
| 2024 | 291 | 262 | 70 | 141 | 51 | 0.5363 | 0.012 | 0.125 | -0.2358 | 1.2449 | 0.5522 | 102.271 |
| 2025 | 231 | 206 | 79 | 106 | 21 | 0.6408 | 0.009 | 0.125 | 0.0814 | 2.4111 | 0.562 | 103.037 |

**Sheet: Excluded records**

| Records left out of the evaluation |   |   |   |
|---|---|---|---|
| One line per lamb and trait. |   |   |   |
| Lamb | Trait | Value | Reason |
| R22-0081 | Eye muscle depth, mm | 27.5 | Bottle lamb |
| R22-0166 | Eye muscle depth, mm | 26 | Bottle lamb |
| R22-0272 | Eye muscle depth, mm | 25.5 | Group under 5 records |
| R22-0273 | Eye muscle depth, mm | 27 | Group under 5 records |
| R22-0275 | Eye muscle depth, mm | 23.5 | Outside age window (95 d) |
| R22-0276 | Eye muscle depth, mm | 27 | Outside age window (95 d) |
| R22-0277 | Eye muscle depth, mm | 29 | Outside age window (94 d) |
| R22-0278 | Eye muscle depth, mm | 31 | Outside age window (94 d) |
| R22-0279 | Eye muscle depth, mm | 27.5 | Outside age window (91 d) |
| R22-0280 | Eye muscle depth, mm | 30.5 | Outside age window (90 d) |
| R22-0281 | Eye muscle depth, mm | 23.5 | Outside age window (90 d) |
| R23-0033 | Eye muscle depth, mm | 27.5 | Bottle lamb |
| R23-0073 | Eye muscle depth, mm | 28 | Bottle lamb |
| R23-0076 | Eye muscle depth, mm | 29.5 | Bottle lamb |
| R23-0157 | Eye muscle depth, mm | 31.5 | Bottle lamb |
| R23-0201 | Eye muscle depth, mm | 25 | Bottle lamb |
| R23-0224 | Eye muscle depth, mm | 31.5 | Bottle lamb |
| R23-0245 | Eye muscle depth, mm | 29 | Bottle lamb |
| R24-0050 | Eye muscle depth, mm | 28 | Bottle lamb |
| R24-0093 | Eye muscle depth, mm | 3 | Over 4 SD from group mean |
| R24-0129 | Eye muscle depth, mm | 24 | Bottle lamb |
| R24-0278 | Eye muscle depth, mm | 30.5 | Outside age window (96 d) |
| R24-0279 | Eye muscle depth, mm | 26 | Outside age window (95 d) |
| R24-0280 | Eye muscle depth, mm | 25.5 | Outside age window (95 d) |
| R24-0284 | Eye muscle depth, mm | 28 | Outside age window (92 d) |
| R24-0286 | Eye muscle depth, mm | 28 | Outside age window (90 d) |
| R24-0287 | Eye muscle depth, mm | 28.5 | Outside age window (90 d) |
| R24-0288 | Eye muscle depth, mm | 26 | Outside age window (90 d) |
| R24-0289 | Eye muscle depth, mm | 30.5 | Outside age window (89 d) |
| R24-0290 | Eye muscle depth, mm | 29.5 | Outside age window (89 d) |
| R24-0291 | Eye muscle depth, mm | 30 | Outside age window (89 d) |
| R25-0189 | Eye muscle depth, mm | 26 | Bottle lamb |
| R25-0196 | Eye muscle depth, mm | 27.5 | Bottle lamb |
| R25-0221 | Eye muscle depth, mm | 28 | Group under 5 records |
| R25-0222 | Eye muscle depth, mm | 29.5 | Group under 5 records |
| R25-0223 | Eye muscle depth, mm | 24.5 | Group under 5 records |
| R25-0224 | Eye muscle depth, mm | 28 | Group under 5 records |
| R25-0226 | Eye muscle depth, mm | 30 | Outside age window (94 d) |
| R25-0227 | Eye muscle depth, mm | 32.5 | Outside age window (94 d) |
| R22-0046 | Scan weight, lb | 10.9 | Over 4 SD from group mean |
| R22-0081 | Scan weight, lb | 84.5 | Bottle lamb |
| R22-0166 | Scan weight, lb | 110 | Bottle lamb |
| R22-0272 | Scan weight, lb | 91.5 | Group under 5 records |
| R22-0273 | Scan weight, lb | 100 | Group under 5 records |
| R22-0275 | Scan weight, lb | 68 | Outside age window (95 d) |
| R22-0276 | Scan weight, lb | 78.5 | Outside age window (95 d) |
| R22-0277 | Scan weight, lb | 79.5 | Outside age window (94 d) |
| R22-0278 | Scan weight, lb | 105.5 | Outside age window (94 d) |
| R22-0279 | Scan weight, lb | 89.5 | Outside age window (91 d) |
| R22-0280 | Scan weight, lb | 85.5 | Outside age window (90 d) |
| R22-0281 | Scan weight, lb | 78 | Outside age window (90 d) |
| R23-0033 | Scan weight, lb | 78.5 | Bottle lamb |
| R23-0073 | Scan weight, lb | 109 | Bottle lamb |
| R23-0076 | Scan weight, lb | 106 | Bottle lamb |
| R23-0157 | Scan weight, lb | 100 | Bottle lamb |
| R23-0201 | Scan weight, lb | 83.5 | Bottle lamb |
| R23-0224 | Scan weight, lb | 107.5 | Bottle lamb |

… (71 more rows in the original file)

**Sheet: All EBVs**

| EBVs, all animals in the pedigree |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EBV base: 2022 crop = 0. |   |   |   |   |   |   |   |   |   |   |   |
| Animal | Born | Sire | Dam | WWT EBV | WWT acc | PWWT EBV | PWWT acc | EMD EBV | EMD acc | Index | F |
| CVS-1641 | 2013 | 0 | 0 | -1.5325 | 0.3828 | 1.1589 | 0.4606 | -0.4233 | 0.5091 | 98.908 | 0 |
| HSF-1697 | 2013 | 0 | 0 | -0.4472 | 0.2693 | 1.7386 | 0.3042 | 0.5559 | 0.3358 | 102.49 | 0 |
| PRS-1286 | 2013 | 0 | 0 | -2.2902 | 0.4624 | -3.4954 | 0.4924 | -1.3491 | 0.517 | 93.343 | 0 |
| PRS-1549 | 2013 | 0 | 0 | -0.271 | 0.2942 | -2.1322 | 0.3591 | -0.2171 | 0.3989 | 98.095 | 0 |
| TRF-1450 | 2013 | 0 | 0 | -3.1319 | 0.4794 | 0.3152 | 0.5424 | -0.5804 | 0.583 | 97.493 | 0 |
| CVS-1671 | 2014 | 0 | 0 | 0.5423 | 0.4837 | 0.0445 | 0.5609 | -0.5742 | 0.6051 | 98.465 | 0 |
| HSF-1494 | 2014 | 0 | 0 | -1.8416 | 0.4277 | -6.4618 | 0.5006 | -0.5707 | 0.5457 | 94.182 | 0 |
| PRS-1302 | 2014 | 0 | 0 | -1.3098 | 0.4054 | -5.0628 | 0.4808 | -0.2687 | 0.5277 | 96.016 | 0 |
| PRS-1507 | 2014 | 0 | 0 | -0.7076 | 0.3797 | -1.9645 | 0.4427 | -0.8063 | 0.4834 | 96.288 | 0 |
| TRF-1400 | 2014 | 0 | 0 | 2.008 | 0.2983 | 0.593 | 0.3585 | -0.1768 | 0.3975 | 100.398 | 0 |
| CVS-1321 | 2015 | 0 | 0 | -1.6182 | 0.3217 | -2.3939 | 0.3559 | -0.03 | 0.3837 | 98.108 | 0 |
| CVS-1532 | 2015 | 0 | 0 | -1.3499 | 0.4913 | 0.4626 | 0.5623 | -0.3098 | 0.6041 | 98.92 | 0 |
| CVS-1613 | 2015 | 0 | 0 | 1.6498 | 0.4582 | 3.0448 | 0.5293 | -0.5721 | 0.5705 | 100.453 | 0 |
| CVS-1630 | 2015 | 0 | 0 | -0.2598 | 0.4727 | 2.9615 | 0.5332 | 0.2467 | 0.577 | 102.291 | 0 |
| HSF-1390 | 2015 | 0 | 0 | -1.3362 | 0.5176 | -3.3063 | 0.5923 | -0.0534 | 0.6351 | 97.62 | 0 |
| HSF-1432 | 2015 | 0 | 0 | -1.1661 | 0.4692 | -2.5869 | 0.5029 | 1.0863 | 0.5322 | 101.486 | 0 |
| HSF-1490 | 2015 | 0 | 0 | -3.1322 | 0.544 | -3.6397 | 0.5932 | 1.2049 | 0.6296 | 100.673 | 0 |
| HSF-1633 | 2015 | 0 | 0 | 0.2892 | 0.4481 | 0.7557 | 0.5137 | 1.2878 | 0.5573 | 104.366 | 0 |
| PRS-1216 | 2015 | 0 | 0 | -1.5399 | 0.3919 | -2.0351 | 0.4581 | 0.2605 | 0.5003 | 99.2 | 0 |
| PRS-1342 | 2015 | 0 | 0 | 1.8414 | 0.4282 | 3.7203 | 0.4626 | 0.6193 | 0.494 | 104.457 | 0 |
| TRF-1316 | 2015 | 0 | 0 | -0.3036 | 0.4706 | -0.1966 | 0.504 | -0.2458 | 0.5321 | 99.063 | 0 |
| TRF-1491 | 2015 | 0 | 0 | 0.4944 | 0.3714 | -1.2303 | 0.4265 | 0.2191 | 0.4667 | 100.129 | 0 |
| TRF-1498 | 2015 | 0 | 0 | -2.7549 | 0.5072 | -3.6162 | 0.5589 | -0.2353 | 0.5934 | 96.479 | 0 |
| TRF-1641 | 2015 | 0 | 0 | 0.5742 | 0.3595 | 2.4015 | 0.4332 | 0.4723 | 0.4771 | 102.91 | 0 |
| CVS-1701 | 2016 | CVS-1641 | 0 | -0.5479 | 0.4495 | 2.9505 | 0.5042 | -0.6448 | 0.5466 | 99.524 | 0 |
| CVS-1705 | 2016 | CVS-1532 | 0 | 0.0644 | 0.3067 | 2.1733 | 0.3746 | 0.2349 | 0.416 | 101.919 | 0 |
| CVS-1709 | 2016 | 0 | 0 | 0.8941 | 0.3307 | 2.1971 | 0.4081 | -0.0145 | 0.4591 | 101.433 | 0 |
| CVS-1714 | 2016 | CVS-1630 | 0 | 0.6631 | 0.4077 | 2.9672 | 0.4327 | -0.0308 | 0.4584 | 101.739 | 0 |
| CVS-1716 | 2016 | CVS-1630 | 0 | -0.3671 | 0.3611 | 2.1273 | 0.4205 | 0.0863 | 0.4617 | 101.319 | 0 |
| CVS-1721 | 2016 | CVS-1321 | 0 | -2.8287 | 0.3712 | -4.2885 | 0.4368 | -0.1375 | 0.486 | 96.38 | 0 |
| CVS-1730 | 2016 | CVS-1613 | 0 | 3.9032 | 0.4568 | 2.7745 | 0.5366 | 0.3278 | 0.5868 | 103.68 | 0 |
| CVS-1735 | 2016 | CVS-1532 | 0 | 0.0016 | 0.4136 | 1.3157 | 0.482 | -0.6149 | 0.5286 | 98.879 | 0 |
| CVS-1737 | 2016 | CVS-1630 | 0 | -0.1731 | 0.5701 | 3.5502 | 0.6299 | -0.7983 | 0.692 | 99.506 | 0 |
| CVS-1743 | 2016 | CVS-1613 | 0 | 1.4787 | 0.4189 | 2.5959 | 0.5086 | -1.1878 | 0.5616 | 98.308 | 0 |
| CVS-1748 | 2016 | 0 | 0 | 0.2114 | 0.3558 | 0.9499 | 0.4103 | -0.3185 | 0.4619 | 99.63 | 0 |
| HSF-1701 | 2016 | HSF-1390 | 0 | -1.9158 | 0.4451 | -5.299 | 0.5334 | 0.7357 | 0.5886 | 98.718 | 0 |
| HSF-1705 | 2016 | HSF-1633 | 0 | 0.218 | 0.3083 | 0.0275 | 0.3513 | 0.7203 | 0.383 | 102.241 | 0 |
| HSF-1710 | 2016 | HSF-1633 | 0 | 0.131 | 0.3897 | 0.4656 | 0.4592 | 1.8159 | 0.5081 | 105.743 | 0 |
| HSF-1715 | 2016 | HSF-1494 | 0 | -0.7907 | 0.3131 | -5.3108 | 0.3856 | -0.4655 | 0.4301 | 95.445 | 0 |
| HSF-1719 | 2016 | HSF-1633 | 0 | 0.586 | 0.4689 | 2.0572 | 0.5512 | 0.5281 | 0.6013 | 102.892 | 0 |
| HSF-1724 | 2016 | HSF-1390 | 0 | -1.0415 | 0.3714 | -3.2897 | 0.4315 | -0.2914 | 0.4703 | 97.004 | 0 |
| HSF-1726 | 2016 | HSF-1432 | 0 | -1.4623 | 0.4722 | -3.7158 | 0.5136 | 1.2157 | 0.5451 | 101.165 | 0 |
| HSF-1728 | 2016 | HSF-1390 | 0 | -2.5632 | 0.4315 | -3.0577 | 0.5338 | -0.1905 | 0.5946 | 96.978 | 0 |
| HSF-1729 | 2016 | 0 | 0 | -0.498 | 0.3311 | 1.4919 | 0.4063 | 0.6257 | 0.4574 | 102.548 | 0 |
| HSF-1733 | 2016 | HSF-1390 | 0 | -1.5523 | 0.3915 | -2.747 | 0.4527 | 0.222 | 0.4915 | 98.69 | 0 |
| HSF-1737 | 2016 | 0 | 0 | 0.2802 | 0.1946 | 1.1891 | 0.2358 | -0.0456 | 0.2672 | 100.601 | 0 |
| HSF-1738 | 2016 | HSF-1390 | 0 | 0.3823 | 0.3976 | -1.8948 | 0.4739 | 0.3848 | 0.5211 | 100.227 | 0 |
| HSF-1739 | 2016 | HSF-1390 | 0 | -0.0883 | 0.4068 | -1.9508 | 0.4747 | -0.3264 | 0.5183 | 97.921 | 0 |
| HSF-1743 | 2016 | HSF-1697 | 0 | -0.4193 | 0.2244 | 0.9529 | 0.2558 | 0.3921 | 0.2843 | 101.575 | 0 |
| HSF-1749 | 2016 | HSF-1390 | 0 | 0.0102 | 0.376 | -1.1652 | 0.4349 | -0.0391 | 0.4727 | 99.245 | 0 |
| PRS-1701 | 2016 | PRS-1302 | 0 | -1.5023 | 0.3716 | -4.8132 | 0.4802 | -0.0974 | 0.5374 | 96.61 | 0 |
| PRS-1702 | 2016 | PRS-1302 | 0 | -0.42 | 0.3266 | -2.7191 | 0.4061 | -0.3687 | 0.4524 | 97.272 | 0 |
| PRS-1710 | 2016 | PRS-1286 | 0 | -0.5685 | 0.4572 | -1.1077 | 0.5467 | -1.0413 | 0.6117 | 96.096 | 0 |
| PRS-1713 | 2016 | PRS-1342 | 0 | 0.9686 | 0.2797 | 1.2718 | 0.3231 | 0.6935 | 0.3533 | 103.071 | 0 |
| PRS-1716 | 2016 | PRS-1342 | 0 | 0.1519 | 0.347 | 1.4303 | 0.3999 | 0.3872 | 0.4386 | 101.994 | 0 |
| PRS-1717 | 2016 | PRS-1549 | 0 | -1.5838 | 0.4093 | -3.6822 | 0.5251 | -0.4407 | 0.5995 | 96.177 | 0 |
| PRS-1721 | 2016 | 0 | 0 | -0.4083 | 0 | -0.2467 | 0 | 0.1099 | 0 | 100.072 | 0 |

… (1,321 more rows in the original file)

## codon171\_results.csv

[Open the file](inputs/codon171_results.csv) · CSV table, 51 KB

| report\_no | report\_date | barcode | animal\_id | codon\_171 | lab\_comment |
|---|---|---|---|---|---|
| RC21-0712 | 2021-09-08 | B039012 | CVS-1851 | QR |   |
| RC21-0712 | 2021-09-08 | B039013 | CVS-1852 | QQ |   |
| RC21-0712 | 2021-09-08 | B039014 | CVS-1853 | QR |   |
| RC21-0712 | 2021-09-08 | B039015 | HSF-1852 | QQ |   |
| RC21-0712 | 2021-09-08 | B039016 | HSF-1856 | QR |   |
| RC23-0820 | 2023-07-25 | B039017 | HSF-1861 | RR |   |
| RC21-0712 | 2021-09-08 | B039018 | PRS-1794 | QQ |   |
| RC21-0712 | 2021-09-08 | B039019 | PRS-1797 | QR |   |
| RC21-0712 | 2021-09-08 | B039020 | PRS-1800 | QQ |   |
| RC22-0795 | 2022-07-19 | B039021 | PRS-1804 | RR |   |
| RC21-0712 | 2021-09-08 | B039022 | R20-0028 | QR |   |
| RC21-0712 | 2021-09-08 | B039023 | R20-0049 | RR |   |
| RC21-0712 | 2021-09-08 | B039024 | R20-0109 | RR |   |
| RC21-0712 | 2021-09-08 | B039025 | R20-0161 | QR |   |
| RC21-0712 | 2021-09-08 | B039026 | R20-0221 | QR |   |
| RC21-0712 | 2021-09-08 | B039027 | R20-0275 | QR |   |
| RC23-0820 | 2023-07-25 | B039028 | R21-0017 | QR |   |
| RC23-0820 | 2023-07-25 | B039029 | R21-0031 | QR |   |
| RC23-0820 | 2023-07-25 | B039030 | R21-0064 | QR |   |
| RC23-0820 | 2023-07-25 | B039031 | R21-0148 | QR |   |
| RC23-0820 | 2023-07-25 | B039032 | R21-0173 | QR |   |
| RC23-0820 | 2023-07-25 | B039033 | R21-0220 | RR |   |
| RC21-0712 | 2021-09-08 | B039034 | TRF-1814 | RR |   |
| RC21-0712 | 2021-09-08 | B039035 | TRF-1818 | QR |   |
| RC21-0712 | 2021-09-08 | B039036 | TRF-1820 | QQ |   |
| RC25-0811 | 2025-07-22 | B039037 | TRF-1826 | QR |   |
| RC22-0418 | 2022-04-12 | B062235 | R22-0001 | RR |   |
| RC22-0418 | 2022-04-12 | B062236 | R22-0002 | QR |   |
| RC22-0418 | 2022-04-12 | B062237 | R22-0003 | QR |   |
| RC22-0418 | 2022-04-12 | B062238 | R22-0004 | QR |   |
| RC22-0418 | 2022-04-12 | B062239 | R22-0005 | RR |   |
| RC22-0418 | 2022-04-12 | B062240 | R22-0006 | NC | no call |
| RC22-0418 | 2022-04-12 | B062241 | R22-0007 | QR |   |
| RC22-0418 | 2022-04-12 | B062242 | R22-0008 | RR |   |
| RC22-0418 | 2022-04-12 | B062243 | R22-0009 | QR |   |
| RC22-0418 | 2022-04-12 | B062244 | R22-0010 | RR |   |
| RC22-0418 | 2022-04-12 | B062245 | R22-0011 | QR |   |
| RC22-0418 | 2022-04-12 | B062246 | R22-0012 | NC | no call |
| RC22-0418 | 2022-04-12 | B062247 | R22-0013 | QQ |   |
| RC22-0418 | 2022-04-12 | B062248 | R22-0014 | QR |   |
| RC22-0418 | 2022-04-12 | B062249 | R22-0015 | QR |   |
| RC22-0418 | 2022-04-12 | B062250 | R22-0016 | RR |   |
| RC22-0418 | 2022-04-12 | B062251 | R22-0017 | RR |   |
| RC22-0418 | 2022-04-12 | B062252 | R22-0019 | QR |   |
| RC22-0418 | 2022-04-12 | B062253 | R22-0020 | QR |   |
| RC22-0418 | 2022-04-12 | B062254 | R22-0021 | QQ |   |
| RC22-0418 | 2022-04-12 | B062255 | R22-0022 | QQ |   |
| RC22-0418 | 2022-04-12 | B062256 | R22-0023 | RR |   |
| RC22-0418 | 2022-04-12 | B062257 | R22-0024 | RR |   |
| RC22-0418 | 2022-04-12 | B062258 | R22-0025 | RR |   |
| RC22-0418 | 2022-04-12 | B062259 | R22-0026 | QQ |   |
| RC22-0418 | 2022-04-12 | B062260 | R22-0027 | NC | no call, low DNA yield |
| RC22-0418 | 2022-04-12 | B062261 | R22-0028 | QQ |   |
| RC22-0418 | 2022-04-12 | B062262 | R22-0029 | QQ |   |
| RC22-0418 | 2022-04-12 | B062263 | R22-0030 | QQ |   |
| RC22-0418 | 2022-04-12 | B062264 | R22-0031 | QR |   |
| RC22-0418 | 2022-04-12 | B062265 | R22-0033 | QR |   |
| RC22-0418 | 2022-04-12 | B062266 | R22-0034 | QR |   |
| RC22-0418 | 2022-04-12 | B062267 | R22-0035 | RR |   |

… (1,176 more rows in the original file)

## lamb\_records\_2022-2026.csv

[Open the file](inputs/lamb_records_2022-2026.csv) · CSV table, 163 KB

| lamb\_id | crop | birth\_date | sex | sire | dam | rear\_dam | dam\_age | birth\_type | rear\_type | birth\_wt | wean\_date | wean\_grp | wean\_wt | scan\_date | scan\_grp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R22-0001 | 2022 | 2022-01-02 | E | R21-0031 | HSF-1790 | HSF-1790 | 5 | 2 | 2 | 9.6 | 2022-03-04 | 22-A-E | 43.5 | 2022-05-05 | 22-A-E |
| R22-0002 | 2022 | 2022-01-02 | E | R21-0031 | HSF-1790 | HSF-1790 | 5 | 2 | 2 | 10.2 | 2022-03-04 | 22-A-E | 51.5 | 2022-05-05 | 22-A-E |
| R22-0003 | 2022 | 2022-01-02 | R | PRS-1797 | TRF-1758 | TRF-1758 | 5 | 1 | 1 | 13.8 | 2022-03-04 | 22-A-R | 66.0 | 2022-05-05 | 22-A-R1 |
| R22-0004 | 2022 | 2022-01-02 | E | R21-0148 | R20-0008 | R20-0008 | 2 | 2 | 2 | 13.3 | 2022-03-04 | 22-A-E | 53.0 | 2022-05-05 | 22-A-E |
| R22-0005 | 2022 | 2022-01-02 | E | R21-0148 | R20-0008 | R20-0008 | 2 | 2 | 2 | 11.7 | 2022-03-04 | 22-A-E | 62.5 | 2022-05-05 | 22-A-E |
| R22-0006 | 2022 | 2022-01-03 | E | HSF-1856 | PRS-1701 | PRS-1701 | 6 | 2 | 2 | 11.8 | 2022-03-04 | 22-A-E | 39.0 | 2022-05-05 | 22-A-E |
| R22-0007 | 2022 | 2022-01-03 | E | HSF-1856 | PRS-1701 | PRS-1701 | 6 | 2 | 2 | 11.7 | 2022-03-04 | 22-A-E | 52.0 | 2022-05-05 | 22-A-E |
| R22-0008 | 2022 | 2022-01-03 | E | R21-0031 | TRF-1727 | TRF-1727 | 6 | 3 | 3 | 8.6 | 2022-03-04 | 22-A-E | 48.5 | 2022-05-05 | 22-A-E |
| R22-0009 | 2022 | 2022-01-03 | R | R21-0031 | TRF-1727 | TRF-1727 | 6 | 3 | 3 | 10.6 | 2022-03-04 | 22-A-R | 54.5 | 2022-05-05 | 22-A-R1 |
| R22-0010 | 2022 | 2022-01-03 | R | R21-0031 | TRF-1727 | TRF-1727 | 6 | 3 | 3 | 10.9 | 2022-03-04 | 22-A-R | 60.5 | 2022-05-05 | 22-A-R1 |
| R22-0011 | 2022 | 2022-01-03 | E | R21-0017 | TRF-1809 | TRF-1809 | 4 | 2 | 2 | 12.2 | 2022-03-04 | 22-A-E | 60.5 | 2022-05-05 | 22-A-E |
| R22-0012 | 2022 | 2022-01-03 | R | R21-0017 | TRF-1809 | TRF-1809 | 4 | 2 | 2 | 12.1 | 2022-03-04 | 22-A-R | 75.0 | 2022-05-05 | 22-A-R2 |
| R22-0013 | 2022 | 2022-01-03 | E | R21-0031 | PRS-1710 | PRS-1710 | 6 | 3 | 3 | 9.8 | 2022-03-04 | 22-A-E | 64.0 | 2022-05-05 | 22-A-E |
| R22-0014 | 2022 | 2022-01-03 | R | R21-0031 | PRS-1710 | PRS-1710 | 6 | 3 | 3 | 10.1 | 2022-03-04 | 22-A-R | 58.5 | 2022-05-05 | 22-A-R2 |
| R22-0015 | 2022 | 2022-01-03 | R | R21-0031 | PRS-1710 | PRS-1710 | 6 | 3 | 3 | 10.2 | 2022-03-04 | 22-A-R | 66.0 | 2022-05-05 | 22-A-R1 |
| R22-0016 | 2022 | 2022-01-04 | E | PRS-1797 | PRS-1738 | PRS-1738 | 5 | 3 | 2 | 10.5 | 2022-03-04 | 22-A-E | 49.0 | 2022-05-05 | 22-A-E |
| R22-0017 | 2022 | 2022-01-04 | R | PRS-1797 | PRS-1738 | PRS-1738 | 5 | 3 | 2 | 8.8 | 2022-03-04 | 22-A-R | 47.5 | 2022-05-05 | 22-A-R1 |
| R22-0018 | 2022 | 2022-01-04 | R | PRS-1797 | PRS-1738 | PRS-1738 | 5 | 3 |   | 9.3 |   |   |   |   |   |
| R22-0019 | 2022 | 2022-01-04 | R | HSF-1856 | TRF-1703 | TRF-1703 | 6 | 2 | 2 | 12.7 | 2022-03-04 | 22-A-R | 61.5 | 2022-05-05 | 22-A-R2 |
| R22-0020 | 2022 | 2022-01-04 | E | HSF-1856 | TRF-1703 | TRF-1703 | 6 | 2 | 2 | 11.8 | 2022-03-04 | 22-A-E | 52.0 | 2022-05-05 | 22-A-E |
| R22-0021 | 2022 | 2022-01-04 | R | R21-0031 | TRF-1780 | TRF-1780 | 5 | 2 | 2 | 11.6 | 2022-03-04 | 22-A-R | 54.5 | 2022-05-05 | 22-A-R1 |
| R22-0022 | 2022 | 2022-01-04 | E | R21-0031 | TRF-1780 | TRF-1780 | 5 | 2 | 2 | 10.6 | 2022-03-04 | 22-A-E | 71.5 | 2022-05-05 | 22-A-E |
| R22-0023 | 2022 | 2022-01-04 | R | R21-0220 | R20-0187 | R20-0187 | 2 | 2 | 2 | 12.2 | 2022-03-04 | 22-A-R | 57.5 | 2022-05-05 | 22-A-R2 |
| R22-0024 | 2022 | 2022-01-04 | R | R21-0220 | R20-0187 | R20-0187 | 2 | 2 | 2 | 10.8 | 2022-03-04 | 22-A-R | 48.5 | 2022-05-05 | 22-A-R1 |
| R22-0025 | 2022 | 2022-01-04 | E | R21-0173 | HSF-1738 | HSF-1738 | 6 | 2 | 2 | 10.3 | 2022-03-04 | 22-A-E | 60.5 | 2022-05-05 | 22-A-E |
| R22-0026 | 2022 | 2022-01-04 | R | R21-0173 | HSF-1738 | HSF-1738 | 6 | 2 | 2 | 12.5 | 2022-03-04 | 22-A-R | 67.0 | 2022-05-05 | 22-A-R2 |
| R22-0027 | 2022 | 2022-01-04 | R | R20-0275 | TRF-1773 | TRF-1773 | 5 | 1 | 1 | 12.7 | 2022-03-04 | 22-A-R | 73.0 | 2022-05-05 | 22-A-R2 |
| R22-0028 | 2022 | 2022-01-05 | R | R21-0017 | CVS-1799 | CVS-1799 | 4 | 2 | 2 | 12.3 | 2022-03-04 | 22-A-R | 69.5 | 2022-05-05 | 22-A-R1 |
| R22-0029 | 2022 | 2022-01-05 | R | R21-0017 | CVS-1799 | CVS-1799 | 4 | 2 | 2 | 10.8 | 2022-03-04 | 22-A-R | 58.5 | 2022-05-05 | 22-A-R2 |
| R22-0030 | 2022 | 2022-01-05 | E | PRS-1797 | HSF-1783 | HSF-1783 | 5 | 1 | 1 | 12.6 | 2022-03-04 | 22-A-E | 55.0 | 2022-05-05 | 22-A-E |
| R22-0031 | 2022 | 2022-01-05 | E | R20-0049 | CVS-1768 | CVS-1768 | 5 | 2 | 1 | 11.8 | 2022-03-04 | 22-A-E | 59.5 | 2022-05-05 | 22-A-E |
| R22-0032 | 2022 | 2022-01-05 | E | R20-0049 | CVS-1768 | CVS-1768 | 5 | 2 |   | 12.5 |   |   |   |   |   |
| R22-0033 | 2022 | 2022-01-05 | E | PRS-1797 | PRS-1759 | PRS-1759 | 5 | 1 | 1 | 11.8 | 2022-03-04 | 22-A-E | 64.0 | 2022-05-05 | 22-A-E |
| R22-0034 | 2022 | 2022-01-05 | R | R20-0049 | TRF-1804 | TRF-1804 | 4 | 2 | 2 | 12.0 | 2022-03-04 | 22-A-R | 69.0 | 2022-05-05 | 22-A-R1 |
| R22-0035 | 2022 | 2022-01-05 | E | R20-0049 | TRF-1804 | TRF-1804 | 4 | 2 | 2 | 10.7 | 2022-03-04 | 22-A-E | 56.5 | 2022-05-05 | 22-A-E |
| R22-0036 | 2022 | 2022-01-06 | E | R21-0148 | CVS-1757 | CVS-1757 | 5 | 2 | 1 | 13.2 | 2022-03-04 | 22-A-E | 63.0 | 2022-05-05 | 22-A-E |
| R22-0037 | 2022 | 2022-01-06 | E | R21-0148 | CVS-1757 | CVS-1757 | 5 | 2 |   | 10.5 |   |   |   |   |   |
| R22-0038 | 2022 | 2022-01-06 | R | R20-0049 | R20-0013 | R20-0013 | 2 | 2 |   | 11.7 |   |   |   |   |   |
| R22-0039 | 2022 | 2022-01-06 | E | R20-0049 | R20-0013 | R20-0013 | 2 | 2 | 1 | 10.0 | 2022-03-04 | 22-A-E | 50.0 | 2022-05-05 | 22-A-E |
| R22-0040 | 2022 | 2022-01-06 | R | TRF-1820 | HSF-1764 | HSF-1764 | 5 | 2 | 2 | 11.7 | 2022-03-04 | 22-A-R | 59.5 |   |   |
| R22-0041 | 2022 | 2022-01-06 | E | TRF-1820 | HSF-1764 | HSF-1764 | 5 | 2 | 2 | 13.5 | 2022-03-04 | 22-A-E | 46.5 | 2022-05-05 | 22-A-E |
| R22-0042 | 2022 | 2022-01-06 | R | R21-0173 | PRS-1783 | PRS-1783 | 4 | 1 | 1 | 14.5 | 2022-03-04 | 22-A-R | 71.5 | 2022-05-05 | 22-A-R1 |
| R22-0043 | 2022 | 2022-01-06 | E | PRS-1804 | PRS-1790 | PRS-1790 | 4 | 2 |   | 11.0 |   |   |   |   |   |
| R22-0044 | 2022 | 2022-01-06 | R | PRS-1804 | PRS-1790 | PRS-1790 | 4 | 2 | 1 | 12.6 | 2022-03-04 | 22-A-R | 61.0 | 2022-05-05 | 22-A-R2 |
| R22-0045 | 2022 | 2022-01-06 | E | R21-0017 | CVS-1737 | CVS-1737 | 6 | 2 | 2 | 10.8 | 2022-03-04 | 22-A-E | 52.5 | 2022-05-05 | 22-A-E |
| R22-0046 | 2022 | 2022-01-06 | R | R21-0017 | CVS-1737 | CVS-1737 | 6 | 2 | 2 | 11.8 | 2022-03-04 | 22-A-R | 65.5 | 2022-05-05 | 22-A-R1 |
| R22-0047 | 2022 | 2022-01-06 | E | R21-0064 | CVS-1743 | CVS-1743 | 6 | 1 | 1 | 11.8 | 2022-03-04 | 22-A-E | 56.0 | 2022-05-05 | 22-A-E |
| R22-0048 | 2022 | 2022-01-06 | E | PRS-1797 | TRF-1764 | TRF-1764 | 5 | 2 | 2 | 10.6 | 2022-03-04 | 22-A-E | 44.5 | 2022-05-05 | 22-A-E |
| R22-0049 | 2022 | 2022-01-06 | R | PRS-1797 | TRF-1764 | TRF-1764 | 5 | 2 | 2 | 9.1 | 2022-03-04 | 22-A-R | 34.0 | 2022-05-05 | 22-A-R2 |
| R22-0050 | 2022 | 2022-01-06 | E | R20-0049 | HSF-1835 | HSF-1835 | 4 | 1 | 1 | 13.1 | 2022-03-04 | 22-A-E | 70.5 | 2022-05-05 | 22-A-E |
| R22-0051 | 2022 | 2022-01-06 | E | R21-0017 | R20-0091 | R20-0091 | 2 | 1 | 1 | 11.9 | 2022-03-04 | 22-A-E | 56.5 | 2022-05-05 | 22-A-E |
| R22-0052 | 2022 | 2022-01-06 | E | TRF-1820 | HSF-1710 | HSF-1710 | 6 | 2 | 2 | 10.7 | 2022-03-04 | 22-A-E | 58.5 | 2022-05-05 | 22-A-E |
| R22-0053 | 2022 | 2022-01-06 | R | TRF-1820 | HSF-1710 | HSF-1710 | 6 | 2 | 2 | 13.1 | 2022-03-04 | 22-A-R | 63.0 | 2022-05-05 | 22-A-R2 |
| R22-0054 | 2022 | 2022-01-06 | E | R21-0031 | CVS-1811 | CVS-1811 | 4 | 1 | 1 | 11.0 | 2022-03-04 | 22-A-E | 59.5 | 2022-05-05 | 22-A-E |
| R22-0055 | 2022 | 2022-01-06 | E | R21-0148 | HSF-1798 | HSF-1798 | 4 | 1 | 1 | 13.3 | 2022-03-04 | 22-A-E | 62.5 | 2022-05-05 | 22-A-E |
| R22-0056 | 2022 | 2022-01-06 | E | HSF-1856 | HSF-1781 | HSF-1781 | 5 | 2 | 2 | 10.7 | 2022-03-04 | 22-A-E | 54.0 | 2022-05-05 | 22-A-E |
| R22-0057 | 2022 | 2022-01-06 | E | HSF-1856 | HSF-1781 | HSF-1781 | 5 | 2 | 2 | 8.8 | 2022-03-04 | 22-A-E | 46.5 | 2022-05-05 | 22-A-E |
| R22-0058 | 2022 | 2022-01-06 | E | TRF-1820 | PRS-1764 | PRS-1764 | 4 | 2 | 2 | 12.8 | 2022-03-04 | 22-A-E | 58.0 | 2022-05-05 | 22-A-E |
| R22-0059 | 2022 | 2022-01-06 | R | TRF-1820 | PRS-1764 | PRS-1764 | 4 | 2 | 2 | 12.0 | 2022-03-04 | 22-A-R | 49.5 | 2022-05-05 | 22-A-R1 |

… (1,268 more rows and more columns in the original file)

## pedigree\_nucleus.csv

[Open the file](inputs/pedigree_nucleus.csv) · CSV table, 62 KB

| animal\_id | birth\_year | sex | sire\_id | dam\_id | source |
|---|---|---|---|---|---|
| CVS-1641 | 2013 | M | 0 | 0 | Cass Valley Suffolks |
| HSF-1697 | 2013 | M | 0 | 0 | Hartwick Stock Farm |
| PRS-1286 | 2013 | M | 0 | 0 | Pigeon River Suffolks |
| PRS-1549 | 2013 | M | 0 | 0 | Pigeon River Suffolks |
| TRF-1450 | 2013 | M | 0 | 0 | Tuscola Ridge Farm |
| CVS-1671 | 2014 | M | 0 | 0 | Cass Valley Suffolks |
| HSF-1494 | 2014 | M | 0 | 0 | Hartwick Stock Farm |
| PRS-1302 | 2014 | M | 0 | 0 | Pigeon River Suffolks |
| PRS-1507 | 2014 | M | 0 | 0 | Pigeon River Suffolks |
| TRF-1400 | 2014 | M | 0 | 0 | Tuscola Ridge Farm |
| CVS-1321 | 2015 | M | 0 | 0 | Cass Valley Suffolks |
| CVS-1532 | 2015 | M | 0 | 0 | Cass Valley Suffolks |
| CVS-1613 | 2015 | M | 0 | 0 | Cass Valley Suffolks |
| CVS-1630 | 2015 | M | 0 | 0 | Cass Valley Suffolks |
| HSF-1390 | 2015 | M | 0 | 0 | Hartwick Stock Farm |
| HSF-1432 | 2015 | M | 0 | 0 | Hartwick Stock Farm |
| HSF-1490 | 2015 | M | 0 | 0 | Hartwick Stock Farm |
| HSF-1633 | 2015 | M | 0 | 0 | Hartwick Stock Farm |
| PRS-1216 | 2015 | M | 0 | 0 | Pigeon River Suffolks |
| PRS-1342 | 2015 | M | 0 | 0 | Pigeon River Suffolks |
| TRF-1316 | 2015 | M | 0 | 0 | Tuscola Ridge Farm |
| TRF-1491 | 2015 | M | 0 | 0 | Tuscola Ridge Farm |
| TRF-1498 | 2015 | M | 0 | 0 | Tuscola Ridge Farm |
| TRF-1641 | 2015 | M | 0 | 0 | Tuscola Ridge Farm |
| CVS-1701 | 2016 | F | CVS-1641 | 0 | Cass Valley Suffolks |
| CVS-1705 | 2016 | F | CVS-1532 | 0 | Cass Valley Suffolks |
| CVS-1709 | 2016 | F | 0 | 0 | Cass Valley Suffolks |
| CVS-1714 | 2016 | F | CVS-1630 | 0 | Cass Valley Suffolks |
| CVS-1716 | 2016 | F | CVS-1630 | 0 | Cass Valley Suffolks |
| CVS-1721 | 2016 | F | CVS-1321 | 0 | Cass Valley Suffolks |
| CVS-1730 | 2016 | F | CVS-1613 | 0 | Cass Valley Suffolks |
| CVS-1735 | 2016 | F | CVS-1532 | 0 | Cass Valley Suffolks |
| CVS-1737 | 2016 | F | CVS-1630 | 0 | Cass Valley Suffolks |
| CVS-1743 | 2016 | F | CVS-1613 | 0 | Cass Valley Suffolks |
| CVS-1748 | 2016 | F | 0 | 0 | Cass Valley Suffolks |
| HSF-1701 | 2016 | F | HSF-1390 | 0 | Hartwick Stock Farm |
| HSF-1705 | 2016 | F | HSF-1633 | 0 | Hartwick Stock Farm |
| HSF-1710 | 2016 | F | HSF-1633 | 0 | Hartwick Stock Farm |
| HSF-1715 | 2016 | F | HSF-1494 | 0 | Hartwick Stock Farm |
| HSF-1719 | 2016 | F | HSF-1633 | 0 | Hartwick Stock Farm |
| HSF-1724 | 2016 | F | HSF-1390 | 0 | Hartwick Stock Farm |
| HSF-1726 | 2016 | F | HSF-1432 | 0 | Hartwick Stock Farm |
| HSF-1728 | 2016 | F | HSF-1390 | 0 | Hartwick Stock Farm |
| HSF-1729 | 2016 | F | 0 | 0 | Hartwick Stock Farm |
| HSF-1733 | 2016 | F | HSF-1390 | 0 | Hartwick Stock Farm |
| HSF-1737 | 2016 | F | 0 | 0 | Hartwick Stock Farm |
| HSF-1738 | 2016 | F | HSF-1390 | 0 | Hartwick Stock Farm |
| HSF-1739 | 2016 | F | HSF-1390 | 0 | Hartwick Stock Farm |
| HSF-1743 | 2016 | F | HSF-1697 | 0 | Hartwick Stock Farm |
| HSF-1749 | 2016 | F | HSF-1390 | 0 | Hartwick Stock Farm |
| PRS-1701 | 2016 | F | PRS-1302 | 0 | Pigeon River Suffolks |
| PRS-1702 | 2016 | F | PRS-1302 | 0 | Pigeon River Suffolks |
| PRS-1710 | 2016 | F | PRS-1286 | 0 | Pigeon River Suffolks |
| PRS-1713 | 2016 | F | PRS-1342 | 0 | Pigeon River Suffolks |
| PRS-1716 | 2016 | F | PRS-1342 | 0 | Pigeon River Suffolks |
| PRS-1717 | 2016 | F | PRS-1549 | 0 | Pigeon River Suffolks |
| PRS-1721 | 2016 | F | 0 | 0 | Pigeon River Suffolks |
| PRS-1723 | 2016 | F | PRS-1216 | 0 | Pigeon River Suffolks |
| PRS-1726 | 2016 | F | 0 | 0 | Pigeon River Suffolks |

… (1,545 more rows in the original file)
