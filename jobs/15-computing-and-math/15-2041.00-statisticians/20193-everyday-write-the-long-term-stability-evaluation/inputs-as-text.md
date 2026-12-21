# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WI-QA-0417\_rev3.pdf

[Open the file](inputs/WI-QA-0417_rev3.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Statistical Evaluation of Long-Term Stability Data
Name
Title
Date
Prepared by
Timothy Collins
Senior Stability Analyst
19-OCT-2026
Reviewed by
Sharon Rose
Manager, Stability Program
22-OCT-2026
Approved by
Edward McCoy
Director, Quality Assurance
26-OCT-2026
1. Purpose and scope
This instruction sets out how long-term stability results for marketed products are evaluated each quarter and for the
annual product reviews. It answers one question for each product, pack and test: do the long-term data support the
labeled expiry? It follows ICH Q1E, Appendix B. It is not used to set or extend an expiry period; extensions go through
Regulatory Affairs.
2. Data
2.1  Results come from the LIMS stability export (CSV, columns in Table 1). Specifications, storage condition and
labeled expiry come from the product table (Excel, columns in Table 2). Evaluate every product and test listed
in the product table. Other tests in the export, such as appearance, are not evaluated here.
2.2  Use results with STATUS = Approved only. Pending Review and Logged results are not final. A Superseded
result has been replaced by an approved retest.
2.3  Use the storage condition given for the product in the product table. Time-zero results are logged once per batch
under CONDITION = INITIAL and serve as month 0 for every condition.
2.4  Time is the nominal time point (TIMEPOINT_M), in months.
2.5  A result below the limit of quantitation is logged as "<" followed by the limit, for example <0.05. Enter it in the
calculation as half the limit.
2.6  Where a time point has more than one approved replicate, use the mean of the replicates, unrounded, as a
single observation.
2.7  A batch with fewer than three time points is left out of the model. Show its points on the figure and name it in the
results.
2.8  If more than half of the observations left after 2.7 are below the limit of quantitation, do not fit a model. Report the
test as "Not evaluated (>50% below LOQ)" and plot the points only.
3. Model
3.1  Fit the response on time with batch as a fixed factor, in three forms:
1.  separate intercept and separate slope for each batch
2.  separate intercepts, common slope
3.  common intercept, common slope
3.2  Test equality of slopes: model 2 against model 1. If p < 0.25, use model 1.
3.3  Otherwise test equality of intercepts: model 3 against model 2. If p < 0.25, use model 2; if not, use model 3.
3.4  The denominator of both F tests is the residual mean square of model 1.
3.5  With a single batch there is nothing to pool. Fit one line and report it as model 3, with the p-values shown as n/a.
Oriskany Pharmaceuticals, Inc.
Quality Assurance, Utica, NY
Work Instruction WI-QA-0417   Rev 3
Effective 02-NOV-2026
Controlled copy. Verify current revision in the document system before use.
Page 1 of 4

--- page 2 of 4 ---
4. Shelf life estimate
4.1  Using the selected model, its residual mean square and its residual degrees of freedom, compute the 95%
confidence limit for the mean response over time. Under model 1 the residual mean square is pooled over all
batches.
4.2  The CHANGE column of the product table gives the direction:
DOWN: one-sided 95% lower limit against SPEC_LOW.
UP: one-sided 95% upper limit against SPEC_HIGH.
EITHER: two-sided 95% limits, the lower against SPEC_LOW and the upper against SPEC_HIGH; the earlier
crossing counts.
4.3  The estimate is the first time at which the confidence limit reaches the specification limit. If it is already outside at
month 0, the estimate is 0. If it has not reached the limit by month 60, report >60.
4.4  Under models 1 and 2 there is one estimate per batch, and the shortest is the estimate for the test. That batch is
the limiting batch. Under model 3 there is one estimate and the limiting batch is shown as All.
4.5  Report the estimate to one decimal. The supported shelf life is the unrounded estimate rounded down to a whole
month. The labeled expiry is supported (Y) if the supported shelf life is at least EXPIRY_M, otherwise N.
Where the estimate is >60, show the supported shelf life as >60 as well.
5. Records produced
5.1  Results workbook (Excel), two sheets.
Summary, one row per product and test, in product table order: product code, test code, batches used,
batches not used, number of observations, p (slopes), p (intercepts), model, limiting batch, intercept and slope
of the limiting line, residual SD, residual df, estimated shelf life, supported shelf life, labeled expiry, expiry
supported (Y/N).
Batch lines, one row per fitted line: product code, test code, batch, number of observations, last time point,
intercept, slope, estimated shelf life.
5.2  Figures (PDF), one landscape letter page per product and test, in the same order. Each page shows:
-  the observations, with a different symbol for each batch, and the batches left out under 2.7 marked as not
used
-  the fitted line or lines, and the confidence limit or limits for the limiting batch
-  the specification limit or limits that apply, and the labeled expiry as a vertical line
-  a title with product, strength, pack, storage condition and test; axes labeled with units
-  the model, both p-values, the estimated and supported shelf life, and expiry supported Y/N
-  in the footer, the name of the export file and the run date
5.3  Figures go into the annual product review binder and are copied in black and white. They must be readable
without color.
Oriskany Pharmaceuticals, Inc.
Quality Assurance, Utica, NY
Work Instruction WI-QA-0417   Rev 3
Effective 02-NOV-2026
Controlled copy. Verify current revision in the document system before use.
Page 2 of 4

--- page 3 of 4 ---
Table 1. LIMS stability export columns
Column
Content
SAMPLE_ID
LIMS sample number, one per pull
STUDY_NO
Stability study number
PRODUCT_CODE
Product and pack; matches the product table
BATCH_NO
Batch number
STUDY_START
Date placed on stability (DD-MMM-YYYY)
CONDITION
INITIAL, 25C/60RH, 40C/75RH or 5C
TIMEPOINT_M
Nominal time point, months
PULL_DATE
Date sample was pulled
TEST_CODE
Test; matches the product table
REP
Replicate number
RESULT
Result as logged (text); blank if not yet entered
UNIT
Unit of the result
STATUS
Logged, Pending Review, Approved or Superseded
ANALYST
Analyst initials
APPROVED_DATE
Date approved; blank if not approved
Table 2. Product table columns
Column
Content
PRODUCT_CODE, DESCRIPTION, STRENGTH, PACK
Product identification
STORAGE_COND
Long-term storage condition for the label
EXPIRY_M
Labeled expiry, months
TEST_CODE, TEST_NAME, UNIT
Test identification
SPEC_LOW, SPEC_HIGH
Shelf life specification; blank if there is no limit on that side
CHANGE
DOWN, UP or EITHER (see 4.2)
LOQ
Limit of quantitation, where one applies
DECIMALS
Decimal places to which the result is reported
Oriskany Pharmaceuticals, Inc.
Quality Assurance, Utica, NY
Work Instruction WI-QA-0417   Rev 3
Effective 02-NOV-2026
Controlled copy. Verify current revision in the document system before use.
Page 3 of 4

--- page 4 of 4 ---
Appendix A. Check case
Any program or spreadsheet used for this evaluation is checked before first use, and after any change, with the files
check_case_export.csv and check_case_products.xlsx. The results must agree with Table A1 and Table A2 to the
decimals shown. Batch CHK-D has two time points and is not used in any of the three models.
Table A1. Check case, summary
ASSAY
IMP_TOT
PH
Batches used / observations
3 / 21
3 / 21
3 / 21
F, slopes
0.713
1.232
17.503
p, slopes
0.5062
0.3195
0.0001
F, intercepts
0.589
36.796
40.205
p, intercepts
0.5675
<0.0001
<0.0001
Model
3
2
1
Residual SD
0.4387
0.0212
0.0316
Residual df
19
17
15
Limiting batch
All
CHK-C
CHK-B
Intercept, limiting line
100.656
0.120
6.022
Slope per month, limiting line
-0.2238
0.0197
-0.0149
Estimated shelf life, months
44.3
42.9
30.3
Supported shelf life, months
44
42
30
Labeled expiry, months
24
24
24
Expiry supported
Y
Y
Y
Table A2. Check case, batch lines
Test
Batch
Intercept
Slope per month
Estimated shelf life,
months
ASSAY
All
100.656
-0.2238
44.3
IMP_TOT
CHK-A
0.028
0.0197
47.3
IMP_TOT
CHK-B
0.051
0.0197
46.2
IMP_TOT
CHK-C
0.120
0.0197
42.9
PH
CHK-A
6.011
-0.0061
57.9
PH
CHK-B
6.022
-0.0149
30.3
PH
CHK-C
6.046
-0.0025
>60
Revision history
Rev
Effective
Change
1
06-MAR-2017
First issue.
2
11-FEB-2021
Added rule for results below the limit of quantitation (2.5, 2.8).
3
02-NOV-2026
Direction of change moved to the product table. Batch lines and figure content defined. Check
case added. Spreadsheet SS-STAB-02 no longer named as the required tool.
Oriskany Pharmaceuticals, Inc.
Quality Assurance, Utica, NY
Work Instruction WI-QA-0417   Rev 3
Effective 02-NOV-2026
Controlled copy. Verify current revision in the document system before use.
Page 4 of 4
```

## check\_case\_export.csv

[Open the file](inputs/check_case_export.csv) · CSV table, 10 KB

| SAMPLE\_ID | STUDY\_NO | PRODUCT\_CODE | BATCH\_NO | STUDY\_START | CONDITION | TIMEPOINT\_M | PULL\_DATE | TEST\_CODE | REP | RESULT | UNIT | STATUS | ANALYST | APPROVED\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHK-100 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | INITIAL | 0 | 06-JAN-2020 | ASSAY | 1 | 100.8 | % label | Approved | TC | 03-FEB-2020 |
| CHK-100 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | INITIAL | 0 | 06-JAN-2020 | ASSAY | 2 | 101.0 | % label | Approved | TC | 03-FEB-2020 |
| CHK-100 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | INITIAL | 0 | 06-JAN-2020 | IMP\_TOT | 1 | &lt;0.05 | % w/w | Approved | TC | 03-FEB-2020 |
| CHK-100 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | INITIAL | 0 | 06-JAN-2020 | PH | 1 | 6.01 | pH | Approved | TC | 03-FEB-2020 |
| CHK-103 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 3 | 06-APR-2020 | ASSAY | 1 | 100.4 | % label | Approved | TC | 04-MAY-2020 |
| CHK-103 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 3 | 06-APR-2020 | ASSAY | 2 | 100.6 | % label | Approved | TC | 04-MAY-2020 |
| CHK-103 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 3 | 06-APR-2020 | IMP\_TOT | 1 | 0.13 | % w/w | Approved | TC | 04-MAY-2020 |
| CHK-103 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 3 | 06-APR-2020 | PH | 1 | 6.02 | pH | Approved | TC | 04-MAY-2020 |
| CHK-106 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 6 | 06-JUL-2020 | ASSAY | 1 | 99.3 | % label | Approved | TC | 03-AUG-2020 |
| CHK-106 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 6 | 06-JUL-2020 | ASSAY | 2 | 100.0 | % label | Approved | TC | 03-AUG-2020 |
| CHK-106 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 6 | 06-JUL-2020 | IMP\_TOT | 1 | 0.15 | % w/w | Approved | TC | 03-AUG-2020 |
| CHK-106 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 6 | 06-JUL-2020 | PH | 1 | 5.96 | pH | Approved | TC | 03-AUG-2020 |
| CHK-109 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 9 | 06-OCT-2020 | ASSAY | 1 | 98.4 | % label | Approved | TC | 03-NOV-2020 |
| CHK-109 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 9 | 06-OCT-2020 | ASSAY | 2 | 98.4 | % label | Approved | TC | 03-NOV-2020 |
| CHK-109 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 9 | 06-OCT-2020 | IMP\_TOT | 1 | 0.17 | % w/w | Approved | TC | 03-NOV-2020 |
| CHK-109 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 9 | 06-OCT-2020 | PH | 1 | 5.95 | pH | Approved | TC | 03-NOV-2020 |
| CHK-112 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 12 | 06-JAN-2021 | ASSAY | 1 | 97.4 | % label | Approved | TC | 03-FEB-2021 |
| CHK-112 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 12 | 06-JAN-2021 | ASSAY | 2 | 97.7 | % label | Approved | TC | 03-FEB-2021 |
| CHK-112 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 12 | 06-JAN-2021 | IMP\_TOT | 1 | 0.27 | % w/w | Approved | TC | 03-FEB-2021 |
| CHK-112 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 12 | 06-JAN-2021 | PH | 1 | 5.92 | pH | Approved | TC | 03-FEB-2021 |
| CHK-118 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 18 | 06-JUL-2021 | ASSAY | 1 | 97.2 | % label | Approved | TC | 03-AUG-2021 |
| CHK-118 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 18 | 06-JUL-2021 | ASSAY | 2 | 97.0 | % label | Approved | TC | 03-AUG-2021 |
| CHK-118 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 18 | 06-JUL-2021 | IMP\_TOT | 1 | 0.38 | % w/w | Approved | TC | 03-AUG-2021 |
| CHK-118 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 18 | 06-JUL-2021 | PH | 1 | 5.91 | pH | Approved | TC | 03-AUG-2021 |
| CHK-124 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 24 | 06-JAN-2022 | ASSAY | 1 | 95.4 | % label | Approved | TC | 03-FEB-2022 |
| CHK-124 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 24 | 06-JAN-2022 | ASSAY | 2 | 95.2 | % label | Approved | TC | 03-FEB-2022 |
| CHK-124 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 24 | 06-JAN-2022 | IMP\_TOT | 1 | 0.49 | % w/w | Approved | TC | 03-FEB-2022 |
| CHK-124 | ST-CHECK | CHECK-01 | CHK-A | 06-JAN-2020 | 25C/60RH | 24 | 06-JAN-2022 | PH | 1 | 5.87 | pH | Approved | TC | 03-FEB-2022 |
| CHK-200 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | INITIAL | 0 | 03-FEB-2020 | ASSAY | 1 | 100.7 | % label | Approved | TC | 02-MAR-2020 |
| CHK-200 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | INITIAL | 0 | 03-FEB-2020 | ASSAY | 2 | 100.4 | % label | Approved | TC | 02-MAR-2020 |
| CHK-200 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | INITIAL | 0 | 03-FEB-2020 | IMP\_TOT | 1 | &lt;0.05 | % w/w | Approved | TC | 02-MAR-2020 |
| CHK-200 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | INITIAL | 0 | 03-FEB-2020 | PH | 1 | 6.00 | pH | Approved | TC | 02-MAR-2020 |
| CHK-203 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 3 | 04-MAY-2020 | ASSAY | 1 | 100.3 | % label | Approved | TC | 01-JUN-2020 |
| CHK-203 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 3 | 04-MAY-2020 | ASSAY | 2 | 100.1 | % label | Approved | TC | 01-JUN-2020 |
| CHK-203 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 3 | 04-MAY-2020 | IMP\_TOT | 1 | 0.10 | % w/w | Approved | TC | 01-JUN-2020 |
| CHK-203 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 3 | 04-MAY-2020 | PH | 1 | 6.01 | pH | Approved | TC | 01-JUN-2020 |
| CHK-206 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 6 | 03-AUG-2020 | ASSAY | 1 | 98.8 | % label | Approved | TC | 31-AUG-2020 |
| CHK-206 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 6 | 03-AUG-2020 | ASSAY | 2 | 98.8 | % label | Approved | TC | 31-AUG-2020 |
| CHK-206 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 6 | 03-AUG-2020 | IMP\_TOT | 1 | 0.17 | % w/w | Approved | TC | 31-AUG-2020 |
| CHK-206 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 6 | 03-AUG-2020 | PH | 1 | 5.91 | pH | Approved | TC | 31-AUG-2020 |
| CHK-209 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 9 | 03-NOV-2020 | ASSAY | 1 | 97.9 | % label | Approved | TC | 01-DEC-2020 |
| CHK-209 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 9 | 03-NOV-2020 | ASSAY | 2 | 98.0 | % label | Approved | TC | 01-DEC-2020 |
| CHK-209 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 9 | 03-NOV-2020 | IMP\_TOT | 1 | 0.24 | % w/w | Approved | TC | 01-DEC-2020 |
| CHK-209 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 9 | 03-NOV-2020 | PH | 1 | 5.94 | pH | Approved | TC | 01-DEC-2020 |
| CHK-212 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 12 | 03-FEB-2021 | ASSAY | 1 | 97.8 | % label | Approved | TC | 03-MAR-2021 |
| CHK-212 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 12 | 03-FEB-2021 | ASSAY | 2 | 97.5 | % label | Approved | TC | 03-MAR-2021 |
| CHK-212 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 12 | 03-FEB-2021 | IMP\_TOT | 1 | 0.29 | % w/w | Approved | TC | 03-MAR-2021 |
| CHK-212 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 12 | 03-FEB-2021 | PH | 1 | 5.81 | pH | Approved | TC | 03-MAR-2021 |
| CHK-218 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 18 | 03-AUG-2021 | ASSAY | 1 | 96.4 | % label | Approved | TC | 31-AUG-2021 |
| CHK-218 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 18 | 03-AUG-2021 | ASSAY | 2 | 96.7 | % label | Approved | TC | 31-AUG-2021 |
| CHK-218 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 18 | 03-AUG-2021 | IMP\_TOT | 1 | 0.42 | % w/w | Approved | TC | 31-AUG-2021 |
| CHK-218 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 18 | 03-AUG-2021 | PH | 1 | 5.73 | pH | Approved | TC | 31-AUG-2021 |
| CHK-224 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 24 | 03-FEB-2022 | ASSAY | 1 | 95.8 | % label | Approved | TC | 03-MAR-2022 |
| CHK-224 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 24 | 03-FEB-2022 | ASSAY | 2 | 95.9 | % label | Approved | TC | 03-MAR-2022 |
| CHK-224 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 24 | 03-FEB-2022 | IMP\_TOT | 1 | 0.53 | % w/w | Approved | TC | 03-MAR-2022 |
| CHK-224 | ST-CHECK | CHECK-01 | CHK-B | 03-FEB-2020 | 25C/60RH | 24 | 03-FEB-2022 | PH | 1 | 5.68 | pH | Approved | TC | 03-MAR-2022 |
| CHK-300 | ST-CHECK | CHECK-01 | CHK-C | 02-MAR-2020 | INITIAL | 0 | 02-MAR-2020 | ASSAY | 1 | 101.4 | % label | Approved | TC | 30-MAR-2020 |
| CHK-300 | ST-CHECK | CHECK-01 | CHK-C | 02-MAR-2020 | INITIAL | 0 | 02-MAR-2020 | ASSAY | 2 | 101.1 | % label | Approved | TC | 30-MAR-2020 |
| CHK-300 | ST-CHECK | CHECK-01 | CHK-C | 02-MAR-2020 | INITIAL | 0 | 02-MAR-2020 | IMP\_TOT | 1 | 0.14 | % w/w | Approved | TC | 30-MAR-2020 |

… (33 more rows in the original file)

## check\_case\_products.xlsx

[Open the file](inputs/check_case_products.xlsx) · Excel workbook, 6 KB

**Sheet: Products**

| PRODUCT\_CODE | DESCRIPTION | STRENGTH | PACK | STORAGE\_COND | EXPIRY\_M | TEST\_CODE | TEST\_NAME | UNIT | SPEC\_LOW | SPEC\_HIGH | CHANGE | LOQ | DECIMALS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHECK-01 | Check case (not a product) | Not applicable | Not applicable | 25C/60RH | 24 | ASSAY | Assay | % label | 90 | 110 | DOWN |   | 1 |
| CHECK-01 | Check case (not a product) | Not applicable | Not applicable | 25C/60RH | 24 | IMP\_TOT | Total impurities | % w/w |   | 1 | UP | 0.05 | 2 |
| CHECK-01 | Check case (not a product) | Not applicable | Not applicable | 25C/60RH | 24 | PH | pH | pH | 5.5 | 6.5 | EITHER |   | 2 |

**Sheet: Revisions**

| REV | DATE | CHANGED BY | CHANGE |
|---|---|---|---|
| 1 | 2026-11-02 | T. Collins | Issued with WI-QA-0417 Rev 3 |

## lims\_stability\_export\_20261116.csv

[Open the file](inputs/lims_stability_export_20261116.csv) · CSV table, 184 KB

| SAMPLE\_ID | STUDY\_NO | PRODUCT\_CODE | BATCH\_NO | STUDY\_START | CONDITION | TIMEPOINT\_M | PULL\_DATE | TEST\_CODE | REP | RESULT | UNIT | STATUS | ANALYST | APPROVED\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S22-073013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | INITIAL | 0 | 14-MAR-2022 | APPEAR | 1 | Conforms |   | Approved | TWB | 18-APR-2022 |
| S22-073013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | INITIAL | 0 | 14-MAR-2022 | ASSAY | 1 | 101.5 | % label | Approved | DPR | 18-APR-2022 |
| S22-073013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | INITIAL | 0 | 14-MAR-2022 | ASSAY | 2 | 101.6 | % label | Approved | DPR | 18-APR-2022 |
| S22-073013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | INITIAL | 0 | 14-MAR-2022 | IMP\_TOT | 1 | 0.28 | % w/w | Approved | SV | 18-APR-2022 |
| S22-171031 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 3 | 20-JUN-2022 | APPEAR | 1 | Conforms |   | Approved | SV | 18-JUL-2022 |
| S22-171031 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 3 | 20-JUN-2022 | ASSAY | 1 | 100.6 | % label | Approved | RAK | 18-JUL-2022 |
| S22-171031 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 3 | 20-JUN-2022 | ASSAY | 2 | 100.6 | % label | Approved | RAK | 18-JUL-2022 |
| S22-171031 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 3 | 20-JUN-2022 | IMP\_TOT | 1 | 0.29 | % w/w | Approved | RAK | 18-JUL-2022 |
| S22-166036 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 3 | 15-JUN-2022 | APPEAR | 1 | Conforms |   | Approved | MH | 18-JUL-2022 |
| S22-166036 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 3 | 15-JUN-2022 | ASSAY | 1 | 99.4 | % label | Approved | EL | 18-JUL-2022 |
| S22-166036 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 3 | 15-JUN-2022 | ASSAY | 2 | 99.7 | % label | Approved | EL | 18-JUL-2022 |
| S22-166036 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 3 | 15-JUN-2022 | IMP\_TOT | 1 | 0.51 | % w/w | Approved | RAK | 18-JUL-2022 |
| S22-258050 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 6 | 15-SEP-2022 | APPEAR | 1 | Conforms |   | Approved | DPR | 18-OCT-2022 |
| S22-258050 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 6 | 15-SEP-2022 | ASSAY | 1 | 100.9 | % label | Approved | DPR | 18-OCT-2022 |
| S22-258050 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 6 | 15-SEP-2022 | ASSAY | 2 | 100.6 | % label | Approved | DPR | 18-OCT-2022 |
| S22-258050 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 6 | 15-SEP-2022 | IMP\_TOT | 1 | 0.28 | % w/w | Approved | TWB | 18-OCT-2022 |
| S22-262065 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 6 | 19-SEP-2022 | APPEAR | 1 | Conforms |   | Approved | RAK | 14-OCT-2022 |
| S22-262065 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 6 | 19-SEP-2022 | ASSAY | 1 | 97.2 | % label | Approved | DPR | 14-OCT-2022 |
| S22-262065 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 6 | 19-SEP-2022 | ASSAY | 2 | 97.4 | % label | Approved | DPR | 14-OCT-2022 |
| S22-262065 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 40C/75RH | 6 | 19-SEP-2022 | IMP\_TOT | 1 | 0.81 | % w/w | Approved | EL | 14-OCT-2022 |
| S22-350071 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 9 | 16-DEC-2022 | APPEAR | 1 | Conforms |   | Approved | DPR | 20-JAN-2023 |
| S22-350071 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 9 | 16-DEC-2022 | ASSAY | 1 | 99.7 | % label | Approved | MH | 20-JAN-2023 |
| S22-350071 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 9 | 16-DEC-2022 | ASSAY | 2 | 99.6 | % label | Approved | MH | 20-JAN-2023 |
| S22-350071 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 9 | 16-DEC-2022 | IMP\_TOT | 1 | 0.43 | % w/w | Approved | MH | 20-JAN-2023 |
| S23-073005 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 12 | 14-MAR-2023 | APPEAR | 1 | Conforms |   | Approved | MH | 17-APR-2023 |
| S23-073005 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 12 | 14-MAR-2023 | ASSAY | 1 | 99.9 | % label | Approved | RAK | 17-APR-2023 |
| S23-073005 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 12 | 14-MAR-2023 | ASSAY | 2 | 99.5 | % label | Approved | RAK | 17-APR-2023 |
| S23-073005 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 12 | 14-MAR-2023 | IMP\_TOT | 1 | 0.52 | % w/w | Approved | RAK | 17-APR-2023 |
| S23-258013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 18 | 15-SEP-2023 | APPEAR | 1 | Conforms |   | Approved | RAK | 13-OCT-2023 |
| S23-258013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 18 | 15-SEP-2023 | ASSAY | 1 | 99.0 | % label | Approved | TWB | 13-OCT-2023 |
| S23-258013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 18 | 15-SEP-2023 | ASSAY | 2 | 98.7 | % label | Approved | TWB | 13-OCT-2023 |
| S23-258013 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 18 | 15-SEP-2023 | IMP\_TOT | 1 | 0.71 | % w/w | Approved | MH | 13-OCT-2023 |
| S24-078011 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 24 | 18-MAR-2024 | APPEAR | 1 | Conforms |   | Approved | DPR | 15-APR-2024 |
| S24-078011 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 24 | 18-MAR-2024 | ASSAY | 1 | 97.1 | % label | Approved | RAK | 15-APR-2024 |
| S24-078011 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 24 | 18-MAR-2024 | ASSAY | 2 | 97.2 | % label | Approved | RAK | 15-APR-2024 |
| S24-078011 | ST-22-011 | LEV050-B90 | L22061 | 14-MAR-2022 | 25C/60RH | 24 | 18-MAR-2024 | IMP\_TOT | 1 | 0.92 | % w/w | Approved | MH | 15-APR-2024 |
| S22-094081 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | INITIAL | 0 | 04-APR-2022 | APPEAR | 1 | Conforms |   | Approved | MH | 02-MAY-2022 |
| S22-094081 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | INITIAL | 0 | 04-APR-2022 | ASSAY | 1 | 101.4 | % label | Approved | EL | 02-MAY-2022 |
| S22-094081 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | INITIAL | 0 | 04-APR-2022 | ASSAY | 2 | 101.1 | % label | Approved | EL | 02-MAY-2022 |
| S22-094081 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | INITIAL | 0 | 04-APR-2022 | IMP\_TOT | 1 | 0.23 | % w/w | Approved | RAK | 02-MAY-2022 |
| S22-188089 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 3 | 07-JUL-2022 | APPEAR | 1 | Conforms |   | Approved | MH | 01-AUG-2022 |
| S22-188089 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 3 | 07-JUL-2022 | ASSAY | 1 | 100.4 | % label | Approved | DPR | 01-AUG-2022 |
| S22-188089 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 3 | 07-JUL-2022 | ASSAY | 2 | 100.4 | % label | Approved | DPR | 01-AUG-2022 |
| S22-188089 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 3 | 07-JUL-2022 | IMP\_TOT | 1 | 0.22 | % w/w | Approved | DPR | 01-AUG-2022 |
| S22-186092 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 3 | 05-JUL-2022 | APPEAR | 1 | Conforms |   | Approved | DPR | 01-AUG-2022 |
| S22-186092 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 3 | 05-JUL-2022 | ASSAY | 1 | 99.3 | % label | Approved | EL | 01-AUG-2022 |
| S22-186092 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 3 | 05-JUL-2022 | ASSAY | 2 | 99.3 | % label | Approved | EL | 01-AUG-2022 |
| S22-186092 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 3 | 05-JUL-2022 | IMP\_TOT | 1 | 0.59 | % w/w | Approved | SV | 01-AUG-2022 |
| S22-279101 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 6 | 06-OCT-2022 | APPEAR | 1 | Conforms |   | Approved | RAK | 08-NOV-2022 |
| S22-279101 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 6 | 06-OCT-2022 | ASSAY | 1 | 100.0 | % label | Approved | DPR | 08-NOV-2022 |
| S22-279101 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 6 | 06-OCT-2022 | ASSAY | 2 | 99.9 | % label | Approved | DPR | 08-NOV-2022 |
| S22-279101 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 6 | 06-OCT-2022 | IMP\_TOT | 1 | 0.30 | % w/w | Approved | DPR | 08-NOV-2022 |
| S22-280116 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 6 | 07-OCT-2022 | APPEAR | 1 | Conforms |   | Approved | SV | 11-NOV-2022 |
| S22-280116 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 6 | 07-OCT-2022 | ASSAY | 1 | 98.3 | % label | Approved | TWB | 11-NOV-2022 |
| S22-280116 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 6 | 07-OCT-2022 | ASSAY | 2 | 97.9 | % label | Approved | TWB | 11-NOV-2022 |
| S22-280116 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 40C/75RH | 6 | 07-OCT-2022 | IMP\_TOT | 1 | 0.90 | % w/w | Approved | TWB | 11-NOV-2022 |
| S23-004027 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 9 | 04-JAN-2023 | APPEAR | 1 | Conforms |   | Approved | RAK | 30-JAN-2023 |
| S23-004027 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 9 | 04-JAN-2023 | ASSAY | 1 | 99.9 | % label | Approved | EL | 30-JAN-2023 |
| S23-004027 | ST-22-016 | LEV050-B90 | L22070 | 04-APR-2022 | 25C/60RH | 9 | 04-JAN-2023 | ASSAY | 2 | 100.1 | % label | Approved | EL | 30-JAN-2023 |

… (1,510 more rows in the original file)

## product\_table\_rev12.xlsx

[Open the file](inputs/product_table_rev12.xlsx) · Excel workbook, 7 KB

**Sheet: Products**

| PRODUCT\_CODE | DESCRIPTION | STRENGTH | PACK | STORAGE\_COND | EXPIRY\_M | TEST\_CODE | TEST\_NAME | UNIT | SPEC\_LOW | SPEC\_HIGH | CHANGE | LOQ | DECIMALS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LEV050-B90 | Levothyroxine Sodium Tablets USP | 50 mcg | HDPE bottle, 90 ct | 25C/60RH | 24 | ASSAY | Assay | % label | 95 | 105 | DOWN |   | 1 |
| LEV050-B90 | Levothyroxine Sodium Tablets USP | 50 mcg | HDPE bottle, 90 ct | 25C/60RH | 24 | IMP\_TOT | Total impurities | % w/w |   | 2 | UP | 0.05 | 2 |
| LEV050-B1000 | Levothyroxine Sodium Tablets USP | 50 mcg | HDPE bottle, 1000 ct | 25C/60RH | 24 | ASSAY | Assay | % label | 95 | 105 | DOWN |   | 1 |
| LEV050-B1000 | Levothyroxine Sodium Tablets USP | 50 mcg | HDPE bottle, 1000 ct | 25C/60RH | 24 | IMP\_TOT | Total impurities | % w/w |   | 2 | UP | 0.05 | 2 |
| LIS010-B90 | Lisinopril Tablets USP | 10 mg | HDPE bottle, 90 ct | 25C/60RH | 36 | ASSAY | Assay | % label | 90 | 110 | DOWN |   | 1 |
| LIS010-B90 | Lisinopril Tablets USP | 10 mg | HDPE bottle, 90 ct | 25C/60RH | 36 | IMP\_D | Related compound D | % w/w |   | 2 | UP | 0.05 | 2 |
| LIS010-B90 | Lisinopril Tablets USP | 10 mg | HDPE bottle, 90 ct | 25C/60RH | 36 | IMP\_TOT | Total impurities | % w/w |   | 3 | UP | 0.05 | 2 |
| LIS010-U100 | Lisinopril Tablets USP | 10 mg | PVC/PVDC unit-dose blister, 100 ct | 25C/60RH | 24 | ASSAY | Assay | % label | 90 | 110 | DOWN |   | 1 |
| LIS010-U100 | Lisinopril Tablets USP | 10 mg | PVC/PVDC unit-dose blister, 100 ct | 25C/60RH | 24 | IMP\_D | Related compound D | % w/w |   | 2 | UP | 0.05 | 2 |
| LIS010-U100 | Lisinopril Tablets USP | 10 mg | PVC/PVDC unit-dose blister, 100 ct | 25C/60RH | 24 | IMP\_TOT | Total impurities | % w/w |   | 3 | UP | 0.05 | 2 |
| MET500-B100 | Metformin Hydrochloride Tablets USP | 500 mg | HDPE bottle, 100 ct | 25C/60RH | 36 | ASSAY | Assay | % label | 95 | 105 | DOWN |   | 1 |
| MET500-B100 | Metformin Hydrochloride Tablets USP | 500 mg | HDPE bottle, 100 ct | 25C/60RH | 36 | IMP\_TOT | Total impurities | % w/w |   | 0.5 | UP | 0.05 | 2 |
| GUA100-S237 | Guaifenesin Oral Solution USP | 100 mg/5 mL | PET bottle, 237 mL | 25C/60RH | 24 | ASSAY | Assay | % label | 90 | 110 | EITHER |   | 1 |
| GUA100-S237 | Guaifenesin Oral Solution USP | 100 mg/5 mL | PET bottle, 237 mL | 25C/60RH | 24 | BENZ | Sodium benzoate | % label | 80 | 120 | DOWN |   | 1 |
| GUA100-S237 | Guaifenesin Oral Solution USP | 100 mg/5 mL | PET bottle, 237 mL | 25C/60RH | 24 | PH | pH | pH | 2.3 | 3 | EITHER |   | 2 |
| HYC010-T28 | Hydrocortisone Cream USP | 1% | Aluminum tube, 28.4 g | 25C/60RH | 24 | ASSAY | Assay | % label | 90 | 110 | DOWN |   | 1 |
| HYC010-T28 | Hydrocortisone Cream USP | 1% | Aluminum tube, 28.4 g | 25C/60RH | 24 | IMP\_TOT | Total impurities | % w/w |   | 2 | UP | 0.05 | 2 |
| HYC010-T28 | Hydrocortisone Cream USP | 1% | Aluminum tube, 28.4 g | 25C/60RH | 24 | VISC | Viscosity | cP | 20000 | 60000 | EITHER |   | 0 |
| LOR002-C30 | Lorazepam Oral Concentrate | 2 mg/mL | Amber glass bottle, 30 mL | 5C | 24 | ASSAY | Assay | % label | 90 | 110 | DOWN |   | 1 |
| LOR002-C30 | Lorazepam Oral Concentrate | 2 mg/mL | Amber glass bottle, 30 mL | 5C | 24 | IMP\_TOT | Total impurities | % w/w |   | 3 | UP | 0.05 | 2 |

**Sheet: Revisions**

| REV | DATE | CHANGED BY | CHANGE |
|---|---|---|---|
| 9 | 2024-02-05 | T. Collins | Added HYC010-T28 viscosity limits |
| 10 | 2025-01-13 | T. Collins | Annual check, no changes |
| 11 | 2025-09-15 | K. Jimenez | Added LIS010-U100 (unit-dose blister launch) |
| 12 | 2026-11-09 | K. Jimenez | Added CHANGE and LOQ columns per WI-QA-0417 Rev 3 |
