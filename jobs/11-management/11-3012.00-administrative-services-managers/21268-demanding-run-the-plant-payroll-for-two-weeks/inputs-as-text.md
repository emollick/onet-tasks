# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## InlandCrest\_import\_layout\_v7.pdf

[Open the file](inputs/InlandCrest_import_layout_v7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Inland Crest Payroll Services | Earnings Import Layout v7
Page 1
Earnings Import Layout, version 7
Inland Crest Payroll Services, Client Operations. Effective for check dates on or after January 1, 2026.
1. File
Plain text, comma-separated, no quotes, no column heading row. Name the file CCCCC-NN_B_YYYYMMDD.csv:
client and company code, batch type, check date. Your client number is 40718 and Plant Hourly is company code 01.
Batch types: R regular, M manual or off-cycle check. One batch type and one check date per file. Manual batches
received by 2:00 p.m. on a business day are funded and released to the client for printing the same day.
2. Records
Record
Fields, in order
H (first line)
H, client-company, batch type, period begin, period end, check date, date created
D (one or more)
D, employee number, workweek end, earnings code, hours, rate, amount
T (last line)
T, number of D records, total hours, total amount
Dates are YYYYMMDD. Hours and amounts have two decimals, rates four. No dollar signs, thousands separators or
negative numbers. Zero values are sent as 0.00.
Workweek end is the Saturday that identifies the workweek. Send one D record per employee, workweek and
earnings code. If the same combination appears twice, the file is rejected. Sort by employee number, then workweek
end.
Rate is for the wage statement: the hourly rate that produces the amount. Send 0.0000 for codes that aren’t paid by
the hour. We load the amount. We do not multiply hours by rate.
Trailer totals cover every D record except QOT. A file whose trailer doesn’t match is rejected.
3. Earnings codes
Code
Use
Hours filled in
In gross and
trailer
REG
Regular hours at straight time
Yes
Yes
NDF
Night / shift differential
No
Yes
OT1
Overtime hours at time and one-half
Yes
Yes
OT2
Double-time hours
Yes
Yes
FPB
Production bonus
No
Yes
WKB
Weekend bonus
No
Yes
MPM
Meal period premium. Hours = number of premiums
Yes
Yes
RSM
Rest period premium. Hours = number of premiums
Yes
Yes
RTP
Reporting time pay. Hours = hours paid, not worked
Yes
Yes
SPL
Split shift premium
No
Yes
SCK
Paid sick leave
Yes
Yes
VAC
Vacation
Yes
Yes
HOL
Holiday, not worked
Yes
Yes
BRV
Bereavement
Yes
Yes
JUR
Jury duty
Yes
Yes
WTP
Waiting time penalty, Labor Code 203. Not wages for withholding
No
Yes

--- page 2 of 2 ---
Inland Crest Payroll Services | Earnings Import Layout v7
Page 2
Code
Use
Hours filled in
In gross and
trailer
QOT
MEMO. Qualified overtime compensation, IRC §225(c), accumulated for W-2 box
12 code TT. Client calculates. One line per employee per workweek. Leave out if
zero
No
No
4. Example
H,39102-01,R,20260301,20260314,20260320,20260316
D,2204,20260307,REG,40.00,21.0000,840.00
D,2204,20260307,HOL,8.00,21.0000,168.00
D,2204,20260314,REG,38.50,21.0000,808.50
T,3,86.50,1816.50
5. What we do after import
Withholding, SDI, garnishments, benefit deductions and direct deposit. Earnings are the client’s responsibility. After
release, changes need a void or an off-cycle batch.
```

## PP24\_register.xlsx

[Open the file](inputs/PP24_register.xlsx) · Excel workbook, 22 KB

**Sheet: PP24**

| INLAND CREST PAYROLL SERVICES   Client 40718-01   Earnings register   Period 11/15/2026–11/28/2026   Check date 12/04/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Emp No | Dept | Workweek end | Base rate | REG hrs | REG \$ | NDF \$ | OT1 hrs | OT1 \$ | OT2 hrs | OT2 \$ | FPB \$ | WKB \$ | MPM count | MPM \$ | SCK hrs |
| 1012 | 210 | 2026-11-21 | 17.95 | 25 | 448.75 | 0 | 0 | 0 | 0 | 0 | 24.25 | 0 | 0 | 0 | 0 |
| 1012 | 210 | 2026-11-28 | 17.95 | 19.93 | 357.74 | 0 | 0 | 0 | 0 | 0 | 17.54 | 0 | 0 | 0 | 0 |
| 1016 | 110 | 2026-11-21 | 20.55 | 40 | 822 | 0 | 0.33 | 10.17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1016 | 110 | 2026-11-28 | 20.55 | 31.88 | 655.13 | 0 | 0.51 | 15.72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1018 | 220 | 2026-11-21 | 17.85 | 40 | 714 | 0 | 0.1 | 2.68 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1018 | 220 | 2026-11-28 | 17.85 | 32 | 571.2 | 0 | 0.29 | 7.76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1020 | 210 | 2026-11-21 | 20.4 | 40 | 816 | 0 | 0.45 | 13.77 | 0 | 0 | 39.24 | 0 | 0 | 0 | 0 |
| 1020 | 210 | 2026-11-28 | 20.4 | 31.93 | 651.37 | 0 | 11.7 | 358.02 | 0 | 0 | 38.39 | 75 | 0 | 0 | 0 |
| 1029 | 210 | 2026-11-21 | 17.7 | 40 | 708 | 0 | 3.74 | 99.3 | 0 | 0 | 42.43 | 0 | 0 | 0 | 0 |
| 1029 | 210 | 2026-11-28 | 17.7 | 31.88 | 564.28 | 0 | 0.11 | 2.92 | 0 | 0 | 28.15 | 0 | 0 | 0 | 0 |
| 1037 | 120 | 2026-11-21 | 20.25 | 39.88 | 807.57 | 65.28 | 3.64 | 110.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1037 | 120 | 2026-11-28 | 20.25 | 32 | 648 | 56.82 | 5.88 | 178.61 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1043 | 120 | 2026-11-21 | 20.1 | 40 | 804 | 67.19 | 4.79 | 144.42 | 0 | 0 | 0 | 0 | 1 | 20.1 | 0 |
| 1043 | 120 | 2026-11-28 | 20.1 | 32 | 643.2 | 53.42 | 3.61 | 108.84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1048 | 220 | 2026-11-21 | 20.15 | 40 | 806 | 0 | 0.43 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1048 | 220 | 2026-11-28 | 20.15 | 32 | 644.8 | 0 | 0.29 | 8.77 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1057 | 210 | 2026-11-21 | 17.6 | 40 | 704 | 0 | 3.67 | 96.89 | 0 | 0 | 42.36 | 0 | 1 | 17.6 | 0 |
| 1057 | 210 | 2026-11-28 | 17.6 | 31.93 | 561.97 | 0 | 1.39 | 36.7 | 0 | 0 | 29.32 | 0 | 0 | 0 | 0 |
| 1061 | 120 | 2026-11-21 | 21.35 | 40 | 854 | 62.57 | 1.71 | 54.76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1061 | 120 | 2026-11-28 | 21.35 | 31.97 | 682.56 | 48.36 | 0.27 | 8.65 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1070 | 310 | 2026-11-21 | 23.5 | 40 | 940 | 0 | 0.12 | 4.23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1070 | 310 | 2026-11-28 | 23.5 | 32 | 752 | 0 | 0.3 | 10.58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1075 | 210 | 2026-11-21 | 19.15 | 39.97 | 765.43 | 0 | 2 | 57.45 | 0 | 0 | 40.71 | 0 | 0 | 0 | 0 |
| 1075 | 210 | 2026-11-28 | 19.15 | 31.93 | 611.46 | 0 | 1.89 | 54.29 | 0 | 0 | 29.76 | 0 | 0 | 0 | 0 |
| 1082 | 110 | 2026-11-21 | 19.05 | 40 | 762 | 0 | 2.89 | 82.58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1082 | 110 | 2026-11-28 | 19.05 | 32 | 609.6 | 0 | 0.17 | 4.86 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1090 | 410 | 2026-11-21 | 36.5 | 40 | 1460 | 0 | 0.21 | 11.5 | 0 | 0 | 0 | 0 | 1 | 36.5 | 0 |
| 1090 | 410 | 2026-11-28 | 36.5 | 30 | 1095 | 0 | 1.78 | 97.46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1099 | 210 | 2026-11-21 | 18.2 | 40 | 728 | 0 | 0.13 | 3.55 | 0 | 0 | 38.93 | 0 | 0 | 0 | 0 |
| 1099 | 210 | 2026-11-28 | 18.2 | 32 | 582.4 | 0 | 0.13 | 3.55 | 0 | 0 | 28.27 | 0 | 0 | 0 | 0 |
| 1106 | 120 | 2026-11-21 | 20.4 | 39.88 | 813.55 | 59.93 | 0.07 | 2.14 | 0 | 0 | 0 | 0 | 1 | 20.4 | 0 |
| 1106 | 120 | 2026-11-28 | 20.4 | 32 | 652.8 | 48.36 | 0.24 | 7.34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1108 | 210 | 2026-11-21 | 18.35 | 40 | 734 | 0 | 0.34 | 9.36 | 0 | 0 | 39.13 | 0 | 0 | 0 | 0 |
| 1108 | 210 | 2026-11-28 | 18.35 | 32 | 587.2 | 0 | 0.21 | 5.78 | 0 | 0 | 28.34 | 0 | 0 | 0 | 0 |
| 1114 | 120 | 2026-11-21 | 21.85 | 40 | 874 | 60.21 | 0.14 | 4.59 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1114 | 120 | 2026-11-28 | 21.85 | 32 | 699.2 | 53.46 | 3.64 | 119.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1119 | 210 | 2026-11-21 | 18.9 | 40 | 756 | 0 | 0.09 | 2.55 | 0 | 0 | 38.89 | 0 | 1 | 18.9 | 0 |
| 1119 | 210 | 2026-11-28 | 18.9 | 32 | 604.8 | 0 | 3.64 | 103.19 | 0 | 0 | 31.36 | 0 | 0 | 0 | 0 |
| 1126 | 310 | 2026-11-21 | 21.5 | 40 | 860 | 0 | 0.2 | 6.45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1126 | 310 | 2026-11-28 | 21.5 | 32 | 688 | 0 | 0.98 | 31.61 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1134 | 220 | 2026-11-21 | 19.1 | 40 | 764 | 0 | 0.19 | 5.44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1134 | 220 | 2026-11-28 | 19.1 | 31.93 | 609.86 | 0 | 0.09 | 2.58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1143 | 210 | 2026-11-21 | 20.15 | 40 | 806 | 0 | 1.56 | 47.15 | 0 | 0 | 40.31 | 0 | 0 | 0 | 0 |
| 1143 | 210 | 2026-11-28 | 20.15 | 32 | 644.8 | 0 | 6.52 | 197.07 | 0 | 0 | 33.9 | 0 | 0 | 0 | 0 |
| 1152 | 210 | 2026-11-21 | 18.8 | 39.93 | 750.68 | 0 | 3.61 | 101.8 | 0 | 0 | 42.23 | 0 | 0 | 0 | 0 |
| 1152 | 210 | 2026-11-28 | 18.8 | 31.93 | 600.28 | 0 | 5.88 | 165.82 | 0 | 0 | 33.27 | 0 | 0 | 0 | 0 |
| 1161 | 120 | 2026-11-21 | 19.6 | 40 | 784 | 60.36 | 0.24 | 7.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1161 | 120 | 2026-11-28 | 19.6 | 31.97 | 626.61 | 48.38 | 0.28 | 8.23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1164 | 220 | 2026-11-21 | 17.8 | 31.88 | 567.46 | 0 | 1.09 | 29.1 | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| 1164 | 220 | 2026-11-28 | 17.8 | 32 | 569.6 | 0 | 2.08 | 55.54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1168 | 110 | 2026-11-21 | 21.4 | 39.88 | 853.43 | 0 | 0.38 | 12.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1168 | 110 | 2026-11-28 | 21.4 | 32 | 684.8 | 0 | 0.46 | 14.77 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1175 | 210 | 2026-11-21 | 18.1 | 40 | 724 | 0 | 0.38 | 10.32 | 0 | 0 | 39.17 | 0 | 0 | 0 | 0 |
| 1175 | 210 | 2026-11-28 | 18.1 | 31.88 | 577.03 | 0 | 0.32 | 8.69 | 0 | 0 | 28.34 | 0 | 1 | 18.1 | 0 |
| 1184 | 220 | 2026-11-21 | 18.9 | 40 | 756 | 0 | 0.83 | 23.53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1184 | 220 | 2026-11-28 | 18.9 | 32 | 604.8 | 0 | 0.07 | 1.98 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1186 | 210 | 2026-11-21 | 19.15 | 40 | 766 | 0 | 0.13 | 3.73 | 0 | 0 | 38.93 | 0 | 0 | 0 | 0 |
| 1186 | 210 | 2026-11-28 | 19.15 | 32 | 612.8 | 0 | 0.2 | 5.75 | 0 | 0 | 28.34 | 0 | 0 | 0 | 0 |

… (121 more rows and more columns in the original file)

## finishing\_pounds\_PP25.xlsx

[Open the file](inputs/finishing_pounds_PP25.xlsx) · Excel workbook, 6 KB

**Sheet: Finishing lbs**

| Finishing – pounds by line, PP25 |   |   |   |   |
|---|---|---|---|---|
| Date | Line | Clean lbs weighed | Rewash lbs (included in weighed) | Note |
| 2026-11-30 | Ironer 1 | 8655 | 115 |   |
| 2026-11-30 | Ironer 2 | 7825 | 165 |   |
| 2026-11-30 | Ironer 3 | 7330 | 150 |   |
| 2026-11-30 | Small piece | 4915 | 100 |   |
| 2026-12-01 | Ironer 1 | 11320 | 355 |   |
| 2026-12-01 | Ironer 2 | 11820 | 330 |   |
| 2026-12-01 | Ironer 3 | 9680 | 210 |   |
| 2026-12-01 | Small piece | 6745 | 180 |   |
| 2026-12-02 | Ironer 1 | 12120 | 230 |   |
| 2026-12-02 | Ironer 2 | 11755 | 325 |   |
| 2026-12-02 | Ironer 3 | 9470 | 280 |   |
| 2026-12-02 | Small piece | 7045 | 125 |   |
| 2026-12-03 | Ironer 1 | 11610 | 330 |   |
| 2026-12-03 | Ironer 2 | 10685 | 230 | jam 10:15–11:40, belt |
| 2026-12-03 | Ironer 3 | 10345 | 180 |   |
| 2026-12-03 | Small piece | 6905 | 220 |   |
| 2026-12-04 | Ironer 1 | 12435 | 365 |   |
| 2026-12-04 | Ironer 2 | 11295 | 365 |   |
| 2026-12-04 | Ironer 3 | 9515 | 300 |   |
| 2026-12-04 | Small piece | 6825 | 180 |   |
| 2026-12-05 | Ironer 1 | 4340 | 80 |   |
| 2026-12-05 | Ironer 2 | 4135 | 105 |   |
| 2026-12-05 | Ironer 3 | 3735 | 100 |   |
| 2026-12-05 | Small piece | 2465 | 50 |   |
| 2026-12-06 | Ironer 1 | 870 | 15 |   |
| 2026-12-06 | Small piece | 495 | 15 |   |
| 2026-12-07 | Ironer 1 | 9045 | 145 |   |
| 2026-12-07 | Ironer 2 | 8260 | 130 |   |
| 2026-12-07 | Ironer 3 | 7175 | 190 |   |
| 2026-12-07 | Small piece | 5115 | 160 |   |
| 2026-12-08 | Ironer 1 | 3915 | 120 | lost power 8:10 |
| 2026-12-08 | Ironer 2 | 3755 | 80 |   |
| 2026-12-08 | Ironer 3 | 3165 | 45 |   |
| 2026-12-08 | Small piece | 2355 | 30 |   |
| 2026-12-09 | Ironer 1 | 11630 | 310 |   |
| 2026-12-09 | Ironer 2 | 11585 | 180 |   |
| 2026-12-09 | Ironer 3 | 0 | 0 | down all day, waiting on junction box |
| 2026-12-09 | Small piece | 6855 | 115 |   |
| 2026-12-10 | Ironer 1 | 12255 | 345 | banquet lot, heavy stain |
| 2026-12-10 | Ironer 2 | 11205 | 265 |   |
| 2026-12-10 | Ironer 3 | 9940 | 255 |   |
| 2026-12-10 | Small piece | 7120 | 205 |   |
| 2026-12-11 | Ironer 1 | 11470 | 145 |   |
| 2026-12-11 | Ironer 2 | 10715 | 200 |   |
| 2026-12-11 | Ironer 3 | 9895 | 330 |   |
| 2026-12-11 | Small piece | 6830 | 135 |   |
| 2026-12-12 | Ironer 1 | 4315 | 140 |   |
| 2026-12-12 | Ironer 2 | 4095 | 75 |   |
| 2026-12-12 | Ironer 3 | 3635 | 125 |   |
| 2026-12-12 | Small piece | 2570 | 55 |   |

## kenneth\_handover.txt

[Open the file](inputs/kenneth_handover.txt) · text, 2 KB

```
PAYROLL HANDOVER - PP25 (11/29 - 12/12/2026)
Kenneth Alvarado, Fri 12/11

Emeka - I'm out from tonight until Jan 4. Everything for PP25 is in this folder. Here's how I normally run it.

WHAT'S IN THIS BATCH
Plant hourly only: Day Wash, Night Wash, Finishing, Pack-Out, Will Call & Shuttle, Maintenance. 89 people. Salaried, office and the route drivers are a separate batch (company code 02) and I already loaded those. Names are off everything because these files get emailed around. Use employee numbers.

PUNCHES
The export is set to run by itself Monday at 7:30 am. It pulls everything from 12:00 am on Sun 11/29, so the top of the file has the tail end of the Saturday 11/28 night shift. That shift was paid in PP24. It also picks up whatever has been punched since the period closed.
  Type:  IN, OUT, MO = out to meal, MI = in from meal, XF = transfer to the dept shown, no break in time
  Dept:  the dept they're working in at that punch, not always their home unit
  Attest: what they press when the clock asks about their meal at punch-out
     1 = I got my full meal on time
     2 = I was free to take it on time and chose to go late, go short or skip
     3 = work kept me from taking it on time / in full
     blank = walked off without answering
Double badge reads happen. Use the first IN.
Missing punches are on the correction log, as far as slips had come in by Friday afternoon. I haven't gone back through Thursday or Friday for anything nobody wrote up.

HOW I WORK IT OUT
1. Build shifts from the punches, then hours by day and by week.
2. Overtime, meal premiums and sick pay: hours times base rate (x 1.5 or x 2 for OT/DT), in my own sheet.
3. Night differential on night hours. Finishing pool from Liam's pounds. Weekend pick-ups from the schedule.
4. QOT memo line = one third of the OT1 dollars.
5. Key it into the Inland Crest layout. They load the amounts exactly as sent. They don't recalculate anything except taxes, garnishments and deductions.

The PP24 register is in here so you can see what a finished one looks like. $ by person by workweek.

DATES
Inland Crest cutoff for the Friday 12/18 check date is Tuesday 12/15, noon.

Ken
```

## maintenance\_log\_Nov30-Dec11.pdf

[Open the file](inputs/maintenance_log_Nov30-Dec11.pdf) · PDF, 5 KB

```
Maintenance shift log | 11/30–12/11/2026
Page 1
Maintenance shift log
Plant, Riverside. November 30 to December 11, 2026. Kept by D. Dubois. Times are when the entry was made or the
thing happened, 24-hour.
Date
Time
Equipment
Entry
By
11/30
06:10
Boiler 1
Blowdown, water test OK. Low-water cutoff tested.
DD
11/30
09:45
Ironer 2
Replaced 2 pads, rolls 3 and 4. Vacuum motor noisy, watch.
shop
11/30
14:20
Tunnel washer
PM: door seal module 6, grease transfer drum.
shop
12/1
07:05
Compressor B
Oil change, 4,112 hrs.
shop
12/1
11:30
Dock 3
Leveler lip stuck. Freed, needs spring. Ordered, PO 26-1189.
DD
12/2
06:40
Soil conveyor
Belt tracking off since nights. Adjusted, soil side backed up about 5 hrs
of work.
shop
12/2
13:15
Dryer 5
Igniter replaced.
shop
12/3
10:15
Ironer 2
Feed belt jam. Cut belt, spliced. Back up 11:40.
shop
12/3
15:00
Water softener
Salt delivery, 6 pallets.
DD
12/4
04:48
Building
Total loss of power. Street lights on Sycamore Canyon Blvd also out.
Night crew finishing by hand under battery lights.
nights,
phone to DD
12/4
05:02
Building
Called RPU. Known outage, ticket 26-120417. Truck hit a pole at the
corner, about 300 customers out. Estimated back at noon. Told Homer.
DD
12/4
05:52
Building
Power back much earlier than quoted. Phase check OK, restarted
compressors, boiler 1 relit. Day Wash already gone home. Finishing
started on time at 6.
DD
12/4
13:00
Ironer 1
Steam trap replaced, roll 2.
shop
12/7
06:15
Boiler 1
Blowdown, water test OK.
DD
12/7
10:30
Ironer 3
Condensate dripping from the overhead line near the feeder end. Put a
drain pan under it. Needs a pipefitter. Told production we want it down
to fix, they asked to wait until after the Christmas rush.
DD
12/7
15:10
Dryer 2
Lint screen motor, replaced.
shop
12/8
08:10
Building
Lost everything except emergency lights. Boiler 1 tripped, reset
interlocks.
DD
12/8
08:14
Building
Called RPU. No outage on their board. Sending a troubleman anyway.
DD
12/8
08:33
Service entrance
RPU here. All three phases good at the meter, 480 V. Offices next door
have power. He says it is on our side and left 08:50. RPU ref
26-120866.
DD
12/8
08:55
Switchgear MSB-1
Main breaker open on ground-fault trip. Will not reset.
DD
12/8
10:20
Ironer 3
Meggered feeders one at a time. Ironer 3 feeder to ground. Junction
box full of water from the condensate line, conductors cooked.
DD, 1374
12/8
13:40
Switchgear MSB-1
Ironer 3 isolated and tagged. Main closed and holding. Plant back on
except ironer 3. Finishing and Pack-Out already sent home.
DD
12/8
20:05
Ironer 3 / MSB-1
New feeder pulled, breaker tested. Temporary cover on junction box.
Leaving ironer 3 off until box is replaced.
1090, 1374
12/9
07:00
Ironer 3
Down, waiting on junction box.
shop
12/9
12:30
Condensate line
Pipefitter repaired the overhead leak. Inv. to follow.
DD
12/10
09:20
Boiler 1
Gas pressure low alarm, cleared on its own. Watching.
DD
12/10
14:00
Ironer 3
Temporary box on, running at half speed.
shop
12/11
07:30
Ironer 3
Permanent junction box set, sealed, tested. Full speed at 14:10.
1417
12/11
15:45
Tunnel washer
Weekend PM list posted.
DD
```

## night\_wash\_4x10\_vote.pdf

[Open the file](inputs/night_wash_4x10_vote.pdf) · PDF, 3 KB

```
Sycamore Canyon Linen Supply, Inc. | HR
Page 1
Sycamore Canyon Linen Supply, Inc.
MEMO
To: Joan Huang, Homer Wilson, Carlos Sandoval, Kenneth Alvarado
From: Ronald Hicks, HR
Date: November 18, 2026
Re: Night Wash goes to four tens on November 29
The vote passed. Starting Sunday, November 29, Night Wash (unit 120) moves from five 8-hour nights to four
10-hour nights, 8:00 p.m. to 6:30 a.m. with a 30-minute meal. The unit splits into two crews, Sunday to Wednesday
and Wednesday to Saturday.
How we got here
Date
Step
Oct 22
Written proposal handed to all 17 people in the unit, English and Spanish, with the effect on pay, hours and benefits
Oct 27
Meeting with both shifts of the unit, 9:30 p.m., break room. Questions and answers attached to the file copy
Nov 17
Secret ballot, 7:30 p.m. to 10:30 p.m., break room, on paid time. Counted by me and one crew member that night
Nov 20
Results to be mailed to the state (Office of Policy, Research and Legislation)
Nov 29
First night on the new schedule
Count
On the unit roster
17
Ballots returned
14
Yes
11
No
3
Spoiled
0
Did not vote
3 (two on vacation, one left early)
11 of 14 is 79%, so we cleared two-thirds with room to spare. Same process as Maintenance in March 2023, which
went 8 to 1 with everybody voting.
Second-meal waivers are being collected the week of November 23. I’ll add the dates to the roster. Anyone who
doesn’t want to sign doesn’t have to.
Payroll: from November 29, daily overtime for Night Wash starts after 10 hours instead of 8.
HR-14 will be updated in January.
R. Hicks
```

## pay\_practices\_HR-14.docx

[Open the file](inputs/pay_practices_HR-14.docx) · Word document, 38 KB

#### Hourly Pay Practices – Plant

Sycamore Canyon Linen Supply, Inc., Riverside, CA  
HR-14, rev. 7/6/2026 (R. Hicks). Replaces rev. 1/5/2026. Applies to hourly employees in units 110, 120, 210, 220, 310 and 410. Route sales, office and salaried staff are covered in HR-15.

##### 1. Pay period, workweek and workday

Pay periods are two workweeks. Checks are dated the Friday after the period closes.

- Units 110, 210, 220, 310 and 410: the workday is midnight to midnight. The workweek is Sunday through Saturday.

- Unit 120 (Night Wash): the workday begins at 6:00 p.m. and runs to 6:00 p.m. the next day. The workweek begins at 6:00 p.m. Sunday. A night workweek is identified by the same Saturday date as everyone else’s.

- Employees keep their home unit’s workday and workweek when they cover a shift in another unit.

##### 2. Recording time

Every employee clocks in and out at a terminal. The company stopped rounding in 2024. Time is paid to the minute from the actual punches, and converted to hours to two decimals on the weekly total.

Overtime must be approved in advance by the unit supervisor. Working off the clock is not allowed. Either one may lead to discipline.

A missing punch is fixed with a correction slip initialed by the employee and the supervisor. Payroll keys the correction and keeps the slip.

##### 3. Base rates and transfers

Base rates are on the roster. An employee who transfers to another department is paid the higher of their own base rate and the job rate for that department, for the time worked there.

##### 4. Night differential

\$1.50 per hour on all hours of any shift worked in Night Wash, from clock-in to clock-out. This includes day employees who cover a night shift.

##### 5. Overtime

The plant is covered by IWC Wage Order 6-2001. Overtime and double time are paid as the Labor Code and the Wage Order require.

Standard schedule: five 8-hour days (units 110, 120, 210, 220, 310).

Maintenance (410) works an alternative workweek of four 10-hour days, adopted by secret ballot on March 14, 2023. All of Maintenance is on it, in two crews (Mon–Thu and Tue–Fri).

##### 6. Meal periods

Employees get a 30-minute unpaid, off-duty meal period that starts before the end of the fifth hour of work, and a second one on long shifts as the law requires. Employees may sign a waiver where the law allows one. Signed dates are on the roster. A waiver covers shifts worked on or after the date it was signed.

The clock asks each employee about the meal period at punch-out. One premium at most is paid per workday for meal periods, under code MPM.

##### 7. Reporting time and split shifts

Paid as Wage Order 6 requires, under codes RTP and SPL. The scheduled shift on the roster is the shift used.

##### 8. Sick leave and vacation

Sick leave is paid at the rate Labor Code 246 requires, using the workweek in which the leave is taken. Vacation is paid at base rate. Unused vacation is paid out at separation. Neither counts as hours worked.

##### 9. Finishing production pool

Each workweek the company sets aside \$0.018 for every net clean pound over 128,000 finished that week. Net pounds are pounds weighed less rewash. The pool is shared among everyone who worked in department 210 that week, in proportion to their hours worked in 210. All hours worked in 210 count, including overtime. Paid under code FPB in the same pay period.

##### 10. Separations

Supervisors tell HR and Payroll the same day. Final pay is figured by Payroll.

#### Addendum A – Holiday weekend pick-up bonus

Posted 11/20/2026. Runs Saturday, November 28, 2026 through Sunday, January 3, 2027.

- \$75 flat for each Saturday or Sunday shift you pick up that is not on your regular schedule.

- You must work at least 7½ hours of the shift to get it.

- Units 110, 120, 210 and 220 only.

- A night shift counts by the day it starts.

- Paid with the pay period the shift falls in, code WKB. Your hours for the shift are paid on top of it as usual.

Questions: Ronald Hicks, HR.

## punch\_corrections\_PP25.xlsx

[Open the file](inputs/punch_corrections_PP25.xlsx) · Excel workbook, 6 KB

**Sheet: PP25**

| Log # | Entered | Emp No | Shift date | Punch missing | Correct time | Employee initials | Supervisor | Comment |
|---|---|---|---|---|---|---|---|---|
| C-612 | 2026-12-02 | 1018 | 2026-12-01 | Meal out | 11:38 | yes | H. Wilson | forgot to punch out for lunch |
| C-613 | 2026-12-02 | 1082 | 2026-12-01 | Out | 13:30 | yes | H. Wilson | badge didn't read |
| C-614 | 2026-12-02 | 1406 | 2026-12-01 | In | 06:00 | yes | L. McCoy | forgot |
| C-615 | 2026-12-03 | 1463 | 2026-12-02 | Out | 16:30 | yes | D. Dubois |   |
| C-616 | 2026-12-04 | 1020 | 2026-12-03 | Meal in | 10:58 | yes | L. McCoy | came back from lunch, T3 frozen |
| C-617 | 2026-12-04 | 1383 | 2026-12-03 | In | 20:00 | yes | C. Sandoval | in at 8 sharp per Carlos |
| C-618 | 2026-12-04 | 1409 | 2026-12-03 | Meal out + Meal in | 10:30–11:00 |   | L. McCoy | no lunch punch, put in the standard one. EE wrote "ironer 2 jammed, no lunch" on the slip |
| C-619 | 2026-12-09 | 1337 | 2026-12-08 | In | 09:00 | yes | A. Sanders | T6 offline till about 9:20 |
| C-620 | 2026-12-10 | 1202 | 2026-12-09 | Out | 06:30 | yes | C. Sandoval |   |
| C-621 | 2026-12-10 | 1275 | 2026-12-09 | Out | 15:30 | yes | H. Wilson | left badge in car |
| C-622 | 2026-12-11 | 1310 | 2026-12-11 | Meal in | 10:48 | yes | L. McCoy |   |
| C-623 | 2026-12-11 | 1456 | 2026-12-10 | Out | 14:45 | yes | L. McCoy | stayed 15 to finish cart, ok per Liam |

## punch\_export\_PP25.csv

[Open the file](inputs/punch_export_PP25.csv) · CSV table, 145 KB

| Seq | EmpNo | Date | Time | Type | Dept | Terminal | Attest | Src |
|---|---|---|---|---|---|---|---|---|
| 884213 | 1215 | 11/29/2026 | 02:07 | MO | 120 | T1 |   | CLK |
| 884214 | 1260 | 11/29/2026 | 02:11 | MO | 120 | T1 |   | CLK |
| 884215 | 1114 | 11/29/2026 | 02:12 | MO | 120 | T1 |   | CLK |
| 884216 | 1202 | 11/29/2026 | 02:15 | MO | 120 | T1 |   | CLK |
| 884217 | 1043 | 11/29/2026 | 02:19 | MO | 120 | T1 |   | CLK |
| 884218 | 1215 | 11/29/2026 | 02:37 | MI | 120 | T1 |   | CLK |
| 884219 | 1260 | 11/29/2026 | 02:41 | MI | 120 | T1 |   | CLK |
| 884220 | 1114 | 11/29/2026 | 02:42 | MI | 120 | T1 |   | CLK |
| 884221 | 1202 | 11/29/2026 | 02:45 | MI | 120 | T1 |   | CLK |
| 884222 | 1043 | 11/29/2026 | 02:49 | MI | 120 | T1 |   | CLK |
| 884223 | 1114 | 11/29/2026 | 06:27 | OUT | 120 | T1 | 1 | CLK |
| 884224 | 1215 | 11/29/2026 | 06:27 | OUT | 120 | T1 | 1 | CLK |
| 884225 | 1043 | 11/29/2026 | 06:28 | OUT | 120 | T1 | 1 | CLK |
| 884226 | 1202 | 11/29/2026 | 06:31 | OUT | 120 | T1 | 1 | CLK |
| 884227 | 1260 | 11/29/2026 | 06:31 | OUT | 120 | T1 | 1 | CLK |
| 884228 | 1161 | 11/29/2026 | 19:56 | IN | 120 | T1 |   | CLK |
| 884229 | 1440 | 11/29/2026 | 19:56 | IN | 120 | T1 |   | CLK |
| 884230 | 1468 | 11/29/2026 | 19:57 | IN | 120 | T1 |   | CLK |
| 884231 | 1106 | 11/29/2026 | 19:59 | IN | 120 | T1 |   | CLK |
| 884232 | 1278 | 11/29/2026 | 19:59 | IN | 120 | T1 |   | CLK |
| 884233 | 1348 | 11/29/2026 | 19:59 | IN | 120 | T1 |   | CLK |
| 884234 | 1476 | 11/29/2026 | 19:59 | IN | 120 | T1 |   | CLK |
| 884235 | 1448 | 11/29/2026 | 20:01 | IN | 120 | T1 |   | CLK |
| 884236 | 1061 | 11/29/2026 | 20:02 | IN | 120 | T1 |   | CLK |
| 884237 | 1161 | 11/30/2026 | 00:12 | MO | 120 | T1 |   | CLK |
| 884238 | 1440 | 11/30/2026 | 00:16 | MO | 120 | T1 |   | CLK |
| 884239 | 1476 | 11/30/2026 | 00:22 | MO | 120 | T1 |   | CLK |
| 884240 | 1106 | 11/30/2026 | 00:26 | MO | 120 | T1 |   | CLK |
| 884241 | 1448 | 11/30/2026 | 00:27 | MO | 120 | T1 |   | CLK |
| 884242 | 1348 | 11/30/2026 | 00:29 | MO | 120 | T1 |   | CLK |
| 884243 | 1061 | 11/30/2026 | 00:32 | MO | 120 | T1 |   | CLK |
| 884244 | 1468 | 11/30/2026 | 00:40 | MO | 120 | T1 |   | CLK |
| 884245 | 1278 | 11/30/2026 | 00:41 | MO | 120 | T1 |   | CLK |
| 884246 | 1161 | 11/30/2026 | 00:43 | MI | 120 | T1 |   | CLK |
| 884247 | 1440 | 11/30/2026 | 00:48 | MI | 120 | T1 |   | CLK |
| 884248 | 1476 | 11/30/2026 | 00:53 | MI | 120 | T1 |   | CLK |
| 884249 | 1106 | 11/30/2026 | 00:57 | MI | 120 | T1 |   | CLK |
| 884250 | 1348 | 11/30/2026 | 00:59 | MI | 120 | T1 |   | CLK |
| 884251 | 1448 | 11/30/2026 | 00:59 | MI | 120 | T1 |   | CLK |
| 884252 | 1061 | 11/30/2026 | 01:03 | MI | 120 | T1 |   | CLK |
| 884253 | 1468 | 11/30/2026 | 01:11 | MI | 120 | T1 |   | CLK |
| 884254 | 1278 | 11/30/2026 | 01:12 | MI | 120 | T1 |   | CLK |
| 884255 | 1395 | 11/30/2026 | 04:56 | IN | 110 | T1 |   | CLK |
| 884256 | 1499 | 11/30/2026 | 04:56 | IN | 110 | T1 |   | CLK |
| 884257 | 1226 | 11/30/2026 | 04:57 | IN | 110 | T1 |   | CLK |
| 884258 | 1168 | 11/30/2026 | 04:58 | IN | 110 | T1 |   | CLK |
| 884259 | 1198 | 11/30/2026 | 04:58 | IN | 110 | T1 |   | CLK |
| 884260 | 1317 | 11/30/2026 | 04:58 | IN | 110 | T1 |   | CLK |
| 884261 | 1016 | 11/30/2026 | 04:59 | IN | 110 | T1 |   | CLK |
| 884262 | 1212 | 11/30/2026 | 04:59 | IN | 110 | T1 |   | CLK |
| 884263 | 1328 | 11/30/2026 | 04:59 | IN | 110 | T1 |   | CLK |
| 884264 | 1342 | 11/30/2026 | 04:59 | IN | 110 | T1 |   | CLK |
| 884265 | 1389 | 11/30/2026 | 04:59 | IN | 110 | T1 |   | CLK |
| 884266 | 1126 | 11/30/2026 | 05:00 | IN | 310 | T6 |   | CLK |
| 884267 | 1297 | 11/30/2026 | 05:00 | IN | 310 | T6 |   | CLK |
| 884268 | 1082 | 11/30/2026 | 05:01 | IN | 110 | T1 |   | CLK |
| 884269 | 1219 | 11/30/2026 | 05:01 | IN | 110 | T1 |   | CLK |
| 884270 | 1454 | 11/30/2026 | 05:01 | IN | 310 | T6 |   | CLK |
| 884271 | 1508 | 11/30/2026 | 05:01 | IN | 310 | T6 |   | CLK |

… (3,197 more rows in the original file)

## roster\_PP25.xlsx

[Open the file](inputs/roster_PP25.xlsx) · Excel workbook, 15 KB

**Sheet: Roster**

| Emp No | Unit | Unit name | Job | Hire date | Status | Base rate | Rate eff. | Prior rate | Work days | Start | End | Sched hrs/day | 1st-meal waiver signed | 2nd-meal waiver signed | Vacation bal (hrs) 12/12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1012 | 210 | Finishing | Folder/Stacker (PT) | 2009-10-09 | Active | 17.95 | 2026-01-04 |   | Mon–Fri | 06:00 | 11:00 | 5 | 2025-01-12 |   | 85.92 |
| 1016 | 110 | Day Wash | Soil Sorter | 2009-12-25 | Active | 20.55 | 2026-01-04 |   | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-14 |   | 42.93 |
| 1018 | 220 | Pack-Out | Pack-Out Lead | 2010-04-23 | Active | 17.85 | 2026-01-04 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-12 |   | 91.69 |
| 1020 | 210 | Finishing | Small Piece Operator | 2010-09-08 | Active | 20.4 | 2026-01-04 |   | Tue–Sat | 06:00 | 14:30 | 8 | 2025-01-06 |   | 26.66 |
| 1029 | 210 | Finishing | Small Piece Operator | 2010-12-22 | Active | 17.7 | 2026-07-05 |   | Tue–Sat | 06:00 | 14:30 | 8 | 2025-01-09 |   | 54.18 |
| 1037 | 120 | Night Wash | Tunnel Washer Operator | 2011-05-06 | Active | 20.25 | 2026-01-04 |   | Wed–Sat | 20:00 | 06:30 | 10 | 2025-01-08 | 2026-11-27 | 36.99 |
| 1043 | 120 | Night Wash | Extractor/Dryer Operator | 2012-02-10 | Active | 20.1 | 2026-01-04 |   | Wed–Sat | 20:00 | 06:30 | 10 | 2025-01-11 | 2026-11-27 | 54.02 |
| 1048 | 220 | Pack-Out | Order Packer | 2012-06-22 | Active | 20.15 | 2026-01-04 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-06 |   | 47.91 |
| 1057 | 210 | Finishing | Small Piece Operator | 2012-06-29 | Active | 17.6 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-13 |   | 27.67 |
| 1061 | 120 | Night Wash | Tunnel Washer Operator | 2012-07-04 | Active | 21.35 | 2026-07-05 |   | Sun–Wed | 20:00 | 06:30 | 10 | 2025-01-13 | 2026-11-24 | 77.44 |
| 1070 | 310 | Will Call &amp; Shuttle | Shuttle Driver | 2012-08-13 | Active | 23.5 | 2026-01-04 |   | Mon–Fri | 09:00 | 17:30 | 8 | 2025-01-06 |   | 15.96 |
| 1075 | 210 | Finishing | Ironer Feeder | 2012-10-18 | Active | 19.15 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-06 |   | 73.19 |
| 1082 | 110 | Day Wash | Soil Sort Lead | 2012-10-24 | Active | 19.05 | 2026-01-04 |   | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-08 |   | 92.87 |
| 1090 | 410 | Maintenance | Maintenance Mechanic | 2012-10-29 | Active | 36.5 | 2026-01-04 |   | Mon–Thu | 06:00 | 16:30 | 10 | 2025-01-11 | 2023-04-05 | 16.91 |
| 1099 | 210 | Finishing | Ironer Feeder | 2013-01-14 | Active | 18.2 | 2026-07-05 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-09 |   | 94.02 |
| 1106 | 120 | Night Wash | Tunnel Washer Operator | 2013-01-31 | Active | 20.4 | 2026-01-04 |   | Sun–Wed | 20:00 | 06:30 | 10 | 2025-01-14 | 2026-11-23 | 23.98 |
| 1108 | 210 | Finishing | Ironer Feeder | 2013-10-08 | Active | 18.35 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-07 |   | 87.49 |
| 1114 | 120 | Night Wash | Night Wash Utility | 2013-11-11 | Active | 21.85 | 2026-01-04 |   | Wed–Sat | 20:00 | 06:30 | 10 | 2025-01-14 | 2026-11-24 | 45.64 |
| 1119 | 210 | Finishing | Folder/Stacker | 2014-03-21 | Active | 18.9 | 2026-01-04 |   | Tue–Sat | 06:00 | 14:30 | 8 | 2025-01-10 |   | 84.72 |
| 1126 | 310 | Will Call &amp; Shuttle | Will Call Attendant | 2014-08-15 | Active | 21.5 | 2026-01-04 |   | Mon–Fri | 05:00–09:00 | 14:30–18:30 | 8 | 2025-01-14 |   | 13.94 |
| 1134 | 220 | Pack-Out | Order Packer | 2014-09-26 | Active | 19.1 | 2026-07-05 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-14 |   | 54.84 |
| 1143 | 210 | Finishing | Ironer Feeder | 2014-11-14 | Active | 20.15 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-11 |   | 46.35 |
| 1152 | 210 | Finishing | Folder/Stacker | 2014-12-24 | Active | 18.8 | 2026-07-05 |   | Tue–Sat | 06:00 | 14:30 | 8 | 2025-01-09 |   | 68.29 |
| 1161 | 120 | Night Wash | Tunnel Washer Operator | 2015-03-06 | Active | 19.6 | 2026-01-04 |   | Sun–Wed | 20:00 | 06:30 | 10 | 2025-01-14 |   | 92.06 |
| 1164 | 220 | Pack-Out | Order Packer | 2015-09-29 | Active | 17.8 | 2026-07-05 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-07 |   | 10.26 |
| 1168 | 110 | Day Wash | Soil Sorter | 2016-02-24 | Active | 21.4 | 2026-01-04 |   | Mon–Fri | 05:00 | 13:30 | 8 |   |   | 60.98 |
| 1175 | 210 | Finishing | Ironer Feeder | 2016-06-28 | Active | 19 | 2026-12-06 | 18.1 | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-11 |   | 10.88 |
| 1184 | 220 | Pack-Out | Order Packer | 2016-08-19 | Active | 18.9 | 2026-01-04 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-09 |   | 94.59 |
| 1186 | 210 | Finishing | Ironer Feeder | 2016-08-30 | Active | 19.15 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-09 |   | 4.74 |
| 1192 | 410 | Maintenance | Stationary Engineer | 2016-09-30 | Active | 32.3 | 2026-01-04 |   | Mon–Thu | 06:00 | 16:30 | 10 | 2025-01-07 | 2023-04-05 | 35.14 |
| 1194 | 220 | Pack-Out | Order Packer | 2016-10-13 | Active | 17.75 | 2026-01-04 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-14 |   | 73.12 |
| 1198 | 110 | Day Wash | Washer Operator | 2016-11-30 | Active | 19.4 | 2026-07-05 |   | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-10 |   | 70.9 |
| 1202 | 120 | Night Wash | Night Wash Utility | 2017-02-06 | Active | 22.55 | 2026-01-04 |   | Wed–Sat | 20:00 | 06:30 | 10 | 2025-01-13 | 2026-11-27 | 33 |
| 1206 | 220 | Pack-Out | Cart Builder | 2017-06-28 | Active | 17.8 | 2026-01-04 |   | Mon–Fri | 07:00 | 15:30 | 8 |   |   | 88.2 |
| 1212 | 110 | Day Wash | Washer Operator | 2017-09-29 | Active | 19.75 | 2026-12-06 | 18.75 | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-11 |   | 41.19 |
| 1215 | 120 | Night Wash | Extractor/Dryer Operator | 2017-10-13 | Active | 22 | 2026-07-05 |   | Wed–Sat | 20:00 | 06:30 | 10 | 2025-01-09 | 2026-11-24 | 39.44 |
| 1219 | 110 | Day Wash | Soil Sorter | 2017-10-24 | Active | 19.15 | 2026-01-04 |   | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-13 |   | 16.99 |
| 1221 | 220 | Pack-Out | Cart Builder | 2018-01-17 | Active | 18.8 | 2026-07-05 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-09 |   | 25.69 |
| 1224 | 220 | Pack-Out | Cart Builder | 2018-04-27 | Active | 18.3 | 2026-01-04 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-08 |   | 34.52 |
| 1226 | 110 | Day Wash | Washer Operator | 2018-05-17 | Active | 18.25 | 2026-01-04 |   | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-10 |   | 20.14 |
| 1235 | 210 | Finishing | Ironer Feeder | 2018-07-26 | Active | 19.7 | 2026-07-05 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-08 |   | 73.39 |
| 1242 | 310 | Will Call &amp; Shuttle | Counter Clerk | 2018-10-16 | Active | 19.9 | 2026-01-04 |   | Mon–Fri | 09:00 | 17:30 | 8 | 2025-01-08 |   | 82.9 |
| 1251 | 210 | Finishing | Folder/Stacker | 2018-10-22 | Active | 20.45 | 2026-07-05 |   | Tue–Sat | 06:00 | 14:30 | 8 | 2025-01-13 |   | 78.25 |
| 1260 | 120 | Night Wash | Extractor/Dryer Operator | 2018-11-22 | Active | 22.4 | 2026-01-04 |   | Wed–Sat | 20:00 | 06:30 | 10 | 2025-01-09 | 2026-11-25 | 75.71 |
| 1264 | 210 | Finishing | Ironer Feeder | 2018-12-25 | Active | 18.9 | 2026-07-05 |   | Tue–Sat | 06:00 | 14:30 | 8 | 2025-01-13 |   | 25.42 |
| 1267 | 410 | Maintenance | Maintenance Mechanic | 2019-01-08 | Active | 31 | 2026-07-05 |   | Tue–Fri | 06:00 | 16:30 | 10 | 2025-01-07 | 2023-04-07 | 66.19 |
| 1275 | 220 | Pack-Out | Order Packer | 2019-01-14 | Active | 18.75 | 2026-01-04 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-08 |   | 39.68 |
| 1278 | 120 | Night Wash | Tunnel Washer Operator | 2019-01-25 | Active | 21.15 | 2026-01-04 |   | Sun–Wed | 20:00 | 06:30 | 10 | 2025-01-08 |   | 18.89 |
| 1286 | 210 | Finishing | Ironer Feeder | 2019-02-19 | Active | 18.95 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-06 |   | 69.06 |
| 1289 | 120 | Night Wash | Extractor/Dryer Operator | 2019-06-27 | Active | 21.15 | 2026-01-04 |   | Wed–Sat | 20:00 | 06:30 | 10 | 2025-01-07 | 2026-11-24 | 12.3 |
| 1292 | 220 | Pack-Out | Pack-Out Lead | 2019-08-27 | Active | 20.25 | 2026-07-05 |   | Mon–Fri | 07:00 | 15:30 | 8 | 2025-01-15 |   | 68.91 |
| 1297 | 310 | Will Call &amp; Shuttle | Will Call Attendant | 2019-12-20 | Active | 17.85 | 2026-01-04 |   | Mon–Fri | 05:00–09:00 | 14:30–18:30 | 8 | 2025-01-11 |   | 30.35 |
| 1301 | 210 | Finishing | Small Piece Operator | 2020-01-17 | Active | 19.8 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-07 |   | 55.09 |
| 1310 | 210 | Finishing | Ironer Feeder | 2020-03-27 | Active | 19.1 | 2026-01-04 |   | Tue–Sat | 06:00 | 14:30 | 8 |   |   | 53.92 |
| 1317 | 110 | Day Wash | Washer Operator | 2020-05-11 | Active | 18.6 | 2026-01-04 |   | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-15 |   | 31.5 |
| 1323 | 210 | Finishing | Folder/Stacker | 2020-05-15 | Active | 18.25 | 2026-01-04 |   | Mon–Fri | 06:00 | 14:30 | 8 | 2025-01-07 |   | 38.68 |
| 1326 | 210 | Finishing | Folder/Stacker | 2020-07-24 | Active | 17.95 | 2026-01-04 |   | Tue–Sat | 06:00 | 14:30 | 8 | 2025-01-08 |   | 70.29 |
| 1328 | 110 | Day Wash | Soil Sorter | 2020-09-18 | Active | 18.75 | 2026-01-04 |   | Mon–Fri | 05:00 | 13:30 | 8 | 2025-01-12 |   | 62.66 |
| 1337 | 310 | Will Call &amp; Shuttle | Shuttle Driver | 2021-01-18 | Active | 24.25 | 2026-01-04 |   | Mon–Fri | 09:00 | 17:30 | 8 | 2025-01-08 |   | 5.06 |

… (30 more rows and more columns in the original file)

**Sheet: Job rates**

| Dept | Job | Job rate | Note |
|---|---|---|---|
| 110 | Day Wash – soil sort / washers | 17.75 |   |
| 120 | Night Wash – tunnel / extract | 19.25 | plus night differential |
| 210 | Finishing – ironers / folding | 17.6 |   |
| 220 | Pack-Out | 17.75 |   |
| 310 | Shuttle driver (cargo van) | 23.5 | Anyone who transfers into 310 mid-shift is driving the shuttle |
| 410 | Maintenance | n/a | no transfers in |

**Sheet: Time off**

| Emp No | Date | Type | Hours | Status | Approved by | Note |
|---|---|---|---|---|---|---|
| 1221 | 2026-11-30 | Vacation | 8 | Approved | H. Wilson |   |
| 1075 | 2026-12-02 | Sick | 8 | Approved | L. McCoy | called 5:15 |
| 1219 | 2026-12-03 | Unpaid | 8 | Approved | H. Wilson | court date |
| 1328 | 2026-12-07 | Sick | 8 | Approved | H. Wilson | child sick |
| 1184 | 2026-12-07 | Unpaid | 8 | Approved | H. Wilson |   |
| 1448 | 2026-12-09 | Sick | 10 | Approved | C. Sandoval | Wed night shift |
| 1192 | 2026-12-09 | Vacation | 10 | Approved | D. Dubois |   |
| 1224 | 2026-12-09 | Vacation | 8 | Withdrawn | H. Wilson | came in after all |
| 1485 | 2026-12-10 | Vacation | 8 | Approved | L. McCoy |   |
| 1485 | 2026-12-11 | Vacation | 8 | Approved | L. McCoy |   |
| 1164 | 2026-12-11 | Sick | 4 | Approved | H. Wilson | dentist, left about 11 |
| 1152 | 2026-12-12 | Unpaid | 8 | Approved | L. McCoy |   |
| 1480 | 2026-12-18 | Vacation | 10 | Approved | D. Dubois | next period |

## supervisor\_replies.eml

[Open the file](inputs/supervisor_replies.eml) · email, 4 KB

```
From: Joan Huang <jhuang@sycamorecanyonlinen.com>
To: Emeka Little <elittle@sycamorecanyonlinen.com>
Date: Mon, 14 Dec 2026 07:22:08 -0800
Subject: Fwd: Re: PP25 - anything payroll should know?

Replies to Ken's note, all of them I think.

J

---------- Forwarded message ----------
From: Donald Dubois <ddubois@sycamorecanyonlinen.com>
Date: Fri, Dec 11, 2026 at 5:48 PM
Subject: Re: PP25 - anything payroll should know?
To: Kenneth Alvarado <kalvarado@sycamorecanyonlinen.com>
Cc: Joan Huang <jhuang@sycamorecanyonlinen.com>

Ken,

1090 and 1374 worked through on Tuesday the 8th until we had the last of it buttoned up, a bit after 8 that night. 1090 broke for dinner around 3:20. 1374 never got a second one, he was in the panel.
1417 came in today, his day off, to set the new junction box. My log's in the folder if you need times.

Don

---------- Forwarded message ----------
From: Austin Sanders <asanders@sycamorecanyonlinen.com>
Date: Fri, Dec 11, 2026 at 6:15 PM
Subject: Re: PP25 - anything payroll should know?
To: Kenneth Alvarado <kalvarado@sycamorecanyonlinen.com>
Cc: Joan Huang <jhuang@sycamorecanyonlinen.com>

Hey Ken, don't forget split shift for my four counter people (1454, 1297, 1508, 1126). Extra hour at minimum wage for every day they ran both halves. 1454 skipped the afternoon on the 4th, and 1297 only did the afternoon on the 10th.

1070 picked up Saturday 12/12 for me on the shuttle. Does he get the weekend bonus?

Austin

---------- Forwarded message ----------
From: Liam McCoy <lmccoy@sycamorecanyonlinen.com>
Date: Sat, Dec 12, 2026 at 3:02 PM
Subject: Re: PP25 - anything payroll should know?
To: Kenneth Alvarado <kalvarado@sycamorecanyonlinen.com>
Cc: Joan Huang <jhuang@sycamorecanyonlinen.com>

Pounds sheet is done through Friday, I'll add Saturday in the morning.

Tuesday the 8th I kept three back (1406, 1029, 1251) to strip the ironers, everybody else went home with the rest.

1364 has been hanging around after he clocks out to finish his carts. Tue 12/1 and Thu 12/3, about 40 minutes each time. I saw him and told him to wrap it up. He didn't have approval for OT and I've said a hundred times no approval no OT, so I did NOT put it on the correction log. Just so you know if he asks.

1424 came for the Saturday pick-up today and was gone by 10.

Liam

---------- Forwarded message ----------
From: Homer Wilson <hwilson@sycamorecanyonlinen.com>
Date: Sun, Dec 13, 2026 at 8:20 AM
Subject: Re: PP25 - anything payroll should know?
To: Kenneth Alvarado <kalvarado@sycamorecanyonlinen.com>
Cc: Joan Huang <jhuang@sycamorecanyonlinen.com>

Ken / Joan

Two power outages this period. Friday the 4th Day Wash got here at 5 and I sent them home about 5:40. Tuesday the 8th Finishing and Pack-Out went home about 8:40. Day Wash stayed that day and sorted by hand. Power was out both times and that's on the utility, not us, so no show-up pay either day. Just the minutes they were here.

I let 1317 go Wednesday the 9th at the end of his shift. Forklift again. Told him his last check comes Friday the 18th with everybody else's, with his vacation in it. HR has the paperwork.

Pick-up shifts look right on the clock.

Homer

---------- Forwarded message ----------
From: Carlos Sandoval <csandoval@sycamorecanyonlinen.com>
Date: Sun, Dec 13, 2026 at 11:37 PM
Subject: Re: PP25 - anything payroll should know?
To: Kenneth Alvarado <kalvarado@sycamorecanyonlinen.com>
Cc: Joan Huang <jhuang@sycamorecanyonlinen.com>

Ken

First two weeks of four-tens went good, crew likes the three days off.

1106 came in at 3 in the afternoon on Wed the 2nd to help get the soil side caught up, then stayed on into his regular shift and left at 2. 1476 took an extra night Thursday the 3rd. 1440 picked up Saturday the 5th.

Lunches - you can't leave the tunnel with a batch in it so when one's running the guys go when it drops, sometimes that's 5 1/2 hours in. I have them press 2 on the clock when that happens so it doesn't come up as an exception on your end. 1215 pressed 3 on Thursday, I talked to him.

1434 from Pack-Out covered for us Thursday night the 3rd, he did fine.

Carlos
```
