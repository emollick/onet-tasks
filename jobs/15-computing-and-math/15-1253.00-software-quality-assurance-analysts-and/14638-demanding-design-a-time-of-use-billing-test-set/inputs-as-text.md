# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BillRig\_Load\_Template\_r7.xlsx

[Open the file](inputs/BillRig_Load_Template_r7.xlsx) · Excel workbook, 14 KB

**Sheet: Read me**

- BillRig load template, revision 7
- Fill in Slots, Loads, Events and Expected. One row per slot on Slots and Expected.
- Rules and limits are in the BillRig Operator's Guide, revision 7.
- Do not rename these sheets or move columns. Extra sheets are ignored by the loader.
- The Example sheet shows one slot from CR-4302 (RS flat-rate bill, Bexley EPA, night of November 12, 2025, prices in effect before this booking). It is ignored by the loader.

**Sheet: Slots**

| Slot | Purpose | Requirements | From | To | Base load kWh per interval | From read | To read |
|---|---|---|---|---|---|---|---|

**Sheet: Loads**

| Slot | First interval end UTC | Last interval end UTC | kWh each, or MISSING | Note |
|---|---|---|---|---|

… (20 more rows in the original file)

**Sheet: Events**

| Night | Event ID | Start UTC | End UTC | Notice UTC | Note |
|---|---|---|---|---|---|

**Sheet: Expected**

| Slot | Status | P1 On-Peak kWh | P1 On-Peak \$ | P1 Off-Peak kWh | P1 Off-Peak \$ | P1 Peak Event kWh | P1 Peak Event \$ | P2 On-Peak kWh | P2 On-Peak \$ | P2 Off-Peak kWh | P2 Off-Peak \$ | P2 Peak Event kWh | P2 Peak Event \$ | FCA \$ | Customer Charge \$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Example**

| Slots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Slot | Purpose | Requirements | From | To | Base load kWh per interval | From read | To read |   |   |   |   |   |   |   |   |
| N1-04 | Flat-rate bill with one reading changed from the base load | FR-03 | 2025-10-01 | 2025-10-31 | 0.4 | 21877 | 23032 |   |   |   |   |   |   |   |   |
| Loads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot | First interval end UTC | Last interval end UTC | kWh each, or MISSING | Note |   |   |   |   |   |   |   |   |   |   |   |
| N1-04 | 2025-10-14T18:15Z | 2025-10-14T18:15Z | 3.4 | One interval at 3.400 in place of 0.400 |   |   |   |   |   |   |   |   |   |   |   |
| Expected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Status | P1 On-Peak kWh | P1 On-Peak \$ | P1 Off-Peak kWh | P1 Off-Peak \$ | P1 Peak Event kWh | P1 Peak Event \$ | P2 On-Peak kWh | P2 On-Peak \$ | P2 Off-Peak kWh | P2 Off-Peak \$ | P2 Peak Event kWh | P2 Peak Event \$ | FCA \$ | Customer Charge \$ |
| N1-04 | POSTED | 0 | 0 | 1155 | 100.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22.52 | 19 |
| Bexley RS prices: \$0.0871 per kWh, FCA \$0.0195 per kWh, Customer Charge \$19.00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## BillRig\_Operators\_Guide\_r7.pdf

[Open the file](inputs/BillRig_Operators_Guide_r7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Black Prairie Utility Services    BillRig Operator's Guide, revision 7
Page 1
Test Environments. Last revised October 14, 2025, C. Berry
BillRig Operator's Guide
BillRig runs the MeterLine billing engine against made-up accounts. You give it accounts, interval
loads, Peak Events and the bill you expect. It loads them, bills them once overnight, and reports each
field that differs from what you expected.
1. Slots
One slot is one account billed once for one billing period. A slot cannot be billed twice or carry a second
period. The number of slots you have is set by your booking. Slots are numbered N1-01, N1-02 and so
on for the first night and N2-01, N2-02 and so on for the second.
The rig is wiped between nights. Nothing from the first night is visible on the second, and the count of
Peak Events for the year starts again at zero.
2. Load workbook
Use BillRig_Load_Template_r7.xlsx. The loader reads sheets by name and columns by position, so do
not rename sheets, or insert or move columns. Columns to the right of the last one shown are ignored
and may be used for notes. Extra sheets are ignored.
Sheet
One row for each
Rules
Slots
Slot
From and To as YYYY-MM-DD. Base load is the kWh given to every
15-minute interval from midnight at the start of From to midnight at the
start of To; zero is allowed. From read and To read are whole numbers,
0 to 99999.
Loads
Interval, or run of
intervals, that differs
from the base load
First and last interval-end stamps in UTC, YYYY-MM-DDTHH:MMZ, as
in the head-end file. For one interval, repeat the stamp. kWh applies to
each interval in the run. Type MISSING to withhold the readings.
Where rows overlap, the lower row wins.
Events
Peak Event on a night
Start, end and notice in UTC. Start and end as
YYYY-MM-DDTHH:MMZ, notice as YYYY-MM-DDTHH:MM:SSZ. List
in order of start.
Expected
Slot
Status and every bill line. See section 4.
3. Limits
Item
Limit
From date
2026-03-01 or later
To date
2026-12-31 or earlier
Billing period
1 to 45 days
Interval value
0.000 to 12.000 kWh, three decimals
Load rows per slot
40
Load stamps
From one day before the From date to one day after the To date. Rows
outside the billing period are passed to the engine like any others.
Peak Event rows per night
15
A workbook that breaks a limit is rejected whole. The loader runs after hours and nobody is here to fix
it.

--- page 2 of 2 ---
Black Prairie Utility Services    BillRig Operator's Guide, revision 7
Page 2
Test Environments. Last revised October 14, 2025, C. Berry
Peak Events are not tied to a slot. Every RT-1 account loaded that night sees every event on that
night's list.
Prices and FCA factors are loaded from the member utility's tables before the booking and cannot be
changed by the user.
4. Expected results and comparison
The rig compares the engine's bill with the Expected sheet field by field. kWh are compared to three
decimals and dollars to the cent. There is no tolerance.
A blank cell on the Expected sheet is not compared and is reported as passed. Where you expect
nothing on a line, type 0.
Status is POSTED, H1, H2 or H3. A held bill comes back with a status and no lines. For a held bill type
N/A in every line.
P1 lines are usage at prices in effect March 1 through September 30, 2026. P2 lines are usage at
prices in effect from October 1, 2026. A bill shows one On-Peak line for each of P1 and P2, at
whichever season's On-Peak price applies.
5. Morning report
The report is a list of slot, field, expected and actual. It does not show interval detail and the rig is wiped
once it prints, so what you can work out about a failure is what you can work out from those numbers.
```

## BillRig\_booking.eml

[Open the file](inputs/BillRig_booking.eml) · email, 1 KB

```
From: Clyde Berry <cberry@blackprairieus.coop>
To: Christine Robinson <crobinson@blackprairieus.coop>
Cc: Grace Yang <gyang@blackprairieus.coop>
Date: Fri, 16 Jan 2026 14:11:52 -0600
Subject: BillRig booking for CR-4417

Christine,

BillRig is booked for CR-4417 as follows.

   Night 1   Tuesday, January 27    6 slots
   Night 2   Thursday, January 29   6 slots

Six a night is all I can give. The rest of the rig is on the year-end work
until mid-February.

Night 1 is firm. Night 2 is not. If Old Choctaw EPA needs another pass at
its year-end rebill, that takes the whole rig on Thursday, and right now I
would call it even odds. If you lose Thursday, the next open night is
Tuesday, March 10.

Twentymile's RT-1 prices and 2026 FCA factors are loaded. The file I loaded
is RT1_rig_tables.csv. The April factor is a credit, and that is correct.

Grace has the rig login and will load your workbook at 5:30 each evening. I
need the workbook to be final by then. There is no time to rework it on the
night.

Clyde Berry
Test Environments
Black Prairie Utility Services
```

## CR-4417\_Design\_Note.docx

[Open the file](inputs/CR-4417_Design_Note.docx) · Word document, 37 KB

#### CR-4417 design note: RT-1 in the billing engine

Jeremy Webb, January 14, 2026. For review. Code is in branch 26.1/cr4417 and complete apart from the report totals.

##### Approach

RT-1 is a new pricing step in front of the existing charge builder. Wherever possible it reuses what we already run for commercial load-profile accounts. Those have been billed on calendar months with a flat price since 2019.

##### Processing order

1.  Open the bill. Read the From and To stamps, the service location and its UTC offset. Days of service is the seconds between the two stamps divided by 86,400, kept as an integer.

2.  Read the interval rows for the meter. The head-end sends interval end, so take off 15 minutes to get interval start, then apply the offset from step 1 to get local start.

3.  Write the rows to BILL_INTVL. The key is account and local start. A later row with the same key replaces the earlier one, which is how re-sent readings have always been handled.

4.  Check for completeness. Each day of service should have 96 rows. Any slot without one is listed as missing and goes to the gap test.

5.  Fill what can be filled with FILLGAP, the routine from the commercial module.

6.  Register check. To read less From read is the advance. Compare with the sum of BILL_INTVL.

7.  Tag each row On-Peak or Off-Peak from the hour table and the DAYTYPE table (weekday, weekend, holiday). DAYTYPE is built each December by job CALBLD from the federal holiday calendar. The 2026 build has been run.

8.  Tag Peak Event rows. The console numbers events as they are entered (EVT_SEQ, restarting each January). The engine skips any event with EVT_SEQ over 10, and any event whose notice stamp is past the cutoff.

9.  Sum kWh by price. Price each sum and pass the lines to the charge builder, which adds FCA and Customer Charge.

##### Tables

| **Table**  | **New or existing** | **Use**                                     |
|------------|---------------------|---------------------------------------------|
| RT1_PRICE  | New                 | Prices by effective date                    |
| RT1_HOURS  | New                 | On-Peak start and end hour by month         |
| DAYTYPE    | Existing            | Day type by date                            |
| PK_EVENT   | New                 | Event start, end, notice (all UTC), EVT_SEQ |
| BILL_INTVL | Existing            | Interval rows for the bill being built      |
| FCA_FACTOR | Existing            | Factor by utility and month                 |

##### Unit testing

The worked bill in Appendix A of the requirements matches to the cent. I also ran the same steady load for June 8 to July 2 and for October, and the totals looked right.

Run time for 4,000 accounts is about 11 minutes, well inside the nightly window.

## CR-4417\_Requirements\_v1.3.docx

[Open the file](inputs/CR-4417_Requirements_v1.3.docx) · Word document, 39 KB

#### CR-4417: Residential time-of-use billing (RT-1)

Requirements, version 1.3, January 8, 2026  
Member utility: Twentymile Electric Power Association  
Analyst: Linh Murray Product: Gregory Hansen Development: Jeremy Webb  
Target: MeterLine CIS release 26.1, in production February 20, 2026

##### 1. Purpose

Twentymile EPA will offer Schedule RT-1 from March 1, 2026. MeterLine must bill it from 15-minute interval data. Twentymile is the first of our members to bill residential accounts by time of use. Two others have asked for the same schedule in the fall.

The filed rate schedule is the authority. Where this document and the schedule differ, the schedule governs. Answers from Twentymile after this version are kept in the CR mail thread and replace what is written here until version 1.4 is issued.

##### 2. Requirements

| **No.** | **Requirement**                                                                                                                                                                                                                        |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FR-01   | Bill RT-1 accounts from 15-minute interval readings delivered by the head-end in its standard layout.                                                                                                                                  |
| FR-02   | The billing period runs from midnight at the start of the From date to midnight at the start of the To date. Days of service is the number of calendar days in that period.                                                            |
| FR-03   | Assign each interval to On-Peak or Off-Peak by the time the energy was used, using the hours in section 3 of the schedule.                                                                                                             |
| FR-04   | Choose season and price by the day the energy was used. Print a separate line for each price.                                                                                                                                          |
| FR-05   | Treat the holidays in section 4 of the schedule as Off-Peak all day. Dates for 2026 are in Appendix B.                                                                                                                                 |
| FR-06   | Charge one Customer Charge, at the amount in effect on the last day of the billing period. For fewer than 25 or more than 35 days of service, multiply by days and divide by 30.                                                       |
| FR-07   | Apply one FCA factor to all kWh on the bill: the factor for the month containing the last day of the billing period.                                                                                                                   |
| FR-08   | Bill usage during a Peak Event at the Peak Event price in place of any other energy price, whatever the day or hour.                                                                                                                   |
| FR-09   | Use the notice time on the event record to decide whether notice was on time. If it was late, bill those hours as On-Peak or Off-Peak.                                                                                                 |
| FR-10   | Apply the Peak Event price to no more than ten events in a calendar year.                                                                                                                                                              |
| FR-11   | Fill a gap of up to 8 consecutive missing intervals on a straight line between the last reading before the gap and the first reading after it. Round each filled value to three decimals. Filled values are then priced like readings. |
| FR-12   | Hold the bill with status H1 if any gap is longer than 8 consecutive intervals.                                                                                                                                                        |
| FR-13   | Hold the bill with status H2 if more than 96 intervals in all are missing in the billing period.                                                                                                                                       |
| FR-14   | After filling, compare total interval kWh with the advance of the meter register over the billing period. Hold the bill with status H3 if they differ, in either direction, by more than 5 kWh.                                        |
| FR-15   | Check in the order H1, H2, H3 and stop at the first that applies. Do not calculate charges for a held bill.                                                                                                                            |
| FR-16   | Round and total as in section 8 of the schedule.                                                                                                                                                                                       |
| FR-17   | Show kWh and amount for each energy line, and amounts for FCA, Customer Charge and Total.                                                                                                                                              |

##### 3. Not in this change

- Enrollment, opt-out and the 12-month return rule (CR-4418).

- Calling events and sending notices. The event console checks event length and start hour before an event reaches billing (CR-4420).

- Meter exchanges during a billing period (CR-4421). Until that is delivered, these bills are worked by hand.

- Bill print and web portal (CR-4425, forms group).

##### Appendix A. Worked bill

From 2026-08-03, To 2026-09-02, 30 days. Steady load of 0.500 kWh in every interval. No Peak Events, no missing readings.

| **Line**        | **Working**                                                     | **Amount** |
|-----------------|-----------------------------------------------------------------|------------|
| On-Peak         | 22 weekdays x 24 intervals x 0.500 = 264.000 kWh at \$0.21500   | \$56.76    |
| Off-Peak        | 1,440.000 less 264.000 = 1,176.000 kWh at \$0.06250             | \$73.50    |
| FCA             | 1,440.000 kWh at \$0.02302 (September; last day is September 1) | \$33.15    |
| Customer Charge | 30 days                                                         | \$22.50    |
| Total           |                                                                 | \$185.91   |

##### Appendix B. Schedule RT-1 holidays, 2026

| **Holiday**      | **Date**   |
|------------------|------------|
| New Year's Day   | 01/01/2026 |
| Memorial Day     | 05/25/2026 |
| Independence Day | 07/04/2026 |
| Labor Day        | 09/07/2026 |
| Thanksgiving Day | 11/26/2026 |
| Christmas Day    | 12/25/2026 |

##### Version history

| **Version** | **Date**   | **Change**                             |
|-------------|------------|----------------------------------------|
| 1.0         | 11/18/2025 | First draft from rate study            |
| 1.1         | 12/11/2025 | Board-approved prices                  |
| 1.2         | 12/22/2025 | Hold codes split into H1, H2, H3       |
| 1.3         | 01/08/2026 | Scope list, worked bill, holiday dates |

## CR-4417\_mail\_thread.eml

[Open the file](inputs/CR-4417_mail_thread.eml) · email, 3 KB

```
From: Pamela Elliott <pelliott@twentymileepa.coop>
To: Linh Murray <lmurray@blackprairieus.coop>
Cc: Jeremy Webb <jwebb@blackprairieus.coop>, Christine Robinson <crobinson@blackprairieus.coop>
Date: Thu, 15 Jan 2026 08:47:10 -0600
Subject: RE: CR-4417 RT-1 billing questions

Linh,

Answers to the second round.

The first bills are cycle 2. 212 of our 340 pilot members are in it. Their
billing period is From March 2, To March 27. Cycle 5 follows, March 2 to
April 1, then cycle 9, March 11 to April 9. I will be checking cycle 2 by
hand, and the Board has asked to see the results at its April meeting.

Yes, we expect to call events in March if it turns cold. Last March we would
have called three.

Pamela

Pamela Elliott
Manager of Rates and Billing
Twentymile Electric Power Association


-----Original Message-----
From: Linh Murray
Sent: Wednesday, January 14, 2026 4:20 PM
To: Pamela Elliott
Cc: Jeremy Webb; Christine Robinson
Subject: RE: CR-4417 RT-1 billing questions

Pamela, thank you. Those are clear and I will put them in version 1.4. Two
more:

5. Which billing cycle goes first, and what are its dates?
6. Do you expect to use Peak Events right away, or not until summer?

Linh


-----Original Message-----
From: Pamela Elliott
Sent: Monday, January 12, 2026 1:32 PM
To: Linh Murray
Cc: Jeremy Webb
Subject: RE: CR-4417 RT-1 billing questions

Linh,

1. No. 96 missing intervals is a full day and that is too much to guess at.
Hold the bill if more than 48 are missing in all. The limit of 8 in a row is
fine as you have it.

2. 5 kWh is our limit for large commercial. For residential please use 2
kWh. A difference of exactly 2 is acceptable.

3. We do not bill an estimate at the Peak Event price. If a reading is
missing during an event, fill it in the usual way but bill the filled
intervals at the On-Peak or Off-Peak price they would have had without the
event. Intervals we did read during the event are still billed at the event
price.

4. Notice sent at 4:00 p.m. exactly is on time. One minute after is late. Go
by the time on the event record.

Pamela


-----Original Message-----
From: Linh Murray
Sent: Friday, January 9, 2026 9:05 AM
To: Pamela Elliott
Cc: Jeremy Webb
Subject: CR-4417 RT-1 billing questions

Pamela,

Version 1.3 of the requirements is attached. Please confirm or correct
these:

1. FR-13 holds a bill when more than 96 intervals are missing in the period.
Is that the right number?
2. FR-14 allows 5 kWh between the interval total and the register. Is that
right for residential?
3. FR-11 prices filled intervals like any reading. Does that include filled
intervals that fall in a Peak Event?
4. The schedule says notice goes out "no later than 4:00 p.m." Is 4:00 on
the dot on time?

Linh Murray
Business Analyst
Black Prairie Utility Services, Tupelo
```

## HES\_interval\_layout.txt

[Open the file](inputs/HES_interval_layout.txt) · text, 1 KB

```
HEAD-END SYSTEM TO METERLINE: INTERVAL AND REGISTER FILE
Layout v4, in use since 2022-06-01. Owner: Patrick Stevens, Integrations

One file a day per member utility, comma separated, one header row.
Sample: HES_sample_20260105-07.csv (two RT-1 pilot meters, three days).

FIELD          FORMAT                  NOTES
REC_TYPE       I or R                  I = interval, R = register read
METER_ID       8 characters
STAMP_UTC      YYYY-MM-DDTHH:MMZ       I: the END of the 15-minute interval
                                       R: the moment of the read
VALUE          I: 0.000 (kWh used in the interval)
               R: 5 digits, whole kWh, leading zeros kept
               blank if the reading did not arrive
QUAL           V = valid, M = missing

1. All stamps are UTC. The head-end does not send local time.
2. Each meter sends one interval for every 15 minutes that passes.
3. Register reads are taken at local midnight. The register is the five
   digit display on the meter and shows total kWh since manufacture.
4. A reading that arrives late is sent again in the next file with the
   same stamp.
```

## HES\_sample\_20260105-07.csv

[Open the file](inputs/HES_sample_20260105-07.csv) · CSV table, 22 KB

| REC\_TYPE | METER\_ID | STAMP\_UTC | VALUE | QUAL |
|---|---|---|---|---|
| R | TM204871 | 2026-01-05T06:00Z | 48213 | V |
| I | TM204871 | 2026-01-05T06:15Z | 0.392 | V |
| I | TM204871 | 2026-01-05T06:30Z | 0.234 | V |
| I | TM204871 | 2026-01-05T06:45Z | 0.374 | V |
| I | TM204871 | 2026-01-05T07:00Z | 0.363 | V |
| I | TM204871 | 2026-01-05T07:15Z | 0.447 | V |
| I | TM204871 | 2026-01-05T07:30Z | 0.396 | V |
| I | TM204871 | 2026-01-05T07:45Z | 0.192 | V |
| I | TM204871 | 2026-01-05T08:00Z | 0.268 | V |
| I | TM204871 | 2026-01-05T08:15Z | 0.325 | V |
| I | TM204871 | 2026-01-05T08:30Z | 0.330 | V |
| I | TM204871 | 2026-01-05T08:45Z | 0.329 | V |
| I | TM204871 | 2026-01-05T09:00Z | 0.201 | V |
| I | TM204871 | 2026-01-05T09:15Z | 0.253 | V |
| I | TM204871 | 2026-01-05T09:30Z | 0.404 | V |
| I | TM204871 | 2026-01-05T09:45Z | 1.529 | V |
| I | TM204871 | 2026-01-05T10:00Z | 0.175 | V |
| I | TM204871 | 2026-01-05T10:15Z | 0.274 | V |
| I | TM204871 | 2026-01-05T10:30Z | 0.402 | V |
| I | TM204871 | 2026-01-05T10:45Z | 0.271 | V |
| I | TM204871 | 2026-01-05T11:00Z | 0.354 | V |
| I | TM204871 | 2026-01-05T11:15Z | 0.915 | V |
| I | TM204871 | 2026-01-05T11:30Z | 0.535 | V |
| I | TM204871 | 2026-01-05T11:45Z | 1.083 | V |
| I | TM204871 | 2026-01-05T12:00Z | 1.224 | V |
| I | TM204871 | 2026-01-05T12:15Z | 0.750 | V |
| I | TM204871 | 2026-01-05T12:30Z | 1.059 | V |
| I | TM204871 | 2026-01-05T12:45Z | 1.818 | V |
| I | TM204871 | 2026-01-05T13:00Z | 0.840 | V |
| I | TM204871 | 2026-01-05T13:15Z | 0.396 | V |
| I | TM204871 | 2026-01-05T13:30Z | 0.570 | V |
| I | TM204871 | 2026-01-05T13:45Z | 2.130 | V |
| I | TM204871 | 2026-01-05T14:00Z | 0.862 | V |
| I | TM204871 | 2026-01-05T14:15Z | 0.513 | V |
| I | TM204871 | 2026-01-05T14:30Z | 0.865 | V |
| I | TM204871 | 2026-01-05T14:45Z | 0.862 | V |
| I | TM204871 | 2026-01-05T15:00Z | 0.787 | V |
| I | TM204871 | 2026-01-05T15:15Z | 0.268 | V |
| I | TM204871 | 2026-01-05T15:30Z | 0.544 | V |
| I | TM204871 | 2026-01-05T15:45Z | 0.200 | V |
| I | TM204871 | 2026-01-05T16:00Z | 0.547 | V |
| I | TM204871 | 2026-01-05T16:15Z | 0.341 | V |
| I | TM204871 | 2026-01-05T16:30Z | 0.375 | V |
| I | TM204871 | 2026-01-05T16:45Z | 0.279 | V |
| I | TM204871 | 2026-01-05T17:00Z | 0.388 | V |
| I | TM204871 | 2026-01-05T17:15Z | 0.420 | V |
| I | TM204871 | 2026-01-05T17:30Z | 0.467 | V |
| I | TM204871 | 2026-01-05T17:45Z | 0.387 | V |
| I | TM204871 | 2026-01-05T18:00Z | 0.612 | V |
| I | TM204871 | 2026-01-05T18:15Z | 0.202 | V |
| I | TM204871 | 2026-01-05T18:30Z | 0.392 | V |
| I | TM204871 | 2026-01-05T18:45Z | 0.615 | V |
| I | TM204871 | 2026-01-05T19:00Z | 0.401 | V |
| I | TM204871 | 2026-01-05T19:15Z | 1.428 | V |
| I | TM204871 | 2026-01-05T19:30Z | 0.479 | V |
| I | TM204871 | 2026-01-05T19:45Z | 0.519 | V |
| I | TM204871 | 2026-01-05T20:00Z | 0.390 | V |
| I | TM204871 | 2026-01-05T20:15Z | 0.416 | V |
| I | TM204871 | 2026-01-05T20:30Z | 0.306 | V |

… (525 more rows in the original file)

## RT-1\_Rate\_Schedule.pdf

[Open the file](inputs/RT-1_Rate_Schedule.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Twentymile Electric Power Association    Schedule RT-1, Original Sheet
Page 1
Approved by the Board of Directors December 9, 2025. Effective for service on and after March 1, 2026.
Schedule RT-1
Residential Time-of-Use Service
1. Availability
Available at the customer's option to single-phase residential service at one dwelling, where the Association has
installed a meter that records usage each 15 minutes. Not available to accounts on Schedule RS-PP (prepaid) or to
accounts with customer-owned generation.
Service under this schedule begins and ends only at the start of a billing period.
2. Monthly charges
Charge
Service March 1, 2026 through
September 30, 2026
Service on and after October 1,
2026
Customer Charge, per month
$22.50
$24.00
Summer On-Peak, per kWh
$0.21500
$0.22400
Winter On-Peak, per kWh
$0.18500
$0.19300
Off-Peak, per kWh
$0.06250
$0.06550
Peak Event, per kWh
$0.48000
$0.50000
Energy is charged at the price in effect when it is used. When a billing period includes usage both before and after
a change in price, the usage on each side of the change is billed at its own price.
The Customer Charge on any bill is the Customer Charge in effect on the last day of the billing period.
3. Seasons and hours
Season
Months
On-Peak hours
Summer
June, July, August, September
2:00 p.m. to 8:00 p.m., Monday through Friday, except
holidays
Winter
December, January, February, March
5:00 a.m. to 9:00 a.m., Monday through Friday, except
holidays
Transition
April, May, October, November
None
All hours not listed as On-Peak are Off-Peak. All times in this schedule are prevailing Central time in Lee County,
Mississippi.
Seasons run from the first day of the first month to the last day of the last month shown, by date of use and not by
billing date.
4. Holidays
Holidays are New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving Day and Christmas
Day, each on the day it is observed by the federal government. No other day is a holiday under this schedule.
5. Peak Events
5.1 The Association may call a Peak Event on any day of the year, for two to four consecutive hours beginning on
the hour. A Peak Event may fall wholly or partly outside On-Peak hours.
5.2 Usage during a Peak Event is billed at the Peak Event price in place of the On-Peak or Off-Peak price.

--- page 2 of 2 ---
Twentymile Electric Power Association    Schedule RT-1, Original Sheet
Page 2
Approved by the Board of Directors December 9, 2025. Effective for service on and after March 1, 2026.
5.3 The Association will notify participating customers of a Peak Event no later than 4:00 p.m. on the day before
it begins. If notice is sent later than that, usage in those hours is billed at the On-Peak or Off-Peak price that
otherwise applies.
5.4 No more than ten Peak Events will be called in a calendar year.
6. Fuel Cost Adjustment
All kWh on the bill are subject to the Association's monthly Fuel Cost Adjustment (FCA) factor. The factor may
be a charge or a credit. One factor applies to the whole bill: the factor for the calendar month that contains the last
day of the billing period.
7. Billing period
7.1 A billing period begins at 12:00 midnight at the start of the first day and ends at 12:00 midnight at the end of
the last day. The date printed as the bill's "To" date is the day after the last day.
7.2 The Customer Charge is for a billing period of 25 to 35 days. For a billing period of fewer than 25 or more
than 35 days, the Customer Charge is multiplied by the number of days in the billing period and divided by 30.
8. Rounding
Usage is not rounded before a price is applied. Each charge is rounded separately to the nearest cent. An amount
of exactly one-half cent is rounded away from zero, whether the amount is a charge or a credit. The amount due is
the sum of the rounded charges.
9. Missing readings
The Association may estimate usage for short gaps in interval readings and will hold the bill for review where
readings are insufficient, under its billing practices.
10. Taxes
Residential electric service is not subject to Mississippi sales tax. No tax is calculated under this schedule.
```

## RT1\_rig\_tables.csv

[Open the file](inputs/RT1_rig_tables.csv) · CSV table, 1 KB

| TABLE | UTILITY | ITEM | EFFECTIVE | VALUE | UNIT |
|---|---|---|---|---|---|
| RT1\_PRICE | TWENTYMILE | CUSTOMER\_CHARGE | 2026-03-01 | 22.50 | USD/month |
| RT1\_PRICE | TWENTYMILE | SUMMER\_ON\_PEAK | 2026-03-01 | 0.21500 | USD/kWh |
| RT1\_PRICE | TWENTYMILE | WINTER\_ON\_PEAK | 2026-03-01 | 0.18500 | USD/kWh |
| RT1\_PRICE | TWENTYMILE | OFF\_PEAK | 2026-03-01 | 0.06250 | USD/kWh |
| RT1\_PRICE | TWENTYMILE | PEAK\_EVENT | 2026-03-01 | 0.48000 | USD/kWh |
| RT1\_PRICE | TWENTYMILE | CUSTOMER\_CHARGE | 2026-10-01 | 24.00 | USD/month |
| RT1\_PRICE | TWENTYMILE | SUMMER\_ON\_PEAK | 2026-10-01 | 0.22400 | USD/kWh |
| RT1\_PRICE | TWENTYMILE | WINTER\_ON\_PEAK | 2026-10-01 | 0.19300 | USD/kWh |
| RT1\_PRICE | TWENTYMILE | OFF\_PEAK | 2026-10-01 | 0.06550 | USD/kWh |
| RT1\_PRICE | TWENTYMILE | PEAK\_EVENT | 2026-10-01 | 0.50000 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-03 | 2026-03-01 | 0.02104 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-04 | 2026-04-01 | -0.00150 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-05 | 2026-05-01 | 0.02215 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-06 | 2026-06-01 | 0.02450 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-07 | 2026-07-01 | 0.02518 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-08 | 2026-08-01 | 0.02491 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-09 | 2026-09-01 | 0.02302 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-10 | 2026-10-01 | 0.02076 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-11 | 2026-11-01 | 0.01942 | USD/kWh |
| FCA\_FACTOR | TWENTYMILE | FCA\_2026-12 | 2026-12-01 | 0.02163 | USD/kWh |
