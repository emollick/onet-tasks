# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README\_enrollment\_export.txt

[Open the file](inputs/README_enrollment_export.txt) · text, 2 KB

```
PECAN BRANCH SWIM SCHOOLS - front desk system export
Pulled by: Clyde Vega, 1/5/2026        Data through: close of business 12/31/2025

students.csv           one row per student (children and adults)
enrollment_lines.csv   one row per line on the student's account

Lines
- A line is one student in one class: school, program, level, day, time.
- When a student moves level or changes day or time, the desk closes the line
  and opens a new one under the same student_id. The new line usually starts
  within a few days. end_reason on the closed line says "Level up" or
  "Day/time change".
- Any other end_reason means the student left. Some come back later, same
  student_id.
- end_date blank = enrolled as of 12/31/2025.
- monthly_rate is what the family pays after sibling discount (10% off second
  and later children), at the last rate billed on the line.
- We moved to this system on 1/1/2022. Students who were enrolled that day came
  across with the start date of the line they were on. Anyone who had left
  before then was not brought over.

Program codes
  CORE  regular lessons, parent-and-baby through Level 5
  TSAT  Tadpole Saturdays (2023 launch; after its first year new sign-ups are CORE)
  SCLB  Stroke Club (2024 launch; same)
  ADLT  adult lessons pilot, Frisco and Richardson, from Jan 2024
  HMSC  homeschool midday pilot, Plano, from Sep 2024
  ADPT  adaptive one-to-one pilot, Richardson, from Jan 2025

Levels
  PM1-PM3 parent-and-baby, 6-35 months     TT1-TT2 ages 3-5
  LV1-LV5 ages 6 and up and 3-5s who have moved up (LV1-LV2 = beginner)
  HS1-HS3 homeschool    AD1-AD2 adult    AP adaptive    SC Stroke Club

waitlist_2026-01-05.csv is the raw list. One row per request, per school and
block. Nothing is taken off the list when a child gets a place. family_id and
date of birth match students.csv when the family is already in the system;
families new to us get an id starting with 9.
```

## enrollment\_lines.csv

[Open the file](inputs/enrollment_lines.csv) · CSV table, 3.1 MB

| student\_id | school | program | level | day | time | start\_date | end\_date | end\_reason | monthly\_rate |
|---|---|---|---|---|---|---|---|---|---|
| 67553 | Richardson | CORE | PM1 | Sat | 11:00 | 2021-07-03 | 2022-01-01 | Level up | 100.8 |
| 67558 | Richardson | CORE | PM1 | Sun | 13:00 | 2021-07-03 | 2022-01-01 | Level up | 100.8 |
| 67031 | Richardson | CORE | TT2 | Wed | 16:30 | 2021-07-04 | 2022-01-04 | Level up | 104.49 |
| 65772 | Richardson | CORE | LV5 | Tue | 16:00 | 2021-07-06 | 2022-01-02 | Day/time change | 116.1 |
| 52595 | Plano | CORE | LV2 | Thu | 16:30 | 2021-07-07 | 2022-01-01 | Day/time change | 116.1 |
| 67571 | Richardson | CORE | LV1 | Tue | 18:30 | 2021-07-07 | 2022-01-06 | Level up | 104.49 |
| 53831 | Plano | CORE | PM1 | Sat | 09:30 | 2021-07-10 | 2022-01-10 | Level up | 100.8 |
| 66324 | Richardson | CORE | LV4 | Mon | 17:30 | 2021-07-10 | 2022-01-05 | Level up | 104.49 |
| 42943 | Frisco | CORE | PM2 | Sun | 15:00 | 2021-07-12 | 2022-01-01 | Level up | 100.8 |
| 42938 | Frisco | CORE | PM2 | Sat | 08:30 | 2021-07-15 | 2022-01-02 | Day/time change | 100.8 |
| 53028 | Plano | CORE | PM2 | Sat | 12:30 | 2021-07-15 | 2022-01-15 | Level up | 100.8 |
| 42170 | Frisco | CORE | LV2 | Fri | 16:00 | 2021-07-16 | 2022-01-15 | Level up | 116.1 |
| 42507 | Frisco | CORE | LV3 | Fri | 17:00 | 2021-07-16 | 2022-01-14 | Level up | 116.1 |
| 42667 | Frisco | CORE | PM2 | Sun | 15:00 | 2021-07-16 | 2022-01-02 | Level up | 100.8 |
| 76969 | Mansfield | CORE | TT2 | Thu | 10:00 | 2021-07-17 | 2022-01-13 | Level up | 116.1 |
| 77915 | Mansfield | CORE | LV2 | Wed | 18:30 | 2021-07-17 | 2022-01-17 | Level up | 116.1 |
| 77919 | Mansfield | CORE | LV1 | Tue | 16:30 | 2021-07-17 | 2022-01-03 | Level up | 116.1 |
| 42645 | Frisco | CORE | PM3 | Sat | 11:00 | 2021-07-18 | 2022-01-08 | Level up | 100.8 |
| 50559 | Plano | CORE | LV3 | Sat | 09:30 | 2021-07-18 | 2022-01-14 | Level up | 116.1 |
| 67117 | Richardson | CORE | LV2 | Wed | 17:30 | 2021-07-18 | 2022-01-01 | Level up | 116.1 |
| 77928 | Mansfield | CORE | TT1 | Tue | 18:30 | 2021-07-18 | 2022-01-07 | Level up | 116.1 |
| 43058 | Frisco | CORE | PM2 | Sat | 09:00 | 2021-07-19 | 2022-01-04 | Level up | 100.8 |
| 53864 | Plano | CORE | TT2 | Sat | 09:00 | 2021-07-19 | 2022-01-08 | Level up | 116.1 |
| 76972 | Mansfield | CORE | LV4 | Thu | 17:30 | 2021-07-19 | 2022-01-04 | Level up | 116.1 |
| 77477 | Mansfield | CORE | LV2 | Tue | 16:00 | 2021-07-20 | 2022-01-11 | Level up | 116.1 |
| 75646 | Mansfield | CORE | LV5 | Thu | 17:30 | 2021-07-21 | 2022-01-17 | Day/time change | 116.1 |
| 76493 | Mansfield | CORE | LV5 | Wed | 18:30 | 2021-07-21 | 2022-01-09 | Day/time change | 116.1 |
| 53884 | Plano | CORE | PM2 | Sun | 15:00 | 2021-07-22 | 2022-01-01 | Level up | 100.8 |
| 77935 | Mansfield | CORE | TT1 | Thu | 17:30 | 2021-07-22 | 2022-01-10 | Level up | 116.1 |
| 77938 | Mansfield | CORE | PM1 | Tue | 10:00 | 2021-07-22 | 2022-01-10 | Level up | 100.8 |
| 43050 | Frisco | CORE | LV5 | Wed | 16:00 | 2021-07-23 | 2022-01-14 | Day/time change | 116.1 |
| 43773 | Frisco | CORE | TT1 | Thu | 11:00 | 2021-07-23 | 2022-01-13 | Level up | 116.1 |
| 67619 | Richardson | CORE | LV1 | Thu | 16:00 | 2021-07-23 | 2022-01-08 | Level up | 116.1 |
| 52014 | Plano | CORE | PM3 | Sat | 11:30 | 2021-07-24 | 2022-01-18 | Level up | 100.8 |
| 53886 | Plano | CORE | TT1 | Sat | 10:30 | 2021-07-24 | 2022-01-16 | Level up | 116.1 |
| 53892 | Plano | CORE | LV1 | Wed | 17:00 | 2021-07-24 | 2022-01-08 | Other activity | 116.1 |
| 67628 | Richardson | CORE | TT1 | Mon | 17:00 | 2021-07-24 | 2022-01-06 | Level up | 116.1 |
| 51975 | Plano | CORE | LV5 | Sat | 08:00 | 2021-07-26 | 2022-01-23 | Day/time change | 116.1 |
| 53081 | Plano | CORE | LV1 | Fri | 18:00 | 2021-07-27 | 2022-01-07 | Day/time change | 116.1 |
| 53333 | Plano | CORE | LV3 | Wed | 16:30 | 2021-07-27 | 2022-01-25 | Day/time change | 116.1 |
| 53905 | Plano | CORE | TT1 | Wed | 18:30 | 2021-07-27 | 2022-01-07 | Level up | 104.49 |
| 40742 | Frisco | CORE | LV4 | Sat | 08:30 | 2021-07-28 | 2022-01-26 | Level up | 116.1 |
| 43368 | Frisco | CORE | LV3 | Mon | 18:30 | 2021-07-29 | 2022-01-26 | Level up | 116.1 |
| 43803 | Frisco | CORE | PM2 | Sat | 08:00 | 2021-07-29 | 2022-01-13 | Level up | 100.8 |
| 52581 | Plano | CORE | PM3 | Tue | 10:30 | 2021-07-29 | 2022-01-22 | Level up | 100.8 |
| 53026 | Plano | CORE | PM2 | Mon | 10:30 | 2021-07-29 | 2022-01-02 | Level up | 100.8 |
| 53925 | Plano | CORE | LV1 | Thu | 16:30 | 2021-07-29 | 2022-01-21 | Level up | 116.1 |
| 66870 | Richardson | CORE | LV3 | Mon | 18:00 | 2021-07-29 | 2022-01-11 | Level up | 116.1 |
| 76465 | Mansfield | CORE | TT1 | Tue | 10:30 | 2021-07-29 | 2022-01-11 | Level up | 116.1 |
| 43809 | Frisco | CORE | TT1 | Sat | 08:30 | 2021-07-30 | 2022-01-20 | Level up | 116.1 |
| 50741 | Plano | CORE | LV1 | Sat | 11:30 | 2021-07-30 | 2022-01-21 | Level up | 104.49 |
| 52754 | Plano | CORE | LV3 | Wed | 16:30 | 2021-07-30 | 2022-01-15 | Level up | 116.1 |
| 52772 | Plano | CORE | TT2 | Thu | 11:30 | 2021-07-30 | 2022-01-16 | Level up | 116.1 |
| 66198 | Richardson | CORE | LV2 | Sun | 15:00 | 2021-07-30 | 2022-01-14 | Level up | 116.1 |
| 67108 | Richardson | CORE | TT2 | Sun | 14:30 | 2021-07-30 | 2022-01-05 | Other activity | 116.1 |
| 77374 | Mansfield | CORE | TT1 | Sat | 11:30 | 2021-07-30 | 2022-01-01 | Reached goal | 116.1 |
| 52317 | Plano | CORE | LV1 | Sun | 14:30 | 2021-07-31 | 2022-01-08 | Cost | 116.1 |
| 66632 | Richardson | CORE | LV1 | Thu | 16:00 | 2021-07-31 | 2022-01-01 | Level up | 116.1 |
| 43084 | Frisco | CORE | LV2 | Sun | 16:00 | 2021-08-01 | 2022-01-07 | Level up | 116.1 |

… (44,224 more rows in the original file)

## launch\_history\_2023-2025.pdf

[Open the file](inputs/launch_history_2023-2025.pdf) · PDF, 4 KB

```
Program launches 2023-2025: concept test against
result
Compiled by Dana Garrett, October 2025, for the owners' file. Surveys by Trinity Fork Fieldwork, same
question and scale each time.
Tadpole Saturdays (children 6-35 months with a parent, Saturday mornings). Opened April 3,
2023. Tested November 2022: top box 13.0%, top two boxes 37%.
School
Eligible children
Seats
First full
Sign-ups,
12 months
Enrolled at end
of month 12
Frisco
5,800
24
May 18, 2023
50
24
Plano
8,860
24
May 20, 2023
64
24
McKinney
6,070
96
-
121
49
Mansfield
7,030
96
-
133
67
Total
27,760
240
368
164
Stroke Club (children 8-12 who can swim 25 yards, after school). Opened September 3, 2024.
Tested March 2024: top box 7.0%, top two boxes 31%.
School
Eligible children
Seats
First full
Sign-ups,
12 months
Enrolled at end
of month 12
Plano
10,410
20
Jan 22, 2025
40
20
Richardson
8,290
80
-
90
64
Mansfield
9,120
88
-
93
58
Total
27,820
188
223
142
How the columns are built
Eligible children: children of the right age (and, for Stroke Club, swimming ability) living in ZIPs 15
minutes or less from one of our schools. Each ZIP counts once, for the school it is nearest to.
Top box: share of eligible children in the general parent panel, living 15 minutes or less from one of our
schools, whose parent said "definitely would" and could make the times the class runs. Weighted. Our
own customers are not included. Top two boxes adds "probably would".
Sign-ups: students who started in the first 12 months, including any who left. Seats: most students the
class times could hold at once. When every seat was taken the desk stopped signing up until someone
left.
Marketing support was about the same for every launch: email to our list, school flyers and six weeks of
local social ads. The 2026 launches are budgeted the same way.
```

## launch\_plan\_thread.eml

[Open the file](inputs/launch_plan_thread.eml) · email, 3 KB

```
From: Sean Lindqvist <slindqvist@pecanbranchswim.com>
To: Vincent Ferguson <vferguson@pecanbranchswim.com>, Leilani Watson <lwatson@pecanbranchswim.com>, Olga Harper <oharper@pecanbranchswim.com>
Cc: Thuy Austin <taustin@pecanbranchswim.com>
Date: Mon, 05 Jan 2026 16:47:00 -0600
Subject: RE: RE: RE: 2026 launches

All,

From the pool side:

- One launch per school this year. A school team can train up and open one new program, not two.
- Whatever we open has to be at 45 enrolled or better at the end of month 12. Below that I can't keep the classes full enough to hold teachers, and we close it.
- Grid is attached to Thuy's folder, as of New Year's Eve. I'm not adding stations or hours in 2026. If a block is full, it's full.
- Mornings are wide open everywhere. I'd love something to put in them.
- The Richardson midday rental can be ended on 60 days' notice if there's a better use for it. We'd lose the rent.
- A new program doesn't take slots I've already promised.

Sean

-----Original Message-----
From: Olga Harper
Sent: Monday, January 5, 2026 2:20 PM
To: Vincent Ferguson; Leilani Watson
Cc: Sean Lindqvist
Subject: RE: RE: 2026 launches

I looked at how long people stay. From Clyde's export, the average closed line
lasts 3.5 months for regular lessons, 3.8 for the homeschool pilot and 2.2 for
adults. That's close enough that I'd treat a sign-up as a sign-up. On that basis adults at
$149 look like the best money on the sheet, and we had 175 adults sign up last
year at two schools with hardly any push.

Olga

-----Original Message-----
From: Vincent Ferguson
Sent: Monday, January 5, 2026 11:05 AM
To: Leilani Watson
Cc: Olga Harper; Sean Lindqvist
Subject: RE: 2026 launches

Two things before you settle this.

Our customer is the $125,000 household and always has been. I had Clyde run it.
In ZIPs above $125,000 we have about 9 students for every thousand kids under 15.
In ZIPs under $75,000 it's under 4. Garland and Irving are slow because of who
lives there, and I don't want to pour launch money into them.

Second, there are more than a thousand names on the waitlist and most of them
are Frisco and Plano, after school. The market is telling us where to go. Put the
school-age class there.

Vincent

-----Original Message-----
From: Leilani Watson
Sent: Friday, January 2, 2026 3:31 PM
To: Vincent Ferguson; Olga Harper; Sean Lindqvist
Subject: 2026 launches

Program sheet attached, five candidates. The survey came back strong: one
parent in five with a baby or toddler says they'd definitely sign up for that
class, and nearly half the homeschool parents. Thuy will work up the numbers.
Send me anything she should know by Monday.

Leilani
```

## pool\_grid\_2025-12-31.xlsx

[Open the file](inputs/pool_grid_2025-12-31.xlsx) · Excel workbook, 9 KB

**Sheet: Pool grid**

| Pool grid by school and block - position at close of business Wed 12/31/2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One class slot = one instructor, one station, 30 minutes, once a week. Open slots have water time and a station free. Prepared by S. Lindqvist 1/5/2026 |   |   |   |   |   |   |   |   |   |   |
| School | Block | Hours | Slots on timetable | Slots running | Slots open | Open slots already promised | Students enrolled | Seats in running classes | Seats filled | Note |
| Frisco | Weekday morning | Mon-Fri 9:00-12:00 | 59 | 13 | 46 |   | 40 | 52 | 0.7692 |   |
| Frisco | Weekday midday | Mon-Fri 12:00-3:00 | 8 | 0 | 8 |   | 0 | 0 |   | Preschool contract groups use the rest of this block. |
| Frisco | After school | Mon-Thu 4:00-7:00 | 74 | 74 | 0 |   | 287 | 296 | 0.9696 |   |
| Frisco | Evening | Mon-Thu 7:00-8:30 | 17 | 8 | 9 |   | 25 | 32 | 0.7812 |   |
| Frisco | Friday late | Fri 4:00-6:30 | 16 | 13 | 3 |   | 44 | 52 | 0.8462 |   |
| Frisco | Saturday | Sat 8:00-1:00 | 38 | 38 | 0 |   | 168 | 175 | 0.96 |   |
| Frisco | Sunday | Sun 1:00-4:30 | 22 | 18 | 4 |   | 59 | 72 | 0.8194 |   |
| Plano | Weekday morning | Mon-Fri 9:00-12:00 | 69 | 17 | 52 |   | 55 | 68 | 0.8088 |   |
| Plano | Weekday midday | Mon-Fri 12:00-3:00 | 56 | 25 | 31 |   | 76 | 100 | 0.76 | Includes homeschool pilot |
| Plano | After school | Mon-Thu 4:00-7:00 | 75 | 75 | 0 |   | 290 | 300 | 0.9667 |   |
| Plano | Evening | Mon-Thu 7:00-8:30 | 11 | 5 | 6 |   | 15 | 20 | 0.75 |   |
| Plano | Friday late | Fri 4:00-6:30 | 15 | 13 | 2 |   | 39 | 52 | 0.75 |   |
| Plano | Saturday | Sat 8:00-1:00 | 38 | 38 | 0 |   | 167 | 175 | 0.9543 |   |
| Plano | Sunday | Sun 1:00-4:30 | 23 | 20 | 3 |   | 65 | 80 | 0.8125 |   |
| McKinney | Weekday morning | Mon-Fri 9:00-12:00 | 61 | 11 | 50 |   | 35 | 44 | 0.7955 |   |
| McKinney | Weekday midday | Mon-Fri 12:00-3:00 | 52 | 0 | 52 |   | 0 | 0 |   |   |
| McKinney | After school | Mon-Thu 4:00-7:00 | 65 | 61 | 4 |   | 237 | 244 | 0.9713 |   |
| McKinney | Evening | Mon-Thu 7:00-8:30 | 17 | 4 | 13 |   | 12 | 16 | 0.75 |   |
| McKinney | Friday late | Fri 4:00-6:30 | 15 | 10 | 5 |   | 31 | 40 | 0.775 |   |
| McKinney | Saturday | Sat 8:00-1:00 | 32 | 30 | 2 | 2 | 133 | 138 | 0.9638 | 2 slots promised to move-ups |
| McKinney | Sunday | Sun 1:00-4:30 | 25 | 16 | 9 |   | 49 | 64 | 0.7656 |   |
| Richardson | Weekday morning | Mon-Fri 9:00-12:00 | 58 | 10 | 48 |   | 30 | 40 | 0.75 |   |
| Richardson | Weekday midday | Mon-Fri 12:00-3:00 | 0 | 0 | 0 |   | 0 | 0 |   | Block rented to Canyon Creek Masters through 5/31/2027, \$3,400/mo. No classes. |
| Richardson | After school | Mon-Thu 4:00-7:00 | 73 | 73 | 0 |   | 283 | 292 | 0.9692 |   |
| Richardson | Evening | Mon-Thu 7:00-8:30 | 16 | 9 | 7 |   | 28 | 36 | 0.7778 |   |
| Richardson | Friday late | Fri 4:00-6:30 | 20 | 16 | 4 |   | 51 | 64 | 0.7969 |   |
| Richardson | Saturday | Sat 8:00-1:00 | 31 | 31 | 0 |   | 138 | 143 | 0.965 |   |
| Richardson | Sunday | Sun 1:00-4:30 | 32 | 26 | 6 |   | 75 | 104 | 0.7212 |   |
| Garland | Weekday morning | Mon-Fri 9:00-12:00 | 71 | 9 | 62 |   | 27 | 36 | 0.75 |   |
| Garland | Weekday midday | Mon-Fri 12:00-3:00 | 60 | 0 | 60 |   | 0 | 0 |   |   |
| Garland | After school | Mon-Thu 4:00-7:00 | 78 | 49 | 29 | 5 | 155 | 196 | 0.7908 | 5 slots promised to Level 2-3 move-ups from February |
| Garland | Evening | Mon-Thu 7:00-8:30 | 17 | 3 | 14 |   | 7 | 12 | 0.5833 |   |
| Garland | Friday late | Fri 4:00-6:30 | 18 | 6 | 12 |   | 18 | 24 | 0.75 |   |
| Garland | Saturday | Sat 8:00-1:00 | 32 | 26 | 6 | 3 | 98 | 120 | 0.8167 | 3 slots promised to move-ups |
| Garland | Sunday | Sun 1:00-4:30 | 28 | 12 | 16 |   | 38 | 48 | 0.7917 |   |
| Irving | Weekday morning | Mon-Fri 9:00-12:00 | 69 | 3 | 66 |   | 9 | 12 | 0.75 |   |
| Irving | Weekday midday | Mon-Fri 12:00-3:00 | 63 | 0 | 63 |   | 0 | 0 |   |   |
| Irving | After school | Mon-Thu 4:00-7:00 | 50 | 26 | 24 | 4 | 82 | 104 | 0.7885 | 4 slots promised to Level 2-3 move-ups from February |
| Irving | Evening | Mon-Thu 7:00-8:30 | 16 | 1 | 15 |   | 2 | 4 | 0.5 |   |
| Irving | Friday late | Fri 4:00-6:30 | 17 | 4 | 13 |   | 10 | 16 | 0.625 |   |
| Irving | Saturday | Sat 8:00-1:00 | 24 | 16 | 8 | 4 | 54 | 74 | 0.7297 | 4 slots promised to move-ups |
| Irving | Sunday | Sun 1:00-4:30 | 23 | 5 | 18 |   | 13 | 20 | 0.65 |   |
| Mansfield | Weekday morning | Mon-Fri 9:00-12:00 | 65 | 10 | 55 |   | 30 | 40 | 0.75 |   |
| Mansfield | Weekday midday | Mon-Fri 12:00-3:00 | 54 | 0 | 54 |   | 0 | 0 |   |   |
| Mansfield | After school | Mon-Thu 4:00-7:00 | 108 | 96 | 12 | 2 | 313 | 384 | 0.8151 | 2 slots promised to move-ups |
| Mansfield | Evening | Mon-Thu 7:00-8:30 | 19 | 7 | 12 |   | 21 | 28 | 0.75 |   |
| Mansfield | Friday late | Fri 4:00-6:30 | 20 | 14 | 6 |   | 45 | 56 | 0.8036 |   |
| Mansfield | Saturday | Sat 8:00-1:00 | 46 | 43 | 3 |   | 172 | 198 | 0.8687 |   |
| Mansfield | Sunday | Sun 1:00-4:30 | 32 | 21 | 11 |   | 63 | 84 | 0.75 |   |

**Sheet: Schools**

| School | Opened | Water temp (F) | Stations | Manager note |
|---|---|---|---|---|
| Richardson | Jun 2005 | 84 | 8 | Deeper, cooler pool. No children under 3 in this water. |
| Plano | Aug 2009 | 90 | 8 |   |
| Frisco | May 2014 | 90 | 9 |   |
| Mansfield | Apr 2018 | 91 | 9 |   |
| McKinney | Feb 2022 | 90 | 8 |   |
| Garland | Mar 2024 | 90 | 8 |   |
| Irving | Aug 2024 | 90 | 8 |   |

## program\_candidates\_2026\_v4.docx

[Open the file](inputs/program_candidates_2026_v4.docx) · Word document, 37 KB

#### 2026 program candidates

Working sheet, v4, 12 December 2025. Owner: Leilani Watson. All classes are 30 minutes, once a week, billed monthly, no contract. 10% sibling discount applies to every program.

|     | **Program**         | **Who it is for**                                                                                        | **When it would run**         | **Students per class slot** | **Monthly price** |
|-----|---------------------|----------------------------------------------------------------------------------------------------------|-------------------------------|-----------------------------|-------------------|
| A   | Baby Mornings       | Children 6 to 35 months, with a parent in the water                                                      | Weekday morning block         | 6                           | \$112             |
| B   | Catch-Up Club       | Children 6 to 11 who cannot swim 25 yards, grouped by age so a nine-year-old is not in with preschoolers | After school block, Mon-Thu   | 4                           | \$129             |
| C   | Never Too Late      | Adults 18 to 64 who cannot swim 25 yards                                                                 | Evening block, Mon-Thu        | 3                           | \$149             |
| D   | Homeschool Midday   | Homeschooled children 5 to 12                                                                            | Weekday midday block          | 5                           | \$112             |
| E   | Adaptive One-to-One | Children 3 to 12 with autism or another developmental or physical disability                             | Friday late and Sunday blocks | 1                           | \$189             |

##### Status

- C has been piloted at Frisco and Richardson since January 2024, D at Plano since September 2024, E at Richardson since January 2025. The pilots carry on where they are. A launch means a program at a school that does not have it.

- A and B have not been run in this form. Both age groups are in our regular lessons now.

- B takes new swimmers only. A child already in our regular lessons stays put.

- Launches open the first week of April 2026. First-year numbers are read at the end of March 2027.

## students.csv

[Open the file](inputs/students.csv) · CSV table, 497 KB

| student\_id | family\_id | dob | home\_zip |
|---|---|---|---|
| 40136 | 12126 | 2011-07-05 | 75033 |
| 40190 | 12173 | 2016-02-27 | 75034 |
| 40223 | 12200 | 2015-01-06 | 75035 |
| 40312 | 12279 | 2009-08-24 | 75033 |
| 40321 | 12286 | 2010-03-01 | 75035 |
| 40492 | 12424 | 2010-01-05 | 75056 |
| 40516 | 12443 | 2016-02-13 | 75035 |
| 40532 | 12457 | 2016-03-08 | 75035 |
| 40545 | 12465 | 2008-04-26 | 75035 |
| 40578 | 12492 | 2015-02-24 | 75033 |
| 40584 | 12496 | 2014-10-23 | 75035 |
| 40594 | 12505 | 2008-10-17 | 75035 |
| 40615 | 12525 | 2010-08-27 | 75035 |
| 40644 | 12556 | 2015-08-27 | 75033 |
| 40650 | 12560 | 2012-12-13 | 75034 |
| 40696 | 12603 | 2008-06-06 | 75033 |
| 40739 | 12634 | 2013-09-24 | 75036 |
| 40742 | 12639 | 2014-07-10 | 75068 |
| 40743 | 12640 | 2009-03-08 | 75034 |
| 40763 | 12653 | 2011-03-26 | 75035 |
| 40837 | 12709 | 2014-09-11 | 75034 |
| 40858 | 12728 | 2005-09-26 | 75035 |
| 40879 | 12747 | 2014-10-08 | 75056 |
| 40882 | 12747 | 2014-10-26 | 75056 |
| 40889 | 12750 | 2009-02-14 | 75035 |
| 40947 | 12792 | 2014-03-06 | 75035 |
| 40959 | 12800 | 2014-12-18 | 75033 |
| 41007 | 12845 | 2015-05-12 | 75035 |
| 41071 | 12891 | 2016-01-21 | 75035 |
| 41087 | 12902 | 2011-01-23 | 75035 |
| 41103 | 12918 | 2010-11-03 | 75035 |
| 41109 | 12926 | 2009-02-08 | 75036 |
| 41119 | 12930 | 2015-11-18 | 75034 |
| 41126 | 12939 | 2017-06-21 | 75033 |
| 41159 | 12970 | 2017-09-19 | 75035 |
| 41179 | 12984 | 2016-02-10 | 75035 |
| 41242 | 13032 | 2015-08-03 | 75035 |
| 41247 | 13037 | 2014-11-24 | 75035 |
| 41262 | 13055 | 2015-03-29 | 75035 |
| 41282 | 13076 | 2015-12-26 | 75035 |
| 41299 | 13090 | 2014-01-12 | 75035 |
| 41335 | 13131 | 2015-09-11 | 75036 |
| 41343 | 13137 | 2006-05-10 | 75035 |
| 41344 | 13139 | 2015-12-24 | 75035 |
| 41432 | 13214 | 2010-06-27 | 75035 |
| 41433 | 13216 | 2013-10-03 | 75033 |
| 41444 | 13219 | 2017-11-28 | 75035 |
| 41479 | 13251 | 2009-05-27 | 75036 |
| 41540 | 13299 | 2014-03-18 | 75035 |
| 41550 | 13301 | 2014-12-12 | 75035 |
| 41553 | 13306 | 2009-10-13 | 75034 |
| 41556 | 13308 | 2010-12-05 | 75035 |
| 41577 | 13324 | 2012-10-09 | 75035 |
| 41589 | 13333 | 2005-12-04 | 75035 |
| 41593 | 13337 | 2017-07-31 | 75034 |
| 41611 | 13350 | 2006-09-08 | 75035 |
| 41622 | 13363 | 2014-11-03 | 75035 |
| 41631 | 13367 | 2015-01-30 | 75035 |
| 41665 | 13400 | 2013-11-23 | 75035 |

… (17,487 more rows in the original file)

## survey\_nov2025\_questionnaire\_and\_layout.docx

[Open the file](inputs/survey_nov2025_questionnaire_and_layout.docx) · Word document, 38 KB

#### Household swim survey: questionnaire and data layout

Project TF-2217 for Pecan Branch Swim Schools. Trinity Fork Fieldwork. In field 3-19 November 2025, online, English and Spanish. Contact: Mei Reynolds. Data file: survey_nov2025_respondents.csv, 3,216 completes. Speeders, duplicates and failed attention checks were removed before delivery.

##### Samples (frame)

| **Code** | **Sample**                                                                       | **Completes** | **Weight (wt)**                                                                                                                  |
|----------|----------------------------------------------------------------------------------|---------------|----------------------------------------------------------------------------------------------------------------------------------|
| 1        | Parents of children under 13, general online panel, 65 ZIPs                      | 1,777         | Weighted to children under 13 by ZIP, age, schooling and disability. Homeschooling and disability were over-recruited. Mean 1.00 |
| 2        | Adults 18 to 64, general online panel, 65 ZIPs. Non-swimmers were over-recruited | 1,100         | Weighted to adults 18 to 64. Mean 1.00                                                                                           |
| 3        | Pecan Branch families, from the client email list                                | 339           | Not weighted. Set to 1                                                                                                           |

Parents answered about one child, the one with the next birthday. In frame 1 a weighted percentage is therefore a percentage of children, not of households. Blank means the question was not asked. 98 = don't know, 99 = prefer not to say.

##### Questions and codes

| **Column**              | **Question**                                                                                                     | **Codes**                                                                                                                                                      |
|-------------------------|------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| zip                     | Home ZIP code                                                                                                    | 5 digits                                                                                                                                                       |
| q1_age                  | Your age                                                                                                         | Years                                                                                                                                                          |
| q2_gender               | Are you…                                                                                                         | 1 man, 2 woman                                                                                                                                                 |
| q3_ethnicity            | Which best describes you?                                                                                        | 1 White, 2 Hispanic or Latino, 3 Black, 4 Asian, 5 other or more than one                                                                                      |
| q4_hhinc                | Household income before tax, last year                                                                           | 1 under \$35,000; 2 \$35,000-49,999; 3 \$50,000-74,999; 4 \$75,000-99,999; 5 \$100,000-149,999; 6 \$150,000-199,999; 7 \$200,000 or more; 99                   |
| q5_kids_u13             | How many children under 13 live with you?                                                                        | Number; 5 = 5 or more                                                                                                                                          |
| q6_child_months         | How old is this child?                                                                                           | Months                                                                                                                                                         |
| q7_schooling            | Where does this child go to school?                                                                              | 1 not in school yet, 2 public or charter, 3 private, 4 homeschool or homeschool co-op                                                                          |
| q8_child_swim           | (Child 3+) Which is closest?                                                                                     | 1 will not put face in, 2 can float or paddle but not swim 25 yards, 3 can swim 25 yards, 4 strong swimmer                                                     |
| q9_dx                   | (Child 3+) Has a doctor or school said this child has autism or another developmental or physical disability?    | 1 yes, 2 no, 98                                                                                                                                                |
| q10_self_swim           | (Adults sample) Could you swim 25 yards without stopping?                                                        | 1 cannot swim at all, 2 not 25 yards, 3 yes, 4 yes easily                                                                                                      |
| q11_lessons_now         | Is this child in swim lessons now?                                                                               | 1 Pecan Branch, 2 another provider, 3 no                                                                                                                       |
| q12_adult_home_weekdays | Is a parent or other adult free to take this child places during the working day?                                | 1 most days, 2 some days, 3 no                                                                                                                                 |
| q13a-q13f               | Which of these times could you realistically get to a 30-minute class every week? Tick all that apply            | 1 ticked, 0 not. a weekday mornings before noon; b weekdays noon to 3; c weekday afternoons 4 to 7; d weekday evenings after 7; e Saturday; f Sunday afternoon |
| q14_max_drive           | What is the longest you would drive to a weekly class, one way?                                                  | Minutes                                                                                                                                                        |
| q15_main_barrier        | What is the main thing that keeps you from signing up for swim lessons, or more of them?                         | 1 price, 2 times do not fit, 3 too far, 4 nervous about water, 5 other activities, 6 do not see the need, 7 something else, 98                                 |
| q16_A to q16_E          | Concept cards, below. Shown only to those who qualify. How likely would you be to sign up in the next 12 months? | 5 definitely would, 4 probably would, 3 might or might not, 2 probably would not, 1 definitely would not                                                       |

##### Concept cards, as shown on screen

- A (child 6 to 35 months). "A gentle 30-minute class for you and your baby or toddler. Warm water, songs, small group, the same teacher every week. \$112 a month."

- B (child 6 to 11, q8 = 1 or 2). "Is your child the only one at the pool party who can't swim? A small class for school-age beginners, with kids their own age. 30 minutes a week. \$129 a month."

- C (adults sample, q10 = 1 or 2). "It is never too late to learn. Friendly small-group lessons for adult beginners, three to a teacher. 30 minutes a week. \$149 a month."

- D (child 5 to 12, q7 = 4). "Swim class for homeschool families. Small groups, skills progress reports for your records, siblings swim at the same time. 30 minutes a week. \$112 a month."

- E (child 3 to 12, q9 = 1). "One-to-one lessons with a teacher trained to work with children with disabilities. 30 minutes a week, at your child's pace. \$189 a month."

## survey\_nov2025\_respondents.csv

[Open the file](inputs/survey_nov2025_respondents.csv) · CSV table, 209 KB

| resp\_id | frame | wt | zip | q1\_age | q2\_gender | q3\_ethnicity | q4\_hhinc | q5\_kids\_u13 | q6\_child\_months | q7\_schooling | q8\_child\_swim | q9\_dx | q10\_self\_swim | q11\_lessons\_now | q12\_adult\_home\_weekdays |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 500101 | 2 | 1.3446 | 75078 | 35 | 1 | 1 | 7 |   |   |   |   |   | 4 |   |   |
| 500102 | 1 | 1.0512 | 75042 | 34 | 2 | 1 | 1 | 1 | 133 | 2 | 3 | 2 |   | 3 | 3 |
| 500103 | 2 | 0.5107 | 75035 | 48 | 1 | 3 | 7 |   |   |   |   |   | 2 |   |   |
| 500104 | 2 | 0.4498 | 75240 | 44 | 1 | 3 | 1 |   |   |   |   |   | 1 |   |   |
| 500105 | 1 | 0.6624 | 75023 | 46 | 1 | 1 | 5 | 2 | 152 | 2 | 3 | 2 |   | 3 | 1 |
| 500106 | 2 | 0.3691 | 75032 | 23 | 2 | 1 | 6 |   |   |   |   |   | 1 |   |   |
| 500107 | 3 | 1.0 | 76001 | 34 | 2 | 2 | 6 | 3 | 25 | 1 |   |   |   | 1 | 1 |
| 500108 | 1 | 1.0979 | 75052 | 46 | 1 | 1 | 6 | 1 | 48 | 1 | 1 | 2 |   | 3 | 3 |
| 500109 | 2 | 0.9905 | 75002 | 24 | 1 | 3 | 3 |   |   |   |   |   | 3 |   |   |
| 500110 | 2 | 1.4355 | 75234 | 50 | 1 | 5 | 5 |   |   |   |   |   | 4 |   |   |
| 500111 | 1 | 0.7091 | 75013 | 45 | 2 | 1 | 5 | 1 | 78 | 2 | 2 | 2 |   | 3 | 2 |
| 500112 | 1 | 0.306 | 75033 | 40 | 2 | 3 | 3 | 5 | 135 | 4 | 3 | 2 |   | 3 | 2 |
| 500113 | 2 | 0.488 | 75042 | 51 | 1 | 4 | 2 |   |   |   |   |   | 1 |   |   |
| 500114 | 3 | 1.0 | 75072 | 41 | 1 | 3 | 7 | 2 | 102 | 2 | 1 | 2 |   | 1 | 1 |
| 500115 | 2 | 1.4586 | 75056 | 48 | 2 | 1 | 3 |   |   |   |   |   | 4 |   |   |
| 500116 | 1 | 1.1446 | 75002 | 42 | 1 | 1 | 99 | 2 | 146 | 2 | 3 | 2 |   | 3 | 3 |
| 500117 | 1 | 0.9443 | 75098 | 39 | 1 | 4 | 6 | 1 | 96 | 2 | 4 | 2 |   | 3 | 3 |
| 500118 | 1 | 1.149 | 75407 | 34 | 1 | 3 | 3 | 1 | 124 | 3 | 4 | 2 |   | 3 | 2 |
| 500119 | 1 | 0.7917 | 75248 | 35 | 2 | 1 | 4 | 2 | 143 | 2 | 3 | 2 |   | 3 | 1 |
| 500120 | 1 | 0.9577 | 75013 | 36 | 1 | 4 | 7 | 3 | 16 | 1 |   |   |   | 2 | 2 |
| 500121 | 2 | 1.4955 | 75234 | 55 | 1 | 1 | 6 |   |   |   |   |   | 3 |   |   |
| 500122 | 2 | 0.9409 | 76002 | 55 | 2 | 2 | 5 |   |   |   |   |   | 3 |   |   |
| 500123 | 1 | 0.5661 | 75044 | 43 | 2 | 1 | 6 | 1 | 114 | 2 | 4 | 2 |   | 3 | 3 |
| 500124 | 1 | 0.7084 | 75035 | 37 | 1 | 1 | 7 | 1 | 96 | 2 | 1 | 2 |   | 1 | 3 |
| 500125 | 1 | 1.0525 | 75078 | 32 | 2 | 2 | 99 | 4 | 142 | 3 | 4 | 2 |   | 3 | 1 |
| 500126 | 1 | 0.9043 | 75025 | 42 | 2 | 4 | 4 | 2 | 114 | 2 | 3 | 2 |   | 3 | 3 |
| 500127 | 1 | 0.8766 | 75062 | 39 | 2 | 5 | 2 | 2 | 134 | 2 | 3 | 2 |   | 3 | 3 |
| 500128 | 1 | 0.9695 | 75043 | 23 | 2 | 3 | 2 | 1 | 12 | 1 |   |   |   | 2 | 3 |
| 500129 | 3 | 1.0 | 75074 | 25 | 2 | 4 | 4 | 2 | 67 | 3 | 2 | 2 |   | 1 | 3 |
| 500130 | 2 | 1.9712 | 75041 | 44 | 1 | 5 | 1 |   |   |   |   |   | 4 |   |   |
| 500131 | 1 | 1.0609 | 76065 | 31 | 2 | 1 | 5 | 1 | 120 | 3 | 3 | 2 |   | 3 | 3 |
| 500132 | 1 | 1.2263 | 75036 | 37 | 2 | 3 | 3 | 1 | 50 | 1 | 2 | 2 |   | 2 | 1 |
| 500133 | 3 | 1.0 | 76017 | 28 | 2 | 2 | 4 | 3 | 50 | 1 | 1 | 2 |   | 1 | 2 |
| 500134 | 1 | 0.9947 | 75052 | 29 | 2 | 3 | 4 | 3 | 56 | 1 | 1 | 2 |   | 3 | 3 |
| 500135 | 2 | 1.3858 | 75089 | 53 | 1 | 5 | 4 |   |   |   |   |   | 4 |   |   |
| 500136 | 2 | 0.6074 | 75081 | 43 | 1 | 1 | 5 |   |   |   |   |   | 2 |   |   |
| 500137 | 1 | 0.6293 | 75074 | 30 | 2 | 2 | 4 | 2 | 78 | 2 | 4 | 2 |   | 3 | 3 |
| 500138 | 2 | 0.4507 | 75062 | 23 | 1 | 2 | 5 |   |   |   |   |   | 2 |   |   |
| 500139 | 1 | 0.7792 | 75013 | 30 | 2 | 1 | 5 | 1 | 125 | 3 | 4 | 2 |   | 2 | 2 |
| 500140 | 1 | 0.7378 | 75072 | 30 | 2 | 2 | 99 | 1 | 103 | 2 | 4 | 2 |   | 3 | 2 |
| 500141 | 2 | 0.4305 | 75025 | 20 | 2 | 1 | 7 |   |   |   |   |   | 1 |   |   |
| 500142 | 1 | 1.2635 | 75023 | 37 | 1 | 1 | 7 | 1 | 45 | 1 | 2 | 2 |   | 3 | 1 |
| 500143 | 2 | 0.4694 | 75409 | 47 | 2 | 2 | 3 |   |   |   |   |   | 2 |   |   |
| 500144 | 2 | 0.9804 | 75075 | 20 | 1 | 1 | 4 |   |   |   |   |   | 4 |   |   |
| 500145 | 1 | 0.9878 | 76063 | 37 | 2 | 1 | 3 | 1 | 32 | 1 |   |   |   | 3 | 3 |
| 500146 | 2 | 1.5664 | 75407 | 20 | 2 | 2 | 5 |   |   |   |   |   | 4 |   |   |
| 500147 | 2 | 1.0965 | 75024 | 56 | 2 | 1 | 6 |   |   |   |   |   | 4 |   |   |
| 500148 | 1 | 1.0781 | 75032 | 40 | 1 | 1 | 5 | 4 | 66 | 2 | 1 | 2 |   | 3 | 3 |
| 500149 | 2 | 2.0957 | 75023 | 37 | 2 | 3 | 4 |   |   |   |   |   | 3 |   |   |
| 500150 | 1 | 0.9542 | 76063 | 25 | 2 | 2 | 99 | 1 | 148 | 2 | 3 | 2 |   | 3 | 3 |
| 500151 | 1 | 0.5429 | 75025 | 28 | 1 | 2 | 4 | 3 | 33 | 1 |   |   |   | 3 | 3 |
| 500152 | 2 | 0.9912 | 75074 | 58 | 1 | 1 | 99 |   |   |   |   |   | 4 |   |   |
| 500153 | 2 | 1.2136 | 75040 | 48 | 2 | 4 | 5 |   |   |   |   |   | 4 |   |   |
| 500154 | 2 | 0.4305 | 75068 | 53 | 1 | 1 | 5 |   |   |   |   |   | 2 |   |   |
| 500155 | 2 | 0.9797 | 75088 | 32 | 1 | 1 | 7 |   |   |   |   |   | 4 |   |   |
| 500156 | 1 | 1.4486 | 75036 | 37 | 2 | 5 | 3 | 4 | 39 | 1 | 2 | 2 |   | 3 | 3 |
| 500157 | 1 | 1.4307 | 75072 | 34 | 2 | 2 | 4 | 5 | 57 | 1 | 4 | 98 |   | 3 | 3 |
| 500158 | 1 | 1.3047 | 75050 | 36 | 2 | 4 | 3 | 3 | 119 | 2 | 2 | 2 |   | 3 | 3 |
| 500159 | 2 | 0.3728 | 75052 | 56 | 2 | 1 | 3 |   |   |   |   |   | 2 |   |   |

… (3,157 more rows and more columns in the original file)

## waitlist\_2026-01-05.csv

[Open the file](inputs/waitlist_2026-01-05.csv) · CSV table, 66 KB

| entry\_no | date\_added | school | family\_id | child\_dob | block\_requested | front\_desk\_note |
|---|---|---|---|---|---|---|
| 30117 | 2024-05-03 | Richardson | 39049 | 2016-07-05 | Sunday | Wants sibling same time |
| 30118 | 2024-05-05 | Plano | 27918 | 2022-01-28 | After school |   |
| 30119 | 2024-05-17 | Frisco | 18923 | 2015-03-20 | After school | Texted |
| 30120 | 2024-05-17 | Frisco | 18923 | 2015-03-20 | Evening | Left voicemail |
| 30121 | 2024-05-17 | Frisco | 18923 | 2015-03-20 | Saturday |   |
| 30122 | 2024-06-19 | Plano | 94675 | 2014-07-26 | Saturday |   |
| 30123 | 2024-06-19 | Frisco | 96094 | 2014-04-16 | Saturday |   |
| 30124 | 2024-06-19 | Richardson | 94675 | 2014-07-26 | Saturday |   |
| 30125 | 2024-06-19 | Plano | 93990 | 2013-09-10 | After school | Wants sibling same time |
| 30126 | 2024-06-19 | McKinney | 97510 | 2015-07-25 | After school | Texted |
| 30127 | 2024-06-19 | Frisco | 93795 | 2017-01-13 | After school |   |
| 30128 | 2024-06-19 | Mansfield | 97528 | 2015-04-28 | Saturday | Texted |
| 30129 | 2024-06-19 | Richardson | 98404 | 2020-06-27 | After school | Wants sibling same time |
| 30130 | 2024-06-19 | Plano | 98404 | 2020-06-27 | Saturday | Left voicemail |
| 30131 | 2024-06-19 | Plano | 94996 | 2019-02-25 | After school |   |
| 30132 | 2024-06-19 | McKinney | 97510 | 2015-07-25 | Saturday | Offered Sunday - declined |
| 30133 | 2024-06-22 | McKinney | 31462 | 2023-08-29 | After school | Wants sibling same time |
| 30134 | 2024-06-24 | McKinney | 92442 | 2015-12-26 | After school | Offered Sunday - declined |
| 30135 | 2024-06-24 | Frisco | 92442 | 2015-12-26 | Saturday | Texted |
| 30136 | 2024-06-28 | Plano | 96896 | 2016-05-04 | After school |   |
| 30137 | 2024-06-29 | McKinney | 92058 | 2015-07-22 | After school | Offered Sunday - declined |
| 30138 | 2024-07-01 | Plano | 92154 | 2019-05-06 | After school |   |
| 30139 | 2024-07-01 | Plano | 92154 | 2019-05-06 | Saturday |   |
| 30140 | 2024-07-03 | Frisco | 95383 | 2019-11-21 | After school |   |
| 30141 | 2024-07-05 | Plano | 19069 | 2016-07-03 | Saturday |   |
| 30142 | 2024-07-05 | Plano | 98459 | 2014-02-18 | After school |   |
| 30143 | 2024-07-06 | Frisco | 19069 | 2016-07-03 | Saturday | Wants sibling same time |
| 30144 | 2024-07-07 | Richardson | 91518 | 2015-06-03 | Saturday |   |
| 30145 | 2024-07-07 | Plano | 92435 | 2023-08-21 | After school |   |
| 30146 | 2024-07-07 | Plano | 91518 | 2015-06-03 | After school | Offered Sunday - declined |
| 30147 | 2024-07-12 | Richardson | 96896 | 2016-05-04 | After school | Texted |
| 30148 | 2024-07-20 | Richardson | 39158 | 2022-09-01 | Weekday morning | Offered Sunday - declined |
| 30149 | 2024-07-21 | Frisco | 27980 | 2018-09-24 | Saturday | Offered Sunday - declined |
| 30150 | 2024-07-21 | Richardson | 92435 | 2023-08-21 | After school | Left voicemail |
| 30151 | 2024-07-23 | Frisco | 19066 | 2022-07-26 | After school | Wants sibling same time |
| 30152 | 2024-07-23 | Frisco | 19066 | 2022-07-26 | Saturday | Texted |
| 30153 | 2024-07-23 | Frisco | 19066 | 2022-07-26 | Sunday |   |
| 30154 | 2024-07-29 | Mansfield | 97528 | 2015-04-28 | After school | Texted |
| 30155 | 2024-08-02 | McKinney | 18993 | 2017-12-12 | Saturday | Wants sibling same time |
| 30156 | 2024-08-02 | Frisco | 18993 | 2017-12-12 | Evening | Texted |
| 30157 | 2024-08-03 | Frisco | 18993 | 2017-12-12 | After school |   |
| 30158 | 2024-08-11 | Frisco | 93246 | 2023-01-28 | After school |   |
| 30159 | 2024-08-11 | Frisco | 93246 | 2023-01-28 | Evening | Offered Sunday - declined |
| 30160 | 2024-08-23 | Frisco | 95395 | 2021-12-05 | Weekday morning |   |
| 30161 | 2024-08-23 | Mansfield | 48619 | 2019-07-11 | After school | Offered Sunday - declined |
| 30162 | 2024-08-24 | Frisco | 19210 | 2019-04-24 | After school | Left voicemail |
| 30163 | 2024-08-28 | Plano | 28199 | 2019-03-13 | Sunday | Wants sibling same time |
| 30164 | 2024-08-30 | McKinney | 19079 | 2019-04-16 | After school | Texted |
| 30165 | 2024-08-30 | Richardson | 27949 | 2024-03-28 | Saturday | Left voicemail |
| 30166 | 2024-09-04 | Plano | 92561 | 2013-04-24 | Saturday | Texted |
| 30167 | 2024-09-04 | Plano | 92561 | 2013-04-24 | After school | Texted |
| 30168 | 2024-09-06 | Plano | 28224 | 2016-08-23 | After school | Texted |
| 30169 | 2024-09-06 | Richardson | 28224 | 2016-08-23 | After school | Offered Sunday - declined |
| 30170 | 2024-09-07 | Plano | 93478 | 2022-05-28 | Saturday |   |
| 30171 | 2024-09-09 | Plano | 28025 | 2019-04-12 | Sunday |   |
| 30172 | 2024-09-09 | Plano | 28025 | 2019-04-12 | Saturday |   |
| 30173 | 2024-09-11 | Richardson | 39291 | 2020-04-02 | After school | Texted |
| 30174 | 2024-09-11 | Frisco | 18993 | 2017-12-12 | Saturday | Texted |
| 30175 | 2024-09-13 | Richardson | 95010 | 2013-12-20 | Saturday |   |

… (998 more rows in the original file)

## zip\_profile\_and\_drive\_times.xlsx

[Open the file](inputs/zip_profile_and_drive_times.xlsx) · Excel workbook, 15 KB

**Sheet: Profile 2025**

| ZIP | City | Population | Households | Median household income (\$) | Under 5 | 5 to 9 | 10 to 14 | 15 to 19 | 20 to 64 | 65 and over | Owner-occupied | Spanish spoken at home |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 75002 | Allen | 68090 | 25116 | 118520 | 3895 | 4133 | 4799 | 4512 | 43288 | 7463 | 0.8 | 0.14 |
| 75006 | Carrollton | 51164 | 18440 | 77940 | 2937 | 3311 | 3368 | 3656 | 33117 | 4775 | 0.57 | 0.2 |
| 75009 | Celina | 29919 | 10805 | 148530 | 1965 | 2467 | 2538 | 1985 | 17862 | 3102 | 0.74 | 0.07 |
| 75013 | Allen | 45137 | 16051 | 157280 | 3149 | 3636 | 3671 | 2870 | 27728 | 4083 | 0.88 | 0.06 |
| 75019 | Coppell | 42162 | 15317 | 153430 | 2384 | 2619 | 2817 | 2791 | 27226 | 4325 | 0.76 | 0.07 |
| 75023 | Plano | 45924 | 16133 | 97730 | 2632 | 2797 | 3079 | 3105 | 28907 | 5404 | 0.7 | 0.13 |
| 75024 | Plano | 41648 | 15220 | 113080 | 2443 | 2690 | 2903 | 2779 | 26078 | 4755 | 0.66 | 0.13 |
| 75025 | Plano | 51836 | 19237 | 139050 | 2832 | 3204 | 3330 | 3313 | 34540 | 4617 | 0.78 | 0.11 |
| 75032 | Rockwall | 41157 | 14589 | 121040 | 2577 | 2649 | 2796 | 2933 | 25109 | 5093 | 0.72 | 0.07 |
| 75033 | Frisco | 52352 | 18999 | 158470 | 3468 | 4100 | 4127 | 3622 | 32903 | 4132 | 0.75 | 0.07 |
| 75034 | Frisco | 60263 | 21655 | 141420 | 4030 | 5112 | 4921 | 4243 | 36206 | 5751 | 0.72 | 0.09 |
| 75035 | Frisco | 73844 | 25916 | 162520 | 4582 | 5767 | 5897 | 4990 | 43615 | 8993 | 0.88 | 0.06 |
| 75036 | Frisco | 34385 | 12073 | 151860 | 2039 | 2703 | 2742 | 2330 | 20219 | 4352 | 0.79 | 0.06 |
| 75038 | Irving | 30728 | 11254 | 71340 | 1755 | 2035 | 1964 | 1999 | 20334 | 2641 | 0.59 | 0.31 |
| 75039 | Irving | 18516 | 6884 | 93010 | 1075 | 1159 | 1155 | 1200 | 12265 | 1662 | 0.59 | 0.2 |
| 75040 | Garland | 61264 | 22689 | 70460 | 3560 | 3611 | 4134 | 3900 | 39863 | 6196 | 0.54 | 0.27 |
| 75041 | Garland | 30675 | 10884 | 57810 | 1653 | 1754 | 1982 | 1910 | 19601 | 3775 | 0.49 | 0.3 |
| 75042 | Garland | 37570 | 13517 | 58820 | 2191 | 2692 | 2397 | 2502 | 24658 | 3130 | 0.49 | 0.28 |
| 75043 | Garland | 61781 | 22671 | 65870 | 3439 | 3858 | 3852 | 4137 | 40989 | 5506 | 0.46 | 0.33 |
| 75044 | Garland | 42462 | 15017 | 88610 | 2378 | 2941 | 2846 | 2986 | 25683 | 5628 | 0.62 | 0.22 |
| 75048 | Sachse | 28843 | 10370 | 121780 | 1614 | 1720 | 2020 | 1817 | 18873 | 2799 | 0.78 | 0.17 |
| 75050 | Grand Prairie | 44455 | 16318 | 61770 | 2415 | 2610 | 2806 | 2694 | 28400 | 5530 | 0.53 | 0.31 |
| 75052 | Grand Prairie | 92539 | 33647 | 86200 | 6250 | 7108 | 7515 | 5965 | 57615 | 8086 | 0.56 | 0.29 |
| 75054 | Grand Prairie | 12748 | 4657 | 123970 | 820 | 941 | 1014 | 864 | 7459 | 1650 | 0.73 | 0.22 |
| 75056 | The Colony | 56068 | 20454 | 109310 | 3498 | 4367 | 4581 | 3802 | 33567 | 6253 | 0.67 | 0.25 |
| 75060 | Irving | 46985 | 16804 | 57020 | 2682 | 2967 | 3187 | 3126 | 30669 | 4354 | 0.49 | 0.29 |
| 75061 | Irving | 54433 | 20490 | 58830 | 3294 | 3583 | 3510 | 3969 | 34648 | 5429 | 0.46 | 0.24 |
| 75062 | Irving | 45577 | 16659 | 61180 | 2732 | 2766 | 3154 | 2962 | 28052 | 5911 | 0.64 | 0.34 |
| 75063 | Irving | 42359 | 15784 | 107750 | 2550 | 2767 | 2672 | 2806 | 27214 | 4350 | 0.65 | 0.22 |
| 75068 | Little Elm | 55023 | 19704 | 112340 | 3185 | 4372 | 4506 | 4077 | 32550 | 6333 | 0.62 | 0.11 |
| 75069 | McKinney | 38658 | 14001 | 78870 | 2469 | 2885 | 3120 | 2674 | 24335 | 3175 | 0.58 | 0.21 |
| 75070 | McKinney | 41833 | 15130 | 127730 | 2805 | 3147 | 3359 | 2750 | 24625 | 5147 | 0.75 | 0.17 |
| 75071 | McKinney | 59703 | 21259 | 123630 | 4013 | 4712 | 4923 | 4060 | 34538 | 7457 | 0.76 | 0.18 |
| 75072 | McKinney | 41101 | 14688 | 151230 | 2687 | 3277 | 3508 | 2780 | 24436 | 4413 | 0.82 | 0.06 |
| 75074 | Plano | 48831 | 17529 | 76600 | 2742 | 3062 | 3152 | 3271 | 32180 | 4424 | 0.59 | 0.3 |
| 75075 | Plano | 34001 | 12219 | 101410 | 1975 | 2065 | 2384 | 2289 | 20765 | 4523 | 0.68 | 0.17 |
| 75078 | Prosper | 41046 | 15038 | 186710 | 2837 | 3236 | 3337 | 2593 | 25246 | 3797 | 0.88 | 0.06 |
| 75080 | Richardson | 46010 | 16732 | 99210 | 2658 | 3073 | 2917 | 3045 | 29795 | 4522 | 0.65 | 0.23 |
| 75081 | Richardson | 38146 | 14035 | 88120 | 2231 | 2425 | 2414 | 2596 | 24985 | 3495 | 0.61 | 0.28 |
| 75082 | Richardson | 24748 | 9179 | 121470 | 1583 | 1647 | 1585 | 1653 | 15217 | 3063 | 0.64 | 0.16 |
| 75088 | Rowlett | 28350 | 10052 | 99330 | 1505 | 1813 | 1849 | 1877 | 18907 | 2399 | 0.65 | 0.2 |
| 75089 | Rowlett | 36778 | 12918 | 118480 | 2232 | 2271 | 2438 | 2594 | 24150 | 3093 | 0.72 | 0.23 |
| 75093 | Plano | 49063 | 17677 | 134210 | 2813 | 3259 | 3187 | 3294 | 31816 | 4694 | 0.85 | 0.15 |
| 75094 | Murphy | 23641 | 8674 | 151480 | 1453 | 1442 | 1568 | 1579 | 15915 | 1684 | 0.88 | 0.06 |
| 75098 | Wylie | 63836 | 23000 | 113330 | 3671 | 4297 | 4469 | 4167 | 40282 | 6950 | 0.73 | 0.19 |
| 75104 | Cedar Hill | 49242 | 17950 | 78980 | 3209 | 3890 | 3856 | 3222 | 28877 | 6188 | 0.44 | 0.22 |
| 75150 | Mesquite | 60708 | 22232 | 63370 | 3102 | 3803 | 4162 | 3945 | 38584 | 7112 | 0.47 | 0.36 |
| 75234 | Farmers Branch | 32701 | 11697 | 80740 | 1909 | 1961 | 2222 | 2059 | 20399 | 4151 | 0.58 | 0.29 |
| 75238 | Dallas | 33472 | 12231 | 85620 | 1908 | 2069 | 2247 | 2274 | 20561 | 4413 | 0.56 | 0.24 |
| 75240 | Dallas | 26135 | 9667 | 57580 | 1408 | 1675 | 1527 | 1837 | 17719 | 1969 | 0.53 | 0.32 |
| 75243 | Dallas | 58290 | 20949 | 52060 | 3187 | 3640 | 3992 | 3924 | 36751 | 6796 | 0.52 | 0.3 |
| 75248 | Dallas | 36448 | 13465 | 107170 | 2094 | 2504 | 2303 | 2509 | 24102 | 2936 | 0.69 | 0.17 |
| 75252 | Dallas | 26846 | 9809 | 76450 | 1493 | 1629 | 1841 | 1811 | 17512 | 2560 | 0.58 | 0.26 |
| 75287 | Dallas | 48993 | 17878 | 67900 | 3020 | 3328 | 3497 | 3414 | 31852 | 3882 | 0.53 | 0.26 |
| 75407 | Princeton | 31177 | 10946 | 87730 | 2038 | 2402 | 2584 | 2145 | 19132 | 2876 | 0.7 | 0.23 |
| 75409 | Anna | 26654 | 9483 | 100960 | 1764 | 2121 | 2210 | 1805 | 16918 | 1836 | 0.63 | 0.08 |
| 75454 | Melissa | 21511 | 7460 | 126730 | 1344 | 1697 | 1791 | 1386 | 12904 | 2389 | 0.72 | 0.13 |
| 76001 | Arlington | 32734 | 11875 | 102320 | 2028 | 2431 | 2595 | 2367 | 19781 | 3532 | 0.71 | 0.25 |
| 76002 | Arlington | 34452 | 12158 | 97440 | 2191 | 2784 | 2699 | 2185 | 20868 | 3725 | 0.71 | 0.22 |

… (6 more rows in the original file)

**Sheet: Drive minutes**

| ZIP | City | Frisco | Plano | McKinney | Richardson | Garland | Irving | Mansfield |
|---|---|---|---|---|---|---|---|---|
| 75002 | Allen | 29 | 21 | 22 | 27 | 27 | 57 | 106 |
| 75006 | Carrollton | 35 | 26 | 47 | 23 | 40 | 17 | 70 |
| 75009 | Celina | 29 | 48 | 30 | 57 | 67 | 73 | 127 |
| 75013 | Allen | 19 | 17 | 15 | 24 | 32 | 51 | 102 |
| 75019 | Coppell | 41 | 37 | 55 | 37 | 53 | 14 | 64 |
| 75023 | Plano | 18 | 7 | 23 | 14 | 29 | 43 | 92 |
| 75024 | Plano | 15 | 13 | 25 | 20 | 37 | 38 | 89 |
| 75025 | Plano | 16 | 12 | 19 | 20 | 32 | 45 | 96 |
| 75032 | Rockwall | 69 | 52 | 62 | 46 | 28 | 72 | 103 |
| 75033 | Frisco | 12 | 30 | 24 | 37 | 53 | 48 | 103 |
| 75034 | Frisco | 12 | 23 | 25 | 31 | 47 | 40 | 94 |
| 75035 | Frisco | 6 | 22 | 13 | 30 | 42 | 50 | 102 |
| 75036 | Frisco | 17 | 30 | 32 | 36 | 53 | 40 | 94 |
| 75038 | Irving | 54 | 45 | 66 | 41 | 54 | 9 | 50 |
| 75039 | Irving | 49 | 39 | 61 | 33 | 48 | 7 | 55 |
| 75040 | Garland | 47 | 27 | 45 | 22 | 4 | 48 | 88 |
| 75041 | Garland | 50 | 32 | 52 | 24 | 13 | 45 | 81 |
| 75042 | Garland | 45 | 25 | 47 | 18 | 10 | 43 | 82 |
| 75043 | Garland | 58 | 41 | 56 | 32 | 18 | 55 | 86 |
| 75044 | Garland | 39 | 22 | 40 | 17 | 9 | 46 | 88 |
| 75048 | Sachse | 44 | 27 | 41 | 23 | 8 | 54 | 95 |
| 75050 | Grand Prairie | 70 | 59 | 81 | 52 | 62 | 25 | 36 |
| 75052 | Grand Prairie | 85 | 74 | 97 | 68 | 73 | 43 | 20 |
| 75054 | Grand Prairie | 97 | 83 | 108 | 77 | 83 | 55 | 14 |
| 75056 | The Colony | 19 | 22 | 32 | 28 | 48 | 34 | 87 |
| 75060 | Irving | 63 | 50 | 72 | 43 | 54 | 20 | 41 |
| 75061 | Irving | 58 | 46 | 69 | 40 | 52 | 16 | 46 |
| 75062 | Irving | 55 | 47 | 66 | 40 | 52 | 12 | 49 |
| 75063 | Irving | 47 | 39 | 58 | 36 | 50 | 7 | 58 |
| 75068 | Little Elm | 22 | 37 | 35 | 44 | 61 | 46 | 99 |
| 75069 | McKinney | 29 | 32 | 17 | 38 | 38 | 67 | 120 |
| 75070 | McKinney | 17 | 23 | 6 | 32 | 39 | 58 | 110 |
| 75071 | McKinney | 28 | 38 | 15 | 45 | 51 | 70 | 123 |
| 75072 | McKinney | 16 | 27 | 5 | 35 | 44 | 58 | 111 |
| 75074 | Plano | 28 | 12 | 27 | 13 | 21 | 44 | 93 |
| 75075 | Plano | 25 | 7 | 30 | 8 | 24 | 37 | 89 |
| 75078 | Prosper | 20 | 36 | 17 | 46 | 58 | 62 | 116 |
| 75080 | Richardson | 33 | 14 | 37 | 6 | 21 | 35 | 80 |
| 75081 | Richardson | 37 | 18 | 40 | 10 | 16 | 37 | 81 |
| 75082 | Richardson | 34 | 16 | 35 | 12 | 13 | 45 | 91 |
| 75088 | Rowlett | 56 | 37 | 53 | 32 | 14 | 58 | 92 |
| 75089 | Rowlett | 51 | 36 | 48 | 33 | 13 | 60 | 98 |
| 75093 | Plano | 21 | 10 | 32 | 15 | 32 | 32 | 83 |
| 75094 | Murphy | 36 | 20 | 34 | 21 | 15 | 54 | 98 |
| 75098 | Wylie | 45 | 33 | 39 | 33 | 18 | 63 | 105 |
| 75104 | Cedar Hill | 94 | 80 | 103 | 73 | 76 | 53 | 24 |
| 75150 | Mesquite | 63 | 42 | 65 | 35 | 24 | 49 | 77 |
| 75234 | Farmers Branch | 39 | 28 | 50 | 24 | 38 | 14 | 65 |
| 75238 | Dallas | 46 | 30 | 52 | 22 | 19 | 38 | 74 |
| 75240 | Dallas | 38 | 20 | 44 | 14 | 26 | 27 | 72 |
| 75243 | Dallas | 42 | 24 | 46 | 14 | 19 | 33 | 75 |
| 75248 | Dallas | 31 | 16 | 39 | 10 | 28 | 27 | 75 |
| 75252 | Dallas | 30 | 13 | 36 | 9 | 28 | 30 | 80 |
| 75287 | Dallas | 27 | 15 | 38 | 16 | 34 | 27 | 78 |
| 75407 | Princeton | 44 | 43 | 32 | 48 | 45 | 81 | 129 |
| 75409 | Anna | 48 | 58 | 36 | 67 | 68 | 92 | 146 |
| 75454 | Melissa | 41 | 48 | 26 | 55 | 57 | 81 | 135 |
| 76001 | Arlington | 97 | 87 | 109 | 82 | 89 | 52 | 10 |
| 76002 | Arlington | 96 | 83 | 105 | 76 | 85 | 50 | 10 |

… (6 more rows in the original file)

**Sheet: About**

- Blackland Data Services - Custom ZIP extract for Pecan Branch Swim Schools
- Order BDS-25-3381, delivered 10/14/2025
- 2025 estimates. Age counts are persons. Five-year bands only; single years of age are not available at ZIP level.
- Drive minutes: population-weighted centre of ZIP to school front door, weekday 4:30 p.m. conditions, rounded to the minute.
- Coverage: 65 ZIPs chosen by client.
