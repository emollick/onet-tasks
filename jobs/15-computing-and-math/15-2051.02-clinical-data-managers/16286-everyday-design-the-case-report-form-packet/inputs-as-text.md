# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DM-STD-004\_CRF\_Design\_Conventions\_rev3.docx

[Open the file](inputs/DM-STD-004_CRF_Design_Conventions_rev3.docx) · Word document, 40 KB

| **Document**     | **Owner**       | **Approved by**      | **Replaces**       |
|------------------|-----------------|----------------------|--------------------|
| DM-STD-004 rev 3 | Data Management | M. Webb, 24-FEB-2026 | Rev 2, 15-JAN-2024 |

#### 1. Where this applies

All paper case report forms (CRFs) and the forms that travel with them, for studies starting after the effective date. The study protocol decides what is collected. This standard decides how it looks on the page.

#### 2. Page layout

- US Letter. Portrait for visit forms. Logs may be landscape.

- Left margin at least 0.75 inch for three-hole punching (top margin on landscape pages). Other margins at least 0.5 inch.

- Black on white. Light gray shading is allowed for section bars and for areas that the site does not fill in.

- Arial or similar. Nothing under 8 point, and questions at 9 point or larger.

- Keep a question and its answers on the same page. Do not split a table row across pages.

#### 3. Header and footer

The full header and footer print on every page of every form, including page 2 onward.

[TABLE]

- Form numbers are the last four digits of the protocol number, a dash and two digits in the order of the binder: 2602-01, 2602-02 and so on. The index page is 2602-00.

- The index and the transmittal are not subject records for one visit. Use only the header items that make sense on them.

#### 4. Fields

| **Field**   | **Convention**                                                                                                                                                                                                        |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dates       | DD-MMM-YYYY, one box per character, with the format printed under the boxes. Where the exact date may not be known (history, medications, adverse events), print "UN" for day and "UNK" for month as allowed entries. |
| Times       | 24-hour clock, HH:MM, one box per digit.                                                                                                                                                                              |
| Numbers     | One box per digit, enough for the largest believable value, with the decimal point and the unit preprinted. If more than one unit is allowed, a tick box for each.                                                    |
| Choices     | Tick boxes, with the code from the study codelist printed next to each label. Say "tick one" or "tick all that apply". Codes marked Retired are not printed.                                                          |
| Yes / No    | Yes first, then No, in the same position down the page.                                                                                                                                                               |
| Other       | Always followed by a line to specify.                                                                                                                                                                                 |
| Free text   | Only where a choice list will not do. Ruled lines.                                                                                                                                                                    |
| Identifiers | No name, initials, medical record number, full date of birth, phone or address of the subject anywhere. Staff initials are allowed.                                                                                   |

#### 5. Missing and skipped data

- A blank must never be a valid answer. Each assessment or group of measurements has a "Not Done" box and a reason from codelist NDREAS.

- Skip instructions are printed next to the answer that triggers them, for example "No: go to section C".

- If a form or log has nothing to report for the whole study (no medications, no adverse events, no device deficiencies), there must be a place for the site to say so. One box per topic, on the end of study form or the log.

#### 6. Derived data

Do not ask the site for a value the database can calculate (BMI, total scores, days between visits, change from baseline). The exception is a value the site must work out to make a decision at the visit, such as an eligibility limit. Ask for it on the form where the decision is made.

#### 7. Wording

- One question per item. Number the items within each form.

- Use the protocol's own terms. Eligibility criteria keep their protocol numbers and their limits. They may be shortened, but not changed in meaning.

- Short instructions may be printed on the form where they are needed. Longer ones belong in the completion guide.

#### 8. Sign-off

- Each form ends with "Completed by (initials)" and a date. On logs, this goes on each line or at the foot of the sheet.

- Investigator signature and date only where the protocol requires them.

#### 9. Files

- Site copy carries no variable names or database notes. The annotated copy is made afterward by the database programmer.

- File name: protocol number, CRF, version. Example: MWS-2401_CRF_v1.0.docx and the PDF with the same name.

#### Revision history

| **Rev** | **Date**    | **Change**                                                                                                         |
|---------|-------------|--------------------------------------------------------------------------------------------------------------------|
| 1       | 08-AUG-2022 | First issue                                                                                                        |
| 2       | 15-JAN-2024 | Codes printed next to choices                                                                                      |
| 3       | 02-MAR-2026 | Full header on every page. Visit tick boxes. "Nothing to report" rule in section 5. Binder order for form numbers. |

## MWS-2401\_CRF\_sample\_pages.pdf

[Open the file](inputs/MWS-2401_CRF_sample_pages.pdf) · PDF, 23 KB

```
--- page 1 of 3 ---
Weekly Visit
Protocol MWS-2401   Form 2401-06
Site
Subject
Visit date
-
-
Week no.
A. Vital signs
1. Temperature (oral)
.
°F
2. Pulse
/min
3. BP
/
mmHg
B. Infection
4. Swelling or induration
1 Yes
0 No
5. Erythema
1 Yes
0 No
6. Tenderness or pain
1 Yes
0 No
7. Warmth
1 Yes
0 No
8. Purulent discharge
1 Yes
0 No
9. Infection grade (tick one)
1 Uninfected
2 Mild
3 Moderate
4 Severe
C. Debridement
10. Debrided at this visit?
1 Yes
0 No
11. Type
1 Sharp
2 Mechanical
3 Autolytic
4 Enzymatic
99 Other
D. Ulcer measurement (after debridement)
12. Length
.
cm
13. Width
.
cm
14. Depth
.
cm
E. Ulcer bed
15. Granulation
%
16. Slough
%
17. Eschar
%
18. Exudate amount
1 None
2 Scant
3 Moderate
4 Heavy
19. Exudate type
1 Serous
2 Serosanguineous
3 Sanguineous
4 Purulent
20. Photo taken?
1 Yes
0 No
MWS-2401  2401-06  v1.1  09-MAY-2024
Original: Millerton   Copy: site
Page 1 of 2

--- page 2 of 3 ---
Weekly Visit (continued)
Protocol MWS-2401   Form 2401-06
F. Dressing
21. Dressing applied in clinic?
1 Yes
0 No
22. Size
1  5 x 5 cm
2  10 x 10 cm
3  2 x 45 cm rope
23. Lot number
24. Number sent home
25. Number returned unused
G. Offloading
26. Device in use (code)
27. Use since last visit
1 All or nearly all
2 More than half
3 Less than half
4 Not used
H. Pain
28. Pain now, 0 (none) to 10 (worst)
Completed by (initials)
Date
-
-
MWS-2401  2401-06  v1.1  09-MAY-2024
Original: Millerton   Copy: site
Page 2 of 2

--- page 3 of 3 ---
Adverse Event
Protocol MWS-2401   Form 2401-10
Site
Subject
AE no.
1. Event (diagnosis if known)
2. Start date
-
-
3. Stop date
-
-
4. Severity
1 Mild
2 Moderate
3 Severe
5. Serious?
1 Yes
0 No
6. Relationship to dressing
1 Not related
2 Unlikely
3 Possible
4 Probable
5 Definite
7. Action with the dressing
1 None
2 Temporarily stopped
3 Permanently stopped
8. Outcome
1 Recovered
2 With sequelae
3 Ongoing
4 Fatal
98 Unknown
9. Comments
Completed by (initials)
Date
-
-
Investigator signature
Date
-
-
MWS-2401  2401-10  v1.1  09-MAY-2024
Original: Millerton   Copy: site
Page 1 of 1
```

## MWS-2401\_CRF\_site\_feedback.xlsx

[Open the file](inputs/MWS-2401_CRF_site_feedback.xlsx) · Excel workbook, 7 KB

**Sheet: 2401 CRF feedback**

| No. | Date raised | 2401 site | Form | Comment from site or office | Decision for 2602 | Note |
|---|---|---|---|---|---|---|
| 1 | 2025-02-11 | Visalia | Weekly Visit | Week number is handwritten and half the time we can't tell a 1 from a 7. Can it just be boxes to tick? | Adopt | One tick box per visit in the header |
| 2 | 2025-02-11 | Visalia | Weekly Visit | L, W and D have two decimals. Nobody can measure a wound to a tenth of a millimeter with a paper ruler. | Adopt | One decimal, cm |
| 3 | 2025-03-04 | Fresno | Weekly Visit | When the ulcer has closed there is nothing to tick so we write 0.0 x 0.0 x 0.0, or leave it blank and get a query. | Adopt | "Ulcer closed" answer ahead of the measurements, with a skip past them |
| 4 | 2025-03-04 | Fresno | Screening | ABI: no way to say the vessels would not compress. I wrote NC in the margin on five patients. | Adopt | Tick box beside ABI |
| 5 | 2025-03-20 | Merced | Weekly Visit | We often finish one box and open another at the same visit, so there are two lots. Only one lot line. | Adopt | Room for two lots, both for applied in clinic and for sent home |
| 6 | 2025-04-08 | Merced | Adverse Event | No box for ongoing. Stop date left blank comes back as a query every time. | Adopt |   |
| 7 | 2025-04-08 | Madera | Con Meds | Five lines a page. These patients are on nine or ten things before we start. | Adopt | At least 12 lines a page |
| 8 | 2025-05-15 | Madera | Weekly Visit | Tissue percentages: please print that they need to make 100. | Adopt | Print the total as a fixed 100% |
| 9 | 2025-05-15 | Visalia | All | Could we put the patient's name label on each page? Easier to file. | No change | No identifiers on CRFs. Site and subject number only |
| 10 | 2025-06-03 | Fresno | Weekly Visit | Want a box for the area so we can see if it is getting smaller. | No change | Area comes from L and W in the database. The site works it out for eligibility only |
| 11 | 2025-06-24 | Visalia | Adverse Event | One page per event is a lot of paper. Can it be a list? | No change | Keep one event per page. The investigator signs each one |
| 12 | 2025-07-09 | Fresno | Weekly Visit | Page 2 has no subject number on it. Pages got separated in the scanner. | Adopt | Full header on every page, now in DM-STD-004 rev 3 |
| 13 | 2025-08-19 | Office (B. Willis) | none | Packages arrive with no list of what is inside. I only find out a page is missing at data entry, weeks later. Biggest weekly package was 31 pages from 6 patients. | Adopt | New transmittal form, at least 20 lines, one line per form per visit |
| 14 | 2025-09-02 | Merced | Weekly Visit | Patients come in between visits when the dressing falls off. No form for that so we used the next week's page. | Adopt | Unscheduled is a visit choice on the same pages, with a reason |
| 15 | 2025-09-02 | Madera | Weekly Visit | Nothing ties the photo to the page. | Adopt | Write the photo file number on the form |

## MWS-2602\_Codelists.xlsx

[Open the file](inputs/MWS-2602_Codelists.xlsx) · Excel workbook, 16 KB

**Sheet: Codelists**

| List | Title | Used for | Code | Label | Status | Note |
|---|---|---|---|---|---|---|
| YN | Yes / No | All Yes/No items | 1 | Yes | Active |   |
| YN | Yes / No | All Yes/No items | 0 | No | Active |   |
| NDREAS | Reason not done | Any assessment marked Not Done | 1 | Subject refused | Active |   |
| NDREAS | Reason not done | Any assessment marked Not Done | 2 | Subject too ill | Active |   |
| NDREAS | Reason not done | Any assessment marked Not Done | 3 | Equipment unavailable | Active |   |
| NDREAS | Reason not done | Any assessment marked Not Done | 4 | Staff oversight | Active |   |
| NDREAS | Reason not done | Any assessment marked Not Done | 99 | Other, specify | Active |   |
| VISIT | Visit | Form header | V1 | Screening | Active |   |
| VISIT | Visit | Form header | V2 | Baseline | Active |   |
| VISIT | Visit | Form header | W1-W12 | Week 1 to Week 12 | Active | One tick box per week |
| VISIT | Visit | Form header | CCV | Closure Confirmation Visit | Active |   |
| VISIT | Visit | Form header | UNS | Unscheduled | Active | Give UNSREAS on the visit page |
| VISIT | Visit | Form header | EOT | End of Treatment | Retired | 2401 only. 2602 has no separate EOT visit |
| LANG | Language of consent form | Consent | 1 | English | Active |   |
| LANG | Language of consent form | Consent | 2 | Spanish | Active |   |
| LANG | Language of consent form | Consent | 3 | Hmong | Active | Added for 2602, short form |
| LANG | Language of consent form | Consent | 4 | Punjabi | Active | Added for 2602, short form |
| LANG | Language of consent form | Consent | 99 | Other, specify | Active |   |
| SEX | Sex at birth | Demographics | 1 | Female | Active |   |
| SEX | Sex at birth | Demographics | 2 | Male | Active |   |
| ETHNIC | Ethnicity | Demographics | 1 | Hispanic or Latino | Active |   |
| ETHNIC | Ethnicity | Demographics | 2 | Not Hispanic or Latino | Active |   |
| ETHNIC | Ethnicity | Demographics | 98 | Not reported | Active |   |
| RACE | Race | Demographics, tick all that apply | 1 | American Indian or Alaska Native | Active |   |
| RACE | Race | Demographics, tick all that apply | 2 | Asian | Active |   |
| RACE | Race | Demographics, tick all that apply | 3 | Black or African American | Active |   |
| RACE | Race | Demographics, tick all that apply | 4 | Native Hawaiian or Other Pacific Islander | Active |   |
| RACE | Race | Demographics, tick all that apply | 5 | White | Active |   |
| RACE | Race | Demographics, tick all that apply | 98 | Not reported | Active |   |
| CHILDB | Childbearing status | Screening, female subjects | 1 | Childbearing potential | Active |   |
| CHILDB | Childbearing status | Screening, female subjects | 2 | Surgically sterile | Active |   |
| CHILDB | Childbearing status | Screening, female subjects | 3 | Postmenopausal (12 months or more) | Active |   |
| PREGRES | Urine pregnancy result | Screening | 1 | Negative | Active |   |
| PREGRES | Urine pregnancy result | Screening | 2 | Positive | Active |   |
| DMTYPE | Diabetes type | Medical history | 1 | Type 1 | Active |   |
| DMTYPE | Diabetes type | Medical history | 2 | Type 2 | Active |   |
| DMTRT | Current diabetes treatment | Medical history, tick all that apply | 1 | Diet / lifestyle only | Active |   |
| DMTRT | Current diabetes treatment | Medical history, tick all that apply | 2 | Oral agent | Active |   |
| DMTRT | Current diabetes treatment | Medical history, tick all that apply | 3 | Insulin | Active |   |
| DMTRT | Current diabetes treatment | Medical history, tick all that apply | 4 | Non-insulin injectable | Active |   |
| TOBAC | Tobacco use | Medical history | 1 | Never | Active |   |
| TOBAC | Tobacco use | Medical history | 2 | Former | Active |   |
| TOBAC | Tobacco use | Medical history | 3 | Current | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 1 | Hypertension | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 2 | Coronary artery disease | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 3 | Heart failure | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 4 | Stroke or TIA | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 5 | Peripheral arterial disease | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 6 | Chronic kidney disease | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 7 | Diabetic retinopathy | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 8 | Peripheral neuropathy | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 9 | Charcot foot, inactive (either foot) | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 10 | Previous foot ulcer (either foot) | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 11 | Previous osteomyelitis (either foot) | Active |   |
| MHCOND | Medical history conditions | Medical history, Yes/No for each | 12 | Previous lower-limb amputation | Active |   |
| AMPLVL | Amputation level | Medical history, if condition 12 = Yes | 1 | Toe or ray | Active |   |
| AMPLVL | Amputation level | Medical history, if condition 12 = Yes | 2 | Transmetatarsal | Active |   |
| AMPLVL | Amputation level | Medical history, if condition 12 = Yes | 3 | Midfoot / hindfoot | Active |   |
| AMPLVL | Amputation level | Medical history, if condition 12 = Yes | 4 | Below knee | Active |   |

… (143 more rows in the original file)

**Sheet: Sites**

| Site no. | Site | City | Planned consented | Planned treated | Initiation visit | Courier day |
|---|---|---|---|---|---|---|
| 01 | Shaw Avenue Foot &amp; Ankle Associates | Fresno | 24 | 18 | 2026-06-02 | Friday |
| 02 | Kaweah Oaks Podiatry Group | Visalia | 20 | 15 | 2026-06-04 | Thursday |
| 03 | Madera Foot Health Center | Madera | 16 | 12 | 2026-06-09 | Friday |
| 04 | Bear Creek Wound &amp; Podiatry Clinic | Merced | 20 | 15 | 2026-06-11 | Thursday |

**Sheet: Change log**

| Date | By | Change |
|---|---|---|
| 2024-02-12 | T. Papadakis | First issue for MWS-2401 |
| 2025-01-22 | T. Papadakis | 2401: added OFFLOAD 5, felted foam |
| 2026-04-21 | T. Papadakis | Set up for MWS-2602 protocol v2.0. Retired codes kept in the list so 2401 data still reads; do not print them on 2602 forms |
| 2026-05-05 | T. Papadakis | Added LANG 3 and 4, UNSREAS, RCPT |

## MWS-2602\_Protocol\_v2.0.pdf

[Open the file](inputs/MWS-2602_Protocol_v2.0.pdf) · PDF, 39 KB

```
--- page 1 of 9 ---
A Prospective, Single-Arm, Multicenter Post-Market Study
of Dermalith Ag Collagen-Silver Dressing in Diabetic Foot
Ulcers
Protocol number
MWS-2602
Version and date
2.0, 14-APR-2026 (replaces 1.0, 02-MAR-2026)
Device
Dermalith Ag collagen-silver wound dressing (510(k)-cleared, used within its
labeled indication)
Sponsor
Millerton Wound Science, Inc., Fresno, California
Coordinating investigator
Oscar Jordan, DPM, Shaw Avenue Foot & Ankle Associates, Fresno
Medical monitor
George Evans, MD
Director of Clinical Affairs
Maria Webb
Clinical data manager
Melissa Gomez
Monitoring and deviations
Joan Knight, CRA
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 1 of 9

--- page 2 of 9 ---
Contents
3
1. Synopsis
3
2. Background
3
3. Study design
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 3
3.1 Visits
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 3
3.2 Run-in
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 3
3.3 Subject numbers
4
4. Study population
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 4
4.1 Inclusion criteria (all must be Yes)
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 4
4.2 Exclusion criteria (all must be No)
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 4
4.3 Eligibility decision
5
5. Treatment
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
5.1 Dermalith Ag
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
5.2 Offloading
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
5.3 Treatments not allowed from V1 to end of study
6
6. Study procedures
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6
6.1 Schedule of assessments
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6
6.2 Informed consent
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
6.3 Demographics and history
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
6.4 Vital signs, height and weight
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
6.5 Monofilament test, perfusion and laboratory tests
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
6.6 Target ulcer
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
6.7 Ulcer assessment
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
6.8 Closure
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 8
6.9 Wound-QoL
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 8
6.10 Dressings
8
7. Concomitant medications
8
8. Adverse events
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 8
8.1 Serious events and events of special interest
8
9. Device deficiencies
8
10. End of study
9
11. Data handling
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
11.1 Paper CRFs
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
11.2 Investigator signatures
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
11.3 Protocol deviations
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
11.4 Sending pages to the sponsor
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
11.5 Confidentiality
9
12. Statistics
9
13. Ethics
9
14. References
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 2 of 9

--- page 3 of 9 ---
1. Synopsis
Design
Prospective, open-label, single-arm, 4 podiatry and wound clinics in the San Joaquin Valley
Population
Adults with diabetes and one qualifying foot ulcer. About 80 consented, 60 treated
Treatment
Dermalith Ag applied weekly in clinic and changed at home every 2 to 3 days, with standard
debridement and offloading, for up to 12 weeks
Run-in
14 days of standard care between Screening and Baseline
Primary endpoint
Proportion of treated subjects with confirmed complete closure of the target ulcer, with closure
first observed by Week 12
Secondary endpoints
Time to closure; percent area reduction at Week 4 and Week 12; target ulcer infection; change
in pain score and in Wound-QoL; number of dressings used; adverse events and device
deficiencies
Time on study
Up to about 16 weeks per subject
2. Background
Diabetic foot ulcers are common in the San Joaquin Valley and often take months to heal. Debridement,
offloading, infection control and moist dressings are the base of care. Dermalith Ag is a freeze-dried bovine
collagen sheet with ionic silver. It gels on contact with exudate and is cleared for partial and full thickness
wounds, including diabetic ulcers.
Earlier company study MWS-2401 enrolled 46 subjects with mixed lower-extremity ulcers. This study looks at
diabetic foot ulcers only, under ordinary clinic conditions.
3. Study design
3.1 Visits
Visit
When
Notes
V1 Screening
Day -14 (± 2 days)
Consent, then eligibility. Target ulcer chosen.
Run-in starts
V2 Baseline
Day 0
Eligibility re-checked. First application of
Dermalith Ag
W1 to W12
Every 7 days from Day 0 (± 2 days)
Weekly visits stop when closure is first observed
CCV Closure Confirmation
Visit
14 to 17 days after closure is first
observed
See 6.8. Can fall after Week 12 (up to Week 14)
UNS Unscheduled
Any time from Day 0
For example, a dressing has come off or infection is
suspected
End of study
At the last visit, whichever visit that is
Extra procedures at the last visit, not a separate
visit
3.2 Run-in
From V1 to V2 the ulcer is dressed with a standard foam dressing from clinic stock. The run-in dressing is not
recorded on the CRF.
3.3 Subject numbers
Each person who signs consent gets a 3-digit number, in order, within the 2-digit site number (for example
02-007). Screen failures keep their number. It is never reused.
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 3 of 9

--- page 4 of 9 ---
4. Study population
Criteria are assessed at V1. Those marked V1, V2 are assessed again at V2 before the first application. E11 is
assessed at V2 only.
4.1 Inclusion criteria (all must be Yes)
No.
Criterion
Assessed
I1
Age 18 years or older at consent
V1
I2
Type 1 or type 2 diabetes, with HbA1c of 12.0% or lower within 90 days before V1 or at V1
V1
I3
Full-thickness ulcer at or below the malleoli, Wagner grade 1 or 2, with no exposed bone
V1
I4
Target ulcer present for at least 4 weeks and no more than 52 weeks at V1
V1
I5
Target ulcer area after debridement (length x width) from 1.0 to 16.0 cm2 inclusive
V1, V2
I6
Adequate perfusion of the study limb within 90 days before V1 or at V1, shown by at least one of:
ABI 0.70 to 1.30; TBI 0.50 or higher; TcPO2 30 mmHg or higher
V1
I7
Able and willing to use the offloading device and attend weekly visits
V1
I8
Signed informed consent
V1
4.2 Exclusion criteria (all must be No)
No.
Criterion
Assessed
E1
Infection of the target ulcer, IWGDF/IDSA grade 2 or higher
V1, V2
E2
Known or suspected osteomyelitis of the study foot
V1
E3
Active Charcot neuroarthropathy of the study foot
V1
E4
Known hypersensitivity to silver or bovine collagen
V1
E5
End-stage renal disease requiring dialysis
V1
E6
Systemic corticosteroids (more than 10 mg/day prednisone equivalent), immunosuppressants or
chemotherapy within 30 days before V1
V1
E7
Skin substitute, topical growth factor, negative pressure therapy or hyperbaric oxygen for the target
ulcer within 30 days before V1
V1
E8
Revascularization of the study limb within 30 days before V1, or planned during the study
V1
E9
Pregnant, breastfeeding, or planning pregnancy during the study
V1
E10
Use of another investigational drug or device within 30 days before V1
V1
E11
Target ulcer area decreased by more than 40% from V1 to V2
V2
E12
Any condition that, in the investigator's opinion, makes participation unsafe or the data unreliable
V1
4.3 Eligibility decision
The site calculates the ulcer area (length x width) at V1 and V2, and the percent decrease from V1 to V2, to
decide on I5 and E11. Percent decrease = (V1 area - V2 area) / V1 area x 100. The investigator signs and dates
the eligibility decision at V2, before the first application, or at the time the subject fails screening.
For a screen failure, the site completes the consent, demographic and eligibility information, any adverse
events, and the end of study status. Nothing else is required.
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 4 of 9

--- page 5 of 9 ---
5. Treatment
5.1 Dermalith Ag
Supplied sterile in two sizes: 5 x 5 cm (REF DLA-0505) and 10 x 10 cm (REF DLA-1010). At V2 and at each
weekly or unscheduled visit where the ulcer is open, the dressing is applied in clinic and covered with a
secondary dressing. Dressings are sent home for changes every 2 to 3 days. Unused dressings are brought back
and counted at the next visit.
5.2 Offloading
The site supplies an offloading device at V1. Type and reported use are recorded from V2 onward. At V1 only
the type supplied is recorded.
5.3 Treatments not allowed from V1 to end of study
Other silver or collagen products, skin substitutes, topical growth factors, enzymatic debriding agents, negative
pressure therapy and hyperbaric oxygen, on the target ulcer.
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 5 of 9

--- page 6 of 9 ---
6. Study procedures
6.1 Schedule of assessments
Assessment
V1
V2
W1-12
CCV
UNS
Last visit
Informed consent
X
Eligibility
X
X
Demographics
X
Medical, diabetes and tobacco history
X
Height
X
Weight
X
X
Temperature, pulse, blood pressure
X
X
X
X
X
Monofilament test, study foot
X
Limb perfusion (ABI, TBI or TcPO2)
X a
HbA1c
X a
X
Serum creatinine, albumin
X b
Urine pregnancy test
X c
Target ulcer identification and history
X
Infection assessment
X
X
X
X
X
Closure assessment
X
X
X
Debridement, if needed
X
X
X
X d
X
Ulcer measurement and ulcer bed
X
X
X e
X d
X e
Photograph
X
X
X
X
X
Pain score (0 to 10)
X
X
Wound-QoL questionnaire
X
X
Offloading
X
X
X e
X d
X e
Dermalith Ag applied and sent home
X
X e
X d
X e
Unused dressings counted
X
X
X
Concomitant medications
X
X
X
X
X
Adverse events
X
X
X
X
X
Device deficiencies
X
X
X
X
End of study status
X
a. A result from the 90 days before V1 may be used. b. A result from the 30 days before V1 may be used. c.
Female subjects of childbearing potential only. d. Only if the ulcer has reopened. e. Only if the ulcer is open.
6.2 Informed consent
Before any study procedure, the subject is given the California Experimental Research Subject's Bill of Rights
and the consent form (version 2.0, 14-APR-2026) in a language in which they are fluent, and signs both. Short
forms are available in Hmong and Punjabi. The CRF records: date and time consent was signed, consent form
version date, language, whether the Bill of Rights was signed, whether a signed copy was given to the subject,
and whether consent came before all study procedures. HIPAA authorization is part of the consent form.
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 6 of 9

--- page 7 of 9 ---
6.3 Demographics and history
Year of birth (the full date is not collected), age at consent, sex at birth, ethnicity and race. Diabetes type, year
of diagnosis and current treatment. Tobacco use. The medical conditions on the study codelist, each Yes or No.
For a previous lower-limb amputation, the level and side of each; allow for up to three.
6.4 Vital signs, height and weight
Oral temperature in °F, pulse, and seated blood pressure. Height in inches or cm and weight in lb or kg, as the
clinic's equipment reads, with the unit marked.
6.5 Monofilament test, perfusion and laboratory tests
Monofilament: 10 g, ten places on the study foot, recorded as the number felt (0 to 10).
Perfusion: at least one of ABI, TBI and TcPO2 on the study limb, each with its date. If the vessels do not
compress, ABI is marked non-compressible and cannot be used for I6; TBI or TcPO2 is then needed.
Laboratory: HbA1c (%), serum creatinine (mg/dL), albumin (g/dL), each with its collection date, from the
clinic's usual laboratory. The last-visit HbA1c is drawn at the last visit.
6.6 Target ulcer
If there is more than one qualifying ulcer, the largest is the target. The CRF records side, location, Wagner
grade, duration in weeks, whether the ulcer is a recurrence at the same place, and the total number of open
ulcers on the study foot.
6.7 Ulcer assessment
•
Infection. The five local signs, and the IWGDF/IDSA grade (1 to 4).
•
Debridement. Whether done, and the type. Enzymatic debridement is not allowed.
•
Measurement. After any debridement, with the paper ruler supplied. Longest length, widest width at right
angles to it, and greatest depth, in cm to one decimal.
•
Ulcer bed. Percent granulation, slough and eschar, adding to 100. Exudate amount and type. Periwound
skin.
•
Photograph. Taken after debridement at every visit, also when the ulcer is closed. File number is site,
subject and visit, for example 02-007-W03. For an unscheduled visit, UNS and the date:
02-007-UNS-14JUL. Photographs go to the sponsor by secure upload, not with the CRF.
•
Pain. Target ulcer pain now, 0 (no pain) to 10 (worst pain), before the dressing is removed. V2 and weekly
visits.
6.8 Closure
Complete closure is full re-epithelialization with no drainage and no need for a dressing. If it is seen at a
weekly or unscheduled visit, that visit date is the date closure was first observed. The ulcer is not measured, no
dressing is applied, and the CCV is booked for 14 to 17 days later.
At the CCV the investigator or a delegate records whether the ulcer is still closed. Still closed: closure is
confirmed and the subject completes the study. Reopened: closure is not confirmed. The ulcer is measured. If
this is before Week 12, Dermalith Ag is restarted and the subject returns to the weekly schedule at the next
study week; the CCV takes the place of the weekly visit for its own week, and a later closure leads to another
CCV. If it is at or after Week 12, the subject completes the study.
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 7 of 9

--- page 8 of 9 ---
6.9 Wound-QoL
The subject completes the Wound-QoL-17 on the publisher's printed copy, which the sponsor supplies. It is not
reproduced in the CRF. The CRF records only whether it was completed, and the date. The completed copy,
marked with site and subject number, is sent in with the CRF pages.
6.10 Dressings
Each visit: size, lot number and number applied in clinic; size, lot number and number sent home; number
returned unused; number of home changes since the last visit; secondary dressing type. More than one lot may
be used at a visit.
7. Concomitant medications
All prescription and over-the-counter medicines taken from 30 days before V1 to the end of study: name,
indication, dose and unit, route, frequency, start date (or started before the study), stop date or ongoing, and the
adverse event number if given for one. MWS-2401 subjects had a median of 9 medications each.
8. Adverse events
Collected from signed consent to the last visit. One event per CRF page, numbered in order for each subject.
The CRF records: event term (a diagnosis if known), start date, stop date or ongoing, severity, whether serious
and which criteria apply, event of special interest, relationship to the dressing, relationship to debridement,
action taken with the dressing, treatment given, and outcome. The investigator signs each page.
Normal ulcer discomfort during dressing changes and planned debridement are not adverse events.
8.1 Serious events and events of special interest
Events of special interest are target ulcer infection of grade 2 or higher, osteomyelitis of the study foot,
amputation on the study limb, and hypersensitivity or contact dermatitis at the dressing site. Serious events and
events of special interest are reported to the sponsor within 24 hours of the site learning of them, on the
company safety report FRM-SAF-01. The CRF page records the date the site learned of the event and the date
FRM-SAF-01 was sent.
9. Device deficiencies
Any problem with the identity, quality, labeling or performance of Dermalith Ag, whether or not it was used.
One deficiency per page, numbered in order for each subject. The CRF records: date found, size, lot number,
number of dressings affected, type, when it was found, a short description, whether it led to an adverse event
(with the number), whether the dressing was kept for return, and the date reported to the sponsor. Sites report
within 3 business days. The sponsor assesses each one for reporting under 21 CFR Part 803.
10. End of study
Completed for everyone who signed consent. The CRF records: date of last visit or contact, study status, the
main reason if discontinued early (with the adverse event number where that applies), the date closure was first
observed and the date it was confirmed if it was, and the last-visit weight, HbA1c and Wound-QoL. Subjects
who stop early have the last-visit procedures if they agree.
The investigator signs a statement that the subject's CRF pages have been reviewed and are complete and
accurate.
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 8 of 9

--- page 9 of 9 ---
11. Data handling
11.1 Paper CRFs
Sites complete paper CRFs in ink within 5 business days of each visit. Source is the clinic chart. Corrections
are made with a single line, the new entry, initials and date.
11.2 Investigator signatures
Required on the eligibility decision (4.3), each adverse event (8) and the end of study statement (10). No other
CRF page needs one.
11.3 Protocol deviations
Recorded by the monitor in the deviation tracker. Not on the CRF.
11.4 Sending pages to the sponsor
Each site sends its completed original pages by courier once a week, with a CRF Transmittal form on top. Each
package has a transmittal number made of the site number, T, and three digits in order (for example 02-T014).
The form lists every item in the package: subject number, form number, visit (or sheet or event number),
number of pages, and whether the page is new or a corrected page. It gives the date sent, courier tracking
number, total pages, and the sender's initials.
At Millerton the package is checked against the list. The same form records the date received, who checked it,
the number of pages counted, the condition of each listed item, any item missing or not listed, and the date the
signed-off form was sent back to the site. This is due within 2 business days of receipt. The date each item is
entered in the database is also noted.
11.5 Confidentiality
Subjects are identified on all study records sent to the sponsor by site and subject number only.
12. Statistics
With 60 treated subjects, a closure proportion near 45% is estimated with a 95% confidence interval of about ±
13 percentage points. Time to closure is described by Kaplan-Meier methods using the date closure was first
observed, for confirmed closures. Ulcer area is length x width. All treated subjects are included in effectiveness
and safety summaries.
13. Ethics
The study follows 21 CFR Parts 50 and 56 and the principles of ISO 14155:2020. Dermalith Ag is used within
its cleared labeling.
14. References
Wagner FW Jr. The dysvascular foot: a system for diagnosis and treatment. Foot Ankle. 1981;2:64-122.
Senneville É, et al. IWGDF/IDSA guidelines on the diagnosis and treatment of diabetes-related foot infections.
2023.
FDA. Guidance for Industry: Chronic Cutaneous Ulcer and Burn Wounds, Developing Products for Treatment.
June 2006.
Blome C, et al. The "Wound-QoL": a short questionnaire measuring quality of life in patients with chronic
wounds. Wound Repair Regen. 2014;22:504-514.
Millerton Wound Science, Inc.
Protocol MWS-2602, version 2.0, 14-APR-2026
Confidential
Page 9 of 9
```

## Millerton\_logo\_black.png

[Open the file](inputs/Millerton_logo_black.png) · picture, 14 KB

Picture, 1500 x 330 pixels (14 KB).
