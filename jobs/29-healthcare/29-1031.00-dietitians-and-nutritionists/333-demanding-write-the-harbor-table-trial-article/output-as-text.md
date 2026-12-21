# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harbor\_Table\_analysis\_workbook.xlsx

[Open the file](output/Harbor_Table_analysis_workbook.xlsx) · Excel workbook, 883 KB

**Sheet: README**

| Harbor Table menu trial (NSR-2024-07): analysis workbook |   |
|---|---|
| Supports the manuscript draft of April 2026. Analysis: A. Duncan. Independent check: J. Petrov (to be done). |   |
| How to follow a number |   |
| 1 | Find it on Number\_index. The source cell is linked. |
| 2 | Means, counts and percentages are live formulas on the T and S sheets. They read Calc\_Residents, which reads the Raw\_ sheets. |
| 3 | Model results are on Models. They come from the Python code on sheet Code. Eight main models are refitted in Excel on the blue M\_ sheets, given the REML variance components. Column U on Models shows the gap between Excel and Python. |
| 4 | Raw\_ sheets are unaltered copies of 04\_trial\_dataset\_locked\_2026-01-30.xlsx, 05\_urine\_lab\_export.csv and 06\_cycle\_menu\_nutrient\_analysis.xlsx. |
| Colors |   |
| Yellow | Value typed in from the Python output |
| Blue tab | Excel refit of a model |
| Green tab | Manuscript table or figure |
| Gray tab | Copy of source data |
| Main results |   |
| Systolic pressure, mm Hg (primary; p = 0.074) | −4.6 (95% CI −9.9 to 0.6) |
| Urinary sodium, mmol/24 h (not tested) | −32 (95% CI −46 to −18) |
| Diastolic pressure, mm Hg (not tested) | −3.1 (95% CI −5.8 to −0.4) |
| Weight loss of 5% or more, percentage points | 21 (95% CI 11 to 32) |
| Energy intake, kcal/day | −175 (95% CI −227 to −124) |
| Points for J. Petrov to confirm |   |
| a | Degrees of freedom: Kenward-Roger (about 9 for the main models). A fixed 12 − 3 = 9 df gives the same conclusions: primary −9.8 to 0.5, p = 0.074. |
| b | Missing data (SAP 7a): repeated-measures model with weeks 12 and 24, all effects crossed with visit, random effects for community, community by visit, and resident. Multiple imputation was the other option in the plan and was not run. |
| c | SAP 7b: only C04 counts as a break of more than 14 days. C09 is handled in a post hoc analysis. |
| d | Weight loss of 5% or more and orthostatic drop: linear mixed model on the 0/1 outcome, so the estimate is a risk difference. The plan did not name a model. |
| e | Orthostatic drop: visit systolic (mean of readings 2 and 3) minus the one standing reading, 20 or more. |
| f | “After allocation release” means a consent date of 3 March 2025 or later. This analysis was not in the plan and is labeled post hoc. |
| g | Interaction p-values have about 214 df because that contrast is within communities. A lower df would not change the reading (p = 0.92 and 0.37). |
| Sheets |   |
| Number\_index | Manuscript number to source cell |
| Models | All 30 model results |
| Flow | Figure 1 |
| T1\_Baseline | Table 1 |
| T2\_BP\_sodium | Table 2 |
| T3\_Safety | Table 3 |
| Fig3\_Data | Figure 3 and arithmetic in the Discussion |
| S1\_Menus | Table S1 |
| S2\_Missing | Table S2 |
| S3\_Late\_consent | Table S3 |
| S4\_Communities | Table S4 |
| S5\_Drugs\_events | Table S5 |
| M\_SBP | Excel refit of a model |
| M\_UrineNa | Excel refit of a model |
| M\_DBP | Excel refit of a model |
| M\_Weight | Excel refit of a model |
| M\_WtLoss5 | Excel refit of a model |
| M\_Energy24 | Excel refit of a model |
| M\_SBP\_noLate | Excel refit of a model |
| M\_SBP\_140plus | Excel refit of a model |
| Board\_check | Why the February board figures differ |
| Data\_checks | Data integrity and code checks |
| CONSORT | Where each reporting item is in the manuscript |
| Calc\_Residents | One row per resident, all derived values |
| Calc\_BP | Visit blood pressure |
| Calc\_Urine | Validity and 24-hour sodium |
| Calc\_Events | Events with arm |
| Calc\_Drugs | Drug changes with arm |
| Code | Analysis code |
| Raw\_communities | Source data, unaltered |
| Raw\_screening | Source data, unaltered |
| Raw\_residents | Source data, unaltered |
| Raw\_blood\_pressure | Source data, unaltered |

… (9 more rows in the original file)

**Sheet: Number\_index**

| Every result in the manuscript text and Figure 2, with its source |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Follow the source cell to the Models, table or M\_ sheet, then to Calc\_Residents, then to the Raw\_ sheets (copies of the locked files). Table cells are checked one by one on the T and S sheets. |   |   |   |   |   |   |   |
| Numbers checked here |   | 157 | Not matching | 0 | Table rows checked / not matching | 123 | 0 |
| # | Where in the manuscript | Number | As printed | Source sheet | Source cell | Value in source (live) | Match |
| 1 | Abstract; Results | Residents enrolled | 262 | Flow | B15 | 262 | OK |
| 2 | Results | Residents assessed | 485 | Flow | B5 | 485 | OK |
| 3 | Results | Enrolled, MENU | 131 | Flow | C15 | 131 | OK |
| 4 | Results | Enrolled, USUAL | 131 | Flow | D15 | 131 | OK |
| 5 | Results | Mean age | 83 | T1\_Baseline | B30 | 83.4504 | OK |
| 6 | Results | Women, % | 68 | T1\_Baseline | C30 | 0.6794 | OK |
| 7 | Results | Baseline systolic, MENU, consented after release | 148 | S3\_Late\_consent | F8 | 148 | OK |
| 8 | Results | Baseline systolic, MENU, consented before release | 139.7 | S3\_Late\_consent | C8 | 139.688 | OK |
| 9 | Results | Week 24 data, MENU | 107 | Flow | C24 | 107 | OK |
| 10 | Results | Week 24 data, USUAL | 114 | Flow | D24 | 114 | OK |
| 11 | Results | Withdrew from study meals, MENU | 11 | Flow | C19 | 11 | OK |
| 12 | Results | Withdrew from study meals, USUAL | 0 | Flow | D19 | 0 | OK |
| 13 | Results | Consented after release, all | 30 | Flow | B17 | 30 | OK |
| 14 | Methods | Consented after release, MENU | 22 | Flow | C17 | 22 | OK |
| 15 | Methods | Consented after release, USUAL | 8 | Flow | D17 | 8 | OK |
| 16 | Abstract; Methods | Sodium as offered, MENU, mg | 2385 | T2\_BP\_sodium | E11 | 2385.04 | OK |
| 17 | Abstract; Methods | Sodium as offered, USUAL, mg | 3550 | T2\_BP\_sodium | J11 | 3549.93 | OK |
| 18 | Discussion | Difference in sodium offered, mg | 1165 | T2\_BP\_sodium | L11 | -1164.89 | OK |
| 19 | Methods | Sodium in one packet, mg | 295 | Fig3\_Data | E25 | 295.031 | OK |
| 20 | Abstract; Results; Table 2; Figure 2 | Systolic pressure, primary: estimate | -4.6 | Models | J5 | -4.6484 | OK |
| 21 | Abstract; Results; Table 2; Figure 2 | Systolic pressure, primary: CI limit 1 | -9.9 | Models | M5 | -9.855 | OK |
| 22 | Abstract; Results; Table 2; Figure 2 | Systolic pressure, primary: CI limit 2 | 0.6 | Models | N5 | 0.5582 | OK |
| 23 | Abstract; Results | Systolic pressure, primary: p | 0.074 | Models | O5 | 0.0741 | OK |
| 24 | Results; Limitations | Systolic pressure: ICC | 0.039 | Models | R5 | 0.0394 | OK |
| 25 | Abstract; Results | Primary: systolic BP, week 24: n, MENU | 107 | Models | G5 | 107 | OK |
| 26 | Abstract; Results | Primary: systolic BP, week 24: n, USUAL | 114 | Models | H5 | 114 | OK |
| 27 | Abstract; Results | Urinary sodium, mmol lower: estimate | 32 | Models | J6 | -32.2305 | OK |
| 28 | Abstract; Results | Urinary sodium, mmol lower: CI limit 1 | 18 | Models | N6 | -18.3509 | OK |
| 29 | Abstract; Results | Urinary sodium, mmol lower: CI limit 2 | 46 | Models | M6 | -46.1101 | OK |
| 30 | Abstract; Results | 24-h urinary sodium, week 24: n, MENU | 100 | Models | G6 | 100 | OK |
| 31 | Abstract; Results | 24-h urinary sodium, week 24: n, USUAL | 97 | Models | H6 | 97 | OK |
| 32 | Results | Urinary sodium difference, mg lower | 741 | Fig3\_Data | E31 | -740.98 | OK |
| 33 | Table 2 note | Urinary sodium: ICC | 0.044 | Models | R6 | 0.0443 | OK |
| 34 | Abstract; Results | Diastolic pressure, mm Hg lower: estimate | 3.1 | Models | J7 | -3.1084 | OK |
| 35 | Abstract; Results | Diastolic pressure, mm Hg lower: CI limit 1 | 0.4 | Models | N7 | -0.4091 | OK |
| 36 | Abstract; Results | Diastolic pressure, mm Hg lower: CI limit 2 | 5.8 | Models | M7 | -5.8077 | OK |
| 37 | Results; Table 2 | Diastolic BP, week 24: n, MENU | 107 | Models | G7 | 107 | OK |
| 38 | Results; Table 2 | Diastolic BP, week 24: n, USUAL | 114 | Models | H7 | 114 | OK |
| 39 | Table 2 note | Diastolic pressure: ICC | 0.01 | Models | R7 | 0.0098 | OK |
| 40 | Abstract; Results; Table S3B | Systolic pressure without late consents: estimate | -3 | Models | J10 | -2.9924 | OK |
| 41 | Abstract; Results; Table S3B | Systolic pressure without late consents: CI limit 1 | -10.1 | Models | M10 | -10.0679 | OK |
| 42 | Abstract; Results; Table S3B | Systolic pressure without late consents: CI limit 2 | 4.1 | Models | N10 | 4.0831 | OK |
| 43 | Figure 2; Table S3B | Systolic BP without residents who consented after allocation release: n, MENU | 86 | Models | G10 | 86 | OK |
| 44 | Figure 2; Table S3B | Systolic BP without residents who consented after allocation release: n, USUAL | 107 | Models | H10 | 107 | OK |
| 45 | Table S3B | Urinary sodium without late consents: estimate | -31 | Models | J11 | -31.0817 | OK |
| 46 | Table S3B | Urinary sodium without late consents: CI limit 1 | -44 | Models | M11 | -44.4566 | OK |
| 47 | Table S3B | Urinary sodium without late consents: CI limit 2 | -18 | Models | N11 | -17.7069 | OK |
| 48 | Table S3B | Urinary sodium, same exclusion: n, MENU | 82 | Models | G11 | 82 | OK |
| 49 | Table S3B | Urinary sodium, same exclusion: n, USUAL | 92 | Models | H11 | 92 | OK |
| 50 | Table S3B | Diastolic without late consents: estimate | -3.1 | Models | J12 | -3.1153 | OK |
| 51 | Table S3B | Diastolic without late consents: CI limit 1 | -6.5 | Models | M12 | -6.5294 | OK |
| 52 | Table S3B | Diastolic without late consents: CI limit 2 | 0.3 | Models | N12 | 0.2988 | OK |
| 53 | Table S3B | Body weight without late consents: estimate | -1.9 | Models | J13 | -1.8998 | OK |
| 54 | Table S3B | Body weight without late consents: CI limit 1 | -2.7 | Models | M13 | -2.7254 | OK |
| 55 | Table S3B | Body weight without late consents: CI limit 2 | -1.1 | Models | N13 | -1.0742 | OK |
| 56 | Table S3B | Weight loss 5%+ without late consents, points: estimate | 21 | Models | J14 | 0.2123 | OK |

… (101 more rows in the original file)

**Sheet: Models**

| All model results at full precision |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = values from the Python code on sheet Code (REML, Kenward-Roger). Differences are MENU minus USUAL. p-values in grey italics are nominal only: the analysis plan stops testing after the primary result, so they are not in the manuscript. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Analysis | Class | Outcome column (Calc\_Residents) | Adjusted for | Who is included | n MENU | n USUAL | Communities | Estimate | SE (Kenward-Roger) | df (Kenward-Roger) | 95% CI low | 95% CI high | p | Community variance |
| sbp | Primary: systolic BP, week 24 | Primary (SAP 3) | sbp24 | sbp0, large | All with the values needed | 107 | 114 | 12 | -4.6484 | 2.2979 | 8.9068 | -9.855 | 0.5582 | 0.0741 | 6.7729 |
| na | 24-h urinary sodium, week 24 | Secondary 1 (SAP 4) | na24 | na0, large | All with the values needed | 100 | 97 | 12 | -32.2305 | 6.1427 | 9.0695 | -46.1101 | -18.3509 | 0.0005 | 47.8141 |
| dbp | Diastolic BP, week 24 | Secondary 2 (SAP 4) | dbp24 | dbp0, large | All with the values needed | 107 | 114 | 12 | -3.1084 | 1.1922 | 8.9515 | -5.8077 | -0.4091 | 0.0285 | 0.6522 |
| sbp\_noC04 | Systolic BP without C04 | Sensitivity b (SAP 7) | sbp24 | sbp0, large | Not community C04 | 88 | 114 | 11 | -4.2522 | 2.5386 | 7.9733 | -10.1097 | 1.6053 | 0.1326 | 7.724 |
| sbp\_noC04C09 | Systolic BP without C04 and C09 | Post hoc | sbp24 | sbp0, large | Not C04 or C09 | 88 | 93 | 10 | -4.6835 | 2.7327 | 6.985 | -11.148 | 1.781 | 0.1304 | 9.1501 |
| sbp\_early | Systolic BP without residents who consented after allocation release | Post hoc | sbp24 | sbp0, large | Consent before 3 March 2025 | 86 | 107 | 12 | -2.9924 | 3.1141 | 8.7501 | -10.0679 | 4.0831 | 0.3624 | 17.7857 |
| na\_early | Urinary sodium, same exclusion | Post hoc | na24 | na0, large | Consent before 3 March 2025 | 82 | 92 | 12 | -31.0817 | 5.8676 | 8.573 | -44.4566 | -17.7069 | 0.0006 | 23.3463 |
| dbp\_early | Diastolic BP, same exclusion | Post hoc | dbp24 | dbp0, large | Consent before 3 March 2025 | 86 | 107 | 12 | -3.1153 | 1.4961 | 8.5144 | -6.5294 | 0.2988 | 0.0688 | 2.3738 |
| kg\_early | Body weight, same exclusion | Post hoc | kg24 | kg0, large | Consent before 3 March 2025 | 86 | 107 | 12 | -1.8998 | 0.362 | 8.5395 | -2.7254 | -1.0742 | 0.0006 | 0.125 |
| wl5\_early | Weight loss 5% or more, same exclusion | Post hoc | wl5 | large | Consent before 3 March 2025 | 109 | 123 | 12 | 0.2123 | 0.0513 | 8.1699 | 0.0944 | 0.3302 | 0.0031 | 0 |
| sbp\_ge140 | Systolic BP, baseline 140 or higher | Post hoc | sbp24 | sbp0, large | Baseline systolic 140 or higher | 53 | 55 | 12 | -6.0688 | 3.3506 | 8.3396 | -13.7409 | 1.6034 | 0.1062 | 14.0892 |
| sbp\_lt140 | Systolic BP, baseline below 140 | Post hoc | sbp24 | sbp0, large | Baseline systolic below 140 | 54 | 59 | 12 | -2.5405 | 3.2083 | 8.695 | -9.8371 | 4.7562 | 0.4495 | 13.4636 |
| sbp\_ge140\_early | Systolic BP, baseline 140 or higher, without post-allocation consents | Post hoc | sbp24 | sbp0, large | Baseline 140 or higher, consent before 3 March 2025 | 37 | 53 | 12 | -4.2897 | 4.092 | 8.2165 | -13.6827 | 5.1033 | 0.3243 | 23.8602 |
| int\_htn | Arm by hypertension interaction | Subgroup (SAP 6) | sbp24 | sbp0, large, htn\_dx, menu x htn\_dx | All with the values needed | 107 | 114 | 12 | 0.4142 | 4.1103 | 213.514 | -7.6879 | 8.5162 | 0.9198 | 6.5593 |
| sbp\_htn1 | Systolic BP, hypertension recorded (from interaction model) | Subgroup (SAP 6) | sbp24 | sbp0, large, htn\_dx, menu x htn\_dx | All with the values needed | 107 | 114 | 12 | -4.4923 | 2.4988 | 12.4616 | -9.9144 | 0.9298 | 0.0965 | 6.5593 |
| sbp\_htn0 | Systolic BP, no hypertension recorded (from interaction model) | Subgroup (SAP 6) | sbp24 | sbp0, large, htn\_dx, menu x htn\_dx | All with the values needed | 107 | 114 | 12 | -4.9065 | 3.8631 | 56.5322 | -12.6436 | 2.8305 | 0.2092 | 6.5593 |
| int\_140 | Arm by baseline 140 or higher interaction | Post hoc | sbp24 | sbp0, large, sbp140, menu x sbp140 | All with the values needed | 107 | 114 | 12 | -3.2029 | 3.558 | 214.464 | -10.216 | 3.8103 | 0.369 | 7.3788 |
| sbp12 | Systolic BP, week 12 | Other visit | sbp12 | sbp0, large | All with the values needed | 128 | 124 | 12 | -1.9911 | 2.4462 | 8.94 | -7.5303 | 3.5482 | 0.4368 | 9.4921 |
| dbp12 | Diastolic BP, week 12 | Other visit | dbp12 | dbp0, large | All with the values needed | 128 | 124 | 12 | -0.7411 | 1.7508 | 8.993 | -4.7021 | 3.2199 | 0.682 | 6.1462 |
| kg | Body weight, week 24, kg | Safety (SAP 5) | kg24 | kg0, large | All with the values needed | 107 | 114 | 12 | -1.8362 | 0.3806 | 8.9465 | -2.6981 | -0.9744 | 0.001 | 0.2044 |
| wl5 | Weight loss 5% or more at any monthly weighing | Safety (SAP 5) | wl5 | large | All with the values needed | 131 | 131 | 12 | 0.214 | 0.0478 | 8.8855 | 0.1057 | 0.3224 | 0.0016 | 0 |
| energy\_kcal12 | Energy intake, kcal/day, week 12 | Safety (SAP 5) | energy\_kcal12 | energy\_kcal0, large | All with the values needed | 128 | 124 | 12 | -152.843 | 18.8441 | 8.9837 | -195.483 | -110.203 | 0 | 0 |
| protein\_g12 | Protein intake, g/day, week 12 | Safety (SAP 5) | protein\_g12 | protein\_g0, large | All with the values needed | 128 | 124 | 12 | -7.4755 | 0.9838 | 8.9109 | -9.7044 | -5.2465 | 0 | 0 |
| sodium\_mg12 | Sodium eaten, mg/day, week 12 | Exposure | sodium\_mg12 | sodium\_mg0, large | All with the values needed | 128 | 124 | 12 | -1049.58 | 42.588 | 8.98 | -1145.95 | -953.207 | 0 | 0 |
| orth12 | Orthostatic drop 20 mmHg or more, week 12 | Safety (SAP 5) | orth12 | orth0, large | All with the values needed | 128 | 124 | 12 | 0.0885 | 0.0474 | 8.9502 | -0.0189 | 0.1959 | 0.0952 | 0.0017 |
| energy\_kcal24 | Energy intake, kcal/day, week 24 | Safety (SAP 5) | energy\_kcal24 | energy\_kcal0, large | All with the values needed | 107 | 114 | 12 | -175.209 | 22.6718 | 8.9686 | -226.524 | -123.894 | 0 | 310.057 |
| protein\_g24 | Protein intake, g/day, week 24 | Safety (SAP 5) | protein\_g24 | protein\_g0, large | All with the values needed | 107 | 114 | 12 | -7.7721 | 1.0246 | 8.891 | -10.0943 | -5.45 | 0 | 0 |
| sodium\_mg24 | Sodium eaten, mg/day, week 24 | Exposure | sodium\_mg24 | sodium\_mg0, large | All with the values needed | 107 | 114 | 12 | -1109.33 | 46.5939 | 8.9542 | -1214.81 | -1003.84 | 0 | 0 |
| orth24 | Orthostatic drop 20 mmHg or more, week 24 | Safety (SAP 5) | orth24 | orth0, large | All with the values needed | 107 | 114 | 12 | 0.0965 | 0.0459 | 8.9399 | -0.0075 | 0.2004 | 0.0651 | 0.0003 |
| sbp\_rm | Systolic BP at week 24, repeated-measures model with weeks 12 and 24 | Sensitivity a (SAP 7) | sbp12,sbp24 | sbp0, large, week, menu x week, sbp0 x week, large x week | All with the values needed | 128 | 124 | 12 | -4.7025 | 2.491 | 15.1076 | -10.0086 | 0.6037 | 0.0784 | 9.2639 |

… (more columns in the original file)

**Sheet: Flow**

| Figure 1. Participant flow |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Community counts before enrollment (14 approached, 2 declined) come from the field log entry of 12 December 2024. |   |   |   |   |   |   |   |
| Step | All | MENU | USUAL | Printed: all | Printed: MENU | Printed: USUAL | Match |
| Residents assessed | 485 |   |   | 485 |   |   | OK |
| Not enrolled | 223 |   |   | 223 |   |   | OK |
| Declined | 84 |   |   | 84 |   |   | OK |
| Eats fewer than 10 communal meals a week | 36 |   |   | 36 |   |   | OK |
| Physician-ordered therapeutic diet other than no-added-salt | 26 |   |   | 26 |   |   | OK |
| eGFR below 30 or on dialysis | 24 |   |   | 24 |   |   | OK |
| Unable to give 24-h urine or be weighed | 18 |   |   | 18 |   |   | OK |
| MNA-SF 7 or below | 17 |   |   | 17 |   |   | OK |
| Hospice or life expectancy under 6 months | 14 |   |   | 14 |   |   | OK |
| Move-out already planned | 4 |   |   | 4 |   |   | OK |
| Enrolled | 262 | 131 | 131 | 262 | 131 | 131 | OK |
| Consented before allocation release | 232 | 109 | 123 | 232 | 109 | 123 | OK |
| Consented after allocation release | 30 | 22 | 8 | 30 | 22 | 8 | OK |
| Without week 24 data | 41 | 24 | 17 | 41 | 24 | 17 | OK |
| Withdrew from study meals | 11 | 11 | 0 | 11 | 11 | 0 | OK |
| Moved to skilled nursing | 10 | 5 | 5 | 10 | 5 | 5 | OK |
| Died | 9 | 4 | 5 | 9 | 4 | 5 | OK |
| Moved out of community | 5 | 2 | 3 | 5 | 2 | 3 | OK |
| Withdrew consent | 6 | 2 | 4 | 6 | 2 | 4 | OK |
| Analyzed: blood pressure, weight change | 221 | 107 | 114 | 221 | 107 | 114 | OK |
| Analyzed: urinary sodium | 197 | 100 | 97 | 197 | 100 | 97 | OK |
| Analyzed: weight loss of 5% or more | 262 | 131 | 131 | 262 | 131 | 131 | OK |

**Sheet: T1\_Baseline**

| Table 1. Baseline characteristics |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| "Live" cells are built from formulas on the Calc\_, Raw\_ and Models sheets. "Printed" cells hold the text in the manuscript table. Match = OK when they agree. |   |   |   |   |   |   |   |   |   |   |   |
| Characteristic | MENU n | MENU mean or count | MENU SD or share | USUAL n | USUAL mean or count | USUAL SD or share | Live: MENU | Live: USUAL | Printed: MENU | Printed: USUAL | Match |
| Communities |   |   |   |   |   |   |   |   |   |   |   |
| Communities, large / small |   |   |   |   |   |   | 3 / 3 | 3 / 3 | 3 / 3 | 3 / 3 | OK |
| Residents enrolled per community, median (range) |   |   |   |   |   |   | 21.5 (19 to 25) | 22 (19 to 24) | 21.5 (19 to 25) | 22 (19 to 24) | OK |
| Residents |   |   |   |   |   |   |   |   |   |   |   |
| Age, years | 131 | 83.7863 | 6.3682 | 131 | 83.1145 | 5.9803 | 83.8 (6.4) | 83.1 (6.0) | 83.8 (6.4) | 83.1 (6.0) | OK |
| Women, n (%) | 131 | 89 | 0.6794 | 131 | 89 | 0.6794 | 89 (68) | 89 (68) | 89 (68) | 89 (68) | OK |
| Body weight, kg | 131 | 71.8199 | 13.5458 | 131 | 70.0637 | 13.0358 | 71.8 (13.5) | 70.1 (13.0) | 71.8 (13.5) | 70.1 (13.0) | OK |
| Body mass index, kg/m² | 131 | 26.9619 | 4.2757 | 131 | 26.6377 | 4.0391 | 27.0 (4.3) | 26.6 (4.0) | 27.0 (4.3) | 26.6 (4.0) | OK |
| MNA-SF score 8 to 11 (at risk), n (%) | 131 | 56 | 0.4275 | 131 | 48 | 0.3664 | 56 (43) | 48 (37) | 56 (43) | 48 (37) | OK |
| Hypertension, n (%) | 131 | 97 | 0.7405 | 131 | 102 | 0.7786 | 97 (74) | 102 (78) | 97 (74) | 102 (78) | OK |
| Heart failure, n (%) | 131 | 17 | 0.1298 | 131 | 15 | 0.1145 | 17 (13) | 15 (11) | 17 (13) | 15 (11) | OK |
| Diabetes, n (%) | 131 | 32 | 0.2443 | 131 | 32 | 0.2443 | 32 (24) | 32 (24) | 32 (24) | 32 (24) | OK |
| eGFR, mL/min/1.73 m² | 131 | 59.0763 | 14.5959 | 131 | 60.1985 | 15.7292 | 59.1 (14.6) | 60.2 (15.7) | 59.1 (14.6) | 60.2 (15.7) | OK |
| Takes a diuretic, n (%) | 131 | 54 | 0.4122 | 131 | 46 | 0.3511 | 54 (41) | 46 (35) | 54 (41) | 46 (35) | OK |
| Other blood pressure drugs, number | 131 | 1.1374 | 0.8837 | 131 | 1.2214 | 0.8969 | 1.1 (0.9) | 1.2 (0.9) | 1.1 (0.9) | 1.2 (0.9) | OK |
| Systolic blood pressure, mm Hg | 131 | 141.084 | 13.621 | 131 | 140.29 | 14.6379 | 141.1 (13.6) | 140.3 (14.6) | 141.1 (13.6) | 140.3 (14.6) | OK |
| Systolic 140 mm Hg or higher, n (%) | 131 | 67 | 0.5115 | 131 | 67 | 0.5115 | 67 (51) | 67 (51) | 67 (51) | 67 (51) | OK |
| Diastolic blood pressure, mm Hg | 131 | 71.8397 | 8.4296 | 131 | 70.771 | 8.4656 | 71.8 (8.4) | 70.8 (8.5) | 71.8 (8.4) | 70.8 (8.5) | OK |
| Orthostatic drop of 20 mm Hg or more, n (%) | 131 | 12 | 0.0916 | 131 | 18 | 0.1374 | 12 (9) | 18 (14) | 12 (9) | 18 (14) | OK |
| Urinary sodium, mmol/24 hᵃ | 125 | 137.872 | 34.8618 | 121 | 145.391 | 33.8855 | 138 (35); n = 125 | 145 (34); n = 121 | 138 (35); n = 125 | 145 (34); n = 121 | OK |
| Energy intake, kcal/dayᵇ | 131 | 1576.09 | 258.797 | 131 | 1616.75 | 264.283 | 1,576 (259) | 1,617 (264) | 1,576 (259) | 1,617 (264) | OK |
| Protein intake, g/dayᵇ | 131 | 64.2687 | 10.9394 | 131 | 65.3924 | 11.3116 | 64.3 (10.9) | 65.4 (11.3) | 64.3 (10.9) | 65.4 (11.3) | OK |
| Sodium eaten, mg/dayᵇ | 131 | 2773.61 | 526.712 | 131 | 2860.23 | 505.622 | 2,774 (527) | 2,860 (506) | 2,774 (527) | 2,860 (506) | OK |
| Consented after allocation release, n (%) | 131 | 22 | 0.1679 | 131 | 8 | 0.0611 | 22 (17) | 8 (6) | 22 (17) | 8 (6) | OK |
| All residents: mean age; share of women; median community size | 83.4504 | 0.6794 |   |   |   |   |   |   |   |   |   |

**Sheet: T2\_BP\_sodium**

| Table 2. Blood pressure, urinary sodium, and sodium supply |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Live" cells are built from formulas on the Calc\_, Raw\_ and Models sheets. "Printed" cells hold the text in the manuscript table. Match = OK when they agree. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outcome | MENU n | Baseline mean | Baseline SD | Week 24 mean | Week 24 SD | USUAL n | Baseline mean | Baseline SD | Week 24 mean | Week 24 SD | Difference | CI low | CI high | p | Live: MENU n |
| Primary outcome |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Systolic blood pressure, mm Hg | 107 | 141.243 | 13.1126 | 134.252 | 13.3915 | 114 | 139.754 | 14.5642 | 138.132 | 16.6302 | -4.6484 | -9.855 | 0.5582 | 0.0741 | 107 |
| Secondary outcomes, in testing order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Urinary sodium, mmol/24 h | 100 | 136.909 | 34.0401 | 110.667 | 33.2154 | 97 | 146.496 | 34.5633 | 144.266 | 33.6275 | -32.2305 | -46.1101 | -18.3509 | 0.0005 | 100 |
| Diastolic blood pressure, mm Hg | 107 | 71.8458 | 8.2406 | 68.8411 | 7.5193 | 114 | 70.4605 | 8.7523 | 71.5746 | 9.1944 | -3.1084 | -5.8077 | -0.4091 | 0.0285 | 107 |
| Sodium supplied and eaten (descriptive) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Menu as offered, mg/day |   |   |   | 2385.04 |   |   |   |   | 3549.93 |   | -1164.89 |   |   |   | 28 days |
| Eaten at communal meals, mg/day | 107 | 2773.71 | 515.057 | 1705.99 | 362.231 | 114 | 2854.41 | 490.428 | 2871.43 | 586.984 | -1109.33 | -1214.81 | -1003.84 | 0 | 107 |
| Salt packets per resident-dayᵃ |   | 0.4669 |   | 1.4762 |   |   | 0.5516 |   | 0.5192 |   | 1.0416 |   |   |   | 6 sites |

… (more columns in the original file)

**Sheet: T3\_Safety**

| Table 3. Safety outcomes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Live" cells are built from formulas on the Calc\_, Raw\_ and Models sheets. "Printed" cells hold the text in the manuscript table. Match = OK when they agree. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outcome | MENU n | MENU mean or count | MENU SD or share | USUAL n | USUAL mean or count | USUAL SD or share | Difference | CI low | CI high | Live: n | Live: MENU | Live: USUAL | Live: difference (95% CI) | Printed: n | Printed: MENU |
| Body weight |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss of 5% or more at any monthly weighing, n (%) | 131 | 40 | 0.3053 | 131 | 12 | 0.0916 | 0.214 | 0.1057 | 0.3224 | 131 / 131 | 40 (30.5) | 12 (9.2) | 21.4 (10.6 to 32.2) | 131 / 131 | 40 (30.5) |
| Change from baseline to week 24, kg | 107 | -2.4816 | 1.9183 | 114 | -0.6135 | 2.2294 | -1.8362 | -2.6981 | -0.9744 | 107 / 114 | −2.5 (1.9) | −0.6 (2.2) | −1.8 (−2.7 to −1.0) | 107 / 114 | −2.5 (1.9) |
| Food intake at communal meals and snacks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Energy, week 12, kcal/day | 128 | 1424.84 | 266.964 | 124 | 1624 | 301.927 | -152.843 | -195.483 | -110.203 | 128 / 124 | 1,425 (267) | 1,624 (302) | −153 (−195 to −110) | 128 / 124 | 1,425 (267) |
| Energy, week 24, kcal/day | 107 | 1413.42 | 262.829 | 114 | 1621.46 | 285.639 | -175.209 | -226.524 | -123.894 | 107 / 114 | 1,413 (263) | 1,621 (286) | −175 (−227 to −124) | 107 / 114 | 1,413 (263) |
| Protein, week 12, g/day | 128 | 57.1122 | 11.1233 | 124 | 65.6917 | 12.9592 | -7.4755 | -9.7044 | -5.2465 | 128 / 124 | 57.1 (11.1) | 65.7 (13.0) | −7.5 (−9.7 to −5.2) | 128 / 124 | 57.1 (11.1) |
| Protein, week 24, g/day | 107 | 57.6573 | 11.1839 | 114 | 66.1781 | 11.937 | -7.7721 | -10.0943 | -5.45 | 107 / 114 | 57.7 (11.2) | 66.2 (11.9) | −7.8 (−10.1 to −5.4) | 107 / 114 | 57.7 (11.2) |
| Orthostatic drop of 20 mm Hg or more, n (%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week 12 | 128 | 21 | 0.1641 | 124 | 10 | 0.0806 | 0.0885 | -0.0189 | 0.1959 | 128 / 124 | 21 (16.4) | 10 (8.1) | 8.9 (−1.9 to 19.6) | 128 / 124 | 21 (16.4) |
| Week 24 | 107 | 19 | 0.1776 | 114 | 9 | 0.0789 | 0.0965 | -0.0075 | 0.2004 | 107 / 114 | 19 (17.8) | 9 (7.9) | 9.6 (−0.7 to 20.0) | 107 / 114 | 19 (17.8) |
| Events, number in number of residents |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Falls | 131 | 38 | 34 | 131 | 33 | 28 |   |   |   | 131 / 131 | 38 in 34 | 33 in 28 | – | 131 / 131 | 38 in 34 |
| Hospital admissions | 131 | 16 | 15 | 131 | 14 | 13 |   |   |   | 131 / 131 | 16 in 15 | 14 in 13 | – | 131 / 131 | 16 in 15 |
| Deaths | 131 | 4 | 4 | 131 | 5 | 5 |   |   |   | 131 / 131 | 4 | 5 | – | 131 / 131 | 4 |

… (more columns in the original file)

**Sheet: Fig3\_Data**

| Figure 3. Cumulative weight loss of 5% or more, and salt packets |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts and percentages are live. The cluster-robust 95% CIs (yellow) come from the code: ratio estimator by community, t with 5 df, cut off at 0. |   |   |   |   |   |   |   |   |
| Panel A: week | MENU count | MENU % | MENU CI low | MENU CI high | USUAL count | USUAL % | USUAL CI low | USUAL CI high |
| 4 | 1 | 0.7634 | 0 | 2.67 | 0 | 0 | 0 | 0 |
| 8 | 3 | 2.2901 | 0 | 4.7931 | 1 | 0.7634 | 0 | 2.7774 |
| 12 | 7 | 5.3435 | 0.5319 | 10.1551 | 2 | 1.5267 | 0 | 4.1428 |
| 16 | 20 | 15.2672 | 12.0388 | 18.4955 | 5 | 3.8168 | 0 | 8.8183 |
| 20 | 30 | 22.9008 | 17.1493 | 28.6522 | 11 | 8.3969 | 0.9936 | 15.8003 |
| 24 | 40 | 30.5344 | 22.2795 | 38.7892 | 12 | 9.1603 | 0.9072 | 17.4134 |
| Panel B: month | MENU packets | MENU resident-days | MENU per resident-day | USUAL packets | USUAL resident-days | USUAL per resident-day |   |   |
| 2025-02 | 5530 | 11843 | 0.4669 | 6230 | 11295 | 0.5516 |   |   |
| 2025-03 | 10930 | 13174 | 0.8297 | 7080 | 12317 | 0.5748 |   |   |
| 2025-04 | 17120 | 12937 | 1.3233 | 6320 | 12372 | 0.5108 |   |   |
| 2025-05 | 19340 | 13077 | 1.4789 | 6290 | 12588 | 0.4997 |   |   |
| 2025-06 | 19110 | 12852 | 1.4869 | 6470 | 12401 | 0.5217 |   |   |
| 2025-07 | 20640 | 13205 | 1.563 | 6880 | 12613 | 0.5455 |   |   |
| 2025-08 | 20080 | 13157 | 1.5262 | 6560 | 12657 | 0.5183 |   |   |
| Packets per resident-day |   | February | April to August | Change |   |   |   |   |
| MENU |   | 0.4669 | 1.4762 | 1.0093 |   |   |   |   |
| USUAL |   | 0.5516 | 0.5192 | -0.0323 |   |   |   |   |
| Difference in change |   |   |   | 1.0416 |   |   |   |   |
| Sodium in one 0.75 g packet, mg (Na 22.990, NaCl 58.443) |   |   |   | 295.031 |   |   |   |   |
| Extra packet sodium, mg per resident-day, if all used |   |   |   | 307.305 |   |   |   |   |
| As share of the sodium taken out of the menu |   |   |   | 0.2638 |   |   |   |   |
| Arithmetic used in the Discussion |   |   |   |   |   |   |   |   |
| Urinary sodium difference, mg/24 h (x 22.990 mg/mmol) |   |   |   | -740.98 |   |   |   |   |
| Expected systolic fall at 5.56 mm Hg per 100 mmol (reference 2; check figure against the paper) |   |   |   | -1.792 |   |   |   |   |
| Expected eventual weight change, kg: kcal x 4.184 / 100 kJ per kg (reference 16) |   |   |   | -7.3307 |   |   |   |   |
| Share reached by week 24 if half is reached at 1 year |   |   |   | 0.2732 |   |   |   |   |
| Expected weight change by week 24, kg |   |   |   | -2.0024 |   |   |   |   |

**Sheet: S1\_Menus**

| Table S1. Nutrients in the menus as offered (daily means over 28 days) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Live" cells are built from formulas on the Calc\_, Raw\_ and Models sheets. "Printed" cells hold the text in the manuscript table. Match = OK when they agree. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Meal | MENU energy | MENU protein | MENU sodium | MENU potassium | USUAL energy | USUAL protein | USUAL sodium | USUAL potassium | Live: energy | Live: protein | Live: sodium | Live: potassium | Printed: energy | Printed: protein | Printed: sodium |
| Breakfast | 542.393 | 21.8786 | 605.714 | 734.714 | 546.464 | 21.5786 | 903.714 | 718.679 | 542 / 546 | 21.9 / 21.6 | 606 / 904 | 735 / 719 | 542 / 546 | 21.9 / 21.6 | 606 / 904 |
| Lunch | 660.107 | 26.8321 | 787.893 | 934.786 | 670.036 | 27.1536 | 1161.75 | 862.75 | 660 / 670 | 26.8 / 27.2 | 788 / 1,162 | 935 / 863 | 660 / 670 | 26.8 / 27.2 | 788 / 1,162 |
| Dinner | 550.643 | 22.4393 | 826.321 | 780.429 | 558.071 | 23.2607 | 1238.36 | 716.679 | 551 / 558 | 22.4 / 23.3 | 826 / 1,238 | 780 / 717 | 551 / 558 | 22.4 / 23.3 | 826 / 1,238 |
| Snacks | 238.714 | 9.8643 | 165.107 | 340.107 | 240.5 | 10.0143 | 246.107 | 311.857 | 239 / 241 | 9.9 / 10.0 | 165 / 246 | 340 / 312 | 239 / 241 | 9.9 / 10.0 | 165 / 246 |
| Whole day, mean | 1991.86 | 81.0143 | 2385.04 | 2790.04 | 2015.07 | 82.0071 | 3549.93 | 2609.96 | 1,992 / 2,015 | 81.0 / 82.0 | 2,385 / 3,550 | 2,790 / 2,610 | 1,992 / 2,015 | 81.0 / 82.0 | 2,385 / 3,550 |
| Whole day, range |   |   |   |   |   |   |   |   | 1,884–2,147 / 1,845–2,239 | 71–92 / 73–95 | 2,090–2,686 / 3,018–3,970 | 2,533–3,131 / 2,446–2,935 | 1,884–2,147 / 1,845–2,239 | 71–92 / 73–95 | 2,090–2,686 / 3,018–3,970 |
| Days at or below 2,400 mg sodium |   |   | 17 |   |   |   | 0 |   | – | – | 17 of 28 / 0 of 28 | – | – | – | 17 of 28 / 0 of 28 |

… (more columns in the original file)

**Sheet: S2\_Missing**

| Table S2. Missing week 24 data and validity of urine collections |   |   |   |   |   |
|---|---|---|---|---|---|
| "Live" cells are built from formulas on the Calc\_, Raw\_ and Models sheets. "Printed" cells hold the text in the manuscript table. Match = OK when they agree. |   |   |   |   |   |
| Row | Live: MENU | Live: USUAL | Printed: MENU | Printed: USUAL | Match |
| Residents without week 24 data |   |   |   |   |   |
| Total | 24 | 17 | 24 | 17 | OK |
| Withdrew from study meals | 11 | 0 | 11 | 0 | OK |
| Moved to skilled nursing | 5 | 5 | 5 | 5 | OK |
| Died | 4 | 5 | 4 | 5 | OK |
| Moved out | 2 | 3 | 2 | 3 | OK |
| Withdrew consent | 2 | 4 | 2 | 4 | OK |
| Already lost 5% or more of weight before leaving | 9 | 0 | 9 | 0 | OK |
| 24-hour urine collections, week 0 |   |   |   |   |   |
| Returned | 131 | 131 | 131 | 131 | OK |
| Valid | 125 | 121 | 125 | 121 | OK |
| Not valid: under 20 hours | 2 | 1 | 2 | 1 | OK |
| Not valid: more than one missed void | 3 | 7 | 3 | 7 | OK |
| Not valid: volume under 500 mL | 1 | 2 | 1 | 2 | OK |
| 24-hour urine collections, week 24 |   |   |   |   |   |
| Returned | 107 | 114 | 107 | 114 | OK |
| Valid | 102 | 107 | 102 | 107 | OK |
| Not valid: under 20 hours | 2 | 2 | 2 | 2 | OK |
| Not valid: more than one missed void | 3 | 3 | 3 | 3 | OK |
| Not valid: volume under 500 mL | 0 | 2 | 0 | 2 | OK |
| Both collections valid (analyzed) | 100 | 97 | 100 | 97 | OK |
| Withdrew from study meals and had already lost 5% or more | 9 |   |   |   |   |
| Samples with a repeated sodium test (status R) | 14 |   |   |   |   |

**Sheet: S3\_Late\_consent**

| Table S3. Residents who consented before and after allocation was released |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Live" cells are built from formulas on the Calc\_, Raw\_ and Models sheets. "Printed" cells hold the text in the manuscript table. Match = OK when they agree. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel A | MENU before: n | mean or count | SD or share | MENU after: n | mean or count | SD or share | USUAL before: n | mean or count | SD or share | USUAL after: n | mean or count | SD or share | Live: MENU before | Live: MENU after | Live: USUAL before |
| Baseline characteristics |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residents | 109 |   |   | 22 |   |   | 123 |   |   | 8 |   |   | 109 | 22 | 123 |
| Communities | 6 |   |   | 2 |   |   | 6 |   |   | 1 |   |   | 6 | 2 | 6 |
| Systolic pressure, mm Hg | 109 | 139.688 | 13.3104 | 22 | 148 | 13.3104 | 123 | 140.35 | 14.435 | 8 | 139.375 | 18.6198 | 139.7 (13.3) | 148.0 (13.3) | 140.3 (14.4) |
| Diastolic pressure, mm Hg | 109 | 70.8119 | 7.9372 | 22 | 76.9318 | 9.1239 | 123 | 70.8577 | 8.4958 | 8 | 69.4375 | 8.4153 | 70.8 (7.9) | 76.9 (9.1) | 70.9 (8.5) |
| Systolic 140 mm Hg or higher, n (%) | 109 | 50 | 0.4587 | 22 | 17 | 0.7727 | 123 | 64 | 0.5203 | 8 | 3 | 0.375 | 50 (46) | 17 (77) | 64 (52) |
| Hypertension, n (%) | 109 | 83 | 0.7615 | 22 | 14 | 0.6364 | 123 | 94 | 0.7642 | 8 | 8 | 1 | 83 (76) | 14 (64) | 94 (76) |
| Age, years | 109 | 83.8807 | 6.2089 | 22 | 83.3182 | 7.2466 | 123 | 83.1545 | 6.0314 | 8 | 82.5 | 5.4511 | 83.9 (6.2) | 83.3 (7.2) | 83.2 (6.0) |
| Unadjusted change in systolic pressure, mm Hg | 86 | -5.5233 | 13.7919 | 21 | -13 | 9.4194 | 107 | -1.9439 | 15.2415 | 7 | 3.2857 | 15.3809 | −5.5; n = 86 | −13.0; n = 21 | −1.9; n = 107 |
| Panel B: see sheet Models, rows sbp, na, dbp, kg, wl5 and the matching rows ending in \_early. Each number is in Number\_index. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: S4\_Communities**

| Table S4. Results by community |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Live" cells are built from formulas on the Calc\_, Raw\_ and Models sheets. "Printed" cells hold the text in the manuscript table. Match = OK when they agree. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Community | Arm | Size | beds | Enrolled | With week 24 data | Systolic, baseline (week 24 group) | Systolic, week 24 | Urinary sodium change | n with both valid | Weight loss &gt;= 5%: n | Share | Packets per resident-day, Feb | Packets per resident-day, Apr to Aug | Live: size | Live: enrolled / week 24 |
| Sodium-reduced menu |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C02 | MENU | Large | 104 | 25 | 19 | 142.053 | 131.026 | -18.7442 | 16 | 6 | 0.24 | 0.4027 | 1.416 | Large | 25 / 19 |
| C04 | MENU | Large | 88 | 23 | 19 | 137.053 | 130.684 | -25.3743 | 19 | 7 | 0.3043 | 0.4572 | 1.5185 | Large | 23 / 19 |
| C05 | MENU | Small | 60 | 20 | 16 | 143.844 | 138.969 | -23.329 | 15 | 6 | 0.3 | 0.4639 | 1.4673 | Small | 20 / 16 |
| C07 | MENU | Small | 48 | 19 | 16 | 139.25 | 129 | -42.3419 | 15 | 4 | 0.2105 | 0.4465 | 1.4509 | Small | 19 / 16 |
| C10 | MENU | Small | 56 | 20 | 16 | 139.031 | 136.156 | -50.9473 | 16 | 9 | 0.45 | 0.4261 | 1.4181 | Small | 20 / 16 |
| C11 | MENU | Large | 110 | 24 | 21 | 145.524 | 139.357 | -2.208 | 19 | 8 | 0.3333 | 0.5659 | 1.5435 | Large | 24 / 21 |
| Usual menu |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C01 | USUAL | Large | 96 | 24 | 20 | 138.4 | 137.725 | 14.5266 | 18 | 4 | 0.1667 | 0.6845 | 0.5096 | Large | 24 / 20 |
| C03 | USUAL | Small | 52 | 19 | 16 | 144.562 | 133.75 | 4.8965 | 11 | 2 | 0.1053 | 0.5914 | 0.6293 | Small | 19 / 16 |
| C06 | USUAL | Large | 92 | 24 | 20 | 135.475 | 141.1 | -7.1603 | 20 | 1 | 0.0417 | 0.488 | 0.4863 | Large | 24 / 20 |
| C08 | USUAL | Small | 62 | 21 | 18 | 132.694 | 134.111 | -28.8886 | 16 | 1 | 0.0476 | 0.3753 | 0.4516 | Small | 21 / 18 |
| C09 | USUAL | Large | 84 | 23 | 21 | 144.548 | 138.69 | 9.1402 | 17 | 0 | 0 | 0.5391 | 0.5043 | Large | 23 / 21 |
| C12 | USUAL | Small | 58 | 20 | 19 | 143.026 | 142.316 | -5.4387 | 15 | 4 | 0.2 | 0.6048 | 0.5828 | Small | 20 / 19 |

… (more columns in the original file)

… (31 more sheets in the original file: S5\_Drugs\_events, M\_SBP, M\_UrineNa, M\_DBP, M\_Weight, M\_WtLoss5, M\_Energy24, M\_SBP\_noLate, M\_SBP\_140plus, Board\_check, Data\_checks, CONSORT, Calc\_Residents, Calc\_BP, Calc\_Urine, Calc\_Events, Calc\_Drugs, Code, Raw\_communities, Raw\_screening, Raw\_residents, Raw\_blood\_pressure, Raw\_weights, Raw\_plate\_waste, Raw\_disposition, Raw\_med\_changes, Raw\_events, Raw\_salt\_packets, Raw\_urine\_lab, Raw\_menu\_usual, Raw\_menu\_HarborTable)

## Harbor\_Table\_cover\_note.docx

[Open the file](output/Harbor_Table_cover_note.docx) · Word document, 38 KB

**To:** Luz Lawrence and Leticia Henderson **From:** Ama Duncan **Date:** April 24, 2026

**Subject:** Harbor Table trial: first full draft, and what to settle before it goes to the co-authors

The manuscript and the analysis workbook are ready for you to read. Please hold the draft back from the co-authors until we settle the four points below. **The trial did not confirm that Harbor Table lowers blood pressure, and more than three times as many Harbor Table residents lost 5% or more of their weight.** This differs from what the board saw in February.

**What we found**

| **Result (Harbor Table compared with usual menu)** | **Board summary, February** | **Draft (95% CI)**                                                          |
|----------------------------------------------------|-----------------------------|-----------------------------------------------------------------------------|
| Systolic pressure, all residents                   | 5.4 mmHg lower, p = 0.006   | 4.6 lower (9.9 lower to 0.6 higher), p = 0.074                              |
| Systolic pressure, started at 140 or higher        | 13.4 fall on Harbor Table   | 6.1 lower (13.7 lower to 1.6 higher); usual-menu residents also fell by 7.5 |
| Urinary sodium, mmol/24 h                          | 27.9 lower                  | 32 lower (18 to 46 lower); estimate only                                    |
| Lost 5% or more of body weight                     | Not reported                | 40 of 131 vs 12 of 131; they ate 175 kcal/day less                          |

The board figures treated residents as if they had been randomized one by one, and compared only average weight. Because the main result missed p \< 0.05, our plan does not let us claim the sodium or diastolic results as confirmed. The 140-or-higher result is in the abstract, as you asked. It is labeled post hoc and given as the difference between menus.

**Please decide**

**1. Resident safety and the July 1 roll-out (Leticia, first).** I recommend pausing the roll-out and the license until there is a weight and intake plan, and correcting the summary with the board. If the six communities still serve Harbor Table, please have residents weighed now and anyone losing weight seen by their dietitian. The field log shows that 20 Harbor Table and 5 usual-menu referrals for weight loss were passed to you both on July 8, 2025. Dr. Lucas’s logged reviews covered deaths and admissions, not weight. Luz, please ask the IRB whether it needs a report.

**2. Residents enrolled after allocation (Luz).** Thirty people consented after community managers knew their menu, 22 of them in Harbor Table communities. Without them the systolic difference is 3.0 (10.1 lower to 4.1 higher). The draft says so. Please check whether the IRB must be told of this too.

**3. Authors (both).** I have not listed Mr. Luna. The journal follows the ICMJE rules, and approving the budget and access without working on the draft does not qualify. He is thanked instead. Raymond Crabtree and Gregory Hill did work that can qualify. Please invite them now to revise and approve the draft.

**4. Disclosures (both).** The draft states that Nassau Sound plans to license the menu and that Ribault holds the dietitian contract for all 12 communities. Neither is in the forms people sent in. Please confirm the wording. Please also confirm that Mr. Luna’s sign-off cannot change or stop publication; the protocol lets the funder comment only.

**Missing or not yet checked (yellow in the draft)**

> • IRB approval of protocol version 1.2; the ClinicalTrials.gov entry; blood pressure monitor model; nutrient software; contact details.
>
> • Dr. Lucas’s review of the 5 deaths and 4 admissions after July 10, 2025. The log shows no review after that date.
>
> • Jacob’s check of the analysis. My questions for him are on the README sheet.
>
> • References come only from Luz’s list, and I did not have the papers. Please check what we quote from references 2, 7, 14, and 16. I left out the 2017 blood pressure guideline because I believe a 2025 version replaces it.
>
> • Reviewers are blinded, but the required statements name us and the company. Please ask the editor how to send them.

## Harbor\_Table\_manuscript.docx

[Open the file](output/Harbor_Table_manuscript.docx) · Word document, 836 KB

**Authors:** Luz Lawrence, PhD, RDN¹; Ama Duncan, MS, RDN¹; Jacob Petrov, PhD²; Leticia Henderson, MPH³; Albert Lucas, MD³

\[CONFIRM: Raymond Crabtree, CEC³ and Gregory Hill, BS¹ did work that can lead to authorship but have not yet been asked. Add each one who agrees to revise the draft, approve the final version and be accountable for it.\]

¹ Ribault Nutrition Research Group, Jacksonville, Florida

² Independent statistical consultant \[GAP: city and state\]

³ Nassau Sound Senior Living, Inc., Jacksonville, Florida

**Corresponding author:** Luz Lawrence, PhD, RDN, Ribault Nutrition Research Group, Jacksonville, Florida; luz.lawrence@ribaultnutrition.com \[GAP: mailing address and telephone. CONFIRM corresponding author\]

**Trial name:** Harbor Table menu trial (study NSR-2024-07)

**Trial registration:** ClinicalTrials.gov NCT09900417, registered January 14, 2025

**Word count:** abstract 297; main text 2,840; practice box 115. **Main tables and figures:** 6. **Supplementary tables:** 5. **References:** 16

**Draft status:** first full draft for co-author review, April 2026. Yellow text marks information that was not in the study file or that a named person must confirm. This page is removed for double-blind review.

#### Abstract

**Background:** Eating less sodium lowers blood pressure, but lower-sodium menus have rarely been tested in assisted living.

**Objective:** To test whether a sodium-reduced cycle menu lowers systolic blood pressure, and describe its safety.

**Design:** Cluster randomized trial (ClinicalTrials.gov NCT09900417), March to September 2025.

**Participants and setting:** 262 residents aged 65 years or older in 12 assisted living communities in Florida.

**Intervention:** Six communities served a reformulated menu (2,385 mg sodium/day as offered) for 24 weeks; six kept the usual menu (3,550 mg/day).

**Main outcome measures:** Primary: seated systolic blood pressure at week 24. Secondary: 24-hour urinary sodium and diastolic pressure. Safety outcomes included weight loss of 5% or more.

**Statistical analysis:** Linear mixed models allowing for clustering; secondary outcomes tested only if primary p \< 0.05.

**Results:** Adjusted difference in systolic pressure was −4.6 mm Hg (95% CI, −9.9 to 0.6; p = 0.074; n = 221), and −3.0 mm Hg (−10.1 to 4.1) without 30 residents who consented after allocation was released. Urinary sodium was 32 mmol/24 h lower (18 to 46; n = 197) and diastolic pressure 3.1 mm Hg lower (0.4 to 5.8; n = 221); neither was formally tested. Weight loss of 5% or more occurred in 40 of 131 residents on the sodium-reduced menu and 12 of 131 on the usual menu (difference, 21 percentage points; 11 to 32). Intake was 175 kcal/day lower (124 to 227; n = 221). Post hoc, in 108 residents starting at 140 mm Hg or higher, the systolic difference was −6.1 mm Hg (−13.7 to 1.6).

**Conclusions:** A reduction in blood pressure was not confirmed. Sodium excretion was lower, but residents ate less and about one more in five lost 5% or more of body weight. Communities trying such a menu should monitor intake and weight.

**Keywords:** sodium; cycle menu; assisted living; blood pressure; weight loss; cluster randomized trial

#### Introduction

Eating less sodium lowers blood pressure in adults with and without hypertension.¹⁻³ In the Trial of Nonpharmacologic Interventions in the Elderly, counseling to reduce sodium lowered blood pressure in people aged 60 to 80 years and helped some of them manage without medication.^(4,5) The National Academies advise adults to limit sodium to 2,300 mg a day to lower the risk of chronic disease.⁶

Assisted living looks like a good place to act on this advice. Most food comes from one kitchen, so one menu change reaches every resident. But the evidence comes mainly from people who choose their own food. In a cluster randomized trial in elderly care facilities in China, a salt substitute lowered blood pressure, but gradually restricting the salt supplied to kitchens did not.⁷

There is also a possible cost. Residents are often in their eighties, take several medicines, and may already eat less than they need. The Academy of Nutrition and Dietetics recommends individualized diets with as few restrictions as possible in these settings.⁸ Food that tastes bland may be left on the plate, and unplanned weight loss is one of the criteria used to diagnose malnutrition.^(9,10)

We tested whether serving a sodium-reduced cycle menu for 24 weeks lowered systolic blood pressure compared with the usual menu. We also estimated its effects on urinary sodium, diastolic blood pressure, food intake, body weight, and other safety outcomes.

#### Methods

##### Design and setting

This was a two-arm, parallel, cluster randomized trial in 12 assisted living communities run by one company in northeast Florida. The community was the unit of randomization because each has one kitchen; outcomes were measured in residents. Communities had 45 or more licensed beds and one production kitchen. The report follows the CONSORT extension for cluster randomized trials.¹¹

##### Participants

Residents were eligible if they were 65 years or older, had lived in the community for at least 60 days, ate at least 10 communal meals a week, and could be weighed and give a 24-hour urine collection. We excluded residents with an estimated glomerular filtration rate (eGFR) below 30 mL/min/1.73 m² or on dialysis, a physician-ordered therapeutic diet other than no added salt, a Mini Nutritional Assessment Short Form (MNA-SF) score of 7 or below, hospice care or a life expectancy under 6 months, or a planned move-out. Residents gave written informed consent, or assent with consent from a legal representative.

##### Menus

In the intervention communities, a reformulated 4-week cycle menu replaced the usual menu for every diner from March 17, 2025. It used low-sodium soup bases, bread, and cheese; house-made sausage and gravies; no salt in cooking water; and herb and citrus seasoning. The target was no more than 2,400 mg of sodium a day with the same portions, energy, and protein. From standardized recipes, the menus as offered averaged 2,385 mg (reduced) and 3,550 mg (usual) of sodium a day, with 1,992 and 2,015 kcal and 81 and 82 g of protein (Table S1). \[GAP: name and version of the nutrient database or software.\]

In both arms, salt shakers were kept off the tables and single-serve packets (0.75 g of salt, about 295 mg of sodium) were available on request. Staff encouraged residents to eat as usual. A resident could return to the regular menu at any time; that resident was then recorded as withdrawn from study meals, and study measurements stopped.

##### Randomization, enrollment, and masking

The trial statistician generated the allocation by computer in two strata, large (84 beds or more) and small, with three communities per arm in each. The protocol required consent and baseline measurement to be finished everywhere before allocation was released, and residents to be approached in order of apartment number. Residents and kitchen staff could not be masked, and field staff who measured blood pressure and weight were aware of the menu. The urine laboratory was masked.

##### Outcomes

The primary outcome was seated systolic blood pressure at week 24. After 5 minutes of rest, staff took three readings 1 minute apart with the same validated oscillometric model in every community. \[GAP: monitor make and model.\] The first reading was dropped and the other two were averaged. Secondary outcomes were 24-hour urinary sodium and diastolic blood pressure at week 24. Urine collections counted as valid if they lasted 20 to 28 hours, had no more than one missed void, and measured at least 500 mL. Sodium was scaled to 24 hours.

Safety outcomes were body weight, food intake, orthostatic drop, falls, hospital admissions, and deaths. Weight was measured every 4 weeks on a chair scale. We report mean change and the number of residents who lost 5% or more of baseline weight at any monthly weighing. Energy and protein intake came from 3 days of weighed plate waste at weeks 0, 12, and 24, covering communal meals and snacks. This method misses table salt and food eaten elsewhere. Orthostatic drop was a fall in systolic pressure of 20 mm Hg or more after 3 minutes of standing. Events came from community records, drug changes from pharmacy records, and salt packets from monthly counts for each whole community.

##### Sample size

With 12 communities, 20 residents per community with week 24 data, a standard deviation of 13 mm Hg, and an intracluster correlation of 0.02, the trial had about 80% power to detect a 6 mm Hg difference. Allowing for 15% loss, the target was about 260 residents.

##### Statistical analysis

The analysis plan was signed before allocation was released. Residents were analyzed in the arm to which their community was allocated, if they had a baseline and week 24 value for that outcome. We fitted linear mixed models by restricted maximum likelihood, with fixed effects for arm, baseline value, and size stratum and a random intercept for community. Because only 12 communities were randomized, we used Kenward-Roger standard errors and degrees of freedom.^(12,13) Differences are sodium-reduced menu minus usual menu.

Secondary outcomes were to be tested in fixed order, urinary sodium and then diastolic pressure, and only if the primary result reached p \< 0.05. Results after that point are given as estimates with 95% confidence intervals (CIs) and no p-value. Safety outcomes sat outside this order. For the two yes-or-no safety outcomes we used the same type of model to estimate a risk difference.

Two sensitivity analyses were planned: a repeated-measures model using weeks 12 and 24, to allow for missing data, and an analysis without any community whose menu was interrupted for more than 14 days. One subgroup was planned, recorded hypertension. All other analyses are post hoc. These include the analysis of residents who started at 140 mm Hg or higher, which the funder’s board requested after the trial. Models were fitted in Python with purpose-written code and checked against a standard package.

##### Departures from the protocol

Four departures matter for the results. First, enrollment was unfinished in three communities when allocation was released on March 3, 2025, after norovirus and staff shortages. Thirty residents consented between March 4 and 12, after community managers had been told their menu: 22 in two reduced-menu communities and 8 in one usual-menu community. In one of the reduced-menu communities, a nurse gave field staff a list of residents with raised readings to see first. Second, one reduced-menu community served the usual menu from a caterer from June 9 to 27 during a kitchen repair, and the study menu returned on June 30. Third, one usual-menu community used a low-sodium chicken base from August 4 to 29. Fourth, in May at least four reduced-menu communities moved salt packets to open baskets at the host stand. The menu start also moved from March 10 to 17.

#### Results

##### Participants

Of 485 residents assessed, 262 enrolled, 131 in each arm (Figure 1). Mean age was 83 years and 68% were women. The arms were similar at baseline (Table 1), although residents who consented after allocation in the reduced-menu communities started with higher systolic pressure than those who consented earlier (148.0 vs 139.7 mm Hg; Table S3). Week 24 data were available for 107 residents on the reduced menu and 114 on the usual menu. The largest difference in missing data was withdrawal from study meals: 11 residents on the reduced menu and none on the usual menu (Table S2). Both urine collections were valid in 100 and 97 residents.

(picture: CONSORT flow diagram from 14 communities approached to residents analyzed in each arm)

**Figure 1.** Flow of communities and residents through the trial. Six communities per arm were analyzed for every outcome. eGFR = estimated glomerular filtration rate; MNA-SF = Mini Nutritional Assessment Short Form.

**Table 1.** Baseline characteristics of communities and residents

[TABLE]

Values are mean (standard deviation) unless stated. eGFR = estimated glomerular filtration rate; MNA-SF = Mini Nutritional Assessment Short Form (12 to 14 normal, 8 to 11 at risk of malnutrition). ᵃ Valid collections only. ᵇ From 3 days of weighed plate waste at communal meals and snacks; excludes table salt and food eaten elsewhere.

##### Blood pressure and urinary sodium

At week 24, systolic pressure was 4.6 mm Hg lower with the sodium-reduced menu (95% CI, 9.9 lower to 0.6 higher; p = 0.074; Table 2). This did not meet the planned level of significance, so testing stopped. The intracluster correlation was 0.039.

Urinary sodium was 32 mmol/24 h (741 mg) lower (18 to 46 mmol lower) and diastolic pressure was 3.1 mm Hg lower (0.4 to 5.8 lower). Under the analysis plan these are estimates, not confirmed effects.

**Table 2.** Blood pressure, urinary sodium, and sodium supply

[TABLE]

Values are mean (standard deviation) in residents with a baseline and a week 24 value. Differences are sodium-reduced menu minus usual menu, adjusted for baseline value and community size, from a mixed model with a random intercept for community. Secondary outcomes were not tested because the primary result did not reach p \< 0.05. Intracluster correlations: systolic pressure 0.039, urinary sodium 0.044, diastolic pressure 0.010. ᵃ Packets issued to the whole community, not only to trial residents. “Baseline” is February 2025; “Week 24” is the average for April to August 2025. ᵇ Difference between arms in the change from February; no interval was calculated.

The planned sensitivity analyses gave similar estimates (Figure 2). There was no sign that the effect differed by recorded hypertension (p for interaction = 0.92). When we left out the 30 residents who consented after allocation was released, the difference in systolic pressure shrank to −3.0 mm Hg (−10.1 to 4.1). The estimates for urinary sodium and weight barely changed (Table S3).

In the post hoc analysis of residents who started at 140 mm Hg or higher, systolic pressure fell by 13.4 mm Hg on the sodium-reduced menu. It also fell by 7.5 mm Hg on the usual menu, as expected when people are chosen for a high first reading. The adjusted difference was −6.1 mm Hg (−13.7 to 1.6; n = 108). It did not clearly differ from the result in residents who started lower (p for interaction = 0.37).

(picture: Forest plot of differences in systolic blood pressure; all confidence intervals include zero)

**Figure 2.** Adjusted difference in systolic blood pressure at week 24 in the primary, planned, and post hoc analyses. Markers are estimates and bars are 95% CIs. The dashed line marks the primary estimate. Subgroup estimates by hypertension come from one model with an interaction term; those by baseline pressure come from separate models. “Any menu disruption” refers to the catered meals in one reduced-menu community and the low-sodium chicken base in one usual-menu community.

##### Food intake, weight, and other safety outcomes

Residents on the sodium-reduced menu ate less. At week 24 their intake at communal meals was 175 kcal/day lower (124 to 227 lower) and protein was 7.8 g/day lower (5.4 to 10.1 lower). The gap was already present at week 12 (Table 3), and field notes from April recorded more soup and entrees left on plates.

Weight loss of 5% or more occurred in 40 of 131 residents (31%) on the sodium-reduced menu and 12 of 131 (9%) on the usual menu, a difference of 21 percentage points (11 to 32). The arms separated after week 12: 7 and 2 residents had lost this much by then, and 20 and 5 by week 16 (Figure 3A). Nine of the 11 residents who withdrew from study meals had already lost 5% or more. Most of the reasons recorded for these withdrawals were dislike of the food or poor eating. Adjusted for baseline, mean weight at week 24 was 1.8 kg lower (1.0 to 2.7 lower).

**Table 3.** Safety outcomes over 24 weeks

[TABLE]

Values are mean (standard deviation) unless stated. Differences are sodium-reduced menu minus usual menu, from mixed models with a random intercept for community, adjusted for community size and, except for weight loss of 5% or more, the baseline value. Differences for n (%) outcomes are in percentage points. Events are reported as counts, as planned.

An orthostatic drop at week 24 was seen in 19 of 107 residents on the sodium-reduced menu and 9 of 114 on the usual menu (9.6 percentage points; −0.7 to 20.0). Total numbers of falls, hospital admissions, and deaths were similar (Table 3). Five admissions on the sodium-reduced menu and one on the usual menu were for heart failure (Table S5); the numbers are too small to interpret. The sponsor’s medical director judged none of the deaths or admissions he reviewed at weeks 8 and 16 to be related to the menu. \[GAP: record of his review of the 5 deaths and 4 admissions after July 10, 2025.\] Blood pressure or diuretic drugs were reduced or stopped in 16 residents on the sodium-reduced menu and 8 on the usual menu, and started or increased in 8 and 14 (Table S5).

##### Salt packets

Packets issued in the reduced-menu communities rose from 0.47 per resident-day in February to 1.48 from April to August. In usual-menu communities they stayed near 0.5 (Figure 3B). If all were used, the extra packets supplied about 310 mg of sodium per resident-day, or 26% of the sodium taken out of the menu.

(picture: Two line charts: weight loss by week and salt packets by month, each higher with the sodium-reduced menu)

**Figure 3.** (A) Cumulative percentage of all enrolled residents (131 per arm) with weight loss of 5% or more at any weighing so far; bars are 95% CIs that allow for clustering. (B) Salt packets issued per resident-day, all residents of each community. Gray lines are single communities and black lines are arm totals.

#### Discussion

Serving a sodium-reduced menu for 24 weeks did not produce a confirmed reduction in systolic blood pressure. The best estimate was a fall of 4.6 mm Hg, but the CI runs from a useful benefit to no benefit. The trial is therefore inconclusive on blood pressure; it does not show that the menu has no effect. The cost was clearer. Residents ate less, and for every five served the sodium-reduced menu, about one more lost 5% or more of body weight than on the usual menu.

The size of the sodium change helps in reading the blood pressure result. A dose-response meta-analysis found that systolic pressure falls by about 5.6 mm Hg for each 100 mmol/day less sodium excreted.² At that rate, our 32 mmol difference would lower it by about 2 mm Hg. That is within our CI and closer to the 3.0 mm Hg seen when late consents were left out. A larger estimate may reflect chance, lower food intake, or the way late participants were chosen. Our result also fits with the trial in China, where restricting kitchen salt alone did not lower blood pressure.⁷

Three measures show where the sodium reduction went. The menu offered 1,165 mg a day less, residents ate nearly that much less at communal meals (1,109 mg), and urinary sodium fell by about 740 mg. About 93% of sodium eaten appears in urine,¹⁴ so most of the remaining gap is likely to be salt added back. The rise in packets is large enough to explain much of it. Recipe analysis alone would have overstated what residents received. This is why 24-hour urine is preferred for measuring sodium intake.¹⁵

The weight loss is consistent with the fall in intake. By a published rule of thumb for adults,¹⁶ eating 175 kcal less each day would lower weight by about 2 kg in 24 weeks; we saw 1.8 kg. Both menus offered the same portions and nearly the same energy and protein, so the likely problem was that residents did not finish the new food. A loss of more than 5% within 6 months is a criterion for malnutrition in the Global Leadership Initiative on Malnutrition definition.¹⁰ Comparing only mean weight at week 24 would have hidden this result, because residents on the sodium-reduced menu were heavier at baseline.

Lower intake may also have contributed to the fall in blood pressure, so part of any benefit could come from eating less rather than from less sodium. We cannot separate the two. In addition, more residents on the sodium-reduced menu had blood pressure drugs reduced, which could have hidden some benefit.

##### Limitations

The most important limitation is enrollment after allocation was known. It was concentrated in the reduced-menu communities, and in one of them residents with raised readings were seen first. Choosing people with high readings exaggerates a later fall, and adjusting for baseline may not fully correct this. Leaving these residents out weakened the blood pressure estimate but not the weight result. Staff who measured blood pressure and weight were not masked. Residents who returned to the regular menu were no longer measured. Most had already lost weight, so our data may understate harm and miss any recovery.

Other limits apply. Twelve communities from one company took part, the intracluster correlation was higher than planned (0.039 vs 0.02), and fewer residents than planned had week 24 data (221 vs 240). The trial was too small to compare falls, admissions, or deaths. Plate waste missed food eaten elsewhere. Packets were counted as issued, not eaten, and included residents outside the trial. Menu disruptions in two communities may have narrowed the contrast. The medical director who reviewed events was paid by the sponsor. The protocol had no stopping rule, and weight loss was not part of his scheduled reviews, although consultant dietitians had reported 20 weight-loss referrals from reduced-menu communities and 5 from usual-menu communities by early July. Finally, we excluded residents who were already malnourished, yet the menu was served to everyone, so risk in a whole community could be higher than we observed.

##### Using these results

For a dining director, the message is to treat a whole-menu sodium cut as a clinical change, not only a recipe change. The weight difference was small at week 12 and large by week 16, so one early check is not enough. Three kinds of information that communities can collect would have shown the problem: plate waste, monthly weights, and packet counts. We did not test any of the steps suggested in the practice box as a package. They follow from what went wrong here and from guidance to individualize diets for older adults.⁸ Future trials should test gradual changes or better-accepted recipes, finish enrollment before allocation, keep measuring residents who leave the menu, and set a weight-loss rule for stopping.

##### Conclusions

A sodium-reduced cycle menu was followed by lower sodium excretion but not by a confirmed fall in systolic blood pressure, and it increased the number of residents who lost 5% or more of their weight. These results do not support making such a menu the default for all assisted living residents without a plan to protect food intake and weight.

> **What this means for practice**
>
> • Do not count on a lower-sodium menu to lower blood pressure. We could not confirm a benefit.
>
> • Taste-test soups and entrees with residents before launch. Change them if plates come back full.
>
> • Weigh every resident before the change and monthly for 6 months. Refer before loss reaches 5%.
>
> • Offer the regular menu promptly to anyone who eats less or loses weight.
>
> • Count salt packets. A rise suggests residents are adding salt back and may dislike the food.
>
> • Do not cut portions when more food is left on plates.
>
> • Decide with each resident, the dietitian, and the physician whether less sodium is worth it.

#### Statements

##### Author contributions

L.L. and L.H. conceived and designed the study. L.L. wrote the protocol and supervised the work. A.D. developed the plate waste method, trained staff, carried out the menu nutrient analysis with R. Crabtree, analyzed the data, and wrote the first draft. J.P. did the sample size calculation, allocation, and statistical analysis plan, and will check the analysis. L.H. arranged access to communities and pharmacy records. A.L. reviewed deaths, admissions, and drug changes. All authors will revise the draft and approve the final version. \[CONFIRM: each author to confirm their entry and agree to be accountable for the work. Add R.C. and G.H. if they become authors.\]

##### Funding and role of the funder

Nassau Sound Senior Living, Inc. funded the study under agreement NS-2024-118 with Ribault Nutrition Research Group and supplied all food. There were no outside funds. The funder owns the communities and developed the sodium-reduced menu. Its employees and its retained medical director took part in the design (L.H.), the menu (R. Crabtree), and the safety reviews (A.L.), and L.H. and A.L. will revise and approve the manuscript. The analysis was done by A.D. at Ribault. The funder’s chief executive signs off release of the manuscript. \[CONFIRM: state whether the funder can delay, change, or stop publication. The protocol says it may only comment on drafts.\]

##### Conflicts of interest

Nassau Sound plans to serve the sodium-reduced (Harbor Table) menu in its other communities and to license the menu and recipes to other operators from late 2026, so it has a financial interest in the result. L.H. is an employee of Nassau Sound. A.L. receives a paid retainer from Nassau Sound. L.L. and A.D. are salaried employees of Ribault, which was paid by Nassau Sound for this study and provides consultant dietitian services to all 12 communities under a separate contract. J.P. was paid by the hour by Ribault for this study. \[CONFIRM: the license plan and the dietitian contract are not in the disclosures the authors sent in. Each author to confirm this paragraph and any personal share in license income.\]

##### Ethics approval and consent

The Coastal Plain Institutional Review Board approved the protocol (CP-24-1187; January 6, 2025; version 1.1). Version 1.2, dated January 17, 2025, was submitted as a minor amendment. \[GAP: date of approval of version 1.2.\] The company’s chief executive gave permission for the communities to take part. Residents gave written informed consent, or assent with consent from a legal representative. Residents and families were told about the menu change by letter. \[CONFIRM: that consent forms used after March 3, 2025, were the approved ones.\]

##### Trial registration

ClinicalTrials.gov NCT09900417, registered January 14, 2025, before the first consent on February 3, 2025. \[CONFIRM: the registry entry was not in the study file. Check that its primary outcome and number of communities match this report.\]

##### Data sharing

De-identified resident data can be shared on request to L.H. after publication, under a data use agreement.

##### Acknowledgments

We thank the residents, families, and dining staff of the 12 communities; Coastal Reference Laboratory, Jacksonville, which analyzed the urine samples; and Vernon Luna, MBA, who approved the study budget and gave permission for the communities to take part. \[CONFIRM: Mr. Luna’s permission to be named. Add R. Crabtree (recipes, menus, kitchen training, nutrient analysis) and G. Hill (consent visits, measurements, data entry) here if they do not become authors.\]

#### References

1. He FJ, Li J, MacGregor GA. Effect of longer term modest salt reduction on blood pressure: Cochrane systematic review and meta-analysis of randomised trials. *BMJ.* 2013;346:f1325.

2. Filippini T, Malavolti M, Whelton PK, Naska A, Orsini N, Vinceti M. Blood pressure effects of sodium reduction: dose-response meta-analysis of experimental studies. *Circulation.* 2021;143(16):1542-1567.

3. Sacks FM, Svetkey LP, Vollmer WM, et al. Effects on blood pressure of reduced dietary sodium and the Dietary Approaches to Stop Hypertension (DASH) diet. *N Engl J Med.* 2001;344(1):3-10.

4. Whelton PK, Appel LJ, Espeland MA, et al. Sodium reduction and weight loss in the treatment of hypertension in older persons: a randomized controlled trial of nonpharmacologic interventions in the elderly (TONE). *JAMA.* 1998;279(11):839-846.

5. Appel LJ, Espeland MA, Easter L, et al. Effects of reduced sodium intake on hypertension control in older individuals: results from the Trial of Nonpharmacologic Interventions in the Elderly (TONE). *Arch Intern Med.* 2001;161(5):685-693.

6. National Academies of Sciences, Engineering, and Medicine. *Dietary Reference Intakes for Sodium and Potassium.* National Academies Press; 2019.

7. Yuan Y, Jin A, Neal B, et al. Salt substitution and salt-supply restriction for lowering blood pressure in elderly care facilities: a cluster-randomized trial. *Nat Med.* 2023;29(4):973-981.

8. Dorner B, Friedrich EK. Position of the Academy of Nutrition and Dietetics: individualized nutrition approaches for older adults: long-term care, post-acute care, and other settings. *J Acad Nutr Diet.* 2018;118(4):724-735.

9. White JV, Guenter P, Jensen G, Malone A, Schofield M. Consensus statement: Academy of Nutrition and Dietetics and American Society for Parenteral and Enteral Nutrition: characteristics recommended for the identification and documentation of adult malnutrition (undernutrition). *JPEN J Parenter Enteral Nutr.* 2012;36(3):275-283.

10. Cederholm T, Jensen GL, Correia MITD, et al. GLIM criteria for the diagnosis of malnutrition: a consensus report from the global clinical nutrition community. *Clin Nutr.* 2019;38(1):1-9.

11. Campbell MK, Piaggio G, Elbourne DR, Altman DG. Consort 2010 statement: extension to cluster randomised trials. *BMJ.* 2012;345:e5661.

12. Kenward MG, Roger JH. Small sample inference for fixed effects from restricted maximum likelihood. *Biometrics.* 1997;53(3):983-997.

13. Leyrat C, Morgan KE, Leurent B, Kahan BC. Cluster randomized trials with a small number of clusters: which analyses should be used? *Int J Epidemiol.* 2018;47(1):321-331.

14. Lucko AM, Doktorchik C, Woodward M, et al. Percentage of ingested sodium excreted in 24-hour urine collections: a systematic review and meta-analysis. *J Clin Hypertens (Greenwich).* 2018;20(9):1220-1229.

15. McLean RM. Measuring population sodium intake: a review of methods. *Nutrients.* 2014;6(11):4651-4662.

16. Hall KD, Sacks G, Chandramohan D, et al. Quantification of the effect of energy imbalance on bodyweight. *Lancet.* 2011;378(9793):826-837.

#### Supplement

**Table S1.** Nutrients in the two 4-week cycle menus as offered (sodium-reduced / usual)

| **Meal**                         | **Energy, kcal**          | **Protein, g** | **Sodium, mg**            | **Potassium, mg**         |
|----------------------------------|---------------------------|----------------|---------------------------|---------------------------|
| Breakfast                        | 542 / 546                 | 21.9 / 21.6    | 606 / 904                 | 735 / 719                 |
| Lunch                            | 660 / 670                 | 26.8 / 27.2    | 788 / 1,162               | 935 / 863                 |
| Dinner                           | 551 / 558                 | 22.4 / 23.3    | 826 / 1,238               | 780 / 717                 |
| Snacks                           | 239 / 241                 | 9.9 / 10.0     | 165 / 246                 | 340 / 312                 |
| Whole day, mean                  | 1,992 / 2,015             | 81.0 / 82.0    | 2,385 / 3,550             | 2,790 / 2,610             |
| Whole day, range                 | 1,884–2,147 / 1,845–2,239 | 71–92 / 73–95  | 2,090–2,686 / 3,018–3,970 | 2,533–3,131 / 2,446–2,935 |
| Days at or below 2,400 mg sodium | –                         | –              | 17 of 28 / 0 of 28        | –                         |

Daily means over the 28-day cycle, from standardized recipes and standard portions, before plate waste and with no salt added at the table. Main changes in the sodium-reduced menu: low-sodium soup bases, bread, and cheese; house-made sausage and gravies; no salt in cooking water; herb and citrus seasoning blends.

**Table S2.** Missing week 24 data and validity of urine collections

[TABLE]

All collections that were not valid failed on one rule only. For 14 samples the laboratory repeated the sodium test, and the repeat result was used.

**Table S3.** Enrollment after allocation was released. Panel A: residents who consented before and after release

[TABLE]

Values are mean (standard deviation) unless stated. Allocation was released on March 3, 2025.

**Table S3, panel B.** Adjusted differences with and without residents who consented after allocation was released (post hoc)

| **Outcome**                                  | **n, all residents** | **All residents, difference (95% CI)** | **n, later group left out** | **Later group left out, difference (95% CI)** |
|----------------------------------------------|----------------------|----------------------------------------|-----------------------------|-----------------------------------------------|
| Systolic pressure, mm Hg                     | 107 / 114            | −4.6 (−9.9 to 0.6)                     | 86 / 107                    | −3.0 (−10.1 to 4.1)                           |
| Urinary sodium, mmol/24 h                    | 100 / 97             | −32 (−46 to −18)                       | 82 / 92                     | −31 (−44 to −18)                              |
| Diastolic pressure, mm Hg                    | 107 / 114            | −3.1 (−5.8 to −0.4)                    | 86 / 107                    | −3.1 (−6.5 to 0.3)                            |
| Body weight, kg                              | 107 / 114            | −1.8 (−2.7 to −1.0)                    | 86 / 107                    | −1.9 (−2.7 to −1.1)                           |
| Weight loss of 5% or more, percentage points | 131 / 131            | 21 (11 to 32)                          | 109 / 123                   | 21 (9 to 33)                                  |

n is sodium-reduced / usual menu. Differences are sodium-reduced menu minus usual menu.

**Table S4.** Results by community

[TABLE]

Unadjusted means. C04 had catered usual-menu meals from June 9 to 27. C09 used a low-sodium chicken base from August 4 to 29. C07, C08, and C11 enrolled residents after allocation was released. ᵃ In residents with week 24 data, mm Hg.

**Table S5.** Drug changes and clinical events by arm

[TABLE]

Counts from March 17 to September 10, 2025, up to the date each resident left the study. A resident can appear more than once. Drug changes were made by residents’ own physicians. Two causes of death had not been recorded when the database was locked.
