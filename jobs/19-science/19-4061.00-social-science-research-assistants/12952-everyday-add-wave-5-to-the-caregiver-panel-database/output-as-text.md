# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CGP\_codebook\_v5.0.xlsx

[Open the file](output/CGP_codebook_v5.0.xlsx) · Excel workbook, 19 KB

**Sheet: Overview**

| Central Indiana Caregiver Panel (CGP) |   |
|---|---|
| Codebook, database version 5.0 |   |
| Owner | White River Council on Aging, Research &amp; Evaluation, Indianapolis |
| Population | Unpaid caregivers of adults 60 and over, eight-county service area |
| Design | Annual fall survey of one panel, web and phone. Refresh samples added in 2024 and 2026. |
| Waves in this version | W1-W5 (2022-2026) |
| Long file | cgp\_long\_W1-W5\_v5.0.csv, one row per interview |
| Roster file | cgp\_roster\_v5.0.csv, one row per panel member |
| Link | panel\_id |
| Maintained by | Randy Hudson |
| Last updated | 2026-12-11 |

**Sheet: Long file**

| Pos | Variable | Label | Section | Values | Waves asked | W1 item | W2 item | W3 item | W4 item | W5 item | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | panel\_id | Panel member ID | Administrative | CG-nnnnn | W1-W5 | - | - | - | - | - | Key with wave. Links to roster. |
| 2 | wave | Survey wave | Administrative | 1 = Fall 2022; 2 = Fall 2023; 3 = Fall 2024; 4 = Fall 2025; 5 = Fall 2026 | W1-W5 | - | - | - | - | - |   |
| 3 | int\_date | Interview date | Administrative | YYYY-MM-DD | W1-W5 | - | - | - | - | - | Date the interview ended (partials: date of last activity). |
| 4 | mode | Interview mode | Administrative | 1 = Web; 2 = Phone | W1-W5 | - | - | - | - | - |   |
| 5 | complete | Interview completeness | Administrative | 1 = Complete; 2 = Partial | W1-W5 | - | - | - | - | - |   |
| 6 | lang | Interview language | Administrative | 1 = English; 2 = Spanish | W1-W5 | - | - | - | - | - |   |
| 7 | county | County where caregiver lives | A. Care situation | 11 = Boone; 57 = Hamilton; 59 = Hancock; 63 = Hendricks; 81 = Johnson; 97 = Marion; 109 = Morgan; 145 = Shelby; 999 = Outside service area | W1-W5 | Q1 | Q1 | Q1 | Q1 | Q1 | Indiana county FIPS, no leading zeros. |
| 8 | cg\_status | Current caregiving status | A. Care situation | 1 = Currently caring, person lives in the community; 2 = Person has moved to a care facility; 3 = Person has died; 4 = Someone else has taken over the care | W1-W5 | Q2 | Q2 | Q2 | Q2 | Q2 | W5: nursing facility and assisted living combined in code 2. Five-category answer in cg\_status\_w5. |
| 9 | cr\_relation | Care recipient is respondent's... | A. Care situation | 1 = Spouse or partner; 2 = Parent or parent-in-law; 3 = Adult child; 4 = Other relative; 5 = Friend or neighbor | W1-W5 | Q3 | Q3 | Q3 | Q3 | Q3 |   |
| 10 | cr\_coreside | Care recipient lives with respondent | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q4 | Q4 | Q4 | Q4 | Q4 | Asked if cg\_status = 1. |
| 11 | cr\_dementia | Care recipient has Alzheimer's or other dementia | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q5 | Q5 | Q5 | Q5 | Q5 | Asked if cg\_status = 1 or 2. |
| 12 | care\_hours | Hours of care in a typical week | A. Care situation | 0-168 | W1-W5 | Q6 | Q6 | Q6 | Q6 | Q6, Q7 | Asked if cg\_status = 1 or 2. W1-W4: one question. W5: care\_days x care\_hrsday; 0 if care\_days = 0. Takes the missing code of care\_days, or of care\_hrsday if only that is missing. |
| 13 | adl\_1 | Helps with: bathing or showering | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q7\_1 | Q7\_1 | Q7\_1 | Q7\_1 | Q8\_1 | Asked if cg\_status = 1 or 2. |
| 14 | adl\_2 | Helps with: dressing | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q7\_2 | Q7\_2 | Q7\_2 | Q7\_2 | Q8\_2 | Asked if cg\_status = 1 or 2. |
| 15 | adl\_3 | Helps with: eating | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q7\_3 | Q7\_3 | Q7\_3 | Q7\_3 | Q8\_3 | Asked if cg\_status = 1 or 2. |
| 16 | adl\_4 | Helps with: using the toilet | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q7\_4 | Q7\_4 | Q7\_4 | Q7\_4 | Q8\_4 | Asked if cg\_status = 1 or 2. |
| 17 | adl\_5 | Helps with: getting in or out of bed or a chair | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q7\_5 | Q7\_5 | Q7\_5 | Q7\_5 | Q8\_5 | Asked if cg\_status = 1 or 2. |
| 18 | adl\_6 | Helps with: walking across a room | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q7\_6 | Q7\_6 | Q7\_6 | Q7\_6 | Q8\_6 | Asked if cg\_status = 1 or 2. |
| 19 | iadl\_1 | Helps with: shopping | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q8\_1 | Q8\_1 | Q8\_1 | Q8\_1 | Q9\_1 | Asked if cg\_status = 1 or 2. |
| 20 | iadl\_2 | Helps with: preparing meals | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q8\_2 | Q8\_2 | Q8\_2 | Q8\_2 | Q9\_2 | Asked if cg\_status = 1 or 2. |
| 21 | iadl\_3 | Helps with: managing medications | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q8\_3 | Q8\_3 | Q8\_3 | Q8\_3 | Q9\_3 | Asked if cg\_status = 1 or 2. |
| 22 | iadl\_4 | Helps with: rides or transportation | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q8\_4 | Q8\_4 | Q8\_4 | Q8\_4 | Q9\_4 | Asked if cg\_status = 1 or 2. |
| 23 | iadl\_5 | Helps with: paying bills or managing money | A. Care situation | 0 = No; 1 = Yes | W1-W5 | Q8\_5 | Q8\_5 | Q8\_5 | Q8\_5 | Q9\_5 | Asked if cg\_status = 1 or 2. |
| 24 | burd\_01 | Strain: not enough time for yourself | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_1 | Q9\_1 | Q9\_1 | Q9\_1 | Q10\_1 | Section asked if cg\_status = 1 or 2. |
| 25 | burd\_02 | Strain: caregiving makes it hard to keep up with other duties | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_2 | Q9\_2 | Q9\_2 | Q9\_2 | Q10\_2 | Section asked if cg\_status = 1 or 2. |
| 26 | burd\_03 | Strain: angry or short-tempered around the person | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_3 | Q9\_3 | Q9\_3 | Q9\_3 | Q10\_3 | Section asked if cg\_status = 1 or 2. |
| 27 | burd\_04 | Strain: other family relationships have suffered | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_4 | Q9\_4 | Q9\_4 | Q9\_4 | Q10\_4 | Section asked if cg\_status = 1 or 2. |
| 28 | burd\_05 | Strain: tense when you are with the person | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_5 | Q9\_5 | Q9\_5 | Q9\_5 | Q10\_5 | Section asked if cg\_status = 1 or 2. |
| 29 | burd\_06 | Strain: your own health has suffered | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_6 | Q9\_6 | Q9\_6 | Q9\_6 | Q10\_6 | Section asked if cg\_status = 1 or 2. |
| 30 | burd\_07 | Strain: less privacy than you would like | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_7 | Q9\_7 | Q9\_7 | Q9\_7 | Q10\_7 | Section asked if cg\_status = 1 or 2. |
| 31 | burd\_08 | Strain: social life has suffered | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_8 | Q9\_8 | Q9\_8 | Q9\_8 | Q10\_8 | Section asked if cg\_status = 1 or 2. |
| 32 | burd\_09 | Strain: lost control of your life since caregiving began | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_9 | Q9\_9 | Q9\_9 | Q9\_9 | Q10\_9 | Section asked if cg\_status = 1 or 2. |
| 33 | burd\_10 | Strain: uncertain what to do for the person | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_10 | Q9\_10 | Q9\_10 | Q9\_10 | Q10\_10 | Section asked if cg\_status = 1 or 2. |
| 34 | burd\_11 | Strain: feel you should be doing more | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_11 | Q9\_11 | Q9\_11 | Q9\_11 | Q10\_11 | Section asked if cg\_status = 1 or 2. |
| 35 | burd\_12 | Strain: feel you could do a better job | B. Caregiver strain | 0 = Never; 1 = Rarely; 2 = Sometimes; 3 = Quite frequently; 4 = Nearly always | W1-W5 | Q9\_12 | Q9\_12 | Q9\_12 | Q9\_12 | Q10\_12 | Section asked if cg\_status = 1 or 2. |
| 36 | svc\_respite | Used in past 12 months: respite care | C. Services | 0 = No; 1 = Yes | W1-W5 | Q10\_1 | Q10\_1 | Q10\_1 | Q10\_1 | Q11\_5 |   |
| 37 | svc\_meals | Used in past 12 months: home-delivered meals | C. Services | 0 = No; 1 = Yes | W1-W5 | Q10\_2 | Q10\_2 | Q10\_2 | Q10\_2 | Q11\_4 |   |
| 38 | svc\_transp | Used in past 12 months: transportation service | C. Services | 0 = No; 1 = Yes | W1-W5 | Q10\_3 | Q10\_3 | Q10\_3 | Q10\_3 | Q11\_7 |   |
| 39 | svc\_homecare | Used in past 12 months: home care aide | C. Services | 0 = No; 1 = Yes | W1-W5 | Q10\_4 | Q10\_4 | Q10\_4 | Q10\_4 | Q11\_3 |   |
| 40 | svc\_adultday | Used in past 12 months: adult day program | C. Services | 0 = No; 1 = Yes | W1-W5 | Q10\_5 | Q10\_5 | Q10\_5 | Q10\_5 | Q11\_1 |   |
| 41 | svc\_support | Used in past 12 months: caregiver support group | C. Services | 0 = No; 1 = Yes | W1-W5 | Q10\_6 | Q10\_6 | Q10\_6 | Q10\_6 | Q11\_2 |   |
| 42 | covid\_disrupt | COVID-19 disrupted care arrangements, past 12 months | C. Services | 1 = A great deal; 2 = Some; 3 = Not at all | W1-W2 | Q11 | Q11 | - | - | - |   |
| 43 | srh | Self-rated health | D. Health | 1 = Excellent; 2 = Very good; 3 = Good; 4 = Fair; 5 = Poor | W1-W5 | Q12 | Q12 | Q11 | Q11 | Q12 | W5 web showed the scale from Poor to Excellent; recoded to this direction. |
| 44 | cesd\_01 | CES-D-10: bothered by things that usually don't bother me | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_1 | Q13\_1 | Q12\_1 | Q12\_1 | Q13\_1 | Stored as asked. |
| 45 | cesd\_02 | CES-D-10: trouble keeping my mind on what I was doing | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_2 | Q13\_2 | Q12\_2 | Q12\_2 | Q13\_2 | Stored as asked. |
| 46 | cesd\_03 | CES-D-10: felt depressed | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_3 | Q13\_3 | Q12\_3 | Q12\_3 | Q13\_3 | Stored as asked. |
| 47 | cesd\_04 | CES-D-10: everything I did was an effort | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_4 | Q13\_4 | Q12\_4 | Q12\_4 | Q13\_4 | Stored as asked. |
| 48 | cesd\_05 | CES-D-10: felt hopeful about the future | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_5 | Q13\_5 | Q12\_5 | Q12\_5 | Q13\_5 | Stored as asked. Positively worded; reversed only inside cesd\_sum. |
| 49 | cesd\_06 | CES-D-10: felt fearful | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_6 | Q13\_6 | Q12\_6 | Q12\_6 | Q13\_6 | Stored as asked. |
| 50 | cesd\_07 | CES-D-10: sleep was restless | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_7 | Q13\_7 | Q12\_7 | Q12\_7 | Q13\_7 | Stored as asked. |
| 51 | cesd\_08 | CES-D-10: was happy | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_8 | Q13\_8 | Q12\_8 | Q12\_8 | Q13\_8 | Stored as asked. Positively worded; reversed only inside cesd\_sum. |
| 52 | cesd\_09 | CES-D-10: felt lonely | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_9 | Q13\_9 | Q12\_9 | Q12\_9 | Q13\_9 | Stored as asked. |
| 53 | cesd\_10 | CES-D-10: could not get going | D. Health | 0 = Rarely or none of the time (&lt;1 day); 1 = Some or a little (1-2 days); 2 = Occasionally or moderate (3-4 days); 3 = Most or all of the time (5-7 days) | W1-W5 | Q13\_10 | Q13\_10 | Q12\_10 | Q12\_10 | Q13\_10 | Stored as asked. |
| 54 | lone\_1 | UCLA-3: lack companionship | D. Health | 1 = Hardly ever; 2 = Some of the time; 3 = Often | W2-W5 | - | Q14\_1 | Q13\_1 | Q13\_1 | Q14\_1 |   |
| 55 | lone\_2 | UCLA-3: feel left out | D. Health | 1 = Hardly ever; 2 = Some of the time; 3 = Often | W2-W5 | - | Q14\_2 | Q13\_2 | Q13\_2 | Q14\_2 |   |
| 56 | lone\_3 | UCLA-3: feel isolated from others | D. Health | 1 = Hardly ever; 2 = Some of the time; 3 = Often | W2-W5 | - | Q14\_3 | Q13\_3 | Q13\_3 | Q14\_3 |   |
| 57 | empstat | Employment status | E. Work and household | 1 = Full time; 2 = Part time; 3 = Unemployed, looking; 4 = Retired; 5 = Not working, not looking; 6 = Disabled, unable to work | W1-W5 | Q14 | Q15 | Q14 | Q14 | Q15 |   |
| 58 | missed\_work | Work days missed for caregiving, past month | E. Work and household | 0-31 | W1-W4 | Q15 | Q16 | Q15 | Q15 | - | Asked if empstat = 1 or 2. Dropped in W5. |
| 59 | hhinc7 | Household income before taxes, last year | E. Work and household | 1 = Under \$15,000; 2 = \$15,000-24,999; 3 = \$25,000-34,999; 4 = \$35,000-49,999; 5 = \$50,000-74,999; 6 = \$75,000-99,999; 7 = \$100,000 or more | W1-W5 | Q16 | Q17 | Q16 | Q16 | Q18 | W5: top three answer brackets combined in code 7. Nine-category answer in hhinc\_w5. |

… (15 more rows in the original file)

**Sheet: Roster file**

| Pos | Variable | Label | Values | Notes |
|---|---|---|---|---|
| 1 | panel\_id | Panel member ID | CG-nnnnn | Key. 1nnnn = 2022 baseline, 3nnnn = 2024 refresh sample, 5nnnn = 2026 refresh sample. One row per person ever enrolled. |
| 2 | alt\_id | Retired ID for the same person | CG-nnnnn or blank | Filled when someone enrolled twice. The retired ID has no row of its own. |
| 3 | cohort | Wave at which the person entered the panel | 1 = W1 baseline; 3 = W3 refresh; 5 = W5 refresh |   |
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
| 15 | resp\_w5 | Outcome, wave 5 | -1 = Not yet enrolled; 0 = Enrolled, not released this wave; 1 = Complete; 2 = Partial; 3 = No interview (not reached, break-off, unable, language); 4 = Refused or withdrew; 5 = Panel member died; 6 = Moved out of Indiana | See conventions, section 5. |
| 16 | n\_waves | Number of waves with an interview | 0-5 | Counts resp\_w = 1 or 2. |
| 17 | first\_wave | First wave with an interview | 0 = None; 1-5 |   |
| 18 | last\_wave | Most recent wave with an interview | 0 = None; 1-5 |   |
| 19 | panel\_status | Status after the latest wave | 1 = Active; 2 = Withdrawn; 3 = Deceased; 4 = Retired (no interview two waves running); 5 = Ineligible (moved out of Indiana) | See conventions, section 5. |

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

| Count | W1 | W2 | W3 | W4 | W5 |
|---|---|---|---|---|---|
| Field start | 2022-09-12 | 2023-09-11 | 2024-09-09 | 2025-09-15 | 2026-09-14 |
| Field end | 2022-11-18 | 2023-11-17 | 2024-11-15 | 2025-11-21 | 2026-11-20 |
| Panel members enrolled to date | 1204 | 1204 | 1413 | 1413 | 1584 |
| Released to field | 1204 | 1204 | 1336 | 1182 | 1232 |
| Complete | 1175 | 941 | 1021 | 946 | 1012 |
| Partial | 29 | 34 | 38 | 29 | 32 |
| No interview | 0 | 152 | 187 | 138 | 131 |
| Refused or withdrew | 0 | 47 | 59 | 49 | 45 |
| Panel member died | 0 | 12 | 12 | 9 | 5 |
| Moved out of Indiana | 0 | 18 | 19 | 11 | 7 |
| Interviews by web | 813 | 656 | 714 | 656 | 706 |
| Interviews by phone | 391 | 319 | 345 | 319 | 338 |
| Rows in long file | 1204 | 975 | 1059 | 975 | 1044 |

**Sheet: Version history**

| Version | Date | By | Long file (rows x cols) | Roster rows | What changed |
|---|---|---|---|---|---|
| 1.0 | 2023-01-20 | R. Hudson | 1204 x 63 | 1204 | First release. Wave 1. |
| 2.0 | 2023-12-14 | R. Hudson | 2179 x 67 | 1204 | Added W2. New items lone\_1 to lone\_3 and lone\_sum, set to -5 for W1. |
| 3.0 | 2024-12-16 | R. Hudson | 3238 x 67 | 1413 | Added W3 and the 2024 refresh sample (209 people, IDs 3nnnn). Three refresh enrollees were already in the panel: CG-30044, CG-30121 and CG-30187 retired to alt\_id. covid\_disrupt dropped from the survey, set to -5 for W3. |
| 4.0 | 2025-12-18 | R. Hudson | 4213 x 67 | 1413 | Added W4. No new or dropped items. |
| 4.1 | 2026-02-11 | R. Hudson | 4213 x 67 | 1413 | Corrected cr\_relation labels in this codebook (codes 4 and 5 were reversed). Data unchanged. |
| 5.0 | 2026-12-11 | A. Knight | 5257 x 74 | 1584 | Added W5 (1,044 interviews) and the 2026 refresh sample (171 people, IDs 5nnnn). Five more refresh enrollees were already in the panel: CG-50017, CG-50039, CG-50058, CG-50102 and CG-50133 retired to alt\_id. Seven new columns, set to -5 for W1-W4: cg\_status\_w5, care\_days, care\_hrsday, … |

## cgp\_long\_W1-W5\_v5.0.csv

[Open the file](output/cgp_long_W1-W5_v5.0.csv) · CSV table, 941 KB

| panel\_id | wave | int\_date | mode | complete | lang | county | cg\_status | cr\_relation | cr\_coreside | cr\_dementia | care\_hours | adl\_1 | adl\_2 | adl\_3 | adl\_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CG-10001 | 1 | 2022-09-24 | 1 | 1 | 1 | 97 | 1 | 2 | 1 | 0 | 30 | 0 | 0 | 0 | 0 |
| CG-10002 | 1 | 2022-10-10 | 2 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 26 | 1 | 0 | 0 | 0 |
| CG-10002 | 2 | 2023-09-19 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 26 | 0 | 1 | 0 | 0 |
| CG-10002 | 3 | 2024-09-14 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 33 | 0 | 0 | 0 | 0 |
| CG-10002 | 4 | 2025-09-15 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 10 | 0 | 0 | 0 | 0 |
| CG-10002 | 5 | 2026-09-26 | 1 | 1 | 1 | 97 | 3 | 1 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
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
| CG-10005 | 5 | 2026-10-24 | 2 | 1 | 1 | 97 | 3 | 4 | -1 | -1 | -1 | -1 | -1 | -1 | -1 |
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
| CG-10010 | 5 | 2026-09-15 | 1 | 1 | 1 | 97 | 1 | 1 | 1 | 1 | 42 | 0 | 0 | 0 | 0 |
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
| CG-10013 | 5 | 2026-09-26 | 1 | 1 | 1 | 81 | 1 | 1 | 1 | 0 | 30 | 0 | 0 | 0 | 0 |
| CG-10014 | 1 | 2022-11-08 | 2 | 1 | 1 | 109 | 1 | 4 | 1 | 0 | 14 | 0 | 0 | 0 | 0 |
| CG-10014 | 3 | 2024-11-11 | 2 | 1 | 1 | 109 | 1 | 4 | 1 | 0 | 59 | 1 | 0 | 0 | 0 |
| CG-10014 | 4 | 2025-10-27 | 2 | 1 | 1 | 109 | 2 | 4 | -1 | 0 | 8 | 0 | 0 | 0 | 0 |
| CG-10014 | 5 | 2026-11-03 | 2 | 1 | 1 | 109 | 2 | 4 | -1 | 0 | 6 | 0 | 1 | 0 | 0 |
| CG-10015 | 1 | 2022-11-11 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 140 | 0 | 0 | 1 | 0 |
| CG-10015 | 2 | 2023-11-10 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 53 | 1 | 1 | 1 | 0 |
| CG-10015 | 3 | 2024-11-15 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 26 | 1 | 1 | 0 | 1 |
| CG-10015 | 4 | 2025-10-18 | 2 | 1 | 1 | 97 | 1 | 5 | 1 | 0 | 9 | 1 | 1 | 1 | 1 |
| CG-10015 | 5 | 2026-10-17 | 2 | 1 | 1 | 97 | 1 | 5 | 0 | 0 | 30 | 1 | 1 | 1 | 1 |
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

… (5,198 more rows and more columns in the original file)

## cgp\_roster\_v5.0.csv

[Open the file](output/cgp_roster_v5.0.csv) · CSV table, 90 KB

| panel\_id | alt\_id | cohort | enroll\_date | recruit\_src | birth\_yr | birth\_mo | gender | race\_eth | educ | resp\_w1 | resp\_w2 | resp\_w3 | resp\_w4 | resp\_w5 | n\_waves |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CG-10001 |   | 1 | 2022-09-24 | 1 | 1952 | 11 | 2 | 1 | 5 | 1 | 5 | 0 | 0 | 0 | 1 |
| CG-10002 |   | 1 | 2022-10-10 | 2 | 1980 | 4 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10003 |   | 1 | 2022-09-15 | 1 | 1961 | 3 | 1 | 1 | 2 | 1 | 1 | 1 | 3 | 3 | 3 |
| CG-10004 |   | 1 | 2022-09-16 | 4 | 1946 | 10 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 3 | 4 |
| CG-10005 |   | 1 | 2022-11-04 | 2 | 1955 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10006 |   | 1 | 2022-09-23 | 2 | 1971 | 1 | 1 | 2 | 3 | 1 | 1 | 3 | 3 | 0 | 2 |
| CG-10007 |   | 1 | 2022-10-09 | 3 | 1945 | 5 | 1 | 1 | 3 | 1 | 3 | 3 | 0 | 0 | 1 |
| CG-10008 |   | 1 | 2022-09-20 | 1 | 1986 | 12 | 2 | 1 | 4 | 1 | 4 | 0 | 0 | 0 | 1 |
| CG-10009 |   | 1 | 2022-09-18 | 2 | 1970 | 5 | 1 | 1 | 4 | 1 | 1 | 3 | 3 | 0 | 2 |
| CG-10010 |   | 1 | 2022-09-16 | 4 | 1956 | 6 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10011 |   | 1 | 2022-09-20 | 1 | 1944 | 6 | 1 | 1 | 2 | 1 | 1 | 1 | 4 | 0 | 3 |
| CG-10012 |   | 1 | 2022-09-26 | 1 | 1968 | 12 | 1 | 1 | 3 | 2 | 1 | 1 | 3 | 4 | 3 |
| CG-10013 |   | 1 | 2022-09-26 | 3 | 1967 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10014 | CG-30044 | 1 | 2022-11-08 | 3 | 1960 | 7 | 1 | 1 | 2 | 1 | 3 | 1 | 1 | 1 | 4 |
| CG-10015 |   | 1 | 2022-11-11 | 4 | 1946 | 11 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10016 |   | 1 | 2022-09-17 | 2 | 1972 | 12 | 2 | 1 | 2 | 1 | 1 | 4 | 0 | 0 | 2 |
| CG-10017 |   | 1 | 2022-10-03 | 1 | 1971 | 3 | 2 | 1 | 3 | 1 | 3 | 3 | 0 | 0 | 1 |
| CG-10018 |   | 1 | 2022-10-26 | 4 | 1960 | 9 | 1 | 1 | 3 | 1 | 4 | 0 | 0 | 0 | 1 |
| CG-10019 |   | 1 | 2022-11-11 | 1 | 1947 | 2 | 1 | 2 | 3 | 1 | 1 | 4 | 0 | 0 | 2 |
| CG-10020 |   | 1 | 2022-10-06 | 1 | 1973 | 6 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10021 |   | 1 | 2022-09-24 | 1 | 1977 | 9 | 2 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10022 |   | 1 | 2022-11-11 | 1 | 1971 | 12 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10023 |   | 1 | 2022-10-10 | 1 | 1949 | 2 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10024 |   | 1 | 2022-11-03 | 4 | 1959 | 5 | 2 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10025 |   | 1 | 2022-11-16 | 1 | 1954 | 3 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 3 | 4 |
| CG-10026 |   | 1 | 2022-10-26 | 2 | 1961 | 7 | 1 | 1 | 2 | 1 | 1 | 1 | 3 | 3 | 3 |
| CG-10027 |   | 1 | 2022-10-22 | 2 | 1950 | 6 | 2 | 2 | 2 | 1 | 1 | 3 | 3 | 0 | 2 |
| CG-10028 |   | 1 | 2022-09-14 | 1 | 1984 | 3 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10029 |   | 1 | 2022-09-20 | 4 | 1941 | 3 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10030 |   | 1 | 2022-10-14 | 3 | 1956 | 11 | 1 | 1 | 4 | 1 | 3 | 1 | 1 | 1 | 4 |
| CG-10031 |   | 1 | 2022-10-03 | 3 | 1947 | 3 | 1 | 1 | 3 | 1 | 1 | 1 | 4 | 0 | 3 |
| CG-10032 |   | 1 | 2022-10-20 | 1 | 1969 | 12 | 1 | 5 | 4 | 1 | 1 | 4 | 0 | 0 | 2 |
| CG-10033 |   | 1 | 2022-09-27 | 1 | 1969 | 9 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10034 |   | 1 | 2022-11-01 | 1 | 1962 | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10035 |   | 1 | 2022-10-07 | 3 | 1975 | 10 | 1 | 1 | 3 | 1 | 1 | 3 | 4 | 0 | 2 |
| CG-10036 |   | 1 | 2022-09-15 | 3 | 1984 | 11 | 1 | 1 | 3 | 1 | 3 | 1 | 1 | 1 | 4 |
| CG-10037 |   | 1 | 2022-10-03 | 1 | 1959 | 5 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10038 |   | 1 | 2022-11-17 | 2 | 1952 | 2 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10039 |   | 1 | 2022-11-04 | 1 | 1953 | 9 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10040 |   | 1 | 2022-09-22 | 3 | 1937 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 3 | 4 |
| CG-10041 |   | 1 | 2022-09-12 | 1 | 1973 | 3 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10042 |   | 1 | 2022-09-14 | 1 | 1952 | 11 | 1 | 1 | 4 | 1 | 1 | 6 | 0 | 0 | 2 |
| CG-10043 |   | 1 | 2022-10-17 | 1 | 1959 | 12 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 3 | 4 |
| CG-10044 |   | 1 | 2022-11-17 | 1 | 1959 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10045 |   | 1 | 2022-10-18 | 1 | 1948 | 3 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10046 |   | 1 | 2022-10-09 | 4 | 1958 | 3 | 2 | 1 | 3 | 1 | 3 | 1 | 1 | 1 | 4 |
| CG-10047 |   | 1 | 2022-09-23 | 1 | 1964 | 9 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10048 |   | 1 | 2022-10-19 | 3 | 1960 | 4 | 2 | 2 | 3 | 1 | 1 | 1 | 4 | 0 | 3 |
| CG-10049 |   | 1 | 2022-09-29 | 2 | 1977 | 2 | 1 | 3 | 4 | 1 | 4 | 0 | 0 | 0 | 1 |
| CG-10050 |   | 1 | 2022-10-02 | 4 | 1968 | 8 | 1 | 1 | 3 | 1 | 3 | 3 | 0 | 0 | 1 |
| CG-10051 |   | 1 | 2022-09-20 | 3 | 1982 | 6 | 2 | 1 | 5 | 1 | 2 | 4 | 0 | 0 | 2 |
| CG-10052 |   | 1 | 2022-09-14 | 1 | 1958 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10053 |   | 1 | 2022-09-21 | 1 | 1970 | 2 | 2 | 1 | 3 | 1 | 1 | 3 | 3 | 0 | 2 |
| CG-10054 |   | 1 | 2022-09-25 | 4 | 1962 | 7 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10055 |   | 1 | 2022-11-12 | 1 | 1937 | 9 | 2 | 1 | 3 | 1 | 1 | 3 | 1 | 1 | 4 |
| CG-10056 |   | 1 | 2022-09-19 | 3 | 1959 | 10 | 2 | 4 | 2 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10057 |   | 1 | 2022-11-11 | 3 | 1951 | 6 | 1 | 1 | 3 | 1 | 3 | 1 | 1 | 1 | 4 |
| CG-10058 |   | 1 | 2022-09-20 | 1 | 1949 | 12 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 5 |
| CG-10059 |   | 1 | 2022-09-14 | 1 | 1953 | 8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 5 |

… (1,525 more rows and more columns in the original file)
