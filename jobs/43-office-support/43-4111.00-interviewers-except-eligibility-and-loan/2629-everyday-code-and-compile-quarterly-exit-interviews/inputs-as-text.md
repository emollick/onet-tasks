# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exit\_Coding\_Manual\_v4.2.docx

[Open the file](inputs/Exit_Coding_Manual_v4.2.docx) · Word document, 44 KB

Almaden Exit Research \| Telephone exit interviews, Form EI-3 \| Version 4.2, January 2026

#### 1. What gets coded

Each wave has one data file with one row for every record in the client's sample, interviewed or not, in record ID order. Use the template workbook and do not rename, add or move columns. For a record with no interview, fill REC_ID through ATTEMPTS and leave the rest blank.

#### 2. Record layout

| **Column**     | **Contents**                                                                                         | **Values**                         |
|----------------|------------------------------------------------------------------------------------------------------|------------------------------------|
| REC_ID         | Record ID from the sample file                                                                       | M26Q2-nnn                          |
| SITE           | Site from the sample file                                                                            | SJ1, MIL, FRE                      |
| DEPT           | Department number from the sample file                                                               | 3 digits                           |
| JOB_TITLE      | Job title from the sample file                                                                       | text                               |
| HIRE_DT        | Hire date                                                                                            | mm/dd/yyyy                         |
| SEP_DT         | Separation date                                                                                      | mm/dd/yyyy                         |
| TENURE_YRS     | Separation date minus hire date, in years (days / 365.25)                                            | 1 decimal                          |
| TENURE_BAND    | Tenure band (section 4)                                                                              | 1-6                                |
| FINAL_DISP     | Final disposition (section 3)                                                                        | 3 digits                           |
| ATTEMPTS       | Number of call attempts in the call log                                                              | number                             |
| INT_DT         | Interview date                                                                                       | mm/dd/yyyy                         |
| INTVR          | Interviewer initials                                                                                 | LA, HH, TO                         |
| INT_LANG       | Language of interview                                                                                | 1 English, 2 Spanish, 3 Vietnamese |
| Q1_PRIM        | Primary reason for leaving (section 6)                                                               | 3 digits                           |
| Q1_CON1        | First contributing reason                                                                            | 3 digits or blank                  |
| Q1_CON2        | Second contributing reason                                                                           | 3 digits or blank                  |
| Q2_WHEN        | When R first thought of leaving (section 8)                                                          | 1-6, 97-99                         |
| Q3A_PAY        | Rating: pay                                                                                          | 1-5, 7-9                           |
| Q3B_BENEFITS   | Rating: benefits                                                                                     | 1-5, 7-9                           |
| Q3C_SUPERVISOR | Rating: direct supervisor                                                                            | 1-5, 7-9                           |
| Q3D_TRAINING   | Rating: training                                                                                     | 1-5, 7-9                           |
| Q3E_ADVANCE    | Rating: chances to advance                                                                           | 1-5, 7-9                           |
| Q3F_WORKLOAD   | Rating: workload                                                                                     | 1-5, 7-9                           |
| Q3G_SAFETY     | Rating: safety and working conditions                                                                | 1-5, 7-9                           |
| Q3H_MGMTCOMM   | Rating: communication from management                                                                | 1-5, 7-9                           |
| Q4_1           | What would have kept R, first mention (section 6)                                                    | 3 digits                           |
| Q4_2           | What would have kept R, second mention                                                               | 3 digits or blank                  |
| Q5_1           | Liked best, first mention (section 7)                                                                | 2 digits                           |
| Q5_2           | Liked best, second mention                                                                           | 2 digits or blank                  |
| Q6_STATUS      | Current activity (section 9)                                                                         | 1-6, 97-99                         |
| Q6_EMPTYPE     | Type of new employer (section 9)                                                                     | 1-9, 97-99                         |
| Q7_PAYCODE     | New pay compared with final base rate (section 9)                                                    | 1-6, 97-99                         |
| Q7_PAYPCT      | Percent change in pay, where it can be worked out                                                    | 1 decimal, signed, or blank        |
| Q8_RETURN      | Would return to Monterra                                                                             | 1-3, 7-9                           |
| Q9_RECOMMEND   | Would recommend Monterra, 0 to 10                                                                    | 0-10, 97-99                        |
| ALERT1         | Alert code, lowest number first (section 10)                                                         | 0-4                                |
| ALERT2         | Second alert code                                                                                    | 1-4 or blank                       |
| Q1A_VERB       | Q1a verbatim                                                                                         | text                               |
| Q1B_VERB       | Q1b verbatim                                                                                         | text or blank                      |
| Q4_VERB        | Q4 verbatim                                                                                          | text                               |
| Q5_VERB        | Q5 verbatim                                                                                          | text                               |
| Q10_VERB       | Q10 verbatim                                                                                         | text                               |
| CODER_NOTE     | Text for any 901 or 90 "other" code; break-off point for a partial; any coding call worth explaining | text or blank                      |

#### 3. Final disposition

Work down the list and use the first line that fits the record's whole call history.

| **Code** | **Disposition**       | **Use when**                                                                                             |
|----------|-----------------------|----------------------------------------------------------------------------------------------------------|
| 110      | Complete              | Interview finished through Q10                                                                           |
| 120      | Partial               | Interview started and broken off after Q4 or later, never finished. Coded and counted with the completes |
| 210      | Refusal               | R refused at any point (REF-S or REF-H) and was never interviewed                                        |
| 330      | Language barrier      | R speaks a language we do not interview in (LB)                                                          |
| 410      | Bad number            | Every phone on file came back DISC or WN                                                                 |
| 320      | Contact, no interview | R was reached at least once (CB) but not interviewed before the field closed                             |
| 310      | No contact            | Only NOA and VM on working numbers, to the attempt limit or the close of field                           |

Call log outcomes: COMP complete, PART partial, CB reached and asked to call back, REF-S soft refusal, REF-H hard refusal, LB language barrier, NOA no answer, VM voicemail, DISC disconnected, WN wrong number. The attempt limit is 8.

#### 4. Tenure band

Work from the two dates, not from the rounded years.

| **Code** | **Tenure at separation** |
|----------|--------------------------|
| 1        | Under 90 days            |
| 2        | 90 days to under 1 year  |
| 3        | 1 to under 3 years       |
| 4        | 3 to under 5 years       |
| 5        | 5 to under 10 years      |
| 6        | 10 years or more         |

#### 5. Verbatims

- Enter the answer as it is on the form, probes included. Do not tidy the grammar or shorten it.

- Verbatims go to the client. Replace any person's name with the role in brackets: \[supervisor\], \[manager\], \[coworker\]. Replace the name of a new employer with \[new employer\].

- Leave the column blank if the question was not asked.

#### 6. Reasons for leaving (Q1) and what would have kept R (Q4)

Q1 and Q4 use the same list.

- Code each question from its own answer. Something said only in Q4 or Q10 is not a reason in Q1.

- Q1_PRIM is the reason R picks in Q1b. If Q1b is blank, it is the reason given in Q1a.

- Q1_CON1 and Q1_CON2 are the other reasons, in the order R gave them. If there are more than two, keep the first two.

- Answers to probes count. Something R says was not a reason, or could live with, is not coded.

- Two comments under the same code are one mention. Never enter a code twice in one question.

- Code what R said, not what you think was behind it. Use the most specific code that fits.

- For Q4, code the problem the action would fix. Up to two, in the order given. "Move me to days" is 201.

| **Code**                       | **Label**                               | **Covers**                                                                                                                                                                                            | **Typical comment**                               |
|--------------------------------|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| **Pay and benefits**           |                                         |                                                                                                                                                                                                       |                                                   |
| 101                            | Base pay                                | Rate too low for the work, or the new job simply pays more. Includes shift differential.                                                                                                              | "I can make four dollars more across the street." |
| 102                            | Raises and bonuses                      | Raise late, small or skipped; bonus cut. If R says the rate itself is the problem, use 101.                                                                                                           | "No raise two years running."                     |
| 103                            | Benefits                                | Cost or coverage of the health plan, retirement plan, PTO accrual.                                                                                                                                    | "The deductible was more than I could use."       |
| 104                            | Too few hours                           | Hours cut, overtime dried up.                                                                                                                                                                         | "They sent us home early every week."             |
| **Schedule and commute**       |                                         |                                                                                                                                                                                                       |                                                   |
| 201                            | Shift or schedule                       | Which hours or days R works: nights, rotating or 12-hour shifts, on call, no way to change shift.                                                                                                     | "I was stuck on swing."                           |
| 202                            | Too much overtime                       | Required overtime or weekend days on top of the schedule.                                                                                                                                             | "Mandatory every Saturday."                       |
| 203                            | Commute                                 | Distance, time or cost of getting to work, including after the company moved the work. If R moved house, use 701.                                                                                     | "Ninety minutes each way."                        |
| 204                            | Time off and flexibility                | Requests for time off, changed start times, part time or remote work refused or taken away.                                                                                                           | "They would not let me swap one day."             |
| **Supervision and management** |                                         |                                                                                                                                                                                                       |                                                   |
| 301                            | Supervisor: treatment                   | Yelling, disrespect, favoritism, blame from the direct supervisor.                                                                                                                                    | "She talked to us like kids."                     |
| 302                            | Supervisor: direction                   | Direct supervisor unclear, unavailable, gives no feedback, does not follow up.                                                                                                                        | "I never knew what he wanted."                    |
| 303                            | Senior management                       | Decisions or communication from above the direct supervisor.                                                                                                                                          | "Nobody at the top tells you anything."           |
| 304                            | Ethics or quality pressure              | Asked to skip a step, sign for work not done, or ship what should be held.                                                                                                                            | "They wanted me to backdate it."                  |
| **The job and the conditions** |                                         |                                                                                                                                                                                                       |                                                   |
| 401                            | Workload and staffing                   | Too much work, pace or quota too high, too few people. Long hours that come from the workload go here, not 202.                                                                                       | "Two of us doing four jobs."                      |
| 402                            | Physical demands and comfort            | Standing, lifting, repetitive work, heat or cold, poor seating.                                                                                                                                       | "On my feet ten hours."                           |
| 403                            | Safety                                  | Hazards, injury, missing or broken protective equipment, hazard reports ignored.                                                                                                                      | "The guard was off that machine for months."      |
| 404                            | Job content                             | Job not what R was told at hire (duties or hours), skills not used, work dull.                                                                                                                        | "I was hired to program and I swept."             |
| 405                            | Equipment and systems                   | Machines, software or process that do not work properly.                                                                                                                                              | "The line was down every day."                    |
| **Growth and security**        |                                         |                                                                                                                                                                                                       |                                                   |
| 501                            | Advancement                             | No path up, passed over, promised promotion did not come.                                                                                                                                             | "There was nowhere to go."                        |
| 502                            | Training                                | Training missing, too short or refused.                                                                                                                                                               | "They just threw me on it."                       |
| 503                            | Job security                            | Worry about layoffs or the future of the site.                                                                                                                                                        | "I wanted out before the cuts."                   |
| **People**                     |                                         |                                                                                                                                                                                                       |                                                   |
| 601                            | Coworkers                               | Conflict with people at R's own level.                                                                                                                                                                | "The guy next to me never did his share."         |
| 602                            | Harassment, discrimination, retaliation | Unwelcome conduct tied to sex, race, national origin, age or other protected status; or R punished for reporting or refusing something improper. Use this instead of 301 or 601 for the same conduct. | "After I complained they cut my shifts."          |
| **Personal**                   |                                         |                                                                                                                                                                                                       |                                                   |
| 701                            | Moved away                              | R or household moved.                                                                                                                                                                                 | "We moved to Fresno."                             |
| 702                            | Family care                             | Child care, elder care, illness in the family.                                                                                                                                                        | "My dad needs someone home."                      |
| 703                            | Own health                              | R's own illness, injury or physical limits given as the reason.                                                                                                                                       | "My surgeon said no more lifting."                |
| 704                            | School                                  | Started or went back to school.                                                                                                                                                                       | "I got into the LVN program."                     |
| 705                            | Retirement                              |                                                                                                                                                                                                       | "It was time."                                    |
| 706                            | Own business or career change           | Started a business or left this line of work on purpose.                                                                                                                                              | "I opened my own shop."                           |
| **Other**                      |                                         |                                                                                                                                                                                                       |                                                   |
| 801                            | Better offer, no detail                 | "Better opportunity" and nothing more after probing. If the probe brings out pay, hours, commute or anything else, code that instead.                                                                 | "Just a better opportunity."                      |
| 901                            | Other                                   | Fits nothing above. Write what it was in CODER_NOTE.                                                                                                                                                  |                                                   |
| 990                            | Nothing (Q4 only)                       | Nothing would have kept R.                                                                                                                                                                            | "No, I was going anyway."                         |
| 997                            | Don't know                              |                                                                                                                                                                                                       |                                                   |
| 998                            | Refused                                 |                                                                                                                                                                                                       |                                                   |

#### 7. Liked best (Q5)

Up to two codes, in the order given.

| **Code** | **Label**              | **Covers**                                                                   |
|----------|------------------------|------------------------------------------------------------------------------|
| 51       | Coworkers or team      | Includes "the people" at work                                                |
| 52       | Supervisor or lead     | Direct supervisor, manager or line lead                                      |
| 53       | The work itself        | The tasks, pride in the work, variety, independence, customers and suppliers |
| 54       | Learning               | Training, skills picked up                                                   |
| 55       | Pay                    | Includes overtime pay                                                        |
| 56       | Benefits               | Health plan, retirement plan, time off                                       |
| 57       | Schedule               | Shift, hours, flexibility                                                    |
| 58       | Location               | Close to home, easy to reach                                                 |
| 59       | Stability              | Steady work, company reputation                                              |
| 60       | Facility and equipment | Clean, comfortable, well equipped                                            |
| 90       | Other                  | Write what it was in CODER_NOTE                                              |
| 95       | Nothing                |                                                                              |
| 97       | Don't know             |                                                                              |
| 98       | Refused                |                                                                              |
| 99       | Not asked (break-off)  |                                                                              |

#### 8. When R first thought of leaving (Q2)

Count days from the time R names to the separation date. If R names only a month, count from the 15th. "Early" is the 5th, "end of" is the 25th. For a season, count from the middle of its middle month. Where R gives a length of time before leaving, use that.

| **Code** | **Meaning**                                                             |
|----------|-------------------------------------------------------------------------|
| 1        | Less than 30 days before the separation date                            |
| 2        | 30 to 90 days                                                           |
| 3        | 91 to 180 days                                                          |
| 4        | 181 to 365 days                                                         |
| 5        | More than 365 days                                                      |
| 6        | From the start: first day or first week on the job, whatever the tenure |
| 97       | Don't know                                                              |
| 98       | Refused                                                                 |
| 99       | Not asked (break-off)                                                   |

#### 9. Current activity and pay (Q6, Q7)

If R is working at all and also in school, code the work. Q6_EMPTYPE applies to status 1 and 2 only. Code it by what the company does, not by R's job there.

| **Q6_STATUS** | **Meaning**                                                |
|---------------|------------------------------------------------------------|
| 1             | Working full time for an employer                          |
| 2             | Working part time for an employer                          |
| 3             | Self-employed                                              |
| 4             | Not working, looking now                                   |
| 5             | Not working, not looking now (retired, caregiving, health) |
| 6             | In school, not working                                     |
| 97            | Don't know                                                 |
| 98            | Refused                                                    |
| 99            | Not asked (break-off)                                      |

| **Q6_EMPTYPE** | **Meaning**                                                                                    |
|----------------|------------------------------------------------------------------------------------------------|
| 1              | Electronics contract manufacturer (Monterra's own line of business)                            |
| 2              | Other manufacturer (semiconductor, medical device, EV, aerospace, food, equipment)             |
| 3              | Technology company that is not mainly a manufacturer (software, hardware design, data centers) |
| 4              | Warehouse, delivery or logistics                                                               |
| 5              | Health care                                                                                    |
| 6              | Construction or trades                                                                         |
| 7              | Retail, food service or hospitality                                                            |
| 8              | Government or public school                                                                    |
| 9              | Other                                                                                          |
| 97             | Don't know                                                                                     |
| 98             | Refused                                                                                        |
| 99             | Does not apply or not asked                                                                    |

Q7 applies to status 1, 2 and 3. Compare the new base rate with the final base rate in the sample file. Put hourly and annual pay on the same footing at 2,080 hours. Leave out bonuses. If R gives a percentage, use it. Enter Q7_PAYPCT whenever it can be worked out.

| **Q7_PAYCODE** | **Meaning**                          |
|----------------|--------------------------------------|
| 1              | Lower by more than 2%                |
| 2              | About the same, within 2% either way |
| 3              | Higher, more than 2% and up to 10%   |
| 4              | Higher, more than 10% and up to 20%  |
| 5              | Higher, more than 20%                |
| 6              | Higher, amount not given             |
| 97             | Don't know                           |
| 98             | Refused                              |
| 99             | Does not apply or not asked          |

#### 10. Alerts

Read the whole interview, not only Q1. Code an alert when R describes it as having happened at Monterra, whether or not it was the reason for leaving. If two apply, enter both, lowest number first. Ordinary soreness or discomfort that belongs under 402 is not a safety alert.

| **Code** | **Alert**                                                                  |
|----------|----------------------------------------------------------------------------|
| 0        | None                                                                       |
| 1        | Safety: a hazard or a work-related injury or illness                       |
| 2        | Harassment, discrimination or retaliation                                  |
| 3        | Wage and hour: unpaid work, missed meal or rest breaks, final pay problems |
| 4        | Falsified product, test or inspection records, or pressure to falsify them |

Alerts are phoned to the client on the day of the interview. The codes in the file are for the count.

#### 11. Missing answers

| **Situation**                                    | **Ratings and Q8** | **Q1, Q4** | **All other coded questions** |
|--------------------------------------------------|--------------------|------------|-------------------------------|
| Don't know                                       | 7                  | 997        | 97                            |
| Refused                                          | 8                  | 998        | 98                            |
| Does not apply, or not asked because R broke off | 9                  | n/a        | 99                            |

After a break-off, put the code for "not asked" in the first column of a question that takes two mentions and leave the second blank.

#### 12. Counts

The Counts sheet is filled from the finished Coded Data sheet. The base for Q1 through alerts is completes plus partials. "Any mention" counts a record once if the code appears in any column for that question.

## Monterra\_26Q2\_call\_log.csv

[Open the file](inputs/Monterra_26Q2_call_log.csv) · CSV table, 9 KB

| call\_date | call\_time | rec\_id | attempt | phone\_used | intvr | outcome | note |
|---|---|---|---|---|---|---|---|
| 04/20/2026 | 13:14 | M26Q2-005 | 1 | 1 | TO | CB | driving, call back |
| 04/20/2026 | 13:49 | M26Q2-007 | 1 | 1 | TO | WN | not R, does not know R |
| 04/20/2026 | 14:01 | M26Q2-006 | 1 | 1 | LA | DISC | out of service recording |
| 04/20/2026 | 16:54 | M26Q2-004 | 1 | 1 | LA | NOA |   |
| 04/20/2026 | 17:56 | M26Q2-001 | 1 | 1 | TO | VM |   |
| 04/20/2026 | 18:05 | M26Q2-002 | 1 | 1 | LA | COMP |   |
| 04/20/2026 | 18:53 | M26Q2-003 | 1 | 1 | TO | NOA |   |
| 04/21/2026 | 11:36 | M26Q2-004 | 2 | 1 | HH | VM |   |
| 04/21/2026 | 17:02 | M26Q2-008 | 1 | 1 | HH | CB | busy, call later in week |
| 04/22/2026 | 10:17 | M26Q2-009 | 1 | 1 | LA | NOA |   |
| 04/22/2026 | 16:32 | M26Q2-004 | 3 | 1 | LA | CB | asked for evening call |
| 04/22/2026 | 19:38 | M26Q2-008 | 2 | 1 | HH | VM |   |
| 04/23/2026 | 16:05 | M26Q2-003 | 2 | 1 | TO | VM |   |
| 04/23/2026 | 18:47 | M26Q2-001 | 2 | 1 | TO | NOA |   |
| 04/23/2026 | 19:27 | M26Q2-008 | 3 | 1 | HH | COMP |   |
| 04/24/2026 | 10:47 | M26Q2-005 | 2 | 1 | TO | COMP |   |
| 04/24/2026 | 16:21 | M26Q2-001 | 3 | 1 | TO | VM |   |
| 04/27/2026 | 13:14 | M26Q2-011 | 1 | 1 | HH | COMP |   |
| 04/27/2026 | 17:55 | M26Q2-010 | 1 | 1 | HH | REF-S | "not a good time, not interested" |
| 04/27/2026 | 18:53 | M26Q2-007 | 2 | 2 | LA | NOA |   |
| 04/28/2026 | 10:05 | M26Q2-003 | 3 | 1 | TO | NOA |   |
| 04/28/2026 | 11:35 | M26Q2-012 | 1 | 1 | TO | VM |   |
| 04/29/2026 | 10:27 | M26Q2-004 | 4 | 1 | HH | REF-H | said no, hung up |
| 04/29/2026 | 17:51 | M26Q2-001 | 4 | 1 | TO | NOA |   |
| 04/29/2026 | 19:44 | M26Q2-009 | 2 | 1 | LA | COMP |   |
| 04/30/2026 | 10:12 | M26Q2-007 | 3 | 2 | TO | VM |   |
| 04/30/2026 | 17:44 | M26Q2-012 | 2 | 1 | TO | COMP |   |
| 04/30/2026 | 19:16 | M26Q2-013 | 1 | 1 | LA | CB | asked for evening call |
| 05/01/2026 | 16:29 | M26Q2-003 | 4 | 1 | TO | COMP |   |
| 05/01/2026 | 16:47 | M26Q2-013 | 2 | 1 | LA | NOA |   |
| 05/04/2026 | 16:48 | M26Q2-007 | 4 | 2 | TO | NOA |   |
| 05/04/2026 | 16:57 | M26Q2-001 | 5 | 1 | TO | VM |   |
| 05/04/2026 | 17:05 | M26Q2-014 | 1 | 1 | LA | VM |   |
| 05/04/2026 | 19:47 | M26Q2-015 | 1 | 1 | LA | VM |   |
| 05/05/2026 | 11:24 | M26Q2-016 | 1 | 1 | LA | VM |   |
| 05/05/2026 | 13:48 | M26Q2-014 | 2 | 1 | TO | NOA |   |
| 05/05/2026 | 19:22 | M26Q2-001 | 6 | 1 | TO | NOA |   |
| 05/05/2026 | 19:41 | M26Q2-010 | 2 | 1 | HH | NOA |   |
| 05/06/2026 | 18:14 | M26Q2-010 | 3 | 1 | HH | REF-H | do not call again |
| 05/06/2026 | 18:31 | M26Q2-016 | 2 | 1 | LA | VM |   |
| 05/06/2026 | 19:41 | M26Q2-001 | 7 | 1 | HH | NOA |   |
| 05/06/2026 | 19:53 | M26Q2-013 | 3 | 1 | LA | VM |   |
| 05/07/2026 | 11:51 | M26Q2-007 | 5 | 2 | TO | VM |   |
| 05/08/2026 | 10:40 | M26Q2-015 | 2 | 1 | HH | NOA |   |
| 05/08/2026 | 13:00 | M26Q2-014 | 3 | 1 | LA | COMP |   |
| 05/11/2026 | 11:11 | M26Q2-018 | 1 | 1 | TO | COMP |   |
| 05/11/2026 | 13:05 | M26Q2-007 | 6 | 2 | TO | NOA |   |
| 05/11/2026 | 13:08 | M26Q2-017 | 1 | 1 | HH | WN | not R, does not know R |
| 05/11/2026 | 16:30 | M26Q2-015 | 3 | 1 | LA | VM |   |
| 05/11/2026 | 17:21 | M26Q2-001 | 8 | 1 | TO | VM |   |
| 05/12/2026 | 10:16 | M26Q2-007 | 7 | 2 | TO | NOA |   |
| 05/13/2026 | 13:26 | M26Q2-016 | 3 | 1 | LA | COMP |   |
| 05/14/2026 | 17:35 | M26Q2-013 | 4 | 1 | HH | NOA |   |
| 05/14/2026 | 17:55 | M26Q2-019 | 1 | 1 | TO | COMP |   |
| 05/18/2026 | 10:23 | M26Q2-021 | 1 | 1 | TO | NOA |   |
| 05/18/2026 | 10:39 | M26Q2-017 | 2 | 2 | TO | DISC | out of service recording |
| 05/18/2026 | 11:11 | M26Q2-015 | 4 | 2 | LA | NOA |   |
| 05/18/2026 | 13:28 | M26Q2-024 | 1 | 1 | TO | VM |   |
| 05/18/2026 | 14:25 | M26Q2-013 | 5 | 1 | LA | COMP |   |

… (145 more rows in the original file)

## Monterra\_26Q2\_coded\_TEMPLATE.xlsx

[Open the file](inputs/Monterra_26Q2_coded_TEMPLATE.xlsx) · Excel workbook, 16 KB

**Sheet: Coded Data**

| REC\_ID | SITE | DEPT | JOB\_TITLE | HIRE\_DT | SEP\_DT | TENURE\_YRS | TENURE\_BAND | FINAL\_DISP | ATTEMPTS | INT\_DT | INTVR | INT\_LANG | Q1\_PRIM | Q1\_CON1 | Q1\_CON2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Counts**

| Monterra 26Q2 counts |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Final disposition |   |   |   |   |   |   |   |   |   |   |
| Code | Disposition | Records |   |   |   |   |   |   |   |   |
| 110 | Complete |   |   |   |   |   |   |   |   |   |
| 120 | Partial |   |   |   |   |   |   |   |   |   |
| 210 | Refusal |   |   |   |   |   |   |   |   |   |
| 310 | No contact |   |   |   |   |   |   |   |   |   |
| 320 | Contact, no interview |   |   |   |   |   |   |   |   |   |
| 330 | Language barrier |   |   |   |   |   |   |   |   |   |
| 410 | Bad number |   |   |   |   |   |   |   |   |   |
|   | Total |   |   |   |   |   |   |   |   |   |
| Tenure band (completes and partials) |   |   |   |   |   |   |   |   |   |   |
| Code | Tenure | n |   |   |   |   |   |   |   |   |
| 1 | Under 90 days |   |   |   |   |   |   |   |   |   |
| 2 | 90 days to under 1 year |   |   |   |   |   |   |   |   |   |
| 3 | 1 to under 3 years |   |   |   |   |   |   |   |   |   |
| 4 | 3 to under 5 years |   |   |   |   |   |   |   |   |   |
| 5 | 5 to under 10 years |   |   |   |   |   |   |   |   |   |
| 6 | 10 years or more |   |   |   |   |   |   |   |   |   |
| Reasons for leaving (Q1) and what would have kept R (Q4) |   |   |   |   |   |   |   |   |   |   |
| Code | Label | Q1 primary | Q1 any mention | Q4 any mention |   |   |   |   |   |   |
| 101 | Base pay |   |   |   |   |   |   |   |   |   |
| 102 | Raises and bonuses |   |   |   |   |   |   |   |   |   |
| 103 | Benefits |   |   |   |   |   |   |   |   |   |
| 104 | Too few hours |   |   |   |   |   |   |   |   |   |
| 201 | Shift or schedule |   |   |   |   |   |   |   |   |   |
| 202 | Too much overtime |   |   |   |   |   |   |   |   |   |
| 203 | Commute |   |   |   |   |   |   |   |   |   |
| 204 | Time off and flexibility |   |   |   |   |   |   |   |   |   |
| 301 | Supervisor: treatment |   |   |   |   |   |   |   |   |   |
| 302 | Supervisor: direction |   |   |   |   |   |   |   |   |   |
| 303 | Senior management |   |   |   |   |   |   |   |   |   |
| 304 | Ethics or quality pressure |   |   |   |   |   |   |   |   |   |
| 401 | Workload and staffing |   |   |   |   |   |   |   |   |   |
| 402 | Physical demands and comfort |   |   |   |   |   |   |   |   |   |
| 403 | Safety |   |   |   |   |   |   |   |   |   |
| 404 | Job content |   |   |   |   |   |   |   |   |   |
| 405 | Equipment and systems |   |   |   |   |   |   |   |   |   |
| 501 | Advancement |   |   |   |   |   |   |   |   |   |
| 502 | Training |   |   |   |   |   |   |   |   |   |
| 503 | Job security |   |   |   |   |   |   |   |   |   |
| 601 | Coworkers |   |   |   |   |   |   |   |   |   |
| 602 | Harassment, discrimination, retaliation |   |   |   |   |   |   |   |   |   |
| 701 | Moved away |   |   |   |   |   |   |   |   |   |
| 702 | Family care |   |   |   |   |   |   |   |   |   |
| 703 | Own health |   |   |   |   |   |   |   |   |   |
| 704 | School |   |   |   |   |   |   |   |   |   |
| 705 | Retirement |   |   |   |   |   |   |   |   |   |
| 706 | Own business or career change |   |   |   |   |   |   |   |   |   |
| 801 | Better offer, no detail |   |   |   |   |   |   |   |   |   |
| 901 | Other |   |   |   |   |   |   |   |   |   |
| 990 | Nothing (Q4 only) |   |   |   |   |   |   |   |   |   |
| 997 | Don't know |   |   |   |   |   |   |   |   |   |
| 998 | Refused |   |   |   |   |   |   |   |   |   |
| First thought of leaving (Q2) |   |   |   |   |   |   |   |   |   |   |
| Code | Meaning | n |   |   |   |   |   |   |   |   |
| 1 | Less than 30 days before the separation date |   |   |   |   |   |   |   |   |   |
| 2 | 30 to 90 days |   |   |   |   |   |   |   |   |   |
| 3 | 91 to 180 days |   |   |   |   |   |   |   |   |   |
| 4 | 181 to 365 days |   |   |   |   |   |   |   |   |   |

… (103 more rows in the original file)

## Monterra\_26Q2\_interview\_forms.pdf

[Open the file](inputs/Monterra_26Q2_interview_forms.pdf) · PDF, 134 KB

```
--- page 1 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   1 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-002
Client  Monterra
Wave  26Q2
Intvr  LA
Date  04/20/2026
Start  18:05
End  18:23
Site  SJ1
Title  Assembler I
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
They told me in the interview it was day shift, building assemblies. I got there and it was
swing, and I was labeling and bagging. (P: Anything else?) No, that.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
First day.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
3
b. Benefits
3
f. Workload
3
c. Direct supervisor
3
g. Safety & working conditions
3
d. Training
2
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Tell the truth when you hire people.
Q5. What did you like best about working there?
Nothing. (P) No, nothing.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Not working. I'm looking.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
 
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
3
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
2
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 2 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   2 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-003
Client  Monterra
Wave  26Q2
Intvr  TO
Date  05/01/2026
Start  16:29
End  16:49
Site  SJ1
Title  SMT Operator I
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
Better opportunity. (P: What was better about it?) Just better. (P: Was it the pay, the hours,
the work?) I'd rather not get into it, it was just a better opportunity.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
Not long. A few weeks before.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
8
b. Benefits
3
f. Workload
3
c. Direct supervisor
8
g. Safety & working conditions
3
d. Training
3
h. Communication from management
3
Q4. What, if anything, could Monterra have done to keep you?
I don't know. (P) No, can't think of anything.
Q5. What did you like best about working there?
It was okay. People were friendly.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Working full time. (P: What kind of company?) I'd rather not say.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
Refused.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
7
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
6
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 3 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   3 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-005
Client  Monterra
Wave  26Q2
Intvr  TO
Date  04/24/2026
Start  10:47
End  11:03
Site  MIL
Title  Test Technician I
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
A friend called me from his company, I went in, and they offered me the job. (P: What made you
say yes?) Five dollars more. (P: Anything else?) No, that's it. Five dollars.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
When he called. Like three weeks before.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
2
e. Chances to advance
3
b. Benefits
3
f. Workload
4
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
4
h. Communication from management
3
Q4. What, if anything, could Monterra have done to keep you?
Make me a counteroffer. Nobody even asked how much it was.
Q5. What did you like best about working there?
Good lead. He'd explain it till you got it, I learned a lot from him.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, tech for a company that runs data centers.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
34.50.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
7
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 4 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   4 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-008
Client  Monterra
Wave  26Q2
Intvr  HH
Date  04/23/2026
Start  19:27
End  19:42
Site  SJ1
Title  Buyer
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
Three buyers left and they replaced one. I had my accounts plus two other people's, about 900
part numbers. I was working till 8 at night to keep up. (P: Anything else?) I couldn't take a
day off. Every request came back 'not this month.'
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The workload.
Q2. When did you first start thinking about leaving?
Around Thanksgiving, when the second one left.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
2
b. Benefits
3
f. Workload
1
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
3
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Hire the replacements they said they were hiring.
Q5. What did you like best about working there?
I liked the negotiating part. Getting a supplier to yes.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, buyer for a hospital system.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
91,000.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
5
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 5 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   5 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-009
Client  Monterra
Wave  26Q2
Intvr  LA
Date  04/29/2026
Start  19:44
End  19:57
Site  SJ1
Title  Assembler I
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
Nobody showed me anything. First day they sat me next to a lady and said watch her, then day
three I'm on my own and getting written up for cold solder joints. I told Bruce I needed someone
to show me and he said figure it out. (P: Anything else?) That's it really.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The training. If somebody trained me I'd still be there.
Q2. When did you first start thinking about leaving?
First week.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
2
b. Benefits
3
f. Workload
3
c. Direct supervisor
2
g. Safety & working conditions
3
d. Training
1
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Two weeks of real training before you put a person on the line.
Q5. What did you like best about working there?
The break room was nice. Clean.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Part time, stocking at a grocery store. Still looking for something full time.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
19.50.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
3
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 6 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   6 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-011
Client  Monterra
Wave  26Q2
Intvr  HH
Date  04/27/2026
Start  13:14
End  13:27
Site  SJ1
Title  SMT Operator II
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
Bruce. He yells. In front of everybody. He'll stand behind you and clap his hands to go faster.
(P: Anything else?) He has his favorites, they get the easy line and the good breaks.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
Since he took over our shift, so over a year.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
2
b. Benefits
3
f. Workload
3
c. Direct supervisor
1
g. Safety & working conditions
3
d. Training
3
h. Communication from management
1
Q4. What, if anything, could Monterra have done to keep you?
Do something about him. Three of us went to HR.
Q5. What did you like best about working there?
My coworkers. We kept each other going.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, operator at a chip packaging plant.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
27.00.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
3
Q10. Anything else you would like Monterra to know?
Sometimes he had us clock out for lunch and then finish the panel. Not every day.
Interviewer notes

--- page 7 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   7 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-012
Client  Monterra
Wave  26Q2
Intvr  TO
Date  04/30/2026
Start  17:44
End  18:08
Site  FRE
Title  Material Handler
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
The forklifts. The horn and the backup alarm were out on two of them since winter and I reported
it, twice, on the yellow card. Then in March one clipped a rack about six feet from me. I'm not
getting hurt for 24 dollars. (P: So was pay a reason?) No, that's just how I say it. It's the
forklifts.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
That day. It was March 11.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
2
b. Benefits
3
f. Workload
3
c. Direct supervisor
3
g. Safety & working conditions
1
d. Training
3
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Fix the trucks. Somebody from the office should come walk the floor and look at them.
Q5. What did you like best about working there?
Day shift, off at 2:30. I could pick up my kids.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, warehouse, for a grocery distributor.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
25 even.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
4
Q10. Anything else you would like Monterra to know?
One of those trucks is still running, my friend told me. Number 7.
Interviewer notes

--- page 8 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   8 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-013
Client  Monterra
Wave  26Q2
Intvr  LA
Date  05/18/2026
Start  14:25
End  14:46
Site  SJ1
Title  Manufacturing Engineer
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
No place to go. The next step is senior, and they told me there's one senior slot and he's not
leaving. (P: Anything else?) I wanted to learn the automation side and they turned down my
training request two years running.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The advancement.
Q2. When did you first start thinking about leaving?
At my review. Not this one, the one before, so January of last year.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
1
b. Benefits
4
f. Workload
4
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
2
h. Communication from management
3
Q4. What, if anything, could Monterra have done to keep you?
A ladder. Titles, steps, something.
Q5. What did you like best about working there?
Smart people, and a lot of different products came through.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, senior manufacturing engineer. Robotics company, they build the robots there.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
165,000.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
6
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 9 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   9 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-014
Client  Monterra
Wave  26Q2
Intvr  LA
Date  05/08/2026
Start  13:00
End  13:11
Site  SJ1
Title  Assembler I
Language  Spanish (phone interpreter)
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
Fremont. I don't have a car. It's two buses and BART, almost two hours. I did it two weeks. (P:
Anything else?) No.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
The night they announced it, end of February. I looked up the trip on my phone.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
3
b. Benefits
4
f. Workload
3
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
4
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
A shuttle. People asked for a shuttle.
Q5. What did you like best about working there?
It was close to my house, before.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, assembler, in Santa Clara. Also circuit boards for other companies, just smaller.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
22 flat.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
1
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
7
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 10 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   10 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-016
Client  Monterra
Wave  26Q2
Intvr  LA
Date  05/13/2026
Start  13:26
End  13:42
Site  SJ1
Title  SMT Operator II
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
I was passed over for line lead a second time. I trained the person who got it. (P: Were you
told why?) Bruce said I wasn't ready and that was the whole conversation. No feedback, nothing
on what to work on.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
Not getting the lead job.
Q2. When did you first start thinking about leaving?
After the first time. That was last summer.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
2
b. Benefits
3
f. Workload
3
c. Direct supervisor
2
g. Safety & working conditions
4
d. Training
3
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Give me the lead job, or at least tell me what I was missing.
Q5. What did you like best about working there?
I was good at it. I could run the line start to finish, changeovers, everything.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Line lead at a different CM in Milpitas. Full time.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
33 an hour.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
3
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
5
Q10. Anything else you would like Monterra to know?
They have good people and they don't look at them.
Interviewer notes

--- page 11 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   11 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-018
Client  Monterra
Wave  26Q2
Intvr  TO
Date  05/11/2026
Start  11:11
End  11:30
Site  FRE
Title  Shipping Clerk
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
There's a guy on the dock who kept making comments about my body, and then about me being
Filipina. I went to HR in February. They moved me, not him. (P: Anything else?) No. That's the
whole reason.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
When they moved me, end of February.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
2
b. Benefits
3
f. Workload
3
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
3
h. Communication from management
1
Q4. What, if anything, could Monterra have done to keep you?
Move him. Do something when I told them.
Q5. What did you like best about working there?
My first lead. She looked out for me.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, dispatcher at a delivery company.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
About the same. A quarter more.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
3
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
1
Q10. Anything else you would like Monterra to know?
I have the emails I sent, if anybody asks.
Interviewer notes

--- page 12 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   12 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-019
Client  Monterra
Wave  26Q2
Intvr  TO
Date  05/14/2026
Start  17:55
End  18:13
Site  SJ1
Title  Assembler II
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
They moved box build over to Fremont. I live in south San Jose, so it went from 20 min to over
an hour each way, more if 880 is bad. I tried it three weeks. (P: Anything else?) No, I liked
the job. It was the drive.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
When they told us about the move, end of February.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
3
b. Benefits
3
f. Workload
4
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
4
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Keep the line here, or let me transfer to SMT in San Jose so I'm not driving. I asked about a
transfer and never heard back.
Q5. What did you like best about working there?
My line. We had the same eight people for years, we ate lunch together every day.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time. Assembler at another contract manufacturer here in San Jose.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
27.25 an hour.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
1
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
8
Q10. Anything else you would like Monterra to know?
Tell them to call me if that line ever comes back.
Interviewer notes

--- page 13 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   13 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-020
Client  Monterra
Wave  26Q2
Intvr  LA
Date  06/01/2026
Start  16:43
End  17:03
Site  MIL
Title  Test Operator
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
I got another job closer to home. (P: How far was it before?) Gilroy to Milpitas. Hour and a
half coming home. (P: Anything else?) It pays more, too.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The drive. I'd have gone for the same money.
Q2. When did you first start thinking about leaving?
After the first couple of months. Right after New Year's.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
3
b. Benefits
3
f. Workload
3
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
4
h. Communication from management
3
Q4. What, if anything, could Monterra have done to keep you?
No. Not unless they move to Gilroy.
Q5. What did you like best about working there?
Easy people to talk to. And my trainer was patient, I learned it quick.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, packing line at a food plant in Gilroy.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
24.75.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
7
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 14 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   14 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-022
Client  Monterra
Wave  26Q2
Intvr  HH
Date  05/18/2026
Start  17:48
End  18:00
Site  SJ1
Title  Production Planner
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
The other planner was changing my schedules after I released them and then telling the floor it
was my mistake. (P: Was she your supervisor?) No, same level. (P: Anything else?) I took it to
my manager and he never followed up.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
Her.
Q2. When did you first start thinking about leaving?
January, when it happened on a big order.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
3
b. Benefits
3
f. Workload
3
c. Direct supervisor
2
g. Safety & working conditions
4
d. Training
3
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Make her stop. My manager could have sat the two of us down, once.
Q5. What did you like best about working there?
The puzzle of it. When a schedule works it's satisfying.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, planner for a food manufacturer.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
About 5 percent more.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
5
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 15 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   15 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-024
Client  Monterra
Wave  26Q2
Intvr  TO
Date  05/29/2026
Start  16:14
End  16:30
Site  MIL
Title  Test Technician II
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
Money, honestly. I was at 36.50 and got an offer at 44. (P: Anything else?) The reviews were
supposed to be in January, then they said April, then nothing. I stopped waiting.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The rate. I would have left even with the review on time.
Q2. When did you first start thinking about leaving?
January, when the reviews didn't happen.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
2
e. Chances to advance
3
b. Benefits
3
f. Workload
4
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
4
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Match it. Even 41 and I would have stayed.
Q5. What did you like best about working there?
Troubleshooting. I liked finding the fault on a board nobody else could find.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Working, full time. Test tech at a company that makes semiconductor equipment.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
44 an hour.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
7
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 16 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   16 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-025
Client  Monterra
Wave  26Q2
Intvr  HH
Date  05/27/2026
Start  14:19
End  14:38
Site  SJ1
Title  Maintenance Technician
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
I took a job with a school district. (P: What made you decide?) The medical. At Monterra the
premium for my family went up to 640 a month in January. (P: Anything else?) I'm not on call
anymore either. I was on call every other week.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The medical.
Q2. When did you first start thinking about leaving?
January, when I saw the first paycheck.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
3
b. Benefits
1
f. Workload
4
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
4
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Bring the family premium back down.
Q5. What did you like best about working there?
Always something different broken. I was never bored.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, for the school district. HVAC and general maintenance.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
It's less. 36.75.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
3
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
7
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 17 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   17 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-028
Client  Monterra
Wave  26Q2
Intvr  HH
Date  06/05/2026
Start  17:59
End  18:19
Site  MIL
Title  Quality Engineer
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
The new MES. Since February I spent half my day re-entering records that didn't post. It froze
in the middle of lots. (P: Anything else?) We told them in the pilot it wasn't ready. The VP
launched it anyway.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The system. It made every day miserable.
Q2. When did you first start thinking about leaving?
About a month after go-live, so March.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
3
b. Benefits
4
f. Workload
3
c. Direct supervisor
5
g. Safety & working conditions
4
d. Training
3
h. Communication from management
2
Q4. What, if anything, could Monterra have done to keep you?
Roll it back until it worked.
Q5. What did you like best about working there?
The audit work. And my boss was decent, he covered for us.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, quality engineer at another contract manufacturer. A competitor, I guess.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
A little more. I'd rather not give the number.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
2
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
5
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 18 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   18 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-029
Client  Monterra
Wave  26Q2
Intvr  TO
Date  05/26/2026
Start  16:21
End  16:43
Site  SJ1
Title  Facilities Technician
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
We moved to Reno. Can't buy a house here. (P: Anything about the job?) No, the job was fine. We
were paying 3,400 for two bedrooms.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
 
Q2. When did you first start thinking about leaving?
We started looking last summer.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
3
b. Benefits
4
f. Workload
4
c. Direct supervisor
5
g. Safety & working conditions
4
d. Training
4
h. Communication from management
3
Q4. What, if anything, could Monterra have done to keep you?
Nothing, unless they buy me a house.
Q5. What did you like best about working there?
My boss. He told you what he needed and then let you do it.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, maintenance at a casino hotel.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
31.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
1
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
9
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 19 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   19 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-030
Client  Monterra
Wave  26Q2
Intvr  TO
Date  05/29/2026
Start  10:48
End  10:59
Site  MIL
Title  Quality Inspector II
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
I was asked to sign off inspection on units I didn't inspect. End of the quarter, trucks
waiting. I said no, and after that I was off the good jobs, I was back to counting labels. (P:
Who asked?) Scott Kaplan. (P: Anything else?) The overtime at quarter end was every Saturday,
but I could live with that.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The sign-off. I won't put my stamp on that.
Q2. When did you first start thinking about leaving?
The last week of March.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
3
e. Chances to advance
2
b. Benefits
3
f. Workload
3
c. Direct supervisor
1
g. Safety & working conditions
3
d. Training
3
h. Communication from management
1
Q4. What, if anything, could Monterra have done to keep you?
Back up the inspectors. If QA says hold, it holds.
Q5. What did you like best about working there?
I believed in the work, when they let me do it right.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Full time, inspector at an aerospace machine shop.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
30.
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
3
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
2
Q10. Anything else you would like Monterra to know?
I wrote the lot numbers down if anybody wants them.
Interviewer notes

--- page 20 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   20 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-032
Client  Monterra
Wave  26Q2
Intvr  LA
Date  06/05/2026
Start  19:39
End  20:01
Site  FRE
Title  Assembler II
Language  Vietnamese (phone interpreter)
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
My knees. I had surgery in January and went back, but box build is standing the whole shift and
lifting the units. (P: Did they offer anything?) They gave me a stool, but you can't sit and
lift. (P: Anything else?) No.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
My knees. Even with the stool I can't do it now.
Q2. When did you first start thinking about leaving?
After I went back, the first week of March.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
3
b. Benefits
4
f. Workload
3
c. Direct supervisor
4
g. Safety & working conditions
4
d. Training
4
h. Communication from management
3
Q4. What, if anything, could Monterra have done to keep you?
No. They tried.
Q5. What did you like best about working there?
My friends. Twelve years at the same table.
Q6. What are you doing now?
If working: full or part time, and what kind of company.
Not working. I'm 63, maybe I'll stop.
Q7. How does the pay compare with your base pay at Monterra?
Ask only if working. Get the new base rate if R will give it.
 
Q8. Would you go back to work at Monterra?
1 = Yes, 2 = Maybe or depends, 3 = No, 7 = DK, 8 = Refused
3
Q9. How likely to recommend it as a place to work?
0 = not at all likely, 10 = extremely likely, 97 = DK, 98 = Refused
8
Q10. Anything else you would like Monterra to know?
No.
Interviewer notes

--- page 21 of 43 ---
Confidential. Respondent identity is not recorded on this form.
Monterra 26Q2   21 of 43
ALMADEN EXIT RESEARCH | Telephone Exit Interview
Form EI-3 (rev. 01/26)
Record ID  M26Q2-033
Client  Monterra
Wave  26Q2
Intvr  TO
Date  06/01/2026
Start  14:20
End  14:37
Site  MIL
Title  Test Technician I
Language  English
Q1a. In your own words, what led you to leave Monterra?
Record verbatim. (P) = probe. Probe "Anything else?" until no more.
They put our crew on twelves in March. Three on, four off sounds good but it was 6 at night to 6
in the morning and I have a two year old. I couldn't sleep days. (P: Anything else?) My wife
works mornings, so there was nobody to watch him.
Q1b. Of those, which one mattered most?
Ask only if more than one reason given.
The shift. On days there's no problem at home.
Q2. When did you first start thinking about leaving?
Right when they posted the new schedule, second week of March.
Q3. How would you rate Monterra on each of these, 1 to 5? (1 = very poor, 5 = very good, 7 = DK, 8 = Refused)
a. Pay
4
e. Chances to advance
3
b. Benefits
4
f. Workload
3
c. Direct supervisor
4

… (the rest is in the original file)
```

## Monterra\_26Q2\_sample.xlsx

[Open the file](inputs/Monterra_26Q2_sample.xlsx) · Excel workbook, 9 KB

**Sheet: 26Q2 sample**

| Rec ID | Site | Dept | Dept name | Job title | Hire date | Separation date | Shift | Pay type | Final base rate | Preferred language | Phones on file |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M26Q2-001 | SJ1 | 220 | Assembly | Assembler I | 2025-09-08 | 2026-04-02 | Day | Hourly | 21.9 | English | 1 |
| M26Q2-002 | SJ1 | 220 | Assembly | Assembler I | 2026-01-12 | 2026-04-03 | Swing | Hourly | 21.5 | English | 1 |
| M26Q2-003 | SJ1 | 210 | SMT | SMT Operator I | 2025-06-02 | 2026-04-08 | Swing | Hourly | 22.6 | English | 1 |
| M26Q2-004 | MIL | 230 | Test | Test Technician I | 2023-02-13 | 2026-04-09 | Day | Hourly | 30.1 | English | 1 |
| M26Q2-005 | MIL | 230 | Test | Test Technician I | 2024-06-24 | 2026-04-14 | Day | Hourly | 29.5 | English | 1 |
| M26Q2-006 | SJ1 | 210 | SMT | SMT Operator I | 2025-07-14 | 2026-04-15 | Night | Hourly | 22.35 | Vietnamese | 1 |
| M26Q2-007 | FRE | 310 | Materials &amp; Warehouse | Material Handler | 2024-05-20 | 2026-04-16 | Day | Hourly | 23.15 | Spanish | 2 |
| M26Q2-008 | SJ1 | 320 | Purchasing &amp; Planning | Buyer | 2023-01-09 | 2026-04-17 | Day | Salary | 84000 | English | 1 |
| M26Q2-009 | SJ1 | 220 | Assembly | Assembler I | 2026-02-09 | 2026-04-17 | Day | Hourly | 21.75 | English | 1 |
| M26Q2-010 | SJ1 | 220 | Assembly | Assembler II | 2018-09-24 | 2026-04-21 | Day | Hourly | 27.1 | English | 1 |
| M26Q2-011 | SJ1 | 210 | SMT | SMT Operator II | 2021-05-24 | 2026-04-22 | Swing | Hourly | 26.1 | English | 1 |
| M26Q2-012 | FRE | 310 | Materials &amp; Warehouse | Material Handler | 2022-10-03 | 2026-04-24 | Day | Hourly | 24.1 | English | 1 |
| M26Q2-013 | SJ1 | 410 | Engineering | Manufacturing Engineer | 2019-06-17 | 2026-04-24 | Day | Salary | 139500 | English | 1 |
| M26Q2-014 | SJ1 | 250 | Box Build | Assembler I | 2024-03-04 | 2026-04-28 | Day | Hourly | 22.4 | Spanish | 1 |
| M26Q2-015 | SJ1 | 250 | Box Build | Assembler II | 2016-06-13 | 2026-04-29 | Day | Hourly | 27.95 | Vietnamese | 2 |
| M26Q2-016 | SJ1 | 210 | SMT | SMT Operator II | 2017-01-23 | 2026-05-01 | Day | Hourly | 27.8 | English | 1 |
| M26Q2-017 | SJ1 | 220 | Assembly | Assembler I | 2026-03-02 | 2026-05-05 | Swing | Hourly | 21.5 | English | 2 |
| M26Q2-018 | FRE | 310 | Materials &amp; Warehouse | Shipping Clerk | 2025-10-20 | 2026-05-06 | Day | Hourly | 22.25 | English | 1 |
| M26Q2-019 | SJ1 | 250 | Box Build | Assembler II | 2019-08-12 | 2026-05-08 | Day | Hourly | 26.4 | English | 1 |
| M26Q2-020 | MIL | 230 | Test | Test Operator | 2025-11-03 | 2026-05-11 | Day | Hourly | 23.4 | English | 1 |
| M26Q2-021 | MIL | 240 | Quality | Quality Inspector I | 2024-11-11 | 2026-05-12 | Day | Hourly | 27.6 | English | 1 |
| M26Q2-022 | SJ1 | 320 | Purchasing &amp; Planning | Production Planner | 2025-04-14 | 2026-05-13 | Day | Salary | 81000 | English | 2 |
| M26Q2-023 | SJ1 | 410 | Engineering | Process Engineer | 2023-08-21 | 2026-05-14 | Day | Salary | 127500 | English | 1 |
| M26Q2-024 | MIL | 230 | Test | Test Technician II | 2021-03-15 | 2026-05-15 | Day | Hourly | 36.5 | English | 2 |
| M26Q2-025 | SJ1 | 420 | Facilities &amp; Maintenance | Maintenance Technician | 2018-04-30 | 2026-05-15 | Day | Hourly | 38.9 | English | 1 |
| M26Q2-026 | FRE | 250 | Box Build | Assembler I | 2025-03-31 | 2026-05-18 | Day | Hourly | 22.6 | Cantonese | 1 |
| M26Q2-027 | SJ1 | 210 | SMT | SMT Operator II | 2020-01-06 | 2026-05-19 | Day | Hourly | 26.85 | English | 1 |
| M26Q2-028 | MIL | 240 | Quality | Quality Engineer | 2023-10-16 | 2026-05-20 | Day | Salary | 112000 | English | 2 |
| M26Q2-029 | SJ1 | 420 | Facilities &amp; Maintenance | Facilities Technician | 2023-04-03 | 2026-05-21 | Day | Hourly | 33.1 | English | 2 |
| M26Q2-030 | MIL | 240 | Quality | Quality Inspector II | 2020-02-03 | 2026-05-22 | Day | Hourly | 29.6 | English | 2 |
| M26Q2-031 | SJ1 | 510 | Program Management | Program Manager | 2022-03-28 | 2026-05-26 | Day | Salary | 124000 | English | 1 |
| M26Q2-032 | FRE | 250 | Box Build | Assembler II | 2014-03-17 | 2026-05-27 | Day | Hourly | 28.6 | Vietnamese | 1 |
| M26Q2-033 | MIL | 230 | Test | Test Technician I | 2023-07-10 | 2026-05-29 | Night | Hourly | 30.25 | English | 1 |
| M26Q2-034 | SJ1 | 510 | Program Management | Program Coordinator | 2024-10-07 | 2026-05-29 | Day | Hourly | 34.2 | English | 1 |
| M26Q2-035 | FRE | 310 | Materials &amp; Warehouse | Cycle Counter | 2024-08-05 | 2026-06-01 | Swing | Hourly | 23.8 | English | 1 |
| M26Q2-036 | MIL | 230 | Test | Test Operator | 2025-05-05 | 2026-06-02 | Night | Hourly | 23.7 | English | 1 |
| M26Q2-037 | MIL | 230 | Test | Rework Technician | 2019-02-25 | 2026-06-03 | Day | Hourly | 31.4 | English | 1 |
| M26Q2-038 | SJ1 | 220 | Assembly | Assembler I | 2025-10-06 | 2026-06-04 | Day | Hourly | 21.75 | Spanish | 1 |
| M26Q2-039 | SJ1 | 410 | Engineering | Process Engineer | 2022-06-20 | 2026-06-05 | Day | Salary | 132000 | English | 2 |
| M26Q2-040 | SJ1 | 220 | Assembly | Assembler I | 2025-08-18 | 2026-06-05 | Day | Hourly | 21.9 | English | 1 |
| M26Q2-041 | FRE | 310 | Materials &amp; Warehouse | Material Handler | 2025-02-24 | 2026-06-08 | Day | Hourly | 22.75 | English | 1 |
| M26Q2-042 | FRE | 310 | Materials &amp; Warehouse | Receiving Clerk | 2023-11-27 | 2026-06-09 | Day | Hourly | 24.4 | English | 1 |
| M26Q2-043 | SJ1 | 610 | Finance &amp; HR | HR Coordinator | 2024-01-22 | 2026-06-10 | Day | Hourly | 33.65 | English | 1 |
| M26Q2-044 | SJ1 | 210 | SMT | SMT Operator I | 2025-04-28 | 2026-06-10 | Swing | Hourly | 22.5 | English | 2 |
| M26Q2-045 | SJ1 | 210 | SMT | SMT Operator II | 2018-05-21 | 2026-06-11 | Day | Hourly | 27.3 | English | 1 |
| M26Q2-046 | FRE | 250 | Box Build | Assembler I | 2024-09-16 | 2026-06-12 | Day | Hourly | 22.9 | Spanish | 1 |
| M26Q2-047 | MIL | 230 | Test | Test Engineer | 2021-09-13 | 2026-06-12 | Day | Salary | 118000 | English | 1 |
| M26Q2-048 | SJ1 | 220 | Assembly | Line Lead | 2012-02-13 | 2026-06-15 | Day | Hourly | 32.9 | Spanish | 1 |
| M26Q2-049 | FRE | 250 | Box Build | Assembler I | 2026-04-20 | 2026-06-16 | Day | Hourly | 22 | English | 1 |
| M26Q2-050 | SJ1 | 320 | Purchasing &amp; Planning | Buyer | 2024-07-15 | 2026-06-16 | Day | Salary | 83000 | English | 1 |
| M26Q2-051 | FRE | 310 | Materials &amp; Warehouse | Warehouse Lead | 2016-08-08 | 2026-06-17 | Day | Hourly | 33.2 | English | 1 |
| M26Q2-052 | MIL | 230 | Test | Test Technician II | 2019-10-21 | 2026-06-18 | Day | Hourly | 36.9 | English | 1 |
| M26Q2-053 | MIL | 240 | Quality | Quality Inspector I | 2022-04-11 | 2026-06-18 | Day | Hourly | 28.9 | English | 1 |
| M26Q2-054 | MIL | 230 | Test | Test Technician II | 2022-01-24 | 2026-06-19 | Night | Hourly | 35.8 | English | 1 |
| M26Q2-055 | SJ1 | 220 | Assembly | Assembler II | 2015-11-09 | 2026-06-19 | Day | Hourly | 28.15 | Vietnamese | 1 |
| M26Q2-056 | SJ1 | 210 | SMT | SMT Operator I | 2025-12-01 | 2026-06-22 | Day | Hourly | 22.1 | English | 1 |
| M26Q2-057 | SJ1 | 220 | Assembly | Assembler II | 2021-12-06 | 2026-06-23 | Day | Hourly | 25.95 | Vietnamese | 1 |
| M26Q2-058 | MIL | 230 | Test | Test Technician II | 2018-10-01 | 2026-06-24 | Day | Hourly | 37.2 | English | 2 |
| M26Q2-059 | SJ1 | 420 | Facilities &amp; Maintenance | Maintenance Technician | 2024-02-05 | 2026-06-25 | Swing | Hourly | 36.2 | English | 1 |

… (5 more rows in the original file)
