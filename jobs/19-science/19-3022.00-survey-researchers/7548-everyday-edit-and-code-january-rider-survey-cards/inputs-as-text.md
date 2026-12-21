# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## E27\_late\_cards\_scan.pdf

[Open the file](inputs/E27_late_cards_scan.pdf) · PDF, 640 KB

16 drawn or scanned pages (640 KB).

## OB26\_editing\_coding\_manual.docx

[Open the file](inputs/OB26_editing_coding_manual.docx) · Word document, 41 KB

Big Rock Transit Authority, Planning and Scheduling. First issued for the 2022 survey. Revised December 2025 for rider card OB-26.

#### 1. General

Apply the rules in the order they appear. Work from what the rider marked. Do not fill in an answer from other answers unless a rule here says to. No card is thrown out of the file: problem cards are kept and flagged with DISP (section 6).

Missing values, all questions:

| **Code** | **Meaning**                                          |
|----------|------------------------------------------------------|
| 99       | No usable answer (999 for route numbers and for age) |
| 98       | Does not apply (998 for route numbers)               |

A blank becomes 99 or 999 unless another rule covers it. On Q9, 8 (no opinion) is a real answer and stays 8.

#### 2. Cards and header

| **Rule** | **What to do**                                                                                                                                                    |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1       | Same card keyed twice (same serial, same envelope): keep the keying with the earlier time and delete the later one, even if a detail differs.                     |
| R2       | Serial outside the card range of its envelope: two digits were swapped in keying. Put back the swap that falls in the envelope's range and is not already in use. |
| R3       | Route, direction and date always come from the envelope log, not from the card.                                                                                   |
| R4       | DAYTYPE and PERIOD are added from the log. PERIOD goes by trip start: 1 = before 9:00 AM, 2 = 9:00 AM to 2:59 PM, 3 = 3:00 to 5:59 PM, 4 = 6:00 PM or later.      |

#### 3. Marks

In the keyed file a slash means the rider marked more than one box (1/2), and ? means the keyer could not read it.

| **Rule** | **What to do**                                                                                                                                                  |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M1       | Unreadable, or a number that is not a choice on the card: 99 (999 for age).                                                                                     |
| M2       | More than one box on a one-answer question: 99. Two exceptions. On Q2 and Q4, if transfer (2) is one of the marks, use 2. On Q15, use the lowest number marked. |
| M3       | Number written in words, or as a list of people, on Q12 and Q13: change to the number when it is plain.                                                         |

#### 4. Write-ins on “Other”

| **Rule** | **What to do**                                                                                                                  |
|----------|---------------------------------------------------------------------------------------------------------------------------------|
| W1       | If the write-in fits a listed choice, change the code to that choice. Do this whether the rider marked Other or marked nothing. |
| W2       | If a listed box is marked as well, the box stands. If the write-in fits nothing listed, use the Other code.                     |
| W3       | A write-in that does not answer the question is 99.                                                                             |

Where things go, from 2022:

| **Question**  | **Guide**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Q1, Q3 place  | 1 Home: anywhere the rider is staying, including motels and shelters. 3 School: the rider's own classes, GED and job training included. 4 Medical: includes dialysis, therapy, VA clinic. 5 Shopping: includes pharmacies. 6 Social: visiting, meals out, gym, library, worship, funerals. 7 Personal business: bank, court, government and benefit offices, job search, laundry, haircut, food pantry, plasma center. 8 Other: taking a child to school or daycare, riding with no destination. |
| Q2, Q4 access | 1 Walk: includes a stop across the street or at the door. 8 Other: Medicaid vans and employer shuttles.                                                                                                                                                                                                                                                                                                                                                                                          |
| Q5 fare       | 4 Reduced: includes veteran and disability ID. 7 Free: includes rides the operator waved through. 8 Other: transfer slips, and passes or vouchers paid for by an employer or agency.                                                                                                                                                                                                                                                                                                             |
| Q8 no bus     | 1 Would not make this trip: includes staying home and missing work. 7 is BRTA Links only; a Medicaid van is 8.                                                                                                                                                                                                                                                                                                                                                                                   |
| Q15 work      | 1 includes self-employed. 2 includes temporary work. 7 includes riders on SSI or SSDI.                                                                                                                                                                                                                                                                                                                                                                                                           |
| Q16 race      | Change to every listed group the rider names; Mexican, Puerto Rican and the like are 3, Marshallese is 6. “Mixed” with no groups named stays 7.                                                                                                                                                                                                                                                                                                                                                  |

#### 5. Consistency

| **Rule** | **What to do**                                                                                                                                                                                                                                                                                                                                             |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1       | Transfer route (Q2_RTE, Q4_RTE). Route written but question left blank: set the question to 2. Question is 2: enter the route number; a route name becomes its number; two routes, use the first. If the route is missing, not on the route list, or the same route being surveyed, use 999. Question is 99: route is 999. Any other answer: route is 998. |
| C2       | Q1 and Q3 both Home: leave Q1, set Q3 to 99.                                                                                                                                                                                                                                                                                                               |
| C3       | Q10 is 0: Q10A is 98, whatever was marked. Q10 missing: leave Q10A as answered.                                                                                                                                                                                                                                                                            |
| C4       | No license (Q11 = 2) but would drive self (Q8 = 2): set Q8 to 99.                                                                                                                                                                                                                                                                                          |
| C5       | Q12 is 0: rider left themselves out, set to 1. Q12 over 12: 99.                                                                                                                                                                                                                                                                                            |
| C6       | Rider is employed (Q15 = 1 or 2) and Q13 is 0: set Q13 to 1.                                                                                                                                                                                                                                                                                               |
| C7       | Q13 larger than Q12: set Q13 to 99, leave Q12.                                                                                                                                                                                                                                                                                                             |
| C8       | Q14: if a year of birth was written, age = 2025 minus the year. Age under 10 or over 99: 999.                                                                                                                                                                                                                                                              |

Leave these alone, they happen: same rating all the way down Q9; student fare paid by someone who is not a student; no vehicle at home but would drive (borrowed car).

#### 6. Disposition (DISP)

Set after all other edits. Check in this order and take the first that fits.

| **DISP** | **Meaning**                             |
|----------|-----------------------------------------|
| 4        | Blank: Q1 to Q5 are all 99              |
| 3        | Not eligible: age under 16              |
| 2        | Partial: at least one of Q1 to Q5 is 99 |
| 1        | Complete: Q1 to Q5 all answered         |

#### 7. Coding Q18 (one improvement)

- Riders often name more than one thing. Code up to three different ideas, in the order written, in Q18_1 to Q18_3. Ignore the fourth and later.

- Unused slots are 98. If Q18 is blank, unreadable or “don't know”, Q18_1 is 99 and the other two are 98.

- Anything about Saturday, Sunday or holiday service is 3 only. Do not add 1, 2 or 4 for it.

- Use 90 only when it is the whole comment.

- If five or more cards share an idea that has no code, open a new code for it, numbered from 21, with a label and definition. Fewer than five: 97. Do not change codes 1 to 15; the board compares them with 2022.

| **Code** | **Label**                   | **Covers**                                                                                                |
|----------|-----------------------------|-----------------------------------------------------------------------------------------------------------|
| 1        | More frequent service       | More buses, shorter waits between buses                                                                   |
| 2        | Later evening service       | Later last bus, night or 24-hour service                                                                  |
| 3        | Weekend and holiday service | Any Saturday, Sunday or holiday request                                                                   |
| 4        | Earlier morning service     | Earlier first bus                                                                                         |
| 5        | On-time performance         | Late, early or missed trips, breakdowns, reliability                                                      |
| 6        | New or changed routes       | New places, direct routes, added or restored stops                                                        |
| 7        | Stops and shelters          | Benches, shelters, lighting, sidewalks, trash at stops                                                    |
| 8        | Bus condition               | Clean, heat and A/C, seats, age and ride of buses                                                         |
| 9        | Safety and security         | Crime, fighting, drinking, guards, cameras                                                                |
| 10       | Operators                   | Courtesy, driving, passing people up                                                                      |
| 11       | Fares and passes            | Price, pass types, where and how to pay, free transfers                                                   |
| 12       | Schedules and information   | Printed schedules, maps, stop signs, stop announcements, phone line, notice of changes, Spanish materials |
| 13       | Transfers and connections   | Missed or badly timed connections                                                                         |
| 14       | Accessibility               | Lifts, ramps, wheelchair space, kneeling, strollers                                                       |
| 15       | Crowding                    | Standing loads, bigger buses                                                                              |
| 90       | Nothing / satisfied         | None, N/A, fine as is, praise only                                                                        |
| 97       | Other                       | Does not fit above                                                                                        |

Rule P1. Before write-ins leave this office or yours, replace names of riders and employees, and phone numbers, with \[removed\].

#### 8. Final data file layout

CSV, names in the first row in this order, one row per card, sorted by SERIAL. Numbers only, no blank cells.

| **Variable**                   | **Contents**                                                                              |
|--------------------------------|-------------------------------------------------------------------------------------------|
| SERIAL                         | Card number                                                                               |
| ENV                            | Envelope number, 1 to 27                                                                  |
| DATE                           | Survey date, YYYYMMDD                                                                     |
| DAYTYPE                        | 1 weekday, 2 Saturday                                                                     |
| PERIOD                         | 1 to 4, rule R4                                                                           |
| ROUTE                          | Route surveyed                                                                            |
| DIR                            | 1 inbound, 2 outbound                                                                     |
| DISP                           | 1 to 4, section 6                                                                         |
| Q1, Q2, Q2_RTE, Q3, Q4, Q4_RTE | Card codes; transfer route numbers                                                        |
| Q5, Q6, Q7, Q8                 | Card codes                                                                                |
| Q9A, Q9B, Q9C, Q9D, Q9E, Q9F   | Ratings in card order: 1 to 5, 8                                                          |
| Q10, Q10A, Q11                 | Q10: 0, 1, 2, 3 (3 or more). Q10A and Q11: 1 yes, 2 no                                    |
| Q12, Q13, Q14, Q15             | People, workers, age in years, card code                                                  |
| Q16_1 to Q16_7                 | One column per box: 1 marked, 0 not marked. All seven are 99 if there is no usable answer |
| Q17                            | Card code (7 = prefer not to say)                                                         |
| Q18_1, Q18_2, Q18_3            | Section 7 codes                                                                           |

#### 9. Edit log

One line for each value changed and each card deleted: serial, variable, value as keyed (or as written, for cards keyed later), final value, rule. Plain blanks turned into 98, 99, 998 or 999 do not need a line.

## OB26\_envelope\_log.xlsx

[Open the file](inputs/OB26_envelope_log.xlsx) · Excel workbook, 11 KB

**Sheet: Envelope log**

| BRTA On-Board Rider Survey, January 2026 - Envelope control log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One envelope per surveyed one-way trip. Returned = cards handed back, including blank and partly filled cards. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Envelope | Date | Day | Route | Direction | Trip start | Bus no. | Surveyor | First card | Last card | Cards returned | Refused | Keyed? | Notes |
| E01 | 2026-01-13 | Tue | 11 | Inbound | 07:05 | 1302 | C. Rice | 4001 | 4030 | 17 | 6 | Y |   |
| E02 | 2026-01-13 | Tue | 11 | Outbound | 08:10 | 1204 | C. Rice | 4031 | 4060 | 12 | 8 | Y |   |
| E03 | 2026-01-13 | Tue | 6 | Outbound | 12:20 | 1216 | R. Stephens | 4061 | 4090 | 11 | 1 | Y |   |
| E04 | 2026-01-13 | Tue | 15 | Inbound | 06:40 | 1211 | R. Stephens | 4091 | 4120 | 18 | 2 | Y | Detour on Roosevelt, 10 min late |
| E05 | 2026-01-13 | Tue | 15 | Outbound | 16:15 | 1305 | R. Moreno | 4121 | 4150 | 19 | 8 | Y |   |
| E06 | 2026-01-14 | Wed | 18 | Outbound | 09:30 | 1216 | A. Hanson | 4151 | 4180 | 13 | 7 | Y |   |
| E07 | 2026-01-14 | Wed | 18 | Inbound | 15:25 | 1207 | C. Rice | 4181 | 4210 | 16 | 4 | Y |   |
| E08 | 2026-01-14 | Wed | 4 | Inbound | 07:20 | 1204 | C. Rice | 4211 | 4240 | 12 | 4 | Y |   |
| E09 | 2026-01-14 | Wed | 4 | Outbound | 17:10 | 1309 | R. Stephens | 4241 | 4270 | 15 | 5 | Y | Pencils ran out, used pens |
| E10 | 2026-01-14 | Wed | 9 | Outbound | 10:45 | 1211 | R. Stephens | 4271 | 4300 | 10 | 7 | Y |   |
| E11 | 2026-01-14 | Wed | 9 | Inbound | 16:35 | 1211 | R. Moreno | 4301 | 4330 | 15 | 2 | Y |   |
| E12 | 2026-01-15 | Thu | 21 | Inbound | 06:55 | 1211 | A. Hanson | 4331 | 4360 | 16 | 8 | Y |   |
| E13 | 2026-01-15 | Thu | 21 | Outbound | 14:05 | 1211 | C. Rice | 4361 | 4390 | 12 | 3 | Y |   |
| E14 | 2026-01-15 | Thu | 6 | Inbound | 08:25 | 1204 | C. Rice | 4391 | 4420 | 15 | 1 | Y |   |
| E15 | 2026-01-15 | Thu | 11 | Outbound | 18:20 | 1216 | R. Stephens | 4421 | 4450 | 11 | 4 | Y |   |
| E16 | 2026-01-17 | Sat | 11 | Inbound | 10:15 | 1211 | A. Hanson | 4451 | 4480 | 14 | 3 | Y |   |
| E17 | 2026-01-17 | Sat | 15 | Outbound | 13:40 | 1302 | C. Rice | 4481 | 4510 | 15 | 6 | Y | Two riders asked for Spanish card |
| E18 | 2026-01-17 | Sat | 18 | Outbound | 11:30 | 1216 | C. Rice | 4511 | 4540 | 16 | 9 | Y |   |
| E19 | 2026-01-17 | Sat | 6 | Inbound | 15:10 | 1216 | R. Stephens | 4541 | 4570 | 10 | 3 | Y | Bus change at transit center |
| E20 | 2026-01-20 | Tue | 4 | Outbound | 12:50 | 1216 | C. Rice | 4571 | 4600 | 10 | 7 | Y |   |
| E21 | 2026-01-20 | Tue | 9 | Outbound | 07:15 | 1302 | R. Stephens | 4601 | 4630 | 14 | 1 | Y |   |
| E22 | 2026-01-20 | Tue | 11 | Outbound | 15:35 | 1305 | R. Stephens | 4631 | 4660 | 19 | 7 | Y |   |
| E23 | 2026-01-21 | Wed | 15 | Inbound | 11:10 | 1211 | A. Hanson | 4661 | 4690 | 13 | 3 | Y |   |
| E24 | 2026-01-21 | Wed | 21 | Outbound | 17:25 | 1302 | A. Hanson | 4691 | 4720 | 15 | 2 | Y |   |
| E25 | 2026-01-21 | Wed | 18 | Inbound | 18:40 | 1305 | C. Rice | 4721 | 4750 | 9 | 5 | Y | Light load |
| E26 | 2026-01-22 | Thu | 6 | Outbound | 07:40 | 1204 | R. Stephens | 4751 | 4780 | 17 | 6 | Y |   |
| E27 | 2026-01-22 | Thu | 15 | Inbound | 15:40 | 1207 | R. Moreno | 4781 | 4810 | 16 | 5 | N | Envelope found in R. Moreno's bag 2/3. Not keyed, cards scanned. |
| Total |   |   |   |   |   |   |   |   |   | 380 | 127 |   |   |

**Sheet: Routes**

| Route | Name | Surveyed Jan 2026 |
|---|---|---|
| 2 | South Main | No |
| 4 | Levy | Yes |
| 6 | West Markham | Yes |
| 9 | Chenal / Rodney Parham | Yes |
| 11 | Asher / University | Yes |
| 13 | Rosedale | No |
| 15 | Baseline | Yes |
| 18 | McCain | Yes |
| 21 | Mabelvale | Yes |
| 24 | Airport / College Station | No |
| 30 | Maumelle Express | No |
| 33 | Sherwood | No |

## OB26\_keyed\_raw.xlsx

[Open the file](inputs/OB26_keyed_raw.xlsx) · Excel workbook, 53 KB

**Sheet: KEYED**

| SERIAL | ENV | DATE | ROUTE | DIR | Q1 | Q1\_OTH | Q2 | Q2\_RTE | Q2\_OTH | Q3 | Q3\_OTH | Q4 | Q4\_RTE | Q4\_OTH | Q5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4001 | E01 | 2026-01-13 | 11 | I | 1 |   | 2 | 15 |   | 2 |   | 1 |   |   | 3 |
| 4003 | E01 | 2026-01-13 | 11 | I | 1 |   | 3 |   |   | 4 |   | 2 |   |   | 2 |
| 4005 | E01 | 2026-01-13 |   | I | 1 |   | 2 | 4 |   | 2 |   | 1 |   |   | 6 |
| 4070 | E01 | 2026-01-13 | 11 | I | 1 |   | 3/5 |   |   | 2 |   | 2 | 12 |   | 1 |
| 4008 | E01 | 2026-01-13 | 11 | I | 2 |   | 5 |   |   | 5 |   | 5 |   |   | 1/4 |
| 4009 | E01 | 2026-01-13 | 11 | I | 1 |   | 1 |   |   | 7 |   | 1 |   |   | 2 |
| 4010 | E01 | 2026-01-13 | 51 | I | 1 |   | 1 |   |   | 3 |   | 2 | 21 |   | 1 |
| 4012 | E01 | 2026-01-13 | 11 | I | 7 |   | 1 |   |   | 5 |   | 2 | 15 |   | 2 |
| 4013 | E01 | 2026-01-13 | 11 | I | 1 |   | 3 |   |   | 5 |   | 2 | 13 |   | 4 |
| 4014 | E01 | 2026-01-13 | 11 | I | 1 |   | 2 | 4 |   | 6 |   | 8 |   | company shuttle | 3 |
| 4015 | E01 | 2026-01-13 | 11 | I | 1 |   | 1 |   |   | 6 |   | 1 |   |   | 4 |
| 4016 | E01 | 2026-01-13 | 11 | I | 1 |   | 6 |   |   | 4 |   | 6 |   |   | 4 |
| 4017 | E01 | 2026-01-13 | 11 | I | 1 |   | 1 |   |   | 2 |   | 1 |   |   | 1 |
| 4019 | E01 | 2026-01-13 | 11 | I | 1 |   | 1 |   |   | 7 |   | 1 |   |   | 1 |
| 4020 | E01 | 2026-01-13 | 11 | I | 1 |   | 1 |   |   | 2 |   | 2 | 21 |   | 2 |
| 4021 | E01 | 2026-01-13 | 11 | I | 1 |   | 6 |   |   | 7 |   | 6 |   |   | 4 |
| 4023 | E01 | 2026-01-13 | 11 | I | 1 |   | 1 |   |   | 2 |   | 2 | 18 |   | 2 |
| 4031 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 2 |   | 7 |   |   | 1 |
| 4033 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 2 |   | 1 |   |   | 1 |
| 4304 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 2 |   | 2 | 15 |   | 1 |
| 4036 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 8 | church | 1 |   |   | 3 |
| 4037 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 2 |   | 1 |   |   | 6 |
| 4039 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 1 |   | 1 |   |   | 1 |
| 4040 | E02 | 2026-01-13 | 11 | O | 6 |   | 1 |   |   | 1 |   | 1 |   |   | 5 |
| 4042 | E02 | 2026-01-13 | 11 | O | 6 |   | 1 |   |   | 1/5 |   | 2 | 24 |   | 2 |
| 4044 | E02 | 2026-01-13 | 11 | O | 1 |   | 2 | 9 |   | 4 |   | 1 |   |   | 1 |
| 4045 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 2 |   | 3 |   |   | 3 |
| 4046 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 4 |   | 2 | 4 |   | 1 |
| 4049 | E02 | 2026-01-13 | 11 | O | 1 |   | 1 |   |   | 4 |   | 1 |   |   | 4 |
| 4091 | E04 | 2026-01-13 | 15 | I | 1 |   | 2 | 15 |   | 2 |   | 1 |   |   | 2 |
| 4092 | E04 | 2026-01-13 | 15 | I | 1 |   | 2 | 11 |   | 2 |   | 5 |   |   | 1 |
| 4093 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 8 | Walgreens for my meds | 1 |   |   | 4 |
| 4094 | E04 | 2026-01-13 | 15 | I | 1 |   | 2 | 4 |   | 3 |   | 1 |   |   | 3 |
| 4095 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 7 |   | 1 |   |   | 7 |
| 4098 | E04 | 2026-01-13 | 15 | I | 2 |   | 2 | 4 |   | 1 |   | 1 |   |   | 1 |
| 4099 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 2 |   | 1 |   |   | 2 |
| 4101 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 8 | job interview | 2 | 11 |   | 4 |
| 4102 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 2 |   |   |   |   | 2 |
| 4103 | E04 | 2026-01-13 | 15 | I | 1 |   | 1/2 | 11 |   | 6 |   | 1 |   |   | 8 |
| 4104 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 2 |   | 1 |   |   | 1 |
| 4105 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 3 |   | 1 |   |   |   |
| 4107 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 2 |   | 1 |   |   | 1 |
| 4109 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 8 | bank | 2 | 15 |   | 4 |
| 4111 | E04 | 2026-01-13 |   | I | 2 |   | 1 |   |   | 1 |   | 1 |   |   | 1 |
| 4112 | E04 | 2026-01-13 | 15 | I | 1 |   | 3 |   |   | 2 |   | 1 |   |   | 3 |
| 4113 | E04 | 2026-01-13 | 15 | I | 1 |   | 2 | 21 |   | 5 |   | 2 | 13 |   | 1 |
| 4115 | E04 | 2026-01-13 | 15 | I | 1 |   | 1 |   |   | 2 |   | 1 |   |   | 1 |
| 4123 | E05 | 2026-01-13 | 15 | O | 5 |   | 1 |   |   | 1 |   | 1 |   |   | 4 |
| 4125 | E05 | 2026-01-13 | 15 | O | 3 |   | 2 | 4 |   | 6 |   | 2 | 24 |   | 6 |
| 4126 | E05 | 2026-01-13 | 15 | O | 4 |   | 1 |   |   | 5 |   | 1 |   |   | 1 |
| 4127 | E05 | 2026-01-12 | 15 | O | 7 |   |   |   |   | 1 |   | 2 | 33 |   | 2 |
| 4128 | E05 | 2026-01-13 | 15 | O | 1 |   | 1 |   |   | 3 |   | 2 | 9 |   | 8 |
| 4129 | E05 | 2026-01-13 | 15 | O | 4 |   | 2 | 6 |   | 1 |   | 2 | 24 |   | 2 |
| 4130 | E05 | 2026-01-13 | 15 | O | 8 | laundromat | 1 |   |   | 1 |   | 2 | 24 |   | 3 |
| 4131 | E05 | 2026-01-13 | 15 | O | 6 |   | 2 | 18 |   | 1 |   | 1 |   |   | 4 |
| 4132 | E05 | 2026-01-13 | 15 | O | 1 |   | 1 |   |   | 5 | Kroger | 1 |   |   | 3 |
| 4134 | E05 | 2026-01-13 | 15 | O | 8 | lunch | 1 |   |   | 1 |   | 1 |   |   | 4 |
| 4135 | E05 | 2026-01-13 | 15 | O | 5 |   | 6 |   |   | 1 |   | 6 |   |   | 4 |
| 4136 | E05 | 2026-01-13 | 15 | O | 4 |   | 1 |   |   | 1 |   | 1 |   |   | 2 |

… (311 more rows and more columns in the original file)

## OB26\_rider\_card\_blank.pdf

[Open the file](inputs/OB26_rider_card_blank.pdf) · PDF, 6 KB

```
Big Rock Transit Authority  |  On-Board Rider Survey
Tell us about the trip you are making right now. Mark ONE box for each question unless it says otherwise. For riders 16 and older.
Please give the card back to the surveyor before you get off. Your answers are confidential. Form OB-26
OFFICE USE   Env
Route
Direction
Date
Card no.
1. Where are you COMING FROM now?
Home
1
Work
2
School / college (student)
3
Medical or dental
4
Shopping
5
Social, recreation, church
6
Personal business
7
Other:
8
2. How did you get to THIS bus?
Walked
1
Transferred from bus route
2
Dropped off by someone
3
Drove and parked
4
Bicycle or scooter
5
Wheelchair / mobility device
6
Uber, Lyft or taxi
7
Other:
8
3. Where are you GOING now?
Home
1
Work
2
School / college (student)
3
Medical or dental
4
Shopping
5
Social, recreation, church
6
Personal business
7
Other:
8
4. After you get off this bus, how will you get there?
Walk
1
Transfer to bus route
2
Get picked up by someone
3
Drive (parked car)
4
Bicycle or scooter
5
Wheelchair / mobility device
6
Uber, Lyft or taxi
7
Other:
8
5. How did you pay for this ride?
Cash, single ride
1
Day pass
2
31-day pass
3
Reduced fare (65+, disability)
4
Student / youth pass
5
Mobile app
6
Free (child, employee)
7
Other:
8
6. How often do you ride BRTA?
6 or 7 days a week
1
4 or 5 days a week
2
2 or 3 days a week
3
About once a week
4
1 to 3 days a month
5
Less often / first time
6
7. How long have you been riding BRTA?
Less than 6 months
1
6 months to 1 year
2
1 to 2 years
3
3 to 5 years
4
More than 5 years
5
8. If there were no bus, how would you make this trip?
Would not make this trip
1
Drive myself
2
Get a ride with someone
3
Uber, Lyft or taxi
4
Walk
5
Bicycle or scooter
6
BRTA Links paratransit
7
Other:
8
9. Please rate BRTA. Circle one number on each line.
1 = very poor     5 = very good     8 = no opinion
Buses running on time
1
2
3
4
5
8
How often buses run
1
2
3
4
5
8
Hours of service
1
2
3
4
5
8
Feeling safe at stops
1
2
3
4
5
8
Driver courtesy
1
2
3
4
5
8
BRTA overall
1
2
3
4
5
8
10. How many working vehicles does your household have?
None (go to 11)
1
2
3 or more
10a. Could you have used one for this trip?
Yes
No
11. Do you have a driver's license?
Yes
No
12. How many people are in your household, with you?
13. How many of them, with you, have a job?
14. What is your age?
15. Are you...
Employed full time
1
Employed part time
2
Student, not employed
3
Homemaker / caregiver
4
Unemployed
5
Retired
6
Disabled, unable to work
7
Other:
8
16. What is your race or ethnicity? (Mark ALL that apply)
Black / African American
1
White
2
Hispanic / Latino
3
Asian
4
American Indian
5
Pacific Islander
6
Other:
7
17. What was your total household income last year?
Under $10,000
1
$10,000 - $19,999
2
$20,000 - $29,999
3
$30,000 - $39,999
4
$40,000 - $59,999
5
$60,000 or more
6
Prefer not to say
7
18. What ONE improvement would you most like BRTA to make?
Thank you! Return this card to the surveyor, or call 501-555-0110.
```
