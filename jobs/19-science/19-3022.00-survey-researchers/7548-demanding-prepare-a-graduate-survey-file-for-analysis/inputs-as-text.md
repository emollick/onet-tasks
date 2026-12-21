# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTE25\_data\_prep\_spec\_v2.1.docx

[Open the file](inputs/CTE25_data_prep_spec_v2.1.docx) · Word document, 39 KB

#### CTE Graduate Follow-Up Survey, 2025 Completers (CTE25)

Data preparation specification, version 2.1, September 10, 2026. Trinity Forks College District, Office of Institutional Research, Dallas, Texas.

##### 1. What the file is for

The survey asks career and technical graduates from Fall 2024, Spring 2025 and Summer 2025 about their work, pay and opinion of the college. The analysis file feeds the 2026-27 program reviews. It is loaded to the Program Review shared drive, which program chairs, division deans and the outside reviewers can open. It is analyzed in SPSS.

##### 2. Records

- One record per graduate. The completer frame has one row, and one CASEID, for each award. A graduate with two awards has two CASEIDs. STUDENT_ID identifies the person.

- A usable interview is one the graduate answered personally, with enough of Section A answered to assign LFSTAT.

- If a graduate has more than one usable interview, keep the one with the most Section B and C questions answered. If they are equal, keep the earlier one. Use the CASEID of the interview kept.

- List every record left out of the file, with the reason.

##### 3. Editing

- The reference week is Sunday, April 12 through Saturday, April 18, 2026. Work status and all job variables describe that week.

- An answer may be corrected from other information in the same record, including comments and caller notes, when only one reading is possible. If more than one reading is possible, code it -5. Do not impute.

- Log every change to a reported value: CASEID, variable, old value, new value, reason.

- Review any hourly rate below 7.25 or above 60.00 before release.

##### 4. Missing data codes

| Code | Meaning                                        |
|------|------------------------------------------------|
| -1   | Does not apply                                 |
| -4   | Not asked in this version of the questionnaire |
| -5   | Answer given but cannot be used or resolved    |
| -7   | Refused                                        |
| -8   | Don't know                                     |
| -9   | Left blank                                     |

##### 5. Variables, in file order

| Variable         | Content                                  | Codes and rules                                                                                                                                                                                                                                                 |
|------------------|------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CASEID           | Case number                              | As in the frame                                                                                                                                                                                                                                                 |
| MODE             | How answered                             | 1 web, 2 phone                                                                                                                                                                                                                                                  |
| INSTR            | Questionnaire version                    | 1 web v1, 2 web v2, 3 phone                                                                                                                                                                                                                                     |
| PROG             | Program, CIP code                        | Two awards: the higher award level (AAS over C2 over C1). Same level: the later term                                                                                                                                                                            |
| PROG2            | Second program, CIP code                 | -1 if one award                                                                                                                                                                                                                                                 |
| AWARD, TERM      | Award level and completion term for PROG | AAS, C2, C1. Term as in the frame                                                                                                                                                                                                                               |
| AGEGRP           | Age on April 12, 2026                    | 1 under 25, 2 25-34, 3 35-44, 4 45 and over                                                                                                                                                                                                                     |
| LFSTAT           | Labor force status, reference week       | Current Population Survey (CPS) definitions. 1 employed, at work; 2 employed, absent; 3 unemployed; 4 not in labor force; 5 armed forces                                                                                                                        |
| MULTJOB          | More than one job in the reference week  | 1 yes, 0 no. -1 if LFSTAT is 3, 4 or 5                                                                                                                                                                                                                          |
| SOC              | Occupation, main job                     | Main job as the CPS defines it. Six-digit detailed code from the 2018 Standard Occupational Classification, assigned under the SOC classification principles and coding guidelines. -1 if LFSTAT is 3, 4 or 5. -5 if the answers do not support a detailed code |
| HRSMAIN          | Usual weekly hours, main job             | As SOC                                                                                                                                                                                                                                                          |
| PAYHR            | Hourly pay, main job, dollars and cents  | Pay before taxes, tips and overtime. Annual pay = 52 weeks, 12 months, 26 two-week periods or 24 twice-a-month periods; divide by 52 x HRSMAIN. -1 for unpaid family work and if LFSTAT is 3, 4 or 5                                                            |
| RELCIP           | Main job matches training                | 1 if SOC is listed for PROG or PROG2 in the program-occupation match table, otherwise 0. -5 if SOC is -5. -1 if LFSTAT is 3, 4 or 5                                                                                                                             |
| RELSELF          | Graduate's own rating, main job          | 1 very closely related, 2 moderately, 3 slightly, 4 not at all                                                                                                                                                                                                  |
| SATIS            | Satisfaction with program                | 1 very dissatisfied, 2 dissatisfied, 3 neither, 4 satisfied, 5 very satisfied                                                                                                                                                                                   |
| ENROLL           | Enrolled in spring 2026                  | 1 yes, 0 no                                                                                                                                                                                                                                                     |
| COM1, COM2, COM3 | Comment codes                            | Section 6. Unused positions -1                                                                                                                                                                                                                                  |
| COMTXT           | Comment                                  | As given, in the language given                                                                                                                                                                                                                                 |
| EDIT             | Any reported value changed               | 1 yes, 0 no                                                                                                                                                                                                                                                     |

##### 6. Comment codes

Question C3: "What is one thing the college could have done to better prepare you for work, or done better while you were here?" Code each separate thing the graduate wants changed, up to three, in the order mentioned.

| Code | Covers                                                                                          |
|------|-------------------------------------------------------------------------------------------------|
| 1    | Job search help, career services, links with employers                                          |
| 2    | More practice: labs, clinicals, internships, ride-outs                                          |
| 3    | Equipment, tools, software, supplies or rooms at the college                                    |
| 4    | Instructors: teaching, turnover, attendance, availability, class size                           |
| 5    | Advising, registration, financial aid office, transfer information, admissions                  |
| 6    | Cost to the student: tuition, books, tools, fees, tests                                         |
| 7    | When, where and how classes are offered, including cancellations and hours of labs and tutoring |
| 8    | Preparing for a license or certification exam                                                   |
| 9    | Course content out of date, missing, or not matched to the job                                  |
| 10   | Pay or job market in the field                                                                  |
| 11   | Personal support: child care, transportation, food, housing, counseling                         |
| 90   | Other suggestion                                                                                |
| 97   | No suggestion, including praise only                                                            |
| 98   | Does not answer the question                                                                    |

##### 7. File conventions

- Analysis file: CSV, UTF-8, variable names in row 1, one code per cell, no empty cells. COMTXT is NONE where no comment was given and COM1 to COM3 are then -9.

- No names, student IDs, dates of birth, phone numbers or email addresses in the analysis file.

- Employer names, job titles and duties stay in the Institutional Research workbook.

##### 8. Contacts

Phone room: Reggie Stewart. Web survey: Lisa Rice. Program Review: Deborah Hunter. Specification: Beverly Peters.

## CTE25\_phone\_script.pdf

[Open the file](inputs/CTE25_phone_script.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
CTE25 phone script
Page 1
CTE Graduate Follow-Up Survey, 2025 Completers:
phone script
Phone room use. May 11 to June 26, 2026.
Intro. Hello, this is ____ calling for Trinity Forks College District. May I speak with [GRADUATE NAME]?
Graduate on the line: This is a short survey about what you have been doing since you finished your program. It
takes about ten minutes.
Graduate not available: ask for a good time to call back.
Do not interview anyone else in the household. Read answer choices except A4R, A7 and A8R. Code 7 Refused and 8 Don't
know are not read.
Section A. Work status
A1. Which best describes what you are doing now?
1 Working full time
2 Working part time
3 In the military
4 In school
5 Looking for work
6 Caring for family
7 Something else
A2. During the week of April 12-18, 2026, did you do ANY work for pay or profit?
1 Yes
5 No
Yes: go to Section B.
A3. That week, did you do any unpaid work in a business or farm owned by a family member?
1 Yes
5 No
Yes: A3H, then Section B.
A3H. How many hours of unpaid family work that week?
____ hours
A4. That week, did you have a job or business you were away from?
1 Yes
5 No
No: go to A6.
A4R. What was the main reason you were away from it?
1 Vacation or break
2 Own illness or injury
3 New baby or family leave
4 Bad weather
5 Labor dispute
6 Laid off
7 New job had not started
8 School or training
9 Other
6: go to A5. 7: go to A6. All others: go to Section B.
A5. Have you been given a date to return or been told you will be called back within 6 months?
1 Yes
5 No

--- page 2 of 3 ---
CTE25 phone script
Page 2
A6. Did you look for work at any time in the 4 weeks ending April 18, 2026?
1 Yes
5 No
No: go to A8 if A5 is Yes; go to Section B if A4R is 7; otherwise go to Section C.
A7. What did you do to look for work? (Mark all that apply)
1 Sent applications or resumes
2 Contacted an employer directly or interviewed
3 Used an employment agency
4 Asked friends or relatives
5 Looked at ads or postings
6 Took a class or training
7 Other: ____
A8. Could you have started a job that week if one had been offered (or you had been called back)?
1 Yes
5 No
Yes: go to Section B if A4R is 7; otherwise go to Section C.
A8R. Why not?
1 Own temporary illness
2 School
3 Family or child care
4 Other
Go to Section B if A4R is 7; otherwise go to Section C.
Section B. Job
Tell us about the job or jobs you held in the week of April 12-18, 2026. Start with the one you think of as your main job.
B1. How many jobs?
____
Ask B2 to B9 for up to two jobs.
B2. Employer name, and your job title
____
B3. What do you do in this job? Describe your main duties.
____
B4. Month and year you started
__ / ____
B5. Hours you usually work per week
____
B6. Pay before taxes, tips and overtime
$ ____
B7. Is that per...
1 Hour
2 Week
3 Two weeks
4 Twice a month
5 Month
6 Year
B8. Do you supervise other people in this job? If yes: About what percent of your time is spent
supervising?
1 Yes
5 No
____ percent

--- page 3 of 3 ---
CTE25 phone script
Page 3
B9. How closely related is this job to your program?
1 Not at all related
2 Slightly related
3 Moderately related
4 Very closely related
Section C. Program
C2. Overall, how satisfied are you with your program at Trinity Forks?
1 Very dissatisfied
2 Dissatisfied
3 Neither
4 Satisfied
5 Very satisfied
C3. What is one thing the college could have done to better prepare you for work, or done better while you
were here?
____
C4. Were you enrolled in any college or training program in spring 2026?
1 Yes
5 No
Close. Thank you. That is all the questions I have.
Enter caller notes before closing the screen.
```

## CTE25\_web\_questionnaire\_v1\_v2.pdf

[Open the file](inputs/CTE25_web_questionnaire_v1_v2.pdf) · PDF, 10 KB

```
--- page 1 of 6 ---
CTE25 web questionnaire, versions 1 and 2
Page 1
CTE Graduate Follow-Up Survey, 2025 Completers: web
questionnaire, version 1
April 20 to May 20, 2026. Numbers are the values stored in the export. English shown; the Spanish version has the same
values.
Section A. Work status
A1. Which best describes what you are doing now?
1 Working full time
2 Working part time
3 In the military
4 In school
5 Looking for work
6 Caring for family
7 Something else
A2. During the week of April 12-18, 2026, did you do ANY work for pay or profit?
1 Yes
2 No
Yes: go to Section B.
A3. That week, did you do any unpaid work in a business or farm owned by a family member?
1 Yes
2 No
Yes: A3H, then Section B.
A3H. How many hours of unpaid family work that week?
____ hours
A4. That week, did you have a job or business you were away from?
1 Yes
2 No
No: go to A6.
A4R. What was the main reason you were away from it?
1 Vacation or break
2 Own illness or injury
3 New baby or family leave
4 Bad weather
5 Labor dispute
6 Laid off
7 New job had not started
8 School or training
9 Other
6: go to A5. 7: go to A6. All others: go to Section B.
A5. Have you been given a date to return or been told you will be called back within 6 months?
1 Yes
2 No
A6. Did you look for work at any time in the 4 weeks ending April 18, 2026?
1 Yes
2 No
No: go to A8 if A5 is Yes; go to Section B if A4R is 7; otherwise go to Section C.

--- page 2 of 6 ---
CTE25 web questionnaire, versions 1 and 2
Page 2
A7. What did you do to look for work? (Mark all that apply)
1 Sent applications or resumes
2 Contacted an employer directly or interviewed
3 Used an employment agency
4 Asked friends or relatives
5 Looked at ads or postings
6 Took a class or training
7 Other: ____
A8. Could you have started a job that week if one had been offered (or you had been called back)?
1 Yes
2 No
Yes: go to Section B if A4R is 7; otherwise go to Section C.
A8R. Why not?
1 Own temporary illness
2 School
3 Family or child care
4 Other
Go to Section B if A4R is 7; otherwise go to Section C.
Section B. Your job
Tell us about the job or jobs you have now. Start with the one you think of as your main job.
B1. How many jobs?
____
B2 to B9 repeat for up to two jobs.
B2. Employer name, and your job title
____
B3. What do you do in this job? Describe your main duties.
____
B4. Month and year you started
__ / ____
B5. Hours you usually work per week
____
B6. Pay before taxes, tips and overtime
$ ____
B7. Is that per...
1 Hour
2 Week
3 Every two weeks
4 Month
5 Year
B8. Do you supervise other people in this job? If yes: About what percent of your time is spent
supervising?
1 Yes
2 No
____ percent
B9. How closely related is this job to your program?
1 Very closely related
2 Moderately related
3 Slightly related
4 Not at all related

--- page 3 of 6 ---
CTE25 web questionnaire, versions 1 and 2
Page 3
Section C. Your program
C2. Overall, how satisfied are you with your program at Trinity Forks?
1 Very satisfied
2 Satisfied
3 Neither
4 Dissatisfied
5 Very dissatisfied
C3. What is one thing the college could have done to better prepare you for work, or done better while you
were here?
____

--- page 4 of 6 ---
CTE25 web questionnaire, versions 1 and 2
Page 4
CTE Graduate Follow-Up Survey, 2025 Completers: web
questionnaire, version 2
From May 21, 2026, 7:00 a.m.. Numbers are the values stored in the export. English shown; the Spanish version has the same
values.
Section A. Work status
A1. Which best describes what you are doing now?
1 Working full time
2 Working part time
3 In the military
4 In school
5 Looking for work
6 Caring for family
7 Something else
A2. During the week of April 12-18, 2026, did you do ANY work for pay or profit?
1 Yes
2 No
Yes: go to Section B.
A3. That week, did you do any unpaid work in a business or farm owned by a family member?
1 Yes
2 No
Yes: A3H, then Section B.
A3H. How many hours of unpaid family work that week?
____ hours
A4. That week, did you have a job or business you were away from?
1 Yes
2 No
No: go to A6.
A4R. What was the main reason you were away from it?
1 Vacation or break
2 Own illness or injury
3 New baby or family leave
4 Bad weather
5 Labor dispute
6 Laid off
7 New job had not started
8 School or training
9 Other
6: go to A5. 7: go to A6. All others: go to Section B.
A5. Have you been given a date to return or been told you will be called back within 6 months?
1 Yes
2 No
A6. Did you look for work at any time in the 4 weeks ending April 18, 2026?
1 Yes
2 No
No: go to A8 if A5 is Yes; go to Section B if A4R is 7; otherwise go to Section C.

--- page 5 of 6 ---
CTE25 web questionnaire, versions 1 and 2
Page 5
A7. What did you do to look for work? (Mark all that apply)
1 Sent applications or resumes
2 Contacted an employer directly or interviewed
3 Used an employment agency
4 Asked friends or relatives
5 Looked at ads or postings
6 Took a class or training
7 Other: ____
A8. Could you have started a job that week if one had been offered (or you had been called back)?
1 Yes
2 No
Yes: go to Section B if A4R is 7; otherwise go to Section C.
A8R. Why not?
1 Own temporary illness
2 School
3 Family or child care
4 Other
Go to Section B if A4R is 7; otherwise go to Section C.
Section B. Your job
Tell us about the job or jobs you held in the week of April 12-18, 2026. Start with the one you think of as your main job.
B1. How many jobs?
____
B2 to B9 repeat for up to two jobs.
B2. Employer name, and your job title
____
B3. What do you do in this job? Describe your main duties.
____
B4. Month and year you started
__ / ____
B5. Hours you usually work per week
____
B6. Pay before taxes, tips and overtime
$ ____
B7. Is that per...
1 Hour
2 Week
3 Every two weeks
6 Twice a month
4 Month
5 Year
B8. Do you supervise other people in this job? If yes: About what percent of your time is spent
supervising?
1 Yes
2 No
____ percent

--- page 6 of 6 ---
CTE25 web questionnaire, versions 1 and 2
Page 6
B9. How closely related is this job to your program?
1 Very closely related
2 Moderately related
3 Slightly related
4 Not at all related
Section C. Your program
C2. Overall, how satisfied are you with your program at Trinity Forks?
1 Very dissatisfied
2 Dissatisfied
3 Neither
4 Satisfied
5 Very satisfied
C3. What is one thing the college could have done to better prepare you for work, or done better while you
were here?
____
C4. Were you enrolled in any college or training program in spring 2026?
1 Yes
2 No
```

## RE\_phone\_room\_files.eml

[Open the file](inputs/RE_phone_room_files.eml) · email, 2 KB

```
From: Reggie Stewart <reggie.stewart@trinityforks.edu>
To: Beverly Peters <beverly.peters@trinityforks.edu>
Cc: Lisa Rice <lisa.rice@trinityforks.edu>
Date: Wed, 01 Jul 2026 10:42:17 -0500
Subject: RE: CTE25 phone room files

Beverly,

Both files are in the CTE25 folder.

phone_export_20260630.xlsx is every interview the callers opened and saved, completes and break-offs. Layout is on the second tab. The start and end times come from the interview screen, not from the dialer.

dialer_log_20260511_20260626.csv is every call the dialer placed or took. TALK_SEC is seconds from when the call goes out to when it hangs up, including rings and any greeting. Disposition codes:

  CN  connected, somebody talked
  NA  no answer
  VM  voicemail
  BZ  busy
  CB  callback asked for
  RF  refused
  WN  wrong number
  DS  disconnected number
  IN  inbound, they called us back

Inbound calls come in on the main line, so those rows have the number but no case number.

The dialer was down June 9 from about 6:30 to 7:45 pm. 04 and 09 hand-dialed from their lists until it came back, one complete each. Those calls are not in the log.

We had 12 callers, all student workers, IDs 01 to 12. 12 was our trainee and I mostly gave her the cases where an earlier call told us the person wasn't working. Starting June 15 we paid $5 a complete on top of hourly to get through the end of the list.

Reggie

Reggie Stewart
Phone Room Supervisor, Institutional Research
Trinity Forks College District

-----Original Message-----
From: Beverly Peters
Sent: Monday, June 29, 2026 4:15 PM
To: Reggie Stewart
Subject: CTE25 phone room files

Reggie, please drop the phone interviews and the dialer file in the CTE25 folder when you have them and tell me what the codes mean. Thanks for getting this one done.

Beverly
```

## completer\_frame\_AY2025.xlsx

[Open the file](inputs/completer_frame_AY2025.xlsx) · Excel workbook, 57 KB

**Sheet: Completers AY2025**

| CASEID | STUDENT\_ID | LAST\_NAME | FIRST\_NAME | DOB | PROGRAM\_CIP | PROGRAM\_NAME | AWARD\_LEVEL | COMPLETION\_TERM | EMAIL | PHONE |
|---|---|---|---|---|---|---|---|---|---|---|
| G25-0001 | T10383888 | Mendoza | Raul | 1981-09-23 | 11.0901 | Network Systems | AAS | Spring 2025 | rmendoza@my.trinityforks.edu | 940-555-0171 |
| G25-0002 | T10222719 | Green | Hector | 1991-09-12 | 48.0501 | Precision Machining | C1 | Spring 2025 | hgreen@my.trinityforks.edu | 682-555-0185 |
| G25-0003 | T10404146 | Price | Carlos | 1985-06-27 | 13.1210 | Early Childhood Education | AAS | Spring 2025 | cprice3@my.trinityforks.edu | 817-555-0135 |
| G25-0005 | T10274990 | Thomas | Cody | 2006-10-22 | 51.0911 | Radiologic Technology | AAS | Fall 2024 | cthomas@my.trinityforks.edu | 972-555-0109 |
| G25-0006 | T10342412 | Bryant | Valeria | 1974-11-19 | 51.0801 | Medical Assisting | C1 | Spring 2025 | vbryant@my.trinityforks.edu | 469-555-0183 |
| G25-0007 | T10329489 | Powell | Darius | 2001-12-16 | 12.0503 | Culinary Arts | AAS | Fall 2024 | dpowell@my.trinityforks.edu | 940-555-0127 |
| G25-0008 | T10240929 | Cook | Hannah | 1969-11-14 | 51.3801 | Registered Nursing | AAS | Spring 2025 | hcook@my.trinityforks.edu | 903-555-0186 |
| G25-0009 | T10655017 | Rivera | Diego | 2001-07-31 | 11.0201 | Computer Programming | AAS | Fall 2024 | drivera@my.trinityforks.edu | 972-555-0183 |
| G25-0011 | T10821242 | Bennett | Alejandra | 1999-01-11 | 51.3901 | Vocational Nursing | C2 | Fall 2024 | abennett@my.trinityforks.edu | 940-555-0149 |
| G25-0012 | T10218828 | Reyes | Preston | 1981-12-19 | 48.0501 | Precision Machining | C1 | Spring 2025 | preyes@my.trinityforks.edu | 469-555-0193 |
| G25-0013 | T10520046 | Gutierrez | Sofia | 1981-07-28 | 15.1301 | Drafting and Design Technology | AAS | Fall 2024 | sgutierrez@my.trinityforks.edu | 903-555-0124 |
| G25-0014 | T10665481 | Bennett | Ana | 2005-03-27 | 46.0302 | Electrical Technology | C2 | Spring 2025 | abennett2@my.trinityforks.edu | 972-555-0115 |
| G25-0015 | T10494099 | Gomez | Hannah | 1999-06-23 | 13.1210 | Early Childhood Education | AAS | Spring 2025 | hgomez@my.trinityforks.edu | 469-555-0125 |
| G25-0016 | T10671245 | Hill | Tyrone | 1991-09-18 | 47.0604 | Automotive Technology | AAS | Spring 2025 | thill2@my.trinityforks.edu | 682-555-0161 |
| G25-0017 | T10506156 | Shah | Darius | 2004-03-12 | 46.0302 | Electrical Technology | C2 | Spring 2025 | dshah@my.trinityforks.edu | 682-555-0144 |
| G25-0018 | T10892044 | Rodriguez | Derek | 2003-01-05 | 52.0302 | Accounting Technology | AAS | Spring 2025 | drodriguez@my.trinityforks.edu | 972-555-0154 |
| G25-0019 | T10913618 | Salazar | Ahmed | 2003-12-14 | 51.0904 | Emergency Medical Services | C1 | Fall 2024 | asalazar@my.trinityforks.edu | 940-555-0132 |
| G25-0020 | T10670821 | Parker | Miguel | 2006-05-08 | 13.1210 | Early Childhood Education | AAS | Fall 2024 | mparker2@my.trinityforks.edu | 940-555-0131 |
| G25-0021 | T10209448 | Gonzalez | Tyler | 1997-07-29 | 11.0201 | Computer Programming | AAS | Fall 2024 | tgonzalez@my.trinityforks.edu | 903-555-0148 |
| G25-0022 | T10436439 | Long | Thuy | 2001-07-26 | 22.0302 | Paralegal Studies | AAS | Spring 2025 | tlong2@my.trinityforks.edu | 945-555-0183 |
| G25-0023 | T10930430 | Ward | Alejandra | 2001-05-06 | 43.0107 | Criminal Justice | AAS | Spring 2025 | award@my.trinityforks.edu | 214-555-0101 |
| G25-0024 | T10926187 | Simmons | Linh | 2005-08-03 | 47.0201 | HVAC and Refrigeration | C2 | Spring 2025 | lsimmons@my.trinityforks.edu | 903-555-0112 |
| G25-0025 | T10849026 | Baker | Marcus | 1994-01-14 | 11.1003 | Cybersecurity | C2 | Fall 2024 | mbaker@my.trinityforks.edu | 903-555-0149 |
| G25-0026 | T10256422 | White | Tyrone | 2006-06-19 | 11.0901 | Network Systems | AAS | Fall 2024 | twhite2@my.trinityforks.edu | 817-555-0117 |
| G25-0027 | T10821242 | Bennett | Alejandra | 1999-01-11 | 51.3801 | Registered Nursing | AAS | Summer 2025 | abennett@my.trinityforks.edu | 940-555-0149 |
| G25-0028 | T10880988 | Tesfaye | Arjun | 1991-12-30 | 15.1301 | Drafting and Design Technology | AAS | Spring 2025 | atesfaye@my.trinityforks.edu | 469-555-0121 |
| G25-0029 | T10764285 | Powell | Jasmine | 1996-10-02 | 15.1301 | Drafting and Design Technology | AAS | Spring 2025 | jpowell2@my.trinityforks.edu | 817-555-0167 |
| G25-0030 | T10989422 | Butler | Abel | 1993-01-24 | 51.3801 | Registered Nursing | AAS | Fall 2024 | abutler@my.trinityforks.edu | 817-555-0111 |
| G25-0031 | T10271265 | Cooper | Yesenia | 2005-02-02 | 43.0107 | Criminal Justice | AAS | Spring 2025 | ycooper@my.trinityforks.edu | 903-555-0111 |
| G25-0032 | T10238793 | Brown | Ana | 2007-01-18 | 52.0302 | Accounting Technology | AAS | Spring 2025 | abrown@my.trinityforks.edu | 940-555-0151 |
| G25-0033 | T10346821 | Garcia | Ngozi | 1997-10-12 | 51.3801 | Registered Nursing | AAS | Spring 2025 | ngarcia@my.trinityforks.edu | 945-555-0109 |
| G25-0034 | T10940669 | Okafor | Rosa | 2007-01-28 | 47.0201 | HVAC and Refrigeration | C2 | Fall 2024 | rokafor@my.trinityforks.edu | 972-555-0193 |
| G25-0035 | T10899364 | Gomez | Tiana | 2007-01-19 | 50.0409 | Graphic Design | AAS | Spring 2025 | tgomez@my.trinityforks.edu | 469-555-0169 |
| G25-0036 | T10813397 | Nguyen | Valeria | 2003-02-24 | 47.0604 | Automotive Technology | AAS | Fall 2024 | vnguyen@my.trinityforks.edu | 817-555-0199 |
| G25-0037 | T10858817 | Bell | Chidi | 1994-04-27 | 13.1210 | Early Childhood Education | AAS | Summer 2025 | cbell@my.trinityforks.edu | 214-555-0176 |
| G25-0038 | T10865267 | Phillips | Preston | 2005-10-01 | 51.0904 | Emergency Medical Services | C1 | Fall 2024 | pphillips@my.trinityforks.edu | 940-555-0122 |
| G25-0039 | T10846607 | Bailey | Paola | 2002-01-18 | 43.0107 | Criminal Justice | AAS | Spring 2025 | pbailey@my.trinityforks.edu | 903-555-0163 |
| G25-0040 | T10530788 | Mendoza | Jasmine | 2002-05-07 | 48.0508 | Welding Technology | C1 | Fall 2024 | jmendoza@my.trinityforks.edu | 469-555-0199 |
| G25-0041 | T10646349 | Ali | Silvestre | 1995-12-30 | 47.0604 | Automotive Technology | AAS | Spring 2025 | sali@my.trinityforks.edu | 469-555-0149 |
| G25-0042 | T10483675 | Reyes | Tiana | 2003-01-04 | 51.0904 | Emergency Medical Services | C1 | Fall 2024 | treyes@my.trinityforks.edu | 903-555-0167 |
| G25-0043 | T10634005 | Collins | Yesenia | 1986-03-15 | 12.0503 | Culinary Arts | AAS | Summer 2025 | ycollins@my.trinityforks.edu | 469-555-0114 |
| G25-0044 | T10380168 | Perry | Abel | 1970-06-09 | 48.0501 | Precision Machining | C1 | Fall 2024 | aperry@my.trinityforks.edu | 940-555-0174 |
| G25-0045 | T10486299 | Robinson | Megan | 2005-03-31 | 51.0911 | Radiologic Technology | AAS | Summer 2025 | mrobinson@my.trinityforks.edu | 940-555-0101 |
| G25-0046 | T10817243 | Okafor | Arjun | 1965-05-17 | 43.0107 | Criminal Justice | AAS | Fall 2024 | aokafor2@my.trinityforks.edu | 972-555-0138 |
| G25-0047 | T10456076 | Long | Ahmed | 2006-07-25 | 50.0409 | Graphic Design | AAS | Summer 2025 | along@my.trinityforks.edu | 945-555-0181 |
| G25-0048 | T10276331 | Gonzalez | Brandon | 2006-07-02 | 15.1301 | Drafting and Design Technology | AAS | Spring 2025 | bgonzalez@my.trinityforks.edu | 972-555-0106 |
| G25-0049 | T10562549 | Cook | Austin | 1967-03-20 | 51.0801 | Medical Assisting | C1 | Fall 2024 | acook@my.trinityforks.edu | 972-555-0125 |
| G25-0050 | T10286065 | Long | Tiana | 1992-12-04 | 51.0801 | Medical Assisting | C1 | Spring 2025 | tlong@my.trinityforks.edu | 682-555-0197 |
| G25-0051 | T10986421 | Johnson | Grace | 1981-05-09 | 50.0409 | Graphic Design | AAS | Fall 2024 | gjohnson2@my.trinityforks.edu | 972-555-0159 |
| G25-0052 | T10949397 | Price | Ivan | 1991-06-03 | 11.0201 | Computer Programming | AAS | Fall 2024 | iprice@my.trinityforks.edu | 903-555-0198 |
| G25-0053 | T10545136 | Ali | Hector | 2004-06-18 | 46.0302 | Electrical Technology | C2 | Spring 2025 | hali@my.trinityforks.edu | 940-555-0168 |
| G25-0054 | T10525953 | Hill | Latoya | 2004-11-10 | 50.0409 | Graphic Design | AAS | Spring 2025 | lhill2@my.trinityforks.edu | 903-555-0197 |
| G25-0055 | T10668574 | Kim | Omar | 2002-02-28 | 47.0201 | HVAC and Refrigeration | C2 | Fall 2024 | okim@my.trinityforks.edu | 817-555-0191 |
| G25-0056 | T10928676 | Simmons | Derek | 2001-05-09 | 22.0302 | Paralegal Studies | AAS | Fall 2024 | dsimmons@my.trinityforks.edu | 214-555-0123 |
| G25-0057 | T10421377 | Edwards | Shelby | 1995-06-04 | 48.0508 | Welding Technology | C1 | Summer 2025 | sedwards@my.trinityforks.edu | 817-555-0114 |
| G25-0058 | T10952209 | Cook | Courtney | 2005-11-19 | 22.0302 | Paralegal Studies | AAS | Spring 2025 | ccook@my.trinityforks.edu | 214-555-0189 |
| G25-0059 | T10849056 | Young | Megan | 2001-05-17 | 15.1301 | Drafting and Design Technology | AAS | Spring 2025 | myoung@my.trinityforks.edu | 903-555-0127 |
| G25-0060 | T10358316 | Hernandez | Maria | 2002-08-26 | 51.0801 | Medical Assisting | C1 | Spring 2025 | mhernandez2@my.trinityforks.edu | 682-555-0129 |
| G25-0061 | T10422551 | Garcia | Paola | 1996-12-04 | 51.3801 | Registered Nursing | AAS | Spring 2025 | pgarcia@my.trinityforks.edu | 945-555-0185 |

… (683 more rows in the original file)

## dialer\_log\_20260511\_20260626.csv

[Open the file](inputs/dialer_log_20260511_20260626.csv) · CSV table, 73 KB

| SEQ | CALL\_START | CALLER | CASEID | NUMBER | DISP | TALK\_SEC |
|---|---|---|---|---|---|---|
| 1 | 05/11/2026 04:03:51 PM | 02 | G25-0028 | 469-555-0121 | NA | 25 |
| 2 | 05/11/2026 04:10:08 PM | 11 | G25-0382 | 817-555-0158 | NA | 26 |
| 3 | 05/11/2026 04:16:20 PM | 09 | G25-0627 | 817-555-0123 | NA | 24 |
| 4 | 05/11/2026 04:21:37 PM | 06 | G25-0503 | 903-555-0106 | RF | 57 |
| 5 | 05/11/2026 04:27:02 PM | 11 | G25-0704 | 682-555-0192 | VM | 53 |
| 6 | 05/11/2026 04:28:04 PM | 01 | G25-0734 | 972-555-0161 | NA | 31 |
| 7 | 05/11/2026 04:34:00 PM | 06 | G25-0610 | 903-555-0172 | VM | 38 |
| 8 | 05/11/2026 04:37:04 PM | 02 | G25-0224 | 817-555-0182 | NA | 34 |
| 9 | 05/11/2026 04:41:23 PM | 11 | G25-0525 | 945-555-0132 | NA | 25 |
| 10 | 05/11/2026 04:45:30 PM | 07 | G25-0102 | 940-555-0180 | BZ | 12 |
| 11 | 05/11/2026 04:47:54 PM | 07 | G25-0377 | 469-555-0141 | CN | 791 |
| 12 | 05/11/2026 04:50:22 PM | 01 | G25-0358 | 682-555-0107 | NA | 28 |
| 13 | 05/11/2026 05:01:51 PM | 11 | G25-0472 | 945-555-0123 | VM | 36 |
| 14 | 05/11/2026 05:07:31 PM | 06 | G25-0569 | 214-555-0128 | NA | 28 |
| 15 | 05/11/2026 05:14:04 PM | 09 | G25-0524 | 214-555-0137 | NA | 26 |
| 16 | 05/11/2026 05:14:23 PM | 04 | G25-0196 | 817-555-0178 | BZ | 10 |
| 17 | 05/11/2026 05:14:41 PM | 02 | G25-0056 | 214-555-0123 | RF | 31 |
| 18 | 05/11/2026 05:25:23 PM | 11 | G25-0235 | 940-555-0178 | NA | 33 |
| 19 | 05/11/2026 05:28:39 PM | 01 | G25-0059 | 903-555-0127 | NA | 26 |
| 20 | 05/11/2026 05:36:26 PM | 05 | G25-0701 | 214-555-0148 | VM | 42 |
| 21 | 05/11/2026 05:41:12 PM | 04 | G25-0152 | 940-555-0138 | VM | 48 |
| 22 | 05/11/2026 05:45:37 PM | 09 | G25-0712 | 469-555-0161 | DS | 10 |
| 23 | 05/11/2026 05:52:19 PM | 07 | G25-0433 | 940-555-0169 | NA | 27 |
| 24 | 05/11/2026 05:53:13 PM | 04 | G25-0334 | 469-555-0130 | NA | 31 |
| 25 | 05/11/2026 05:55:18 PM | 08 | G25-0348 | 214-555-0159 | RF | 44 |
| 26 | 05/11/2026 05:55:30 PM | 05 | G25-0054 | 903-555-0197 | VM | 53 |
| 27 | 05/11/2026 05:56:03 PM | 06 | G25-0730 | 682-555-0151 | NA | 26 |
| 28 | 05/11/2026 06:02:34 PM | 07 | G25-0480 | 940-555-0124 | NA | 22 |
| 29 | 05/11/2026 06:06:19 PM | 11 | G25-0051 | 972-555-0159 | VM | 54 |
| 30 | 05/11/2026 06:15:47 PM | 11 | G25-0444 | 817-555-0168 | NA | 24 |
| 31 | 05/11/2026 06:15:57 PM | 12 | G25-0541 | 817-555-0189 | NA | 32 |
| 32 | 05/11/2026 06:17:22 PM | 09 | G25-0563 | 817-555-0106 | VM | 38 |
| 33 | 05/11/2026 06:24:15 PM | 01 | G25-0722 | 469-555-0153 | NA | 23 |
| 34 | 05/11/2026 06:26:29 PM | 06 | G25-0472 | 945-555-0123 | VM | 49 |
| 35 | 05/11/2026 06:36:26 PM | 05 | G25-0134 | 972-555-0195 | NA | 30 |
| 36 | 05/11/2026 07:35:49 PM | 12 | G25-0086 | 817-555-0198 | NA | 24 |
| 37 | 05/11/2026 08:13:41 PM | 10 | G25-0217 | 214-555-0106 | NA | 27 |
| 38 | 05/12/2026 04:10:22 PM | 06 | G25-0614 | 214-555-0167 | NA | 22 |
| 39 | 05/12/2026 04:10:28 PM | 03 | G25-0302 | 945-555-0199 | NA | 23 |
| 40 | 05/12/2026 04:43:23 PM | 06 | G25-0722 | 469-555-0153 | NA | 23 |
| 41 | 05/12/2026 05:12:55 PM | 10 | G25-0523 | 682-555-0147 | NA | 25 |
| 42 | 05/12/2026 05:13:01 PM | 03 | G25-0233 | 469-555-0186 | VM | 49 |
| 43 | 05/12/2026 05:16:45 PM | 04 | G25-0715 | 972-555-0194 | VM | 39 |
| 44 | 05/12/2026 05:22:26 PM | 07 | G25-0076 | 682-555-0128 | BZ | 5 |
| 45 | 05/12/2026 05:24:14 PM | 01 | G25-0476 | 940-555-0130 | CB | 97 |
| 46 | 05/12/2026 05:32:51 PM | 03 | G25-0417 | 469-555-0109 | NA | 24 |
| 47 | 05/12/2026 05:35:11 PM | 11 | G25-0247 | 214-555-0163 | CB | 77 |
| 48 | 05/12/2026 05:35:34 PM | 05 | G25-0234 | 469-555-0111 | VM | 32 |
| 49 | 05/12/2026 05:49:04 PM | 11 | G25-0726 | 682-555-0199 | NA | 33 |
| 50 | 05/12/2026 05:52:27 PM | 10 | G25-0025 | 903-555-0149 | NA | 33 |
| 51 | 05/12/2026 06:03:44 PM | 01 | G25-0152 | 940-555-0138 | VM | 35 |
| 52 | 05/12/2026 06:10:21 PM | 03 | G25-0331 | 682-555-0174 | VM | 31 |
| 53 | 05/12/2026 06:11:53 PM | 06 | G25-0496 | 214-555-0171 | VM | 34 |
| 54 | 05/12/2026 06:28:20 PM | 07 | G25-0554 | 682-555-0150 | VM | 56 |
| 55 | 05/12/2026 06:45:00 PM | 05 | G25-0178 | 972-555-0146 | VM | 49 |
| 56 | 05/12/2026 06:45:57 PM | 02 | G25-0088 | 945-555-0116 | NA | 33 |
| 57 | 05/12/2026 06:53:25 PM | 10 | G25-0372 | 682-555-0176 | NA | 33 |
| 58 | 05/12/2026 06:55:59 PM | 09 | G25-0564 | 903-555-0139 | NA | 26 |
| 59 | 05/12/2026 07:57:15 PM | 07 | G25-0440 | 972-555-0198 | NA | 23 |

… (1,200 more rows in the original file)

## phone\_export\_20260630.xlsx

[Open the file](inputs/phone_export_20260630.xlsx) · Excel workbook, 29 KB

**Sheet: DATA**

| IVNO | CASEID | CALLER | IVSTART | IVEND | LANG | STATUS | QA1 | QA2 | QA3 | QA3HRS | QA4 | QA4WHY | QA5 | QA6 | QA7\_1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3001 | G25-0377 | 07 | 2026-05-11 16:48 | 2026-05-11 17:00 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3002 | G25-0196 | 07 | 2026-05-13 16:54 | 2026-05-13 17:05 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3003 | G25-0651 | 11 | 2026-05-14 16:30 | 2026-05-14 16:31 | E | 2 | 1 |   |   |   |   |   |   |   |   |
| 3004 | G25-0722 | 02 | 2026-05-14 17:10 | 2026-05-14 17:23 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3005 | G25-0701 | 06 | 2026-05-14 17:15 | 2026-05-14 17:28 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3006 | G25-0283 | 05 | 2026-05-15 16:33 | 2026-05-15 16:42 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3007 | G25-0039 | 05 | 2026-05-15 17:23 | 2026-05-15 17:35 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3008 | G25-0472 | 08 | 2026-05-15 20:30 | 2026-05-15 20:40 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3009 | G25-0014 | 12 | 2026-05-16 10:50 | 2026-05-16 11:02 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3010 | G25-0193 | 08 | 2026-05-16 12:27 | 2026-05-16 12:37 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3011 | G25-0730 | 10 | 2026-05-16 12:42 | 2026-05-16 12:55 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3012 | G25-0025 | 04 | 2026-05-18 17:09 | 2026-05-18 17:22 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3013 | G25-0156 | 06 | 2026-05-18 17:14 | 2026-05-18 17:26 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3014 | G25-0102 | 11 | 2026-05-18 20:08 | 2026-05-18 20:18 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3015 | G25-0535 | 01 | 2026-05-19 16:43 | 2026-05-19 16:48 | E | 1 | 4 | 5 | 5 |   | 5 |   |   | 5 |   |
| 3016 | G25-0498 | 08 | 2026-05-19 17:28 | 2026-05-19 17:32 | E | 1 | 4 | 5 | 5 |   | 5 |   |   | 5 |   |
| 3017 | G25-0423 | 06 | 2026-05-19 20:42 | 2026-05-19 20:53 | E | 1 | 1 | 5 | 5 |   | 1 | 4 |   |   |   |
| 3018 | G25-0116 | 01 | 2026-05-20 16:46 | 2026-05-20 17:01 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3019 | G25-0635 | 12 | 2026-05-20 16:57 | 2026-05-20 17:00 | E | 1 | 6 | 5 | 5 |   | 5 |   |   | 5 |   |
| 3020 | G25-0312 | 03 | 2026-05-20 16:59 | 2026-05-20 17:12 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3021 | G25-0620 | 05 | 2026-05-20 17:23 | 2026-05-20 17:34 | E | 1 | 2 | 1 |   |   |   |   |   |   |   |
| 3022 | G25-0351 | 02 | 2026-05-20 17:34 | 2026-05-20 17:48 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3023 | G25-0625 | 08 | 2026-05-21 16:52 | 2026-05-21 17:03 | E | 1 | 2 | 1 |   |   |   |   |   |   |   |
| 3024 | G25-0587 | 05 | 2026-05-21 17:08 | 2026-05-21 17:21 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3025 | G25-0733 | 04 | 2026-05-22 19:14 | 2026-05-22 19:27 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3026 | G25-0444 | 10 | 2026-05-22 20:07 | 2026-05-22 20:18 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3027 | G25-0422 | 12 | 2026-05-23 10:37 | 2026-05-23 10:52 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3028 | G25-0168 | 08 | 2026-05-23 11:52 | 2026-05-23 11:57 | E | 1 | 6 | 5 | 5 |   | 5 |   |   | 5 |   |
| 3029 | G25-0641 | 10 | 2026-05-26 17:28 | 2026-05-26 17:36 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3030 | G25-0468 | 06 | 2026-05-26 18:21 | 2026-05-26 18:34 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3031 | G25-0128 | 03 | 2026-05-27 18:31 | 2026-05-27 18:46 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3032 | G25-0723 | 11 | 2026-05-28 17:41 | 2026-05-28 17:51 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3033 | G25-0573 | 09 | 2026-05-28 17:41 | 2026-05-28 17:56 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3034 | G25-0479 | 11 | 2026-05-28 17:54 | 2026-05-28 18:01 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3035 | G25-0720 | 10 | 2026-05-28 18:48 | 2026-05-28 18:57 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3036 | G25-0109 | 10 | 2026-05-28 20:18 | 2026-05-28 20:22 | E | 1 | 4 | 5 | 5 |   | 5 |   |   | 5 |   |
| 3037 | G25-0047 | 07 | 2026-05-29 16:09 | 2026-05-29 16:23 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3038 | G25-0709 | 02 | 2026-05-29 18:03 | 2026-05-29 18:14 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3039 | G25-0138 | 07 | 2026-05-29 18:11 | 2026-05-29 18:20 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3040 | G25-0083 | 10 | 2026-05-30 11:45 | 2026-05-30 11:55 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3041 | G25-0150 | 03 | 2026-06-01 18:18 | 2026-06-01 18:29 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3042 | G25-0714 | 05 | 2026-06-01 18:25 | 2026-06-01 18:39 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3043 | G25-0458 | 11 | 2026-06-01 19:04 | 2026-06-01 19:17 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3044 | G25-0409 | 02 | 2026-06-02 17:59 | 2026-06-02 18:13 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3045 | G25-0053 | 04 | 2026-06-02 18:13 | 2026-06-02 18:14 | E | 2 | 1 |   |   |   |   |   |   |   |   |
| 3046 | G25-0234 | 01 | 2026-06-03 17:15 | 2026-06-03 17:20 | E | 1 | 5 | 5 | 5 |   | 5 |   |   | 1 | 1 |
| 3047 | G25-0015 | 10 | 2026-06-03 19:01 | 2026-06-03 19:04 | E | 1 | 7 | 5 | 5 |   | 5 |   |   | 5 |   |
| 3048 | G25-0323 | 12 | 2026-06-04 16:52 | 2026-06-04 16:55 | E | 1 | 7 | 5 | 5 |   | 1 | 6 | 1 | 5 |   |
| 3049 | G25-0331 | 12 | 2026-06-04 17:28 | 2026-06-04 17:31 | E | 1 | 5 | 5 | 5 |   | 5 |   |   | 1 | 1 |
| 3050 | G25-0229 | 01 | 2026-06-04 17:58 | 2026-06-04 18:04 | E | 1 | 5 | 5 | 5 |   | 5 |   |   | 1 | 1 |
| 3051 | G25-0189 | 12 | 2026-06-04 18:58 | 2026-06-04 19:00 | E | 1 | 5 | 5 | 5 |   | 5 |   |   | 1 | 1 |
| 3052 | G25-0654 | 08 | 2026-06-04 19:20 | 2026-06-04 19:32 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3053 | G25-0702 | 01 | 2026-06-05 17:26 | 2026-06-05 17:40 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3054 | G25-0139 | 12 | 2026-06-05 17:58 | 2026-06-05 18:01 | E | 1 | 5 | 5 | 5 |   | 5 |   |   | 1 | 1 |
| 3055 | G25-0001 | 08 | 2026-06-05 18:31 | 2026-06-05 18:40 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3056 | G25-0570 | 10 | 2026-06-05 18:32 | 2026-06-05 18:46 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3057 | G25-0207 | 07 | 2026-06-05 18:33 | 2026-06-05 18:49 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3058 | G25-0272 | 10 | 2026-06-06 10:13 | 2026-06-06 10:21 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |
| 3059 | G25-0428 | 06 | 2026-06-06 13:01 | 2026-06-06 13:15 | E | 1 | 1 | 1 |   |   |   |   |   |   |   |

… (80 more rows and more columns in the original file)

**Sheet: LAYOUT**

| Variable | Description | Codes |
|---|---|---|
| IVNO | Interview number |   |
| CASEID | Case number from the completer frame |   |
| CALLER | Caller ID |   |
| IVSTART / IVEND | Interview screen opened / closed (system clock) |   |
| LANG | Language | E English, S Spanish |
| STATUS | Interview status | 1 complete, 2 break-off |
| QA1 | What doing now | 1 Working full time, 2 Working part time, 3 Military, 4 In school, 5 Looking for work, 6 Caring for family, 7 Something else |
| QA2 QA3 QA4 QA5 QA6 QA8 JnSUP QC4 | Yes/no items | 1 Yes, 5 No, 7 Refused, 8 Don't know |
| QA3HRS | Unpaid family work, hours that week | 997 Refused, 998 Don't know |
| QA4WHY | Reason away from job | 1 Vacation or break, 2 Own illness or injury, 3 New baby or family leave, 4 Bad weather, 5 Labor dispute, 6 Laid off, 7 New job had not started, 8 School or training, 9 Other |
| QA7\_1 - QA7\_7 | Job search methods (1 = mentioned) | \_1 Sent applications or resumes, \_2 Contacted an employer directly or interviewed, \_3 Employment agency, \_4 Asked friends or relatives, \_5 Looked at ads or postings, \_6 Took a class or training, \_7 Other |
| QA7OTH | Other method, text |   |
| QA8WHY | Reason could not start | 1 Own temporary illness, 2 School, 3 Family or child care, 4 Other |
| QB1 | Number of jobs |   |
| JnEMP JnTITLE JnDUTY | Employer, title, duties as given (n = 1, 2) |   |
| JnSTART | Job start | YYYYMM |
| JnHRS | Usual hours per week | 997 Refused, 998 Don't know |
| JnPAY | Pay before taxes, tips and overtime | 9999997 Refused, 9999998 Don't know |
| JnPER | Pay period | 1 Hour, 2 Week, 3 Two weeks, 4 Twice a month, 5 Month, 6 Year, 9 Not recorded |
| JnSUPPCT | Percent of time supervising |   |
| JnREL | Relation of job to program | 1 Not at all related, 2 Slightly, 3 Moderately, 4 Very closely related |
| QC2 | Satisfaction with program | 1 Very dissatisfied, 2 Dissatisfied, 3 Neither, 4 Satisfied, 5 Very satisfied |
| QC3 | One thing the college could have done |   |
| NOTES | Caller notes |   |

## program\_occupation\_match.xlsx

[Open the file](inputs/program_occupation_match.xlsx) · Excel workbook, 14 KB

**Sheet: Match**

| PROGRAM\_CIP | PROGRAM\_NAME | SOC\_2018 | SOC\_TITLE |
|---|---|---|---|
| 11.0201 | Computer Programming | 15-1242 | Database Administrators |
| 11.0201 | Computer Programming | 15-1251 | Computer Programmers |
| 11.0201 | Computer Programming | 15-1252 | Software Developers |
| 11.0201 | Computer Programming | 15-1253 | Software Quality Assurance Analysts and Testers |
| 11.0201 | Computer Programming | 15-1254 | Web Developers |
| 11.0901 | Network Systems | 15-1231 | Computer Network Support Specialists |
| 11.0901 | Network Systems | 15-1232 | Computer User Support Specialists |
| 11.0901 | Network Systems | 15-1241 | Computer Network Architects |
| 11.0901 | Network Systems | 15-1244 | Network and Computer Systems Administrators |
| 11.0901 | Network Systems | 49-2022 | Telecommunications Equipment Installers and Repairers, Except Line Installers |
| 11.1003 | Cybersecurity | 15-1212 | Information Security Analysts |
| 11.1003 | Cybersecurity | 15-1231 | Computer Network Support Specialists |
| 11.1003 | Cybersecurity | 15-1241 | Computer Network Architects |
| 11.1003 | Cybersecurity | 15-1244 | Network and Computer Systems Administrators |
| 12.0503 | Culinary Arts | 11-9051 | Food Service Managers |
| 12.0503 | Culinary Arts | 35-1011 | Chefs and Head Cooks |
| 12.0503 | Culinary Arts | 35-1012 | First-Line Supervisors of Food Preparation and Serving Workers |
| 12.0503 | Culinary Arts | 35-2012 | Cooks, Institution and Cafeteria |
| 12.0503 | Culinary Arts | 35-2014 | Cooks, Restaurant |
| 12.0503 | Culinary Arts | 51-3011 | Bakers |
| 13.1210 | Early Childhood Education | 11-9031 | Education and Childcare Administrators, Preschool and Daycare |
| 13.1210 | Early Childhood Education | 25-2011 | Preschool Teachers, Except Special Education |
| 13.1210 | Early Childhood Education | 25-9042 | Teaching Assistants, Preschool, Elementary, Middle, and Secondary School, Except Special Education |
| 13.1210 | Early Childhood Education | 39-9011 | Childcare Workers |
| 15.1301 | Drafting and Design Technology | 17-3011 | Architectural and Civil Drafters |
| 15.1301 | Drafting and Design Technology | 17-3012 | Electrical and Electronics Drafters |
| 15.1301 | Drafting and Design Technology | 17-3013 | Mechanical Drafters |
| 15.1301 | Drafting and Design Technology | 17-3019 | Drafters, All Other |
| 15.1301 | Drafting and Design Technology | 17-3031 | Surveying and Mapping Technicians |
| 22.0302 | Paralegal Studies | 23-2011 | Paralegals and Legal Assistants |
| 22.0302 | Paralegal Studies | 23-2093 | Title Examiners, Abstractors, and Searchers |
| 22.0302 | Paralegal Studies | 43-6012 | Legal Secretaries and Administrative Assistants |
| 43.0107 | Criminal Justice | 33-1011 | First-Line Supervisors of Correctional Officers |
| 43.0107 | Criminal Justice | 33-1012 | First-Line Supervisors of Police and Detectives |
| 43.0107 | Criminal Justice | 33-3011 | Bailiffs |
| 43.0107 | Criminal Justice | 33-3012 | Correctional Officers and Jailers |
| 43.0107 | Criminal Justice | 33-3051 | Police and Sheriff's Patrol Officers |
| 43.0107 | Criminal Justice | 33-9032 | Security Guards |
| 43.0107 | Criminal Justice | 43-5031 | Public Safety Telecommunicators |
| 46.0302 | Electrical Technology | 47-1011 | First-Line Supervisors of Construction Trades and Extraction Workers |
| 46.0302 | Electrical Technology | 47-2111 | Electricians |
| 46.0302 | Electrical Technology | 47-2231 | Solar Photovoltaic Installers |
| 46.0302 | Electrical Technology | 47-3013 | Helpers--Electricians |
| 46.0302 | Electrical Technology | 49-2098 | Security and Fire Alarm Systems Installers |
| 46.0302 | Electrical Technology | 49-9051 | Electrical Power-Line Installers and Repairers |
| 47.0201 | HVAC and Refrigeration | 49-1011 | First-Line Supervisors of Mechanics, Installers, and Repairers |
| 47.0201 | HVAC and Refrigeration | 49-9021 | Heating, Air Conditioning, and Refrigeration Mechanics and Installers |
| 47.0201 | HVAC and Refrigeration | 49-9098 | Helpers--Installation, Maintenance, and Repair Workers |
| 47.0604 | Automotive Technology | 49-1011 | First-Line Supervisors of Mechanics, Installers, and Repairers |
| 47.0604 | Automotive Technology | 49-3021 | Automotive Body and Related Repairers |
| 47.0604 | Automotive Technology | 49-3023 | Automotive Service Technicians and Mechanics |
| 47.0604 | Automotive Technology | 49-3031 | Bus and Truck Mechanics and Diesel Engine Specialists |
| 47.0604 | Automotive Technology | 49-3093 | Tire Repairers and Changers |
| 48.0501 | Precision Machining | 49-9041 | Industrial Machinery Mechanics |
| 48.0501 | Precision Machining | 51-1011 | First-Line Supervisors of Production and Operating Workers |
| 48.0501 | Precision Machining | 51-4041 | Machinists |
| 48.0501 | Precision Machining | 51-9061 | Inspectors, Testers, Sorters, Samplers, and Weighers |
| 48.0501 | Precision Machining | 51-9161 | Computer Numerically Controlled Tool Operators |
| 48.0501 | Precision Machining | 51-9162 | Computer Numerically Controlled Tool Programmers |

… (29 more rows in the original file)

**Sheet: SOC titles**

| SOC\_2018 | SOC\_TITLE |
|---|---|
| 11-1021 | General and Operations Managers |
| 11-2021 | Marketing Managers |
| 11-2022 | Sales Managers |
| 11-3012 | Administrative Services Managers |
| 11-3021 | Computer and Information Systems Managers |
| 11-3031 | Financial Managers |
| 11-3051 | Industrial Production Managers |
| 11-3071 | Transportation, Storage, and Distribution Managers |
| 11-3121 | Human Resources Managers |
| 11-9021 | Construction Managers |
| 11-9031 | Education and Childcare Administrators, Preschool and Daycare |
| 11-9032 | Education Administrators, Kindergarten through Secondary |
| 11-9051 | Food Service Managers |
| 11-9111 | Medical and Health Services Managers |
| 11-9141 | Property, Real Estate, and Community Association Managers |
| 11-9151 | Social and Community Service Managers |
| 13-1031 | Claims Adjusters, Examiners, and Investigators |
| 13-1032 | Insurance Appraisers, Auto Damage |
| 13-1041 | Compliance Officers |
| 13-1051 | Cost Estimators |
| 13-1071 | Human Resources Specialists |
| 13-1082 | Project Management Specialists |
| 13-1111 | Management Analysts |
| 13-1151 | Training and Development Specialists |
| 13-1161 | Market Research Analysts and Marketing Specialists |
| 13-2011 | Accountants and Auditors |
| 13-2072 | Loan Officers |
| 13-2082 | Tax Preparers |
| 15-1211 | Computer Systems Analysts |
| 15-1212 | Information Security Analysts |
| 15-1231 | Computer Network Support Specialists |
| 15-1232 | Computer User Support Specialists |
| 15-1241 | Computer Network Architects |
| 15-1242 | Database Administrators |
| 15-1244 | Network and Computer Systems Administrators |
| 15-1251 | Computer Programmers |
| 15-1252 | Software Developers |
| 15-1253 | Software Quality Assurance Analysts and Testers |
| 15-1254 | Web Developers |
| 15-1255 | Web and Digital Interface Designers |
| 15-2051 | Data Scientists |
| 17-3011 | Architectural and Civil Drafters |
| 17-3012 | Electrical and Electronics Drafters |
| 17-3013 | Mechanical Drafters |
| 17-3019 | Drafters, All Other |
| 17-3022 | Civil Engineering Technologists and Technicians |
| 17-3023 | Electrical and Electronic Engineering Technologists and Technicians |
| 17-3026 | Industrial Engineering Technologists and Technicians |
| 17-3027 | Mechanical Engineering Technologists and Technicians |
| 17-3031 | Surveying and Mapping Technicians |
| 21-1093 | Social and Human Service Assistants |
| 23-2011 | Paralegals and Legal Assistants |
| 23-2093 | Title Examiners, Abstractors, and Searchers |
| 25-1072 | Nursing Instructors and Teachers, Postsecondary |
| 25-1194 | Career/Technical Education Teachers, Postsecondary |
| 25-2011 | Preschool Teachers, Except Special Education |
| 25-2012 | Kindergarten Teachers, Except Special Education |
| 25-2021 | Elementary School Teachers, Except Special Education |
| 25-2022 | Middle School Teachers, Except Special and Career/Technical Education |

… (138 more rows in the original file)

## web\_export\_20260629.csv

[Open the file](inputs/web_export_20260629.csv) · CSV table, 59 KB

| StartDate | EndDate | Status | Progress | Duration (in seconds) | Finished | RecordedDate | ResponseId | DistributionChannel | UserLanguage | CASEID | A1 | A2 | A3 | A3H | A4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| StartDate | EndDate | Status | Progress | Duration (in seconds) | Finished | RecordedDate | ResponseId | DistributionChannel | UserLanguage | CASEID | Which best describes what you are doing now? | During the week of April 12-18, 2026, did you do ANY work for pay or profit? | That week, did you do any unpaid work in a business or farm owned by a family member? | How many hours of unpaid family work that week? | That week, did you have a job or business you were away from? |
| {"ImportId": "startDate"} | {"ImportId": "endDate"} | {"ImportId": "status"} | {"ImportId": "progress"} | {"ImportId": "duration (in seconds)"} | {"ImportId": "finished"} | {"ImportId": "recordedDate"} | {"ImportId": "responseId"} | {"ImportId": "distributionChannel"} | {"ImportId": "userLanguage"} | {"ImportId": "cASEID"} | {"ImportId": "QID\_A1"} | {"ImportId": "QID\_A2"} | {"ImportId": "QID\_A3"} | {"ImportId": "QID\_A3H"} | {"ImportId": "QID\_A4"} |
| 2026-04-20 07:38:37 | 2026-04-20 07:47:14 | 0 | 100 | 517 | 1 | 2026-04-20 07:47:14 | R\_Q5fpXF7RXUFYwwg | email | EN | G25-0530 | 2 | 1 |   |   |   |
| 2026-04-20 07:53:39 | 2026-04-20 08:04:28 | 0 | 100 | 649 | 1 | 2026-04-20 08:04:28 | R\_sCM7D3EZ9dV3kax | email | EN | G25-0585 | 2 | 1 |   |   |   |
| 2026-04-20 09:26:14 | 2026-04-20 09:40:57 | 0 | 100 | 883 | 1 | 2026-04-20 09:40:57 | R\_Sab89yRqFEi8qAv | email | EN | G25-0370 | 1 | 1 |   |   |   |
| 2026-04-20 13:50:16 | 2026-04-20 14:08:08 | 0 | 100 | 1072 | 1 | 2026-04-20 14:08:08 | R\_tRC2UZ6cSMwinV7 | email | EN | G25-0562 | 2 | 1 |   |   |   |
| 2026-04-20 16:24:46 | 2026-04-20 16:30:43 | 0 | 100 | 357 | 1 | 2026-04-20 16:30:43 | R\_6snm87z4EwdpNWE | email | EN | G25-0255 | 1 | 1 |   |   |   |
| 2026-04-20 16:59:07 | 2026-04-20 17:08:48 | 0 | 100 | 581 | 1 | 2026-04-20 17:08:48 | R\_nFj6VJ6Pe2PkQzy | email | EN | G25-0639 | 2 | 1 |   |   |   |
| 2026-04-20 17:12:41 | 2026-04-20 17:18:10 | 0 | 100 | 329 | 1 | 2026-04-20 17:18:10 | R\_71TsoSxVAaPJRUF | email | EN | G25-0042 | 5 | 2 | 2 |   | 2 |
| 2026-04-20 17:20:14 | 2026-04-20 17:33:06 | 0 | 100 | 772 | 1 | 2026-04-20 17:33:06 | R\_Sp4GB15iRWwZNha | email | EN | G25-0515 | 1 | 1 |   |   |   |
| 2026-04-20 17:24:22 | 2026-04-20 17:33:31 | 0 | 100 | 549 | 1 | 2026-04-20 17:33:31 | R\_S17Q4QVRkCivu1n | email | EN | G25-0668 | 2 | 1 |   |   |   |
| 2026-04-20 19:10:51 | 2026-04-20 19:25:20 | 0 | 100 | 869 | 1 | 2026-04-20 19:25:20 | R\_cYMLcGmXPvsY6h7 | email | EN | G25-0638 | 1 | 1 |   |   |   |
| 2026-04-20 19:22:32 | 2026-04-20 19:31:19 | 0 | 100 | 527 | 1 | 2026-04-20 19:31:19 | R\_BTQp8fiTybBUNbJ | email | EN | G25-0070 | 1 | 2 | 2 |   | 1 |
| 2026-04-20 21:58:56 | 2026-04-20 22:11:07 | 0 | 100 | 731 | 1 | 2026-04-20 22:11:07 | R\_8T0BAceCeELUAVE | email | EN | G25-0165 | 1 | 1 |   |   |   |
| 2026-04-20 21:59:33 | 2026-04-20 22:14:00 | 0 | 100 | 867 | 1 | 2026-04-20 22:14:00 | R\_F3NMU4nYFY0KbDx | email | EN | G25-0669 | 1 | 1 |   |   |   |
| 2026-04-21 08:40:34 | 2026-04-21 08:49:47 | 0 | 100 | 553 | 1 | 2026-04-21 08:49:47 | R\_SRBA4gd0gZG4zQ4 | email | EN | G25-0367 | 1 | 1 |   |   |   |
| 2026-04-21 09:24:09 | 2026-04-21 09:36:00 | 0 | 100 | 711 | 1 | 2026-04-21 09:36:00 | R\_a1aRu40QhdcU85n | email | EN | G25-0321 | 1 | 1 |   |   |   |
| 2026-04-21 10:01:46 | 2026-04-21 10:17:38 | 0 | 100 | 952 | 1 | 2026-04-21 10:17:38 | R\_j8bjMJLmtgN0309 | email | EN | G25-0624 | 2 | 1 |   |   |   |
| 2026-04-21 10:45:50 | 2026-04-21 10:50:09 | 0 | 100 | 259 | 1 | 2026-04-21 10:50:09 | R\_gMXae1ptzUVFdFV | email | EN | G25-0501 | 7 | 2 | 2 |   | 2 |
| 2026-04-21 11:30:33 | 2026-04-21 11:32:47 | 0 | 42 | 134 | 0 | 2026-04-28 11:32:47 | R\_FewZWAoikV5WcY5 | email | EN | G25-0528 | 1 | 1 |   |   |   |
| 2026-04-21 11:59:49 | 2026-04-21 12:15:52 | 0 | 100 | 963 | 1 | 2026-04-21 12:15:52 | R\_8qKbLWYZNZGMfvg | email | EN | G25-0078 | 1 | 1 |   |   |   |
| 2026-04-21 16:36:05 | 2026-04-21 16:38:16 | 0 | 42 | 131 | 0 | 2026-04-28 16:38:16 | R\_04JrcWyn6pnG5q8 | email | EN | G25-0256 | 1 | 1 |   |   |   |
| 2026-04-21 17:24:13 | 2026-04-21 17:28:30 | 0 | 100 | 257 | 1 | 2026-04-21 17:28:30 | R\_kH2K2cwAq7TTWry | email | EN | G25-0430 | 6 | 2 | 2 |   | 2 |
| 2026-04-21 19:00:08 | 2026-04-21 19:16:58 | 0 | 100 | 1010 | 1 | 2026-04-21 19:16:58 | R\_6A9kov5wEafvh0X | email | EN | G25-0477 | 1 | 1 |   |   |   |
| 2026-04-21 19:36:59 | 2026-04-21 19:45:51 | 0 | 100 | 532 | 1 | 2026-04-21 19:45:51 | R\_jbSPgFgcZSZLhev | email | EN | G25-0036 | 1 | 1 |   |   |   |
| 2026-04-21 20:21:50 | 2026-04-21 20:32:23 | 0 | 100 | 633 | 1 | 2026-04-21 20:32:23 | R\_3CiXCSd9u1o3FhY | email | EN | G25-0019 | 1 | 1 |   |   |   |
| 2026-04-21 20:53:18 | 2026-04-21 21:00:08 | 0 | 100 | 410 | 1 | 2026-04-21 21:00:08 | R\_KqsYpbGK6r3CDSb | email | EN | G25-0416 | 6 | 2 | 2 |   | 2 |
| 2026-04-21 21:10:21 | 2026-04-21 21:15:26 | 0 | 100 | 305 | 1 | 2026-04-21 21:15:26 | R\_KYftCEJe8twaXkj | email | EN | G25-0436 | 4 | 2 | 2 |   | 2 |
| 2026-04-22 07:30:09 | 2026-04-22 07:46:22 | 0 | 100 | 973 | 1 | 2026-04-22 07:46:22 | R\_35WnEHWc33JLCg3 | email | EN | G25-0464 | 1 | 1 |   |   |   |
| 2026-04-22 11:24:57 | 2026-04-22 11:40:39 | 0 | 100 | 942 | 1 | 2026-04-22 11:40:39 | R\_T64iMaQQZ8B2nJt | email | EN | G25-0631 | 1 | 1 |   |   |   |
| 2026-04-22 12:01:53 | 2026-04-22 12:12:48 | 0 | 100 | 655 | 1 | 2026-04-22 12:12:48 | R\_GvRfhaxdrtbT3pt | email | EN | G25-0335 | 1 | 1 |   |   |   |
| 2026-04-22 12:04:32 | 2026-04-22 12:22:51 | 1 | 100 | 1099 | 1 | 2026-04-22 12:22:51 | R\_RdUVoQdt31YDtes | preview | EN | TEST01 | 1 | 1 |   |   |   |
| 2026-04-22 13:26:25 | 2026-04-22 13:32:04 | 0 | 100 | 339 | 1 | 2026-04-22 13:32:04 | R\_YSQTcEQ9MtkHiKG | email | EN | G25-0634 | 1 | 1 |   |   |   |
| 2026-04-22 17:47:44 | 2026-04-22 17:56:06 | 0 | 100 | 502 | 1 | 2026-04-22 17:56:06 | R\_5DkgUG7Q3C7Zb4K | email | EN | G25-0744 | 1 | 1 |   |   |   |
| 2026-04-22 19:07:12 | 2026-04-22 19:08:46 | 0 | 42 | 94 | 0 | 2026-04-29 19:08:46 | R\_GKWrJMgZwDVtyeo | email | EN | G25-0133 | 1 | 1 |   |   |   |
| 2026-04-22 19:56:56 | 2026-04-22 19:58:31 | 0 | 42 | 95 | 0 | 2026-04-29 19:58:31 | R\_5zcHhcfrqHpfbEe | email | EN | G25-0011 | 1 | 1 |   |   |   |
| 2026-04-22 20:52:28 | 2026-04-22 21:02:15 | 0 | 100 | 587 | 1 | 2026-04-22 21:02:15 | R\_ZXHaDfk4UHcC183 | email | EN | G25-0509 | 1 | 1 |   |   |   |
| 2026-04-22 21:27:12 | 2026-04-22 21:45:25 | 0 | 100 | 1093 | 1 | 2026-04-22 21:45:25 | R\_uiLFq2NPs87qzk2 | email | EN | G25-0043 | 1 | 1 |   |   |   |
| 2026-04-22 21:40:19 | 2026-04-22 21:47:42 | 0 | 100 | 443 | 1 | 2026-04-22 21:47:42 | R\_ntZkQZBw3YuEeEz | email | EN | G25-0242 | 1 | 1 |   |   |   |
| 2026-04-22 21:54:57 | 2026-04-22 22:01:15 | 0 | 100 | 378 | 1 | 2026-04-22 22:01:15 | R\_2fHs7pBEstRoBsJ | email | EN | G25-0677 | 6 | 2 | 2 |   | 2 |
| 2026-04-22 22:36:28 | 2026-04-22 22:48:40 | 0 | 100 | 732 | 1 | 2026-04-22 22:48:40 | R\_MHiuQ6YYVuTuPLM | email | EN | G25-0745 | 1 | 1 |   |   |   |
| 2026-04-22 22:41:37 | 2026-04-22 22:42:02 | 0 | 8 | 25 | 0 | 2026-04-29 22:42:02 | R\_b0tSiEdMufVVzP2 | email | EN | G25-0356 |   |   |   |   |   |
| 2026-04-23 08:44:52 | 2026-04-23 08:54:07 | 0 | 100 | 555 | 1 | 2026-04-23 08:54:07 | R\_05Z9EqJsrvMggtp | email | EN | G25-0487 | 1 | 1 |   |   |   |
| 2026-04-23 10:00:03 | 2026-04-23 10:10:59 | 0 | 100 | 656 | 1 | 2026-04-23 10:10:59 | R\_F0f9mmAQdcDWFtD | email | EN | G25-0187 | 1 | 1 |   |   |   |
| 2026-04-23 10:13:48 | 2026-04-23 10:28:02 | 0 | 100 | 854 | 1 | 2026-04-23 10:28:02 | R\_oCL1Ux0hoSgPTKe | email | EN | G25-0567 | 6 | 2 | 2 |   | 1 |
| 2026-04-23 12:02:56 | 2026-04-23 12:15:55 | 0 | 100 | 779 | 1 | 2026-04-23 12:15:55 | R\_FNya463Trs5aJ2o | email | EN | G25-0236 | 1 | 1 |   |   |   |
| 2026-04-23 12:21:57 | 2026-04-23 12:37:29 | 0 | 100 | 932 | 1 | 2026-04-23 12:37:29 | R\_rvz1ujtPSmC4Mab | email | EN | G25-0667 | 1 | 1 |   |   |   |
| 2026-04-23 14:25:01 | 2026-04-23 14:25:32 | 0 | 8 | 31 | 0 | 2026-04-30 14:25:32 | R\_PLbWHRuvBVy5riv | email | EN | G25-0435 |   |   |   |   |   |
| 2026-04-23 14:44:09 | 2026-04-23 14:54:23 | 0 | 100 | 614 | 1 | 2026-04-23 14:54:23 | R\_a6QxPHxTcnS6Mr1 | email | EN | G25-0016 | 1 | 1 |   |   |   |
| 2026-04-23 15:47:18 | 2026-04-23 15:52:01 | 0 | 100 | 283 | 1 | 2026-04-23 15:52:01 | R\_qsrWxMSrQ3YH4wS | email | EN | G25-0169 | 5 | 2 | 2 |   | 2 |
| 2026-04-23 18:37:17 | 2026-04-23 18:53:04 | 0 | 100 | 947 | 1 | 2026-04-23 18:53:04 | R\_Vk9yet6mFsjiH59 | email | EN | G25-0030 | 1 | 1 |   |   |   |
| 2026-04-23 19:34:42 | 2026-04-23 19:48:37 | 0 | 100 | 835 | 1 | 2026-04-23 19:48:37 | R\_qSk4aFqonqbMzWd | email | EN | G25-0597 | 1 | 1 |   |   |   |
| 2026-04-23 20:05:50 | 2026-04-23 20:19:30 | 0 | 100 | 820 | 1 | 2026-04-23 20:19:30 | R\_Ez0p8DJWn9ppvhb | email | EN | G25-0214 | 1 | 1 |   |   |   |
| 2026-04-23 20:48:42 | 2026-04-23 20:57:24 | 0 | 100 | 522 | 1 | 2026-04-23 20:57:24 | R\_nurFMyaeg6XoAvU | email | EN | G25-0488 | 1 | 2 | 2 |   | 1 |
| 2026-04-23 22:49:08 | 2026-04-23 23:07:09 | 0 | 100 | 1081 | 1 | 2026-04-23 23:07:09 | R\_5WX5uaQvuoRra1p | email | EN | G25-0414 | 1 | 1 |   |   |   |
| 2026-04-23 23:11:23 | 2026-04-23 23:18:01 | 0 | 100 | 398 | 1 | 2026-04-23 23:18:01 | R\_B6ocJdabJDXz1U2 | email | EN | G25-0325 | 1 | 1 |   |   |   |
| 2026-04-24 09:16:18 | 2026-04-24 09:28:59 | 0 | 100 | 761 | 1 | 2026-04-24 09:28:59 | R\_vWHQmmKnguzP171 | email | EN | G25-0522 | 3 | 1 |   |   |   |
| 2026-04-24 12:00:47 | 2026-04-24 12:06:58 | 0 | 100 | 371 | 1 | 2026-04-24 12:06:58 | R\_VtdZxeSm9kEyYNr | email | EN | G25-0419 | 1 | 1 |   |   |   |
| 2026-04-24 16:15:10 | 2026-04-24 16:24:22 | 0 | 100 | 552 | 1 | 2026-04-24 16:24:22 | R\_tYTKnpoArgtZzzy | email | EN | G25-0120 | 1 | 1 |   |   |   |

… (153 more rows and more columns in the original file)

## web\_survey\_change\_log.txt

[Open the file](inputs/web_survey_change_log.txt) · text, 1 KB

```
CTE25 WEB SURVEY - CHANGE LOG
Kept by: Lisa Rice, IR

2026-04-17  Preview links ready. Preview tests have Status = 1 in the export.
2026-04-20  v1 live 7:00 am. First email to all completers with a good address.
2026-04-28  First reminder (email).
2026-05-05  Text message reminder to non-responders with a cell number.
2026-05-21  v2 live 7:00 am. Changes:
            - Section B intro reworded. Was "the job or jobs you have now", now
              asks about jobs held the week of April 12-18.
            - B7 pay period: added "Twice a month". It shows 4th in the list but
              the export value is 6. Old values did not move.
            - C2 list order changed to match the phone script.
            - C4 (enrolled spring 2026) added.
            Anyone who had started v1 before the switch stayed in v1.
2026-06-01  Ran one live link test. CASEID G25-9999.
2026-06-04  Second text reminder.
2026-06-26  Closed 11:59 pm. Break-offs are recorded 7 days after last activity,
            so RecordedDate can be later than the close date.
2026-06-29  Export pulled: web_export_20260629.csv. Numeric values, one header row
            of names, one of question text, one of import IDs. Dates are Central.
            Re-pulled July 6 to pick up the last break-offs, same file name.
            Invitation links were one per CASEID, so people with two awards
            got two emails.
```
