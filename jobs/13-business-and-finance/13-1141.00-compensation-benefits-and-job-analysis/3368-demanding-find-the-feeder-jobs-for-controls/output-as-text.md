# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Controls\_Technician\_Study\_Analysis.xlsx

[Open the file](output/Controls_Technician_Study_Analysis.xlsx) · Excel workbook, 700 KB

**Sheet: Guide**

| Controls technician study JA-2026-03: analysis workbook |   |
|---|---|
| Supports the report to T. Dubois, April 2026. HR use: contains employee IDs and retirement dates. Do not pass on outside HR. |   |
| Sheet | What it holds |
| Start here | To follow a number: find it on Number\_trail, click the analysis cell, and trace the formula back to a D\_ sheet. D\_ sheets hold the source files unchanged. |
| Number\_trail | Each number in the report, live. |
| Assumptions | Every choice and input, with its source. Change the blue cells to test another view. |
| Data\_checks | Forms in, forms out, and where the files do not agree with each other. |
| S28\_check | Why one questionnaire session is set aside, and what it would have changed. |
| Task\_profiles | Question 1 and 2. Average importance of 64 tasks, by job, and for 2028. |
| Similarity | Question 2. Each job against the controls job, today and in 2028, and against every other job. |
| KSA\_profiles | Question 1. Average level of 32 knowledge, skill and ability items. |
| Training\_gap | Question 2 and 4. Weeks needed to reach the 2028 level, by job. This is the test that decides which jobs can feed the program. |
| Day\_one | Question 1. What must be brought and what is learned here. |
| Families\_map | Question 2. How the jobs group; the numbers behind the picture. |
| Robustness | Whether the answer holds with other cuts of the data. |
| Seat\_caps | Question 4. The 15 percent rule, by job and site. |
| Class\_plan | Question 4. The recommended plan, with checks. |
| Projection | Question 3. Seats, losses, hires and sign-offs by month, five cases. |
| Movement | Question 4. What happened to people who moved into the job before. |
| Source\_jobs | Question 4. The effect on the jobs trainees leave. |
| Region | Question 3. The outside market. |
| Entry\_rule | Question 4. Who the degree-or-card rule shuts out. |
| D\_ sheets | Source data. Gold headers mark columns we added. |
| Formulas are live. Resampling results, the family joining order and map positions (Robustness, Families\_map, three lines on S28\_check) are fixed values from a script, and are labeled as such. |   |
| Rates and shares carry decimals here; the report rounds to whole people and weeks. Parts may not add to totals for that reason. |   |
| 4410 is the controls technician job. "5230-W" and "5230-CR" are the Line Systems Operator job at Walthall and at Commerce Road. |   |
| Do not use the retirement columns to choose people. They are for head-count planning only. |   |

**Sheet: Number\_trail**

| Every number in the report, and where it comes from |   |   |   |   |
|---|---|---|---|---|
| Live links. Listed in the order they appear in the report. Values show at report rounding; click the cell name to go to the analysis. |   |   |   |   |
| Report | Number | Value | Analysis cell | Data behind it |
| Page 1 | Seats recommended | 15 | Class\_plan!F10 | Seat\_caps, D\_Roster, Assumptions |
| Page 1; Section 4 | Electrician seats in the plan | 7 | SUM(Class\_plan!F5:F7) | Seat\_caps, D\_Roster, Assumptions |
| Page 1; Section 4 | Walthall operator seats | 6 | Class\_plan!F9 | Seat\_caps, D\_Roster, Assumptions |
| Page 1; Section 4 | Instrument technician seats | 2 | Class\_plan!F8 | Seat\_caps, D\_Roster, Assumptions |
| Page 1; Email table; Section 3 | Vacant at end 2028, planning | 7.1639 | Projection!D5 | Assumptions, D\_Roster, D\_Separations, D\_Requisitions, Class\_plan |
| Page 1; Section 3 | Authorized seats at the end of 2028 | 45 | Projection!B5 | Assumptions, D\_Roster, D\_Separations, D\_Requisitions, Class\_plan |
| Page 1 | Class 1 seats | 6 | Class\_plan!C10 | Seat\_caps, D\_Roster, Assumptions |
| Page 1 | Class 2 seats | 5 | Class\_plan!D10 | Seat\_caps, D\_Roster, Assumptions |
| Page 1 | Class 3 seats | 4 | Class\_plan!E10 | Seat\_caps, D\_Roster, Assumptions |
| Page 1; Section 5 | Usable training weeks per trainee | 65 | Assumptions!B11 | See the source column there |
| Page 1; Section 2 | Instrument technician: training weeks to the 2028 job | 47.3611 | Training\_gap!G37 | KSA\_profiles, then D\_KSA and D\_Panel\_KSA |
| Page 1; Section 2 | Walthall operator: training weeks to the 2028 job | 52.756 | Training\_gap!H37 | KSA\_profiles, then D\_KSA and D\_Panel\_KSA |
| Page 1; Section 2; Section 5 | Electrician: training weeks to the 2028 job | 58.4438 | Training\_gap!F37 | KSA\_profiles, then D\_KSA and D\_Panel\_KSA |
| Page 1; Section 2 | Engineering technician: training weeks to the 2028 job | 78.8813 | Training\_gap!I37 | KSA\_profiles, then D\_KSA and D\_Panel\_KSA |
| Page 1; Email table; Section 2 | Packaging line mechanic: training weeks to the 2028 job | 102.444 | Training\_gap!L37 | KSA\_profiles, then D\_KSA and D\_Panel\_KSA |
| Page 1; Email table | Electrician seats the cap allows | 7 | Class\_plan!B19 | Seat\_caps, D\_Roster, Assumptions |
| Page 1; Section 1 | Seats left unused | 3 | Class\_plan!F15 | Seat\_caps, D\_Roster, Assumptions |
| Page 1; Email table; Section 4 | Electrician seats vacant now | 6 | Source\_jobs!B7 | D\_Roster, D\_Separations, D\_Requisitions, D\_Moves |
| Page 1; Email table; Section 4 | Electrician seats vacant end 2028, plan | 20.39 | Source\_jobs!B21 | D\_Roster, D\_Separations, D\_Requisitions, D\_Moves |
| Page 1; Email table | Electrician seats vacant end 2028, 18 electricians | 31.39 | Source\_jobs!B22 | D\_Roster, D\_Separations, D\_Requisitions, D\_Moves |
| Page 1; Section 3 | 4410 seats vacant now | 5 | Projection!B12 | Assumptions, D\_Roster, D\_Separations, D\_Requisitions, Class\_plan |
| Page 1; Email table | Highest vacant, planning | 13.9257 | Projection!E5 | Assumptions, D\_Roster, D\_Separations, D\_Requisitions, Class\_plan |
| Page 1; Section 3 | Trainees expected to sign off | 11.7857 | Class\_plan!F14 | Seat\_caps, D\_Roster, Assumptions |
| Email table | Share of filled electrician jobs 18 would take | 0.3103 | Class\_plan!B20 | Seat\_caps, D\_Roster, Assumptions |
| Email table | Electrician seats authorized | 64 | Source\_jobs!B6+Source\_jobs!B7 | D\_Roster, D\_Separations, D\_Requisitions, D\_Moves |
| Email table | Electrician openings per year in the region | 533 | Region!B28 | D\_Region, D\_Requisitions |
| Email table | Electrician apprentices who finish and stay | 137 | Region!B30 | D\_Region, D\_Requisitions |
| Email table | Qualified applicants per electrician posting | 1.7 | Region!G7 | D\_Region, D\_Requisitions |
| Email table | Electricians: days to fill from outside | 120.037 | Source\_jobs!B17 | D\_Roster, D\_Separations, D\_Requisitions, D\_Moves |
| Email table | Electrician jobs at the new plants | 70 | Region!B32 | D\_Region, D\_Requisitions |
| Email table; Section 5 | Removed: S-28 | 24 | Data\_checks!E19 | D\_Task |
| Email table | Minutes, S-28 | 28 | S28\_check!B6 | D\_Task, D\_KSA, D\_FieldLog |
| Email table | Minutes, average session | 82.8113 | S28\_check!B8 | D\_Task, D\_KSA, D\_FieldLog |
| Email table | Commerce Road mechanics outside S-28 | 10 | S28\_check!C5 | D\_Task, D\_KSA, D\_FieldLog |
| Email table | Commerce Road mechanic supervisors | 4 | S28\_check!D5 | D\_Task, D\_KSA, D\_FieldLog |
| Email table | Technicians signed off with neither degree nor card | 10 | Movement!C31 | D\_Moves, D\_Roster |
| Email table | Signed-off technicians | 30 | Movement!C34 | D\_Moves, D\_Roster |
| Email table | Months to sign-off, neither | 14.3857 | Movement!D31 | D\_Moves, D\_Roster |
| Email table | Months to sign-off, degree or card | 15.4468 | Movement!D32 | D\_Moves, D\_Roster |
| Email table | Walthall operators the rule shuts out | 40 | Entry\_rule!D5 | D\_Roster |
| Email table | Walthall operators | 44 | Entry\_rule!B5 | D\_Roster |
| Section 1 | Technical tasks that matter today | 14 | Similarity!G20 | Task\_profiles, then D\_Task and D\_Panel\_task |
| Section 1 | Technical tasks that matter in 2028 | 30 | Similarity!F20 | Task\_profiles, then D\_Task and D\_Panel\_task |
| Section 1 | Task T04 today: Troubleshoot and modify hardwired relay panels | 4.4074 | Task\_profiles!D8 | D\_Task, D\_Panel\_task |
| Section 1 | Task T04 in 2028 | 1.6667 | Task\_profiles!R8 | D\_Task, D\_Panel\_task |
| Section 1 | Task T03 today: Repair or replace motor starters, contactors and overloads | 4.3704 | Task\_profiles!D7 | D\_Task, D\_Panel\_task |
| Section 1 | Task T03 in 2028 | 2 | Task\_profiles!R7 | D\_Task, D\_Panel\_task |
| Section 1 | Task T01 today: Trace electrical faults on running lines using meters and schematics | 4.5926 | Task\_profiles!D5 | D\_Task, D\_Panel\_task |
| Section 1 | Task T01 in 2028 | 4 | Task\_profiles!R5 | D\_Task, D\_Panel\_task |
| Section 1 | Task T02 today: Replace failed sensors, limit switches and field wiring | 4.3704 | Task\_profiles!D6 | D\_Task, D\_Panel\_task |
| Section 1 | Task T02 in 2028 | 4.3333 | Task\_profiles!R6 | D\_Task, D\_Panel\_task |
| Section 1 | Task T08 today: Monitor PLC logic online to locate the cause of a stop | 3.8519 | Task\_profiles!D12 | D\_Task, D\_Panel\_task |
| Section 1 | Task T08 in 2028 | 4.7778 | Task\_profiles!R12 | D\_Task, D\_Panel\_task |
| Section 1 | Task T09 today: Edit PLC logic to correct a fault or add a device | 2.7407 | Task\_profiles!D13 | D\_Task, D\_Panel\_task |
| Section 1 | Task T09 in 2028 | 4.1111 | Task\_profiles!R13 | D\_Task, D\_Panel\_task |
| Section 1 | Task T13 today: Download, back up and compare controller programs | 1.963 | Task\_profiles!D17 | D\_Task, D\_Panel\_task |
| Section 1 | Task T13 in 2028 | 4 | Task\_profiles!R17 | D\_Task, D\_Panel\_task |

… (110 more rows in the original file)

**Sheet: Assumptions**

| Assumptions and inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on yellow = an input you can change. Everything downstream recalculates. |   |   |   |   |   |   |
| General | Value |   |   |   |   | Where it comes from |
| Planning horizon start (roster date), label only | April 1, 2026 |   |   |   |   | Roster |
| Minimum months in job to keep an incumbent form | 6 |   |   |   |   | Charter |
| Questionnaire session set aside | S-28 |   |   |   |   | Our judgment; evidence on S28\_check. Clear this cell to see the results with the session put back in |
| Count date | 2026-04-01 |   |   |   |   | Roster |
| Planning horizon | 2028-12-31 |   |   |   |   | Charter |
| Horizon in years | 2.7543 |   |   |   |   | Calculated |
| Usable training weeks per trainee in an 18-month class | 65 |   |   |   |   | 2028 panel, About sheet |
| Share of filled seats allowed in the program, by job and site | 0.15 |   |   |   |   | Charter |
| Yearly rate of retiring once eligible | 0.6691 |   |   |   |   | Calculated: retirements at or after eligibility, 2021-2025, divided by years people spent eligible, all 13 jobs. 4410 alone is 5 retirements, too few to use |
| Seats to keep one more person on shift around the clock | 4 |   |   |   |   | Charter: four rotating crews. No extra allowed for vacation, sickness or training. Five would be safer; see Projection note |
| Shifts at Commerce Road | 2 |   |   |   |   | Charter |
| Seats per class, at most | 6 |   |   |   |   | Charter |
| Month the Commerce Road day-shift seat goes | 2028-01-01 |   |   |   |   | Roadmap: Lines 2 and 3 shut down in December 2027, so the seat is counted as gone from the next month |
| Cases for the 4410 projection | Planning | Low | High | Planning, postings kept open | Outside hires only | Where it comes from |
| Yearly rate of leaving for reasons other than retirement | 0.0645 | 0.08 | 0.0242 | 0.0645 | 0.0645 | Planning: 10 leavers in 5 years on 31 people. 7 of the 10 left in 2021, so the High case uses 2022-2025 only. Low is a judgment |
| External hires per year, 2026 | 2.6 | 1.4 | 2.6 | 2.6 | 2.6 | Planning: 13 external fills in 5 years. Low: only 7 people hired straight into 4410 since 2021 are still on the roster |
| External hires per year, 2027 and 2028, as a share of 2026 | 0.75 | 1 | 1 | 0.75 | 0.75 | Judgment: two new plants plan to hire 110 technicians from the same pool between late 2026 and the end of 2028 |
| Share of trainees who sign off and stay | 0.7857 | 0.65 | 1 | 0.7857 | 0 | Planning: 11 of the 14 people who moved into 4410 in 2021-2025 signed off; 3 went back. Low is a judgment |
| Net moves into 4410 by ordinary posting, per year | 0 | 0 | 0 | 2.2 | 0 | Planning assumes the program replaces posting, because it draws on the same people. The fourth case keeps the past net rate on top of the program. The last case has no program and no postings |
| Roadmap change to authorized 4410 seats | Month | People on shift | Seats each | Seats |   | Where it comes from |
| Walthall Lines 8 and 9 start | 2027-02-01 | 1 | 4 | 4 |   | Roadmap table 3: one more technician on shift at all hours |
| Commerce Road Line 4 rebuild | 2027-08-01 | 1 | 2 | 2 |   | Roadmap: one more on each of the two shifts |
| Commerce Road Lines 2 and 3 shut | 2028-01-01 | -1 | 1 | -1 |   | Roadmap: one day-shift seat no longer needed |
| Bellwood PM2 drives and controls | 2028-04-01 | 1 | 4 | 4 |   | Roadmap: one more technician on shift at all hours |
| Net change in authorized seats |   |   |   | 9 |   |   |

**Sheet: Data\_checks**

| Questionnaire forms: what came in, what came out, and checks on the other files |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A. Forms by job |   |   |   |   |   |   |   |   |
| Job | Incumbent forms in | Under 6 months | Verification item | Session S-28 | Incumbent forms kept | Supervisor forms | Filled seats Apr 1 | Comment |
| Controls and Automation Technician (4410) | 29 | 1 | 1 | 0 | 27 | 5 | 31 |   |
| Industrial Electrician (4320) | 46 | 1 | 1 | 0 | 44 | 5 | 58 |   |
| Instrument and Calibration Technician (4330) | 18 | 0 | 0 | 0 | 18 | 3 | 22 |   |
| Line Systems Operator, Walthall (5230-W) | 29 | 0 | 1 | 0 | 28 | 3 | 44 |   |
| Engineering Technician (4510) | 11 | 0 | 0 | 0 | 11 | 2 | 14 |   |
| Plant Systems Support Specialist (6120) | 13 | 0 | 0 | 0 | 13 | 2 | 17 |   |
| Powerhouse Operator (5160) | 20 | 0 | 1 | 0 | 19 | 2 | 28 |   |
| Packaging Line Mechanic (4315) | 53 | 1 | 0 | 24 | 28 | 6 | 84 | Commerce Road is down to 10 of 52 mechanics after S-28 comes out; 18 at Walthall and 4 Commerce Road supervisors agree with them |
| Stock Preparation Control Operator (5140) | 24 | 0 | 0 | 0 | 24 | 2 | 36 |   |
| Millwright / Maintenance Mechanic (4310) | 65 | 0 | 3 | 0 | 62 | 6 | 118 |   |
| Paper Machine Operator (5110) | 54 | 2 | 2 | 0 | 50 | 4 | 96 |   |
| Machinist (4350) | 12 | 0 | 0 | 0 | 12 | 2 | 15 |   |
| Line Systems Operator, Commerce Road (5230-CR) | 54 | 3 | 3 | 0 | 48 | 4 | 82 |   |
| Quality Inspector (5310) | 32 | 1 | 1 | 0 | 30 | 3 | 47 |   |
| Total | 460 | 9 | 13 | 24 | 414 | 49 | 692 |   |
| No form falls under two exclusion rules, so the three exclusion columns add up to the forms removed. Profiles use kept incumbent forms only; supervisor forms are the cross-check (Robustness). |   |   |   |   |   |   |   |   |
| B. Other checks on the files |   |   |   |   |   |   |   |   |
| Check | Result |   |   |   |   |   |   | What was done |
| People on the roster, 13 jobs | 692 |   |   |   |   |   |   | Matches the charter table by job and site |
| Authorized 4410 seats less filled seats | 5 |   |   |   |   |   |   | Five vacant seats. Authorized seats are in the roster file, Authorized sheet (36) |
| External fills of 4410 recorded, 2021-2025 | 13 |   |   |   |   |   |   | Requisitions file |
| People hired straight into 4410 since January 2021 still on the roster | 7 |   |   |   |   |   |   | The other six fills are not on the April 1 roster. Some will have left, but not all can be matched: Commerce Road shows 5 external fills and 1 such person. Jean Murphy should check. The Low case uses the smaller figure |
| External fills of 4410 at Commerce Road | 5 |   |   |   |   |   |   | See above |
| Moves into 4410 in the moves file | 14 |   |   |   |   |   |   | The requisitions file shows 11 internal fills. The 3 people let in by waiver explain the difference |
| Retirements before the full-pension date, 2021-2025 | 6 |   |   |   |   |   |   | Left out of the yearly retirement rate |
| Outlook sheet: do openings equal growth + exits + moves? | Yes |   |   |   |   |   |   | Within rounding on all 29 lines |
| 2019 study | Not used for seats |   |   |   |   |   |   | It left general tasks in, had no Walthall jobs (Line 6 opened October 2021), and about half its shared work was relay panels, starters and drives. Repeating its method on the 2026 forms gives nearly the same electrician figure (Similarity, column D) |

**Sheet: S28\_check**

| Session S-28 (24 Packaging Line Mechanic forms, Commerce Road, February 10): why it is set aside |   |   |   |   |   |
|---|---|---|---|---|---|
|   | S-28 | Other Commerce Road mechanics (S-22) | Commerce Road mechanic supervisors | Walthall mechanics | Controls technicians |
| Forms | 24 | 10 | 4 | 18 | 27 |
| Minutes the session took | 28 | 90 |   |   |   |
| Shortest of the other 52 supervised sessions, minutes | 70 |   |   |   |   |
| Average of all supervised sessions, minutes | 82.8113 |   |   |   |   |
| Run by | E. Parker | K. Drummond |   |   |   |
| Spread of answers within the session (fixed result) | 0.12 |   |   |   |   |
| Same, middle session of the rest (fixed result) | 0.66 |   |   |   |   |
| Same, next-lowest session (fixed result) | 0.41 |   |   |   |   |
| Average importance on tasks that tell the story |   |   |   |   |   |
| T01 Trace electrical faults on running lines using meters and schematics | 3.9583 | 1.4 | 2.25 | 1.6667 | 4.5926 |
| T04 Troubleshoot and modify hardwired relay panels | 4 | 1.2 | 1.75 | 1.4444 | 4.4074 |
| T08 Monitor PLC logic online to locate the cause of a stop | 4 | 1 | 1.25 | 0.5556 | 3.8519 |
| T09 Edit PLC logic to correct a fault or add a device | 3 | 0.2 | 0.25 | 0.2222 | 2.7407 |
| T10 Write and test new PLC routines for line changes | 4.0417 | 0.2 | 0.25 | 0.2222 | 2.7407 |
| T16 Recover a robot cell after a fault or collision | 3.9583 | 0.4 | 0.75 | 0.2778 | 1.3333 |
| T17 Teach or touch up robot positions and paths | 3 | 0.2 | 0 | 0.2778 | 0.3704 |
| T18 Write robot programs for new pack patterns | 2.9167 | 0.2 | 0.5 | 0.1111 | 0.7407 |
| T21 Set up and adjust vision cameras and code readers | 3 | 0.3 | 0.75 | 0.4444 | 1.037 |
| T25 Configure managed switches, addresses and device profiles | 3.9583 | 0.1 | 0.25 | 0.1111 | 1.963 |
| No Commerce Road line has a robot or a camera today (roadmap, table 2), yet S-28 rates robot recovery and camera work as important parts of the job. The other ten Commerce Road mechanics, their four supervisors and the Walthall mechanics all say otherwise. |   |   |   |   |   |
| What the session would change |   |   |   |   |   |
| Packaging Line Mechanic | With S-28 left in | With S-28 out (used) |   |   |   |
| Training weeks to the 2028 level | 63.0085 | 102.444 |   |   |   |
| Within the usable weeks? | Yes | No |   |   |   |
| Working: average level per KSA | All mechanics incl. S-28 | Weeks incl. S-28 | 2028 level | Weeks per point |   |
| K01 Electrical theory (AC/DC circuits, three-phase power) | 2.8269 | 2.4263 | 4.4444 | 1.5 |   |
| K02 Reading electrical schematics and ladder drawings | 3.4615 | 1.7607 | 5.2222 | 1 |   |
| K03 Electrical fault-finding with meters and test equipment | 2.75 | 3.8333 | 4.6667 | 2 |   |
| K04 Electrical safe work practices, including arc flash and lockout | 4.1923 | 1.141 | 5.3333 | 1 |   |
| K05 Motor starters and hardwired relay logic | 2.8077 | 0 | 2.4444 | 0.75 |   |
| K06 Variable-frequency and DC drives | 2.6154 | 2.4103 | 4.2222 | 1.5 |   |
| K07 Servo and motion systems | 2.6346 | 3.6197 | 4.4444 | 2 |   |
| K08 PLC logic: reading and monitoring | 3.0385 | 3.609 | 5.4444 | 1.5 |   |
| K09 PLC logic: writing and editing | 1.9808 | 7.2703 | 4.8889 | 2.5 |   |
| K10 Operator-interface (HMI) screens and recipes | 3 | 1.7778 | 4.7778 | 1 |   |
| K11 Industrial networks and managed switches | 2 | 5.7778 | 4.8889 | 2 |   |
| K12 Robot operation and fault recovery | 2.6538 | 1.9263 | 5.2222 | 0.75 |   |
| K13 Robot teaching and programming | 1.9808 | 4.7051 | 4.3333 | 2 |   |
| K14 Machine vision and code readers | 2.3269 | 3.3429 | 4.5556 | 1.5 |   |
| K15 Machine-safety circuits and safety PLCs | 2.75 | 2.0417 | 4.1111 | 1.5 |   |
| K16 Process instruments and transmitters | 1.7308 | 2.9038 | 3.6667 | 1.5 |   |
| K17 Calibration methods and measurement uncertainty | 1.2885 | 1.3782 | 2.6667 | 1 |   |
| K18 Loop tuning and distributed control systems | 1.1346 | 3.2863 | 2.7778 | 2 |   |
| K19 Historian and SCADA use | 2.3654 | 1.6426 | 4.5556 | 0.75 |   |
| K20 Control-system backup, change control and cyber hygiene | 1.5962 | 3.1437 | 4.1111 | 1.25 |   |
| K21 Mechanical drives, bearings and alignment | 5.3462 | 0 | 2.1111 | 1.5 |   |
| K22 Hydraulics and pneumatics | 5.2115 | 0 | 2.6667 | 1.5 |   |
| K23 Welding and fabrication | 2.6538 | 0 | 0.2222 | 2 |   |
| K24 Machining and precision fitting | 2.7115 | 0 | 0.3333 | 2 |   |
| K25 Converting process knowledge | 5.3654 | 0 | 3.6667 | 1 |   |
| K26 Papermaking process knowledge | 0.7308 | 2.4038 | 2.3333 | 1.5 |   |
| K27 Structured problem solving under time pressure | 4.9231 | 1.0256 | 5.3333 | 2.5 |   |
| K28 Technical records and work orders | 3.4423 | 0.2788 | 4 | 0.5 |   |
| K29 Applied shop mathematics | 3.5 | 0.5833 | 3.8889 | 1.5 |   |
| K30 Explaining technical matters to crews and coaching others | 3.7885 | 0.1004 | 3.8889 | 1 |   |
| K31 Product quality standards and inspection methods | 2.6731 | 0 | 2.3333 | 1 |   |
| K32 Boiler, steam and condensate systems | 0.1346 | 0.6197 | 0.4444 | 2 |   |

**Sheet: Task\_profiles**

| Average task importance by job (0 = not part of the job, 5 = critical) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept incumbent forms only. First 53 rows are the technical tasks used to compare jobs; then 9 tasks general to all jobs; then 2 verification items. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Duty area | Task | 4410 | 4320 | 4330 | 5230-W | 4510 | 6120 | 5160 | 4315 | 5140 | 4310 | 5110 | 4350 | 5230-CR |
| T01 | A Fault-finding and repair | Trace electrical faults on running lines using meters and schematics | 4.5926 | 4.4773 | 4.1111 | 2.25 | 2.9091 | 0.9231 | 1 | 1.5714 | 0.3333 | 1.3387 | 0.3 | 0.8333 | 0.2917 |
| T02 | A Fault-finding and repair | Replace failed sensors, limit switches and field wiring | 4.3704 | 4.3636 | 3.8333 | 1.3571 | 1.4545 | 0.3077 | 0.9474 | 1.4286 | 0.25 | 1.0645 | 0.36 | 0.1667 | 0.3125 |
| T03 | A Fault-finding and repair | Repair or replace motor starters, contactors and overloads | 4.3704 | 4.6136 | 2.0556 | 0.6786 | 2.3636 | 0.1538 | 0.8947 | 1.4286 | 0.5417 | 1.1452 | 0.36 | 0.3333 | 0.375 |
| T04 | A Fault-finding and repair | Troubleshoot and modify hardwired relay panels | 4.4074 | 4.7045 | 1.5 | 0.7857 | 1.9091 | 0.2308 | 1 | 1.3571 | 0.5833 | 1.1613 | 0.32 | 0.6667 | 0.2917 |
| T05 | A Fault-finding and repair | Set up, tune and troubleshoot variable-frequency and DC drives | 3.7778 | 3.5682 | 2.1667 | 1.4643 | 1.9091 | 0.1538 | 1.1053 | 0.8571 | 0.5 | 0.3226 | 0.6 | 0.0833 | 0.4167 |
| T06 | A Fault-finding and repair | Pull, terminate and label power and control cable | 4.1852 | 4.6364 | 2.6667 | 1.6786 | 2.7273 | 0.6154 | 1.1053 | 1.7857 | 0.7083 | 1.2258 | 0.48 | 0.6667 | 0.5208 |
| T07 | A Fault-finding and repair | Diagnose three-phase power and grounding problems | 4.4444 | 4.2273 | 3.6111 | 2.0714 | 2.6364 | 1.2308 | 1.7368 | 1.5714 | 0.4167 | 1.2742 | 0.48 | 0.8333 | 0.4792 |
| T08 | B Control logic | Monitor PLC logic online to locate the cause of a stop | 3.8519 | 3.4545 | 2.9444 | 3.5714 | 1.9091 | 0.9231 | 0.7895 | 0.7143 | 0.4167 | 0.3871 | 0.32 | 0.75 | 0.4375 |
| T09 | B Control logic | Edit PLC logic to correct a fault or add a device | 2.7407 | 1.9773 | 2.2778 | 1.8214 | 1 | 0.6923 | 0.0526 | 0.2143 | 0.1667 | 0.129 | 0.12 | 0.1667 | 0.1458 |
| T10 | B Control logic | Write and test new PLC routines for line changes | 2.7407 | 1.4091 | 2.2222 | 1.6071 | 0.4545 | 0.3846 | 0.4211 | 0.2143 | 0.2083 | 0.1452 | 0.12 | 0.1667 | 0.1667 |
| T11 | B Control logic | Build or change operator-interface screens | 3.037 | 1.5 | 2.5556 | 2.75 | 1 | 1.2308 | 1.2632 | 0.9286 | 1.4167 | 0.2742 | 0.94 | 0.3333 | 0.7083 |
| T12 | B Control logic | Enter, adjust and save product recipes and line parameters | 2.963 | 1.7273 | 2.5556 | 4.3214 | 0.8182 | 3.0769 | 2.1579 | 1 | 2.9583 | 0.4032 | 1.84 | 0.75 | 1.4792 |
| T13 | B Control logic | Download, back up and compare controller programs | 1.963 | 1.2727 | 2.5556 | 2.1071 | 0.8182 | 2.6154 | 0.3158 | 0.3214 | 0.125 | 0.1613 | 0.24 | 0.1667 | 0.1042 |
| T14 | B Control logic | Test emergency stops, light curtains and safety-PLC functions | 2.6667 | 2.2955 | 2.3333 | 2.3929 | 2.4545 | 0.2308 | 1.5789 | 1.25 | 0.5 | 0.6613 | 0.62 | 0.4167 | 0.8333 |
| T15 | B Control logic | Log and approve changes to control programs | 1.1852 | 0.8636 | 2.4444 | 2.3571 | 0.5455 | 4.5385 | 0.2105 | 0.1786 | 0.2083 | 0.1452 | 0.14 | 0.3333 | 0.2708 |
| T16 | C Motion, robots and vision | Recover a robot cell after a fault or collision | 1.3333 | 0.5909 | 0.3333 | 4.75 | 0.9091 | 0.3077 | 0.1579 | 0.3214 | 0.0833 | 0.1452 | 0.12 | 0.0833 | 0.2917 |
| T17 | C Motion, robots and vision | Teach or touch up robot positions and paths | 0.3704 | 0.5 | 0.1667 | 2.5714 | 0.2727 | 0.3077 | 0.1579 | 0.25 | 0.2083 | 0.2258 | 0.06 | 0.0833 | 0.1458 |
| T18 | C Motion, robots and vision | Write robot programs for new pack patterns | 0.7407 | 0.2955 | 0.4444 | 2.5357 | 0.0909 | 0.2308 | 0.0526 | 0.1429 | 0.1667 | 0.1613 | 0.16 | 0.0833 | 0.2708 |
| T19 | C Motion, robots and vision | Home, reference and tune servo axes | 2.4815 | 2.0455 | 1.2222 | 3.0357 | 1.2727 | 0.1538 | 0.2105 | 1.0357 | 0.125 | 0.3387 | 0.16 | 0.9167 | 0.3125 |
| T20 | C Motion, robots and vision | Diagnose servo amplifier and encoder faults | 3.2222 | 3.3409 | 2.9444 | 2.4643 | 1.4545 | 0.3846 | 0.3684 | 1.25 | 0.1667 | 0.5484 | 0.28 | 1.25 | 0.3333 |
| T21 | C Motion, robots and vision | Set up and adjust vision cameras and code readers | 1.037 | 0.2273 | 1.5 | 3.75 | 0.6364 | 2.2308 | 0.2105 | 0.3929 | 0.1667 | 0.1774 | 0.22 | 0.3333 | 0.5 |
| T23 | C Motion, robots and vision | Change end-of-arm tooling and verify cell guarding | 2.037 | 1.6591 | 1.3889 | 3.6429 | 1.3636 | 0.3077 | 0.5263 | 1 | 0.3333 | 0.5645 | 0.42 | 0.3333 | 0.6875 |
| T24 | D Networks and plant data | Locate and correct industrial network faults | 1.8519 | 1.5909 | 2.7778 | 2.5 | 1.5455 | 4.3846 | 0.3158 | 0.2143 | 0.25 | 0.0806 | 0.16 | 0.25 | 0.2292 |
| T25 | D Networks and plant data | Configure managed switches, addresses and device profiles | 1.963 | 1.7045 | 3.1111 | 2.6786 | 1.0909 | 4.2308 | 0.0526 | 0.1071 | 0.5833 | 0.1613 | 0.18 | 0.4167 | 0.1458 |
| T26 | D Networks and plant data | Retrieve and interpret trends from the historian or SCADA | 2 | 0.7727 | 3.6667 | 3.6429 | 1.5455 | 3.5385 | 2.5789 | 0.5714 | 3.5833 | 0.3226 | 2.18 | 0.1667 | 0.4375 |
| T27 | D Networks and plant data | Use downtime data to find repeat causes of stops | 3.037 | 2.4318 | 3.8333 | 3.8929 | 3 | 3.9231 | 3.0526 | 1.9286 | 3.7917 | 2.129 | 2.92 | 1.9167 | 1.375 |
| T28 | D Networks and plant data | Apply patches and access controls to control-system computers | 1.5556 | 1.0909 | 2.4444 | 2.7857 | 1.4545 | 4.2308 | 0.3684 | 0.2143 | 0.25 | 0.1452 | 0.24 | 0.3333 | 0.1458 |
| T29 | D Networks and plant data | Support desktop, printer and handheld devices on the plant floor | 0.2963 | 0.2273 | 0.2222 | 0.3214 | 0.0909 | 4.3077 | 0 | 0.0714 | 0.0833 | 0.2258 | 0.16 | 0.25 | 0.2292 |
| T30 | E Instruments and loops | Install and configure pressure, flow, level and temperature transmitters | 2.9259 | 2.3409 | 4.6667 | 0.8214 | 2.2727 | 0.3846 | 2.7368 | 0.1786 | 2.375 | 0.3387 | 1.2 | 0.1667 | 0.2292 |
| T31 | E Instruments and loops | Calibrate instruments against traceable standards | 1.9259 | 0.6591 | 4.7222 | 0.7143 | 1 | 0.2308 | 1.2632 | 0.3929 | 1.0833 | 0.5645 | 0.32 | 2.5833 | 0.2083 |
| T32 | E Instruments and loops | Tune control loops and record as-left values | 2.3333 | 0.8636 | 3.7778 | 0.6071 | 0.8182 | 0.3846 | 1.9474 | 0.2143 | 2.0417 | 0.129 | 1.24 | 0.1667 | 0.1875 |
| T33 | E Instruments and loops | Troubleshoot control valves and positioners | 2.6667 | 2.1591 | 3.3889 | 1.75 | 2.3636 | 0.1538 | 2 | 2.4643 | 1.8333 | 2.5484 | 1.12 | 0.9167 | 1 |
| T34 | E Instruments and loops | Maintain calibration records and due dates | 2.6296 | 1.7727 | 4.6667 | 1.8571 | 3 | 2.2308 | 2.4211 | 1.5714 | 1.6667 | 1.629 | 1.46 | 2.8333 | 1.3125 |
| T35 | F Mechanical maintenance | Align shafts, couplings, belts and chains | 1.6296 | 1.8182 | 0.6667 | 1.8929 | 2.6364 | 0.0769 | 2.5789 | 4.5 | 0.75 | 4.5323 | 1.86 | 3.1667 | 1.8542 |
| T36 | F Mechanical maintenance | Replace bearings, seals and gearboxes | 1.8519 | 1.8636 | 1.1667 | 2.1429 | 2.8182 | 0.0769 | 2.4211 | 4.2857 | 0.75 | 4.7742 | 2.06 | 3.3333 | 1.9167 |
| T37 | F Mechanical maintenance | Repair hydraulic and pneumatic circuits | 1.9259 | 1.9091 | 2.0556 | 2.1071 | 2.7273 | 0.2308 | 2.2105 | 4.1429 | 0.9583 | 4.4516 | 1.42 | 2.0833 | 1.3542 |
| T38 | F Mechanical maintenance | Weld, cut and fabricate parts and guards | 0.2963 | 0.7727 | 0.2778 | 0.1786 | 1.1818 | 0.0769 | 0.5263 | 2.1071 | 0.2917 | 4.1129 | 0.22 | 3.4167 | 0.1667 |
| T39 | F Mechanical maintenance | Machine or fit parts to drawing tolerances | 0.5926 | 0.6591 | 1 | 0.4643 | 1.7273 | 0.2308 | 0.5789 | 2.1786 | 0.125 | 3.2097 | 0.08 | 4.9167 | 0.2917 |
| T40 | F Mechanical maintenance | Carry out lubrication and preventive maintenance routes | 1.5556 | 1.8864 | 1.0556 | 1.9643 | 2.7273 | 0.1538 | 2.4211 | 4.3214 | 1.2083 | 4.8548 | 1.94 | 3.5 | 1.8333 |
| T41 | F Mechanical maintenance | Adjust folding, gluing and case-packing mechanisms | 2.1852 | 1.8182 | 1.2222 | 3.3571 | 2.2727 | 0.4615 | 1.1579 | 4.0714 | 0.5417 | 3.129 | 1.2 | 1.9167 | 3.2292 |
| T42 | G Running equipment | Start, run and stop converting lines to the production schedule | 0.2963 | 0.2955 | 0.5 | 4.5357 | 0.2727 | 0.3846 | 0.3158 | 0.25 | 0.1667 | 0.2097 | 0.08 | 0.3333 | 4.7917 |
| T43 | G Running equipment | Clear jams and restart the line | 2.7407 | 2.1136 | 1.3333 | 4.6429 | 2.1818 | 1.1538 | 0.1053 | 4.25 | 0.3333 | 0.9194 | 0.56 | 0.3333 | 4.4583 |
| T44 | G Running equipment | Change over a line to a new carton size or grade | 2.9259 | 1.7955 | 1.3333 | 4.6429 | 1.9091 | 0.9231 | 0.1053 | 3.9286 | 0.2083 | 1.0645 | 0.34 | 0.5833 | 4.5 |
| T45 | G Running equipment | Start, run and control the paper machine wet end or dry end | 0.037 | 0.0909 | 0.2222 | 0.0357 | 0.2727 | 0.0769 | 0.4211 | 0.1786 | 0.2917 | 0.1774 | 4.76 | 0.0833 | 0.25 |
| T46 | G Running equipment | Monitor stock blending, consistency and refining from the control room | 0.2593 | 0.2727 | 0.3333 | 0.2143 | 0.0909 | 0.3077 | 0.3158 | 0.1071 | 4.875 | 0.2258 | 0.98 | 0.25 | 0.2083 |
| T47 | G Running equipment | Run boilers, turbines and feedwater systems | 0.2222 | 0.6136 | 1.2778 | 0.1071 | 1.5455 | 0 | 4.8421 | 0.2143 | 1.4583 | 1.5484 | 1.72 | 0.0833 | 0.2292 |
| T49 | H Quality and measurement | Pull samples and run caliper, basis weight and crush tests | 1.7778 | 0.9545 | 3.7222 | 3.6786 | 1.7273 | 0.8462 | 1.4211 | 2.0357 | 2.75 | 0.9194 | 3.28 | 2.4167 | 3.4583 |
| T50 | H Quality and measurement | Inspect print, score and glue quality against the standard | 2.3333 | 1.3636 | 2.5 | 4.1786 | 2 | 0.9231 | 0.4211 | 3.0714 | 1.75 | 1.1774 | 2.12 | 1.75 | 4.0625 |
| T51 | H Quality and measurement | Place product on hold and write up nonconformances | 1.9259 | 1.0455 | 3.6667 | 3.5357 | 2.0909 | 0.7692 | 1 | 2.1071 | 2.8333 | 0.8548 | 3.36 | 2.1667 | 3.125 |
| T52 | I Engineering support | Read and mark up electrical and mechanical drawings | 3.6667 | 3.6136 | 4.1111 | 2.8571 | 3.8182 | 2.6154 | 2.3684 | 2.5714 | 1.875 | 2.3387 | 1.48 | 2.5 | 1.5208 |
| T53 | I Engineering support | Prepare CAD drawings, layouts and bills of material | 0.1481 | 0.1591 | 0.2222 | 0.5 | 4.5455 | 0.1538 | 0.3158 | 0.2143 | 0.1667 | 0.0806 | 0.16 | 0.0833 | 0.375 |
| T54 | I Engineering support | Support installation, checkout and start-up of new equipment | 3.5185 | 3.5455 | 3.1667 | 2.4286 | 3.1818 | 0.2308 | 1.3158 | 1.5357 | 0.75 | 1.0968 | 0.66 | 0.9167 | 0.6458 |
| T55 | I Engineering support | Deal with vendors and integrators during service visits | 3.037 | 2.5909 | 2.6111 | 3.0714 | 2.9091 | 2.1538 | 1.6316 | 2 | 1.9167 | 1.8065 | 1.6 | 1.3333 | 1.7917 |
| T56 | J General to all jobs | Lock out and tag out equipment before work | 4.6296 | 4.5227 | 4.5556 | 4.5714 | 4.8182 | 4.4615 | 4.6842 | 4.6429 | 4.6667 | 4.5 | 4.58 | 4.5 | 4.4792 |
| T57 | J General to all jobs | Carry out pre-shift safety checks and housekeeping | 4.1481 | 4.3182 | 4.1667 | 4.4286 | 4.5455 | 4.0769 | 4.3158 | 4.0714 | 4.2083 | 4.3065 | 4.38 | 4.4167 | 4.3333 |
| T58 | J General to all jobs | Wear and inspect required protective equipment | 4.6667 | 4.7045 | 4.8889 | 4.6071 | 4.7273 | 4.4615 | 4.7895 | 4.7143 | 4.6667 | 4.5645 | 4.62 | 4.75 | 4.7708 |
| T59 | J General to all jobs | Hand over to the next shift | 4.3704 | 4.2955 | 4.3333 | 4.3571 | 4.6364 | 4.4615 | 4.5263 | 4.2143 | 4.5 | 4.2581 | 4.24 | 4.3333 | 4.6667 |

… (8 more rows and more columns in the original file)

**Sheet: Similarity**

| How alike the jobs are |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Similarity = correlation of average task importance. 1.00 = same tasks matter in the same order; about 0 = no more alike than chance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compared with the controls technician | Today, technical tasks | 2028, technical tasks | Today, with the 9 general tasks | 2028, with general tasks | Of the tasks that matter in 2028, already matter in this job | Of the tasks that matter today, also matter in this job | Training weeks to 2028 | Code | Family |   |   |   |   |   |   |
| Controls and Automation Technician | 1 | 0.6012 | 1 | 0.6687 | 11 | 14 | 39.9537 | 4410 | A Electrical and controls |   |   |   |   |   |   |
| Industrial Electrician | 0.9212 | 0.4225 | 0.9394 | 0.5304 | 8 | 11 | 58.4438 | 4320 | A Electrical and controls |   |   |   |   |   |   |
| Instrument and Calibration Technician | 0.6238 | 0.4751 | 0.7147 | 0.5661 | 9 | 6 | 47.3611 | 4330 | A Electrical and controls |   |   |   |   |   |   |
| Line Systems Operator, Walthall | 0.1591 | 0.5211 | 0.3587 | 0.6031 | 11 | 3 | 52.756 | 5230-W | C Converting lines |   |   |   |   |   |   |
| Engineering Technician | 0.4415 | 0.0279 | 0.6161 | 0.2778 | 3 | 3 | 78.8813 | 4510 | B/A Between families |   |   |   |   |   |   |
| Plant Systems Support Specialist | -0.0297 | 0.288 | 0.2815 | 0.4361 | 7 | 1 | 98.6966 | 6120 | E Plant IT |   |   |   |   |   |   |
| Powerhouse Operator | 0.1644 | -0.1141 | 0.4635 | 0.2094 | 1 | 1 | 98.8626 | 5160 | D Paper mill operating |   |   |   |   |   |   |
| Packaging Line Mechanic | 0.2113 | -0.1312 | 0.4434 | 0.1271 | 2 | 0 | 102.444 | 4315 | B Mechanical |   |   |   |   |   |   |
| Stock Preparation Control Operator | 0.0211 | -0.1354 | 0.3767 | 0.1893 | 2 | 1 | 107.149 | 5140 | D Paper mill operating |   |   |   |   |   |   |
| Millwright / Maintenance Mechanic | -0.0082 | -0.3386 | 0.307 | -0.0066 | 0 | 0 | 109.593 | 4310 | B Mechanical |   |   |   |   |   |   |
| Paper Machine Operator | -0.1045 | -0.2772 | 0.317 | 0.1162 | 0 | 0 | 111.631 | 5110 | D Paper mill operating |   |   |   |   |   |   |
| Machinist | -0.0813 | -0.3309 | 0.3008 | 0.0487 | 0 | 0 | 112.757 | 4350 | B Mechanical |   |   |   |   |   |   |
| Line Systems Operator, Commerce Road | -0.0037 | -0.1695 | 0.3308 | 0.1362 | 2 | 0 | 119.934 | 5230-CR | C Converting lines |   |   |   |   |   |   |
| Quality Inspector | 0.0577 | -0.0391 | 0.3786 | 0.2304 | 2 | 0 | 122.128 | 5310 | C Converting lines |   |   |   |   |   |   |
| Tasks rated 3 (important) or higher |   |   |   |   | 30 | 14 |   |   |   |   |   |   |   |   |   |
| The nine general tasks (lockout, protective equipment, safety meetings and so on) are important in every job. Leaving them in makes unrelated jobs look about a third alike, so the report uses the 53 technical tasks. The 2019 study left its general tasks in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every job against every other (today, 53 technical tasks) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | 4410 | 4320 | 4330 | 5230-W | 4510 | 6120 | 5160 | 4315 | 5140 | 4310 | 5110 | 4350 | 5230-CR | 5310 | 2028 |
| Controls and Automation Technician (4410) | 1 | 0.9212 | 0.6238 | 0.1591 | 0.4415 | -0.0297 | 0.1644 | 0.2113 | 0.0211 | -0.0082 | -0.1045 | -0.0813 | -0.0037 | 0.0577 | 0.6012 |
| Industrial Electrician (4320) | 0.9212 | 1 | 0.44 | -0.0117 | 0.519 | -0.1225 | 0.1737 | 0.2662 | -0.0961 | 0.1522 | -0.1453 | -0.0088 | -0.0734 | -0.1227 | 0.4225 |
| Instrument and Calibration Technician (4330) | 0.6238 | 0.44 | 1 | 0.0877 | 0.3252 | 0.273 | 0.3754 | -0.0461 | 0.3737 | -0.1184 | 0.1618 | 0.065 | -0.057 | 0.3637 | 0.4751 |
| Line Systems Operator, Walthall (5230-W) | 0.1591 | -0.0117 | 0.0877 | 1 | 0.027 | 0.2663 | -0.1442 | 0.2473 | 0.063 | -0.1251 | 0.0574 | -0.066 | 0.6053 | 0.4364 | 0.5211 |
| Engineering Technician (4510) | 0.4415 | 0.519 | 0.3252 | 0.027 | 1 | -0.113 | 0.4598 | 0.5549 | 0.1122 | 0.4919 | 0.1878 | 0.3859 | 0.2098 | 0.2128 | 0.0279 |
| Plant Systems Support Specialist (6120) | -0.0297 | -0.1225 | 0.273 | 0.2663 | -0.113 | 1 | -0.0656 | -0.2517 | 0.1483 | -0.2667 | -0.021 | -0.1557 | -0.0886 | 0.1138 | 0.288 |
| Powerhouse Operator (5160) | 0.1644 | 0.1737 | 0.3754 | -0.1442 | 0.4598 | -0.0656 | 1 | 0.2872 | 0.5158 | 0.4759 | 0.5016 | 0.3068 | 0.0269 | 0.0775 | -0.1141 |
| Packaging Line Mechanic (4315) | 0.2113 | 0.2662 | -0.0461 | 0.2473 | 0.5549 | -0.2517 | 0.2872 | 1 | 0.0492 | 0.8155 | 0.3031 | 0.6406 | 0.6272 | 0.3699 | -0.1312 |
| Stock Preparation Control Operator (5140) | 0.0211 | -0.0961 | 0.3737 | 0.063 | 0.1122 | 0.1483 | 0.5158 | 0.0492 | 1 | 0.0516 | 0.5905 | 0.1359 | 0.153 | 0.4059 | -0.1354 |
| Millwright / Maintenance Mechanic (4310) | -0.0082 | 0.1522 | -0.1184 | -0.1251 | 0.4919 | -0.2667 | 0.4759 | 0.8155 | 0.0516 | 1 | 0.2709 | 0.7957 | 0.2486 | 0.0355 | -0.3386 |
| Paper Machine Operator (5110) | -0.1045 | -0.1453 | 0.1618 | 0.0574 | 0.1878 | -0.021 | 0.5016 | 0.3031 | 0.5905 | 0.2709 | 1 | 0.2954 | 0.33 | 0.4575 | -0.2772 |
| Machinist (4350) | -0.0813 | -0.0088 | 0.065 | -0.066 | 0.3859 | -0.1557 | 0.3068 | 0.6406 | 0.1359 | 0.7957 | 0.2954 | 1 | 0.2673 | 0.3589 | -0.3309 |
| Line Systems Operator, Commerce Road (5230-CR) | -0.0037 | -0.0734 | -0.057 | 0.6053 | 0.2098 | -0.0886 | 0.0269 | 0.6272 | 0.153 | 0.2486 | 0.33 | 0.2673 | 1 | 0.6601 | -0.1695 |
| Quality Inspector (5310) | 0.0577 | -0.1227 | 0.3637 | 0.4364 | 0.2128 | 0.1138 | 0.0775 | 0.3699 | 0.4059 | 0.0355 | 0.4575 | 0.3589 | 0.6601 | 1 | -0.0391 |
| Controls technician, 2028 (panel) | 0.6012 | 0.4225 | 0.4751 | 0.5211 | 0.0279 | 0.288 | -0.1141 | -0.1312 | -0.1354 | -0.3386 | -0.2772 | -0.3309 | -0.1695 | -0.0391 | 1 |

**Sheet: KSA\_profiles**

| Average level each job calls for (0 = none, 4 = works alone on routine cases, 7 = expert) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept incumbent forms only. 2028 = average of the nine panel members. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Knowledge, skill or ability | 4410 | 4320 | 4330 | 5230-W | 4510 | 6120 | 5160 | 4315 | 5140 | 4310 | 5110 | 4350 | 5230-CR | 5310 |
| K01 | Electrical theory (AC/DC circuits, three-phase power) | 4.9259 | 5.1591 | 4.0556 | 2.5357 | 3.3636 | 1.6154 | 1.9474 | 1.8214 | 0.9167 | 1.6935 | 0.66 | 1.25 | 0.8542 | 0.4 |
| K02 | Reading electrical schematics and ladder drawings | 5.2222 | 5.2045 | 4.3333 | 2.5714 | 4.6364 | 1.0769 | 1.7895 | 2.2143 | 1 | 1.9355 | 0.92 | 2 | 0.8542 | 0.5333 |
| K03 | Electrical fault-finding with meters and test equipment | 5.4074 | 5.3182 | 4.6111 | 1.8214 | 1.5455 | 1.3077 | 1.4211 | 1.7143 | 0.5833 | 1.5161 | 0.28 | 1 | 0.5833 | 0.2667 |
| K04 | Electrical safe work practices, including arc flash and lockout | 4.8889 | 5.1818 | 4.1667 | 3.2143 | 3 | 1.6923 | 3.6316 | 3.5 | 2.75 | 3.4032 | 2.78 | 2.9167 | 2.7292 | 2.2667 |
| K05 | Motor starters and hardwired relay logic | 5.2593 | 5.2727 | 2 | 0.8214 | 2.5455 | 0.5385 | 1.3684 | 1.8214 | 0.5 | 1.5645 | 0.38 | 0.5833 | 0.6042 | 0.2 |
| K06 | Variable-frequency and DC drives | 4.3333 | 4.1136 | 2.1111 | 2 | 1.7273 | 0.3846 | 0.6316 | 1.4286 | 0.7917 | 0.9355 | 0.84 | 0.8333 | 0.3333 | 0.1667 |
| K07 | Servo and motion systems | 2.5926 | 2.5 | 1.8333 | 3.2857 | 1.4545 | 0.3077 | 0.2105 | 1.5 | 0.2083 | 0.5161 | 0.42 | 1.25 | 0.4375 | 0.2333 |
| K08 | PLC logic: reading and monitoring | 4.5926 | 4 | 3.4444 | 4.3214 | 2.1818 | 1.3846 | 0.8421 | 1.2857 | 0.875 | 0.5484 | 0.58 | 0.4167 | 0.6042 | 0.3 |
| K09 | PLC logic: writing and editing | 3 | 2 | 2.5 | 1.8571 | 1.3636 | 1 | 0.1053 | 0.25 | 0.5 | 0.1613 | 0.28 | 0.5 | 0.3542 | 0.2333 |
| K10 | Operator-interface (HMI) screens and recipes | 3.1111 | 2.0455 | 3.3333 | 5.0714 | 1.4545 | 3.3846 | 2.4211 | 1.2857 | 3.25 | 0.4516 | 2.48 | 1.0833 | 1.9167 | 1.1667 |
| K11 | Industrial networks and managed switches | 2.4074 | 1.9773 | 3.3889 | 3.0714 | 1.5455 | 5.0769 | 0.4737 | 0.25 | 0.375 | 0.371 | 0.38 | 0.4167 | 0.3958 | 0.3 |
| K12 | Robot operation and fault recovery | 1.7407 | 0.9773 | 0.5 | 6.0714 | 0.7273 | 0.0769 | 0.2632 | 0.5714 | 0.3333 | 0.4194 | 0.42 | 0.4167 | 0.2917 | 0.2333 |
| K13 | Robot teaching and programming | 1.037 | 0.4318 | 0.5556 | 3.1071 | 0.7273 | 0.1538 | 0.3684 | 0.25 | 0.125 | 0.2258 | 0.32 | 0.3333 | 0.2917 | 0.1333 |
| K14 | Machine vision and code readers | 1.4074 | 0.7045 | 2.1667 | 4.2857 | 0.5455 | 2.3846 | 0.1579 | 0.8929 | 0.3333 | 0.3548 | 0.44 | 0.5833 | 0.7917 | 1.3667 |
| K15 | Machine-safety circuits and safety PLCs | 3.1852 | 3.1136 | 2.4444 | 3.1786 | 2.6364 | 0.9231 | 1.6316 | 1.6786 | 0.75 | 1.0323 | 0.96 | 0.8333 | 1.1875 | 0.5 |
| K16 | Process instruments and transmitters | 3.5926 | 2.6818 | 5.9444 | 1.2143 | 3 | 0.9231 | 3.2105 | 0.75 | 2.6667 | 0.9194 | 1.54 | 0.4167 | 0.2917 | 1.0333 |
| K17 | Calibration methods and measurement uncertainty | 2.2963 | 1.3409 | 6 | 0.8929 | 1.7273 | 0.3846 | 1.8947 | 0.6429 | 1.5 | 0.9677 | 0.78 | 2.6667 | 0.6458 | 2.9333 |
| K18 | Loop tuning and distributed control systems | 2.7407 | 1.0909 | 4 | 0.8214 | 1 | 0.5385 | 2.1579 | 0.3571 | 2.6667 | 0.3871 | 1.56 | 0.25 | 0.4167 | 0.3667 |
| K19 | Historian and SCADA use | 2.1852 | 1.1364 | 4 | 4.2857 | 1.6364 | 4 | 3.1053 | 0.9286 | 4 | 0.5 | 2.52 | 0.3333 | 0.7708 | 1.9667 |
| K20 | Control-system backup, change control and cyber hygiene | 1.5556 | 1.1364 | 3.6111 | 3.0357 | 1.4545 | 5.2308 | 0.5789 | 0.4643 | 0.625 | 0.3226 | 0.38 | 0.0833 | 0.3333 | 0.3333 |
| K21 | Mechanical drives, bearings and alignment | 1.963 | 2.0909 | 1.4444 | 2.5 | 3.1818 | 0.3077 | 2.8947 | 4.8214 | 1.3333 | 5.6774 | 2.28 | 4 | 2.0625 | 0.6 |
| K22 | Hydraulics and pneumatics | 2.4815 | 2.2045 | 2.4444 | 2.6071 | 3 | 0.2308 | 2.4737 | 4.5 | 1.4167 | 5.0161 | 1.84 | 2.5 | 1.9792 | 0.4 |
| K23 | Welding and fabrication | 0.3333 | 1.0909 | 0.4444 | 0.3571 | 1.4545 | 0.2308 | 0.7895 | 2.3214 | 0.4583 | 4.871 | 0.38 | 3.4167 | 0.375 | 0.2333 |
| K24 | Machining and precision fitting | 0.6296 | 0.8864 | 1.3889 | 0.3571 | 2.0909 | 0.0769 | 0.2105 | 2.4643 | 0.5 | 3.4194 | 0.28 | 6.25 | 0.4375 | 1.2667 |
| K25 | Converting process knowledge | 3.4074 | 2.2727 | 1.8889 | 5.5714 | 2.5455 | 1.5385 | 0.1579 | 4.8214 | 0.3333 | 1.5484 | 0.74 | 1 | 5.2083 | 3.3 |
| K26 | Papermaking process knowledge | 2.3333 | 2.4545 | 3.6667 | 0.4643 | 2.7273 | 1.2308 | 2.0526 | 0.4643 | 5.25 | 3.2742 | 5.62 | 0.75 | 0.6667 | 2.5333 |
| K27 | Structured problem solving under time pressure | 5.1481 | 4.6818 | 5.0556 | 5.1071 | 4.0909 | 4.6923 | 4.5263 | 4.8214 | 3.8333 | 4.3871 | 4.34 | 4 | 3.125 | 3.0333 |
| K28 | Technical records and work orders | 3.8889 | 3.5455 | 5.3333 | 3.8929 | 5.4545 | 4.7692 | 4 | 3 | 3.4583 | 3.2097 | 3.28 | 3.0833 | 2.8542 | 4.1333 |
| K29 | Applied shop mathematics | 3.7778 | 3.9091 | 4.7222 | 3.4643 | 5.1818 | 3 | 3.4211 | 3.1071 | 3.0417 | 3.6935 | 2.82 | 4.9167 | 2.875 | 3.5333 |
| K30 | Explaining technical matters to crews and coaching others | 3.3704 | 3.2955 | 3.4444 | 3.7857 | 3.2727 | 4.2308 | 3.2105 | 2.75 | 3.25 | 3.1452 | 3.32 | 3 | 2.9375 | 3.1 |
| K31 | Product quality standards and inspection methods | 2.037 | 1.3409 | 4.4444 | 4.4286 | 2.3636 | 0.6154 | 1.5789 | 2.3214 | 3.125 | 1.3871 | 3.8 | 2.8333 | 3.9375 | 5.6 |
| K32 | Boiler, steam and condensate systems | 0.4074 | 0.6591 | 1.2222 | 0.3214 | 1.4545 | 0.2308 | 5.9474 | 0.25 | 1.7917 | 1.8387 | 2.38 | 0.25 | 0.25 | 0.3 |

… (more columns in the original file)

**Sheet: Training\_gap**

| Training weeks needed to reach the 2028 level |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weeks = (2028 level - level the source job works at today, if below) x panel weeks per one-point rise. Passes if the total is within the usable weeks on Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Knowledge, skill or ability | 2028 level | Weeks per point | 4410 | 4320 | 4330 | 5230-W | 4510 | 6120 | 5160 | 4315 | 5140 | 4310 | 5110 | 4350 |
| K01 | Electrical theory (AC/DC circuits, three-phase power) | 4.4444 | 1.5 | 0 | 0 | 0.5833 | 2.8631 | 1.6212 | 4.2436 | 3.7456 | 3.9345 | 5.2917 | 4.1263 | 5.6767 | 4.7917 |
| K02 | Reading electrical schematics and ladder drawings | 5.2222 | 1 | 0 | 0.0177 | 0.8889 | 2.6508 | 0.5859 | 4.1453 | 3.4327 | 3.0079 | 4.2222 | 3.2867 | 4.3022 | 3.2222 |
| K03 | Electrical fault-finding with meters and test equipment | 4.6667 | 2 | 0 | 0 | 0.1111 | 5.6905 | 6.2424 | 6.7179 | 6.4912 | 5.9048 | 8.1667 | 6.3011 | 8.7733 | 7.3333 |
| K04 | Electrical safe work practices, including arc flash and lockout | 5.3333 | 1 | 0.4444 | 0.1515 | 1.1667 | 2.119 | 2.3333 | 3.641 | 1.7018 | 1.8333 | 2.5833 | 1.9301 | 2.5533 | 2.4167 |
| K05 | Motor starters and hardwired relay logic | 2.4444 | 0.75 | 0 | 0 | 0.3333 | 1.2173 | 0 | 1.4295 | 0.807 | 0.4673 | 1.4583 | 0.6599 | 1.5483 | 1.3958 |
| K06 | Variable-frequency and DC drives | 4.2222 | 1.5 | 0 | 0.1629 | 3.1667 | 3.3333 | 3.7424 | 5.7564 | 5.386 | 4.1905 | 5.1458 | 4.9301 | 5.0733 | 5.0833 |
| K07 | Servo and motion systems | 4.4444 | 2 | 3.7037 | 3.8889 | 5.2222 | 2.3175 | 5.9798 | 8.2735 | 8.4678 | 5.8889 | 8.4722 | 7.8566 | 8.0489 | 6.3889 |
| K08 | PLC logic: reading and monitoring | 5.4444 | 1.5 | 1.2778 | 2.1667 | 3 | 1.6845 | 4.8939 | 6.0897 | 6.9035 | 6.2381 | 6.8542 | 7.3441 | 7.2967 | 7.5417 |
| K09 | PLC logic: writing and editing | 4.8889 | 2.5 | 4.7222 | 7.2222 | 5.9722 | 7.5794 | 8.8131 | 9.7222 | 11.9591 | 11.5972 | 10.9722 | 11.819 | 11.5222 | 10.9722 |
| K10 | Operator-interface (HMI) screens and recipes | 4.7778 | 1 | 1.6667 | 2.7323 | 1.4444 | 0 | 3.3232 | 1.3932 | 2.3567 | 3.4921 | 1.5278 | 4.3262 | 2.2978 | 3.6944 |
| K11 | Industrial networks and managed switches | 4.8889 | 2 | 4.963 | 5.8232 | 3 | 3.6349 | 6.6869 | 0 | 8.8304 | 9.2778 | 9.0278 | 9.0358 | 9.0178 | 8.9444 |
| K12 | Robot operation and fault recovery | 5.2222 | 0.75 | 2.6111 | 3.1837 | 3.5417 | 0 | 3.3712 | 3.859 | 3.7193 | 3.4881 | 3.6667 | 3.6022 | 3.6017 | 3.6042 |
| K13 | Robot teaching and programming | 4.3333 | 2 | 6.5926 | 7.803 | 7.5556 | 2.4524 | 7.2121 | 8.359 | 7.9298 | 8.1667 | 8.4167 | 8.2151 | 8.0267 | 8 |
| K14 | Machine vision and code readers | 4.5556 | 1.5 | 4.7222 | 5.7765 | 3.5833 | 0.4048 | 6.0152 | 3.2564 | 6.5965 | 5.494 | 6.3333 | 6.3011 | 6.1733 | 5.9583 |
| K15 | Machine-safety circuits and safety PLCs | 4.1111 | 1.5 | 1.3889 | 1.4962 | 2.5 | 1.3988 | 2.2121 | 4.7821 | 3.7193 | 3.6488 | 5.0417 | 4.6183 | 4.7267 | 4.9167 |
| K16 | Process instruments and transmitters | 3.6667 | 1.5 | 0.1111 | 1.4773 | 0 | 3.6786 | 1 | 4.1154 | 0.6842 | 4.375 | 1.5 | 4.121 | 3.19 | 4.875 |
| K17 | Calibration methods and measurement uncertainty | 2.6667 | 1 | 0.3704 | 1.3258 | 0 | 1.7738 | 0.9394 | 2.2821 | 0.7719 | 2.0238 | 1.1667 | 1.6989 | 1.8867 | 0 |
| K18 | Loop tuning and distributed control systems | 2.7778 | 2 | 0.0741 | 3.3737 | 0 | 3.9127 | 3.5556 | 4.4786 | 1.2398 | 4.8413 | 0.2222 | 4.7814 | 2.4356 | 5.0556 |
| K19 | Historian and SCADA use | 4.5556 | 0.75 | 1.7778 | 2.5644 | 0.4167 | 0.2024 | 2.1894 | 0.4167 | 1.0877 | 2.7202 | 0.4167 | 3.0417 | 1.5267 | 3.1667 |
| K20 | Control-system backup, change control and cyber hygiene | 4.1111 | 1.25 | 3.1944 | 3.7184 | 0.625 | 1.3442 | 3.3207 | 0 | 4.4152 | 4.5585 | 4.3576 | 4.7357 | 4.6639 | 5.0347 |
| K21 | Mechanical drives, bearings and alignment | 2.1111 | 1.5 | 0.2222 | 0.0303 | 1 | 0 | 0 | 2.7051 | 0 | 0 | 1.1667 | 0 | 0 | 0 |
| K22 | Hydraulics and pneumatics | 2.6667 | 1.5 | 0.2778 | 0.6932 | 0.3333 | 0.0893 | 0 | 3.6538 | 0.2895 | 0 | 1.875 | 0 | 1.24 | 0.25 |
| K23 | Welding and fabrication | 0.2222 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| K24 | Machining and precision fitting | 0.3333 | 2 | 0 | 0 | 0 | 0 | 0 | 0.5128 | 0.2456 | 0 | 0 | 0 | 0.1067 | 0 |
| K25 | Converting process knowledge | 3.6667 | 1 | 0.2593 | 1.3939 | 1.7778 | 0 | 1.1212 | 2.1282 | 3.5088 | 0 | 3.3333 | 2.1183 | 2.9267 | 2.6667 |
| K26 | Papermaking process knowledge | 2.3333 | 1.5 | 0 | 0 | 0 | 2.8036 | 0 | 1.6538 | 0.4211 | 2.8036 | 0 | 0 | 0 | 2.375 |
| K27 | Structured problem solving under time pressure | 5.3333 | 2.5 | 0.463 | 1.6288 | 0.6944 | 0.5655 | 3.1061 | 1.6026 | 2.0175 | 1.2798 | 3.75 | 2.3656 | 2.4833 | 3.3333 |
| K28 | Technical records and work orders | 4 | 0.5 | 0.0556 | 0.2273 | 0 | 0.0536 | 0 | 0 | 0 | 0.5 | 0.2708 | 0.3952 | 0.36 | 0.4583 |
| K29 | Applied shop mathematics | 3.8889 | 1.5 | 0.1667 | 0 | 0 | 0.6369 | 0 | 1.3333 | 0.7018 | 1.1726 | 1.2708 | 0.293 | 1.6033 | 0 |
| K30 | Explaining technical matters to crews and coaching others | 3.8889 | 1 | 0.5185 | 0.5934 | 0.4444 | 0.1032 | 0.6162 | 0 | 0.6784 | 1.1389 | 0.6389 | 0.7437 | 0.5689 | 0.8889 |
| K31 | Product quality standards and inspection methods | 2.3333 | 1 | 0.2963 | 0.9924 | 0 | 0 | 0 | 1.7179 | 0.7544 | 0.0119 | 0 | 0.9462 | 0 | 0 |
| K32 | Boiler, steam and condensate systems | 0.4444 | 2 | 0.0741 | 0 | 0 | 0.246 | 0 | 0.4274 | 0 | 0.3889 | 0 | 0 | 0 | 0.3889 |
|   | Total training weeks |   |   | 39.9537 | 58.4438 | 47.3611 | 52.756 | 78.8813 | 98.6966 | 98.8626 | 102.444 | 107.149 | 109.593 | 111.631 | 112.757 |
|   | Within the usable weeks? |   |   | Yes | Yes | Yes | Yes | No | No | No | No | No | No | No | No |
|   | Of which the four electrical basics (K01 to K04) |   |   | 0.4444 | 0.1692 | 2.75 | 13.3234 | 10.7828 | 18.7479 | 15.3713 | 14.6806 | 20.2639 | 15.6443 | 21.3056 | 17.7639 |
|   | Of which PLC, networks, motion, robots, vision (K07 to K14) |   |   | 30.2593 | 38.5966 | 33.3194 | 18.0734 | 46.2955 | 40.953 | 56.7632 | 53.6429 | 55.2708 | 58.5 | 55.985 | 55.1042 |
| Column 4410 is the shortfall of the technicians we have today against the 2028 job. It is not part of the seat decision but matters: see the report, section 1. Averages hide people: an individual needs an entry check, not this table. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Day\_one**

| What a controls technician must have on day one, and what is learned here |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Share of kept 4410 incumbents answering 1 = on the first day, 2 = learned here within six months, 3 = learned here later. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Knowledge, skill or ability | Day one | Within 6 months | Later | Supervisors saying day one | Level today | Level 2028 | Operators, Walthall | Electricians | Instrument techs | Reading |
| K01 | Electrical theory (AC/DC circuits, three-phase power) | 0.9259 | 0.0741 | 0 | 1 | 4.9259 | 4.4444 | 2.5357 | 5.1591 | 4.0556 | Bring on day one |
| K02 | Reading electrical schematics and ladder drawings | 0.963 | 0 | 0.037 | 0.8 | 5.2222 | 5.2222 | 2.5714 | 5.2045 | 4.3333 | Bring on day one |
| K03 | Electrical fault-finding with meters and test equipment | 0.8889 | 0.037 | 0.0741 | 0.8 | 5.4074 | 4.6667 | 1.8214 | 5.3182 | 4.6111 | Bring on day one |
| K04 | Electrical safe work practices, including arc flash and lockout | 0.7778 | 0.1481 | 0.0741 | 0.6 | 4.8889 | 5.3333 | 3.2143 | 5.1818 | 4.1667 | Bring on day one |
| K05 | Motor starters and hardwired relay logic | 0.4444 | 0.4815 | 0.0741 | 0.4 | 5.2593 | 2.4444 | 0.8214 | 5.2727 | 2 | Split opinion: teach early |
| K06 | Variable-frequency and DC drives | 0.3333 | 0.3704 | 0.2963 | 0.4 | 4.3333 | 4.2222 | 2 | 4.1136 | 2.1111 | Learn here |
| K07 | Servo and motion systems | 0.0741 | 0.5556 | 0.3704 | 0 | 2.5926 | 4.4444 | 3.2857 | 2.5 | 1.8333 | Learn here |
| K08 | PLC logic: reading and monitoring | 0.5185 | 0.4444 | 0.037 | 0.4 | 4.5926 | 5.4444 | 4.3214 | 4 | 3.4444 | Split opinion: teach early |
| K09 | PLC logic: writing and editing | 0.037 | 0.5185 | 0.4444 | 0.2 | 3 | 4.8889 | 1.8571 | 2 | 2.5 | Learn here |
| K10 | Operator-interface (HMI) screens and recipes | 0 | 0.6296 | 0.3704 | 0 | 3.1111 | 4.7778 | 5.0714 | 2.0455 | 3.3333 | Learn here |
| K11 | Industrial networks and managed switches | 0.1481 | 0.5926 | 0.2593 | 0 | 2.4074 | 4.8889 | 3.0714 | 1.9773 | 3.3889 | Learn here |
| K12 | Robot operation and fault recovery | 0.1154 | 0.5385 | 0.3462 | 0 | 1.7407 | 5.2222 | 6.0714 | 0.9773 | 0.5 | Learn here |
| K13 | Robot teaching and programming | 0 | 0.5 | 0.5 | 0 | 1.037 | 4.3333 | 3.1071 | 0.4318 | 0.5556 | Learn here |
| K14 | Machine vision and code readers | 0 | 0.6364 | 0.3636 | 0 | 1.4074 | 4.5556 | 4.2857 | 0.7045 | 2.1667 | Learn here |
| K15 | Machine-safety circuits and safety PLCs | 0.1111 | 0.5185 | 0.3704 | 0.2 | 3.1852 | 4.1111 | 3.1786 | 3.1136 | 2.4444 | Learn here |
| K16 | Process instruments and transmitters | 0.2963 | 0.3333 | 0.3704 | 0.2 | 3.5926 | 3.6667 | 1.2143 | 2.6818 | 5.9444 | Learn here |
| K17 | Calibration methods and measurement uncertainty | 0.0385 | 0.6923 | 0.2692 | 0.2 | 2.2963 | 2.6667 | 0.8929 | 1.3409 | 6 | Learn here |
| K18 | Loop tuning and distributed control systems | 0.0741 | 0.5185 | 0.4074 | 0 | 2.7407 | 2.7778 | 0.8214 | 1.0909 | 4 | Learn here |
| K19 | Historian and SCADA use | 0.0769 | 0.3462 | 0.5769 | 0 | 2.1852 | 4.5556 | 4.2857 | 1.1364 | 4 | Learn here |
| K20 | Control-system backup, change control and cyber hygiene | 0.0769 | 0.5 | 0.4231 | 0 | 1.5556 | 4.1111 | 3.0357 | 1.1364 | 3.6111 | Learn here |
| K21 | Mechanical drives, bearings and alignment | 0.2692 | 0.4231 | 0.3077 | 0.4 | 1.963 | 2.1111 | 2.5 | 2.0909 | 1.4444 | Learn here |
| K22 | Hydraulics and pneumatics | 0.4074 | 0.3333 | 0.2593 | 0 | 2.4815 | 2.6667 | 2.6071 | 2.2045 | 2.4444 | Split opinion: teach early |
| K23 | Welding and fabrication | 0.2857 | 0.2857 | 0.4286 | 0 | 0.3333 | 0.2222 | 0.3571 | 1.0909 | 0.4444 | Not needed |
| K24 | Machining and precision fitting | 0.2308 | 0.3846 | 0.3846 | 0 | 0.6296 | 0.3333 | 0.3571 | 0.8864 | 1.3889 | Not needed |
| K25 | Converting process knowledge | 0 | 0.6296 | 0.3704 | 0.2 | 3.4074 | 3.6667 | 5.5714 | 2.2727 | 1.8889 | Learn here |
| K26 | Papermaking process knowledge | 0 | 0.6923 | 0.3077 | 0 | 2.3333 | 2.3333 | 0.4643 | 2.4545 | 3.6667 | Learn here |
| K27 | Structured problem solving under time pressure | 0.9259 | 0.0741 | 0 | 1 | 5.1481 | 5.3333 | 5.1071 | 4.6818 | 5.0556 | Bring on day one |
| K28 | Technical records and work orders | 0.4815 | 0.2222 | 0.2963 | 0.2 | 3.8889 | 4 | 3.8929 | 3.5455 | 5.3333 | Split opinion: teach early |
| K29 | Applied shop mathematics | 0.7407 | 0.1852 | 0.0741 | 1 | 3.7778 | 3.8889 | 3.4643 | 3.9091 | 4.7222 | Bring on day one |
| K30 | Explaining technical matters to crews and coaching others | 0.4815 | 0.2963 | 0.2222 | 0.4 | 3.3704 | 3.8889 | 3.7857 | 3.2955 | 3.4444 | Split opinion: teach early |
| K31 | Product quality standards and inspection methods | 0.2692 | 0.5385 | 0.1923 | 0 | 2.037 | 2.3333 | 4.4286 | 1.3409 | 4.4444 | Learn here |
| K32 | Boiler, steam and condensate systems | 0 | 0.7778 | 0.2222 | 0 | 0.4074 | 0.4444 | 0.3214 | 0.6591 | 1.2222 | Not needed |
|   | Number of items read as "bring on day one" | 6 |   |   |   |   |   |   |   |   |   |
| The answers describe the job as it is today. "Day one" means the first day in a 4410 seat. A trainee takes the seat at sign-off, so these are things a trainee must have by the end of the first part of training, not all on the day the class starts. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Families\_map**

| Job families and the picture in the report |   |   |   |   |
|---|---|---|---|---|
| Job | Family | Across | Up | Training weeks |
| Controls and Automation Technician | A Electrical and controls | -0.536 | -0.274 | 39.9537 |
| Industrial Electrician | A Electrical and controls | -0.511 | -0.389 | 58.4438 |
| Instrument and Calibration Technician | A Electrical and controls | -0.355 | 0.049 | 47.3611 |
| Line Systems Operator, Walthall | C Converting lines | -0.294 | 0.425 | 52.756 |
| Engineering Technician | B/A Between families | -0.065 | -0.454 | 78.8813 |
| Plant Systems Support Specialist | E Plant IT | -0.351 | 0.785 | 98.6966 |
| Powerhouse Operator | D Paper mill operating | 0.437 | -0.089 | 98.8626 |
| Packaging Line Mechanic | B Mechanical | 0.221 | -0.368 | 102.444 |
| Stock Preparation Control Operator | D Paper mill operating | 0.445 | 0.451 | 107.149 |
| Millwright / Maintenance Mechanic | B Mechanical | 0.367 | -0.536 | 109.593 |
| Paper Machine Operator | D Paper mill operating | 0.617 | 0.19 | 111.631 |
| Machinist | B Mechanical | 0.511 | -0.42 | 112.757 |
| Line Systems Operator, Commerce Road | C Converting lines | 0.125 | 0.126 | 119.934 |
| Quality Inspector | C Converting lines | 0.154 | 0.36 | 122.128 |
| Controls technician, 2028 | A (by 2028) | -0.765 | 0.146 |   |
| Families come from joining the jobs whose technical-task profiles are most alike, step by step (average linkage on 1 minus the correlation). The map places jobs so that distance on the page is as close as it can be to 1 minus the correlation (multidimensional scaling, with near pairs given more … |   |   |   |   |
| Order in which jobs join (fixed result) |   |   |   |   |
| This | joins | At distance | Jobs in group |   |
| 4320 | 4410 | 0.079 | 2 |   |
| 4310 | 4315 | 0.185 | 2 |   |
| 4350 | 4310 + 4315 | 0.282 | 3 |   |
| 5230-CR | 5310 | 0.34 | 2 |   |
| 5110 | 5140 | 0.41 | 2 |   |
| 4330 | 4320 + 4410 | 0.468 | 3 |   |
| 5230-W | 5230-CR + 5310 | 0.479 | 3 |   |
| 5160 | 5110 + 5140 | 0.491 | 3 |   |
| 4510 | 4350 + 4310 + 4315 | 0.522 | 4 |   |
| 5160 + 5110 + 5140 | 4510 + 4350 + 4310 + 4315 | 0.755 | 7 |   |
| 5230-W + 5230-CR + 5310 | 5160 + 5110 + 5140 + 4510 + 4350 + 4310 + 4315 | 0.817 | 10 |   |
| 4330 + 4320 + 4410 | 5230-W + 5230-CR + 5310 + 5160 + 5110 + 5140 + 4510 + 4350 + 4310 + 4315 | 0.899 | 13 |   |
| 6120 | 4330 + 4320 + 4410 + 5230-W + 5230-CR + 5310 + 5160 + 5110 + 5140 + 4510 + 4350 + 4310 + 4315 | 1.024 | 14 |   |
| Engineering Technician joins the mechanical family last (0.52) and is nearly as close to Industrial Electrician (see Similarity), so the report shows it between families. Line Systems Operator at Walthall shares the running tasks of the converting family but, on skill levels, sits nearer the 2028 … |   |   |   |   |

**Sheet: Robustness**

| Does the answer hold if the data are read differently? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Fixed results from a script (resampling cannot be done in cell formulas). Method is in the notes. |   |   |   |   |   |   |   |   |
| Job | Forms used | Training weeks | Low end | High end | Lowest, dropping one panelist | Highest, dropping one panelist | Supervisor forms only | Share of resamples over 65 weeks |
| Controls and Automation Technician (4410) | 27 | 39.9537 | 36.0275 | 48.037 | 38.6088 | 42.0301 | 48.3556 | 0 |
| Industrial Electrician (4320) | 44 | 58.4438 | 53.6761 | 65.1865 | 57.2955 | 60.483 | 69.9444 | 0.0295 |
| Instrument and Calibration Technician (4330) | 18 | 47.3611 | 42.4858 | 54.0594 | 45.7049 | 48.5486 | 60.75 | 0 |
| Line Systems Operator, Walthall (5230-W) | 28 | 52.756 | 47.3313 | 59.4966 | 51.2857 | 55.0893 | 60.25 | 0 |
| Engineering Technician (4510) | 11 | 78.8813 | 73.0728 | 84.846 | 77.7188 | 80.6705 | 86.1389 | 1 |
| Plant Systems Support Specialist (6120) | 13 | 98.6966 | 91.7816 | 106.209 | 96.6514 | 100.94 | 107.958 | 1 |
| Powerhouse Operator (5160) | 19 | 98.8626 | 93.2513 | 105.34 | 97.1924 | 100.911 | 110.889 | 1 |
| Packaging Line Mechanic (4315) | 28 | 102.444 | 96.0972 | 108.384 | 101.04 | 104.75 | 98.6806 | 1 |
| Stock Preparation Control Operator (5140) | 24 | 107.149 | 101.316 | 113.324 | 105.438 | 109.281 | 109.75 | 1 |
| Millwright / Maintenance Mechanic (4310) | 62 | 109.593 | 104.021 | 114.481 | 108.215 | 111.808 | 117.514 | 1 |
| Paper Machine Operator (5110) | 50 | 111.631 | 106.157 | 117.425 | 110.169 | 113.635 | 110.931 | 1 |
| Machinist (4350) | 12 | 112.757 | 104.68 | 121.077 | 111.156 | 114.688 | 113.014 | 1 |
| Line Systems Operator, Commerce Road (5230-CR) | 48 | 119.934 | 113.648 | 126.291 | 118.219 | 122.156 | 126.104 | 1 |
| Quality Inspector (5310) | 30 | 122.128 | 116.272 | 129.206 | 120.194 | 124.321 | 126.972 | 1 |
| Low and high end: 2,000 resamples of both the incumbent forms and the nine panelists; the middle 95 percent of results. Averages from few forms are noisier and push the shortfall up, because any level below 2028 counts and any above does not. Supervisor-only figures rest on 2 to 6 forms per job and … |   |   |   |   |   |   |   |   |
| Reading: the three source jobs pass and the rest fail however the data are cut, with one caution. Electricians have the thinnest margin: 58 of 65 weeks, the top of their range touches 65, and their five supervisors alone give about 70. That is why the report asks for an entry check on each person … |   |   |   |   |   |   |   |   |
| Does a job differ by site? (kept incumbent forms) |   |   |   |   |   |   |   |   |
| Job | Site | Forms | Match to own job average | Training weeks |   |   |   |   |
| Millwright / Maintenance Mechanic (4310) | Bellwood Mill | 48 | 0.9994 | 109.347 |   |   |   |   |
| Millwright / Maintenance Mechanic (4310) | Commerce Road | 9 | 0.9892 | 111 |   |   |   |   |
| Millwright / Maintenance Mechanic (4310) | Walthall | 5 | 0.9802 | 109.422 |   |   |   |   |
| Packaging Line Mechanic (4315) | Commerce Road | 10 | 0.9927 | 97.8361 |   |   |   |   |
| Packaging Line Mechanic (4315) | Walthall | 18 | 0.9975 | 105.375 |   |   |   |   |
| Industrial Electrician (4320) | Bellwood Mill | 21 | 0.9954 | 57.4167 |   |   |   |   |
| Industrial Electrician (4320) | Commerce Road | 13 | 0.991 | 59.8825 |   |   |   |   |
| Industrial Electrician (4320) | Walthall | 10 | 0.9845 | 60.2639 |   |   |   |   |
| Instrument and Calibration Technician (4330) | Bellwood Mill | 12 | 0.9958 | 47.9583 |   |   |   |   |
| Instrument and Calibration Technician (4330) | Commerce Road | 3 | 0.9708 | 48.25 |   |   |   |   |
| Instrument and Calibration Technician (4330) | Walthall | 3 | 0.9536 | 48.1944 |   |   |   |   |
| Machinist (4350) | Bellwood Mill | 12 | 1 | 112.757 |   |   |   |   |
| Controls and Automation Technician (4410) | Bellwood Mill | 12 | 0.992 | 38.9306 |   |   |   |   |
| Controls and Automation Technician (4410) | Commerce Road | 8 | 0.9859 | 46.7431 |   |   |   |   |
| Controls and Automation Technician (4410) | Walthall | 7 | 0.9761 | 37.3056 |   |   |   |   |
| Engineering Technician (4510) | Bellwood Mill | 6 | 0.9793 | 82.5972 |   |   |   |   |
| Engineering Technician (4510) | Commerce Road | 3 | 0.9377 | 77.1389 |   |   |   |   |
| Engineering Technician (4510) | Walthall | 2 | 0.8896 | 71.5556 |   |   |   |   |
| Paper Machine Operator (5110) | Bellwood Mill | 50 | 1 | 111.631 |   |   |   |   |
| Stock Preparation Control Operator (5140) | Bellwood Mill | 24 | 1 | 107.149 |   |   |   |   |
| Powerhouse Operator (5160) | Bellwood Mill | 19 | 1 | 98.8626 |   |   |   |   |
| Line Systems Operator, Commerce Road (5230-CR) | Commerce Road | 48 | 1 | 119.934 |   |   |   |   |
| Line Systems Operator, Walthall (5230-W) | Walthall | 28 | 1 | 52.756 |   |   |   |   |
| Quality Inspector (5310) | Bellwood Mill | 11 | 0.9932 | 121.7 |   |   |   |   |
| Quality Inspector (5310) | Commerce Road | 11 | 0.994 | 121.755 |   |   |   |   |
| Quality Inspector (5310) | Walthall | 8 | 0.9906 | 123.708 |   |   |   |   |
| Plant Systems Support Specialist (6120) | Bellwood Mill | 6 | 0.9901 | 103.153 |   |   |   |   |
| Plant Systems Support Specialist (6120) | Commerce Road | 4 | 0.9818 | 94.7153 |   |   |   |   |
| Plant Systems Support Specialist (6120) | Walthall | 3 | 0.9717 | 96.7222 |   |   |   |   |
| The two Line Systems Operator jobs match each other at only 0.61 and are 67 training weeks apart, so they are treated as two jobs. Every other job matches its own average at 0.89 or better at each site. |   |   |   |   |   |   |   |   |

… (17 more sheets in the original file: Seat\_caps, Class\_plan, Projection, Movement, Source\_jobs, Region, Entry\_rule, D\_Task, D\_KSA, D\_Panel\_task, D\_Panel\_KSA, D\_Roster, D\_Moves, D\_Separations, D\_Requisitions, D\_FieldLog, D\_Region)

## Controls\_Technician\_Study\_Report.docx

[Open the file](output/Controls_Technician_Study_Report.docx) · Word document, 376 KB

**To:** Tariq Dubois, Vice President, Manufacturing **Copy:** Olivia Barnes, Chief Human Resources Officer  
**From:** Job Analysis and Workforce Research **Date:** April 2026 **Study:** JA-2026-03

**Take a 15-seat plan to the plant managers on May 12, not 18, and draw it from three jobs: 7 electricians, 6 line systems operators from Walthall and 2 instrument technicians from Bellwood.** Replace the degree or journeyman card with an entry check. Do not give a date when the vacancies will be gone. On our planning numbers about 7 of 45 seats will still be empty at the end of 2028, and it gets worse before it gets better.

[TABLE]

##### Why

- **The job is moving away from the electrician's job.** Today the two are close to the same. By the end of 2028 the work is controller programs, networks, robots and cameras, and the Walthall operators already do a good part of that.

- **Only three jobs can get there in time.** A trainee has about 65 usable training weeks in an 18-month class. On average instrument technicians need 47, Walthall operators 53 and electricians 58. The next closest job needs 79. The line mechanics need 102.

- **The 15 percent rule stops you at 7 electricians.** All three classes overlap from June 2027 through February 2028, so they count together. Leave the other 3 seats empty. No other job passes the training test.

- **The cost falls on the electricians.** They have 6 empty seats now. At today's hiring pace that becomes about 20 by the end of 2028 with this plan, and about 31 with 18 of them in the program. Section 4 sets a condition on releasing the second group.

- **The program cannot help before March 2028,** when class 1 signs off. Empty seats rise from 5 now to about 14 in late 2027. Of 15 trainees, plan on 12 signing off.

##### What we need from the May 12 meeting

1.  Agreement to the seats and classes above.

2.  Replacement hiring opened now for the six people leaving in class 1. An instrument technician takes about six months to replace from outside and an electrician about four.

3.  The degree, card and five-year minimum dropped for this program, and the entry check in section 4 used in its place.

4.  A priced plan to cover Walthall controls from about May 2027, when the integrator's 90 days end, to March 2028. The roadmap says this help is not in the plan.

#### Your April 9 email, point by point

| **What you wrote**                                                                                  | **What the study found**                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| All 18 seats to our electricians                                                                    | **No: 7 at most.** Eighteen is 31% of the electricians we have, about twice the share the plant managers agreed to. It would leave about 31 of our 64 electrician seats empty by the end of 2028 at the pace we hire today. The plan here leaves about 20, which is already too many (section 4).                                                                                                                                                                                  |
| It is basically the same job with a laptop, and the 2019 study said so                              | **True of today's job, not of the one you are training for.** The 2019 figure holds up on this year's data. But half of what the two jobs shared was relay panels, starters and drives, and the relay and starter work is shrinking fast. The 2019 study also came before Walthall's automated lines, so it never saw that operator job.                                                                                                                                           |
| More than 500 electrician openings a year, so backfilling is no worry                               | **An opening is a job someone is trying to fill, not a person looking for one.** Against 533 openings a year, about 137 apprentices finish and stay in the region. Employers see 1.7 qualified applicants per posting. We have 6 electrician seats empty now and take 120 days to fill one. Two new plants will hire 70 more.                                                                                                                                                      |
| Commerce Road line mechanics already do a good deal of this work, and the questionnaires show it    | **They do not, once one session is set aside.** It produced 24 forms in 28 minutes, against an average of 83. The answers were nearly identical, and they rate robot recovery as important at a site that has no robots. The other ten mechanics there, their four supervisors and the Walthall mechanics describe a mechanical job, 102 training weeks away. Earl stepped in that day because Kelly was out sick, and we can rerun the session after the outage if he would like. |
| Keep the degree or card as the floor. Everyone who has made it had one or the other, or close to it | **10 of our 30 signed-off technicians have neither.** They took 14 months on average to sign off; those with one took 15. Three people have tried the job since 2021 and gone back, and all three had one. The floor would shut out 40 of 44 Walthall operators.                                                                                                                                                                                                                   |
| Give me a date when the 4410 vacancies are gone                                                     | **There is no honest date inside 2028.** You can say this: "About 14 seats will be empty in late 2027. The first trainees sign off in March 2028. We plan to be down to about 7 by the end of 2028." Zero by December 2028 needs every trainee to pass, hiring to hold up and almost nobody to quit.                                                                                                                                                                               |

#### 1. What the job asks today, and by the end of 2028

We compared what our technicians told us this winter with what Omar's nine-member panel expects at the end of 2028. Of 53 technical tasks, 14 are important today. By 2028 it is 30. Ratings run from 0 (not part of the job) to 5 (critical).

|             | **Work**                                                       | **Today** | **2028** |
|-------------|----------------------------------------------------------------|-----------|----------|
| **Shrinks** | Relay panels                                                   | 4.4       | 1.7      |
|             | Motor starters and contactors                                  | 4.4       | 2.0      |
| **Stays**   | Tracing electrical faults with a meter and drawings            | 4.6       | 4.0      |
|             | Replacing sensors, switches and wiring                         | 4.4       | 4.3      |
| **Grows**   | Reading controller (PLC) logic live to find why a line stopped | 3.9       | 4.8      |
|             | Changing controller logic to fix a fault or add a device       | 2.7       | 4.1      |
|             | Backing up, comparing and restoring programs                   | 2.0       | 4.0      |
|             | Finding and fixing industrial network faults                   | 1.9       | 4.1      |
|             | Recovering a robot after a fault or collision                  | 1.3       | 4.6      |
|             | Teaching robot positions                                       | 0.4       | 3.2      |
|             | Setting up cameras and code readers                            | 1.0       | 3.3      |

**Bring on day one.** Roughly three in four or more of our technicians say these six things are needed on the first day in the seat: electrical theory, reading schematics, fault-finding with meters, electrical safe work, solving problems under pressure, and shop math. Their supervisors agree. A trainee takes the seat at sign-off, so the electrical items can be taught first, inside the program.

**Learn here.** Nearly everything that grows can be learned here: robots, cameras, servo motion, networks, operator screens, backups and changing controller logic. For most of these, half or more of our technicians say six months is enough to reach the level they use today. The 2028 level takes longer. Reading controller logic splits opinion (52% say day one), so teach it early.

**One thing you did not ask.** The 31 technicians you have today are themselves about 40 training weeks short of the 2028 job on average. The program covers trainees only. They need a plan too, and the money from the 3 unused seats could start it.

#### 2. How the other jobs relate

In the picture, jobs close together have much the same important tasks. Thick gray lines join the closest pairs. Green jobs can reach the 2028 job within a class; the figure under each is the training weeks it needs. Follow the arrow: the controls job is moving away from the electricians and toward the Walthall lines.

(picture: Map of the 13 jobs, with Line Systems Operator split by site. Electricians, instrument technicians and Walthall operators are shown in green as able to reach the 2028 controls job within a class.)

Figure 1. How the jobs relate. Distances are close but not exact; the workbook has every pair.

**They fall into five groups:** electrical and controls, mechanical, converting lines, paper mill operating, and plant IT on its own. Engineering Technician sits between the first two. The table scores how well each job matches the controls job: 100 is the same tasks in the same order of importance, and around 0 is no more alike than chance.

| **Job**                                                                                                | **Match today** | **Match 2028** | **Training weeks** | **How to read it**                                                                        |
|--------------------------------------------------------------------------------------------------------|-----------------|----------------|--------------------|-------------------------------------------------------------------------------------------|
| Instrument and Calibration Technician                                                                  | 62              | 48             | 47                 | **Close.** Best start on instruments and networks                                         |
| Line Systems Operator, Walthall                                                                        | 16              | 52             | 53                 | **Close by 2028.** Strong on robots, screens and cameras; weak on electrical              |
| Industrial Electrician                                                                                 | 92              | 42             | 58                 | **Close today, less so by 2028.** Strong on power and wiring; weak on programs and robots |
| Engineering Technician                                                                                 | 44              | 3              | 79                 | Looks close: drawings and start-ups. Little hands-on fault-finding                        |
| Plant Systems Support Specialist                                                                       | 0 or below      | 29             | 99                 | Looks close: networks and backups. No electrical work                                     |
| Packaging Line Mechanic                                                                                | 21              | 0 or below     | 102                | Looks close: same machines. The work is mechanical                                        |
| Line Systems Operator, Commerce Road                                                                   | 0 or below      | 0 or below     | 120                | Looks close: same title as Walthall. No robots, cameras or networked lines                |
| Powerhouse, stock preparation and paper machine operators, millwrights, machinists, quality inspectors | 16 or below     | 0 or below     | 99 to 122          | Not close. Different work                                                                 |

**One title, two jobs.** Line systems operators at Walthall and Commerce Road share a description, but their task lists match at only 61, and they stand 53 and 120 weeks from the 2028 job. Seats should go to the Walthall job only.

**The line mechanics.** The set-aside session matters. Left in, it would bring the line mechanics down to 63 weeks and just inside the limit. Their record agrees with the rest of the data: two moved into controls since 2021 and one signed off.

#### 3. How many we need, and what to expect from outside

**We need about 25 technicians between now and December 31, 2028:** 5 for seats empty today, 9 for seats the roadmap adds, and about 11 to replace people who retire or leave. Nine of our 31 technicians can draw a full pension by then. We expect about 6 hires from outside and 12 trainees signed off. That leaves about 7 short.

(picture: Seats rise from 36 to 45 by April 2028. Filled seats fall to about 28 by early 2028, then rise to about 38 as classes sign off.)

Figure 2. Controls technician seats and people in them. The shaded area is empty seats.

|               | **Seats** | **Filled** | **Empty** | **What changes**                                                       |
|---------------|-----------|------------|-----------|------------------------------------------------------------------------|
| April 1, 2026 | 36        | 31         | 5         |                                                                        |
| End of 2026   | 36        | 30         | 6         | Retirements begin to outrun hiring                                     |
| End of 2027   | 42        | 28         | 14        | Walthall Lines 8 and 9 add four seats; Commerce Road Line 4 adds two   |
| End of 2028   | 45        | 38         | 7         | PM2 adds four; Lines 2 and 3 take one away; about 12 trainees sign off |

**How wrong could this be?** If every trainee passes, few people quit and outside hiring holds at its past pace, the gap closes in December 2028. If hiring and training go poorly it is about 12. With outside hires alone it is about 19. Keeping ordinary 4410 postings open beside the program, at their past pace, could bring it down to about 2. But most of those moves have come from electricians, who are short already.

**From outside, expect about two people a year.** The occupation is growing (12% over ten years) but small: about 16 openings a year across all employers in the region. We need about 9 a year. About 48 people a year finish a related college program and stay. A drug plant in Henrico and a battery separator plant near Petersburg plan to hire 110 technicians from late 2026 through 2028, and those jobs are not in the regional projections. We averaged 157 days to fill a seat from outside, and 11 of our last 35 requisitions were cancelled or still open at year end.

The jobs we would draw from face different markets. Electricians are growing 10% in the region and are short everywhere. Packaging operators are growing 4% and are easy to find.

#### 4. Who goes, in which class, and what to ask of them

##### Why these people in this order

- **Class 1 takes three Walthall operators** five months before Lines 8 and 9 start, so replacements can learn the job first. **Class 2 takes none,** because it begins in the start-up month. **Class 3 takes three more** after the integrator leaves.

- **Bellwood electricians and instrument technicians go early,** so the first are due back in March 2028, a month before the PM2 outage.

- **Take no operator from Walthall crew B.** It has four operators; the other crews have 11 to 16.

- **Mixed classes help.** Operators lack the electrical basics; electricians lack robots and programs. Each can show the other.

- **The track record supports it.** Since 2021, 14 people have moved into the job and 11 signed off. Electricians: 6 of 8, in 16 months on average. Walthall operators: 3 of 3, in 13 months, all on a waiver from a plant manager. Three is a small number, but none failed.

##### What it does to the jobs they leave

| **Job they leave**     | **Seats they leave** | **What to expect**                                                                                                                                                                                                                            | **What to do**                                                                                                                                                                                                           |
|------------------------|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Electricians           | 7 of 58              | The hardest hit. 21 can retire by the end of 2028. At today's hiring pace, empty seats go from 6 to about 13 with no program, and to about 20 with it.                                                                                        | Open requisitions now. Release the four in class 2 only if both class 1 replacements are hired by January 15, 2027. If not, send fewer. Start growing electricians too: four millwrights have made that move since 2021. |
| Instrument technicians | 2 of 22              | Few people, slow to replace: 188 days. 9 can retire by the end of 2028. Calibration records face customer audits.                                                                                                                             | Open the first requisition now, the second by August. Never have both gone with no replacement in place.                                                                                                                 |
| Walthall operators     | 6 of 44              | Quick to hire: 32 days and 9.6 qualified applicants per posting. But the new lines need 12 more. With turnover, Walthall must find about 20 by the end of February 2027, against about 7 at its past pace. Only three are due to the program. | Offer Commerce Road operators early transfers. Their site loses 12 seats after December 2027. About 22 people a year leave that job there, so holding openings from mid-2027 should cover the cut.                       |

##### What to ask of someone to get in

Drop the degree, card and five years. They did not separate those who made it from those who went back, and none of them tests what the job needs. Use one entry check for everyone, whatever job they come from:

| **When**                | **What to check**                                                                                                                                                                                                            |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **To get in**           | A bench fault-finding exercise done under time pressure, and applied shop math. A short lesson on reading a wiring diagram, then a test on it. Safe work habits, from the supervisor. At least 12 months in the present job. |
| **First part of class** | Electrical theory, schematics, meters and electrical safe work. Walthall operators need about 13 weeks on these. No one works on live equipment until the controls supervisor passes them.                                   |
| **Before sign-off**     | The controls supervisor passes them on the 2028 job, not today's: programs, networks, robots and cameras as well as power.                                                                                                   |

Use each person's results to set their training plan. The weeks in this report are averages, and electricians have the least room, so some will need more than a class can give. Set the pass marks with the controls supervisors before anyone applies, and have HR review who passes after class 1. Do not use age or retirement dates to choose.

#### 5. How sure we are, and what we assumed

**The questionnaire holds up.** Of 460 forms from people in the jobs we used 414. We took out 9 from people under six months in the job, 13 that claimed work that does not exist, and the 24 from the session above. We checked the results against 49 supervisor forms. The same three jobs come out on top however we cut the data. The thinnest margin is the electricians': 58 weeks against a limit of 65. The forms from their five supervisors alone would put them at about 70, so the entry check matters most for them.

**What we assumed.** Change any of these in the workbook and the numbers follow.

- One more person on shift around the clock means four seats, one per crew. That leaves no cover for vacation or sickness. At five, the need rises by two.

- People leave at the rate of the past five years, and retire at the rate others have once eligible.

- Outside hiring runs at its past pace in 2026 and three-quarters of it after that, because of the two new plants.

- 79% of trainees sign off, as in 2021 to 2025, and they take the full 18 months.

- The program replaces ordinary postings into the job. Enough people apply and pass; nobody has been asked yet.

**One record to check.** The files show 13 outside hires into the job since 2021, but only seven people hired that way are on the roster. Some have left; we could not match them all. If seven is the true count, expect about four outside hires through 2028, not six.

**Follow-ups outside this study.** The controls technician description and minimums date from 2019 and no longer fit. The line systems operator description covers two different jobs. Omar should settle who recovers the robots in 2028: at Walthall the line crew does it now, and his panel gives it to the technicians. We did not look at pay, grades or exempt status.
