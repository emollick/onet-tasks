# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WF-214\_employee\_self\_scheduling.pdf

[Open the file](inputs/WF-214_employee_self_scheduling.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
WF-214 effective June 2, 2024. Printed copies are uncontrolled.
Page 1
Employee Self-Scheduling
Procedure
WF-214
Owner
Office of Workforce Strategy
Effective
June 2, 2024
Approved by
Marvin Singh, Vice President
Applies to
Participating units only
Replaces
WF-210 for those units
1. Purpose
To give employees a direct part in building the unit schedule while keeping every shift safely staffed.
Employees in participating units select their own shifts for each six-week period.
2. Definitions
Period: six consecutive weeks beginning on a Sunday. Grid: the online schedule showing open shifts by
day. Core number: the staff required on a shift, by job class. Balancing: the manager’s completion of the
schedule after selection closes. Service date: most recent date of hire, as shown in the personnel record.
3. Employee responsibilities
3.1 Select enough shifts to meet scheduled hours. 3.2 Keep at least 10 hours between shifts. 3.3 Select no
more than four consecutive 12-hour shifts. 3.4 Make selections while the window assigned in Section 4 is
open. 3.5 Report errors in the grid to the manager within 24 hours.
4. Selection calendar
The grid opens 35 days before the period begins. Windows open in order of service, and each remains open
until selection closes.
Days
Window opens for
1 to 3
Group 1: 10 or more years of service
4 to 6
Group 2: at least 3 but fewer than 10 years
7 to 9
Group 3: fewer than 3 years
10 to 14
Balancing by manager. Selection closed.
21
Final schedule posted (two weeks before period begins)
A shift leaves the grid when its core number is met. Service is figured as of the first day the grid opens.
5. Balancing
5.1 The manager reviews the grid for shifts below core number. 5.2 The manager first invites volunteers. 5.3
Shifts still open, including nights, weekends, and holidays, are assigned in inverse order of service among
employees qualified to work them. 5.4 A shift an employee has selected may be moved only to meet a core
number, and in the same order. 5.5 The manager keeps a record of assigned shifts for 12 months.
6. Trades
Employees may trade posted shifts within the same job class. Trades that create overtime need manager
approval.
7. Low census
When census falls below plan, volunteers are released first. Further releases follow the unit’s standing
low-census list.

--- page 2 of 2 ---
WF-214 effective June 2, 2024. Printed copies are uncontrolled.
Page 2
8. Units not participating
Units not listed as participating stay on the rotating master schedule (WF-210), under which weekends,
holidays, and off-shifts rotate equally among employees in a job class without regard to service.
9. Questions
Workforce Strategy, workforce@sapphirerange.org.
```

## analysis\_v3.do

[Open the file](inputs/analysis_v3.do) · DO file, 2 KB

```
* analysis_v3.do
* Choosing to Stay (Lee, Stevens, Webb)  JWIL submission, May 2026
* E. Stevens, 2026-04-28. Stata 17.
* Runs Tables 1-3.

clear all
set more off
cd "S:\SRCHP\SBS\Lee_selfsched\analysis"

* ---- unit file ----
import excel using "unit_file.xlsx", sheet("Units") cellrange(A3:K27) firstrow clear
gen byte selfsched = self_scheduling == "Y"
keep unit_id facility selfsched
save tmp_units, replace

* ---- personnel roster: job class, shift, hire date ----
import excel using "hr_extract_HRX-25-0611.xlsx", sheet("Roster") firstrow clear
gen years = (td(02jun2024) - hire_date) / 365.25
gen byte night = shift == "Night"
gen byte jobcat = 1 if job_class == "CNA/LPN"
replace jobcat = 2 if job_class == "RN"
replace jobcat = 3 if job_class == "Support"
replace jobcat = 4 if job_class == "Tech/Therapist"
keep study_id years night jobcat
save tmp_roster, replace

* ---- survey ----
import delimited using "panel_survey_w1w2.csv", clear varnames(1)
merge m:1 unit_id using tmp_units, nogen assert(match)
merge 1:1 study_id using tmp_roster, nogen assert(match)

gen byte leave1 = inlist(intent_w1, 4, 5)
gen byte leave2 = inlist(intent_w2, 4, 5) if !missing(intent_w2)
gen byte nonwhite = race_eth != "White"

* panel respondents only
keep if w2_complete == 1
drop if missing(leave2)

global X i.leave1 age i.female i.nonwhite i.child_u18 ib1.jobcat i.night years

* ---- Table 1 ----
tabstat leave1 leave2 schedctl_w1 schedctl_w2 age female nonwhite child_u18 years night, by(selfsched) stat(mean sd n)
tab jobcat selfsched, col

* ---- Table 2 ----
logit leave2 i.selfsched $X, or
estimates store m1
logit leave2 i.selfsched c.schedctl_w2 $X, or
estimates store m2
* share explained = 1 - b(m2)/b(m1)
estimates restore m1
scalar b1 = _b[1.selfsched]
estimates restore m2
scalar b2 = _b[1.selfsched]
display "share explained = " 1 - b2/b1

* ---- Table 3 ----
logit leave2 i.selfsched i.leave1 age i.nonwhite i.child_u18 ib1.jobcat i.night years if female == 1, or
logit leave2 i.selfsched i.leave1 age i.nonwhite i.child_u18 ib1.jobcat i.night years if female == 0, or

exit
```

## author\_guidelines\_special\_issues.pdf

[Open the file](inputs/author_guidelines_special_issues.pdf) · PDF, 41 KB

```
JWIL guidelines for authors, special issues, January 2026
Page 1
Journal of Work and Institutional Life
Guidelines for authors: special issues. Revised January 2026
1. Length
Special-issue articles may not exceed 4,000 words. The count includes the abstract, text, quotations, notes,
statements, and references. It excludes tables, figures, and the title page. Articles over the limit are returned
unread. Abstracts may not exceed 150 words.
2. Tables and figures
No more than four in total. Place them in the text near where they are discussed. The journal does not host
online supplements. Analyses that readers need in order to judge the argument must be in the article.
Material that only reviewers need may go in the response memo.
3. Style
American Sociological Association style for citations, references, headings, and tables. Double-space the
text. Report exact p values or confidence intervals.
4. Blind review
Reviewers see the main document, the response memo, and the code. Nothing in those files, including file
properties, headers, and comments, may identify the authors or their institution. The title page goes to the
editor only.
5. What to upload with a revision
(a) Main document, Word, clean copy without tracked changes. (b) Response memo, Word. (c) Title page,
Word, with title, authors, affiliations, corresponding author, word count, acknowledgments, funding
statement, and competing interests statement. (d) Analysis code in any language, as plain text. The code
should reproduce every estimate in the article.
6. Data
Each article carries a data availability statement placed immediately before the references. Where data
cannot be deposited, the statement says why and how a qualified researcher might seek access.
7. Human subjects
State in the text that the research was reviewed by an institutional review board. Do not name the board in
the main document.
8. Authorship and originality
All named authors approve the version submitted. A manuscript under review here may not be under review
elsewhere.
```

## codebook\_v4.docx

[Open the file](inputs/codebook_v4.docx) · Word document, 37 KB

#### Codebook: self-scheduling study

Version 4, March 2, 2026. E. Stevens. Internal. Do not send outside the System.

##### panel_survey_w1w2.csv

One row per wave 1 respondent. 1,412 rows. Wave 1 fielded April 1 to 26, 2024. Wave 2 fielded April 7 to May 2, 2025, to wave 1 respondents still employed in the System. Blank means not asked, not answered, or no wave 2 survey.

| Variable                 | Description                                                                                                                                                   |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| study_id                 | Person identifier. Links to the personnel extract.                                                                                                            |
| unit_id                  | Unit at wave 1, U01 to U24. Self-scheduling status is in unit_file.xlsx.                                                                                      |
| w1_date, w2_date         | Date survey completed.                                                                                                                                        |
| age                      | Age in years at wave 1.                                                                                                                                       |
| female                   | 1 = woman, 0 = man.                                                                                                                                           |
| race_eth                 | Self-reported. Six categories.                                                                                                                                |
| child_u18                | 1 = child under 18 lives in household.                                                                                                                        |
| intent_w1, intent_w2     | “How likely are you to look actively for a job with another employer in the next 12 months?” 1 very unlikely, 2 unlikely, 3 neither, 4 likely, 5 very likely. |
| schedctl_w1, schedctl_w2 | Mean of four items on control over days, start and end times, weekends and holidays, and short-notice changes. 1 to 5, high = more control.                   |
| w2_complete              | 1 = returned a wave 2 survey. Twelve of these left intent_w2 blank.                                                                                           |
| jobsat_w2                | “All in all, how satisfied are you with your job?” 1 to 5, high = satisfied. Wave 2 only.                                                                     |
| burnout_w2               | Mean of seven work-related burnout items, rescaled 1 to 5, high = more burnout. Wave 2 only.                                                                  |

##### hr_extract_HRX-25-0611.xlsx

Roster sheet: one row per wave 1 respondent. Job class, shift, and FTE as of April 2024. hire_date is most recent date of hire. Status is as of May 2, 2025.

Actions sheet: every personnel action between wave 1 and May 2, 2025. A person may have none or more than one. Codes are on the Codes sheet. Leave can be open at the end of the window.

##### unit_file.xlsx

One row per unit, prepared by Workforce Strategy. Headcount is the number invited at wave 1. Prior resignations cover all staff in the unit, not survey respondents only.

##### interview_excerpts.docx

Interviews are numbered separately and cannot be linked to the survey.

##### Conventions

Intends to leave = 4 or 5. Years of service are figured to June 2, 2024. The submitted models use job class, with nursing assistants and practical nurses as the reference category.

## data\_use\_agreement\_DUA-2024-019.pdf

[Open the file](inputs/data_use_agreement_DUA-2024-019.pdf) · PDF, 86 KB

```
--- page 1 of 3 ---
DUA 2024-019
Page 1
Research Data Use Agreement
DUA 2024-019
Sapphire Range Health, Missoula, Montana
Effective March 11, 2024. Amended January 14, 2026 (Section 6).
1. Parties
This agreement is between Sapphire Range Health (the System), acting through its Office of Workforce
Strategy and its Office of Data Governance, and the following investigators at Sapphire Range College of
Health Professions, a division of the System: Michelle Lee (principal investigator), Ethan Stevens, and Wei
Webb.
2. Purpose
The System provides personnel records and access to employees for the study described in Attachment A.
The investigators may publish the results in scholarly outlets.
3. Support
The Office of Workforce Strategy supports the study from cost center 8841 in the amount of $68,400 and
covers 25 percent of the principal investigator’s salaried effort from April 1, 2024 through December 31,
2026. Investigators remain employees of the System throughout.
4. Data provided
4.1 Personnel extract for employees who answer the wave 1 survey: job class and title, shift, full-time
equivalent, hire date, unit, status, and personnel actions with dates.
4.2 Unit file: headcount, vacancy, prior resignations, and participation in self-scheduling.
4.3 Interview access in participating units. Interview records are held apart from personnel and survey
records and may not be linked to them.
5. Protecting employees
5.1 No publication may name the System, a facility, or a unit, or report results for a single facility or unit,
whether by name or by code.
5.2 No count of employees between 1 and 10 may be released. This applies to tables, figures, text, and
output files. It applies as well to any percentage, rate, or total from which such a count could be worked out,
alone or together with other figures released. Zero may be reported.
5.3 A person quoted from an interview may be described by job class and by length of service in three bands
(under 3 years, 3 to 9 years, 10 or more years) and by nothing else. Details within a quotation that would let
a coworker recognize the speaker must be removed or made general, and the change marked.
5.4 Sections 5.1 through 5.3 apply to anything that leaves the System, including correspondence with editors
and reviewers.
6. Review before release
6.1 The investigators send each manuscript, and each later version that contains new estimates or new
quotations, to the Office of Data Governance before it is submitted. Accompanying correspondence with the
journal is sent with it.

--- page 2 of 3 ---
DUA 2024-019
Page 2
6.2 Data Governance completes its review within 15 business days. Day 1 is the first business day after
receipt.
6.3 The review covers Section 5 only. The System does not approve, edit, or delay findings, conclusions, or
recommendations, whatever they may be.
7. Sharing
Person-level data may not leave the System, with or without identifiers. Analysis code may be shared. A
researcher who wishes to check results may apply to the Office of Data Governance for supervised on-site
access.
8. Contact
Amanda Tanaka, Manager, Data Governance, atanaka@sapphirerange.org. Quote DUA 2024-019.
Marvin Singh
Amanda Tanaka
Michelle Lee
Vice President, Workforce Strategy
Manager, Data Governance
Principal Investigator
signed March 8, 2024
signed March 11, 2024
signed March 7, 2024

--- page 3 of 3 ---
DUA 2024-019
Page 3
Attachment A. Study description
From IRB application 24-0117, approved March 4, 2024
Title. Self-scheduling and workforce stability in hospital units.
Design. Two-wave survey of employees in 24 units, with linked personnel records. Eight units will move to
self-scheduling under WF-214 in June 2024. Units join by manager request or director nomination. Sixteen
units remain on the rotating master schedule.
Primary outcome. Voluntary separation from the System between wave 1 and wave 2, from personnel
records (action codes V01 through V04; retirements are not counted).
Secondary outcomes. Intention to leave, schedule control, job satisfaction, and burnout, from the survey,
among employees still employed at wave 2.
Interviews. Fifteen to twenty employees of participating units, October to December 2024.
Subgroup analyses. None specified in advance.
Consent. Survey and interview participants consent to publication of results in a form that does not identify
them.
```

## decision\_letter\_JWIL-2026-0417.pdf

[Open the file](inputs/decision_letter_JWIL-2026-0417.pdf) · PDF, 66 KB

```
--- page 1 of 2 ---
JWIL-2026-0417 decision and reviews
Page 1
Journal of Work and Institutional Life
Editorial decision. Manuscript JWIL-2026-0417. September 4, 2026
Title: Choosing to Stay: How Self-Scheduling Keeps Hospital Workers
Special issue: Time and Control at Work
Decision: Revise and resubmit (major revision)
Revision due: Friday, October 9, 2026, 5:00 p.m. Mountain
Dear authors,
Two reviewers have now read your manuscript, and I have read it alongside their reports. Both see a paper
here. Both also ask for a good deal of work. I am inviting a revision for the special issue on Time and
Control at Work. The issue goes to production in December, so I can offer one round and no extension.
The reviewers disagree in places. Reviewer 1 thinks you claim too much; Reviewer 2 thinks you claim too
little. I will not settle that for you. Take a position, carry it through the whole paper, and defend it in the
response memo. Where you decline a request, say so plainly and give your reason. I would much rather read
a reasoned refusal than a grudging paragraph.
My own requirements:
E1. Keep to the special-issue limit of 4,000 words. See the author guidelines for what counts. Reviewer 2
has asked for several additions, and you will have to decide what makes way for them.
E2. Add a data availability statement. We ask authors to deposit data with the article or explain why they
cannot.
E3. In the response memo, quote or number every point and say what changed and where. Reviewers will
see the memo and the new manuscript together.
Sincerely,
Lawrence Schmidt, Editor
Reviewer 1
This is a clearly written paper on a question worth asking. A policy that changed in some units and not
others, with surveys on either side of the change, is a real asset. My concerns are with the analysis and with
how the results are described.
1.1 The causal language runs ahead of the design. “Reduces,” “effect,” and “keeps” appear throughout.
Either earn these words or drop them.
1.2 Self-scheduling was adopted by units, but the models treat 931 workers as independent observations.
Please re-estimate with standard errors clustered by unit, or with a random intercept for unit.
1.3 About a third of the wave 1 sample is gone by wave 2, and the paper gives this two sentences. Please add
a comparison of those who stayed in the sample with those who did not on wave 1 characteristics, and
re-estimate Model 1 with inverse probability weights for participation in wave 2. If the estimate holds up I
would regard the matter as settled.
1.4 Workers may be less inclined to leave for reasons that have little to do with scheduling. The survey
evidently measured job satisfaction and burnout at wave 2. These, with schedule control, belong in the main

--- page 2 of 2 ---
JWIL-2026-0417 decision and reviews
Page 2
model as controls. An association that survives them would be far more convincing.
1.5 The outcome is one item, cut at 4. Does the result depend on the cut?
1.6 Odds ratios tell most readers very little. Please give differences in predicted probabilities.
Reviewer 2
I enjoyed this paper and I want to see it published. Scholarship on time at work has been waiting for a study
of hospital workers below the rank of physician. The authors are sitting on more than they realize, and my
comments are meant to make them bolder.
2.1 The paper undersells its design. You have a change in policy, a comparison group, and measures before
and after. That is a natural experiment, and you should call it one in the title or the abstract. There is no need
to apologize in the limitations section for what most of us would envy.
2.2 The gender finding is the most exciting thing in the manuscript and it arrives late. It should be the spine
of the paper. I would like to see two or three more pages on gendered organizations in the front half, and a
discussion organized around why control over time pays off for women and not for men.
2.3 Self-scheduling is something of a black box. What happens on the day the grid opens? The setting
section describes the policy in a few sentences, and I could not picture it.
2.4 The interviews are thin. Four quotations, and they all say the same thing. Surely 18 people had more to
tell you. Use more of this material, and say how people were chosen for interview and how excerpts were
chosen for the paper.
2.5 Readers need to know who is speaking. Please identify each person quoted by job title, hospital, unit,
gender, race, and years on the job.
2.6 I would also like a table showing, for each of the 24 units, its racial and gender composition and the
percentage intending to leave before and after. This would let readers see the pattern for themselves and
would speak to race, on which the paper is silent.
2.7 Turnover has a long research literature of its own, in sociology and in management, and the manuscript
hardly touches it.
2.8 The practical recommendation is too timid for the evidence. Tell hospitals to do this.
```

## hr\_extract\_HRX-25-0611.xlsx

[Open the file](inputs/hr_extract_HRX-25-0611.xlsx) · Excel workbook, 74 KB

**Sheet: Roster**

| study\_id | unit\_id\_apr2024 | job\_class | job\_title | shift | fte | hire\_date | status\_2025\_05\_02 | unit\_id\_2025\_05\_02 |
|---|---|---|---|---|---|---|---|---|
| SS-10095 | U24 | RN | Charge Nurse | Day | 1 | 2023-07-08 | Active | U24 |
| SS-10096 | U11 | RN | Charge Nurse | Rotating | 1 | 2021-10-08 | Active | U11 |
| SS-10105 | U15 | Support | Transport Aide | Evening | 1 | 2023-12-30 | Active | U15 |
| SS-10112 | U03 | CNA/LPN | Nursing Assistant | Rotating | 1 | 2021-07-25 | Active | U03 |
| SS-10134 | U01 | RN | Charge Nurse | Day | 0.9 | 2018-06-09 | Active | U01 |
| SS-10150 | U16 | RN | Registered Nurse II | Day | 0.75 | 2019-12-28 | Active | U16 |
| SS-10171 | U23 | Tech/Therapist | Patient Care Technician | Day | 0.9 | 2011-04-11 | Active | U23 |
| SS-10199 | U01 | CNA/LPN | Licensed Practical Nurse | Evening | 0.9 | 2017-09-08 | Active | U01 |
| SS-10213 | U07 | Tech/Therapist | Monitor Technician | Night | 0.9 | 2017-07-23 | Active | U07 |
| SS-10224 | U14 | CNA/LPN | Licensed Practical Nurse | Rotating | 1 | 2023-04-03 | Leave | U14 |
| SS-10253 | U02 | CNA/LPN | Nursing Assistant | Night | 1 | 2022-03-08 | Active | U02 |
| SS-10297 | U16 | Tech/Therapist | Monitor Technician | Rotating | 0.9 | 2016-02-26 | Active | U16 |
| SS-10341 | U13 | Tech/Therapist | Monitor Technician | Evening | 1 | 2019-01-24 | Separated |   |
| SS-10342 | U13 | RN | Registered Nurse II | Day | 1 | 2013-06-22 | Active | U13 |
| SS-10344 | U15 | Support | Unit Clerk | Day | 0.9 | 2013-05-05 | Active | U15 |
| SS-10367 | U09 | RN | Registered Nurse II | Day | 0.75 | 2007-08-31 | Active | U09 |
| SS-10400 | U11 | Tech/Therapist | Patient Care Technician | Night | 0.6 | 2023-12-12 | Active | U11 |
| SS-10425 | U15 | CNA/LPN | Nursing Assistant | Day | 0.75 | 2019-05-19 | Active | U15 |
| SS-10437 | U02 | CNA/LPN | Nursing Assistant | Evening | 0.5 | 2005-04-13 | Active | U02 |
| SS-10442 | U11 | RN | Registered Nurse II | Day | 0.9 | 2018-01-27 | Active | U11 |
| SS-10454 | U09 | Tech/Therapist | Monitor Technician | Day | 0.6 | 2020-10-21 | Active | U09 |
| SS-10486 | U04 | Support | Transport Aide | Rotating | 0.6 | 2022-09-28 | Active | U04 |
| SS-10502 | U15 | CNA/LPN | Licensed Practical Nurse | Rotating | 1 | 2006-12-25 | Active | U15 |
| SS-10524 | U23 | Tech/Therapist | Respiratory Therapist | Day | 0.5 | 2016-09-20 | Active | U23 |
| SS-10525 | U01 | Tech/Therapist | Imaging Technologist | Night | 1 | 2003-11-02 | Active | U01 |
| SS-10534 | U07 | CNA/LPN | Nursing Assistant | Night | 0.75 | 2013-01-18 | Active | U07 |
| SS-10548 | U21 | RN | Registered Nurse II | Evening | 0.9 | 2021-06-23 | Active | U21 |
| SS-10562 | U08 | RN | Registered Nurse | Night | 1 | 2021-08-28 | Active | U08 |
| SS-10583 | U04 | Support | Transport Aide | Evening | 1 | 2010-09-16 | Active | U04 |
| SS-10585 | U13 | Tech/Therapist | Imaging Technologist | Day | 1 | 2022-09-27 | Active | U13 |
| SS-10603 | U10 | CNA/LPN | Licensed Practical Nurse | Night | 0.75 | 2016-11-20 | Active | U10 |
| SS-10624 | U15 | RN | Charge Nurse | Rotating | 0.9 | 2020-11-17 | Active | U15 |
| SS-10629 | U20 | RN | Registered Nurse | Evening | 1 | 2010-05-13 | Active | U20 |
| SS-10669 | U02 | Support | Transport Aide | Day | 0.9 | 2012-06-04 | Active | U02 |
| SS-10681 | U21 | RN | Charge Nurse | Night | 1 | 2016-09-05 | Active | U21 |
| SS-10685 | U15 | Tech/Therapist | Patient Care Technician | Rotating | 0.75 | 2019-10-15 | Active | U15 |
| SS-10697 | U18 | RN | Charge Nurse | Evening | 0.9 | 2022-01-14 | Active | U18 |
| SS-10718 | U01 | RN | Registered Nurse II | Evening | 0.5 | 2018-05-27 | Separated |   |
| SS-10725 | U17 | CNA/LPN | Nursing Assistant | Day | 0.5 | 2019-09-18 | Active | U17 |
| SS-10726 | U07 | RN | Registered Nurse II | Night | 1 | 2017-02-02 | Active | U07 |
| SS-10738 | U02 | RN | Charge Nurse | Day | 1 | 2019-11-19 | Active | U02 |
| SS-10752 | U02 | Tech/Therapist | Imaging Technologist | Rotating | 0.9 | 2019-05-05 | Separated |   |
| SS-10791 | U09 | RN | Registered Nurse II | Night | 0.75 | 1991-11-01 | Active | U09 |
| SS-10836 | U20 | RN | Registered Nurse II | Day | 1 | 2011-11-08 | Separated |   |
| SS-10903 | U09 | CNA/LPN | Nursing Assistant | Day | 0.9 | 2018-12-17 | Separated |   |
| SS-10913 | U22 | CNA/LPN | Nursing Assistant | Rotating | 1 | 2007-02-27 | Active | U02 |
| SS-10967 | U19 | CNA/LPN | Nursing Assistant | Evening | 1 | 2022-11-26 | Separated |   |
| SS-10970 | U20 | RN | Charge Nurse | Day | 1 | 2021-02-14 | Active | U20 |
| SS-11001 | U17 | CNA/LPN | Nursing Assistant | Night | 0.75 | 2021-12-09 | Active | U17 |
| SS-11034 | U24 | RN | Registered Nurse | Day | 0.9 | 2023-10-06 | Separated |   |
| SS-11080 | U07 | RN | Charge Nurse | Day | 1 | 2008-11-01 | Active | U07 |
| SS-11112 | U22 | Tech/Therapist | Respiratory Therapist | Day | 0.6 | 2018-07-16 | Active | U22 |
| SS-11143 | U04 | RN | Registered Nurse | Night | 1 | 2023-08-09 | Active | U04 |
| SS-11160 | U13 | RN | Registered Nurse II | Day | 0.75 | 2023-04-30 | Separated |   |
| SS-11166 | U20 | Tech/Therapist | Respiratory Therapist | Day | 1 | 2021-07-08 | Active | U20 |
| SS-11205 | U01 | RN | Charge Nurse | Evening | 1 | 2018-09-05 | Active | U01 |
| SS-11246 | U24 | RN | Charge Nurse | Day | 0.9 | 2023-04-21 | Active | U24 |
| SS-11262 | U04 | RN | Registered Nurse II | Night | 1 | 2016-12-13 | Separated |   |
| SS-11274 | U20 | RN | Registered Nurse | Day | 0.75 | 2020-03-18 | Active | U20 |

… (1,353 more rows in the original file)

**Sheet: Actions**

| study\_id | action\_code | effective\_date |
|---|---|---|
| SS-39752 | V03 | 2024-04-10 |
| SS-23577 | V04 | 2024-04-24 |
| SS-11160 | V01 | 2024-04-27 |
| SS-16196 | V04 | 2024-04-29 |
| SS-38102 | V03 | 2024-04-29 |
| SS-22743 | V03 | 2024-04-30 |
| SS-20795 | V03 | 2024-05-05 |
| SS-30189 | V03 | 2024-05-07 |
| SS-30286 | V03 | 2024-05-08 |
| SS-28363 | V04 | 2024-05-12 |
| SS-13319 | V04 | 2024-05-15 |
| SS-19457 | V02 | 2024-05-16 |
| SS-20566 | V01 | 2024-05-19 |
| SS-12315 | V03 | 2024-05-21 |
| SS-18607 | V01 | 2024-05-21 |
| SS-31755 | V01 | 2024-05-24 |
| SS-37716 | V01 | 2024-05-26 |
| SS-30017 | V04 | 2024-05-31 |
| SS-39006 | V01 | 2024-05-31 |
| SS-37526 | V03 | 2024-06-10 |
| SS-14251 | V04 | 2024-06-12 |
| SS-14601 | V01 | 2024-06-13 |
| SS-20904 | V01 | 2024-06-14 |
| SS-14664 | V04 | 2024-06-16 |
| SS-18885 | V01 | 2024-06-18 |
| SS-23025 | V01 | 2024-06-18 |
| SS-31903 | L01 | 2024-06-18 |
| SS-11143 | L01 | 2024-06-19 |
| SS-12539 | V03 | 2024-06-19 |
| SS-15575 | V01 | 2024-06-19 |
| SS-17817 | V02 | 2024-06-19 |
| SS-18948 | I02 | 2024-06-19 |
| SS-37375 | V04 | 2024-06-19 |
| SS-33167 | V02 | 2024-06-21 |
| SS-18179 | V01 | 2024-06-22 |
| SS-14080 | V04 | 2024-06-23 |
| SS-34053 | I01 | 2024-06-23 |
| SS-14704 | L01 | 2024-06-24 |
| SS-15606 | V02 | 2024-06-24 |
| SS-12453 | V01 | 2024-06-27 |
| SS-18447 | L01 | 2024-06-28 |
| SS-16691 | I01 | 2024-06-29 |
| SS-25211 | L01 | 2024-06-30 |
| SS-25937 | V02 | 2024-06-30 |
| SS-36041 | T01 | 2024-07-02 |
| SS-24174 | V04 | 2024-07-03 |
| SS-26144 | L01 | 2024-07-03 |
| SS-32660 | V03 | 2024-07-03 |
| SS-18662 | L01 | 2024-07-04 |
| SS-26452 | I01 | 2024-07-04 |
| SS-27779 | T01 | 2024-07-04 |
| SS-24354 | L01 | 2024-07-09 |
| SS-18800 | V03 | 2024-07-10 |
| SS-15363 | V01 | 2024-07-11 |
| SS-30131 | V02 | 2024-07-11 |
| SS-23773 | V01 | 2024-07-13 |
| SS-36639 | I03 | 2024-07-13 |
| SS-29178 | L01 | 2024-07-14 |
| SS-33488 | V03 | 2024-07-14 |

… (413 more rows in the original file)

**Sheet: Codes**

| code | category | description |
|---|---|---|
| V01 | Voluntary | Resigned - other employment |
| V02 | Voluntary | Resigned - personal / family |
| V03 | Voluntary | Resigned - schedule or working conditions |
| V04 | Voluntary | Resigned - relocation |
| V05 | Voluntary | Retirement |
| I01 | Involuntary | Discharge - performance |
| I02 | Involuntary | Discharge - conduct or attendance |
| I03 | Involuntary | Job abandonment (no call / no show, 3 shifts) |
| T01 | Movement | Transfer to another unit |
| S02 | Status change | Conversion to PRN (per diem), same unit |
| L01 | Leave | Leave of absence - start |
| L02 | Leave | Leave of absence - return |
| Extract HRX-25-0611, run 2025-05-05. Covers all wave 1 respondents. Status as of 2025-05-02 (close of wave 2). Separated employees show no current unit. |   |   |

## interview\_excerpts.docx

[Open the file](inputs/interview_excerpts.docx) · Word document, 38 KB

#### Interview excerpts, self-scheduling units

Compiled by Wei Webb, February 9, 2026. Internal working file. 18 interviews, October 8 to December 12, 2024.

How people were found: each of the eight managers was asked for names of staff who might be willing to talk, and I took volunteers from those lists. Everyone was working in the unit on the day we spoke. I did not reach anyone who had already left. I pulled these excerpts by code (choosing, balancing, fairness, staying). An asterisk marks the four used in the May manuscript.

**INT-01** U01. Registered Nurse II, days. woman, White, 22 years.

> \* “Before, I got a piece of paper that told me my life for six weeks. Now I open the grid and I pick. I know that sounds small. It is not small.”
>
> “I set an alarm for the first morning. By lunch I’m done. I have my weekends off through the whole period and I know it before the young ones have even logged in. I do think about that sometimes.”

**INT-02** U16. Respiratory Therapist, days. man, White, 17 years.

> \* “Wednesdays are mine now. I put the shifts where they go and I keep Wednesdays. I have not missed one since we started.”

**INT-03** U13. Registered Nurse, rotating. woman, White, 14 years.

> \* “I had one foot out the door, I’ll be honest with you. I had the application filled out for the clinic. I’m not going anywhere now. Where else am I going to get this?”

**INT-04** U23. Licensed Practical Nurse, evenings. woman, American Indian (Salish), 19 years.

> \* “They finally treat us like grown-ups. You treat people like grown-ups and they stay.”
>
> “I’m the only one on the floor who dances at Arlee every Fourth of July, so everybody knows why I’m gone that week. I used to have to ask. Now I get in on day one and it’s just blocked.”

**INT-05** U01. Nursing Assistant, nights. woman, Hispanic, 1 year.

> “My window opens on day seven. You know what’s there on day seven? Saturday night. Saturday night and Sunday night. They call it picking.”

**INT-06** U09. Registered Nurse, nights. man, White, 2 years.

> “I’m the only guy who’s a labor nurse in this building, so you’ll have to hide this one. On the old rotation I worked every third weekend. Same as everybody. Since June I’ve worked all but three.”
>
> “I’ve already talked to the place across town. I haven’t told my manager. It isn’t the nights, I took the job knowing about nights. It’s that nobody else has to do them anymore.”

**INT-07** U03. Patient Care Technician, rotating. woman, White, 8 months.

> “People say give it time, you’ll move up. Two years and four months until I move up. I counted.”

**INT-08** U19. Registered Nurse, days. woman, White, 6 years.

> “Middle of the pack. I get most of what I want. Christmas I don’t get, but I can see who did, and it was the same four people as last year.”

**INT-09** U07. Physical therapy aide, days. woman, multiracial, 4 years.

> “It’s better for me. I have class two nights a week and I can build around that. The manager used to lose my request slips.”

**INT-10** U16. Monitor Technician, nights. man, American Indian (Blackfeet), 2 years.

> “We had five new people start on nights in the summer and three are gone. They didn’t say it was the grid. They said they couldn’t get a weekend. That’s the grid.”

**INT-11** U13. Charge Nurse, days. woman, White, 9 years.

> “I do the balancing when our manager’s out. You go to the bottom of the list and work up. That’s the rule. So it’s the same names every time, and I’m the one who has to look at them.”
>
> “The ones at the bottom come to me, not to the manager. ‘Is there any way.’ No, there’s no way. There used to be a way, because it was my turn too.”

**INT-12** U01. Environmental Services Aide, evenings. man, Black, 11 years.

> “I was here under the old system and I got stuck plenty. I earned this. But my nephew works on the fourth floor and he says it’s a seniority club, and I can’t tell him it isn’t.”

**INT-13** U23. Registered Nurse, rotating. woman, White, 1 year.

> “I like it, actually. I don’t have kids, I’ll work a Saturday. I like seeing the whole thing laid out. I just wish it opened the same day for everyone.”

**INT-14** U09. Registered Nurse, days. woman, White, 26 years.

> “We worked it out among ourselves before. You’d take a bad one for somebody and they’d remember. Nobody owes anybody now. It’s between you and the computer.”

**INT-15** U19. Nursing Assistant, rotating. woman, White, 5 years.

> “I’ve got my mom on Tuesdays and Thursdays. If I log in the minute it opens for us I can usually keep those. If I’m on shift that morning, I can’t.”

**INT-16** U03. Registered Nurse II, nights. woman, Asian (Hmong), 12 years.

> “My sister-in-law is on another floor, no self-scheduling, and they all still rotate. She thinks I’m spoiled. I said, you should see who’s paying for it.”

**INT-17** U07. Unit Clerk, days. woman, White, 7 years.

> “Honestly nothing much changed for me. There are two of us. We look at each other and decide.”

**INT-18** U13. Nursing Assistant, evenings. woman, Hispanic, 2 years.

> “I gave notice last week. Please don’t put that in until I’m gone. My little boy’s in kindergarten, and I have not had a Saturday with him since school started. They asked me to fill out a form and I wrote ‘personal.’”

## manuscript\_JWIL-2026-0417.docx

[Open the file](inputs/manuscript_JWIL-2026-0417.docx) · Word document, 47 KB

**Choosing to Stay: How Self-Scheduling Keeps Hospital Workers**

#### ABSTRACT

Unpredictable and employer-controlled schedules are a defining hardship of service work, and hospitals lose workers because of them. We examine what happens when hospital workers choose their own shifts. Using a two-wave panel survey of workers in 24 units of a multi-hospital health system, eight of which adopted self-scheduling between waves, we find that self-scheduling reduces turnover. Workers in self-scheduling units had 41.1 percent lower odds of intending to leave at follow-up than workers on conventional rotating schedules. Greater schedule control accounts for 59 percent of the effect. The effect is concentrated among women and absent among men, consistent with the view that control over time matters most to those who carry the larger share of care work at home. Interviews with workers in self-scheduling units show how choosing one’s shifts restores dignity and commitment. We conclude that control over time is a lever for retention in feminized care work.

Keywords: schedule control; turnover; hospitals; gender; care work

Hospitals run through the night, and somebody has to be there. For most of the last century the question of who works which night was settled by a manager with a pencil, and more recently by a manager with software. The people who do the work learn their schedules after the fact. They trade shifts in break rooms, call in favors, miss recitals, and, when the costs mount, leave. Hospital turnover is usually discussed as a problem of pay or of burnout. We argue that it is also a problem of time: of who holds authority over the hours of other people’s lives.

Sociologists have shown that schedules are a central axis of inequality at work. Unstable schedules harm the sleep, mood, and family routines of hourly workers (Schneider and Harknett 2019). Control over schedules is distributed along lines of class and gender, with professionals enjoying a latitude that aides and technicians do not (Gerstel and Clawson 2018). Where employers have handed control to workers, work-family conflict has fallen (Kelly, Moen, and Tranby 2011). What has been missing is evidence from settings in which the work cannot be moved, shortened, or done from home. A software team can shift its hours. An intensive care unit cannot.

This article asks whether giving hospital workers control over their shifts keeps them in their jobs. In June of 2024 eight units in a multi-hospital health system moved from manager-built rotating schedules to self-scheduling. Sixteen units did not. We surveyed workers in all 24 units before the change and again about a year afterward, and we interviewed workers in the units that changed. We find that self-scheduling reduces turnover, that it does so by raising workers’ sense of control over their time, and that its benefits accrue to women.

The article makes three contributions. First, it extends the study of schedule control from white-collar settings to round-the-clock care work. Second, it identifies schedule control as the mechanism that connects an organizational policy to workers’ attachment to their jobs. Third, it shows that the payoff to control is gendered, which places time at the center of a theory of gendered organizations.

#### TIME, CONTROL, AND ATTACHMENT TO WORK

##### Schedules as a Terrain of Control

Control over working time has been contested for as long as there has been wage labor. In service work, employers have met uncertain demand by passing it on to workers, who absorb it as short notice, cancelled shifts, and hours that rise and fall from week to week (Lambert 2008). These practices belong to a broader shift of risk from firms to workers that has made employment more precarious across the occupational structure (Kalleberg 2011). Schneider and Harknett (2019) show, for retail and food service workers, that unstable and unpredictable schedules are associated with psychological distress, poor sleep, and unhappiness.

Hospitals differ from stores in ways that matter for this argument. Demand is less elastic. Staffing is regulated, and a shift that goes unfilled endangers patients. Workers are more credentialed and, in many specialties, scarce. Yet hospitals share with retail the basic structure in which a manager assigns and a worker complies. Clawson and Gerstel (2014), studying physicians, nurses, emergency medical technicians, and nursing assistants, describe a web of time in which one person’s schedule change sets off changes in the schedules of others. In their account unpredictability is the normal condition of the work, and the ability to control it depends on class and gender.

Research on schedule control has found wide benefits for workers who have it. In shift work, control over one’s schedule is associated with better health and less work-family strain, net of the shift itself (Fenwick and Tausig 2001). Cross-national evidence shows that control over schedules and hours goes with greater job satisfaction and organizational commitment and less work-family conflict, and that women are less likely than men to have it (Lyness et al. 2012). These studies compare workers who have control with workers who do not. A smaller body of work examines what happens when an employer changes its policy. Kelly, Moen, and Tranby (2011) studied a results-only work initiative at a corporate headquarters and found that it raised schedule control and, through it, improved work-family fit. A later field experiment in an information technology workforce found that it reduced work-family conflict (Kelly et al. 2014).

##### From Control to Retention

Why should control over time keep workers in their jobs? Hirschman’s (1970) classic account holds that members of a declining organization may leave it or try to change it, and that loyalty governs the choice between the two. Self-scheduling can be understood as institutionalized voice. A worker who can say which nights she will work has less need to threaten to leave. She also gains something that a competing employer may not offer. On both counts control over scheduling should strengthen attachment.

We expect schedule control to be the mechanism. Self-scheduling may affect workers in other ways, for example by changing which coworkers they see or how fairly they believe managers treat them. But its most direct effect is on the capacity to decide when to work. If control is what matters, then the association between self-scheduling and workers’ intentions to leave should shrink when control is taken into account.

Hypothesis 1: Self-scheduling reduces turnover.

Hypothesis 2: The effect of self-scheduling on turnover operates through schedule control.

##### Gendered Organizations and the Payoff to Control

Acker (1990) argued that organizations are not gender neutral. The abstract worker around whom jobs are designed is a worker without obligations outside the job, and that worker is implicitly a man. Nowhere is the fiction more visible than in round-the-clock schedules that presume someone else is at home. Hospital work is done mostly by women, many of whom carry the larger share of care for children and parents. Hochschild (1997) showed that even where family-friendly policies exist workers may not use them, because the culture of the workplace makes time away costly. A policy that applies to everyone in a unit avoids this problem, since no one has to ask.

If women carry more of the work at home, control over time at work should be worth more to them. Men in feminized occupations, by contrast, have been shown to enjoy advantages that may make them less sensitive to the conditions of any one job (Williams 1992). We therefore expect the effect of self-scheduling to differ by gender.

Hypothesis 3: The effect of self-scheduling on turnover is stronger for women than for men.

#### SETTING

The study was conducted in a health system that operates several hospitals in the Mountain West. Before the change all 24 study units used a rotating master schedule. A unit manager built the schedule for each six-week period and posted it two weeks in advance. Requests were accepted but not guaranteed.

In June 2024 eight units adopted self-scheduling. Under the new policy each worker selects shifts for the coming six-week period from an online grid, subject to the number of staff the unit needs on each shift and to rules on rest between shifts. When selection closes, the manager reviews the grid, fills what remains, and posts the schedule. Workers may trade shifts after posting. The policy covers nurses, aides, technicians, therapists, and support staff alike. It did not change pay, staffing levels, or the number of hours that workers were expected to work. The remaining 16 units kept the rotating schedule throughout the study. Because some units changed and others did not, the setting allows us to compare workers who gained control over their schedules with similar workers who did not.

#### DATA AND METHODS

##### Survey

We invited all 2,218 workers employed in the 24 units in April 2024 to complete an online survey, two months before self-scheduling began. A total of 1,412 did so, a response rate of 63.7 percent. In April 2025 we invited wave 1 respondents who were still employed in the system to complete a second survey, and 943 did so. We exclude 12 who skipped the question on intention to leave. The analytic sample is 931 workers who took part in both waves, 304 of them in self-scheduling units. The 469 wave 1 respondents who did not complete wave 2 had left the system, were on leave, or did not respond. They do not differ from the analytic sample in gender or in race.

##### Measures

Turnover. Workers were asked how likely they were to look actively for a job with another employer in the next 12 months, from 1 (very unlikely) to 5 (very likely). We code responses of 4 or 5 as intending to leave. Intention to leave is a widely used indicator of turnover and allows us to observe attachment before a worker acts on it.

Self-scheduling. Workers are coded 1 if they were employed at wave 1 in a unit that adopted self-scheduling and 0 otherwise.

Schedule control. At each wave workers rated their control over four aspects of their schedules: which days they work, when shifts begin and end, whether they work weekends and holidays, and their ability to change a shift on short notice. The scale is the mean of the four items and runs from 1 to 5 (alpha = .81 at wave 1 and .84 at wave 2).

Controls. All models adjust for intention to leave at wave 1, age, gender, race and ethnicity (White or not), whether a child under 18 lives at home, job class, night shift, and years of service. Job class, shift, and date of hire come from personnel records. Wave 1 intention to leave absorbs stable differences between workers in their attachment to the job. Table 1 describes the sample.

**Table 1. Characteristics of the Analytic Sample**

|                                      | **Self-scheduling** | **Rotating schedule** | **All**     |
|--------------------------------------|---------------------|-----------------------|-------------|
| Intends to leave, wave 1             | 21.1%               | 24.9%                 | 23.6%       |
| Intends to leave, wave 2             | 24.0%               | 34.9%                 | 31.4%       |
| Schedule control, wave 1             | 2.85 (0.70)         | 2.83 (0.72)           | 2.84 (0.72) |
| Schedule control, wave 2             | 3.32 (0.74)         | 2.89 (0.69)           | 3.03 (0.73) |
| Age                                  | 40.1 (8.8)          | 38.8 (8.6)            | 39.2 (8.7)  |
| Women                                | 79.3%               | 80.9%                 | 80.3%       |
| Not White                            | 19.4%               | 21.2%                 | 20.6%       |
| Child under 18 at home               | 48.0%               | 45.1%                 | 46.1%       |
| Years of service                     | 7.6 (6.8)           | 7.2 (6.4)             | 7.3 (6.5)   |
| Registered nurse                     | 47.4%               | 45.1%                 | 45.9%       |
| Nursing assistant or practical nurse | 25.3%               | 26.0%                 | 25.8%       |
| Technician or therapist              | 14.8%               | 17.2%                 | 16.4%       |
| Support staff                        | 12.5%               | 11.6%                 | 11.9%       |
| Night shift                          | 16.4%               | 21.9%                 | 20.1%       |
| N                                    | 304                 | 627                   | 931         |

Note: Means with standard deviations in parentheses, or percentages.

##### Interviews

Between October and December of 2024 we interviewed 18 workers in the eight self-scheduling units. Interviews lasted 35 to 70 minutes and covered how shifts were chosen, what had changed since the rotating schedule, and how workers thought about their future in the job. Interviews were recorded, transcribed, and coded for themes of control, fairness, and commitment. We use them to illustrate the mechanism that links self-scheduling to retention.

##### Analytic Strategy

We estimate logistic regression models of intention to leave at wave 2. The first model includes self-scheduling and the controls. The second adds schedule control at wave 2, and we use the change in the coefficient for self-scheduling to assess how much of the effect is explained by control. We then estimate the first model separately for women and for men. We report odds ratios with conventional standard errors.

#### RESULTS

##### Self-Scheduling Reduces Turnover

At follow-up 24.0 percent of workers in self-scheduling units intended to leave, against 34.9 percent of workers in rotating-schedule units. Model 1 of Table 2 shows that the difference holds when we adjust for wave 1 intention and for worker and job characteristics. Self-scheduling reduces the odds of turnover by 41.1 percent (OR = 0.59, p = .002). Hypothesis 1 is supported. As expected, workers who intended to leave at wave 1 were much more likely to say so again at wave 2 (OR = 4.44).

##### Schedule Control Is the Mechanism

Model 2 adds schedule control at wave 2. Each additional point on the control scale lowers the odds of intending to leave by 58.4 percent (OR = 0.42, p \< .001). When schedule control is taken into account the coefficient for self-scheduling falls from −0.53 to −0.22 and is no longer statistically significant. Control over schedules accounts for 59 percent of the effect of self-scheduling on turnover. Hypothesis 2 is supported.

**Table 2. Logistic Regression of Intention to Leave at Wave 2**

|                          | **Model 1**               | **Model 2**               |
|--------------------------|---------------------------|---------------------------|
| Self-scheduling          | 0.59\*\* \[0.42, 0.82\]   | 0.80 \[0.57, 1.14\]       |
| Schedule control, wave 2 |                           | 0.42\*\*\* \[0.33, 0.53\] |
| Intends to leave, wave 1 | 4.44\*\*\* \[3.20, 6.14\] | 4.44\*\*\* \[3.17, 6.22\] |
| Age (years)              | 1.02 \[0.99, 1.04\]       | 1.01 \[0.99, 1.04\]       |
| Woman                    | 0.80 \[0.56, 1.16\]       | 0.80 \[0.55, 1.17\]       |
| Not White                | 0.94 \[0.65, 1.35\]       | 0.99 \[0.67, 1.45\]       |
| Child under 18 at home   | 1.23 \[0.91, 1.66\]       | 1.25 \[0.92, 1.71\]       |
| Registered nurse         | 0.93 \[0.64, 1.34\]       | 0.88 \[0.60, 1.29\]       |
| Support staff            | 0.97 \[0.58, 1.63\]       | 0.96 \[0.56, 1.63\]       |
| Technician or therapist  | 1.06 \[0.67, 1.68\]       | 1.01 \[0.63, 1.63\]       |
| Night shift              | 1.23 \[0.85, 1.77\]       | 1.26 \[0.86, 1.83\]       |
| Years of service         | 0.96\*\* \[0.93, 0.99\]   | 0.98 \[0.95, 1.01\]       |
| N                        | 931                       | 931                       |

Note: Odds ratios with 95 percent confidence intervals in brackets. Reference job class is nursing assistant or practical nurse. \*p \< .05, \*\*p \< .01, \*\*\*p \< .001 (two-tailed).

##### The Effect Is Found among Women

Table 3 presents Model 1 separately for women and for men. Among women, self-scheduling reduces the odds of turnover by 42.7 percent, and the effect is highly significant (OR = 0.57, p = .003). Among men the effect is not statistically significant (OR = 0.70, p = .346). Self-scheduling keeps women and does not affect men. Hypothesis 3 is supported. The finding fits the expectation that control over time has the greatest value for workers whose time at home is also spoken for.

**Table 3. Logistic Regression of Intention to Leave at Wave 2, by Gender**

|                          | **Women**                 | **Men**                    |
|--------------------------|---------------------------|----------------------------|
| Self-scheduling          | 0.57\*\* \[0.39, 0.83\]   | 0.70 \[0.33, 1.47\]        |
| Intends to leave, wave 1 | 4.24\*\*\* \[2.95, 6.10\] | 5.98\*\*\* \[2.76, 12.97\] |
| Age (years)              | 1.02 \[1.00, 1.05\]       | 1.00 \[0.94, 1.05\]        |
| Not White                | 1.02 \[0.68, 1.53\]       | 0.64 \[0.25, 1.64\]        |
| Child under 18 at home   | 1.16 \[0.83, 1.63\]       | 1.46 \[0.73, 2.94\]        |
| Registered nurse         | 0.79 \[0.53, 1.19\]       | 1.78 \[0.75, 4.23\]        |
| Support staff            | 0.97 \[0.55, 1.72\]       | 1.02 \[0.29, 3.54\]        |
| Technician or therapist  | 0.93 \[0.56, 1.56\]       | 2.01 \[0.64, 6.29\]        |
| Night shift              | 1.23 \[0.83, 1.84\]       | 1.23 \[0.51, 2.95\]        |
| Years of service         | 0.95\*\* \[0.92, 0.99\]   | 0.98 \[0.92, 1.05\]        |
| N                        | 748                       | 183                        |

Note: Odds ratios with 95 percent confidence intervals in brackets. Models include all controls in Model 1 of Table 2 except gender. \*p \< .05, \*\*p \< .01, \*\*\*p \< .001 (two-tailed).

##### Choosing as Dignity

The interviews show what control means in practice. Workers described self-scheduling as a change in how they were regarded, over and above any change in which shifts they worked. A nurse contrasted it with what came before:

> “Before, I got a piece of paper that told me my life for six weeks. Now I open the grid and I pick. I know that sounds small. It is not small.” (registered nurse, 10 or more years)

Others tied control to family life. One technician had for years missed a standing commitment to a grandchild:

> “Wednesdays are mine now. I put the shifts where they go and I keep Wednesdays. I have not missed one since we started.” (technician or therapist, 10 or more years)

Still others spoke of the future. They connected the ability to choose shifts to a willingness to remain:

> “I had one foot out the door, I’ll be honest with you. I had the application filled out for the clinic. I’m not going anywhere now. Where else am I going to get this?” (registered nurse, 10 or more years)
>
> “They finally treat us like grown-ups. You treat people like grown-ups and they stay.” (nursing assistant or practical nurse, 10 or more years)

These accounts suggest that self-scheduling works through recognition as well as convenience. To be allowed to choose is to be trusted, and workers who are trusted stay.

#### DISCUSSION

We set out to learn whether control over time keeps hospital workers in their jobs. It does. Workers who gained the ability to choose their shifts were far less likely a year later to plan on leaving than workers who did not. The greater part of the effect runs through their sense of control. It is found among women and not among men.


… (the rest is in the original file)

## panel\_survey\_w1w2.csv

[Open the file](inputs/panel_survey_w1w2.csv) · CSV table, 92 KB

| study\_id | unit\_id | w1\_date | age | female | race\_eth | child\_u18 | intent\_w1 | schedctl\_w1 | w2\_complete | w2\_date | intent\_w2 | schedctl\_w2 | jobsat\_w2 | burnout\_w2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SS-10095 | U24 | 2024-04-05 | 37 | 1 | Hispanic/Latino | 1 | 1 | 3.33 | 1 | 2025-04-28 | 3 | 3.06 | 3 | 2.18 |
| SS-10096 | U11 | 2024-04-14 | 36 | 1 | White | 1 | 2 | 1.41 | 1 | 2025-04-30 | 2 | 2.7 | 5 | 2.64 |
| SS-10105 | U15 | 2024-04-05 | 33 | 0 | White | 0 | 1 | 2.25 | 1 | 2025-04-09 | 1 | 3.3 | 5 | 2.16 |
| SS-10112 | U03 | 2024-04-07 | 37 | 0 | White | 1 | 1 | 3.01 | 1 | 2025-04-28 | 4 | 3.08 | 3 | 3.34 |
| SS-10134 | U01 | 2024-04-09 | 35 | 1 | White | 1 | 4 | 3.29 | 1 | 2025-05-02 | 2 | 4.02 | 4 | 3.18 |
| SS-10150 | U16 | 2024-04-02 | 32 | 1 | White | 0 | 2 | 2.02 | 1 | 2025-04-09 | 2 | 3.05 | 4 | 3.14 |
| SS-10171 | U23 | 2024-04-12 | 44 | 1 | White | 1 | 1 | 3.21 | 1 | 2025-05-01 | 2 | 3.52 | 3 | 2.82 |
| SS-10199 | U01 | 2024-04-17 | 33 | 1 | White | 1 | 2 | 2.97 | 1 | 2025-04-16 | 1 | 2.52 | 3 | 2.14 |
| SS-10213 | U07 | 2024-04-16 | 38 | 0 | Black | 1 | 2 | 1.87 | 0 |   |   |   |   |   |
| SS-10224 | U14 | 2024-04-25 | 41 | 1 | White | 0 | 2 | 2.87 | 0 |   |   |   |   |   |
| SS-10253 | U02 | 2024-04-19 | 27 | 1 | White | 0 | 1 | 2.03 | 1 | 2025-04-28 | 1 | 2.54 | 5 | 3.13 |
| SS-10297 | U16 | 2024-04-22 | 49 | 1 | Am. Indian/Alaska Native | 1 | 5 | 3.02 | 1 | 2025-04-27 | 2 | 3.31 | 3 | 2.99 |
| SS-10341 | U13 | 2024-04-15 | 42 | 1 | Multiracial/Other | 1 | 4 | 3.08 | 0 |   |   |   |   |   |
| SS-10342 | U13 | 2024-04-02 | 46 | 1 | White | 0 | 2 | 3.43 | 1 | 2025-04-12 | 2 | 3.75 | 5 | 1.75 |
| SS-10344 | U15 | 2024-04-25 | 40 | 1 | White | 0 | 5 | 4.27 | 1 | 2025-04-17 | 1 | 2.93 | 3 | 1.77 |
| SS-10367 | U09 | 2024-04-26 | 42 | 1 | White | 1 | 2 | 3.19 | 1 | 2025-04-07 | 4 | 3.22 | 3 | 3.63 |
| SS-10400 | U11 | 2024-04-20 | 30 | 1 | White | 1 | 3 | 1.95 | 1 | 2025-04-16 | 4 | 1.66 | 2 | 2.33 |
| SS-10425 | U15 | 2024-04-23 | 32 | 1 | White | 1 | 5 | 3.03 | 1 | 2025-04-11 | 1 | 2.38 | 2 | 3.43 |
| SS-10437 | U02 | 2024-04-20 | 47 | 1 | Hispanic/Latino | 0 | 2 | 2.69 | 1 | 2025-04-28 | 3 | 3.48 | 5 | 3.3 |
| SS-10442 | U11 | 2024-04-04 | 33 | 1 | White | 0 | 5 | 3.92 | 1 | 2025-04-28 | 4 | 2.61 | 2 | 2.83 |
| SS-10454 | U09 | 2024-04-14 | 33 | 1 | Am. Indian/Alaska Native | 1 | 2 | 2.11 | 1 | 2025-04-28 |   | 2.35 | 3 | 4.06 |
| SS-10486 | U04 | 2024-04-03 | 32 | 1 | White | 0 | 1 | 3.83 | 1 | 2025-04-17 | 3 | 2.65 | 2 | 2.64 |
| SS-10502 | U15 | 2024-04-20 | 53 | 1 | White | 0 | 3 | 2.6 | 1 | 2025-04-30 | 3 | 2.03 | 2 | 3.15 |
| SS-10524 | U23 | 2024-04-22 | 37 | 1 | Black | 1 | 4 | 2.6 | 1 | 2025-05-02 | 2 | 4.36 | 4 | 2.27 |
| SS-10525 | U01 | 2024-04-14 | 46 | 0 | White | 1 | 1 | 2.48 | 0 |   |   |   |   |   |
| SS-10534 | U07 | 2024-04-22 | 47 | 1 | White | 0 | 1 | 2.7 | 1 | 2025-04-11 | 4 | 3.75 | 4 | 2.08 |
| SS-10548 | U21 | 2024-04-03 | 37 | 1 | White | 1 | 2 | 3.44 | 1 | 2025-04-18 | 3 | 3.5 | 4 | 2.58 |
| SS-10562 | U08 | 2024-04-22 | 38 | 1 | White | 1 | 1 | 3.39 | 1 | 2025-04-10 | 3 | 3.05 | 5 | 2.62 |
| SS-10583 | U04 | 2024-04-21 | 40 | 0 | White | 0 | 2 | 3.4 | 1 | 2025-04-29 | 3 | 3.89 | 3 | 2.8 |
| SS-10585 | U13 | 2024-04-01 | 29 | 1 | White | 1 | 2 | 4.17 | 1 | 2025-04-29 | 1 | 3.52 | 4 | 1.44 |
| SS-10603 | U10 | 2024-04-03 | 40 | 1 | Am. Indian/Alaska Native | 1 | 2 | 3.42 | 1 | 2025-04-29 | 4 | 2.89 | 3 | 3.21 |
| SS-10624 | U15 | 2024-04-07 | 34 | 1 | White | 0 | 1 | 2.44 | 1 | 2025-05-02 | 3 | 1.49 | 4 | 3.04 |
| SS-10629 | U20 | 2024-04-10 | 40 | 0 | White | 0 | 4 | 2.21 | 1 | 2025-04-17 | 5 | 2.19 | 2 | 3.17 |
| SS-10669 | U02 | 2024-04-11 | 36 | 1 | White | 1 | 1 | 3.75 | 1 | 2025-04-25 | 5 | 3.12 | 2 | 3.3 |
| SS-10681 | U21 | 2024-04-18 | 43 | 0 | White | 1 | 1 | 3.9 | 1 | 2025-04-18 | 3 | 3.72 | 3 | 2.45 |
| SS-10685 | U15 | 2024-04-04 | 33 | 1 | White | 0 | 5 | 3.18 | 1 | 2025-04-24 | 5 | 2.52 | 3 | 4.15 |
| SS-10697 | U18 | 2024-04-16 | 36 | 0 | Multiracial/Other | 0 | 2 | 2.95 | 1 | 2025-04-13 | 1 | 2.76 | 2 | 2.05 |
| SS-10718 | U01 | 2024-04-18 | 40 | 1 | White | 0 | 4 | 2.08 | 0 |   |   |   |   |   |
| SS-10725 | U17 | 2024-04-16 | 35 | 0 | White | 0 | 2 | 3.06 | 1 | 2025-04-12 | 2 | 2.19 | 3 | 2.37 |
| SS-10726 | U07 | 2024-04-16 | 34 | 1 | White | 1 | 1 | 3.03 | 1 | 2025-04-26 | 1 | 2.96 | 3 | 2.97 |
| SS-10738 | U02 | 2024-04-09 | 35 | 1 | White | 1 | 3 | 1.33 | 0 |   |   |   |   |   |
| SS-10752 | U02 | 2024-04-09 | 34 | 1 | White | 0 | 1 | 2.97 | 0 |   |   |   |   |   |
| SS-10791 | U09 | 2024-04-21 | 71 | 1 | White | 0 | 2 | 3.8 | 1 | 2025-04-23 | 5 | 4.26 | 4 | 3.62 |
| SS-10836 | U20 | 2024-04-06 | 38 | 1 | White | 1 | 5 | 1.88 | 0 |   |   |   |   |   |
| SS-10903 | U09 | 2024-04-10 | 31 | 0 | White | 0 | 4 | 1.8 | 0 |   |   |   |   |   |
| SS-10913 | U22 | 2024-04-07 | 44 | 1 | White | 0 | 3 | 2.7 | 1 | 2025-04-26 | 2 | 3.83 | 3 | 2.76 |
| SS-10967 | U19 | 2024-04-15 | 37 | 0 | White | 0 | 4 | 2.88 | 0 |   |   |   |   |   |
| SS-10970 | U20 | 2024-04-13 | 45 | 1 | Hispanic/Latino | 1 | 2 | 1.68 | 1 | 2025-04-17 | 3 | 2.14 | 4 | 2.62 |
| SS-11001 | U17 | 2024-04-26 | 34 | 1 | White | 0 | 1 | 3.41 | 1 | 2025-05-02 | 2 | 3.97 | 4 | 2.3 |
| SS-11034 | U24 | 2024-04-02 | 30 | 1 | White | 1 | 4 | 2.69 | 0 |   |   |   |   |   |
| SS-11080 | U07 | 2024-04-12 | 46 | 1 | Multiracial/Other | 1 | 1 | 1.43 | 1 | 2025-04-30 | 5 | 2.63 | 3 | 4.1 |
| SS-11112 | U22 | 2024-04-06 | 32 | 1 | White | 0 | 4 | 2.39 | 1 | 2025-04-23 | 3 | 2.75 | 4 | 1.55 |
| SS-11143 | U04 | 2024-04-13 | 26 | 1 | Multiracial/Other | 0 | 3 | 3.35 | 1 | 2025-05-02 | 2 | 4.12 | 4 | 3.63 |
| SS-11160 | U13 | 2024-04-13 | 32 | 1 | White | 1 | 4 | 3.04 | 0 |   |   |   |   |   |
| SS-11166 | U20 | 2024-04-24 | 37 | 1 | White | 1 | 4 | 1.76 | 1 | 2025-04-09 | 4 | 2.64 | 2 | 4.1 |
| SS-11205 | U01 | 2024-04-21 | 37 | 1 | Asian/Pacific Islander | 0 | 4 | 2.99 | 0 |   |   |   |   |   |
| SS-11246 | U24 | 2024-04-23 | 26 | 1 | White | 0 | 2 | 2.66 | 1 | 2025-04-14 | 2 | 2.63 | 4 | 3.66 |
| SS-11262 | U04 | 2024-04-15 | 32 | 1 | White | 1 | 1 | 2.64 | 0 |   |   |   |   |   |
| SS-11274 | U20 | 2024-04-18 | 29 | 1 | Hispanic/Latino | 1 | 2 | 2.33 | 1 | 2025-04-20 | 3 | 3.1 | 3 | 3.41 |

… (1,353 more rows in the original file)

## title\_page\_JWIL-2026-0417.docx

[Open the file](inputs/title_page_JWIL-2026-0417.docx) · Word document, 36 KB

**Title page** (not sent to reviewers)

**Manuscript:** JWIL-2026-0417

**Title:** Choosing to Stay: How Self-Scheduling Keeps Hospital Workers

**Authors:** Michelle Lee, Ethan Stevens, and Wei Webb

**Affiliation (all authors):** Department of Social and Behavioral Sciences, Sapphire Range College of Health Professions, Missoula, Montana

**Corresponding author:** Michelle Lee, Associate Professor of Sociology and Chair, mlee@sapphirerange.org

**Word count:** 3,179 (abstract, text, and references)

**Running head:** Choosing to Stay

**Acknowledgments:** We thank the workers who answered our surveys and the 18 who sat down to talk with us. Earlier versions were presented to the department colloquium.

**Funding:** The authors received no external funding for this research.

**Competing interests:** The authors declare no competing interests.

## unit\_file.xlsx

[Open the file](inputs/unit_file.xlsx) · Excel workbook, 7 KB

**Sheet: Units**

| Unit file for self-scheduling evaluation. Workforce Strategy, prepared 2024-05-20, updated 2024-06-05. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| unit\_id | facility | unit\_type | headcount\_apr2024 | vacancy\_rate\_apr2024 | vol\_resignations\_prior\_12mo | vol\_turnover\_prior\_12mo | self\_scheduling | go\_live | how\_unit\_came\_in | note |
| U01 | A | Medical-surgical | 110 | 0.055 | 14 | 0.1273 | Y | 2024-06-02 | Manager volunteered |   |
| U02 | A | Emergency | 128 | 0.107 | 16 | 0.125 | N |   | Comparison | Asked to join; director deferred until vacancy comes down |
| U03 | A | Medical-surgical | 98 | 0.048 | 11 | 0.1122 | Y | 2024-06-02 | Manager volunteered |   |
| U04 | A | Intensive care | 94 | 0.109 | 12 | 0.1277 | N |   | Comparison |   |
| U05 | A | Surgery / PACU | 74 | 0.101 | 10 | 0.1351 | N |   | Comparison |   |
| U06 | A | Progressive care | 103 | 0.141 | 14 | 0.1359 | N |   | Comparison |   |
| U07 | A | Rehabilitation | 83 | 0.067 | 11 | 0.1325 | Y | 2024-06-02 | Nominated by director (low vacancy) |   |
| U08 | B | Medical-surgical | 91 | 0.118 | 10 | 0.1099 | N |   | Comparison |   |
| U09 | B | Labor and delivery | 74 | 0.043 | 9 | 0.1216 | Y | 2024-06-02 | Manager volunteered |   |
| U10 | B | Emergency | 121 | 0.07 | 14 | 0.1157 | N |   | Comparison | Asked to join; director deferred until vacancy comes down |
| U11 | B | Intensive care | 57 | 0.07 | 8 | 0.1404 | N |   | Comparison |   |
| U12 | B | Outpatient surgery | 83 | 0.133 | 13 | 0.1566 | N |   | Comparison |   |
| U13 | B | Telemetry | 107 | 0.044 | 11 | 0.1028 | Y | 2024-06-02 | Manager volunteered |   |
| U14 | C | Medical-surgical | 63 | 0.101 | 10 | 0.1587 | N |   | Comparison |   |
| U15 | C | Emergency | 95 | 0.135 | 14 | 0.1474 | N |   | Comparison | Manager declined |
| U16 | C | Telemetry | 95 | 0.053 | 12 | 0.1263 | Y | 2024-06-02 | Manager volunteered |   |
| U17 | C | Oncology | 116 | 0.123 | 14 | 0.1207 | N |   | Comparison |   |
| U18 | D | Medical-surgical | 72 | 0.101 | 8 | 0.1111 | N |   | Comparison | New manager Feb 2024 |
| U19 | D | Inpatient rehabilitation | 93 | 0.056 | 12 | 0.129 | Y | 2024-06-02 | Nominated by director (low vacancy) |   |
| U20 | D | Emergency | 91 | 0.083 | 13 | 0.1429 | N |   | Comparison |   |
| U21 | D | Surgery / PACU | 64 | 0.134 | 8 | 0.125 | N |   | Comparison | Manager declined |
| U22 | E | Medical-surgical | 113 | 0.145 | 14 | 0.1239 | N |   | Comparison |   |
| U23 | E | Orthopedics | 79 | 0.064 | 9 | 0.1139 | Y | 2024-06-02 | Manager volunteered |   |
| U24 | E | Emergency | 114 | 0.077 | 12 | 0.1053 | N |   | Comparison | Manager declined |
| Resignations are codes V01-V04, June 2023 to May 2024, all unit staff. Units not on self-scheduling stay on the rotating master schedule (WF-210). |   |   |   |   |   |   |   |   |   |   |
