# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DHSS\_Protocol\_v4.0.docx

[Open the file](inputs/DHSS_Protocol_v4.0.docx) · Word document, 42 KB

**Protocol DHR-2023-02, version 4.0, 17 April 2026 (Wave 4, 2026)**

Donor Health & Research Department, River Bluff Community Blood Center, Peoria, Illinois

#### 1. Study summary

| **Item**                       | **Detail**                                                                                                       |
|--------------------------------|------------------------------------------------------------------------------------------------------------------|
| Design                         | Repeated cross-sectional mail and web survey of a stratified probability sample of blood donors, one wave a year |
| Principal investigator         | Omar Hall, MD, Medical Director                                                                                  |
| Study director                 | Beverly Lopez, Director, Donor Health & Research                                                                 |
| Epidemiologist                 | Wei Grant, MPH                                                                                                   |
| Donor data                     | Jordan Hansen, Donor Systems Analyst                                                                             |
| Research compliance            | Charlotte Bailey                                                                                                 |
| Survey desk and returns        | Lisa Ford                                                                                                        |
| IRB                            | Great Rivers Independent Review Board, study 23-0117. Version 4.0 submitted 17 April 2026 as Amendment 3         |
| Wave 4 sampling reference date | 30 April 2026                                                                                                    |
| Wave 4 donation window         | 1 May 2025 through 30 April 2026                                                                                 |
| Wave 4 mail drops              | Drop 1: Monday 8 June 2026. Drop 2: Monday 22 June 2026                                                          |
| Field close                    | 30 September 2026                                                                                                |

#### 2. Background and objectives

Blood donation removes about 200 to 250 mg of iron with each red cell unit, and donors who give often, young donors and premenopausal women are at most risk of iron depletion. Hemoglobin screening at the visit does not detect depleted stores. DHSS measures how our donors feel and function between visits, so the Medical Director can judge whether interval, iron supplement and deferral policies are serving them.

- Primary: estimate the prevalence of fair or poor self-rated health and of 14 or more physically unhealthy days in the past 30 days, overall and in each of six donor strata.

- Secondary: estimate the prevalence of fatigue, pica and restless legs symptoms by stratum, and their association with red cell units given in the window.

- Secondary: estimate the share of donors taking supplemental iron, and the share who recall being advised to.

- Trend: compare each wave with the wave before.

#### 3. Study population

The target population is adults living in the community who made at least one allogeneic blood donation of any kind to River Bluff during the donation window. A donor is eligible if all of the following are true on the reference date:

- made one or more completed allogeneic collections (whole blood, double red cell, platelet or plasma) in the donation window. Directed donations count as allogeneic. Autologous and therapeutic phlebotomy donors are not eligible;

- is 18 years of age or older;

- is not recorded as deceased;

- has no infectious disease marker deferral on file, permanent or temporary (I-series deferral codes). These donors are in the notification and counseling pathway and are not to receive research mail. Donors deferred for any other reason stay in the survey;

- has not opted out of research contact;

- did not refuse the immediately preceding wave (final disposition 2.11). Refusals in earlier waves are already carried on the donor record as a research opt-out;

- has a deliverable mailing address on file. Out-of-state addresses are acceptable.

Donors sampled in an earlier wave may be sampled again. There is no limit on donors per household.

#### 4. Sample design

##### 4.1 Frame

The frame is built from the donor system extract of every donor record with a visit in the donation window, whether or not a collection was made. Extracts are requested after the reference date so that April collections have posted.

##### 4.2 Building the frame

Duplicate records are resolved first. Records that agree on last name, first name, date of birth and sex are one donor. Keep the record with the later last donation date, along with its address; add the 12-month collection counts together; and use the earlier first donation date. An exclusion flag or a refusal on either record applies to the donor.

Ineligible donors are then removed in the order of the list in Section 3, and each is counted once, at the first reason that applies. The counts go in Appendix C.

##### 4.3 Strata

Each donor in the frame is placed in the first stratum whose definition is met, working down the table. Red cell units are whole blood collections plus two for each double red cell collection, in the 12-month window.

| **Stratum** | **Name**                        | **Definition**                                                               |
|-------------|---------------------------------|------------------------------------------------------------------------------|
| 1           | Apheresis                       | 3 or more platelet and plasma collections combined in the window, either sex |
| 2           | New donor                       | First ever donation fell in the window                                       |
| 3           | Repeat female, lower frequency  | Female, 0 to 2 red cell units                                                |
| 4           | Repeat female, higher frequency | Female, 3 or more red cell units                                             |
| 5           | Repeat male, lower frequency    | Male, 0 to 2 red cell units                                                  |
| 6           | Repeat male, higher frequency   | Male, 3 or more red cell units                                               |

##### 4.4 Sample size

The design calls for a margin of error of no more than plus or minus 6 percentage points, at 95% confidence, for a prevalence of 50% within each stratum, with the finite population correction. Required completes are rounded up to a whole donor.

The release (the number mailed) is the required completes divided by the stratum's yield in the preceding wave, rounded up. Yield is usable questionnaires (final dispositions 1.1 and 1.2) as a share of all donors mailed in the stratum. It is not the response rate reported in publications, which removes ineligible cases. Carry the yield unrounded. Where the release would be larger than the stratum, every donor in the stratum is taken and the expected precision is reported as it falls.

##### 4.5 Selection and mail drops

Donors are selected by simple random sampling without replacement, independently within each stratum. The seed, software and version are recorded so that the draw can be reproduced from the same extract. The sample in each stratum is then split at random into two mail drops of equal size, with any odd donor going to Drop 1. Two drops keep returns within what the survey desk can open and log.

##### 4.6 Survey IDs and base weights

Every sampled donor gets a six-digit survey ID beginning with the wave number (Wave 4 runs from 400001). IDs are assigned in random order across the whole sample so that neither stratum nor donor ID can be inferred from them. The base weight is the number of donors in the stratum frame divided by the number released, to four decimal places.

##### 4.7 Records

The sample master holds one row per sampled donor and is the only link between survey ID and donor ID. It is kept on the restricted study drive in the same column layout from wave to wave; the disposition columns stay blank until the survey desk fills them. Appendix C, the sample selection record, is completed for each wave and filed with the IRB before the first drop is mailed.

#### 5. Questionnaire

The questionnaire is four pages, in English and Spanish, with a matching web version. Content is unchanged from Wave 3.

| **Section** | **Content**                                                         | **Items** | **Source**                                    |
|-------------|---------------------------------------------------------------------|-----------|-----------------------------------------------|
| A           | General health and Healthy Days                                     | 4         | CDC HRQOL-4                                   |
| B           | Fatigue in the past 7 days                                          | 4         | In-house, Wave 1                              |
| C           | Pica (ice, clay, starch, other)                                     | 3         | In-house, after published donor studies       |
| D           | Restless legs symptoms                                              | 5         | In-house, after published diagnostic criteria |
| E           | Iron and vitamin supplements                                        | 4         | In-house, Wave 1                              |
| F           | Donation experience and intent to return                            | 5         | In-house, Wave 2                              |
| G           | Age, sex at birth, pregnancy history, race and ethnicity, education | 7         | Standard items                                |

#### 6. Data collection

| **Day** | **Contact**                                                                                       |
|---------|---------------------------------------------------------------------------------------------------|
| 0       | Questionnaire packet: letter, four-page form, web address with survey ID, prepaid return envelope |
| 10      | Reminder postcard, all sampled donors                                                             |
| 24      | Second packet, nonrespondents only                                                                |
| 45      | Email or telephone prompt by the survey desk, nonrespondents only                                 |

Letters and forms are sent in the donor's recorded language. The mail house prints and posts each contact. Disposition is logged by the survey desk against survey ID only, using the codes in Appendix B.

#### 7. Weighting and analysis

Base weights are adjusted for nonresponse within stratum by age group (18 to 29, 30 to 49, 50 and over), then scaled to frame totals. Prevalences are reported with 95% confidence intervals by Taylor series linearization, with the stratum as the design stratum and the finite population correction applied. Estimates with fewer than 30 respondents or a relative standard error above 30% are suppressed. Associations with red cell units are estimated with survey-weighted logistic regression, adjusted for age and sex. Wave-to-wave change is tested on the difference of weighted prevalences; overlap between waves is treated as negligible.

HRQOL-4 is scored by the CDC rules: "none" is zero days, "don't know" and refused are missing, and physically and mentally unhealthy days are summed to a maximum of 30.

#### 8. Confidentiality

Participation is voluntary, and return of the questionnaire is taken as consent under a waiver of documentation. Outside vendors receive only what is needed to address and post the packet: survey ID, name, mailing address, language and drop. Donor ID, date of birth, sex, stratum, donation history, hemoglobin and deferral data do not leave River Bluff. The sample master is destroyed three years after the wave closes.

#### Appendix A. Version history

| **Version** | **Date**      | **Change**                                                    |
|-------------|---------------|---------------------------------------------------------------|
| 1.0         | 6 March 2023  | Original protocol                                             |
| 2.0         | 11 March 2024 | Section F added to questionnaire                              |
| 3.0         | 24 March 2025 | Two mail drops in place of one                                |
| 4.0         | 17 April 2026 | Wave 4 dates; W. Grant replaces T. Morrison as epidemiologist |

#### Appendix B. Final disposition codes

| **Code** | **Meaning**                                       |
|----------|---------------------------------------------------|
| 1.1      | Complete                                          |
| 1.2      | Partial, usable (Section A answered)              |
| 2.11     | Refused, by any route                             |
| 2.31     | Deceased                                          |
| 3.19     | Nothing returned                                  |
| 3.31     | Returned undeliverable                            |
| 4.1      | Not eligible (not the named donor, never donated) |

#### Appendix C. Sample selection record

Completed for each wave and filed separately.

## DHSS\_W3\_AppendixC\_Sample\_Selection\_Record.docx

[Open the file](inputs/DHSS_W3_AppendixC_Sample_Selection_Record.docx) · Word document, 40 KB

**Donor Health Status Survey, Wave 3 (2025)**

| **Item**                                    | **Detail**                              |
|---------------------------------------------|-----------------------------------------|
| Protocol version                            | 3.0, 24 March 2025                      |
| Reference date                              | 30 April 2025                           |
| Donation window                             | 1 May 2024 through 30 April 2025        |
| Donor system extract                        | DR-3902, run 7 May 2025                 |
| Preceding wave used for yields and refusals | Wave 2 (2024), closed 30 September 2024 |
| Prepared by                                 | Terrence Morrison, MS, Epidemiologist   |

#### C.1 Frame construction

| **Step**                                                                         | **Removed** | **Remaining** |
|----------------------------------------------------------------------------------|-------------|---------------|
| Donor records in extract                                                         |             | 11,082        |
| Duplicate records resolved                                                       | 31          | 11,051        |
| No completed allogeneic collection in window, or autologous or therapeutic donor | 752         | 10,299        |
| Under 18 on reference date                                                       | 701         | 9,598         |
| Deceased                                                                         | 21          | 9,577         |
| Infectious disease marker deferral                                               | 44          | 9,533         |
| Research opt-out                                                                 | 198         | 9,335         |
| Refused Wave 2                                                                   | 87          | 9,248         |
| No deliverable address                                                           | 213         | 9,035         |
| **Sampling frame**                                                               |             | **9,035**     |

#### C.2 Strata, sample size and release

| **Stratum** | **Name**                        | **Frame** | **Completes required** | **Wave 2 yield** | **Release** | **Base weight** |
|-------------|---------------------------------|-----------|------------------------|------------------|-------------|-----------------|
| 1           | Apheresis                       | 367       | 155                    | 49.2%            | 316         | 1.1614          |
| 2           | New donor                       | 2,391     | 241                    | 21.4%            | 1,127       | 2.1216          |
| 3           | Repeat female, lower frequency  | 2,266     | 239                    | 34.7%            | 689         | 3.2888          |
| 4           | Repeat female, higher frequency | 671       | 192                    | 45.1%            | 426         | 1.5751          |
| 5           | Repeat male, lower frequency    | 1,938     | 235                    | 30.2%            | 779         | 2.4878          |
| 6           | Repeat male, higher frequency   | 1,402     | 225                    | 42.3%            | 532         | 2.6353          |
|             | **Total**                       | **9,035** | **1,287**              |                  | **3,869**   |                 |

Completes required are for plus or minus 6 points at 95% confidence, prevalence 50%, with the finite population correction. No stratum needed to be taken in full.

#### C.3 Selection

Simple random sample without replacement within stratum, then a random split into two drops. Drawn in SAS 9.4 (TS1M8), PROC SURVEYSELECT, method SRS, seed 20250430, on 14 May 2025. Frame sorted by stratum and donor ID before the draw. Survey IDs 300001 to 303869 assigned in random order.

**Pieces by drop and language**

| **Drop**              | **English** | **Spanish** | **Total** |
|-----------------------|-------------|-------------|-----------|
| Drop 1 (9 June 2025)  | 1,898       | 38          | 1,936     |
| Drop 2 (23 June 2025) | 1,900       | 33          | 1,933     |
| **Total**             | **3,798**   | **71**      | **3,869** |

#### C.4 Sample compared with frame

| **Stratum** | **Mean age, frame** | **Mean age, sample** | **% female, frame** | **% female, sample** | **% Peoria Co., frame** | **% Peoria Co., sample** | **% mobile, frame** | **% mobile, sample** |
|-------------|---------------------|----------------------|---------------------|----------------------|-------------------------|--------------------------|---------------------|----------------------|
| 1           | 54.6                | 54.4                 | 34.9                | 35.1                 | 48.2                    | 48.1                     | 0.0                 | 0.0                  |
| 2           | 39.7                | 40.2                 | 55.3                | 54.5                 | 49.6                    | 49.5                     | 52.2                | 52.4                 |
| 3           | 46.9                | 46.5                 | 100.0               | 100.0                | 48.6                    | 49.5                     | 46.6                | 47.8                 |
| 4           | 52.8                | 53.2                 | 100.0               | 100.0                | 47.2                    | 48.8                     | 30.6                | 33.3                 |
| 5           | 48.0                | 48.2                 | 0.0                 | 0.0                  | 47.5                    | 46.9                     | 45.8                | 45.1                 |
| 6           | 53.2                | 52.2                 | 0.0                 | 0.0                  | 49.7                    | 52.3                     | 29.0                | 26.9                 |

Age is in completed years on the reference date. Mobile means the most recent visit was at a mobile drive. Differences are within what chance would give; the draw was accepted.

#### C.5 Expected precision

| **Stratum** | **Name**                        | **Expected completes** | **Margin of error, points** |
|-------------|---------------------------------|------------------------|-----------------------------|
| 1           | Apheresis                       | 155                    | ± 6.0                       |
| 2           | New donor                       | 241                    | ± 6.0                       |
| 3           | Repeat female, lower frequency  | 239                    | ± 6.0                       |
| 4           | Repeat female, higher frequency | 192                    | ± 6.0                       |
| 5           | Repeat male, lower frequency    | 235                    | ± 6.0                       |
| 6           | Repeat male, higher frequency   | 225                    | ± 6.0                       |
|             | **All donors**                  | **1,288**              | **± 2.9**                   |

Expected completes are release times yield. The all-donor margin allows for unequal weighting across strata (Kish design effect 1.15, effective sample size 1,117), without the finite population correction.

#### C.6 Notes and deviations

None. The release of 3,869 fits the mail house order (up to 4,000 pieces).

#### C.7 Sign-off

| **Role**          | **Name**              | **Date**    |
|-------------------|-----------------------|-------------|
| Prepared by       | Terrence Morrison, MS | 21 May 2025 |
| Reviewed by       | Omar Hall, MD         | 21 May 2025 |
| Filed with IRB by | Charlotte Bailey      | 22 May 2025 |

## DHSS\_W3\_sample\_master.xlsx

[Open the file](inputs/DHSS_W3_sample_master.xlsx) · Excel workbook, 216 KB

**Sheet: SAMPLE\_MASTER**

| SURVEY\_ID | DONOR\_ID | STRATUM | DROP | BASE\_WT | SEX | AGE\_REF | COUNTY | SITE\_TYPE | LANG | FINAL\_DISP | DISP\_DT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 300001 | D8860519 | 3 | 1 | 3.2888 | F | 28 | PEORIA | M | EN | 3.19 | 2025-09-30 |
| 300002 | D3436741 | 3 | 2 | 3.2888 | F | 36 | PEORIA | M | EN | 3.19 | 2025-09-30 |
| 300003 | D3062944 | 3 | 2 | 3.2888 | F | 30 | PEORIA | M | EN | 3.31 | 2025-07-16 |
| 300004 | D6628331 | 5 | 1 | 2.4878 | M | 35 | SANGAMON | M | EN | 1.1 | 2025-07-03 |
| 300005 | D5355346 | 5 | 1 | 2.4878 | M | 48 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300006 | D1187768 | 3 | 1 | 3.2888 | F | 44 | PEORIA | F | EN | 3.31 | 2025-07-04 |
| 300007 | D7959895 | 3 | 1 | 3.2888 | F | 71 | PEORIA | F | EN | 1.2 | 2025-07-10 |
| 300008 | D7630783 | 4 | 2 | 1.5751 | F | 57 | TAZEWELL | F | EN | 1.1 | 2025-07-26 |
| 300009 | D6807613 | 2 | 1 | 2.1216 | F | 41 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300010 | D3764699 | 5 | 2 | 2.4878 | M | 36 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300011 | D9321437 | 2 | 2 | 2.1216 | M | 52 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300012 | D9096439 | 5 | 1 | 2.4878 | M | 39 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300013 | D1726010 | 3 | 2 | 3.2888 | F | 31 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300014 | D8429628 | 5 | 1 | 2.4878 | M | 46 | PEORIA | M | EN | 3.19 | 2025-09-30 |
| 300015 | D6575184 | 5 | 1 | 2.4878 | M | 46 | WOODFORD | F | EN | 1.1 | 2025-06-19 |
| 300016 | D3369042 | 2 | 2 | 2.1216 | M | 66 | KNOX | M | EN | 3.19 | 2025-09-30 |
| 300017 | D1219219 | 2 | 2 | 2.1216 | F | 23 | TAZEWELL | M | EN | 3.19 | 2025-09-30 |
| 300018 | D5192716 | 1 | 2 | 1.1614 | M | 57 | KNOX | F | EN | 1.1 | 2025-07-22 |
| 300019 | D2457176 | 2 | 2 | 2.1216 | F | 46 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300020 | D7433921 | 2 | 1 | 2.1216 | F | 42 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300021 | D5147224 | 5 | 1 | 2.4878 | M | 73 | PEORIA | M | EN | 1.1 | 2025-06-27 |
| 300022 | D9060915 | 3 | 2 | 3.2888 | F | 24 | TAZEWELL | M | EN | 3.19 | 2025-09-30 |
| 300023 | D5326155 | 5 | 2 | 2.4878 | M | 35 | TAZEWELL | F | EN | 1.1 | 2025-07-15 |
| 300024 | D1638127 | 6 | 2 | 2.6353 | M | 70 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300025 | D4557219 | 1 | 1 | 1.1614 | F | 50 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300026 | D7815973 | 2 | 1 | 2.1216 | F | 63 | PEORIA | F | EN | 1.1 | 2025-06-17 |
| 300027 | D8703046 | 6 | 1 | 2.6353 | M | 54 | FULTON | F | EN | 1.1 | 2025-07-04 |
| 300028 | D7414463 | 4 | 2 | 1.5751 | F | 26 | FULTON | F | EN | 3.19 | 2025-09-30 |
| 300029 | D8941236 | 3 | 2 | 3.2888 | F | 40 | PEORIA | M | EN | 3.19 | 2025-09-30 |
| 300030 | D7935858 | 6 | 1 | 2.6353 | M | 39 | MARSHALL | F | EN | 1.1 | 2025-07-03 |
| 300031 | D6315644 | 3 | 1 | 3.2888 | F | 76 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300032 | D4243763 | 2 | 2 | 2.1216 | F | 35 | PEORIA | M | EN | 3.19 | 2025-09-30 |
| 300033 | D1589843 | 5 | 1 | 2.4878 | M | 69 | PEORIA | M | EN | 1.1 | 2025-08-25 |
| 300034 | D2838611 | 2 | 1 | 2.1216 | F | 24 | TAZEWELL | M | EN | 3.19 | 2025-09-30 |
| 300035 | D8143812 | 2 | 2 | 2.1216 | F | 47 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300036 | D2953522 | 4 | 1 | 1.5751 | F | 82 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300037 | D1482647 | 2 | 1 | 2.1216 | M | 48 | TAZEWELL | M | ES | 3.19 | 2025-09-30 |
| 300038 | D3343557 | 5 | 1 | 2.4878 | M | 55 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300039 | D8810327 | 2 | 1 | 2.1216 | M | 21 | TAZEWELL | M | EN | 3.19 | 2025-09-30 |
| 300040 | D6170312 | 5 | 1 | 2.4878 | M | 44 | KNOX | F | EN | 3.19 | 2025-09-30 |
| 300041 | D1340778 | 3 | 2 | 3.2888 | F | 69 | PEORIA | M | EN | 3.19 | 2025-09-30 |
| 300042 | D2548922 | 5 | 1 | 2.4878 | M | 37 | TAZEWELL | F | EN | 2.11 | 2025-06-19 |
| 300043 | D1497168 | 5 | 1 | 2.4878 | M | 53 | PEORIA | M | EN | 1.1 | 2025-07-19 |
| 300044 | D7155899 | 1 | 1 | 1.1614 | M | 59 | WOODFORD | F | EN | 3.19 | 2025-09-30 |
| 300045 | D7534187 | 3 | 1 | 3.2888 | F | 31 | KNOX | F | EN | 3.19 | 2025-09-30 |
| 300046 | D9153980 | 3 | 2 | 3.2888 | F | 63 | KNOX | M | EN | 1.1 | 2025-07-09 |
| 300047 | D7842665 | 5 | 2 | 2.4878 | M | 30 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300048 | D7210404 | 2 | 2 | 2.1216 | F | 18 | MARSHALL | F | EN | 3.19 | 2025-09-30 |
| 300049 | D9263629 | 2 | 2 | 2.1216 | F | 58 | TAZEWELL | M | EN | 3.19 | 2025-09-30 |
| 300050 | D6890526 | 4 | 1 | 1.5751 | F | 55 | TAZEWELL | M | EN | 1.1 | 2025-06-26 |
| 300051 | D8095031 | 5 | 1 | 2.4878 | M | 40 | PEORIA | M | ES | 1.1 | 2025-06-24 |
| 300052 | D3276966 | 4 | 2 | 1.5751 | F | 69 | TAZEWELL | F | EN | 3.19 | 2025-09-30 |
| 300053 | D1547693 | 2 | 1 | 2.1216 | F | 23 | KNOX | M | EN | 3.31 | 2025-06-21 |
| 300054 | D3457888 | 3 | 2 | 3.2888 | F | 22 | TAZEWELL | F | EN | 1.1 | 2025-08-05 |
| 300055 | D1574427 | 2 | 1 | 2.1216 | M | 20 | PEORIA | F | EN | 3.19 | 2025-09-30 |
| 300056 | D4171827 | 1 | 1 | 1.1614 | M | 45 | MARSHALL | F | EN | 3.19 | 2025-09-30 |
| 300057 | D9233689 | 2 | 2 | 2.1216 | M | 61 | PEORIA | M | EN | 3.31 | 2025-07-22 |
| 300058 | D4995694 | 4 | 1 | 1.5751 | F | 53 | PEORIA | M | EN | 1.1 | 2025-07-04 |
| 300059 | D8845931 | 2 | 2 | 2.1216 | M | 83 | PEORIA | F | EN | 3.19 | 2025-09-30 |

… (3,810 more rows in the original file)

**Sheet: COLUMNS**

| Column | Description |
|---|---|
| SURVEY\_ID | Six digits, first digit is the wave |
| DONOR\_ID | Donor system ID as of the wave extract |
| STRATUM | 1 to 6, protocol Section 4.3 |
| DROP | Mail drop, 1 or 2 |
| BASE\_WT | Stratum frame count / stratum release |
| SEX | F, M |
| AGE\_REF | Completed years on the reference date |
| COUNTY | County of mailing address |
| SITE\_TYPE | F fixed site, M mobile drive (most recent visit) |
| LANG | EN, ES |
| FINAL\_DISP | Final disposition, protocol Appendix B. Filled by the survey desk |
| DISP\_DT | Date of final disposition. Filled by the survey desk |

## DR-4471\_field\_list\_and\_codes.xlsx

[Open the file](inputs/DR-4471_field_list_and_codes.xlsx) · Excel workbook, 8 KB

**Sheet: Fields**

| Field | Type | Description |
|---|---|---|
| DONOR\_ID | char 8 | Donor system ID. One row per ID |
| PRIOR\_ID | char 8 | Retired ID when two records were merged in the system; the surviving ID is in DONOR\_ID. Wave 3 went out before this year's merges, so a few Wave 3 donors will match only on this field |
| LAST\_NAME | char |   |
| FIRST\_NAME | char |   |
| MI | char 1 | Often blank |
| DOB | date | YYYY-MM-DD, all dates |
| SEX | char 1 | F, M, as recorded for hemoglobin and volume limits |
| DONOR\_TYPE | char 2 | See Codes |
| STATUS | char 1 | See Codes. As of run date |
| DEFER\_CD | char 3 | Most recent deferral in effect. Blank if none. See Codes |
| DEFER\_DT | date | Date that deferral was entered |
| FIRST\_DON\_DT | date | First completed collection ever at River Bluff. Blank if never collected |
| LAST\_DON\_DT | date | Most recent completed collection. Blank if never collected |
| LAST\_VISIT\_DT | date | Most recent visit, collected or not |
| WB\_12M | int | Whole blood collections completed 2025-05-01 to 2026-04-30 |
| DRC\_12M | int | Double red cell collections completed, same window |
| PLT\_12M | int | Platelet apheresis collections completed, same window |
| PLS\_12M | int | Plasma apheresis collections completed, same window |
| LAST\_HGB | num | Hemoglobin at last visit, g/dL |
| SITE\_CD | char 3 | Site of last visit. See Codes |
| SITE\_TYPE | char 1 | F fixed, M mobile |
| ADDR1 | char | Street or PO box |
| ADDR2 | char | Apartment or unit |
| CITY | char |   |
| ST | char 2 |   |
| ZIP | char | ZIP or ZIP+4, as entered |
| COUNTY | char | From address; kept from the last good address if the address is blank |
| ADDR\_STAT | char 1 | See Codes. NCOA pass run 2026-05-04 |
| LANG | char 1 | E English, S Spanish |
| RES\_OPTOUT | char 1 | Y = no research contact. Blank otherwise |

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| DONOR\_TYPE | AL | Allogeneic |
| DONOR\_TYPE | DD | Directed (allogeneic, named recipient) |
| DONOR\_TYPE | AU | Autologous |
| DONOR\_TYPE | TH | Therapeutic phlebotomy; counts in WB\_12M, units not for transfusion |
| STATUS | A | Active |
| STATUS | T | Temporarily deferred |
| STATUS | P | Permanently deferred |
| STATUS | X | Deceased |
| DEFER\_CD | H01 | Low hemoglobin |
| DEFER\_CD | T01 | Travel, malaria risk area |
| DEFER\_CD | M01 | Medication, temporary |
| DEFER\_CD | M02 | Medication, permanent |
| DEFER\_CD | C01 | Cardiac or pulmonary condition |
| DEFER\_CD | V01 | Severe donation reaction |
| DEFER\_CD | I01 | Infectious marker: hepatitis B |
| DEFER\_CD | I02 | Infectious marker: hepatitis C |
| DEFER\_CD | I03 | Infectious marker: HIV |
| DEFER\_CD | I04 | Infectious marker: HTLV |
| DEFER\_CD | I05 | Infectious marker: syphilis |
| DEFER\_CD | I06 | Infectious marker: T. cruzi |
| DEFER\_CD | I07 | Infectious marker: Babesia |
| SITE\_CD | PEO | Peoria main center |
| SITE\_CD | PEK | Pekin |
| SITE\_CD | EPE | East Peoria |
| SITE\_CD | GAL | Galesburg |
| SITE\_CD | MB1 to MB4 | Mobile units 1 to 4 |
| ADDR\_STAT | V | Verified |
| ADDR\_STAT | C | Corrected from NCOA; new address shown |
| ADDR\_STAT | U | Undeliverable, no forwarding address |
| ADDR\_STAT | N | No address on file |

**Sheet: Run info**

| Item | Value |
|---|---|
| Request | DR-4471 |
| Requested by | Beverly Lopez, Donor Health &amp; Research |
| Run by | Jordan Hansen |
| Run date | 2026-05-08 |
| Selection | All donor records with LAST\_VISIT\_DT 2025-05-01 to 2026-04-30, any outcome |
| Rows | 11581 |
| File | donor\_extract\_DR-4471\_20260508.csv, comma separated, UTF-8, header row |

## GalenaRoad\_Mail\_File\_Spec\_Job\_26-0583.pdf

[Open the file](inputs/GalenaRoad_Mail_File_Spec_Job_26-0583.pdf) · PDF, 4 KB

```
GALENA ROAD PRINT & MAIL
N. Galena Road, Peoria Heights, IL
309-555-0148
Job 26-0583  |  River Bluff Community Blood Center  |  Mail file specification
Page 1
Mail file specification
Job
26-0583
Customer
River Bluff Community Blood Center, Donor Health & Research
Piece
9 x 12 survey packet, personalized letter and form, English or Spanish
Quantity
Up to 4,400 packets across two drops
Account rep
Maria Miller
Issued
May 6, 2026
Schedule
Step
Date
Mail file due, both drops in one file
Friday, May 22, 2026, 5:00 pm
Letter and form proofs to customer
Friday, May 29, 2026
Drop 1 enters mail
Monday, June 8, 2026
Drop 2 enters mail
Monday, June 22, 2026
File format
•
One CSV file, comma separated, UTF-8, with the header row exactly as below. Put quotes around any value that
contains a comma.
•
File name: RBCBC_DHSS_W4_MAIL_YYYYMMDD.csv, using the date you send it.
•
One row per packet. No blank rows and no total row.
•
Sort by DROP, then ZIP5, then SURVEY_ID.
•
Upper case throughout. No fields other than those listed; we reject files with extra columns.
Layout
#
Column
Max length
Required
Content
1
SURVEY_ID
6
Yes
Customer ID. Prints on the form, letter and web login. Must be unique in the
file
2
NAME
40
Yes
First name, middle initial if you have it, last name, with single spaces. No titles
3
ADDR1
40
Yes
Street address or PO box
4
ADDR2
20
No
Apartment or unit. Leave empty if none
5
CITY
28
Yes
6
ST
2
Yes
USPS abbreviation
7
ZIP5
5
Yes
Five digits only. We add the +4 and barcode in presort
8
LANG
2
Yes
EN or ES. Selects the letter and form
9
DROP
1
Yes
1 or 2
Sending and checking
Upload to the job folder on our secure transfer site. Do not email name and address files. Within one business day we will
confirm the count of records by DROP and LANG; please check our counts against yours before you approve proofs.
Records that fail address validation are reported back and are not mailed until you clear them.
Data handling
The file is used for this job only and is deleted 30 days after the last contact mails. Reminder and second packets run
from lists of SURVEY_ID that you send later.
```

## donor\_extract\_DR-4471\_20260508.csv

[Open the file](inputs/donor_extract_DR-4471_20260508.csv) · CSV table, 1.6 MB

| DONOR\_ID | PRIOR\_ID | LAST\_NAME | FIRST\_NAME | MI | DOB | SEX | DONOR\_TYPE | STATUS | DEFER\_CD | DEFER\_DT | FIRST\_DON\_DT | LAST\_DON\_DT | LAST\_VISIT\_DT | WB\_12M | DRC\_12M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D1000930 |   | KING | STEPHEN |   | 1975-01-28 | M | AL | A |   |   | 2022-10-24 | 2026-03-26 | 2026-03-26 | 5 | 0 |
| D1001396 |   | RIVERA | ERIN | E | 1986-11-15 | F | AL | T | T01 | 2026-04-30 | 2013-12-03 | 2026-04-26 | 2026-04-26 | 1 | 2 |
| D1001628 |   | MITCHELL | THOMAS | M | 1948-08-13 | M | AL | T | V01 | 2026-04-30 | 2020-03-15 | 2026-04-28 | 2026-04-28 | 2 | 0 |
| D1001993 |   | RAMIREZ | TIMOTHY | T | 1982-02-21 | M | AL | A |   |   | 2026-02-20 | 2026-02-20 | 2026-02-20 | 1 | 0 |
| D1004555 |   | HARPER | SYDNEY | C | 2009-05-29 | F | AL | A |   |   | 2025-10-25 | 2025-10-25 | 2025-10-25 | 1 | 0 |
| D1004720 |   | JONES | HANNAH |   | 2009-05-27 | F | AL | A |   |   | 2025-05-28 | 2025-05-28 | 2025-05-28 | 1 | 0 |
| D1004973 |   | JAMES | DANIELA | R | 2003-07-24 | F | AL | T | M01 | 2025-06-18 |   |   | 2025-06-18 | 0 | 0 |
| D1005839 |   | ORTEGA | OLIVIA | C | 2008-06-11 | F | AL | A |   |   | 2024-12-21 | 2025-08-29 | 2025-08-29 | 2 | 0 |
| D1005840 |   | NELSON | DAWN | N | 1987-09-21 | F | AL | A |   |   | 2020-06-09 | 2026-02-18 | 2026-02-18 | 1 | 0 |
| D1006671 |   | HOWARD | HEATHER | N | 1972-05-01 | F | AL | A |   |   | 2026-04-18 | 2026-04-18 | 2026-04-18 | 1 | 0 |
| D1007313 |   | FRIEDRICH | ANDREA | H | 1996-01-11 | F | AL | A |   |   | 2025-10-04 | 2025-10-04 | 2025-10-04 | 1 | 0 |
| D1008114 |   | CUNNINGHAM | TRISTAN |   | 1995-11-14 | M | AL | A |   |   | 2023-10-05 | 2025-10-24 | 2025-10-24 | 2 | 0 |
| D1009126 |   | GETZ | EMILY | F | 2006-01-12 | F | AL | A |   |   | 2025-08-22 | 2025-08-22 | 2025-08-22 | 1 | 0 |
| D1009198 |   | WATSON | LOGAN | K | 2002-07-31 | M | AL | A |   |   | 2026-02-24 | 2026-02-24 | 2026-02-24 | 1 | 0 |
| D1010003 |   | HAMPTON | DOUGLAS | L | 1964-11-29 | M | AL | A |   |   | 2015-03-21 | 2025-07-02 | 2025-07-02 | 1 | 0 |
| D1011186 |   | PEREZ | MIGUEL | M | 2009-04-28 | M | AL | A |   |   | 2025-08-17 | 2025-08-17 | 2025-08-17 | 1 | 0 |
| D1012160 |   | HODEL | ANGELA |   | 1978-11-08 | F | AL | A |   |   | 2018-03-01 | 2026-04-02 | 2026-04-02 | 1 | 0 |
| D1012179 |   | FRANKLIN | NATHAN | M | 1989-09-08 | M | AL | A |   |   | 2015-04-07 | 2026-03-21 | 2026-03-21 | 4 | 1 |
| D1013089 |   | MITCHELL | GAIL | M | 1943-05-15 | F | AL | A |   |   | 2024-08-31 | 2025-05-15 | 2025-05-15 | 1 | 0 |
| D1013643 |   | WEAVER | DALE |   | 1970-02-07 | M | AL | A |   |   | 2017-07-26 | 2026-01-31 | 2026-01-31 | 2 | 0 |
| D1013770 |   | DAVIS | PATRICIA |   | 1956-06-07 | F | AL | A |   |   | 2024-12-13 | 2026-02-07 | 2026-02-07 | 2 | 0 |
| D1014568 |   | FOSTER | BARBARA | K | 1953-11-06 | F | AL | A |   |   | 2011-11-26 | 2026-02-01 | 2026-02-01 | 1 | 0 |
| D1016901 |   | GIBSON | MARY | C | 1956-10-12 | F | AL | A |   |   | 2025-04-25 | 2025-07-04 | 2025-07-04 | 2 | 0 |
| D1016940 |   | MYERS | ELIJAH |   | 2007-06-04 | M | AL | A |   |   | 2025-05-18 | 2025-05-18 | 2025-05-18 | 1 | 0 |
| D1017205 |   | ANDERSON | CARTER |   | 1998-10-11 | M | AL | A |   |   | 2018-05-29 | 2026-03-03 | 2026-03-03 | 1 | 0 |
| D1017291 |   | SCHNEIDER | CRAIG |   | 1980-07-09 | M | AL | T | H01 | 2025-11-26 | 1999-09-26 | 2001-10-12 | 2025-11-26 | 0 | 0 |
| D1018501 |   | HAMILTON | SYDNEY | G | 2008-04-12 | F | AL | A |   |   | 2024-04-12 | 2026-01-31 | 2026-01-31 | 1 | 0 |
| D1018795 |   | BOWMAN | VICKI | P | 1950-05-20 | F | AL | A |   |   | 2022-05-14 | 2025-10-22 | 2025-10-22 | 1 | 0 |
| D1019217 |   | WALKER | ANDREA | L | 2008-04-12 | F | AL | A |   |   | 2024-04-16 | 2025-07-16 | 2025-07-16 | 2 | 0 |
| D1019265 |   | DAVIS | JUDITH | B | 1968-10-26 | F | AL | A |   |   | 1993-08-14 | 2025-06-01 | 2025-06-01 | 1 | 0 |
| D1019551 |   | HARRIS | ELIJAH | M | 2007-02-10 | M | AL | A |   |   | 2025-06-23 | 2026-03-16 | 2026-03-16 | 2 | 0 |
| D1020262 |   | WOODS | CRAIG | N | 1970-05-19 | M | AL | A |   |   | 2024-12-19 | 2025-12-21 | 2025-12-21 | 1 | 0 |
| D1020470 |   | WILLIAMS | MARIA |   | 1976-05-02 | F | AL | A |   |   | 2018-06-18 | 2026-01-21 | 2026-01-21 | 1 | 0 |
| D1020971 |   | DIXON | BRETT | S | 1978-06-05 | M | AL | A |   |   | 2024-12-06 | 2025-08-16 | 2025-08-16 | 2 | 0 |
| D1021153 |   | PRICE | DEREK | S | 1982-10-29 | M | AL | A |   |   | 2026-02-22 | 2026-04-20 | 2026-04-20 | 2 | 0 |
| D1021665 |   | MORRIS | ANTHONY |   | 1988-02-19 | M | AL | A |   |   | 2006-01-29 | 2026-04-06 | 2026-04-06 | 2 | 0 |
| D1021827 |   | GERBER | ERIC |   | 1973-05-06 | M | AL | A |   |   | 1992-09-15 | 2026-04-07 | 2026-04-07 | 3 | 0 |
| D1022067 |   | ROBERTS | HALEY | C | 2008-02-09 | F | AL | A |   |   | 2026-03-05 | 2026-03-05 | 2026-03-05 | 1 | 0 |
| D1023255 |   | TIMMERMANN | JOHN |   | 1950-04-29 | M | AL | A |   |   | 2025-03-27 | 2025-06-18 | 2025-06-18 | 1 | 0 |
| D1024611 |   | TIMMERMANN | GAVIN | W | 2004-04-01 | M | AL | T | M01 | 2025-06-09 |   |   | 2025-06-09 | 0 | 0 |
| D1025017 |   | RIVERA | TIMOTHY | H | 1978-07-15 | M | AL | A |   |   | 2000-06-11 | 2025-12-03 | 2025-12-03 | 1 | 0 |
| D1025046 |   | BURNS | BRIANNA | A | 2003-02-24 | F | AL | A |   |   | 2025-01-20 | 2025-08-27 | 2025-08-27 | 2 | 0 |
| D1025591 |   | SANDERS | TERRY | K | 1967-02-02 | M | AL | A |   |   | 2022-03-15 | 2026-04-19 | 2026-04-19 | 3 | 2 |
| D1026834 |   | JONES | DYLAN | E | 2007-06-27 | M | AL | A |   |   | 2025-06-28 | 2025-06-28 | 2025-06-28 | 1 | 0 |
| D1027450 |   | PERRY | CAROL | C | 1964-05-01 | F | AL | A |   |   | 2025-11-02 | 2025-11-02 | 2025-11-02 | 1 | 0 |
| D1029741 |   | HADDAD | MARGARET | L | 1938-04-30 | F | AL | A |   |   | 1996-05-23 | 2026-04-21 | 2026-04-21 | 1 | 0 |
| D1030154 |   | FISHER | CHRISTOPHER | A | 1980-06-18 | M | AL | A |   |   | 2015-09-28 | 2025-06-28 | 2025-06-28 | 1 | 0 |
| D1031091 |   | HAMPTON | SUSAN |   | 1958-04-29 | F | AL | A |   |   | 1994-07-23 | 2026-03-10 | 2026-03-10 | 3 | 1 |
| D1031543 |   | TRAN | CONNIE | D | 1967-04-13 | F | AL | A |   |   | 2002-09-12 | 2026-03-21 | 2026-03-21 | 1 | 0 |
| D1031656 |   | ALLEN | DANIELA |   | 1995-08-11 | F | AL | T | H01 | 2025-09-05 | 2020-01-29 | 2025-04-21 | 2025-09-05 | 0 | 0 |
| D1031943 |   | PRICE | SAMANTHA | A | 2008-04-02 | F | AL | A |   |   | 2025-11-27 | 2026-04-11 | 2026-04-11 | 2 | 0 |
| D1032523 |   | FITZGERALD | JESSICA | M | 2009-04-03 | F | AL | A |   |   | 2025-04-16 | 2025-11-30 | 2025-11-30 | 2 | 0 |
| D1032918 |   | CLARK | MELISSA | N | 1977-02-12 | F | AL | P | I02 | 2026-04-08 | 1998-11-17 | 2026-03-20 | 2026-03-20 | 1 | 0 |
| D1034280 |   | THOMAS | EMILY | E | 2007-10-24 | F | AL | A |   |   | 2026-03-10 | 2026-03-10 | 2026-03-10 | 1 | 0 |
| D1034334 |   | EVANS | RANDALL | F | 1949-07-08 | M | AL | A |   |   | 2018-10-13 | 2025-10-11 | 2025-10-11 | 1 | 0 |
| D1034672 |   | ARNOLD | CARLOS |   | 1980-02-07 | M | AL | A |   |   | 2001-07-03 | 2026-04-10 | 2026-04-10 | 2 | 2 |
| D1035208 |   | EDWARDS | ROSA | W | 1992-07-03 | F | AL | A |   |   | 2012-12-16 | 2026-04-20 | 2026-04-20 | 2 | 0 |
| D1035305 |   | ALEXANDER | STEPHANIE |   | 1977-05-30 | F | AL | A |   |   | 2021-03-04 | 2026-02-18 | 2026-02-18 | 4 | 0 |
| D1035382 |   | JACKSON | VERONICA | E | 1992-12-25 | F | AL | A |   |   | 2011-02-24 | 2025-09-19 | 2025-09-19 | 0 | 1 |

… (11,522 more rows and more columns in the original file)
