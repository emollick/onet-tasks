# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Background\_update\_memo\_2023-11-14.docx

[Open the file](inputs/Background_update_memo_2023-11-14.docx) · Word document, 37 KB

#### Burnt Fork Hydrogeologic, LLC

MEMORANDUM

**To:** Fatima Stephens, P.G.

**From:** Walter Bergstrom

**Date:** November 14, 2023

**Project:** 17-044, Plant Harlow Ash Pond 2, Oconee Basin Power Cooperative

**Subject:** Background data set, two-year review

Section 6 of the Statistical Analysis Plan calls for a review of the background data set every two years. The background set in use has been the eight baseline events, March 2016 through August 2017. This memo covers the twelve semiannual events from Fall 2017 through Spring 2023.

I recommend extending background to include all events through Spring 2023 at MW-1 through MW-14, for all Appendix III parameters. With the added events most wells go from 8 to 20 observations. MW-3 was dry in Fall 2019 and MW-14 could not be reached in Spring 2020, so those wells have 19.

I looked at time plots for each well. Results move around from event to event but stay in the range we are used to at this site. The change from Pine Log Analytical to Tallulah Analytical in 2021 brought lower detection limits for boron and fluoride and did not show up as a step in the detected parameters.

TAL reissued the calcium results for MW-9, MW-11 and MW-12 from Spring 2022 after a dilution factor was left out of the calculation. The reissued numbers are revision 1 in the EDD.

The next review covers Fall 2023 through Spring 2025 and is due with the 2025 annual report.

| Background period  | Events        | Wells         |
|--------------------|---------------|---------------|
| 03/2016 to 08/2017 | 8 baseline    | MW-1 to MW-14 |
| 10/2017 to 04/2023 | 12 semiannual | MW-1 to MW-14 |

Reviewed 11/20/2023, F. Stephens. OK to use subject to Section 6.

## EDD\_columns.txt

[Open the file](inputs/EDD_columns.txt) · text, 2 KB

```
PLANT HARLOW LAB DATA - COLUMN NOTES
Project 17-044                                       S. Martinez, rev. 12/29/2025

1. PAS_results_2016-2020.csv   Pine Log Analytical Services, March 2016 to Fall 2020
   Type        REG = routine sample, DUP = field duplicate of the location shown,
               EB = equipment blank
   Result      as printed on the report; "<" in front of the reporting limit means
               not detected. PAS did not report anything below its reporting limit.
   Flag        U = not detected, D = run at dilution
   Units       mg/L throughout

2. TAL_EDD_*.csv               Tallulah Analytical Laboratories, Spring 2021 onward
   sample_type_code   N = normal sample, FD = field duplicate, EB = equipment blank
   result_value       blank when detect_flag = N
   detect_flag        Y / N. TAL reports detections down to the method detection
                      limit (MDL).
   lab_qualifiers     U = not detected at the MDL
                      J = detected between the MDL and the reporting limit, estimated
   validator_qualifiers   R = rejected by our data validator
   report_rev         0 = first issue. A higher number replaces the same sample and
                      analyte on the earlier issue.
   result_unit        metals other than calcium come in ug/L

   Well IDs are zero-filled (MW-05 is MW-5 on our tables).

3. pH is in Harlow_field_parameters.xlsx, not in the lab files.

   TAL_EDD_2021-2025S.csv             Spring 2021 to Spring 2025
   TAL_EDD_680-256488-1_Oct2025.csv   Fall 2025 routine event, report dated 11/10/2025
   TAL_EDD_680-258917-1_Dec2025.csv   December 2025 resamples, report dated 12/22/2025
   The spring file will have the same layout as the October file.
```

## Harlow\_S25\_evaluation\_old.xlsx

[Open the file](inputs/Harlow_S25_evaluation_old.xlsx) · Excel workbook, 14 KB

**Sheet: S25 eval**

| Plant Harlow - Appendix III evaluation, Spring 2025 (sampled 04/14-04/17/2025) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Limits: each well against its own history through Spring 2023. Limit = mean + t(0.99, n-1) x SD x sqrt(1+1/n). pH limits use minus and plus. Non-detects entered at half the reporting limit. Fluoride limit = reporting limit. |   |   |   |   |   |   |   |   |   |   |
| Well | Parameter | Units | n | Mean | SD | t 0.99 | Lower limit | Upper limit | Spring 2025 | Result |
| MW-5 | Boron | mg/L | 20 | 0.0364 | 0.0106 | 2.539 |   | 0.064 | 0.032 | ok |
| MW-5 | Calcium | mg/L | 20 | 20.945 | 11.9145 | 2.539 |   | 51.943 | 18.1 | ok |
| MW-5 | Chloride | mg/L | 20 | 6.162 | 0.3201 | 2.539 |   | 6.9948 | 6.23 | ok |
| MW-5 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | &lt;0.05 | ok |
| MW-5 | Sulfate | mg/L | 20 | 14.125 | 0.9867 | 2.539 |   | 16.6921 | 13.4 | ok |
| MW-5 | TDS | mg/L | 20 | 111.25 | 6.0426 | 2.539 |   | 126.971 | 109 | ok |
| MW-5 | pH | SU | 20 | 5.71 | 0.0687 | 2.539 | 5.5313 | 5.8887 | 5.66 | ok |
| MW-6 | Boron | mg/L | 20 | 0.0298 | 0.0117 | 2.539 |   | 0.0602 | 0.046 | ok |
| MW-6 | Calcium | mg/L | 20 | 24.215 | 1.0338 | 2.539 |   | 26.9046 | 25.1 | ok |
| MW-6 | Chloride | mg/L | 20 | 9.2125 | 0.5504 | 2.539 |   | 10.6445 | 8.75 | ok |
| MW-6 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | &lt;0.05 | ok |
| MW-6 | Sulfate | mg/L | 20 | 22.35 | 1.0164 | 2.539 |   | 24.9944 | 23.3 | ok |
| MW-6 | TDS | mg/L | 20 | 132.65 | 7.3217 | 2.539 |   | 151.699 | 131 | ok |
| MW-6 | pH | SU | 20 | 5.9125 | 0.1044 | 2.539 | 5.6409 | 6.1841 | 5.94 | ok |
| MW-7 | Boron | mg/L | 20 | 0.0336 | 0.0111 | 2.539 |   | 0.0625 | 0.039 | ok |
| MW-7 | Calcium | mg/L | 20 | 15.09 | 1.0192 | 2.539 |   | 17.7417 | 15.2 | ok |
| MW-7 | Chloride | mg/L | 20 | 4.8005 | 0.3054 | 2.539 |   | 5.5951 | 4.85 | ok |
| MW-7 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | &lt;0.05 | ok |
| MW-7 | Sulfate | mg/L | 20 | 10.385 | 1.0879 | 2.539 |   | 13.2154 | 10.5 | ok |
| MW-7 | TDS | mg/L | 20 | 94.4 | 5.2455 | 2.539 |   | 108.047 | 94 | ok |
| MW-7 | pH | SU | 20 | 5.8195 | 0.0829 | 2.539 | 5.6038 | 6.0352 | 5.74 | ok |
| MW-8 | Boron | mg/L | 20 | 0.0339 | 0.0107 | 2.539 |   | 0.0617 | 0.017 | ok |
| MW-8 | Calcium | mg/L | 20 | 20.5 | 1.0623 | 2.539 |   | 23.2638 | 20.6 | ok |
| MW-8 | Chloride | mg/L | 20 | 7.9015 | 0.5588 | 2.539 |   | 9.3553 | 8.07 | ok |
| MW-8 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | 0.09 | ok |
| MW-8 | Sulfate | mg/L | 20 | 16.86 | 1.2571 | 2.539 |   | 20.1306 | 15.8 | ok |
| MW-8 | TDS | mg/L | 20 | 122.05 | 6.5412 | 2.539 |   | 139.068 | 126 | ok |
| MW-8 | pH | SU | 20 | 6.0435 | 0.1176 | 2.539 | 5.7375 | 6.3495 | 6.07 | ok |
| MW-9 | Boron | mg/L | 20 | 1.4045 | 0.1014 | 2.539 |   | 1.6683 | 1.29 | ok |
| MW-9 | Calcium | mg/L | 20 | 97.98 | 6.4874 | 2.539 |   | 114.858 | 103 | ok |
| MW-9 | Chloride | mg/L | 20 | 9.923 | 0.6204 | 2.539 |   | 11.5371 | 9.32 | ok |
| MW-9 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | &lt;0.05 | ok |
| MW-9 | Sulfate | mg/L | 20 | 217.05 | 14.6879 | 2.539 |   | 255.263 | 214 | ok |
| MW-9 | TDS | mg/L | 20 | 520.7 | 25.3296 | 2.539 |   | 586.6 | 519 | ok |
| MW-9 | pH | SU | 20 | 6.1145 | 0.0747 | 2.539 | 5.9202 | 6.3088 | 6.1 | ok |
| MW-10 | Boron | mg/L | 20 | 0.0339 | 0.0112 | 2.539 |   | 0.063 | 0.026 | ok |
| MW-10 | Calcium | mg/L | 20 | 13.445 | 0.7236 | 2.539 |   | 15.3276 | 12.8 | ok |
| MW-10 | Chloride | mg/L | 20 | 5.042 | 0.2877 | 2.539 |   | 5.7905 | 5.19 | ok |
| MW-10 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | &lt;0.05 | ok |
| MW-10 | Sulfate | mg/L | 20 | 0.783 | 0.4066 | 2.539 |   | 1.8409 | 1.2 | ok |
| MW-10 | TDS | mg/L | 20 | 97.85 | 6.0374 | 2.539 |   | 113.558 | 94 | ok |
| MW-10 | pH | SU | 20 | 5.5885 | 0.0704 | 2.539 | 5.4053 | 5.7717 | 5.55 | ok |
| MW-11 | Boron | mg/L | 20 | 0.0327 | 0.013 | 2.539 |   | 0.0665 | 0.035 | ok |
| MW-11 | Calcium | mg/L | 20 | 26.655 | 2.3935 | 2.539 |   | 32.8822 | 23.6 | ok |
| MW-11 | Chloride | mg/L | 19 | 7.1942 | 0.3724 | 2.552 |   | 8.1693 | 7.41 | ok |
| MW-11 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | &lt;0.05 | ok |
| MW-11 | Sulfate | mg/L | 20 | 26.015 | 1.9789 | 2.539 |   | 31.1635 | 26.8 | ok |
| MW-11 | TDS | mg/L | 20 | 151.85 | 9.5547 | 2.539 |   | 176.708 | 140 | ok |
| MW-11 | pH | SU | 20 | 6.0865 | 0.1233 | 2.539 | 5.7657 | 6.4073 | 6.06 | ok |
| MW-12 | Boron | mg/L | 20 | 0.0317 | 0.0109 | 2.539 |   | 0.0601 | 0.039 | ok |
| MW-12 | Calcium | mg/L | 20 | 21.185 | 1.2938 | 2.539 |   | 24.5511 | 20.6 | ok |
| MW-12 | Chloride | mg/L | 20 | 8.8945 | 1.0852 | 2.539 |   | 11.7179 | 11 | ok |
| MW-12 | Fluoride | mg/L | 20 |   |   |   |   | 0.1 | &lt;0.05 | ok |
| MW-12 | Sulfate | mg/L | 20 | 31.155 | 2.6812 | 2.539 |   | 38.1307 | 34.1 | ok |
| MW-12 | TDS | mg/L | 20 | 145.05 | 7.7831 | 2.539 |   | 165.299 | 144 | ok |
| MW-12 | pH | SU | 20 | 5.8135 | 0.0949 | 2.539 | 5.5666 | 6.0604 | 5.84 | ok |
| MW-13 | Boron | mg/L | 20 | 0.031 | 0.0113 | 2.539 |   | 0.0604 | 0.026 | ok |

… (15 more rows in the original file)

## Harlow\_Statistical\_Analysis\_Plan\_Rev1.pdf

[Open the file](inputs/Harlow_Statistical_Analysis_Plan_Rev1.pdf) · PDF, 8 KB

```
--- page 1 of 4 ---
GROUNDWATER STATISTICAL ANALYSIS PLAN
Plant Harlow Ash Pond 2
Oconee Basin Power Cooperative
Greene County, Georgia
Revision 1, January 2019
Prepared by
Burnt Fork Hydrogeologic, LLC
Atlanta, Georgia
Project 17-044

--- page 2 of 4 ---
Plant Harlow Ash Pond 2, Statistical Analysis Plan, Rev. 1, January 2019
Page 2
1. Purpose and setting
This Plan describes the statistical methods used to evaluate groundwater data from the certified
monitoring network at Ash Pond 2, Plant Harlow. It was prepared to meet 40 CFR 257.93(f) through
(h) and Georgia Rule 391-3-4-.10.
Ash Pond 2 is an unlined impoundment of 55 acres. It was formed by damming an unnamed drainage
and received sluiced fly ash and bottom ash from 1979 until April 2015. Groundwater occurs in a single
water table aquifer in saprolite and partially weathered rock. Flow is to the south. Estimated seepage
velocity is 60 to 110 feet per year.
The unit is in detection monitoring. All wells in the network were installed in November 2015.
2. Monitoring network and parameters
Position
Wells
Upgradient (background)
MW-1, MW-2, MW-3, MW-4
Downgradient (compliance)
MW-5 through MW-14
Detection monitoring uses the constituents in Appendix III to 40 CFR Part 257: boron, calcium,
chloride, fluoride, pH, sulfate and total dissolved solids. Samples are unfiltered. Sampling is
semiannual, in spring and fall. Eight independent baseline events were completed between March 2016
and August 2017.
3. Basis for methods
Methods follow Statistical Analysis of Groundwater Monitoring Data at RCRA Facilities, Unified
Guidance (EPA 530/R-09-007, March 2009), referred to here as the Unified Guidance. Where this Plan
does not state a procedure, the Unified Guidance governs. This includes treatment of non-detects,
checks of distribution, and computation of limits.
4. Prediction limits with retesting
Each constituent at each downgradient well is compared with an upper prediction limit, or with other
limits as appropriate to the constituent, under 40 CFR 257.93(f)(3).
4.1 Interwell or intrawell. The comparison method is chosen constituent by constituent. The
upgradient wells are tested for spatial variability with a one-way analysis of variance at the 0.05 level.
Where no significant spatial variability is found, data from the upgradient wells are pooled and
interwell limits are used. Where significant spatial variability is found, intrawell limits are used.
4.2 Retesting. A 1-of-2 retesting plan is used. If the routine result exceeds its limit, one independent
resample is collected. A statistically significant increase (SSI) is declared if the resample also exceeds.
If the resample does not exceed, no SSI is declared.
4.3 Resample window. The resample must be collected within 90 days of the date the routine sample
was collected at that well. If no valid resample is collected within that time, the routine result stands
and is carried as an SSI.

--- page 3 of 4 ---
Plant Harlow Ash Pond 2, Statistical Analysis Plan, Rev. 1, January 2019
Page 3
4.4 Resample data. Resample results are used only for the retest. They are not added to background.
5. Performance criteria
5.1 The statistical design shall have a site-wide false positive rate of no more than 10 percent per year,
cumulative over the network, the constituents and both semiannual events. The computation of limits
shall take the retesting plan into account.
5.2 The design shall have power at 3 and 4 standard deviations above background comparable to or
better than the EPA reference power curve for semiannual sampling.
5.3 Where data do not permit both criteria to be met for a particular well and constituent, the annual
report shall say so and state what is proposed.
6. Background data
6.1 Background is the eight baseline events until it is updated. The background data set is reviewed
every two years.
6.2 New data at a well are added to background only where they are shown to come from the same
population as existing background. For each well and constituent evaluated intrawell, the review
includes (a) a Wilcoxon rank-sum test of existing background against the new data and (b) a
Mann-Kendall test for trend on the combined record. Both are two-sided at the 0.01 level. If either is
significant the update is not made for that well and constituent and existing background is kept until the
cause is understood.
6.3 Field duplicates and blanks are used for quality control. Results rejected in validation are not used.
Unusual values are not removed from background on statistical grounds alone. They may be excluded
where a field, laboratory or transcription cause is documented, and the exclusion is recorded.
7. Evaluation and response
7.1 Determinations are made within 90 days after completion of each sampling and analysis event, as
required by 40 CFR 257.93(h)(2). The response to an SSI is as provided in 40 CFR 257.94(e).
7.2 Each evaluation is documented with the background period used, number of observations, percent
non-detect, distribution, limit, routine result, resample result and determination for every well and
constituent.
7.3 The qualified groundwater scientist or professional engineer named by the Cooperative certifies the
methods. Any change to the retesting plan requires a revision to this Plan.
Certification
I certify that the statistical methods described in this Plan are appropriate for evaluating the
groundwater monitoring data for the Plant Harlow Ash Pond 2 CCR unit, in accordance with 40 CFR
257.93(f)(6).
Teresa Hughes, P.E.
January 22, 2019

--- page 4 of 4 ---
Plant Harlow Ash Pond 2, Statistical Analysis Plan, Rev. 1, January 2019
Page 4
Revision record
Rev.
Date
Change
0
October 12, 2017
First issue
1
January 22, 2019
Retesting plan added (Section 4.2 to 4.4). Performance criteria restated.
Background update procedure added.
```

## Harlow\_field\_parameters.xlsx

[Open the file](inputs/Harlow_field_parameters.xlsx) · Excel workbook, 27 KB

**Sheet: Field log**

| Plant Harlow Ash Pond 2 - groundwater sampling field parameters |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Transcribed from purge logs. Readings are the last stabilized set before sample collection. pH is reported from the field; the labs do not run it. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Well | Visit | Depth to water (ft btoc) | pH (SU) | Sp. cond. (uS/cm) | Temp (C) | DO (mg/L) | ORP (mV) | Turbidity (NTU) | Sampler | Remarks |
| 2016-03-14 | MW-1 | Routine | 17.91 | 5.66 | 128 | 17.2 | 2.02 | 159 | 1.9 | R. Tate |   |
| 2016-03-14 | MW-2 | Routine | 21.48 | 6.25 | 237 | 16.9 | 2.74 | 180 | 3.3 | P. Munoz / R. Tate |   |
| 2016-03-14 | MW-3 | Routine | 15.54 | 6.02 | 212 | 18.1 | 2.28 | 63 | 3 | P. Munoz / R. Tate |   |
| 2016-03-14 | MW-4 | Routine | 24.85 | 5.48 | 166 | 17.9 | 1.67 | 58 | 3.5 | R. Tate |   |
| 2016-03-15 | MW-5 | Routine | 12.05 | 5.71 | 168 | 17.5 | 2.09 | 164 | 1.7 | P. Munoz / R. Tate | Rain during purge. |
| 2016-03-15 | MW-6 | Routine | 9.64 | 5.74 | 197 | 17 | 2.39 | 158 | 2.1 | P. Munoz / R. Tate |   |
| 2016-03-15 | MW-7 | Routine | 9.32 | 5.86 | 148 | 17.1 | 1.81 | 137 | 1.2 | P. Munoz | Rain during purge. |
| 2016-03-15 | MW-8 | Routine | 12.43 | 6.12 | 178 | 17.5 | 1.3 | 87 | 1.3 | P. Munoz |   |
| 2016-03-16 | MW-9 | Routine | 7.14 | 6.03 | 826 | 16.8 | 3.7 | 229 | 3.2 | R. Tate |   |
| 2016-03-16 | MW-10 | Routine | 10.17 | 5.68 | 153 | 18 | 3.82 | 174 | 0.7 | R. Tate |   |
| 2016-03-16 | MW-11 | Routine | 10.34 | 5.96 | 238 | 18.8 | 2.51 | 124 | 1.4 | P. Munoz |   |
| 2016-03-16 | MW-12 | Routine | 10.64 | 5.84 | 233 | 17.3 | 2.14 | 111 | 2.4 | P. Munoz |   |
| 2016-03-17 | MW-13 | Routine | 13.59 | 5.84 | 216 | 18.1 | 3.69 | 167 | 2.6 | P. Munoz |   |
| 2016-03-17 | MW-14 | Routine | 14.23 | 5.6 | 168 | 17.5 | 2.88 | 143 | 0.4 | P. Munoz |   |
| 2016-05-16 | MW-1 | Routine | 17.95 | 5.68 | 135 | 19.7 | 1.25 | 156 | 3.5 | P. Munoz / R. Tate |   |
| 2016-05-16 | MW-2 | Routine | 20.48 | 6.28 | 275 | 19.8 | 1.79 | 142 | 2.3 | P. Munoz |   |
| 2016-05-16 | MW-3 | Routine | 16.91 | 5.9 | 215 | 19.6 | 3.24 | 184 | 3.4 | R. Tate |   |
| 2016-05-16 | MW-4 | Routine | 24.45 | 5.36 | 164 | 20.2 | 2.81 | 159 | 2.5 | P. Munoz |   |
| 2016-05-17 | MW-5 | Routine | 12.57 | 5.75 | 181 | 19.8 | 4.33 | 106 | 2.9 | P. Munoz |   |
| 2016-05-17 | MW-6 | Routine | 9.52 | 5.86 | 202 | 20.4 | 0.87 | 129 | 1.3 | P. Munoz / R. Tate |   |
| 2016-05-17 | MW-7 | Routine | 11.5 | 5.85 | 139 | 19.7 | 0.88 | 166 | 1.7 | P. Munoz |   |
| 2016-05-17 | MW-8 | Routine | 13.44 | 5.9 | 192 | 18.1 | 2.27 | 134 | 3 | R. Tate |   |
| 2016-05-18 | MW-9 | Routine | 7.47 | 6.1 | 807 | 19.4 | 1.11 | 180 | 1 | P. Munoz / R. Tate |   |
| 2016-05-18 | MW-10 | Routine | 9.37 | 5.71 | 152 | 18.4 | 2.02 | 164 | 4.1 | P. Munoz |   |
| 2016-05-18 | MW-11 | Routine | 11.58 | 6.04 | 223 | 19.7 | 1.75 | 89 | 2.3 | P. Munoz |   |
| 2016-05-18 | MW-12 | Routine | 11.21 | 5.73 | 238 | 19.1 | 1.97 | 142 | 1.6 | P. Munoz |   |
| 2016-05-19 | MW-13 | Routine | 14.27 | 5.86 | 200 | 19.9 | 1.48 | 96 | 0.7 | R. Tate |   |
| 2016-05-19 | MW-14 | Routine | 14.36 | 5.47 | 157 | 19.9 | 2.32 | 162 | 1.8 | R. Tate |   |
| 2016-08-01 | MW-1 | Routine | 19.37 | 5.43 | 125 | 20.2 | 3.84 | 163 | 2.3 | P. Munoz |   |
| 2016-08-01 | MW-2 | Routine | 22.43 | 6.05 | 257 | 18.1 | 2.81 | 121 | 5.2 | P. Munoz |   |
| 2016-08-01 | MW-3 | Routine | 16.4 | 5.86 | 225 | 20.6 | 3.63 | 175 | 2.9 | R. Tate |   |
| 2016-08-01 | MW-4 | Routine | 25.61 | 5.52 | 164 | 19.2 | 1.02 | 143 | 0.6 | P. Munoz |   |
| 2016-08-02 | MW-5 | Routine | 12.3 | 5.64 | 190 | 20 | 1.89 | 153 | 2.4 | R. Tate |   |
| 2016-08-02 | MW-6 | Routine | 9.7 | 6.12 | 199 | 18.7 | 0.76 | 122 | 1.5 | P. Munoz / R. Tate |   |
| 2016-08-02 | MW-7 | Routine | 10.88 | 5.82 | 141 | 19.6 | 1.06 | 170 | 0.9 | R. Tate |   |
| 2016-08-02 | MW-8 | Routine | 14.3 | 6.05 | 211 | 20.4 | 1.07 | 114 | 1.2 | R. Tate |   |
| 2016-08-03 | MW-9 | Routine | 8.78 | 6.25 | 810 | 19.4 | 2.86 | 184 | 1.7 | P. Munoz / R. Tate |   |
| 2016-08-03 | MW-10 | Routine | 10.02 | 5.6 | 151 | 19.3 | 2.04 | 190 | 1.8 | P. Munoz / R. Tate |   |
| 2016-08-03 | MW-11 | Routine | 14.01 | 6.16 | 228 | 20.8 | 3.41 | 200 | 1.4 | P. Munoz / R. Tate |   |
| 2016-08-03 | MW-12 | Routine | 12.78 | 5.91 | 226 | 20.3 | 0.44 | 143 | 2.1 | P. Munoz |   |
| 2016-08-04 | MW-13 | Routine | 15.37 | 5.78 | 191 | 20.6 | 1.94 | 111 | 2.3 | P. Munoz |   |
| 2016-08-04 | MW-14 | Routine | 15.71 | 5.59 | 168 | 20.7 | 2 | 100 | 3.1 | P. Munoz / R. Tate |   |
| 2016-10-17 | MW-1 | Routine | 18.86 | 5.69 | 142 | 19.5 | 0.99 | 134 | 2.8 | R. Tate |   |
| 2016-10-17 | MW-2 | Routine | 22.1 | 6.16 | 265 | 19.3 | 1.97 | 87 | 1.8 | P. Munoz / R. Tate |   |
| 2016-10-17 | MW-3 | Routine | 16.57 | 5.69 | 231 | 19.7 | 1.41 | 95 | 0.8 | P. Munoz |   |
| 2016-10-17 | MW-4 | Routine | 26.24 | 5.37 | 157 | 20.3 | 2.4 | 142 | 3.2 | R. Tate |   |
| 2016-10-18 | MW-5 | Routine | 13.03 | 5.6 | 165 | 19.2 | 4.2 | 143 | 1.8 | P. Munoz / R. Tate |   |
| 2016-10-18 | MW-6 | Routine | 11.09 | 5.84 | 221 | 19 | 1.09 | 191 | 2.5 | P. Munoz |   |
| 2016-10-18 | MW-7 | Routine | 10.79 | 5.9 | 148 | 20.8 | 3.27 | 112 | 1.6 | R. Tate |   |
| 2016-10-18 | MW-8 | Routine | 13.75 | 6.06 | 164 | 19.4 | 3.48 | 112 | 1.7 | R. Tate |   |
| 2016-10-19 | MW-9 | Routine | 9.07 | 6.02 | 851 | 18.7 | 2.71 | 183 | 2.7 | P. Munoz / R. Tate |   |
| 2016-10-19 | MW-10 | Routine | 10.81 | 5.58 | 172 | 20.3 | 1.34 | 170 | 0.6 | R. Tate |   |
| 2016-10-19 | MW-11 | Routine | 13.21 | 6.15 | 218 | 20.2 | 4.15 | 176 | 1 | P. Munoz |   |
| 2016-10-19 | MW-12 | Routine | 13.56 | 5.8 | 198 | 19.1 | 4.73 | 159 | 1.2 | R. Tate |   |
| 2016-10-20 | MW-13 | Routine | 13.52 | 5.83 | 204 | 19.7 | 1.2 | 138 | 2.2 | R. Tate |   |
| 2016-10-20 | MW-14 | Routine | 16.65 | 5.45 | 157 | 19 | 2.18 | 114 | 3.2 | R. Tate |   |
| 2017-01-09 | MW-1 | Routine | 17.95 | 5.59 | 138 | 16.2 | 3.04 | 97 | 1.2 | P. Munoz / R. Tate |   |

… (301 more rows in the original file)

## Harlow\_site\_map.png

[Open the file](inputs/Harlow_site_map.png) · picture, 235 KB

Picture, 1300 x 1066 pixels (235 KB).

## Harlow\_well\_table.xlsx

[Open the file](inputs/Harlow_well_table.xlsx) · Excel workbook, 6 KB

**Sheet: Wells**

| Well | Position relative to unit | Installed | TOC elev. (ft NAVD88) | Screen top (ft bgs) | Screen bottom (ft bgs) | Zone | Distance to waste boundary (ft) | Notes |
|---|---|---|---|---|---|---|---|---|
| MW-1 | Upgradient | 11/03/2015 | 622 | 28 | 38 | SAP/PWR | 370 |   |
| MW-2 | Upgradient | 11/03/2015 | 627.8 | 32 | 42 | PWR | 525 |   |
| MW-3 | Upgradient | 11/04/2015 | 616.1 | 25 | 35 | SAP/PWR | 220 | Low yield. Goes dry in drought. |
| MW-4 | Upgradient | 11/05/2015 | 628.9 | 35 | 45 | PWR | 480 |   |
| MW-5 | Downgradient | 11/09/2015 | 578 | 18 | 28 | SAP/PWR | 180 | Redeveloped 02/19/2019 |
| MW-6 | Downgradient | 11/09/2015 | 571 | 16 | 26 | SAP/PWR | 180 |   |
| MW-7 | Downgradient | 11/10/2015 | 569.3 | 17 | 27 | PWR | 175 |   |
| MW-8 | Downgradient | 11/10/2015 | 569.9 | 19 | 29 | PWR | 165 |   |
| MW-9 | Downgradient | 11/11/2015 | 565.5 | 14 | 24 | SAP/PWR | 45 | At dike toe, low point of the 1978 drainage |
| MW-10 | Downgradient | 11/11/2015 | 566.3 | 18 | 28 | PWR | 200 |   |
| MW-11 | Downgradient | 11/12/2015 | 571 | 20 | 30 | PWR | 220 |   |
| MW-12 | Downgradient | 11/12/2015 | 574 | 19 | 29 | SAP/PWR | 230 |   |
| MW-13 | Downgradient | 11/13/2015 | 582 | 22 | 32 | PWR | 170 |   |
| MW-14 | Downgradient | 11/13/2015 | 588.7 | 24 | 34 | PWR | 210 | Access by riprap road |
| MW-15 | Downgradient | 08/14/2024 | 559.7 | 15 | 25 | SAP/PWR | 350 | Installed for closure dewatering study. Not in the certified network. |
| SAP/PWR = saprolite to partially weathered rock transition; PWR = partially weathered rock. One continuous water table aquifer. |   |   |   |   |   |   |   |   |
| Certified network is MW-1 through MW-14 (certification of 10/12/2017). |   |   |   |   |   |   |   |   |

## PAS\_results\_2016-2020.csv

[Open the file](inputs/PAS_results_2016-2020.csv) · CSV table, 122 KB

| Lab ID | Location | Collected | Type | Parameter | Method | Result | Units | Rpt Limit | Flag | Report No |
|---|---|---|---|---|---|---|---|---|---|---|
| PA1603-001 | MW-1 | 03/14/2016 | REG | Boron, total | SW846 6020B | &lt;0.030 | mg/L | 0.03 | U | PAS-1603-2100 |
| PA1603-001 | MW-1 | 03/14/2016 | REG | Calcium, total | SW846 6020B | 12.3 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-001 | MW-1 | 03/14/2016 | REG | Chloride | EPA 300.0 | 4.50 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-001 | MW-1 | 03/14/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-001 | MW-1 | 03/14/2016 | REG | Sulfate as SO4 | EPA 300.0 | 7.6 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-001 | MW-1 | 03/14/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 85 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-002 | MW-2 | 03/14/2016 | REG | Boron, total | SW846 6020B | &lt;0.030 | mg/L | 0.03 | U | PAS-1603-2100 |
| PA1603-002 | MW-2 | 03/14/2016 | REG | Calcium, total | SW846 6020B | 23.8 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-002 | MW-2 | 03/14/2016 | REG | Chloride | EPA 300.0 | 7.46 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-002 | MW-2 | 03/14/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-002 | MW-2 | 03/14/2016 | REG | Sulfate as SO4 | EPA 300.0 | 33.5 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-002 | MW-2 | 03/14/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 158 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-003 | MW-3 | 03/14/2016 | REG | Boron, total | SW846 6020B | 0.031 | mg/L | 0.03 |   | PAS-1603-2100 |
| PA1603-003 | MW-3 | 03/14/2016 | REG | Calcium, total | SW846 6020B | 33.1 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-003 | MW-3 | 03/14/2016 | REG | Chloride | EPA 300.0 | 11.1 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-003 | MW-3 | 03/14/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-003 | MW-3 | 03/14/2016 | REG | Sulfate as SO4 | EPA 300.0 | 17.6 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-003 | MW-3 | 03/14/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 140 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-004 | MW-4 | 03/14/2016 | REG | Boron, total | SW846 6020B | &lt;0.030 | mg/L | 0.03 | U | PAS-1603-2100 |
| PA1603-004 | MW-4 | 03/14/2016 | REG | Calcium, total | SW846 6020B | 16.6 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-004 | MW-4 | 03/14/2016 | REG | Chloride | EPA 300.0 | 6.38 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-004 | MW-4 | 03/14/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-004 | MW-4 | 03/14/2016 | REG | Sulfate as SO4 | EPA 300.0 | 12.6 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-004 | MW-4 | 03/14/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 111 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-005 | MW-5 | 03/15/2016 | REG | Boron, total | SW846 6020B | 0.047 | mg/L | 0.03 |   | PAS-1603-2100 |
| PA1603-005 | MW-5 | 03/15/2016 | REG | Calcium, total | SW846 6020B | 19.0 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-005 | MW-5 | 03/15/2016 | REG | Chloride | EPA 300.0 | 6.84 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-005 | MW-5 | 03/15/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-005 | MW-5 | 03/15/2016 | REG | Sulfate as SO4 | EPA 300.0 | 14.5 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-005 | MW-5 | 03/15/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 112 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-006 | MW-6 | 03/15/2016 | REG | Boron, total | SW846 6020B | 0.050 | mg/L | 0.03 |   | PAS-1603-2100 |
| PA1603-006 | MW-6 | 03/15/2016 | REG | Calcium, total | SW846 6020B | 22.8 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-006 | MW-6 | 03/15/2016 | REG | Chloride | EPA 300.0 | 9.81 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-006 | MW-6 | 03/15/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-006 | MW-6 | 03/15/2016 | REG | Sulfate as SO4 | EPA 300.0 | 23.1 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-006 | MW-6 | 03/15/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 132 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-007 | MW-7 | 03/15/2016 | REG | Boron, total | SW846 6020B | 0.035 | mg/L | 0.03 |   | PAS-1603-2100 |
| PA1603-007 | MW-7 | 03/15/2016 | REG | Calcium, total | SW846 6020B | 13.8 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-007 | MW-7 | 03/15/2016 | REG | Chloride | EPA 300.0 | 4.72 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-007 | MW-7 | 03/15/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-007 | MW-7 | 03/15/2016 | REG | Sulfate as SO4 | EPA 300.0 | 9.2 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-007 | MW-7 | 03/15/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 95 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-008 | MW-8 | 03/15/2016 | REG | Boron, total | SW846 6020B | 0.039 | mg/L | 0.03 |   | PAS-1603-2100 |
| PA1603-008 | MW-8 | 03/15/2016 | REG | Calcium, total | SW846 6020B | 21.5 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-008 | MW-8 | 03/15/2016 | REG | Chloride | EPA 300.0 | 8.66 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-008 | MW-8 | 03/15/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-008 | MW-8 | 03/15/2016 | REG | Sulfate as SO4 | EPA 300.0 | 15.4 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-008 | MW-8 | 03/15/2016 | REG | Residue, Filterable (TDS) | SM 2540C | 120 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-009 | MW-8 | 03/15/2016 | DUP | Boron, total | SW846 6020B | 0.041 | mg/L | 0.03 |   | PAS-1603-2100 |
| PA1603-009 | MW-8 | 03/15/2016 | DUP | Calcium, total | SW846 6020B | 21.7 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-009 | MW-8 | 03/15/2016 | DUP | Chloride | EPA 300.0 | 8.46 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-009 | MW-8 | 03/15/2016 | DUP | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-009 | MW-8 | 03/15/2016 | DUP | Sulfate as SO4 | EPA 300.0 | 15.1 | mg/L | 1.0 |   | PAS-1603-2100 |
| PA1603-009 | MW-8 | 03/15/2016 | DUP | Residue, Filterable (TDS) | SM 2540C | 123 | mg/L | 10.0 |   | PAS-1603-2100 |
| PA1603-010 | MW-9 | 03/16/2016 | REG | Boron, total | SW846 6020B | 1.31 | mg/L | 0.03 |   | PAS-1603-2100 |
| PA1603-010 | MW-9 | 03/16/2016 | REG | Calcium, total | SW846 6020B | 92.5 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-010 | MW-9 | 03/16/2016 | REG | Chloride | EPA 300.0 | 10.6 | mg/L | 0.5 |   | PAS-1603-2100 |
| PA1603-010 | MW-9 | 03/16/2016 | REG | Fluoride | EPA 300.0 | &lt;0.20 | mg/L | 0.2 | U | PAS-1603-2100 |
| PA1603-010 | MW-9 | 03/16/2016 | REG | Sulfate as SO4 | EPA 300.0 | 191 | mg/L | 1.0 |   | PAS-1603-2100 |

… (1,369 more rows in the original file)

## Resample\_trip\_2025-12.eml

[Open the file](inputs/Resample_trip_2025-12.eml) · email, 1 KB

```
From: Paul Munoz <pmunoz@burntforkhydro.com>
To: Sven Martinez <smartinez@burntforkhydro.com>
Cc: Fatima Stephens <fstephens@burntforkhydro.com>
Date: Thu, 11 Dec 2025 07:52:18 -0500
Subject: Harlow resamples done

Sven,

Resamples are done and the cooler went to Tallulah last night. I pulled five
wells off the list from the old sheet:

  MW-6   12/9    calcium came up CHECK
  MW-7   12/9    pH came up CHECK (low side), field pH only but I filled bottles anyway
  MW-8   12/9    fluoride CHECK
  MW-13  12/10   boron CHECK
  MW-14  12/10   fluoride CHECK

Same bottle set at all five, full Appendix III list, dup at MW-8. Nothing
odd in the purges. Nothing else was on the list so I did not open the
other wells.

I have the truck and the bladder pump reserved for Harlow on Wed 1/14 for
the transducer downloads. After that the pump goes to the Elberton job
until the second week of February. TAL will do a 5 day turn on anions and
metals if we ask when we drop off.

Paul

Paul Munoz
Field Services, Burnt Fork Hydrogeologic, LLC
Decatur Street SE, Atlanta
```

## TAL\_EDD\_2021-2025S.csv

[Open the file](inputs/TAL_EDD_2021-2025S.csv) · CSV table, 87 KB

| sys\_sample\_code | sys\_loc\_code | sample\_date | sample\_type\_code | parent\_sample\_code | lab\_anl\_method | cas\_rn | chemical\_name | result\_value | result\_unit | detect\_flag | method\_detection\_limit | reporting\_detection\_limit | dilution\_factor | lab\_qualifiers | validator\_qualifiers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HAR-MW01-S21 | MW-01 | 2021-04-19 | N |   | SW846 6020B | 7440-42-8 | Boron | 33 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW01-S21 | MW-01 | 2021-04-19 | N |   | SW846 6020B | 7440-70-2 | Calcium | 11.1 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW01-S21 | MW-01 | 2021-04-19 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 4.37 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW01-S21 | MW-01 | 2021-04-19 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW01-S21 | MW-01 | 2021-04-19 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 8.0 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW01-S21 | MW-01 | 2021-04-19 | N |   | SM 2540C | TDS | Total Dissolved Solids | 83 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW02-S21 | MW-02 | 2021-04-19 | N |   | SW846 6020B | 7440-42-8 | Boron | 32 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW02-S21 | MW-02 | 2021-04-19 | N |   | SW846 6020B | 7440-70-2 | Calcium | 22.3 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW02-S21 | MW-02 | 2021-04-19 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 7.93 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW02-S21 | MW-02 | 2021-04-19 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW02-S21 | MW-02 | 2021-04-19 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 34.9 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW02-S21 | MW-02 | 2021-04-19 | N |   | SM 2540C | TDS | Total Dissolved Solids | 166 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW03-S21 | MW-03 | 2021-04-19 | N |   | SW846 6020B | 7440-42-8 | Boron | 37 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW03-S21 | MW-03 | 2021-04-19 | N |   | SW846 6020B | 7440-70-2 | Calcium | 32.7 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW03-S21 | MW-03 | 2021-04-19 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 10.7 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW03-S21 | MW-03 | 2021-04-19 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW03-S21 | MW-03 | 2021-04-19 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 19.3 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW03-S21 | MW-03 | 2021-04-19 | N |   | SM 2540C | TDS | Total Dissolved Solids | 148 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW04-S21 | MW-04 | 2021-04-19 | N |   | SW846 6020B | 7440-42-8 | Boron | 30 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW04-S21 | MW-04 | 2021-04-19 | N |   | SW846 6020B | 7440-70-2 | Calcium | 18.5 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW04-S21 | MW-04 | 2021-04-19 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 5.47 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW04-S21 | MW-04 | 2021-04-19 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW04-S21 | MW-04 | 2021-04-19 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 11.4 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW04-S21 | MW-04 | 2021-04-19 | N |   | SM 2540C | TDS | Total Dissolved Solids | 105 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW05-S21 | MW-05 | 2021-04-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 44 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW05-S21 | MW-05 | 2021-04-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 17.4 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW05-S21 | MW-05 | 2021-04-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 6.08 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW05-S21 | MW-05 | 2021-04-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW05-S21 | MW-05 | 2021-04-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 15.8 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW05-S21 | MW-05 | 2021-04-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 110 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW06-S21 | MW-06 | 2021-04-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 29 | ug/L | Y | 9 | 30 | 1 | J |   |
| HAR-MW06-S21 | MW-06 | 2021-04-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 24.1 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW06-S21 | MW-06 | 2021-04-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 9.02 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW06-S21 | MW-06 | 2021-04-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW06-S21 | MW-06 | 2021-04-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 22.5 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW06-S21 | MW-06 | 2021-04-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 127 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW07-S21 | MW-07 | 2021-04-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 34 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW07-S21 | MW-07 | 2021-04-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 14.5 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW07-S21 | MW-07 | 2021-04-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 5.03 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW07-S21 | MW-07 | 2021-04-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW07-S21 | MW-07 | 2021-04-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 9.6 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW07-S21 | MW-07 | 2021-04-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 84 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW08-S21 | MW-08 | 2021-04-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 40 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW08-S21 | MW-08 | 2021-04-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 20.8 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW08-S21 | MW-08 | 2021-04-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 7.92 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW08-S21 | MW-08 | 2021-04-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW08-S21 | MW-08 | 2021-04-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 16.7 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW08-S21 | MW-08 | 2021-04-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 120 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW09-S21 | MW-09 | 2021-04-21 | N |   | SW846 6020B | 7440-42-8 | Boron | 1300 | ug/L | Y | 45 | 150 | 5 |   |   |
| HAR-MW09-S21 | MW-09 | 2021-04-21 | N |   | SW846 6020B | 7440-70-2 | Calcium | 87.6 | mg/L | Y | 0.6 | 2.5 | 5 |   |   |
| HAR-MW09-S21 | MW-09 | 2021-04-21 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 11.3 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW09-S21 | MW-09 | 2021-04-21 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW09-S21 | MW-09 | 2021-04-21 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 223 | mg/L | Y | 4 | 10 | 10 |   |   |
| HAR-MW09-S21 | MW-09 | 2021-04-21 | N |   | SM 2540C | TDS | Total Dissolved Solids | 521 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW10-S21 | MW-10 | 2021-04-21 | N |   | SW846 6020B | 7440-42-8 | Boron | 34 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW10-S21 | MW-10 | 2021-04-21 | N |   | SW846 6020B | 7440-70-2 | Calcium | 12.2 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW10-S21 | MW-10 | 2021-04-21 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 4.89 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW10-S21 | MW-10 | 2021-04-21 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW10-S21 | MW-10 | 2021-04-21 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 1.33 | mg/L | Y | 0.4 | 1 | 1 |   |   |

… (820 more rows and more columns in the original file)

## TAL\_EDD\_680-256488-1\_Oct2025.csv

[Open the file](inputs/TAL_EDD_680-256488-1_Oct2025.csv) · CSV table, 10 KB

| sys\_sample\_code | sys\_loc\_code | sample\_date | sample\_type\_code | parent\_sample\_code | lab\_anl\_method | cas\_rn | chemical\_name | result\_value | result\_unit | detect\_flag | method\_detection\_limit | reporting\_detection\_limit | dilution\_factor | lab\_qualifiers | validator\_qualifiers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HAR-MW01-F25 | MW-01 | 2025-10-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 30 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW01-F25 | MW-01 | 2025-10-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 11.9 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW01-F25 | MW-01 | 2025-10-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 3.98 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW01-F25 | MW-01 | 2025-10-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW01-F25 | MW-01 | 2025-10-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 8.2 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW01-F25 | MW-01 | 2025-10-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 83 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW02-F25 | MW-02 | 2025-10-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 31 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW02-F25 | MW-02 | 2025-10-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 21.6 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW02-F25 | MW-02 | 2025-10-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 7.55 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW02-F25 | MW-02 | 2025-10-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW02-F25 | MW-02 | 2025-10-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 36.0 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW02-F25 | MW-02 | 2025-10-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 168 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-DUP01-F25 | MW-02 | 2025-10-20 | FD | HAR-MW02-F25 | SW846 6020B | 7440-42-8 | Boron | 32 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-DUP01-F25 | MW-02 | 2025-10-20 | FD | HAR-MW02-F25 | SW846 6020B | 7440-70-2 | Calcium | 21.6 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-DUP01-F25 | MW-02 | 2025-10-20 | FD | HAR-MW02-F25 | EPA 300.0 | 16887-00-6 | Chloride | 7.31 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-DUP01-F25 | MW-02 | 2025-10-20 | FD | HAR-MW02-F25 | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-DUP01-F25 | MW-02 | 2025-10-20 | FD | HAR-MW02-F25 | EPA 300.0 | 14808-79-8 | Sulfate | 37.4 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-DUP01-F25 | MW-02 | 2025-10-20 | FD | HAR-MW02-F25 | SM 2540C | TDS | Total Dissolved Solids | 164 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW03-F25 | MW-03 | 2025-10-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 39 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW03-F25 | MW-03 | 2025-10-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 29.5 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW03-F25 | MW-03 | 2025-10-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 11.5 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW03-F25 | MW-03 | 2025-10-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW03-F25 | MW-03 | 2025-10-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 20.3 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW03-F25 | MW-03 | 2025-10-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 150 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW04-F25 | MW-04 | 2025-10-20 | N |   | SW846 6020B | 7440-42-8 | Boron | 28 | ug/L | Y | 9 | 30 | 1 | J |   |
| HAR-MW04-F25 | MW-04 | 2025-10-20 | N |   | SW846 6020B | 7440-70-2 | Calcium | 17.5 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW04-F25 | MW-04 | 2025-10-20 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 5.79 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW04-F25 | MW-04 | 2025-10-20 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW04-F25 | MW-04 | 2025-10-20 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 12.1 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW04-F25 | MW-04 | 2025-10-20 | N |   | SM 2540C | TDS | Total Dissolved Solids | 111 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW05-F25 | MW-05 | 2025-10-21 | N |   | SW846 6020B | 7440-42-8 | Boron | 33 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW05-F25 | MW-05 | 2025-10-21 | N |   | SW846 6020B | 7440-70-2 | Calcium | 17.2 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW05-F25 | MW-05 | 2025-10-21 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 5.97 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW05-F25 | MW-05 | 2025-10-21 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW05-F25 | MW-05 | 2025-10-21 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 13.8 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW05-F25 | MW-05 | 2025-10-21 | N |   | SM 2540C | TDS | Total Dissolved Solids | 108 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW06-F25 | MW-06 | 2025-10-21 | N |   | SW846 6020B | 7440-42-8 | Boron | 27 | ug/L | Y | 9 | 30 | 1 | J |   |
| HAR-MW06-F25 | MW-06 | 2025-10-21 | N |   | SW846 6020B | 7440-70-2 | Calcium | 29.6 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW06-F25 | MW-06 | 2025-10-21 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 9.37 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW06-F25 | MW-06 | 2025-10-21 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW06-F25 | MW-06 | 2025-10-21 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 22.5 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW06-F25 | MW-06 | 2025-10-21 | N |   | SM 2540C | TDS | Total Dissolved Solids | 137 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW07-F25 | MW-07 | 2025-10-21 | N |   | SW846 6020B | 7440-42-8 | Boron | 24 | ug/L | Y | 9 | 30 | 1 | J |   |
| HAR-MW07-F25 | MW-07 | 2025-10-21 | N |   | SW846 6020B | 7440-70-2 | Calcium | 15.7 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW07-F25 | MW-07 | 2025-10-21 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 4.41 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW07-F25 | MW-07 | 2025-10-21 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW07-F25 | MW-07 | 2025-10-21 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 10.8 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW07-F25 | MW-07 | 2025-10-21 | N |   | SM 2540C | TDS | Total Dissolved Solids | 92 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW08-F25 | MW-08 | 2025-10-21 | N |   | SW846 6020B | 7440-42-8 | Boron | 30 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW08-F25 | MW-08 | 2025-10-21 | N |   | SW846 6020B | 7440-70-2 | Calcium | 20.8 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW08-F25 | MW-08 | 2025-10-21 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 7.69 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW08-F25 | MW-08 | 2025-10-21 | N |   | EPA 300.0 | 16984-48-8 | Fluoride | 0.13 | mg/L | Y | 0.05 | 0.1 | 1 |   |   |
| HAR-MW08-F25 | MW-08 | 2025-10-21 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 17.4 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW08-F25 | MW-08 | 2025-10-21 | N |   | SM 2540C | TDS | Total Dissolved Solids | 119 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW09-F25 | MW-09 | 2025-10-22 | N |   | SW846 6020B | 7440-42-8 | Boron | 1380 | ug/L | Y | 45 | 150 | 5 |   |   |
| HAR-MW09-F25 | MW-09 | 2025-10-22 | N |   | SW846 6020B | 7440-70-2 | Calcium | 94.2 | mg/L | Y | 0.6 | 2.5 | 5 |   |   |
| HAR-MW09-F25 | MW-09 | 2025-10-22 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 9.91 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW09-F25 | MW-09 | 2025-10-22 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW09-F25 | MW-09 | 2025-10-22 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 212 | mg/L | Y | 4 | 10 | 10 |   |   |

… (43 more rows and more columns in the original file)

## TAL\_EDD\_680-258917-1\_Dec2025.csv

[Open the file](inputs/TAL_EDD_680-258917-1_Dec2025.csv) · CSV table, 4 KB

| sys\_sample\_code | sys\_loc\_code | sample\_date | sample\_type\_code | parent\_sample\_code | lab\_anl\_method | cas\_rn | chemical\_name | result\_value | result\_unit | detect\_flag | method\_detection\_limit | reporting\_detection\_limit | dilution\_factor | lab\_qualifiers | validator\_qualifiers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HAR-MW06-F25R | MW-06 | 2025-12-09 | N |   | SW846 6020B | 7440-42-8 | Boron | 33 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW06-F25R | MW-06 | 2025-12-09 | N |   | SW846 6020B | 7440-70-2 | Calcium | 25.1 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW06-F25R | MW-06 | 2025-12-09 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 8.91 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW06-F25R | MW-06 | 2025-12-09 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW06-F25R | MW-06 | 2025-12-09 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 22.9 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW06-F25R | MW-06 | 2025-12-09 | N |   | SM 2540C | TDS | Total Dissolved Solids | 159 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW07-F25R | MW-07 | 2025-12-09 | N |   | SW846 6020B | 7440-42-8 | Boron | 41 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW07-F25R | MW-07 | 2025-12-09 | N |   | SW846 6020B | 7440-70-2 | Calcium | 15.3 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW07-F25R | MW-07 | 2025-12-09 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 4.77 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW07-F25R | MW-07 | 2025-12-09 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW07-F25R | MW-07 | 2025-12-09 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 10.8 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW07-F25R | MW-07 | 2025-12-09 | N |   | SM 2540C | TDS | Total Dissolved Solids | 95 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW08-F25R | MW-08 | 2025-12-09 | N |   | SW846 6020B | 7440-42-8 | Boron | 29 | ug/L | Y | 9 | 30 | 1 | J |   |
| HAR-MW08-F25R | MW-08 | 2025-12-09 | N |   | SW846 6020B | 7440-70-2 | Calcium | 20.1 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW08-F25R | MW-08 | 2025-12-09 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 8.31 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW08-F25R | MW-08 | 2025-12-09 | N |   | EPA 300.0 | 16984-48-8 | Fluoride | 0.12 | mg/L | Y | 0.05 | 0.1 | 1 |   |   |
| HAR-MW08-F25R | MW-08 | 2025-12-09 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 16.6 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW08-F25R | MW-08 | 2025-12-09 | N |   | SM 2540C | TDS | Total Dissolved Solids | 123 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW13-F25R | MW-13 | 2025-12-10 | N |   | SW846 6020B | 7440-42-8 | Boron | 126 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW13-F25R | MW-13 | 2025-12-10 | N |   | SW846 6020B | 7440-70-2 | Calcium | 25.6 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW13-F25R | MW-13 | 2025-12-10 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 6.71 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW13-F25R | MW-13 | 2025-12-10 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW13-F25R | MW-13 | 2025-12-10 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 20.9 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW13-F25R | MW-13 | 2025-12-10 | N |   | SM 2540C | TDS | Total Dissolved Solids | 131 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-MW14-F25R | MW-14 | 2025-12-10 | N |   | SW846 6020B | 7440-42-8 | Boron | 38 | ug/L | Y | 9 | 30 | 1 |   |   |
| HAR-MW14-F25R | MW-14 | 2025-12-10 | N |   | SW846 6020B | 7440-70-2 | Calcium | 16.0 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-MW14-F25R | MW-14 | 2025-12-10 | N |   | EPA 300.0 | 16887-00-6 | Chloride | 10.2 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-MW14-F25R | MW-14 | 2025-12-10 | N |   | EPA 300.0 | 16984-48-8 | Fluoride |   | mg/L | N | 0.05 | 0.1 | 1 | U |   |
| HAR-MW14-F25R | MW-14 | 2025-12-10 | N |   | EPA 300.0 | 14808-79-8 | Sulfate | 12.0 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-MW14-F25R | MW-14 | 2025-12-10 | N |   | SM 2540C | TDS | Total Dissolved Solids | 104 | mg/L | Y | 5 | 10 | 1 |   |   |
| HAR-DUP01-F25R | MW-08 | 2025-12-09 | FD | HAR-MW08-F25R | SW846 6020B | 7440-42-8 | Boron | 29 | ug/L | Y | 9 | 30 | 1 | J |   |
| HAR-DUP01-F25R | MW-08 | 2025-12-09 | FD | HAR-MW08-F25R | SW846 6020B | 7440-70-2 | Calcium | 20.6 | mg/L | Y | 0.12 | 0.5 | 1 |   |   |
| HAR-DUP01-F25R | MW-08 | 2025-12-09 | FD | HAR-MW08-F25R | EPA 300.0 | 16887-00-6 | Chloride | 8.31 | mg/L | Y | 0.2 | 1 | 1 |   |   |
| HAR-DUP01-F25R | MW-08 | 2025-12-09 | FD | HAR-MW08-F25R | EPA 300.0 | 16984-48-8 | Fluoride | 0.12 | mg/L | Y | 0.05 | 0.1 | 1 |   |   |
| HAR-DUP01-F25R | MW-08 | 2025-12-09 | FD | HAR-MW08-F25R | EPA 300.0 | 14808-79-8 | Sulfate | 16.3 | mg/L | Y | 0.4 | 1 | 1 |   |   |
| HAR-DUP01-F25R | MW-08 | 2025-12-09 | FD | HAR-MW08-F25R | SM 2540C | TDS | Total Dissolved Solids | 123 | mg/L | Y | 5 | 10 | 1 |   |   |

… (more columns in the original file)
