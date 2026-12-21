# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## analysis\_plan\_AP-2025-03.docx

[Open the file](inputs/analysis_plan_AP-2025-03.docx) · Word document, 39 KB

| **Plan no.**  | **AP-2025-03, version 1.1**              |
|---------------|------------------------------------------|
| Prepared by   | Lisa Papadakis, Director of Quality      |
| Clinical lead | Marisol Rodriguez, MD, Medical Director  |
| Approved      | Medical Advisory Committee, 24 June 2025 |

#### 1. Why we are doing this

Our in-center patients get epoetin alfa at nearly every treatment. Four clinics will switch to methoxy polyethylene glycol-epoetin beta (MPG-epoetin beta), given every two weeks, which takes most ESA injections off the nurses' treatment load. Before the other four clinics follow, the Medical Advisory Committee wants to know whether hemoglobin holds after the switch.

#### 2. Clinics

| **Code** | **Clinic**           | **Group**                     |
|----------|----------------------|-------------------------------|
| 01       | Capitol Hill         | Comparison (stays on epoetin) |
| 02       | Midwest City         | Pilot (switches)              |
| 03       | Edmond               | Comparison                    |
| 04       | Moore                | Pilot                         |
| 05       | Yukon                | Pilot                         |
| 06       | Norman               | Comparison                    |
| 07       | Del City             | Pilot                         |
| 08       | Northwest Expressway | Comparison                    |

Clinics volunteered for the pilot. They were not randomized.

#### 3. Periods

- **Baseline:** April to June 2025.

- **Switch:** week of 7 July 2025, all pilot clinics.

- **Transition:** July to September 2025. Doses are still being adjusted. Show these months in trends, but leave them out of the comparison.

- **Evaluation:** October to December 2025.

#### 4. Who is counted

Eligible patients meet all of these:

- on census and dialyzing in-center on 30 June 2025

- on epoetin alfa on 30 June 2025

- first treatment with us on or before 1 January 2025

The hemoglobin analysis set is the eligible patients with a usable monthly hemoglobin in at least two of the three baseline months and at least two of the three evaluation months. Account for eligible patients who do not make the set, by group and reason.

Patients stay in the group of their home clinic on 30 June 2025, even if they later move clinics or go back to epoetin.

#### 5. Measures

Use scheduled monthly hemoglobins. If the monthly sample was unusable, the redraw counts in its place. Extra rechecks do not count, because they are only ordered when the last value was low or high.

- **Primary:** change in hemoglobin, taking each patient's mean of the monthly values in the evaluation period against the mean in the baseline period, pilot compared with comparison clinics.

**Secondary:**

- Share of patients whose period mean is below 10.0, in target (10.0 to 11.5) and above 11.5 g/dL. Round the mean to one decimal before sorting.

- Share of patients whose mean fell by 1.0 g/dL or more from baseline to evaluation.

- Red cell transfusion episodes per 100 patient-months, in all eligible patients, baseline and evaluation. A patient contributes a patient-month for each month in which they are on census on the first day.

- Iron: TSAT (period mean), ferritin (June and December) and IV iron (mg per patient per month, counting zero when none was given), hemoglobin analysis set.

- ESA dose by month for each drug in its own units. Descriptive only; the two drugs are not to be converted to each other.

#### 6. Analysis

- Estimate the pilot minus comparison difference in evaluation hemoglobin, adjusted for baseline hemoglobin, with a two-sided 95% confidence interval.

- **Decision rule:** hemoglobin has held if the lower limit of that interval is above −0.5 g/dL.

- Patients are grouped in eight clinics. The interval should allow for that.

- The choice of model and of tests for the secondary measures is left to the analyst. Say what was used. Secondary results are supportive, with no correction for multiple testing.

- Show hemoglobin and the iron measures for each clinic as well as for the two groups.

- Other checks are welcome if labeled as additions to this plan.

#### 7. Reporting

Results go to the Medical Advisory Committee as a short written report with a patient flow, baseline characteristics by group, the monthly hemoglobin trend, and the primary, secondary and by-clinic results. No patient IDs in the report.

## esa\_iron\_doses\_by\_month.csv

[Open the file](inputs/esa_iron_doses_by_month.csv) · CSV table, 253 KB

| PAT\_ID | MONTH | DRUG | ADMINS | TOTAL\_DOSE | UNIT |
|---|---|---|---|---|---|
| CT10221 | 2025-07 | EPOETIN ALFA | 12 | 72000 | UNITS |
| CT10221 | 2025-08 | EPOETIN ALFA | 11 | 49500 | UNITS |
| CT10221 | 2025-09 | EPOETIN ALFA | 13 | 44200 | UNITS |
| CT10221 | 2025-10 | EPOETIN ALFA | 13 | 33800 | UNITS |
| CT10221 | 2025-11 | EPOETIN ALFA | 12 | 31200 | UNITS |
| CT10221 | 2025-11 | IRON SUCROSE | 10 | 1000 | MG |
| CT10221 | 2025-12 | EPOETIN ALFA | 13 | 26000 | UNITS |
| CT10223 | 2025-04 | EPOETIN ALFA | 13 | 49400 | UNITS |
| CT10223 | 2025-04 | IRON SUCROSE | 5 | 500 | MG |
| CT10223 | 2025-05 | EPOETIN ALFA | 13 | 36400 | UNITS |
| CT10223 | 2025-06 | EPOETIN ALFA | 13 | 27300 | UNITS |
| CT10223 | 2025-06 | IRON SUCROSE | 5 | 500 | MG |
| CT10223 | 2025-07 | EPOETIN ALFA | 2 | 4200 | UNITS |
| CT10223 | 2025-07 | IRON SUCROSE | 4 | 400 | MG |
| CT10223 | 2025-07 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10223 | 2025-08 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10223 | 2025-09 | IRON SUCROSE | 4 | 400 | MG |
| CT10223 | 2025-09 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10223 | 2025-10 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10223 | 2025-11 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10223 | 2025-12 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10225 | 2025-04 | EPOETIN ALFA | 12 | 36000 | UNITS |
| CT10225 | 2025-05 | EPOETIN ALFA | 13 | 28600 | UNITS |
| CT10225 | 2025-05 | IRON SUCROSE | 4 | 400 | MG |
| CT10225 | 2025-06 | EPOETIN ALFA | 12 | 26400 | UNITS |
| CT10225 | 2025-07 | EPOETIN ALFA | 2 | 4400 | UNITS |
| CT10225 | 2025-07 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10225 | 2025-08 | MPG-EPOETIN BETA | 2 | 100 | MCG |
| CT10225 | 2025-09 | MPG-EPOETIN BETA | 2 | 60 | MCG |
| CT10225 | 2025-10 | MPG-EPOETIN BETA | 2 | 60 | MCG |
| CT10225 | 2025-11 | MPG-EPOETIN BETA | 2 | 60 | MCG |
| CT10225 | 2025-12 | IRON SUCROSE | 10 | 1000 | MG |
| CT10225 | 2025-12 | MPG-EPOETIN BETA | 2 | 60 | MCG |
| CT10234 | 2025-11 | MPG-EPOETIN BETA | 1 | 100 | MCG |
| CT10234 | 2025-12 | IRON SUCROSE | 4 | 400 | MG |
| CT10234 | 2025-12 | MPG-EPOETIN BETA | 2 | 200 | MCG |
| CT10241 | 2025-04 | IRON SUCROSE | 2 | 200 | MG |
| CT10241 | 2025-05 | IRON SUCROSE | 2 | 200 | MG |
| CT10245 | 2025-04 | EPOETIN ALFA | 13 | 65000 | UNITS |
| CT10245 | 2025-05 | EPOETIN ALFA | 12 | 60000 | UNITS |
| CT10245 | 2025-05 | IRON SUCROSE | 4 | 400 | MG |
| CT10245 | 2025-06 | EPOETIN ALFA | 12 | 60000 | UNITS |
| CT10245 | 2025-06 | IRON SUCROSE | 4 | 400 | MG |
| CT10245 | 2025-07 | EPOETIN ALFA | 12 | 60000 | UNITS |
| CT10245 | 2025-08 | EPOETIN ALFA | 13 | 65000 | UNITS |
| CT10245 | 2025-09 | EPOETIN ALFA | 13 | 65000 | UNITS |
| CT10245 | 2025-09 | IRON SUCROSE | 5 | 500 | MG |
| CT10245 | 2025-10 | EPOETIN ALFA | 13 | 65000 | UNITS |
| CT10245 | 2025-11 | EPOETIN ALFA | 12 | 60000 | UNITS |
| CT10245 | 2025-11 | IRON SUCROSE | 10 | 1000 | MG |
| CT10245 | 2025-12 | EPOETIN ALFA | 13 | 65000 | UNITS |
| CT10249 | 2025-04 | EPOETIN ALFA | 13 | 28600 | UNITS |
| CT10249 | 2025-04 | IRON SUCROSE | 10 | 1000 | MG |
| CT10249 | 2025-05 | EPOETIN ALFA | 11 | 24200 | UNITS |
| CT10249 | 2025-05 | IRON SUCROSE | 4 | 400 | MG |
| CT10249 | 2025-06 | EPOETIN ALFA | 13 | 28600 | UNITS |
| CT10249 | 2025-06 | IRON SUCROSE | 5 | 500 | MG |
| CT10249 | 2025-07 | EPOETIN ALFA | 2 | 3200 | UNITS |
| CT10249 | 2025-07 | IRON SUCROSE | 4 | 400 | MG |

… (6,132 more rows in the original file)

## extract\_notes.txt

[Open the file](inputs/extract_notes.txt) · text, 2 KB

```
EXTRACT NOTES - LONG-ACTING ESA PILOT (AP-2025-03)
Pulled 01/08/2026 by Dwight Jones, Clinical Systems
Coverage: 04/01/2025 - 12/31/2025, all eight clinics. December labs are final.
Patient IDs are study IDs (CT + 5 digits). Same ID in every file. No names, MRNs or DOBs.
Dates are mm/dd/yyyy.

patient_roster.csv - one row per patient on census at any time in the period
  CLINIC         home clinic on 06/30/2025. For anyone who left before then, last clinic;
                 for anyone who started after, first clinic. Codes are in the analysis plan.
  AGE_30JUN25    age in years on 06/30/2025
  FIRST_TX_DATE  first treatment at Cross Timbers
  MODALITY       ICHD in-center hemo / HHD home hemo / PD peritoneal
  ACCESS         AVF fistula / AVG graft / CVC catheter / PD CATH (at 06/30/2025, or at start if later)
  ESA_30JUN25    ESA order in force on 06/30/2025: EPO epoetin alfa / DARB darbepoetin / NONE.
                 Blank = not on census that day.
  EXIT_DATE      last day on census. Blank = still active 12/31/2025.

labs_apr_dec_2025.csv - one row per draw
  SITE           clinic where the sample was drawn. Differs from the roster clinic after a move.
  DRAW_TYPE      MONTHLY  scheduled monthly panel
                 REDRAW   replaces a monthly sample the lab could not use
                 RECHECK  extra Hgb ordered between panels because the last one was low or high
  HGB            g/dL, pre-dialysis
  TSAT           %, monthly
  FERRITIN       ng/mL, quarterly (Jun, Sep, Dec)
  ALBUMIN        g/dL, monthly
  COMMENT        lab's reason when a result could not be reported
  No row for a month = no monthly panel drawn (usually in hospital or missed treatment).

esa_iron_doses_by_month.csv - one row per patient, month and drug, from the eMAR
  ADMINS         number of administrations charted that month
  TOTAL_DOSE     total given in the month, in UNIT
                 epoetin alfa in units; MPG-epoetin beta and darbepoetin in mcg; iron sucrose in mg
  No row = none of that drug given that month (held, not ordered, or away).
  July 2025 has two ESA rows for most pilot patients (epoetin to 07/05, then MPG-epoetin beta).

transfusion_log_2025.xlsx - Nursing's log, not from the EHR. One line per episode.
  Includes hospital transfusions reported back to us on discharge paperwork.
  Clinic is where the patient was dialyzing on that date.
```

## labs\_apr\_dec\_2025.csv

[Open the file](inputs/labs_apr_dec_2025.csv) · CSV table, 241 KB

| ACCESSION | PAT\_ID | SITE | DRAW\_DATE | DRAW\_TYPE | HGB | TSAT | FERRITIN | ALBUMIN | COMMENT |
|---|---|---|---|---|---|---|---|---|---|
| 250407-1000 | CT10318 | 01 | 04/07/2025 | MONTHLY | 8.8 | 26 |   | 3.7 |   |
| 250407-1001 | CT10401 | 01 | 04/07/2025 | MONTHLY | 11.0 | 41 |   | 3.7 |   |
| 250407-1002 | CT10457 | 01 | 04/07/2025 | MONTHLY | 11.7 | 19 |   | 3.4 |   |
| 250407-1003 | CT10493 | 01 | 04/07/2025 | MONTHLY | 10.7 | 41 |   | 3.9 |   |
| 250407-1004 | CT10560 | 01 | 04/07/2025 | MONTHLY | 10.1 | 32 |   | 4.0 |   |
| 250407-1005 | CT10594 | 01 | 04/07/2025 | MONTHLY | 11.1 | 35 |   | 4.1 |   |
| 250407-1006 | CT11203 | 01 | 04/07/2025 | MONTHLY | 10.6 | 30 |   | 3.7 |   |
| 250407-1007 | CT11602 | 01 | 04/07/2025 | MONTHLY | 10.1 | 49 |   | 3.8 |   |
| 250407-1008 | CT11793 | 01 | 04/07/2025 | MONTHLY | 10.9 | 47 |   | 3.3 |   |
| 250407-1009 | CT11844 | 01 | 04/07/2025 | MONTHLY | 11.3 | 41 |   | 4.6 |   |
| 250407-1010 | CT12180 | 01 | 04/07/2025 | MONTHLY | 11.7 | 19 |   | 3.7 |   |
| 250407-1011 | CT12210 | 01 | 04/07/2025 | MONTHLY | 11.4 | 40 |   | 3.8 |   |
| 250407-1012 | CT12335 | 01 | 04/07/2025 | MONTHLY | 10.5 | 36 |   | 3.5 |   |
| 250407-1013 | CT12771 | 01 | 04/07/2025 | MONTHLY | 11.1 | 37 |   | 3.6 |   |
| 250407-1014 | CT12871 | 01 | 04/07/2025 | MONTHLY | 11.1 | 33 |   | 4.2 |   |
| 250407-1015 | CT12879 | 01 | 04/07/2025 | MONTHLY | 10.5 | 32 |   | 3.9 |   |
| 250407-1016 | CT13026 | 01 | 04/07/2025 | MONTHLY | 11.1 | 53 |   | 3.9 |   |
| 250407-1017 | CT13130 | 01 | 04/07/2025 | MONTHLY | 10.3 | 33 |   | 3.9 |   |
| 250407-1018 | CT13331 | 01 | 04/07/2025 | MONTHLY | 9.7 | 24 |   | 4.1 |   |
| 250407-1019 | CT13417 | 01 | 04/07/2025 | MONTHLY | 11.8 | 28 |   | 3.8 |   |
| 250407-1020 | CT13742 | 01 | 04/07/2025 | MONTHLY | 9.9 | 33 |   | 4.0 |   |
| 250407-1021 | CT13772 | 01 | 04/07/2025 | MONTHLY | 11.7 | 37 |   | 4.0 |   |
| 250407-1022 | CT14100 | 01 | 04/07/2025 | MONTHLY | 9.7 | 36 |   | 3.9 |   |
| 250407-1023 | CT14360 | 01 | 04/07/2025 | MONTHLY | 10.2 | 31 |   | 3.5 |   |
| 250407-1024 | CT14498 | 01 | 04/07/2025 | MONTHLY | 10.8 | 20 |   | 3.8 |   |
| 250407-1025 | CT14506 | 01 | 04/07/2025 | MONTHLY | 11.2 | 34 |   | 3.7 |   |
| 250407-1026 | CT14541 | 01 | 04/07/2025 | MONTHLY | 11.2 | 22 |   | 3.8 |   |
| 250407-1027 | CT14703 | 01 | 04/07/2025 | MONTHLY | 12.1 | 29 |   | 3.9 |   |
| 250407-1028 | CT14783 | 01 | 04/07/2025 | MONTHLY | 10.3 | 37 |   | 4.1 |   |
| 250407-1029 | CT10313 | 02 | 04/07/2025 | MONTHLY | 11.6 | 26 |   | 3.7 |   |
| 250407-1030 | CT10412 | 02 | 04/07/2025 | MONTHLY | 10.8 | 25 |   | 3.7 |   |
| 250407-1031 | CT10537 | 02 | 04/07/2025 | MONTHLY | 10.2 | 42 |   | 3.7 |   |
| 250407-1032 | CT10612 | 02 | 04/07/2025 | MONTHLY | 9.1 | 31 |   | 4.1 |   |
| 250407-1033 | CT10753 | 02 | 04/07/2025 | MONTHLY | 11.5 | 22 |   | 3.6 |   |
| 250407-1034 | CT10912 | 02 | 04/07/2025 | MONTHLY | 11.4 | 27 |   | 3.6 |   |
| 250407-1035 | CT11222 | 02 | 04/07/2025 | MONTHLY | 12.2 | 33 |   | 3.4 |   |
| 250407-1036 | CT11295 | 02 | 04/07/2025 | MONTHLY | 10.5 | 27 |   | 4.2 |   |
| 250407-1037 | CT11612 | 02 | 04/07/2025 | MONTHLY | 10.6 | 21 |   | 4.5 |   |
| 250407-1038 | CT11747 | 02 | 04/07/2025 | MONTHLY | 9.5 | 33 |   | 3.8 |   |
| 250407-1039 | CT11864 | 02 | 04/07/2025 | MONTHLY | 10.0 | 34 |   | 4.0 |   |
| 250407-1040 | CT12005 | 02 | 04/07/2025 | MONTHLY | 11.3 | 20 |   | 3.6 |   |
| 250407-1041 | CT12049 | 02 | 04/07/2025 | MONTHLY | 10.3 | 36 |   | 3.8 |   |
| 250407-1042 | CT12245 | 02 | 04/07/2025 | MONTHLY | 9.5 | 18 |   | 4.4 |   |
| 250407-1043 | CT12386 | 02 | 04/07/2025 | MONTHLY | 10.4 | 39 |   | 3.9 |   |
| 250407-1044 | CT12468 | 02 | 04/07/2025 | MONTHLY | 11.9 | 40 |   | 4.1 |   |
| 250407-1045 | CT12487 | 02 | 04/07/2025 | MONTHLY | 9.7 | 29 |   | 4.2 |   |
| 250407-1046 | CT12598 | 02 | 04/07/2025 | MONTHLY | 9.8 | 31 |   | 4.0 |   |
| 250407-1047 | CT12627 | 02 | 04/07/2025 | MONTHLY | 10.3 | 29 |   | 4.5 |   |
| 250407-1048 | CT13118 | 02 | 04/07/2025 | MONTHLY |   | 27 |   | 3.4 | QNS |
| 250407-1049 | CT13180 | 02 | 04/07/2025 | MONTHLY | 10.6 | 37 |   | 3.6 |   |
| 250407-1050 | CT13564 | 02 | 04/07/2025 | MONTHLY | 10.3 | 30 |   | 3.5 |   |
| 250407-1051 | CT13935 | 02 | 04/07/2025 | MONTHLY | 11.7 | 51 |   | 4.2 |   |
| 250407-1052 | CT14025 | 02 | 04/07/2025 | MONTHLY | 10.4 | 34 |   | 3.6 |   |
| 250407-1053 | CT14063 | 02 | 04/07/2025 | MONTHLY | 11.1 | 16 |   | 3.8 |   |
| 250407-1054 | CT14073 | 02 | 04/07/2025 | MONTHLY | 9.3 | 31 |   | 4.3 |   |
| 250407-1055 | CT14269 | 02 | 04/07/2025 | MONTHLY | 9.8 | 30 |   | 3.6 |   |
| 250407-1056 | CT14300 | 02 | 04/07/2025 | MONTHLY | 10.9 | 42 |   | 3.8 |   |
| 250407-1057 | CT14367 | 02 | 04/07/2025 | MONTHLY | 10.8 | 32 |   | 3.9 |   |
| 250407-1058 | CT14406 | 02 | 04/07/2025 | MONTHLY | 10.8 | 31 |   | 3.7 |   |

… (4,295 more rows in the original file)

## patient\_roster.csv

[Open the file](inputs/patient_roster.csv) · CSV table, 27 KB

| PAT\_ID | CLINIC | SEX | AGE\_30JUN25 | FIRST\_TX\_DATE | MODALITY | ACCESS | DIABETES | ESA\_30JUN25 | EXIT\_DATE | EXIT\_REASON |
|---|---|---|---|---|---|---|---|---|---|---|
| CT10221 | 01 | M | 86 | 07/03/2025 | ICHD | CVC | Y |   |   |   |
| CT10223 | 05 | F | 71 | 09/07/2020 | ICHD | AVG | Y | EPO |   |   |
| CT10225 | 05 | F | 37 | 10/10/2022 | ICHD | CVC | Y | EPO |   |   |
| CT10234 | 02 | M | 62 | 11/26/2025 | ICHD | CVC | N |   |   |   |
| CT10241 | 08 | F | 71 | 06/24/2024 | ICHD | AVF | Y | NONE |   |   |
| CT10245 | 06 | M | 48 | 04/13/2022 | ICHD | AVF | Y | EPO |   |   |
| CT10249 | 04 | M | 60 | 12/04/2024 | ICHD | AVG | Y | EPO |   |   |
| CT10251 | 04 | F | 33 | 05/21/2025 | ICHD | AVF | N | EPO |   |   |
| CT10254 | 06 | F | 63 | 03/30/2022 | ICHD | AVF | N | EPO |   |   |
| CT10279 | 06 | F | 63 | 01/25/2025 | ICHD | AVF | Y | EPO |   |   |
| CT10305 | 03 | F | 44 | 12/14/2021 | ICHD | AVF | N | EPO |   |   |
| CT10313 | 02 | F | 79 | 04/10/2023 | ICHD | AVF | N | EPO |   |   |
| CT10314 | 08 | F | 54 | 02/03/2024 | ICHD | AVF | N | EPO |   |   |
| CT10315 | 03 | F | 38 | 10/23/2023 | ICHD | AVF | Y |   | 06/24/2025 | TRANSFER OUT |
| CT10316 | 05 | F | 61 | 07/23/2021 | ICHD | AVF | Y | EPO | 11/21/2025 | TRANSFER OUT |
| CT10318 | 01 | F | 57 | 07/08/2017 | ICHD | CVC | Y | EPO | 09/12/2025 | TRANSPLANT |
| CT10343 | 07 | M | 56 | 12/08/2025 | ICHD | CVC | Y |   |   |   |
| CT10369 | 02 | M | 37 | 02/26/2024 | ICHD | AVF | N | EPO |   |   |
| CT10371 | 04 | M | 66 | 08/12/2019 | ICHD | AVG | N | EPO |   |   |
| CT10374 | 04 | F | 52 | 07/29/2021 | ICHD | AVF | Y |   | 04/19/2025 | DEATH |
| CT10401 | 01 | M | 57 | 05/03/2022 | ICHD | CVC | Y | EPO |   |   |
| CT10412 | 02 | F | 51 | 08/30/2024 | PD | PD CATH | Y | DARB |   |   |
| CT10419 | 04 | M | 52 | 12/06/2024 | ICHD | CVC | Y | EPO |   |   |
| CT10430 | 06 | F | 53 | 11/13/2021 | ICHD | AVG | Y | NONE |   |   |
| CT10438 | 07 | F | 78 | 05/31/2022 | ICHD | AVG | N | EPO |   |   |
| CT10444 | 03 | M | 66 | 10/24/2025 | ICHD | AVG | Y |   |   |   |
| CT10445 | 04 | F | 47 | 03/28/2022 | ICHD | CVC | Y | EPO |   |   |
| CT10448 | 06 | F | 63 | 03/09/2021 | ICHD | AVF | N | EPO |   |   |
| CT10449 | 06 | M | 55 | 03/13/2018 | ICHD | CVC | N | EPO |   |   |
| CT10453 | 04 | F | 89 | 07/14/2022 | HHD | AVF | Y | DARB |   |   |
| CT10456 | 04 | F | 67 | 07/31/2025 | ICHD | AVF | Y |   |   |   |
| CT10457 | 01 | F | 50 | 05/02/2022 | ICHD | CVC | Y | EPO |   |   |
| CT10458 | 01 | M | 61 | 06/07/2021 | ICHD | AVF | N | DARB |   |   |
| CT10463 | 08 | M | 73 | 04/24/2020 | ICHD | AVG | N | EPO |   |   |
| CT10472 | 02 | M | 69 | 06/06/2025 | ICHD | AVF | Y | NONE |   |   |
| CT10493 | 01 | M | 74 | 04/03/2023 | ICHD | AVF | N |   | 05/28/2025 | DEATH |
| CT10496 | 04 | M | 64 | 10/15/2024 | ICHD | AVF | N | EPO |   |   |
| CT10498 | 07 | M | 91 | 10/02/2025 | ICHD | AVG | Y |   |   |   |
| CT10499 | 04 | M | 80 | 09/25/2025 | ICHD | AVF | Y |   |   |   |
| CT10508 | 04 | F | 84 | 10/18/2021 | ICHD | AVF | Y | EPO |   |   |
| CT10529 | 07 | F | 63 | 07/19/2023 | ICHD | AVF | N | EPO |   |   |
| CT10537 | 02 | M | 68 | 03/11/2025 | ICHD | AVF | N | EPO |   |   |
| CT10545 | 07 | F | 69 | 05/27/2024 | ICHD | AVF | Y | EPO |   |   |
| CT10554 | 08 | M | 57 | 10/22/2022 | ICHD | AVF | Y | EPO |   |   |
| CT10560 | 01 | M | 46 | 04/13/2022 | ICHD | CVC | N | EPO |   |   |
| CT10561 | 07 | F | 45 | 02/17/2025 | ICHD | CVC | N | EPO |   |   |
| CT10568 | 05 | F | 50 | 04/09/2024 | ICHD | AVF | Y | EPO |   |   |
| CT10579 | 03 | F | 37 | 08/07/2025 | ICHD | CVC | N |   |   |   |
| CT10580 | 01 | F | 59 | 07/25/2017 | ICHD | AVF | N | EPO |   |   |
| CT10583 | 05 | F | 33 | 05/05/2025 | ICHD | AVG | N | EPO |   |   |
| CT10585 | 01 | F | 86 | 03/27/2023 | ICHD | AVG | Y | EPO |   |   |
| CT10594 | 01 | M | 49 | 07/11/2022 | ICHD | AVG | Y | DARB | 09/04/2025 | DEATH |
| CT10597 | 05 | M | 69 | 01/25/2022 | ICHD | AVF | N |   | 06/10/2025 | TRANSFER OUT |
| CT10612 | 02 | M | 26 | 06/05/2021 | ICHD | AVF | Y | EPO |   |   |
| CT10613 | 03 | M | 72 | 06/08/2022 | PD | PD CATH | N | DARB |   |   |
| CT10629 | 02 | F | 82 | 10/14/2025 | ICHD | AVF | N |   |   |   |
| CT10632 | 05 | F | 83 | 09/27/2021 | ICHD | CVC | N | EPO |   |   |
| CT10639 | 02 | F | 40 | 12/03/2024 | ICHD | AVG | N | EPO |   |   |
| CT10646 | 01 | M | 60 | 06/06/2025 | ICHD | CVC | N | EPO |   |   |

… (522 more rows in the original file)

## transfusion\_log\_2025.xlsx

[Open the file](inputs/transfusion_log_2025.xlsx) · Excel workbook, 10 KB

**Sheet: 2025 log**

| Cross Timbers Kidney Centers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Red cell transfusion log, Apr-Dec 2025, all clinics. One line per transfusion episode. Kept by Nursing (J. Peters), last updated 01/07/2026 |   |   |   |   |   |   |   |   |
| No. | Date | Patient ID | Clinic | Units RBC | Where given | Pre-transfusion Hgb | Reason | Logged by |
| 1 | 2025-04-02 | CT12825 | 05 | 2 | ER | 6.9 | Post-op, amputation | AW |
| 2 | 2025-04-06 | CT14551 | 07 | 2 | Hospital inpatient | 6.9 | Low Hgb on admit, sepsis | LB |
| 3 | 2025-04-10 | CT11238 | 05 | 1 | Hospital inpatient | 6.7 | Low Hgb on admit, sepsis | AW |
| 4 | 2025-04-15 | CT14034 | 05 | 2 | Hospital inpatient | 6.6 | GI bleed | AW |
| 5 | 2025-04-22 | CT10613 | 03 | 2 | Hospital inpatient | 7.2 | Epistaxis | RS |
| 6 | 2025-04-22 | CT11228 | 07 | 1 | Hospital inpatient | 6.7 | GIB, angioectasia | LB |
| 7 | 2025-04-22 | CT12501 | 02 | 1 | Hospital inpatient | 6.3 | CHF admit, Hgb &lt;7 | TP |
| 8 | 2025-04-23 | CT14709 | 06 | 2 | Outpt infusion | 6.2 | MDS, heme/onc ordered | MH |
| 9 | 2025-04-27 | CT13564 | 02 | 2 | Hospital inpatient | 7.2 | Post-op hip fx | TP |
| 10 | 2025-04-29 | CT13779 | 06 | 1 | Hospital inpatient | 7 | GI bleed | MH |
| 11 | 2025-05-02 | CT13474 | 03 | 2 | Hospital inpatient | 7.2 | GIB, angioectasia | RS |
| 12 | 2025-05-03 | CT14073 | 02 | 2 | Outpt infusion | 6.8 | MDS, heme/onc ordered | TP |
| 13 | 2025-05-07 | CT13215 | 06 | 2 | Hospital inpatient | 6.5 | Low Hgb, no source found | MH |
| 14 | 2025-05-08 | CT11616 | 01 | 1 | Outpt infusion | 6.8 | Low Hgb, fatigue | KP |
| 15 | 2025-05-10 | CT14122 | 06 | 2 | Outpt infusion | 7.9 | Symptomatic | MH |
| 16 | 2025-05-11 | CT13920 | 02 | 2 | Outpt infusion | 7 | Symptomatic | TP |
| 17 | 2025-05-15 | CT12973 | 04 | 2 | Hospital inpatient | 7.5 | GI bleed | DC |
| 18 | 2025-05-18 | CT10694 | 04 | 2 | Hospital inpatient | 6.5 | Low Hgb on admit, sepsis | DC |
| 19 | 2025-05-18 | CT14260 | 08 | 2 | Hospital inpatient | 7.4 | Low Hgb on admit, sepsis | CJ |
| 20 | 2025-05-23 | CT14393 | 08 | 1 | ER | 7.2 | Low Hgb on admit, sepsis | CJ |
| 21 | 2025-05-25 | CT12627 | 02 | 2 | Hospital inpatient | 7 | Low Hgb, no source found | TP |
| 22 | 2025-05-28 | CT13980 | 04 | 1 | Hospital inpatient | 7.5 | Post-op, amputation | DC |
| 23 | 2025-05-29 | CT10449 | 06 | 2 | Hospital inpatient | 6.9 | Low Hgb on admit, sepsis | MH |
| 24 | 2025-06-02 | CT14125 | 01 | 1 | ER | 6.7 | Post-op hip fx | KP |
| 25 | 2025-06-05 | CT11847 | 04 | 2 | Hospital inpatient | 7.3 | GIB, angioectasia | DC |
| 26 | 2025-06-05 | CT14596 | 06 | 2 | Hospital inpatient | 7.1 | CHF admit, Hgb &lt;8 | MH |
| 27 | 2025-06-13 | CT11754 | 07 | 2 | Hospital inpatient | 6.2 | per d/c summary, reason not given | LB |
| 28 | 2025-06-16 | CT14909 | 08 | 1 | Hospital inpatient | 7.7 | CHF admit, Hgb &lt;8 | CJ |
| 29 | 2025-06-17 | CT11157 | 06 | 2 | Hospital inpatient | 6.6 | CHF admit, Hgb &lt;7 | MH |
| 30 | 2025-06-19 | CT10463 | 08 | 2 | Hospital inpatient | 6.9 | GIB, angioectasia | CJ |
| 31 | 2025-06-28 | CT14315 | 03 | 2 | ER | 7.4 | Low Hgb, no source found | RS |
| 32 | 2025-07-02 | CT13521 | 07 | 3 | Hospital inpatient | 6.9 | Post-op hip fx | LB |
| 33 | 2025-07-03 | CT14652 | 02 | 1 | Hospital inpatient | 7.5 | Low Hgb, no source found | TP |
| 34 | 2025-07-10 | CT13935 | 02 | 2 | Hospital inpatient | 6.9 | Low Hgb, no source found | TP |
| 35 | 2025-07-16 | CT11705 | 07 | 3 | Hospital inpatient | 7.4 | Low Hgb on admit, sepsis | LB |
| 36 | 2025-07-20 | CT12204 | 04 | 2 | ER | 7.1 | GI bleed | DC |
| 37 | 2025-07-24 | CT10921 | 06 | 2 | Hospital inpatient | 7.5 | Post-op, amputation | MH |
| 38 | 2025-07-26 | CT11521 | 05 | 2 | Hospital inpatient | 6.8 | Low Hgb, no source found | AW |
| 39 | 2025-07-26 | CT12337 | 08 | 2 | Hospital inpatient | 6.8 | CHF admit, Hgb &lt;7 | CJ |
| 40 | 2025-07-28 | CT13733 | 08 | 2 | Outpt infusion | 6.5 | Symptomatic, Hgb &lt;7 | CJ |
| 41 | 2025-07-29 | CT10314 | 08 | 2 | ER | 8 | Post-op, amputation | CJ |
| 42 | 2025-08-04 | CT11595 | 04 | 2 | Hospital inpatient | 5.9 | Low Hgb, no source found | DC |
| 43 | 2025-08-06 | CT12907 | 03 | 3 | ER | 7.1 | Low Hgb on admit, sepsis | RS |
| 44 | 2025-08-06 | CT14541 | 01 | 2 | Hospital inpatient | 6.9 | Post-op hip fx | KP |
| 45 | 2025-08-07 | CT10632 | 05 | 1 | Outpt infusion | 7.1 | MDS, heme/onc ordered | AW |
| 46 | 2025-08-08 | CT13742 | 01 | 1 | Hospital inpatient | 6.4 | GI bleed | KP |
| 47 | 2025-08-11 | CT10472 | 02 | 1 | Hospital inpatient | 6.9 | Low Hgb, no source found | TP |
| 48 | 2025-08-11 | CT12245 | 02 | 3 | Outpt infusion | 6.4 | Symptomatic, Hgb &lt;7 | TP |
| 49 | 2025-08-13 | CT10694 | 04 | 2 | Outpt infusion | 8.3 | Low Hgb, fatigue | DC |
| 50 | 2025-08-17 | CT12754 | 06 | 2 | Outpt infusion | 6.8 | Symptomatic, Hgb &lt;7 | MH |
| 51 | 2025-08-27 | CT13211 | 02 | 2 | Hospital inpatient | 7.1 | per d/c summary, reason not given | TP |
| 52 | 2025-08-28 | CT11847 | 04 | 2 | Hospital inpatient | 7.5 | Low Hgb on admit, sepsis | DC |
| 53 | 2025-08-29 | CT10221 | 01 | 1 | Hospital inpatient | 6.8 | per d/c summary, reason not given | KP |
| 54 | 2025-09-02 | CT14515 | 05 | 1 | ER | 7.5 | GI bleed | AW |
| 55 | 2025-09-03 | CT11368 | 04 | 1 | Hospital inpatient | 7 | GIB, angioectasia | DC |
| 56 | 2025-09-03 | CT13095 | 03 | 1 | Hospital inpatient | 7.3 | Access bleed | RS |
| 57 | 2025-09-05 | CT11629 | 08 | 3 | Hospital inpatient | 7.1 | per d/c summary, reason not given | CJ |

… (39 more rows in the original file)
