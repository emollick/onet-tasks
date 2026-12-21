# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ABK-118-204\_Data\_Review\_Specification\_v2.0.docx

[Open the file](inputs/ABK-118-204_Data_Review_Specification_v2.0.docx) · Word document, 43 KB

[TABLE]

#### 1. Cycle

- Cut-off is the last calendar day of the month. The extract is run on or before the fourth business day after it.

- The listings and the report are issued together, from the same extract, so their counts agree.

- The previous extract date is needed for the NEW and CHG flags (section 2). For the June 2026 cycle it is 4 June 2026.

#### 2. Conventions for all output

| **Topic**                 | **Rule**                                                                                                                                                                                                                                                          |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Blinding                  | No treatment assignment and no kit number appears anywhere. Serum urate is not listed.                                                                                                                                                                            |
| Record selection          | Keep records whose own event date (consent, visit, AE start, medication start, collection, query raised) is on or before the cut-off, whenever they were entered. Leave out records dated after it. The content of a record is shown as it stands in the extract. |
| Status at cut-off         | Subject status and query status are worked out from dates as at the cut-off. A discontinuation, completion, answer or closure dated after the cut-off has not happened yet.                                                                                       |
| First dose, last dose     | First dose is the earliest EXSTDAT. Last dose is LASTDOSE on the DS form. A subject with no DS record at cut-off is on treatment.                                                                                                                                 |
| Treatment period          | First dose to last dose, or to the cut-off for a subject still on treatment. Days on treatment = last day minus first dose plus 1. Interruptions are not subtracted.                                                                                              |
| Study day                 | Day 1 is the date of first dose and there is no Day 0. On or after first dose: date minus first dose plus 1. Before first dose: date minus first dose. Blank if the date is partial.                                                                              |
| Baseline (laboratory)     | Last non-missing result collected on or before the date of first dose. Every later result is post-baseline.                                                                                                                                                       |
| Treatment-emergent AE     | Starts on or after first dose and no later than 28 days after last dose. If only the day is unknown, use the date of first dose when the month is the month of first dose, otherwise the first of the month. The listing shows the date as collected.             |
| Reference range           | The range for the laboratory, test and sex in force on the collection date. Multiples of ULN are shown to two decimals; grading uses the unrounded value.                                                                                                         |
| Values below quantitation | A result such as \<0.3 is listed as reported and treated as the limit for calculation.                                                                                                                                                                            |
| Coding pending            | Show the reported term, with "Coding pending" in the coded column. Assign medication restrictions from the reported product name. Such events count in the totals but not in the preferred-term table.                                                            |
| NEW / CHG flag            | NEW: record created after the previous extract date. CHG: created on or before it and modified after it. Otherwise blank. Listings 4 and 6 use NEW only.                                                                                                          |
| Order                     | Site, subject, then the date order given for each listing.                                                                                                                                                                                                        |
| Dates                     | DD-MMM-YYYY.                                                                                                                                                                                                                                                      |

#### 3. Listings

One Excel workbook: a contents sheet, then one sheet per listing. Each sheet carries the listing number and title, protocol number, cut-off date, extract date and number of records above the column headings. Sheets print landscape on letter paper, one page wide, with the headings repeated and the page number in the footer. A listing with nothing in it says "No records".

##### Listing 1. Subject status and exposure

| **Item**          | **Content**                                                                                                                                                                                                                          |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Population        | All randomized subjects, including any never dosed. One row per subject.                                                                                                                                                             |
| Columns, in order | Site; Subject; Age; Sex; Consent date; Randomization date; First dose; Last dose; Days on treatment; Last visit; Last visit date; Status at cut-off (On treatment, Completed, Discontinued, Never dosed); Reason for discontinuation |
| Note              | Last visit is the latest visit with status DONE dated on or before the cut-off.                                                                                                                                                      |

##### Listing 2. All adverse events

| **Item**          | **Content**                                                                                                                                                                                                     |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Population        | All adverse events in randomized subjects, treatment-emergent or not. Order: start date within subject, partial dates first in their month.                                                                     |
| Columns, in order | Site; Subject; AE no.; Reported term; Preferred term; System organ class; Start date; Study day; End date; Duration (days); Grade; Serious; Relationship; Action taken; Outcome; Treatment-emergent (Y/N); Flag |
| Note              | Duration = end minus start plus 1, blank if either date is missing or partial.                                                                                                                                  |

##### Listing 3. Serious adverse events and adverse events leading to withdrawal of study drug

| **Item**          | **Content**                                                                                                                                                                                                                                                   |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Population        | Every AE in Listing 2 that is serious, or has action taken DRUG WITHDRAWN, or both.                                                                                                                                                                           |
| Columns, in order | Site; Subject; Age; Sex; AE no.; Reported term; Preferred term; Why listed (SAE, Withdrawal, Both); Seriousness criterion; First dose; Last dose; Start date; Study day; End date; Grade; Relationship; Action taken; Outcome; Treatment-emergent (Y/N); Flag |

##### Listing 4. Post-baseline laboratory results of Grade 2 or higher

| **Item**          | **Content**                                                                                                                                                                                                       |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Population        | Dosed subjects. One row per result graded 2 or higher under Appendix A, unscheduled samples included. Order: test, then collection date within subject.                                                           |
| Columns, in order | Site; Subject; Age; Sex; Test; Visit; Collection date; Study day; Result; Unit; LLN; ULN; x ULN; Baseline; x Baseline; Grade; Highest for subject and test (Y/N); Reported AE (AE no. or None); Lab comment; Flag |
| Note              | Reported AE is the number of any adverse event the site has recorded for that finding or the condition behind it. Multiples of ULN are not needed for a low result.                                               |

##### Listing 5. Hepatic profiles

| **Item**          | **Content**                                                                                                                                                                                         |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Population        | Dosed subjects with any post-baseline ALT or AST of 3 x ULN or more, whatever the baseline. All hepatic results for those subjects from screening onward, one row per collection date.              |
| Columns, in order | Site; Subject; Visit; Collection date; Study day; ALT; ALT x ULN; AST; AST x ULN; ALP; ALP x ULN; Total bilirubin; Bilirubin x ULN; ALT or AST 3 x ULN or more with bilirubin 2 x ULN or more (Y/N) |
| Note              | A subject can appear here and not in Listing 4, because grading for a raised baseline is against the baseline.                                                                                      |

##### Listing 6. Prohibited and restricted concomitant medications

| **Item**          | **Content**                                                                                                                                                    |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Population        | Dosed subjects. Medications meeting Appendix B.                                                                                                                |
| Columns, in order | Site; Subject; Reported name; Ingredient; Dose; Unit; Frequency; Indication; Start date; Study day of start; End date; Category (Prohibited, Restricted); Flag |
| Note              | Order: start date within subject.                                                                                                                              |

#### 4. Status report

One Word document in the layout of the previous month's report, with the same section and table numbers. "Previous month" figures are copied from the report as issued and are not recomputed. Expected length is three to four pages.

| **Section**                    | **Content**                                                                                                                                                                                                                                                                                                                                                              |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Summary                    | Short text on what moved since last month, then Table 1: headline figures for this month, previous month and the change.                                                                                                                                                                                                                                                 |
| 2\. Enrollment and disposition | Table 2 by site, and the figure of planned against actual cumulative randomization (Appendix D).                                                                                                                                                                                                                                                                         |
| 3\. Visit completion           | Table 3 by site, Weeks 2 to 24, dosed subjects. Expected: window closed on or before the cut-off and, for a subject who has stopped treatment, target date on or before last dose. Completed: status DONE. Out of window: completed outside the Appendix C window. Missed: status NOT DONE. Overdue: no record in the extract. Overdue visits are named below the table. |
| 4\. Queries                    | Table 4 by site. Open: raised and not answered. Answered: answered and not yet closed. Age is counted from the raised date to the cut-off, for open queries only. Median days to answer covers queries answered during the month.                                                                                                                                        |
| 5\. Safety summary             | Table 5: subjects and events. Percentages use dosed subjects. Related means possibly or probably related. Table 6: treatment-emergent preferred terms in two or more subjects. Counts of subjects for renal (post-baseline creatinine Grade 2 or higher) and hepatic (ALT or AST 3 x ULN or more) interest.                                                              |
| 6\. Points for medical review  | The findings the medical monitor should look at first, with subject number, values and dates. State facts from the data. Causality is for the medical monitor.                                                                                                                                                                                                           |
| 7\. Actions                    | Each action from the previous report with its position in this extract, then new actions with owner and due date.                                                                                                                                                                                                                                                        |

#### Appendix A. Laboratory grading

CTCAE v5.0 numerical criteria for the tests collected. Where the baseline is above the ULN, use the second line for that test. Where a result meets two criteria, take the higher grade.

| **Test**                   | **Grade 1**           | **Grade 2**                                | **Grade 3**                       | **Grade 4**     |
|----------------------------|-----------------------|--------------------------------------------|-----------------------------------|-----------------|
| ALT, AST: baseline normal  | \>1 to 3 x ULN        | \>3 to 5 x ULN                             | \>5 to 20 x ULN                   | \>20 x ULN      |
| ALT, AST: baseline raised  | 1.5 to 3 x baseline   | \>3 to 5 x baseline                        | \>5 to 20 x baseline              | \>20 x baseline |
| ALP: baseline normal       | \>1 to 2.5 x ULN      | \>2.5 to 5 x ULN                           | \>5 to 20 x ULN                   | \>20 x ULN      |
| ALP: baseline raised       | 2 to 2.5 x baseline   | \>2.5 to 5 x baseline                      | \>5 to 20 x baseline              | \>20 x baseline |
| Bilirubin: baseline normal | \>1 to 1.5 x ULN      | \>1.5 to 3 x ULN                           | \>3 to 10 x ULN                   | \>10 x ULN      |
| Bilirubin: baseline raised | \>1 to 1.5 x baseline | \>1.5 to 3 x baseline                      | \>3 to 10 x baseline              | \>10 x baseline |
| Creatinine, any baseline   | \>1 to 1.5 x ULN      | \>1.5 to 3 x baseline, or \>1.5 to 3 x ULN | \>3 x baseline, or \>3 to 6 x ULN | \>6 x ULN       |
| Potassium, high (mmol/L)   | \>ULN to 5.5          | \>5.5 to 6.0                               | \>6.0 to 7.0                      | \>7.0           |
| Potassium, low (mmol/L)    | \<LLN to 3.0          | Needs symptoms; not graded from the result | \<3.0 to 2.5                      | \<2.5           |
| Hemoglobin, low (g/dL)     | \<LLN to 10.0         | \<10.0 to 8.0                              | \<8.0                             | Clinical only   |
| Platelets, low (10^3/uL)   | \<LLN to 75           | \<75 to 50                                 | \<50 to 25                        | \<25            |
| Leukocytes, low (10^3/uL)  | \<LLN to 3.0          | \<3.0 to 2.0                               | \<2.0 to 1.0                      | \<1.0           |

#### Appendix B. Prohibited and restricted medications

| **Category** | **Ingredients**                                                                                                | **List when**                                                                                                                                                                                               |
|--------------|----------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Prohibited   | Azathioprine, mercaptopurine, theophylline, febuxostat, probenecid, lesinurad, pegloticase                     | Any use on or after first dose, within the treatment period                                                                                                                                                 |
| Restricted   | Losartan; fenofibrate; thiazide and thiazide-like diuretics; loop diuretics. Alone or in combination products. | Started, or dose changed, later than 28 days before randomization, and in use during the treatment period. The EDC records a dose change as a new row. Stable longer-term use is allowed and is not listed. |
| Restricted   | Aspirin above 325 mg per day in total                                                                          | Any use during the treatment period                                                                                                                                                                         |

#### Appendix C. Visit schedule

Targets count from the date of first dose: target = first dose + 7 x week number. Laboratory samples are drawn at every visit except Week 2.

| **Visit**                      | **Week 2** | **Week 4** | **Week 8** | **Week 12** | **Week 16** | **Week 20** | **Week 24** |
|--------------------------------|------------|------------|------------|-------------|-------------|-------------|-------------|
| Target (days after first dose) | 14         | 28         | 56         | 84          | 112         | 140         | 168         |
| Window (days)                  | ±3         | ±3         | ±7         | ±7          | ±7          | ±7          | ±7          |

#### Appendix D. Planned cumulative randomization

[TABLE]

#### Approval

| **Name**              | **Role**                                                   | **Approved** |
|-----------------------|------------------------------------------------------------|--------------|
| Deborah Foster        | Director, Clinical Operations, Arbuckle Therapeutics       | 22 June 2026 |
| Jacqueline Greene, MD | Medical Monitor, Arbuckle Therapeutics                     | 22 June 2026 |
| Josiah Carroll        | Network Director, Cherokee Strip Practice Research Network | 22 June 2026 |

## ABK-118-204\_EDC\_extract\_2026-07-06.xlsx

[Open the file](inputs/ABK-118-204_EDC_extract_2026-07-06.xlsx) · Excel workbook, 133 KB

**Sheet: CONTENTS**

| Protocol | ABK-118-204 |   |
|---|---|---|
| Sponsor | Arbuckle Therapeutics, Inc. |   |
| Extract run | 06-JUL-2026 18:30 CT |   |
| Extract type | Full cumulative, all sites, blinded |   |
| Previous review extract | 04-JUN-2026 |   |
| Not exported | VS, FL, PE, HQ forms. Post-baseline serum urate is masked. |   |
| Sheet | Contents | Rows |
| DM | Demographics, consent, randomization, screen failure (one row per subject screened) | 59 |
| SV | Subject visits | 259 |
| EX | Study drug dispensing and dosing intervals | 140 |
| DS | End of treatment / disposition | 17 |
| AE | Adverse events | 42 |
| CM | Concomitant medications | 183 |
| LB | Local laboratory results (reference ranges are held in the separate range file) | 1967 |
| QUERY | All queries raised to date | 200 |
| Column | Meaning |   |
| SUBJID | Site number and screening number |   |
| CONSDAT / RANDDAT / SCRFDAT | Consent, randomization and screen-failure dates |   |
| SVSTAT | DONE or NOT DONE. No row means nothing has been entered for the visit. |   |
| EXSTDAT / EXENDAT | First and last dose taken from the kit dispensed at that visit. Blank end = kit in use. |   |
| LASTDOSE / DSDAT | Date of last dose / date of end-of-treatment decision |   |
| AEPT / AESOC | MedDRA 28.1 preferred term and system organ class. Blank = coding pending. |   |
| AEGRADE | CTCAE v5.0 grade assigned by the investigator |   |
| CMDECOD | WHODrug Global B3 March 2026 ingredient name. Blank = coding pending. |   |
| LBORRES | Result as reported by the laboratory |   |
| CREATED / MODIFIED | Date the record was first saved / last changed in the EDC |   |
| RAISED / ANSWERED / CLOSED | Query system dates |   |
| STATUS | Query status on the day of the extract |   |
| Dates | DD-MMM-YYYY. UN or UNK = day or month unknown. |   |
| Site | Practice | Town |
| 01 | Garfield Family Practice | Enid |
| 02 | Kaw Prairie Medical Associates | Ponca City |
| 03 | Boiling Springs Family Clinic | Woodward |
| 04 | Boomer Lake Internal Medicine | Stillwater |
| 05 | Chisholm Trail Health Clinic | Kingfisher |
| 06 | Salt Plains Family Medicine | Alva |

**Sheet: DM**

| SUBJID | SITEID | CONSDAT | AGE | SEX | RACE | ETHNIC | RANDDAT | SCRFDAT | SCRFREAS |
|---|---|---|---|---|---|---|---|---|---|
| 01-001 | 01 | 27-OCT-2025 | 56 | F | White | Not Hispanic or Latino | 13-NOV-2025 |   |   |
| 01-002 | 01 | 12-NOV-2025 | 49 | M | American Indian or Alaska Native | Not Hispanic or Latino |   | 24-NOV-2025 | Kidney stone within 12 months |
| 01-003 | 01 | 18-NOV-2025 | 54 | M | White | Not Hispanic or Latino | 25-NOV-2025 |   |   |
| 01-004 | 01 | 21-NOV-2025 | 71 | F | White | Not Hispanic or Latino | 03-DEC-2025 |   |   |
| 01-005 | 01 | 19-DEC-2025 | 66 | F | White | Not Hispanic or Latino | 06-JAN-2026 |   |   |
| 01-006 | 01 | 09-JAN-2026 | 38 | M | White | Not Hispanic or Latino | 19-JAN-2026 |   |   |
| 01-007 | 01 | 14-JAN-2026 | 37 | M | White | Not Hispanic or Latino |   | 26-JAN-2026 | Serum urate below 6.0 mg/dL at screening |
| 01-008 | 01 | 03-FEB-2026 | 54 | M | White | Not Hispanic or Latino | 11-FEB-2026 |   |   |
| 01-009 | 01 | 13-FEB-2026 | 54 | M | Asian | Not Hispanic or Latino | 25-FEB-2026 |   |   |
| 01-010 | 01 | 12-MAR-2026 | 67 | M | American Indian or Alaska Native | Not Hispanic or Latino | 20-MAR-2026 |   |   |
| 01-011 | 01 | 25-MAR-2026 | 44 | M | White | Not Hispanic or Latino |   | 02-APR-2026 | Withdrew consent before randomization |
| 01-012 | 01 | 27-MAR-2026 | 59 | M | White | Not Hispanic or Latino | 07-APR-2026 |   |   |
| 01-013 | 01 | 24-APR-2026 | 53 | M | White | Not Hispanic or Latino | 12-MAY-2026 |   |   |
| 01-014 | 01 | 12-MAY-2026 | 53 | F | American Indian or Alaska Native | Not Hispanic or Latino |   | 18-MAY-2026 | Withdrew consent before randomization |
| 01-015 | 01 | 18-MAY-2026 | 45 | M | American Indian or Alaska Native | Not Hispanic or Latino | 02-JUN-2026 |   |   |
| 01-016 | 01 | 12-JUN-2026 | 46 | M | White | Not Hispanic or Latino | 02-JUL-2026 |   |   |
| 02-001 | 02 | 10-NOV-2025 | 42 | M | Asian | Not Hispanic or Latino | 17-NOV-2025 |   |   |
| 02-002 | 02 | 17-NOV-2025 | 38 | M | White | Hispanic or Latino | 04-DEC-2025 |   |   |
| 02-003 | 02 | 09-DEC-2025 | 56 | M | White | Not Hispanic or Latino |   | 22-DEC-2025 | ALT above 2 x ULN at screening |
| 02-004 | 02 | 26-DEC-2025 | 69 | M | White | Not Hispanic or Latino | 05-JAN-2026 |   |   |
| 02-005 | 02 | 06-FEB-2026 | 66 | M | Black or African American | Not Hispanic or Latino | 20-FEB-2026 |   |   |
| 02-006 | 02 | 06-MAR-2026 | 60 | M | American Indian or Alaska Native | Not Hispanic or Latino | 16-MAR-2026 |   |   |
| 02-007 | 02 | 12-MAR-2026 | 66 | M | White | Not Hispanic or Latino |   | 20-MAR-2026 | Allopurinol dose not stable for 4 weeks |
| 02-008 | 02 | 20-MAR-2026 | 48 | M | American Indian or Alaska Native | Not Hispanic or Latino | 30-MAR-2026 |   |   |
| 02-009 | 02 | 03-APR-2026 | 61 | M | American Indian or Alaska Native | Not Hispanic or Latino | 14-APR-2026 |   |   |
| 02-010 | 02 | 23-APR-2026 | 55 | M | Multiple | Not Hispanic or Latino | 04-MAY-2026 |   |   |
| 02-011 | 02 | 20-MAY-2026 | 65 | F | White | Hispanic or Latino |   | 01-JUN-2026 | Withdrew consent before randomization |
| 02-012 | 02 | 05-JUN-2026 | 64 | M | Multiple | Not Hispanic or Latino | 25-JUN-2026 |   |   |
| 02-013 | 02 | 24-JUN-2026 | 63 | F | White | Not Hispanic or Latino |   |   |   |
| 03-001 | 03 | 26-NOV-2025 | 60 | M | American Indian or Alaska Native | Not Hispanic or Latino | 12-DEC-2025 |   |   |
| 03-002 | 03 | 26-DEC-2025 | 51 | M | White | Hispanic or Latino | 13-JAN-2026 |   |   |
| 03-003 | 03 | 06-FEB-2026 | 50 | M | White | Not Hispanic or Latino | 26-FEB-2026 |   |   |
| 03-004 | 03 | 10-FEB-2026 | 58 | M | White | Not Hispanic or Latino |   | 17-FEB-2026 | Kidney stone within 12 months |
| 03-005 | 03 | 04-MAR-2026 | 76 | M | White | Not Hispanic or Latino | 23-MAR-2026 |   |   |
| 03-006 | 03 | 02-APR-2026 | 55 | F | White | Not Hispanic or Latino | 16-APR-2026 |   |   |
| 03-007 | 03 | 22-APR-2026 | 66 | M | White | Not Hispanic or Latino |   | 29-APR-2026 | No gout flare in prior 12 months |
| 03-008 | 03 | 22-MAY-2026 | 66 | F | American Indian or Alaska Native | Not Hispanic or Latino | 12-JUN-2026 |   |   |
| 03-009 | 03 | 02-JUL-2026 | 64 | M | American Indian or Alaska Native | Not Hispanic or Latino |   |   |   |
| 04-001 | 04 | 26-NOV-2025 | 52 | F | American Indian or Alaska Native | Not Hispanic or Latino | 11-DEC-2025 |   |   |
| 04-002 | 04 | 29-DEC-2025 | 38 | M | Multiple | Not Hispanic or Latino | 09-JAN-2026 |   |   |
| 04-003 | 04 | 27-JAN-2026 | 58 | M | White | Not Hispanic or Latino |   | 02-FEB-2026 | Withdrew consent before randomization |
| 04-004 | 04 | 05-FEB-2026 | 45 | M | American Indian or Alaska Native | Not Hispanic or Latino | 19-FEB-2026 |   |   |
| 04-005 | 04 | 05-MAR-2026 | 54 | M | American Indian or Alaska Native | Hispanic or Latino | 17-MAR-2026 |   |   |
| 04-006 | 04 | 20-MAR-2026 | 62 | M | Multiple | Not Hispanic or Latino | 09-APR-2026 |   |   |
| 04-007 | 04 | 06-APR-2026 | 74 | M | White | Not Hispanic or Latino | 24-APR-2026 |   |   |
| 04-008 | 04 | 08-APR-2026 | 58 | M | White | Not Hispanic or Latino |   | 21-APR-2026 | Withdrew consent before randomization |
| 04-009 | 04 | 28-APR-2026 | 64 | M | American Indian or Alaska Native | Not Hispanic or Latino | 18-MAY-2026 |   |   |
| 04-010 | 04 | 10-JUN-2026 | 50 | F | American Indian or Alaska Native | Not Hispanic or Latino |   | 15-JUN-2026 | Allopurinol dose not stable for 4 weeks |
| 04-011 | 04 | 11-JUN-2026 | 52 | M | Asian | Not Hispanic or Latino | 18-JUN-2026 |   |   |
| 05-001 | 05 | 06-FEB-2026 | 45 | M | White | Not Hispanic or Latino | 24-FEB-2026 |   |   |
| 05-002 | 05 | 24-FEB-2026 | 55 | M | Black or African American | Not Hispanic or Latino |   | 09-MAR-2026 | Serum urate below 6.0 mg/dL at screening |
| 05-003 | 05 | 18-MAR-2026 | 55 | M | White | Not Hispanic or Latino | 25-MAR-2026 |   |   |
| 05-004 | 05 | 02-APR-2026 | 31 | M | White | Not Hispanic or Latino | 22-APR-2026 |   |   |
| 05-005 | 05 | 29-APR-2026 | 65 | M | White | Not Hispanic or Latino | 14-MAY-2026 |   |   |
| 05-006 | 05 | 08-JUN-2026 | 61 | M | White | Not Hispanic or Latino | 22-JUN-2026 |   |   |
| 05-007 | 05 | 29-JUN-2026 | 59 | M | White | Not Hispanic or Latino |   |   |   |
| 06-001 | 06 | 12-MAY-2026 | 40 | M | White | Not Hispanic or Latino | 28-MAY-2026 |   |   |
| 06-002 | 06 | 03-JUN-2026 | 56 | M | White | Not Hispanic or Latino |   | 17-JUN-2026 | Allopurinol dose not stable for 4 weeks |
| 06-003 | 06 | 25-JUN-2026 | 50 | F | American Indian or Alaska Native | Not Hispanic or Latino |   |   |   |

**Sheet: SV**

| SUBJID | VISIT | SVDAT | SVSTAT | SVREASND | CREATED |
|---|---|---|---|---|---|
| 01-001 | Screening | 27-OCT-2025 | DONE |   | 03-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | DONE |   | 17-NOV-2025 |
| 01-001 | Week 2 | 26-NOV-2025 | DONE |   | 01-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | DONE |   | 15-DEC-2025 |
| 01-001 | Week 8 | 08-JAN-2026 | DONE |   | 12-JAN-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | DONE |   | 12-FEB-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | DONE |   | 12-MAR-2026 |
| 01-001 | Week 20 | 03-APR-2026 | DONE |   | 06-APR-2026 |
| 01-001 | Week 24 | 27-APR-2026 | DONE |   | 04-MAY-2026 |
| 01-001 | Safety Follow-up | 22-MAY-2026 | DONE |   | 26-MAY-2026 |
| 01-002 | Screening | 12-NOV-2025 | DONE |   | 13-NOV-2025 |
| 01-003 | Screening | 18-NOV-2025 | DONE |   | 24-NOV-2025 |
| 01-003 | Baseline | 25-NOV-2025 | DONE |   | 01-DEC-2025 |
| 01-003 | Week 2 | 08-DEC-2025 | DONE |   | 15-DEC-2025 |
| 01-003 | Week 4 | 22-DEC-2025 | DONE |   | 26-DEC-2025 |
| 01-003 | Week 8 | 20-JAN-2026 | DONE |   | 26-JAN-2026 |
| 01-003 | Week 12 | 26-FEB-2026 | DONE |   | 02-MAR-2026 |
| 01-003 | Week 16 | 16-MAR-2026 | DONE |   | 18-MAR-2026 |
| 01-003 | Week 20 | 14-APR-2026 | DONE |   | 17-APR-2026 |
| 01-003 | Week 24 | 11-MAY-2026 | DONE |   | 18-MAY-2026 |
| 01-003 | Safety Follow-up | 08-JUN-2026 | DONE |   | 12-JUN-2026 |
| 01-004 | Screening | 21-NOV-2025 | DONE |   | 24-NOV-2025 |
| 01-004 | Baseline | 03-DEC-2025 | DONE |   | 08-DEC-2025 |
| 01-004 | Week 2 | 17-DEC-2025 | DONE |   | 22-DEC-2025 |
| 01-004 | Week 4 | 31-DEC-2025 | DONE |   | 02-JAN-2026 |
| 01-004 | Week 8 | 29-JAN-2026 | DONE |   | 02-FEB-2026 |
| 01-004 | Week 12 | 02-MAR-2026 | DONE |   | 09-MAR-2026 |
| 01-004 | Early Termination | 05-MAR-2026 | DONE |   | 06-MAR-2026 |
| 01-004 | Safety Follow-up | 01-APR-2026 | DONE |   | 06-APR-2026 |
| 01-005 | Screening | 19-DEC-2025 | DONE |   | 26-DEC-2025 |
| 01-005 | Baseline | 06-JAN-2026 | DONE |   | 12-JAN-2026 |
| 01-005 | Week 2 | 20-JAN-2026 | DONE |   | 26-JAN-2026 |
| 01-005 | Week 4 | 04-FEB-2026 | DONE |   | 05-FEB-2026 |
| 01-005 | Week 8 | 03-MAR-2026 | DONE |   | 05-MAR-2026 |
| 01-005 | Week 12 | 31-MAR-2026 | DONE |   | 06-APR-2026 |
| 01-005 | Week 16 | 04-MAY-2026 | DONE |   | 11-MAY-2026 |
| 01-005 | Week 20 | 26-MAY-2026 | DONE |   | 01-JUN-2026 |
| 01-005 | Week 24 | 24-JUN-2026 | DONE |   | 25-JUN-2026 |
| 01-006 | Screening | 09-JAN-2026 | DONE |   | 14-JAN-2026 |
| 01-006 | Baseline | 19-JAN-2026 | DONE |   | 26-JAN-2026 |
| 01-006 | Week 2 | 02-FEB-2026 | DONE |   | 03-FEB-2026 |
| 01-006 | Week 4 | 16-FEB-2026 | DONE |   | 17-FEB-2026 |
| 01-006 | Week 8 | 11-MAR-2026 | DONE |   | 16-MAR-2026 |
| 01-006 | Week 12 | 17-APR-2026 | DONE |   | 20-APR-2026 |
| 01-006 | Week 16 | 11-MAY-2026 | DONE |   | 14-MAY-2026 |
| 01-006 | Week 20 | 08-JUN-2026 | DONE |   | 09-JUN-2026 |
| 01-007 | Screening | 14-JAN-2026 | DONE |   | 19-JAN-2026 |
| 01-008 | Screening | 03-FEB-2026 | DONE |   | 06-FEB-2026 |
| 01-008 | Baseline | 11-FEB-2026 | DONE |   | 16-FEB-2026 |
| 01-008 | Week 2 | 27-FEB-2026 | DONE |   | 02-MAR-2026 |
| 01-008 | Week 4 | 11-MAR-2026 | DONE |   | 12-MAR-2026 |
| 01-008 | Week 8 | 10-APR-2026 | DONE |   | 13-APR-2026 |
| 01-008 | Week 12 | 05-MAY-2026 | DONE |   | 11-MAY-2026 |
| 01-008 | Week 16 | 03-JUN-2026 | DONE |   | 09-JUN-2026 |
| 01-009 | Screening | 13-FEB-2026 | DONE |   | 19-FEB-2026 |
| 01-009 | Baseline | 25-FEB-2026 | DONE |   | 03-MAR-2026 |
| 01-009 | Week 2 | 10-MAR-2026 | DONE |   | 16-MAR-2026 |
| 01-009 | Week 4 |   | NOT DONE | Subject ill, rescheduled to next visit | 02-APR-2026 |
| 01-009 | Week 8 | 04-MAY-2026 | DONE |   | 11-MAY-2026 |

… (200 more rows in the original file)

**Sheet: EX**

| SUBJID | VISIT | KITNO | EXDOSE | EXDOSU | EXFREQ | EXSTDAT | EXENDAT |
|---|---|---|---|---|---|---|---|
| 01-001 | Baseline | K25105 | 1 | TABLET | QD | 14-NOV-2025 | 11-DEC-2025 |
| 01-001 | Week 4 | K68976 | 1 | TABLET | QD | 12-DEC-2025 | 08-JAN-2026 |
| 01-001 | Week 8 | K12975 | 1 | TABLET | QD | 09-JAN-2026 | 09-FEB-2026 |
| 01-001 | Week 12 | K61640 | 1 | TABLET | QD | 10-FEB-2026 | 10-MAR-2026 |
| 01-001 | Week 16 | K76922 | 1 | TABLET | QD | 11-MAR-2026 | 03-APR-2026 |
| 01-001 | Week 20 | K31932 | 1 | TABLET | QD | 04-APR-2026 | 27-APR-2026 |
| 01-003 | Baseline | K43937 | 1 | TABLET | QD | 25-NOV-2025 | 22-DEC-2025 |
| 01-003 | Week 4 | K89766 | 1 | TABLET | QD | 23-DEC-2025 | 20-JAN-2026 |
| 01-003 | Week 8 | K51890 | 1 | TABLET | QD | 21-JAN-2026 | 26-FEB-2026 |
| 01-003 | Week 12 | K55763 | 1 | TABLET | QD | 27-FEB-2026 | 16-MAR-2026 |
| 01-003 | Week 16 | K46557 | 1 | TABLET | QD | 17-MAR-2026 | 14-APR-2026 |
| 01-003 | Week 20 | K75063 | 1 | TABLET | QD | 15-APR-2026 | 11-MAY-2026 |
| 01-004 | Baseline | K67411 | 1 | TABLET | QD | 03-DEC-2025 | 31-DEC-2025 |
| 01-004 | Week 4 | K42900 | 1 | TABLET | QD | 01-JAN-2026 | 29-JAN-2026 |
| 01-004 | Week 8 | K57150 | 1 | TABLET | QD | 30-JAN-2026 | 02-MAR-2026 |
| 01-004 | Week 12 | K98191 | 1 | TABLET | QD | 03-MAR-2026 | 03-MAR-2026 |
| 01-005 | Baseline | K93368 | 1 | TABLET | QD | 07-JAN-2026 | 04-FEB-2026 |
| 01-005 | Week 4 | K27672 | 1 | TABLET | QD | 05-FEB-2026 | 03-MAR-2026 |
| 01-005 | Week 8 | K18271 | 1 | TABLET | QD | 04-MAR-2026 | 31-MAR-2026 |
| 01-005 | Week 12 | K72465 | 1 | TABLET | QD | 01-APR-2026 | 04-MAY-2026 |
| 01-005 | Week 16 | K23132 | 1 | TABLET | QD | 05-MAY-2026 | 26-MAY-2026 |
| 01-005 | Week 20 | K40881 | 1 | TABLET | QD | 27-MAY-2026 | 24-JUN-2026 |
| 01-006 | Baseline | K16077 | 1 | TABLET | QD | 19-JAN-2026 | 16-FEB-2026 |
| 01-006 | Week 4 | K92791 | 1 | TABLET | QD | 17-FEB-2026 | 11-MAR-2026 |
| 01-006 | Week 8 | K82505 | 1 | TABLET | QD | 12-MAR-2026 | 17-APR-2026 |
| 01-006 | Week 12 | K43083 | 1 | TABLET | QD | 18-APR-2026 | 11-MAY-2026 |
| 01-006 | Week 16 | K62344 | 1 | TABLET | QD | 12-MAY-2026 | 08-JUN-2026 |
| 01-006 | Week 20 | K56062 | 1 | TABLET | QD | 09-JUN-2026 | 06-JUL-2026 |
| 01-008 | Baseline | K30192 | 1 | TABLET | QD | 11-FEB-2026 | 11-MAR-2026 |
| 01-008 | Week 4 | K15038 | 1 | TABLET | QD | 12-MAR-2026 | 10-APR-2026 |
| 01-008 | Week 8 | K82349 | 1 | TABLET | QD | 11-APR-2026 | 05-MAY-2026 |
| 01-008 | Week 12 | K75265 | 1 | TABLET | QD | 06-MAY-2026 | 03-JUN-2026 |
| 01-008 | Week 16 | K28795 | 1 | TABLET | QD | 04-JUN-2026 |   |
| 01-009 | Baseline | K12116 | 1 | TABLET | QD | 25-FEB-2026 | 04-MAY-2026 |
| 01-009 | Week 8 | K86394 | 1 | TABLET | QD | 05-MAY-2026 | 20-MAY-2026 |
| 01-009 | Week 12 | K91803 | 1 | TABLET | QD | 21-MAY-2026 | 17-JUN-2026 |
| 01-009 | Week 16 | K90403 | 1 | TABLET | QD | 18-JUN-2026 |   |
| 01-010 | Baseline | K57793 | 1 | TABLET | QD | 20-MAR-2026 | 15-APR-2026 |
| 01-010 | Week 4 | K86927 | 1 | TABLET | QD | 16-APR-2026 | 12-MAY-2026 |
| 01-010 | Week 8 | K45848 | 1 | TABLET | QD | 13-MAY-2026 | 17-JUN-2026 |
| 01-010 | Week 12 | K70933 | 1 | TABLET | QD | 18-JUN-2026 |   |
| 01-012 | Baseline | K37091 | 1 | TABLET | QD | 07-APR-2026 | 04-MAY-2026 |
| 01-012 | Week 4 | K74261 | 1 | TABLET | QD | 05-MAY-2026 | 02-JUN-2026 |
| 01-012 | Week 8 | K46202 | 1 | TABLET | QD | 03-JUN-2026 |   |
| 01-013 | Baseline | K27116 | 1 | TABLET | QD | 12-MAY-2026 | 09-JUN-2026 |
| 01-013 | Week 4 | K88217 | 1 | TABLET | QD | 10-JUN-2026 |   |
| 01-015 | Baseline | K55011 | 1 | TABLET | QD | 02-JUN-2026 | 02-JUL-2026 |
| 01-015 | Week 4 | K70148 | 1 | TABLET | QD | 03-JUL-2026 |   |
| 01-016 | Baseline | K83033 | 1 | TABLET | QD | 02-JUL-2026 |   |
| 02-001 | Baseline | K31376 | 1 | TABLET | QD | 17-NOV-2025 | 15-DEC-2025 |
| 02-001 | Week 4 | K43346 | 1 | TABLET | QD | 16-DEC-2025 | 12-JAN-2026 |
| 02-001 | Week 8 | K48016 | 1 | TABLET | QD | 13-JAN-2026 | 09-FEB-2026 |
| 02-001 | Week 12 | K65434 | 1 | TABLET | QD | 10-FEB-2026 | 09-MAR-2026 |
| 02-001 | Week 16 | K23068 | 1 | TABLET | QD | 10-MAR-2026 | 07-APR-2026 |
| 02-001 | Week 20 | K13831 | 1 | TABLET | QD | 08-APR-2026 | 29-APR-2026 |
| 02-002 | Baseline | K13773 | 1 | TABLET | QD | 04-DEC-2025 | 02-JAN-2026 |
| 02-002 | Week 4 | K22680 | 1 | TABLET | QD | 03-JAN-2026 | 29-JAN-2026 |
| 02-002 | Week 8 | K19306 | 1 | TABLET | QD | 30-JAN-2026 | 25-FEB-2026 |
| 02-002 | Week 12 | K47379 | 1 | TABLET | QD | 26-FEB-2026 | 31-MAR-2026 |

… (81 more rows in the original file)

**Sheet: DS**

| SUBJID | DSDECOD | DSREAS | LASTDOSE | DSDAT | CREATED |
|---|---|---|---|---|---|
| 01-001 | COMPLETED | COMPLETED | 27-APR-2026 | 27-APR-2026 | 01-MAY-2026 |
| 01-003 | COMPLETED | COMPLETED | 11-MAY-2026 | 11-MAY-2026 | 12-MAY-2026 |
| 01-004 | DISCONTINUED | WITHDRAWAL BY SUBJECT | 03-MAR-2026 | 05-MAR-2026 | 09-MAR-2026 |
| 01-005 | COMPLETED | COMPLETED | 24-JUN-2026 | 24-JUN-2026 | 29-JUN-2026 |
| 01-006 | COMPLETED | COMPLETED | 06-JUL-2026 | 06-JUL-2026 | 06-JUL-2026 |
| 02-001 | COMPLETED | COMPLETED | 29-APR-2026 | 29-APR-2026 | 05-MAY-2026 |
| 02-002 | COMPLETED | COMPLETED | 22-MAY-2026 | 22-MAY-2026 | 27-MAY-2026 |
| 02-004 | DISCONTINUED | ADVERSE EVENT | 23-JAN-2026 | 26-JAN-2026 | 27-JAN-2026 |
| 02-006 | DISCONTINUED | ADVERSE EVENT | 10-JUN-2026 | 10-JUN-2026 | 12-JUN-2026 |
| 02-010 | DISCONTINUED | WITHDRAWAL BY SUBJECT |   | 08-MAY-2026 | 11-MAY-2026 |
| 03-001 | COMPLETED | COMPLETED | 26-MAY-2026 | 26-MAY-2026 | 01-JUN-2026 |
| 03-002 | COMPLETED | COMPLETED | 06-JUL-2026 | 06-JUL-2026 | 06-JUL-2026 |
| 04-001 | COMPLETED | COMPLETED | 28-MAY-2026 | 28-MAY-2026 | 02-JUN-2026 |
| 04-002 | COMPLETED | COMPLETED | 30-JUN-2026 | 30-JUN-2026 | 06-JUL-2026 |
| 04-004 | DISCONTINUED | ADVERSE EVENT | 10-JUN-2026 | 15-JUN-2026 | 17-JUN-2026 |
| 04-006 | DISCONTINUED | WITHDRAWAL BY SUBJECT | 16-JUN-2026 | 17-JUN-2026 | 18-JUN-2026 |
| 05-001 | DISCONTINUED | LOST TO FOLLOW-UP | 26-APR-2026 | 18-MAY-2026 | 19-MAY-2026 |

**Sheet: AE**

| SUBJID | AENO | AETERM | AEPT | AESOC | AESTDAT | AEENDAT | AEONGO | AEGRADE | AESER | AESERCRIT | AEREL | AEACN | AEOUT | CREATED | MODIFIED |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-001 | 1 | Common cold | Nasopharyngitis | Infections and infestations | 18-MAR-2026 | 25-MAR-2026 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 10-APR-2026 | 10-APR-2026 |
| 01-001 | 2 | Influenza A | Influenza | Infections and infestations | 24-MAR-2026 | 31-MAR-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 17-APR-2026 | 17-APR-2026 |
| 01-003 | 1 | headaches, intermittent | Headache | Nervous system disorders | 04-FEB-2026 | 07-FEB-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 19-FEB-2026 | 19-FEB-2026 |
| 01-003 | 2 | loose stools | Diarrhoea | Gastrointestinal disorders | 23-MAR-2026 | 28-MAR-2026 | N | 1 | N |   | POSSIBLY RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 02-APR-2026 | 02-APR-2026 |
| 01-004 | 1 | URI | Upper respiratory tract infection | Infections and infestations | 04-FEB-2026 | 13-FEB-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 19-FEB-2026 | 19-FEB-2026 |
| 01-005 | 1 | headaches, intermittent | Headache | Nervous system disorders | 12-JAN-2026 | 21-JAN-2026 | N | 2 | N |   | PROBABLY RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 09-FEB-2026 | 09-FEB-2026 |
| 01-005 | 2 | Anemia, iron deficiency | Iron deficiency anaemia | Blood and lymphatic system disorders | 31-MAR-2026 |   | Y | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERING/RESOLVING | 06-APR-2026 | 04-MAY-2026 |
| 01-005 | 3 | URI | Upper respiratory tract infection | Infections and infestations | 21-MAR-2026 | 24-MAR-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 20-APR-2026 | 20-APR-2026 |
| 01-006 | 1 | Heartburn | Dyspepsia | Gastrointestinal disorders | 11-MAR-2026 | 01-APR-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 30-MAR-2026 | 08-APR-2026 |
| 01-006 | 2 | headaches, intermittent | Headache | Nervous system disorders | 17-APR-2026 |   | Y | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | NOT RECOVERED/NOT RESOLVED | 14-MAY-2026 | 14-MAY-2026 |
| 01-008 | 1 | Wasp sting L hand | Arthropod bite | Injury, poisoning and procedural complications | 05-MAY-2026 | 12-MAY-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 12-MAY-2026 | 12-MAY-2026 |
| 01-009 | 1 | nausea after dose | Nausea | Gastrointestinal disorders | 30-MAY-2026 | 08-JUN-2026 | N | 1 | N |   | POSSIBLY RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 15-JUN-2026 | 15-JUN-2026 |
| 01-010 | 1 | back strain/pain | Back pain | Musculoskeletal and connective tissue disorders | 29-MAR-2026 | 31-MAR-2026 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 21-APR-2026 | 21-APR-2026 |
| 01-012 | 1 | Chest pain, observed overnight, cardiac cause ruled out | Non-cardiac chest pain | General disorders and administration site conditions | 02-APR-2026 | 03-APR-2026 | N | 2 | Y | HOSPITALIZATION | NOT RELATED | NOT APPLICABLE | RECOVERED/RESOLVED | 07-APR-2026 | 15-APR-2026 |
| 01-012 | 2 | Upper resp infection | Upper respiratory tract infection | Infections and infestations | 10-JUN-2026 | 13-JUN-2026 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 06-JUL-2026 | 06-JUL-2026 |
| 01-015 | 1 | Nausea after dose | Nausea | Gastrointestinal disorders | 02-JUL-2026 |   | Y | 1 | N |   | POSSIBLY RELATED | DOSE NOT CHANGED | NOT RECOVERED/NOT RESOLVED | 06-JUL-2026 | 06-JUL-2026 |
| 02-002 | 1 | Bruised ribs - cattle chute | Contusion | Injury, poisoning and procedural complications | 18-DEC-2025 | 20-DEC-2025 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 29-DEC-2025 | 29-DEC-2025 |
| 02-002 | 2 | Right shoulder pain | Arthralgia | Musculoskeletal and connective tissue disorders | UN-APR-2026 | UN-MAY-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 20-MAY-2026 | 10-JUN-2026 |
| 02-004 | 1 | Maculopapular rash, trunk and arms | Rash maculo-papular | Skin and subcutaneous tissue disorders | 21-JAN-2026 | 07-FEB-2026 | N | 2 | N |   | PROBABLY RELATED | DRUG WITHDRAWN | RECOVERED/RESOLVED | 27-JAN-2026 | 19-FEB-2026 |
| 02-006 | 1 | Elevated ALT/AST | Hepatic enzyme increased | Investigations | 09-JUN-2026 |   | Y | 3 | N |   | PROBABLY RELATED | DRUG WITHDRAWN | RECOVERING/RESOLVING | 15-JUN-2026 | 29-JUN-2026 |
| 02-008 | 1 | Upper resp infection | Upper respiratory tract infection | Infections and infestations | 09-MAY-2026 | 30-MAY-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 26-MAY-2026 | 15-JUN-2026 |
| 02-008 | 2 | Headache | Headache | Nervous system disorders | 06-JUN-2026 | 08-JUN-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 29-JUN-2026 | 29-JUN-2026 |
| 02-009 | 1 | Cellulitis left lower leg | Cellulitis | Infections and infestations | 27-MAY-2026 | 10-JUN-2026 | N | 3 | Y | HOSPITALIZATION | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 01-JUN-2026 | 12-JUN-2026 |
| 02-009 | 2 | Nausea | Nausea | Gastrointestinal disorders | 31-MAY-2026 | 03-JUN-2026 | N | 2 | N |   | POSSIBLY RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 11-JUN-2026 | 11-JUN-2026 |
| 03-001 | 1 | loose stools | Diarrhoea | Gastrointestinal disorders | 29-MAR-2026 | 31-MAR-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 09-APR-2026 | 09-APR-2026 |
| 03-002 | 1 | HA | Headache | Nervous system disorders | 27-FEB-2026 | 08-MAR-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 17-MAR-2026 | 17-MAR-2026 |
| 03-002 | 2 | Common cold | Nasopharyngitis | Infections and infestations | 02-MAY-2026 | 16-MAY-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 08-MAY-2026 | 02-JUN-2026 |
| 03-002 | 3 | New onset atrial fibrillation | Atrial fibrillation | Cardiac disorders | 07-MAY-2026 | 09-MAY-2026 | N | 3 | Y | HOSPITALIZATION | NOT RELATED | DRUG INTERRUPTED | RECOVERED/RESOLVED | 08-MAY-2026 | 21-MAY-2026 |
| 03-005 | 1 | Increased serum creatinine | Blood creatinine increased | Investigations | 15-JUN-2026 |   | Y | 2 | N |   | POSSIBLY RELATED | DRUG INTERRUPTED | RECOVERING/RESOLVING | 22-JUN-2026 | 29-JUN-2026 |
| 03-006 | 1 | Seasonal allergies flare | Seasonal allergy | Immune system disorders | 10-APR-2026 |   | Y | 1 | N |   | NOT RELATED | NOT APPLICABLE | NOT RECOVERED/NOT RESOLVED | 20-APR-2026 | 20-APR-2026 |
| 04-002 | 1 | Stomach upset off and on | Dyspepsia | Gastrointestinal disorders | UN-JAN-2026 |   | Y | 1 | N |   | POSSIBLY RELATED | DOSE NOT CHANGED | NOT RECOVERED/NOT RESOLVED | 09-FEB-2026 | 09-FEB-2026 |
| 04-002 | 2 | headaches, intermittent | Headache | Nervous system disorders | 07-MAY-2026 |   | Y | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | NOT RECOVERED/NOT RESOLVED | 13-MAY-2026 | 13-MAY-2026 |
| 04-004 | 1 | Common cold | Nasopharyngitis | Infections and infestations | 05-APR-2026 | 19-APR-2026 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 24-APR-2026 | 24-APR-2026 |
| 04-004 | 2 | Kidney stone, right ureter | Nephrolithiasis | Renal and urinary disorders | 11-JUN-2026 | 19-JUN-2026 | N | 3 | Y | HOSPITALIZATION | POSSIBLY RELATED | DRUG WITHDRAWN | RECOVERED/RESOLVED | 12-JUN-2026 | 24-JUN-2026 |
| 04-005 | 1 | tired | Fatigue | General disorders and administration site conditions | 08-JUN-2026 | 13-JUN-2026 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 26-JUN-2026 | 26-JUN-2026 |
| 04-006 | 1 | loose stools | Diarrhoea | Gastrointestinal disorders | 26-APR-2026 | 29-APR-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 19-MAY-2026 | 19-MAY-2026 |
| 04-007 | 1 | Runny nose, congestion |   |   | 27-JUN-2026 |   | Y | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | NOT RECOVERED/NOT RESOLVED | 02-JUL-2026 | 02-JUL-2026 |
| 04-009 | 1 | tired | Fatigue | General disorders and administration site conditions | 05-JUN-2026 | 07-JUN-2026 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 19-JUN-2026 | 19-JUN-2026 |
| 05-001 | 1 | headaches, intermittent | Headache | Nervous system disorders | 14-APR-2026 | 19-APR-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 06-MAY-2026 | 06-MAY-2026 |
| 05-003 | 1 | Dizziness | Dizziness | Nervous system disorders | 03-MAY-2026 | 06-MAY-2026 | N | 2 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 26-MAY-2026 | 26-MAY-2026 |
| 05-004 | 1 | loose stools | Diarrhoea | Gastrointestinal disorders | 19-JUN-2026 | 26-JUN-2026 | N | 2 | N |   | PROBABLY RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 06-JUL-2026 | 06-JUL-2026 |
| 06-001 | 1 | cold symptoms | Nasopharyngitis | Infections and infestations | 05-JUN-2026 | 26-JUN-2026 | N | 1 | N |   | NOT RELATED | DOSE NOT CHANGED | RECOVERED/RESOLVED | 22-JUN-2026 | 01-JUL-2026 |

**Sheet: CM**

| SUBJID | CMTRT | CMDECOD | CMDOSE | CMDOSU | CMFREQ | CMINDC | CMSTDAT | CMENDAT | CMONGO | CREATED |
|---|---|---|---|---|---|---|---|---|---|---|
| 01-001 | Allopurinol | ALLOPURINOL | 200 | mg | QD | Gout | UN-UNK-2016 |   | Y | 30-OCT-2025 |
| 01-001 | ASA 81 | ACETYLSALICYLIC ACID | 81 | mg | QD | Cardiac prophylaxis | UN-UNK-2021 |   | Y | 30-OCT-2025 |
| 01-003 | Zyloprim | ALLOPURINOL | 300 | mg | QD | Gout | UN-UNK-2020 |   | Y | 24-NOV-2025 |
| 01-003 | Losartan | LOSARTAN | 100 | mg | QD | Hypertension | UN-UNK-2017 |   | Y | 24-NOV-2025 |
| 01-003 | Colchicine | COLCHICINE | 0.6 | mg | BID | Gout flare prophylaxis | 25-NOV-2025 |   | Y | 01-DEC-2025 |
| 01-003 | amoxicillin | AMOXICILLIN | 500 | mg | TID | Sinus infection | 31-DEC-2025 | 06-JAN-2026 | N | 20-JAN-2026 |
| 01-004 | Allopurinol | ALLOPURINOL | 100 | mg | QD | Gout | UN-UNK-2014 |   | Y | 24-NOV-2025 |
| 01-004 | Lasix | FUROSEMIDE | 20 | mg | QD | Edema | UN-UNK-2024 |   | Y | 24-NOV-2025 |
| 01-004 | fish oil | FISH OIL | 1000 | mg | BID | Supplement | UN-UNK-2013 |   | Y | 24-NOV-2025 |
| 01-004 | HCTZ | HYDROCHLOROTHIAZIDE | 25 | mg | QD | Hypertension | UN-UNK-2021 |   | Y | 24-NOV-2025 |
| 01-004 | Colchicine | COLCHICINE | 0.6 | mg | BID | Gout flare prophylaxis | 01-DEC-2025 |   | Y | 08-DEC-2025 |
| 01-005 | probenecid | PROBENECID | 500 | mg | BID | Gout | UN-UNK-2023 | 02-DEC-2025 | N | 22-DEC-2025 |
| 01-005 | Zyloprim | ALLOPURINOL | 100 | mg | QD | Gout | UN-UNK-2017 |   | Y | 23-DEC-2025 |
| 01-005 | tamsulosin | TAMSULOSIN | 0.4 | mg | QHS | BPH | UN-UNK-2012 |   | Y | 23-DEC-2025 |
| 01-005 | Ferrous sulfate | FERROUS SULFATE | 325 | mg | QD | Iron deficiency anemia | 06-APR-2026 |   | Y | 04-MAY-2026 |
| 01-006 | Allopurinol | ALLOPURINOL | 200 | mg | QD | Gout | UN-UNK-2015 |   | Y | 12-JAN-2026 |
| 01-006 | Lasix | FUROSEMIDE | 20 | mg | QD | Edema | UN-UNK-2013 |   | Y | 12-JAN-2026 |
| 01-006 | Metformin | METFORMIN | 500 | mg | BID | Type 2 diabetes | UN-UNK-2024 |   | Y | 12-JAN-2026 |
| 01-006 | Colcrys | COLCHICINE | 0.6 | mg | QD | Gout flare prophylaxis | 08-JAN-2026 |   | Y | 22-JAN-2026 |
| 01-008 | Allopurinol | ALLOPURINOL | 300 | mg | QD | Gout | UN-UNK-2015 |   | Y | 04-FEB-2026 |
| 01-008 | Lisinopril | LISINOPRIL | 40 | mg | QD | Hypertension | UN-UNK-2021 |   | Y | 04-FEB-2026 |
| 01-008 | tamsulosin | TAMSULOSIN | 0.4 | mg | QHS | BPH | UN-UNK-2018 |   | Y | 04-FEB-2026 |
| 01-008 | Colcrys | COLCHICINE | 0.6 | mg | BID | Gout flare prophylaxis | 26-JAN-2026 |   | Y | 16-FEB-2026 |
| 01-008 | Tylenol | PARACETAMOL | 500 | mg | PRN | Headache | 01-MAR-2026 | 07-MAR-2026 | N | 23-MAR-2026 |
| 01-009 | Allopurinol | ALLOPURINOL | 200 | mg | QD | Gout | UN-UNK-2013 |   | Y | 16-FEB-2026 |
| 01-009 | Synthroid | LEVOTHYROXINE | 75 | mcg | QD | Hypothyroidism | UN-UNK-2017 |   | Y | 16-FEB-2026 |
| 01-009 | Metoprolol succ ER | METOPROLOL | 100 | mg | QD | Hypertension | UN-UNK-2023 |   | Y | 16-FEB-2026 |
| 01-009 | tamsulosin | TAMSULOSIN | 0.4 | mg | QHS | BPH | UN-UNK-2015 |   | Y | 16-FEB-2026 |
| 01-009 | Colcrys | COLCHICINE | 0.6 | mg | QD | Gout flare prophylaxis | 05-FEB-2026 |   | Y | 02-MAR-2026 |
| 01-010 | Allopurinol | ALLOPURINOL | 300 | mg | QD | Gout | UN-UNK-2024 |   | Y | 13-MAR-2026 |
| 01-010 | atorvastatin | ATORVASTATIN | 40 | mg | QHS | Hyperlipidemia | UN-UNK-2018 |   | Y | 13-MAR-2026 |
| 01-010 | fish oil | FISH OIL | 1000 | mg | BID | Supplement | UN-UNK-2013 |   | Y | 13-MAR-2026 |
| 01-010 | Metformin | METFORMIN | 1000 | mg | BID | Type 2 diabetes | UN-UNK-2017 |   | Y | 13-MAR-2026 |
| 01-010 | Tylenol | PARACETAMOL | 500 | mg | PRN | Headache | 21-APR-2026 | 27-APR-2026 | N | 11-MAY-2026 |
| 01-010 | Aspirin | ACETYLSALICYLIC ACID | 325 | mg | BID | Back pain | 01-JUN-2026 | 12-JUN-2026 | N | 23-JUN-2026 |
| 01-012 | allopurinol | ALLOPURINOL | 200 | mg | QD | Gout | UN-UNK-2020 |   | Y | 30-MAR-2026 |
| 01-012 | fish oil | FISH OIL | 1000 | mg | BID | Supplement | UN-UNK-2019 |   | Y | 30-MAR-2026 |
| 01-012 | Losartan | LOSARTAN | 100 | mg | QD | Hypertension | UN-UNK-2012 |   | Y | 30-MAR-2026 |
| 01-012 | Crestor | ROSUVASTATIN | 20 | mg | QD | Hyperlipidemia | UN-UNK-2016 |   | Y | 30-MAR-2026 |
| 01-012 | Colchicine | COLCHICINE | 0.6 | mg | QD | Gout flare prophylaxis | 20-MAR-2026 |   | Y | 10-APR-2026 |
| 01-012 | amoxicillin | AMOXICILLIN | 500 | mg | TID | Sinus infection | 19-APR-2026 | 27-APR-2026 | N | 11-MAY-2026 |
| 01-013 | Zyloprim | ALLOPURINOL | 200 | mg | QD | Gout | UN-UNK-2016 |   | Y | 27-APR-2026 |
| 01-013 | Lisinopril | LISINOPRIL | 40 | mg | QD | Hypertension | UN-UNK-2016 |   | Y | 27-APR-2026 |
| 01-013 | Norvasc | AMLODIPINE | 5 | mg | QD | Hypertension | UN-UNK-2023 |   | Y | 27-APR-2026 |
| 01-013 | Colchicine | COLCHICINE | 0.6 | mg | QD | Gout flare prophylaxis | 24-APR-2026 |   | Y | 15-MAY-2026 |
| 01-015 | Zyloprim | ALLOPURINOL | 200 | mg | QD | Gout | UN-UNK-2016 |   | Y | 20-MAY-2026 |
| 01-015 | Omeprazole OTC | OMEPRAZOLE | 20 | mg | QD | GERD | UN-UNK-2020 |   | Y | 20-MAY-2026 |
| 01-015 | Crestor | ROSUVASTATIN | 20 | mg | QD | Hyperlipidemia | UN-UNK-2017 |   | Y | 20-MAY-2026 |
| 01-015 | tamsulosin | TAMSULOSIN | 0.4 | mg | QHS | BPH | UN-UNK-2018 |   | Y | 20-MAY-2026 |
| 01-015 | ASA 81 | ACETYLSALICYLIC ACID | 81 | mg | QD | Cardiac prophylaxis | UN-UNK-2012 |   | Y | 20-MAY-2026 |
| 01-015 | Colcrys | COLCHICINE | 0.6 | mg | BID | Gout flare prophylaxis | 26-MAY-2026 |   | Y | 05-JUN-2026 |
| 01-016 | Zyloprim | ALLOPURINOL | 200 | mg | QD | Gout | UN-UNK-2016 |   | Y | 16-JUN-2026 |
| 01-016 | Norvasc | AMLODIPINE | 5 | mg | QD | Hypertension | UN-UNK-2020 |   | Y | 16-JUN-2026 |
| 01-016 | Colcrys | COLCHICINE | 0.6 | mg | QD | Gout flare prophylaxis | 01-JUL-2026 |   | Y | 06-JUL-2026 |
| 02-001 | Allopurinol | ALLOPURINOL | 300 | mg | QD | Gout | UN-UNK-2018 |   | Y | 11-NOV-2025 |
| 02-001 | Synthroid | LEVOTHYROXINE | 75 | mcg | QD | Hypothyroidism | UN-UNK-2017 |   | Y | 11-NOV-2025 |
| 02-001 | Colchicine | COLCHICINE | 0.6 | mg | QD | Gout flare prophylaxis | 14-NOV-2025 |   | Y | 20-NOV-2025 |
| 02-001 | Benadryl | DIPHENHYDRAMINE | 25 | mg | PRN | Allergies | 27-DEC-2025 | 30-DEC-2025 | N | 16-JAN-2026 |
| 02-002 | Zyloprim | ALLOPURINOL | 100 | mg | QD | Gout | UN-UNK-2012 |   | Y | 18-NOV-2025 |

… (124 more rows in the original file)

**Sheet: LB**

| SUBJID | VISIT | LBDAT | LABID | LBTESTCD | LBORRES | LBORRESU | LBSTAT | LBCOMM | CREATED |
|---|---|---|---|---|---|---|---|---|---|
| 01-001 | Screening | 27-OCT-2025 | L01 | ALT | 22 | U/L |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | AST | 14 | U/L |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | ALP | 86 | U/L |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | TBIL | 0.6 | mg/dL |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | CREAT | 0.8 | mg/dL |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | K | 4.3 | mmol/L |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | HGB | 11.4 | g/dL |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | PLT | 209 | 10^3/uL |   |   | 03-NOV-2025 |
| 01-001 | Screening | 27-OCT-2025 | L01 | WBC | 8.3 | 10^3/uL |   |   | 03-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | ALT | 18 | U/L |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | AST | 14 | U/L |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | ALP | 88 | U/L |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | TBIL | 0.4 | mg/dL |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | CREAT | 0.79 | mg/dL |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | K | 4.6 | mmol/L |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | HGB | 12.1 | g/dL |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | PLT | 190 | 10^3/uL |   |   | 17-NOV-2025 |
| 01-001 | Baseline | 13-NOV-2025 | L01 | WBC | 10.9 | 10^3/uL |   |   | 17-NOV-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | ALT | 18 | U/L |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | AST | 17 | U/L |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | ALP | 76 | U/L |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | TBIL | 0.5 | mg/dL |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | CREAT | 0.87 | mg/dL |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | K | 3.9 | mmol/L |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | HGB | 12 | g/dL |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | PLT | 189 | 10^3/uL |   |   | 15-DEC-2025 |
| 01-001 | Week 4 | 11-DEC-2025 | L01 | WBC | 10.6 | 10^3/uL |   |   | 15-DEC-2025 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | ALT | 22 | U/L |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | AST | 15 | U/L |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | ALP | 80 | U/L |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | TBIL | 0.5 | mg/dL |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | CREAT | 0.81 | mg/dL |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | K | 4.4 | mmol/L |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | HGB | 11.7 | g/dL |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | PLT | 215 | 10^3/uL |   |   | 12-JAN-2026 |
| 01-001 | Week 8 | 08-JAN-2026 | L01 | WBC | 9.7 | 10^3/uL |   |   | 12-JAN-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | ALT | 25 | U/L |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | AST | 14 | U/L |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | ALP | 87 | U/L |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | TBIL | 0.5 | mg/dL |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | CREAT | 0.78 | mg/dL |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | K | 4.5 | mmol/L |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | HGB | 12.3 | g/dL |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | PLT | 207 | 10^3/uL |   |   | 12-FEB-2026 |
| 01-001 | Week 12 | 09-FEB-2026 | L01 | WBC | 8.4 | 10^3/uL |   |   | 12-FEB-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | ALT | 19 | U/L |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | AST | 14 | U/L |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | ALP | 74 | U/L |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | TBIL | 0.5 | mg/dL |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | CREAT | 0.83 | mg/dL |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | K | 4.1 | mmol/L |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | HGB | 12.2 | g/dL |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | PLT | 194 | 10^3/uL |   |   | 12-MAR-2026 |
| 01-001 | Week 16 | 10-MAR-2026 | L01 | WBC | 9.2 | 10^3/uL |   |   | 12-MAR-2026 |
| 01-001 | Week 20 | 03-APR-2026 | L01 | ALT | 21 | U/L |   |   | 06-APR-2026 |
| 01-001 | Week 20 | 03-APR-2026 | L01 | AST | 15 | U/L |   |   | 06-APR-2026 |
| 01-001 | Week 20 | 03-APR-2026 | L01 | ALP | 90 | U/L |   |   | 06-APR-2026 |
| 01-001 | Week 20 | 03-APR-2026 | L01 | TBIL | 0.5 | mg/dL |   |   | 06-APR-2026 |
| 01-001 | Week 20 | 03-APR-2026 | L01 | CREAT | 0.82 | mg/dL |   |   | 06-APR-2026 |

… (1,908 more rows in the original file)

**Sheet: QUERY**

| QUERYID | SITEID | SUBJID | VISIT | FORM | FIELD | QUERYTEXT | RAISEDBY | RAISED | ANSWERED | CLOSED | STATUS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1001 | 01 | 01-001 | Screening | VS | VSDAT | Vital signs date differs from visit date. Please verify. | SYSTEM | 10-NOV-2025 | 21-NOV-2025 | 25-NOV-2025 | CLOSED |
| Q1002 | 02 | 02-002 | Screening | VS | WEIGHT | Weight differs from previous visit by more than 10%. Please verify. | SYSTEM | 20-NOV-2025 | 24-NOV-2025 | 26-NOV-2025 | CLOSED |
| Q1003 | 02 | 02-002 | Screening | CM | CMDOSE | Dose blank. Please provide dose and unit. | B. Simmons | 20-NOV-2025 | 26-NOV-2025 | 01-DEC-2025 | CLOSED |
| Q1004 | 04 | 04-001 | Screening | LB | LBDAT | Collection date differs from visit date. Please verify. | M. Ruiz | 04-DEC-2025 | 31-DEC-2025 | 02-JAN-2026 | CLOSED |
| Q1005 | 01 | 01-001 | Week 2 | EX | EXRET | Tablets returned not recorded. Please complete. | SYSTEM | 05-DEC-2025 | 16-DEC-2025 | 22-DEC-2025 | CLOSED |
| Q1006 | 04 | 04-001 | Screening | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | SYSTEM | 05-DEC-2025 | 15-JAN-2026 | 16-JAN-2026 | CLOSED |
| Q1007 | 02 | 02-001 | Week 2 | AE | AEREL | Relationship to study drug not recorded. Please complete. | SYSTEM | 08-DEC-2025 | 22-DEC-2025 | 23-DEC-2025 | CLOSED |
| Q1008 | 02 | 02-001 | Week 2 | AE | AESTDAT | AE start day is unknown. Please provide day if available. | M. Ruiz | 11-DEC-2025 | 15-DEC-2025 | 15-DEC-2025 | CLOSED |
| Q1009 | 01 | 01-004 | Baseline | SV | SVDAT | Visit date is outside protocol window. Please confirm date. | B. Simmons | 12-DEC-2025 | 18-DEC-2025 | 22-DEC-2025 | CLOSED |
| Q1010 | 01 | 01-001 | Week 4 | CM | CMSTDAT | Medication start date is after the visit at which it was reported. Please verify. | B. Simmons | 16-DEC-2025 | 29-DEC-2025 | 05-JAN-2026 | CLOSED |
| Q1011 | 01 | 01-003 | Week 2 | VS | VSDAT | Vital signs date differs from visit date. Please verify. | M. Ruiz | 18-DEC-2025 | 23-DEC-2025 | 23-DEC-2025 | CLOSED |
| Q1012 | 01 | 01-004 | Week 2 | SV | SVDAT | Visit date is outside protocol window. Please confirm date. | SYSTEM | 22-DEC-2025 | 26-DEC-2025 | 30-DEC-2025 | CLOSED |
| Q1013 | 01 | 01-003 | Week 4 | VS | WEIGHT | Weight differs from previous visit by more than 10%. Please verify. | M. Ruiz | 26-DEC-2025 | 06-JAN-2026 | 08-JAN-2026 | CLOSED |
| Q1014 | 02 | 02-001 | Week 4 | CM | CMDOSE | Dose blank. Please provide dose and unit. | SYSTEM | 26-DEC-2025 | 02-JAN-2026 | 07-JAN-2026 | CLOSED |
| Q1015 | 04 | 04-001 | Baseline | LB | LBORRES | Result missing with no reason given. Please complete or mark Not Done. | M. Ruiz | 29-DEC-2025 | 26-JAN-2026 | 30-JAN-2026 | CLOSED |
| Q1016 | 01 | 01-003 | Week 4 | AE | AESTDAT | AE start day is unknown. Please provide day if available. | SYSTEM | 31-DEC-2025 | 05-JAN-2026 | 09-JAN-2026 | CLOSED |
| Q1017 | 04 | 04-001 | Week 2 | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | M. Ruiz | 02-JAN-2026 | 19-JAN-2026 | 20-JAN-2026 | CLOSED |
| Q1018 | 01 | 01-004 | Week 4 | EX | EXENDAT | Dosing interval end date does not match next dispensing date. Please verify. | B. Simmons | 05-JAN-2026 | 12-JAN-2026 | 19-JAN-2026 | CLOSED |
| Q1019 | 01 | 01-004 | Week 4 | LB | LBORRES | Result missing with no reason given. Please complete or mark Not Done. | M. Ruiz | 06-JAN-2026 | 14-JAN-2026 | 14-JAN-2026 | CLOSED |
| Q1020 | 03 | 03-001 | Week 2 | VS | VSDAT | Vital signs date differs from visit date. Please verify. | M. Ruiz | 08-JAN-2026 | 14-JAN-2026 | 20-JAN-2026 | CLOSED |
| Q1021 | 03 | 03-001 | Week 2 | CM | CMSTDAT | Medication start date is after the visit at which it was reported. Please verify. | SYSTEM | 08-JAN-2026 | 12-JAN-2026 | 16-JAN-2026 | CLOSED |
| Q1022 | 04 | 04-002 | Screening | VS | VSDAT | Vital signs date differs from visit date. Please verify. | SYSTEM | 08-JAN-2026 | 02-MAR-2026 | 04-MAR-2026 | CLOSED |
| Q1023 | 04 | 04-002 | Screening | VS | WEIGHT | Weight differs from previous visit by more than 10%. Please verify. | SYSTEM | 12-JAN-2026 | 19-FEB-2026 | 25-FEB-2026 | CLOSED |
| Q1024 | 02 | 02-004 | Baseline | CM | CMDOSE | Dose blank. Please provide dose and unit. | B. Simmons | 13-JAN-2026 | 26-JAN-2026 | 30-JAN-2026 | CLOSED |
| Q1025 | 02 | 02-004 | Baseline | AE | AESTDAT | AE start day is unknown. Please provide day if available. | SYSTEM | 15-JAN-2026 | 22-JAN-2026 | 28-JAN-2026 | CLOSED |
| Q1026 | 02 | 02-001 | Week 8 | AE | AEREL | Relationship to study drug not recorded. Please complete. | SYSTEM | 19-JAN-2026 | 23-JAN-2026 | 26-JAN-2026 | CLOSED |
| Q1027 | 03 | 03-001 | Week 4 | AE | AESTDAT | AE start day is unknown. Please provide day if available. | B. Simmons | 19-JAN-2026 | 26-JAN-2026 | 27-JAN-2026 | CLOSED |
| Q1028 | 04 | 04-002 | Baseline | FL | FLTRT | Rescue treatment not recorded for flare. Please complete. | SYSTEM | 21-JAN-2026 | 23-MAR-2026 | 23-MAR-2026 | CLOSED |
| Q1029 | 01 | 01-005 | Week 2 | LB | LBORRES | Result missing with no reason given. Please complete or mark Not Done. | SYSTEM | 02-FEB-2026 | 16-FEB-2026 | 20-FEB-2026 | CLOSED |
| Q1030 | 01 | 01-006 | Baseline | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | SYSTEM | 02-FEB-2026 | 16-FEB-2026 | 16-FEB-2026 | CLOSED |
| Q1031 | 02 | 02-004 | Early Termination | AE | AEREL | Relationship to study drug not recorded. Please complete. | B. Simmons | 02-FEB-2026 | 09-FEB-2026 | 11-FEB-2026 | CLOSED |
| Q1032 | 04 | 04-003 | Screening | VS | VSDAT | Vital signs date differs from visit date. Please verify. | B. Simmons | 05-FEB-2026 | 06-MAR-2026 | 11-MAR-2026 | CLOSED |
| Q1033 | 01 | 01-004 | Week 8 | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | SYSTEM | 06-FEB-2026 | 12-FEB-2026 | 12-FEB-2026 | CLOSED |
| Q1034 | 01 | 01-006 | Week 2 | VS | WEIGHT | Weight differs from previous visit by more than 10%. Please verify. | SYSTEM | 06-FEB-2026 | 16-FEB-2026 | 16-FEB-2026 | CLOSED |
| Q1035 | 02 | 02-002 | Week 8 | AE | AEENDAT | AE end date is blank and outcome is recovered. Please enter end date. | SYSTEM | 06-FEB-2026 | 11-FEB-2026 | 16-FEB-2026 | CLOSED |
| Q1036 | 03 | 03-002 | Week 2 | FL | FLSTDAT | Flare start date overlaps previous flare. Please clarify. | SYSTEM | 06-FEB-2026 | 12-FEB-2026 | 13-FEB-2026 | CLOSED |
| Q1037 | 01 | 01-008 | Screening | SV | SVDAT | Visit date is outside protocol window. Please confirm date. | M. Ruiz | 09-FEB-2026 | 16-FEB-2026 | 19-FEB-2026 | CLOSED |
| Q1038 | 02 | 02-002 | Week 8 | FL | FLTRT | Rescue treatment not recorded for flare. Please complete. | SYSTEM | 09-FEB-2026 | 25-FEB-2026 | 02-MAR-2026 | CLOSED |
| Q1039 | 03 | 03-003 | Screening | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | M. Ruiz | 09-FEB-2026 | 27-FEB-2026 | 04-MAR-2026 | CLOSED |
| Q1040 | 04 | 04-002 | Week 2 | AE | AEENDAT | AE end date is blank and outcome is recovered. Please enter end date. | SYSTEM | 09-FEB-2026 | 06-APR-2026 | 08-APR-2026 | CLOSED |
| Q1041 | 01 | 01-005 | Week 4 | FL | FLTRT | Rescue treatment not recorded for flare. Please complete. | B. Simmons | 10-FEB-2026 | 13-FEB-2026 | 17-FEB-2026 | CLOSED |
| Q1042 | 01 | 01-005 | Week 4 | LB | LBDAT | Collection date differs from visit date. Please verify. | B. Simmons | 10-FEB-2026 | 16-FEB-2026 | 16-FEB-2026 | CLOSED |
| Q1043 | 01 | 01-008 | Screening | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | M. Ruiz | 11-FEB-2026 | 23-FEB-2026 | 24-FEB-2026 | CLOSED |
| Q1044 | 03 | 03-003 | Screening | SV | SVDAT | Visit date is outside protocol window. Please confirm date. | B. Simmons | 12-FEB-2026 | 16-FEB-2026 | 23-FEB-2026 | CLOSED |
| Q1045 | 04 | 04-001 | Week 8 | LB | LBDAT | Collection date differs from visit date. Please verify. | B. Simmons | 13-FEB-2026 | 09-APR-2026 | 09-APR-2026 | CLOSED |
| Q1046 | 01 | 01-001 | Week 12 | VS | VSDAT | Vital signs date differs from visit date. Please verify. | M. Ruiz | 16-FEB-2026 | 02-MAR-2026 | 09-MAR-2026 | CLOSED |
| Q1047 | 02 | 02-001 | Week 12 | VS | WEIGHT | Weight differs from previous visit by more than 10%. Please verify. | SYSTEM | 16-FEB-2026 | 26-FEB-2026 | 02-MAR-2026 | CLOSED |
| Q1048 | 04 | 04-002 | Week 4 | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | M. Ruiz | 16-FEB-2026 | 09-MAR-2026 | 13-MAR-2026 | CLOSED |
| Q1049 | 03 | 03-001 | Week 8 | EX | EXRET | Tablets returned not recorded. Please complete. | SYSTEM | 18-FEB-2026 | 02-MAR-2026 | 02-MAR-2026 | CLOSED |
| Q1050 | 04 | 04-001 | Week 8 | AE | AEREL | Relationship to study drug not recorded. Please complete. | M. Ruiz | 18-FEB-2026 | 01-APR-2026 | 06-APR-2026 | CLOSED |
| Q1051 | 01 | 01-008 | Baseline | FL | FLTRT | Rescue treatment not recorded for flare. Please complete. | M. Ruiz | 19-FEB-2026 | 23-FEB-2026 | 02-MAR-2026 | CLOSED |
| Q1052 | 01 | 01-006 | Week 4 | AE | AEREL | Relationship to study drug not recorded. Please complete. | B. Simmons | 23-FEB-2026 | 09-MAR-2026 | 16-MAR-2026 | CLOSED |
| Q1053 | 01 | 01-009 | Screening | VS | VSDAT | Vital signs date differs from visit date. Please verify. | B. Simmons | 23-FEB-2026 | 04-MAR-2026 | 06-MAR-2026 | CLOSED |
| Q1054 | 04 | 04-004 | Screening | VS | SYSBP | Systolic BP outside expected range. Please verify against source. | B. Simmons | 23-FEB-2026 | 17-MAR-2026 | 23-MAR-2026 | CLOSED |
| Q1055 | 04 | 04-004 | Screening | LB | LBDAT | Collection date differs from visit date. Please verify. | M. Ruiz | 23-FEB-2026 | 16-APR-2026 | 21-APR-2026 | CLOSED |
| Q1056 | 02 | 02-004 | Safety Follow-up | LB | LBDAT | Collection date differs from visit date. Please verify. | B. Simmons | 26-FEB-2026 | 09-MAR-2026 | 11-MAR-2026 | CLOSED |
| Q1057 | 01 | 01-003 | Week 12 | AE | AEENDAT | AE end date is blank and outcome is recovered. Please enter end date. | M. Ruiz | 03-MAR-2026 | 04-MAR-2026 | 09-MAR-2026 | CLOSED |
| Q1058 | 01 | 01-009 | Baseline | CM | CMINDC | Indication missing for medication. Please provide. | M. Ruiz | 04-MAR-2026 | 06-MAR-2026 | 12-MAR-2026 | CLOSED |
| Q1059 | 01 | 01-003 | Week 12 | EX | EXRET | Tablets returned not recorded. Please complete. | M. Ruiz | 09-MAR-2026 | 23-MAR-2026 | 30-MAR-2026 | CLOSED |

… (141 more rows in the original file)

## ABK-118-204\_Status\_Report\_2026-05.docx

[Open the file](inputs/ABK-118-204_Status_Report_2026-05.docx) · Word document, 93 KB

| **Item**          | **Detail**                                                                           |
|-------------------|--------------------------------------------------------------------------------------|
| Protocol          | ABK-118-204, ABK-118 added to allopurinol in adults with gout                        |
| Cut-off / extract | 31-MAY-2026 / 04-JUN-2026                                                            |
| Prepared for      | Deborah Foster and Jacqueline Greene, MD, Arbuckle Therapeutics, Inc.                |
| Prepared by       | Tunde Porter, Senior Clinical Data Manager, Cherokee Strip Practice Research Network |
| Issued            | 09-JUN-2026                                                                          |

#### 1. Summary

Randomization stands at 35 against a plan of 41. Salt Plains (Site 06) was activated on 6 May and randomized its first subject on 28 May. Open queries fell from 27 to 19, but 10 of those are at Site 04, and queries older than 30 days rose from 2 to 5. Five visits are overdue, three of them at Site 05. One serious adverse event was reported in the month, the first that is treatment-emergent.

**Table 1. Headline figures**

| **Measure**                             | **May 2026** | **April 2026** | **Change** |
|-----------------------------------------|--------------|----------------|------------|
| Subjects screened                       | 49           | 44             | +5         |
| Subjects randomized                     | 35           | 30             | +5         |
| Planned randomized                      | 41           | 34             | +7         |
| Subjects dosed                          | 34           | 30             | +4         |
| On treatment                            | 25           | 26             | -1         |
| Completed treatment                     | 6            | 2              | +4         |
| Discontinued treatment                  | 3            | 2              | +1         |
| Visits overdue                          | 5            | 2              | +3         |
| Queries open                            | 19           | 27             | -8         |
| Open queries older than 30 days         | 5            | 2              | +3         |
| Subjects with any treatment-emergent AE | 18           | 12             | +6         |
| Treatment-emergent SAEs                 | 1            | 0              | +1         |

#### 2. Enrollment and disposition

**Table 2. Subjects by site**

| **Site**      | **Screened** | **Screen failed** | **In screening** | **Randomized** | **Never dosed** | **Dosed** | **On treatment** | **Completed** | **Discontinued** |
|---------------|--------------|-------------------|------------------|----------------|-----------------|-----------|------------------|---------------|------------------|
| 01 Enid       | 15           | 4                 | 1                | 10             | 0               | 10        | 7                | 2             | 1                |
| 02 Ponca City | 11           | 2                 | 1                | 8              | 1               | 7         | 4                | 2             | 1                |
| 03 Woodward   | 8            | 2                 | 1                | 5              | 0               | 5         | 4                | 1             | 0                |
| 04 Stillwater | 9            | 2                 | 0                | 7              | 0               | 7         | 6                | 1             | 0                |
| 05 Kingfisher | 5            | 1                 | 0                | 4              | 0               | 4         | 3                | 0             | 1                |
| 06 Alva       | 1            | 0                 | 0                | 1              | 0               | 1         | 1                | 0             | 0                |
| **Total**     | **49**       | **11**            | **3**            | **35**         | **1**           | **34**    | **25**           | **6**         | **3**            |

**Figure 1. Planned and actual cumulative randomization**

(picture)

Discontinued to date: 01-004 (withdrawal by subject, last dose 03-MAR-2026); 02-004 (adverse event, last dose 23-JAN-2026); 05-001 (lost to follow-up, last dose 26-APR-2026). Subject 02-010 was randomized and withdrew before the first dose.

#### 3. Visit completion

**Table 3. Scheduled visits, Weeks 2 to 24**

| **Site**      | **Expected** | **Completed** | **% completed** | **Out of window** | **Missed** | **Overdue** |
|---------------|--------------|---------------|-----------------|-------------------|------------|-------------|
| 01 Enid       | 40           | 38            | 95.0%           | 2                 | 1          | 1           |
| 02 Ponca City | 25           | 25            | 100.0%          | 2                 | 0          | 0           |
| 03 Woodward   | 20           | 20            | 100.0%          | 2                 | 0          | 0           |
| 04 Stillwater | 22           | 20            | 90.9%           | 1                 | 1          | 1           |
| 05 Kingfisher | 9            | 6             | 66.7%           | 1                 | 0          | 3           |
| 06 Alva       | 0            | 0             | \-              | 0                 | 0          | 0           |
| **Total**     | **116**      | **109**       | **94.0%**       | **8**             | **2**      | **5**       |

Overdue: 01-009 Week 12 (target 20-MAY-2026); 04-007 Week 2 (target 08-MAY-2026); 05-001 Week 8 (target 24-APR-2026); 05-004 Week 4 (target 21-MAY-2026); 05-005 Week 2 (target 28-MAY-2026).

#### 4. Queries

**Table 4. Queries by site**

| **Site**      | **Raised** | **Closed** | **Answered** | **Open** | **0-14 d** | **15-30 d** | **31-60 d** | **\>60 d** | **Oldest (d)** | **Median days to answer** |
|---------------|------------|------------|--------------|----------|------------|-------------|-------------|------------|----------------|---------------------------|
| 01 Enid       | 49         | 48         | 1            | 0        | 0          | 0           | 0           | 0          | \-             | 12                        |
| 02 Ponca City | 33         | 29         | 2            | 2        | 2          | 0           | 0           | 0          | 11             | 12                        |
| 03 Woodward   | 19         | 17         | 0            | 2        | 2          | 0           | 0           | 0          | 12             | 11                        |
| 04 Stillwater | 35         | 24         | 1            | 10       | 1          | 4           | 5           | 0          | 45             | 41                        |
| 05 Kingfisher | 13         | 7          | 1            | 5        | 1          | 4           | 0           | 0          | 20             | 18.5                      |
| 06 Alva       | 1          | 1          | 0            | 0        | 0          | 0           | 0           | 0          | \-             | 8                         |
| **Total**     | **150**    | **126**    | **5**        | **19**   | **6**      | **8**       | **5**       | **0**      | **45**         | **12**                    |

During May 30 queries were raised and 38 closed. Site 04 takes a median of 41 days to answer, against 12 across the network, and holds all 5 queries older than 30 days.

#### 5. Safety summary

**Table 5. Adverse events, dosed subjects (N = 34)**

| **Category**                        | **Subjects (%)** | **Events** |
|-------------------------------------|------------------|------------|
| Any treatment-emergent AE           | 18 (52.9%)       | 27         |
| Related treatment-emergent AE       | 4 (11.8%)        | 4          |
| Grade 3 or higher                   | 1 (2.9%)         | 1          |
| Serious, treatment-emergent         | 1 (2.9%)         | 1          |
| Leading to withdrawal of study drug | 1 (2.9%)         | 1          |
| Death                               | 0 (0.0%)         | 0          |

**Table 6. Treatment-emergent preferred terms in two or more subjects**

| **Preferred term**                | **System organ class**      | **Subjects (%)** | **Events** |
|-----------------------------------|-----------------------------|------------------|------------|
| Headache                          | Nervous system disorders    | 6 (17.6%)        | 6          |
| Diarrhoea                         | Gastrointestinal disorders  | 3 (8.8%)         | 3          |
| Nasopharyngitis                   | Infections and infestations | 3 (8.8%)         | 3          |
| Upper respiratory tract infection | Infections and infestations | 3 (8.8%)         | 3          |
| Dyspepsia                         | Gastrointestinal disorders  | 2 (5.9%)         | 2          |

Renal interest, creatinine Grade 2 or higher: 1 (01-010). Hepatic interest, ALT or AST 3 x ULN or more: 1 (04-005). No subject had bilirubin of 2 x ULN or more. One further SAE, in 01-012 (non-cardiac chest pain, 02-APR-2026), began before first dose and is not in Table 5.

#### 6. Points for medical review

- 03-002: SAE of atrial fibrillation, 07-MAY-2026 to 09-MAY-2026, hospitalized, Grade 3, reported as not related. Study drug was interrupted.

- 04-005: ALT 176 U/L at Week 8 (14-MAY-2026), 3.14 x ULN. Baseline was already raised at 71 U/L, so this is 2.48 x baseline and Grade 1. Bilirubin normal. No AE reported.

- 01-010: creatinine 1.49 mg/dL at Week 8 (12-MAY-2026), 1.57 x baseline of 0.95. Grade 2. No AE reported.

- 05-003: potassium 5.7 mmol/L at Week 8 (21-MAY-2026) on a hemolyzed sample. Repeat on 26-MAY-2026 was 4.6.

- 02-002: febuxostat, a prohibited medication, taken 11-MAY-2026 to 19-MAY-2026 from an outside provider.

#### 7. Actions

| **No.** | **Action**                                                                                   | **Owner**                    | **Due**     |
|---------|----------------------------------------------------------------------------------------------|------------------------------|-------------|
| 5.1     | Answer all queries older than 30 days                                                        | Site 04, with Melissa Ruiz   | 19-JUN-2026 |
| 5.2     | Enter overdue visits: 05-001 Week 8, 05-004 Week 4, 05-005 Week 2                            | Site 05, with Bonnie Simmons | 12-JUN-2026 |
| 5.3     | Enter overdue visit: 01-009 Week 12                                                          | Site 01, with Bonnie Simmons | 12-JUN-2026 |
| 5.4     | Enter overdue visit: 04-007 Week 2                                                           | Site 04, with Melissa Ruiz   | 12-JUN-2026 |
| 5.5     | Follow ALT for 04-005 and creatinine for 01-010 at the Week 12 visits and report the results | Tunde Porter                 | June report |

## ABK-118-204\_lab\_reference\_ranges.xlsx

[Open the file](inputs/ABK-118-204_lab_reference_ranges.xlsx) · Excel workbook, 8 KB

**Sheet: RANGES**

| LABID | LBTESTCD | LBTEST | UNIT | SEX | LLN | ULN | EFFECTIVE\_FROM | EFFECTIVE\_TO |
|---|---|---|---|---|---|---|---|---|
| L01 | ALT | Alanine aminotransferase | U/L | M | 0 | 50 | 01-OCT-2025 |   |
| L01 | ALT | Alanine aminotransferase | U/L | F | 0 | 35 | 01-OCT-2025 |   |
| L02 | ALT | Alanine aminotransferase | U/L | M | 10 | 55 | 01-OCT-2025 | 31-MAR-2026 |
| L02 | ALT | Alanine aminotransferase | U/L | M | 7 | 45 | 01-APR-2026 |   |
| L02 | ALT | Alanine aminotransferase | U/L | F | 10 | 45 | 01-OCT-2025 | 31-MAR-2026 |
| L02 | ALT | Alanine aminotransferase | U/L | F | 7 | 34 | 01-APR-2026 |   |
| L03 | ALT | Alanine aminotransferase | U/L | M | 7 | 56 | 01-OCT-2025 |   |
| L03 | ALT | Alanine aminotransferase | U/L | F | 7 | 40 | 01-OCT-2025 |   |
| L01 | AST | Aspartate aminotransferase | U/L | M | 0 | 40 | 01-OCT-2025 |   |
| L01 | AST | Aspartate aminotransferase | U/L | F | 0 | 32 | 01-OCT-2025 |   |
| L02 | AST | Aspartate aminotransferase | U/L | M | 10 | 42 | 01-OCT-2025 | 31-MAR-2026 |
| L02 | AST | Aspartate aminotransferase | U/L | M | 8 | 40 | 01-APR-2026 |   |
| L02 | AST | Aspartate aminotransferase | U/L | F | 10 | 36 | 01-OCT-2025 | 31-MAR-2026 |
| L02 | AST | Aspartate aminotransferase | U/L | F | 8 | 34 | 01-APR-2026 |   |
| L03 | AST | Aspartate aminotransferase | U/L | M | 8 | 48 | 01-OCT-2025 |   |
| L03 | AST | Aspartate aminotransferase | U/L | F | 8 | 43 | 01-OCT-2025 |   |
| L01 | ALP | Alkaline phosphatase | U/L | M | 40 | 129 | 01-OCT-2025 |   |
| L01 | ALP | Alkaline phosphatase | U/L | F | 35 | 104 | 01-OCT-2025 |   |
| L02 | ALP | Alkaline phosphatase | U/L | M | 40 | 130 | 01-OCT-2025 |   |
| L02 | ALP | Alkaline phosphatase | U/L | F | 40 | 130 | 01-OCT-2025 |   |
| L03 | ALP | Alkaline phosphatase | U/L | M | 40 | 129 | 01-OCT-2025 |   |
| L03 | ALP | Alkaline phosphatase | U/L | F | 35 | 104 | 01-OCT-2025 |   |
| L01 | TBIL | Bilirubin, total | mg/dL | M | 0 | 1.2 | 01-OCT-2025 |   |
| L01 | TBIL | Bilirubin, total | mg/dL | F | 0 | 1.2 | 01-OCT-2025 |   |
| L02 | TBIL | Bilirubin, total | mg/dL | M | 0.2 | 1.3 | 01-OCT-2025 |   |
| L02 | TBIL | Bilirubin, total | mg/dL | F | 0.2 | 1.3 | 01-OCT-2025 |   |
| L03 | TBIL | Bilirubin, total | mg/dL | M | 0.1 | 1.2 | 01-OCT-2025 |   |
| L03 | TBIL | Bilirubin, total | mg/dL | F | 0.1 | 1.2 | 01-OCT-2025 |   |
| L01 | CREAT | Creatinine | mg/dL | M | 0.74 | 1.35 | 01-OCT-2025 |   |
| L01 | CREAT | Creatinine | mg/dL | F | 0.59 | 1.04 | 01-OCT-2025 |   |
| L02 | CREAT | Creatinine | mg/dL | M | 0.7 | 1.3 | 01-OCT-2025 |   |
| L02 | CREAT | Creatinine | mg/dL | F | 0.5 | 1.1 | 01-OCT-2025 |   |
| L03 | CREAT | Creatinine | mg/dL | M | 0.76 | 1.27 | 01-OCT-2025 |   |
| L03 | CREAT | Creatinine | mg/dL | F | 0.57 | 1 | 01-OCT-2025 |   |
| L01 | K | Potassium | mmol/L | M | 3.5 | 5.1 | 01-OCT-2025 |   |
| L01 | K | Potassium | mmol/L | F | 3.5 | 5.1 | 01-OCT-2025 |   |
| L02 | K | Potassium | mmol/L | M | 3.5 | 5 | 01-OCT-2025 |   |
| L02 | K | Potassium | mmol/L | F | 3.5 | 5 | 01-OCT-2025 |   |
| L03 | K | Potassium | mmol/L | M | 3.5 | 5.2 | 01-OCT-2025 |   |
| L03 | K | Potassium | mmol/L | F | 3.5 | 5.2 | 01-OCT-2025 |   |
| L01 | HGB | Hemoglobin | g/dL | M | 13.2 | 16.6 | 01-OCT-2025 |   |
| L01 | HGB | Hemoglobin | g/dL | F | 11.6 | 15 | 01-OCT-2025 |   |
| L02 | HGB | Hemoglobin | g/dL | M | 13.5 | 17.5 | 01-OCT-2025 |   |
| L02 | HGB | Hemoglobin | g/dL | F | 12 | 15.5 | 01-OCT-2025 |   |
| L03 | HGB | Hemoglobin | g/dL | M | 13 | 17 | 01-OCT-2025 |   |
| L03 | HGB | Hemoglobin | g/dL | F | 11.5 | 15.5 | 01-OCT-2025 |   |
| L01 | PLT | Platelets | 10^3/uL | M | 150 | 400 | 01-OCT-2025 |   |
| L01 | PLT | Platelets | 10^3/uL | F | 150 | 400 | 01-OCT-2025 |   |
| L02 | PLT | Platelets | 10^3/uL | M | 140 | 400 | 01-OCT-2025 |   |
| L02 | PLT | Platelets | 10^3/uL | F | 140 | 400 | 01-OCT-2025 |   |
| L03 | PLT | Platelets | 10^3/uL | M | 150 | 450 | 01-OCT-2025 |   |
| L03 | PLT | Platelets | 10^3/uL | F | 150 | 450 | 01-OCT-2025 |   |
| L01 | WBC | Leukocytes | 10^3/uL | M | 4 | 11 | 01-OCT-2025 |   |
| L01 | WBC | Leukocytes | 10^3/uL | F | 4 | 11 | 01-OCT-2025 |   |
| L02 | WBC | Leukocytes | 10^3/uL | M | 4.5 | 11 | 01-OCT-2025 |   |
| L02 | WBC | Leukocytes | 10^3/uL | F | 4.5 | 11 | 01-OCT-2025 |   |
| L03 | WBC | Leukocytes | 10^3/uL | M | 3.8 | 10.8 | 01-OCT-2025 |   |
| L03 | WBC | Leukocytes | 10^3/uL | F | 3.8 | 10.8 | 01-OCT-2025 |   |

**Sheet: LABS**

| LABID | LABORATORY | SITES SERVED |
|---|---|---|
| L01 | Northwest Plains Reference Laboratory | 01, 03, 06 |
| L02 | Kaw Valley Clinical Laboratory | 02 |
| L03 | Payne Regional Laboratory | 04, 05 |
| L02 | Changed analyzer 01-APR-2026; new ALT and AST ranges from that date. |   |
