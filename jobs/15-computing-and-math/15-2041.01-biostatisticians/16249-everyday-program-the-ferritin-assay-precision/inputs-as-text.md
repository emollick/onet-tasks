# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HPD-FER-014\_DEVLOG\_F2608A.csv

[Open the file](inputs/HPD-FER-014_DEVLOG_F2608A.csv) · CSV table, 2 KB

| DEVNO | STUDYID | LOT | DATASET | SPECID | POOL | DAY | RUN | RUNID | REP | DEVDT | DESCRIPTION | DISPOSITION | ENTBY | CLOSEDT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DV-01 | HPD-FER-014 | F2608A | PREC |   | P5 | 3 | 1 | UT2207 | 2 | 2026-10-07 | P5 replicate 2 not reported; sample cup volume insufficient. Not repeated. | NOTE | TP | 2026-10-08 |
| DV-02 | HPD-FER-014 | F2608A | PREC |   |   | 7 | 2 | UT2224 |   | 2026-10-13 | Level 2 QC +3.4 SD on run 2. Run invalidated per SOP; reagent pack changed and all five pools repeated same day. | EXCLUDE | AT | 2026-10-14 |
| DV-03 | HPD-FER-014 | F2608A | PREC |   | P2 | 12 | 1 | UT2247 |   | 2026-10-20 | P2 and P3 aliquots loaded in each other's rack positions (confirmed by tube barcode image). Results for both pools in this run not usable. Run not repeated; no spare aliquots thawed. | EXCLUDE | TP | 2026-10-22 |
| DV-03 | HPD-FER-014 | F2608A | PREC |   | P3 | 12 | 1 | UT2247 |   | 2026-10-20 | P2 and P3 aliquots loaded in each other's rack positions (confirmed by tube barcode image). Results for both pools in this run not usable. Run not repeated; no spare aliquots thawed. | EXCLUDE | TP | 2026-10-22 |
| DV-04 | HPD-FER-014 | F2608A | MC | FC006 |   |   |   |   |   | 2026-10-13 | Gross hemolysis (3+) noted on receipt; specimen should have been rejected under protocol 5.3. Tested in error. | EXCLUDE | YC | 2026-11-06 |
| DV-05 | HPD-FER-014 | F2608A | MC | FC049 |   |   |   |   |   | 2026-10-22 | Comparator analyzer down for unscheduled probe service late morning. Comparator testing delayed; 4 h interval to be checked at analysis. | NOTE | AT | 2026-10-23 |
| DV-05 | HPD-FER-014 | F2608A | MC | FC050 |   |   |   |   |   | 2026-10-22 | Comparator analyzer down for unscheduled probe service late morning. Comparator testing delayed; 4 h interval to be checked at analysis. | NOTE | AT | 2026-10-23 |
| DV-05 | HPD-FER-014 | F2608A | MC | FC051 |   |   |   |   |   | 2026-10-22 | Comparator analyzer down for unscheduled probe service late morning. Comparator testing delayed; 4 h interval to be checked at analysis. | NOTE | AT | 2026-10-23 |
| DV-06 | HPD-FER-014 | F2608A | PREC |   | P4 | 15 | 2 | UT2262 |   | 2026-10-23 | P4 replicate difference 37.5 ng/mL exceeds screening limit. Investigated: no clot, bubble or pipetting error found. No assignable cause. | RETAIN | YC | 2026-10-27 |
| DV-07 | HPD-FER-014 | F2608A | MC | FC076 |   |   |   |   | 2 | 2026-10-27 | Candidate replicate 2 not reported; quantity not sufficient. | NOTE | TP | 2026-11-05 |
| DV-08 | HPD-FER-014 | F2608A | PREC |   | P1 | 18 | 1 | UT2275 | 1 | 2026-10-28 | P1 replicate 1 not reported; clot detection error on aspiration. Replicate 2 acceptable. | NOTE | TP | 2026-10-29 |
| DV-09 | HPD-FER-014 | F2608A | MC | FC108 |   |   |   |   |   | 2026-11-02 | Aliquot tube for candidate method labeled with wrong specimen number; identity cannot be established. | EXCLUDE | AT | 2026-11-06 |

## HPD-FER-014\_Data\_Specification\_v1.1.xlsx

[Open the file](inputs/HPD-FER-014_Data_Specification_v1.1.xlsx) · Excel workbook, 12 KB

**Sheet: Read me**

| HPD-FER-014 Data Specification, version 1.1 (September 14, 2026) |   |
|---|---|
| Item | Detail |
| Purpose | Layout of the data files released by the testing laboratory and of the analysis output returned to HPD. |
| Input files | HPD-FER-014\_PREC\_&lt;lot&gt;.csv, HPD-FER-014\_MC\_&lt;lot&gt;.csv, HPD-FER-014\_DEVLOG\_&lt;lot&gt;.csv. &lt;lot&gt; is the reagent lot number, e.g. F2608A. Comma-separated, UTF-8, one header row. Layout is the same for every lot. |
| Output file | HPD-FER-014\_RESULTS\_&lt;lot&gt;.xlsx, with the six sheets on the Output tab, named as shown, column names in row 1, columns in the order shown. |
| Log file | HPD-FER-014\_LOG\_&lt;lot&gt;.txt. Content per protocol section 9.5. |
| Dates | Dates are YYYY-MM-DD. Date-times are YYYY-MM-DDThh:mm, local time. |
| Revision | 1.0, August 31, 2026: first issue. 1.1, September 14, 2026: RUNID added to PREC and DEVLOG; EXCEPTIONS sheet added to output. |

**Sheet: PREC**

| Precision data (one row per pool, run and replicate) |   |   |   |
|---|---|---|---|
| Variable | Type | Description | Values |
| STUDYID | Char | Study identifier | HPD-FER-014 |
| LOT | Char | Reagent lot |   |
| POOL | Char | Serum pool | P1 to P5 |
| DAY | Num | Operating day | 1 to 20 |
| TESTDT | Date | Test date |   |
| RUN | Num | Run within day | 1, 2. A repeat run carries the number of the run it replaces |
| RUNID | Char | Laboratory run identifier, unique to each run performed | UTnnnn |
| RUNSTAT | Char | Run status after QC review | VALID, INVALID |
| REP | Num | Replicate within run | 1, 2 |
| TESTTM | Time | Time of result, hh:mm |   |
| RESULT | Num | Ferritin result | Blank if not reported |
| UNIT | Char | Unit | ng/mL |
| RESFL | Char | Result flag | NR = no result reported; otherwise blank |
| OPER | Char | Operator initials | TP, YC, AT |

**Sheet: MC**

| Method comparison data (one row per specimen, method and replicate) |   |   |   |
|---|---|---|---|
| Variable | Type | Description | Values |
| STUDYID | Char | Study identifier | HPD-FER-014 |
| LOT | Char | Reagent lot (candidate method) |   |
| SPECID | Char | Specimen number | FCnnn |
| SUBJID | Char | Subject number | 014-nnnn |
| SEX | Char | Sex | F, M |
| AGE | Num | Age in years at collection |   |
| COLLDT | Date | Collection date |   |
| METHOD | Char | Method | CAND = HPD Ferritin; COMP = comparator |
| REP | Num | Replicate | 1, 2 |
| TESTDTM | Date-time | Date and time of result |   |
| RESULT | Char | Ferritin result as reported | Number, or &lt;limit / &gt;limit when outside the measuring interval. Blank if not reported |
| UNIT | Char | Unit | ng/mL |
| COMMENT | Char | Laboratory comment | HEM = hemolysis grade; QNS = quantity not sufficient |

**Sheet: DEVLOG**

| Deviation log (one row per deviation and item affected) |   |   |   |
|---|---|---|---|
| A key left blank (POOL, DAY, RUN, RUNID, REP) means the entry applies to every value of that key. |   |   |   |
| Variable | Type | Description | Values |
| DEVNO | Char | Deviation number; may repeat when several items are affected | DV-nn |
| STUDYID | Char | Study identifier | HPD-FER-014 |
| LOT | Char | Reagent lot |   |
| DATASET | Char | Data file affected | PREC, MC |
| SPECID | Char | Specimen (MC only) |   |
| POOL | Char | Pool (PREC only) |   |
| DAY | Num | Operating day (PREC only) |   |
| RUN | Num | Run (PREC only) |   |
| RUNID | Char | Laboratory run identifier (PREC only) |   |
| REP | Num | Replicate |   |
| DEVDT | Date | Date of deviation |   |
| DESCRIPTION | Char | Description and outcome of investigation |   |
| DISPOSITION | Char | Effect on analysis | EXCLUDE = remove from analysis; RETAIN = investigated, result stands; NOTE = for information |
| ENTBY | Char | Initials of person entering |   |
| CLOSEDT | Date | Date closed |   |

**Sheet: Output**

| Analysis output workbook: sheets and columns |   |   |   |
|---|---|---|---|
| EXCEPTIONS has one row per excluded PREC result, per excluded MC specimen, and per replicate pair listed by the screen. Decimals are for display. |   |   |   |
| Sheet | Column | Content | Decimals |
| DISPOSITION | LOT | Reagent lot |   |
| DISPOSITION | DATASET | PREC or MC |   |
| DISPOSITION | POOL | Pool; blank for MC |   |
| DISPOSITION | CATEGORY | PREC: RECEIVED, INVRUN, DEVLOG, NORESULT, EVALUABLE. MC: RECEIVED, DEVLOG, REPSUBJ, INTERVAL, RANGE, EVALUABLE |   |
| DISPOSITION | N | Number of results (PREC) or specimens (MC). Show zero counts | 0 |
| PRECISION | LOT | Reagent lot |   |
| PRECISION | POOL | Pool, one row each |   |
| PRECISION | N | Evaluable results | 0 |
| PRECISION | NDAYS | Days with at least one evaluable result | 0 |
| PRECISION | NRUNS | Runs with at least one evaluable result | 0 |
| PRECISION | MEAN | Mean, ng/mL | 0.00 |
| PRECISION | SD\_R | SD, repeatability, ng/mL | 0.000 |
| PRECISION | CV\_R | %CV, repeatability | 0.00 |
| PRECISION | SD\_RUN | SD, between-run, ng/mL | 0.000 |
| PRECISION | CV\_RUN | %CV, between-run | 0.00 |
| PRECISION | SD\_DAY | SD, between-day, ng/mL | 0.000 |
| PRECISION | CV\_DAY | %CV, between-day | 0.00 |
| PRECISION | SD\_WL | SD, within-laboratory, ng/mL | 0.000 |
| PRECISION | CV\_WL | %CV, within-laboratory | 0.00 |
| PRECISION | DF\_R | Degrees of freedom, repeatability | 0.0 |
| PRECISION | LCL\_R | Lower 95% limit for SD\_R | 0.000 |
| PRECISION | UCL\_R | Upper 95% limit for SD\_R | 0.000 |
| PRECISION | DF\_WL | Degrees of freedom, within-laboratory | 0.0 |
| PRECISION | LCL\_WL | Lower 95% limit for SD\_WL | 0.000 |
| PRECISION | UCL\_WL | Upper 95% limit for SD\_WL | 0.000 |
| PRECISION | CRIT\_R | Repeatability criterion: MET / NOT MET |   |
| PRECISION | CRIT\_WL | Within-laboratory criterion: MET / NOT MET |   |
| METHCOMP | LOT | Reagent lot |   |
| METHCOMP | PARAM | One row each: N, SLOPE, INTERCEPT, PEARSON\_R, PCTDIFF\_MEAN, PCTDIFF\_SD, LOA\_LOWER, LOA\_UPPER |   |
| METHCOMP | ESTIMATE | Estimate | N 0; slope, intercept, r 0.0000; percent differences 0.00 |
| METHCOMP | SE | Jackknife standard error (slope, intercept) | As estimate |
| METHCOMP | LCL | Lower 95% limit (slope, intercept, PCTDIFF\_MEAN) | As estimate |
| METHCOMP | UCL | Upper 95% limit (slope, intercept, PCTDIFF\_MEAN) | As estimate |
| METHCOMP | CRIT | MET / NOT MET for N and SLOPE; otherwise blank |   |
| BIAS | LOT | Reagent lot |   |
| BIAS | MDL | Decision level, ng/mL: 15, 30, 300 | 0 |
| BIAS | BIAS | Bias, ng/mL | 0.000 |
| BIAS | SE | Jackknife standard error of bias | 0.000 |
| BIAS | LCL | Lower 95% limit of bias | 0.000 |
| BIAS | UCL | Upper 95% limit of bias | 0.000 |
| BIAS | PCTBIAS | Bias as % of decision level | 0.00 |
| BIAS | PCTLCL | Lower 95% limit, % | 0.00 |
| BIAS | PCTUCL | Upper 95% limit, % | 0.00 |
| BIAS | CRIT | MET / NOT MET |   |
| MC\_PAIRS | LOT | Reagent lot |   |
| MC\_PAIRS | SPECID | Specimen, one row for every specimen received |   |
| MC\_PAIRS | SUBJID | Subject |   |
| MC\_PAIRS | X | Comparator analysis value, ng/mL. Blank if any comparator replicate is outside the measuring interval | 0.000 |
| MC\_PAIRS | Y | Candidate analysis value, ng/mL. Blank if any candidate replicate is outside the measuring interval | 0.000 |
| MC\_PAIRS | DIFF | Y minus X; blank if either is blank | 0.000 |
| MC\_PAIRS | PCTDIFF | Percent difference; blank if either is blank | 0.00 |
| MC\_PAIRS | ANLFL | Y if evaluable, otherwise N |   |
| MC\_PAIRS | EXCLREAS | DEVLOG, REPSUBJ, INTERVAL or RANGE; blank if evaluable |   |
| EXCEPTIONS | LOT | Reagent lot |   |
| EXCEPTIONS | DATASET | PREC or MC |   |
| EXCEPTIONS | SPECID | Specimen (MC) |   |
| EXCEPTIONS | POOL | Pool (PREC) |   |

… (8 more rows in the original file)

## HPD-FER-014\_MC\_F2608A.csv

[Open the file](inputs/HPD-FER-014_MC_F2608A.csv) · CSV table, 43 KB

| STUDYID | LOT | SPECID | SUBJID | SEX | AGE | COLLDT | METHOD | REP | TESTDTM | RESULT | UNIT | COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HPD-FER-014 | F2608A | FC001 | 014-1001 | F | 37 | 2026-10-11 | CAND | 1 | 2026-10-13T09:48 | 412.2 | ng/mL |   |
| HPD-FER-014 | F2608A | FC001 | 014-1001 | F | 37 | 2026-10-11 | CAND | 2 | 2026-10-13T09:50 | 409.7 | ng/mL |   |
| HPD-FER-014 | F2608A | FC001 | 014-1001 | F | 37 | 2026-10-11 | COMP | 1 | 2026-10-13T11:11 | 390.5 | ng/mL |   |
| HPD-FER-014 | F2608A | FC001 | 014-1001 | F | 37 | 2026-10-11 | COMP | 2 | 2026-10-13T11:13 | 405.5 | ng/mL |   |
| HPD-FER-014 | F2608A | FC002 | 014-1088 | M | 61 | 2026-10-11 | CAND | 1 | 2026-10-13T09:32 | 26.31 | ng/mL |   |
| HPD-FER-014 | F2608A | FC002 | 014-1088 | M | 61 | 2026-10-11 | CAND | 2 | 2026-10-13T09:34 | 25.09 | ng/mL |   |
| HPD-FER-014 | F2608A | FC002 | 014-1088 | M | 61 | 2026-10-11 | COMP | 1 | 2026-10-13T09:07 | 24.1 | ng/mL |   |
| HPD-FER-014 | F2608A | FC002 | 014-1088 | M | 61 | 2026-10-11 | COMP | 2 | 2026-10-13T09:09 | 23.2 | ng/mL |   |
| HPD-FER-014 | F2608A | FC003 | 014-1177 | M | 75 | 2026-10-12 | CAND | 1 | 2026-10-13T09:31 | 150.0 | ng/mL |   |
| HPD-FER-014 | F2608A | FC003 | 014-1177 | M | 75 | 2026-10-12 | CAND | 2 | 2026-10-13T09:33 | 157.3 | ng/mL |   |
| HPD-FER-014 | F2608A | FC003 | 014-1177 | M | 75 | 2026-10-12 | COMP | 1 | 2026-10-13T09:05 | 151.5 | ng/mL |   |
| HPD-FER-014 | F2608A | FC003 | 014-1177 | M | 75 | 2026-10-12 | COMP | 2 | 2026-10-13T09:07 | 144.7 | ng/mL |   |
| HPD-FER-014 | F2608A | FC004 | 014-1011 | M | 82 | 2026-10-12 | CAND | 1 | 2026-10-13T15:52 | 301.4 | ng/mL |   |
| HPD-FER-014 | F2608A | FC004 | 014-1011 | M | 82 | 2026-10-12 | CAND | 2 | 2026-10-13T15:54 | 297.0 | ng/mL |   |
| HPD-FER-014 | F2608A | FC004 | 014-1011 | M | 82 | 2026-10-12 | COMP | 1 | 2026-10-13T12:44 | 299.7 | ng/mL |   |
| HPD-FER-014 | F2608A | FC004 | 014-1011 | M | 82 | 2026-10-12 | COMP | 2 | 2026-10-13T12:46 | 310.1 | ng/mL |   |
| HPD-FER-014 | F2608A | FC005 | 014-1106 | M | 66 | 2026-10-12 | CAND | 1 | 2026-10-13T14:14 | 16.97 | ng/mL |   |
| HPD-FER-014 | F2608A | FC005 | 014-1106 | M | 66 | 2026-10-12 | CAND | 2 | 2026-10-13T14:16 | 17.74 | ng/mL |   |
| HPD-FER-014 | F2608A | FC005 | 014-1106 | M | 66 | 2026-10-12 | COMP | 1 | 2026-10-13T11:54 | 14.9 | ng/mL |   |
| HPD-FER-014 | F2608A | FC005 | 014-1106 | M | 66 | 2026-10-12 | COMP | 2 | 2026-10-13T11:56 | 15.1 | ng/mL |   |
| HPD-FER-014 | F2608A | FC006 | 014-1075 | M | 77 | 2026-10-12 | CAND | 1 | 2026-10-13T14:53 | 34.10 | ng/mL | HEM 3+ |
| HPD-FER-014 | F2608A | FC006 | 014-1075 | M | 77 | 2026-10-12 | CAND | 2 | 2026-10-13T14:55 | 33.57 | ng/mL | HEM 3+ |
| HPD-FER-014 | F2608A | FC006 | 014-1075 | M | 77 | 2026-10-12 | COMP | 1 | 2026-10-13T12:10 | 31.9 | ng/mL | HEM 3+ |
| HPD-FER-014 | F2608A | FC006 | 014-1075 | M | 77 | 2026-10-12 | COMP | 2 | 2026-10-13T12:12 | 32.3 | ng/mL | HEM 3+ |
| HPD-FER-014 | F2608A | FC007 | 014-1100 | F | 42 | 2026-10-12 | CAND | 1 | 2026-10-13T08:56 | 21.42 | ng/mL |   |
| HPD-FER-014 | F2608A | FC007 | 014-1100 | F | 42 | 2026-10-12 | CAND | 2 | 2026-10-13T08:58 | 19.46 | ng/mL |   |
| HPD-FER-014 | F2608A | FC007 | 014-1100 | F | 42 | 2026-10-12 | COMP | 1 | 2026-10-13T11:18 | 19.9 | ng/mL |   |
| HPD-FER-014 | F2608A | FC007 | 014-1100 | F | 42 | 2026-10-12 | COMP | 2 | 2026-10-13T11:20 | 19.7 | ng/mL |   |
| HPD-FER-014 | F2608A | FC008 | 014-1099 | F | 40 | 2026-10-13 | CAND | 1 | 2026-10-13T12:01 | 80.00 | ng/mL |   |
| HPD-FER-014 | F2608A | FC008 | 014-1099 | F | 40 | 2026-10-13 | CAND | 2 | 2026-10-13T12:03 | 79.41 | ng/mL |   |
| HPD-FER-014 | F2608A | FC008 | 014-1099 | F | 40 | 2026-10-13 | COMP | 1 | 2026-10-13T14:44 | 73.1 | ng/mL |   |
| HPD-FER-014 | F2608A | FC008 | 014-1099 | F | 40 | 2026-10-13 | COMP | 2 | 2026-10-13T14:46 | 71.1 | ng/mL |   |
| HPD-FER-014 | F2608A | FC009 | 014-1059 | F | 44 | 2026-10-14 | CAND | 1 | 2026-10-14T11:54 | 7.09 | ng/mL |   |
| HPD-FER-014 | F2608A | FC009 | 014-1059 | F | 44 | 2026-10-14 | CAND | 2 | 2026-10-14T11:56 | 6.92 | ng/mL |   |
| HPD-FER-014 | F2608A | FC009 | 014-1059 | F | 44 | 2026-10-14 | COMP | 1 | 2026-10-14T14:41 | 5.9 | ng/mL |   |
| HPD-FER-014 | F2608A | FC009 | 014-1059 | F | 44 | 2026-10-14 | COMP | 2 | 2026-10-14T14:43 | 5.7 | ng/mL |   |
| HPD-FER-014 | F2608A | FC010 | 014-1079 | M | 31 | 2026-10-13 | CAND | 1 | 2026-10-14T12:46 | 744.4 | ng/mL |   |
| HPD-FER-014 | F2608A | FC010 | 014-1079 | M | 31 | 2026-10-13 | CAND | 2 | 2026-10-14T12:48 | 750.9 | ng/mL |   |
| HPD-FER-014 | F2608A | FC010 | 014-1079 | M | 31 | 2026-10-13 | COMP | 1 | 2026-10-14T10:45 | 783.6 | ng/mL |   |
| HPD-FER-014 | F2608A | FC010 | 014-1079 | M | 31 | 2026-10-13 | COMP | 2 | 2026-10-14T10:47 | 757.8 | ng/mL |   |
| HPD-FER-014 | F2608A | FC011 | 014-1149 | M | 74 | 2026-10-14 | CAND | 1 | 2026-10-14T09:45 | 37.10 | ng/mL |   |
| HPD-FER-014 | F2608A | FC011 | 014-1149 | M | 74 | 2026-10-14 | CAND | 2 | 2026-10-14T09:47 | 38.68 | ng/mL |   |
| HPD-FER-014 | F2608A | FC011 | 014-1149 | M | 74 | 2026-10-14 | COMP | 1 | 2026-10-14T10:27 | 38.5 | ng/mL |   |
| HPD-FER-014 | F2608A | FC011 | 014-1149 | M | 74 | 2026-10-14 | COMP | 2 | 2026-10-14T10:29 | 39.5 | ng/mL |   |
| HPD-FER-014 | F2608A | FC012 | 014-1034 | M | 24 | 2026-10-13 | CAND | 1 | 2026-10-14T14:57 | 336.3 | ng/mL |   |
| HPD-FER-014 | F2608A | FC012 | 014-1034 | M | 24 | 2026-10-13 | CAND | 2 | 2026-10-14T14:59 | 318.3 | ng/mL |   |
| HPD-FER-014 | F2608A | FC012 | 014-1034 | M | 24 | 2026-10-13 | COMP | 1 | 2026-10-14T11:33 | 277.6 | ng/mL |   |
| HPD-FER-014 | F2608A | FC012 | 014-1034 | M | 24 | 2026-10-13 | COMP | 2 | 2026-10-14T11:35 | 300.2 | ng/mL |   |
| HPD-FER-014 | F2608A | FC013 | 014-1017 | F | 37 | 2026-10-13 | CAND | 1 | 2026-10-14T08:49 | 737.7 | ng/mL |   |
| HPD-FER-014 | F2608A | FC013 | 014-1017 | F | 37 | 2026-10-13 | CAND | 2 | 2026-10-14T08:51 | 753.4 | ng/mL |   |
| HPD-FER-014 | F2608A | FC013 | 014-1017 | F | 37 | 2026-10-13 | COMP | 1 | 2026-10-14T11:12 | 704.7 | ng/mL |   |
| HPD-FER-014 | F2608A | FC013 | 014-1017 | F | 37 | 2026-10-13 | COMP | 2 | 2026-10-14T11:14 | 726.1 | ng/mL |   |
| HPD-FER-014 | F2608A | FC014 | 014-1136 | F | 55 | 2026-10-14 | CAND | 1 | 2026-10-14T10:10 | 28.50 | ng/mL |   |
| HPD-FER-014 | F2608A | FC014 | 014-1136 | F | 55 | 2026-10-14 | CAND | 2 | 2026-10-14T10:12 | 28.45 | ng/mL |   |
| HPD-FER-014 | F2608A | FC014 | 014-1136 | F | 55 | 2026-10-14 | COMP | 1 | 2026-10-14T10:59 | 28.9 | ng/mL |   |
| HPD-FER-014 | F2608A | FC014 | 014-1136 | F | 55 | 2026-10-14 | COMP | 2 | 2026-10-14T11:01 | 28.4 | ng/mL |   |
| HPD-FER-014 | F2608A | FC015 | 014-1157 | F | 52 | 2026-10-14 | CAND | 1 | 2026-10-15T12:57 | 57.23 | ng/mL |   |
| HPD-FER-014 | F2608A | FC015 | 014-1157 | F | 52 | 2026-10-14 | CAND | 2 | 2026-10-15T12:59 | 55.81 | ng/mL |   |
| HPD-FER-014 | F2608A | FC015 | 014-1157 | F | 52 | 2026-10-14 | COMP | 1 | 2026-10-15T14:25 | 57.6 | ng/mL |   |

… (453 more rows in the original file)

## HPD-FER-014\_PREC\_F2608A.csv

[Open the file](inputs/HPD-FER-014_PREC_F2608A.csv) · CSV table, 30 KB

| STUDYID | LOT | POOL | DAY | TESTDT | RUN | RUNID | RUNSTAT | REP | TESTTM | RESULT | UNIT | RESFL | OPER |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HPD-FER-014 | F2608A | P5 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 1 | 08:21 | 852.2 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P2 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 1 | 08:22 | 29.81 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P1 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 1 | 08:23 | 12.95 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P3 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 1 | 08:24 | 115.3 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P4 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 1 | 08:24 | 324.7 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P5 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 2 | 08:26 | 845.0 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P2 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 2 | 08:26 | 28.19 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P1 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 2 | 08:27 | 13.15 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P3 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 2 | 08:28 | 110.6 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P4 | 1 | 2026-10-05 | 1 | UT2201 | VALID | 2 | 08:29 | 316.2 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P5 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 1 | 13:13 | 810.9 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P3 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 1 | 13:14 | 116.6 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P2 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 1 | 13:15 | 29.61 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P1 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 1 | 13:16 | 13.53 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P4 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 1 | 13:18 | 312.5 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P5 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 2 | 13:18 | 829.4 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P3 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 2 | 13:19 | 113.6 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P2 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 2 | 13:20 | 28.77 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P1 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 2 | 13:21 | 13.01 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P4 | 1 | 2026-10-05 | 2 | UT2202 | VALID | 2 | 13:22 | 312.2 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P4 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 1 | 08:24 | 308.6 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P2 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 1 | 08:25 | 28.52 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P1 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 1 | 08:26 | 12.71 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P5 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 1 | 08:27 | 821.7 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P3 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 1 | 08:28 | 111.7 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P4 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 2 | 08:29 | 309.5 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P2 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 2 | 08:30 | 27.57 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P1 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 2 | 08:31 | 11.93 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P5 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 2 | 08:31 | 802.0 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P3 | 2 | 2026-10-06 | 1 | UT2204 | VALID | 2 | 08:32 | 118.3 | ng/mL |   | TP |
| HPD-FER-014 | F2608A | P3 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 1 | 13:32 | 106.3 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P4 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 1 | 13:33 | 298.9 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P2 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 1 | 13:34 | 29.50 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P5 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 1 | 13:35 | 829.1 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P1 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 1 | 13:35 | 12.80 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P3 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 2 | 13:36 | 112.2 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P4 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 2 | 13:37 | 302.2 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P2 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 2 | 13:38 | 29.42 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P5 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 2 | 13:39 | 847.2 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P1 | 2 | 2026-10-06 | 2 | UT2205 | VALID | 2 | 13:40 | 12.22 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P2 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 1 | 08:26 | 28.91 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P5 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 1 | 08:27 | 800.7 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P1 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 1 | 08:28 | 12.09 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P4 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 1 | 08:29 | 300.7 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P3 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 1 | 08:30 | 116.3 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P2 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 2 | 08:31 | 27.67 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P5 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 2 | 08:31 |   | ng/mL | NR | YC |
| HPD-FER-014 | F2608A | P1 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 2 | 08:32 | 12.56 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P4 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 2 | 08:33 | 311.3 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P3 | 3 | 2026-10-07 | 1 | UT2207 | VALID | 2 | 08:34 | 113.4 | ng/mL |   | YC |
| HPD-FER-014 | F2608A | P1 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 1 | 13:16 | 12.10 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P2 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 1 | 13:18 | 27.50 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P5 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 1 | 13:19 | 795.3 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P3 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 1 | 13:20 | 116.9 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P4 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 1 | 13:21 | 291.6 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P1 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 2 | 13:22 | 12.82 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P2 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 2 | 13:23 | 28.88 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P5 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 2 | 13:23 | 791.6 | ng/mL |   | AT |
| HPD-FER-014 | F2608A | P3 | 3 | 2026-10-07 | 2 | UT2208 | VALID | 2 | 13:24 | 114.7 | ng/mL |   | AT |

… (351 more rows in the original file)

## HPD-FER-014\_Protocol\_v2.0\_Sections\_5\_9.pdf

[Open the file](inputs/HPD-FER-014_Protocol_v2.0_Sections_5_9.pdf) · PDF, 48 KB

```
--- page 1 of 3 ---
HPD-FER-014 Protocol v2.0, extract of Sections 5 and 9. Confidential.
Page 1
Hollis Point Diagnostics, Inc.
Latham, New York
Clinical Performance Study Protocol: Extract of Sections 5 and 9
Protocol
HPD-FER-014
Title
Within-laboratory precision and method comparison of the HPD Ferritin chemiluminescent
immunoassay in human serum
Version / date
2.0 / August 28, 2026
Testing laboratory
Allenmoor Reference Laboratories, Inc., Clinical Studies Laboratory, Utica, New York
Reagent lots
F2608A (Lot 1), F2611A (Lot 2), F2611B (Lot 3). Each lot is tested and analyzed separately under the
same design.
5. Study design
5.1 Precision
Five human serum pools are tested on one analyzer over 20 operating days, two runs per day at least two hours
apart, two replicates per run (20 × 2 × 2, 80 results per pool per lot). The design follows CLSI EP05-A3. A run that
fails quality control is invalidated and repeated on the same day; the repeat takes the run number of the run it
replaces.
Table 5-1. Precision pools
Pool
Target ferritin, ng/mL
Preliminary repeatability SD, ng/mL
P1
12
0.40
P2
28
0.75
P3
110
2.4
P4
310
6.2
P5
820
19.5
5.2 Method comparison
At least 120 remnant serum specimens covering the measuring interval are tested in duplicate by the candidate
method (HPD Ferritin) and by the comparator (the testing laboratory's routine ferritin immunoassay), following CLSI
EP09c. The measuring interval is 5.0 to 1,000 ng/mL for the candidate and 3.0 to 1,650 ng/mL for the comparator.
Results beyond these limits are reported with “<” or “>”. Specimens are not diluted.
5.3 Specimen eligibility
One specimen per subject. Both methods are to be tested within 4 hours of each other. Specimens with gross
hemolysis, lipemia or icterus are rejected on receipt.
9. Statistical methods
9.1 General
Each reagent lot is analyzed on its own; lots are not pooled. Confidence intervals are two-sided 95%. Results are
carried at full precision and rounded only on output. Acceptance criteria are judged on unrounded values. Deviation
log entries with disposition EXCLUDE are removed from analysis. Entries marked RETAIN or NOTE do not remove
a result.

--- page 2 of 3 ---
HPD-FER-014 Protocol v2.0, extract of Sections 5 and 9. Confidential.
Page 2
9.2 Precision
Records excluded, each assigned to the first reason that applies: (1) result belongs to an invalidated run; (2)
deviation log entry with disposition EXCLUDE; (3) no result reported. Excluded and missing results are not imputed.
Replicate screen. Where both replicates of a run are evaluable, an absolute difference greater than 5.5 times the
preliminary repeatability SD (Table 5-1) is listed as an exception. The results stay in the analysis unless the
deviation log excludes them.
Model. For each pool, a fully nested random-effects model with day, run within day, and replicate within run:
yijk = μ + Di + Rj(i) + ek(ij)
Variance components are estimated by the analysis-of-variance method: the sequential (Type I) mean squares for
day, run within day and error are set equal to their expectations and solved. Because a few cells may be lost, the
coefficients of the expected mean squares are calculated from the actual cell counts. Any negative component is set
to zero after solving; the other components are not re-estimated.
Reported for each pool: number of results, days and runs; mean (arithmetic mean of all evaluable results); SD and
%CV for repeatability, between-run, between-day and within-laboratory precision. The within-laboratory variance is
the sum of the three components after any negative value has been set to zero. %CV = 100 × SD / mean.
Confidence intervals for the repeatability and within-laboratory SDs use the chi-square distribution. Repeatability
has the error degrees of freedom. Within-laboratory degrees of freedom are by Satterthwaite's approximation,
ν = (Σ cqMSq)2 / Σ [(cqMSq)2 / νq],
where Σ cqMSq is the reported within-laboratory variance written as a linear combination of the three mean squares.
A component set to zero contributes nothing to the coefficients cq. ν is not rounded.
9.3 Method comparison
Specimens excluded, each assigned to the first reason that applies:
1. Deviation log entry with disposition EXCLUDE.
2. Second or later specimen from the same subject. The specimen with the earliest collection date is kept.
3. More than 4 hours between the first replicate by the candidate and the first replicate by the comparator.
4. Any replicate by either method reported as below or above its measuring interval.
The remaining specimens are evaluable. At least 100 are required. The analysis value for each method is the mean
of its two replicates; if one replicate is missing, the single result is used.
Regression. Weighted Deming regression of candidate (y) on comparator (x), assuming proportional error with
equal coefficients of variation for the two methods (error ratio λ = 1). Start from the unweighted Deming fit. At each
step, with intercept a and slope b from the previous step,
di = yi − a − b xi;   Xi = xi + b di / (1 + b2);   Yi = yi − di / (1 + b2);   wi = 1 / [(Xi + Yi) / 2]2,
and a and b are re-estimated with weights wi. Iterate until neither changes by more than 10−8.
Bias at medical decision levels. At 15, 30 and 300 ng/mL, bias B = a + (b − 1) Xc, also expressed as a percentage
of Xc.
Standard errors and confidence intervals for the slope, the intercept and the bias at each decision level are by
the leave-one-specimen-out jackknife, repeating the full iterative fit each time: SE = √[ ((n − 1)/n) Σ (θ(i) − mean of
θ(i))2 ]. The interval is the full-sample estimate ± t0.975, n−2 × SE.
Supporting statistics. Pearson correlation; and percent difference, 100 × (y − x) / [(x + y)/2], summarized by its
mean with 95% CI (t distribution, n − 1 df), SD, and limits of agreement (mean ± 1.96 SD).

--- page 3 of 3 ---
HPD-FER-014 Protocol v2.0, extract of Sections 5 and 9. Confidential.
Page 3
9.4 Acceptance criteria
Characteristic
Criterion
Repeatability
P1: SD ≤ 0.60 ng/mL. P2 to P5: CV ≤ 3.5%
Within-laboratory precision
P1: SD ≤ 0.80 ng/mL. P2 to P5: CV ≤ 5.0%
Regression slope
95% CI lies entirely within 0.90 to 1.10
Bias at 15 ng/mL
95% CI lies entirely within ± 1.5 ng/mL
Bias at 30 and 300 ng/mL
95% CI of percent bias lies entirely within ± 10%
Precision criteria apply to the point estimates.
9.5 Programming
Data files and program output follow the HPD-FER-014 Data Specification. The analysis for a lot is produced by a
single program run from the files for that lot. The run log records the program name and version, the software and
package versions, the date and time of the run, the input files read, record counts read, excluded and analyzed, the
number of regression iterations, and any warnings.
Approval
Name
Role
Organization
Date signed
Regina Haddad
Director, Clinical Affairs
Hollis Point Diagnostics
Aug 28, 2026
Leticia Cooper
Senior Regulatory Scientist
Hollis Point Diagnostics
Aug 28, 2026
Marvin Patterson
Manager, Clinical Studies Laboratory
Allenmoor Reference Laboratories
Aug 31, 2026
Joe Jacobs
Principal Biostatistician
Allenmoor Reference Laboratories
Aug 31, 2026
Lori Reed
Quality Assurance
Allenmoor Reference Laboratories
Sep 1, 2026
```
