# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brierfield\_requirements\_workbook.xlsx

[Open the file](output/Brierfield_requirements_workbook.xlsx) · Excel workbook, 5.4 MB

**Sheet: Read me**

- Brierfield Imaging Partners: requirements for reading services from April 6, 2026
- Calculations behind the statement of requirements. Kept by S. Delgado.
- What this does
- It takes every exam in your log of November 3 to December 12, 2025, and runs it again over the lines and settings you choose, at the volume of the month you choose. It then counts how many would reach the reading list in time. It also works out the coach, the archive, the cost and the dates.
- To rerun it
- 1. Go to the Inputs sheet. Change a yellow cell.
- 2. Wait a few seconds for the Replay sheet to recalculate (about 11,700 rows).
- 3. Read the Results, Costs, Coach, Archive and Dates sheets.
- When volumes change
- New year of billing figures: on the Volumes sheet, move the newest block down into the older one and type the new year above. Type that year's holidays, and change "Year of the newest counts" on Inputs. Growth follows by itself. The first checks will then ask you to look, because they compare with 2025.
- Different growth: set "Growth basis" to 2 on Inputs and type one rate.
- More or fewer urgent care exams: change the two figures in section D of Inputs (up to 16 CT and 28 X-ray a weekday).
- Another month: change the month in section A. Another line speed: change it in section A; the price follows on Costs (Case 4).
- First thing to replace: the CT and MR compression of 2.0 is assumed. Put in the measured figure once the Corvane scanners are changed in February.
- The sheets
- Inputs: all assumptions, each with its source.   Results: share on time, by site and case.   Costs: price against the Board's limit.   Dates: lead times.
- Coach: sending without loss, cellular plan, the road run.   Archive: what moves, five-year need, night copy, date the archive fills.
- Volumes: your counts and growth.   Sizes: MB per exam.   Lines: real speed for images.   Options tried: line choices compared.   Checks: model against log.   Replay: the exams.
- Colors
- Yellow with blue figures: an input. Green: a main result carried elsewhere. White: a calculation; do not type over it.
- Limits
- The Options tried sheet holds recorded results of earlier runs and does not change by itself. In the replay, the wait behind other exams at Randolph Road is a calculated chance, not an exact queue; it was compared with an exact queue and agreed within one or two exams in 100. Line faults are not included. Section A, Case 5 shows an outage at Randolph Road.

**Sheet: Inputs**

| Inputs: everything you can change |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells with blue figures are yours to change. Everything else in the workbook follows from them. |   |   |   |   |   |   |   |
| A. Five cases run side by side |   |   |   |   |   |   |   |
| Setting | Unit | Case 1<br>As it stands<br>on April 6 | Case 2<br>April, settings<br>changed only | Case 3<br>October, settings<br>changed only | Case 4<br>October,<br>full plan | Case 5<br>October, main line<br>down, STAT only | Source or reason |
| Month of 2026 whose volume is used | name | Apr | Apr | Oct | Oct | Oct | October is the heaviest month (breast cancer awareness). Type a three-letter month. |
| Gastonia urgent care contract running (1 yes, 0 no) | 1/0 | 0 | 0 | 1 | 1 | 1 | Minutes 6.2, from July 1 |
| Concord unit is tomosynthesis (1 yes, 0 no) | 1/0 | 0 | 0 | 1 | 1 | 1 | Minutes 6.1, from May 18. Size per exam is then taken from Monroe, same model. |
| Prior exams sent over the line (1 yes, 0 no) | 1/0 | 1 | 0 | 0 | 0 | 0 | 0 once Fourth Creek holds the archive: the PACS asks first and skips what is held (query\_before\_send = yes). |
| Only STAT exams sent (1 yes, 0 no) | 1/0 | 0 | 0 | 0 | 0 | 1 | Rule for a day when Randolph Road runs on the wireless path. |
| Screening held at the units until night (1 yes, 0 no) | 1/0 | 0 | 0 | 0 | 0 | 0 | Left at 0: the plan passes without it. Whether the units can hold screening alone is not confirmed. |
| Randolph Road line, each way | Mbps | 100 | 100 | 100 | 200 | 50 | Carrier letter. Case 5 is the fixed wireless path. |
| Gastonia line, upload | Mbps | 20 | 20 | 20 | 20 | 20 | 20 = today's cable. 50, 100, 200 or 500 = new fiber. |
| Monroe line, each way | Mbps | 100 | 100 | 100 | 100 | 100 | Carrier letter |
| Concord line, each way | Mbps | 25 | 25 | 25 | 100 | 100 | Carrier letter |
| Shelby line, each way | Mbps | 50 | 50 | 50 | 50 | 50 | Carrier letter |
| TCP window, Shelby CT and PACS | KB | 64 | 512 | 512 | 512 | 512 | Line tests ran at 64 KB, as the consoles and PACS do today. 512 KB is the value to set. |
| CT and MR compression at Gastonia, Monroe, Concord | times smaller | 1 | 2 | 2 | 2 | 2 | ASSUMED 2.0 for JPEG lossless (.4.70). The PACS's own JPEG 2000 gets 2.3. Replace with the February measurement. |
| PACS waiting time, CT, MR and X-ray | seconds | 300 | 60 | 60 | 60 | 60 | PACS export: 300 for all today; 30 is the lowest allowed; may be set per type. |
| PACS waiting time, ultrasound | seconds | 300 | 120 | 120 | 120 | 120 | Longer, because one ultrasound clip can take up to a minute on the Gastonia line. |
| PACS waiting time, mammography | seconds | 300 | 300 | 300 | 300 | 300 | Left at 300: one tomosynthesis view from the coach can take over four minutes by cellular. |
| PACS sending limit towards Fourth Creek | Mbps | 0 | 0 | 0 | 150 | 0 | 0 = none. 150 leaves room on the 200 line for phones and records. |
| B. What counts as on time |   |   |   |   |   |   |   |
| Item | Unit | Value |   |   |   |   | Source or reason |
| STAT exam on the reading list within | minutes | 15 |   |   |   |   | Exhibit B.3 |
| Diagnostic mammogram on the list within | minutes | 20 |   |   |   |   | Dr. Novak, call of January 8 |
| Routine exam on the list within | minutes | 60 |   |   |   |   | Exhibit B.3 |
| Share that must be on time, each site, each month |   | 0.95 |   |   |   |   | Exhibit B.3; Dr. Novak "nineteen out of twenty" |
| C. How the replay works |   |   |   |   |   |   |   |
| Item | Unit | Value |   |   |   |   | Source or reason |
| Day starts at (hour) | hour | 7 |   |   |   |   | Site survey |
| Hours over which a day's images are spread | hours | 11 |   |   |   |   | PACS log: nearly all exams between 7 am and 6 pm |
| Busiest hour compared with the average hour | times | 1.4 |   |   |   |   | PACS log, checked on the Checks sheet |
| PACS looks for finished exams every | seconds | 60 |   |   |   |   | PACS export rule 12. Each exam waits between 0 and this, by the luck of the moment. |
| Fourth Creek gateway to reading list | seconds | 10 |   |   |   |   | Exhibit B.5 |
| Speed on the Randolph Road office network | Mbps | 250 |   |   |   |   | Fitted to the PACS log (3,600 exams) |
| Size of one round trip's worth actually achieved | share | 0.956 |   |   |   |   | Shelby test: 10.9 of a possible 11.4 Mbps |
| Mammograms with priors to send | share | 0.8 |   |   |   |   | Practices no. 3, "about 8 in 10" |
| CT and MR with priors to send | share | 0.45 |   |   |   |   | Practices no. 3, "a little under half" |
| X-ray and ultrasound with priors to send | share | 0.2 |   |   |   |   | Practices no. 3, "about 1 in 5" |
| Priors per exam | exams | 2 |   |   |   |   | Exhibit B.4 |
| D. Growth and new work |   |   |   |   |   |   |   |
| Item | Unit | Value |   |   |   |   | Source or reason |
| Year of the newest counts on the Volumes sheet | year | 2025 |   |   |   |   | Change to 2026 when you type the 2026 counts over the 2025 block |
| Growth basis: 1 = by type from your records, 2 = one rate for all | 1 or 2 | 1 |   |   |   |   | See Volumes sheet |
| One rate for all types, if basis is 2 | per year | 0.04 |   |   |   |   | Minutes 6.3 |
| Growth for the coach | per year | 0.043 |   |   |   |   | May to December 2025 against the same months of 2024. 2024 as a whole cannot be used: service began in March. |
| Urgent care CT per weekday | exams | 8 |   |   |   |   | Minutes 6.2. The replay has room for up to 16. |
| Urgent care X-ray per weekday | exams | 14 |   |   |   |   | Minutes 6.2. The replay has room for up to 28. |
| Urgent care contract starts | date | 2026-07-01 |   |   |   |   | Minutes 6.2 |
| Concord tomosynthesis starts | date | 2026-05-18 |   |   |   |   | Minutes 6.1 |
| E. Coach |   |   |   |   |   |   |   |
| Item | Unit | Value |   |   |   |   | Source or reason |
| Exams per working day, usual | exams | 24 |   |   |   |   | Coach sheet of the survey |
| Exams per working day, October | exams | 30 |   |   |   |   | Coach sheet of the survey |
| Working days in a usual month | days | 20 |   |   |   |   | Monday to Thursday, most Fridays |
| Cellular plan, full speed up to | GB a month | 100 |   |   |   |   | Harbor Wireless Fleet 100 |
| Speed after that | Mbps | 0.6 |   |   |   |   | Harbor Wireless Fleet 100 |
| Cellular speed, usual | Mbps | 8 |   |   |   |   | PACS log, days with signal (median) |
| Cellular speed, slowest test | Mbps | 4.4 |   |   |   |   | Line tests, Cherryville |
| Sending from the Gastonia bay starts at (hour, 24 h clock) | hour | 21 |   |   |   |   | After urgent care closes at 8:30 pm |

… (13 more rows in the original file)

**Sheet: Results**

| Results: how many exams reach the reading list in time |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Green meets the 95 in 100 that is asked; red does not. Change the Inputs sheet and these follow. |   |   |   |   |   |   |
| STAT: share within 15 minutes |   |   |   |   |   |   |
| Case | Randolph Road | Gastonia | Monroe | Concord | Shelby | All sites |
| Case 1: as it stands on April 6 | 0.9936 | 0.7695 | 0.9706 | 0.978 | 0.7423 | 0.8947 |
| Case 2: April, settings changed only | 1 | 0.9969 | 1 | 1 | 1 | 0.9992 |
| Case 3: October, settings changed only | 1 | 0.9989 | 0.9804 | 0.6593 | 1 | 0.981 |
| Case 4: October, full plan | 1 | 1 | 1 | 1 | 1 | 1 |
| Case 5: October, main line down, STAT only | 1 | 0.9947 | 0.9951 | 0.989 | 0.9485 | 0.991 |
| Diagnostic mammograms: share within 20 minutes |   |   |   |   |   |   |
| Case | Randolph Road | Gastonia | Monroe | Concord | Shelby |   |
| Case 1: as it stands on April 6 | 1 | - | 0.978 | 1 | - |   |
| Case 2: April, settings changed only | 1 | - | 0.989 | 1 | - |   |
| Case 3: October, settings changed only | 1 | - | 0.956 | 0.0973 | - |   |
| Case 4: October, full plan | 1 | - | 1 | 1 | - |   |
| Case 5: October, main line down, STAT only | - | - | - | - | - |   |
| Routine exams and screening: share within 60 minutes |   |   |   |   |   |   |
| Case | Randolph Road | Gastonia | Monroe | Concord | Shelby |   |
| Case 1: as it stands on April 6 | 1 | 1 | 1 | 1 | 1 |   |
| Case 2: April, settings changed only | 1 | 1 | 1 | 1 | 1 |   |
| Case 3: October, settings changed only | 1 | 1 | 1 | 0.9794 | 1 |   |
| Case 4: October, full plan | 1 | 1 | 1 | 1 | 1 |   |
| Case 5: October, main line down, STAT only | - | - | - | - | - |   |
| STAT: minutes within which 19 of 20 arrive |   |   |   |   |   |   |
| Case | Randolph Road | Gastonia | Monroe | Concord | Shelby |   |
| Case 1: as it stands on April 6 | 10.362 | 21.2423 | 14.129 | 11.1206 | 21.4057 |   |
| Case 2: April, settings changed only | 3.6265 | 9.1209 | 6.8362 | 6.1715 | 5.7428 |   |
| Case 3: October, settings changed only | 3.8823 | 8.8512 | 10.3096 | 43.9708 | 6.9026 |   |
| Case 4: October, full plan | 3.313 | 8.1164 | 5.2346 | 4.9553 | 4.9991 |   |
| Case 5: October, main line down, STAT only | 6.8439 | 11.6087 | 10.8155 | 8.2939 | 14.8619 |   |
| Diagnostic mammograms: minutes within which 19 of 20 arrive |   |   |   |   |   |   |
| Case | Randolph Road | Gastonia | Monroe | Concord | Shelby |   |
| Case 1: as it stands on April 6 | 15.3384 | - | 19.1453 | 10.9858 | - |   |
| Case 2: April, settings changed only | 9.748 | - | 14.8307 | 7.3259 | - |   |
| Case 3: October, settings changed only | 10.2718 | - | 19.5295 | 66.0795 | - |   |
| Case 4: October, full plan | 8.5227 | - | 11.9793 | 11.6436 | - |   |
| Case 5: October, main line down, STAT only | - | - | - | - | - |   |
| Routine exams and screening: minutes within which 19 of 20 arrive |   |   |   |   |   |   |
| Case | Randolph Road | Gastonia | Monroe | Concord | Shelby |   |
| Case 1: as it stands on April 6 | 12.229 | 17.5482 | 16.4233 | 10.8971 | 16.295 |   |
| Case 2: April, settings changed only | 8.4416 | 6.8884 | 12.5331 | 6.8429 | 4.2542 |   |
| Case 3: October, settings changed only | 8.552 | 7.3395 | 15.5114 | 50.8587 | 5.1451 |   |
| Case 4: October, full plan | 7.698 | 6.694 | 10.3454 | 10.0421 | 3.8561 |   |
| Case 5: October, main line down, STAT only | - | - | - | - | - |   |
| How to read this |   |   |   |   |   |   |
| Minutes run from the last image on the device to the exam on Fourth Creek's reading list: site line, PACS waiting time, queue at Randolph Road, line to Fourth Creek. |   |   |   |   |   |   |
| The replay keeps the real order and sizes of your exams and packs them closer together to reach the month chosen. It is a forecast, not a promise; a line fault is not in it. |   |   |   |   |   |   |
| The coach is on its own sheet, because its exams are due by 6 am and not in minutes. |   |   |   |   |   |   |

**Sheet: Costs**

| Monthly cost of lines, against the limit of the Board |   |   |   |   |   |
|---|---|---|---|---|---|
| Prices: carrier letter BR-2026-0037, per month before taxes, 36-month term, orders signed by February 27, 2026. |   |   |   |   |   |
| Price by speed, \$ a month | 25 | 50 | 100 | 200 | 500 |
| Randolph Road | not offered | not offered | 540 | 790 | 1120 |
| Gastonia (new fiber) | not offered | 445 | 590 | 840 | 1170 |
| Monroe | 310 | 415 | 540 | 790 | 1120 |
| Concord | 310 | 415 | 540 | 790 | 1120 |
| Shelby | 310 | 415 | 540 | not offered | not offered |
| Gastonia, today's cable | 229 |   |   |   |   |
| Fixed wireless second path, Randolph Road | 325 |   |   |   |   |
| Most the Board allows above today | 950 |   |   |   |   |
| Second path ordered in the plan (1 yes, 0 no) | 1 |   |   |   |   |
| Plan (speeds from Inputs, Case 4) | Today, Mbps | Today, \$ | Plan, Mbps | Plan, \$ | Change, \$ |
| Randolph Road | 100 | 540 | 200 | 790 | 250 |
| Gastonia | 20 | 229 | 20 | 229 | 0 |
| Monroe | 100 | 540 | 100 | 540 | 0 |
| Concord | 25 | 310 | 100 | 540 | 230 |
| Shelby | 50 | 415 | 50 | 415 | 0 |
| Second path, Randolph Road | none | 0 | 50 wireless | 325 | 325 |
| Total |   | 2034 |   | 2839 | 805 |
| Left under the limit |   |   |   |   | 145 |
| Verdict |   |   |   |   | Within limit |
| Construction and setup charges are paid from the capital reserve (minutes 5.1) and are not in this table. The carrier has not quoted the Gastonia construction charge. |   |   |   |   |   |
| If Gastonia moves to fiber, cancel the cable within a week of the change-over: a full month of both would add \$229 to that month. |   |   |   |   |   |

**Sheet: Dates**

| Dates |   |   |   |
|---|---|---|---|
| Change the signing date or a lead time and the dates follow. |   |   |   |
| Orders signed | 2026-01-28 | Minutes 4.2 |   |
| Prices hold for orders signed by | 2026-02-27 | Carrier letter |   |
| Change of speed, business days | 10 | Carrier letter |   |
| Fixed wireless, calendar days | 30 | Carrier letter |   |
| Gastonia fiber, calendar days, shortest | 90 | Carrier letter |   |
| Gastonia fiber, calendar days, longest | 120 | Carrier letter |   |
| Pellam visit, notice in days | 21 | Mr. Baker, call of January 8 |   |
| Holidays in the period | 2026-02-16 | Presidents' Day, treated as not a business day |   |
| What | Date | Needed by | Days to spare |
| Randolph Road at 200 Mbps, if signed on the date above | 2026-02-11 | 2026-04-06 | 54 |
| Fixed wireless at Randolph Road working | 2026-02-27 | 2026-04-06 | 38 |
| Pellam visit to Shelby, if booked on the date above | 2026-02-18 | 2026-04-06 | 47 |
| Gastonia fiber, shortest, if signed on the date above | 2026-04-28 | 2026-04-06 | -22 |
| Gastonia fiber, longest, if signed on the date above | 2026-05-28 | 2026-07-01 | 34 |
| Gastonia fiber, longest, if signed on the last day of the price offer | 2026-06-27 | 2026-07-01 | 4 |
| Last signing date for Gastonia fiber to be sure of July 1 | 2026-03-03 | 2026-02-27 | 4 |
| Last signing date for Concord, in service a week before the new unit | 2026-04-27 | 2026-02-27 | 59 |
| In the last two rows "Needed by" is the end of the price offer, which comes first: sign by then. |   |   |   |

**Sheet: Coach**

| Mobile mammography coach |   |   |   |
|---|---|---|---|
| Sending without loss makes each exam about seven times larger. These are the consequences. |   |   |   |
| Item | Usual month | October | Notes |
| Exams per working day | 24 | 30 | Survey |
| MB per exam as sent today (with loss) | 82.3143 | 82.3143 | Log average |
| MB per exam without loss (profile DEPOT) | 583.933 | 583.933 | Monroe size per frame x coach frames |
| Times larger | 7.0939 | 7.0939 |   |
| GB per working day without loss | 14.0144 | 17.518 |   |
| GB per month over cellular today | 39.5109 | 66.6746 |   |
| GB per month over cellular without loss | 280.288 | 472.986 | October counted at 27 working days |
| Working days until the cellular plan slows down | 7.1355 | 5.7084 | Then 0.6 Mbps |
| Hours to send ONE exam once slowed | 2.1627 | 2.1627 |   |
| From the Gastonia bay: speed, Mbps | 16.8 | 16.8 | Case 4 Gastonia line less 1 Mbps of night traffic |
| Hours to send one day from the bay | 1.8538 | 2.3172 |   |
| Finished at (clock), one day's exams | 22:51 | 23:19 | Due by 6:00 am |
| Hours to send four days at once from the bay | 7.415 | 9.2688 | Thursday night, if nothing could be sent on the road |
| Finished at (clock), four days' exams | 04:24 | 06:16 | Past 6:00 am in October if sent from 9 pm: start at 6:30 pm that night |
| On the road, hours to send one day by cellular, usual speed | 3.8929 | 4.8661 | Rutherford and Polk run |
| On the road, hours to send one day by cellular, slowest test | 7.078 | 8.8475 |   |
| GB in four days on the road (plan allows 100 a month) | 56.0575 | 70.0719 | Within the plan if nothing else goes by cellular |
| Minutes for one view by cellular, slowest test | 4.4237 | 4.4237 | Must stay under the PACS waiting time of 5 minutes |
| Exams on board that can be sent again without loss | 324 |   | Last 21 days, at 4.5 working days a week |
| Hours to send them again from the bay | 25.0257 |   | Spread over several nights, 9 pm to 6 am |
| Coach exams since March 2024 held only with loss | 9742 |   | To end of 2025 |

**Sheet: Archive**

| Archive: what moves, what will be added, how it travels |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Terabytes of 10^12 bytes. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year of exam | CT, MR, US, X-ray | of which under 18 | Mammography | All | Share past the adult period | Past the period, adults | Must be moved | Would be deleted by the planned clean-up |   |   |   |   |   |
| 2016 | 2.51 | 0.08 | 0.31 | 2.82 | 1 | 2.43 | 0.39 | 2.74 |   |   |   |   |   |
| 2017 | 2.72 | 0.09 | 0.33 | 3.05 | 1 | 2.63 | 0.42 | 2.96 |   |   |   |   |   |
| 2018 | 2.98 | 0.09 | 0.35 | 3.33 | 1 | 2.89 | 0.44 | 3.24 |   |   |   |   |   |
| 2019 | 3.31 | 0.11 | 0.37 | 3.68 | 0.0822 | 0.263 | 3.417 | 0.633 |   |   |   |   |   |
| 2020 | 3.04 | 0.1 | 0.3 | 3.34 | 0 | 0 | 3.34 | 0.3 |   |   |   |   |   |
| 2021 | 3.83 | 0.12 | 2.61 | 6.44 | 0 | 0 | 6.44 | 0.03 |   |   |   |   |   |
| 2022 | 4.19 | 0.13 | 4.58 | 8.77 | 0 | 0 | 8.77 | 0 |   |   |   |   |   |
| 2023 | 4.52 | 0.14 | 5.12 | 9.64 | 0 | 0 | 9.64 | 0 |   |   |   |   |   |
| 2024 | 4.84 | 0.15 | 5.86 | 10.7 | 0 | 0 | 10.7 | 0 |   |   |   |   |   |
| 2025 | 5.15 | 0.16 | 6.27 | 11.42 | 0 | 0 | 11.42 | 0 |   |   |   |   |   |
| Total | 37.09 | 1.17 | 26.1 | 63.19 |   | 8.213 | 54.977 | 9.903 |   |   |   |   |   |
| of which mammography |   |   |   |   |   |   |   | 1.69 | January 2021 counted as 0.03 TB: tomosynthesis began in February 2021. |   |   |   |   |
| New exams, by calendar year of the term (April 6, 2026 to April 5, 2031) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Exams, newest year | Growth | Archive MB now | Archive MB from change | Jan 1 to Apr 5 2026, TB | 2026 from Apr 6 | 2027 | 2028 | 2029 | 2030 | 2031 to Apr 5 | Term, TB | Term at one rate for all |
| RND\|CT | 5864 | 0.0878 | 202.282 | 202.282 | 0.3242 | 0.9661 | 1.4036 | 1.5269 | 1.661 | 1.8068 | 0.4939 | 7.8584 | 6.7489 |
| RND\|MR | 5365 | 0.0438 | 89.767 | 89.767 | 0.131 | 0.3717 | 0.5247 | 0.5477 | 0.5718 | 0.5968 | 0.1624 | 2.7751 | 2.7411 |
| RND\|US | 4571 | 0.0315 | 55.6911 | 55.6911 | 0.0682 | 0.1943 | 0.2709 | 0.2794 | 0.2882 | 0.2973 | 0.0797 | 1.4098 | 1.4489 |
| RND\|DX | 10679 | 0.0034 | 18.6946 | 18.6946 | 0.0523 | 0.148 | 0.201 | 0.2017 | 0.2023 | 0.203 | 0.0532 | 1.0092 | 1.1363 |
| RND\|MGS | 4530 | 0.0513 | 588.827 | 588.827 | 0.6852 | 2.119 | 2.9481 | 3.0993 | 3.2582 | 3.4254 | 0.8799 | 15.7299 | 15.1722 |
| RND\|MGD | 1512 | 0.0578 | 605.94 | 605.94 | 0.2332 | 0.736 | 1.0252 | 1.0845 | 1.1473 | 1.2136 | 0.3089 | 5.5155 | 5.2105 |
| GAS\|CT | 4051 | 0.0878 | 213.465 | 213.465 | 0.2386 | 0.702 | 1.0233 | 1.1131 | 1.2109 | 1.3172 | 0.3635 | 5.7301 | 4.9205 |
| GAS\|MR | 3058 | 0.0438 | 61.8377 | 61.8377 | 0.0512 | 0.1462 | 0.206 | 0.2151 | 0.2245 | 0.2343 | 0.0634 | 1.0896 | 1.0762 |
| GAS\|US | 2551 | 0.0315 | 47.3298 | 47.3298 | 0.0328 | 0.0917 | 0.1285 | 0.1325 | 0.1367 | 0.141 | 0.0383 | 0.6688 | 0.6873 |
| GAS\|DX | 7903 | 0.0034 | 16.4019 | 16.4019 | 0.034 | 0.096 | 0.1305 | 0.1309 | 0.1314 | 0.1318 | 0.0346 | 0.6553 | 0.7378 |
| MON\|CT | 2523 | 0.0878 | 202.091 | 202.091 | 0.1417 | 0.413 | 0.6034 | 0.6563 | 0.714 | 0.7767 | 0.2158 | 3.3791 | 2.9015 |
| MON\|US | 2534 | 0.0315 | 52.1361 | 52.1361 | 0.0355 | 0.1008 | 0.1406 | 0.145 | 0.1496 | 0.1543 | 0.0415 | 0.7317 | 0.7519 |
| MON\|DX | 5586 | 0.0034 | 16.4154 | 16.4154 | 0.0242 | 0.0679 | 0.0923 | 0.0926 | 0.0929 | 0.0932 | 0.0246 | 0.4635 | 0.5219 |
| MON\|MGS | 2774 | 0.0513 | 584.716 | 584.716 | 0.4188 | 1.2864 | 1.7927 | 1.8846 | 1.9813 | 2.0829 | 0.5378 | 9.5657 | 9.2265 |
| MON\|MGD | 766 | 0.0578 | 591.914 | 591.914 | 0.1157 | 0.3639 | 0.5074 | 0.5367 | 0.5678 | 0.6006 | 0.1533 | 2.7297 | 2.5787 |
| CON\|MR | 3031 | 0.0438 | 65.196 | 65.196 | 0.053 | 0.1533 | 0.2153 | 0.2248 | 0.2346 | 0.2449 | 0.0656 | 1.1385 | 1.1246 |
| CON\|US | 2292 | 0.0315 | 51.3486 | 51.3486 | 0.0321 | 0.0893 | 0.1252 | 0.1292 | 0.1332 | 0.1374 | 0.0374 | 0.6519 | 0.67 |
| CON\|DX | 5081 | 0.0034 | 18.79 | 18.79 | 0.025 | 0.0708 | 0.0961 | 0.0964 | 0.0968 | 0.0971 | 0.0254 | 0.4826 | 0.5434 |
| CON\|MGS | 3292 | 0.0513 | 36.3105 | 584.716 | 0.0308 | 1.3129 | 2.1274 | 2.2366 | 2.3513 | 2.4719 | 0.6365 | 11.1365 | 10.7363 |
| CON\|MGD | 1014 | 0.0578 | 36.6867 | 591.914 | 0.0096 | 0.4115 | 0.6716 | 0.7105 | 0.7516 | 0.7951 | 0.2051 | 3.5455 | 3.3466 |
| SHL\|CT | 2279 | 0.0878 | 205.726 | 205.726 | 0.13 | 0.38 | 0.5548 | 0.6035 | 0.6565 | 0.7142 | 0.1981 | 3.1071 | 2.668 |
| SHL\|US | 1533 | 0.0315 | 34.5952 | 34.5952 | 0.0142 | 0.0405 | 0.0564 | 0.0582 | 0.06 | 0.0619 | 0.0166 | 0.2937 | 0.3018 |
| SHL\|DX | 5032 | 0.0034 | 11.1776 | 11.1776 | 0.0147 | 0.0418 | 0.0566 | 0.0568 | 0.057 | 0.0572 | 0.0149 | 0.2843 | 0.3201 |
| COA\|MGS | 5517 | 0.043 | 82.3143 | 583.933 | 0.5981 | 2.5354 | 3.5046 | 3.6553 | 3.8124 | 3.9764 | 1.0179 | 18.5019 | 18.3251 |
| Urgent care CT | 2040 | 0.0878 | 213.465 | 213.465 | 0 | 0.2254 | 0.4737 | 0.5153 | 0.5606 | 0.6098 | 0.1726 | 2.5574 | 2.2865 |
| Urgent care X-ray | 3570 | 0.0034 | 16.4019 | 16.4019 | 0 | 0.0303 | 0.0588 | 0.0589 | 0.0591 | 0.0593 | 0.0155 | 0.282 | 0.3074 |
| Total |   |   |   |   | 3.4941 | 13.0944 | 18.9387 | 19.992 | 21.111 | 22.3003 | 5.8565 | 101.293 | 96.49 |
| Space needed at Fourth Creek |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | One copy, TB | All copies, TB |   |   |   |   |   |   |   |   |   |   |   |
| Moved from Brierfield: exams to end of 2025 that must be kept | 54.977 | 109.954 |   |   |   |   |   |   |   |   |   |   |   |
| Moved from Brierfield: exams of January 1 to April 5, 2026 | 3.4941 | 6.9882 |   |   |   |   |   |   |   |   |   |   |   |
| New exams, April 6, 2026 to April 5, 2031 | 101.293 | 202.586 |   |   |   |   |   |   |   |   |   |   |   |
| Held at the end of the term | 159.764 | 319.528 |   |   |   |   |   |   |   |   |   |   |   |
| The same at one rate for every type (Inputs, section D) | 154.961 | 309.922 |   |   |   |   |   |   |   |   |   |   |   |
| At the end of 2026 | 71.5655 | 143.131 |   |   |   |   |   |   |   |   |   |   |   |
| Copying over the Randolph Road line at night, 8 pm to 6 am |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 100 Mbps line | 200 Mbps line | Notes |   |   |   |   |   |   |   |   |   |   |
| Speed, 8 to 10 pm and 2 to 6 am, Mbps | 90.3 | 184.6 | Other traffic 4 Mbps |   |   |   |   |   |   |   |   |   |   |
| Speed, 10 pm to 2 am, Mbps | 54.3 | 148.6 | Business backup 40 Mbps |   |   |   |   |   |   |   |   |   |   |
| TB in one night | 0.3416 | 0.7659 | One connection can carry 174 Mbps at most |   |   |   |   |   |   |   |   |   |   |
| Nights from the planned start to April 6 | 68 | 68 |   |   |   |   |   |   |   |   |   |   |   |
| TB that could be copied by then | 23.2254 | 52.0812 | With no failure and no new exams to carry |   |   |   |   |   |   |   |   |   |   |
| TB to be copied | 58.4711 | 58.4711 |   |   |   |   |   |   |   |   |   |   |   |

… (17 more rows in the original file)

**Sheet: Volumes**

| Exams by month and growth |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are from your billing system. Replace the 2025 block with a newer year when you have one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Newest year: 2025, exams completed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Type | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year | Key |
| RND | CT | 475 | 436 | 478 | 507 | 470 | 489 | 516 | 500 | 492 | 552 | 437 | 512 | 5864 | RND\|CT |
| RND | MR | 451 | 426 | 442 | 476 | 453 | 447 | 468 | 435 | 437 | 476 | 398 | 456 | 5365 | RND\|MR |
| RND | US | 395 | 355 | 373 | 390 | 389 | 371 | 409 | 384 | 390 | 415 | 308 | 392 | 4571 | RND\|US |
| RND | DX | 905 | 837 | 891 | 936 | 904 | 893 | 921 | 894 | 858 | 961 | 790 | 889 | 10679 | RND\|DX |
| RND | MG screening | 355 | 341 | 348 | 377 | 382 | 345 | 354 | 358 | 391 | 564 | 353 | 362 | 4530 | RND\|MGS |
| RND | MG diagnostic | 116 | 107 | 120 | 125 | 122 | 118 | 119 | 120 | 127 | 191 | 121 | 126 | 1512 | RND\|MGD |
| GAS | CT | 337 | 316 | 317 | 346 | 352 | 326 | 351 | 331 | 342 | 384 | 292 | 357 | 4051 | GAS\|CT |
| GAS | MR | 267 | 234 | 248 | 262 | 256 | 252 | 271 | 259 | 254 | 273 | 220 | 262 | 3058 | GAS\|MR |
| GAS | US | 220 | 202 | 214 | 217 | 207 | 210 | 221 | 211 | 212 | 235 | 189 | 213 | 2551 | GAS\|US |
| GAS | DX | 673 | 619 | 663 | 674 | 655 | 649 | 672 | 667 | 643 | 732 | 596 | 660 | 7903 | GAS\|DX |
| MON | CT | 215 | 192 | 202 | 213 | 204 | 211 | 225 | 214 | 210 | 242 | 179 | 216 | 2523 | MON\|CT |
| MON | US | 218 | 197 | 208 | 222 | 209 | 215 | 215 | 214 | 213 | 231 | 177 | 215 | 2534 | MON\|US |
| MON | DX | 482 | 440 | 462 | 494 | 455 | 462 | 493 | 453 | 463 | 507 | 416 | 459 | 5586 | MON\|DX |
| MON | MG screening | 212 | 213 | 219 | 224 | 212 | 215 | 216 | 227 | 234 | 342 | 227 | 233 | 2774 | MON\|MGS |
| MON | MG diagnostic | 60 | 55 | 59 | 65 | 61 | 58 | 62 | 61 | 66 | 97 | 60 | 62 | 766 | MON\|MGD |
| CON | MR | 251 | 238 | 244 | 271 | 241 | 257 | 263 | 250 | 251 | 278 | 227 | 260 | 3031 | CON\|MR |
| CON | US | 201 | 184 | 187 | 200 | 184 | 190 | 197 | 189 | 193 | 210 | 156 | 201 | 2292 | CON\|US |
| CON | DX | 427 | 404 | 419 | 450 | 433 | 417 | 451 | 422 | 410 | 456 | 369 | 423 | 5081 | CON\|DX |
| CON | MG screening | 258 | 244 | 259 | 272 | 267 | 257 | 265 | 261 | 274 | 403 | 255 | 277 | 3292 | CON\|MGS |
| CON | MG diagnostic | 75 | 76 | 82 | 86 | 82 | 81 | 80 | 81 | 88 | 127 | 72 | 84 | 1014 | CON\|MGD |
| SHL | CT | 183 | 175 | 190 | 198 | 195 | 188 | 198 | 192 | 191 | 209 | 160 | 200 | 2279 | SHL\|CT |
| SHL | US | 129 | 121 | 126 | 130 | 123 | 125 | 133 | 129 | 128 | 141 | 116 | 132 | 1533 | SHL\|US |
| SHL | DX | 417 | 414 | 407 | 423 | 424 | 406 | 438 | 422 | 425 | 460 | 372 | 424 | 5032 | SHL\|DX |
| COA | MG screening | 433 | 408 | 439 | 444 | 434 | 428 | 421 | 433 | 470 | 777 | 383 | 447 | 5517 | COA\|MGS |
| All |   | 7755 | 7234 | 7597 | 8002 | 7714 | 7610 | 7959 | 7707 | 7762 | 9263 | 6873 | 7862 | 93338 |   |
| Year before: 2024, exams completed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Type | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year | Key |
| RND | CT | 449 | 427 | 436 | 456 | 457 | 425 | 470 | 465 | 421 | 517 | 410 | 449 | 5382 | RND\|CT |
| RND | MR | 437 | 427 | 412 | 434 | 427 | 411 | 447 | 447 | 413 | 483 | 397 | 421 | 5156 | RND\|MR |
| RND | US | 378 | 344 | 364 | 373 | 378 | 352 | 387 | 385 | 348 | 393 | 336 | 353 | 4391 | RND\|US |
| RND | DX | 921 | 877 | 858 | 889 | 872 | 880 | 928 | 940 | 828 | 960 | 820 | 856 | 10629 | RND\|DX |
| RND | MG screening | 340 | 325 | 338 | 368 | 356 | 309 | 327 | 367 | 351 | 544 | 358 | 332 | 4315 | RND\|MGS |
| RND | MG diagnostic | 114 | 110 | 110 | 121 | 122 | 106 | 112 | 116 | 113 | 182 | 117 | 115 | 1438 | RND\|MGD |
| GAS | CT | 312 | 305 | 292 | 320 | 317 | 291 | 322 | 338 | 300 | 347 | 298 | 305 | 3747 | GAS\|CT |
| GAS | MR | 244 | 235 | 234 | 250 | 250 | 225 | 257 | 260 | 230 | 267 | 223 | 238 | 2913 | GAS\|MR |
| GAS | US | 210 | 201 | 205 | 206 | 216 | 196 | 212 | 218 | 201 | 224 | 191 | 205 | 2485 | GAS\|US |
| GAS | DX | 682 | 652 | 648 | 687 | 679 | 628 | 677 | 682 | 621 | 730 | 604 | 629 | 7919 | GAS\|DX |
| MON | CT | 195 | 184 | 189 | 194 | 198 | 178 | 198 | 202 | 190 | 213 | 187 | 190 | 2318 | MON\|CT |
| MON | US | 211 | 203 | 199 | 216 | 211 | 195 | 211 | 209 | 195 | 228 | 188 | 204 | 2470 | MON\|US |
| MON | DX | 479 | 453 | 444 | 476 | 475 | 429 | 473 | 483 | 429 | 511 | 433 | 444 | 5529 | MON\|DX |
| MON | MG screening | 204 | 200 | 207 | 225 | 217 | 194 | 202 | 217 | 217 | 340 | 218 | 205 | 2646 | MON\|MGS |
| MON | MG diagnostic | 54 | 57 | 57 | 60 | 59 | 53 | 56 | 60 | 60 | 87 | 58 | 55 | 716 | MON\|MGD |
| CON | MR | 246 | 231 | 238 | 248 | 244 | 234 | 256 | 248 | 227 | 262 | 228 | 242 | 2904 | CON\|MR |
| CON | US | 191 | 183 | 178 | 195 | 194 | 175 | 189 | 196 | 178 | 212 | 162 | 182 | 2235 | CON\|US |
| CON | DX | 417 | 403 | 407 | 440 | 439 | 404 | 427 | 442 | 401 | 461 | 388 | 389 | 5018 | CON\|DX |
| CON | MG screening | 250 | 242 | 247 | 258 | 261 | 238 | 242 | 263 | 249 | 371 | 261 | 236 | 3118 | CON\|MGS |
| CON | MG diagnostic | 72 | 70 | 74 | 81 | 80 | 72 | 79 | 81 | 78 | 119 | 79 | 73 | 958 | CON\|MGD |
| SHL | CT | 172 | 163 | 170 | 176 | 171 | 160 | 187 | 181 | 170 | 196 | 163 | 173 | 2082 | SHL\|CT |
| SHL | US | 125 | 122 | 120 | 127 | 129 | 115 | 132 | 128 | 118 | 137 | 114 | 121 | 1488 | SHL\|US |
| SHL | DX | 442 | 417 | 422 | 433 | 444 | 380 | 437 | 438 | 403 | 456 | 388 | 411 | 5071 | SHL\|DX |
| COA | MG screening | 0 | 0 | 283 | 306 | 440 | 382 | 413 | 434 | 417 | 724 | 421 | 405 | 4225 | COA\|MGS |
| All |   | 7145 | 6831 | 7132 | 7539 | 7636 | 7032 | 7641 | 7800 | 7158 | 8964 | 7042 | 7233 | 89153 |   |
| Days open in the newest year (type that year's holidays below) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days |   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |   |   |
| Weekdays |   | 22 | 20 | 21 | 22 | 21 | 21 | 22 | 21 | 21 | 23 | 19 | 22 |   |   |
| Saturdays |   | 4 | 4 | 5 | 4 | 5 | 4 | 4 | 5 | 4 | 4 | 5 | 4 |   |   |

… (13 more rows in the original file)

**Sheet: Sizes**

| Exam sizes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| On the site line an exam travels as the device sends it, uncompressed. The archive figure is after the PACS has compressed it. |   |   |   |   |   |   |
| Device key | Columns | Rows | Bytes per point | Samples | MB per frame |   |
| RND\|CT | 512 | 512 | 2 | 1 | 0.5243 |   |
| RND\|MR | 448 | 448 | 2 | 1 | 0.4014 |   |
| RND\|US | 1024 | 768 | 1 | 3 | 2.3593 |   |
| RND\|DX | 3000 | 3000 | 2 | 1 | 18 |   |
| RND\|MG | 1996 | 2457 | 2 | 1 | 9.8083 |   |
| GAS\|CT | 512 | 512 | 2 | 1 | 0.5243 |   |
| GAS\|MR | 384 | 384 | 2 | 1 | 0.2949 |   |
| GAS\|US | 1024 | 768 | 1 | 3 | 2.3593 |   |
| GAS\|DX | 2800 | 2800 | 2 | 1 | 15.68 |   |
| MON\|CT | 512 | 512 | 2 | 1 | 0.5243 |   |
| MON\|US | 1024 | 768 | 1 | 3 | 2.3593 |   |
| MON\|DX | 2800 | 2800 | 2 | 1 | 15.68 |   |
| MON\|MG | 1996 | 2457 | 2 | 1 | 9.8083 |   |
| CON\|MR | 384 | 384 | 2 | 1 | 0.2949 |   |
| CON\|US | 1024 | 768 | 1 | 3 | 2.3593 |   |
| CON\|DX | 3000 | 3000 | 2 | 1 | 18 |   |
| CON\|MG | 3328 | 4096 | 2 | 1 | 27.263 |   |
| SHL\|CT | 512 | 512 | 2 | 1 | 0.5243 |   |
| SHL\|US | 800 | 600 | 1 | 3 | 1.44 |   |
| SHL\|DX | 2048 | 2500 | 2 | 1 | 10.24 |   |
| COA\|MG | 1996 | 2457 | 2 | 1 | 9.8083 |   |
| Averages from the log, by site and type |   |   |   |   |   |   |
| Key | Exams in log | Exams per full weekday | MB on the site line, average | MB in archive, average | Average of archive MB squared | Archive compression, times |
| RND\|CT | 656 | 22.2143 | 465.054 | 202.282 | 55710.7 | 2.299 |
| RND\|MR | 597 | 19.9286 | 215.693 | 89.767 | 11780.5 | 2.4028 |
| RND\|US | 484 | 17.0357 | 167.125 | 55.6911 | 4731.95 | 3.0009 |
| RND\|DX | 1190 | 40.6786 | 48.4639 | 18.6946 | 378.637 | 2.5924 |
| RND\|MGS | 523 | 18.4286 | 2347.49 | 588.827 | 348963 | 3.9867 |
| RND\|MGD | 180 | 6.3214 | 2416.29 | 605.94 | 383556 | 3.9877 |
| GAS\|CT | 455 | 16.0357 | 489.433 | 213.465 | 61835.7 | 2.2928 |
| GAS\|MR | 334 | 11.7857 | 148.824 | 61.8377 | 5654.15 | 2.4067 |
| GAS\|US | 275 | 9.7143 | 142.278 | 47.3298 | 3375.44 | 3.0061 |
| GAS\|DX | 897 | 30.5714 | 42.565 | 16.4019 | 291.169 | 2.5951 |
| MON\|CT | 272 | 9.6071 | 462.501 | 202.091 | 55932.4 | 2.2886 |
| MON\|US | 274 | 9.6786 | 156.704 | 52.1361 | 4069.38 | 3.0057 |
| MON\|DX | 651 | 23 | 42.5841 | 16.4154 | 292.732 | 2.5942 |
| MON\|MGS | 333 | 11.75 | 2340.22 | 584.716 | 343939 | 4.0023 |
| MON\|MGD | 91 | 3.2143 | 2350.01 | 591.914 | 367349 | 3.9702 |
| CON\|MR | 353 | 12.4643 | 156.102 | 65.196 | 6103.62 | 2.3943 |
| CON\|US | 243 | 8.6429 | 153.937 | 51.3486 | 4068.32 | 2.9979 |
| CON\|DX | 572 | 20.2143 | 48.7133 | 18.79 | 381.101 | 2.5925 |
| CON\|MGS | 382 | 13.5357 | 109.052 | 36.3105 | 1320.56 | 3.0033 |
| CON\|MGD | 113 | 3.9643 | 110.741 | 36.6867 | 1402.13 | 3.0186 |
| SHL\|CT | 253 | 8.9286 | 473.161 | 205.726 | 56967.9 | 2.2999 |
| SHL\|US | 187 | 6.5714 | 103.31 | 34.5952 | 1840.66 | 2.9863 |
| SHL\|DX | 568 | 19.9643 | 29.0975 | 11.1776 | 134.286 | 2.6032 |
| COA\|MGS | 586 | 20.9286 | 2337.08 | 82.3143 | 6810.56 | 28.3921 |
| Tomosynthesis figures used for Concord and the coach |   |   |   |   |   |   |
| Concord screening, times larger on the line |   |   | 21.4597 |   |   |   |
| Concord diagnostic, times larger on the line |   |   | 21.2209 |   |   |   |
| Concord screening, times larger in archive |   |   | 16.1032 |   |   |   |
| Concord diagnostic, times larger in archive |   |   | 16.1343 |   |   |   |
| Coach exam without loss, MB (Monroe archive MB x coach frames / Monroe frames) |   |   | 583.933 |   |   |   |

**Sheet: Lines**

| What each line really carries for images |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Line speed as tested, less other office traffic, and never more than one connection can carry over that distance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Line as tested, Mbps | Contract speed then | Share achieved | Round trip, ms | Other traffic towards Randolph Road, busiest hour | Round trip on new fiber, ms | Source |   |   |   |   |   |   |   |   |
| RND | 94.3 | 100 | 0.943 | 2.877 | 30 | 2.877 | Line tests (8 streams), site survey. |   |   |   |   |   |   |   |   |
| GAS | 17.8 | 20 | 0.89 | 14.044 | 6 | 6 | Line tests (8 streams), site survey. Round trip on a new fiber is assumed, like Monroe. |   |   |   |   |   |   |   |   |
| MON | 93.4 | 100 | 0.934 | 5.872 | 7 | 5.872 | Line tests (8 streams), site survey. |   |   |   |   |   |   |   |   |
| CON | 23.7 | 25 | 0.948 | 5.158 | 4 | 5.158 | Line tests (8 streams), site survey. |   |   |   |   |   |   |   |   |
| SHL | 47.1 | 50 | 0.942 | 45.998 | 3 | 45.998 | Line tests (8 streams), site survey. |   |   |   |   |   |   |   |   |
| Randolph Road, other traffic inbound |   |   |   |   | 26 |   |   |   |   |   |   |   |   |   |   |
| Share achieved, new Gastonia fiber |   |   | 0.94 |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 1: speed for images, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Line, tested share x contract | Less other traffic | One connection can carry | Room at Randolph Road | Image load of the other sites, Mbps | Speed used | What holds it back | Busy-hour image load, Mbps |   |   |   |   |   |   |   |
| RND | 94.3 | 64.3 | 174.216 |   |   | 64.3 | Outbound to Fourth Creek |   |   |   |   |   |   |   |   |
| GAS | 17.8 | 11.8 | 35.6892 | 53.5913 | 14.7087 | 11.8 | The site line | 3.6119 |   |   |   |   |   |   |   |
| MON | 93.4 | 86.4 | 85.3575 | 61.252 | 7.048 | 61.252 | Randolph Road line | 11.2725 |   |   |   |   |   |   |   |
| CON | 23.7 | 19.7 | 97.1732 | 51.7686 | 16.5314 | 19.7 | The site line | 1.7891 |   |   |   |   |   |   |   |
| SHL | 47.1 | 44.1 | 10.8965 | 51.6265 | 16.6735 | 10.8965 | Distance and window | 1.647 |   |   |   |   |   |   |   |
| Case 2: speed for images, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Line, tested share x contract | Less other traffic | One connection can carry | Room at Randolph Road | Image load of the other sites, Mbps | Speed used | What holds it back | Busy-hour image load, Mbps |   |   |   |   |   |   |   |
| RND | 94.3 | 64.3 | 174.216 |   |   | 64.3 | Outbound to Fourth Creek |   |   |   |   |   |   |   |   |
| GAS | 17.8 | 11.8 | 35.6892 | 54.564 | 13.736 | 11.8 | The site line | 2.1894 |   |   |   |   |   |   |   |
| MON | 93.4 | 86.4 | 85.3575 | 62.9583 | 5.3417 | 62.9583 | Randolph Road line | 10.5837 |   |   |   |   |   |   |   |
| CON | 23.7 | 19.7 | 97.1732 | 53.8799 | 14.4201 | 19.7 | The site line | 1.5053 |   |   |   |   |   |   |   |
| SHL | 47.1 | 44.1 | 87.1724 | 54.0216 | 14.2784 | 44.1 | The site line | 1.647 |   |   |   |   |   |   |   |
| Case 3: speed for images, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Line, tested share x contract | Less other traffic | One connection can carry | Room at Randolph Road | Image load of the other sites, Mbps | Speed used | What holds it back | Busy-hour image load, Mbps |   |   |   |   |   |   |   |
| RND | 94.3 | 64.3 | 174.216 |   |   | 64.3 | Outbound to Fourth Creek |   |   |   |   |   |   |   |   |
| GAS | 17.8 | 11.8 | 35.6892 | 34.8041 | 33.4959 | 11.8 | The site line | 3.7092 |   |   |   |   |   |   |   |
| MON | 93.4 | 86.4 | 85.3575 | 45.881 | 22.419 | 45.881 | Randolph Road line | 14.7861 |   |   |   |   |   |   |   |
| CON | 23.7 | 19.7 | 97.1732 | 48.132 | 20.168 | 19.7 | The site line | 17.0371 |   |   |   |   |   |   |   |
| SHL | 47.1 | 44.1 | 87.1724 | 32.7677 | 35.5323 | 32.7677 | Randolph Road line | 1.6727 |   |   |   |   |   |   |   |
| Case 4: speed for images, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Line, tested share x contract | Less other traffic | One connection can carry | Room at Randolph Road | Image load of the other sites, Mbps | Speed used | What holds it back | Busy-hour image load, Mbps |   |   |   |   |   |   |   |
| RND | 188.6 | 158.6 | 174.216 |   |   | 150 | Outbound to Fourth Creek |   |   |   |   |   |   |   |   |
| GAS | 17.8 | 11.8 | 35.6892 | 129.104 | 33.4959 | 11.8 | The site line | 3.7092 |   |   |   |   |   |   |   |
| MON | 93.4 | 86.4 | 85.3575 | 140.181 | 22.419 | 85.3575 | Distance and window | 14.7861 |   |   |   |   |   |   |   |
| CON | 94.8 | 90.8 | 97.1732 | 142.432 | 20.168 | 90.8 | The site line | 17.0371 |   |   |   |   |   |   |   |
| SHL | 47.1 | 44.1 | 87.1724 | 127.068 | 35.5323 | 44.1 | The site line | 1.6727 |   |   |   |   |   |   |   |
| Case 5: speed for images, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Line, tested share x contract | Less other traffic | One connection can carry | Room at Randolph Road | Image load of the other sites, Mbps | Speed used | What holds it back | Busy-hour image load, Mbps |   |   |   |   |   |   |   |
| RND | 47.15 | 17.15 | 174.216 |   |   | 17.15 | Outbound to Fourth Creek |   |   |   |   |   |   |   |   |
| GAS | 17.8 | 11.8 | 35.6892 | 17.0405 | 4.1095 | 11.8 | The site line | 3.7092 |   |   |   |   |   |   |   |
| MON | 93.4 | 86.4 | 85.3575 | 14.8055 | 6.3445 | 14.8055 | Randolph Road line | 1.4741 |   |   |   |   |   |   |   |
| CON | 94.8 | 90.8 | 97.1732 | 14.294 | 6.856 | 14.294 | Randolph Road line | 0.9626 |   |   |   |   |   |   |   |
| SHL | 47.1 | 44.1 | 87.1724 | 15.0041 | 6.1459 | 15.0041 | Randolph Road line | 1.6727 |   |   |   |   |   |   |   |
| Case 1: factors by site and type (used by the Replay sheet) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Forecast per weekday | Volume in this month / volume in log | In use | Seconds per MB, site line | PACS waiting time and gateway, seconds | Seconds per archive MB, to Fourth Creek | Priors MB if sent | Share with priors | Size on line, times | Size in archive, times | Daily MB on site line | Daily MB on line, log volume | Sends per day | Mean send, seconds | Mean of squared send |
| RND\|CT | 24.4036 | 0.9795 | 1 | 0.032 | 310 | 0.1244 | 404.564 | 0.45 | 1 | 1 | 11349 | 10330.8 | 24.4036 | 47.8178 | 3142.58 |
| RND\|MR | 21.9852 | 0.9795 | 1 | 0.032 | 310 | 0.1244 | 179.534 | 0.45 | 1 | 1 | 4742.04 | 4298.45 | 21.9852 | 21.2202 | 631.407 |
| RND\|US | 17.8007 | 0.9795 | 1 | 0.032 | 310 | 0.1244 | 111.382 | 0.2 | 1 | 1 | 2974.93 | 2847.09 | 17.8007 | 9.7005 | 150.064 |
| RND\|DX | 41.5553 | 0.9795 | 1 | 0.032 | 310 | 0.1244 | 37.3892 | 0.2 | 1 | 1 | 2013.93 | 1971.44 | 41.5553 | 3.2563 | 14.517 |
| RND\|MGS | 17.5371 | 0.9795 | 1 | 0.032 | 310 | 0.1244 | 1177.66 | 0.8 | 1 | 1 | 41168.2 | 43261 | 17.5371 | 190.476 | 39750.8 |
| RND\|MGD | 5.8509 | 0.9795 | 1 | 0.032 | 310 | 0.1244 | 1211.88 | 0.8 | 1 | 1 | 14137.4 | 15274.4 | 5.8509 | 196.012 | 42311.8 |
| GAS\|CT | 16.8329 | 1.0395 | 1 | 0.678 | 310 | 0.1244 | 426.931 | 0.45 | 1 | 1 | 8238.55 | 7848.4 | 16.8329 | 50.4615 | 3496.5 |
| GAS\|MR | 12.231 | 1.0395 | 1 | 0.678 | 310 | 0.1244 | 123.675 | 0.45 | 1 | 1 | 1820.26 | 1753.99 | 12.231 | 14.6179 | 300.616 |
| GAS\|US | 10.0108 | 1.0395 | 1 | 0.678 | 310 | 0.1244 | 94.6596 | 0.2 | 1 | 1 | 1424.32 | 1382.13 | 10.0108 | 8.2441 | 107.732 |
| GAS\|DX | 30.2446 | 1.0395 | 1 | 0.678 | 310 | 0.1244 | 32.8038 | 0.2 | 1 | 1 | 1287.36 | 1301.27 | 30.2446 | 2.8569 | 11.1701 |
| MON\|CT | 10.532 | 0.9492 | 1 | 0.1306 | 310 | 0.1244 | 404.182 | 0.45 | 1 | 1 | 4871.06 | 4443.31 | 10.532 | 47.7727 | 3141.72 |
| MON\|US | 10.409 | 0.9492 | 1 | 0.1306 | 310 | 0.1244 | 104.272 | 0.2 | 1 | 1 | 1631.13 | 1516.67 | 10.409 | 9.0813 | 130.314 |
| MON\|DX | 22.5301 | 0.9492 | 1 | 0.1306 | 310 | 0.1244 | 32.8307 | 0.2 | 1 | 1 | 959.425 | 979.434 | 22.5301 | 2.8593 | 11.2053 |

… (132 more rows in the original file)

**Sheet: Options tried**

| Line choices compared, October 2026 volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recorded from runs of this workbook with the speeds shown in Case 4. To repeat a row, type its speeds into Case 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Choice | Randolph Road | Gastonia | Monroe | Concord | Shelby | Second path | Screening held at night | CT and MR compression | Shelby window KB | Added \$ a month | Within \$950? | STAT on time, lowest site | Which | Diagnostic on time, lowest site | Which |
| Recommended plan | 200 | 20 | 100 | 100 | 50 | yes | no | 2 | 512 | 805 | yes | 1 | all alike | 1 | all alike |
| New settings, no new lines | 100 | 20 | 100 | 25 | 50 | no | no | 2 | 512 | 0 | yes | 0.6593 | Concord | 0.0973 | Concord |
| 100 Mbps at every site, settings left as they are | 100 | 100 | 100 | 100 | 100 | no | no | 1 | 64 | 716 | yes | 0.799 | Shelby | 0.9341 | Monroe |
| Recommended, but Randolph Road left at 100 | 100 | 20 | 100 | 100 | 50 | yes | no | 2 | 512 | 555 | yes | 0.9804 | Monroe | 0.9381 | Concord |
| Same, and screening can be held until night | 100 | 20 | 100 | 100 | 50 | yes | yes | 2 | 512 | 555 | yes | 0.9989 | Gastonia | 1 | all alike |
| Recommended, but Concord at 50 | 200 | 20 | 100 | 50 | 50 | yes | no | 2 | 512 | 680 | yes | 1 | all alike | 0.9381 | Concord |
| Recommended, but compression does not work | 200 | 20 | 100 | 100 | 50 | yes | no | 1 | 512 | 805 | yes | 0.9434 | Gastonia | 1 | all alike |
| Recommended, but compression only reaches 1.5 | 200 | 20 | 100 | 100 | 50 | yes | no | 1.5 | 512 | 805 | yes | 0.9979 | Gastonia | 1 | all alike |
| Recommended, plus fiber to Gastonia at 50 | 200 | 50 | 100 | 100 | 50 | yes | no | 1 | 512 | 1021 | NO | 1 | all alike | 1 | all alike |
| Fallback: fiber to Gastonia at 50, Concord at 50, screening held until night | 200 | 50 | 100 | 50 | 50 | yes | yes | 1 | 512 | 896 | yes | 1 | all alike | 1 | all alike |
| Randolph Road at 500 instead of 200 | 500 | 20 | 100 | 100 | 50 | yes | no | 2 | 512 | 1135 | NO | 1 | all alike | 1 | all alike |
| April 2026 volume, today's lines: which setting does what |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings changed | STAT Randolph Road | STAT Gastonia | STAT Monroe | STAT Concord | STAT Shelby | Diagnostic Randolph Road | Diagnostic Monroe | Diagnostic Concord |   |   |   |   |   |   |   |
| Nothing changed, but priors already with us | 1 | 0.8349 | 0.9853 | 1 | 0.8093 | 1 | 0.989 | 1 |   |   |   |   |   |   |   |
| PACS waiting time only | 1 | 0.9408 | 1 | 1 | 0.9381 | 1 | 0.989 | 1 |   |   |   |   |   |   |   |
| Waiting time and compression | 1 | 0.9969 | 1 | 1 | 0.9381 | 1 | 0.989 | 1 |   |   |   |   |   |   |   |
| Waiting time and Shelby window | 1 | 0.9408 | 1 | 1 | 1 | 1 | 0.989 | 1 |   |   |   |   |   |   |   |
| Compression and window, waiting time left at 300 | 1 | 0.9938 | 0.9951 | 1 | 1 | 1 | 0.989 | 1 |   |   |   |   |   |   |   |
| All three | 1 | 0.9969 | 1 | 1 | 1 | 1 | 0.989 | 1 |   |   |   |   |   |   |   |
| All three, priors still sent | 1 | 0.9907 | 0.9951 | 0.989 | 0.9948 | 1 | 0.978 | 1 |   |   |   |   |   |   |   |
| All three, priors still sent, Randolph Road at 200 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |   |   |   |   |   |   |
| Speed for images that each place needs (after other office traffic, in the busiest hour, on one connection) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Place | Least that passes, Mbps | Today, Mbps | Full plan, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |
| Randolph Road to Fourth Creek | 64 | 64.3 | 150 |   |   |   |   |   |   |   |   |   |   |   |   |
| Randolph Road, inbound from the sites | 110 | 68.3 | 162.6 |   |   |   |   |   |   |   |   |   |   |   |   |
| Gastonia, scanners compressing to half | 9 | 11.8 | 11.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Monroe | 50 | 61.252 | 85.3575 |   |   |   |   |   |   |   |   |   |   |   |   |
| Concord, to May 17 | 10 | 19.7 | 90.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Concord, from May 18 | 60 | 19.7 | 90.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Shelby | 15 | 10.8965 | 44.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Recorded from a separate exact-queue calculation at October volume (April for the first Concord row): the lowest speed at which at least 97 in 100 STAT and diagnostic exams are on time. Randolph Road inbound is Monroe and Concord sending at once. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Does the model agree with what happened, and do the totals agree with each other? |   |   |   |   |   |   |   |
| Site | Exams compared | Log: median minutes to PACS | Model: median | Log: 19 of 20 within | Model: 19 of 20 within | Speed fitted to the log, Mbps | Speed worked out on the Lines sheet, Case 1 |
| Randolph Road | 3636 | 0.1 | 0.0717 | 1.35 | 1.3601 | 250 | office network |
| Gastonia | 1961 | 1.0833 | 1.0847 | 10.55 | 10.5574 | 11.6 | 11.8 |
| Monroe | 1627 | 0.4833 | 0.4668 | 6.3 | 5.7163 | 62 | 61.252 |
| Concord | 1669 | 0.65 | 0.6453 | 2.0833 | 2.1559 | 19.5 | 19.7 |
| Shelby | 1008 | 0.5667 | 0.5715 | 9.4833 | 9.4804 | 10.75 | 10.8965 |
| Check | Found | Expected | Result |   |   |   |   |
| Exams in the 2025 table add up to your total of 93,338 | 93338 | 93338 | OK |   |   |   |   |
| Exams in the 2024 table add up to your total of 89,153 | 89153 | 89153 | OK |   |   |   |   |
| Rows in the study log used: 10,487 | 10487 | 10487 | OK |   |   |   |   |
| Archive written in 2025: model (exams x size) against your 11.42 TB | 11.4186 | 11.42 | OK |   |   |   |   |
| Archive by year adds up to your 63.19 TB | 63.19 | 63.19 | OK |   |   |   |   |
| Lines today add up to \$2,034 | 2034 | 2034 | OK |   |   |   |   |
| Busiest hour against the average hour, weekday exams in the log (Inputs uses 1.4) | 1.3824 | 1.4 | OK |   |   |   |   |
|   |   |   |   | Exams by hour of day |   |   |   |
|   |   |   |   | Hour | Exams |   |   |
|   |   |   |   | 7 | 463 |   |   |
|   |   |   |   | 8 | 946 |   |   |
|   |   |   |   | 9 | 1187 |   |   |
|   |   |   |   | 10 | 1214 |   |   |
|   |   |   |   | 11 | 1117 |   |   |
|   |   |   |   | 12 | 668 |   |   |
|   |   |   |   | 13 | 850 |   |   |
|   |   |   |   | 14 | 1074 |   |   |
|   |   |   |   | 15 | 975 |   |   |
|   |   |   |   | 16 | 782 |   |   |
|   |   |   |   | 17 | 384 |   |   |
|   |   |   |   | 18 | 223 |   |   |

… (1 more sheets in the original file: Replay)

## Brierfield\_statement\_of\_requirements.docx

[Open the file](output/Brierfield_statement_of_requirements.docx) · Word document, 106 KB

**To:** Graciela Le, Chief Operating Officer, for the Board of Managers of Brierfield Imaging Partners, LLC (meeting of January 27, 2026)  
**From:** Miguel Matthews, Systems Administrator, Fourth Creek Radiology Group, PLLC  
**Date:** January 22, 2026

#### What the Board needs to know and decide

**All five sites and the coach can begin on Monday, April 6, but not as things stand today.** If nothing is changed, about 77 in 100 STAT exams from Gastonia and 74 in 100 from Shelby would reach us within 15 minutes. The agreement asks for 95. Three missed months at a site would allow us to suspend STAT reading there.

The cure for April is mostly a change of settings on equipment you already own. New lines are needed for what comes later in 2026, and so that one broken cable cannot stop all reading. **They add \$805 a month, \$145 inside the Board's limit of \$950.**

Please decide these seven points on January 27:

[TABLE]

**The start depends on six conditions**, listed in section 5 with a test for each. The four that matter most are the settings at Gastonia and Shelby, the PACS settings, and the coach's image quality. If Gastonia or Shelby is not ready, the other sites can still begin. I propose a full trial in the week of March 16 and a final decision on March 27. Your present readers leave on April 5, so there is no later start to fall back on.

**Costs I cannot give you:** one visit by Pellam to the Shelby CT, encrypted drives for the archive, and storage for new images at Randolph Road once the archive lease ends on September 30. None of these is a monthly line charge. Please have them priced.

#### 1. What each location needs

I ran all 10,487 entries in your log of November 3 to December 12 again, as a calculation, over your lines and settings. With today's arrangements the calculation gives the same delays your log recorded. I then raised the volumes to April and to October, your heaviest month, and added the urgent care contract at Gastonia and the new unit at Concord.

(picture)

Figure 1. STAT exams on time, by site. The dashed line is the 95 in 100 that the agreement asks of each site.

[TABLE]

**The coach on the road.** April 6 is also the first day of the coach's monthly run to Rutherford and Polk: out Monday, back Thursday. Those exams can go by cellular without loss, four to seven hours for a day's work. Four days use about 56 GB of the 100 GB plan (70 in October). On 5 of the 25 coach days in the log there was no signal until evening. Exams that cannot leave on the road must wait for the Gastonia bay on Thursday night and be read on Friday, April 10. Dr. Novak must agree to that. Away from the road run the coach must not use cellular for images: the plan would run out in about seven working days, and one exam would then take over two hours.

#### 2. What to order and what to change

##### Lines

| **Order from Carolina Loop**              | **Today**   | **New**     | **Added a month** | **Sign by**     | **In service** |
|-------------------------------------------|-------------|-------------|-------------------|-----------------|----------------|
| **Randolph Road, 200 Mbps**               | \$540       | \$790       | \$250             | January 28      | February 11    |
| **Randolph Road, fixed wireless 50 Mbps** | none        | \$325       | \$325             | January 28      | February 27    |
| **Concord, 100 Mbps**                     | \$310       | \$540       | \$230             | February 27     | May 11         |
| **Gastonia, Monroe, Shelby: no change**   | \$1,184     | \$1,184     | \$0               |                 |                |
| **Total**                                 | **\$2,034** | **\$2,839** | **\$805**         | **Limit \$950** | **\$145 left** |

**What each place must carry for images**, busiest hour, one connection (110 is from May 18):

| **Mbps**           | **Randolph Road to us** | **Randolph Road inbound** | **Gastonia upload** | **Monroe** | **Concord**          | **Shelby** | **Coach in the bay** |
|--------------------|-------------------------|---------------------------|---------------------|------------|----------------------|------------|----------------------|
| **Needed**         | 64                      | 110                       | 9, compressed       | 50         | 10; 60 from May 18   | 15         | 6                    |
| **Today**          | 64                      | 68                        | 12                  | 62         | 20                   | 11         | 17                   |
| **With this plan** | 150                     | 163                       | 12                  | 85         | 20; 91 with new line | 44         | 17                   |

Ms. Delgado's proposal of 100 Mbps at every site adds \$716 a month, or \$1,041 with the second path, which is over the limit. It would leave Shelby near 80 in 100 STAT, because the distance stays the same. If the Board wants to spend less, the 200 Mbps at Randolph Road is the item to question: we could do without its \$250 if the mammography units can hold screening exams until night while sending diagnostic ones at once. Nobody has confirmed that they can.

**Gastonia: test first, then decide.** After the scanners are changed, Ms. Delgado should measure for two weeks, and run her line test between 4 and 9 pm. The setting passes if large CT exams shrink to two thirds of their size or less, and the upload test stays at 16 Mbps or more. If it fails, order Gastonia fiber at 50 Mbps (\$216 a month more than the cable) by February 27, when prices lapse and the 120 days still end before July 1. Everything together would then cost \$1,021, which is **over the limit**. To stay within it, take Concord at 50 Mbps instead of 100: \$896 in all. That works only if the new unit can hold screening exams until night. Cancel the cable within a week of the change, or that month also exceeds the limit. The fiber has a construction charge, not yet quoted.

##### Settings (no monthly cost)

| **Change**                                                                                      | **From**            | **To**                                                      | **Who**               | **By**                         |
|-------------------------------------------------------------------------------------------------|---------------------|-------------------------------------------------------------|-----------------------|--------------------------------|
| PACS: cancel job retention_cleanup                                                              | January 31, 8 pm    | Cancelled                                                   | Mr. Baker             | January 30                     |
| Coach: sending profile; nightly schedule through the Gastonia bay port, opened to the PACS only | WIRELESS, at once   | DEPOT, 9 pm; on the road, as each exam ends                 | Ms. Hudson, Mr. Baker | January 30; port February 5    |
| Corvane CT and MR at Gastonia, Monroe and Concord: format sent                                  | Uncompressed        | JPEG lossless (1.2.840.10008.1.2.4.70)                      | Mr. Baker             | February 6 Gastonia, 13 others |
| PACS: wait before an exam counts as complete                                                    | 300 seconds for all | 60 for CT, MR, X-ray; 120 ultrasound; mammography stays 300 | Mr. Baker             | February 13                    |
| Shelby CT and the PACS: TCP window, both ends                                                   | 64 KB               | 512 KB                                                      | Pellam, Mr. Baker     | About February 18              |
| PACS rule 12: new exams to us at night, without earlier exams (priors)                          | Off                 | On, 8 pm to 6 am                                            | Mr. Baker             | February 16                    |
| PACS: rule for an outage, STAT only. Site VPNs must re-form over the wireless path              | None                | Ready, switched off                                         | Mr. Baker, carrier    | March 13                       |
| PACS rule 12: live service. STAT first; sending limit 150 Mbps, to leave room for phones        | Off                 | On at all hours, two priors, skip what we hold              | Mr. Baker             | Test March 16; live April 6    |

Shortening the waiting time alone lifts both Gastonia and Shelby to about 94 in 100 in April. The other two changes take each to 99 or more. Do not shorten the wait further: a late image might then never reach us.

#### 3. The archive

| **Space needed at Fourth Creek (TB, 10^12 bytes)** | **One copy** | **Both copies** |
|----------------------------------------------------|--------------|-----------------|
| Existing exams that must be kept, to end of 2025   | 55           | 110             |
| Exams of January 1 to April 5, 2026                | 3.5          | 7               |
| New exams, April 6, 2026 to April 5, 2031          | 101          | 203             |
| **Held at the end of the five years**              | **160**      | **320**         |

Yearly intake rises from 11.4 TB in 2025 to about 19 TB in 2027. The main causes are the coach without loss (about 3 TB a year more) and Concord's new unit (about 2.5 TB a year more). At the end of 2026 we will hold about 72 TB per copy. Nothing is removed during the term without your written instruction.

**The night copy will not work.** With the backup of your business systems running from 10 pm to 2 am, the line can carry about 0.34 TB a night. In the 68 nights before April 6 that is 23 TB of the 58 needed; it would end in mid-July. Even at 200 Mbps from the first night it would miss April 6.

**Use encrypted drives instead.** Copy from February 9, newest years first, since they hold most of the priors. Your archive must read out about 2 TB a day to finish by March 13. We load about 6 TB a day and match exam and image counts with Mr. Baker by March 20. New exams follow each night from February 16. The priors will then already be with us on April 6 and need not use your line.

**The clean-up must not run as planned.** It would remove about 10 TB, of which 1.7 TB are mammograms. The federal mammography rule (21 CFR 900.12(c)(4)) asks for five years, or ten if the patient has had no later mammogram with you. A flat five-year rule cannot tell these patients apart, so move all mammograms; they are small. The 8.2 TB of adult exams past seven years may be left behind, once someone has checked that the list spares patients who were under 18.

**Two dates to watch.** With the clean-up cancelled, your archive fills up in early August. Run a corrected clean-up in June, after we have matched counts. The lease on the archive hardware ends September 30. The PACS writes new images to that same volume, so the PACS will need some storage of its own at Randolph Road (about 6 TB holds three months). I saw no plan or budget for this.

#### 4. Are your expectations and plans sound?

| **What you told us**                                       | **Is it sound?**                                                                                          | **In its place**                                                                                                                                                                                                   |
|------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **15 minutes for every exam**                              | No. Right for STAT. Of no use for screening, which Dr. Novak reads at 7 am. Out of reach for the coach.   | STAT 15 minutes. Diagnostic mammograms 20 minutes with priors. Routine 60 minutes. Each for 95 in 100. Screening by 6 am the next working day. In practice most routine exams will arrive within about 10 minutes. |
| **Mammography "by arrangement" (Exhibit B.3)**             | Too open. Diagnostic exams come marked R, like routine.                                                   | Write the two mammography times above into B.3. We will pick out diagnostic exams on our list by their name.                                                                                                       |
| **We accept all image formats (Exhibit B.5)**              | Not for mammograms.                                                                                       | Add: mammograms only without loss. This is for our side to change.                                                                                                                                                 |
| **Growth of 4% a year for all types**                      | The total is near enough: 3.4% with the coach left out. The mix is not. CT grew 8.8% in 2025, X-ray 0.3%. | Plan by type. One rate of 4% gives 155 TB instead of 160 in five years, but too little CT, which is most of STAT.                                                                                                  |
| **Randolph Road "never more than a third full"**           | True until now. From April each outside image comes in and goes out again.                                | 200 Mbps. At 100 the line would be about two thirds full in October's busiest hour, and full for minutes at a time.                                                                                                |
| **100 Mbps for Shelby**                                    | No. The limit is distance and a setting.                                                                  | Pellam visit. Keep 50 Mbps.                                                                                                                                                                                        |
| **The carrier repairs within four hours**                  | Not enough for your one-hour limit.                                                                       | Second path at Randolph Road. On it, with STAT only, about 95 in 100 from Shelby and 99 elsewhere still arrive in time, even in October.                                                                           |
| **Mammograms kept five years**                             | Not safe for all patients.                                                                                | Keep all ten years or more.                                                                                                                                                                                        |
| **No equipment at the sites; everything through the PACS** | Workable. This plan adds none.                                                                            | As you decided. The price is that a fault at Randolph Road affects every site.                                                                                                                                     |

#### 5. Conditions for beginning on April 6

Each condition below can be tested. I propose a full trial from March 16 to 20, when all exams also come to us while your present readers still read, and a final decision by telephone on **Friday, March 27**.

| **Condition**                          | **Passed when**                                                                                                 | **If it is not met**                                                                                |
|----------------------------------------|-----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **1. Scanner compression at Gastonia** | 95 in 100 STAT within 15 minutes for the trial week                                                             | Gastonia begins, but is likely to miss its STAT measure in most months. Tell the referring offices. |
| **2. Window at Shelby CT and PACS**    | Line test on one connection reaches 40 Mbps; same STAT test                                                     | As for Gastonia. The shorter waiting time alone brings either site to about 94 in 100, just short.  |
| **3. PACS waiting times and rule 12**  | Trial week passes at every site                                                                                 | No site can begin under the agreement's measures.                                                   |
| **4. Second path**                     | Main line unplugged on a Sunday in March; STAT exams still arrive                                               | You begin with the risk you run today.                                                              |
| **5. Archive**                         | Counts matched by March 20, at least for 2021 to 2026                                                           | Priors go over the line. With 200 Mbps at Randolph Road the times still hold.                       |
| **6. Coach without loss**              | Header of a March exam shows no loss; road runs of February and March tried; Dr. Novak agrees to Friday reading | The coach does not begin. We should not read from images with loss.                                 |

**Coach exams already held.** About 9,700 exams since March 2024 exist only with loss. This cannot be undone, except for about 320 exams still on board from the last 21 days. Each working day of delay loses some 24 more. Send those again in the new profile. The PACS is set to keep the first copy it received, so Mr. Baker must first set aside the old ones. Ask your mammography compliance adviser what is owed for the rest.

#### 6. What I assumed, and what stays open

- **Compression.** I assumed CT and MR shrink to half. Your PACS achieves 2.3 times with a similar method. At 1.5 times Gastonia still passes; with no compression it falls to 94 in 100 in October.

- **Volumes.** October 2026 is October 2025 plus growth by type. Your six-week log stands for the pattern of the day. Exams stay the size they are now. Concord's new exams are as large as Monroe's.

- **Urgent care.** 8 CT and 14 X-ray a weekday, spread between 4 and 8 pm. Our own reading cover until 8:30 pm is for Mr. Kaplan to confirm.

- **The limit of \$950** covers lines and the second path, before taxes. I left out the coach's cellular plan, which does not change.

- **Not priced:** the Pellam visit, the encrypted drives, storage at Randolph Road after September, and any construction at Gastonia.

- **Our own line** is 500 Mbps. With your images its busiest hour would stay under 320 in and 220 out, so it needs no change.

- **The law.** I am not a lawyer. Both mammography points (ten years, no loss) should be confirmed by your compliance adviser. The safe course costs little meanwhile. I took your seven years for adults as given.

- **To confirm with vendors:** Halyard, that the waiting time can be set per type and late images are sent; Lumira, whether a unit can hold screening only; Pellam, the window size.

- **What this plan does not cure.** If a site's own line fails, the carrier aims for four hours and no second path is on offer. After one hour, divert that site's STAT patients. The PACS is a single machine; if it stops, all reading stops. Ask Mr. Baker how long a restart from backup takes.

The workbook "Brierfield_requirements_workbook.xlsx" holds the calculations. Ms. Delgado can change any assumption there and see the result.
