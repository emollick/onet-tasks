# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LIMS\_import\_layout.xlsx

[Open the file](inputs/LIMS_import_layout.xlsx) · Excel workbook, 6 KB

**Sheet: Layout**

| Point estimate import, layout PE-2 |   |   |   |   |
|---|---|---|---|---|
| CSV, header row, one row per test, columns in this order. Example is DC25-0388C from the old printout. |   |   |   |   |
| # | Column | Type | Content | Example |
| 1 | TEST\_ID | text | As in tests.csv | DC25-0388C |
| 2 | SPECIES | text | CD or PP | CD |
| 3 | ENDPOINT | text | REPRO or BIOMASS | REPRO |
| 4 | UNITS | text | As in tests.csv | % |
| 5 | CTRL\_MEAN | number | Control mean before smoothing. 1 decimal REPRO, 3 decimals BIOMASS | 23.9 |
| 6 | SMOOTHED | text | Y if smoothing changed any mean, otherwise N | Y |
| 7 | IC25\_Q | text | Qualifier for next column: =, &lt; or &gt; | = |
| 8 | IC25 | number | IC25 estimate, 3 significant figures. Tested concentration if &lt; or &gt; | 42.5 |
| 9 | IC25\_LCL\_Q | text | Qualifier for next column: =, &lt; or &gt; | = |
| 10 | IC25\_LCL | number | Lower 95% limit, 3 significant figures. Tested concentration if &lt; or &gt; | 35.2 |
| 11 | IC25\_UCL\_Q | text | Qualifier for next column: =, &lt; or &gt; | = |
| 12 | IC25\_UCL | number | Upper 95% limit, 3 significant figures. Tested concentration if &lt; or &gt; | 49.1 |
| 13 | IC50\_Q | text | Qualifier for next column: =, &lt; or &gt; | = |
| 14 | IC50 | number | IC50 estimate, 3 significant figures. Tested concentration if &lt; or &gt; | 74.8 |
| 15 | IC50\_LCL\_Q | text | Qualifier for next column: =, &lt; or &gt; | = |
| 16 | IC50\_LCL | number | Lower 95% limit, 3 significant figures. Tested concentration if &lt; or &gt; | 57.2 |
| 17 | IC50\_UCL\_Q | text | Qualifier for next column: =, &lt; or &gt; | = |
| 18 | IC50\_UCL | number | Upper 95% limit, 3 significant figures. Tested concentration if &lt; or &gt; | 89.3 |
| 19 | TUC\_Q | text | Qualifier for next column: =, &lt; or &gt;. Blank for REF | = |
| 20 | TUC | number | Chronic toxic units, 100 / IC25 from the unrounded IC25 (or the &lt; / &gt; value), 1 decimal. Blank for REF | 2.4 |
| 21 | TAC | text | PASS or FAIL | PASS |
| 22 | TAC\_REASON | text | Criterion or criteria missed, with the value. Blank if PASS |   |
| 23 | N\_BOOT | integer | Resamples used | 1000 |
| 24 | SEED | integer | Seed used | 11881 |
| 25 | PROG\_VER | text | Program name and version | LININT 2.1 |

## SOP\_DA-07\_ICp\_estimates.docx

[Open the file](inputs/SOP_DA-07_ICp_estimates.docx) · Word document, 39 KB

#### SOP DA-07 Inhibition Concentration (ICp) Estimates for Chronic Tests

| Prepared by                       | Approved by                | Effective  | Supersedes         |
|-----------------------------------|----------------------------|------------|--------------------|
| Samuel Harper, Technical Director | Brenda Johnson, QA Manager | 2026-08-03 | Rev. 4, 2019-02-11 |

##### 1. Scope

Covers the IC25 and IC50 reported for Ceriodaphnia dubia survival and reproduction tests and fathead minnow (Pimephales promelas) larval survival and growth tests. The method is the linear interpolation method in EPA-821-R-02-013, Appendix M. Hypothesis test endpoints (NOEC, LOEC) are in SOP DA-05.

##### 2. Response for each replicate

- C. dubia reproduction: total live young per female over the test. A female that dies is kept, with the young she produced before death (zero if none). Males and lost cups are left out.

- Fathead growth: net dry weight in the pan divided by the number of fish loaded in that chamber (biomass), in mg. A chamber with no survivors has a biomass of 0. Lost chambers are left out.

- All concentrations are used, including those with significant or complete mortality.

- The control is the one set in the same water as the dilution water. If a second control was run, it is for water quality review only and is not part of the calculation.

##### 3. Point estimate

- Average the replicates at each concentration.

- Smooth the means so that they never increase with concentration. Adjacent means that are out of order are pooled, weighted by number of replicates, and pooling is repeated until the whole series is non-increasing. The control is included in the smoothing.

- Interpolate linearly on the arithmetic concentration scale, between the two adjacent concentrations that bracket a p percent reduction from the smoothed control mean. The control is concentration 0.

##### 4. Confidence limits

- Bootstrap with 1,000 resamples. Within each concentration, control included, resample the replicates with replacement, keeping the original number of replicates.

- Repeat all of section 3, smoothing included, on each resample.

- Put the 1,000 estimates in order. The 95% limits are the 25th and the 975th.

- A resample that does not reach a p percent reduction is kept and ranks above every estimate that does. It is never dropped.

- Set and record the seed. The same data and seed must give the same limits, whichever other tests are in the run.

##### 5. Results outside the tested range

- If the smoothed response at the highest concentration is still above the p percent reduction level, report "\> highest concentration tested".

- If the estimate falls between the control and the lowest concentration, report "\< lowest concentration tested".

- The same two rules apply to each confidence limit by itself. Limits are reported even when the estimate is a "\<" or "\>" value.

- Chronic toxic units (TUc) are 100 / IC25 for effluents. The qualifier turns around: IC25 \> 100% is TUc \< 1.0, and IC25 \< 6.25% is TUc \> 16.0.

##### 6. Test acceptability criteria (TAC)

Checked on the control used in the calculation.

| Test     | Criterion                                                     | Limit           |
|----------|---------------------------------------------------------------|-----------------|
| C. dubia | Adult survival in the control (males count, lost cups do not) | 80% or more     |
| C. dubia | Mean young per surviving female                               | 15 or more      |
| C. dubia | Surviving females with three or more broods                   | 60% or more     |
| Fathead  | Survival in the control, all chambers together                | 80% or more     |
| Fathead  | Dry weight per surviving fish, mean of the chambers           | 0.25 mg or more |

Estimates are still calculated for a test that fails, and the test is marked FAIL. QA decides on release and retest.

##### 7. Acceptance of calculation software

Before use, software is run on at least five earlier tests with results on file. It is accepted when:

- smoothed means and point estimates agree with the filed results to the fourth decimal (a difference of 0.0001 is allowed for rounding);

- each confidence limit is within 10% of the filed limit, since the random numbers will differ;

- every "\<" or "\>" result matches. The old program did not flag "\<" and printed the interpolated value; compare after applying section 5.

The comparison is filed with the program version and date.

##### Revision history

| Rev. | Date       | Change                                                                                                            |
|------|------------|-------------------------------------------------------------------------------------------------------------------|
| 5    | 2026-08-03 | LININT retired. Software requirement made general. Section 5 rule for "\<" results added. Seed requirement added. |
| 4    | 2019-02-11 | Biomass endpoint wording. Receiving water controls.                                                               |
| 3    | 2014-06-30 | Resamples raised from 80 to 1,000.                                                                                |

## cdubia\_repro.csv

[Open the file](inputs/cdubia_repro.csv) · CSV table, 25 KB

| TEST\_ID | CONC | CTRL\_WATER | REP | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | BROODS | STATUS | DEATH\_DAY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DC25-0388C | 0 | LAB | 1 | 0 | 0 | 5 | 0 | 8 | 14 |   |   | 3 | A |   |
| DC25-0388C | 0 | LAB | 2 | 0 | 0 | 4 | 0 | 11 |   |   |   | 2 | D | 5 |
| DC25-0388C | 0 | LAB | 3 | 0 | 0 | 4 | 0 | 10 | 11 |   |   | 3 | A |   |
| DC25-0388C | 0 | LAB | 4 | 0 | 0 | 5 | 0 | 10 | 15 |   |   | 3 | A |   |
| DC25-0388C | 0 | LAB | 5 | 0 | 0 | 5 | 0 | 6 | 13 |   |   | 3 | A |   |
| DC25-0388C | 0 | LAB | 6 | 0 | 0 | 3 | 0 | 11 | 11 |   |   | 3 | A |   |
| DC25-0388C | 0 | LAB | 7 | 0 | 0 | 2 | 0 | 15 | 8 |   |   | 3 | A |   |
| DC25-0388C | 0 | LAB | 8 | 0 | 0 | 8 | 0 | 12 |   |   |   | 2 | D | 5 |
| DC25-0388C | 0 | LAB | 9 | 0 | 0 | 4 | 0 | 9 | 9 |   |   | 3 | A |   |
| DC25-0388C | 0 | LAB | 10 | 0 | 0 | 7 | 0 | 12 | 7 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 1 | 0 | 0 | 7 | 0 | 12 | 12 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 2 | 0 | 0 | 4 | 0 | 7 | 7 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 3 | 0 | 0 | 4 | 0 | 8 | 0 |   |   | 2 | A |   |
| DC25-0388C | 6.25 |   | 4 | 0 | 0 | 6 | 0 | 12 | 13 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 5 | 0 | 0 | 7 | 0 | 10 | 17 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 6 | 0 | 0 | 4 | 0 | 8 | 12 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 7 | 0 | 0 | 5 | 0 | 8 | 10 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 8 | 0 | 0 | 7 | 0 | 15 | 19 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 9 | 0 | 0 | 8 | 0 | 10 | 18 |   |   | 3 | A |   |
| DC25-0388C | 6.25 |   | 10 | 0 | 0 | 4 | 0 | 6 | 16 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 1 | 0 | 0 | 1 | 0 | 11 | 12 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 2 | 0 | 0 | 1 | 0 | 7 | 12 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 3 | 0 | 0 | 4 | 0 | 11 | 9 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 4 | 0 | 0 | 5 | 0 | 10 | 13 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 5 | 0 | 0 | 5 | 0 | 10 | 0 |   |   | 2 | A |   |
| DC25-0388C | 12.5 |   | 6 | 0 | 0 | 4 | 0 | 8 | 14 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 7 | 0 | 0 | 7 | 0 | 13 | 0 |   |   | 2 | A |   |
| DC25-0388C | 12.5 |   | 8 | 0 | 0 | 5 | 0 | 11 | 16 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 9 | 0 | 0 | 5 | 0 | 13 | 13 |   |   | 3 | A |   |
| DC25-0388C | 12.5 |   | 10 | 0 | 0 | 4 | 0 | 9 | 12 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 1 | 0 | 0 | 3 | 0 | 9 | 15 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 2 | 0 | 0 | 1 | 0 | 5 | 11 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 3 | 0 | 0 | 3 | 0 | 12 | 12 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 4 | 0 | 0 | 6 | 0 | 8 | 16 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 5 | 0 | 0 | 4 | 0 | 9 | 12 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 6 | 0 | 0 | 4 | 0 | 6 | 12 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 7 | 0 | 0 | 5 | 0 | 7 | 12 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 8 | 0 | 0 | 4 | 0 | 11 | 12 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 9 | 0 | 0 | 7 | 0 | 10 | 20 |   |   | 3 | A |   |
| DC25-0388C | 25 |   | 10 | 0 | 0 | 6 | 0 | 9 | 18 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 1 | 0 | 0 | 3 | 0 | 6 | 7 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 2 | 0 | 0 | 3 | 0 | 6 | 0 |   |   | 2 | A |   |
| DC25-0388C | 50 |   | 3 | 0 | 0 | 3 | 0 | 7 | 0 |   |   | 2 | A |   |
| DC25-0388C | 50 |   | 4 | 0 | 0 | 2 | 0 | 5 | 9 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 5 | 0 | 0 | 2 | 0 | 7 | 12 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 6 | 0 | 0 | 5 | 0 | 6 | 8 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 7 | 0 | 0 | 3 | 0 | 8 | 10 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 8 | 0 | 0 | 4 | 0 | 4 | 11 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 9 | 0 | 0 | 4 | 0 | 7 | 6 |   |   | 3 | A |   |
| DC25-0388C | 50 |   | 10 | 0 | 0 | 0 | 0 | 7 | 11 |   |   | 2 | A |   |
| DC25-0388C | 100 |   | 1 | 0 | 0 | 1 | 0 | 3 | 4 |   |   | 3 | A |   |
| DC25-0388C | 100 |   | 2 | 0 | 0 | 1 | 0 | 5 | 6 |   |   | 3 | D | 6 |
| DC25-0388C | 100 |   | 3 | 0 | 0 | 2 | 0 | 3 | 6 |   |   | 3 | A |   |
| DC25-0388C | 100 |   | 4 | 0 | 0 | 2 | 0 | 5 | 7 |   |   | 3 | D | 6 |
| DC25-0388C | 100 |   | 5 | 0 | 0 | 2 | 0 | 3 | 5 |   |   | 3 | A |   |
| DC25-0388C | 100 |   | 6 | 0 | 0 | 3 | 0 | 5 | 8 |   |   | 3 | D | 6 |
| DC25-0388C | 100 |   | 7 | 0 | 0 | 1 | 0 | 2 | 5 |   |   | 3 | A |   |
| DC25-0388C | 100 |   | 8 | 0 | 0 | 0 | 0 |   |   |   |   | 0 | D | 4 |
| DC25-0388C | 100 |   | 9 | 0 | 0 | 0 | 0 | 4 |   |   |   | 1 | D | 5 |

… (611 more rows in the original file)

## export\_notes.txt

[Open the file](inputs/export_notes.txt) · text, 2 KB

```
BENCH EXPORT - FIELD NOTES                         W. Esposito, rev 2026-08-07
==============================================================================
Three CSVs come out of the LIMS export button every month. Same names, same
columns every time. This pull has two batches in tests.csv:
   JUL26  = July 2026 tests, to be reported
   CHECK  = six older tests, data re-keyed from the bench sheets so there is
            something to compare to the old printouts

tests.csv - one row per test
  TEST_ID      lab number. Ends in C (Ceriodaphnia) or F (fathead)
  BATCH        export batch
  SPECIES      CD = Ceriodaphnia dubia, PP = Pimephales promelas
  MATERIAL     EFF = effluent, REF = reference toxicant (NaCl)
  UNITS        units of CONC for that test: % effluent, or g/L
  DIL_WATER    dilution water. LAB = moderately hard synthetic,
               RW = receiving water collected upstream
  ANALYST      JBR J. Brooks, NT N. Turner, YR Y. Russell
  REMARKS      free text from the bench sheet

cdubia_repro.csv - one row per cup
  CONC         0 = control
  CTRL_WATER   control rows only: which water that control is (LAB or RW)
  REP          cup 1-10
  D1..D8       live young counted that day. Blank = no count made (test ended,
               or the adult was already dead or the cup lost)
  BROODS       number of broods released
  STATUS       A = adult alive at end, D = adult died, M = male, L = lost cup
  DEATH_DAY    day the adult was found dead

fathead_growth.csv - one row per chamber
  REP          chamber A-D
  N_START      fish actually loaded (target is 10)
  N_SURV       live fish at end, all go in the pan
  PAN_TARE_MG, PAN_GROSS_MG   pan empty / pan + dried fish, mg
               Both blank when there was nothing left to weigh
  STATUS       A = ok, L = lost (no usable weight)

Number of concentrations is nearly always 5 + control but we have run 6 and 7
for a couple of permits, and the series itself changes by permit.
```

## fathead\_growth.csv

[Open the file](inputs/fathead_growth.csv) · CSV table, 8 KB

| TEST\_ID | CONC | CTRL\_WATER | REP | N\_START | N\_SURV | PAN\_TARE\_MG | PAN\_GROSS\_MG | STATUS |
|---|---|---|---|---|---|---|---|---|
| DC25-0388F | 0 | LAB | A | 10 | 10 | 26.52 | 32.23 | A |
| DC25-0388F | 0 | LAB | B | 10 | 9 | 27.64 | 31.67 | A |
| DC25-0388F | 0 | LAB | C | 10 | 10 | 25.30 | 30.22 | A |
| DC25-0388F | 0 | LAB | D | 10 | 9 | 23.66 | 28.41 | A |
| DC25-0388F | 6.25 |   | A | 10 | 10 | 25.05 | 30.90 | A |
| DC25-0388F | 6.25 |   | B | 10 | 10 | 23.74 | 30.05 | A |
| DC25-0388F | 6.25 |   | C | 10 | 9 | 25.89 | 30.36 | A |
| DC25-0388F | 6.25 |   | D | 10 | 10 | 24.03 | 29.02 | A |
| DC25-0388F | 12.5 |   | A | 10 | 9 | 26.93 | 31.21 | A |
| DC25-0388F | 12.5 |   | B | 10 | 10 | 25.50 | 31.35 | A |
| DC25-0388F | 12.5 |   | C | 10 | 10 | 25.00 | 30.45 | A |
| DC25-0388F | 12.5 |   | D | 10 | 10 | 26.97 | 31.51 | A |
| DC25-0388F | 25 |   | A | 10 | 9 | 26.92 | 31.26 | A |
| DC25-0388F | 25 |   | B | 10 | 10 | 24.92 | 29.54 | A |
| DC25-0388F | 25 |   | C | 10 | 9 | 26.82 | 31.25 | A |
| DC25-0388F | 25 |   | D | 10 | 10 | 26.46 | 31.76 | A |
| DC25-0388F | 50 |   | A | 10 | 9 | 26.62 | 30.84 | A |
| DC25-0388F | 50 |   | B | 10 | 10 | 24.90 | 29.24 | A |
| DC25-0388F | 50 |   | C | 10 | 9 | 26.69 | 30.75 | A |
| DC25-0388F | 50 |   | D | 10 | 10 | 27.45 | 32.50 | A |
| DC25-0388F | 100 |   | A | 10 | 7 | 27.20 | 30.12 | A |
| DC25-0388F | 100 |   | B | 10 | 10 | 27.02 | 31.21 | A |
| DC25-0388F | 100 |   | C | 10 | 9 | 24.34 | 27.63 | A |
| DC25-0388F | 100 |   | D | 10 | 8 | 26.95 | 29.94 | A |
| DC25-0647F | 0 | LAB | A | 10 | 10 | 26.38 | 32.58 | A |
| DC25-0647F | 0 | LAB | B | 10 | 10 | 25.35 | 30.26 | A |
| DC25-0647F | 0 | LAB | C | 10 | 10 | 26.72 | 31.86 | A |
| DC25-0647F | 0 | LAB | D | 10 | 10 | 24.16 | 29.17 | A |
| DC25-0647F | 6.25 |   | A | 10 | 10 | 25.04 | 30.78 | A |
| DC25-0647F | 6.25 |   | B | 10 | 10 | 27.60 | 32.55 | A |
| DC25-0647F | 6.25 |   | C | 10 | 10 | 24.11 | 29.27 | A |
| DC25-0647F | 6.25 |   | D | 10 | 10 | 25.53 | 30.54 | A |
| DC25-0647F | 12.5 |   | A | 10 | 10 | 24.73 | 29.53 | A |
| DC25-0647F | 12.5 |   | B | 9 | 9 | 23.61 | 28.31 | A |
| DC25-0647F | 12.5 |   | C | 10 | 10 | 24.14 | 28.97 | A |
| DC25-0647F | 12.5 |   | D | 10 | 10 | 23.98 | 28.55 | A |
| DC25-0647F | 25 |   | A | 10 | 10 | 25.92 | 30.32 | A |
| DC25-0647F | 25 |   | B | 10 | 9 | 24.37 | 28.45 | A |
| DC25-0647F | 25 |   | C | 10 | 10 | 26.92 | 30.74 | A |
| DC25-0647F | 25 |   | D | 10 | 9 | 26.00 | 30.11 | A |
| DC25-0647F | 50 |   | A | 10 | 9 | 25.97 | 28.74 | A |
| DC25-0647F | 50 |   | B | 10 | 8 | 26.91 | 29.46 | A |
| DC25-0647F | 50 |   | C | 10 | 9 | 25.89 | 29.24 | A |
| DC25-0647F | 50 |   | D | 10 | 8 | 24.99 | 27.88 | A |
| DC25-0647F | 100 |   | A | 10 | 0 |   |   | A |
| DC25-0647F | 100 |   | B | 10 | 0 |   |   | A |
| DC25-0647F | 100 |   | C | 10 | 0 |   |   | A |
| DC25-0647F | 100 |   | D | 10 | 0 |   |   | A |
| DC26-0699F | 0 | LAB | A | 10 | 10 | 23.66 | 29.25 | A |
| DC26-0699F | 0 | LAB | B | 10 | 10 | 26.26 | 31.53 | A |
| DC26-0699F | 0 | LAB | C | 10 | 9 | 26.11 | 30.40 | A |
| DC26-0699F | 0 | LAB | D | 10 | 10 | 26.19 | 31.88 | A |
| DC26-0699F | 0.5 |   | A | 10 | 10 | 25.53 | 30.91 | A |
| DC26-0699F | 0.5 |   | B | 10 | 10 | 23.63 | 28.61 | A |
| DC26-0699F | 0.5 |   | C | 10 | 10 | 27.36 | 33.03 | A |
| DC26-0699F | 0.5 |   | D | 10 | 10 | 25.46 | 30.72 | A |
| DC26-0699F | 1 |   | A | 10 | 10 | 27.46 | 33.29 | A |
| DC26-0699F | 1 |   | B | 10 | 9 | 26.94 | 32.07 | A |
| DC26-0699F | 1 |   | C | 10 | 10 | 24.62 | 29.83 | A |

… (161 more rows in the original file)

## old\_program\_printouts.txt

[Open the file](inputs/old_program_printouts.txt) · text, 8 KB

```
==========================================================================
LININT v2.1   LINEAR INTERPOLATION ESTIMATE (ICp)        Duck Creek Aq Tox
==========================================================================
Run date      : 06/18/2025          Data file : 250388C.DAT
Test ID       : DC25-0388C
Material      : Village of Harlow Run WWTP Outfall 001
Test dates    : 2025-06-10 to 2025-06-16
Species       : Ceriodaphnia dubia
Endpoint      : Reproduction, young per female
Conc. units   : %

 Conc   Number      Conc.     Response      Std.      Pooled
  ID     Reps       %           Mean        Dev.    Resp. Mean
 -------------------------------------------------------------
   1      10       0.000      23.9000     4.1218      25.7500
   2      10       6.250      27.6000     8.7331      25.7500
   3      10      12.500      24.5000     5.2122      25.7000
   4      10      25.000      26.9000     5.6065      25.7000
   5      10      50.000      16.6000     4.1419      16.6000
   6      10     100.000       9.1000     4.6774       9.1000
 -------------------------------------------------------------

Resamples: 1000     Random seed: 11881

   p     ICp est.    Lower 95%   Upper 95%   Resamples > high conc
  25     42.5481      35.1774     49.0672          0
  50     74.8333      57.2222     89.2578          4


==========================================================================
LININT v2.1   LINEAR INTERPOLATION ESTIMATE (ICp)        Duck Creek Aq Tox
==========================================================================
Run date      : 06/20/2025          Data file : 250388F.DAT
Test ID       : DC25-0388F
Material      : Village of Harlow Run WWTP Outfall 001
Test dates    : 2025-06-10 to 2025-06-17
Species       : Pimephales promelas
Endpoint      : Growth, dry biomass per original fish (mg)
Conc. units   : %

 Conc   Number      Conc.     Response      Std.      Pooled
  ID     Reps       %           Mean        Dev.    Resp. Mean
 -------------------------------------------------------------
   1       4       0.000       0.4852     0.0690       0.5129
   2       4       6.250       0.5405     0.0829       0.5129
   3       4      12.500       0.5030     0.0742       0.5030
   4       4      25.000       0.4672     0.0434       0.4672
   5       4      50.000       0.4417     0.0437       0.4417
   6       4     100.000       0.3348     0.0584       0.3348
 -------------------------------------------------------------

Resamples: 1000     Random seed: 11985

   p     ICp est.    Lower 95%   Upper 95%   Resamples > high conc
  25     76.6793      54.2730       > 100         43
  50       > 100        > 100       > 100       1000


==========================================================================
LININT v2.1   LINEAR INTERPOLATION ESTIMATE (ICp)        Duck Creek Aq Tox
==========================================================================
Run date      : 08/28/2025          Data file : 250512C.DAT
Test ID       : DC25-0512C
Material      : Tri-Creek Regional Sewer District Outfall 002
Test dates    : 2025-08-19 to 2025-08-26
Species       : Ceriodaphnia dubia
Endpoint      : Reproduction, young per female
Conc. units   : %

 Conc   Number      Conc.     Response      Std.      Pooled
  ID     Reps       %           Mean        Dev.    Resp. Mean
 -------------------------------------------------------------
   1       9       0.000      21.7778     8.8286      26.8684
   2      10       6.250      28.6000     4.1419      26.8684
   3      10      12.500      29.4000     5.2957      26.8684
   4       9      25.000      27.2222     3.8333      26.8684
   5      10      50.000      17.1000     3.8715      17.1000
   6      10     100.000       8.0000     2.4037       8.0000
 -------------------------------------------------------------

Resamples: 1000     Random seed: 12075

   p     ICp est.    Lower 95%   Upper 95%   Resamples > high conc
  25     42.1909      36.9657     48.1784          0
  50     70.1417      57.8436     78.2759          0


==========================================================================
LININT v2.1   LINEAR INTERPOLATION ESTIMATE (ICp)        Duck Creek Aq Tox
==========================================================================
Run date      : 10/17/2025          Data file : 250647F.DAT
Test ID       : DC25-0647F
Material      : Ballard Street Foods Outfall 001
Test dates    : 2025-10-07 to 2025-10-14
Species       : Pimephales promelas
Endpoint      : Growth, dry biomass per original fish (mg)
Conc. units   : %

 Conc   Number      Conc.     Response      Std.      Pooled
  ID     Reps       %           Mean        Dev.    Resp. Mean
 -------------------------------------------------------------
   1       4       0.000       0.5315     0.0597       0.5315
   2       4       6.250       0.5215     0.0361       0.5215
   3       4      12.500       0.4856     0.0271       0.4856
   4       4      25.000       0.4102     0.0237       0.4102
   5       4      50.000       0.2890     0.0337       0.2890
   6       4     100.000       0.0000     0.0000       0.0000
 -------------------------------------------------------------

Resamples: 1000     Random seed: 12184

   p     ICp est.    Lower 95%   Upper 95%   Resamples > high conc
  25     27.3969      19.4882     33.2972          0
  50     54.0225      47.3673     59.2262          0


==========================================================================
LININT v2.1   LINEAR INTERPOLATION ESTIMATE (ICp)        Duck Creek Aq Tox
==========================================================================
Run date      : 02/18/2026          Data file : 260093C.DAT
Test ID       : DC26-0093C
Material      : City of Millgrove WPCF Outfall 001
Test dates    : 2026-02-10 to 2026-02-16
Species       : Ceriodaphnia dubia
Endpoint      : Reproduction, young per female
Conc. units   : %

 Conc   Number      Conc.     Response      Std.      Pooled
  ID     Reps       %           Mean        Dev.    Resp. Mean
 -------------------------------------------------------------
   1      10       0.000      25.1000     4.5080      26.6000
   2      10      20.000      28.1000     6.0636      26.6000
   3      10      40.000      24.6000     4.5995      26.2000
   4      10      60.000      27.1000     4.7481      26.2000
   5      10      80.000      26.9000     3.5730      26.2000
   6      10     100.000      23.4000     6.5693      23.4000
 -------------------------------------------------------------

Resamples: 1000     Random seed: 12276

   p     ICp est.    Lower 95%   Upper 95%   Resamples > high conc
  25       > 100      97.3437       > 100        936
  50       > 100        > 100       > 100       1000


==========================================================================
LININT v2.1   LINEAR INTERPOLATION ESTIMATE (ICp)        Duck Creek Aq Tox
==========================================================================
Run date      : 03/13/2026          Data file : 260118C.DAT
Test ID       : DC26-0118C
Material      : In-house reference toxicant NaCl
Test dates    : 2026-03-03 to 2026-03-10
Species       : Ceriodaphnia dubia
Endpoint      : Reproduction, young per female
Conc. units   : g/L

 Conc   Number      Conc.     Response      Std.      Pooled
  ID     Reps       g/L         Mean        Dev.    Resp. Mean
 -------------------------------------------------------------
   1      10       0.000      25.7000     6.8484      25.7000
   2      10       0.250      25.6000     3.7178      25.6000
   3      10       0.500      24.6000     5.5015      24.6000
   4      10       1.000      17.0000     6.9921      17.0000
   5      10       1.500       9.0000     4.3970       9.0000
   6      10       2.000       3.2000     2.9364       3.2000
 -------------------------------------------------------------

Resamples: 1000     Random seed: 12382

   p     ICp est.    Lower 95%   Upper 95%   Resamples > high conc
  25      0.8503       0.5838      1.0747          0
  50      1.2594       0.9771      1.3997          0

```

## tests.csv

[Open the file](inputs/tests.csv) · CSV table, 2 KB

| TEST\_ID | BATCH | CLIENT | OUTFALL | SPECIES | START\_DATE | END\_DATE | MATERIAL | UNITS | DIL\_WATER | ANALYST | REMARKS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DC25-0388C | CHECK | Village of Harlow Run WWTP | 001 | CD | 2025-06-10 | 2025-06-16 | EFF | % | LAB | NT |   |
| DC25-0388F | CHECK | Village of Harlow Run WWTP | 001 | PP | 2025-06-10 | 2025-06-17 | EFF | % | LAB | YR |   |
| DC25-0512C | CHECK | Tri-Creek Regional Sewer District | 002 | CD | 2025-08-19 | 2025-08-26 | EFF | % | LAB | JBR | Males identified at d5, see STATUS |
| DC25-0647F | CHECK | Ballard Street Foods | 001 | PP | 2025-10-07 | 2025-10-14 | EFF | % | LAB | YR | 12.5 B loaded with 9 fish |
| DC26-0093C | CHECK | City of Millgrove WPCF | 001 | CD | 2026-02-10 | 2026-02-16 | EFF | % | LAB | NT |   |
| DC26-0118C | CHECK | In-house reference toxicant | NaCl | CD | 2026-03-03 | 2026-03-10 | REF | g/L | LAB | JBR |   |
| DC26-0699C | JUL26 | In-house reference toxicant | NaCl | CD | 2026-07-07 | 2026-07-13 | REF | g/L | LAB | JBR |   |
| DC26-0699F | JUL26 | In-house reference toxicant | NaCl | PP | 2026-07-07 | 2026-07-14 | REF | g/L | LAB | YR | 8 g/L all dead by 24 h |
| DC26-0702C | JUL26 | Village of Harlow Run WWTP | 001 | CD | 2026-07-07 | 2026-07-14 | EFF | % | LAB | NT |   |
| DC26-0702F | JUL26 | Village of Harlow Run WWTP | 001 | PP | 2026-07-07 | 2026-07-14 | EFF | % | LAB | YR |   |
| DC26-0705C | JUL26 | City of Millgrove WPCF | 001 | CD | 2026-07-07 | 2026-07-14 | EFF | % | RW | JBR | Upstream RW used as diluent, LAB control also set |
| DC26-0705F | JUL26 | City of Millgrove WPCF | 001 | PP | 2026-07-07 | 2026-07-14 | EFF | % | RW | YR | Upstream RW used as diluent, LAB control also set |
| DC26-0711C | JUL26 | Dunmore Plating Co. | 003 | CD | 2026-07-14 | 2026-07-21 | EFF | % | LAB | NT | 100% all dead by 24 h |
| DC26-0711F | JUL26 | Dunmore Plating Co. | 003 | PP | 2026-07-14 | 2026-07-21 | EFF | % | LAB | YR | 100% all dead by d2 |
| DC26-0714C | JUL26 | Tri-Creek Regional Sewer District | 002 | CD | 2026-07-14 | 2026-07-21 | EFF | % | LAB | JBR | 50 rep 6 cup spilled at renewal d3 |
| DC26-0714F | JUL26 | Tri-Creek Regional Sewer District | 002 | PP | 2026-07-14 | 2026-07-21 | EFF | % | LAB | YR | 0 C loaded 9, 50 A loaded 11 |
| DC26-0720C | JUL26 | Ballard Street Foods | 001 | CD | 2026-07-21 | 2026-07-27 | EFF | % | LAB | NT | Low young across board, YCT lot 26-06 pulled |
| DC26-0720F | JUL26 | Ballard Street Foods | 001 | PP | 2026-07-21 | 2026-07-28 | EFF | % | LAB | YR |   |
| DC26-0723C | JUL26 | Orchard Fork Utilities | 001 | CD | 2026-07-21 | 2026-07-27 | EFF | % | LAB | JBR |   |
| DC26-0723F | JUL26 | Orchard Fork Utilities | 001 | PP | 2026-07-21 | 2026-07-28 | EFF | % | LAB | YR | 12.5 D pan dropped before gross wt |
