# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SP-07\_rev4\_Statistical\_Evaluation.pdf

[Open the file](inputs/SP-07_rev4_Statistical_Evaluation.pdf) · PDF, 122 KB

```
--- page 1 of 3 ---
Paint River Interlaboratory Services, LLC   |   Crystal Falls, Michigan
SP-07 rev. 4
SP-07  Statistical Evaluation of Round Results
Scheme
Prepared by
Approved by
Effective
WF – Densified Wood Fuel
S. Weber
D. Schultz, Technical Manager
2025-09-02
1  Scope
This procedure covers the statistics for every round of the WF scheme, from the portal export to the 
scores that go out to participants. It follows ISO 13528 for consensus assigned values from participant 
results. All methods for a measurand are evaluated together. Full precision is carried throughout; values 
are rounded only when they are written out (section 10).
2  Scheme table
WF_scheme_table.csv has one row per measurand. It fixes the reporting unit, the number of decimals, 
the constants σa and σb for the standard deviation for proficiency assessment (section 6), the constants ra 
and rb for the repeatability limit (section 4), and whether the measurand is checked for homogeneity (Y/N). 
Measurands are added, dropped or changed in this table and nowhere else. Output always lists 
measurands in scheme table order and labs in ascending order of lab code.
3  Which entries count
The portal export holds every entry a lab has sent, with the time it was submitted. Lines starting with # are 
the file header and give the closing time. Times are Central.

An entry with both replicates blank is “not reported” and is ignored. It is not an exception.

An entry submitted after the closing time is not used (code L). An earlier entry received on time still 
stands.

If a lab has more than one on-time entry for the same measurand, the last one submitted is used and 
the others are dropped (code P).
What is left are the accepted entries, at most one per lab and measurand. N is the number of accepted 
entries for a measurand, including those below detection.
4  From entry to lab result
Results are taken as reported. We do not correct what looks like a wrong unit or a slipped decimal point; 
that is the participant’s result. Thousands commas are removed.
Either replicate given as “<” a value, “ND” or “BDL” makes the whole entry below detection (code B). It is 
counted in N, is not used for the assigned value and is not scored.
Replicates in another unit are converted to the scheme unit first (code U):
Reported in
Scheme unit
Multiply by
MJ/kg
J/g
1000
Btu/lb
J/g
2.326
cal/g
J/g
4.1868
%
mg/kg
10 000
ppm
mg/kg
1 (same unit, no code)
lb/ft3
kg/m3
16.01846
The lab result xi is the mean of the two replicates. If only one replicate was given, that value is the result 
(code 1). With two replicates, the difference is checked against the repeatability limit
|xi1 − xi2|  ≤  r,   where  r = ra + rb · xi
(1)
Controlled document. Effective 2025-09-02.   Page 1 of 3

--- page 2 of 3 ---
Paint River Interlaboratory Services, LLC   |   Crystal Falls, Michigan
SP-07 rev. 4
A larger difference is noted (code R). The note is for information; the result is used and scored like any 
other.
5  Assigned value
5.1  Blunders. Take the median of all lab results for the measurand. A result more than 50 % of the 
median away from it is left out of the assigned value (code X) but is still scored. This is done once. p is 
the number of results that remain.
5.2  Fewer than 8 results. If p < 8 the assigned value is the median of the p results and is indicative only. 
s*, u(xpt) and σpt are left blank, the score type is “None (indicative)”, homogeneity is “Not evaluated” if it 
was checked, and all labs are “NS” (not scored).
5.3  Algorithm A. Otherwise the assigned value xpt and robust standard deviation s* come from Algorithm 
A. Starting values:
x* = median(xi);    s* = 1.483 × median |xi − x*|
(2)
If this s* is zero, start from the ordinary standard deviation. Then repeat:
δ = 1.5 s*;    xi* = x* − δ if xi < x* − δ;   x* + δ if xi > x* + δ;   otherwise xi
(3)
new x* = Σ xi* / p;    new s* = 1.134 × √[ Σ (xi* − new x*)2 / (p − 1) ]
(4)
Each pass starts again from the original xi. Stop when neither x* nor s* changes by more than one part in 
a million. Then xpt = x*.
5.4  Standard uncertainty of the assigned value.
u(xpt) = 1.25 × s* / √p
(5)
6  Standard deviation for proficiency assessment
σpt = σa + σb · xpt
(6)
7  Homogeneity
Before shipping, g bags are drawn at random and measured in duplicate for the measurands marked Y in 
the scheme table. The check is completed when σpt is known. With bag means mt and duplicate 
differences wt = at − bt:
sw = √[ Σ wt
2 / (2g) ];    sx = standard deviation of the mt  (divisor g − 1)
(7)
ss = √[ max(0,  sx
2 − sw
2 / 2) ]
(8)

Pass if ss ≤ 0.3 σpt.

If not, Pass (expanded) if ss ≤ √[ F1 (0.3 σpt)2 + F2 sw
2 ], the expanded limit.

If not, Fail. The round still goes ahead, with ss carried into the score (section 8).
The expanded limit is shown in the output whether or not it was needed. Factors:
g
7
8
9
10
11
12
13
14
15
16
17
18
19
20
F1
2.10
2.01
1.94
1.88
1.83
1.79
1.75
1.72
1.69
1.67
1.64
1.62
1.60
1.59
F2
1.43
1.25
1.11
1.01
0.93
0.86
0.80
0.75
0.71
0.68
0.64
0.62
0.59
0.57
Measurands marked N are “Not tested”.
8  Scores
score = (xi − xpt) / √[ σpt
2 + (u2(xpt)) + (ss
2) ]
(9)
Controlled document. Effective 2025-09-02.   Page 2 of 3

--- page 3 of 3 ---
Paint River Interlaboratory Services, LLC   |   Crystal Falls, Michigan
SP-07 rev. 4
The terms in round brackets are left out unless needed:

u2(xpt) is included only if u(xpt) > 0.3 σpt.

ss
2 is included only if homogeneity is “Fail”.
With neither term the score is a z score (type z). With either or both it is a z′ score (type z'). The score is 
rounded to two decimals and the rounded score is evaluated:
Rounded score
Evaluation
|score| ≤ 2.00
S   satisfactory
2.00 < |score| < 3.00
W   warning signal
|score| ≥ 3.00
A   action signal
no score
NS   not scored (below detection, or p < 8)
9  Codes and the exceptions list
Each time one of these codes applies, the entry is listed on the Exceptions sheet with what the lab 
reported and what was done. An entry with two codes is listed twice. Codes for an entry that was scored 
or marked NS are also shown in the Notes column of the Scores sheet; L and P entries appear on the 
Exceptions sheet only.
Code
Meaning
L
Received after the round closed
P
Replaced by a later on-time entry
B
Below detection
U
Converted to the scheme unit
1
Single determination
R
Duplicates differ by more than the repeatability limit
X
Left out of the assigned value as a blunder
10  Rounding for output
D is the number of decimals for the measurand in the scheme table.
Quantity
Decimals
Lab results, assigned value
D + 1
s*, u(xpt), σpt and everything on the Homogeneity sheet
D + 2
Scores
2
Revision history
Rev.
Date
By
Change
1
2021-03-15
S. Weber
First issue
2
2022-10-03
S. Weber
Unit conversions added for US participants
3
2024-05-20
L. Armstrong
z′ score where uncertainty of the assigned value is not negligible
4
2025-09-02
S. Weber
Expanded homogeneity criterion; minimum of 8 results for scoring
Controlled document. Effective 2025-09-02.   Page 3 of 3
```

## WF-25-4\_homogeneity.csv

[Open the file](inputs/WF-25-4_homogeneity.csv) · CSV table, 2 KB

| # Paint River Interlaboratory Services | LLC - homogeneity check |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Round: WF-25-4 |   |   |   |   |   |   |
| # Bags drawn: 10 of 60 |   |   |   |   |   |   |
| # Analyst: D. Larson |   |   |   |   |   |   |
| round | bag | measurand | rep\_a | rep\_b | unit | analyzed |
| WF-25-4 | 02 | MOIST | 5.85 | 5.81 | % | 2025-10-02 |
| WF-25-4 | 05 | MOIST | 5.80 | 5.85 | % | 2025-10-02 |
| WF-25-4 | 06 | MOIST | 5.87 | 5.86 | % | 2025-10-02 |
| WF-25-4 | 07 | MOIST | 5.94 | 5.81 | % | 2025-10-02 |
| WF-25-4 | 10 | MOIST | 5.77 | 5.87 | % | 2025-10-02 |
| WF-25-4 | 16 | MOIST | 5.81 | 5.81 | % | 2025-10-02 |
| WF-25-4 | 20 | MOIST | 5.80 | 5.94 | % | 2025-10-02 |
| WF-25-4 | 26 | MOIST | 5.83 | 5.81 | % | 2025-10-02 |
| WF-25-4 | 31 | MOIST | 5.91 | 5.95 | % | 2025-10-02 |
| WF-25-4 | 47 | MOIST | 5.92 | 5.83 | % | 2025-10-02 |
| WF-25-4 | 02 | ASH | 0.73 | 0.68 | % | 2025-10-02 |
| WF-25-4 | 05 | ASH | 0.71 | 0.69 | % | 2025-10-02 |
| WF-25-4 | 06 | ASH | 0.71 | 0.69 | % | 2025-10-02 |
| WF-25-4 | 07 | ASH | 0.70 | 0.73 | % | 2025-10-02 |
| WF-25-4 | 10 | ASH | 0.71 | 0.71 | % | 2025-10-02 |
| WF-25-4 | 16 | ASH | 0.69 | 0.70 | % | 2025-10-02 |
| WF-25-4 | 20 | ASH | 0.73 | 0.70 | % | 2025-10-02 |
| WF-25-4 | 26 | ASH | 0.72 | 0.74 | % | 2025-10-02 |
| WF-25-4 | 31 | ASH | 0.72 | 0.71 | % | 2025-10-02 |
| WF-25-4 | 47 | ASH | 0.68 | 0.69 | % | 2025-10-02 |
| WF-25-4 | 02 | GCV | 20199 | 20200 | J/g | 2025-10-02 |
| WF-25-4 | 05 | GCV | 20195 | 20197 | J/g | 2025-10-02 |
| WF-25-4 | 06 | GCV | 20202 | 20178 | J/g | 2025-10-02 |
| WF-25-4 | 07 | GCV | 20172 | 20135 | J/g | 2025-10-02 |
| WF-25-4 | 10 | GCV | 20196 | 20214 | J/g | 2025-10-02 |
| WF-25-4 | 16 | GCV | 20172 | 20260 | J/g | 2025-10-02 |
| WF-25-4 | 20 | GCV | 20164 | 20228 | J/g | 2025-10-02 |
| WF-25-4 | 26 | GCV | 20194 | 20163 | J/g | 2025-10-02 |
| WF-25-4 | 31 | GCV | 20223 | 20213 | J/g | 2025-10-02 |
| WF-25-4 | 47 | GCV | 20223 | 20193 | J/g | 2025-10-02 |
| WF-25-4 | 02 | S | 96 | 99 | mg/kg | 2025-10-02 |
| WF-25-4 | 05 | S | 105 | 108 | mg/kg | 2025-10-02 |
| WF-25-4 | 06 | S | 117 | 111 | mg/kg | 2025-10-02 |
| WF-25-4 | 07 | S | 97 | 97 | mg/kg | 2025-10-02 |
| WF-25-4 | 10 | S | 104 | 100 | mg/kg | 2025-10-02 |
| WF-25-4 | 16 | S | 94 | 96 | mg/kg | 2025-10-02 |
| WF-25-4 | 20 | S | 98 | 93 | mg/kg | 2025-10-02 |
| WF-25-4 | 26 | S | 84 | 96 | mg/kg | 2025-10-02 |
| WF-25-4 | 31 | S | 88 | 87 | mg/kg | 2025-10-02 |
| WF-25-4 | 47 | S | 93 | 96 | mg/kg | 2025-10-02 |

## WF-25-4\_issued\_results.xlsx

[Open the file](inputs/WF-25-4_issued_results.xlsx) · Excel workbook, 16 KB

**Sheet: Summary**

| Paint River Interlaboratory Services, LLC |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Summary of results - Round WF-25-4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Material: Softwood pellets, 6 mm, red pine     Issued 2025-11-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measurand | Description | Unit | N | p | Assigned value | s\* | u(xpt) | σpt | Score type | Homogeneity | S | W | A |
| MOIST | Total moisture, as received | % | 24 | 24 | 5.901 | 0.1716 | 0.0438 | 0.2 | z | Pass | 20 | 3 | 1 |
| ASH | Ash at 550 C, dry basis | % | 23 | 23 | 0.722 | 0.0545 | 0.0142 | 0.0561 | z | Pass | 22 | 0 | 1 |
| VM | Volatile matter, dry basis | % | 12 | 12 | 82.7 | 0.577 | 0.208 | 0.6 | z' | Not tested | 12 | 0 | 0 |
| GCV | Gross calorific value, dry basis | J/g | 20 | 20 | 20197.5 | 76.29 | 21.32 | 90 | z | Pass | 19 | 1 | 0 |
| N | Nitrogen, dry basis | % | 11 | 11 | 0.1202 | 0.0144 | 0.0054 | 0.016 | z' | Not tested | 11 | 0 | 0 |
| S | Sulfur, dry basis | mg/kg | 15 | 14 | 97.8 | 14.87 | 4.97 | 14.67 | z' | Fail | 14 | 0 | 0 |
| CL | Chlorine, dry basis | mg/kg | 13 | 10 | 69.6 | 8.87 | 3.51 | 13.93 | z | Not tested | 10 | 0 | 1 |
| BULK | Bulk density, as received | kg/m3 | 17 | 17 | 680 | 4.93 | 1.5 | 7 | z | Not tested | 15 | 1 | 1 |
| DUR | Mechanical durability, as received | % | 16 | 16 | 98.22 | 0.296 | 0.092 | 0.35 | z | Not tested | 15 | 1 | 0 |

**Sheet: Scores**

| Paint River Interlaboratory Services, LLC |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Participant scores - Round WF-25-4 |   |   |   |   |   |   |   |
| Material: Softwood pellets, 6 mm, red pine     Issued 2025-11-21 |   |   |   |   |   |   |   |
| Lab | Measurand | Unit | Result | Assigned value | Score | Evaluation | Notes |
| 141 | MOIST | % | 5.82 | 5.901 | -0.41 | S |   |
| 165 | MOIST | % | 6.04 | 5.901 | 0.69 | S |   |
| 227 | MOIST | % | 5.83 | 5.901 | -0.36 | S |   |
| 272 | MOIST | % | 5.805 | 5.901 | -0.48 | S |   |
| 364 | MOIST | % | 5.795 | 5.901 | -0.53 | S |   |
| 367 | MOIST | % | 5.455 | 5.901 | -2.23 | W |   |
| 373 | MOIST | % | 5.845 | 5.901 | -0.28 | S |   |
| 479 | MOIST | % | 5.915 | 5.901 | 0.07 | S |   |
| 492 | MOIST | % | 5.915 | 5.901 | 0.07 | S |   |
| 501 | MOIST | % | 5.885 | 5.901 | -0.08 | S |   |
| 588 | MOIST | % | 5.88 | 5.901 | -0.11 | S | 1 |
| 592 | MOIST | % | 6.07 | 5.901 | 0.84 | S |   |
| 654 | MOIST | % | 6.075 | 5.901 | 0.87 | S |   |
| 668 | MOIST | % | 5.825 | 5.901 | -0.38 | S |   |
| 749 | MOIST | % | 6.665 | 5.901 | 3.82 | A |   |
| 776 | MOIST | % | 5.795 | 5.901 | -0.53 | S |   |
| 779 | MOIST | % | 5.48 | 5.901 | -2.11 | W |   |
| 819 | MOIST | % | 6.14 | 5.901 | 1.19 | S |   |
| 869 | MOIST | % | 5.77 | 5.901 | -0.66 | S |   |
| 871 | MOIST | % | 6.46 | 5.901 | 2.79 | W |   |
| 906 | MOIST | % | 5.8 | 5.901 | -0.51 | S |   |
| 926 | MOIST | % | 6.035 | 5.901 | 0.67 | S |   |
| 972 | MOIST | % | 5.775 | 5.901 | -0.63 | S |   |
| 973 | MOIST | % | 6.01 | 5.901 | 0.54 | S |   |
| 141 | ASH | % | 0.76 | 0.722 | 0.67 | S |   |
| 165 | ASH | % | 0.68 | 0.722 | -0.75 | S |   |
| 227 | ASH | % | 0.67 | 0.722 | -0.93 | S |   |
| 272 | ASH | % | 0.745 | 0.722 | 0.4 | S |   |
| 364 | ASH | % | 0.735 | 0.722 | 0.23 | S |   |
| 367 | ASH | % | 0.64 | 0.722 | -1.47 | S |   |
| 373 | ASH | % | 0.9 | 0.722 | 3.17 | A |   |
| 479 | ASH | % | 0.805 | 0.722 | 1.47 | S |   |
| 492 | ASH | % | 0.65 | 0.722 | -1.29 | S |   |
| 501 | ASH | % | 0.695 | 0.722 | -0.49 | S |   |
| 588 | ASH | % | 0.725 | 0.722 | 0.05 | S |   |
| 592 | ASH | % | 0.795 | 0.722 | 1.29 | S |   |
| 654 | ASH | % | 0.675 | 0.722 | -0.84 | S |   |
| 668 | ASH | % | 0.715 | 0.722 | -0.13 | S |   |
| 749 | ASH | % | 0.775 | 0.722 | 0.94 | S |   |
| 776 | ASH | % | 0.705 | 0.722 | -0.31 | S |   |
| 779 | ASH | % | 0.715 | 0.722 | -0.13 | S |   |
| 819 | ASH | % | 0.67 | 0.722 | -0.93 | S | R |
| 869 | ASH | % | 0.695 | 0.722 | -0.49 | S |   |
| 871 | ASH | % | 0.72 | 0.722 | -0.04 | S |   |
| 906 | ASH | % | 0.755 | 0.722 | 0.58 | S |   |
| 926 | ASH | % | 0.71 | 0.722 | -0.22 | S |   |
| 972 | ASH | % | 0.775 | 0.722 | 0.94 | S |   |
| 227 | VM | % | 83.35 | 82.7 | 1.02 | S |   |
| 367 | VM | % | 82.2 | 82.7 | -0.79 | S |   |
| 373 | VM | % | 82.5 | 82.7 | -0.32 | S |   |
| 492 | VM | % | 83 | 82.7 | 0.47 | S |   |
| 501 | VM | % | 83.3 | 82.7 | 0.94 | S |   |
| 592 | VM | % | 83 | 82.7 | 0.47 | S |   |
| 668 | VM | % | 82.25 | 82.7 | -0.72 | S |   |
| 819 | VM | % | 82.1 | 82.7 | -0.95 | S |   |
| 869 | VM | % | 82.4 | 82.7 | -0.48 | S |   |

… (95 more rows in the original file)

**Sheet: Homogeneity**

| Paint River Interlaboratory Services, LLC |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Homogeneity check - Round WF-25-4 |   |   |   |   |   |   |   |   |
| Material: Softwood pellets, 6 mm, red pine     Issued 2025-11-21 |   |   |   |   |   |   |   |   |
| Measurand | Unit | Bags | Mean | sw | ss | 0.3 σpt | Expanded limit | Outcome |
| MOIST | % | 10 | 5.852 | 0.0551 | 0 | 0.06 | 0.0992 | Pass |
| ASH | % | 10 | 0.707 | 0.017 | 0.0041 | 0.0168 | 0.0287 | Pass |
| GCV | J/g | 10 | 20196 | 28.35 | 0 | 27 | 46.72 | Pass |
| S | mg/kg | 10 | 97.95 | 3.56 | 7.38 | 4.4 | 7.01 | Fail |

**Sheet: Exceptions**

| Paint River Interlaboratory Services, LLC |   |   |   |   |
|---|---|---|---|---|
| Entries handled as exceptions - Round WF-25-4 |   |   |   |   |
| Material: Softwood pellets, 6 mm, red pine     Issued 2025-11-21 |   |   |   |   |
| Lab | Measurand | As reported | Code | Action |
| 588 | MOIST | 5.88 % | 1 | Single determination used as result |
| 749 | MOIST | 5.91 / 5.89 % | P | Replaced by later entry 2025-11-13 15:42 |
| 819 | ASH | 0.60 / 0.74 % | R | Duplicate difference exceeds repeatability limit (0.140 &gt; 0.064) |
| 227 | GCV | 20.16 / 20.11 MJ/kg | U | Converted to J/g (x 1000) |
| 367 | GCV | 8698 / 8703 Btu/lb | U | Converted to J/g (x 2.326) |
| 501 | GCV | 20.28 / 20.19 MJ/kg | U | Converted to J/g (x 1000) |
| 779 | GCV | 8683 / 8701 Btu/lb | U | Converted to J/g (x 2.326) |
| 272 | S | &lt;100 / &lt;100 mg/kg | B | Below detection; not used, not scored |
| 272 | CL | &lt;50 / &lt;50 mg/kg | B | Below detection; not used, not scored |
| 479 | CL | ND / ND ppm | B | Below detection; not used, not scored |
| 654 | CL | 431 / 447 mg/kg | X | More than 50 % from median; left out of assigned value, still scored |
| 906 | CL | 0.0057 / 0.0063 % | U | Converted to mg/kg (x 10000) |
| 492 | BULK | 42.29 / 42.44 lb/ft3 | U | Converted to kg/m3 (x 16.01846) |

## WF-25-4\_results.csv

[Open the file](inputs/WF-25-4_results.csv) · CSV table, 11 KB

| # Paint River Interlaboratory Services | LLC - participant portal export |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # Round: WF-25-4 |   |   |   |   |   |   |   |   |   |
| # Material: Softwood pellets | 6 mm | red pine |   |   |   |   |   |   |   |
| # Opened: 2025-10-13 |   |   |   |   |   |   |   |   |   |
| # Closes: 2025-11-14 17:00 CT |   |   |   |   |   |   |   |   |   |
| # Exported: 2025-11-17 08:05 |   |   |   |   |   |   |   |   |   |
| round | lab | measurand | rep1 | rep2 | unit | method | analyzed | submitted | comment |
| WF-25-4 | 592 | MOIST | 6.05 | 6.09 | % | ISO 18134-2 | 2025-10-27 | 2025-10-28 10:02 |   |
| WF-25-4 | 592 | ASH | 0.81 | 0.78 | % | ISO 18122 | 2025-10-27 | 2025-10-28 10:04 |   |
| WF-25-4 | 592 | VM | 83.2 | 82.8 | % | ISO 18123 | 2025-10-21 | 2025-10-28 10:07 |   |
| WF-25-4 | 592 | GCV | 19973 | 19978 | J/g | ASTM D5865 | 2025-10-21 | 2025-10-28 10:11 |   |
| WF-25-4 | 592 | CL | 70 | 71 | mg/kg | ISO 16994 | 2025-10-25 | 2025-10-28 10:13 |   |
| WF-25-4 | 592 | BULK | 680 | 681 | kg/m3 | ASTM E873 | 2025-10-27 | 2025-10-28 10:14 |   |
| WF-25-4 | 592 | DUR | 98.1 | 98.0 | % | ISO 17831-1 | 2025-10-22 | 2025-10-28 10:18 |   |
| WF-25-4 | 367 | MOIST | 5.47 | 5.44 | % | ASTM E871 | 2025-10-20 | 2025-10-29 07:13 |   |
| WF-25-4 | 367 | ASH | 0.64 | 0.64 | % | ISO 18122 | 2025-10-28 | 2025-10-29 07:16 |   |
| WF-25-4 | 367 | VM | 82.2 | 82.2 | % | ISO 18123 | 2025-10-26 | 2025-10-29 07:20 |   |
| WF-25-4 | 367 | GCV | 8698 | 8703 | Btu/lb | ISO 18125 | 2025-10-26 | 2025-10-29 07:24 |   |
| WF-25-4 | 367 | N | 0.113 | 0.119 | % | ISO 16948 | 2025-10-27 | 2025-10-29 07:25 |   |
| WF-25-4 | 367 | BULK | 678 | 677 | kg/m3 | ASTM E873 | 2025-10-22 | 2025-10-29 07:27 |   |
| WF-25-4 | 367 | DUR | 98.7 | 98.7 | % | ISO 17831-1 | 2025-10-24 | 2025-10-29 07:28 |   |
| WF-25-4 | 654 | MOIST | 6.12 | 6.03 | % | ISO 18134-1 | 2025-10-22 | 2025-10-29 10:58 |   |
| WF-25-4 | 654 | ASH | 0.68 | 0.67 | % | ISO 18122 | 2025-10-23 | 2025-10-29 11:01 |   |
| WF-25-4 | 654 | S | 101 | 94 | mg/kg | ASTM D4239 | 2025-10-22 | 2025-10-29 11:05 |   |
| WF-25-4 | 654 | CL | 431 | 447 | mg/kg | ISO 16994 | 2025-10-22 | 2025-10-29 11:06 |   |
| WF-25-4 | 654 | BULK | 663 | 663 | kg/m3 | ISO 17828 | 2025-10-27 | 2025-10-29 11:07 |   |
| WF-25-4 | 973 | MOIST | 6.01 | 6.01 | % | ISO 18134-2 | 2025-10-28 | 2025-10-29 14:47 |   |
| WF-25-4 | 973 | GCV | 20130 | 20081 | J/g | ISO 18125 | 2025-10-28 | 2025-10-29 14:49 |   |
| WF-25-4 | 973 | N | 0.103 | 0.097 | % | ISO 16948 | 2025-10-28 | 2025-10-29 14:50 |   |
| WF-25-4 | 492 | MOIST | 5.90 | 5.93 | % | ISO 18134-2 | 2025-10-21 | 2025-10-29 14:54 |   |
| WF-25-4 | 973 | S | 79 | 81 | mg/kg | ISO 16994 | 2025-10-20 | 2025-10-29 14:54 |   |
| WF-25-4 | 492 | ASH | 0.66 | 0.64 | % | ISO 18122 | 2025-10-26 | 2025-10-29 14:56 |   |
| WF-25-4 | 492 | VM | 83.0 | 83.0 | % | ISO 18123 | 2025-10-27 | 2025-10-29 14:57 |   |
| WF-25-4 | 973 | BULK | 680 | 678 | kg/m3 | ISO 17828 | 2025-10-26 | 2025-10-29 14:58 |   |
| WF-25-4 | 973 | DUR | 98.1 | 98.2 | % | ISO 17831-1 | 2025-10-27 | 2025-10-29 14:59 |   |
| WF-25-4 | 492 | GCV | 20087 | 20195 | J/g | ISO 18125 | 2025-10-28 | 2025-10-29 15:00 |   |
| WF-25-4 | 492 | CL | 63 | 68 | mg/kg | ISO 16994 | 2025-10-27 | 2025-10-29 15:01 |   |
| WF-25-4 | 492 | BULK | 42.29 | 42.44 | lb/ft3 | ISO 17828 | 2025-10-26 | 2025-10-29 15:04 |   |
| WF-25-4 | 373 | MOIST | 5.85 | 5.84 | % | ISO 18134-2 | 2025-10-23 | 2025-11-01 11:01 |   |
| WF-25-4 | 373 | ASH | 0.90 | 0.90 | % | ISO 18122 | 2025-10-24 | 2025-11-01 11:03 |   |
| WF-25-4 | 373 | VM | 82.6 | 82.4 | % | ISO 18123 | 2025-10-23 | 2025-11-01 11:04 |   |
| WF-25-4 | 373 | GCV | 20128 | 20220 | J/g | ISO 18125 | 2025-10-24 | 2025-11-01 11:08 |   |
| WF-25-4 | 373 | S | 82 | 79 | mg/kg | ISO 16994 | 2025-10-27 | 2025-11-01 11:12 |   |
| WF-25-4 | 373 | CL | 86 | 77 | mg/kg | ISO 16994 | 2025-10-27 | 2025-11-01 11:16 |   |
| WF-25-4 | 373 | BULK | 682 | 679 | kg/m3 | ISO 17828 | 2025-10-28 | 2025-11-01 11:19 |   |
| WF-25-4 | 373 | DUR | 97.6 | 97.6 | % | ISO 17831-1 | 2025-10-23 | 2025-11-01 11:21 |   |
| WF-25-4 | 588 | MOIST | 5.88 |   | % | ISO 18134-2 | 2025-10-30 | 2025-11-01 15:12 | one pan spilled |
| WF-25-4 | 588 | ASH | 0.75 | 0.70 | % | ISO 18122 | 2025-10-23 | 2025-11-01 15:16 |   |
| WF-25-4 | 588 | GCV | 20211 | 20203 | J/g | ISO 18125 | 2025-10-25 | 2025-11-01 15:20 |   |
| WF-25-4 | 588 | S | 121 | 114 | mg/kg | ISO 16994 | 2025-10-25 | 2025-11-01 15:21 |   |
| WF-25-4 | 588 | CL | 60 | 72 | mg/kg | ASTM D4208 | 2025-10-26 | 2025-11-01 15:23 |   |
| WF-25-4 | 588 | DUR | 98.1 | 98.1 | % | ISO 17831-1 | 2025-10-26 | 2025-11-01 15:25 |   |
| WF-25-4 | 819 | MOIST | 6.14 | 6.14 | % | ISO 18134-2 | 2025-10-26 | 2025-11-02 12:45 |   |
| WF-25-4 | 819 | ASH | 0.60 | 0.74 | % | ISO 18122 | 2025-10-24 | 2025-11-02 12:47 |   |
| WF-25-4 | 819 | VM | 82.0 | 82.2 | % | ISO 18123 | 2025-10-25 | 2025-11-02 12:51 |   |
| WF-25-4 | 819 | GCV | 20188 | 20179 | J/g | ISO 18125 | 2025-10-24 | 2025-11-02 12:53 |   |
| WF-25-4 | 819 | S | 86 | 85 | mg/kg | ASTM D4239 | 2025-10-27 | 2025-11-02 12:56 |   |
| WF-25-4 | 819 | CL | 64 | 67 | mg/kg | ASTM D4208 | 2025-11-01 | 2025-11-02 12:59 |   |
| WF-25-4 | 819 | BULK | 678 | 676 | kg/m3 | ISO 17828 | 2025-10-24 | 2025-11-02 13:02 |   |
| WF-25-4 | 819 | DUR | 98.3 | 98.5 | % | ISO 17831-1 | 2025-10-26 | 2025-11-02 13:03 |   |

… (99 more rows in the original file)

## WF-26-1\_homogeneity.csv

[Open the file](inputs/WF-26-1_homogeneity.csv) · CSV table, 2 KB

| # Paint River Interlaboratory Services | LLC - homogeneity check |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Round: WF-26-1 |   |   |   |   |   |   |
| # Bags drawn: 10 of 60 |   |   |   |   |   |   |
| # Analyst: D. Larson |   |   |   |   |   |   |
| round | bag | measurand | rep\_a | rep\_b | unit | analyzed |
| WF-26-1 | 05 | MOIST | 6.36 | 6.34 | % | 2026-01-06 |
| WF-26-1 | 08 | MOIST | 6.47 | 6.38 | % | 2026-01-06 |
| WF-26-1 | 09 | MOIST | 6.37 | 6.39 | % | 2026-01-06 |
| WF-26-1 | 17 | MOIST | 6.36 | 6.33 | % | 2026-01-06 |
| WF-26-1 | 32 | MOIST | 6.39 | 6.44 | % | 2026-01-06 |
| WF-26-1 | 37 | MOIST | 6.23 | 6.33 | % | 2026-01-06 |
| WF-26-1 | 49 | MOIST | 6.38 | 6.34 | % | 2026-01-06 |
| WF-26-1 | 52 | MOIST | 6.38 | 6.44 | % | 2026-01-06 |
| WF-26-1 | 55 | MOIST | 6.35 | 6.35 | % | 2026-01-06 |
| WF-26-1 | 56 | MOIST | 6.34 | 6.40 | % | 2026-01-06 |
| WF-26-1 | 05 | ASH | 0.62 | 0.60 | % | 2026-01-06 |
| WF-26-1 | 08 | ASH | 0.59 | 0.61 | % | 2026-01-06 |
| WF-26-1 | 09 | ASH | 0.58 | 0.58 | % | 2026-01-06 |
| WF-26-1 | 17 | ASH | 0.60 | 0.58 | % | 2026-01-06 |
| WF-26-1 | 32 | ASH | 0.56 | 0.55 | % | 2026-01-06 |
| WF-26-1 | 37 | ASH | 0.55 | 0.55 | % | 2026-01-06 |
| WF-26-1 | 49 | ASH | 0.58 | 0.59 | % | 2026-01-06 |
| WF-26-1 | 52 | ASH | 0.58 | 0.60 | % | 2026-01-06 |
| WF-26-1 | 55 | ASH | 0.57 | 0.55 | % | 2026-01-06 |
| WF-26-1 | 56 | ASH | 0.57 | 0.56 | % | 2026-01-06 |
| WF-26-1 | 05 | GCV | 19872 | 19865 | J/g | 2026-01-06 |
| WF-26-1 | 08 | GCV | 19831 | 19880 | J/g | 2026-01-06 |
| WF-26-1 | 09 | GCV | 19875 | 19848 | J/g | 2026-01-06 |
| WF-26-1 | 17 | GCV | 19818 | 19826 | J/g | 2026-01-06 |
| WF-26-1 | 32 | GCV | 19907 | 19927 | J/g | 2026-01-06 |
| WF-26-1 | 37 | GCV | 19810 | 19853 | J/g | 2026-01-06 |
| WF-26-1 | 49 | GCV | 19907 | 19909 | J/g | 2026-01-06 |
| WF-26-1 | 52 | GCV | 19843 | 19872 | J/g | 2026-01-06 |
| WF-26-1 | 55 | GCV | 19824 | 19898 | J/g | 2026-01-06 |
| WF-26-1 | 56 | GCV | 19897 | 19814 | J/g | 2026-01-06 |
| WF-26-1 | 05 | S | 103 | 105 | mg/kg | 2026-01-06 |
| WF-26-1 | 08 | S | 110 | 112 | mg/kg | 2026-01-06 |
| WF-26-1 | 09 | S | 110 | 117 | mg/kg | 2026-01-06 |
| WF-26-1 | 17 | S | 111 | 116 | mg/kg | 2026-01-06 |
| WF-26-1 | 32 | S | 115 | 105 | mg/kg | 2026-01-06 |
| WF-26-1 | 37 | S | 108 | 109 | mg/kg | 2026-01-06 |
| WF-26-1 | 49 | S | 115 | 104 | mg/kg | 2026-01-06 |
| WF-26-1 | 52 | S | 112 | 100 | mg/kg | 2026-01-06 |
| WF-26-1 | 55 | S | 109 | 117 | mg/kg | 2026-01-06 |
| WF-26-1 | 56 | S | 109 | 109 | mg/kg | 2026-01-06 |

## WF-26-1\_results.csv

[Open the file](inputs/WF-26-1_results.csv) · CSV table, 12 KB

| # Paint River Interlaboratory Services | LLC - participant portal export |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # Round: WF-26-1 |   |   |   |   |   |   |   |   |   |
| # Material: Hardwood blend pellets | 6 mm | maple/birch |   |   |   |   |   |   |   |
| # Opened: 2026-01-12 |   |   |   |   |   |   |   |   |   |
| # Closes: 2026-02-13 17:00 CT |   |   |   |   |   |   |   |   |   |
| # Exported: 2026-02-16 08:12 |   |   |   |   |   |   |   |   |   |
| round | lab | measurand | rep1 | rep2 | unit | method | analyzed | submitted | comment |
| WF-26-1 | 228 | MOIST | 6.27 | 6.30 | % | ISO 18134-2 | 2026-01-26 | 2026-01-27 08:01 |   |
| WF-26-1 | 228 | ASH | 0.63 | 0.60 | % | ISO 18122 | 2026-01-18 | 2026-01-27 08:05 |   |
| WF-26-1 | 228 | GCV | 20185 | 20124 | J/g | ASTM E711 | 2026-01-18 | 2026-01-27 08:07 |   |
| WF-26-1 | 228 | N | 0.147 | 0.151 | % | ISO 16948 | 2026-01-26 | 2026-01-27 08:09 |   |
| WF-26-1 | 228 | CL | 46 | 42 | mg/kg | ISO 16994 | 2026-01-23 | 2026-01-27 08:11 |   |
| WF-26-1 | 228 | BULK | 659 | 660 | kg/m3 | ISO 17828 | 2026-01-20 | 2026-01-27 08:13 |   |
| WF-26-1 | 797 | MOIST | 6.41 | 6.44 | % | ISO 18134-2 | 2026-01-24 | 2026-01-28 12:56 |   |
| WF-26-1 | 797 | ASH | 0.60 | 0.59 | % | ISO 18122 | 2026-01-20 | 2026-01-28 12:59 |   |
| WF-26-1 | 797 | S | 101 | 113 | mg/kg | ISO 16994 | 2026-01-25 | 2026-01-28 13:02 |   |
| WF-26-1 | 797 | BULK | 663 | 662 | kg/m3 | ISO 17828 | 2026-01-21 | 2026-01-28 13:03 |   |
| WF-26-1 | 797 | DUR | 97.6 | 97.6 | % | ISO 17831-1 | 2026-01-23 | 2026-01-28 13:07 |   |
| WF-26-1 | 708 | MOIST | 6.16 | 6.30 | % | ISO 18134-2 | 2026-01-28 | 2026-01-29 10:08 |   |
| WF-26-1 | 708 | ASH | 0.65 | 0.61 | % | ISO 18122 | 2026-01-20 | 2026-01-29 10:11 |   |
| WF-26-1 | 708 | VM | 84.7 | 84.5 | % | ASTM E872 | 2026-01-27 | 2026-01-29 10:15 |   |
| WF-26-1 | 708 | GCV | 19867 | 19821 | J/g | ISO 18125 | 2026-01-20 | 2026-01-29 10:19 |   |
| WF-26-1 | 708 | N | 0.144 | 0.154 | % | ISO 16948 | 2026-01-27 | 2026-01-29 10:22 |   |
| WF-26-1 | 708 | S | 122 | 132 | mg/kg | ISO 16994 | 2026-01-28 | 2026-01-29 10:24 |   |
| WF-26-1 | 708 | BULK | 663 | 662 | kg/m3 | ASTM E873 | 2026-01-27 | 2026-01-29 10:26 |   |
| WF-26-1 | 708 | DUR |   |   | % | ISO 17831-1 | 2026-01-20 | 2026-01-29 10:30 | not run this round |
| WF-26-1 | 858 | MOIST | 6.62 | 6.51 | % | ISO 18134-1 | 2026-01-22 | 2026-01-30 10:14 |   |
| WF-26-1 | 858 | ASH | 0.66 | 0.50 | % | ASTM D1102 | 2026-01-28 | 2026-01-30 10:18 | muffle furnace replaced 1/26 |
| WF-26-1 | 858 | GCV | 19888 | 19922 | J/g | ISO 18125 | 2026-01-29 | 2026-01-30 10:20 |   |
| WF-26-1 | 858 | N | 0.132 | 0.127 | % | ISO 16948 | 2026-01-22 | 2026-01-30 10:22 |   |
| WF-26-1 | 858 | S | 120 | 121 | mg/kg | ISO 16994 | 2026-01-25 | 2026-01-30 10:25 |   |
| WF-26-1 | 858 | BULK | 668 | 669 | kg/m3 | ISO 17828 | 2026-01-25 | 2026-01-30 10:27 |   |
| WF-26-1 | 843 | MOIST | 6.18 | 6.10 | % | ASTM E871 | 2026-01-25 | 2026-01-30 15:39 |   |
| WF-26-1 | 843 | VM | 83.2 | 83.4 | % | ISO 18123 | 2026-01-26 | 2026-01-30 15:42 |   |
| WF-26-1 | 843 | GCV | 19562 | 19506 | J/g | ISO 18125 | 2026-01-28 | 2026-01-30 15:46 |   |
| WF-26-1 | 843 | N | 0.156 | 0.159 | % | ISO 16948 | 2026-01-22 | 2026-01-30 15:49 |   |
| WF-26-1 | 843 | CL | 47 | 48 | mg/kg | ASTM D4208 | 2026-01-29 | 2026-01-30 15:52 |   |
| WF-26-1 | 843 | DUR | 97.5 | 97.5 | % | ISO 17831-1 | 2026-01-29 | 2026-01-30 15:55 |   |
| WF-26-1 | 419 | MOIST | 6.41 | 6.49 | % | ISO 18134-2 | 2026-01-22 | 2026-01-31 12:37 |   |
| WF-26-1 | 419 | ASH | 0.54 | 0.54 | % | ASTM D1102 | 2026-01-26 | 2026-01-31 12:41 |   |
| WF-26-1 | 419 | GCV | 19.91 | 19.88 | J/g | ASTM D5865 | 2026-01-30 | 2026-01-31 12:43 |   |
| WF-26-1 | 419 | N | 0.145 | 0.155 | % | ISO 16948 | 2026-01-26 | 2026-01-31 12:45 |   |
| WF-26-1 | 419 | S | 123 | 114 | mg/kg | ISO 16994 | 2026-01-22 | 2026-01-31 12:49 |   |
| WF-26-1 | 419 | BULK | 664 | 666 | kg/m3 | ISO 17828 | 2026-01-28 | 2026-01-31 12:52 |   |
| WF-26-1 | 419 | DUR | 97.8 | 98.1 | % | ISO 17831-1 | 2026-01-28 | 2026-01-31 12:53 |   |
| WF-26-1 | 341 | MOIST | 6.21 | 6.25 | % | ISO 18134-2 | 2026-01-23 | 2026-02-01 16:01 |   |
| WF-26-1 | 341 | ASH | 0.54 | 0.55 | % | ISO 18122 | 2026-01-28 | 2026-02-01 16:02 |   |
| WF-26-1 | 341 | VM | 83.2 | 83.1 | % | ISO 18123 | 2026-01-31 | 2026-02-01 16:05 |   |
| WF-26-1 | 341 | GCV | 19860 | 19856 | J/g | ISO 18125 | 2026-01-27 | 2026-02-01 16:07 |   |
| WF-26-1 | 341 | DUR | 96.6 | 96.7 | % | ISO 17831-1 | 2026-01-23 | 2026-02-01 16:11 |   |
| WF-26-1 | 937 | MOIST | 6.15 | 6.27 | % | ISO 18134-2 | 2026-01-28 | 2026-02-02 12:47 |   |
| WF-26-1 | 937 | ASH | 0.64 | 0.65 | % | ASTM D1102 | 2026-01-27 | 2026-02-02 12:48 |   |
| WF-26-1 | 937 | VM | 82.7 | 82.6 | % | ASTM E872 | 2026-01-24 | 2026-02-02 12:52 |   |
| WF-26-1 | 937 | GCV | 19,842 | 19,906 | J/g | ASTM E711 | 2026-01-29 | 2026-02-02 12:54 |   |
| WF-26-1 | 808 | MOIST | 6.62 | 6.60 | % | ISO 18134-2 | 2026-01-29 | 2026-02-02 13:18 |   |
| WF-26-1 | 808 | ASH | 0.60 | 0.58 | % | ISO 18122 | 2026-01-31 | 2026-02-02 13:19 |   |
| WF-26-1 | 808 | VM | 83.1 | 83.0 | % | ISO 18123 | 2026-01-24 | 2026-02-02 13:22 |   |
| WF-26-1 | 808 | GCV | 19989 | 19943 | J/g | ISO 18125 | 2026-01-29 | 2026-02-02 13:25 |   |
| WF-26-1 | 808 | S | 106 | 103 | mg/kg | ISO 16994 | 2026-01-24 | 2026-02-02 13:26 |   |
| WF-26-1 | 808 | CL | &lt;50 | 52 | mg/kg | ISO 16994 | 2026-01-31 | 2026-02-02 13:30 |   |

… (113 more rows in the original file)

## WF\_scheme\_table.csv

[Open the file](inputs/WF_scheme_table.csv) · CSV table, 1 KB

| code | name | unit | decimals | sigma\_a | sigma\_b | r\_a | r\_b | homogeneity |
|---|---|---|---|---|---|---|---|---|
| MOIST | Total moisture, as received | % | 2 | 0.2 | 0 | 0.3 | 0 | Y |
| ASH | Ash at 550 C, dry basis | % | 2 | 0.02 | 0.05 | 0.03 | 0.05 | Y |
| VM | Volatile matter, dry basis | % | 1 | 0.6 | 0 | 1.0 | 0 | N |
| GCV | Gross calorific value, dry basis | J/g | 0 | 90 | 0 | 140 | 0 | Y |
| N | Nitrogen, dry basis | % | 3 | 0.01 | 0.05 | 0.02 | 0 | N |
| S | Sulfur, dry basis | mg/kg | 0 | 0 | 0.15 | 0 | 0.15 | Y |
| CL | Chlorine, dry basis | mg/kg | 0 | 0 | 0.2 | 0 | 0.2 | N |
| BULK | Bulk density, as received | kg/m3 | 0 | 7 | 0 | 10 | 0 | N |
| DUR | Mechanical durability, as received | % | 1 | 0.35 | 0 | 0.4 | 0 | N |

## merge\_fields.txt

[Open the file](inputs/merge_fields.txt) · text, 2 KB

```
MAIL MERGE FIELDS - PARTICIPANT REPORT LETTER (WF scheme)
Janet Clark, rev. 2025-11-19

The Word letter reads one CSV per round, named <round>_merge.csv
(WF-25-4_merge.csv and so on). Word takes whatever text is in the cell,
so everything has to be rounded already.

Comma separated, one header row, one row per lab, labs in ascending
order. A lab gets a row if at least one of its entries was accepted.

Fields, in this order:

  LAB          lab code for the round, 3 digits
  ROUND        e.g. WF-25-4

  then five fields for each measurand, measurands in the same order as
  the scheme table, field name = measurand code + suffix:

  _X           lab result in the scheme unit, rounded per SP-07 s.10
               "below limit" if the entry was below detection
  _XPT         assigned value, rounded per SP-07 s.10
               (filled in for every lab, whether it reported or not)
  _Z           score, 2 decimals; "NS" if not scored
  _EV          S, W, A or NS
  _NOTE        note codes from SP-07 s.9 that belong to the score,
               separated by a space (same as Notes on the Scores sheet)

  then three counts for the lab:

  SCORED       number of measurands scored
  WARN         number of W
  ACTION       number of A

If the lab did not report a measurand: _X, _Z, _EV and _NOTE are empty.

Two rows out of WF-25-4 as an example:

LAB,ROUND,MOIST_X,MOIST_XPT,MOIST_Z,MOIST_EV,MOIST_NOTE,ASH_X,ASH_XPT,ASH_Z,ASH_EV,ASH_NOTE,VM_X,VM_XPT,VM_Z,VM_EV,VM_NOTE,GCV_X,GCV_XPT,GCV_Z,GCV_EV,GCV_NOTE,N_X,N_XPT,N_Z,N_EV,N_NOTE,S_X,S_XPT,S_Z,S_EV,S_NOTE,CL_X,CL_XPT,CL_Z,CL_EV,CL_NOTE,BULK_X,BULK_XPT,BULK_Z,BULK_EV,BULK_NOTE,DUR_X,DUR_XPT,DUR_Z,DUR_EV,DUR_NOTE,SCORED,WARN,ACTION
272,WF-25-4,5.805,5.901,-0.48,S,,0.745,0.722,0.40,S,,,82.70,,,,,20197.5,,,,,0.1202,,,,below limit,97.8,NS,NS,B,below limit,69.6,NS,NS,B,,680.0,,,,,98.22,,,,2,0,0
654,WF-25-4,6.075,5.901,0.87,S,,0.675,0.722,-0.84,S,,,82.70,,,,,20197.5,,,,,0.1202,,,,97.5,97.8,-0.02,S,,439.0,69.6,26.52,A,X,663.0,680.0,-2.43,W,,,98.22,,,,5,1,1
```
