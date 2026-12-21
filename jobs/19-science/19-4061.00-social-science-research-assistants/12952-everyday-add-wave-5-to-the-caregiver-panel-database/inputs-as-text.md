# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CGP\_W5\_annotated\_instrument.docx

[Open the file](inputs/CGP_W5_annotated_instrument.docx) · Word document, 41 KB

White River Council on Aging, Research & Evaluation. Field period September 14 to November 20, 2026. Each item shows its web export column, its phone (CATI) export column, and the codes each system writes out. Emma Kim and Randy Hudson, final 2026-09-08.

#### Changes from Wave 4

| **Item**        | **What changed**                                                                                   | **How it goes in the database**                                                                                                                                                                        |
|-----------------|----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Q2 / A2         | “Moved to a care facility” split into nursing facility and assisted living.                        | Keep cg_status in its old codes. Five-category answer in cg_status_w5.                                                                                                                                 |
| Q6, Q7 / A6, A7 | Single question on weekly care hours replaced by days per week and hours per day.                  | Parts in care_days and care_hrsday. care_hours = days x hours. If care_days is 0, care_hours is 0. If days is missing, care_hours takes its missing code; if only hours is missing, it takes that one. |
| Q11 / C1        | List is now alphabetical. Telehealth or video check-in added.                                      | New item in svc_telehealth (0/1).                                                                                                                                                                      |
| Q12 / D1        | Web shows the scale from Poor up to Excellent this year. Phone still reads it from Excellent down. | srh keeps its old direction.                                                                                                                                                                           |
| Q16 / E2        | New.                                                                                               | work_remote                                                                                                                                                                                            |
| Q17 / E3        | New.                                                                                               | finstrain                                                                                                                                                                                              |
| Q18 / E4        | Top income bracket split in three.                                                                 | Keep hhinc7 in its old codes. Nine-category answer in hhinc_w5.                                                                                                                                        |
| Dropped         | Work days missed for caregiving (missed_work).                                                     |                                                                                                                                                                                                        |

#### Reading the exports

- LastSection (web) and LASTSEC (phone) give the last section the person finished, A to E. “none” or N means Section A was not finished. Answers from an unfinished section are not exported.

- Web: PID is the panel number. Status 1 is a survey preview, 0 a real response. A question that was shown and left blank exports as -99. A question that was skipped or not reached is blank.

- Web select-all questions (Q8, Q9, Q11): a checked box is 1 and an unchecked box is blank. If the question was shown and nothing was checked, every column for it is -99.

- Phone: CASEID is the panel number padded to seven digits. INTDATE is MMDDYYYY. LANG is 1 English, 2 Spanish. Skipped or not reached is blank. Unless shown otherwise, 8 is don't know and 9 is refused.

#### Section A. Care situation

[TABLE]

#### Section B. Caregiver strain

[TABLE]

#### Section C. Services

[TABLE]

#### Section D. Health

[TABLE]

#### Section E. Work and household

| **Web** | **Phone** | **Question**                                                                                     | **Web codes**                                                                                                                                                                                                       | **Phone codes**                     | **Ask if**   |
|---------|-----------|--------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|--------------|
| Q15     | E1        | Which best describes your work situation?                                                        | 1 Full time; 2 Part time; 3 Unemployed, looking; 4 Retired; 5 Not working, not looking; 6 Disabled, unable to work                                                                                                  | Same                                | All          |
| Q16     | E2        | How much of your work do you do from home?                                                       | 1 All of it; 2 Some of it; 3 None of it                                                                                                                                                                             | Same                                | Q15 = 1 or 2 |
| Q17     | E3        | How hard is it for your household to pay for the basics, such as food, housing and medical care? | 1 Not at all hard; 2 Not very hard; 3 Somewhat hard; 4 Very hard                                                                                                                                                    | Same                                | All          |
| Q18     | E4        | What was your household's total income before taxes last year?                                   | 1 Under \$15,000; 2 \$15,000-24,999; 3 \$25,000-34,999; 4 \$35,000-49,999; 5 \$50,000-74,999; 6 \$75,000-99,999; 7 \$100,000-124,999; 8 \$125,000-149,999; 9 \$150,000 or more; 97 Don't know; 98 Prefer not to say | 1-9 same; 98 don't know; 99 refused | All          |
| Q19     | E5        | How many people live in your household, including you?                                           | 1-12                                                                                                                                                                                                                | 1-12; 98 don't know; 99 refused     | All          |

## CGP\_codebook\_v4.1.xlsx

[Open the file](inputs/CGP_codebook_v4.1.xlsx) · Excel workbook, 17 KB

**Sheet: Overview**

| Central Indiana Caregiver Panel (CGP) |   |
|---|---|
| Codebook, database version 4.1 |   |
| Owner | White River Council on Aging, Research &amp; Evaluation, Indianapolis |
| Population | Unpaid caregivers of adults 60 and over, eight-county service area |
| Design | Annual fall survey of one panel, web and phone. Refresh sample added in 2024. |
| Waves in this version | W1-W4 (2022-2025) |
| Long file | cgp\_long\_W1-W4\_v4.1.csv, one row per interview |
| Roster file | cgp\_roster\_v4.1.csv, one row per panel member |
| Link | panel\_id |
| Maintained by | Randy Hudson |
| Last updated | 2026-02-11 |

**Sheet: Long file**

| Pos | Variable | Label | Section | Values | Waves asked | W1 item | W2 item | W3 item | W4 item | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | panel\_id | Panel member ID | Administrative | CG-nnnnn | W1-W4 | - | - | - | - | Key with wave. Links to roster. |
| 2 | wave | Survey wave | Administrative | 1 = Fall 2022; 2 = Fall 2023; 3 = Fall 2024; 4 = Fall 2025 | W1-W4 | - | - | - | - |   |
| 3 | int\_date | Interview date | Administrative | YYYY-MM-DD | W1-W4 | - | - | - | - | Date the interview ended (partials: date of last activity). |
| 4 | mode | Interview mode | Administrative | 1 = Web; 2 = Phone | W1-W4 | - | - | - | - |   |
| 5 | complete | Interview completeness | Administrative | 1 = Complete; 2 = Partial | W1-W4 | - | - | - | - |   |
| 6 | lang | Interview language | Administrative | 1 = English; 2 = Spanish | W1-W4 | - | - | - | - |   |
| 7 | county | County where caregiver lives | A. Care situation | 11 = Boone; 57 = Hamilton; 59 = Hancock; 63 = Hendricks; 81 = Johnson; 97 = Marion; 109 = Morgan; 145 = Shelby; 999 = Outside service area | W1-W4 | Q1 | Q1 | Q1 | Q1 | Indiana county FIPS, no leading zeros. |
| 8 | cg\_status | Current caregiving status | A. Care situation | 1 = Currently caring, person lives in the community; 2 = Person has moved to a care facility; 3 = Person has died; 4 = Someone else has taken over the care | W1-W4 | Q2 | Q2 | Q2 | Q2 |   |
| 9 | cr\_relation | Care recipient is respondent's... | A. Care situation | 1 = Spouse or partner; 2 = Parent or parent-in-law; 3 = Adult child; 4 = Other relative; 5 = Friend or neighbor | W1-W4 | Q3 | Q3 | Q3 | Q3 |   |
| 10 | cr\_coreside | Care recipient lives with respondent | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q4 | Q4 | Q4 | Q4 | Asked if cg\_status = 1. |
| 11 | cr\_dementia | Care recipient has Alzheimer's or other dementia | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q5 | Q5 | Q5 | Q5 | Asked if cg\_status = 1 or 2. |
| 12 | care\_hours | Hours of care in a typical week | A. Care situation | 0-168 | W1-W4 | Q6 | Q6 | Q6 | Q6 | Asked if cg\_status = 1 or 2. |
| 13 | adl\_1 | Helps with: bathing or showering | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q7\_1 | Q7\_1 | Q7\_1 | Q7\_1 | Asked if cg\_status = 1 or 2. |
| 14 | adl\_2 | Helps with: dressing | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q7\_2 | Q7\_2 | Q7\_2 | Q7\_2 | Asked if cg\_status = 1 or 2. |
| 15 | adl\_3 | Helps with: eating | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q7\_3 | Q7\_3 | Q7\_3 | Q7\_3 | Asked if cg\_status = 1 or 2. |
| 16 | adl\_4 | Helps with: using the toilet | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q7\_4 | Q7\_4 | Q7\_4 | Q7\_4 | Asked if cg\_status = 1 or 2. |
| 17 | adl\_5 | Helps with: getting in or out of bed or a chair | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q7\_5 | Q7\_5 | Q7\_5 | Q7\_5 | Asked if cg\_status = 1 or 2. |
| 18 | adl\_6 | Helps with: walking across a room | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q7\_6 | Q7\_6 | Q7\_6 | Q7\_6 | Asked if cg\_status = 1 or 2. |
| 19 | iadl\_1 | Helps with: shopping | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q8\_1 | Q8\_1 | Q8\_1 | Q8\_1 | Asked if cg\_status = 1 or 2. |
| 20 | iadl\_2 | Helps with: preparing meals | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q8\_2 | Q8\_2 | Q8\_2 | Q8\_2 | Asked if cg\_status = 1 or 2. |
| 21 | iadl\_3 | Helps with: managing medications | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q8\_3 | Q8\_3 | Q8\_3 | Q8\_3 | Asked if cg\_status = 1 or 2. |
| 22 | iadl\_4 | Helps with: rides or transportation | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q8\_4 | Q8\_4 | Q8\_4 | Q8\_4 | Asked if cg\_status = 1 or 2. |
| 23 | iadl\_5 | Helps with: paying bills or managing money | A. Care situation | 0 = No; 1 = Yes | W1-W4 | Q8\_5 | Q8\_5 | Q8\_5 | Q8\_5 | Asked if cg\_status = 1 or 2. |
| 24 | burd\_01 | Strain: not enough time for yourself | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_1 | Q9\_1 | Q9\_1 | Q9\_1 | Section asked if cg\_status = 1 or 2. |
| 25 | burd\_02 | Strain: caregiving makes it hard to keep up with other duties | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_2 | Q9\_2 | Q9\_2 | Q9\_2 | Section asked if cg\_status = 1 or 2. |
| 26 | burd\_03 | Strain: angry or short-tempered around the person | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_3 | Q9\_3 | Q9\_3 | Q9\_3 | Section asked if cg\_status = 1 or 2. |
| 27 | burd\_04 | Strain: other family relationships have suffered | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_4 | Q9\_4 | Q9\_4 | Q9\_4 | Section asked if cg\_status = 1 or 2. |
| 28 | burd\_05 | Strain: tense when you are with the person | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_5 | Q9\_5 | Q9\_5 | Q9\_5 | Section asked if cg\_status = 1 or 2. |
| 29 | burd\_06 | Strain: your own health has suffered | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_6 | Q9\_6 | Q9\_6 | Q9\_6 | Section asked if cg\_status = 1 or 2. |
| 30 | burd\_07 | Strain: less privacy than you would like | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_7 | Q9\_7 | Q9\_7 | Q9\_7 | Section asked if cg\_status = 1 or 2. |
| 31 | burd\_08 | Strain: social life has suffered | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_8 | Q9\_8 | Q9\_8 | Q9\_8 | Section asked if cg\_status = 1 or 2. |
| 32 | burd\_09 | Strain: lost control of your life since caregiving began | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_9 | Q9\_9 | Q9\_9 | Q9\_9 | Section asked if cg\_status = 1 or 2. |
| 33 | burd\_10 | Strain: uncertain what to do for the person | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_10 | Q9\_10 | Q9\_10 | Q9\_10 | Section asked if cg\_status = 1 or 2. |
| 34 | burd\_11 | Strain: feel you should be doing more | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_11 | Q9\_11 | Q9\_11 | Q9\_11 | Section asked if cg\_status = 1 or 2. |
| 35 | burd\_12 | Strain: feel you could do a better job | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W4 | Q9\_12 | Q9\_12 | Q9\_12 | Q9\_12 | Section asked if cg\_status = 1 or 2. |
| 36 | svc\_respite | Used in past 12 months: respite care | C. Services | 0 = No; 1 = Yes | W1-W4 | Q10\_1 | Q10\_1 | Q10\_1 | Q10\_1 |   |
| 37 | svc\_meals | Used in past 12 months: home-delivered meals | C. Services | 0 = No; 1 = Yes | W1-W4 | Q10\_2 | Q10\_2 | Q10\_2 | Q10\_2 |   |
| 38 | svc\_transp | Used in past 12 months: transportation service | C. Services | 0 = No; 1 = Yes | W1-W4 | Q10\_3 | Q10\_3 | Q10\_3 | Q10\_3 |   |
| 39 | svc\_homecare | Used in past 12 months: home care aide | C. Services | 0 = No; 1 = Yes | W1-W4 | Q10\_4 | Q10\_4 | Q10\_4 | Q10\_4 |   |
| 40 | svc\_adultday | Used in past 12 months: adult day program | C. Services | 0 = No; 1 = Yes | W1-W4 | Q10\_5 | Q10\_5 | Q10\_5 | Q10\_5 |   |
| 41 | svc\_support | Used in past 12 months: caregiver support group | C. Services | 0 = No; 1 = Yes | W1-W4 | Q10\_6 | Q10\_6 | Q10\_6 | Q10\_6 |   |
| 42 | covid\_disrupt | COVID-19 disrupted care arrangements, past 12 months | C. Services | 1 = A great deal; 2 = Some; 3 = Not at all | W1-W2 | Q11 | Q11 | - | - |   |
| 43 | srh | Self-rated health | D. Health | 1 = Excellent; 2 = Very good; 3 = Good; 4 = Fair; 5 = Poor | W1-W4 | Q12 | Q12 | Q11 | Q11 |   |
| 44 | cesd\_01 | CES-D-10: bothered by things that usually don't bother me | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_1 | Q13\_1 | Q12\_1 | Q12\_1 | Stored as asked. |
| 45 | cesd\_02 | CES-D-10: trouble keeping my mind on what I was doing | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_2 | Q13\_2 | Q12\_2 | Q12\_2 | Stored as asked. |
| 46 | cesd\_03 | CES-D-10: felt depressed | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_3 | Q13\_3 | Q12\_3 | Q12\_3 | Stored as asked. |
| 47 | cesd\_04 | CES-D-10: everything I did was an effort | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_4 | Q13\_4 | Q12\_4 | Q12\_4 | Stored as asked. |
| 48 | cesd\_05 | CES-D-10: felt hopeful about the future | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_5 | Q13\_5 | Q12\_5 | Q12\_5 | Stored as asked. Positively worded; reversed only inside cesd\_sum. |
| 49 | cesd\_06 | CES-D-10: felt fearful | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_6 | Q13\_6 | Q12\_6 | Q12\_6 | Stored as asked. |
| 50 | cesd\_07 | CES-D-10: sleep was restless | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_7 | Q13\_7 | Q12\_7 | Q12\_7 | Stored as asked. |
| 51 | cesd\_08 | CES-D-10: was happy | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_8 | Q13\_8 | Q12\_8 | Q12\_8 | Stored as asked. Positively worded; reversed only inside cesd\_sum. |
| 52 | cesd\_09 | CES-D-10: felt lonely | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_9 | Q13\_9 | Q12\_9 | Q12\_9 | Stored as asked. |
| 53 | cesd\_10 | CES-D-10: could not get going | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W4 | Q13\_10 | Q13\_10 | Q12\_10 | Q12\_10 | Stored as asked. |
| 54 | lone\_1 | UCLA-3: lack companionship | D. Health | 1 = Hardly ever; 2 = Some of the time; 3 = Often | W2-W4 | - | Q14\_1 | Q13\_1 | Q13\_1 |   |
| 55 | lone\_2 | UCLA-3: feel left out | D. Health | 1 = Hardly ever; 2 = Some of the time; 3 = Often | W2-W4 | - | Q14\_2 | Q13\_2 | Q13\_2 |   |
| 56 | lone\_3 | UCLA-3: feel isolated from others | D. Health | 1 = Hardly ever; 2 = Some of the time; 3 = Often | W2-W4 | - | Q14\_3 | Q13\_3 | Q13\_3 |   |
| 57 | empstat | Employment status | E. Work and household | 1 = Full time; 2 = Part time; 3 = Unemployed, looking; 4 = Retired; 5 = Not working, not looking; 6 = Disabled, unable to work | W1-W4 | Q14 | Q15 | Q14 | Q14 |   |
| 58 | missed\_work | Work days missed for caregiving, past month | E. Work and household | 0-31 | W1-W4 | Q15 | Q16 | Q15 | Q15 | Asked if empstat = 1 or 2. |
| 59 | hhinc7 | Household income before taxes, last year | E. Work and household | 1 = Under \$15,000; 2 = \$15,000-24,999; 3 = \$25,000-34,999; 4 = \$35,000-49,999; 5 = \$50,000-74,999; 6 = \$75,000-99,999; 7 = \$100,000 or more | W1-W4 | Q16 | Q17 | Q16 | Q16 |   |

… (8 more rows in the original file)

**Sheet: Roster file**

| Pos | Variable | Label | Values | Notes |
|---|---|---|---|---|
| 1 | panel\_id | Panel member ID | CG-nnnnn | Key. 1nnnn = 2022 baseline, 3nnnn = 2024 refresh sample. One row per person ever enrolled. |
| 2 | alt\_id | Retired ID for the same person | CG-nnnnn or blank | Filled when someone enrolled twice. The retired ID has no row of its own. |
| 3 | cohort | Wave at which the person entered the panel | 1 = W1 baseline; 3 = W3 refresh |   |
| 4 | enroll\_date | Enrollment date | YYYY-MM-DD |   |
| 5 | recruit\_src | Recruitment source | 1 = Agency client file; 2 = Agency caregiver class or support group; 3 = Referral from clinic or partner; 4 = Community outreach (events, libraries, churches) |   |
| 6 | birth\_yr | Birth year | YYYY |   |
| 7 | birth\_mo | Birth month | 1-12 |   |
| 8 | gender | Gender | 1 = Female; 2 = Male; 3 = Nonbinary or another gender |   |
| 9 | race\_eth | Race and ethnicity | 1 = White, not Hispanic; 2 = Black, not Hispanic; 3 = Hispanic, any race; 4 = Asian, not Hispanic; 5 = Another race or more than one race, not Hispanic |   |
| 10 | educ | Education at enrollment | 1 = Less than high school; 2 = High school or GED; 3 = Some college or associate degree; 4 = Bachelor's degree; 5 = Graduate or professional degree |   |
| 11 | resp\_w1 | Outcome, wave 1 | -1 = Not yet enrolled; 0 = Enrolled, not released this wave; 1 = Complete; 2 = Partial; 3 = No interview (not reached, break-off, unable, language); 4 = Refused or withdrew; 5 = Panel member died; 6 = Moved out of Indiana | See conventions, section 5. |
| 12 | resp\_w2 | Outcome, wave 2 | -1 = Not yet enrolled; 0 = Enrolled, not released this wave; 1 = Complete; 2 = Partial; 3 = No interview (not reached, break-off, unable, language); 4 = Refused or withdrew; 5 = Panel member died; 6 = Moved out of Indiana | See conventions, section 5. |
| 13 | resp\_w3 | Outcome, wave 3 | -1 = Not yet enrolled; 0 = Enrolled, not released this wave; 1 = Complete; 2 = Partial; 3 = No interview (not reached, break-off, unable, language); 4 = Refused or withdrew; 5 = Panel member died; 6 = Moved out of Indiana | See conventions, section 5. |
| 14 | resp\_w4 | Outcome, wave 4 | -1 = Not yet enrolled; 0 = Enrolled, not released this wave; 1 = Complete; 2 = Partial; 3 = No interview (not reached, break-off, unable, language); 4 = Refused or withdrew; 5 = Panel member died; 6 = Moved out of Indiana | See conventions, section 5. |
| 15 | n\_waves | Number of waves with an interview | 0-4 | Counts resp\_w = 1 or 2. |
| 16 | first\_wave | First wave with an interview | 0 = None; 1-4 |   |
| 17 | last\_wave | Most recent wave with an interview | 0 = None; 1-4 |   |
| 18 | panel\_status | Status after the latest wave | 1 = Active; 2 = Withdrawn; 3 = Deceased; 4 = Retired (no interview two waves running); 5 = Ineligible (moved out of Indiana) | See conventions, section 5. |

**Sheet: Missing codes**

| Code | Meaning | Use |
|---|---|---|
| -1 | Does not apply | Question or section skipped by design for this person |
| -3 | Not reached | Partial interview ended before this section |
| -4 | Cannot be computed | Derived variables only: too many inputs missing |
| -5 | Not asked in this wave | Every row of a wave that did not carry the item |
| -7 | Refused | Also used in the roster when an enrollment question was left blank |
| -8 | Don't know |   |
| -9 | No answer | Web question shown and left blank |

**Sheet: Wave counts**

| Count | W1 | W2 | W3 | W4 |
|---|---|---|---|---|
| Field start | 2022-09-12 | 2023-09-11 | 2024-09-09 | 2025-09-15 |
| Field end | 2022-11-18 | 2023-11-17 | 2024-11-15 | 2025-11-21 |
| Panel members enrolled to date | 1204 | 1204 | 1413 | 1413 |
| Released to field | 1204 | 1204 | 1336 | 1182 |
| Complete | 1175 | 941 | 1021 | 946 |
| Partial | 29 | 34 | 38 | 29 |
| No interview | 0 | 152 | 187 | 138 |
| Refused or withdrew | 0 | 47 | 59 | 49 |
| Panel member died | 0 | 12 | 12 | 9 |
| Moved out of Indiana | 0 | 18 | 19 | 11 |
| Interviews by web | 813 | 656 | 714 | 656 |
| Interviews by phone | 391 | 319 | 345 | 319 |
| Rows in long file | 1204 | 975 | 1059 | 975 |

**Sheet: Version history**

| Version | Date | By | Long file (rows x cols) | Roster rows | What changed |
|---|---|---|---|---|---|
| 1.0 | 2023-01-20 | R. Hudson | 1204 x 63 | 1204 | First release. Wave 1. |
| 2.0 | 2023-12-14 | R. Hudson | 2179 x 67 | 1204 | Added W2. New items lone\_1 to lone\_3 and lone\_sum, set to -5 for W1. |
| 3.0 | 2024-12-16 | R. Hudson | 3238 x 67 | 1413 | Added W3 and the 2024 refresh sample (209 people, IDs 3nnnn). Three refresh enrollees were already in the panel: CG-30044, CG-30121 and CG-30187 retired to alt\_id. covid\_disrupt dropped from the survey, set to -5 for W3. |
| 4.0 | 2025-12-18 | R. Hudson | 4213 x 67 | 1413 | Added W4. No new or dropped items. |
| 4.1 | 2026-02-11 | R. Hudson | 4213 x 67 | 1413 | Corrected cr\_relation labels in this codebook (codes 4 and 5 were reversed). Data unchanged. |

## CGP\_database\_conventions.pdf

[Open the file](inputs/CGP_database_conventions.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Caregiver Panel database conventions
White River Council on Aging, Research & Evaluation. Randy Hudson, revised August 2026.
1. Files and versions
The database is three files that always go out together with the same version number: the long file (one
row per interview), the roster (one row per person ever enrolled) and the codebook.
•
A new wave takes the next whole number (v3.0, v4.0). Fixes between waves take a decimal (v4.1).
•
Names: cgp_long_W1-Wn_vX.csv, cgp_roster_vX.csv, CGP_codebook_vX.xlsx.
•
CSV files are UTF-8, comma separated, one header row. Sort the long file by panel_id and wave, the
roster by panel_id. Codes are plain numbers. No blanks, except alt_id in the roster.
•
Adding a wave does not change any value already released for earlier waves.
2. Which interviews go in
•
Complete: finished through Section E. Partial: finished Section B but not Section E. Anything shorter is
a break-off and stays out.
•
One interview per person per wave. A complete beats a partial and a partial beats a break-off. Between
two at the same level, keep the one that ended first.
•
Previews and test records stay out.
•
Apply the ID corrections in the field log before choosing between records.
•
If someone withdraws and asks for a wave to be removed, that wave's interview stays out. Earlier
waves stay in.
3. Variables
•
Released names and codes do not change. New data are recoded to fit them.
•
If answer options change, keep the old variable in its old codes and put the new detail in a second
variable with the wave as suffix (for example, _w5).
•
Items are stored as asked. Any reversing happens inside the score.
•
New columns go to the right of the last existing column, in questionnaire order. Earlier waves get -5.
Items dropped from the survey stay in the file and get -5 from then on.
•
Derived variables are recomputed for the new wave by the rules in the codebook.
4. Missing codes
The codes are listed in the codebook. Where more than one could apply, use the first that fits: -5 (not
asked in this wave), -3 (not reached), -1 (does not apply), then -7, -8 or -9. A score whose items are all -5,
all -3 or all -1 takes that code. Otherwise follow the minimum number of items in the codebook, and use -4
if it is not met.

--- page 2 of 2 ---
5. Roster
Add one resp_w column per wave, after the last one. Code it from the final disposition in the field log:
Final disposition (AAPOR)
resp_w
1.1 Complete
1
1.2 Partial
2
2.12 Break-off; 2.20 Non-contact; 2.32 Physically or mentally unable; 2.33 Language
3
2.11 Refusal
4
2.31 Deceased (panel member)
5
4.1 Out of sample: moved out of Indiana
6
Enrolled, not released this wave
0
Not yet enrolled
-1
People enrolled for a refresh sample join the roster whether or not they were interviewed. Their cohort is
the wave they were recruited for.
If a new enrollee turns out to be in the panel already, keep the original ID and the original enrollment
details, put the new ID in alt_id, and give the person one outcome for the wave, the better of the two.
panel_status after each wave:
•
2 Withdrawn if the outcome is 4, 3 Deceased if 5, 5 Ineligible if 6. These are final.
•
4 Retired if the outcome is 3 in two waves running. Retired members are not released again, but one
who comes back and completes an interview returns to 1 Active.
•
1 Active otherwise.
Update n_waves, first_wave and last_wave at the same time.
6. Identifiers
Names, phone numbers, email addresses, interviewer initials and survey-platform response IDs stay out of
all three files. panel_id is CG- plus the five-digit number.
7. Codebook
Every column in the two data files has a row in the codebook, in file order. For a new wave, add the web
item numbers, the waves asked, any new values, the Wave counts column and a Version history row.
Survey weights are kept in a separate file by Igor Day and are not part of this database.
```

## W5\_field\_log\_final.xlsx

[Open the file](inputs/W5_field_log_final.xlsx) · Excel workbook, 56 KB

**Sheet: Final dispositions**

| Case ID | Sample | First contact | Attempts | Final disp | Disp date | Interview from | Note |
|---|---|---|---|---|---|---|---|
| 10002 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-26 | Web |   |
| 10003 | Panel | 2026-09-14 | 12 | 2.20 | 2026-11-13 |   |   |
| 10004 | Panel | 2026-09-14 | 12 | 2.20 | 2026-11-18 |   |   |
| 10005 | Panel | 2026-09-14 | 4 | 1.1 | 2026-10-24 | Phone |   |
| 10010 | Panel | 2026-09-14 | 2 | 1.1 | 2026-09-15 | Web |   |
| 10012 | Panel | 2026-09-14 | 7 | 2.11 | 2026-10-09 |   |   |
| 10013 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-26 | Web |   |
| 10014 | Panel | 2026-09-14 | 5 | 1.1 | 2026-11-03 | Phone |   |
| 10015 | Panel | 2026-09-14 | 7 | 1.1 | 2026-10-17 | Phone |   |
| 10020 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-29 | Web |   |
| 10021 | Panel | 2026-09-14 | 2 | 1.1 | 2026-09-26 | Web |   |
| 10022 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-22 | Web |   |
| 10023 | Panel | 2026-09-14 | 6 | 1.1 | 2026-10-06 | Phone |   |
| 10024 | Panel | 2026-09-14 | 7 | 1.1 | 2026-11-07 | Phone |   |
| 10025 | Panel | 2026-09-14 | 12 | 2.20 | 2026-11-11 |   |   |
| 10026 | Panel | 2026-09-14 | 12 | 2.20 | 2026-11-16 |   |   |
| 10028 | Panel | 2026-09-14 | 6 | 1.1 | 2026-11-07 | Phone |   |
| 10029 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-14 | Web |   |
| 10030 | Panel | 2026-09-14 | 7 | 1.1 | 2026-11-17 | Phone |   |
| 10033 | Panel | 2026-09-14 | 2 | 1.1 | 2026-10-05 | Web |   |
| 10034 | Panel | 2026-09-14 | 2 | 1.1 | 2026-09-17 | Web |   |
| 10036 | Panel | 2026-09-14 | 2 | 1.1 | 2026-09-19 | Web |   |
| 10037 | Panel | 2026-09-14 | 2 | 1.1 | 2026-09-14 | Web |   |
| 10038 | Panel | 2026-09-14 | 2 | 1.1 | 2026-09-14 | Web |   |
| 10039 | Panel | 2026-09-14 | 4 | 1.1 | 2026-10-14 | Phone |   |
| 10040 | Panel | 2026-09-14 | 12 | 2.20 | 2026-11-19 |   |   |
| 10041 | Panel | 2026-09-14 | 1 | 1.1 | 2026-10-06 | Web |   |
| 10043 | Panel | 2026-09-14 | 8 | 2.12 | 2026-10-18 |   | stopped after Section A |
| 10044 | Panel | 2026-09-14 | 7 | 1.1 | 2026-11-14 | Phone |   |
| 10045 | Panel | 2026-09-14 | 7 | 1.1 | 2026-10-07 | Phone |   |
| 10046 | Panel | 2026-09-14 | 2 | 1.1 | 2026-10-02 | Web |   |
| 10047 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-21 | Web |   |
| 10052 | Panel | 2026-09-14 | 2 | 1.1 | 2026-10-31 | Web |   |
| 10054 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-17 | Web |   |
| 10055 | Panel | 2026-09-14 | 9 | 1.1 | 2026-11-20 | Phone |   |
| 10056 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-25 | Web |   |
| 10057 | Panel | 2026-09-14 | 6 | 1.1 | 2026-11-17 | Phone |   |
| 10058 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-17 | Web |   |
| 10059 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-19 | Web |   |
| 10060 | Panel | 2026-09-14 | 7 | 1.1 | 2026-10-06 | Phone |   |
| 10061 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-20 | Web |   |
| 10062 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-17 | Web |   |
| 10064 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-24 | Web |   |
| 10065 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-29 | Web |   |
| 10066 | Panel | 2026-09-14 | 8 | 1.1 | 2026-10-07 | Phone |   |
| 10067 | Panel | 2026-09-14 | 3 | 1.1 | 2026-10-17 | Phone |   |
| 10068 | Panel | 2026-09-14 | 8 | 2.12 | 2026-10-03 |   | stopped after Section A |
| 10069 | Panel | 2026-09-14 | 8 | 1.1 | 2026-10-31 | Phone |   |
| 10070 | Panel | 2026-09-14 | 3 | 1.1 | 2026-09-20 | Web |   |
| 10071 | Panel | 2026-09-14 | 3 | 1.1 | 2026-10-22 | Web |   |
| 10072 | Panel | 2026-09-14 | 9 | 1.1 | 2026-10-24 | Phone | started on web, finished by phone |
| 10074 | Panel | 2026-09-14 | 4 | 1.1 | 2026-11-06 | Phone |   |
| 10077 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-25 | Web |   |
| 10078 | Panel | 2026-09-14 | 2 | 1.1 | 2026-10-04 | Web |   |
| 10080 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-19 | Web |   |
| 10082 | Panel | 2026-09-14 | 12 | 2.20 | 2026-11-13 |   |   |
| 10083 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-30 | Web |   |
| 10084 | Panel | 2026-09-14 | 7 | 2.12 | 2026-11-15 |   |   |
| 10085 | Panel | 2026-09-14 | 1 | 1.1 | 2026-09-14 | Web |   |

… (1,177 more rows in the original file)

**Sheet: ID issues**

| Logged | Case ID(s) | What happened | What to do |
|---|---|---|---|
| 2026-09-21 | 10311 / 10312 | Mr. and Mrs. Hendrix opened each other's email link. She called to tell us. Both finished on web. | Swap the two IDs on the web records. |
| 2026-10-02 | 10777 | Did the web survey 9/22. Emailed 10/2 asking to leave the study and have this year's answers taken out. Confirmed by phone. Fine with us keeping earlier years. | Withdrawn. Remove W5 interview. Dispo changed to 2.11. |
| 2026-10-09 | 50017 / 10268 | New enrollee is already a panel member. Finished as 50017. Nobody ever picked up at the old number. | Same person. Use 10268, retire 50017. |
| 2026-10-14 | 10590 | New cell number. | Contact system updated. Nothing to do in the data. |
| 2026-10-21 | 50133 / 10912 | New enrollee is already a panel member. Did the web survey as 50133 on 9/18, then we reached the old number and did it again by phone 10/20. | Same person. Use 10912, retire 50133. |
| 2026-10-29 | 10834 / 10843 | Phone system was down 10/28. Liam did 10834 on paper and it was keyed later under 0010843. 10843 did her own on web 9/19. | Phone record dated 10/28 under 0010843 belongs to 10834. |
| 2026-11-04 | 50039 / 10542 | New enrollee is already a panel member. Did it by phone 10/15 under the old ID and by web 11/4 under the new one. | Same person. Use 10542, retire 50039. |
| 2026-11-12 | 50058 / 10968 | New enrollee was in the panel before. We had dropped the old ID after two years of no answer, so it was not released this fall. | Same person. Use 10968, retire 50058. |
| 2026-11-20 | 50102 / 10704 | New enrollee is already a panel member. Finished as 50102, old ID never reached. | Same person. Use 10704, retire 50102. |

**Sheet: Refresh enrollment**

| ID assigned | Enrolled | Last name | First name | Born (mo/yr) | Gender | Race/ethnicity (check all) | Education | How they came to us | Taken by | Consent on file |
|---|---|---|---|---|---|---|---|---|---|---|
| 50001 | 2026-08-10 | Richardson | Brenda | 08/1942 | Female | White | Associate degree | Agency client file | J. Spencer | Y |
| 50002 | 2026-08-21 | Woods | Yolanda | (left blank) | Female | Black or African American | Master's degree | Agency client file | L. Bishop | Y |
| 50003 | 2026-07-31 | Johnson | Rosa | 04/1965 | Female | White | Associate degree | Agency client file | L. Bishop | Y |
| 50004 | 2026-08-28 | Rivera | Beth | 08/1950 | Female | White | GED | Agency client file | L. Bishop | Y |
| 50005 | 2026-07-31 | Keller | Joyce | 12/1967 | Female | Black or African American | Bachelor's degree | Agency support group | L. Bishop | Y |
| 50006 | 2026-07-21 | Sanders | Deborah | 09/1965 | Female | White | Professional or doctoral degree | Referred by partner agency | J. Spencer | Y |
| 50007 | 2026-08-28 | Cruz | Carmen | 05/1967 | Female | Hispanic or Latino; White | Associate degree | Church visit | L. Bishop | Y |
| 50008 | 2026-07-21 | Fisher | Reginald | 08/1959 | Male | Black or African American | High school diploma | Referred by clinic | L. Bishop | Y |
| 50009 | 2026-07-14 | Riley | Kimberly | 10/1964 | Female | White | Some college, no degree | Agency client file | L. Bishop | Y |
| 50010 | 2026-07-21 | Jennings | Jerome | 03/1945 | Male | White | Some college, no degree | Agency client file | J. Spencer | Y |
| 50011 | 2026-07-17 | Evans | Steven | 01/1953 | Male | White | Associate degree | Referred by clinic | J. Spencer | Y |
| 50012 | 2026-08-07 | Turner | Laura | 05/1958 | Female | White | GED | Library table | L. Bishop | Y |
| 50013 | 2026-08-07 | Long | Kimberly | 05/1949 | Female | White | High school diploma | Library table | L. Bishop | Y |
| 50014 | 2026-07-15 | Morris | Douglas | 03/1958 | Male | White | GED | Referred by clinic | J. Spencer | Y |
| 50015 | 2026-09-03 | Fox | Beth | 06/1952 | Female | White | Associate degree | Referred by partner agency | L. Bishop | Y |
| 50016 | 2026-08-10 | Peters | Latoya | 06/1958 | (left blank) | White | Some college, no degree | Caregiver class | L. Bishop | Y |
| 50017 | 2026-07-24 | Hayes | Karen | 08/1949 | Female | (left blank) | Associate degree | Agency support group | J. Spencer | Y |
| 50018 | 2026-07-16 | Warren | Maria | 01/1976 | Female | White | Associate degree | Referred by partner agency | J. Spencer | Y |
| 50019 | 2026-07-31 | Powell | Laura | 06/1972 | Female | White | Bachelor's degree | Agency client file | J. Spencer | Y |
| 50020 | 2026-07-13 | May | Luis | 02/1942 | Male | Black or African American | Bachelor's degree | Referred by partner agency | L. Bishop | Y |
| 50021 | 2026-08-21 | Wheeler | Sandra | 08/1950 | Female | Black or African American | GED | Caregiver class | J. Spencer | Y |
| 50022 | 2026-08-12 | Ferguson | Rosa | 05/1969 | Female | White | Less than high school | Agency client file | J. Spencer | Y |
| 50023 | 2026-09-02 | Howard | Deborah | 04/1956 | Female | White | Bachelor's degree | Agency client file | L. Bishop | Y |
| 50024 | 2026-08-07 | White | Sandra | 02/1961 | Female | White | Bachelor's degree | Agency support group | L. Bishop | Y |
| 50025 | 2026-07-24 | Woods | Dale | 02/1965 | Male | Native Hawaiian or Pacific Islander | Master's degree | Referred by clinic | L. Bishop | Y |
| 50026 | 2026-07-20 | Russell | Reginald | 11/1964 | Male | White | Less than high school | Library table | L. Bishop | Y |
| 50027 | 2026-07-27 | Thompson | Laura | 08/1958 | Female | White | Less than high school | Referred by clinic | L. Bishop | Y |
| 50028 | 2026-07-31 | Johnson | Kathleen | 01/1964 | Female | White | Associate degree | Agency client file | L. Bishop | Y |
| 50029 | 2026-09-02 | Russell | Renee | --/1966 | Female | White | High school diploma | Referred by clinic | L. Bishop | Y |
| 50030 | 2026-08-04 | Jennings | Beth | 07/1964 | Female | White | High school diploma | Agency support group | L. Bishop | Y |
| 50031 | 2026-07-24 | Parker | Kimberly | 09/1956 | Female | Asian | Bachelor's degree | Caregiver class | L. Bishop | Y |
| 50032 | 2026-07-30 | Hunt | Diane | 12/1967 | Female | White | GED | Agency support group | J. Spencer | Y |
| 50033 | 2026-07-27 | Martin | Ana | 02/1957 | Female | White | GED | Referred by partner agency | L. Bishop | Y |
| 50034 | 2026-07-24 | Reynolds | Pamela | 06/1956 | Female | Black or African American | Bachelor's degree | Agency client file | L. Bishop | Y |
| 50035 | 2026-08-21 | Warren | Lisa | 02/1961 | Female | White | Associate degree | Agency client file | L. Bishop | Y |
| 50036 | 2026-07-13 | Lopez | Sharon | 10/1962 | Female | White | Associate degree | Agency client file | L. Bishop | Y |
| 50037 | 2026-07-24 | Torres | Guadalupe | 05/1942 | Female | Hispanic or Latino; White | Bachelor's degree | Agency client file | L. Bishop | Y |
| 50038 | 2026-07-15 | May | Richard | 10/1966 | Male | White | Bachelor's degree | Referred by partner agency | L. Bishop | Y |
| 50039 | 2026-07-31 | Gibson | Douglas | 01/1962 | Male | Black or African American | Bachelor's degree | Church visit | J. Spencer | Y |
| 50040 | 2026-07-22 | Parker | Rosa | 06/1953 | Female | Black or African American | Bachelor's degree | Agency support group | L. Bishop | Y |
| 50041 | 2026-08-19 | Martin | Angela | 08/1964 | (left blank) | White | High school diploma | Library table | J. Spencer | Y |
| 50042 | 2026-07-24 | Morales | Ana | 07/1956 | Female | Hispanic or Latino; White | GED | Agency client file | L. Bishop | Y |
| 50043 | 2026-08-07 | Flores | Teresa | 10/1945 | Female | Hispanic or Latino | Some college, no degree | Agency client file | L. Bishop | Y |
| 50044 | 2026-08-04 | Marshall | Gail | 10/1960 | Female | White | Less than high school | Agency client file | J. Spencer | Y |
| 50045 | 2026-07-17 | Torres | Guadalupe | --/1973 | Female | Hispanic or Latino | Some college, no degree | Agency client file | L. Bishop | Y |
| 50046 | 2026-07-16 | Lawson | Roger | 07/1949 | Male | White | Less than high school | Health fair | J. Spencer | Y |
| 50047 | 2026-08-07 | Butler | Theresa | 03/1956 | Female | White | Less than high school | Referred by partner agency | J. Spencer | Y |
| 50048 | 2026-08-25 | Evans | Gail | 11/1968 | Female | White | High school diploma | Agency client file | L. Bishop | Y |
| 50049 | 2026-07-24 | Ferguson | Sharon | 01/1966 | Female | Black or African American | Bachelor's degree | Agency client file | L. Bishop | Y |
| 50050 | 2026-08-14 | Adams | Kathleen | 07/1965 | Female | White | GED | Referred by clinic | J. Spencer | Y |
| 50051 | 2026-08-14 | Gomez | Carmen | 02/1962 | Female | Hispanic or Latino; White | Some college, no degree | Referred by clinic | L. Bishop | Y |
| 50052 | 2026-08-20 | Mills | Amy | 07/1968 | Female | White | GED | Referred by clinic | J. Spencer | Y |
| 50053 | 2026-08-11 | Watson | Tonya | 04/1960 | Female | White | Bachelor's degree | Agency client file | L. Bishop | Y |
| 50054 | 2026-07-30 | Griffin | Lorraine | 08/1961 | Female | White | GED | Health fair | J. Spencer | Y |
| 50055 | 2026-07-17 | Watson | Kimberly | 01/1954 | Female | White | Some college, no degree | Caregiver class | J. Spencer | Y |
| 50056 | 2026-07-31 | Gomez | Barbara | 02/1950 | Female | White | Some college, no degree | Caregiver class | L. Bishop | Y |
| 50057 | 2026-08-21 | Turner | Kathleen | 02/1958 | Female | Black or African American | Bachelor's degree | Referred by partner agency | L. Bishop | Y |
| 50058 | 2026-08-12 | McCoy | Ana | 12/1969 | Female | Black or African American | High school diploma | Caregiver class | L. Bishop | Y |
| 50059 | 2026-08-20 | Jennings | Tamika | 01/1965 | Female | White | Bachelor's degree | Health fair | L. Bishop | Y |

… (117 more rows in the original file)

## W5\_phone\_export\_2026-11-23.csv

[Open the file](inputs/W5_phone_export_2026-11-23.csv) · CSV table, 55 KB

| CASEID | INTDATE | ENDTIME | INTVR | LNAME | FNAME | PHONE | LANG | MINUTES | LASTSEC | A1 | A2 | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0030155 | 10022026 | 1437 | JSP | Howard | Patricia | 317-555-0154 | 1 | 2 | N |   |   |   |   |   |   |
| 0010665 | 10052026 | 1029 | JSP | Gomez | Carmen | 317-555-0149 | 1 | 29 | E | 1 | 1 | 1 | 1 | 1 | 7 |
| 0010925 | 10052026 | 1203 | JSP | Price | Beth | 317-555-0128 | 1 | 22 | E | 6 | 4 | 2 |   |   |   |
| 0050010 | 10052026 | 1330 | MKO | Jennings | Jerome | 317-555-0120 | 1 | 22 | E | 6 | 1 | 2 | 2 | 1 | 5 |
| 0010863 | 10052026 | 1508 | JSP | McCoy | Charles | 317-555-0119 | 1 | 27 | E | 6 | 1 | 2 | 1 | 2 | 6 |
| 0011137 | 10052026 | 1652 | JSP | Mills | Carlos | 317-555-0113 | 1 | 25 | E | 8 | 4 | 2 |   |   |   |
| 0011020 | 10052026 | 2039 | LBI | Butler | Kathleen | 317-555-0131 | 1 | 23 | E | 7 | 4 | 2 |   |   |   |
| 0010344 | 10062026 | 1028 | JSP | Gibson | Larry | 317-555-0169 | 1 | 35 | E | 5 | 1 | 2 | 1 | 1 | 6 |
| 0010023 | 10062026 | 1029 | JSP | Wagner | Gail | 317-555-0174 | 1 | 31 | E | 6 | 4 | 5 |   |   |   |
| 0010094 | 10062026 | 1305 | MKO | Jordan | Rosa | 317-555-0102 | 1 | 30 | E | 1 | 1 | 2 | 2 | 1 | 3 |
| 0050038 | 10062026 | 1325 | TRW | May | Richard | 317-555-0140 | 1 | 22 | E | 2 | 1 | 2 | 2 | 1 | 5 |
| 0030006 | 10062026 | 1352 | JSP | Robinson | Guadalupe | 317-555-0174 | 1 | 28 | E | 5 | 1 | 1 | 1 | 2 | 9 |
| 0010060 | 10062026 | 1543 | JSP | Ramirez | José | 317-555-0116 | 2 | 33 | E | 6 | 1 | 1 | 1 | 2 | 6 |
| 0030093 | 10062026 | 1922 | JSP | Holland | Marsha | 317-555-0106 | 1 | 23 | E | 1 | 1 | 4 | 1 | 2 | 7 |
| 0010356 | 10062026 | 2028 | JSP | Walker | Rosa | 317-555-0112 | 1 | 17 | E | 6 | 1 | 1 | 1 | 2 | 4 |
| 0010045 | 10072026 | 0913 | JSP | Weaver | Lorraine | 317-555-0182 | 1 | 32 | E | 7 | 1 | 2 | 1 | 1 | 7 |
| 0010669 | 10072026 | 0944 | TRW | Hill | Laura | 317-555-0178 | 1 | 29 | E | 6 | 4 | 4 |   |   |   |
| 0010338 | 10072026 | 1324 | LBI | Grant | Kimberly | 317-555-0151 | 1 | 27 | E | 6 | 1 | 4 | 2 | 1 | 6 |
| 0010574 | 10072026 | 1335 | JSP | Riley | Connie | 317-555-0147 | 1 | 19 | E | 2 | 1 | 3 | 1 | 1 | 4 |
| 0010066 | 10072026 | 1433 | TRW | McCoy | Brenda | 317-555-0158 | 1 | 18 | E | 6 | 2 | 4 |   | 2 | 4 |
| 0010236 | 10072026 | 1532 | TRW | Rogers | Barbara | 317-555-0137 | 1 | 27 | E | 7 | 1 | 2 | 1 | 1 | 7 |
| 0010980 | 10072026 | 1633 | JSP | Brooks | Keisha | 317-555-0103 | 1 | 32 | E | 6 | 1 | 3 | 1 | 1 | 7 |
| 0010829 | 10072026 | 1742 | LBI | Flores | David | 317-555-0154 | 1 | 39 | E | 2 | 1 | 1 | 2 | 1 | 3 |
| 0010228 | 10072026 | 1803 | LBI | Sanders | Thomas | 317-555-0168 | 1 | 39 | E | 6 | 4 | 1 |   |   |   |
| 0010564 | 10072026 | 1847 | JSP | Stone | Lisa | 317-555-0189 | 1 | 29 | E | 6 | 1 | 1 | 1 | 2 | 6 |
| 0010215 | 10082026 | 1115 | JSP | Perez | Andre | 317-555-0113 | 1 | 32 | E | 6 | 4 | 2 |   |   |   |
| 0030188 | 10082026 | 1252 | JSP | Carter | Theresa | 317-555-0168 | 1 | 22 | E | 8 | 4 | 3 |   |   |   |
| 0010622 | 10082026 | 1311 | LBI | Kelley | Marsha | 317-555-0116 | 1 | 30 | E | 2 | 1 | 1 | 2 | 1 | 5 |
| 0030173 | 10082026 | 1451 | JSP | Wright | Connie | 317-555-0146 | 1 | 24 | E | 6 | 4 | 1 |   |   |   |
| 0050056 | 10082026 | 1656 | LBI | Gomez | Barbara | 317-555-0131 | 1 | 31 | E | 6 | 1 | 2 | 1 | 2 | 5 |
| 0010982 | 10092026 | 0958 | MKO | Long | John | 317-555-0186 | 1 | 28 | E | 4 | 1 | 1 | 1 | 2 | 5 |
| 0030195 | 10092026 | 1653 | JSP | Nichols | Theresa | 317-555-0158 | 1 | 30 | E | 6 | 1 | 2 | 2 | 1 | 4 |
| 0030018 | 10092026 | 1734 | MKO | Stewart | Michelle | 317-555-0192 | 1 | 24 | E | 5 | 4 | 1 |   |   |   |
| 0050170 | 10102026 | 1001 | MKO | Crawford | David | 317-555-0123 | 1 | 27 | E | 7 | 1 | 2 | 1 | 2 | 7 |
| 0050096 | 10102026 | 1054 | MKO | Ramirez | Carol | 317-555-0108 | 1 | 27 | E | 5 | 1 | 2 | 2 | 1 | 6 |
| 0030027 | 10102026 | 1140 | JSP | Howard | Guadalupe | 317-555-0103 | 1 | 18 | E | 4 | 1 | 2 | 2 | 8 | 7 |
| 0030157 | 10102026 | 1147 | MKO | McCoy | Bruce | 317-555-0112 | 1 | 30 | E | 6 | 5 | 1 |   |   |   |
| 0010887 | 10102026 | 1310 | LBI | Riley | Yolanda | 317-555-0191 | 1 | 43 | E | 6 | 4 | 1 |   |   |   |
| 0050135 | 10102026 | 1352 | JSP | Martínez | Teresa | 317-555-0171 | 1 | 16 | E | 1 | 1 | 2 | 1 | 2 | 7 |
| 0010591 | 10102026 | 1417 | MKO | Fox | Beth | 317-555-0172 | 1 | 31 | E | 4 | 1 | 4 | 2 | 2 | 7 |
| 0030202 | 10102026 | 1445 | MKO | Reed | Guadalupe | 317-555-0135 | 1 | 28 | E | 7 | 1 | 2 | 2 | 1 | 7 |
| 0010867 | 10102026 | 1453 | LBI | Rogers | Reginald | 317-555-0140 | 1 | 20 | E | 7 | 4 | 2 |   |   |   |
| 0050105 | 10102026 | 1559 | JSP | Flores | Rosa | 317-555-0184 | 2 | 25 | E | 5 | 1 | 2 | 2 | 2 | 5 |
| 0030096 | 10102026 | 1729 | LBI | Beck | Deborah | 317-555-0194 | 1 | 28 | E | 2 | 1 | 1 | 1 | 1 | 7 |
| 0010684 | 10102026 | 1907 | LBI | Holland | Jerome | 317-555-0164 | 1 | 34 | E | 6 | 5 | 1 |   |   |   |
| 0050100 | 10102026 | 2011 | LBI | Moore | Dale | 317-555-0189 | 1 | 18 | E | 6 | 1 | 1 | 1 | 2 | 3 |
| 0010453 | 10102026 | 2054 | LBI | Myers | Reginald | 317-555-0176 | 1 | 22 | E | 5 | 5 | 2 |   |   |   |
| 0010797 | 10122026 | 1452 | MKO | Ellis | Patricia | 317-555-0106 | 1 | 32 | E | 8 | 1 | 1 | 1 | 2 | 5 |
| 0050015 | 10122026 | 1519 | LBI | Fox | Beth | 317-555-0167 | 1 | 22 | E | 2 | 1 | 3 | 2 | 1 | 4 |
| 0030017 | 10132026 | 1002 | TRW | Walker | Teresa | 317-555-0177 | 1 | 22 | E | 2 | 4 | 2 |   |   |   |
| 0011153 | 10132026 | 1322 | LBI | Morales | Carmen | 317-555-0166 | 1 | 19 | E | 6 | 4 | 2 |   |   |   |
| 0050069 | 10132026 | 1559 | MKO | Dixon | Jerome | 317-555-0122 | 1 | 23 | D | 6 | 1 | 4 | 2 | 2 | 3 |
| 0010566 | 10132026 | 1836 | LBI | Rodriguez | Yolanda | 317-555-0147 | 1 | 21 | E | 1 | 1 | 1 | 1 | 1 | 5 |
| 0010172 | 10132026 | 1839 | LBI | Barnes | Cynthia | 317-555-0186 | 1 | 22 | E | 2 | 5 | 2 |   |   |   |
| 0010790 | 10132026 | 1944 | JSP | Palmer | Tamika | 317-555-0152 | 1 | 20 | E | 5 | 4 | 2 |   |   |   |
| 0010192 | 10132026 | 2027 | LBI | Johnson | Charles | 317-555-0128 | 1 | 28 | E | 6 | 1 | 2 | 1 | 1 | 6 |
| 0010900 | 10132026 | 2058 | LBI | Wood | Linda | 317-555-0160 | 1 | 18 | E | 2 | 4 | 2 |   |   |   |
| 0010039 | 10142026 | 0915 | TRW | Bell | Kathleen | 317-555-0175 | 1 | 29 | E | 5 | 4 | 2 |   |   |   |
| 0050016 | 10142026 | 1001 | JSP | Peters | Latoya | 317-555-0168 | 1 | 16 | C | 8 | 1 | 2 | 1 | 1 | 7 |

… (284 more rows and more columns in the original file)

## W5\_web\_export\_2026-11-23.csv

[Open the file](inputs/W5_web_export_2026-11-23.csv) · CSV table, 169 KB

| StartDate | EndDate | Status | Progress | Duration (in seconds) | Finished | RecordedDate | ResponseId | RecipientLastName | RecipientFirstName | DistributionChannel | UserLanguage | PID | LastSection | Q1 | Q2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start Date | End Date | Response Type | Progress | Duration (in seconds) | Finished | Recorded Date | Response ID | Recipient Last Name | Recipient First Name | Distribution Channel | User Language | PID | LastSection | In which county do you live? | Which best describes your caregiving situation today? |
| {"ImportId":"startDate","timeZone":"America/Indiana/Indianapolis"} | {"ImportId":"endDate","timeZone":"America/Indiana/Indianapolis"} | {"ImportId":"status"} | {"ImportId":"progress"} | {"ImportId":"duration"} | {"ImportId":"finished"} | {"ImportId":"recordedDate","timeZone":"America/Indiana/Indianapolis"} | {"ImportId":"responseId"} | {"ImportId":"recipientLastName"} | {"ImportId":"recipientFirstName"} | {"ImportId":"distributionChannel"} | {"ImportId":"userLanguage"} | {"ImportId":"PID"} | {"ImportId":"LastSection"} | {"ImportId":"QID1"} | {"ImportId":"QID2"} |
| 2026-09-10 10:07:32 | 2026-09-10 10:10:52 | 1 | 100 | 200 | 1 | 2026-09-10 10:10:53 | R\_9fqj4MvIHIIZVzg | Test | Survey | preview | EN | TEST1 | E | 5 | 4 |
| 2026-09-10 11:13:04 | 2026-09-10 11:16:55 | 1 | 100 | 231 | 1 | 2026-09-10 11:16:56 | R\_Zu7UU7JHNQ4Nwxt | Test | Survey | preview | EN | TEST2 | E | 6 | 2 |
| 2026-09-10 12:16:06 | 2026-09-10 12:20:28 | 1 | 100 | 262 | 1 | 2026-09-10 12:20:29 | R\_d1vZahbNy6kdmhL | Test | Survey | preview | EN | TEST3 | E | 6 | 5 |
| 2026-09-11 13:21:03 | 2026-09-11 13:25:56 | 1 | 100 | 293 | 1 | 2026-09-11 13:25:57 | R\_52rnJfH442tvJqX | Test | Survey | preview | EN | TEST4 | E | 2 | 1 |
| 2026-09-11 14:16:03 | 2026-09-11 14:21:27 | 1 | 100 | 324 | 1 | 2026-09-11 14:21:28 | R\_YFyqc5eZf7gtJZ8 | Test | Survey | preview | ES | TEST5 | E | 7 | 1 |
| 2026-09-14 08:43:41 | 2026-09-14 08:54:21 | 0 | 100 | 640 | 1 | 2026-09-14 08:54:22 | R\_iYes7UVh4dhBhEd | West | Tonya | sms | EN | 10090 | E | 6 | 4 |
| 2026-09-14 09:24:25 | 2026-09-14 09:40:07 | 0 | 100 | 942 | 1 | 2026-09-14 09:40:08 | R\_MJyZGIa9fIMJnoI | Reynolds | Cynthia | email | EN | 10514 | E | 6 | 4 |
| 2026-09-14 09:56:15 | 2026-09-14 10:07:11 | 0 | 100 | 656 | 1 | 2026-09-14 10:07:12 | R\_6Crg0doEEQfCc3A | Harris | Jerome | email | EN | 30049 | E | 6 | 4 |
| 2026-09-14 09:43:31 | 2026-09-14 10:07:27 | 0 | 100 | 1436 | 1 | 2026-09-14 10:07:28 | R\_uwUjyQ7pz3FeyEL | Ferguson | James | email | EN | 10706 | E | 6 | 2 |
| 2026-09-14 10:12:46 | 2026-09-14 10:27:07 | 0 | 100 | 861 | 1 | 2026-09-14 10:27:08 | R\_5xx8Zc7hHi1JBQn | Gomez | Luis | email | ES | 10424 | E | 2 | 1 |
| 2026-09-14 10:17:02 | 2026-09-14 10:29:27 | 0 | 100 | 745 | 1 | 2026-09-14 10:29:28 | R\_cgEqh2iw2cpBBDP | West | Dale | email | EN | 30199 | E | 8 | 2 |
| 2026-09-14 10:36:26 | 2026-09-14 10:54:37 | 0 | 100 | 1091 | 1 | 2026-09-14 10:54:38 | R\_BvHSQ1aJa4Tn1L5 | Stone | Cheryl | email | EN | 10029 | E | 6 | 2 |
| 2026-09-14 10:46:28 | 2026-09-14 11:02:18 | 0 | 100 | 950 | 1 | 2026-09-14 11:02:19 | R\_imyCv7BX7fdkBJJ | Cruz | Gloria | sms | EN | 10156 | E | 6 | 4 |
| 2026-09-14 10:59:58 | 2026-09-14 11:22:26 | 0 | 100 | 1348 | 1 | 2026-09-14 11:22:27 | R\_M1MfcRRmEa1Zv2x | Webb | Michelle | email | EN | 30052 | E | 2 | 1 |
| 2026-09-14 12:12:18 | 2026-09-14 12:29:26 | 0 | 100 | 1028 | 1 | 2026-09-14 12:29:27 | R\_LcU1jz0MVVTnqxL | Harris | Terry | email | EN | 11018 | E | 6 | 4 |
| 2026-09-14 12:22:13 | 2026-09-14 12:39:58 | 0 | 100 | 1065 | 1 | 2026-09-14 12:39:59 | R\_IIuXx5qwBpqXUqt | Snyder | Laura | email | EN | 10116 | E | 6 | 4 |
| 2026-09-14 13:00:18 | 2026-09-14 13:13:18 | 0 | 100 | 780 | 1 | 2026-09-14 13:13:19 | R\_uPZQiQfu4bJsosP | Bailey | Carol | email | EN | 30037 | E | 6 | 2 |
| 2026-09-14 13:55:36 | 2026-09-14 14:07:42 | 0 | 100 | 726 | 1 | 2026-09-14 14:07:43 | R\_fgYHYDJFyqr0IrW | Thompson | Amy | email | EN | 10134 | E | 6 | 1 |
| 2026-09-14 13:57:55 | 2026-09-14 14:22:14 | 0 | 100 | 1459 | 1 | 2026-09-14 14:22:15 | R\_c8G9oqwEPEHng4c | Stone | Renee | email | EN | 10974 | E | 7 | 1 |
| 2026-09-14 14:12:01 | 2026-09-14 14:24:31 | 0 | 100 | 750 | 1 | 2026-09-14 14:24:32 | R\_EsB7P9ss1srm2VS | Weaver | Marcus | email | EN | 10370 | E | 5 | 1 |
| 2026-09-14 14:01:31 | 2026-09-14 14:25:12 | 0 | 100 | 1421 | 1 | 2026-09-14 14:25:13 | R\_9d0bLajaIWDCPgZ | Morales | Teresa | email | EN | 10613 | E | 6 | 4 |
| 2026-09-14 14:21:24 | 2026-09-14 14:35:42 | 0 | 100 | 858 | 1 | 2026-09-14 14:35:43 | R\_s6yqmBJu6V1S7Ri | Adams | Brian | email | EN | 10840 | E | 6 | 1 |
| 2026-09-14 14:20:46 | 2026-09-14 14:37:27 | 0 | 100 | 1001 | 1 | 2026-09-14 14:37:28 | R\_KNwttSCFPS5b7Nz | Thompson | Joyce | email | EN | 10849 | E | 6 | 2 |
| 2026-09-14 14:29:15 | 2026-09-14 14:46:16 | 0 | 100 | 1021 | 1 | 2026-09-14 14:46:17 | R\_ifQksc75gknoZxR | Hamm | Kimberly | email | EN | 50157 | E | 3 | 1 |
| 2026-09-14 15:00:56 | 2026-09-14 15:11:18 | 0 | 100 | 622 | 1 | 2026-09-14 15:11:19 | R\_bvYeVSZV5aVyhb0 | Flores | Teresa | email | ES | 50043 | E | 2 | 1 |
| 2026-09-14 15:18:23 | 2026-09-14 15:31:16 | 0 | 100 | 773 | 1 | 2026-09-14 15:31:17 | R\_HyZhLLAox6N1kfN | Flores | Connie | email | EN | 30059 | E | 4 | 1 |
| 2026-09-14 15:33:58 | 2026-09-14 15:44:55 | 0 | 100 | 657 | 1 | 2026-09-14 15:44:56 | R\_py3Xi2iajZBtssh | Cruz | Sharon | sms | EN | 10199 | E | 6 | 1 |
| 2026-09-14 15:34:03 | 2026-09-14 15:50:45 | 0 | 100 | 1002 | 1 | 2026-09-14 15:50:46 | R\_Fr6AnjSsiqi1Ekr | Nichols | Nancy | email | EN | 10894 | E | 6 | 4 |
| 2026-09-14 16:08:40 | 2026-09-14 16:28:54 | 0 | 100 | 1214 | 1 | 2026-09-14 16:28:55 | R\_gPTKrq8HTG2kVcy | Gray | Thomas | email | EN | 10964 | E | 2 | 4 |
| 2026-09-14 16:34:24 | 2026-09-14 16:50:16 | 0 | 100 | 952 | 1 | 2026-09-14 16:50:17 | R\_02TssaGkEytG3kt | Wheeler | Mark | email | EN | 10771 | E | 4 | 1 |
| 2026-09-14 16:52:48 | 2026-09-14 17:12:02 | 0 | 100 | 1154 | 1 | 2026-09-14 17:12:03 | R\_9Qc2Ej0mkPXXVDC | Watkins | Alan | email | EN | 10781 | E | 6 | 1 |
| 2026-09-14 16:48:28 | 2026-09-14 17:12:59 | 0 | 100 | 1471 | 1 | 2026-09-14 17:13:00 | R\_E6xpPGEKRryk14o | Reed | Kimberly | sms | EN | 10146 | E | 6 | 5 |
| 2026-09-14 17:40:49 | 2026-09-14 17:52:15 | 0 | 100 | 686 | 1 | 2026-09-14 17:52:16 | R\_HYLFb3j2cSkyGD5 | Mason | Karen | email | EN | 10085 | E | 6 | 1 |
| 2026-09-14 17:36:51 | 2026-09-14 17:57:27 | 0 | 100 | 1236 | 1 | 2026-09-14 17:57:28 | R\_PZdUIQsZAGV6Xsn | Fisher | Tamika | email | EN | 10592 | E | 6 | 1 |
| 2026-09-14 17:40:35 | 2026-09-14 18:04:35 | 0 | 100 | 1440 | 1 | 2026-09-14 18:04:36 | R\_tZeFDQPAAaThQsI | Gray | Renee | email | EN | 10456 | E | 4 | 1 |
| 2026-09-14 17:40:33 | 2026-09-14 18:11:16 | 0 | 100 | 1843 | 1 | 2026-09-14 18:11:17 | R\_yAs4ytyxs2Z2T12 | McCoy | Rebecca | email | EN | 10877 | E | 6 | 4 |
| 2026-09-14 18:02:52 | 2026-09-14 18:19:09 | 0 | 100 | 977 | 1 | 2026-09-14 18:19:10 | R\_ZStBGK0G99tGY2d | Tucker | Diane | sms | EN | 50099 | E | 6 | 1 |
| 2026-09-14 18:05:49 | 2026-09-14 18:20:37 | 0 | 100 | 888 | 1 | 2026-09-14 18:20:38 | R\_H21HIVrBR4rjhMA | Jordan | Maria | sms | EN | 10037 | E | 2 | 1 |
| 2026-09-14 18:20:47 | 2026-09-14 18:33:17 | 0 | 100 | 750 | 1 | 2026-09-14 18:33:18 | R\_9xIKYg4i75tJRbP | West | Mark | email | EN | 10273 | E | 6 | 4 |
| 2026-09-14 18:52:39 | 2026-09-14 19:05:09 | 0 | 100 | 750 | 1 | 2026-09-14 19:05:10 | R\_aotRkn8KFhozMYU | Riley | Robert | email | EN | 50061 | E | 6 | 1 |
| 2026-09-14 19:03:02 | 2026-09-14 19:12:57 | 0 | 100 | 595 | 1 | 2026-09-14 19:12:58 | R\_1Ix7FqFEV1gK4Tq | Butler | Tonya | email | EN | 10131 | E | 5 | 4 |
| 2026-09-14 19:39:54 | 2026-09-14 19:58:23 | 0 | 100 | 1109 | 1 | 2026-09-14 19:58:24 | R\_4D5RWtUSIeoEQUw | Morris | Peggy | email | EN | 10038 | E | 6 | 4 |
| 2026-09-14 19:42:15 | 2026-09-14 20:00:06 | 0 | 100 | 1071 | 1 | 2026-09-14 20:00:07 | R\_gMcRA1R3K8wb017 | Warren | Sharon | email | EN | 11087 | E | 6 | 1 |
| 2026-09-14 19:59:33 | 2026-09-14 20:18:15 | 0 | 100 | 1122 | 1 | 2026-09-14 20:18:16 | R\_r2R0kHb54bhrQnP | Rivera | Sharon | email | EN | 10714 | E | 4 | 4 |
| 2026-09-14 19:57:25 | 2026-09-14 20:18:47 | 0 | 100 | 1282 | 1 | 2026-09-14 20:18:48 | R\_0WF6DDDGDxPZe25 | Wright | Renee | email | EN | 10932 | E | 6 | 2 |
| 2026-09-14 20:09:20 | 2026-09-14 20:24:25 | 0 | 100 | 905 | 1 | 2026-09-14 20:24:26 | R\_Z8E1UMuLk77as8L | Hill | John | email | EN | 10555 | E | 6 | 1 |
| 2026-09-14 20:11:15 | 2026-09-14 20:27:26 | 0 | 100 | 971 | 1 | 2026-09-14 20:27:27 | R\_2Lx7C8oYfsDa6Fc | Long | Rebecca | sms | EN | 11184 | E | 2 | 4 |
| 2026-09-14 20:01:03 | 2026-09-14 20:32:22 | 0 | 100 | 1879 | 1 | 2026-09-14 20:32:23 | R\_UQ6Kzx1SzC3djrX | Watkins | Peggy | email | EN | 10535 | E | 6 | 1 |
| 2026-09-14 20:20:16 | 2026-09-14 20:40:00 | 0 | 100 | 1184 | 1 | 2026-09-14 20:40:01 | R\_e4dGCDJHIVENApk | Hamm | Yolanda | email | EN | 10455 | E | 2 | 2 |
| 2026-09-15 07:33:11 | 2026-09-15 08:02:23 | 0 | 100 | 1752 | 1 | 2026-09-15 08:02:24 | R\_IgHnMHLawtXv29M | Wagner | Guadalupe | sms | EN | 10989 | E | 2 | 1 |
| 2026-09-15 07:43:13 | 2026-09-15 08:08:12 | 0 | 100 | 1499 | 1 | 2026-09-15 08:08:13 | R\_Mf7WBGwGv5YDUfC | Wood | Teresa | email | EN | 30025 | E | 6 | 4 |
| 2026-09-15 08:04:37 | 2026-09-15 08:19:16 | 0 | 100 | 879 | 1 | 2026-09-15 08:19:17 | R\_XpT9p1IRaK8CgRU | Fisher | Barbara | sms | EN | 30133 | E | 6 | 2 |
| 2026-09-15 08:16:55 | 2026-09-15 08:35:25 | 0 | 100 | 1110 | 1 | 2026-09-15 08:35:26 | R\_fHnreuIjvJopeKw | Hughes | Denise | email | EN | 50149 | E | 5 | 1 |
| 2026-09-15 08:35:34 | 2026-09-15 08:47:10 | 0 | 100 | 696 | 1 | 2026-09-15 08:47:11 | R\_JtUXo58MPtrHmB1 | Harris | Carol | email | EN | 10518 | E | 6 | 1 |
| 2026-09-15 08:37:47 | 2026-09-15 08:56:17 | 0 | 100 | 1110 | 1 | 2026-09-15 08:56:18 | R\_u4CIVn55AqKwKSY | Graham | Carol | email | EN | 50092 | E | 6 | 1 |
| 2026-09-15 09:05:24 | 2026-09-15 09:23:38 | 0 | 100 | 1094 | 1 | 2026-09-15 09:23:39 | R\_Q2cFNu9VzMy0Vea | Johnson | Roger | email | EN | 30208 | E | 1 | 1 |
| 2026-09-15 09:12:42 | 2026-09-15 09:31:09 | 0 | 100 | 1107 | 1 | 2026-09-15 09:31:10 | R\_f0NbgCPtZZyUiip | Snyder | Keith | sms | EN | 50093 | E | 6 | 1 |

… (696 more rows and more columns in the original file)

## cgp\_long\_W1-W4\_v4.1.csv

[Open the file](inputs/cgp_long_W1-W4_v4.1.csv) · CSV table, 669 KB

| panel\_id | wave | int\_date | mode | complete | lang | county | cg\_status | cr\_relation | cr\_coreside | cr\_dementia | care\_hours | adl\_1 | adl\_2 | adl\_3 | adl\_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CG-10001 | 1 | 2022-09-24 | 1 | 1 | 1 | 97 | 1 | 2 | 1 | 0 | 30 | 0 | 0 | 0 | 0 |
| CG-10002 | 1 | 2022-10-10 | 2 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 26 | 1 | 0 | 0 | 0 |
| CG-10002 | 2 | 2023-09-19 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 26 | 0 | 1 | 0 | 0 |
| CG-10002 | 3 | 2024-09-14 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 33 | 0 | 0 | 0 | 0 |
| CG-10002 | 4 | 2025-09-15 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 10 | 0 | 0 | 0 | 0 |
| CG-10003 | 1 | 2022-09-15 | 1 | 1 | 1 | 59 | 1 | 4 | 0 | 0 | 38 | 0 | 1 | 0 | 0 |
| CG-10003 | 2 | 2023-10-16 | 2 | 1 | 1 | 63 | 1 | 4 | 0 | 0 | 13 | 0 | 0 | 0 | 0 |
| CG-10003 | 3 | 2024-09-12 | 1 | 1 | 1 | 63 | 1 | 4 | 0 | 0 | 17 | 1 | 0 | 0 | 0 |
| CG-10004 | 1 | 2022-09-16 | 1 | 1 | 1 | 97 | 1 | 4 | 0 | 1 | 17 | 1 | 0 | 0 | 0 |
| CG-10004 | 2 | 2023-09-17 | 1 | 1 | 1 | 81 | 2 | 4 | -1 | 1 | 4 | 0 | 0 | 0 | 0 |
| CG-10004 | 3 | 2024-09-15 | 1 | 1 | 1 | 81 | 2 | 4 | -1 | 1 | 0 | 0 | 0 | 0 | 0 |
| CG-10004 | 4 | 2025-10-07 | 1 | 1 | 1 | 81 | 2 | 4 | -1 | 1 | 8 | 1 | 0 | 0 | 0 |
| CG-10005 | 1 | 2022-11-04 | 2 | 1 | 1 | 97 | 1 | 4 | 0 | 1 | 7 | 1 | 0 | 0 | 0 |
| CG-10005 | 2 | 2023-10-25 | 2 | 1 | 1 | 97 | 1 | 4 | 0 | 1 | 35 | 0 | 0 | 0 | 1 |
| CG-10005 | 3 | 2024-11-05 | 2 | 1 | 1 | 97 | 3 | 4 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
| CG-10005 | 4 | 2025-10-27 | 2 | 1 | 1 | 97 | 3 | 4 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
| CG-10006 | 1 | 2022-09-23 | 1 | 1 | 1 | 97 | 1 | 2 | 1 | 0 | 8 | -9 | -9 | -9 | -9 |
| CG-10006 | 2 | 2023-09-12 | 1 | 1 | 1 | 97 | 1 | 2 | 1 | 0 | 21 | 1 | 0 | 0 | 0 |
| CG-10007 | 1 | 2022-10-09 | 1 | 1 | 1 | 57 | 1 | 4 | 0 | 0 | 21 | 0 | 0 | 0 | 0 |
| CG-10008 | 1 | 2022-09-20 | 1 | 1 | 1 | 97 | 1 | 2 | 0 | 0 | 17 | 0 | 0 | 0 | 0 |
| CG-10009 | 1 | 2022-09-18 | 1 | 1 | 1 | 81 | 1 | 2 | 1 | -8 | 17 | 1 | 0 | 0 | 0 |
| CG-10009 | 2 | 2023-09-15 | 1 | 1 | 1 | 81 | 1 | 2 | 0 | 1 | 14 | 0 | 0 | 0 | 0 |
| CG-10010 | 1 | 2022-09-16 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 11 | 0 | 0 | 0 | 0 |
| CG-10010 | 2 | 2023-09-23 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 28 | 1 | 1 | 0 | 0 |
| CG-10010 | 3 | 2024-09-18 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 57 | 0 | 1 | 0 | 0 |
| CG-10010 | 4 | 2025-09-26 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 32 | 0 | 0 | 0 | 0 |
| CG-10011 | 1 | 2022-09-20 | 1 | 1 | 1 | 63 | 1 | 1 | 1 | 1 | 77 | 0 | 0 | 0 | 0 |
| CG-10011 | 2 | 2023-10-12 | 1 | 1 | 1 | 63 | 1 | 1 | 1 | 1 | 29 | 0 | 0 | 0 | 0 |
| CG-10011 | 3 | 2024-09-09 | 1 | 1 | 1 | 63 | 1 | 1 | 1 | 1 | 39 | 1 | 0 | 0 | 0 |
| CG-10012 | 1 | 2022-09-26 | 1 | 2 | 1 | 81 | 1 | 2 | 1 | 1 | 26 | 0 | 0 | 0 | 0 |
| CG-10012 | 2 | 2023-09-19 | 1 | 1 | 1 | 81 | 1 | 2 | 1 | 1 | 19 | 0 | 1 | 0 | 0 |
| CG-10012 | 3 | 2024-09-19 | 1 | 1 | 1 | 81 | 1 | 2 | 1 | 1 | 27 | 0 | 0 | 0 | 1 |
| CG-10013 | 1 | 2022-09-26 | 1 | 1 | 1 | 81 | 1 | 1 | 1 | 0 | 39 | 0 | 0 | 0 | 0 |
| CG-10013 | 2 | 2023-09-19 | 1 | 1 | 1 | 81 | 1 | 1 | 1 | 0 | 24 | 0 | 0 | 0 | 0 |
| CG-10013 | 3 | 2024-09-30 | 2 | 1 | 1 | 81 | 1 | 1 | 1 | 0 | 56 | 0 | 0 | 0 | 0 |
| CG-10013 | 4 | 2025-09-21 | 1 | 1 | 1 | 81 | 1 | 1 | 1 | 0 | 52 | 0 | 0 | 0 | 0 |
| CG-10014 | 1 | 2022-11-08 | 2 | 1 | 1 | 109 | 1 | 4 | 1 | 0 | 14 | 0 | 0 | 0 | 0 |
| CG-10014 | 3 | 2024-11-11 | 2 | 1 | 1 | 109 | 1 | 4 | 1 | 0 | 59 | 1 | 0 | 0 | 0 |
| CG-10014 | 4 | 2025-10-27 | 2 | 1 | 1 | 109 | 2 | 4 | -1 | 0 | 8 | 0 | 0 | 0 | 0 |
| CG-10015 | 1 | 2022-11-11 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 140 | 0 | 0 | 1 | 0 |
| CG-10015 | 2 | 2023-11-10 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 53 | 1 | 1 | 1 | 0 |
| CG-10015 | 3 | 2024-11-15 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 26 | 1 | 1 | 0 | 1 |
| CG-10015 | 4 | 2025-10-18 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 9 | 1 | 1 | 1 | 1 |
| CG-10016 | 1 | 2022-09-17 | 1 | 1 | 1 | 57 | 1 | 1 | 1 | 1 | 21 | 0 | 0 | 0 | 0 |
| CG-10016 | 2 | 2023-09-11 | 1 | 1 | 1 | 57 | 1 | 1 | 0 | 1 | 12 | 1 | 0 | 0 | 0 |
| CG-10017 | 1 | 2022-10-03 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 0 | 48 | 1 | 1 | 0 | 0 |
| CG-10018 | 1 | 2022-10-26 | 2 | 1 | 1 | 11 | 1 | 2 | 0 | 1 | 12 | 0 | 0 | 0 | 0 |
| CG-10019 | 1 | 2022-11-11 | 2 | 1 | 1 | 97 | 1 | 5 | 0 | 0 | 10 | 0 | 0 | 0 | 0 |
| CG-10019 | 2 | 2023-10-26 | 2 | 1 | 1 | 97 | 1 | 5 | 0 | 0 | 20 | 0 | 0 | 0 | 0 |
| CG-10020 | 1 | 2022-10-06 | 1 | 1 | 1 | 63 | 1 | 3 | 1 | 0 | 34 | 1 | 1 | 0 | 1 |
| CG-10020 | 2 | 2023-09-20 | 1 | 1 | 1 | 63 | 1 | 3 | 1 | 0 | 15 | 1 | 1 | 1 | 0 |
| CG-10020 | 3 | 2024-09-09 | 1 | 1 | 1 | 63 | 1 | 3 | 1 | 0 | 103 | 1 | 1 | 0 | 1 |
| CG-10020 | 4 | 2025-09-21 | 1 | 1 | 1 | 63 | 1 | 3 | 1 | 0 | 54 | 1 | 1 | 0 | 1 |
| CG-10021 | 1 | 2022-09-24 | 1 | 1 | 1 | 81 | 1 | 2 | 0 | 0 | 35 | 1 | 0 | 1 | 1 |
| CG-10021 | 2 | 2023-09-12 | 1 | 1 | 1 | 81 | 3 | 2 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
| CG-10021 | 3 | 2024-09-13 | 1 | 1 | 1 | 81 | 3 | 2 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
| CG-10021 | 4 | 2025-09-15 | 1 | 1 | 1 | 81 | 3 | 2 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
| CG-10022 | 1 | 2022-11-11 | 1 | 1 | 1 | 57 | 1 | 1 | 1 | 1 | 15 | 0 | 0 | 0 | 0 |
| CG-10022 | 2 | 2023-09-11 | 1 | 1 | 1 | 57 | 1 | 1 | 1 | 1 | 27 | 0 | 0 | 0 | 0 |

… (4,154 more rows and more columns in the original file)

## cgp\_roster\_v4.1.csv

[Open the file](inputs/cgp_roster_v4.1.csv) · CSV table, 77 KB

| panel\_id | alt\_id | cohort | enroll\_date | recruit\_src | birth\_yr | birth\_mo | gender | race\_eth | educ | resp\_w1 | resp\_w2 | resp\_w3 | resp\_w4 | n\_waves | first\_wave |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CG-10001 |   | 1 | 2022-09-24 | 1 | 1952 | 11 | 2 | 1 | 5 | 1 | 5 | 0 | 0 | 1 | 1 |
| CG-10002 |   | 1 | 2022-10-10 | 2 | 1980 | 4 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10003 |   | 1 | 2022-09-15 | 1 | 1961 | 3 | 1 | 1 | 2 | 1 | 1 | 1 | 3 | 3 | 1 |
| CG-10004 |   | 1 | 2022-09-16 | 4 | 1946 | 10 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10005 |   | 1 | 2022-11-04 | 2 | 1955 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10006 |   | 1 | 2022-09-23 | 2 | 1971 | 1 | 1 | 2 | 3 | 1 | 1 | 3 | 3 | 2 | 1 |
| CG-10007 |   | 1 | 2022-10-09 | 3 | 1945 | 5 | 1 | 1 | 3 | 1 | 3 | 3 | 0 | 1 | 1 |
| CG-10008 |   | 1 | 2022-09-20 | 1 | 1986 | 12 | 2 | 1 | 4 | 1 | 4 | 0 | 0 | 1 | 1 |
| CG-10009 |   | 1 | 2022-09-18 | 2 | 1970 | 5 | 1 | 1 | 4 | 1 | 1 | 3 | 3 | 2 | 1 |
| CG-10010 |   | 1 | 2022-09-16 | 4 | 1956 | 6 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10011 |   | 1 | 2022-09-20 | 1 | 1944 | 6 | 1 | 1 | 2 | 1 | 1 | 1 | 4 | 3 | 1 |
| CG-10012 |   | 1 | 2022-09-26 | 1 | 1968 | 12 | 1 | 1 | 3 | 2 | 1 | 1 | 3 | 3 | 1 |
| CG-10013 |   | 1 | 2022-09-26 | 3 | 1967 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10014 | CG-30044 | 1 | 2022-11-08 | 3 | 1960 | 7 | 1 | 1 | 2 | 1 | 3 | 1 | 1 | 3 | 1 |
| CG-10015 |   | 1 | 2022-11-11 | 4 | 1946 | 11 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10016 |   | 1 | 2022-09-17 | 2 | 1972 | 12 | 2 | 1 | 2 | 1 | 1 | 4 | 0 | 2 | 1 |
| CG-10017 |   | 1 | 2022-10-03 | 1 | 1971 | 3 | 2 | 1 | 3 | 1 | 3 | 3 | 0 | 1 | 1 |
| CG-10018 |   | 1 | 2022-10-26 | 4 | 1960 | 9 | 1 | 1 | 3 | 1 | 4 | 0 | 0 | 1 | 1 |
| CG-10019 |   | 1 | 2022-11-11 | 1 | 1947 | 2 | 1 | 2 | 3 | 1 | 1 | 4 | 0 | 2 | 1 |
| CG-10020 |   | 1 | 2022-10-06 | 1 | 1973 | 6 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10021 |   | 1 | 2022-09-24 | 1 | 1977 | 9 | 2 | 1 | 4 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10022 |   | 1 | 2022-11-11 | 1 | 1971 | 12 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10023 |   | 1 | 2022-10-10 | 1 | 1949 | 2 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10024 |   | 1 | 2022-11-03 | 4 | 1959 | 5 | 2 | 1 | 4 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10025 |   | 1 | 2022-11-16 | 1 | 1954 | 3 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10026 |   | 1 | 2022-10-26 | 2 | 1961 | 7 | 1 | 1 | 2 | 1 | 1 | 1 | 3 | 3 | 1 |
| CG-10027 |   | 1 | 2022-10-22 | 2 | 1950 | 6 | 2 | 2 | 2 | 1 | 1 | 3 | 3 | 2 | 1 |
| CG-10028 |   | 1 | 2022-09-14 | 1 | 1984 | 3 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10029 |   | 1 | 2022-09-20 | 4 | 1941 | 3 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10030 |   | 1 | 2022-10-14 | 3 | 1956 | 11 | 1 | 1 | 4 | 1 | 3 | 1 | 1 | 3 | 1 |
| CG-10031 |   | 1 | 2022-10-03 | 3 | 1947 | 3 | 1 | 1 | 3 | 1 | 1 | 1 | 4 | 3 | 1 |
| CG-10032 |   | 1 | 2022-10-20 | 1 | 1969 | 12 | 1 | 5 | 4 | 1 | 1 | 4 | 0 | 2 | 1 |
| CG-10033 |   | 1 | 2022-09-27 | 1 | 1969 | 9 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10034 |   | 1 | 2022-11-01 | 1 | 1962 | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10035 |   | 1 | 2022-10-07 | 3 | 1975 | 10 | 1 | 1 | 3 | 1 | 1 | 3 | 4 | 2 | 1 |
| CG-10036 |   | 1 | 2022-09-15 | 3 | 1984 | 11 | 1 | 1 | 3 | 1 | 3 | 1 | 1 | 3 | 1 |
| CG-10037 |   | 1 | 2022-10-03 | 1 | 1959 | 5 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10038 |   | 1 | 2022-11-17 | 2 | 1952 | 2 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10039 |   | 1 | 2022-11-04 | 1 | 1953 | 9 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10040 |   | 1 | 2022-09-22 | 3 | 1937 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10041 |   | 1 | 2022-09-12 | 1 | 1973 | 3 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10042 |   | 1 | 2022-09-14 | 1 | 1952 | 11 | 1 | 1 | 4 | 1 | 1 | 6 | 0 | 2 | 1 |
| CG-10043 |   | 1 | 2022-10-17 | 1 | 1959 | 12 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10044 |   | 1 | 2022-11-17 | 1 | 1959 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10045 |   | 1 | 2022-10-18 | 1 | 1948 | 3 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10046 |   | 1 | 2022-10-09 | 4 | 1958 | 3 | 2 | 1 | 3 | 1 | 3 | 1 | 1 | 3 | 1 |
| CG-10047 |   | 1 | 2022-09-23 | 1 | 1964 | 9 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10048 |   | 1 | 2022-10-19 | 3 | 1960 | 4 | 2 | 2 | 3 | 1 | 1 | 1 | 4 | 3 | 1 |
| CG-10049 |   | 1 | 2022-09-29 | 2 | 1977 | 2 | 1 | 3 | 4 | 1 | 4 | 0 | 0 | 1 | 1 |
| CG-10050 |   | 1 | 2022-10-02 | 4 | 1968 | 8 | 1 | 1 | 3 | 1 | 3 | 3 | 0 | 1 | 1 |
| CG-10051 |   | 1 | 2022-09-20 | 3 | 1982 | 6 | 2 | 1 | 5 | 1 | 2 | 4 | 0 | 2 | 1 |
| CG-10052 |   | 1 | 2022-09-14 | 1 | 1958 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10053 |   | 1 | 2022-09-21 | 1 | 1970 | 2 | 2 | 1 | 3 | 1 | 1 | 3 | 3 | 2 | 1 |
| CG-10054 |   | 1 | 2022-09-25 | 4 | 1962 | 7 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10055 |   | 1 | 2022-11-12 | 1 | 1937 | 9 | 2 | 1 | 3 | 1 | 1 | 3 | 1 | 3 | 1 |
| CG-10056 |   | 1 | 2022-09-19 | 3 | 1959 | 10 | 2 | 4 | 2 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10057 |   | 1 | 2022-11-11 | 3 | 1951 | 6 | 1 | 1 | 3 | 1 | 3 | 1 | 1 | 3 | 1 |
| CG-10058 |   | 1 | 2022-09-20 | 1 | 1949 | 12 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 4 | 1 |
| CG-10059 |   | 1 | 2022-09-14 | 1 | 1953 | 8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 |

… (1,354 more rows and more columns in the original file)
