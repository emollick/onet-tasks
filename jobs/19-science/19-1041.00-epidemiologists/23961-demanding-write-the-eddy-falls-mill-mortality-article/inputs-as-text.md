# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DUA\_VR-2022-118\_excerpt.pdf

[Open the file](inputs/DUA_VR-2022-118_excerpt.pdf) · PDF, 3 KB

```
VR-2022-118, as amended 8 February 2024
Page 1
STATE OF MAINE
Vital Records Research Office
Data Use Agreement VR-2022-118 (excerpt: sections 4 to 9)
Recipient: Kenduskeag Occupational Health Associates, Bangor
Project: Eddy Falls Mortality Study
State contact: Helen Sorensen, Research Data Coordinator
Effective 3 October 2022; amended 8 February 2024 to add National Death Index results
4. Permitted use
The Recipient may use the Data only for the Project described in Attachment A. The Data may be held by
named staff at the Recipient’s Bangor office. The sponsor of the Project shall not receive record-level Data.
5. Linkage
The Recipient shall not attempt to contact next of kin. Certificates obtained from other states are held on the
terms set by the issuing state or by this Agreement, whichever is stricter.
6. Security
Files shall be encrypted at rest. Staff who leave the Project lose access on their last day of employment. Loss
or suspected loss is to be reported to the State contact within one business day.
7. Release of results
(a) No cell showing a number of deaths from one through nine may be displayed in any publication,
presentation, table, figure or supplementary file. A cell of zero may be shown.
(b) No use of percentages or other mathematical formulas may be made if they result in the display of a
number of deaths from one through nine.
(c) Paragraphs (a) and (b) apply to deaths identified through the National Death Index as they do to deaths
registered in Maine.
(d) The Recipient shall send the State contact a copy of any manuscript at least fifteen (15) business days
before it is submitted. The State reviews for compliance with this section only and takes no view of the
findings.
8. Acknowledgment
Publications shall state: “Death records were provided in part by the State of Maine Vital Records Research
Office, which is not responsible for the analyses, interpretations or conclusions.”
9. Retention and sharing
The Data, and any file derived from them that contains record-level information or cells described in 7(a),
may not be given to third parties, including journals and data repositories. The Recipient shall destroy the
Data within five years of the end of the Project and certify that it has done so.
Signed for the State: H. Sorensen, 8 February 2024      Signed for the Recipient: N. Daniels, 12 February
2024
```

## EFMS\_handover\_and\_data\_dictionary.docx

[Open the file](inputs/EFMS_handover_and_data_dictionary.docx) · Word document, 38 KB

#### Eddy Falls: handover and data dictionary

Opal Park to Jennifer Petrov, 12 June 2026. Files are in 21-0417/analysis/v4.

##### Where things stand

- Linkage, person-time and expected deaths are done and double-checked against an independent run in R. v4 is the freeze; use nothing earlier.

- My preliminary workbook has the external SMRs and one crude internal model (age, period and sex). I made it for the Trust’s May board meeting.

- Not done: anything from protocol 6.2 that has asbestos in it, 6.3(ii), COPD, smoking, the sensitivity runs, Table 1 and the flow of exclusions. No text has been written.

- I made no changes to the protocol and filed no amendments.

##### eddyfalls_persontime_v4.csv

Grouped person-time, one row per occupied cell. The cohort is stacked three times, once for each lag (0, 10, 20 years), so filter on lag before you add anything up. Both SO2 and asbestos carry the lag shown.

| **Field**                                   | **Meaning**                                                                       |
|---------------------------------------------|-----------------------------------------------------------------------------------|
| lag                                         | Exposure lag in years: 0, 10 or 20                                                |
| sex                                         | 1 male, 2 female                                                                  |
| agegrp                                      | Start of five-year age group; 85 is 85 and over                                   |
| period                                      | Start of five-year calendar period; 2020 is 2020–22                               |
| hirecoh                                     | P = hired before 1960 and still employed then; I = hired 1960 or later            |
| empstat                                     | A = employed at the mill during this person-time; L = left                        |
| so2cat                                      | 0 none; 1 \>0 to \<5; 2 5 to \<15; 3 15 to \<40; 4 ≥40 ppm-years                  |
| asbcat                                      | 0 none; 1 \>0 to \<2; 2 2 to \<10; 3 ≥10 f/ml-years                               |
| pyrs                                        | Person-years                                                                      |
| so2_mean, asb_mean                          | Person-time-weighted mean cumulative exposure in the cell (ppm-years; f/ml-years) |
| d_all, d_lung, d_copd, d_ihd, d_nhl, d_meso | Observed deaths, underlying cause. d_all includes deaths of unknown cause         |
| d_unk                                       | Deaths with no certificate or code (also in d_all)                                |
| e_all, e_lung, e_copd, e_ihd, e_nhl         | Expected deaths, Maine rates                                                      |
| e_lung_us                                   | Expected lung cancer deaths, United States rates                                  |

##### eddyfalls_workers_v4.csv

One row per person on the roster, including those excluded. For Table 1, the exclusions and the smoking work. Cause of death is not in this file.

| **Field**                               | **Meaning**                                                                        |
|-----------------------------------------|------------------------------------------------------------------------------------|
| wid                                     | Study number                                                                       |
| sex, birth_yr, hire_ym, term_ym         | From the personnel card. term_ym is last date of employment, 1998-03 at the latest |
| yrs_employed                            | Total years employed                                                               |
| longest_dept                            | Department held longest                                                            |
| vital_status, end_fu_ym                 | Alive, Dead or Lost, and month follow-up ended. Blank if excluded                  |
| so2_ppmyr_eof, asb_fyr_eof              | Cumulative exposure at end of follow-up, no lag                                    |
| exam_7984                               | 1 = attended a 1979–84 chest-clinic examination                                    |
| smoke_exam                              | N never, F former, C current at the examination, U not recorded                    |
| x_lt1yr, x_nodates, x_nohist, x_pre1960 | Exclusion flags in protocol order. A card can have more than one                   |

##### Odds and ends

Employment status changes over time in the person-time file, as it should. Cells are small in places, so some age groups have no events; collapse as the protocol says and the models fit without trouble. Everyone in the smoking file was still working at the mill at the time of the examination; nobody ever asked the retirees.

## EFMS\_library.ris

[Open the file](inputs/EFMS_library.ris) · RIS file, 8 KB

```
TY  - JOUR
AU  - Lee, WJ
AU  - Teschke, K
AU  - Kauppinen, T
AU  - Andersen, A
AU  - Jäppinen, P
AU  - Szadkowska-Stanczyk, I
AU  - et al.
PY  - 2002
TI  - Mortality from lung cancer in workers exposed to sulfur dioxide in the pulp and paper industry
JO  - Environ Health Perspect
VL  - 110
IS  - 10
SP  - 991
EP  - 995
N1  - International cohort, 12 countries, 57,613 workers, 40,704 SO2 exposed. Lung cancer SMR in exposed 1.08 (95% CI 0.98-1.18). RR 1.49 (1.14-1.96) against unexposed after adjustment for other occupational exposures. Trend with weighted cumulative SO2 p=0.009.
ID  - EF01
ER  - 

TY  - BOOK
AU  - International Agency for Research on Cancer
PY  - 1992
TI  - Occupational Exposures to Mists and Vapours from Strong Inorganic Acids; and Other Industrial Chemicals. IARC Monographs on the Evaluation of Carcinogenic Risks to Humans, Volume 54
PB  - International Agency for Research on Cancer
CY  - Lyon
N1  - Has the SO2 and sulfites chapter. Check the group before we cite it. OP
ID  - EF02
ER  - 

TY  - BOOK
AU  - International Agency for Research on Cancer
PY  - 2012
TI  - Arsenic, Metals, Fibres, and Dusts. IARC Monographs on the Evaluation of Carcinogenic Risks to Humans, Volume 100C
PB  - International Agency for Research on Cancer
CY  - Lyon
N1  - Asbestos
ID  - EF03
ER  - 

TY  - JOUR
AU  - von Elm, E
AU  - Altman, DG
AU  - Egger, M
AU  - Pocock, SJ
AU  - Gøtzsche, PC
AU  - Vandenbroucke, JP
PY  - 2007
TI  - The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies
JO  - Lancet
VL  - 370
IS  - 9596
SP  - 1453
EP  - 1457
ID  - EF04
ER  - 

TY  - JOUR
AU  - Henneberger, PK
AU  - Ferris, BG Jr
AU  - Monson, RR
PY  - 1989
TI  - Mortality among pulp and paper workers in Berlin, New Hampshire
JO  - Br J Ind Med
VL  - 46
IS  - 9
SP  - 658
EP  - 664
N1  - Closest mill to ours
ID  - EF05
ER  - 

TY  - JOUR
AU  - Robinson, CF
AU  - Waxweiler, RJ
AU  - Fowler, DP
PY  - 1986
TI  - Mortality among production workers in pulp and paper mills
JO  - Scand J Work Environ Health
VL  - 12
IS  - 6
SP  - 552
EP  - 560
ID  - EF06
ER  - 

TY  - JOUR
AU  - Band, PR
AU  - Le, ND
AU  - Fang, R
AU  - Threlfall, WJ
AU  - Astrakianakis, G
AU  - Anderson, JT
AU  - et al.
PY  - 1997
TI  - Cohort mortality study of pulp and paper mill workers in British Columbia, Canada
JO  - Am J Epidemiol
VL  - 146
IS  - 2
SP  - 186
EP  - 194
ID  - EF07
ER  - 

TY  - JOUR
AU  - Matanoski, GM
AU  - Kanchanaraksa, S
AU  - Lees, PS
AU  - Tao, XG
AU  - Royall, R
AU  - Francis, M
AU  - et al.
PY  - 1998
TI  - Industry-wide study of mortality of pulp and paper mill workers
JO  - Am J Ind Med
VL  - 33
IS  - 4
SP  - 354
EP  - 365
ID  - EF08
ER  - 

TY  - JOUR
AU  - McLean, D
AU  - Pearce, N
AU  - Langseth, H
AU  - Jäppinen, P
AU  - Szadkowska-Stanczyk, I
AU  - Persson, B
AU  - et al.
PY  - 2006
TI  - Cancer mortality in workers exposed to organochlorine compounds in the pulp and paper industry: an international collaborative study
JO  - Environ Health Perspect
VL  - 114
IS  - 7
SP  - 1007
EP  - 1012
ID  - EF09
ER  - 

TY  - JOUR
AU  - Jäppinen, P
AU  - Hakulinen, T
AU  - Pukkala, E
AU  - Tola, S
AU  - Kurppa, K
PY  - 1987
TI  - Cancer incidence of workers in the Finnish pulp and paper industry
JO  - Scand J Work Environ Health
VL  - 13
IS  - 3
SP  - 197
EP  - 202
ID  - EF10
ER  - 

TY  - JOUR
AU  - Rix, BA
AU  - Villadsen, E
AU  - Lynge, E
PY  - 1997
TI  - Cancer incidence of sulfite pulp workers in Denmark
JO  - Scand J Work Environ Health
VL  - 23
IS  - 6
SP  - 458
EP  - 461
ID  - EF11
ER  - 

TY  - JOUR
AU  - Langseth, H
AU  - Andersen, A
PY  - 2000
TI  - Cancer incidence among male pulp and paper workers in Norway
JO  - Scand J Work Environ Health
VL  - 26
IS  - 2
SP  - 99
EP  - 105
ID  - EF12
ER  - 

TY  - JOUR
AU  - Szadkowska-Stanczyk, I
AU  - Szymczak, W
PY  - 2001
TI  - Nested case-control study of lung cancer among pulp and paper workers in relation to exposure to dusts
JO  - Am J Ind Med
VL  - 39
IS  - 6
SP  - 547
EP  - 556
ID  - EF13
ER  - 

TY  - JOUR
AU  - Axelson, O
AU  - Steenland, K
PY  - 1988
TI  - Indirect methods of assessing the effects of tobacco use in occupational studies
JO  - Am J Ind Med
VL  - 13
IS  - 1
SP  - 105
EP  - 118
N1  - Method for protocol 6.5
ID  - EF14
ER  - 

TY  - JOUR
AU  - Richardson, DB
PY  - 2010
TI  - Occupational exposures and lung cancer: adjustment for unmeasured confounding by smoking
JO  - Epidemiology
VL  - 21
IS  - 2
SP  - 181
EP  - 186
ID  - EF15
ER  - 

TY  - JOUR
AU  - Thun, MJ
AU  - Carter, BD
AU  - Feskanich, D
AU  - Freedman, ND
AU  - Prentice, R
AU  - Lopez, AD
AU  - et al.
PY  - 2013
TI  - 50-year trends in smoking-related mortality in the United States
JO  - N Engl J Med
VL  - 368
IS  - 4
SP  - 351
EP  - 364
N1  - Men, current v never smokers, lung cancer RR: 12.2 (1959-65), 23.8 (1982-88), 25.0 (2000-10). Former smokers are in the paper, I did not copy them down.
ID  - EF16
ER  - 

TY  - JOUR
AU  - Arrighi, HM
AU  - Hertz-Picciotto, I
PY  - 1994
TI  - The evolving concept of the healthy worker survivor effect
JO  - Epidemiology
VL  - 5
IS  - 2
SP  - 189
EP  - 196
ID  - EF17
ER  - 

TY  - JOUR
AU  - Buckley, JP
AU  - Keil, AP
AU  - McGrath, LJ
AU  - Edwards, JK
PY  - 2015
TI  - Evolving methods for inference in the presence of healthy worker survivor bias
JO  - Epidemiology
VL  - 26
IS  - 2
SP  - 204
EP  - 212
ID  - EF18
ER  - 

TY  - JOUR
AU  - Steenland, K
AU  - Stayner, L
PY  - 1991
TI  - The importance of employment status in occupational cohort mortality studies
JO  - Epidemiology
VL  - 2
IS  - 6
SP  - 418
EP  - 423
ID  - EF19
ER  - 

TY  - JOUR
AU  - Howe, GR
AU  - Chiarelli, AM
AU  - Lindsay, JP
PY  - 1988
TI  - Components and modifiers of the healthy worker effect: evidence from three occupational cohorts and implications for industrial compensation
JO  - Am J Epidemiol
VL  - 128
IS  - 6
SP  - 1364
EP  - 1375
ID  - EF20
ER  - 

TY  - JOUR
AU  - Stayner, L
AU  - Steenland, K
AU  - Dosemeci, M
AU  - Hertz-Picciotto, I
PY  - 2003
TI  - Attenuation of exposure-response curves in occupational cohort studies at high exposure levels
JO  - Scand J Work Environ Health
VL  - 29
IS  - 4
SP  - 317
EP  - 324
ID  - EF21
ER  - 

TY  - JOUR
AU  - Blair, A
AU  - Stewart, P
AU  - Lubin, JH
AU  - Forastiere, F
PY  - 2007
TI  - Methodological issues regarding confounding and exposure misclassification in epidemiological studies of occupational exposures
JO  - Am J Ind Med
VL  - 50
IS  - 3
SP  - 199
EP  - 207
ID  - EF22
ER  - 

TY  - JOUR
AU  - Loomis, D
AU  - Richardson, DB
AU  - Elliott, L
PY  - 2005
TI  - Poisson regression analysis of ungrouped data
JO  - Occup Environ Med
VL  - 62
IS  - 5
SP  - 325
EP  - 329
ID  - EF23
ER  - 

TY  - JOUR
AU  - Schubauer-Berigan, MK
AU  - Hein, MJ
AU  - Raudabaugh, WM
AU  - Ruder, AM
AU  - Silver, SR
AU  - Spaeth, S
AU  - et al.
PY  - 2011
TI  - Update of the NIOSH life table analysis system: a person-years analysis program for the Windows computing environment
JO  - Am J Ind Med
VL  - 54
IS  - 12
SP  - 915
EP  - 924
ID  - EF24
ER  - 

TY  - BOOK
AU  - Breslow, NE
AU  - Day, NE
PY  - 1987
TI  - Statistical Methods in Cancer Research. Volume II: The Design and Analysis of Cohort Studies. IARC Scientific Publications No. 82
PB  - International Agency for Research on Cancer
CY  - Lyon
ID  - EF25
ER  - 

TY  - BOOK
AU  - Checkoway, H
AU  - Pearce, N
AU  - Kriebel, D
PY  - 2004
TI  - Research Methods in Occupational Epidemiology. 2nd ed
PB  - Oxford University Press
CY  - New York
ID  - EF26
ER  - 

TY  - JOUR
AU  - Greenland, S
AU  - Senn, SJ
AU  - Rothman, KJ
AU  - Carlin, JB
AU  - Poole, C
AU  - Goodman, SN
AU  - et al.
PY  - 2016
TI  - Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations
JO  - Eur J Epidemiol
VL  - 31
IS  - 4
SP  - 337
EP  - 350
ID  - EF27
ER  - 

TY  - JOUR
AU  - Kolstad, HA
AU  - Olsen, J
PY  - 1999
TI  - Why do short term workers have high mortality?
JO  - Am J Epidemiol
VL  - 149
IS  - 4
SP  - 347
EP  - 352
ID  - EF28
ER  - 

TY  - JOUR
AU  - Rothman, KJ
PY  - 1990
TI  - No adjustments are needed for multiple comparisons
JO  - Epidemiology
VL  - 1
IS  - 1
SP  - 43
EP  - 46
ID  - EF29
ER  - 
```

## EFMS\_prelim\_tables\_2026-05-11.xlsx

[Open the file](inputs/EFMS_prelim_tables_2026-05-11.xlsx) · Excel workbook, 7 KB

**Sheet: SMR**

| Eddy Falls: observed and expected deaths, 1960-2022, Maine rates |   |   |   |   |   |
|---|---|---|---|---|---|
| Underlying cause | Observed | Expected | SMR | 95% CI low | 95% CI high |
| All causes | 1453 | 1611.8 | 0.9 | 0.86 | 0.95 |
| Lung cancer | 166 | 138.4 | 1.2 | 1.02 | 1.4 |
| COPD | 136 | 101.7 | 1.34 | 1.12 | 1.58 |
| Ischaemic heart disease | 285 | 390.4 | 0.73 | 0.65 | 0.82 |
| Non-Hodgkin lymphoma | 23 | 14.5 | 1.59 | 1.01 | 2.38 |
| Mesothelioma | 5 |   |   |   |   |
| Cause unknown | 24 |   |   |   |   |
| Person-years: 134,600.7. Men and women together. |   |   |   |   |   |
| Exact Poisson limits. No rates available for mesothelioma. |   |   |   |   |   |

**Sheet: Lung by SO2 crude**

| Lung cancer deaths by cumulative SO2, 10-year lag (PRELIMINARY) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| SO2, ppm-years | Person-years | Observed | Expected | SMR | RR | 95% CI low | 95% CI high |
| 0 | 58401.4 | 33 | 36.9 | 0.89 | 1 |   |   |
| &gt;0 to &lt;5 | 46231.2 | 53 | 50.2 | 1.06 | 1.11 | 0.71 | 1.75 |
| 5 to &lt;15 | 19177.9 | 43 | 29.5 | 1.46 | 1.6 | 0.99 | 2.58 |
| 15 to &lt;40 | 8346.6 | 29 | 15.5 | 1.87 | 2.15 | 1.27 | 3.63 |
| 40+ | 2443.6 | 8 | 6.3 | 1.27 | 1.65 | 0.74 | 3.69 |
| RR from Poisson model with age, calendar period and sex only. Asbestos is not in the model yet. |   |   |   |   |   |   |   |
| For the board, 14 May 2026: "about double" in the 15 to &lt;40 group. |   |   |   |   |   |   |   |

**Sheet: Other causes by SO2**

| Observed deaths by cumulative SO2, 10-year lag |   |   |   |   |   |
|---|---|---|---|---|---|
| SO2, ppm-years | All causes | COPD | IHD | NHL | Mesothelioma |
| 0 | 415 | 29 | 79 | 7 | 0 |
| &gt;0 to &lt;5 | 512 | 46 | 117 | 6 | 1 |
| 5 to &lt;15 | 297 | 24 | 46 | 6 | 1 |
| 15 to &lt;40 | 163 | 27 | 32 | 1 | 3 |
| 40+ | 66 | 10 | 11 | 3 | 0 |
| Counts only, not modeled. |   |   |   |   |   |

## EFMS\_protocol\_v2.1.docx

[Open the file](inputs/EFMS_protocol_v2.1.docx) · Word document, 40 KB

**Kenduskeag Occupational Health Associates**

Epidemiology Group, 88 Exchange Street, Bangor, Maine 04401

#### Mortality among workers at the Eddy Falls sulfite pulp and paper mill: study protocol

| **Item**      | **Detail**                                                                                                                    |
|---------------|-------------------------------------------------------------------------------------------------------------------------------|
| Version       | 2.1, 4 March 2024 (final before linkage; replaces 2.0 of 11 January 2024)                                                     |
| Project no.   | KOHA 21-0417                                                                                                                  |
| Investigators | N. Daniels MD MPH (principal), O. Park MS, M. Schmidt CIH, J. Petrov PhD                                                      |
| Sponsor       | Eddy Falls Millworkers Health Trust, Brewer, Maine                                                                            |
| Ethics        | Penobscot Valley Institutional Review Board, no. PV-2021-031, approved 20 September 2021, waiver of consent; renewed annually |
| Registration  | Not entered in a public registry. A dated PDF of this version is lodged with the IRB.                                         |

##### 1. Background

The Eddy Falls mill made bleached paper from calcium- and later magnesium-base sulfite pulp from 1911 until it closed on 31 March 1998. Digester and acid-plant crews worked in sulfur dioxide (SO2) at levels that would not be accepted today. An international cohort reported a raised lung cancer rate among SO2-exposed pulp and paper workers; North American cohorts with quantitative SO2 estimates are few. Retirees have asked for a study since the closure.

##### 2. Objectives

Primary: to estimate the association between cumulative SO2 exposure and death from lung cancer.

Secondary: (a) to compare mortality from all causes, lung cancer, chronic obstructive pulmonary disease (COPD), ischaemic heart disease (IHD) and non-Hodgkin lymphoma (NHL) with that of the Maine population; (b) to examine cumulative SO2 in relation to COPD mortality. Mesothelioma deaths will be described.

##### 3. Cohort

Source: company personnel cards (hourly and salaried), abstracted at the Trust’s card room in 2022 and 2023. All persons with a card are on the roster. Exclusions are applied in this order:

1.  employed at the mill for less than one year in total;

2.  date of birth or date of hire missing after search;

3.  no usable work history;

4.  left employment before 1 January 1960.

Workers already on the payroll on 1 January 1960 are eligible, provided they had completed one year. Their work before 1960 counts toward exposure.

##### 4. Follow-up and outcomes

Person-time begins on the later of 1 January 1960 and the first anniversary of hire. It ends at the earliest of death, the date last known alive for those lost, and 31 December 2022. Vital status comes from company death-benefit records, Social Security files, State of Maine death records (from 1960) and the National Death Index (NDI, 1979 to 2022). Anyone known to be alive on 1 January 1979 and not matched to a death record is taken to be alive on 31 December 2022. Those with no contact after a date before 1979 are censored on that date.

| **Outcome (underlying cause)**        | **ICD-7**       | **ICD-8**      | **ICD-9**       | **ICD-10** |
|---------------------------------------|-----------------|----------------|-----------------|------------|
| Lung cancer (trachea, bronchus, lung) | 162, 163        | 162            | 162             | C33–C34    |
| COPD                                  | 501, 502, 527.1 | 490–493, 519.3 | 490–496         | J40–J47    |
| Ischaemic heart disease               | 420             | 410–414        | 410–414         | I20–I25    |
| Non-Hodgkin lymphoma                  | 200, 202, 205   | 200, 202       | 200, 202        | C82–C85    |
| Mesothelioma                          | —               | —              | — (text search) | C45        |

Deaths with no certificate or code are kept in all-cause analyses and left out of every cause-specific count.

##### 5. Exposure

A job-exposure matrix (JEM) assigns an 8-hour time-weighted average for SO2 (ppm) and asbestos (f/ml) to each department and calendar era (see Schmidt, exposure memo). Cumulative exposure is the running sum of intensity multiplied by time, updated monthly, so that each worker contributes person-time to successive categories as exposure accrues.

|                      | **0** | **1**      | **2**     | **3**      | **4** |
|----------------------|-------|------------|-----------|------------|-------|
| SO2, ppm-years       | 0     | \>0 to \<5 | 5 to \<15 | 15 to \<40 | ≥40   |
| Asbestos, f/ml-years | 0     | \>0 to \<2 | 2 to \<10 | ≥10        |       |

Cut-points were fixed from the exposure distribution before any death data were linked. Both exposures are lagged 10 years in the main analysis. Person-time inside the lag window is assigned to whatever category the worker had reached 10 years earlier, which is zero for the first 10 years after hire.

##### 6. Analysis plan

**6.1 External comparison.** Standardized mortality ratios (SMRs) with exact Poisson 95% confidence intervals (CIs), expected deaths from Maine rates by sex, five-year age group and five-year calendar period. United States rates will be used for lung cancer as a check.

**6.2 Internal comparison (primary).** Poisson regression of lung cancer deaths on grouped person-time with log person-years as offset and workers with zero lagged SO2 as the reference. Covariates, all categorical: age (\<45, then five-year groups to ≥85), calendar period (1960–79, 1980–89, 1990–99, 2000–09, 2010–22), sex, and cumulative asbestos in the four categories above. Wald 95% CIs.

**6.3 Primary estimates.** (i) The rate ratio (RR) for the highest SO2 category against the unexposed; (ii) the RR per 10 ppm-years from a log-linear term for cumulative SO2, using the person-time-weighted mean of each cell. Both come from the model that includes asbestos.

**6.4 Secondary.** The same model for COPD. IHD and NHL by SMR only, unless numbers allow more.

**6.5 Smoking.** Smoking histories exist only for workers who attended the company chest-clinic examinations of 1979–84. The likely effect of smoking on the lung cancer RR will be estimated indirectly (Axelson and Steenland) from the distribution of smoking by SO2 category among attenders and published smoking RRs.

**6.6 Sensitivity analyses.** Lags of 0 and 20 years; further adjustment for employment status (active or left); United States reference rates.

No formal adjustment for multiple comparisons is planned. With an expected 135 to 140 lung cancer deaths, power was judged adequate to detect an RR of about 1.8 in the upper exposure range before adjustment for asbestos; power after adjustment was not calculated.

##### 7. Reporting

Results will be submitted to a peer-reviewed journal whatever their direction. Release of death counts is governed by the State data use agreement.

## NJOEE\_instructions\_for\_authors\_2026.pdf

[Open the file](inputs/NJOEE_instructions_for_authors_2026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
NJOEE instructions for authors, January 2026
Page 1
Northeast Journal of Occupational and Environmental Epidemiology
Instructions for authors: original research (revised January 2026)
Questions: Keisha Elliott, Managing Editor
Special issue
“Legacy exposures in northern industry.” Manuscripts are due by 5 p.m. Eastern on Friday, 20 November
2026. Late papers are considered for a regular issue.
Length
Element
Limit
Title
20 words; name the study design
Abstract
250 words, structured: Objectives, Methods, Results, Conclusions
Summary box
120 words in all, under three headings: What is already known on this topic;
What this study adds; How this might affect research, practice or policy
Main text (Introduction to end of
Discussion)
3,000 words, not counting abstract, summary box, tables, legends,
statements and references
Tables and figures
5 in total
References
40, numbered in order of first mention, Vancouver style; list six authors,
then et al.
Manuscript file
One Word file in this order: title page (title, authors, affiliations, corresponding author, word counts, running
head), abstract, 3 to 6 keywords, summary box, main text, statements, references, tables, figure legends,
figures. Use American spelling. Number the pages and the lines. Tables must be editable, not pictures.
Figures may be embedded at 300 dpi or better and must be readable in black and white.
Supplementary file
One Word or PDF file. Put supporting tables and figures here and cite each in the text. Cohort, case-control
and cross-sectional papers must include a completed STROBE checklist that says where in the manuscript
each item appears.
Reporting
Give effect estimates with 95% confidence intervals. The journal does not use the words “significant” or
“non-significant” for statistical results, and p values alone are not accepted. Give numerators and
denominators wherever a rate or ratio is reported, unless a data provider’s rules prevent it. Use SI units;
exposure may be given in ppm.
Authors and statements
Authorship follows the Recommendations of the International Committee of Medical Journal Editors. All
authors approve the version submitted, and people named in the acknowledgments must have agreed to it.
After the main text give, in order: Acknowledgments; Contributors; Funding, including the part played by
the funder; Competing interests; Ethics approval; Data availability.
Review

--- page 2 of 2 ---
NJOEE instructions for authors, January 2026
Page 2
Papers are read by an editor and at least two reviewers, one of them a statistician. Papers on a single
workplace are welcome. We look for a clear question, methods another group could repeat, and conclusions
that go no further than the data. Reviewers are asked whether a study’s limitations have been weighed for
direction and size and not simply listed.
```

## Schmidt\_exposure\_memo\_2023-11-16.pdf

[Open the file](inputs/Schmidt_exposure_memo_2023-11-16.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
KOHA 21-0417 | JEM memo, final
Page 1
Kenduskeag Occupational Health Associates
Industrial Hygiene Division
MEMORANDUM
To: Opal Park, Natalie Daniels, Jennifer Petrov
From: Matthew Schmidt, CIH
Date: 16 November 2023
Re: Eddy Falls job-exposure matrix, final (project 21-0417)
1. What the estimates rest on
The first air samples at the mill were taken in January 1974. From then to 1989 this division, then trading as
Kenduskeag Industrial Hygiene, held the monitoring contract with the mill’s owner, Eddy Falls Paper
Company. The company’s own safety office took the samples from 1990 to 1997. I have 1,148 usable SO2
results (detector tube and bubbler before 1982, passive badge or direct reading afterward) and 214 asbestos
counts, nearly all from insulation work in 1976–88. I pulled some of the later ones myself as a student
technician in the summer of 1987.
Nothing was measured before 1974. For 1948–61 and 1962–70 I worked back from the 1974–79 acid-plant
and digester results using production tonnage, the dates on which relief-gas recovery (1962) and the
enclosed blow pit (1971) came in, and interviews with eleven retired operators. The personnel cards give
department and dates but not tasks. Of all the SO2 ppm-years in the cohort, 74% were accrued before
January 1974.
2. SO2, 8-hour TWA, ppm
Department
1948–61
1962–70
1971–79
1980–89
1990–98
Woodyard
0
0
0
0
0
Acid plant / digesters
4.2
3.1
1.9
0.9
0.5
Washing & bleaching
1.1
0.8
0.45
0.2
0.1
Stock prep & machine room
0.12
0.08
0.04
0
0
Finishing & shipping
0
0
0
0
0
Steam & recovery
0.5
0.4
0.25
0.1
0.05
Maintenance
1.6
1.2
0.7
0.35
0.2
Office, lab & stores
0
0
0
0
0
3. Asbestos, 8-hour TWA, f/ml (phase contrast)
Department
1948–61
1962–70
1971–79
1980–89
1990–98
Woodyard
0
0
0
0
0
Acid plant / digesters
0.5
0.45
0.25
0.08
0.04
Washing & bleaching
0.08
0.06
0
0
0
Stock prep & machine room
0.22
0.2
0.1
0.03
0
Finishing & shipping
0
0
0
0
0
Steam & recovery
0.9
0.8
0.4
0.12
0.05
Maintenance
1.1
1
0.5
0.12
0.05
Office, lab & stores
0
0
0
0
0

--- page 2 of 2 ---
KOHA 21-0417 | JEM memo, final
Page 2
Asbestos came from pipe, digester and boiler insulation and from dryer felts. The estimates assume each
department’s average applies to everybody in it. For a pipe coverer that is low and for a digester cook it is
probably about right.
4. How it was applied
Each worker’s department history was multiplied by the matrix month by month. Intensities were scaled up
or down for recorded overtime and callback hours, so two people with the same job dates will not have
identical totals. The matrix was finished and locked before the death linkage, and I have not seen outcomes
by worker or by department.
5. Not in the matrix
Short gassings. Relief-valve releases in the acid plant could go past 20 ppm for minutes at a time and were
common before 1971. A yearly average does not show them. Also not assigned: chlorine and chlorine
dioxide in bleaching, acid mist, wood dust, and combustion products around the boilers. I have notes but no
numbers.
If it helps the paper: I would call the rank order of departments solid, the 1974–97 levels fair, and the
pre-1974 levels a reasoned guess, perhaps off by a factor of two either way.
M. Schmidt
```

## Trust\_letter\_of\_agreement\_2021-08-23.pdf

[Open the file](inputs/Trust_letter_of_agreement_2021-08-23.pdf) · PDF, 3 KB

```
Eddy Falls Millworkers Health Trust
Page 1
Eddy Falls Millworkers Health Trust
41 Center Street, Brewer, Maine 04412
23 August 2021
Natalie Daniels, MD, MPH
Kenduskeag Occupational Health Associates
88 Exchange Street, Bangor, Maine 04401
Letter of agreement: Eddy Falls Mortality Study
Dear Natalie,
This letter sets out what we agreed at the July meeting. The Trust will pay Kenduskeag $412,000 over four
years, in quarterly installments, to carry out the study described in your proposal of 7 June 2021.
1. What the Trust provides. Access to the personnel cards now in our card room, space and volunteers to
help copy them, and introductions to retired operators. The Trust’s executive director, Kathryn Henry, is
your point of contact.
2. What Kenduskeag provides. A cohort mortality study, a report to members in plain language, and at
least one article submitted to a peer-reviewed journal.
3. Publication. Kenduskeag decides what to publish, where and in what words. The Trust will be sent each
manuscript 30 days before it is submitted and may comment. Kenduskeag will consider the comments and
need not accept them. The Trust may waive some or all of the 30 days in writing.
4. Other Trust activities. The Trust pays for medical monitoring of members and helps members and
surviving spouses bring workers’ compensation claims for occupational lung disease. Our counsel, Evelyn
Mejia, represents claimants in some of these. As of this date fourteen claims are open. The study is separate
from that work and Kenduskeag will not be asked to give evidence in it.
5. Advisory panel. Dr. Daniels will go on serving on the Trust’s medical advisory panel at the usual stipend
of $6,000 a year. This is outside the study budget.
6. Records. The Trust will not ask for, and will not be given, death records or any file that identifies a
worker’s cause of death.
If this matches your understanding, please sign and send back one copy.
With thanks from all of us,
Kathryn Henry
Executive Director
Agreed: N. Daniels, 30 August 2021
```

## eddyfalls\_persontime\_v4.csv

[Open the file](inputs/eddyfalls_persontime_v4.csv) · CSV table, 1,007 KB

| lag | sex | agegrp | period | hirecoh | empstat | so2cat | asbcat | pyrs | so2\_mean | asb\_mean | d\_all | d\_lung | d\_copd | d\_ihd | d\_nhl |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 15 | 1960 | I | A | 0 | 0 | 3.4167 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1960 | I | A | 1 | 1 | 4.0833 | 1.5043 | 0.5607 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1960 | I | A | 2 | 1 | 1.0 | 6.9448 | 0.7031 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1960 | P | A | 1 | 1 | 1.25 | 0.2651 | 0.3492 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1960 | P | A | 2 | 1 | 0.8333 | 7.9643 | 0.7708 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1965 | I | A | 0 | 0 | 2.8333 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1965 | I | A | 1 | 1 | 5.0833 | 1.2596 | 0.6374 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1965 | I | A | 2 | 1 | 0.1667 | 5.196 | 0.7688 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1965 | I | L | 1 | 1 | 0.1667 | 4.5066 | 0.7125 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1970 | I | A | 0 | 0 | 0.3333 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1970 | I | A | 1 | 0 | 0.5 | 0.4634 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1970 | I | A | 1 | 1 | 3.4167 | 0.8728 | 0.5685 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1975 | I | A | 0 | 0 | 1.5 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1975 | I | A | 1 | 0 | 0.9167 | 0.6428 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1975 | I | A | 1 | 1 | 4.1667 | 0.6185 | 0.4849 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1975 | I | L | 0 | 0 | 0.0833 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1975 | I | L | 1 | 1 | 0.25 | 0.3914 | 0.5333 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1980 | I | A | 0 | 0 | 1.9167 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1980 | I | A | 0 | 1 | 1.4167 | 0.0 | 0.0388 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1980 | I | A | 1 | 0 | 1.4167 | 0.2425 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1980 | I | A | 1 | 1 | 2.0 | 0.4707 | 0.3732 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1985 | I | A | 0 | 0 | 1.0833 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1985 | I | A | 0 | 1 | 0.5 | 0.0 | 0.0388 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1985 | I | A | 1 | 0 | 0.4167 | 0.1896 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1985 | I | A | 1 | 1 | 2.0833 | 0.4402 | 0.1704 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 15 | 1990 | I | A | 0 | 0 | 0.0833 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | A | 0 | 0 | 68.4167 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | A | 1 | 1 | 119.5833 | 1.0687 | 0.614 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | A | 1 | 2 | 20.9167 | 2.6198 | 2.6973 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | A | 2 | 1 | 17.0 | 8.563 | 0.9507 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | A | 2 | 2 | 2.6667 | 5.9472 | 3.8427 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | A | 3 | 1 | 1.8333 | 18.45 | 1.4718 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | A | 3 | 2 | 0.8333 | 17.6904 | 2.1813 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | L | 0 | 0 | 11.25 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | L | 1 | 1 | 13.1667 | 1.8799 | 0.8734 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | L | 1 | 2 | 2.6667 | 3.2384 | 2.6292 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | I | L | 2 | 1 | 5.4167 | 9.4774 | 1.0804 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 0 | 0 | 73.8333 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 1 | 1 | 65.6667 | 1.421 | 0.6276 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 1 | 2 | 15.9167 | 2.6946 | 3.0916 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 2 | 1 | 18.0 | 8.6134 | 0.8604 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 2 | 2 | 20.5833 | 8.1728 | 4.1491 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 3 | 1 | 7.5833 | 18.052 | 1.712 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 3 | 2 | 8.0 | 26.6989 | 2.4165 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | A | 4 | 2 | 0.0833 | 40.3315 | 2.9875 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | L | 0 | 0 | 14.0 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | L | 1 | 1 | 2.25 | 0.2444 | 0.4344 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | L | 1 | 2 | 1.8333 | 1.8616 | 2.5083 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | L | 2 | 1 | 5.6667 | 9.5617 | 1.1837 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | L | 2 | 2 | 7.4167 | 6.7328 | 4.0809 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1960 | P | L | 3 | 1 | 3.1667 | 18.7393 | 1.5417 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | A | 0 | 0 | 171.9167 | 0.0 | 0.0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | A | 1 | 1 | 239.9167 | 1.1987 | 0.6211 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | A | 1 | 2 | 41.5 | 3.1654 | 3.0144 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | A | 2 | 1 | 57.1667 | 8.0795 | 1.1083 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | A | 2 | 2 | 23.9167 | 6.8213 | 4.5648 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | A | 3 | 1 | 0.5833 | 16.1333 | 1.6542 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | A | 3 | 2 | 1.3333 | 21.2828 | 2.6687 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 20 | 1965 | I | L | 0 | 0 | 18.1667 | 0.0 | 0.0 | 0 | 0 | 0 | 0 | 0 |

… (9,666 more rows and more columns in the original file)

## eddyfalls\_workers\_v4.csv

[Open the file](inputs/eddyfalls_workers_v4.csv) · CSV table, 289 KB

| wid | sex | birth\_yr | hire\_ym | term\_ym | yrs\_employed | longest\_dept | vital\_status | end\_fu\_ym | so2\_ppmyr\_eof | asb\_fyr\_eof | exam\_7984 | smoke\_exam | x\_lt1yr | x\_nodates | x\_nohist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EF01001 | M | 1945 | 1965-09 | 1977-12 | 12.2 | Steam &amp; recovery | Dead | 2010-07 | 13.03 | 6.01 | 0 |   | 0 | 0 | 0 |
| EF01002 | M | 1937 | 1964-08 | 1967-10 | 3.2 | Office, lab &amp; stores | Dead | 2022-04 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01003 | M | 1930 | 1957-04 | 1962-08 | 5.3 | Woodyard | Dead | 2006-07 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01004 | M | 1922 | 1949-09 | 1962-01 | 12.3 | Maintenance | Dead | 2005-03 | 35.82 | 13.57 | 0 |   | 0 | 0 | 0 |
| EF01005 | M | 1932 | 1950-12 | 1972-11 | 21.9 | Woodyard | Dead | 1980-01 | 0.39 | 0.74 | 0 |   | 0 | 0 | 0 |
| EF01006 | M | 1932 | 1952-02 | 1961-08 | 9.5 | Acid plant / digesters | Dead | 2018-10 | 39.98 | 4.75 | 0 |   | 0 | 0 | 0 |
| EF01007 | M | 1926 | 1952-08 | 1962-05 | 9.7 | Acid plant / digesters | Dead | 2018-05 | 31.42 | 3.59 | 0 |   | 0 | 0 | 0 |
| EF01008 | M | 1950 | 1970-04 | 1977-05 | 7.1 | Maintenance | Alive | 2022-12 | 7.38 | 3.92 | 0 |   | 0 | 0 | 0 |
| EF01009 | M | 1944 | 1968-02 | 1971-02 | 2.9 | Maintenance | Alive | 2022-12 | 3.8 | 2.87 | 0 |   | 0 | 0 | 0 |
| EF01010 | M | 1928 | 1963-06 | 1966-12 | 3.5 | Maintenance | Dead | 1964-08 | 4.4 | 0.79 | 0 |   | 0 | 0 | 0 |
| EF01011 | M | 1947 | 1975-05 | 1975-10 | 0.5 |   |   |   |   |   | 0 |   | 1 | 0 | 1 |
| EF01012 | M | 1946 | 1989-07 | 1989-09 | 0.2 | Finishing &amp; shipping |   |   |   |   | 0 |   | 1 | 0 | 0 |
| EF01013 | M | 1955 | 1984-08 | 1998-03 | 13.7 | Finishing &amp; shipping | Alive | 2022-12 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01017 | M | 1939 | 1966-04 | 1966-08 | 0.4 | Woodyard |   |   |   |   | 0 |   | 1 | 0 | 0 |
| EF01018 | F | 1930 | 1963-10 | 1964-06 | 0.7 | Office, lab &amp; stores |   |   |   |   | 0 |   | 1 | 0 | 0 |
| EF01019 | M | 1953 | 1972-05 | 1998-03 | 25.9 | Washing &amp; bleaching | Dead | 2018-02 | 5.1 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01021 | M | 1926 | 1952-05 | 1965-03 | 12.8 | Stock prep &amp; machine room | Lost | 1972-11 | 1.82 | 2.76 | 0 |   | 0 | 0 | 0 |
| EF01022 | M | 1941 | 1962-12 | 1965-09 | 2.7 |   |   |   |   |   | 0 |   | 0 | 0 | 1 |
| EF01023 | M | 1923 | 1949-11 | 1961-09 | 11.8 | Woodyard | Dead | 2006-10 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01025 | M | 1934 | 1967-02 | 1967-05 | 0.3 | Acid plant / digesters |   |   |   |   | 0 |   | 1 | 0 | 0 |
| EF01026 | M | 1952 | 1982-04 | 1991-02 | 8.8 | Acid plant / digesters | Dead | 2021-11 | 6.15 | 0.52 | 0 |   | 0 | 0 | 0 |
| EF01027 | M | 1928 | 1955-01 | 1968-01 | 13.0 | Steam &amp; recovery | Dead | 1995-08 | 5.23 | 11.17 | 0 |   | 0 | 0 | 0 |
| EF01028 | M | 1931 | 1962-09 | 1993-07 | 30.8 | Stock prep &amp; machine room | Dead | 2008-08 | 0.91 | 2.87 | 1 | U | 0 | 0 | 0 |
| EF01030 | F | 1932 | 1957-03 | 1987-05 | 30.2 | Finishing &amp; shipping | Alive | 2022-12 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01031 | M | 1947 | 1969-07 | 1998-03 | 28.7 | Stock prep &amp; machine room | Dead | 2011-02 | 0.68 | 1.43 | 0 |   | 0 | 0 | 0 |
| EF01032 | M | 1959 | 1985-05 | 1988-04 | 2.9 | Finishing &amp; shipping | Alive | 2022-12 | 0.21 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01033 | M | 1954 | 1976-02 | 1992-10 | 16.7 | Steam &amp; recovery | Dead | 1997-09 | 0.82 | 1.83 | 1 | F | 0 | 0 | 0 |
| EF01035 | M | 1938 | 1959-03 | 1960-12 | 1.8 | Finishing &amp; shipping | Dead | 1977-01 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01036 | F | 1961 | 1982-06 | 1998-03 | 15.8 |   |   |   |   |   | 0 |   | 0 | 0 | 1 |
| EF01037 | M | 1955 | 1976-09 | 1988-07 | 11.9 | Finishing &amp; shipping | Alive | 2022-12 | 0.0 | 0.0 | 1 | C | 0 | 0 | 0 |
| EF01038 | M | 1931 | 1953-03 | 1961-06 | 8.3 | Stock prep &amp; machine room | Dead | 1996-08 | 0.98 | 1.83 | 0 |   | 0 | 0 | 0 |
| EF01039 | M | 1939 | 1969-03 | 1998-03 | 29.0 | Maintenance | Dead | 2020-09 | 8.76 | 4.03 | 1 | F | 0 | 0 | 0 |
| EF01040 | M | 1945 |   | 1998-03 |   | Office, lab &amp; stores |   |   |   |   | 0 |   | 0 | 1 | 0 |
| EF01041 | M |   | 1988-09 | 1988-12 | 0.2 | Washing &amp; bleaching |   |   |   |   | 0 |   | 1 | 1 | 0 |
| EF01043 | M | 1949 | 1971-12 | 1975-11 | 4.0 | Maintenance | Dead | 1998-03 | 3.13 | 2.0 | 0 |   | 0 | 0 | 0 |
| EF01044 | M | 1944 | 1969-11 | 1971-12 | 2.1 | Maintenance | Alive | 2022-12 | 2.57 | 1.54 | 0 |   | 0 | 0 | 0 |
| EF01045 | F | 1936 | 1954-06 | 1960-04 | 5.8 | Office, lab &amp; stores | Dead | 2021-05 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01046 | M | 1957 | 1988-09 | 1998-03 | 9.5 | Washing &amp; bleaching | Dead | 2020-12 | 2.39 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01047 | M | 1943 | 1963-01 | 1969-08 | 6.6 | Stock prep &amp; machine room | Dead | 1987-02 | 0.43 | 1.33 | 0 |   | 0 | 0 | 0 |
| EF01048 | M | 1951 | 1980-02 | 1987-09 | 7.6 | Maintenance | Alive | 2022-12 | 1.79 | 0.91 | 1 | F | 0 | 0 | 0 |
| EF01049 | M | 1943 | 1969-03 | 1998-03 | 29.1 | Finishing &amp; shipping | Alive | 2022-12 | 0.76 | 1.33 | 0 |   | 0 | 0 | 0 |
| EF01050 | F | 1932 | 1967-04 | 1994-09 | 27.4 | Stock prep &amp; machine room | Dead | 2012-04 | 0.61 | 1.89 | 1 | N | 0 | 0 | 0 |
| EF01051 | F | 1917 | 1958-04 | 1980-07 | 22.2 | Finishing &amp; shipping | Dead | 2007-09 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01052 | M | 1955 | 1973-07 | 1987-01 | 13.5 | Maintenance | Alive | 2022-12 | 8.36 | 4.05 | 1 | F | 0 | 0 | 0 |
| EF01053 | M | 1934 | 1955-04 | 1996-10 | 41.5 | Stock prep &amp; machine room | Dead | 2012-03 | 0.86 | 2.4 | 0 |   | 0 | 0 | 0 |
| EF01055 | M | 1928 | 1956-04 | 1977-08 | 21.3 | Acid plant / digesters | Dead | 2000-08 | 48.22 | 6.92 | 0 |   | 0 | 0 | 0 |
| EF01056 | M | 1968 | 1988-11 | 1998-03 | 9.3 | Office, lab &amp; stores | Alive | 2022-12 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01058 | M | 1940 | 1960-10 | 1964-09 | 3.9 | Finishing &amp; shipping | Alive | 2022-12 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01059 | M | 1917 | 1950-07 | 1961-11 | 11.3 | Stock prep &amp; machine room | Dead | 1996-05 | 11.92 | 3.87 | 0 |   | 0 | 0 | 0 |
| EF01060 | M | 1938 | 1964-09 | 1998-03 | 33.5 | Acid plant / digesters | Dead | 2019-06 | 14.11 | 1.71 | 1 | N | 0 | 0 | 0 |
| EF01061 | F | 1928 | 1952-01 | 1961-07 | 9.4 | Stock prep &amp; machine room | Dead | 2003-10 | 1.25 | 2.07 | 0 |   | 0 | 0 | 0 |
| EF01062 | M | 1938 | 1976-05 | 1998-03 | 21.9 | Finishing &amp; shipping | Alive | 2022-12 | 0.0 | 0.0 | 1 | N | 0 | 0 | 0 |
| EF01063 | M | 1932 | 1959-10 | 1974-10 | 15.0 | Finishing &amp; shipping | Dead | 2016-08 | 0.0 | 0.0 | 0 |   | 0 | 0 | 0 |
| EF01065 | M | 1930 | 1955-03 | 1967-01 | 11.9 | Stock prep &amp; machine room | Alive | 2022-12 | 0.94 | 2.52 | 0 |   | 0 | 0 | 0 |
| EF01066 | M | 1930 | 1956-02 | 1965-01 | 8.9 | Stock prep &amp; machine room | Alive | 2022-12 | 0.9 | 1.88 | 0 |   | 0 | 0 | 0 |
| EF01067 | F | 1923 | 1949-04 | 1961-09 | 12.4 | Stock prep &amp; machine room | Dead | 2002-05 | 0.96 | 1.94 | 0 |   | 0 | 0 | 0 |
| EF01068 | M | 1961 | 1989-03 | 1998-03 | 9.1 | Maintenance | Alive | 2022-12 | 2.92 | 0.51 | 0 |   | 0 | 0 | 0 |
| EF01069 | M | 1954 | 1974-12 | 1981-05 | 6.5 | Woodyard | Alive | 2022-12 | 0.0 | 0.0 | 1 | C | 0 | 0 | 0 |
| EF01070 | M | 1968 | 1988-07 | 1989-10 | 1.2 | Washing &amp; bleaching | Alive | 2022-12 | 0.38 | 0.0 | 0 |   | 0 | 0 | 0 |

… (3,335 more rows and more columns in the original file)

## mail\_export\_EF\_manuscript.txt

[Open the file](inputs/mail_export_EF_manuscript.txt) · text, 6 KB

```
Exported from shared mailbox efms@kenduskeagoha.com
Folder: Eddy Falls / manuscript
9 messages, oldest first
======================================================================
From: Opal Park <opark@kenduskeagoha.com>
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Cc: Natalie Daniels; Matthew Schmidt
Date: Fri, 12 Jun 2026 16:02
Subject: last day!

Jen,

Handover notes and v4 files are in the project folder. The linkage, the person-time program and the expected deaths are all mine, so if anything looks odd in those you can reach me through Natalie.

I'd like to see the paper through. I start at the university in Orono on the 29th (School of Public Health, biostatistics core). Send me the draft when there is one and I'll read every line of it, and I'm happy to put my name to it once I've seen the final.

Opal

======================================================================
From: Kathryn Henry (Eddy Falls Millworkers Health Trust)
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Date: Wed, 9 Sep 2026 10:47
Subject: Newsletter

Hi Jennifer, the fall newsletter went out to about 1,900 households on Friday. Page one is the study! We wrote "Men who worked around the sulfur gas were twice as likely to die of lung cancer," which is what Opal showed the board in May. People are calling. One lady said her husband always knew.

I'll send you a copy. Joyce says hello.

Kathryn

======================================================================
From: Natalie Daniels <ndaniels@kenduskeagoha.com>
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Cc: Matthew Schmidt; Opal Park
Date: Tue, 22 Sep 2026 07:31
Subject: the paper: my two cents

Jennifer,

You have the pen. Some opinions, since you'll get them anyway. I'll go through the full draft line by line as soon as it exists.

1. Asbestos decides this. Put it in the model, report the top category against the unexposed, and whatever comes out is our answer. If the interval covers 1 then we say there is no SO2 effect once asbestos is accounted for, and we stop there. I don't want us fishing.
2. If it holds up, I'd like the last line to say SO2 causes lung cancer in man. Somebody has to say it.
3. COPD is up too. A reviewer will say that means they all smoked. Deal with it.
4. Please get the mesotheliomas in, with the number, and in the abstract if it fits. Five in a cohort this size is not chance.
5. NHL at 1.59 with a lower limit above 1. The international group had something on that as well. Worth a paragraph of its own?

Natalie

======================================================================
From: Matthew Schmidt <mschmidt@kenduskeagoha.com>
To: Natalie Daniels; Jennifer Petrov <jpetrov@kenduskeagoha.com>
Cc: Opal Park
Date: Wed, 23 Sep 2026 12:15
Subject: RE: the paper: my two cents

I'll write or fix the exposure paragraphs, send them over whenever. My memo has the tables.

On Natalie's 1, you could not run a digester house without lagged pipe. The people who had neither were the woodyard, finishing and the office, and they're a different crowd from the cooks in more ways than that. I don't know what that does to the statistics. Over to you.

Please don't make the pre-1974 numbers sound like measurements.

Matt

======================================================================
From: Evelyn Mejia (counsel, Eddy Falls Millworkers Health Trust)
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Cc: Kathryn Henry
Date: Fri, 25 Sep 2026 15:40
Subject: Eddy Falls article

Dear Dr. Petrov,

Kathryn tells me that you are drafting. Two requests. First, I would prefer that the article not mention members' compensation claims. They are separate from the study and a reader could draw the wrong inference. Second, the 1979-84 clinic questions about smoking were asked by the company's own nurses, and I would ask you to consider whether they belong in the paper at all. Past experience is that smoking is used to blame the worker.

I understand these are comments and that the decision is yours.

Evelyn Mejia

======================================================================
From: Joyce Salazar (Eddy Falls Millworkers Health Trust)
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Date: Mon, 28 Sep 2026 19:22
Subject: Card room

Hi Jennifer, Kathryn asked me to write down what I did for the credits. I was in the card room the summers of 2022 and 2023, 11 weeks and then 9. I worked out the sorting system, pulled and copied the cards, and keyed the dates and departments for a little over half of them. Opal checked my keying against the cards and said I was under one percent wrong. My dad was a cook there from 1951. I haven't seen any results except the May slides and that's fine with me, but I would read something if you wanted me to.

Joyce

======================================================================
From: Helen Sorensen (Vital Records Research Office)
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Date: Thu, 1 Oct 2026 09:05
Subject: RE: VR-2022-118 question about supplements

Jennifer,

Yes, supplementary files count. Section 7 reads on anything that leaves your office, and the 15 business days run from the day I have the complete package, supplement included. We're closed October 12 and November 11.

Helen

======================================================================
From: Opal Park (via Natalie Daniels)
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Date: Fri, 2 Oct 2026 18:30
Subject: Fwd: quick answer on lag

Natalie, please pass this on to Jen: lag 10 was always the main analysis and 0 and 20 are there for sensitivity. Both exposures move together with the lag. The 2 lung deaths Jen asked about in the SO2-exposed, no-asbestos cells are real, I went back to the certificates.

Opal

======================================================================
From: Natalie Daniels <ndaniels@kenduskeagoha.com>
To: Jennifer Petrov <jpetrov@kenduskeagoha.com>
Date: Mon, 5 Oct 2026 08:12
Subject: conflict forms

Jennifer, I've nothing to declare that I can think of. You?

N.
```
