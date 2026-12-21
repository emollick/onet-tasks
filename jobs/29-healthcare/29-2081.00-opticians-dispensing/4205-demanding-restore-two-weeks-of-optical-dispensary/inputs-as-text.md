# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EC-07\_entry\_after\_downtime.docx

[Open the file](inputs/EC-07_entry_after_downtime.docx) · Word document, 38 KB

#### EC-07 Patient records: entry after downtime

Lakeshore Trades & Transit Health Fund, Member Eye Center  
Owner: Emma Bowman, Eye Center Manager. Revision 4, January 2025. Replaces revision 3.

##### 1 Purpose

**1.1** While the records system is down, orders are written on numbered tickets, prescriptions are copied and stamped with a slip number, bench readings are written by hand and money is written in the receipt book. This procedure says how those papers become the permanent record.

**1.2** The load workbook has five sheets: Prescriptions, WorkOrders, Payments, OpenItems and Fields. The system takes the first three as they stand. OpenItems is for people.

**1.3** The record has to show what happened. Do not tidy a ticket to what it should have said.

##### 2 Prescriptions

**2.1** One record for each prescription the prescriber wrote: one patient, one prescriber, one exam date, one type. Type S is spectacles, type C is contact lenses. The reference is the slip number; where one slip carries both, use S-nn for the spectacles and S-nnC for the contacts. A prescription that is already in the system keeps its RX number and is not entered again.

**2.2** Every slip is recorded whether or not the patient ordered.

**2.3** Enter spectacle powers in minus cylinder form with signs and two decimals. Axis is three digits, 001 to 180. With no cylinder enter 0.00 and leave the axis blank. Prism goes against the eye the prescriber gave it to. Enter BAL in the sphere field for a balance lens.

**2.4** Restating the cylinder is the only change made to what was prescribed. The powers for a particular pair belong on the work order.

**2.5** A value that cannot be read with certainty is left blank, the slip is quoted in the remark and the prescription is set to HOLD. A prescription that can be read but needs a word from the prescriber before it is used is entered as written and set to HOLD. All others are ACTIVE.

**2.6** In "supersedes" give the same patient's ACTIVE prescription of the same type in the system, if there is one.

##### 3 Work orders

**3.1** Every ticket gets one row with action NEW, under its own ticket number and against the right patient and prescription. An order that was already open in the system gets a row with action UPDATE if anything happened to it during the downtime.

**3.2** Enter the order powers as they were sent. If they were wrong, say so in the remark and raise an open item.

**3.3** verify_result: the system normally works this out when readings are keyed, so on paper it is left blank and is worked out at entry. PASS means the finished pair is right for this patient's prescription, within the current ANSI Z80.1 tolerances. Anything else is FAIL; give the reason in the remark. Contact lenses are NA. Leave blank if the pair has not been checked in.

**3.4** Status is one of:

- **LAB:** with the lab or on its way from it

- **READY:** checked in, right, waiting for the patient

- **DISPENSED:** handed over, and nothing further to do to the pair

- **REJECTED:** made or supplied, and not usable as it is. This includes a pair already handed over that has to come back; still give the dispensed date

- **HOLD:** must not go further as it stands, because a question is open or the order has to change

- **CANCELLED:** will not be completed, or should not have been an order. Member's share is 0

**3.5** A remake within 90 days of dispensing, because the prescriber changed the prescription or because we or the lab got it wrong, is job type REMAKE, names the order it replaces and carries no charge to the member. Member's share is 0 whatever the ticket says.

##### 4 Payments

**4.1** One row for each amount received or paid back, against the order it was for. A receipt that covers two orders is split between them. Refunds and returned items are negative.

**4.2** Only money the Fund actually received or paid back is loaded. The sheet has to agree with Finance's card and bank report for the same period, after leaving out what is already in the system.

**4.3** balance on the WorkOrders sheet is member's share less everything paid, including payments from before the downtime. A negative balance is money owed to the member.

**4.4** A pair is not handed over with a balance owing unless the manager agrees.

##### 5 Open items

**5.1** One row for anything a person has to do or answer: what it is, what is to be done, who does it and by when. Write it so that someone who was not here can act on it.

## bench\_readings\_Mar02-13.xlsx

[Open the file](inputs/bench_readings_Mar02-13.xlsx) · Excel workbook, 9 KB

**Sheet: Bench readings**

| checked | order | member | lens\_style | eye | sph | cyl | axis | add | prism\_H | prism\_V | PD\_mono | height | read\_by | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-02 | WO-26-0391 | 3022-00 | FT28 | OD | -1.02 | -0.49 | 090 | 1.98 | 0.00 | 0.00 | 32.5 | 20.5 | AE |   |
|   |   |   |   | OS | -0.8 | -0.73 | 095 | 1.97 | 0.00 | 0.00 | 33 | 20 |   |   |
| 2026-03-03 | WO-26-0397 | 3466-00 | SV | OD | -3.26 | -0.25 | 180 |   | 0.00 | 0.00 | 31.5 |   | AE |   |
|   |   |   |   | OS | -3.51 | -0.49 | 009 |   | 0.00 | 0.00 | 31 |   |   |   |
| 2026-03-04 | WO-26-0402 | 2587-01 | PAL-C | OD | 1.22 | -0.73 | 087 | 2.51 | 0.00 | 1.00 BD | 31 | 20 | IL |   |
|   |   |   |   | OS | 1.04 | -0.5 | 095 | 2.49 | 0.00 | 1.00 BD | 30 | 20.5 |   |   |
| 2026-03-05 | WO-26-0405 | 3109-00 | PAL-C | OD | -2.9 | -0.5 | 010 | 1.98 | 0.00 | 0.75 BD | 31.5 | 20.5 | AE |   |
|   |   |   |   | OS | -3.03 | -0.48 | 171 | 2 | 0.00 | 0.75 BD | 32.5 | 19.5 |   |   |
| 2026-03-06 | D-002 | 3412-00 | SV | OD | -2.25 | -0.47 | 179 |   | 0.00 | 0.00 | 32 |   | AE |   |
|   |   |   |   | OS | -2.46 | -0.75 | 169 |   | 0.00 | 0.00 | 31 |   |   |   |
| 2026-03-09 | WO-26-0409 | 4150-00 | PAL-FF | OD | -0.47 | -1.18 | 089 | 1.62 | 0.00 | 1.00 BD | 33 | 19.5 | AE |   |
|   |   |   |   | OS | -0.2 | -1.41 | 087 | 1.65 | 0.00 | 1.00 BD | 33 | 20 |   |   |
| 2026-03-09 | WO-26-0411 | 2833-00 | SV | OD | -5.02 | -0.77 | 006 |   | 0.00 | 0.00 | 32 |   | AE |   |
|   |   |   |   | OS | -4.73 | -0.51 | 175 |   | 0.00 | 0.00 | 31.5 |   |   |   |
| 2026-03-09 | D-007 | 3933-00 | FT28 | OD | 0.46 | 0 |   | 2.27 | 0.00 | 0.00 | 32.5 | 18.5 | AE |   |
|   |   |   |   | OS | 0.8 | -0.52 | 100 | 2.27 | 0.00 | 0.00 | 32.5 | 18.5 |   |   |
| 2026-03-10 | D-003 | 2950-00 | PAL-C | OD | 1.53 | -0.98 | 095 | 2.5 | 0.00 | 1.25 BD | 31.5 | 20.5 | AE |   |
|   |   |   |   | OS | 1.25 | -1.27 | 088 | 2.51 | 0.00 | 1.25 BD | 31.5 | 20 |   |   |
| 2026-03-10 | D-005 | 3671-01 | SV | OD | -0.8 | -0.52 | 089 |   | 3.10 BO | 0.00 | 30.5 |   | AE |   |
|   |   |   |   | OS | -1.01 | 0 |   |   | 2.95 BO | 0.00 | 31 |   |   |   |
| 2026-03-10 | D-006 | 2788-00 | SV | OD | -1.14 | -1.88 | 090 |   | 0.00 | 0.00 | 32.5 |   | AE |   |
|   |   |   |   | OS | -1.22 | -1.77 | 086 |   | 0.00 | 0.00 | 32 |   |   |   |
| 2026-03-10 | D-014 | 4055-00 | SV | OD | -1.95 | 0 |   |   | 0.00 | 0.00 | 33 |   | AE |   |
|   |   |   |   | OS | -2.27 | 0 |   |   | 0.00 | 0.00 | 32.5 |   |   |   |
| 2026-03-10 | D-015 | 4055-02 | SV | OD | -1.29 | -0.23 | 090 |   | 0.00 | 0.00 | 28.5 |   | IL |   |
|   |   |   |   | OS | -0.96 | 0 |   |   | 0.00 | 0.00 | 28.5 |   |   |   |
| 2026-03-10 | D-019 | 4302-00 | CL | OD | -6.5 |   |   |   |   |   |   |   | AE | boxes in, label read |
|   |   |   |   | OS | -6 |   |   |   |   |   |   |   |   |   |
| 2026-03-11 | D-004 | 4186-00 | FT28 | OD | 0.25 | -1.5 | 109 | 1.98 | 0.00 | 0.00 | 33 | 19 | AE |   |
|   |   |   |   | OS | 0.76 | -1.23 | 065 | 1.98 | 0.00 | 0.00 | 32 | 19 |   |   |
| 2026-03-11 | D-008 | 2533-00 | PAL-FF | OD | -4.31 | -0.9 | 172 | 1.84 | 0.00 | 0.75 BD | 32 | 19.5 | AE |   |
|   |   |   |   | OS | -4.04 | -0.7 | 013 | 1.81 | 0.00 | 0.75 BD | 30.5 | 20 |   |   |
| 2026-03-11 | D-010 | 3208-02 | SV | OD | -1.73 | -0.48 | 021 |   | 0.00 | 0.00 | 30.5 |   | IL |   |
|   |   |   |   | OS | -1.52 | -0.51 | 158 |   | 0.00 | 0.00 | 31 |   |   |   |
| 2026-03-11 | D-016 | 2690-00 | SVN | OD | 1.03 | -0.5 | 090 |   | 0.00 | 0.00 | 30.5 |   | AE |   |
|   |   |   |   | OS | 0.78 | -0.22 | 080 |   | 0.00 | 0.00 | 30 |   |   |   |
| 2026-03-11 | D-022 | 3149-00 | SV | OD | -1.74 | -0.49 | 080 |   | 0.00 | 0.30 BU | 31.5 |   | AE |   |
|   |   |   |   | OS | -1.95 | -0.72 | 100 |   | 0.00 | 0.25 BD | 32 |   |   |   |
| 2026-03-11 | D-023 | 2745-01 | SV | OD | -3.23 | -0.53 | 176 |   | 0.00 | 0.50 BD | 31.5 |   | IL |   |
|   |   |   |   | OS | -3.03 | -0.74 | 004 |   | 0.00 | 0.50 BD | 30.5 |   |   |   |
| 2026-03-11 | D-027 | 3321-02 | CL | OD | -3 |   |   |   |   |   |   |   | AE | boxes in, label read |
|   |   |   |   | OS | -3 |   |   |   |   |   |   |   |   |   |
| 2026-03-12 | D-009 | 4420-01 | PAL-FF | OD | 2.74 | -0.76 | 090 | 2.49 | 0.00 | 0.50 BD | 30.5 | 19 | AE |   |
|   |   |   |   | OS | 3.01 | -0.49 | 095 | 2.5 | 0.00 | 0.50 BD | 30 | 19 |   |   |
| 2026-03-12 | D-011 | 2871-00 | SV | OD | -3.02 | -2.22 | 016 |   | 0.00 | 0.00 | 32 |   | AE |   |
|   |   |   |   | OS | -2.77 | -2.47 | 168 |   | 0.00 | 0.00 | 32.5 |   |   |   |
| 2026-03-12 | D-012 | 3877-00 | SV | OD | -7.64 | -0.76 | 170 |   | 0.00 | 0.00 | 31.5 |   | IL |   |
|   |   |   |   | OS | -7.27 | -1.02 | 012 |   | 0.00 | 0.00 | 31 |   |   |   |
| 2026-03-12 | D-013 | 2705-00 | PAL-FF | OD | 1.5 | -0.43 | 092 | 2.05 | 0.00 | 1.00 BD | 31 | 19.5 | AE |   |
|   |   |   |   | OS | 1.31 | -0.62 | 083 | 2.09 | 0.00 | 1.00 BD | 31 | 20 |   |   |
| 2026-03-12 | D-017 | 2417-00 | SVN | OD | 2.73 | -0.47 | 180 |   | 0.00 | 0.00 | 31 |   | IL |   |
|   |   |   |   | OS | 2.72 | -0.48 | 004 |   | 0.00 | 0.00 | 31.5 |   |   |   |
| 2026-03-12 | D-018 | 3590-00 | SV | OD | -0.47 | -0.76 | 090 |   | 0.00 | 1.50 BU | 30 |   | AE |   |
|   |   |   |   | OS | -0.73 | -0.5 | 099 |   | 0.00 | 1.50 BU | 30 |   |   |   |
| 2026-03-12 | D-021 | 3845-01 | CL | OD | -8 |   |   |   |   |   |   |   | IL | boxes in, label read |
|   |   |   |   | OS | -7.75 |   |   |   |   |   |   |   |   |   |
| 2026-03-12 | D-024 | 3402-00 | PAL-C | OD | -1.24 | -0.52 | 090 | 2.01 | 0.00 | 0.50 BD | 33.5 | 19.5 | AE |   |
|   |   |   |   | OS | -1.47 | -0.22 | 084 | 1.98 | 0.00 | 0.50 BD | 29.5 | 20 |   |   |
| 2026-03-12 | D-025 | 2864-00 | SV | OD | -2.37 | -1.62 | 020 |   | 0.00 | 0.00 | 31 |   | IL |   |

… (17 more rows in the original file)

## counter\_log\_Mar02-13.txt

[Open the file](inputs/counter_log_Mar02-13.txt) · text, 3 KB

```
MEMBER EYE CENTER - COUNTER LOG (downtime)
AE Anna  IL Isabella  AS Astrid

--- Mon 3/2 ---
11:40  AS  System down. Paper tickets from here. Minh says ransomware at the host, not us, no date yet.
12:30  IL  Ticket pads, receipt book and spare lensmeter sheet set up at the counter

--- Tue 3/3 ---
16:20  AS  Minh: backup is from 11:30 yesterday, anything before that is safe

--- Wed 3/4 ---
10:40  IL  WO-26-0391 reading the new bifocal fine, adjusted nose pads
16:25  IL  WO-26-0391 picked up

--- Thu 3/5 ---
09:40  AS  Dr. Warren's office faxed two more slips, put in the folder

--- Fri 3/6 ---
10:00  AS  D-028 caller back twice already about a rush. Cannot work the dispatch screens without glasses, sister is driving him
10:50  AE  WO-26-0397 picked up
15:35  IL  D-002 waited for his, picked up, wearing them out the door

--- Mon 3/9 ---
09:35  AS  D-038 Dr. Singh rechecked, WO-26-0352 pair never felt right. Keeping old lenses till new ones in
10:12  AE  D-007 picked up. Internet down again, card machine stored the sale
14:10  IL  Elevator out until 4

--- Tue 3/10 ---
09:15  AE  D-020 changed her mind, wants her money back. Lab had not cut it. Card refunded
11:12  AE  D-005 picked up
13:45  AS  D-012 asked if ready, not yet
14:35  IL  D-014 and D-015 picked up together, father and son

--- Wed 3/11 ---
11:30  AE  Called D-004: in, coming Mon 3/16 8:45. Off his route since the old pair broke, has nothing else to wear for distance
11:40  AE  Called D-010, D-022, D-023: in. D-010 mother Mon after school, D-022 Mon lunch, D-023 Tue
15:05  IL  WO-26-0402, WO-26-0405, WO-26-0411 reminded, all this week or next
15:35  IL  D-019 contacts picked up
16:10  IL  D-008 picked up
16:12  IL  WO-26-0409 picked up

--- Thu 3/12 ---
09:50  AE  D-024 picked up, happy with the frame
10:10  AS  D-017 rang, wants the desk glasses for the trustees meeting Tuesday. Told him they are in, collecting Mon 10:00. Has his progressives on all day otherwise
11:05  AE  D-036 picked up. Said the floor looked tilted, told him first multifocal after surgery takes getting used to
14:30  AE  Called D-018: in, coming Mon 3/16 9:15. Old prism pair got sat on last week. Taping one eye to stop the double vision, husband driving her
14:40  IL  D-016 picked up
14:45  AE  Called D-009, D-011, D-025, D-031: in. D-009 and D-011 Mon, others Tue. All managing with last pair
15:00  AE  Called D-006, D-032, D-037, D-026, D-012, D-035, D-003: in, no set day
15:20  AS  D-021 contacts in, she will come Mon 12:30. D-027 contacts in, coming Tue

--- Fri 3/13 ---
09:30  IL  D-036 phoned. Everything swims, right eye blurred at distance. Told him give it a week. Old pair no use since the surgery so he is wearing these, driving to dialysis Tue/Thu
10:15  IL  D-024 phoned, has to turn her head to read. Told her give it a week. Has last year's pair in the car
11:25  AE  D-013 picked up
11:50  AS  Dr. Singh left for the Albany meeting. Back Thursday 3/19. Took the exam notes from the last two weeks with her
14:20  AS  D-030 and WO-26-0418 in, called, both some time next week
15:30  IL  D-029 asked how much longer, said next week. Fine with the old ones
```

## downtime\_tickets\_Mar02-13.pdf

[Open the file](inputs/downtime_tickets_Mar02-13.pdf) · PDF, 94 KB

```
--- page 1 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-001
DATE
3/2/26
TIME
11:52
TAKEN BY
AS
MEMBER NO.
3107-00
INITIALS
L.B.
BORN
1962
RX SOURCE
slip S-01
FRAME
Halvorsen H4410  53-16-140  Gunmetal
LENS
Compass Digital progressive (freeform)
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+2.00
-1.25
010
+2.25
32.5
20
OS
+1.75
-0.75
165
+2.25
31.5
20
NOTES
TOTAL CHARGE
$575.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$395.00
PAID TODAY
$195.00
TENDER
card
SENT TO LAB
3/2
PROMISED
3/16
MEMBER'S INITIALS
L B 
White - order folder     Yellow - lab     Pink - member

--- page 2 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-002
DATE
3/2/26
TIME
13:20
TAKEN BY
IL
MEMBER NO.
3412-00
INITIALS
T.M.
BORN
1985
RX SOURCE
slip S-02
FRAME
Halvorsen H4472  51-19-135  Brown
LENS
Single vision
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-2.25
-0.50
180
32
OS
-2.50
-0.75
170
31.5
NOTES
TOTAL CHARGE
$325.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$145.00
PAID TODAY
$70.00
TENDER
check
SENT TO LAB
3/2
PROMISED
3/16
MEMBER'S INITIALS
T M 
White - order folder     Yellow - lab     Pink - member

--- page 3 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-003
DATE
3/2/26
TIME
14:05
TAKEN BY
AS
MEMBER NO.
2950-00
INITIALS
R.D.
BORN
1958
RX SOURCE
slip S-03
FRAME
Halvorsen H4472  51-19-135  Brown
LENS
Summit progressive (conventional)
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+1.50
-1.00
095
+2.50
31.5
20
OS
+1.25
-1.25
088
+2.50
31
20
NOTES
TOTAL CHARGE
$490.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$310.00
PAID TODAY
$155.00
TENDER
card
SENT TO LAB
3/2
PROMISED
3/16
MEMBER'S INITIALS
R D 
White - order folder     Yellow - lab     Pink - member

--- page 4 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-004
DATE
3/2/26
TIME
15:40
TAKEN BY
IL
MEMBER NO.
4186-00
INITIALS
K.W.
BORN
1969
RX SOURCE
slip S-04
FRAME
Cazenovia CZ91  55-17-145  Slate
LENS
Flat top 28
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+0.25
-1.50
110
+2.00
33
19
OS
+0.75
-1.25
065
+2.00
32.5
19
NOTES
Drives a 40-ft bus. Only pair broke 2/28.
TOTAL CHARGE
$395.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$215.00
PAID TODAY
$105.00
TENDER
card
SENT TO LAB
3/2
PROMISED
3/16
MEMBER'S INITIALS
K W 
White - order folder     Yellow - lab     Pink - member

--- page 5 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-005
DATE
3/3/26
TIME
09:15
TAKEN BY
AS
MEMBER NO.
3671-01
INITIALS
C.P.
BORN
1977
RX SOURCE
slip S-05
FRAME
Orchard OP33  52-16-135  Plum
LENS
Single vision
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-0.75
-0.50
090
3.00 BO
31
OS
-1.00
DS
3.00 BO
30.5
NOTES
TOTAL CHARGE
$350.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$170.00
PAID TODAY
$170.00
TENDER
card
SENT TO LAB
3/3
PROMISED
3/17
MEMBER'S INITIALS
C P 
White - order folder     Yellow - lab     Pink - member

--- page 6 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-006
DATE
3/3/26
TIME
10:30
TAKEN BY
IL
MEMBER NO.
2788-00
INITIALS
H.G.
BORN
1990
RX SOURCE
slip S-06
FRAME
Brightwater BW-305  54-17-145  Black
LENS
Single vision
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-1.00
-2.00
090
32
OS
-1.25
-1.75
085
32
NOTES
TOTAL CHARGE
$285.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$105.00
PAID TODAY
$50.00
TENDER
cash
SENT TO LAB
3/3
PROMISED
3/17
MEMBER'S INITIALS
H G 
White - order folder     Yellow - lab     Pink - member

--- page 7 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-007
DATE
3/3/26
TIME
11:10
TAKEN BY
AS
MEMBER NO.
3933-00
INITIALS
D.F.
BORN
1965
RX SOURCE
slip S-07
FRAME
Cazenovia CZ91  55-17-145  Slate
LENS
Flat top 28
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+0.50
DS
+2.25
32.5
18
OS
+0.75
-0.50
100
+2.25
32
18
NOTES
TOTAL CHARGE
$395.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$215.00
PAID TODAY
$105.00
TENDER
card
SENT TO LAB
3/3
PROMISED
3/17
MEMBER'S INITIALS
D F 
White - order folder     Yellow - lab     Pink - member

--- page 8 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-008
DATE
3/3/26
TIME
14:45
TAKEN BY
IL
MEMBER NO.
2533-00
INITIALS
M.S.
BORN
1970
RX SOURCE
slip S-08
FRAME
Tonawanda Titan TT-7  54-18-145  Pewter
LENS
Compass Digital progressive (freeform)
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-4.50
-1.00
175
+2.00
32
20
OS
-4.25
-0.75
010
+2.00
31
20
NOTES
TOTAL CHARGE
$640.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$460.00
PAID TODAY
$230.00
TENDER
card
SENT TO LAB
3/3
PROMISED
3/17
MEMBER'S INITIALS
M S 
White - order folder     Yellow - lab     Pink - member

--- page 9 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-009
DATE
3/4/26
TIME
09:40
TAKEN BY
IL
MEMBER NO.
4420-01
INITIALS
E.V.
BORN
1959
RX SOURCE
slip S-09
FRAME
Orchard OP33  52-16-135  Plum
LENS
Compass Digital progressive (freeform)
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+2.75
-0.75
090
+2.50
30.5
19
OS
+3.00
-0.50
095
+2.50
30
19
NOTES
TOTAL CHARGE
$545.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$365.00
PAID TODAY
$180.00
TENDER
card
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
E V 
White - order folder     Yellow - lab     Pink - member

--- page 10 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-010
DATE
3/4/26
TIME
10:20
TAKEN BY
AS
MEMBER NO.
3208-02
INITIALS
N.O.
BORN
2008
RX SOURCE
slip S-10
FRAME
Cazenovia CZ88  50-20-145  Navy
LENS
Single vision
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-1.75
-0.50
015
30.5
OS
-1.50
-0.50
160
30.5
NOTES
TOTAL CHARGE
$335.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$155.00
PAID TODAY
$155.00
TENDER
card
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
N O 
White - order folder     Yellow - lab     Pink - member

--- page 11 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-011
DATE
3/4/26
TIME
11:35
TAKEN BY
IL
MEMBER NO.
2871-00
INITIALS
G.A.
BORN
1983
RX SOURCE
slip S-11
FRAME
Halvorsen H4410  53-16-140  Gunmetal
LENS
Single vision
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-3.00
-2.25
012
32.5
OS
-2.75
-2.50
168
32
NOTES
TOTAL CHARGE
$380.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$200.00
PAID TODAY
$100.00
TENDER
card
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
G A 
White - order folder     Yellow - lab     Pink - member

--- page 12 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-012
DATE
3/4/26
TIME
12:40
TAKEN BY
AS
MEMBER NO.
3877-00
INITIALS
H.D.
BORN
1986
RX SOURCE
slip S-12
FRAME
Brightwater BW-305  54-17-145  Black
LENS
Single vision
MATERIAL
Hi-index 1.67
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-7.50
-0.75
170
31.5
OS
-7.25
-1.00
012
31
NOTES
TOTAL CHARGE
$380.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$200.00
PAID TODAY
$100.00
TENDER
card
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
H D 
White - order folder     Yellow - lab     Pink - member

--- page 13 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-013
DATE
3/4/26
TIME
13:15
TAKEN BY
IL
MEMBER NO.
2705-00
INITIALS
G.T.
BORN
1961
RX SOURCE
slip S-13
FRAME
Halvorsen H4472  51-19-135  Brown
LENS
Compass Digital progressive (freeform)
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+1.75
-0.50
090
+2.25
31
20
OS
+1.50
-0.75
080
+2.25
30.5
20
NOTES
TOTAL CHARGE
$580.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$400.00
PAID TODAY
$200.00
TENDER
card
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
G T 
White - order folder     Yellow - lab     Pink - member

--- page 14 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-014
DATE
3/4/26
TIME
15:10
TAKEN BY
AS
MEMBER NO.
4055-00
INITIALS
P.J.
BORN
1981
RX SOURCE
slip S-14
FRAME
Brightwater BW-212  52-18-140  Tortoise
LENS
Single vision
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-2.00
DS
33
OS
-2.25
DS
32.5
NOTES
TOTAL CHARGE
$270.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$90.00
PAID TODAY
$45.00
TENDER
card
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
P J 
White - order folder     Yellow - lab     Pink - member

--- page 15 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-015
DATE
3/4/26
TIME
15:20
TAKEN BY
AS
MEMBER NO.
4055-02
INITIALS
A.J.
BORN
2015
RX SOURCE
slip S-15
FRAME
Kidwell K12  45-16-125  Blue
LENS
Single vision
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-1.25
-0.25
090
28.5
OS
-1.00
DS
28
NOTES
TOTAL CHARGE
$290.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$110.00
PAID TODAY
$55.00
TENDER
card
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
A J 
White - order folder     Yellow - lab     Pink - member

--- page 16 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-016
DATE
3/4/26
TIME
16:05
TAKEN BY
IL
MEMBER NO.
2690-00
INITIALS
V.C.
BORN
1956
RX SOURCE
on file RX-25-0883
FRAME
Brightwater BW-212  52-18-140  Tortoise
LENS
Single vision - near
MATERIAL
CR-39 1.50
TREATMENTS
none
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+1.00
-0.50
090
30.5
OS
+0.75
-0.25
080
30.5
NOTES
2nd pair. Reading only. Rx on file.
TOTAL CHARGE
$205.00
FUND BENEFIT
$0.00
MEMBER'S SHARE
$205.00
PAID TODAY
$205.00
TENDER
cash
SENT TO LAB
3/4
PROMISED
3/18
MEMBER'S INITIALS
V C 
White - order folder     Yellow - lab     Pink - member

--- page 17 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-017
DATE
3/5/26
TIME
09:05
TAKEN BY
AS
MEMBER NO.
2417-00
INITIALS
W.T.
BORN
1960
RX SOURCE
on file RX-25-0942
FRAME
Halvorsen H4472  51-19-135  Brown
LENS
Single vision - near
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+2.75
-0.50
180
31
OS
+2.75
-0.50
005
31
NOTES
2nd pair. Reading only, for desk. Rx on file. TRUSTEE - look after him.
TOTAL CHARGE
$325.00
FUND BENEFIT
$0.00
MEMBER'S SHARE
$325.00
PAID TODAY
$325.00
TENDER
card
SENT TO LAB
3/5
PROMISED
3/19
MEMBER'S INITIALS
W T 
White - order folder     Yellow - lab     Pink - member

--- page 18 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-018
DATE
3/5/26
TIME
10:15
TAKEN BY
IL
MEMBER NO.
3590-00
INITIALS
F.L.
BORN
1976
RX SOURCE
slip S-16
FRAME
Orchard OP33  52-16-135  Plum
LENS
Single vision
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-0.50
-0.75
090
1.50 BU
30.5
OS
-0.75
-0.50
100
1.50 BU
30
NOTES
Split the prism to keep the edges even.
TOTAL CHARGE
$350.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$170.00
PAID TODAY
$85.00
TENDER
card
SENT TO LAB
3/5
PROMISED
3/19
MEMBER'S INITIALS
F L 
White - order folder     Yellow - lab     Pink - member

--- page 19 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-019
DATE
3/5/26
TIME
11:20
TAKEN BY
AS
MEMBER NO.
4302-00
INITIALS
J.H.
BORN
1994
RX SOURCE
slip S-17
FRAME
n/a
LENS
Contact lenses
MATERIAL
-
TREATMENTS
n/a
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-6.50
DS
OS
-6.00
DS
NOTES
Clarivue 1-Day 8.5/14.2 - 2 x 90 pk per eye
TOTAL CHARGE
$220.00
FUND BENEFIT
$120.00
MEMBER'S SHARE
$100.00
PAID TODAY
$100.00
TENDER
card
ORDERED FROM SUPPLIER
3/5
PROMISED
3/19
MEMBER'S INITIALS
J H 
White - order folder     Yellow - lab     Pink - member

--- page 20 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-020
DATE
3/5/26
TIME
12:15
TAKEN BY
IL
MEMBER NO.
2477-00
INITIALS
N.F.
BORN
1978
RX SOURCE
slip S-18
FRAME
Halvorsen H4410  53-16-140  Gunmetal
LENS
Summit progressive (conventional)
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-0.50
-0.50
090
+1.75
32
19
OS
-0.75
-0.50
090
+1.75
31
19
NOTES
TOTAL CHARGE
$450.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$270.00
PAID TODAY
$135.00
TENDER
card
SENT TO LAB
3/5
PROMISED
3/19
MEMBER'S INITIALS
N F 
White - order folder     Yellow - lab     Pink - member

--- page 21 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-021
DATE
3/5/26
TIME
14:30
TAKEN BY
AS
MEMBER NO.
3845-01
INITIALS
S.N.
BORN
1998
RX SOURCE
slip S-19
FRAME
n/a
LENS
Contact lenses
MATERIAL
-
TREATMENTS
n/a
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-8.00
DS
OS
-7.75
DS
NOTES
Clarivue Monthly 8.6/14.0 - 2 x 6 pk per eye
TOTAL CHARGE
$220.00
FUND BENEFIT
$120.00
MEMBER'S SHARE
$100.00
PAID TODAY
$100.00
TENDER
card
ORDERED FROM SUPPLIER
3/5
PROMISED
3/19
MEMBER'S INITIALS
S N 
White - order folder     Yellow - lab     Pink - member

--- page 22 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-022
DATE
3/5/26
TIME
15:30
TAKEN BY
IL
MEMBER NO.
3149-00
INITIALS
R.S.
BORN
1988
RX SOURCE
slip S-20
FRAME
Brightwater BW-212  52-18-140  Tortoise
LENS
Single vision
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-1.75
-0.50
080
31.5
OS
-2.00
-0.75
100
31.5
NOTES
TOTAL CHARGE
$270.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$90.00
PAID TODAY
$45.00
TENDER
card
SENT TO LAB
3/5
PROMISED
3/19
MEMBER'S INITIALS
R S 
White - order folder     Yellow - lab     Pink - member

--- page 23 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-023
DATE
3/5/26
TIME
16:00
TAKEN BY
AS
MEMBER NO.
2745-01
INITIALS
L.K.
BORN
1992
RX SOURCE
slip S-21
FRAME
Orchard OP33  52-16-135  Plum
LENS
Single vision
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-3.25
-0.50
175
31
OS
-3.00
-0.75
005
30.5
NOTES
TOTAL CHARGE
$350.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$170.00
PAID TODAY
$170.00
TENDER
card
SENT TO LAB
3/5
PROMISED
3/19
MEMBER'S INITIALS
L K 
White - order folder     Yellow - lab     Pink - member

--- page 24 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-024
DATE
3/5/26
TIME
16:30
TAKEN BY
IL
MEMBER NO.
3402-00
INITIALS
D.W.
BORN
1972
RX SOURCE
slip S-22
FRAME
Cazenovia CZ88  50-20-145  Navy
LENS
Summit progressive (conventional)
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-1.25
-0.50
090
+2.00
32
20
OS
-1.50
-0.25
085
+2.00
31
20
NOTES
TOTAL CHARGE
$465.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$285.00
PAID TODAY
$140.00
TENDER
card
SENT TO LAB
3/5
PROMISED
3/19
MEMBER'S INITIALS
D W 
White - order folder     Yellow - lab     Pink - member

--- page 25 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-025
DATE
3/5/26
TIME
17:05
TAKEN BY
AS
MEMBER NO.
2864-00
INITIALS
B.C.
BORN
1989
RX SOURCE
slip S-23
FRAME
Cazenovia CZ91  55-17-145  Slate
LENS
Single vision
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-2.25
-1.50
020
31.5
OS
-2.00
-1.25
160
31
NOTES
TOTAL CHARGE
$305.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$125.00
PAID TODAY
$60.00
TENDER
card
SENT TO LAB
3/5
PROMISED
3/19
MEMBER'S INITIALS
B C 
White - order folder     Yellow - lab     Pink - member

--- page 26 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-026
DATE
3/6/26
TIME
09:00
TAKEN BY
IL
MEMBER NO.
4011-00
INITIALS
E.G.
BORN
1984
RX SOURCE
slip S-24
FRAME
Tonawanda Titan TT-7  54-18-145  Pewter
LENS
Single vision
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-1.50
-1.00
179
33
OS
-1.75
-1.00
005
32.5
NOTES
TOTAL CHARGE
$420.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$240.00
PAID TODAY
$120.00
TENDER
card
SENT TO LAB
3/6
PROMISED
3/20
MEMBER'S INITIALS
E G 
White - order folder     Yellow - lab     Pink - member

--- page 27 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-027
DATE
3/6/26
TIME
09:20
TAKEN BY
IL
MEMBER NO.
3321-02
INITIALS
B.E.
BORN
2004
RX SOURCE
on file RX-25-0163
FRAME
n/a
LENS
Contact lenses
MATERIAL
-
TREATMENTS
n/a
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-3.00
DS
OS
-3.00
DS
NOTES
Clarivue 1-Day 8.5/14.2 - 2 x 90 pk per eye. Reorder, CL Rx on file.
TOTAL CHARGE
$220.00
FUND BENEFIT
$120.00
MEMBER'S SHARE
$100.00
PAID TODAY
$100.00
TENDER
card
ORDERED FROM SUPPLIER
3/6
PROMISED
3/20
MEMBER'S INITIALS
B E 
White - order folder     Yellow - lab     Pink - member

--- page 28 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-028
DATE
3/6/26
TIME
09:50
TAKEN BY
AS
MEMBER NO.
3764-00
INITIALS
O.R.
BORN
1986
RX SOURCE
slip S-25
FRAME
Brightwater BW-305  54-17-145  Black
LENS
Single vision
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-2.50
-1.50
105
32
OS
-2.25
-1.25
020
31.5
NOTES
NO GLASSES AT ALL - lost. Wants rush.
TOTAL CHARGE
$345.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$165.00
PAID TODAY
$80.00
TENDER
card
SENT TO LAB
3/6
PROMISED
3/20
MEMBER'S INITIALS
O R 
White - order folder     Yellow - lab     Pink - member

--- page 29 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-029
DATE
3/6/26
TIME
10:40
TAKEN BY
IL
MEMBER NO.
2602-00
INITIALS
I.K.
BORN
1974
RX SOURCE
slip S-26
FRAME
Tonawanda Titan TT-7  54-18-145  Pewter
LENS
Compass Digital progressive (freeform)
MATERIAL
Hi-index 1.60
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
+2.25
-0.50
010
+1.50
33
19
OS
-2.50
-0.25
170
+1.50
32.5
19
NOTES
TOTAL CHARGE
$640.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$460.00
PAID TODAY
$230.00
TENDER
card
SENT TO LAB
3/6
PROMISED
3/20
MEMBER'S INITIALS
I K 
White - order folder     Yellow - lab     Pink - member

--- page 30 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-030
DATE
3/6/26
TIME
11:15
TAKEN BY
AS
MEMBER NO.
2240-00
INITIALS
Q.Z.
BORN
1951
RX SOURCE
slip S-27
FRAME
Cazenovia CZ88  50-20-145  Navy
LENS
Compass Digital progressive (freeform)
MATERIAL
Polycarbonate
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-0.25
-0.50
095
+2.50
31
20.5
OS
-0.50
-0.75
080
+2.50
31
20.5
NOTES
TOTAL CHARGE
$555.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$375.00
PAID TODAY
$185.00
TENDER
check
SENT TO LAB
3/6
PROMISED
3/20
MEMBER'S INITIALS
Q Z 
White - order folder     Yellow - lab     Pink - member

--- page 31 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET
Lakeshore Trades & Transit Health Fund
D-031
DATE
3/6/26
TIME
12:05
TAKEN BY
AS
MEMBER NO.
3230-00
INITIALS
P.M.
BORN
1991
RX SOURCE
slip S-28
FRAME
Brightwater BW-305  54-17-145  Black
LENS
Single vision
MATERIAL
CR-39 1.50
TREATMENTS
AR
ORDER POWERS (as sent)
SPH
CYL
AXIS
ADD
PRISM
MONO PD
HEIGHT
OD
-1.00
-1.25
165
31
OS
-1.25
-1.00
015
31
NOTES
TOTAL CHARGE
$285.00
FUND BENEFIT
$180.00
MEMBER'S SHARE
$105.00
PAID TODAY
$50.00
TENDER
card
SENT TO LAB
3/6
PROMISED
3/20
MEMBER'S INITIALS
P M 
White - order folder     Yellow - lab     Pink - member

--- page 32 of 46 ---
MEMBER EYE CENTER   DOWNTIME ORDER TICKET

… (the rest is in the original file)
```

## finance\_card\_and\_bank\_2026-03-13.xlsx

[Open the file](inputs/finance_card_and_bank_2026-03-13.xlsx) · Excel workbook, 8 KB

**Sheet: Card terminal 0417**

| trans\_date | time | type | card | approval | amount | status | batch\_date |
|---|---|---|---|---|---|---|---|
| 2026-03-02 | 09:14 | SALE | \*\*\*\*7716 | 055120 | 115 | SETTLED | 2026-03-02 |
| 2026-03-02 | 10:02 | SALE | \*\*\*\*2093 | 058391 | 85 | SETTLED | 2026-03-02 |
| 2026-03-02 | 11:21 | SALE | \*\*\*\*6604 | 061734 | 195 | SETTLED | 2026-03-02 |
| 2026-03-02 | 14:11 | SALE | \*\*\*\*6431 | 024969 | 155 | SETTLED | 2026-03-02 |
| 2026-03-02 | 15:46 | SALE | \*\*\*\*2921 | 043137 | 105 | SETTLED | 2026-03-02 |
| 2026-03-03 | 09:21 | SALE | \*\*\*\*5265 | 012427 | 170 | SETTLED | 2026-03-03 |
| 2026-03-03 | 11:16 | SALE | \*\*\*\*8694 | 070988 | 105 | SETTLED | 2026-03-03 |
| 2026-03-03 | 14:51 | SALE | \*\*\*\*2177 | 026124 | 230 | SETTLED | 2026-03-03 |
| 2026-03-04 | 09:46 | SALE | \*\*\*\*8170 | 092387 | 180 | SETTLED | 2026-03-04 |
| 2026-03-04 | 10:26 | SALE | \*\*\*\*9826 | 079029 | 155 | SETTLED | 2026-03-04 |
| 2026-03-04 | 11:41 | SALE | \*\*\*\*2635 | 011000 | 100 | SETTLED | 2026-03-04 |
| 2026-03-04 | 12:46 | SALE | \*\*\*\*4474 | 093719 | 100 | SETTLED | 2026-03-04 |
| 2026-03-04 | 13:21 | SALE | \*\*\*\*6388 | 098404 | 200 | SETTLED | 2026-03-04 |
| 2026-03-04 | 15:16 | SALE | \*\*\*\*8556 | 076614 | 45 | SETTLED | 2026-03-04 |
| 2026-03-04 | 15:26 | SALE | \*\*\*\*8556 | 014956 | 55 | SETTLED | 2026-03-04 |
| 2026-03-05 | 09:11 | SALE | \*\*\*\*2990 | 059295 | 325 | SETTLED | 2026-03-05 |
| 2026-03-05 | 10:21 | SALE | \*\*\*\*9678 | 047060 | 85 | SETTLED | 2026-03-05 |
| 2026-03-05 | 11:26 | SALE | \*\*\*\*7620 | 008391 | 100 | SETTLED | 2026-03-05 |
| 2026-03-05 | 12:21 | SALE | \*\*\*\*9699 | 099442 | 135 | SETTLED | 2026-03-05 |
| 2026-03-05 | 14:36 | SALE | \*\*\*\*8737 | 076060 | 100 | SETTLED | 2026-03-05 |
| 2026-03-05 | 15:36 | SALE | \*\*\*\*3266 | 053775 | 45 | SETTLED | 2026-03-05 |
| 2026-03-05 | 16:06 | SALE | \*\*\*\*1209 | 051374 | 170 | SETTLED | 2026-03-05 |
| 2026-03-05 | 16:36 | SALE | \*\*\*\*1855 | 005600 | 140 | SETTLED | 2026-03-05 |
| 2026-03-05 | 17:11 | SALE | \*\*\*\*6866 | 098758 | 60 | SETTLED | 2026-03-05 |
| 2026-03-06 | 09:06 | SALE | \*\*\*\*2931 | 057728 | 120 | SETTLED | 2026-03-06 |
| 2026-03-06 | 09:26 | SALE | \*\*\*\*9257 | 034559 | 100 | SETTLED | 2026-03-06 |
| 2026-03-06 | 09:56 | SALE | \*\*\*\*9009 | 074769 | 80 | SETTLED | 2026-03-06 |
| 2026-03-06 | 10:46 | SALE | \*\*\*\*8725 | 008334 | 230 | SETTLED | 2026-03-06 |
| 2026-03-06 | 10:50 | SALE | \*\*\*\*3646 | 012266 | 90 | SETTLED | 2026-03-06 |
| 2026-03-06 | 12:11 | SALE | \*\*\*\*2559 | 086789 | 50 | SETTLED | 2026-03-06 |
| 2026-03-06 | 13:36 | SALE | \*\*\*\*5886 | 020321 | 50 | SETTLED | 2026-03-06 |
| 2026-03-06 | 14:16 | SALE | \*\*\*\*2504 | 070622 | 35 | SETTLED | 2026-03-06 |
| 2026-03-06 | 15:06 | SALE | \*\*\*\*8954 | 003250 | 175 | SETTLED | 2026-03-06 |
| 2026-03-06 | 15:51 | SALE | \*\*\*\*4471 | 047261 | 900 | VOIDED |   |
| 2026-03-06 | 15:53 | SALE | \*\*\*\*4471 | 099403 | 90 | SETTLED | 2026-03-06 |
| 2026-03-06 | 16:26 | SALE | \*\*\*\*1011 | 076442 | 115 | SETTLED | 2026-03-06 |
| 2026-03-09 | 09:36 | SALE | \*\*\*\*1437 | 020193 | 60 | SETTLED | 2026-03-09 |
| 2026-03-09 | 10:12 | SALE | \*\*\*\*8694 | 027866 | 110 | DECLINED |   |
| 2026-03-09 | 10:16 | SALE | \*\*\*\*1134 | 092881 | 55 | SETTLED | 2026-03-09 |
| 2026-03-09 | 11:31 | SALE | \*\*\*\*2444 | 032444 | 90 | SETTLED | 2026-03-09 |
| 2026-03-09 | 11:34 | SALE | \*\*\*\*2444 | 088366 | 90 | SETTLED | 2026-03-09 |
| 2026-03-09 | 12:36 | SALE | \*\*\*\*6431 | 062114 | 185 | SETTLED | 2026-03-09 |
| 2026-03-10 | 09:25 | REFUND | \*\*\*\*9699 | 033480 | -135 | SETTLED | 2026-03-10 |
| 2026-03-10 | 14:26 | SALE | \*\*\*\*8797 | 052151 | 105 | SETTLED | 2026-03-10 |
| 2026-03-10 | 14:35 | SALE | \*\*\*\*8556 | 011398 | 100 | SETTLED | 2026-03-10 |
| 2026-03-11 | 15:56 | SALE | \*\*\*\*4921 | 018776 | 110 | SETTLED | 2026-03-11 |
| 2026-03-11 | 16:10 | SALE | \*\*\*\*2177 | 011610 | 230 | SETTLED | 2026-03-11 |
| 2026-03-11 | 16:12 | SALE | \*\*\*\*3443 | 022528 | 190 | SETTLED | 2026-03-11 |
| 2026-03-12 | 09:50 | SALE | \*\*\*\*1855 | 065987 | 145 | SETTLED | 2026-03-12 |
| 2026-03-12 | 11:05 | SALE | \*\*\*\*1011 | 009152 | 120 | SETTLED | 2026-03-12 |
| 2026-03-12 | 11:11 | SALE | \*\*\*\*4439 | 035278 | 95 | SETTLED | 2026-03-12 |
| 2026-03-13 | 11:25 | SALE | \*\*\*\*6388 | 012503 | 200 | SETTLED | 2026-03-13 |

**Sheet: Bank - cash and checks**

| posted | reference | item | amount | check\_no |
|---|---|---|---|---|
| 2026-03-03 | DEP 0302 | Check | 70 | 5195 |
| 2026-03-04 | DEP 0303 | Cash | 50 |   |
| 2026-03-05 | DEP 0304 | Cash | 280 |   |
| 2026-03-09 | DEP 0306 | Cash | 70 |   |
| 2026-03-09 | DEP 0306 | Check | 185 | 6708 |
| 2026-03-09 | DEP 0306 | Check | 75 | 4223 |
| 2026-03-11 | DEP 0310 | Cash | 105 |   |
| 2026-03-12 | DEP 0311 | Check | 200 | 1884 |
| 2026-03-12 | RTN 0312 | Returned item - NSF | -75 | 4223 |

## lab\_job\_status\_2026-03-13.csv

[Open the file](inputs/lab_job_status_2026-03-13.csv) · CSV table, 6 KB

| lab\_job | shop\_ref | logged | lens\_style | material | stage | stage\_date | od\_sph | od\_cyl | od\_axis | od\_add | od\_prism | os\_sph | os\_cyl | os\_axis | os\_add |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| J61847 | WO-26-0391 | 2026-02-19 | FT28 | CR39 | SHIPPED | 2026-02-27 | -1.00 | -0.50 | 090 | +2.00 |   | -0.75 | -0.75 | 095 | +2.00 |
| J61856 | WO-26-0397 | 2026-02-23 | SV | 1.60 | SHIPPED | 2026-03-02 | -3.25 | -0.25 | 180 |   |   | -3.50 | -0.50 | 010 |   |
| J61865 | WO-26-0402 | 2026-02-24 | PAL-C | POLY | SHIPPED | 2026-03-03 | +1.25 | -0.75 | 088 | +2.50 |   | +1.00 | -0.50 | 094 | +2.50 |
| J61871 | WO-26-0405 | 2026-02-25 | PAL-C | 1.60 | SHIPPED | 2026-03-04 | -2.75 | -0.50 | 010 | +2.00 |   | -3.00 | -0.50 | 170 | +2.00 |
| J61878 | WO-26-0409 | 2026-02-26 | PAL-FF | POLY | SHIPPED | 2026-03-06 | -0.50 | -1.25 | 092 | +1.75 |   | -0.25 | -1.50 | 085 | +1.75 |
| J61883 | WO-26-0411 | 2026-02-27 | SV | 1.67 | SHIPPED | 2026-03-06 | -5.00 | -0.75 | 005 |   |   | -4.75 | -0.50 | 175 |   |
| J61889 | WO-26-0414 | 2026-02-27 | FT28 | CR39 | EDGED | 2026-03-12 | +2.00 | -0.50 | 090 | +2.50 |   | +2.25 | -0.50 | 090 | +2.50 |
| J61896 | WO-26-0418 | 2026-03-02 | PAL-FF | POLY | SHIPPED | 2026-03-12 | +2.00 | -1.25 | 010 | +2.25 |   | +1.75 | -0.75 | 165 | +2.25 |
| J61907 | D-001 | 2026-03-02 | PAL-FF | POLY | QUEUED | 2026-03-02 | +2.00 | -1.25 | 010 | +2.25 |   | +1.75 | -0.75 | 165 | +2.25 |
| J61914 | D-002 | 2026-03-02 | SV | CR39 | SHIPPED | 2026-03-05 | -2.25 | -0.50 | 180 |   |   | -2.50 | -0.75 | 170 |   |
| J61916 | D-003 | 2026-03-02 | PAL-C | POLY | SHIPPED | 2026-03-09 | +1.50 | -1.00 | 095 | +2.50 |   | +1.25 | -1.25 | 088 | +2.50 |
| J61921 | D-004 | 2026-03-02 | FT28 | POLY | SHIPPED | 2026-03-10 | +0.25 | -1.50 | 110 | +2.00 |   | +0.75 | -1.25 | 065 | +2.00 |
| J61930 | D-005 | 2026-03-03 | SV | 1.60 | SHIPPED | 2026-03-09 | -0.75 | -0.50 | 090 |   | 3.00 BO | -1.00 | 0.00 |   |   |
| J61935 | D-006 | 2026-03-03 | SV | CR39 | SHIPPED | 2026-03-09 | -1.00 | -2.00 | 090 |   |   | -1.25 | -1.75 | 085 |   |
| J61938 | D-007 | 2026-03-03 | FT28 | POLY | SHIPPED | 2026-03-06 | +0.50 | 0.00 |   | +2.25 |   | +0.75 | -0.50 | 100 | +2.25 |
| J61946 | D-008 | 2026-03-03 | PAL-FF | 1.60 | SHIPPED | 2026-03-10 | -4.50 | -1.00 | 175 | +2.00 |   | -4.25 | -0.75 | 010 | +2.00 |
| J61956 | D-009 | 2026-03-04 | PAL-FF | POLY | SHIPPED | 2026-03-11 | +2.75 | -0.75 | 090 | +2.50 |   | +3.00 | -0.50 | 095 | +2.50 |
| J61966 | D-010 | 2026-03-04 | SV | POLY | SHIPPED | 2026-03-10 | -1.75 | -0.50 | 015 |   |   | -1.50 | -0.50 | 160 |   |
| J61973 | D-011 | 2026-03-04 | SV | 1.60 | SHIPPED | 2026-03-11 | -3.00 | -2.25 | 012 |   |   | -2.75 | -2.50 | 168 |   |
| J61980 | D-012 | 2026-03-04 | SV | 1.67 | SHIPPED | 2026-03-11 | -7.50 | -0.75 | 170 |   |   | -7.25 | -1.00 | 012 |   |
| J61989 | D-013 | 2026-03-04 | PAL-FF | POLY | SHIPPED | 2026-03-11 | +1.75 | -0.50 | 090 | +2.25 |   | +1.50 | -0.75 | 080 | +2.25 |
| J61997 | D-014 | 2026-03-04 | SV | CR39 | SHIPPED | 2026-03-09 | -2.00 | 0.00 |   |   |   | -2.25 | 0.00 |   |   |
| J62002 | D-015 | 2026-03-04 | SV | POLY | SHIPPED | 2026-03-09 | -1.25 | -0.25 | 090 |   |   | -1.00 | 0.00 |   |   |
| J62005 | D-016 | 2026-03-04 | SVN | CR39 | SHIPPED | 2026-03-10 | +1.00 | -0.50 | 090 |   |   | +0.75 | -0.25 | 080 |   |
| J62016 | D-017 | 2026-03-05 | SVN | CR39 | SHIPPED | 2026-03-11 | +2.75 | -0.50 | 180 |   |   | +2.75 | -0.50 | 005 |   |
| J62027 | D-018 | 2026-03-05 | SV | 1.60 | SHIPPED | 2026-03-11 | -0.50 | -0.75 | 090 |   | 1.50 BU | -0.75 | -0.50 | 100 |   |
| J62036 | D-020 | 2026-03-05 | PAL-C | CR39 | CANCELLED | 2026-03-10 | -0.50 | -0.50 | 090 | +1.75 |   | -0.75 | -0.50 | 090 | +1.75 |
| J62042 | D-022 | 2026-03-05 | SV | CR39 | SHIPPED | 2026-03-10 | -1.75 | -0.50 | 080 |   |   | -2.00 | -0.75 | 100 |   |
| J62044 | D-023 | 2026-03-05 | SV | 1.60 | SHIPPED | 2026-03-10 | -3.25 | -0.50 | 175 |   |   | -3.00 | -0.75 | 005 |   |
| J62049 | D-024 | 2026-03-05 | PAL-C | POLY | SHIPPED | 2026-03-11 | -1.25 | -0.50 | 090 | +2.00 |   | -1.50 | -0.25 | 085 | +2.00 |
| J62057 | D-025 | 2026-03-05 | SV | CR39 | SHIPPED | 2026-03-11 | -2.25 | -1.50 | 020 |   |   | -2.00 | -1.25 | 160 |   |
| J62059 | D-026 | 2026-03-06 | SV | 1.60 | SHIPPED | 2026-03-11 | -1.50 | -1.00 | 179 |   |   | -1.75 | -1.00 | 005 |   |
| J62064 | D-028 | 2026-03-06 | SV | 1.60 | QUEUED | 2026-03-12 | -2.50 | -1.50 | 105 |   |   | -2.25 | -1.25 | 020 |   |
| J62068 | D-029 | 2026-03-06 | PAL-FF | 1.60 | SURFACED | 2026-03-12 | +2.25 | -0.50 | 010 | +1.50 |   | -2.50 | -0.25 | 170 | +1.50 |
| J62076 | D-030 | 2026-03-06 | PAL-FF | POLY | SHIPPED | 2026-03-12 | -0.25 | -0.50 | 095 | +2.50 |   | -0.50 | -0.75 | 080 | +2.50 |
| J62087 | D-031 | 2026-03-06 | SV | CR39 | SHIPPED | 2026-03-11 | -1.00 | -1.25 | 065 |   |   | -1.25 | -1.00 | 015 |   |
| J62095 | D-032 | 2026-03-06 | SV | CR39 | SHIPPED | 2026-03-11 | -1.00 | -0.75 | 090 |   |   | -1.25 | -0.50 | 085 |   |
| J62097 | D-033 | 2026-03-06 | SV | CR39 | QUEUED | 2026-03-12 | -1.50 | 0.00 |   |   |   | -1.75 | -0.25 | 180 |   |
| J62106 | D-034 | 2026-03-06 | PAL-C | 1.67 | QUEUED | 2026-03-12 | -3.50 | -1.00 | 020 | +2.25 |   | BAL |   |   | +2.25 |
| J62110 | D-035 | 2026-03-06 | SV-INT | CR39 | SHIPPED | 2026-03-11 | +1.25 | -0.25 | 090 |   |   | +1.50 | 0.00 |   |   |
| J62118 | D-036 | 2026-03-06 | FT28 | POLY | SHIPPED | 2026-03-11 | +0.25 | -0.75 | 100 | +2.50 |   | -2.25 | -1.00 | 075 | +2.50 |
| J62125 | D-037 | 2026-03-06 | SV | CR39 | SHIPPED | 2026-03-11 | -1.50 | -0.25 | 090 |   |   | -1.50 | -0.50 | 100 |   |
| J62134 | D-038 | 2026-03-09 | PAL-FF | POLY | EDGED | 2026-03-12 | +1.25 | -0.50 | 085 | +2.25 |   | +1.50 | -0.75 | 095 | +2.25 |
| J62143 | D-039 | 2026-03-09 | SV | CR39 | EDGED | 2026-03-12 | -0.75 | -0.25 | 010 |   |   | -0.50 | 0.00 |   |   |
| J62149 | D-040 | 2026-03-09 | SV | 1.60 | SURFACED | 2026-03-12 | -2.75 | -0.50 | 010 |   |   | -3.00 | -0.50 | 170 |   |
| J62156 | D-041 | 2026-03-09 | PAL-C | CR39 | SURFACED | 2026-03-12 | +1.50 | -1.00 | 095 | +2.50 |   | +1.25 | -1.25 | 088 | +2.50 |
| J62158 | D-042 | 2026-03-10 | FT28 | POLY | EDGED | 2026-03-12 | -1.25 | -0.75 | 100 | +2.00 |   | -1.00 | -1.00 | 078 | +2.00 |
| J62160 | D-043 | 2026-03-10 | SV | 1.67 | SURFACED | 2026-03-12 | -4.00 | -0.75 | 180 |   |   | -4.25 | -0.50 | 175 |   |
| J62168 | D-044 | 2026-03-11 | PAL-FF | POLY | SURFACED | 2026-03-12 | +1.00 | -0.50 | 095 | +2.50 |   | +1.25 | 0.00 |   | +2.50 |
| J62172 | D-045 | 2026-03-11 | SV | POLY | QUEUED | 2026-03-12 | -2.00 | -0.50 | 180 |   |   | -1.75 | -0.75 | 180 |   |
| J62182 | D-046 | 2026-03-12 | FT28 | POLY | QUEUED | 2026-03-12 | +0.75 | -1.25 | 090 | +1.75 |   | +0.50 | -1.00 | 095 | +1.75 |

… (more columns in the original file)

## lab\_rush\_slots.eml

[Open the file](inputs/lab_rush_slots.eml) · email, 1 KB

```
From: Vernon Perry <vperry@lakeshoretradesfund.org>
To: Emma Bowman <ebowman@lakeshoretradesfund.org>
Cc: Anna Elliott <aelliott@lakeshoretradesfund.org>
Date: Fri, 13 Mar 2026 15:52:00 -0400
Subject: Monday, rush slots and job list

Emma,

Job list attached as of this afternoon (lab_job_status_2026-03-13.csv). Where we are:

- Generator is booked solid through the 27th. I can give you three rush slots Monday, out Tuesday night, on your counter Wednesday. Three, not four. Everything else you send in goes in the normal line, 8 to 10 working days.
- I need the three by 10:00 Monday with final powers. I can't hold a slot open waiting on a doctor.
- Anything that turns out to be our mistake we redo at our end, same week, no charge, and it doesn't come out of your three. Just tell me the job and what's off.
- Jobs showing QUEUED have not been touched. You can change or pull those free until 10:00 Monday, after that they go to the generator. SURFACED or EDGED means the lens is cut. I can park one if you tell me, but if it gets scrapped it's $38 a pair to your budget.
- Compass jobs have the comp powers in the last columns as usual.
- One job is still waiting on its frame, see the note in the list.

Contacts don't come through me, so I can't help you there.

Vernon Perry
Supervisor, Fund Optical Laboratory, Cheektowaga
```

## load\_workbook\_blank.xlsx

[Open the file](inputs/load_workbook_blank.xlsx) · Excel workbook, 9 KB

**Sheet: Prescriptions**

| rx\_ref | member\_no | suffix | type | exam\_date | prescriber | od\_sph | od\_cyl | od\_axis | od\_add | od\_prism | os\_sph | os\_cyl | os\_axis | os\_add | os\_prism |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: WorkOrders**

| order\_ref | action | member\_no | suffix | rx\_ref | job\_type | replaces\_order | order\_date | lens\_style | material | od\_sph | od\_cyl | od\_axis | od\_add | od\_prism | os\_sph |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Payments**

| receipt\_no | order\_ref | member\_no | suffix | date | tender | amount | approval\_or\_check | remark |
|---|---|---|---|---|---|---|---|---|

**Sheet: OpenItems**

| item | ref | member\_no | what | action | who | by\_when |
|---|---|---|---|---|---|---|

**Sheet: Fields**

| sheet | field | allowed |
|---|---|---|
| Prescriptions | type | S or C |
| Prescriptions | status | ACTIVE or HOLD |
| Prescriptions | prescriber | Singh or Warren |
| Prescriptions | prism | amount and base, e.g. 2.00 BI |
| WorkOrders | action | NEW or UPDATE |
| WorkOrders | job\_type | NEW or REMAKE |
| WorkOrders | lens\_style | SV, SVN, SV-INT, FT28, PAL-C, PAL-FF, CL |
| WorkOrders | material | CR39, POLY, 1.60, 1.67 |
| WorkOrders | verify\_result | PASS, FAIL, NA or blank |
| WorkOrders | status | LAB, READY, DISPENSED, REJECTED, HOLD, CANCELLED |
| Payments | tender | CASH, CHECK or CARD |
| all | dates | mm/dd/yyyy |
| all | member\_no / suffix | text, keep leading zeros |

## receipt\_book\_Mar02-13.xlsx

[Open the file](inputs/receipt_book_Mar02-13.xlsx) · Excel workbook, 8 KB

**Sheet: Receipt book**

| receipt\_no | date | time | order | member | amount | tender | approval\_or\_check | taken\_by | note |
|---|---|---|---|---|---|---|---|---|---|
| R-1401 | 2026-03-02 | 11:55 | D-001 | 3107-00 | 195 | CARD | 061734 | AS | dep |
| R-1402 | 2026-03-02 | 13:26 | D-002 | 3412-00 | 70 | CHECK | 5195 | IL | dep |
| R-1403 | 2026-03-02 | 14:11 | D-003 | 2950-00 | 155 | CARD | 024969 | AS | dep |
| R-1404 | 2026-03-02 | 15:46 | D-004 | 4186-00 | 105 | CARD | 043137 | IL | dep |
| R-1405 | 2026-03-03 | 09:21 | D-005 | 3671-01 | 170 | CARD | 012427 | AS | paid in full |
| R-1406 | 2026-03-03 | 10:36 | D-006 | 2788-00 | 50 | CASH |   | IL | dep |
| R-1407 | 2026-03-03 | 11:16 | D-007 | 3933-00 | 105 | CARD | 070988 | AS | dep |
| R-1408 | 2026-03-03 | 14:51 | D-008 | 2533-00 | 230 | CARD | 026124 | IL | dep |
| R-1409 | 2026-03-04 | 09:46 | D-009 | 4420-01 | 180 | CARD | 092387 | IL | dep |
| R-1410 | 2026-03-04 | 10:26 | D-010 | 3208-02 | 155 | CARD | 079029 | AS | paid in full |
| R-1411 | 2026-03-04 | 11:41 | D-011 | 2871-00 | 100 | CARD | 011000 | IL | dep |
| R-1412 | 2026-03-04 | 12:46 | D-012 | 3877-00 | 100 | CARD | 093719 | AS | dep |
| R-1413 | 2026-03-04 | 13:21 | D-013 | 2705-00 | 200 | CARD | 098404 | IL | dep |
| R-1414 | 2026-03-04 | 15:16 | D-014 | 4055-00 | 45 | CARD | 076614 | AS | dep |
| R-1415 | 2026-03-04 | 15:26 | D-015 | 4055-02 | 55 | CARD | 014956 | AS | dep |
| R-1416 | 2026-03-04 | 16:11 | D-016 | 2690-00 | 205 | CASH |   | IL | paid in full |
| R-1417 | 2026-03-04 | 16:25 | WO-26-0391 | 3022-00 | 75 | CASH |   | AS | bal |
| R-1418 | 2026-03-05 | 09:11 | D-017 | 2417-00 | 325 | CARD | 059295 | AS | paid in full |
| R-1419 | 2026-03-05 | 10:21 | D-018 | 3590-00 | 85 | CARD | 047060 | IL | dep |
| R-1420 | 2026-03-05 | 11:26 | D-019 | 4302-00 | 100 | CARD | 008391 | AS | paid in full |
| R-1421 | 2026-03-05 | 12:21 | D-020 | 2477-00 | 135 | CARD | 099442 | IL | dep |
| R-1422 | 2026-03-05 | 14:36 | D-021 | 3845-01 | 100 | CARD | 076060 | AS | paid in full |
| R-1423 | 2026-03-05 | 15:36 | D-022 | 3149-00 | 45 | CARD | 053775 | IL | dep |
| R-1424 | 2026-03-05 | 16:06 | D-023 | 2745-01 | 170 | CARD | 051374 | AS | paid in full |
| R-1425 | 2026-03-05 | 16:36 | D-024 | 3402-00 | 140 | CARD | 005600 | IL | dep |
| R-1426 | 2026-03-05 | 17:11 | D-025 | 2864-00 | 60 | CARD | 098758 | AS | dep |
| R-1427 | 2026-03-06 | 09:06 | D-026 | 4011-00 | 120 | CARD | 057728 | IL | dep |
| R-1428 | 2026-03-06 | 09:26 | D-027 | 3321-02 | 100 | CARD | 034559 | IL | paid in full |
| R-1429 | 2026-03-06 | 09:56 | D-028 | 3764-00 | 80 | CARD | 074769 | AS | dep |
| R-1430 | 2026-03-06 | 10:46 | D-029 | 2602-00 | 230 | CARD | 008334 | IL | dep |
| R-1431 | 2026-03-06 | 10:50 | WO-26-0397 | 3466-00 | 90 | CARD | 012266 | AS | bal |
| R-1432 | 2026-03-06 | 11:21 | D-030 | 2240-00 | 185 | CHECK | 6708 | AS | dep |
| R-1433 | 2026-03-06 | 12:11 | D-031 | 3230-00 | 50 | CARD | 086789 | AS | dep |
| R-1434 | 2026-03-06 | 13:36 | D-023 | 3518-00 | 50 | CARD | 020321 | IL | dep |
| R-1435 | 2026-03-06 | 14:16 | D-033 | 3056-00 | 35 | CARD | 070622 | AS | dep |
| R-1436 | 2026-03-06 | 15:06 | D-034 | 2999-00 | 175 | CARD | 003250 | IL | dep |
| R-1437 | 2026-03-06 | 15:35 | D-002 | 3412-00 | 75 | CHECK | 4223 | IL | bal |
| R-1438 | 2026-03-06 | 15:53 | D-035 | 2936-00 | 90 | CARD | 099403 | AS | paid in full. first slip voided, keyed 900 |
| R-1439 | 2026-03-06 | 16:26 | D-036 | 4127-00 | 115 | CARD | 076442 | AS | dep |
| R-1440 | 2026-03-06 | 16:46 | D-037 | 3977-00 | 70 | CASH |   | IL | dep |
| R-1441 | 2026-03-09 | 09:36 | D-038 | 2318-00 | 60 | CARD | 020193 | AS | paid in full |
| R-1442 | 2026-03-09 | 10:12 | D-007 | 3933-00 | 110 | CARD | 027866 | AS | bal. line down, terminal stored it |
| R-1443 | 2026-03-09 | 10:16 | D-039 | 3581-00 | 55 | CARD | 092881 | IL | dep |
| R-1444 | 2026-03-09 | 11:31 | D-040 | 3698-01 | 90 | CARD | 032444 | AS | dep. terminal froze, ran again |
| R-1445 | 2026-03-09 | 12:36 | D-041 | 2950-00 | 185 | CARD | 062114 | IL | dep |
| R-1446 | 2026-03-10 | 09:25 | D-020 | 2477-00 | -135 | CARD | 033480 | AE | refund, order cancelled |
| R-1447 | 2026-03-10 | 10:06 | D-042 | 4208-00 | 105 | CASH |   | IL | dep |
| R-1448 | 2026-03-10 | 14:26 | D-043 | 3365-00 | 105 | CARD | 052151 | AS | dep |
| R-1449 | 2026-03-10 | 14:35 | D-014 | 4055-00 | 100 | CARD | 011398 | AE | bal, him + son |
| R-1450 | 2026-03-11 | 09:51 | D-044 | 2519-01 | 200 | CHECK | 1884 | IL | dep |
| R-1451 | 2026-03-11 | 15:56 | D-045 | 3740-03 | 110 | CARD | 018776 | AS | paid in full |
| R-1452 | 2026-03-11 | 16:10 | D-008 | 2533-00 | 230 | CARD | 011610 | IL | bal |
| R-1453 | 2026-03-11 | 16:12 | WO-26-0409 | 4150-00 | 190 | CARD | 022528 | AS | bal |
| R-1454 | 2026-03-12 | 09:50 | D-024 | 3402-00 | 145 | CARD | 065987 | AE | bal |
| R-1455 | 2026-03-12 | 11:05 | D-036 | 4127-00 | 120 | CARD | 009152 | AE | bal |
| R-1456 | 2026-03-12 | 11:11 | D-046 | 4331-00 | 95 | CARD | 035278 | IL | dep |
| R-1457 | 2026-03-13 | 11:25 | D-013 | 2705-00 | 200 | CARD | 012503 | AE | bal |

## rx\_slips\_Mar02-13.pdf

[Open the file](inputs/rx_slips_Mar02-13.pdf) · PDF, 3.3 MB

23 drawn or scanned pages (3,366 KB).

## system\_backup\_2026-03-02\_1130.xlsx

[Open the file](inputs/system_backup_2026-03-02_1130.xlsx) · Excel workbook, 48 KB

**Sheet: Members**

| member\_no | suffix | initials | birth\_year | relation | local\_group |
|---|---|---|---|---|---|
| 2220 | 00 | R.E. | 1979 | Member | Sheet metal |
| 2240 | 00 | Q.Z. | 1951 | Member | Operating engineers |
| 2274 | 02 | S.C. | 2003 | Dependent | Electrical |
| 2277 | 00 | A.C. | 1990 | Member | Electrical |
| 2302 | 00 | H.T. | 1972 | Member | Sheet metal |
| 2318 | 00 | M.H. | 1963 | Member | Transit |
| 2400 | 00 | W.Y. | 1983 | Member | Pipe trades |
| 2417 | 00 | W.T. | 1960 | Member | Electrical |
| 2433 | 02 | A.W. | 2004 | Dependent | Transit |
| 2477 | 00 | N.F. | 1978 | Member | Transit |
| 2519 | 01 | S.B. | 1957 | Spouse | Operating engineers |
| 2533 | 00 | M.S. | 1970 | Member | Electrical |
| 2559 | 00 | B.V. | 1972 | Member | Transit |
| 2587 | 01 | T.W. | 1954 | Spouse | Pipe trades |
| 2594 | 00 | Y.K. | 1989 | Member | Transit |
| 2602 | 00 | I.K. | 1974 | Member | Pipe trades |
| 2622 | 01 | Y.P. | 1966 | Spouse | Electrical |
| 2624 | 00 | D.K. | 1982 | Member | Operating engineers |
| 2647 | 02 | G.C. | 2015 | Dependent | Sheet metal |
| 2648 | 00 | N.E. | 1950 | Member | Electrical |
| 2690 | 00 | V.C. | 1956 | Member | Sheet metal |
| 2705 | 00 | G.T. | 1961 | Member | Roofers |
| 2723 | 00 | F.L. | 1951 | Member | Electrical |
| 2745 | 01 | L.K. | 1992 | Spouse | Transit |
| 2788 | 00 | H.G. | 1990 | Member | Transit |
| 2833 | 00 | M.P. | 1990 | Member | Transit |
| 2864 | 00 | B.C. | 1989 | Member | Transit |
| 2871 | 00 | G.A. | 1983 | Member | Electrical |
| 2936 | 00 | C.V. | 1973 | Member | Pipe trades |
| 2950 | 00 | R.D. | 1958 | Member | Transit |
| 2993 | 00 | M.S. | 1989 | Member | Roofers |
| 2999 | 00 | A.D. | 1964 | Member | Operating engineers |
| 3022 | 00 | F.H. | 1968 | Member | Electrical |
| 3056 | 00 | J.M. | 1971 | Member | Transit |
| 3056 | 02 | J.M. | 2013 | Dependent | Pipe trades |
| 3107 | 00 | L.B. | 1962 | Member | Pipe trades |
| 3109 | 00 | E.D. | 1966 | Member | Pipe trades |
| 3124 | 00 | M.E. | 1964 | Member | Pipe trades |
| 3140 | 00 | S.W. | 1975 | Member | Electrical |
| 3149 | 00 | R.S. | 1988 | Member | Roofers |
| 3180 | 00 | S.W. | 1952 | Member | Operating engineers |
| 3208 | 02 | N.O. | 2008 | Dependent | Roofers |
| 3230 | 00 | P.M. | 1991 | Member | Roofers |
| 3244 | 01 | V.K. | 1953 | Spouse | Roofers |
| 3269 | 00 | Y.K. | 1966 | Member | Transit |
| 3271 | 02 | J.F. | 2011 | Dependent | Transit |
| 3295 | 00 | S.C. | 1959 | Member | Roofers |
| 3321 | 02 | B.E. | 2004 | Dependent | Roofers |
| 3323 | 00 | E.E. | 1971 | Member | Roofers |
| 3343 | 00 | F.A. | 1966 | Member | Transit |
| 3361 | 00 | T.L. | 1968 | Member | Transit |
| 3365 | 00 | A.W. | 1993 | Member | Roofers |
| 3402 | 00 | D.W. | 1972 | Member | Pipe trades |
| 3412 | 00 | T.M. | 1985 | Member | Pipe trades |
| 3430 | 00 | M.R. | 1989 | Member | Transit |
| 3466 | 00 | K.L. | 1979 | Member | Transit |
| 3518 | 00 | Y.B. | 1983 | Member | Pipe trades |
| 3554 | 00 | P.G. | 1980 | Member | Transit |
| 3581 | 00 | Y.R. | 1996 | Member | Roofers |

… (37 more rows in the original file)

**Sheet: Prescriptions**

| rx\_no | exam\_date | member\_no | suffix | type | prescriber | od\_sph | od\_cyl | od\_axis | os\_sph | os\_cyl | os\_axis | add | cl\_lens | cl\_expires | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RX-21-1032 | 2021-11-29 | 3321 | 02 | S | Dr. Singh | -2.75 | 0 |   | -2.5 | 0 |   |   |   |   | SUPERSEDED |
| RX-22-0409 | 2022-05-12 | 3244 | 01 | S | Dr. Singh | -2.25 | 0 |   | -2 | -0.5 | 175 | 1.75 |   |   | SUPERSEDED |
| RX-22-0434 | 2022-05-20 | 3180 | 00 | S | Dr. Singh | -0.75 | -0.5 | 002 | -1 | -0.75 | 179 | 1.75 |   |   | SUPERSEDED |
| RX-22-0468 | 2022-05-31 | 3430 | 00 | S | Dr. Singh | 2 | -0.5 | 099 | 1.5 | -0.5 | 100 |   |   |   | SUPERSEDED |
| RX-22-0474 | 2022-06-02 | 4415 | 00 | S | Dr. Singh | -1.25 | -0.25 | 002 | -1 | 0 |   | 1.75 |   |   | SUPERSEDED |
| RX-22-0511 | 2022-06-14 | 2745 | 01 | S | Dr. Singh | -2.75 | -0.5 | 179 | -2.25 | -0.75 | 005 |   |   |   | SUPERSEDED |
| RX-22-0514 | 2022-06-15 | 3996 | 02 | S | Dr. Singh | -0.5 | -0.5 | 090 | -0.25 | 0 |   |   |   |   | SUPERSEDED |
| RX-22-0533 | 2022-06-21 | 3466 | 00 | S | Dr. Singh | -2.75 | -0.25 | 180 | -2.5 | -0.25 | 007 |   |   |   | SUPERSEDED |
| RX-22-0542 | 2022-06-24 | 3877 | 00 | S | Dr. Warren | -6.25 | -0.75 | 174 | -5.75 | -1 | 016 |   |   |   | SUPERSEDED |
| RX-22-0598 | 2022-07-12 | 2318 | 00 | S | Dr. Singh | 1 | -0.5 | 085 | 1.25 | -0.75 | 092 | 1.5 |   |   | SUPERSEDED |
| RX-22-0601 | 2022-07-13 | 2936 | 00 | S | Dr. Singh | 0.25 | -0.25 | 094 | 0.25 | 0 |   | 1.25 |   |   | SUPERSEDED |
| RX-22-0616 | 2022-07-18 | 4085 | 01 | S | Dr. Singh | 0.5 | -0.75 | 099 | 0.25 | -0.75 | 097 | 1.75 |   |   | SUPERSEDED |
| RX-22-0651 | 2022-07-29 | 2433 | 02 | S | Dr. Singh | -0.5 | -0.75 | 099 | -0.25 | 0 |   |   |   |   | SUPERSEDED |
| RX-22-0652 | 2022-07-29 | 4150 | 00 | S | Dr. Warren | -0.5 | -1 | 089 | -0.25 | -1.5 | 085 | 1 |   |   | SUPERSEDED |
| RX-22-0666 | 2022-08-03 | 2533 | 00 | S | Dr. Singh | -3.5 | -0.75 | 172 | -3.5 | -0.5 | 014 | 1.25 |   |   | SUPERSEDED |
| RX-22-0688 | 2022-08-10 | 4348 | 01 | S | Dr. Singh | -0.25 | -0.75 | 087 | -0.5 | -0.5 | 179 | 1.5 |   |   | SUPERSEDED |
| RX-22-0694 | 2022-08-12 | 3140 | 00 | S | Dr. Warren | -1.75 | -1 | 005 | -1.75 | -0.75 | 100 | 1.25 |   |   | SUPERSEDED |
| RX-22-0709 | 2022-08-17 | 4295 | 00 | S | Dr. Singh | -2 | -0.25 | 010 | -1.75 | -0.5 | 100 | 1.75 |   |   | SUPERSEDED |
| RX-22-0725 | 2022-08-22 | 3909 | 01 | S | Dr. Warren | -0.5 | -0.75 | 090 | -0.5 | -0.25 | 090 |   |   |   | SUPERSEDED |
| RX-22-0726 | 2022-08-22 | 4302 | 00 | S | Dr. Singh | -5.75 | 0 |   | -5 | 0 |   |   |   |   | SUPERSEDED |
| RX-22-0731 | 2022-08-24 | 3671 | 01 | S | Dr. Singh | -0.5 | -0.5 | 094 | -0.5 | 0 |   |   |   |   | SUPERSEDED |
| RX-23-0055 | 2023-01-18 | 3321 | 02 | S | Dr. Singh | -2.75 | 0 |   | -2.75 | 0 |   |   |   |   | SUPERSEDED |
| RX-23-0483 | 2023-06-05 | 2240 | 00 | S | Dr. Warren | -5.75 | -0.75 | 090 | -6 | -0.75 | 085 | 2.25 |   |   | SUPERSEDED |
| RX-23-0484 | 2023-06-05 | 2519 | 01 | S | Dr. Singh | 0.75 | -0.5 | 092 | 1 | 0 |   | 2 |   |   | SUPERSEDED |
| RX-23-0485 | 2023-06-05 | 3107 | 00 | S | Dr. Warren | 1.75 | -1.25 | 014 | 1.5 | -0.5 | 165 | 1.75 |   |   | SUPERSEDED |
| RX-23-0487 | 2023-06-05 | 3361 | 00 | S | Dr. Warren | -1.25 | -0.75 | 174 | -1.5 | -0.5 | 175 | 2 |   |   | SUPERSEDED |
| RX-23-0488 | 2023-06-05 | 3953 | 00 | S | Dr. Warren | 2 | -1.5 | 104 | 2.25 | -1.5 | 082 | 1.75 |   |   | SUPERSEDED |
| RX-23-0489 | 2023-06-05 | 4127 | 00 | S | Dr. Warren | -2 | -0.75 | 078 | -2.5 | -1 | 100 | 2.25 |   |   | SUPERSEDED |
| RX-23-0490 | 2023-06-05 | 4420 | 01 | S | Dr. Singh | 2.5 | -0.75 | 090 | 2.75 | -0.5 | 092 | 2 |   |   | SUPERSEDED |
| RX-23-0486 | 2023-06-06 | 3109 | 00 | S | Dr. Singh | -2.25 | -0.5 | 007 | -2.75 | -0.5 | 170 | 1.5 |   |   | SUPERSEDED |
| RX-23-0496 | 2023-06-09 | 3909 | 01 | S | Dr. Warren | -0.5 | -0.75 | 090 | -0.5 | -0.5 | 090 |   |   |   | SUPERSEDED |
| RX-23-0505 | 2023-06-12 | 2220 | 00 | S | Dr. Singh | -1.75 | -0.75 | 004 | -1.25 | -0.75 | 005 | 1.25 |   |   | SUPERSEDED |
| RX-23-0511 | 2023-06-14 | 3140 | 00 | S | Dr. Warren | -2 | -1 | 009 | -2 | -0.75 | 097 | 1.5 |   |   | SUPERSEDED |
| RX-23-0527 | 2023-06-19 | 3412 | 00 | S | Dr. Singh | -2 | -0.25 | 177 | -2.25 | -0.75 | 167 |   |   |   | SUPERSEDED |
| RX-23-0528 | 2023-06-19 | 3554 | 00 | S | Dr. Warren | 1 | -1 | 004 | 1 | 0 |   | 1 |   |   | SUPERSEDED |
| RX-23-0529 | 2023-06-19 | 4415 | 00 | S | Dr. Singh | -1 | -0.5 | 005 | -1 | 0 |   | 2 |   |   | SUPERSEDED |
| RX-23-0548 | 2023-06-26 | 3149 | 00 | S | Dr. Warren | -1.5 | -0.25 | 084 | -1.5 | -0.5 | 100 |   |   |   | SUPERSEDED |
| RX-23-0549 | 2023-06-26 | 3466 | 00 | S | Dr. Singh | -2.75 | -0.25 | 177 | -3 | -0.25 | 007 |   |   |   | SUPERSEDED |
| RX-23-0551 | 2023-06-27 | 4055 | 00 | S | Dr. Singh | -1.75 | 0 |   | -2 | 0 |   |   |   |   | SUPERSEDED |
| RX-23-0554 | 2023-06-28 | 2833 | 00 | S | Dr. Singh | -4.5 | -0.75 | 009 | -4.25 | -0.5 | 179 |   |   |   | SUPERSEDED |
| RX-23-0576 | 2023-07-05 | 3343 | 00 | S | Dr. Singh | -2.5 | 0 |   | -2 | -0.75 | 172 | 2 |   |   | SUPERSEDED |
| RX-23-0577 | 2023-07-05 | 4186 | 00 | S | Dr. Warren | 1.25 | -1.25 | 020 | 1.75 | -1.25 | 150 | 1.5 |   |   | SUPERSEDED |
| RX-23-0579 | 2023-07-06 | 3590 | 00 | S | Dr. Warren | -0.25 | -0.75 | 094 | -0.75 | -0.25 | 100 |   |   |   | SUPERSEDED |
| RX-23-0592 | 2023-07-10 | 3764 | 00 | S | Dr. Singh | -2.25 | -1.25 | 160 | -2 | -1 | 018 |   |   |   | SUPERSEDED |
| RX-23-0593 | 2023-07-10 | 4312 | 02 | S | Dr. Warren | -2.25 | 0 |   | -2 | -0.25 | 175 |   |   |   | SUPERSEDED |
| RX-23-0595 | 2023-07-11 | 2864 | 00 | S | Dr. Singh | -2 | -1.5 | 024 | -1.5 | -1 | 157 |   |   |   | SUPERSEDED |
| RX-23-0596 | 2023-07-11 | 4295 | 00 | S | Dr. Singh | -2.25 | -0.5 | 010 | -1.5 | -0.5 | 097 | 2 |   |   | SUPERSEDED |
| RX-23-0601 | 2023-07-13 | 4208 | 00 | S | Dr. Warren | -1 | -0.5 | 100 | -1 | -0.75 | 078 | 1.5 |   |   | SUPERSEDED |
| RX-23-0602 | 2023-07-13 | 4348 | 01 | S | Dr. Singh | -0.5 | -0.5 | 094 | -0.5 | -0.25 | 175 | 1.75 |   |   | SUPERSEDED |
| RX-23-0613 | 2023-07-17 | 4085 | 01 | S | Dr. Singh | 0.5 | -0.75 | 099 | 0.75 | -0.75 | 104 | 2 |   |   | SUPERSEDED |
| RX-23-0620 | 2023-07-19 | 3857 | 02 | S | Dr. Singh | -1.75 | 0 |   | -2 | -0.75 | 100 |   |   |   | SUPERSEDED |
| RX-23-0626 | 2023-07-21 | 3941 | 00 | S | Dr. Singh | -0.75 | -1.25 | 094 | 0 | -0.25 | 090 | 2 |   |   | SUPERSEDED |
| RX-23-0635 | 2023-07-24 | 2705 | 00 | S | Dr. Singh | 1.25 | -0.5 | 094 | 1.25 | -0.75 | 080 | 1.75 |   |   | SUPERSEDED |
| RX-23-0638 | 2023-07-25 | 2274 | 02 | S | Dr. Singh | -2.5 | 0 |   | -2.5 | 0 |   |   |   |   | SUPERSEDED |
| RX-23-0657 | 2023-07-31 | 3996 | 02 | S | Dr. Singh | -0.25 | -0.25 | 090 | -0.5 | 0 |   |   |   |   | SUPERSEDED |
| RX-23-0660 | 2023-08-01 | 3977 | 00 | S | Dr. Singh | -1.25 | -0.25 | 087 | -1 | -0.5 | 097 |   |   |   | SUPERSEDED |
| RX-23-0663 | 2023-08-02 | 2559 | 00 | S | Dr. Singh | -1 | -1 | 005 | -1 | -0.75 | 002 | 2 |   |   | SUPERSEDED |
| RX-23-0678 | 2023-08-07 | 3244 | 01 | S | Dr. Singh | -2.25 | 0 |   | -2.25 | -0.5 | 175 | 2 |   |   | SUPERSEDED |
| RX-23-0682 | 2023-08-08 | 2277 | 00 | S | Dr. Singh | -1 | -1.25 | 010 | -0.5 | -0.75 | 100 |   |   |   | SUPERSEDED |

… (135 more rows in the original file)

**Sheet: WorkOrders**

| order\_no | order\_date | member\_no | suffix | rx\_no | lens\_style | material | frame | member\_share | status | dispensed\_date |
|---|---|---|---|---|---|---|---|---|---|---|
| WO-21-2331 | 2021-11-29 | 3321 | 02 | RX-21-1032 | SV | POLY | Orchard OP33 52-16-135 Plum | 145 | DISPENSED | 2021-12-08 |
| WO-22-0924 | 2022-05-12 | 3244 | 01 | RX-22-0409 | PAL-C | CR39 | Brightwater BW-212 52-18-140 Tortoise | 220 | DISPENSED | 2022-05-23 |
| WO-22-0980 | 2022-05-20 | 3180 | 00 | RX-22-0434 | FT28 | 1.60 | Halvorsen H4410 53-16-140 Gunmetal | 255 | DISPENSED | 2022-05-31 |
| WO-22-1057 | 2022-05-31 | 3430 | 00 | RX-22-0468 | SV | CR39 | Orchard OP33 52-16-135 Plum | 110 | DISPENSED | 2022-06-09 |
| WO-22-1078 | 2022-06-03 | 4415 | 00 | RX-22-0474 | PAL-C | 1.60 | Cazenovia CZ91 55-17-145 Slate | 315 | DISPENSED | 2022-06-13 |
| WO-22-1162 | 2022-06-15 | 2745 | 01 | RX-22-0511 | SV | CR39 | Brightwater BW-212 52-18-140 Tortoise | 90 | DISPENSED | 2022-06-27 |
| WO-22-1163 | 2022-06-15 | 3996 | 02 | RX-22-0514 | SV | 1.60 | Brightwater BW-305 54-17-145 Black | 165 | DISPENSED | 2022-06-27 |
| WO-22-1204 | 2022-06-21 | 3466 | 00 | RX-22-0533 | SV | POLY | Brightwater BW-212 52-18-140 Tortoise | 125 | DISPENSED | 2022-06-29 |
| WO-22-1225 | 2022-06-24 | 3877 | 00 | RX-22-0542 | SV | CR39 | Brightwater BW-212 52-18-140 Tortoise | 90 | DISPENSED | 2022-07-05 |
| WO-22-1358 | 2022-07-13 | 2318 | 00 | RX-22-0598 | PAL-C | CR39 | Cazenovia CZ91 55-17-145 Slate | 255 | DISPENSED | 2022-07-20 |
| WO-22-1365 | 2022-07-14 | 2936 | 00 | RX-22-0601 | PAL-FF | POLY | Brightwater BW-305 54-17-145 Black | 360 | DISPENSED | 2022-07-25 |
| WO-22-1393 | 2022-07-18 | 4085 | 01 | RX-22-0616 | PAL-FF | 1.60 | Cazenovia CZ91 55-17-145 Slate | 405 | DISPENSED | 2022-07-27 |
| WO-22-1470 | 2022-07-29 | 2433 | 02 | RX-22-0651 | SV | POLY | Brightwater BW-305 54-17-145 Black | 140 | DISPENSED | 2022-08-05 |
| WO-22-1471 | 2022-07-29 | 4150 | 00 | RX-22-0652 | PAL-C | POLY | Cazenovia CZ88 50-20-145 Navy | 285 | DISPENSED | 2022-08-05 |
| WO-22-1505 | 2022-08-03 | 2533 | 00 | RX-22-0666 | PAL-FF | POLY | Halvorsen H4410 53-16-140 Gunmetal | 395 | DISPENSED | 2022-08-15 |
| WO-22-1561 | 2022-08-11 | 4348 | 01 | RX-22-0688 | PAL-C | CR39 | Cazenovia CZ88 50-20-145 Navy | 250 | DISPENSED | 2022-08-22 |
| WO-22-1568 | 2022-08-12 | 3140 | 00 | RX-22-0694 | FT28 | POLY | Halvorsen H4410 53-16-140 Gunmetal | 230 | DISPENSED | 2022-08-22 |
| WO-22-1610 | 2022-08-18 | 4295 | 00 | RX-22-0709 | PAL-FF | 1.60 | Brightwater BW-305 54-17-145 Black | 385 | DISPENSED | 2022-08-25 |
| WO-22-1638 | 2022-08-22 | 4302 | 00 | RX-22-0726 | SV | CR39 | Tonawanda Titan TT-7 54-18-145 Pewter | 180 | DISPENSED | 2022-08-31 |
| WO-22-1645 | 2022-08-23 | 3909 | 01 | RX-22-0725 | SV | CR39 | Halvorsen H4410 53-16-140 Gunmetal | 140 | DISPENSED | 2022-09-06 |
| WO-22-1652 | 2022-08-24 | 3671 | 01 | RX-22-0731 | SV | CR39 | Halvorsen H4410 53-16-140 Gunmetal | 140 | DISPENSED | 2022-08-31 |
| WO-23-0133 | 2023-01-19 | 3321 | 02 | RX-23-0055 | SV | POLY | Orchard OP33 52-16-135 Plum | 145 | DISPENSED | 2023-01-30 |
| WO-23-1092 | 2023-06-05 | 2240 | 00 | RX-23-0483 | PAL-C | 1.60 | Brightwater BW-305 54-17-145 Black | 295 | DISPENSED | 2023-06-12 |
| WO-23-1093 | 2023-06-05 | 2519 | 01 | RX-23-0484 | PAL-C | CR39 | Cazenovia CZ88 50-20-145 Navy | 250 | DISPENSED | 2023-06-12 |
| WO-23-1094 | 2023-06-05 | 3107 | 00 | RX-23-0485 | PAL-C | CR39 | Halvorsen H4410 53-16-140 Gunmetal | 270 | DISPENSED | 2023-06-13 |
| WO-23-1095 | 2023-06-05 | 3361 | 00 | RX-23-0487 | FT28 | 1.60 | Halvorsen H4410 53-16-140 Gunmetal | 255 | DISPENSED | 2023-06-15 |
| WO-23-1096 | 2023-06-05 | 3953 | 00 | RX-23-0488 | PAL-FF | POLY | Halvorsen H4410 53-16-140 Gunmetal | 395 | DISPENSED | 2023-06-15 |
| WO-23-1099 | 2023-06-06 | 3109 | 00 | RX-23-0486 | PAL-FF | 1.60 | Cazenovia CZ88 50-20-145 Navy | 400 | DISPENSED | 2023-06-19 |
| WO-23-1100 | 2023-06-06 | 4127 | 00 | RX-23-0489 | PAL-C | POLY | Cazenovia CZ91 55-17-145 Slate | 290 | DISPENSED | 2023-06-19 |
| WO-23-1101 | 2023-06-06 | 4420 | 01 | RX-23-0490 | PAL-C | 1.60 | Brightwater BW-212 52-18-140 Tortoise | 280 | DISPENSED | 2023-06-15 |
| WO-23-1120 | 2023-06-09 | 3909 | 01 | RX-23-0496 | SV | CR39 | Halvorsen H4472 51-19-135 Brown | 145 | DISPENSED | 2023-06-19 |
| WO-23-1141 | 2023-06-12 | 2220 | 00 | RX-23-0505 | PAL-FF | CR39 | Cazenovia CZ88 50-20-145 Navy | 340 | DISPENSED | 2023-06-21 |
| WO-23-1162 | 2023-06-15 | 3140 | 00 | RX-23-0511 | PAL-FF | CR39 | Cazenovia CZ88 50-20-145 Navy | 340 | DISPENSED | 2023-06-23 |
| WO-23-1190 | 2023-06-19 | 3412 | 00 | RX-23-0527 | SV | POLY | Halvorsen H4472 51-19-135 Brown | 180 | DISPENSED | 2023-06-26 |
| WO-23-1191 | 2023-06-19 | 4415 | 00 | RX-23-0529 | FT28 | CR39 | Cazenovia CZ91 55-17-145 Slate | 180 | DISPENSED | 2023-06-30 |
| WO-23-1197 | 2023-06-20 | 3554 | 00 | RX-23-0528 | PAL-FF | CR39 | Brightwater BW-212 52-18-140 Tortoise | 310 | DISPENSED | 2023-07-03 |
| WO-23-1239 | 2023-06-26 | 3466 | 00 | RX-23-0549 | SV | POLY | Halvorsen H4410 53-16-140 Gunmetal | 175 | DISPENSED | 2023-07-03 |
| WO-23-1246 | 2023-06-27 | 3149 | 00 | RX-23-0548 | SV | POLY | Cazenovia CZ91 55-17-145 Slate | 160 | DISPENSED | 2023-07-07 |
| WO-23-1253 | 2023-06-28 | 2833 | 00 | RX-23-0554 | SV | POLY | Brightwater BW-212 52-18-140 Tortoise | 125 | DISPENSED | 2023-07-05 |
| WO-23-1254 | 2023-06-28 | 4055 | 00 | RX-23-0551 | SV | POLY | Cazenovia CZ88 50-20-145 Navy | 155 | DISPENSED | 2023-07-07 |
| WO-23-1302 | 2023-07-05 | 3343 | 00 | RX-23-0576 | PAL-FF | 1.60 | Halvorsen H4472 51-19-135 Brown | 425 | DISPENSED | 2023-07-14 |
| WO-23-1309 | 2023-07-06 | 3590 | 00 | RX-23-0579 | SV | 1.60 | Tonawanda Titan TT-7 54-18-145 Pewter | 240 | DISPENSED | 2023-07-13 |
| WO-23-1310 | 2023-07-06 | 4186 | 00 | RX-23-0577 | PAL-FF | 1.60 | Halvorsen H4410 53-16-140 Gunmetal | 420 | DISPENSED | 2023-07-17 |
| WO-23-1337 | 2023-07-10 | 3764 | 00 | RX-23-0592 | SV | 1.60 | Cazenovia CZ88 50-20-145 Navy | 180 | DISPENSED | 2023-07-21 |
| WO-23-1338 | 2023-07-10 | 4312 | 02 | RX-23-0593 | SV | POLY | Halvorsen H4472 51-19-135 Brown | 180 | DISPENSED | 2023-07-17 |
| WO-23-1344 | 2023-07-11 | 4295 | 00 | RX-23-0596 | PAL-C | 1.60 | Brightwater BW-212 52-18-140 Tortoise | 280 | DISPENSED | 2023-07-21 |
| WO-23-1351 | 2023-07-12 | 2864 | 00 | RX-23-0595 | SV | 1.60 | Halvorsen H4410 53-16-140 Gunmetal | 200 | DISPENSED | 2023-07-19 |
| WO-23-1358 | 2023-07-13 | 4348 | 01 | RX-23-0602 | FT28 | POLY | Tonawanda Titan TT-7 54-18-145 Pewter | 270 | DISPENSED | 2023-07-20 |
| WO-23-1365 | 2023-07-14 | 4208 | 00 | RX-23-0601 | PAL-FF | POLY | Cazenovia CZ91 55-17-145 Slate | 380 | DISPENSED | 2023-07-21 |
| WO-23-1386 | 2023-07-17 | 4085 | 01 | RX-23-0613 | PAL-C | POLY | Orchard OP33 52-16-135 Plum | 275 | DISPENSED | 2023-07-28 |
| WO-23-1407 | 2023-07-20 | 3857 | 02 | RX-23-0620 | SV | POLY | Halvorsen H4410 53-16-140 Gunmetal | 175 | DISPENSED | 2023-07-27 |
| WO-23-1414 | 2023-07-21 | 3941 | 00 | RX-23-0626 | FT28 | POLY | Cazenovia CZ88 50-20-145 Navy | 210 | DISPENSED | 2023-07-28 |
| WO-23-1442 | 2023-07-25 | 2705 | 00 | RX-23-0635 | PAL-C | CR39 | Brightwater BW-212 52-18-140 Tortoise | 220 | DISPENSED | 2023-08-07 |
| WO-23-1449 | 2023-07-26 | 2274 | 02 | RX-23-0638 | SV | POLY | Halvorsen H4472 51-19-135 Brown | 180 | DISPENSED | 2023-08-07 |
| WO-23-1491 | 2023-08-01 | 3977 | 00 | RX-23-0660 | SV | 1.60 | Orchard OP33 52-16-135 Plum | 170 | DISPENSED | 2023-08-10 |
| WO-23-1492 | 2023-08-01 | 3996 | 02 | RX-23-0657 | SV | 1.60 | Halvorsen H4472 51-19-135 Brown | 205 | DISPENSED | 2023-08-11 |
| WO-23-1498 | 2023-08-02 | 2559 | 00 | RX-23-0663 | FT28 | CR39 | Cazenovia CZ88 50-20-145 Navy | 175 | DISPENSED | 2023-08-11 |
| WO-23-1533 | 2023-08-07 | 3244 | 01 | RX-23-0678 | FT28 | POLY | Tonawanda Titan TT-7 54-18-145 Pewter | 270 | DISPENSED | 2023-08-16 |
| WO-23-1540 | 2023-08-08 | 2723 | 00 | RX-23-0683 | PAL-FF | POLY | Cazenovia CZ88 50-20-145 Navy | 375 | DISPENSED | 2023-08-18 |

… (135 more rows in the original file)

**Sheet: Payments**

| date | order\_no | member\_no | suffix | tender | amount | approval\_or\_check |
|---|---|---|---|---|---|---|
| 2021-11-29 | WO-21-2331 | 3321 | 02 | CHECK | 70 | 2970 |
| 2021-12-08 | WO-21-2331 | 3321 | 02 | CARD | 75 | 037048 |
| 2022-05-12 | WO-22-0924 | 3244 | 01 | CARD | 110 | 089871 |
| 2022-05-20 | WO-22-0980 | 3180 | 00 | CARD | 125 | 051867 |
| 2022-05-23 | WO-22-0924 | 3244 | 01 | CASH | 110 |   |
| 2022-05-31 | WO-22-0980 | 3180 | 00 | CASH | 130 |   |
| 2022-05-31 | WO-22-1057 | 3430 | 00 | CASH | 55 |   |
| 2022-06-03 | WO-22-1078 | 4415 | 00 | CARD | 155 | 082004 |
| 2022-06-09 | WO-22-1057 | 3430 | 00 | CARD | 55 | 019335 |
| 2022-06-13 | WO-22-1078 | 4415 | 00 | CARD | 160 | 095964 |
| 2022-06-15 | WO-22-1162 | 2745 | 01 | CARD | 45 | 031825 |
| 2022-06-15 | WO-22-1163 | 3996 | 02 | CHECK | 80 | 5025 |
| 2022-06-21 | WO-22-1204 | 3466 | 00 | CARD | 60 | 036098 |
| 2022-06-24 | WO-22-1225 | 3877 | 00 | CASH | 45 |   |
| 2022-06-27 | WO-22-1162 | 2745 | 01 | CASH | 45 |   |
| 2022-06-27 | WO-22-1163 | 3996 | 02 | CARD | 85 | 050278 |
| 2022-06-29 | WO-22-1204 | 3466 | 00 | CASH | 65 |   |
| 2022-07-05 | WO-22-1225 | 3877 | 00 | CASH | 45 |   |
| 2022-07-13 | WO-22-1358 | 2318 | 00 | CHECK | 125 | 6577 |
| 2022-07-14 | WO-22-1365 | 2936 | 00 | CASH | 180 |   |
| 2022-07-18 | WO-22-1393 | 4085 | 01 | CASH | 200 |   |
| 2022-07-20 | WO-22-1358 | 2318 | 00 | CARD | 130 | 094069 |
| 2022-07-25 | WO-22-1365 | 2936 | 00 | CARD | 180 | 056313 |
| 2022-07-27 | WO-22-1393 | 4085 | 01 | CASH | 205 |   |
| 2022-07-29 | WO-22-1470 | 2433 | 02 | CHECK | 70 | 4565 |
| 2022-07-29 | WO-22-1471 | 4150 | 00 | CHECK | 140 | 2855 |
| 2022-08-03 | WO-22-1505 | 2533 | 00 | CASH | 195 |   |
| 2022-08-05 | WO-22-1470 | 2433 | 02 | CARD | 70 | 057512 |
| 2022-08-05 | WO-22-1471 | 4150 | 00 | CARD | 145 | 045473 |
| 2022-08-11 | WO-22-1561 | 4348 | 01 | CHECK | 125 | 3839 |
| 2022-08-12 | WO-22-1568 | 3140 | 00 | CARD | 115 | 015136 |
| 2022-08-15 | WO-22-1505 | 2533 | 00 | CARD | 200 | 080458 |
| 2022-08-18 | WO-22-1610 | 4295 | 00 | CARD | 190 | 019235 |
| 2022-08-22 | WO-22-1561 | 4348 | 01 | CARD | 125 | 048816 |
| 2022-08-22 | WO-22-1568 | 3140 | 00 | CARD | 115 | 075423 |
| 2022-08-22 | WO-22-1638 | 4302 | 00 | CARD | 90 | 068762 |
| 2022-08-23 | WO-22-1645 | 3909 | 01 | CARD | 70 | 024377 |
| 2022-08-24 | WO-22-1652 | 3671 | 01 | CHECK | 70 | 5395 |
| 2022-08-25 | WO-22-1610 | 4295 | 00 | CARD | 195 | 023720 |
| 2022-08-31 | WO-22-1638 | 4302 | 00 | CARD | 90 | 049011 |
| 2022-08-31 | WO-22-1652 | 3671 | 01 | CASH | 70 |   |
| 2022-09-06 | WO-22-1645 | 3909 | 01 | CARD | 70 | 076892 |
| 2023-01-19 | WO-23-0133 | 3321 | 02 | CHECK | 70 | 2152 |
| 2023-01-30 | WO-23-0133 | 3321 | 02 | CARD | 75 | 056657 |
| 2023-06-05 | WO-23-1092 | 2240 | 00 | CARD | 145 | 004935 |
| 2023-06-05 | WO-23-1093 | 2519 | 01 | CARD | 125 | 051145 |
| 2023-06-05 | WO-23-1094 | 3107 | 00 | CARD | 135 | 042986 |
| 2023-06-05 | WO-23-1095 | 3361 | 00 | CHECK | 125 | 3964 |
| 2023-06-05 | WO-23-1096 | 3953 | 00 | CARD | 195 | 018167 |
| 2023-06-06 | WO-23-1099 | 3109 | 00 | CASH | 200 |   |
| 2023-06-06 | WO-23-1100 | 4127 | 00 | CARD | 145 | 094853 |
| 2023-06-06 | WO-23-1101 | 4420 | 01 | CARD | 140 | 030248 |
| 2023-06-09 | WO-23-1120 | 3909 | 01 | CARD | 70 | 033196 |
| 2023-06-12 | WO-23-1092 | 2240 | 00 | CARD | 150 | 096111 |
| 2023-06-12 | WO-23-1093 | 2519 | 01 | CASH | 125 |   |
| 2023-06-12 | WO-23-1141 | 2220 | 00 | CHECK | 170 | 6711 |
| 2023-06-13 | WO-23-1094 | 3107 | 00 | CARD | 135 | 037439 |
| 2023-06-15 | WO-23-1095 | 3361 | 00 | CARD | 130 | 099447 |
| 2023-06-15 | WO-23-1096 | 3953 | 00 | CASH | 200 |   |

… (320 more rows in the original file)
